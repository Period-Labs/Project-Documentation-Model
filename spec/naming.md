# Naming Rules

## Rationale

Humans should be able to infer a document's subject and role from its name, while machines must not depend on a mutable file path for identity. Naming therefore improves discoverability without becoming the source of truth for relations or lifecycle.

This specification implements **Meaning over location** and **Human and machine parity** from `spec/why-and-principles.md`.

## Principles

Document identity and file naming are separate concerns.

- `id` is immutable, machine-facing and independent of location.
- `name` is the human-readable title.
- `slug` is a stable readable key.
- the file name is a replaceable storage label derived from the type rule.

## Character rules

`id` and `slug` MUST:

- use lowercase ASCII letters, digits and hyphens;
- start with a letter or digit;
- not contain consecutive hyphens;
- not encode mutable state, owner, date or directory;
- be unique within the documentation graph.

## File names

The default canonical pattern is:

```text
{subject}-{document-role}.md
```

Examples:

```text
deployment-plan.md
staging-deployment-runbook.md
worker-cancellation-history-spec.md
project-documentation-model-roadmap.md
```

The registered type rule determines the role suffix. Consumers MUST NOT infer the authoritative DocumentType from the filename alone; filename/type mismatches are audit findings, not type-resolution rules.

Dates MAY be used only when the type is inherently chronological, such as decisions, reports, meeting records or release notes.

```text
2026-07-24-document-model-decision.md
2026-q3-operating-review.md
```

Status words such as `draft`, `active`, `old`, `new`, `final`, `latest` and `superseded` MUST NOT be placed in the file name. Status belongs in metadata.

Sequence numbers MAY be used only where order is part of the domain, not as an identity substitute.

## Canonical language and translation companions

A project MAY maintain human-language translations outside the authoritative documentation tree.

For a repository whose canonical PDM documents live under `docs/`, translation companions SHOULD mirror the canonical relative path under a locale tree:

```text
docs/worker-spec.md                    # canonical PDM Document
translations/ja-JP/worker-spec.md      # Japanese translation companion
```

For nested canonical paths, preserve the relative path:

```text
docs/operations/staging-deployment-runbook.md
translations/ja-JP/operations/staging-deployment-runbook.md
```

The canonical file remains the only authoritative PDM Document in the documentation graph. A translation companion:

- MUST live under `translations/{locale}/` or an equivalent configured translation root;
- SHOULD preserve the canonical document's relative path and filename beneath that locale root;
- MUST NOT define a second PDM `id`, type, lifecycle, or relation graph;
- MUST identify the canonical document through the translation envelope defined by the Document Model;
- MUST be interpreted as a translation of the canonical document, not an independently authoritative specification;
- MUST NOT override the canonical document when wording differs;
- SHOULD preserve the canonical section structure closely enough to make drift review practical.

For Period projects, English is the canonical documentation language unless a project explicitly declares otherwise. Japanese translations use the standard locale root `translations/ja-JP/`.

Locale directory names SHOULD use BCP 47 language tags with conventional casing (`ja-JP`, `en-US`, `fr-FR`). A language-only tag MAY be used when regional distinction is not material.

Changing or removing a translation MUST NOT change canonical document identity. Renaming or moving the canonical file SHOULD apply the same relative-path change to translation companions.

## Collision handling

When two documents would receive the same file name:

1. retain both immutable IDs;
2. add the smallest meaningful subject qualifier;
3. do not append arbitrary numbers unless the type explicitly permits sequences;
4. emit a naming collision warning until resolved.

Translation companions do not create an identity collision with their canonical document because they are not separate PDM Documents.

## Renaming

Renaming a file MUST NOT change `id`, relation targets or lifecycle history. Tools SHOULD update path indexes automatically. When translation companions exist, tools SHOULD preserve the canonical-to-translation pairing during rename or move.