# Document Model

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

## State

`status` MUST be allowed by the resolved document type. State changes are transitions, not arbitrary replacements.
Each transition MAY require metadata updates or relation changes.

## Relations

Relations form a directed graph. A relation has a registered kind, target document ID and optional evidence.

```yaml
relations:
  - type: supersedes
    target: old-deployment-plan
    evidence: "Replaced after staging workflow redesign"
```

Unknown relation kinds MUST use `provisional_relation` and MUST be surfaced by audit.

## Content

The body is human-readable content. Type definitions specify required sections, interpretation rules and update triggers.
The metadata envelope is authoritative for machine processing; the body is authoritative for explanatory detail unless a type says otherwise.

## Concurrency

Parallel agents MUST:

1. read the latest document and registry revision before writing;
2. preserve immutable IDs;
3. update `updated_at`;
4. append transition evidence rather than silently replacing lifecycle history;
5. fail or rebase when the source revision changed;
6. avoid creating a second active document for a singleton role unless the type allows it.

## Minimum validation classes

- schema validity;
- unique identity;
- registered type or explicit provisional type;
- valid lifecycle transition;
- resolvable relation targets;
- relation cardinality and inverse consistency;
- stale update trigger detection;
- naming compliance;
- singleton conflicts;
- supersession-chain integrity.
