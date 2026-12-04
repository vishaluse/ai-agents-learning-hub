# Agents vs. workflows

The useful question is who decides the next step. In a fixed workflow, your code defines the sequence and branching rules. In an agent loop, the model chooses among approved actions based on the goal and what it has learned so far. Both can use LLMs.

| Task | Good fit | Reason |
| --- | --- | --- |
| Calculate a total from two numeric form fields | Function | The operation and inputs are already known. |
| Validate an order, then route exceptions for approval | Workflow | The checks and approval rules are prescribed. |
| Answer an ambiguous help question with available research tools | Agent | The best lookup can depend on what an earlier search found. |

Many applications combine both approaches. For example, an agent can assemble a proposed support response while a fixed workflow handles review and sending. Give model-driven steps a clear scope, stopping condition, and observable results.

**Exercise.** Design a learning-resource assistant. Which decisions would you delegate to the model? Which would you keep in the host?

A possible design gives the model control over search queries and source selection. The host restricts allowed sources, caps the number of calls, and checks that returned links came from the search tool.

Next, read [LLMs and prompts](../concepts/llms-and-prompts.md).
