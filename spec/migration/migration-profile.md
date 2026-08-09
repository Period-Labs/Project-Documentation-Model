# PDM Migration Profile

## Purpose

PDM Migration establishes authoritative Project Documentation from pre-existing project information without treating legacy files as authoritative merely because they already exist.

Migration is an application profile of PDM. It is not a document lifecycle and does not introduce repository-local document types, relations, or statuses.

## Scope

This profile applies when an existing project adopts PDM or when an existing documentation set must be re-established against the current PDM model.

Migration operates on information, not files. A source file may contribute to multiple resulting documents, multiple source files may be consolidated, and only part of a source file may remain authoritative.

The input format is not authoritative. Migration MAY consume Markdown, OKF bundles, wiki exports, generated documentation, repository files, or other information surfaces. Conformance with an interchange format does not itself make imported information authoritative Project Documentation.

## Required outcomes

A completed migration MUST establish:

1. an authoritative Project Documentation set;
2. an Aside for useful project-specific information that is not part of authoritative Project Documentation;
3. a Migration Report that records how source information was handled.

A migration MAY also produce PDM Feedback Candidates when application exposes a reusable pattern or a limitation in PDM itself.

Projects MAY also produce translation companions for the resulting Project Documentation. Translation is a representation layer and does not create additional authoritative PDM Documents.

## Core principles

### Evaluate meaning, not location or source format

Existing paths, filenames, folder names, age, apparent structure, or source-format conformance MUST NOT determine authority by themselves.

Each source MUST be reviewed for the information it contains and for the role that information should have after migration.

### Reconstruct; do not mechanically copy

Migration MUST NOT treat adding PDM metadata to an existing document as sufficient classification.

Information intended to become authoritative Project Documentation MUST be reconstructed according to its actual purpose, scope, lifecycle and relation semantics.

Reconstruction MAY:

- split one source into multiple PDM documents;
- combine multiple sources into one PDM document;
- omit obsolete or redundant passages from authoritative documentation;
- preserve source wording where it remains accurate and useful.

### Preserve source material when needed

Original material SHOULD be retained when it is useful for traceability, historical interpretation, verification, or recovery from a mistaken migration decision.

A repository MAY use `docs-legacy/` or another clearly non-authoritative location for this purpose. The path is an implementation choice, not a PDM Core requirement.

### Preserve interoperable source metadata when useful

When a source format carries provenance, verification, freshness, lifecycle, or other structured metadata, Migration SHOULD preserve those signals when they remain useful evidence.

Such metadata MUST NOT be treated as semantically equivalent to a PDM concept solely because the field names appear similar. Mapping follows the relevant Interoperability Profile when one exists.

### Project Documentation and Aside are distinct outcomes

Information that belongs in the project's authoritative documentation MUST be represented as PDM documents using registered types.

Useful project-specific information that should not participate in the authoritative PDM graph belongs in Aside.

Aside MUST NOT be used to evade a PDM rule for information that should be authoritative.

### Canonical documentation and translations are distinct surfaces

Migration MUST identify which language representation is canonical before translation companions are generated or adopted.

For Period projects the default is:

```text
docs/...                       # canonical English PDM Documents
translations/ja-JP/...         # Japanese translation companions
```

unless the project explicitly declares another canonical language.

Translation companions:

- MUST follow the Core translation companion model and translation metadata envelope;
- MUST NOT be counted as additional PDM Documents during inventory, cardinality, lifecycle, relation, or authority validation;
- MUST NOT be used to resolve ambiguity in the canonical document by silently changing its semantics;
- MAY be reconstructed from legacy Japanese documentation only after the canonical meaning has been established;
- SHOULD preserve the canonical relative path below the locale root;
- SHOULD be marked/reviewed for translation drift when the canonical source changes materially.

When canonical and translated wording disagree during Migration, the migration MUST resolve the intended project meaning in the canonical Project Documentation first, then update the translation companion.

### Do not invent local PDM semantics

If information that should be authoritative cannot be represented with the available PDM type, lifecycle, relation, collection, or validation model, the migration MUST NOT silently introduce a repository-local semantic substitute.

The limitation MUST be recorded as a PDM Feedback Candidate and the affected information MUST remain explicitly unresolved until the shared model is reviewed.

`provisional.unknown` MAY be used when the information belongs in Project Documentation but classification cannot yet be resolved under the registered model.

## Partial reconstruction and supersession

Migration decisions apply to information, not necessarily to whole files.

A legacy source MAY be partially current, partially obsolete, and partially reference-only. Migration tooling and reports MUST therefore support partial dispositions.

Whole-file `superseded`, `reference`, or equivalent labels MUST NOT be used when they conceal materially different dispositions inside the source.

When a resulting PDM document supersedes another PDM document, normal PDM supersession semantics apply. Legacy source preservation itself does not create a PDM supersession relation unless the source was already a PDM document with stable identity.

## Authority after migration

After migration is accepted, the PDM Project Documentation set is the authoritative documentation surface for the project.

Aside and preserved legacy material remain available as supporting information but do not override authoritative PDM documents.

Translation companions remain non-authoritative translations of that same Project Documentation and do not replace the canonical documentation surface.

## PDM feedback boundary

Migration is responsible for producing correct Project Documentation and Aside for one project.

Generalization across projects is a separate PDM review activity.

A Migration Report MAY identify a reusable pattern as a PDM Feedback Candidate, but that candidate does not become PDM merely because one project encountered it. PDM review determines whether the pattern is sufficiently general, abstract and reusable to enter the shared model, after which it can be applied back to projects.

### Discover reusable document patterns

Migration MUST NOT assume that an unregistered source family such as `report`, `review`, `audit`, `assessment`, `inventory`, or similar material is permanently Aside merely because no matching PDM type exists yet.

When such sources show a stable information structure or lifecycle that could recur across projects, the Migration Report SHOULD record a Feedback Candidate for a possible document type, relation, lifecycle, collection model, or validation pattern.

The project MUST continue using Aside or `provisional.unknown` as appropriate until PDM review accepts a shared representation. If PDM later accepts the abstraction, the resulting model SHOULD be applied back to projects whose migrations produced or match that pattern.

### Discover interoperability patterns

When migration repeatedly encounters an external knowledge or documentation format, a reusable mapping MAY be proposed as an Interoperability Feedback Candidate.

The candidate SHOULD distinguish source-format semantics from PDM semantics, identify lossy mappings explicitly, and avoid adding external-format vocabulary directly to PDM Core without independent justification.

Accepted mappings belong in an Interoperability Profile rather than in project-local conventions.