# Document Type Definition

## Purpose

A `DocumentType` is an executable contract describing how documents of that type are identified, interpreted, updated, related, validated and retired.

Human-readable explanations live in Markdown. Machine-readable definitions live in `registry/document-types.yml` and MUST contain equivalent normative rules.

## Required type fields

```yaml
id: planning.plan
version: 0.1.0
title: Plan
summary: Describes how to achieve a bounded objective.
kind: planning
stability: stable
cardinality:
  scope: many
lifecycle: planning
naming:
  pattern: "{subject}-plan.md"
  subject_required: true
sections:
  required: [Objective, Scope, Steps, Dependencies, Completion]
interpretation:
  normative: false
  precedence: latest-active
update_policy:
  triggers:
    - dependency-changed
    - scope-changed
    - completion-state-changed
  review_cycle: P14D
relations:
  allowed:
    - implements
    - depends_on
    - promoted_from
    - supersedes
validation:
  severity_on_stale: error
repair:
  strategies:
    - mark-stale
    - propose-update
    - propose-supersession
```

## Semantics

- `id` is globally stable within a PDM major version.
- `version` follows semantic versioning for the type contract.
- `stability` is `provisional`, `stable` or `deprecated`.
- `cardinality` defines whether one or many active documents may occupy the same project scope and role.
- `lifecycle` references a lifecycle definition.
- `naming` defines the default file name pattern, not document identity.
- `sections` defines body structure required for human readability.
- `interpretation` defines authority, precedence and conflict behavior.
- `update_policy` defines event and time based staleness conditions.
- `relations` constrains graph edges.
- `validation` defines enforceable checks and severity.
- `repair` defines safe automated or proposed remedies.

## Creating a new type

A new type MUST be introduced by:

1. adding a registry entry with `stability: provisional`;
2. assigning a stable namespaced ID;
3. defining purpose, non-purpose and required sections;
4. selecting or defining a lifecycle;
5. defining allowed relations and cardinality;
6. defining update triggers and stale behavior;
7. defining validation and repair strategies;
8. adding at least one valid and one invalid example;
9. passing registry validation;
10. promoting to `stable` only after use in at least one project.

## Compatibility

- Patch changes clarify without changing accepted documents.
- Minor changes may add optional fields, relations or validations.
- Major changes alter meaning, required fields, lifecycle or compatibility.
- Deprecated types MUST name a replacement or explicitly state that no replacement exists.
