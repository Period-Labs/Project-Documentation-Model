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
- possible duplicate active singleton.

These findings MAY remain unresolved while the project operates at `observe` or `annotate` adoption level.

## Completion

Migration is complete for a chosen conformance scope when:

- all documents in scope have stable identity;
- each is registered or explicitly provisional;
- authoritative relations resolve by ID;
- managed items have stable item addresses where required;
- lifecycle states validate;
- unresolved findings are either resolved or explicitly accepted as provisional debt;
- future PDM-aware reads do not need directory conventions to reconstruct document meaning.
