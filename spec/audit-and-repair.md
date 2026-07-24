# Audit and Repair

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

When a backlog item is promoted into a plan, milestone, release plan or implementation record:

- the source backlog document or item MUST record `promoted_to`;
- the target MUST record `promoted_from`;
- the source state MUST become `promoted`, `scheduled` or another lifecycle-approved state;
- duplicate active promotions MUST be reported;
- completion of the target SHOULD trigger review of the source.

Repair MAY propose or apply missing inverse relations and lifecycle transitions when the target is unambiguous.

### Staleness

A document is stale when an update trigger has occurred after `updated_at`, a review cycle has elapsed, or a related authoritative document changed incompatibly.

Audit MUST distinguish:

- `possibly_stale`: evidence exists but human judgment is required;
- `stale`: the type contract defines a deterministic violation;
- `invalid`: the document cannot be interpreted safely.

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

### Broken references

Missing relation targets are errors unless the relation is explicitly external. Path-only links SHOULD be resolved to document IDs and reported when ambiguous.

### Parallel update conflicts

Audit MUST report:

- two active singleton documents for the same scope;
- incompatible concurrent lifecycle transitions;
- updates based on an obsolete source revision;
- divergent documents sharing a historical ID;
- type registry changes not reflected in dependent documents.

## Repair modes

- `automatic`: deterministic, reversible metadata changes only;
- `proposed`: emits a patch or change set for review;
- `manual`: explains why human interpretation is required.

Automatic repair MUST never rewrite substantive body content, infer a destructive state transition from weak evidence or delete history.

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
