from __future__ import annotations

from typing import Any

from .validator import AuditResult, Finding, audit_graph as _base_audit_graph


def audit_graph(
    documents: list[dict[str, Any]] | None,
    translations: list[dict[str, Any]] | None,
    registry: dict[str, Any],
    *,
    execution_context: dict[str, Any] | None = None,
    computed: dict[str, Any] | None = None,
    document_revisions: dict[str, str] | None = None,
    root=None,
) -> AuditResult:
    """Audit a PDM graph with optional host-provided document revisions.

    ``document_revisions`` maps canonical Document IDs to opaque revision
    identities supplied by the storage/versioning host. PDM does not prescribe
    Git: a revision may be a Git object/commit identity, content digest, ETag,
    database version, or another stable equality-comparable identity.

    Translation drift uses revision identity when both the current canonical
    revision and the companion's ``canonical_revision`` are available. Date
    comparison remains the compatibility fallback in the base Auditor.
    """
    kwargs = {
        "execution_context": execution_context,
        "computed": computed,
    }
    if root is not None:
        kwargs["root"] = root
    base = _base_audit_graph(
        documents,
        translations,
        registry,
        **kwargs,
    )

    if not document_revisions:
        return base

    findings = list(base.findings)
    existing_stale_paths = {
        finding.path
        for finding in findings
        if finding.code == "PDM-TRANSLATION-STALE"
    }

    for translation in translations or []:
        if not isinstance(translation, dict):
            continue
        document_id = str(translation.get("translation_of") or "")
        if not document_id:
            continue
        current_revision = document_revisions.get(document_id)
        basis_revision = translation.get("canonical_revision")
        path = str(translation.get("path") or document_id)

        if not current_revision or not basis_revision:
            # Older/date-only companions remain compatible. Their date basis is
            # still evaluated by the base Auditor, but same-day freshness cannot
            # be proven until the companion records a canonical revision.
            continue

        if str(current_revision) != str(basis_revision) and path not in existing_stale_paths:
            findings.append(Finding(
                "PDM-TRANSLATION-STALE",
                path,
                (
                    "translation canonical revision differs from current canonical "
                    f"revision: {basis_revision} -> {current_revision}"
                ),
                {
                    "translation_basis_revision": str(basis_revision),
                    "canonical_revision": str(current_revision),
                },
            ))
            existing_stale_paths.add(path)

    if tuple(findings) == base.findings:
        return base

    # Revision mismatch is a Translation Companion warning and never changes
    # canonical Document health or lifecycle.
    result = "invalid" if base.result == "invalid" else "warning"
    return AuditResult(result, tuple(findings))
