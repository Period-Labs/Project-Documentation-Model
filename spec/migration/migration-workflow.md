# PDM Migration Workflow

## Purpose

This workflow describes a repeatable way to apply the PDM Migration Profile to an existing project. The profile defines normative requirements; this workflow is the recommended execution sequence.

## 1. Inventory

Enumerate existing project information that may affect documentation meaning.

Typical sources include:

- existing `docs/` content;
- README sections that contain design or operational rules;
- archived or historical design notes;
- implementation-visible invariants that documentation claims to describe;
- release, backlog, test, deployment and operational material;
- external knowledge bundles or wiki exports, including OKF-compatible sources.

Inventory is discovery only. Presence in the inventory, or conformance with the source format, does not grant authority.

For structured interchange formats, inventory SHOULD record the source format and version when known so that mapping behavior remains auditable.

## 2. Review

Read each source and identify the information it contains.

Review SHOULD distinguish at least:

- normative behavior or requirements;
- planning state and future work;
- operational procedure;
- validation or test expectations;
- decisions and their rationale;
- historical or contextual reference material;
- uncertain claims requiring verification;
- source-format metadata such as provenance, verification, freshness or lifecycle signals that may remain useful evidence.

Where practical, claims that describe current behavior SHOULD be checked against implementation, tests, configuration, or other authoritative evidence.

External-format fields SHOULD be interpreted through an applicable PDM Interoperability Profile rather than by matching field names heuristically.

## 3. Reconstruct

Rebuild Project Documentation according to the PDM document model and registered types.

Do not preserve source-file boundaries unless they still match the semantic boundaries of the resulting documentation.

During reconstruction:

- split mixed-purpose sources;
- consolidate duplicated information;
- separate implemented behavior from proposed work;
- assign stable PDM document identity;
- establish lifecycle state and relations;
- use managed collection items when the registered type requires them;
- preserve useful provenance and verification evidence without conflating it with PDM-native semantics.

Information that should not become authoritative Project Documentation is placed in Aside rather than forced into a PDM type.

## 4. Preserve source material

Move or copy source material to a clearly non-authoritative preservation location when retaining it is useful.

For repositories that choose `docs-legacy/`, the move SHOULD preserve the original relative structure and content so that migration changes can be audited independently of source changes.

For imported bundles, preserving the original bundle or a reproducible source reference is RECOMMENDED when license, confidentiality and storage policy permit it.

Preservation is not classification: the Migration Report records the actual disposition of the information.

## 5. Validate

Validate the resulting Project Documentation against the current PDM conformance surface.

Validation SHOULD cover:

- required metadata;
- registered document types;
- lifecycle validity;
- naming rules;
- relation permissions and inverses where required;
- singleton/cardinality rules;
- managed collection item identities and lifecycles;
- promotion integrity;
- unresolved provisional content;
- supersession integrity.

Migration-specific review SHOULD additionally confirm that:

- no source was treated as authoritative merely by being copied unchanged;
- no external-format field was silently treated as equivalent to a PDM semantic when the mapping is lossy or ambiguous;
- stable PDM identity was not replaced by file-path identity during import;
- active user-facing help, source comments, generated guidance, and configuration scaffolds do not continue to present preserved legacy material as current authority;
- when the project has an executable validator or conformance command, first-party generators, templates, and scaffolded examples that claim to produce valid project configuration SHOULD be exercised through that validator where practical.

The final two checks are a behavioral conformance sweep rather than document-shape validation. They are intended to catch migration drift that remains embedded in executable or generated surfaces after the canonical documentation graph has been reconstructed.

If Translation Companions are present, validation SHOULD additionally confirm that they resolve their canonical targets, mirror the canonical relative path under the locale root, and are excluded from canonical identity/cardinality/lifecycle/relation checks.

## 6. Write the Migration Report

Record source dispositions, reconstruction targets, unresolved points, and any partial dispositions.

The report MUST make it possible to answer:

- what source information was reviewed;
- what source formats and versions were involved when relevant;
- where authoritative information now lives;
- what remains only in Aside;
- what could not yet be resolved;
- what PDM limitations, reusable patterns, or interoperability gaps were observed.

When Translation Companions are produced, the report SHOULD also record the canonical language and translation roots so authority remains explicit.

## 7. Collect PDM Feedback Candidates

When migration exposes a pattern that may be generalizable, record it as a candidate rather than changing the project-local PDM semantics.

Candidate examples include:

- a recurring document role not covered by registered types;
- a relation or lifecycle requirement appearing across projects;
- a migration pattern that should become shared guidance;
- a conformance rule required to prevent repeated ambiguity;
- an external-format mapping that should become a shared Interoperability Profile.

A candidate SHOULD include concrete project evidence and SHOULD state what remains project-specific.

Interoperability candidates SHOULD additionally identify the external format/version, reversible mappings, lossy mappings, and any source metadata worth preserving.

## 8. Accept migration

Migration is ready for acceptance when:

- the intended authoritative Project Documentation is explicit;
- Aside is clearly non-authoritative;
- preserved legacy material cannot be mistaken for current authority;
- PDM validation passes or unresolved findings are explicitly recorded;
- the Migration Report accounts for all reviewed source material;
- any material interoperability loss or ambiguity is explicit;
- known first-party generated artifacts or executable guidance that encode documented project rules have been included in the conformance sweep when practical.

Translation completeness is not itself a migration acceptance requirement unless the project declares it as a project-specific delivery requirement. Translation drift or missing translations do not change canonical PDM authority.

After acceptance, future work updates Project Documentation through normal PDM lifecycle and relation rules rather than repeating the migration process.
