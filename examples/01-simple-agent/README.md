# Example 01 · Calculator agent

This example uses one tool to show how a language model and a Python program work together. The model can ask for a calculation. Python performs it and returns the result for the model to explain.

## Run it

From the repository root:

```bash
python3 examples/01-simple-agent/main.py --demo
```

The offline run uses the same tool loop as live mode with a scripted model response. It needs Python 3.11+ and prints:

```text
Tool calculator({"operation": "multiply", "a": 125, "b": 8}) -> {"result": 1000}
125 × 8 = 1000.
```

For a live run, follow the [setup guide](../../docs/getting-started/setup-guide.md), then try this with the virtual environment’s Python:

```bash
.venv/bin/python examples/01-simple-agent/main.py "If I have 9 boxes with 12 pencils each, how many pencils do I have?"
```

The tool supports integer addition, subtraction, and multiplication. Ask a question that needs no arithmetic to see how the model can finish without a tool call. In live mode, wording and the choice to call the tool are model-dependent.

## Read the code

- [main.py](main.py) defines the tool schema, executes the loop, and connects either the scripted responses or the live API.
- [calculator.py](calculator.py) implements the three arithmetic operations and validates inputs.

**Exercise.** Try two supported operations in one question. Then ask for division. Explain why an unsupported operation can produce a useful response without extending the calculator.
