# Health and Staleness

## Rationale

PDM separates a document's lifecycle from its current health. A document can remain `active` while becoming stale because a dependency changed, a review window elapsed, or new evidence appeared. Treating `stale` as a lifecycle status conflates semantic state with an audit result and makes repair ambiguous.

This specification exists to preserve the distinction between **what a document is doing in its lifecycle** and **whether it can currently be trusted without review**.

## Health model

Health is computed by validation and audit. It is not an author-managed lifecycle transition.

A conforming implementation MUST expose one of:

- `healthy` — no known issue requires review;
- `possibly_stale` — evidence suggests review may be required, but human interpretation is needed;
- `stale` — a deterministic type or update-policy rule says the document requires review or update;
- `invalid` — the document cannot be safely interpreted under the current PDM contract.

Health MAY be materialized in generated output or caches, but it MUST be reproducible from source documents, registry rules and revision evidence.

## Required evidence

Each non-healthy result MUST carry evidence and a stable finding code. Examples include:

- review cycle elapsed;
- dependency revision newer than the last acknowledged revision;
- referenced normative document superseded;
- required inverse relation missing;
- source revision changed during parallel execution;
- type contract changed incompatibly.

## Lifecycle interaction

Lifecycle state MUST NOT automatically change only because health becomes stale.

Examples:

- `active + stale` is valid and means the document remains current in role but requires review;
- `superseded + healthy` is valid and means historical linkage is consistent;
- `draft + invalid` is valid and means the draft cannot yet be safely interpreted.

A repair MAY propose a lifecycle transition when the evidence also proves a lifecycle event, such as an explicit `supersedes` relation. Staleness alone is insufficient.

## Update acknowledgement

When a stale trigger has been reviewed without substantive body changes, tools MUST allow the review to be acknowledged without fabricating a semantic edit. An implementation SHOULD record the reviewed source revisions or finding codes that were acknowledged.

## Conformance

A conforming registry MUST NOT include `stale` solely as a lifecycle state for knowledge freshness. Type-specific domains MAY use a word with similar spelling only when it has a distinct domain meaning and this is explicitly documented.
