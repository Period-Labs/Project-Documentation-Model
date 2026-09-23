# PDM Initial Document Type Catalog

## Purpose

This catalog explains the intended semantic role of every document type registered in the PDM Core v0.1 initial registry.

The machine-readable contract remains `registry/document-types.yml`. This catalog provides the human-readable rationale needed to classify information consistently without inferring meaning from folders or filenames.

A document belongs to a type because of the role its information plays in the project, not because a source file resembles an example below.

## `provisional.unknown`

### Rationale
PDM preserves information before interpretation.
### Purpose
Retain a document while its correct registered type is unresolved.
### Non-purpose
- It is not a permanent miscellaneous category.

## `design.dialogue`

### Rationale
Design reasoning must remain reviewable without making exploratory statements authoritative.
### Purpose
Preserve a bounded design exploration, including competing proposals, contradictions, unresolved questions, outcomes and the path by which accepted meaning was canonicalized.
### Non-purpose
- It is not a canonical specification, raw conversation log or execution plan.
- Accepted normative outcomes must be extracted into the appropriate authoritative DocumentType.

See `spec/document-types/design-dialogue.md` for the complete contract.

## `specification.core`

### Rationale
Projects need an authoritative place for current behavioral rules and semantic invariants.
### Purpose
Define normative project behavior, domain rules, system semantics, responsibility boundaries, or externally observable requirements.
### Non-purpose
- It is not a task list or implementation plan.

## `architecture.decision`

### Rationale
Material choices need their context and tradeoffs preserved.
### Purpose
Record a material technical or architectural decision, the context that required it, and its consequences.

## `planning.roadmap`

### Rationale
Long-term direction needs a stable project-level representation distinct from immediate execution plans.
### Purpose
Describe major direction, horizons, sequencing, milestones, and strategic dependencies.

## `planning.milestone`

### Rationale
Projects need measurable checkpoints that can be completed independently of the broader roadmap.
### Purpose
Define a bounded checkpoint with an objective, completion criteria, dependencies, and current lifecycle state.

## `planning.plan`

### Rationale
A bounded objective often requires an explicit execution sequence separate from normative specifications.
### Purpose
Describe how a defined objective will be achieved, including scope, steps, dependencies, and completion criteria.

## `planning.work-breakdown`

### Rationale
An accepted plan can still be too coarse for multiple developers or agents to execute safely. A shared work-package decomposition reduces overlap and omission without turning PDM into a task-management system.

### Purpose
Decompose an accepted objective or plan into bounded work packages, dependencies, and completion mappings.

### Non-purpose
- It is not a TODO list, sprint board, Issue tracker, or execution-status authority.
- Work-package codes are local structural references, not managed PDM collection-item identities.
- Candidate work belongs in `planning.backlog`; execution sequencing belongs in `planning.plan`.

See `spec/document-types/work-breakdown.md` for the complete contract.

## `planning.release-plan`

### Rationale
A release combines scope, sequencing, verification gates, rollback expectations, and a terminal completion decision.
### Purpose
Define what is included in a release, the order of release actions, acceptance gates, rollback behavior, and completion conditions.

## `planning.backlog`

### Rationale
Candidate work must remain visible without being mistaken for committed scope.
### Purpose
Maintain individually addressable candidate work items and track their disposition.

## `operations.runbook`

### Rationale
Repeatable operational actions require precise preconditions, procedure, verification, and recovery behavior.
### Purpose
Provide an executable human/agent procedure for a repeatable operational activity.

## `quality.test-plan`

### Rationale
Validation intent must be explicit and traceable to the behaviors it verifies.
### Purpose
Define validation scope, preconditions, cases, required evidence, and acceptance criteria.

## `quality.verification-runbook`

### Rationale
Required Human E2E and acceptance verification must remain reproducible after the original implementer, conversation, or browser state is gone.

### Purpose
Define a self-contained manual verification procedure with exact target, preconditions, access references, test data, ordered steps, expected results, evidence, cleanup/recovery, and acceptance conditions.

### Non-purpose
- It is not a substitute for `quality.test-plan`, which defines verification intent and acceptance scope.
- It is not runtime evidence from one verification execution.
- It is not an operational/recovery runbook whose primary purpose is operating the system.
- It must not embed credentials or secret values.

See `spec/document-types/verification-runbook.md` for the complete contract.

## `reporting.progress`

### Rationale

Implementation state and stakeholder-visible progress are not the same representation. A project may have detailed plans, commits, tests, and release records while a non-developer still cannot answer the practical questions: where are we on the roadmap, and what can now be done that could not be done before?

PDM therefore treats stakeholder reporting as a projection of authoritative project state rather than as an independent narrative. A progress report should be derivable from roadmap position, completed or validated work, and evidence.

### Purpose

Report verified progress in non-implementation terms by connecting a roadmap position to newly achieved capabilities, their practical impact, remaining limitations, and supporting evidence.

The primary transformation is:

`Roadmap / Milestone / Plan -> verified achievement -> capability -> stakeholder report`

The report SHOULD emphasize capabilities rather than code changes. For example, "Stripe PayPay provider implemented" may support the capability statement "PayPay payments can now be integrated through the common payment layer."

### Required sections

- **Roadmap Position** — the roadmap horizon, milestone, release, or bounded plan whose progress is being reported.
- **Achieved Capabilities** — what is now possible as a consequence of verified work.
- **Stakeholder Impact** — who benefits and what practical behavior, operation, or decision has changed.
- **Remaining** — material limitations, incomplete scope, or the next roadmap boundary; absence of this section must never imply full project completion.
- **Evidence** — tests, verification records, implementation references, releases, or other evidence supporting the capability claim.

### Non-purpose

- It is not a changelog or commit summary.
- It is not a substitute for a Roadmap, Milestone, Plan, Release Plan, specification, or Test Plan.
- It must not claim a capability merely because implementation work exists; the claim needs appropriate evidence.
- It must not translate technical work into an exaggerated business outcome that the evidence does not establish.
- It is not restricted to software projects; any PDM project may report achieved capabilities from its roadmap and evidence.

### Relations

A Progress Report SHOULD use `reports_on` to identify the Roadmap, Milestone, Plan, or Release Plan being projected. It SHOULD use `evidenced_by` for the sources that substantiate capability claims.

The inverse relations (`reported_by`, `evidences`) allow tooling to discover reports from planning documents and evidence sources.

### Generation guidance

An agent generating a Progress Report SHOULD:

1. resolve the relevant Roadmap position;
2. identify work completed or validated since the previous reporting boundary;
3. require evidence before presenting a capability as achieved;
4. translate implementation facts into externally understandable capabilities without losing scope or conditions;
5. state material remaining work explicitly;
6. retain traceability back to the technical source documents.

This structure is intended to support future automated reporting such as "what changed since the previous report?" and "which roadmap capabilities became available this period?" without requiring stakeholders to interpret implementation documents.

### Examples

| Technical evidence | Stakeholder-readable capability |
| --- | --- |
| Payment Provider interface implemented and validated | Payment providers can be changed behind a common integration boundary. |
| Stripe PayPay adapter implemented and verified | PayPay can now be integrated through the payment adapter. |
| Fixture/session tooling validated | Representative scenarios can now be reproduced for acceptance testing. |
| Deployment access-mode behavior verified | Environment access can now be managed according to its intended exposure level. |

## Classification guidance

When several types appear plausible, classify by the primary question the information answers:

| Question | Type |
| --- | --- |
| What was explored, rejected, left unresolved, and where was the accepted design canonicalized? | `design.dialogue` |
| What must the project/system do or mean? | `specification.core` |
| Why was this technical choice made? | `architecture.decision` |
| Where are we going over multiple horizons? | `planning.roadmap` |
| What measurable checkpoint defines progress? | `planning.milestone` |
| How will we achieve this bounded objective? | `planning.plan` |
| How is an accepted plan decomposed into bounded work packages and dependencies? | `planning.work-breakdown` |
| What exactly will this release do, verify, and roll back? | `planning.release-plan` |
| What candidate work exists and what is its disposition? | `planning.backlog` |
| How do we repeatedly operate or recover this system? | `operations.runbook` |
| How do we verify behavior or acceptance? | `quality.test-plan` |
| How do we execute a required Human E2E or manual acceptance check without reconstructing context? | `quality.verification-runbook` |
| Where are we on the roadmap, and what verified capability is now available to stakeholders? | `reporting.progress` |
| We know it belongs in Project Documentation but cannot classify it safely yet. | `provisional.unknown` |

If one source answers multiple primary questions, Migration SHOULD reconstruct it into multiple documents instead of forcing the whole source into one type.
