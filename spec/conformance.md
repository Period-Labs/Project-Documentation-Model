# PDM Core Conformance

## Rationale

A specification is not operationally stable if different implementations can accept contradictory graph states while each claims compliance. PDM Core therefore defines conformance in terms of observable validation and audit behavior, not only file formats.

## Conformance levels

### Reader

A conforming Reader MUST:

- parse the PDM metadata envelope;
- distinguish canonical PDM Documents from translation companions before graph construction;
- parse translation companion metadata when present;
- resolve registered document types and lifecycles;
- preserve unknown fields it does not understand;
- distinguish lifecycle status from computed health;
- expose accepted relations separately from candidate relations;
- preserve managed collection item addresses.

### Validator

A conforming Validator MUST additionally:

- parse managed Markdown document front matter and body structure;
- validate document metadata against `schemas/document.schema.json`;
- enforce registered `sections.required` against Markdown headings and reject empty required sections;
- enforce declarative `validation.content.required_markers` rules when a DocumentType defines them;
- validate translation companion metadata against `schemas/translation-companion.schema.json`;
- validate the registry against `schemas/registry.schema.json`;
- verify type-to-lifecycle references;
- verify lifecycle initial, terminal and transition states exist;
- verify inverse relation registrations are coherent;
- verify each document status belongs to its document lifecycle;
- verify managed item statuses belong to their item lifecycle;
- enforce document ID uniqueness and relation target resolution;
- verify each translation companion resolves `translation_of` to exactly one canonical PDM Document;
- verify translation companion path/filename mirrors the canonical file under the configured locale root;
- ensure translation companions are excluded from canonical document cardinality and identity checks.

### Auditor

A conforming Auditor MUST additionally detect the Core graph findings defined below and reproduce the expectations in `fixtures/core-cases.yml`.

Auditors SHOULD detect translation drift when the canonical document has changed after the translation basis recorded by the companion.

### Repairer

A conforming Repairer MUST additionally respect `spec/audit-and-repair.md`: automatic repair is limited to deterministic, reversible metadata changes and MUST NOT rewrite substantive body content or delete history. Translation text MUST NOT be automatically regenerated as a Core repair merely from a drift finding unless a separate translation workflow explicitly authorizes it.

## Core finding codes

Finding codes are stable machine-facing identifiers. Message wording MAY change without changing the code.

### Schema and registry

- `PDM-SCHEMA-DOCUMENT-INVALID` — document envelope violates the document schema.
- `PDM-SCHEMA-TRANSLATION-INVALID` — translation companion envelope violates the translation schema.
- `PDM-SCHEMA-REGISTRY-INVALID` — registry violates `schemas/registry.schema.json`.
- `PDM-REGISTRY-LIFECYCLE-STATE-MISSING` — lifecycle initial, terminal, transition source, or transition target references a state absent from that lifecycle's `states`.
- `PDM-REGISTRY-LIFECYCLE-REFERENCE-MISSING` — a document type or managed item model references an unregistered lifecycle.
- `PDM-REGISTRY-RELATION-REFERENCE-MISSING` — a document type allows an unregistered relation type.
- `PDM-REGISTRY-INVERSE-INCOHERENT` — relation inverse definitions do not point back coherently or conflict with symmetric semantics.
- `PDM-REGISTRY-NAMING-INVALID` — a registered naming pattern is not valid under `spec/naming.md`.
- `PDM-REGISTRY-TYPE-DEFINITION-INVALID` — a type definition violates the semantic contract in `spec/core/document-type-definition.md` after schema validation.

### Document content

- `PDM-CONTENT-FRONT-MATTER-MISSING` — a managed Markdown document does not expose the required YAML metadata envelope.
- `PDM-CONTENT-FRONT-MATTER-INVALID` — YAML front matter cannot be parsed as a mapping.
- `PDM-CONTENT-REQUIRED-SECTION-MISSING` — a section required by the resolved DocumentType is absent from the Markdown body.
- `PDM-CONTENT-REQUIRED-SECTION-EMPTY` — a required section exists but has no substantive body content.
- `PDM-CONTENT-REQUIRED-MARKER-MISSING` — a declarative content rule requires at least one execution marker but none is present.
- `PDM-CONTENT-TARGET-LOCATOR-MISSING` — a Verification Runbook Target section does not contain a usable URL, route, screen, device, command, or equivalent configured locator.

### Document graph

- `PDM-IDENTITY-DUPLICATE` — duplicate document ID exists in one documentation graph.
- `PDM-TYPE-UNKNOWN` — a non-provisional document refers to an unregistered type.
- `PDM-CLASSIFICATION-UNRESOLVED` — `provisional.unknown` remains unresolved.
- `PDM-TRANSLATION-TARGET-MISSING` — a translation companion cannot resolve its canonical `translation_of` target.
- `PDM-TRANSLATION-NAMING-NONCONFORMING` — a translation companion path/filename does not mirror the canonical document under its locale root.
- `PDM-TRANSLATION-STALE` — the canonical source changed after the recorded translation basis and translation review is required.
- `PDM-RELATION-TARGET-MISSING` — authoritative relation target cannot be resolved.
- `PDM-RELATION-INVERSE-MISSING` — a relation requiring inverse consistency lacks the inverse edge.
- `PDM-SUPERSESSION-INVERSE-MISSING` — a supersession chain specifically lacks `superseded_by` / `supersedes` symmetry.
- `PDM-SUPERSESSION-CYCLE` — supersession edges form a cycle.
- `PDM-LIFECYCLE-INVALID-STATE` — status does not belong to the resolved lifecycle.
- `PDM-LIFECYCLE-INVALID-TRANSITION` — recorded transition is not allowed.
- `PDM-LIFECYCLE-DOCUMENT-ITEM-MIXED` — a managed collection document uses an item lifecycle state as the document state or vice versa.
- `PDM-PROMOTION-INVERSE-MISSING` — structured promotion lacks the corresponding inverse relation.
- `PDM-PROMOTION-DUPLICATE-ACTIVE` — one item has multiple incompatible active promotions.
- `PDM-PROMOTION-ITEM-MISSING` — promotion references a managed item that cannot be resolved.
- `PDM-HEALTH-POSSIBLY-STALE` — evidence indicates review may be required.
- `PDM-HEALTH-STALE` — deterministic update policy or dependency evidence marks the document stale.
- `PDM-HEALTH-INVALID` — document cannot safely be interpreted as authoritative input.
- `PDM-NAMING-NONCONFORMING` — filename or identifier violates the applicable naming contract.
- `PDM-CARDINALITY-SINGLETON-CONFLICT` — multiple active documents occupy a singleton scope.
- `PDM-CONCURRENCY-SOURCE-REVISION-CHANGED` — a write is based on an obsolete source revision.
- `PDM-CONCURRENCY-REGISTRY-REVISION-CHANGED` — type interpretation changed while work was in flight.

Implementations MAY emit additional findings, but MUST NOT reuse a Core code for different semantics.

Translation companion findings describe translation metadata/freshness only. They MUST NOT silently change canonical Document status, health, lifecycle, relations, or body content.

## Fixture contract

`fixtures/core-cases.yml` is normative test data for document-graph behavior. `fixtures/registry-cases.yml` is normative test data for registry cross-validation behavior. Document-body conformance is covered by executable validator tests and MAY later be promoted into a dedicated fixture format if cross-implementation portability requires it.

Each fixture declares:

- stable `id`;
- expected result (`valid`, `warning`, or `invalid`);
- expected Core finding codes where applicable;
- the minimum documents, registry mutation, or execution context required to reproduce the state.

A Validator/Auditor implementation MUST treat the fixture expectation as the compatibility contract. New Core rules that change an existing fixture result require a compatibility review and registry/spec version change.

## Registry cross-validation

JSON Schema alone cannot express every registry invariant. A registry validator MUST additionally verify:

1. every lifecycle `initial` state appears in `states`;
2. every terminal state appears in `states`;
3. every transition source and target appears in `states`;
4. every document type references an existing lifecycle;
5. every `item_lifecycle` references an existing lifecycle;
6. every allowed relation references a registered relation type;
7. inverse relations point back consistently unless explicitly documented otherwise;
8. symmetric relations do not declare incompatible inverse semantics;
9. type naming patterns are syntactically valid according to `spec/naming.md`;
10. type stability and deprecation metadata satisfy `spec/core/document-type-definition.md`.

The current `registry/document-types.yml` is expected to pass both `schemas/registry.schema.json` and all cross-validation cases above. `fixtures/registry-cases.yml` defines the minimum failure behavior for broken registry variants.

Translation companions do not extend the document-type registry because they are representations of existing Documents rather than new DocumentTypes.

## Readiness for Core v0.1

Core v0.1 is specification-ready when:

- Core Markdown specifications are mutually consistent;
- document, translation-companion, and registry schemas exist;
- machine-readable registry passes schema validation and cross-validation;
- valid and invalid fixtures cover registry integrity plus identity, lifecycle, health, supersession, promotion, unknown knowledge, translation companions, and revision conflict;
- the initial registered type catalog has human-readable Rationale, Purpose, Non-purpose, and examples;
- at least three materially different projects have been mapped without requiring project-specific Core semantics;
- Orchestrate integration can construct a revision-aware context from the contract;
- unresolved design questions that can change document meaning are explicitly recorded rather than hidden in implementation assumptions.

CLI availability is not required for specification readiness, but CLI implementation is required before claiming a complete operational toolchain.
