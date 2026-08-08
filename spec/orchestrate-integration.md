# Orchestrate Integration Contract

## Rationale

PDM must support project work performed by multiple human and AI executors without allowing each executor to reconstruct project truth independently. Orchestrate therefore consumes PDM as a typed, revision-aware documentation graph rather than as an unstructured directory of Markdown files.

This contract implements the principles **Explicit over implicit**, **Detect before break**, **Human and machine parity**, and **Revision-aware collaboration**.

## Scope

This specification defines the minimum information Orchestrate MAY rely on and the minimum safety guarantees a PDM-aware Orchestrate integration MUST preserve. It does not define Orchestrate's internal architecture or scheduling policy.

## Read contract

Orchestrate MUST be able to resolve, at minimum:

- document identity (`id`);
- document type and type version;
- lifecycle status;
- computed health;
- owners;
- relations and relation targets;
- managed collection item addresses where declared;
- current source revision;
- applicable interpretation and update policies;
- unresolved classification or relation findings.

Orchestrate MUST NOT infer authority from directory location or filename alone.

## Context contract

An execution context MUST record the exact revisions used to prepare work.

```yaml
pdm_context_version: "0.1"
generated_at: 2026-08-09T00:00:00+09:00
project: namecard-processor
objective: implement-test-image-join-matrix
root_documents:
  - id: namecard-processor-v0-1-release-plan
    revision: 8a41d10
resolved_documents:
  - id: image-processing-spec
    type: specification.core
    revision: a99bc12
    health: healthy
  - id: namecard-processor-backlog
    item_id: ncp-test-image-join-matrix
    revision: 6bc1120
    health: healthy
registry_revision: f11ac33
```

The context MAY contain rendered summaries, but summaries MUST remain traceable to source document IDs and revisions.

## Write contract

Before applying a documentation write, Orchestrate or its executor MUST compare the revision originally read with the current revision.

If any document materially used by the executor changed after context generation, the write MUST NOT be treated as conflict-free. The implementation MUST either:

1. regenerate context and re-evaluate the change;
2. perform an explicit merge using current source content; or
3. refuse the write and emit a concurrency finding.

Blind overwrite is non-conforming.

## Health gating

`health` is computed independently from lifecycle status.

Orchestrate MAY use the following default safety interpretation unless a profile overrides it:

- `healthy`: safe to use subject to normal revision checks;
- `possibly_stale`: usable for exploration, but execution SHOULD surface the warning;
- `stale`: MUST NOT be silently treated as current normative truth;
- `invalid`: MUST NOT be used as authoritative execution input.

A document with `status: active` and `health: stale` remains active but requires reconciliation before authoritative use.

## Unresolved knowledge

Unknown documents and uncertain relations MUST remain visible to Orchestrate.

Orchestrate MAY suggest classification or relations, but MUST distinguish:

- accepted graph edges;
- provisional documents;
- candidate relations;
- confidence and evidence.

Candidate relations MUST NOT be promoted to authoritative relations solely because an executor used them as contextual hints.

## Managed collection items

When a task originates from a managed collection item, Orchestrate MUST address the item structurally as `<document-id>#<item-id>` or equivalent fields.

Promotion, completion, cancellation and supersession that affect an item MUST update or propose updates to the source item lifecycle according to the registered `item_lifecycle`.

## Parallel execution

For parallel executors, Orchestrate MUST detect at least:

- overlapping writes to the same document;
- writes to documents sharing singleton scope;
- changes to a dependency after another executor's context was generated;
- incompatible lifecycle transitions;
- registry changes that alter interpretation of in-flight documents;
- duplicate promotion or supersession attempts.

Detection does not require automatic conflict resolution.

## Context completion review

At executor completion, Orchestrate SHOULD evaluate whether execution implies documentation updates.

At minimum, it SHOULD check:

- completed plan or release-plan state;
- promoted backlog item state;
- changed requirements or behavior requiring specification review;
- changed deployment procedure requiring runbook review;
- validation evidence requiring test or acceptance documentation review;
- new documents with unresolved relations.

The result MAY be a proposed PDM change set rather than an automatic write.

## Conformance boundary

PDM defines the contract, not the Orchestrate command syntax. A conforming Orchestrate adapter MUST expose equivalent capabilities for:

- graph/context resolution;
- revision capture;
- health-aware filtering;
- audit findings;
- safe proposed updates;
- completion-time documentation review.

Exact CLI names remain an Orchestrate implementation concern.
