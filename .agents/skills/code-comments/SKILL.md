---
name: code-comments
description: >
  Use for writing, revising, reviewing, or deciding whether to add or remove
  source comments and documentation; introducing or changing domain concepts,
  non-obvious contracts, invariants, or representation boundaries; or unclear
  local code models. Not review feedback called comments or prose outside code.
---

# Code comments

What would the reader have to reconstruct without this comment?
Consider what they can see at the point of use, including what they can
understand without replaying operations or opening another file.

Before writing, reviewing, or deciding whether to keep a comment,
read the reference for each reader involved.

| Reader | What they can see | What the comment supplies |
| --- | --- | --- |
| [Interface user](references/interface-documentation.md) | Names, signatures, types, nearby module docs | The contract needed to use a package, symbol, concept, or field |
| [Implementation maintainer](references/implementation-comments.md) | Local statements and their structure | Context, hidden state, orientation, or domain knowledge needed to change the code |

Both readers may need an explanation.
Visibility and caller count do not determine whether a symbol owns a contract.

## Decide what belongs in the code

Check the implementation, callers, types, tests, specifications, and decisions
for support.
Investigate or flag gaps before promising compatibility, safety, or lifetime.

Prefer names, types, grouping, or better locality when they convey the same
meaning with less effort.
Correct stale claims and remove narration that repeats a visible statement.
Keep a summary when it lets readers recognize a larger operation at a glance.
For a model shared across implementations, link the design note or specification
and explain how it applies here.

## Place the comment

Use code names and attach the comment to the smallest coherent span it explains.
Standalone comments start with a capital and end with a period.
Use short fragments for inline values or state.

```go
// Use an empty deadline so the transport waits indefinitely.
deadline := time.Time{}

deadline := time.Time{} // no deadline
```

Move multiline comments above the code and write complete sentences.
Prefer line comments where supported unless the repository uses another form.
