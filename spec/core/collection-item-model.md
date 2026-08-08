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
