# Document interface contracts

Can a caller predict the outcome without opening the implementation?
Keep each condition beside the consequence that changes how to use the API.

## Operations

Explain what inputs are valid, what a successful result represents,
which effects become visible together, and how to recognize failure
and tell what remains unchanged.
Include ownership, mutation, lifetime, ordering, concurrency, units, and limits
where callers rely on them.
For example, when the operation guarantees atomicity, name what commits together.

```go
// SaveOrder commits the order and dispatch record together.
```

Under space pressure, drop summaries and implementation details before
conditions, results, errors, or effects.
Use more space if shortening would change the contract.

Document private orchestration methods and callbacks when callers must
preserve behavior or invariants.
Mechanical forwarding needs no invented explanation.
If repository rules require documentation even for self-explanatory exports,
give a short orientation.

## Packages and modules

Orient someone entering here for the first time.
Explain how to start, which responsibilities and invariants the module owns,
how dependencies participate, and what callers or neighbors must do.
Connect the symbols without listing every export.

## Types and fields

At type scope, explain the concept, what it represents or normalizes,
and any constraints across fields.
A private type can protect a whole-value invariant just as a public one can.

Inspect each field separately.
Put units, source, valid values, ordering, ownership, or other missing meaning
beside the field.
Omit a comment when the name and type already convey that meaning.
Repeat a field detail at type scope only to explain a relationship.

For conformance to an external specification, state the relevant contract
locally and link its authoritative source where the contract applies.
