"""Run a small calculator agent with scripted or live model responses."""

import argparse
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

from calculator import OPERATIONS, calculate

QUESTION = "What is 125 multiplied by 8?"
INSTRUCTIONS = (
    "Help the user with simple questions. For supported integer arithmetic, "
    "use the calculator. Explain unsupported operations briefly. "
    "Keep the final answer concise."
)
TOOLS = [
    {
        "type": "function",
        "name": "calculator",
        "description": "Add, subtract, or multiply two integers. Use a minus b for subtraction.",
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {"type": "string", "enum": list(OPERATIONS)},
                "a": {"type": "integer"},
                "b": {"type": "integer"},
            },
            "required": ["operation", "a", "b"],
            "additionalProperties": False,
        },
        "strict": True,
    }
]
MAX_MODEL_TURNS = 5


def execute_tool(call) -> str:
    """Validate a proposed call and serialize the result for the model."""
    if call.name != "calculator":
        return json.dumps({"error": "Unknown tool."})
    try:
        arguments = json.loads(call.arguments)
        if not isinstance(arguments, dict):
            raise ValueError("Expected a JSON object.")
        result = calculate(**arguments)
    except (TypeError, ValueError):
        return json.dumps({"error": "Expected an allowed operation and two integers."})

    return json.dumps({"result": result})


def run_agent(question, get_response) -> str:
    history = [{"role": "user", "content": question}]
    for _ in range(MAX_MODEL_TURNS):
        response = get_response(history)
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            if response.output_text:
                return response.output_text
            raise RuntimeError("The model returned no answer.")

        # Keep the model's calls and pair each tool result with the matching ID.
        history.extend(response.output)
        for call in calls:
            output = execute_tool(call)
            print(f"Tool {call.name}({call.arguments}) -> {output}")
            history.append(
                {"type": "function_call_output", "call_id": call.call_id, "output": output}
            )

    raise RuntimeError("The agent reached its model-turn limit.")


def scripted_response(history):
    """Act as a model for a single fixed question, without network access."""
    latest = history[-1]
    if latest.get("type") == "function_call_output":
        result = json.loads(latest["output"])["result"]
        return SimpleNamespace(output=[], output_text=f"125 × 8 = {result}.")

    call = SimpleNamespace(
        type="function_call",
        name="calculator",
        arguments=json.dumps({"operation": "multiply", "a": 125, "b": 8}),
        call_id="demo-calculation",
    )
    return SimpleNamespace(output=[call], output_text="")


def run_live(question) -> str:
    try:
        from dotenv import load_dotenv
        from openai import APIError, OpenAI
    except ImportError as error:
        raise RuntimeError("Install requirements.txt in your virtual environment.") from error

    load_dotenv(Path(__file__).resolve().parents[2] / ".env")
    if not os.getenv("OPENAI_API_KEY", "").strip():
        raise RuntimeError("Set OPENAI_API_KEY in the environment or the repository's .env file.")

    model = os.getenv("OPENAI_MODEL") or "gpt-4.1-mini"
    with OpenAI(timeout=30.0) as client:

        def get_response(history):
            return client.responses.create(
                model=model,
                instructions=INSTRUCTIONS,
                input=history,
                tools=TOOLS,
                store=False,
            )

        try:
            return run_agent(question, get_response)
        except APIError as error:
            status = getattr(error, "status_code", None)
            detail = f"HTTP {status}" if status else type(error).__name__
            raise RuntimeError(f"OpenAI API request failed ({detail}). See the setup guide.") from error


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", nargs="?", help="Question for the live model.")
    parser.add_argument("--demo", action="store_true", help="Run the scripted example offline.")
    args = parser.parse_args()
    if args.demo and args.question is not None:
        parser.error("--demo runs the fixed example and does not take a question.")

    try:
        answer = (
            run_agent(QUESTION, scripted_response)
            if args.demo
            else run_live(args.question or QUESTION)
        )
    except RuntimeError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(answer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
