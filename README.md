# AI Agents Learning Hub

A beginner-friendly, practical guide to understanding and building AI agents. Start with the concepts, then trace a Python agent as it calls a calculator and uses the result.

## Learning path

| Lesson | What you’ll learn |
| --- | --- |
| [1. What is an AI agent?](docs/fundamentals/what-is-an-ai-agent.md) | Identify the model, instructions, tools, context, and execution loop. |
| [2. How agents work](docs/fundamentals/how-agents-work.md) | Follow a tool call from model request to final answer. |
| [3. Agents vs. workflows](docs/fundamentals/agents-vs-workflows.md) | Decide which steps belong in fixed code and which decisions a model can make. |
| [4. LLMs and prompts](docs/concepts/llms-and-prompts.md) | Write clear instructions and separate text responses from tool calls. |
| [5. Build a calculator agent](examples/01-simple-agent/README.md) | Run an offline demo, then let a live model choose when to call the calculator. |

## Run the offline demo

You’ll need Git, Python 3.11 or newer, and a terminal. Any text editor works. The demo runs with the Python standard library and a scripted model response.

```bash
git clone https://github.com/vishaluse/ai-agents-learning-hub.git
cd ai-agents-learning-hub
python3 examples/01-simple-agent/main.py --demo
```

On Windows, use `py -3` in place of `python3`. The demo prints the calculator call and ends with `125 × 8 = 1000.`

To try model-selected tool calls with your own question, follow the [setup and troubleshooting guide](docs/getting-started/setup-guide.md). The live example uses the OpenAI API and requires an API key and internet access.

## Roadmap

The first release covers the core agent loop and a hands-on calculator example. Future lessons will explore memory and context, retrieval, multi-agent coordination, and framework trade-offs.

See [Contributing](CONTRIBUTING.md) for how to suggest a lesson or fix. The project uses the [MIT License](LICENSE).
