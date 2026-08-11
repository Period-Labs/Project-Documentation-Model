# Verification Procedure and Evidence Boundary

## Rationale

Project verification produces executable procedures and runtime evidence, but not every script, command transcript, log file, CI artifact, or test report should become a PDM Document. Treating all execution output as Documentation would blur authority, overload the document graph, and make transient machine output look equivalent to maintained project knowledge.

PDM therefore separates **verification intent**, **verification execution**, and **verification evidence**.

## Verification intent

Validation intent belongs in Project Documentation when it is reusable project knowledge.

The initial Core type for this role is `quality.test-plan`.

A Test Plan defines, as applicable:

- scope;
- preconditions;
- cases or required checks;
- required evidence;
- acceptance criteria.

The Test Plan is authoritative for what must be verified. It is not the executable implementation of those checks and not the result of one execution.

## Verification Procedure

A Verification Procedure is an executable implementation of verification intent.

Examples include:

- a shell script such as `scripts/verification/verify.sh`;
- a PHPUnit, Playwright, or pytest command entry point;
- a CI workflow;
- an integration-test harness;
- a repeatable checker implemented by a project tool.

A Verification Procedure is **not a PDM Document by default**. It belongs to the project's implementation surface and is versioned according to the project's source-control policy.

A PDM Document MAY reference the procedure by repository path, command, tool identifier, or other stable locator. The procedure does not gain Documentation authority merely because it is referenced.

If a repeatable operational procedure is primarily about operating or recovering the system rather than validating it, `operations.runbook` remains the appropriate PDM Document type for the human/agent procedure specification.

## Verification Artifact

A Verification Artifact is evidence produced by executing a Verification Procedure.

Examples include:

- raw command output;
- CI logs;
- test reports;
- screenshots generated during acceptance verification;
- machine-readable result files;
- coverage reports;
- signed or timestamped release evidence.

A Verification Artifact is **not a PDM Document by default**. It is evidence about a particular execution against a particular revision, not an authority defining what the project means or must do.

When retained, evidence SHOULD preserve enough provenance to identify, where practical:

- source/project revision;
- procedure or command revision;
- execution time;
- environment/profile relevant to interpretation;
- pass/fail or equivalent result.

Raw evidence MAY be retained outside the Documentation tree, for example under project-defined log, report, CI, or artifact storage. PDM does not prescribe that storage location.

## Promotion to Project Documentation

Execution output MUST NOT become a PDM Document merely because it is useful.

If information discovered during verification has durable project meaning, the information SHOULD be reconstructed into the appropriate registered DocumentType.

Examples:

- a newly discovered behavioral invariant -> `specification.core`;
- a material design choice -> `architecture.decision`;
- future work -> managed item in `planning.backlog` or another Planning document after promotion;
- reusable validation intent -> `quality.test-plan`;
- reusable recovery procedure -> `operations.runbook`;
- information whose role is still uncertain -> `provisional.unknown`.

The durable knowledge may cite the Verification Artifact as evidence, but the raw artifact does not become the authority.

## Completion and Definition of Done

A successful Verification Procedure is evidence that its checks passed. It does not, by itself, prove that a Plan, Milestone, Release Plan, or Backlog item is complete.

Completion is valid only when the completion criteria of the applicable planning/document lifecycle are satisfied and any required documentation reconciliation has occurred.

Therefore:

- a merged pull request is not automatically equivalent to `completed`;
- a closed issue is not automatically equivalent to `completed`;
- a green CI run is not automatically equivalent to `completed`;
- an executor stating "done" is not automatically equivalent to `completed`.

Projects SHOULD make completion criteria explicit for accepted, scheduled, or promoted work when ambiguity would otherwise remain.

## Verification-to-Backlog feedback

Verification frequently discovers unfinished work, follow-up work, technical debt, missing coverage, or a design/documentation mismatch.

If that information is intended to survive as project knowledge, it MUST be reconciled with the Planning model rather than left only in transient execution surfaces.

The managed Backlog rules in `spec/document-types/planning.md` and `spec/core/collection-item-model.md` apply.

## Relation to Orchestrate

A PDM-aware Orchestrate integration SHOULD distinguish:

- the PDM Document that defines verification intent;
- the executable Verification Procedure used by the executor;
- the Verification Artifact produced by the run;
- any proposed Documentation changes discovered from the result.

Completion review SHOULD identify explicit future work that exists only in PR text, issue text, TODO comments, execution notes, or logs and propose reconciliation into a managed Backlog item or another appropriate Planning target.

PDM defines this semantic boundary. Orchestrate defines how its executors discover, store, and act on those external execution surfaces.
