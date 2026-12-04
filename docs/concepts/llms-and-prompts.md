# LLMs and prompts

A prompt supplies instructions and context to a language model. An agent often supplies three kinds of information on a turn:

- **Application instructions** describe the job and its limits. For example, “Use the calculator for supported integer arithmetic. Explain unsupported requests briefly.”
- **User input** is the current question or goal. For example, “What is 125 times 8?”
- **Tool definitions and results** describe available actions and what happened after the host executed one. The calculator definition specifies two integer arguments and an allowed operation.

A model can return text or propose a tool call. A well-defined tool schema helps the model supply inputs in the expected shape. The application should still check the tool name and arguments and enforce the rules before executing anything.

**Exercise.** How would you revise the calculator instructions to handle “Divide 7 by 3” when the tool supports addition, subtraction, and multiplication? Try giving a short supported-operations rule and asking for a clear explanation when the requested operation is outside that set.

Continue with the [calculator example](../../examples/01-simple-agent/README.md). See the [OpenAI function-calling guide](https://developers.openai.com/api/docs/guides/function-calling) for how tools are declared and called.
