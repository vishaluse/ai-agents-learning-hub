# How agents work

A model proposes tool calls. The host application owns execution, including which tools are available, how their inputs are validated, and when the loop stops.

1. Send the question, instructions, and tool definitions to the model.
2. Read the output. A text answer can end the run. A tool call contains a function name, arguments, and a call ID.
3. Match the name to an approved function and validate its arguments. Execute the tool and capture its result or a controlled error.
4. Return the result with the same call ID so the model can match it to the request.
5. Let the model answer or request another tool. Stop at a fixed turn limit if it keeps asking.

| Step | Calculator trace |
| --- | --- |
| User request | What is 125 multiplied by 8? |
| Model request | Call `calculator` with `multiply`, `125`, and `8`. |
| Application result | `{"result": 1000}`, paired with the call ID. |
| Model answer | 125 × 8 = 1000. |

The example sends tool errors back as structured data. This gives the model a chance to adjust its request or explain the error. The Python program still enforces the turn limit.

**Try it.** Run the [calculator example](../../examples/01-simple-agent/README.md) in demo mode. Find the code that pairs a tool call with its output. Predict what changes if the model emits two tool calls on the same turn.

Next, read [Agents vs. workflows](agents-vs-workflows.md). See the [Responses API function-calling guide](https://developers.openai.com/api/docs/guides/function-calling).
