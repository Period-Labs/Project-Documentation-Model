# PDM Interoperability Profile: Open Knowledge Format

## Purpose

This profile defines how Project Documentation Model (PDM) relates to the Open Knowledge Format (OKF) without making PDM depend on OKF as its native storage model.

PDM defines documentation semantics: document types, stable identity, lifecycle, health, relations, collections, validation, migration and repair.

OKF defines an interchange format for portable knowledge bundles. The current OKF specification represents concepts as Markdown files with YAML frontmatter and intentionally leaves the producer's content model largely open.

PDM and OKF therefore operate at different layers and SHOULD be treated as complementary rather than competing models.

## Compatibility boundary

PDM conformance does not require OKF conformance.

OKF conformance does not imply PDM conformance.

A PDM implementation MAY provide an OKF producer, consumer, importer or exporter. Such tooling MUST preserve the distinction between:

- PDM-native semantics that have an OKF representation;
- PDM-native semantics that require an extension or sidecar representation;
- OKF metadata that has no direct PDM semantic equivalent.

Lossy mapping MUST be explicit. A tool MUST NOT silently claim round-trip compatibility when stable identity, lifecycle, relation semantics, collection-item semantics, health, or other PDM meaning would be lost.

## Current OKF reference

This profile is written against the public OKF specification family current as of OKF v0.2.

OKF v0.1 established the portable Markdown + YAML bundle model and requires a `type` field for concepts. OKF v0.2 adds optional provenance, verification, lifecycle and freshness vocabulary such as `generated`, `verified`, `sources`, `status`, and `stale_after` while remaining backward-compatible.

PDM SHOULD treat the OKF version as an external compatibility target rather than embedding OKF version-specific behavior into PDM Core.

Official references:

- https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing
- https://cloud.google.com/blog/products/data-analytics/okf-v0-2-adds-trust-signals
- https://github.com/GoogleCloudPlatform/knowledge-catalog/tree/main/okf

## PDM Native and OKF Compatible

### PDM Native

A PDM-native document participates fully in the PDM model and registry.

Its authoritative meaning is defined by PDM regardless of whether the underlying representation is Markdown, another text format, generated data, or an external system.

### OKF Compatible

An OKF-compatible PDM representation is an interchange representation that can be consumed as an OKF bundle while retaining enough metadata to reconstruct the required PDM meaning.

OKF compatibility MAY be implemented through:

- standard OKF fields;
- additional producer-defined frontmatter fields permitted by OKF;
- bundle-relative linked concepts;
- an explicit PDM extension namespace;
- a sidecar manifest when necessary.

The chosen mapping MUST be documented and deterministic.

## Mapping principles

### Type

OKF requires `type`. A PDM exporter SHOULD map the PDM `DocumentType` to an OKF `type` value in a stable and reversible way.

An importer MUST NOT assume that an arbitrary OKF `type` is already a registered PDM DocumentType. Unknown types enter normal PDM classification or Migration handling.

### Identity

OKF concept identity is path-oriented, while PDM document identity is stable and MUST survive path movement.

A conforming PDM-to-OKF mapping therefore MUST preserve the PDM stable document ID separately from the OKF path identity.

Path alone MUST NOT replace PDM stable identity.

### Lifecycle

OKF v0.2 `status` uses a small lifecycle vocabulary such as `draft`, `stable`, and `deprecated`. PDM lifecycle is type-defined and may be richer.

A tool MAY map compatible lifecycle states, but MUST preserve the original PDM lifecycle state when the mapping is not one-to-one.

PDM `health` MUST NOT be collapsed into OKF lifecycle `status`.

### Freshness and health

OKF `stale_after` is an explicit freshness signal. PDM health and staleness are computed according to PDM policy and remain conceptually separate from lifecycle.

An exporter MAY derive or emit `stale_after` when a deterministic PDM policy supports it. An importer MAY use `stale_after` as evidence, but MUST NOT treat it as equivalent to PDM computed health without applying PDM rules.

### Provenance and verification

OKF v0.2 `sources`, `generated`, and `verified` provide useful interchange signals for provenance and trust.

PDM tooling SHOULD preserve these signals when importing OKF. Where PDM has authoritative evidence, revision, audit, or verification semantics, exporters SHOULD map them only when the meaning is compatible and SHOULD retain richer PDM semantics separately when needed.

### Relations

OKF permits ordinary Markdown links to form a concept graph. PDM relations are typed semantic edges with registered meaning and constraints.

A Markdown link MUST NOT automatically become a PDM Relation.

An exporter SHOULD emit navigable links where useful, but typed PDM relation identity and semantics MUST be preserved separately if round-trip reconstruction is required.

### Collections and item identity

PDM managed collections may contain items with stable identity, lifecycle, and item-scoped relations. OKF does not by itself guarantee equivalent collection-item semantics.

Exporters MUST preserve item identity and lifecycle explicitly when exporting managed PDM collections. Flattening collection items into prose is lossy and MUST be reported as such.

## Import into PDM

An OKF bundle is a valid Migration or import source, not automatically authoritative Project Documentation.

Import MUST evaluate meaning rather than accepting OKF conformance as evidence of PDM authority.

An importer SHOULD:

1. inventory OKF concepts and bundle structure;
2. preserve OKF provenance and trust metadata;
3. resolve known PDM mappings where deterministic;
4. classify unknown concept types through normal PDM rules;
5. reconstruct authoritative Project Documentation where appropriate;
6. retain project-specific or non-authoritative material as Aside;
7. record ambiguous or unsupported semantics as Feedback Candidates rather than inventing repository-local PDM meaning.

## Export from PDM

A PDM exporter MAY produce an OKF bundle for exchange with agents, catalogs, repositories, or other tools.

An exporter claiming round-trip compatibility MUST preserve at least:

- PDM stable document ID;
- PDM DocumentType identity;
- lifecycle state where semantically significant;
- typed relations required for reconstruction;
- managed collection item identities and states;
- any PDM semantics that cannot be reconstructed from standard OKF fields alone.

If the target consumer only needs a readable knowledge bundle, a deliberately lossy export MAY be provided, but MUST be labeled as such.

## Interoperability feedback

External formats are expected to evolve. PDM SHOULD treat incompatibilities, useful external vocabulary, and recurring mapping patterns as Interoperability Feedback Candidates.

A compatibility finding MAY propose:

- a shared mapping profile;
- a PDM extension namespace;
- a new import/export rule;
- adoption of an external provenance or verification concept;
- a clarification that two superficially similar concepts must remain distinct.

External vocabulary SHOULD NOT be copied into PDM Core solely because it exists in another specification. Promotion requires the same generalization and review discipline as other PDM changes.
