---
name: writing-commit-messages
description: >
  Use when drafting, revising, reviewing, or evaluating a commit message,
  pull request title or description, or source text intended to become or
  supply a commit message or pull request metadata. Do not use for ordinary
  change explanations, changelogs, release notes, or planning documents that
  will not supply those artifacts.
---

# Writing commit messages

Apply `prose-writing` and `prose-formatting` with the conventions below.
A reviewer has the diff but may know nothing of the investigation.
A future maintainer needs to find the change and judge whether to keep,
modify, or revert it.

## Decide what the change needs to explain

Recover the reason for the change from the request, discussion, investigation,
or history and check the result against the final diff.
Even a mechanical update can have a selection rule or motivating failure
that the diff cannot reveal.
Reconsider the commit boundary if the change has no coherent outcome.

A commit explains its own change.
A PR description explains the full review scope.
Carry the explanation forward for a single commit and synthesize the
combined outcome for several.
On revision, reassess the whole subject and body against the current diff,
including any text inherited from a template or earlier message.

Use the subject alone if it conveys everything needed to assess the change.
Otherwise lead the body with the problem or reason.
Show how the previous behavior produces the consequence, including why
any apparent safeguard still permits it.
When moving from motivation to the change, mark the transition in the body
with wording such as “The scheduler now …” or a heading.
A reader should be able to distinguish what already worked, what this
change introduces, and what remains future work.

Keep the relationships readers would have to reconstruct even if the facts
are visible in the diff.
Include the commands, flags, keys, statuses, errors, or other public names
they need to use or recognize the behavior.
Distinguish routine use from maintenance, migration, or recovery when actions
differ.
Include internal details, unchanged paths, and tradeoffs when they explain
a constraint, choice, failure, or limit on the change.
For test-only changes, explain the invariant and the risk previously missed.

## Make the subject searchable

Use a lowercase prefix and a sentence-case imperative stating the outcome.

| Scope | Subject |
| --- | --- |
| Single project | `component: Imperative summary` |
| Whole project in a multi-project repository | `project: Imperative summary` |
| Component in a multi-project repository | `project/component: Imperative summary` |

Choose the established name of the area whose behavior changes.
Use architecture, repository guidance, and nearby history to resolve
differences between ownership and file location.
Omit the prefix only if no narrower stable area exists and the summary
identifies the system.
Keep the terms someone searching history would use to distinguish this
change, including a new name in the summary when relevant.
Prefer fewer than 50 characters and never exceed 72.

## Explain behavior with evidence

Use a concrete observation in place of a generic account of the same
problem or result.
When the same input demonstrates a failure and its repair, give both
observed outcomes so the reader can assess the difference.
Omit observations that only confirm behavior already explained.
For raw input or output, regression comparisons, manual probes,
measurements, or uncertain behavior, read
[Behavioral evidence](references/evidence-and-validation.md)
to decide what the evidence establishes and what to quote.
Preserve the input, assertion, output, command, or link needed to assess it.

Perform required checks.
Their status belongs in CI or the handoff.
Exclude coverage summaries, test plans, check and deployment status,
reasons checks could not run, command inventories, and promises about CI
from commit and PR text.
Remove template sections and placeholders that ask only for such reporting.
Apply this distinction throughout the message, including copied text.

## Format the complete message

Separate subject and body with a blank line.
Start each body sentence on a new source line.
Wrap divisible prose at meaningful boundaries within 72 characters.
Keep indivisible identifiers and links intact.

Use a short paragraph when it suffices.
For several concerns, use paragraphs, lists, or sentence-case headings
on their own lines with a matching hyphen underline and a blank line
before the content.
Use the underline instead of a colon after a heading.

    Recovery
    --------

Use inline code for identifiers, paths, flags, fields, and command names.
Indent code blocks four spaces, plus four per enclosing structure.
Use these blocks for complete commands needed to perform or reproduce
something and for multiline output whose original form matters.

Place issue references and trailers after the body.

Before returning or supplying metadata to a tool, read the message alone.
Can a reviewer explain why the change works and where its guarantees end?
Check the subject, source formatting, and any remaining check reporting.
