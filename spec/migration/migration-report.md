# PDM Migration Report

## Purpose

A Migration Report records how an existing project's information was reorganized when adopting PDM. It is an audit artifact for the migration process, not a substitute for the resulting Project Documentation.

The report MAY live outside the authoritative PDM graph, for example alongside preserved legacy material, because its primary role is traceability of the migration itself.

## Required content

A Migration Report MUST record:

1. migration scope;
2. source inventory or a complete reference to it;
3. source format and version when relevant to interpretation or interoperability;
4. disposition of reviewed source information;
5. resulting authoritative PDM documents;
6. Aside retained after migration;
7. unresolved classifications or verification needs;
8. PDM Feedback Candidates, if any.

## Source disposition

Disposition is recorded at the smallest practical information unit. A whole-file disposition MAY be used only when the entire source has the same outcome.

Recommended disposition terms are:

- `reconstructed` — information was incorporated into authoritative Project Documentation;
- `aside` — information remains useful but is project-specific or otherwise non-authoritative;
- `superseded` — information is no longer authoritative because later project information or implementation has replaced it;
- `provisional.unknown` — information should participate in Project Documentation but its PDM classification cannot yet be resolved;
- `discarded` — information has no remaining documentation value and is intentionally not retained.

These are Migration Report dispositions. They do not create new PDM document types or lifecycle states.

## Partial disposition

A source MAY have multiple dispositions.

Example:

| Source | Portion | Disposition | Result |
| --- | --- | --- | --- |
| `architecture/provider.md` | provider abstraction | reconstructed | `project-external-integrations-spec` |
| `architecture/provider.md` | legacy provider-specific flow | superseded | preserved in Aside |
| `architecture/provider.md` | troubleshooting notes | aside | operational reference |

The report SHOULD prefer explicit partial rows over an inaccurate whole-file classification.

## Result mapping

For reconstructed information, the report SHOULD identify the resulting PDM document ID rather than relying only on a path. Stable document identity allows later path changes without invalidating the migration record.

If one source contributes to multiple PDM documents, record each target.

If multiple sources were consolidated, each source SHOULD independently point to the resulting target.

## Interoperability record

When migration consumes a structured external format such as OKF, the report SHOULD record:

- source format and version;
- applicable PDM Interoperability Profile;
- source metadata preserved as evidence;
- reversible mappings;
- lossy or ambiguous mappings;
- any PDM semantics that required reconstruction rather than direct import.

Conformance with the external format MUST NOT be recorded as evidence that the information was authoritative under PDM.

## Unresolved information

Unresolved information MUST state why resolution was not possible.

Examples include:

- implementation and documentation conflict;
- missing evidence;
- PDM type model lacks an appropriate representation;
- relation meaning is uncertain;
- ownership or lifecycle cannot be established;
- external-format semantics do not map deterministically to PDM.

If the information belongs in Project Documentation but classification is unresolved, use the registered `provisional.unknown` mechanism rather than silently downgrading it to Aside.

## PDM Feedback Candidates

A candidate records a possible shared improvement discovered while migrating one project.

Each candidate SHOULD include:

- the observed problem or recurring pattern;
- concrete project evidence;
- why a project-local workaround would be undesirable;
- the possible shared PDM surface affected;
- whether the pattern has been observed in other projects;
- what evidence would be needed before promotion into PDM.

Interoperability candidates SHOULD additionally include the external format/version and the reversible/lossy mapping boundary.

A candidate is not itself a PDM change. Generalization and promotion happen through PDM review.

## Example summary

```yaml
migration:
  project: scheduler
  source_root: docs/
  source_format: repository-markdown
  authoritative_root: docs/
  aside_root: docs-legacy/
  status: review

counts:
  sources_reviewed: 14
  pdm_documents_created: 10
  unresolved: 0

feedback_candidates:
  - partial-source-disposition
  - migration-as-application-profile
```

The exact serialization format is repository policy unless a future PDM toolchain standardizes it.