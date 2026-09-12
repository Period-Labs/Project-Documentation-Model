# Development Continuity

## Rationale

Projects increasingly move between humans, AI agents, automation, workstations, and sessions. A project may remain technically intact while its active development state becomes unrecoverable: intent is unclear, partial work is unexplained, verification is incomplete, or the next safe action exists only in one person's memory or one expired agent session.

PDM therefore treats development continuity as durable project knowledge when loss of that knowledge would prevent another Actor from safely resuming work.

This specification derives from **Explicit over implicit**, **History over overwrite**, **Detect before break**, **Human and machine parity**, and **Revision-aware collaboration**.

## Grand rules

### Anywhere Continuity

Development continuity MUST NOT depend on a particular place, workstation, workstation-local state, or one Actor's private memory.

When an authorized operator has Web access to the development control plane, project knowledge SHOULD be sufficient to determine the current development state and the next safe work that can be continued or delegated. Operations that inherently require a particular physical device MAY remain device-bound, but their intent, status, prerequisites, and recovery path MUST remain externally recoverable.

### Actor Replaceability

Development continuity MUST NOT depend on one particular human, AI agent, automation process, session, or workstation remaining available.

Another authorized Actor SHOULD be able to reconstruct enough durable project meaning to continue, evaluate, integrate, defer, or explicitly settle unfinished Work.

Together these rules establish the higher-order objective: **development remains continuable independent of place and Actor**.

## Continuity objective

A conforming Project Repository SHOULD allow an unfamiliar but authorized Actor to determine, without relying on private memory or an expired conversation:

- what active or unfinished Work exists;
- why that Work exists;
- which authoritative requirements, plans, and decisions govern it;
- what has already been attempted;
- what is known to be valid;
- what remains unverified or uncertain;
- why work stopped or changed direction;
- what blocks further progress;
- the latest reliable recovery point;
- the next safe executable action or the reason none can yet be determined.

The objective is resumability of project work, not preservation of every execution transcript.

## Authority boundary

Project-local continuity information that is required to resume development MUST NOT exist solely in an external dashboard, agent memory, chat transcript, issue tracker, temporary prompt file, workstation-local state, or generated index.

Such surfaces MAY provide evidence or derived views.

Durable project meaning MUST be represented in the Project Repository through existing PDM Documents, managed collection items, repository implementation artifacts, or another registered structure whose authority and lifecycle are explicit.

## Work versus execution

PDM distinguishes durable Work meaning from transient execution activity.

Durable project Work belongs to the project knowledge model when it must survive replacement of the current Actor or execution tool.

Individual execution attempts, raw traces, token histories, process telemetry, and voluminous logs are not PDM Documents by default.

When execution reveals durable meaning, that meaning MUST be reconciled into the applicable PDM target.

Examples include:

- unfinished required work -> managed Planning item;
- changed requirement -> Specification;
- material design choice -> Architecture Decision;
- reusable verification requirement -> Test Plan;
- reusable recovery procedure -> Runbook;
- unclear but potentially important finding -> Provisional Unknown.

## Continuity record requirements

For active or unfinished Work whose loss would materially impair continuation, the Repository SHOULD make the following determinable:

### Identity and intent

- stable Work identity or managed item address;
- objective or intended outcome;
- originating requirement, plan, decision, or operator intent;
- dependencies and relevant relations.

### Current progress

- completed scope;
- incomplete scope;
- known partial implementation;
- current branch/worktree/artifact references where they have durable relevance;
- latest reliable checkpoint or equivalent recovery boundary.

### Verification status

- what has been verified;
- what has not been verified;
- applicable acceptance criteria;
- relevant Verification Artifact references;
- indeterminate or contradictory evidence.

### Interruption and blockers

- known reason work stopped, where known;
- blockers or external dependencies;
- known failure conditions;
- uncertain state that prevents a safe conclusion.

### Continuation

- next safe action, when known;
- prerequisite action before continuation, when necessary;
- whether re-planning, re-evaluation, human judgment, or integration review is required.

## Incomplete is a valid state

PDM MUST NOT require unfinished work to be forced into completed, failed, or cancelled merely to satisfy a simplified lifecycle.

A project model SHOULD be able to preserve meaningful distinctions such as:

- active;
- waiting;
- blocked;
- interrupted;
- verification required;
- review/integration required;
- uncertain;
- abandoned;
- superseded.

Exact lifecycle vocabulary belongs to the applicable registered model. The semantic requirement is that meaningful unfinished states are not erased.

## Unknown and uncertain state

Unknown state is preferable to false certainty.

If the Repository cannot establish whether work is complete, valid, recoverable, or safe to continue, the uncertainty SHOULD be explicit.

Uncertainty SHOULD preserve, where available:

- conflicting observations;
- missing evidence;
- stale declarations;
- unresolved relations;
- the decision or observation needed to resolve it.

A consumer MUST NOT infer completion merely from absence of a recorded failure.

## Actor independence

Continuity requirements apply equally to work performed by humans, AI agents, automation, or mixed teams.

No Actor's personal memory is authoritative project state.

A handoff is successful only if the receiving Actor can reconstruct sufficient intent, current state, evidence, and next action from durable project and execution artifacts.

## Independent evaluation

The Actor that performs implementation MUST NOT be the sole authority for determining project completion.

Where project risk or ambiguity warrants it, the workflow SHOULD distinguish:

- execution;
- evaluation against requirements and verification intent;
- integration review against repository-wide consistency and project-level completion criteria.

PDM provides the requirements, decisions, verification intent, and lifecycle semantics used by those roles. The orchestrator defines role assignment and execution flow.

## Completion reconciliation

Before Work is marked completed, the responsible workflow SHOULD determine whether:

- required implementation exists;
- acceptance criteria are satisfied;
- required verification evidence exists;
- unfinished follow-up work has been captured;
- changed specifications or decisions have been reconciled;
- superseded or abandoned paths are explicitly classified;
- no known uncertainty prevents a truthful completion claim.

Executor self-report, a merged pull request, a closed issue, or a green test run is insufficient by itself unless the applicable lifecycle explicitly defines it as sufficient evidence.

## Stale and orphan detection

A PDM-aware consumer SHOULD be able to identify candidate continuity failures such as:

- active Work with no recent supporting activity;
- unfinished Work with no continuation information;
- implementation changes not reflected in related Planning state;
- Work whose only continuation context exists in transient execution notes;
- Verification completed but Integration unresolved;
- an Actor or workstation disappearing while non-terminal Work remains;
- conflicting claims of completion and unresolved findings.

Such findings do not automatically determine the semantic state. They require reconciliation, repair, or explicit review.

## Projection boundary

Cross-project indexes, dashboards, and control-plane views MAY derive current state from Repository content and external observations.

Those projections MUST NOT become a second manually maintained authority for project-local continuity.

A projection SHOULD be disposable and rebuildable from its authoritative inputs.

## Relation to Orchestrate

A conforming Orchestrate integration SHOULD provide:

- stable Work identity independent of agent session;
- Attempt history;
- Actor and Role provenance;
- checkpoints and structured handoff;
- interruption/failure/uncertainty distinction;
- independent Evaluation;
- separate Integration decision;
- orphan/stale detection;
- evidence-linked completion review.

Orchestrate operational records do not automatically become PDM Documents. Durable meaning required for future project interpretation or continuation MUST be reconciled into the Repository.

## Conformance direction

PDM tooling SHOULD eventually be able to audit at least:

- active or promoted Work with insufficient continuation data;
- claimed completion without required verification/reconciliation;
- explicit unfinished work existing only in transient surfaces;
- stale active Work;
- unresolved uncertainty hidden behind a terminal lifecycle state;
- project-local continuity that depends solely on an external index or control plane.

Automatic repair SHOULD be limited to deterministic links or structure. Semantic reconstruction of lost intent requires evidence and review.
