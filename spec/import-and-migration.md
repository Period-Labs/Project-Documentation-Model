# Import and Migration

## Rationale

PDM must be adoptable by existing projects without requiring a repository-wide documentation rewrite. Existing documents often contain useful knowledge but lack PDM metadata, stable identity or explicit relations. Import must preserve that knowledge before classification and must not invent authoritative semantics from weak evidence.

This specification implements **Preserve before interpret**, **History over overwrite**, **Detect before break**, and **Project-independent**.

## Scope

This contract covers migration of pre-PDM project documentation into a PDM documentation graph. It does not require files to move directories or be rewritten into Markdown.

## Import phases

A conforming importer SHOULD process existing material in four phases.

### 1. Discover

Identify candidate project documents and record source evidence:

- current path or external locator;
- content format;
- title when detectable;
- source revision or content hash;
- discovered links to other candidate documents;
- discovery timestamp and importer identity.

Discovery MUST NOT classify a document merely from its directory name.

### 2. Identify

The importer MUST preserve an existing stable PDM ID when one exists.

For unmanaged documents without an ID, it MAY propose a new immutable ID. ID assignment MUST be deterministic or reviewable enough to avoid duplicate identity when import is repeated.

Renaming a file during migration MUST NOT be required to assign identity.

### 3. Classify

Classification outcomes are:

- registered type with sufficient evidence;
- `provisional.unknown` when no type is justified;
- review required when multiple types are plausible.

A filename, directory or heading MAY contribute evidence but MUST NOT be the sole basis for a destructive or normative classification.

### 4. Relate

Existing explicit references SHOULD be converted to document-ID relations when unambiguous.

Inferred relations MUST remain `relation_candidates` until accepted unless a deterministic import rule exists.

## Adoption profiles

Projects MAY adopt PDM incrementally.

### `observe`

- discovers documents;
- assigns no mandatory metadata writes;
- produces classification and relation candidates;
- reports conflicts and duplicate candidates.

### `annotate`

- preserves source layout;
- adds or sidecars PDM metadata where supported;
- assigns IDs and registered/provisional types;
- does not require body restructuring.

### `conform`

- validates required sections for selected stable types;
- normalizes naming where chosen by the project;
- requires lifecycle and authoritative relations to pass Core validation.

A project MAY mix adoption levels by document or type. PDM does not require a flag-day migration.

## Restructuring existing documentation

A project MAY choose a restructuring migration in which legacy material is preserved as source evidence while new canonical PDM documents are authored from its meaning rather than copied file-for-file.

A restructuring migration SHOULD:

1. inventory existing information before creating new canonical documents;
2. classify information by meaning and authority rather than by legacy filename or directory;
3. reconstruct current canonical documents from still-valid material;
4. keep project-specific non-canonical material outside the canonical PDM graph when it is useful to retain but does not justify a registered document type;
5. preserve legacy source material when needed for provenance, review, or historical interpretation;
6. avoid inventing repository-local PDM types to work around a Core expressiveness gap; such gaps SHOULD be reported back to PDM Core;
7. create a new canonical document only when it is needed to preserve a coherent lifecycle, relation, or authoritative narrative, rather than merely to mirror every legacy file.

This profile permits many-to-one and one-to-many restructuring. A legacy document does not imply one canonical successor, and a canonical document may synthesize material from several legacy sources.

## Legacy material outside the canonical graph

Some retained material is useful evidence or project-specific context without being canonical Project Documentation. PDM does not require such material to become a document node merely because it is retained.

Projects MAY keep migration records, raw legacy material, or project-specific reference material outside the canonical PDM graph. They MUST NOT invent a local registered type solely to force retained evidence into the graph.

If retained material expresses a pattern that can be generalized across projects, the preferred path is to propose a Core type, relation, or guidance improvement and then apply that shared model back to the project.

## Partial supersession and mixed legacy authority

Whole-file lifecycle classification is not always appropriate for legacy material. A single legacy document may contain:

- still-current requirements;
- details retained only as reference;
- assumptions superseded by later design;
- unresolved or uncertain material.

Migration SHOULD allow those parts to be split or restructured into different canonical destinations. A legacy file MAY therefore be retained as evidence even when only part of its content remains authoritative.

The canonical graph MUST express the authority of the reconstructed documents, not pretend that the original file had one uniform lifecycle state when evidence shows otherwise.

## Canonical documents and translation companions

A project MAY maintain human-language translations of canonical PDM documents as a separate presentation surface.

When it does:

- one language/version MUST remain the canonical authority for the PDM graph;
- translations MUST identify the canonical document they translate;
- translations MUST NOT create independent lifecycle state, relations, cardinality, or document identity unless they are intentionally modeled as separate canonical documents;
- divergence is resolved in favor of the canonical document and the translation is updated.

Translation layout and locale naming are project or ecosystem conventions unless separately standardized by PDM.

## Legacy names and paths

Non-conforming filenames are migration findings, not grounds for rejection.

An importer MAY propose a canonical filename according to `spec/naming.md`, but automatic rename is safe only when:

- source control or reference updating is available;
- path references can be updated deterministically;
- the document ID remains unchanged;
- no external path dependency is known to break.

Otherwise the path remains as-is and a naming finding is retained.

## Existing lifecycle ambiguity

Legacy markers such as `final`, `old`, `done`, `wip`, `_archive` or directory names MUST NOT be mapped to PDM lifecycle states without an explicit rule or reviewable evidence.

For example, a file named `final-plan.md` does not prove `status: completed`, and an `_old` directory does not prove `superseded`.

## Existing Backlogs

A legacy Backlog often contains entries without stable item identity.

Migration to a managed `planning.backlog` MUST:

1. keep the Backlog document lifecycle separate from item lifecycle;
2. assign stable `item_id` values before creating item-scoped relations;
3. preserve original text while identity is assigned;
4. avoid inferring `promoted` solely because a similar Plan exists;
5. record candidate promotion links when evidence is suggestive but not deterministic.

## Superseded legacy documents

When two legacy documents appear to replace one another, import SHOULD create a candidate `supersedes` relation unless explicit evidence establishes replacement.

Automatic supersession is allowed only where replacement is mechanically certain, for example when an existing machine-readable metadata field explicitly names the replaced document.

## Repeated import

Import MUST be idempotent with respect to established identity.

Repeated discovery of the same source revision MUST NOT create a second document node or duplicate relation candidate. If content changed, the importer MUST retain the same ID when continuity is established and update revision evidence.

## Migration findings

At minimum, import SHOULD expose:

- unclassified document;
- duplicate identity candidate;
- ambiguous type;
- ambiguous relation;
- non-conforming filename;
- unresolved path-only reference;
- managed collection without stable item IDs;
- possible supersession;
- possible duplicate active singleton;
- retained non-canonical material that may represent a reusable Core pattern;
- legacy material whose authority is mixed or only partially superseded.

These findings MAY remain unresolved while the project operates at `observe` or `annotate` adoption level.

## Completion

Migration is complete for a chosen conformance scope when:

- all canonical documents in scope have stable identity;
- each canonical document is registered or explicitly provisional;
- authoritative relations resolve by ID;
- managed items have stable item addresses where required;
- lifecycle states validate;
- retained legacy/reference material has an explicit non-authoritative disposition when it remains in the repository;
- unresolved findings are either resolved or explicitly accepted as provisional debt;
- future PDM-aware reads do not need directory conventions to reconstruct canonical document meaning.
