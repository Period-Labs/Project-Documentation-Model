# Audit and Repair

## Rationale

PDM is intended to preserve project meaning over time, not merely validate individual files. Individually valid documents can still form an unsafe graph when supersession is incomplete, promotions are half-applied, dependencies have changed, translations drift from canonical content, or parallel executors used incompatible revisions.

This specification implements **Detect before break**, **Repair with evidence**, **Preserve before interpret** and **Revision-aware collaboration** from `spec/why-and-principles.md`.

## Purpose

PDM audit detects documentation graph states that are individually valid but collectively inconsistent, stale or incomplete. Repair converts findings into deterministic changes or reviewable proposals.

## Finding model

```yaml
code: PDM-LIFECYCLE-001
severity: error
document: old-release-plan
message: Superseded document remains active.
evidence:
  relation_from: current-release-plan
  relation_type: supersedes
repair:
  mode: automatic
  action: transition
  target_status: superseded
```

Every finding MUST have a stable code, severity, evidence and supported repair mode.

## Required audits

### Supersession integrity

When document A `supersedes` document B:

- B MUST transition to `superseded` unless the relation is explicitly partial;
- B MUST contain or receive the inverse `superseded_by` relation;
- A and B MUST have compatible type roles;
- active singleton conflicts MUST be reported;
- supersession cycles MUST be errors.

Safe repair MAY add the inverse relation and transition B. Content deletion is never automatic.

### Backlog promotion integrity

Backlog promotion is an item-level operation when the backlog declares `item_model: managed`; it MUST NOT transition the backlog document itself to an item lifecycle state.

When a backlog item is promoted into a plan, milestone, release plan or implementation record:

- the source item MUST have a stable `item_id`;
- the source item MUST transition according to the declared `item_lifecycle`;
- the source relation MUST record `source_item` rather than relying only on free-form evidence;
- the target MUST record `promoted_from` with an equivalent structured item reference when the target contains independently addressable items;
- duplicate active promotions of the same source item MUST be reported unless fan-out is explicitly permitted;
- completion or cancellation of the target SHOULD trigger review of the source item;
- the backlog document MAY remain `active` while any of its items are candidate, scheduled, promoted, completed or rejected.

Repair MAY propose or apply missing inverse relations and item lifecycle transitions when the target is unambiguous. Audit MUST report legacy promotion links that can only be inferred from free-form `evidence` as migration candidates rather than treating them as canonical structured linkage.

### Staleness and health

Staleness is computed health, not a lifecycle transition. The rules in `spec/core/health-and-staleness.md` apply.

A document becomes non-healthy when an update trigger has occurred after its last acknowledged revision, a review cycle has elapsed, or a related authoritative document changed incompatibly.

Audit MUST distinguish:

- `healthy`: no known review requirement;
- `possibly_stale`: evidence exists but human judgment is required;
- `stale`: the type contract defines a deterministic review/update requirement;
- `invalid`: the document cannot be interpreted safely.

Audit MUST NOT rewrite `status` merely to represent stale health.

### Translation companion integrity

Translation Companions are non-authoritative representations of canonical PDM Documents. Audit MUST keep translation findings separate from canonical Document lifecycle/health findings.

For each Translation Companion, audit MUST verify:

- its metadata validates against `schemas/translation-companion.schema.json`;
- `translation_of` resolves to exactly one canonical PDM Document;
- the translation path mirrors the canonical relative path under the configured locale root;
- it does not introduce its own `id`, `type`, `status`, `relations`, or other independent PDM graph identity;
- the recorded canonical translation basis is not older than a material canonical change when drift detection can be determined.

A missing canonical target is an error. A path mismatch is a naming/conformance finding. A canonical change after the recorded translation basis produces translation drift and SHOULD normally be a warning/review requirement, not a canonical Document `stale` transition.

Safe automatic repair MAY:

- update a deterministic translation path or `canonical_file` pointer after an unambiguous canonical rename/move;
- refresh machine metadata such as the canonical path when substantive translated content is unaffected.

Automatic repair MUST NOT:

- rewrite translated prose merely because the canonical document changed;
- mark the canonical Document lifecycle/health to represent translation drift;
- generate a new translation and silently claim it was human-reviewed;
- change canonical meaning to match an outdated translation.

Translation regeneration/review belongs to an explicit translation workflow. A tool MAY propose a new translation patch, but substantive translated body replacement is not a Core `repair --safe` action.

### Orphan and unknown documents

A newly discovered document MUST NOT be discarded because its type or relations are unknown.

The importer MUST:

1. assign or request a stable ID;
2. classify it as a registered type or `provisional.unknown`;
3. record discovery evidence including path, title and nearby links;
4. infer candidate relations with confidence scores;
5. retain zero, one or multiple candidates without asserting uncertain edges;
6. emit a reviewable classification finding.

```yaml
relation_candidates:
  - type: implements
    target: deployment-plan
    confidence: 0.72
    evidence: "Document links to deployment-plan.md and repeats its objective"
```

Candidate relations are non-authoritative until accepted.

A Translation Companion with a valid translation envelope MUST NOT be classified as `provisional.unknown` merely because it is not a PDM Document. Its canonical target is resolved through `translation_of` instead.

### Broken references

Missing relation targets are errors unless the relation is explicitly external. Path-only links SHOULD be resolved to document IDs and reported when ambiguous.

For managed collection relations, missing `source_item` or `target_item` references are errors when the relation semantically addresses a specific item.

Translation `translation_of` target resolution is validated separately from PDM Relations and MUST NOT be materialized as an ordinary authoritative relation edge.

### Parallel update conflicts

Audit MUST report:

- two active singleton documents for the same scope;
- incompatible concurrent lifecycle transitions;
- updates based on an obsolete source revision;
- divergent documents sharing a historical ID;
- type registry changes not reflected in dependent documents;
- item promotions or item state changes based on an obsolete collection revision;
- translation work based on an obsolete canonical revision when the companion records a revision basis and the canonical source has materially changed.

## Repair modes

- `automatic`: deterministic, reversible metadata changes only;
- `proposed`: emits a patch or change set for review;
- `manual`: explains why human interpretation is required.

Automatic repair MUST never rewrite substantive body content, infer a destructive state transition from weak evidence or delete history.

Automatic repair MAY materialize deterministic inverse relations, structured item references, translation path metadata, and computed health findings, provided the source evidence is unambiguous.

## Command contract

A conforming implementation SHOULD provide:

```text
pdm audit [path]
pdm audit --format json
pdm repair --safe
pdm repair --finding PDM-LIFECYCLE-001
pdm classify <document>
pdm relations suggest <document>
```

Exit codes:

- `0`: no errors;
- `1`: warnings only when strict mode is enabled;
- `2`: validation or graph errors;
- `3`: repair conflict or unsafe operation refused.
