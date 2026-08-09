# Document Type Definition

## Rationale

PDM must remain extensible without teaching every consumer hard-coded rules for every new document class. A `DocumentType` therefore acts as an executable contract: humans can understand why and how the type should be used, while tools can validate and interpret it from machine-readable definitions.

This specification implements the principles **Extensible by definition**, **Human and machine parity** and **Explicit over implicit** from `spec/why-and-principles.md`.

## Purpose

A `DocumentType` is an executable contract describing how documents of that type are identified, interpreted, updated, related, validated and retired.

Human-readable explanations live in Markdown. Machine-readable definitions live in `registry/document-types.yml` and MUST contain equivalent normative rules. Explanatory rationale is mandatory in the human-readable type specification; the registry MAY carry `rationale` or `rationale_ref`, but rationale text itself is not required to be duplicated as machine-enforced data.

## Required machine-readable type fields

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

## Required human-readable type specification

Each DocumentType MUST document:

- Rationale — why the type exists and which PDM failure mode, design principle or project-knowledge need it addresses;
- Purpose — what question the document answers;
- Non-purpose — what it must not be interpreted as;
- interpretation and authority;
- lifecycle semantics;
- update triggers;
- allowed relations;
- required human-readable sections;
- at least one representative valid example and one invalid or misuse example before the type becomes `stable`.

## Semantics

- `id` is globally stable within a PDM major version.
- `version` follows semantic versioning for the type contract.
- `stability` is `provisional`, `stable` or `deprecated`.
- `cardinality` defines whether one or many active documents may occupy the same project scope and role.
- `lifecycle` references the document lifecycle definition.
- `naming` defines the default file name pattern, not document identity.
- `sections` defines body structure required for human readability.
- `interpretation` defines authority, precedence and conflict behavior.
- `update_policy` defines event and time based staleness conditions. Staleness is computed health, not a document lifecycle state; see `spec/core/health-and-staleness.md`.
- `relations` constrains graph edges.
- `validation` defines enforceable checks and severity.
- `repair` defines safe automated or proposed remedies.

## Managed collection types

A type whose body contains independently addressable managed items MUST declare collection semantics rather than reusing the document lifecycle for its entries.

```yaml
item_model: managed
item_lifecycle: backlog_item
```

Managed item identity, lifecycle and item-scoped relations follow `spec/core/collection-item-model.md`.

A type that does not declare `item_model: managed` MUST NOT be assumed to expose stable item addresses merely because its body contains a list or table.

## Creating a new type

A new type MUST be introduced by:

1. adding a registry entry with `stability: provisional`;
2. assigning a stable namespaced ID;
3. writing the human-readable rationale, purpose, non-purpose and interpretation contract;
4. tracing the rationale to `spec/why-and-principles.md` or documenting the new design need explicitly;
5. selecting or defining a document lifecycle;
6. declaring collection item semantics when entries require independent lifecycle or cross-document addressing;
7. defining allowed relations and cardinality;
8. defining update triggers and stale-health behavior;
9. defining validation and repair strategies;
10. adding at least one valid and one invalid example;
11. passing registry validation;
12. promoting to `stable` only after use in at least one materially representative project.

## Compatibility

- Patch changes clarify without changing accepted documents.
- Minor changes may add optional fields, relations or validations that remain backward compatible.
- Major changes alter meaning, required fields, lifecycle, item addressing or compatibility.
- Deprecated types MUST name a replacement or explicitly state that no replacement exists.
- A change that moves information between document-level and item-level lifecycle semantics MUST be treated as a compatibility-sensitive change and accompanied by migration guidance.
