# Verification Runbook

## Purpose

`quality.verification-runbook` defines a reusable, self-contained procedure for Human E2E or other acceptance verification that still requires human observation, judgment, or environment interaction.

Its purpose is to make manual verification reproducible without requiring the verifier to search the application, inspect unrelated project documents, or ask the implementer how to begin.

The runbook is normative for **how a required manual verification is executed**. It does not replace `quality.test-plan`, which defines what must be verified and what constitutes acceptance.

## Boundary with other verification assets

| Asset | Authority |
| --- | --- |
| `quality.test-plan` | Verification intent, scope, cases, evidence requirements, acceptance criteria |
| Automated test code / CI / Playwright suite | Executable automated Verification Procedure |
| `quality.verification-runbook` | Reusable human/agent procedure for manual acceptance verification |
| Runtime screenshots / logs / traces / reports | Verification Artifact for one execution |
| `operations.runbook` | Repeatable operation or recovery procedure whose primary purpose is operating the system |

A verification runbook MAY call an automated command as one of its preconditions or steps, but executable test code remains implementation rather than Documentation authority.

## Completeness principle

A conforming verification runbook MUST be executable from the runbook itself, except for secret values held in an approved credential store.

A verifier who has:

1. repository/document access;
2. access to the stated target environment;
3. the stated role or credential permission;

SHOULD be able to begin and complete the procedure without:

- exploring menus to locate the relevant screen;
- guessing the correct URL;
- inventing test data;
- reconstructing fixture state;
- inspecting implementation code to determine expected behavior;
- searching chat, Issue, PR, or unrelated Documentation for missing steps;
- asking the original implementer for undocumented context.

External reference links are allowed for deeper explanation, but they MUST NOT carry information required merely to execute the runbook.

## Required sections

### Purpose

State:

- behavior or user journey being accepted;
- why manual verification is still required;
- explicit out-of-scope behavior when relevant;
- Test Plan or specification being validated.

### Target

Identify the target precisely enough to avoid environment ambiguity.

As applicable, include:

- environment name;
- base URL;
- exact entry URL or route;
- application area/page name;
- expected branch, commit, build, deployment, or release identity;
- browser;
- viewport or device class;
- OS/device when behavior is platform-specific;
- required third-party test/sandbox environment.

A page name without a usable locator is insufficient when a direct route can be provided.

### Preconditions

List the state that MUST already be true before the first verification step.

Examples:

- required automated verification has passed;
- target deployment is complete;
- feature flag state;
- cache state;
- browser session state;
- fixture/seed availability;
- account state;
- subscription/order/payment state;
- external sandbox availability.

If a prerequisite can be checked mechanically, provide the check or stable procedure locator.

### Access References

Describe required access without embedding secret values.

Include, when applicable:

- required user role;
- credential alias/name;
- approved secret-store location or access mechanism;
- MFA expectation;
- whether login state should already exist;
- environment-specific restrictions.

Passwords, API keys, tokens, private keys, and equivalent secret values MUST NOT be copied into the runbook.

### Test Data

Provide the exact reusable data needed to reproduce the starting state.

Prefer stable fixtures or deterministic creation procedures.

Examples:

- user login identifier excluding secret;
- fixture ID;
- post/product/order ID;
- test plan/subscription;
- uploaded media filename;
- seed command;
- deterministic data-creation procedure.

"Use any suitable record" is insufficient when different records can produce different behavior.

### Procedure

Provide ordered steps from a known starting point.

Each step SHOULD describe one observable action or bounded action group.

Use direct URLs when practical. If navigation is part of the behavior under test, state that explicitly rather than using a direct URL that bypasses it.

The procedure SHOULD avoid implementation detail unless the verifier needs it to execute or diagnose the test.

### Expected Results

Every acceptance-relevant step MUST have an observable expected result.

Expected results SHOULD be concrete enough to distinguish:

- pass;
- fail;
- expected transient state;
- known accepted limitation.

Avoid vague expectations such as "works correctly" when the visible or persisted result can be stated.

### Evidence

State what evidence is required and what identifiers must be captured.

Examples:

- screenshot of a named state;
- browser recording;
- Playwright trace reference;
- network response;
- order/subscription ID;
- payment sandbox identifier;
- server log excerpt;
- before/after value;
- timestamp.

Evidence SHOULD allow another reviewer to understand what was actually observed against which target.

### Cleanup and Recovery

State:

- cleanup required after a successful run;
- how to reset reusable fixtures;
- how to remove generated records when necessary;
- whether test transactions may remain;
- what to do if execution fails midway;
- whether retry is safe.

For destructive or externally billable actions, recovery requirements MUST be explicit.

### Acceptance

Define unambiguous terminal conditions.

Include:

- required passing cases;
- allowed exceptions, if any;
- whether all steps must pass;
- what constitutes blocked rather than failed;
- evidence required for sign-off;
- any dependent completion criteria.

A runbook MUST NOT imply that successful execution proves broader completion than its defined scope.

## Recommended structure for cases

A runbook MAY group the procedure into cases. Each case SHOULD have a stable local identifier such as `HE2E-001`.

For each case, the useful minimum is:

- ID;
- purpose;
- initial state;
- steps;
- expected result;
- evidence;
- cleanup;
- result status.

Stable identifiers make it possible to connect Test Plan cases, runtime evidence, regressions, and future automation.

## Human E2E and automation

Human E2E is a valid verification layer, but repeated manual checks create cost and interpretation risk.

When a Human E2E case becomes reliably automatable, the project SHOULD:

1. add the lowest practical automated regression coverage;
2. update the Test Plan's applicable layers;
3. remove or reduce the manual case only after equivalent coverage is established;
4. retain manual acceptance only where human judgment or real-environment observation still adds distinct evidence.

The goal is not zero Human E2E. The goal is that every remaining Human E2E step exists for an explicit reason.

## Staleness triggers

A verification runbook is likely stale when any of the following changes:

- screen/route/navigation path;
- user role or permission model;
- fixture or seed data;
- feature flag;
- target environment;
- authentication flow;
- expected UI behavior;
- third-party sandbox;
- required evidence;
- acceptance criteria.

The registry update policy defines these as review triggers. A successful historical run does not prove that the current runbook remains executable.

## Representative valid example

A valid web acceptance runbook includes a complete PDM envelope plus every required section. Its `Target` identifies a usable locator, for example:

- environment: staging;
- base URL: `https://example.test/`;
- entry URL: `https://example.test/checkout/`;
- browser: current Chromium;
- deployed revision: recorded commit SHA.

The remaining required sections provide exact test data, ordered actions, observable expected results, retained evidence, cleanup/recovery, and terminal acceptance conditions. Secret values are referenced by credential name rather than copied into the document.

## Representative invalid example

The following characteristics make a verification runbook non-conforming:

- `Target` says only "open the normal checkout screen" and gives no URL, route, screen identifier, device, or command;
- `Test Data` says "use a suitable user" without identifying a fixture or deterministic creation procedure;
- `Expected Results` is empty or states only "it should work";
- cleanup for generated orders or externally billable actions is omitted;
- a password or API token is embedded directly in the runbook.

The current validator mechanically rejects missing/empty required sections and configured target-locator omissions. More semantic ambiguity such as "suitable user" remains reviewable content unless a future declarative rule is registered.

## Example skeleton

A conforming project document can use this shape:

- Purpose
- Target
- Preconditions
- Access References
- Test Data
- Procedure
- Expected Results
- Evidence
- Cleanup and Recovery
- Acceptance

Projects MAY add troubleshooting, diagnostics, case tables, or implementation references, but MUST preserve the semantic responsibilities above.
