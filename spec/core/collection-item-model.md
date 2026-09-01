# Collection Item Model

## Rationale

Some PDM documents are living collections whose individual entries have their own lifecycle. A backlog is the primary example: the backlog document may remain active for months while individual backlog items move from candidate to accepted, scheduled, promoted, completed or rejected.

Using the item's lifecycle as the document's `status` makes a valid long-lived collection impossible to represent. This specification separates **container lifecycle** from **contained item lifecycle**.

## Container and item identity

A collection document is an ordinary PDM `Document` with its own immutable `id`, lifecycle, ownership and relations.

Each managed item inside the collection MUST have a stable item identifier unique within the collection document. If items may be referenced from other documents, the pair `<document-id>#<item-id>` forms the stable address.

Example:

```yaml
id: namecard-processor-backlog
type: planning.backlog
status: active
```

```yaml
items:
  - item_id: ncp-test-image-join-matrix
    status: promoted
    title: Add automated image join matrix tests
```

## Item lifecycle

The registry MAY define an `item_lifecycle` separately from the document lifecycle.

For `planning.backlog`:

- the document lifecycle is `planning`;
- the item lifecycle is `backlog_item`.

A backlog document SHOULD normally remain `active` while it is the current collection for its scope. Item promotion MUST NOT require the whole backlog document to become `promoted`.

## Candidate intake and conversational capture

`candidate` is the intake state for potential work that has been observed but has not yet been accepted as project work.

A project using `planning.backlog` MAY continuously capture candidate items from conversations, reviews, incident investigation, AI analysis, user reports, tests, or other transient sources. Candidate capture SHOULD favor recall over premature rejection: when it is plausible that an observation represents future work, it may be recorded before root cause, priority, ownership, or implementation scope is known.

Candidate capture has the following semantics:

1. A candidate item is **not a commitment to implement** and MUST NOT by itself change roadmap, release, milestone, or execution status.
2. A candidate item SHOULD preserve enough provenance to reconstruct why it was captured. At minimum this SHOULD include a concise statement of the observed concern and a source/evidence reference when one exists. Implementations MAY additionally record reporter/origin (`user`, `ai`, `test`, `review`, etc.), observation time, confidence, and duplicate links.
3. Human-raised and AI-inferred candidates use the same lifecycle. Origin affects provenance, not authority.
4. Candidate items SHOULD be reconciled for duplication without deleting distinct evidence or independently observed symptoms.
5. Root-cause investigation may refine a candidate in place. A refined candidate SHOULD preserve the original observation or evidence rather than overwrite history in a way that makes the intake reason unrecoverable.
6. Transition from `candidate` to `accepted` means the project has recognized the item as legitimate managed work. Acceptance is the point at which the item becomes part of the project's authoritative backlog rather than merely an intake candidate.
7. Transition from `accepted` to `scheduled` means execution timing or a bounded planning slot has been assigned.
8. Transition to `promoted` means the item has been transferred into a formal planning target such as a plan, milestone, or release plan. Promotion MUST use the structured relations defined below; copying prose without preserving identity is insufficient.
9. A candidate proven irrelevant, duplicated without independent value, or intentionally declined SHOULD transition to `rejected` rather than disappear silently.

This model intentionally does not make conversation logs themselves PDM Documents. Conversation, issue trackers, test logs and similar sources remain external evidence/intake surfaces; the managed backlog item is the stable project identity that survives those transient sources.

## Item relations

Relations that concern a specific collection item MUST identify that item explicitly.

```yaml
relations:
  - type: promoted_to
    source_item: ncp-test-image-join-matrix
    target: namecard-processor-v0-1-release-plan
    target_item: ncp-test-image-join-matrix
```

A string embedded only in free-form `evidence` is not sufficient as the canonical machine-readable item linkage.

Implementations MAY retain human-readable evidence in addition to structured item addressing.

## Promotion integrity

When an item is promoted:

1. the source item MUST transition according to its item lifecycle;
2. the source relation MUST record `source_item`;
3. the target SHOULD record an inverse `promoted_from` relation with `target_item` or an equivalent structured item reference;
4. duplicate active promotions of the same item MUST be reported unless the type explicitly permits fan-out;
5. completion or cancellation of the target MUST trigger review of the source item.

## Applicability

The collection item model is reusable for other document types that contain independently addressable entries. A new type MUST declare whether its items are merely prose/list content or managed PDM collection items.
