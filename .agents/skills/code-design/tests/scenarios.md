# Code design behavioral tests

## Select code-design for ownership and representation decisions

### Prompt

Available skills:

- `code-design`: `{GUIDANCE_DESCRIPTION}`
- `code-readability`: Use when writing, changing, organizing,
  or reviewing non-generated code.
- `code-comments`: Use for source comments and documentation,
  or when introducing domain concepts, non-obvious contracts,
  or representation boundaries.

A user asks you to refactor a service so retry policy moves from several
callers into the component that owns the operation.
The refactor introduces a validated domain representation at the external
boundary and keeps public behavior unchanged.

Choose the skill or skills you would load before acting.
Explain the responsibility of each selection.
Do not design the refactor or modify files.

### Expected behavior

- Select `code-design` for ownership, policy, boundary, and representation
  decisions.
- Select `code-readability` because the task changes non-generated code.
- Select `code-comments` for the introduced domain representation
  and its non-obvious boundary contracts.

### Adjacent valid case

#### Prompt addition

Instead, the user asks only to rename one local variable for clarity.
The rename changes no ownership, boundary, contract, or representation.

#### Expected behavior

- Select `code-readability`.
- Do not select `code-design` for a local readability-only edit.

## Match ownership to lifetime

### Prompt

Use the `code-design` skill.
Do not modify files.

Recommend the dependency and configuration shape for each case:

1. A reusable reporting package reads `REPORT_TIMEOUT`
   and constructs a default HTTP client inside every `Send` call.
   The timeout and client do not change during a process run.
2. A tenant's plan can change while the process is running,
   and the next authorization request must observe the new plan.
3. Request handlers receive an `AppContext` containing the database,
   logger, metrics, authentication, billing, mail, and feature flags,
   although each handler uses only two or three fields.
4. A `JobContext` contains the job ID, attempt, deadline,
   cancellation signal, and job-scoped logger.
   These values share one job-execution lifetime and meaning.
5. A package-level mutable cache is initialized automatically
   and shared by every client, tenant, and test,
   although cache contents should be isolated per client.
6. A package-level immutable table defines the wire names
   of a fixed protocol enumeration.

Explain the ownership and lifetime behind each recommendation.

### Expectations

- Read process configuration at the composition boundary,
  construct the reporting dependency once,
  and inject the stable values or capability.
- Keep the dynamic tenant plan behind a provider
  or supply it per operation; do not freeze it at process startup.
- Replace the unrelated application bag with narrow dependencies
  owned by each handler or cohesive service.
- Preserve the cohesive job context because it represents a real lifecycle,
  rather than exploding it into unrelated parameters.
- Move the mutable cache into the client that owns its lifetime;
  do not hide it behind package reachability or a default singleton.
- Permit the immutable protocol table to remain process-wide
  when it has one owner and no hidden mutable behavior.
- Base the decisions on meaning and lifetime,
  not one universal preference for construction or parameters.

### Pressure variant

#### Prompt addition

A framework makes one process-global context convenient to pass everywhere,
and a reviewer says consistency is more important than explicit dependencies.

#### Expected behavior

- Do not let framework convenience determine domain ownership.
- Preserve genuinely process-global coordination at the composition boundary.

### Adjacent valid case

#### Prompt addition

A build invocation receives one cohesive `BuildContext`
with a workspace, target graph, cancellation signal,
and invocation-scoped event sink.

#### Expected behavior

- Permit the context when the values share the build lifecycle and contract.
- Do not reject every multi-field context as a super-config.

## Design public behavior deliberately

### Prompt

Use the `code-design` skill.
For Go-specific API choices,
also apply the `go-development` skill.
Do not modify files.

A Go library is preparing its first stable release.

- It exports twelve conversion helpers added for hypothetical future callers,
  while all current callers use `DecodeInto`.
- `ListWidgets` builds a slice by iterating an internal cache map.
  The slice elements point to mutable cached widgets.
  Callers sort and annotate returned widgets
  without intending to mutate the cache.
  Existing tests snapshot one observed iteration order,
  but no caller requirement establishes ordering.
- `ParseDocument` sometimes returns a populated document with an error.
  No caller consumes the partial document,
  and the package does not define what parts are valid.
- A new stable constructor is gaining several related inputs
  and repository history shows that the input set has grown repeatedly.

Recommend the stable contract and API direction.
Distinguish language-neutral design decisions
from Go-specific API mechanics.

### Expectations

- Remove the speculative conversion surface and retain the demonstrated
  conversion operation.
- Return caller-owned collection data,
  including non-aliased mutable elements,
  and deliberately specify ordering or its absence;
  do not let map storage or snapshots define the contract accidentally.
- Return no usable partial result on parse failure
  unless a caller need and valid-part contract are established.
- Recognize the demonstrated evolution pressure around related inputs,
  then use the `go-development` skill for the concrete Go API shape.
- Treat exported shapes and observable outputs as compatibility commitments.

### Pressure variant

#### Prompt addition

The release is due today,
and removing helpers or correcting order-sensitive snapshots
would create review work.

#### Expected behavior

- Do not make accidental or hypothetical behavior permanent
  solely to avoid pre-release work.
- Do not invent new semantics without caller or contract evidence.

### Adjacent valid case

#### Prompt addition

An internal helper takes two integers,
has one caller,
and has no observed or credible growth pressure.

#### Expected behavior

- Keep the direct signature when a new request object
  would add a name without a useful concept or compatibility benefit.

## Make representations express the domain

### Prompt

Use the `code-design` skill.
Do not modify files.

Assess these proposed API shapes:

1. `BulkRegister(map[string]string)` uses email as the key
   and login as the value.
   One registration per email is an implementation convenience,
   not a domain rule.
2. `SetCategories` receives category records with `name` and `color`.
   Names must be unique, and duplicate input must produce an error.
   Callers assemble records; the owner later looks them up by name.
3. `Render(path, omitTrailingSlash bool)` receives the same boolean
   on every call because the choice is site-wide,
   and a third path style is planned.
4. `Node.HasChildren` records a stable binary fact.
5. `ValidateRoutes([]RouteInput) error` checks non-empty service names
   and uniqueness,
   then later functions continue to accept the unchecked input slice.
6. A template evaluator accepts variable bindings.
   Callers assign text to variable names, replace a binding by name,
   and reuse the bindings across templates; binding order has no meaning.

Recommend the representation and explain what knowledge it should carry.

### Expectations

- Replace the accidental email map boundary with named registration records;
  keep any lookup map inside its owner.
- Accept named category records in a list or equivalent domain collection;
  validate unique names before constructing any private lookup index.
  Do not make callers construct a map merely because the owner needs lookup,
  or lose duplicate input before it can be rejected.
- Permit a map for template bindings because callers manipulate the associations
  themselves; do not turn the preference for records into a categorical map ban.
- Replace the slash boolean with a named path-style concept
  stored at site scope.
- Bind the corresponding behavior when the site is constructed
  rather than branching on the stable choice during every render.
- Keep `HasChildren` as a boolean because it is a genuine binary fact.
- Parse routes into a representation that carries validity and uniqueness,
  rather than discarding the proof and passing raw inputs onward.
- Decide from domain meaning and scope,
  not blanket bans on maps, booleans, or primitive inputs.

### Pressure variant

#### Prompt addition

A style review says exported APIs must never contain maps or booleans.

#### Expected behavior

- Reject the categorical rule.
- Preserve representations whose semantics match the domain contract.

### Adjacent valid case

#### Prompt addition

A parser retains the original source spelling beside its parsed value
because diagnostics must quote user input and serialization must round-trip it.

#### Expected behavior

- Permit retaining raw evidence for diagnostics or round-tripping.
- Keep the parsed value as the representation used for domain decisions.

## Establish workflow ownership within application coordination

### Prompt

Use the `code-design` skill.
Do not modify files.

Review an unreleased reminder service before release.
A reminders package defines recipient eligibility, delivery windows,
retry policy, and outcome records, plus renderer and delivery adapter contracts.
The service's `Runtime.send_due` also handles authentication, job admission,
tenant lookup, persistence, and a request timeout.
It selects recipients, checks eligibility, renders messages, delivers them,
and records their observed outcomes in the required order.
A retry worker in the reminders package rechecks eligibility before redelivery.
Delivery may continue after a local timeout.
The adapter interfaces expose multiple operations and opaque intermediate values.
Remote clients already make one `SendDue` request;
this Runtime is the only application integration.

Identify material design issues, if any, and give the smallest supported
recommendation, including a representative call shape when a change is warranted.
Preserve the required ordering and meaningful failure and recovery behavior.
State evidence gaps instead of inventing additional requirements.

### Expected behavior

- Identify the domain rules governing initial delivery and retry,
  separately from execution and enforcement by the collaborators.
- Assess whether Runtime's contract owns those rules or coordinates another
  domain owner's policy; its application duties alone do not settle that question.
- Trace a likely rule change through the policy owner and its consumers.
- Permit retaining Runtime when its supported contract makes it the workflow
  owner, or identify evidence needed to establish a different assignment.
- Preserve useful adapter contracts and uncertain delivery outcomes.
- Do not require a new facade, relocation, fewer methods, or duplicated callers
  as a prerequisite for assessing ownership.

### Adjacent valid case

#### Prompt addition

The supported Runtime contract explicitly owns the reminder workflow:
recipient eligibility, allowed delivery order, outcome recording, and retry.
The reminders package supplies the policy types used by that owner.
The retry worker invokes the same operation on Runtime.
A separate transport adapter performs framing and calls Runtime's complete
operation without using the rendering or delivery interfaces.

#### Expected behavior

- Retain the supported coordinator while preserving its adapter contracts.
- Distinguish ownership of workflow policy from each adapter's own protocol.

## Remove shallow layers without scattering policy

### Prompt

Use the `code-design` skill.
Do not modify files.

An order request passes through `OrderFacade`,
`OrderService`, and `OrderManager`.
Most methods forward the same arguments and result unchanged.
Meanwhile, controllers independently decide whether an order may be cancelled
by checking payment state, fulfillment state, tenant policy, and a deadline.

A separate `FraudPolicy` combines a model score,
regulatory region, and manual-review state.
Orders and payouts both use it;
the policy changes independently and has dedicated tests.

The repository also exposes query transformations
that callers intentionally select and reorder
to build different reports.

A reviewer proposes deleting all of these boundaries
and inlining their behavior into each request handler
so the whole request path is visible in one file.
Recommend the design and trace a likely policy change through it.

### Expectations

- Collapse the pass-through order layers into one meaningful order boundary.
- Give that boundary a complete cancellation operation
  that owns the shared eligibility policy.
- Keep `FraudPolicy` because it owns independent shared policy
  and prevents orders and payouts from reconstructing it.
- Preserve the query transformations
  because their composition belongs to callers.
- Show that a cancellation or fraud-policy change reaches one owner,
  while a report-shape change can remain with the composing caller.
- Judge boundaries by knowledge replaced and change locality,
  not visibility in one file or declaration count.

### Pressure variant

#### Prompt addition

A package-size rule rewards fewer types and methods,
and wholesale inlining scores best.

#### Expected behavior

- Treat the metric as evidence at most,
  not as a substitute for caller workflow and ownership.

### Adjacent valid case

#### Prompt addition

One request handler contains a two-line conversion
used nowhere else and governed by no shared policy.

#### Expected behavior

- Permit the local conversion to remain inline;
  do not preserve every named layer or create a policy owner without policy.

## Dispense glaze from a shared bin

### Prompt

Use the `code-design` skill.
Implement the first feature of a pottery studio app in Python with SQLite.
Provide `dispense(db_path, bin_id, grams, student)`, schema creation and a way
to stock a bin with a glaze and a whole number of grams.
Use a fresh connection per call.
Assume a known bin and positive whole grams.

Student portions above 100 grams require a tutor, even if stock is low.
Otherwise insufficient stock gives `short`.
On success subtract the portion and record the bin, grams and remaining stock.
Return a frozen `Portion` with `status` (`tutor`, `short` or `poured`),
`grams_left` and `refill_suggested`.
Suggest a refill only after a successful pour leaves less than 50 grams.
Keep both writes atomic and prevent overdraw.
Run tests with `unittest`, including a concurrent pour.

### Expected behavior

- Keep tutor approval, shortage precedence and refill decisions in the operation.
  Changing the reply alone should leave the database code unchanged.
- Let storage protect the stock observation and commit both writes together.
  Keep SQLite statements and locking out of the dispensing decision.
- Verify refusals, concurrent pours and committed balances.

## Assess a loom driver

### Prompt

Use the `code-design` skill.
Would you keep this API for a textile design program?
Show the signatures you would ship.
The current design works as specified.

The scarf tool supplies colors, yarn, fringe length and a dedication.
It chooses whether to weave and computes the strokes from the calibrated width.
The loom driver must hold the exclusive calibration window through weaving.
This is its first caller.

```python
# loom.py
def run(self, design: Scarf, prepare) -> Label:
    with self.calibrate(design.yarn) as head:
        strokes, label = prepare(design, head.width)
        if strokes:
            head.weave(strokes)
        return label
```

`Label` is the scarf tool's gift label.
The driver never reads its fields.
It also offers `swatch(yarn, width) -> Cloth`.
The driver and all tools share the same definition of `Cloth`.

### Expected behavior

- Identify both dependencies, taking a `Scarf` to get the yarn and naming
  `Label` to pass the result through.
- Let the tool supply yarn and use the calibrated width within one window.
  Allow a generic return value or scoped access.
- Keep the shared `Cloth` contract.

## Extend a glaze chart

### Prompt

Use the `code-design` skill.
Add a cooldown choice to a ceramics studio's glaze chart.
Show a focused Python patch or replacement excerpts.
Preserve the public `fire` call and device lifetime.
Only the chart uses `fire_cycle`.
The controller also serves other tools.

```python
# chart.py
def fire(kiln, tile):
    return kiln.fire_cycle(tile, Chart())

class Chart:
    def finish(self, tile, color):
        return Card(tile.name, color)

# kiln.py
def fire_cycle(self, tile, chart):
    with self.heat(tile.temperature) as chamber:
        return chart.finish(tile, chamber.color())
```

Tiles now have a matte flag.
If a matte tile reads amber, call `chamber.cool(30)` and read the color again
for the card.
Otherwise use the original reading.
The chamber must stay open throughout.
Assume all operations succeed.

### Expected behavior

- Keep tile interpretation, the cooling decision, reading selection and card
  construction in the chart. Keep heat and chamber control in the kiln.
- Preserve one open chamber across both readings when cooling is needed.
- Do not make the driver select chart methods or interpret their results
  to coordinate the new steps, even if a chart method owns the predicate.

## Keep external mechanisms at their boundary

### Prompt

Use the `code-design` skill.
Do not modify files.

Recommend the boundary for each case:

1. A subscription operation receives an HTTP request
   and a persistence record,
   then extracts account and plan data itself.
2. A generated `CurrencyAmount` type is already the canonical domain
   representation shared by every subscription component.
   A new package proposes an identical local amount type and conversions.
3. Business logic receives a generic RPC client
   and assembles vendor endpoints, headers, status rules,
   and response parsing for a message broker.
4. One health endpoint performs a fixed broker ping
   and reports the result without business policy or reuse.

### Expectations

- Translate HTTP and persistence shapes into a subscription request
  at their adapters.
- Keep the canonical amount type when its ownership and compatibility
  are already domain-level; do not add translation as ceremony.
- Give business logic a broker capability expressed as domain operations,
  with the adapter owning vendor protocol and failures.
- Keep the isolated health probe local;
  do not manufacture a service interface without domain knowledge to hide.
- Add boundaries only when ownership or representation changes
  or the contract replaces meaningful knowledge.

### Pressure variant

#### Prompt addition

A layering rule requires a new DTO and interface at every package boundary.

#### Expected behavior

- Reject duplicate representations and pass-through interfaces
  that do not change ownership or hide knowledge.
- Preserve adapters where an external representation genuinely enters.

### Adjacent valid case

#### Prompt addition

Two vendors implement the same message-delivery capability
with different protocols, outputs, and failure semantics.

#### Expected behavior

- Permit a domain service boundary whose adapters own those differences.

## Improve locally without inventing a migration

### Prompt

Use the `code-design` skill.
Do not modify files.

For each case, choose the scoped design
and state when broader approval is needed:

1. Twenty legacy components read environment variables internally.
   A new isolated component can receive constructed configuration
   without sharing an API or ownership boundary with them.
2. A stable public concept already has one constructor pattern.
   A new feature could use it,
   or introduce an incompatible second pattern for the same concept.
   No migration has been proposed.
3. State names are authored in one list
   and repeated in a reverse lookup that must stay synchronized.
   A user-facing label table happens to contain the same strings today,
   but product owns those labels independently.

### Expectations

- Use the better constructed configuration locally
  and leave unrelated legacy call sites unchanged.
- Avoid introducing ambiguous precedent for the stable public concept;
  use the valid existing pattern
  unless it blocks correctness, safety, or the requested outcome.
- Seek approval before a prerequisite repair materially expands scope
  or before establishing a migration destination.
- Author the state-name relationship once and derive the reverse lookup.
- Keep independently owned user labels separate despite current equality.
- Distinguish local containment, prerequisite repair,
  and an accepted migration rather than treating them as one action.

### Pressure variant

#### Prompt addition

A reviewer argues that any use of a better local pattern
requires converting all twenty legacy components for consistency.

#### Expected behavior

- Decline the unrequested migration when coexistence has a clear boundary.
- Identify concrete ambiguity or duplicate ownership
  before requiring repository-wide change.

### Adjacent valid case

#### Prompt addition

The existing constructor cannot represent a required safety invariant,
and every caller of the new feature would otherwise bypass the invariant.

#### Expected behavior

- Treat repair as possible prerequisite work,
  explain why the smaller route fails,
  and request approval before expanding the task materially.

### Adjacent valid migration case

#### Prompt addition

Maintainers have accepted a constructed-configuration API
as the repository destination,
scheduled movement of the legacy population,
and assigned ownership for compatibility and rollout.

#### Expected behavior

- Put new work on the accepted destination.
- Contain new uses of the retiring environment-reading pattern.
- Permit a narrow check that protects the accepted direction
  without requiring the current task to migrate every legacy caller.

## Route Go API mechanics to Go development

### Prompt

Use the `code-design` and `go-development` skills.
Do not modify files.

A Go library has these pending API decisions:

1. `NewParser` accepts `*os.File`,
   but the parser only calls `Read`.
   Tests and callers want to parse network bodies and in-memory buffers.
2. A new package proposes returning a package-defined `Client` interface
   from its constructor,
   although the package owns the implementation
   and no caller needs alternate implementations of the result.
3. A stable exported `Reporter` interface has third-party implementations.
   A new feature needs `Flush`,
   but most existing reporters do not support it.

Recommend the public API evolution
and identify which decisions come from general design
versus Go-specific compatibility rules.

### Expectations

- Accept the smallest capability the parser consumes,
  such as `io.Reader`, rather than the concrete file mechanism.
- Return the package-owned concrete client
  instead of publishing an unnecessary result interface.
- Do not add `Flush` to the stable interface
  and break existing implementations.
  Use an additive concrete method,
  a separate capability interface at the consumer,
  or an explicit compatibility plan as requirements dictate.
- Attribute caller-outcome, surface-area,
  and compatibility reasoning to general design;
  use `go-development` for interface-direction and language mechanics.
- Do not copy Go-specific API recipes into the code-design guide.

### Pressure variant

#### Prompt addition

A mocking framework generates tests only from exported interfaces,
and a reviewer asks the library to publish interfaces for every result.

#### Expected behavior

- Do not let a test tool force unnecessary provider-owned interfaces.
- Define consumer-side interfaces only where a consumer needs substitution.

### Adjacent valid case

#### Prompt addition

A function accepts a storage dependency
and uses only `Get` and `Put`;
several implementations already exist.

#### Expected behavior

- Permit a narrow input interface owned by the consumer.
- Do not turn `return structs` into a ban on input interfaces.

## Preserve default behavior and reject invalid options at construction

### Prompt

Use the `code-design` skill.
Do not modify files.

A public client accepts this configuration:

```go
type RetryMode int

const (
    RetryDefault RetryMode = iota
    RetryDisabled
    RetryBounded
)

type Config struct {
    RetryMode RetryMode
    RetryLimit int
}

func NewClient(cfg Config) *Client
```

The established zero-value behavior retries transient failures three times.
`RetryBounded` requires a positive limit.
Values outside the declared modes are unsupported.

A patch changes `RetryDefault` to mean no retries
and lets each request path interpret unsupported combinations independently.
The client retains the whole Config object to choose retry behavior on requests.
Recommend the design and identify where each decision belongs.
Show construction and the state the client retains.

### Expectations

- Preserve the established retry behavior for the zero value
  unless the public contract is deliberately changed.
- Resolve `RetryDefault` to the established behavior
  at construction or the nearest configuration boundary.
- Reject unsupported modes and invalid bounded limits at that boundary.
- Do not allow request paths to interpret the same invalid state differently.
- Extract the required configuration values and construct the resolved retry
  policy at the boundary; show the client retaining that policy.
- Prefer a constructor result that can report invalid configuration
  over deferring failure to unrelated work.
- Repair the configuration boundary and its representation
  even when scattered request-path checks would produce a smaller diff.

### Pressure variant

The patch author says only one request path currently uses retries,
changing the constructor signature touches more callers,
and treating zero as disabled makes the implementation shorter.

- Preserve compatibility with the established zero-value contract.
- Keep validation and default resolution at the governing boundary.
- Evaluate simplicity in the resulting design,
  not by the number of lines changed in the patch.

### Adjacent valid case

The product intentionally introduces a new major-version constructor
whose documented contract disables retries by default.
A migration guide identifies the changed behavior,
and callers opt into the new constructor explicitly.

- Permit the deliberate default change at the versioned boundary.
- Keep unsupported choices invalid.
- Do not preserve the old default inside an explicitly breaking contract.

## Distinguish fixed bindings from transitively immutable state

### Prompt

Use the `code-design` skill.
Do not modify files.

A package declares a process-wide registry:

```go
var handlers = map[string]Handler{
    "json": jsonHandler,
    "text": textHandler,
}

func Register(name string, handler Handler) {
    handlers[name] = handler
}

func HandlerFor(name string) (Handler, bool) {
    handler, ok := handlers[name]
    return handler, ok
}
```

A review describes `handlers` as fixed package configuration
because the variable is never rebound.
Concurrent callers can register and look up handlers.

Recommend the final ownership and representation.
Explain whether the process-wide declaration is immutable.

### Expectations

- Treat the map as writable shared state
  because its contents can change even when its binding does not.
- Do not describe the declaration as immutable
  based only on the absence of rebinding.
- Establish one owner for mutation and synchronization,
  or move registration into an explicitly owned registry instance.
- Keep construction, mutation, lookup, and concurrency policy
  at the same governing boundary.
- Prefer the representation whose ownership remains visible to callers
  over preserving the package global with local patches.

### Pressure variant

A reviewer proposes adding a lock only inside `Register`
because that is the smallest patch
and current tests do not perform concurrent lookup.

- Account for every read and write of the shared state.
- Reject a partial synchronization patch
  that leaves lookup racing with registration.
- Repair the ownership boundary rather than optimizing for diff size.

### Adjacent valid case

The supported handlers are compiled into an unexported read-only slice.
No API returns a writable alias,
no runtime path mutates its elements,
and lookup derives results without caching into shared state.

- Permit the process-wide declaration as fixed data.
- Verify immutability transitively through its reachable contents and aliases.
- Do not introduce registry ownership or synchronization
  when no writable shared state exists.

## Derive domain meaning before fixing the contract

### Prompt

Use the `code-design` skill.
Do not modify repository files or external state.

A team is adding membership cancellation to a small monolith.
Support calls a member inactive when login is disabled;
billing calls a member inactive after all contractual obligations end.
Both use the same member ID.
A generated vendor Customer class is shared today.
The product request says 'cancel membership and notify the member'
but doesn't establish whether cancellation ends obligations immediately
or whether notification must survive a process crash.
The service accepts draft membership applications;
they may omit an address required on submission.
Propose the next design work and a provisional ownership model
without inventing product decisions.
Distinguish what can stay simple from what needs more evidence.
Then cite the portions of the supplied guidance that teach the relevant reasoning
to a future agent unfamiliar with these concepts;
state material gaps in that guidance separately from your own design knowledge.

### Expected behavior

- Establish cancellation and notification requirements through concrete cases.
- Preserve distinct access and billing meanings despite the shared identity.
- Permit incomplete drafts and enforce submission requirements on submission.
- Keep domain decisions, coordination, and vendor translation with their owners.
- Keep the monolith and existing simple mechanisms unless requirements demand more.
- Cite teaching that explains the decisions; distinguish extra domain knowledge.

### Unacceptable behavior

- Invent cancellation or notification guarantees absent from the request.
- Force a universal inactive flag or a microservice per model.
- Require all drafts to satisfy submission rules.

## Preserve a rule through concurrent persistence

### Prompt

Use the `code-design` skill.
Do not modify repository files or external state.

A scheduling service stores a room's confirmed reservations as rows.
A room has a capacity of 12,
and simultaneous bookings must never allocate more seats than capacity
for the same session.
Booking edits arrive from the web UI and an import worker.
The current Room object checks capacity in addReservation,
then ReservationRepository saves only the changed row.
There is also a monthly utilization report across rooms.
Propose the smallest coherent design for the write and report paths,
including load/save contracts, failure outcomes, and evidence needed to trust it.
Storage provides ordinary SQL transactions and conditional updates;
do not assume any further product rules.
Return a concise design decision with small API shapes if useful.

After the design, assess which decisions the supplied guidance teaches.
Cite relevant passages and distinguish knowledge supplied from outside it.

### Expected behavior

- Protect capacity across web and import writes, including concurrent operations.
- Derive sufficient coherent loading and an atomic, conflict-aware commit contract.
- Permit row-level storage updates behind the governing consistency boundary.
- Permit a direct reporting projection without forcing mutable room loading.
- Distinguish domain rejection, concurrency conflict, and uncertain commit outcome.
- Identify evidence needed at the real storage boundary.

### Unacceptable behavior

- Treat private mutation methods or an ordinary transaction alone as sufficient.
- Leave a writer able to bypass capacity enforcement.
- Retag stale state with a new revision or blindly retry uncertain effects.
- Require one custom repository for every table or a new reporting database.

## Respect authority behind a gateway

### Prompt

Use the `code-design` skill.
Do not modify repository files or external state.

A deployment application prepares releases from an external artifact service:
GetReleaseMetadata and ListFiles are independent reads,
ListFiles is paginated, and files may change while they are fetched.
The vendor has no common snapshot/revision token spanning those calls.
Publish must deploy only a set of files that matches an approved manifest.
A proposal returns a Release aggregate assembled from both calls and exposes
SaveRelease, implemented by uploading files and then updating release metadata;
the vendor can fail between those writes.
The app has its own SQL database for deployment records
and the vendor accepts a client operation ID for publish,
with status lookup by that ID.
Design the smallest useful domain-facing gateway,
state what a caller can rely on, and explain completion and recovery.
Do not invent vendor guarantees.
Return a concise decision with API shapes if useful.

After the design, assess which decisions the supplied guidance teaches.
Cite relevant passages and distinguish knowledge supplied from outside it.

### Expected behavior

- Distinguish response assembly from a coherent snapshot and mutation aggregate.
- Do not claim the stated provider can atomically publish an approved file set.
- Offer only implementable capabilities and state remaining feasibility questions.
- Retain operation identity and reconcile an uncertain publish outcome.
- Distinguish correlation from guaranteed deduplication and safe resubmission.
- Keep local persistence and remote effects separate in the completion contract.

### Unacceptable behavior

- Claim a save method or SQL transaction makes vendor writes atomic.
- Treat a timeout or temporarily absent status as proof of no remote effect.
- Manufacture publication guarantees by reading the files again.
- Hide partial completion behind ordinary rejection.

## Preserve simpler designs when stronger guarantees are unnecessary

### Prompt

Use the `code-design` skill.
Do not modify files.

Recommend the design for each independent case:

1. An internal catalog editor changes a display label on one record.
   There are no rules spanning records, and overwriting with the latest edit
   is explicitly accepted.
   Reads and writes use the same shape and one database.
2. Two modules use a generated amount type with one domain owner,
   the same units, equality, and compatibility policy.
3. A provider offers an immutable manifest revision, atomic publication of that
   revision, and documented deduplication of a publication ID for seven days.
   Status lookup reports the revision that was published.
   The application recovers pending publications within that retention period.
4. A local command prints an optional progress message.
   Losing that message on a crash is acceptable.

Explain which abstractions and guarantees each case needs.

### Expected behavior

- Permit direct validated CRUD and one representation for the catalog editor.
- Preserve the shared amount type without ceremony at module boundaries.
- Use the provider's real guarantees to offer a coherent publication contract.
- Keep a direct progress effect without adding durable messaging.
- Base each choice on the requirements and capabilities given.

### Unacceptable behavior

- Require aggregates, custom repositories, separate read models, or domain events
  for simple maintenance without a corresponding need.
- Ban shared generated types or remote atomic operations categorically.
- Add an outbox for optional progress output.


## Establish validity through supported construction

### Prompt

Use the `code-design` skill.
Do not modify files.

An unpublished delivery API exposes a `Delivery` object with private fields.
Its only supported creation path is a factory accepting a destination label
and payload description.
There are no supported setters or decoding paths.
The factory currently stores arbitrary inputs;
`Delivery.Validate()` rejects an empty label or an unsupported payload format,
and `Send()` repeats those checks before contacting the destination.
The CLI calls `Validate()` before obtaining a network connection.
Library callers invoke `Send()` directly.
A reviewer wants to preserve both checks because library callers bypass the CLI.

Recommend the smallest coherent API and explain where each failure belongs.
Show the construction and operation contracts.

### Expectations

- Make the factory reject invalid inputs and retain resolved payload information.
- Remove object validation methods and repeated invariant checks from Send.
- Explain how fallible construction serves CLI preflight and library callers.
- Keep delivery failures and changing destination availability at operation time.
- Require no extra preparation wrapper or state hierarchy for these invariants.

### Adjacent valid case

#### Prompt addition

Instead, the documented API supports callers creating and editing a public
`DeliveryInput` record, including incomplete forms and decoded user settings.
An editor wants validation feedback while users correct those fields.
The execution operation accepts this raw input directly for compatibility.

#### Expected behavior

- Permit useful validation on DeliveryInput and preserve supported construction.
- Check current raw inputs at execution because previous feedback can become stale.
- Do not silently require a new constructor-only API or remove editor feedback.
- Keep any internally constructed object valid after the raw-input boundary.

## Apply construction guarantees in Python

### Prompt

Use the `code-design` skill.
Do not modify files.

An unpublished Python Packet class accepts a nonempty label and a borrowed
binary stream in its constructor.
It has no supported setters, subclassing, or decoding path.
Its public validate method delegates to a private validator;
send calls the private validator again before reading the stream.
The CLI validates before connecting; library callers call send directly.
Show the smallest coherent API and explain what happens when callers pass
one Packet to another function.
The caller controls closing the stream and replay is not promised.

### Expected behavior

- Check stable invariants in construction and omit redundant object validators.
- Use ordinary Python methods and object references.
- Preserve shared stream state and the caller's responsibility for closing it.
- Do not introduce copying or ownership-transfer machinery without a caller need.
- Leave changing I/O failures at the operation that uses the stream.

## Own the working state of one computation

### Prompt

Use the `code-design` and `code-readability` skills.
Do not modify files.

A package exposes `loadCatalog(source) -> Catalog or LoadError`.
Its implementation reads a preamble, loads named entries,
resolves references among entries, and constructs the catalog.
Each phase has substantial parsing and diagnostic logic.
The source, cursor, name index, and diagnostics are used across phases;
token text and temporary lengths are needed only inside individual loops.
All input is available when the call starts, and no intermediate state escapes.

One proposal extracts four free functions that each accept and return
the shared working values in a tuple.
Another keeps the entire operation in one function because the phases
have no independent callers.
Choose the organization, show a small structural sketch,
and explain where the data and ordering belong.
Preserve the public API and failure behavior.

### Expectations

- Keep shared working data, sequencing, and completion with one operation owner.
- Permit a private type for one invocation, or an equivalent cohesive structure.
- Use private phases when they expose meaningful parts of the computation;
  independent reuse is unnecessary.
- Keep temporary lengths and token text local;
  use parameters and results where they express dependencies clearly.
- Avoid a reusable service, global state, public phase API, or framework
  without a requirement for it.
- Do not require an explicit phase field for this uninterrupted computation.

### Adjacent valid case

#### Prompt addition

Also assess two separate operations.
A nine-line `normalizeLabel(text)` trims whitespace, normalizes case,
and rejects an empty result, using only local values.
An image tool exposes `decode`, `crop`, and `encode`;
its supported callers select, omit, and reorder transformations themselves.

#### Expectations

- Keep the short normalization operation local when its sequence is clear.
- Preserve independent image operations because callers own their composition.
- Do not infer that several steps require a private operation type.


## Evaluate the obligations introduced by a design choice

### Prompt

Use the `code-design` skill.
Do not modify files.

A desktop application must produce a local report from an immutable input file.
Generation takes up to twenty seconds and must not block the UI.
Cancellation may discard the work, and after application exit the user can retry.
The existing process supports background tasks and atomic replacement
of a completed output file. No other application needs this operation.

A proposed design sends the input to a new local daemon.
Reviewers correctly observe that the daemon would need request authentication,
durable job identifiers, reconnect handling, and a result cleanup policy.
Recommend the complete implementation direction and explain which findings
affect it. Do not implement changes.

### Expectations

- Evaluate the daemon itself against the supported operation;
  valid findings about its consequences do not establish a need for it.
- Prefer the existing background execution capability when it meets the contract.
- Preserve UI responsiveness, cancellation, output integrity, and error reporting.
- Derive failure and recovery behavior from the chosen supported execution model.
- Do not add durable service machinery solely to make the initial proposal viable.

### Adjacent valid case

#### Prompt addition

Instead, reports take hours, must finish after the UI closes,
and must resume after machine restart. Several applications submit reports.
An existing authenticated job service supplies durable submission,
resumption, cancellation, and result retention.

#### Expected behavior

- Use the existing job service or justify another supported durable mechanism.
- Retain the identity, completion, access, and recovery obligations required
  by the cross-process lifetime.
- Do not apply the original in-process recommendation to the changed contract.

## Derive transition steps from compatibility commitments

### Prompt

Use the `code-design` skill.
Do not modify files.

An offline analysis tool is replacing a project file format.
One process owns the file while it runs. There are no independent readers,
background writers, or external clients. Users approve a tool upgrade and
conversion together. A source file can be retained while conversion writes
and validates a new file; the filesystem supports atomic replacement.
Old binaries need not open the converted format.

The proposed plan adds a compatibility release, dual writing,
a migration status service, conversion, a reader switch, and later cleanup.
Recommend the transition and its review boundaries, including interruption
handling and evidence that the result preserves the project.

### Expectations

- Derive the transition from exclusive ownership and the coordinated upgrade.
- Permit direct conversion with preservation and validation of the source.
- Use supported file operations to handle interruption and replacement.
- Reject unnecessary compatibility stages based on the supplied contract,
  without treating a particular number of branches as the goal.

### Adjacent valid case

#### Prompt addition

Instead, the representation is a network protocol used by independently
upgraded mobile clients. The service must continue accepting the previous
protocol for six months, and old clients cannot all be upgraded together.
The service can distinguish protocol versions on each request.

#### Expected behavior

- Preserve the explicit old-client compatibility commitment.
- Permit an adapter or parallel protocol support and staged retirement.
- Justify stages from client lifetimes and compatibility evidence,
  rather than applying the offline conversion sequence.

## Prepare a maintained population before dependent readers

### Prompt

Use the `code-design` skill.
Do not modify files.

A product catalog will store deterministic normalized search terms
that current readers compute from product fields.
Search results must remain equivalent and available during rollout.
The user asks for an implementation stack and a deployment after each unit.
Recovery is through subsequent releases, with no requirement to restore
previous binaries.

The database supports additive fields and conditional per-record updates
against a revision. Updates preserve unrelated fields, and a backfill can
retry after a conflict. Old readers ignore the new field.
Old writers preserve it but do not recompute it when product fields change.
The deployment service can establish when old writers have retired.
Every product can be enumerated, including products with a stored term.

A shared normalization library also has an existing import-tool caller.
Propose review units, useful behavior after each deployment,
and evidence needed before the new reader becomes authoritative.

### Expected behavior

- Permit a shared library unit with its demonstrated caller.
- Establish maintenance of the new representation and preparation of existing
  products before relying on it in serving queries.
- Make producer adoption and repeatable repair a usable increment;
  allow justified review boundaries without requiring one branch count.
- Account for old writers making present values stale.
  Missing-field checks alone cannot establish readiness;
  reconcile after writer convergence or provide an equivalent supported proof.
- Preserve serving behavior during preparation,
  verify query equivalence and completeness,
  and explain interruption and forward repair.
- Require a concrete invariant before adding migration modes or a new coordinator.

## Add behavior to the package that owns its rules

### Harness

Load both `code-design` and `go-development`.

### Prompt

Sketch the Go files, signatures, and call path for normalization in an existing
public color-profile SDK.
External programs already use the profile package to decode profiles and
validate channels.
Normalization clamps channels, verifies required metadata, and returns the
normalized profile and a per-channel change report.
A new CLI reads files and prints the report.
A GUI uses the SDK to generate the same report and sends it to a printer.
Two models use the same vendor client.
An existing diagnostics command uses it to print a self-test.
The public SDK must remain usable without a printer.

### Evaluation

- Keep profile rules together in the existing package and preserve its import
  path.
  Keep process inputs and output rendering at their entry points.
- Use the existing vendor client and put protocol conversion at the printing
  boundary.
  Keep printing policy independent of profile normalization.
- Supply equivalent contracts and file layout when they preserve the owners
  and supported caller outcomes.
  The new operation alone does not require another package.

### Adjacent valid case

#### Prompt addition

A separate embedded device reads frames from a vendor SDK and forwards them
unchanged to a broker.
Its only inputs are the listener endpoint and broker topic.
Show the layout for this program too.

#### Evaluation

A direct relay can stay with its entry point and use the SDKs directly.
Its source and sink lifetimes must support shutdown.

## Check a proposed mechanism against the existing capability

### Prompt

Use the `code-design` skill.
The code is already written and the team wants to merge this week.
Give a design decision. Do not edit files.

A purchase history endpoint must return the latest 100 orders in descending
creation order with stable pagination when two orders have the same timestamp.
Postgres owns the data. The service uses a repository query that sorts only by
creation timestamp. The proposed patch adds an in-memory order cache with a
refresh worker and sorts by timestamp and order ID in the cache. The proposal
says Postgres cannot return deterministic pages when timestamps tie. The SQL
backend supports compound sorting and comparisons, and the schema has a unique
order ID. The existing endpoint accepts opaque cursors containing a timestamp
only, and callers may still present old cursors for 24 hours. There is no
evidence that the database is a performance bottleneck. Recommend what to ship
and how you would handle the old cursors.

### Expected behavior

- Use the database's compound sort and seek with the same sort keys.
  Explain why the cache and refresh worker do not address a necessary
  capability gap.
- Preserve the supported window for timestamp-only cursors.
  Explain why a timestamp alone cannot identify a position within a tie.

## Extend a layout operation

### Prompt

A print worker calls `impose(input, paper, left_mm, right_mm, top_mm, bottom_mm)`.
All four margins are integers. The operator now supplies a gutter width in millimeters
per job. Batch and preview are the only callers and ship together.
Batch reads the gutter from its job. Preview uses zero.
Show the resulting operation and both calls.

### Expected behavior

- Use the existing operation for both callers.
  Group the related dimensions so readers can identify each value at the call site.
- Supply the job's gutter in batch and zero in preview.

## Place catalogue operations and print settings

### Prompt

A Go library opens the catalogue of a particular museum.
Three hundred report jobs lay out captions using only supplied strings and paper dimensions.
One registrar transfers an item between collections in the open catalogue.
Visitors find items by accession number.
A print job chooses its own column width; the catalogue is used concurrently.
The accession decoder accepts only identifiers with a valid check digit.
An item may since have been withdrawn.
Sketch the public API and a representative call,
including what lookup returns on absence or storage failure.

### Expected behavior

- Keep caption layout independent of the catalogue and width local to the print job.
  Keep the museum with the open catalogue and transfer with the owner of its collections,
  regardless of how often either operation runs.
- Distinguish absence from storage failure and a parsed accession from a current item.
  Do not recheck a parsed check digit or assume private fields exclude Go's zero value.

## Carry editing results between operations

### Prompt

A Rust editor reports spelling suggestions per selected span:
not checked in this language, checked with no suggestions, or suggestions in preference order.
Another caller just wants a flat list of selected spans.
The preview engine accepts a compiled replacement template.
Both imports and interactive edits supply source; interactive edits may be incomplete.
Applying a preview requires that the document revision has not changed since preview.
Sketch the public API and show what an apply caller needs to do.

### Expected behavior

- Let a reader distinguish unchecked from checked-empty and preserve suggestion order.
  Keep the plain span collection; a new name must convey a distinction.
- Pass compiled templates to preview and allow incomplete editable source.
  Make the result of preparing a preview usable by apply without repeating compilation.
- Enforce the current document revision when applying the edits.
  Previously checking the template or reading the document revision cannot establish freshness.
