---
name: adr
description: >
  Create, revise, review, or consult Architecture Decision Records (ADRs) and
  decision logs, or decide whether a technical choice needs durable rationale.
  Do not use merely for architecture work, system descriptions, or
  implementation plans that do not record a decision.
---

# Architecture decision records

Write for a future maintainer deciding whether a choice still applies.
An ADR records one decision and the conditions that justified it.
To establish current behavior, inspect code and configuration.

## Find the decision

Check `.adr-dir` first and use its directory unless governing instructions
conflict.
Otherwise check repository instructions, indexes, records, and common locations
such as `adr/`, `design/`, `notes/`, `docs/adr/`, and `doc/adr/`.
Read relevant records in full and follow lifecycle links.
Report conflicts between active decisions and implementation.
Treat rejected and superseded records as history, never as current constraints.

Follow the request and local logging practice, including logs that routinely
record small choices.
When they leave room for judgment, ask what someone changing the system
would need to know that code cannot explain.
Costly reversals, public commitments, external constraints, and recurring
debates often warrant a record.
A routine local choice may need only code, tests, or documentation.
Propose a useful record if creation is outside the authorized work.

## Preserve decision history

| Situation | Action |
| --- | --- |
| An existing decision still governs | Reference it. |
| A new choice needs a record | Write it as the choice is made, usually as a proposal before implementation. |
| A proposal evolves | Revise it in place. |
| An accepted decision changes | Write a new ADR with the new context and link to the old one. Once the new decision is accepted, mark the old record superseded and link back. |
| New evidence reopens a rejected proposal | Link a new proposal to the rejection and preserve its reason. |
| Only status or links change | Update that metadata. |

Preserve accepted and rejected decisions and their rationale through wording
corrections.
Date later observations and add them only where local practice permits.
If documentation starts late, record the current supported choice.
Write a retrospective only on request, separating documented history from
later hypotheses.
Current code cannot establish original intent.

## Create or restructure a record

Follow local filenames, ordering, markup, status vocabulary, and templates.
Report conflicting conventions.
For numbered records, use the highest number plus one and never reuse a number.
Without precedent use `design/YYYY-MM-DD-slug.md` with the decision date
and a short lowercase slug.
Create the directory with the first record.
Add indexes or bootstrap material only by request or convention.

Read [Format variants](references/format-variants.md) for structure, depth,
status, and optional sections.
Use a title that identifies the choice in a list of decisions.
Give readers the baseline, actors, constraints, and project-specific meanings
before the reasoning depends on them.
Define each necessary premise or link a stable source for the same audience
and scope, even under a word limit.
Make the decision, rationale, scope, and material consequences clear,
including unchanged behavior that limits the decision.
Separate observed conditions, inferences, and proposed or binding choices.
When current practice is unknown, describe the decision's scope and drivers.
Neither a proposal nor its expected costs establish what happens today.
Describe gaps in the available evidence without inferring what others did
or documented elsewhere.
Never infer consensus or invent a tradeoff to complete a template.

Use the smallest faithful code shape for relevant named structure,
a plain-text diagram for difficult ownership, flow, or state transitions,
and a table for shared dimensions.
Keep established names and types, mark omissions in the source language,
and label proposed or illustrative code.

Default to ASD-STE100 Simplified Technical English.
Use active voice when the actor is known, simple verbs, consistent terms,
clear nouns, and vertical lists for complex sets.
Prefer descriptive sentences of at most 25 words.
Keep one topic and at most six sentences per paragraph.
Avoid contractions, idioms, metaphors, and ambiguous `should`.
Preserve technical meaning if a language rule would distort it.
Claim formal compliance only after checking the current official standard
and controlled dictionary.

Read the record on its own.
Can a newcomer tell what changed, why the choice fit, and which conditions
would justify revisiting it?
