# PDM Initial Document Type Catalog

## Purpose

This catalog explains the intended semantic role of every document type registered in the PDM Core v0.1 initial registry.

The machine-readable contract remains `registry/document-types.yml`. This catalog provides the human-readable rationale needed to classify information consistently without inferring meaning from folders or filenames.

A document belongs to a type because of the role its information plays in the project, not because a source file resembles an example below.

## `provisional.unknown`

### Rationale

PDM preserves information before interpretation. A newly discovered document must not be deleted, ignored, or forced into the nearest known type merely because classification is uncertain.

### Purpose

Retain a document as part of the reviewable Project Documentation surface while its correct registered type is unresolved.

### Non-purpose

- It is not a permanent miscellaneous category.
- It is not a way to bypass type requirements.
- It does not make uncertain relations authoritative.

### Examples

- A legacy design document whose current role could be either specification or architecture decision.
- A newly encountered recurring document family awaiting shared PDM review.

## `specification.core`

### Rationale

Projects need an authoritative place for current behavioral rules and semantic invariants that implementation, tests, operations, and planning can depend on.

### Purpose

Define normative project behavior, domain rules, system semantics, responsibility boundaries, or externally observable requirements.

### Non-purpose

- It is not a task list or implementation plan.
- It is not a record of why one historical choice was made when the decision itself is the primary information.
- It is not a runbook for executing operational procedures.

### Examples

- Assignment lifecycle and invalid-transition rules.
- Payment-state separation and settlement invariants.
- Authentication and authorization boundaries.

## `architecture.decision`

### Rationale

Some project knowledge is authoritative because a choice was made under explicit context and tradeoffs. Replacing that history with only the resulting specification loses the rationale required to revisit the choice safely.

### Purpose

Record a material technical or architectural decision, the context that required it, and its consequences.

### Non-purpose

- It is not the complete current system specification.
- It is not a brainstorming note containing undecided alternatives.
- It is not a task plan for implementing the decision.

### Examples

- Choosing a single canonical payment adapter interface over provider-specific application flows.
- Selecting append-only audit evidence instead of destructive history edits.

## `planning.roadmap`

### Rationale

Long-term direction needs a stable project-level representation distinct from immediate execution plans and candidate backlog items.

### Purpose

Describe major direction, horizons, sequencing, milestones, and strategic dependencies.

### Non-purpose

- It does not prescribe detailed implementation steps.
- It does not guarantee that every candidate initiative will ship.
- It is not a release-specific checklist.

### Examples

- A product roadmap covering MVP, operational hardening, and multi-facility expansion horizons.
- A platform roadmap sequencing validator, Orchestrate integration, and automated repair capabilities.

## `planning.milestone`

### Rationale

Projects need measurable checkpoints that can be completed independently of the broader roadmap and that remain more stable than an ad-hoc task list.

### Purpose

Define a bounded checkpoint with an objective, completion criteria, dependencies, and current lifecycle state.

### Non-purpose

- It is not a broad direction statement.
- It is not a detailed implementation procedure.
- It is not a collection of unrelated candidate tasks.

### Examples

- "Production readiness review completed with all release gates satisfied."
- "PDM Core v0.1 specification-ready."

## `planning.plan`

### Rationale

A bounded objective often requires an explicit execution sequence, assumptions, and completion condition that should not be mixed into normative specifications.

### Purpose

Describe how a defined objective will be achieved, including scope, steps, dependencies, and completion criteria.

### Non-purpose

- It is not the authoritative statement of product behavior.
- It is not a permanent record of all future work.
- It is not an operational recovery procedure intended for repeated use.

### Examples

- A migration plan for replacing one persistence model with another.
- A rollout plan for introducing a new authentication mechanism.

## `planning.release-plan`

### Rationale

A release combines scope, sequencing, verification gates, rollback expectations, and a terminal completion decision. These concerns need a release-specific planning boundary.

### Purpose

Define what is included in a release, the order of release actions, acceptance gates, rollback behavior, and completion conditions.

### Non-purpose

- It is not a long-term roadmap.
- It is not a reusable deployment runbook.
- It is not the canonical source of the product behaviors being released.

### Examples

- A production release plan for an MVP including staging acceptance, deployment, smoke checks, and rollback gates.
- A versioned library release plan covering compatibility checks and publication sequence.

## `planning.backlog`

### Rationale

Candidate work must remain visible without being mistaken for committed scope. A living backlog also requires item identity and lifecycle independent of the Backlog document itself.

### Purpose

Maintain individually addressable candidate work items and track their acceptance, scheduling, promotion, completion, rejection, or archival.

### Non-purpose

- Inclusion does not guarantee implementation.
- Backlog item lifecycle must not be used as the Backlog document lifecycle.
- It is not a substitute for the target Plan, Milestone, or Release Plan after promotion.

### Examples

- Audit findings awaiting prioritization.
- Candidate feature work that may later be promoted into a release plan.
- Technical debt items requiring explicit disposition.

## `operations.runbook`

### Rationale

Repeatable operational actions require precise preconditions, procedure, verification, and recovery behavior. Mixing those instructions into design documentation makes both maintenance and incident response less reliable.

### Purpose

Provide an executable human/agent procedure for a repeatable operational activity, including verification and recovery.

### Non-purpose

- It is not a one-time implementation plan.
- It is not the product specification that defines why the operation exists.
- It is not a raw command transcript or machine-specific shell history.

### Examples

- Deployment and rollback procedure.
- Database backup and restore procedure.
- Incident recovery procedure for a known failure mode.

## `quality.test-plan`

### Rationale

Validation intent must be explicit and traceable to the behaviors it verifies rather than existing only as implementation-specific test code or transient QA notes.

### Purpose

Define validation scope, preconditions, cases, required evidence, and acceptance criteria for project behavior or release readiness.

### Non-purpose

- It is not the test implementation itself.
- It is not a dated test execution report.
- It is not a product specification; it validates specifications and other authoritative behavior.

### Examples

- Browser acceptance coverage across worker, facility, and admin roles.
- Security test plan for permission-denied and 2FA flows.
- Release acceptance matrix linking required scenarios to evidence.

## Classification guidance

When several types appear plausible, classify by the primary question the information answers:

| Question | Type |
| --- | --- |
| What must the project/system do or mean? | `specification.core` |
| Why was this technical choice made? | `architecture.decision` |
| Where are we going over multiple horizons? | `planning.roadmap` |
| What measurable checkpoint defines progress? | `planning.milestone` |
| How will we achieve this bounded objective? | `planning.plan` |
| What exactly will this release do, verify, and roll back? | `planning.release-plan` |
| What candidate work exists and what is its disposition? | `planning.backlog` |
| How do we repeatedly operate or recover this system? | `operations.runbook` |
| How do we verify behavior or acceptance? | `quality.test-plan` |
| We know it belongs in Project Documentation but cannot classify it safely yet. | `provisional.unknown` |

If one source answers multiple primary questions, Migration SHOULD reconstruct it into multiple documents instead of forcing the whole source into one type.
