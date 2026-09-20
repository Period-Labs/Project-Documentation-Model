# Work Breakdown Document Type

## Rationale

A bounded Plan can be correct while still being too coarse for several developers or agents to execute without overlap, omission, or duplicated work. PDM therefore needs a representation for implementation decomposition that remains distinct from both candidate-work Backlogs and external task-management systems.

This type follows the PDM principles of explicit semantics and typed relations while preserving the non-goal that PDM does not replace project-management or task-tracking tools.

## Purpose

`planning.work-breakdown` answers:

> How is an accepted objective or Plan decomposed into bounded work packages, dependencies, and completion mappings?

It provides a shared execution decomposition for humans and agents before or during implementation.

## Non-purpose

- It is not a TODO list, sprint board, Issue tracker, or day-to-day execution-status authority.
- It does not replace `planning.plan`; the Plan owns the bounded objective, scope, sequence, and completion criteria.
- It does not replace `planning.backlog`; candidate work remains Backlog material until accepted.
- It must not infer that a work package is complete merely because a commit, PR, or Issue exists.
- Work-package identifiers such as `WP-01` are local structural references. They are not PDM managed-item identities unless a future compatible type explicitly introduces managed collection semantics.

## Interpretation and authority

A Work Breakdown is non-normative planning documentation. It is subordinate to the Specification and the accepted Plan or objective it decomposes.

When a Work Breakdown conflicts with its Source Plan, the Source Plan remains authoritative and the Work Breakdown is stale until reconciled.

A Work Breakdown may be projected into GitHub Issues, another task manager, or an executor queue. Those projections may track assignee and execution state, but they do not silently become the canonical PDM document.

## Lifecycle

The document uses the `planning` lifecycle.

Typical use is `draft -> active -> completed -> archived`. `blocked`, `cancelled`, and `superseded` retain their ordinary PDM planning meanings at document level.

The document lifecycle describes the Work Breakdown as a planning artifact. It does not define an independent lifecycle for each work package.

## Update triggers

The document becomes eligible for review when source scope, dependencies, decomposition, or completion criteria change. The default review cycle is seven days while active.

## Relations

Allowed relations are `decomposed_from`, `depends_on`, `promoted_from`, `supersedes`, `reported_by`, and `related_to`.

## Required sections

### Objective

State the bounded outcome the Work Breakdown exists to deliver.

### Source Plan

Identify the accepted Plan, Milestone, Specification, or explicitly stated objective that constrains the decomposition.

### Work Breakdown

List hierarchical work packages. Each package should have a local code, bounded outcome, principal artifacts or surfaces, and a completion condition. Prefer deliverable-oriented decomposition over a chronology of small actions.

### Dependencies

State ordering constraints, shared resources, external decisions, and boundaries that prevent packages from being executed independently.

### Completion Mapping

Map work packages back to the Source Plan or objective completion criteria so that omitted scope can be detected.

## Representative valid example

A valid Work Breakdown for a deployment Web interface might contain:

- `WP-01 Broker contract` — define authenticated request/response and deployment authorization boundaries;
- `WP-02 Broker execution adapter` — translate validated requests into fixed deploy-kit CLI invocations;
- `WP-03 WordPress plugin` — expose only permitted deployments and actions to users with the dedicated capability;
- `WP-04 Audit and verification` — record actor, target, branch, commit, result, and verification evidence.

The document links those packages to an accepted deployment-access objective and states that task status is tracked elsewhere.

## Representative invalid or misuse example

The following is not a Work Breakdown:

- today: ask a developer to test;
- tomorrow: fix whatever fails;
- later: deploy production;
- checkbox: done.

That content is an informal TODO list with mutable execution state and no bounded deliverables, dependency model, or completion mapping. It belongs in a task-management surface or should first be reconstructed into a Plan and then decomposed.
