# Verification Procedure and Evidence Boundary

## Rationale

Project verification produces reusable intent, executable procedures, human acceptance procedures, and runtime evidence. These have different authority and lifecycle. Treating every script, command transcript, screenshot, CI artifact, or test report as Documentation would blur authority; treating all verification as transient execution would lose the knowledge required to reproduce acceptance.

PDM therefore separates **verification intent**, **verification layers**, **verification procedures**, **human verification runbooks**, and **verification evidence**.

## Verification intent

Validation intent belongs in Project Documentation when it is reusable project knowledge.

The Core type for this role is `quality.test-plan`.

A Test Plan defines, as applicable:

- scope;
- risks and behaviors being protected;
- preconditions;
- applicable verification layers;
- cases or required checks;
- required evidence;
- acceptance criteria;
- completion mapping.

The Test Plan is authoritative for **what must be verified and what constitutes acceptance**. It is not the executable implementation of automated checks and not the result of one execution.

## Standard verification layers

Software projects SHOULD classify verification by the following layers. A layer is required when it is applicable to the changed behavior; projects MUST NOT run irrelevant layers merely to satisfy a checklist.

### 1. Static verification

Examples:

- formatter or syntax checks;
- linting;
- type checking;
- schema validation;
- dependency/configuration validation;
- policy or repository-structure checks.

Purpose: detect invalid structure and mechanically detectable violations before runtime verification.

### 2. Unit tests

Unit tests verify the smallest practical behavioral unit in isolation or with bounded collaborators.

They SHOULD:

- exercise business rules, transformations, boundary conditions, and regressions close to their implementation;
- be deterministic and inexpensive enough to run frequently;
- avoid relying on a browser, remote service, or full production-like environment unless that dependency is the unit under test.

Framework choice is project-specific. Python `unittest`, pytest, PHPUnit, Jest, Vitest, and equivalent frameworks may all implement this layer.

### 3. Integration / component / API tests

This layer verifies contracts between components that unit tests intentionally isolate.

Examples:

- database persistence and migrations;
- HTTP/API contracts;
- WordPress hooks and WooCommerce integration;
- filesystem or queue behavior;
- service-adapter integration using controlled test dependencies.

A project MAY split this layer into more specific sublayers when useful.

### 4. Automated E2E / browser verification

Browser-visible workflows SHOULD use a reproducible browser automation procedure when the behavior can be verified mechanically.

Playwright is the preferred default for Period web projects unless the project defines another tool.

Automated E2E SHOULD verify observable user behavior rather than merely duplicating implementation assertions. Where responsive behavior matters, representative viewport classes SHOULD be included.

### 5. Human E2E / acceptance verification

Human E2E verifies behavior that still requires human observation, judgment, environment interaction, or final acceptance. It is not an informal instruction to "check the screen."

When Human E2E is required, the procedure MUST be represented by a `quality.verification-runbook` or by an equivalent project document that satisfies the same completeness requirements.

Human E2E is especially appropriate for:

- visual correctness and interaction quality;
- media playback, download, rendering, or device-specific behavior;
- third-party payment or authentication flows that cannot be safely or completely automated;
- environment-specific operational behavior;
- final acceptance of a user journey after automated layers have passed.

Human E2E SHOULD be minimized through automation over time, but it MUST remain explicit while human verification is required.

### 6. Specialized verification

Security, accessibility, performance, compatibility, migration, recovery, destructive-operation, or release verification MAY be required by the system risk.

These are not universally mandatory. The Test Plan SHOULD make applicability explicit when omission would be ambiguous.

## Verification selection rule

The verification set MUST be derived from changed behavior and risk, not from a fixed ritual.

For a given change, the Test Plan or work completion criteria SHOULD answer:

1. What could regress?
2. Which lowest-cost layer can detect each regression reliably?
3. Which behavior crosses component or environment boundaries?
4. Which behavior requires a real browser or real user journey?
5. Which remaining observations require a human?
6. What evidence is sufficient to declare the applicable criteria satisfied?

A higher layer does not replace a lower layer when the lower layer can detect the same failure earlier and more precisely. Conversely, a large number of unit tests does not establish that an integrated user journey works.

## Verification Procedure

A Verification Procedure is an executable implementation of verification intent.

Examples include:

- a shell script such as `scripts/verification/verify.sh`;
- a Python `unittest`, pytest, PHPUnit, or equivalent command entry point;
- a Playwright suite;
- a CI workflow;
- an integration-test harness;
- a repeatable checker implemented by a project tool.

An automated Verification Procedure is **not a PDM Document by default**. It belongs to the project's implementation surface and is versioned according to the project's source-control policy.

A PDM Document MAY reference the procedure by repository path, command, tool identifier, or other stable locator. The procedure does not gain Documentation authority merely because it is referenced.

## Human Verification Runbook

A Human Verification Runbook is reusable Project Documentation that makes a required manual verification reproducible without requiring the verifier to explore the application or reconstruct hidden project knowledge.

The Core type is `quality.verification-runbook`.

The runbook MUST be **self-contained for execution**, except for secrets or credentials that must remain in an approved secret store.

A conforming runbook MUST provide, when applicable:

- **Purpose and scope** — what behavior is being accepted and what is outside scope;
- **Target** — exact environment, base URL, application area, entry URL, device/browser expectations, and relevant revision or deployment identity;
- **Preconditions** — required prior automated checks, feature flags, fixtures, account state, permissions, seeded data, browser state, and dependencies;
- **Access references** — the name/location of the credential or secret source without embedding secret values;
- **Test data** — exact reusable fixture, record, product, user role, file, or creation procedure required to start;
- **Procedure** — ordered steps beginning from a known entry point;
- **Expected results** — observable result for every acceptance-relevant step;
- **Evidence** — what screenshot, recording, log, order ID, response, or other evidence to retain;
- **Cleanup / recovery** — how to restore or remove test state, and what to do when a step fails;
- **Acceptance** — unambiguous pass/fail conditions and any allowed exceptions.

The verifier MUST NOT be required to search menus, infer where a screen is located, inspect unrelated documentation, or ask the original implementer how to begin. Links to deeper reference material are permitted, but the runbook itself remains sufficient to execute the verification.

Secrets are the deliberate exception. The runbook SHOULD state the secret-store locator, credential name, required role, and access expectation, but MUST NOT duplicate secret values into Documentation.

A Human Verification Runbook is a procedure specification, not runtime evidence. Screenshots or notes from a particular execution remain Verification Artifacts.

## Verification Artifact

A Verification Artifact is evidence produced by executing a Verification Procedure or Human Verification Runbook.

Examples include:

- raw command output;
- CI logs;
- test reports;
- screenshots generated during acceptance verification;
- browser traces;
- machine-readable result files;
- coverage reports;
- signed or timestamped release evidence.

A Verification Artifact is **not a PDM Document by default**. It is evidence about a particular execution against a particular revision, not an authority defining what the project means or must do.

When retained, evidence SHOULD preserve enough provenance to identify, where practical:

- source/project revision;
- procedure, test suite, or runbook revision;
- execution time;
- environment/profile relevant to interpretation;
- executor when relevant;
- pass/fail or equivalent result;
- case identifiers when the Test Plan defines them.

Raw evidence MAY be retained outside the Documentation tree, for example under project-defined log, report, CI, or artifact storage. PDM does not prescribe that storage location.

## Verification manifest and single entry point

Projects with more than one verification layer SHOULD expose a discoverable verification entry point.

This MAY be:

- a `quality.test-plan`;
- a project verification index;
- a stable command such as `make verify`, `npm run verify`, or `scripts/verification/verify.sh`;
- an Orchestrate projection derived from PDM documents.

The entry point SHOULD make the following discoverable without repository archaeology:

- applicable verification layers;
- commands or procedure locators;
- Human E2E runbooks;
- environment requirements;
- expected evidence;
- acceptance/completion criteria.

A project MAY provide separate fast/default/full profiles, but the semantic difference between profiles MUST be documented.

## Evidence strength and completion

Verification evidence has bounded meaning.

Examples:

- static checks establish structural validity, not user-facing behavior;
- unit tests establish covered unit behavior, not integrated deployment behavior;
- Playwright establishes the automated browser cases that ran, not untested visual or third-party conditions;
- Human E2E establishes the observed acceptance cases against the recorded environment and revision, not universal correctness.

A successful Verification Procedure is evidence that its checks passed. It does not, by itself, prove that a Plan, Milestone, Release Plan, or Backlog item is complete.

Completion is valid only when:

- the applicable acceptance criteria are satisfied;
- all required verification layers have passing evidence or an explicitly accepted exception;
- failures and skipped required checks are reconciled;
- required documentation reconciliation has occurred;
- the completion criteria of the applicable planning/document lifecycle are satisfied.

Therefore:

- a merged pull request is not automatically equivalent to `completed`;
- a closed issue is not automatically equivalent to `completed`;
- a green CI run is not automatically equivalent to `completed`;
- one successful Human E2E path is not automatically equivalent to complete regression coverage;
- an executor stating "done" is not automatically equivalent to `completed`.

Projects SHOULD make completion criteria explicit for accepted, scheduled, or promoted work when ambiguity would otherwise remain.

## Regression rule

When a defect is fixed, the project SHOULD add the lowest practical automated regression test that would fail before the fix and pass after it.

If the defect cannot reasonably be automated, the Human Verification Runbook SHOULD preserve the regression case until automation becomes practical or the behavior is retired.

A manual regression case MUST NOT silently disappear merely because the original incident is closed.

## Failure and skip handling

A failed required check MUST NOT be represented as passing through omission.

A skipped, blocked, flaky, environment-unavailable, or not-applicable result SHOULD be distinguished explicitly.

- **not applicable** means the layer or case does not apply to the changed behavior;
- **blocked** means verification is required but cannot currently execute;
- **skipped by decision** requires a recorded rationale and, when material, risk acceptance;
- **flaky** remains unresolved verification debt until stabilized or replaced.

Unresolved required verification SHOULD prevent a completion claim unless the applicable project authority explicitly accepts the exception.

## Promotion to Project Documentation

Execution output MUST NOT become a PDM Document merely because it is useful.

If information discovered during verification has durable project meaning, the information SHOULD be reconstructed into the appropriate registered DocumentType.

Examples:

- a newly discovered behavioral invariant -> `specification.core`;
- a material design choice -> `architecture.decision`;
- future work -> managed item in `planning.backlog` or another Planning document after promotion;
- reusable validation intent -> `quality.test-plan`;
- reusable human acceptance procedure -> `quality.verification-runbook`;
- reusable recovery procedure -> `operations.runbook`;
- information whose role is still uncertain -> `provisional.unknown`.

The durable knowledge may cite the Verification Artifact as evidence, but the raw artifact does not become the authority.

## Verification-to-Backlog feedback

Verification frequently discovers unfinished work, follow-up work, technical debt, missing coverage, flaky tests, or a design/documentation mismatch.

If that information is intended to survive as project knowledge, it MUST be reconciled with the Planning model rather than left only in transient execution surfaces.

The managed Backlog rules in `spec/document-types/planning.md` and `spec/core/collection-item-model.md` apply.

## Relation to Orchestrate

A PDM-aware Orchestrate integration SHOULD distinguish:

- the PDM Document that defines verification intent;
- the applicable verification layers;
- the executable automated Verification Procedures;
- Human Verification Runbooks;
- Verification Artifacts produced by the run;
- blocked/skipped/flaky verification states;
- any proposed Documentation changes discovered from the result.

Completion review SHOULD identify explicit future work that exists only in PR text, issue text, TODO comments, execution notes, test skips, flaky-test annotations, or logs and propose reconciliation into a managed Backlog item or another appropriate Planning target.

PDM defines this semantic boundary. Orchestrate defines how its executors discover, store, and act on those external execution surfaces.
