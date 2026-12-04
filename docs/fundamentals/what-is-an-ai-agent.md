# What is an AI agent?

Artificial intelligence (AI) covers methods that let software do tasks such as recognizing patterns, interpreting language, or choosing actions. A large language model (LLM) is a type of AI model trained on large amounts of data to process and generate language. It can draft a response or propose an action, and its output can be wrong.

In this guide, an **AI agent** is a program that uses a model to decide what step to take toward a goal. The program can give the model approved tools and let it use the results to decide what to do next. A chatbot describes the interface you talk to. A chatbot may answer in text only, or it may be backed by an agent that takes actions as part of the conversation.

## Five parts of an agent

| Part | Role | Calculator example |
| --- | --- | --- |
| Model | Interprets the request and chooses a next step. | Requests multiplication for a math question. |
| Instructions | Set the goal, constraints, and expected style of the answer. | Use the calculator for integer arithmetic. |
| Tools | Give the application a set of operations it can execute. | Multiply two validated integers in Python. |
| Context and memory | Context is the information available on the current turn. Memory can preserve selected information for later turns or sessions. | The question and calculator result are in context. The example keeps no durable memory. |
| Execution loop | Runs approved calls, supplies results to the model, and enforces stopping conditions. | Passes back the result and stops when the model answers or reaches its limit. |

## Worked example

Ask “What is 125 multiplied by 8?” The model can propose a calculator call with the operation `multiply` and the numbers `125` and `8`. Your program checks the request, runs Python arithmetic, and provides the result `1000`. The model can then tell you “125 × 8 = 1000.”

This pattern applies when the next step depends on a request or an earlier result. For example, a support assistant might search a help center, check a second article if the first is unclear, then summarize what it found.

Use a regular function when someone already provides the two numbers and the operation in a form. Use a fixed workflow when policy requires a prescribed sequence or explicit approval. An agent is a better fit when requests vary enough that picking the next approved step adds value.

## Knowledge check

A learner asks for both `6 × 7` and `42 − 5`. Which component chooses the operations, which runs them, and what should stop the program from looping forever?

<details>
<summary>Check your answer</summary>

The model proposes the operations. The application validates and executes them using the calculator tool. The host program stops when it receives a usable final answer or hits its model-turn limit.

</details>

Next, read [How agents work](how-agents-work.md). See OpenAI’s [Agents overview](https://developers.openai.com/api/docs/guides/agents) and [function-calling guide](https://developers.openai.com/api/docs/guides/function-calling) for further reading.
