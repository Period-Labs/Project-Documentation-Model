# Orchestrate Integration Contract

## Rationale

PDM must support project work performed by multiple human and AI executors without allowing each executor to reconstruct project truth independently. Orchestrate therefore consumes PDM as a typed, revision-aware documentation graph rather than as an unstructured directory of Markdown files.

This contract implements the principles **Explicit over implicit**, **Detect before break**, **Human and machine parity**, **Revision-aware collaboration**, and **Recoverable development**.

## Scope

This specification defines the minimum information Orchestrate MAY rely on and the minimum safety guarantees a PDM-aware Orchestrate integration MUST preserve. It does not define Orchestrate's internal architecture, command syntax, scheduling policy, executor selection, or run-archive format.

PDM Core specification readiness and Orchestrate implementation readiness are separate concerns. Core is specification-ready when this contract is sufficient to implement a conforming adapter; the Orchestrate repository may adopt the contract incrementally.

## Read contract

Orchestrate MUST be able to resolve, at minimum:

- canonical document identity (`id`);
- document type and type version;
- lifecycle status;
- computed health;
- owners;
- relations and relation targets;
- managed collection item addresses where declared;
- current canonical source revision;
- applicable interpretation and update policies;
- unresolved classification or relation findings;
- associated Translation Companion metadata when a human-facing locale representation is requested.

Orchestrate MUST NOT infer authority from directory location or filename alone.

### Translation Companion read boundary

A Translation Companion MAY be presented to a human executor for readability, but it MUST NOT replace the canonical Document as the authoritative execution input.

When a translated representation is included in context:

- `translation_of` MUST resolve to the canonical Document already present or resolvable in the context graph;
- canonical lifecycle, health, relations, and update policy MUST come from the canonical Document;
- translation drift MUST be surfaced when known;
- stale translation MUST NOT make the canonical Document stale by itself;
- a translated summary or body MUST remain traceable to both the canonical Document ID/revision and the Translation Companion revision/basis.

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

A locale-aware context MAY additionally record the representation used for presentation:

```yaml
presentation_locale: ja-JP
translation_companions:
  - translation_of: image-processing-spec
    path: translations/ja-JP/image-processing-spec.md
    revision: 991ab42
    canonical_revision: a99bc12
    drift: false
```

The canonical revision remains the concurrency/authority reference. Translation Companion revision is additional presentation provenance.

## Write contract

Before applying a documentation write, Orchestrate or its executor MUST compare the revision originally read with the current revision.

If any canonical Document materially used by the executor changed after context generation, the write MUST NOT be treated as conflict-free. The implementation MUST either:

1. regenerate context and re-evaluate the change;
2. perform an explicit merge using current source content; or
3. refuse the write and emit a concurrency finding.

Blind overwrite is non-conforming.

If only a Translation Companion changed, canonical-document writes MAY proceed subject to normal canonical revision checks. Translation updates still require their own current-revision check and MUST NOT overwrite a newer translation blindly.

## Health gating

`health` is computed independently from lifecycle status.

Orchestrate MAY use the following default safety interpretation unless a profile overrides it:

- `healthy`: safe to use subject to normal revision checks;
- `possibly_stale`: usable for exploration, but execution SHOULD surface the warning;
- `stale`: MUST NOT be silently treated as current normative truth;
- `invalid`: MUST NOT be used as authoritative execution input.

A document with `status: active` and `health: stale` remains active but requires reconciliation before authoritative use.

Translation drift is a representation finding and follows the Translation Companion rules rather than canonical document health gating.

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

A pull request, issue, TODO comment, chat message, execution note, or verification log MAY be evidence for such a lifecycle update but MUST NOT replace the managed item address.

## Parallel execution

For parallel executors, Orchestrate MUST detect at least:

- overlapping writes to the same canonical Document;
- writes to documents sharing singleton scope;
- changes to a dependency after another executor's context was generated;
- incompatible lifecycle transitions;
- registry changes that alter interpretation of in-flight documents;
- duplicate promotion or supersession attempts.

Translation Companion writes SHOULD also detect overlapping writes to the same locale representation. Such conflicts remain representation conflicts unless the canonical Document is also changed.

Detection does not require automatic conflict resolution.

## Development continuity contract

A PDM-aware Orchestrate integration SHOULD preserve the boundary defined by `spec/development-continuity.md`.

For active or unfinished Work, Orchestrate SHOULD be able to determine or surface as unknown:

- durable Work identity;
- current intent and governing PDM context;
- latest reliable checkpoint or recovery boundary;
- completed versus incomplete scope;
- verified versus unverified scope;
- interruption, blocker, failure, or uncertainty state;
- next safe action or the observation/decision required before continuation.

Actor/session lifetime MUST NOT be treated as Work lifetime.

Executor self-report MUST NOT be the sole completion authority. Orchestrate SHOULD support independent Evaluation and a separate Integration decision where the applicable workflow requires them.

Cross-project Repositories views MAY cache and project this information but MUST NOT become a second project-local authority. Any such projection SHOULD be disposable and rebuildable.

## Context completion review

At executor completion, Orchestrate SHOULD evaluate whether execution implies documentation updates.

At minimum, it SHOULD check:

- completed plan or release-plan state;
- promoted backlog item state;
- changed requirements or behavior requiring specification review;
- changed deployment procedure requiring runbook review;
- validation evidence requiring test or acceptance documentation review;
- new documents with unresolved relations;
- canonical changes that make an associated Translation Companion stale;
- explicitly identified unfinished or follow-up work that exists only in PR text, issue text, TODO comments, execution notes, chat/handoff text, or Verification Artifacts.

For explicit unfinished or follow-up work intended to remain part of the project, completion review SHOULD propose one of:

1. link to an existing managed Backlog item;
2. create a new managed Backlog item;
3. promote the work into an appropriate Planning target with structured promotion relations; or
4. record an explicit rejection/cancellation/archive disposition where applicable.

A merged PR, closed issue, green Verification Artifact, or executor statement of completion MUST NOT by itself force a Planning document or managed item to `completed`; the applicable completion criteria and lifecycle must be evaluated.

The result MAY be a proposed PDM change set rather than an automatic write.

## Verification execution boundary

Orchestrate SHOULD preserve the boundary defined by `spec/verification-and-evidence.md`:

- PDM Documents define verification intent and maintained project knowledge;
- Verification Procedures are executable implementation artifacts;
- Verification Artifacts are execution evidence;
- durable meaning discovered from evidence is reconstructed into the appropriate DocumentType instead of treating the raw artifact as Documentation authority.

Orchestrate MAY store or index procedure/evidence provenance, but doing so does not automatically add those artifacts to the PDM Document graph.

## Current Orchestrate adoption boundary

The current Orchestrate project already provides project registry, Git-state context, handoff generation, executor planning, and execution archives. Those capabilities are compatible foundations but do not by themselves satisfy this PDM adapter contract.

A conforming PDM integration still requires explicit PDM graph resolution, canonical document/revision capture, registry revision capture, health/findings handling, managed-item addressing, and Translation Companion provenance/drift handling.

Implementation of those capabilities belongs to Orchestrate. Their absence does not weaken this Core contract or require PDM to model current Orchestrate internals as normative semantics.

## Conformance boundary

PDM defines the contract, not the Orchestrate command syntax. A conforming Orchestrate adapter MUST expose equivalent capabilities for:

- graph/context resolution;
- canonical revision capture;
- registry revision capture;
- health-aware filtering;
- audit findings;
- managed collection item addressing;
- locale-aware Translation Companion presentation without authority duplication;
- safe proposed updates;
- development-continuity and recovery-state inspection;
- completion-time documentation, future-work reconciliation, and translation-drift review.

Exact CLI names remain an Orchestrate implementation concern.
