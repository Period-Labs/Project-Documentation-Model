# Revision Identity

## Rationale

PDM needs revision-aware collaboration and Translation Companion drift detection without making Git a Core dependency. Calendar dates are useful human provenance but are not precise enough to distinguish multiple canonical changes within one day.

## Purpose

A **Document revision identity** identifies the exact canonical representation observed by a Reader, Validator, Auditor, executor, or translation workflow.

Revision identity is supplied by the host storage/versioning system. PDM treats it as an opaque equality-comparable string and does not prescribe how it is generated.

Conforming examples include:

- a Git blob or document-specific commit identity;
- a content digest;
- an object-store ETag;
- a database row/version token;
- another stable version identifier whose equality means the same observed canonical representation.

A revision provider MUST change the identity when the canonical representation it identifies changes. Consumers MUST NOT compare revision identities from incompatible providers as if they shared one namespace.

## Translation Companion basis

When the host can provide a stable canonical Document revision, a Translation Companion SHOULD record that value as `canonical_revision` in addition to `canonical_updated_at`.

```yaml
pdm_translation: "0.1"
translation_of: worker-spec
locale: ja-JP
canonical_file: docs/worker-spec.md
canonical_updated_at: 2026-08-09
canonical_revision: rev-abc123
```

`canonical_updated_at` remains required as human-readable provenance and for compatibility with environments that cannot provide revision identity.

When auditing translation drift:

1. if a current canonical revision and `canonical_revision` are both available, revision equality is the primary drift test;
2. unequal revisions deterministically produce `PDM-TRANSLATION-STALE`, even when `canonical_updated_at` and canonical `updated_at` are the same calendar date;
3. if either revision is unavailable, tools fall back to the date-based translation basis defined by the Translation Companion contract;
4. absence of `canonical_revision` in an older date-only Translation Companion is not itself proof that the translation is stale;
5. Translation revision findings remain representation findings and MUST NOT change canonical Document lifecycle or health by themselves.

## Concurrency relation

The same host-provided revision identity SHOULD be used for execution context pinning and Translation Companion basis when both workflows observe the same canonical Document. This allows concurrency checks and translation drift checks to share one notion of the observed source without imposing a storage technology on PDM.

## Portability boundary

Revision identity is not a permanent Document identity. `id` remains the immutable semantic identity of the PDM Document; revision identifies one observed version of that Document.

PDM Core standardizes the comparison semantics, not the provider algorithm.
