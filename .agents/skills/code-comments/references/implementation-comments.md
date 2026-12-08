# Implementation comments

Ask what a maintainer would have to work out to change this code safely.
A clear sequence can still depend on an unfamiliar rule.

## Explain a constraint

Put the reason beside the operations it governs.
Explain the invariant, compatibility requirement, performance limit,
or fixture purpose that would make an obvious simplification wrong.
Difficulty stating the constraint can reveal a design problem.

```go
// Start workers before sending the first event.
// Otherwise the unbuffered handoff deadlocks.
for i := 0; i < numWorkers; i++ {
    go worker()
}
```

## Expose working state

Show the result of a call when later code relies on an invisible stack,
cursor, ownership transfer, or protocol state.
Introduce notation if its direction or omissions could be unclear.

```go
emit.LoadLocal(userID)    // stack: userID
emit.LoadConst(limit)     // stack: userID, limit
emit.Call("withinQuota")  // stack: allowed
```

## Guide a reader scanning the path

Group operations into a recognizable phase or summarize a callee so readers
can reason at the current level.
For transitions, connect the incoming state, action, and resulting state.

```go
// Release request-scoped allocations.
freeQueryBuffer(c)
freeParsedArguments(c)
releaseRequestArena(c)

// Leave shared registrations.
unsubscribeTopics(c)
unwatchResources(c)
releaseTracking(c)
```

Keep these labels when they help locate work in a longer cleanup routine.
Drop them if spacing or names already do that job.
Check every operation against its label.
If one falls outside it, correct the label, narrow its span, regroup the code
when appropriate, or remove the label.

## Teach the missing premise

Across the requested span, check whether a new maintainer can predict each
non-obvious decision from the code and existing explanations.
Preserve useful lessons.
Teach each missing domain rule where the code relies on it, using code names.
For nested structures, name which level owns each property and how it
affects the enclosing operation.
A phase label, algorithm name, or link alone cannot supply that reasoning.

For accumulated values or state machines, explain what the state represents,
what moves it in each direction, and why a threshold selects a transition.
Include exceptional cases that change the prediction.

Use a small plain-text diagram when shape, ordering, ownership, or transitions
are easier to see than to describe.

```go
// Ownership is the clockwise interval (start, end].
// A wrapped interval contains the high and low ends of the ring:
//
//     0 === owned === end ... start === owned === max
//
// The two comparisons below test those low and high segments.
return token <= end || token > start
```
