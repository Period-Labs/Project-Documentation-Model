# Document Model

## Rationale

PDM needs a stable unit of interpretation that survives file moves, renames, parallel edits and future tooling. Treating a document as only a path or Markdown file makes identity, authority and relations fragile.

This specification implements **Meaning over location**, **Explicit over implicit**, **History over overwrite** and **Revision-aware collaboration** from `spec/why-and-principles.md`.

## Purpose

PDM represents each project document as a typed, addressable and auditable `Document`.
A document is identified by metadata and relations, not by its storage directory.

## Required envelope

Every managed document MUST expose the following logical fields. Markdown documents SHOULD encode them in YAML front matter.

```yaml
pdm_version: "0.1"
id: project-documentation-model-core
name: Project Documentation Model Core
slug: project-documentation-model-core
type: specification.core
status: active
created_at: 2026-07-24
updated_at: 2026-07-24
owners:
  - period-labs
relations: []
```

## Identity

- `id` is immutable and unique within a project documentation graph.
- `slug` is human-readable and follows `spec/naming.md`.
- File names and paths MAY change without changing `id`.
- Duplicate IDs are invalid.

## Canonical content and translation companions

A PDM Document has one canonical content representation for authority and graph interpretation. Projects MAY provide translation companion files for human readers without creating additional Documents.

A translation companion MUST use a translation envelope rather than the PDM Document envelope:

```yaml
pdm_translation: "0.1"
translation_of: sw-core-spec
locale: ja-JP
canonical_file: docs/sw-core-spec.md
canonical_updated_at: 2026-08-09
```

The translation envelope is validated by `schemas/translation-companion.schema.json`.

Translation companions:

- live outside the authoritative PDM document tree, normally under `translations/{locale}/`;
- are not members of the authoritative PDM document graph;
- do not have their own `id`, `type`, `status`, lifecycle, owners, or authoritative relations;
- inherit meaning and authority from the canonical document identified by `translation_of`;
- MUST resolve `translation_of` to exactly one canonical PDM Document;
- MUST NOT override canonical behavior when translation wording differs;
- SHOULD mirror the canonical file's relative path beneath the locale root;
- SHOULD record the canonical revision/date used for translation so drift can be detected;
- MAY be marked stale by tooling when the canonical document changes after the recorded translation basis.

For Period projects, canonical documentation is English unless a project explicitly declares otherwise. Japanese translation companions normally mirror `docs/...` under `translations/ja-JP/...` as defined in `spec/naming.md`.

A Reader or Validator scanning a repository MUST distinguish the configured authoritative documentation roots from translation roots before graph construction. Treating a translation companion as a second PDM Document is an implementation conformance error, not a duplicate-document condition in the project.

## Type resolution

`type` MUST resolve to one entry in `registry/document-types.yml`.
Unknown types are accepted only when `type: provisional.unknown` is used and a `provisional` block is present.

```yaml
provisional:
  proposed_type: deployment-runbook
  reason: No registered type matches this document yet.
  discovered_by: orchestrate
  discovered_at: 2026-07-24
```

A provisional document remains readable and indexable, but validation MUST emit a warning until it is classified.

## Lifecycle state and health

`status` MUST be allowed by the resolved document type. State changes are lifecycle transitions, not arbitrary replacements. Each transition MAY require metadata updates or relation changes.

Document health is separate from lifecycle. `healthy`, `possibly_stale`, `stale` and `invalid` are computed audit results and MUST NOT be written into `status` merely to represent freshness. See `spec/core/health-and-staleness.md`.

Translation companion freshness is translation drift, not Document lifecycle state or canonical Document health.

## Relations

Relations form a directed graph. A relation has a registered kind, target document ID and optional evidence.

```yaml
relations:
  - type: supersedes
    target: old-deployment-plan
    evidence: "Replaced after staging workflow redesign"
```

Relations MAY address managed collection items through structured `source_item` and `target_item` fields as defined in `spec/core/collection-item-model.md`.

Unknown relation kinds MUST use the provisional relation mechanism defined by the importer/audit contract and MUST be surfaced by audit rather than silently coerced to a known relation.

Translation companions MUST NOT introduce authoritative PDM relations. Links inside translated prose remain ordinary content links unless the canonical document defines the corresponding relation.

## Content

The body is human-readable content. Type definitions specify required sections, interpretation rules and update triggers.
The metadata envelope is authoritative for machine processing; the body is authoritative for explanatory detail unless a type says otherwise.

When canonical and translated wording conflict, canonical content controls interpretation. A translation defect SHOULD be repaired in the translation companion rather than by mutating canonical semantics to match the translation.

## Concurrency

Parallel agents MUST:

1. read the latest document and registry revision before writing;
2. preserve immutable IDs;
3. update `updated_at`;
4. append transition evidence rather than silently replacing lifecycle history;
5. fail, rebase or request review when the source revision changed;
6. avoid creating a second active document for a singleton role unless the type allows it;
7. validate item-level revisions when modifying managed collection entries;
8. refresh or mark affected translation companions for review when canonical content changes materially.

## Minimum validation classes

- schema validity;
- unique identity;
- registered type or explicit provisional type;
- valid lifecycle transition;
- computed health and stale-update-trigger detection;
- resolvable relation targets;
- relation cardinality and inverse consistency;
- managed item identity and item lifecycle consistency;
- naming compliance;
- singleton conflicts;
- supersession-chain integrity;
- source revision conflict detection;
- translation companion envelope validity, canonical target resolution, path mirroring, and translation drift detection.