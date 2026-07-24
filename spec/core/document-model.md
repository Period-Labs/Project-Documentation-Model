# Core Document Model

## Purpose

The Core Document Model defines the minimum structure shared by every PDM document. It is independent of storage location and document family.

## Identity

Every managed document MUST have a persistent `id`. Relations MUST target document IDs, not paths. Renaming or moving a file MUST NOT change its ID.

A document declares its type and type version separately from its file name.

```yaml
pdm_version: "0.1"
document:
  id: worker-cancellation-history-plan
  type: planning.plan
  type_version: "1.0.0"
  title: Worker cancellation history implementation plan
```

## Required metadata

Every managed document MUST provide:

- `pdm_version`
- `document.id`
- `document.type`
- `document.type_version`
- `document.title`
- `lifecycle.status`
- `lifecycle.created_at`
- `lifecycle.updated_at`

The following metadata is conditionally required by type or trait:

- `ownership.owner`
- `lifecycle.review_at`
- `relations`
- `provenance`
- `execution_context`

## Lifecycle and health

Lifecycle status describes the author's declared state. Health describes a computed audit result. They MUST NOT be conflated.

Example lifecycle states:

- `draft`
- `proposed`
- `active`
- `blocked`
- `completed`
- `cancelled`
- `deprecated`
- `superseded`
- `archived`

Example computed health values:

- `healthy`
- `warning`
- `stale`
- `invalid`
- `unresolved`

A document MAY be `active` and simultaneously `stale`.

## Relations

Relations are directed edges between persistent document IDs.

```yaml
relations:
  - type: promoted_from
    target: worker-cancellation-history-backlog
  - type: realizes
    target: worker-cancellation-history-requirement
```

A relation MAY include evidence, confidence, validity period, and origin when the relation is inferred rather than explicitly authored.

## Provenance

PDM distinguishes source content from interpretation. Automated agents MUST record whether a value was authored, imported, inferred, or repaired.

```yaml
provenance:
  created_by: human
  last_updated_by: executor:claude-code
  source:
    type: conversation
    reference: external
```

## Unknown and unmanaged documents

A document lacking a known type or relation MUST NOT be discarded or silently coerced into an existing type. It enters an unresolved discovery state until classified.

```yaml
discovery:
  type_status: unresolved
  relation_status: unresolved
  candidates: []
```

Unknown documents are warnings by default. A profile MAY elevate them to errors.

## Revision safety

Execution contexts MUST be able to pin document revisions. An executor completing work against changed inputs MUST trigger re-audit before integration.

```yaml
execution_context:
  generated_at: 2026-07-24T10:00:00+09:00
  documents:
    - id: cancellation-history-requirement
      revision: 4f23a91
    - id: cancellation-history-plan
      revision: 91ba220
```
