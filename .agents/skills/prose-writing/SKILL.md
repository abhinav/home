---
name: prose-writing
description: >
  Use for substantive explanations, comparisons, proposals, and multi-part
  answers in conversational chat; or when writing or substantially revising
  reader-facing prose outside the current conversation, including
  documentation, design documents, incident reports, pull request
  descriptions, commit messages, release notes, application copy, generated
  reports, and substantive documentation or implementation comments. Comment
  length does not determine whether this applies. Do not use for
  formatting-only edits, bare factual lookups, or trivial same-scale comments.
---

# Prose writing

Write so the reader can understand the point on the first reading
and use it for the task at hand.
For durable artifacts or source-style chat, load `$prose-formatting`.
Apply the guidance for the artifact type.

## Write from the reader's perspective

Privately distinguish what you learned while doing the work,
what the sender wants to accomplish,
and what the recipient already knows and needs to understand, decide, or do.
Consider the relationship, medium, and who else may read the result later.
When a missing fact would change the message, resolve it or qualify the point.

Lead with the answer, consequence, or request.
Supply the shortest explanation that connects it to the reader's situation.
In a follow-up, build on shared context and answer the remaining question.
For a new audience, explain why this concerns them and supply the premises
they would otherwise have to reconstruct from the conversation or links.

Write from the final state.
Keep history, alternatives, caveats, and implementation details only when
they affect how the reader interprets, evaluates, or uses the result.
Preserve the author's voice, including useful humor and warmth.
Check what the wording implies about familiarity, blame, urgency, and commitments.
Share the effect of a delay when it matters to the reader's plans.
Keep private circumstances out unless needed and authorized.

## Show the relationship

Choose the simplest form that lets the reader see the relationship directly.
Honor the requested format and what the destination can render.

| Reader needs to | Useful form |
| --- | --- |
| Understand one point and its qualification | Sentence or short paragraph |
| Scan independent items | Bullets |
| Follow a required order | Numbered steps |
| Compare alternatives or look up an action by condition | Table with shared dimensions |
| Inspect a named code entity or follow executable logic | Faithful code shape or demonstration |
| Trace handoffs, branches, state changes, or dependencies | Sequence, flow, timeline, or tree |
| Assess a trend or look up individual values | Chart for trends, table for values |

For named code structure, executable logic, tables, lists, diagrams,
or changes to established shapes, read
[Technical representations](references/technical-representations.md)
for construction, revision, and format constraints.
When syntax exposes a relevant relationship, lead with the smallest faithful
code shape even under a word limit.

On revision, reconsider the form as well as the words.
Preserve useful structure and bring scattered comparisons or steps together.
Use prose for what the chosen form leaves unexplained.
Add another form only when it answers a different question.

## Explain causes and preserve meaning

Give readers the baseline and prerequisites they need before relying on them.
Show who acts on what, under which conditions, and what changes as a result.
Before shortening a sequence, trace the actions in order using the source's
own verbs and the last state it establishes for each actor.
Keep gaps in timing or cause open.
An error before completion does not tell you which step failed.
Trace relevant paths through their consequences, including an unchanged path
when readers might otherwise expect it to change.
For a worked example, keep the actors, identifiers, and units stable.
Vary one condition at a time so the reader can attribute the difference.

Use the source's plain nouns and verbs.
Keep established names and spelling so readers can find the same subject
in code, evidence, and other sections.
Repeat a name when a pronoun or generic noun would send readers searching.
Explain unfamiliar terms, acronyms, and units on first use.
Introduce the behavior before its technical name unless the reader asked
about the name or needs it first to locate or use something.
Include a term when it helps readers search, reason, or distinguish cases.
Unpack unfamiliar compounds with verbs or prepositions.

Check each statement against its source.
Group instructions only under conditions that apply to every item.
Keep a broader rule outside a narrower heading, list, or table row.
Preserve actors, timing, scope, limits, and the difference between
what can happen, what someone may or must do, and what someone proposes.
Keep a clear instruction in the author's words when rephrasing it risks
changing what a reader may, must, or must never do.
Keep qualifications beside the statements they govern.
If a length limit would change the meaning, preserve the meaning
and flag the conflict.

Distinguish observation, inference, and recommendation.
Give the measurement, comparison, or condition behind an assessment.
State what the evidence establishes and where it stops.
A simulated recovery leaves live behavior unverified.
Retain uncertainty that affects the decision, including unknown causes or intent.

## Read it as the recipient

Set the conversation aside except for context the reader actually shares.
Can they find the point, follow the reasoning, and act without opening a link
to discover what you meant?
Restore missing connections and cut anything that only repeats the point
or reflects the drafting process.
Leave clear, faithful text alone.
Return the requested prose first and add an editing note only when
unresolved meaning or missing evidence affects its use.
