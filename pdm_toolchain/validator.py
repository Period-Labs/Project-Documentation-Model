from __future__ import annotations

import copy
import datetime as dt
import json
import pathlib
import re
from dataclasses import dataclass
from typing import Any, Iterable

import yaml
from jsonschema import Draft202012Validator, FormatChecker


ROOT = pathlib.Path(__file__).resolve().parent.parent

WARNING_CODES = {
    "PDM-CLASSIFICATION-UNRESOLVED",
    "PDM-HEALTH-POSSIBLY-STALE",
    "PDM-HEALTH-STALE",
    "PDM-TRANSLATION-STALE",
}


@dataclass(frozen=True)
class Finding:
    code: str
    path: str = "-"
    message: str = ""
    evidence: Any = None

    def as_dict(self) -> dict[str, Any]:
        value = {"code": self.code, "path": self.path, "message": self.message}
        if self.evidence is not None:
            value["evidence"] = self.evidence
        return value


@dataclass(frozen=True)
class AuditResult:
    result: str
    findings: tuple[Finding, ...]

    @property
    def finding_codes(self) -> tuple[str, ...]:
        return tuple(f.code for f in self.findings)

    def as_dict(self) -> dict[str, Any]:
        return {
            "result": self.result,
            "findings": [finding.as_dict() for finding in self.findings],
        }


def _json_compatible(value: Any) -> Any:
    if isinstance(value, (dt.date, dt.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: _json_compatible(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_json_compatible(item) for item in value]
    return value


def _load_json(path: pathlib.Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_registry(root: pathlib.Path | str = ROOT) -> dict[str, Any]:
    root = pathlib.Path(root)
    return yaml.safe_load((root / "registry/document-types.yml").read_text(encoding="utf-8")) or {}


def _schema_findings(
    instance: Any,
    schema_path: pathlib.Path,
    code: str,
    path: str,
) -> list[Finding]:
    schema = _load_json(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    findings = []
    for error in sorted(validator.iter_errors(_json_compatible(instance)), key=lambda item: list(item.path)):
        location = ".".join(str(part) for part in error.path)
        suffix = f" ({location})" if location else ""
        findings.append(Finding(code, path, f"{error.message}{suffix}"))
    return findings


def _classify(findings: Iterable[Finding]) -> str:
    findings = tuple(findings)
    if not findings:
        return "valid"
    if all(finding.code in WARNING_CODES for finding in findings):
        return "warning"
    return "invalid"


def validate_registry(
    registry: dict[str, Any],
    *,
    root: pathlib.Path | str = ROOT,
) -> AuditResult:
    root = pathlib.Path(root)
    findings: list[Finding] = []
    findings.extend(
        _schema_findings(
            registry,
            root / "schemas/registry.schema.json",
            "PDM-SCHEMA-REGISTRY-INVALID",
            "registry/document-types.yml",
        )
    )
    if findings:
        return AuditResult(_classify(findings), tuple(findings))

    lifecycles = registry.get("lifecycles") or {}
    relation_types = registry.get("relation_types") or {}
    document_types = registry.get("document_types") or {}

    for lifecycle_name, lifecycle in lifecycles.items():
        states = set(lifecycle.get("states") or [])
        references = [lifecycle.get("initial")]
        references.extend(lifecycle.get("terminal") or [])
        for source, targets in (lifecycle.get("transitions") or {}).items():
            references.append(source)
            references.extend(targets or [])
        missing = sorted({str(value) for value in references if value is not None and value not in states})
        if missing:
            findings.append(Finding(
                "PDM-REGISTRY-LIFECYCLE-STATE-MISSING",
                f"lifecycles.{lifecycle_name}",
                f"lifecycle references unregistered states: {', '.join(missing)}",
                missing,
            ))

    for type_name, type_def in document_types.items():
        lifecycle_name = type_def.get("lifecycle")
        if lifecycle_name not in lifecycles:
            findings.append(Finding(
                "PDM-REGISTRY-LIFECYCLE-REFERENCE-MISSING",
                f"document_types.{type_name}.lifecycle",
                f"unregistered lifecycle: {lifecycle_name}",
            ))
        item_lifecycle = type_def.get("item_lifecycle")
        if item_lifecycle and item_lifecycle not in lifecycles:
            findings.append(Finding(
                "PDM-REGISTRY-LIFECYCLE-REFERENCE-MISSING",
                f"document_types.{type_name}.item_lifecycle",
                f"unregistered item lifecycle: {item_lifecycle}",
            ))

        for relation_name in ((type_def.get("relations") or {}).get("allowed") or []):
            if relation_name not in relation_types:
                findings.append(Finding(
                    "PDM-REGISTRY-RELATION-REFERENCE-MISSING",
                    f"document_types.{type_name}.relations.allowed",
                    f"unregistered relation type: {relation_name}",
                ))

        pattern = str((type_def.get("naming") or {}).get("pattern") or "")
        placeholders = set(re.findall(r"\{([^{}]+)\}", pattern))
        if placeholders - {"subject", "date"}:
            findings.append(Finding(
                "PDM-REGISTRY-NAMING-INVALID",
                f"document_types.{type_name}.naming.pattern",
                f"unsupported naming placeholders: {', '.join(sorted(placeholders - {'subject', 'date'}))}",
            ))

        if type_def.get("stability") == "deprecated":
            if not type_def.get("deprecated_at") or not type_def.get("replacement"):
                findings.append(Finding(
                    "PDM-REGISTRY-TYPE-DEFINITION-INVALID",
                    f"document_types.{type_name}",
                    "deprecated type requires explicit deprecation and replacement semantics",
                ))

    for relation_name, relation_def in relation_types.items():
        inverse = relation_def.get("inverse")
        if relation_def.get("symmetric") and inverse:
            findings.append(Finding(
                "PDM-REGISTRY-INVERSE-INCOHERENT",
                f"relation_types.{relation_name}",
                "symmetric relation must not declare an incompatible inverse",
            ))
            continue
        if inverse:
            inverse_def = relation_types.get(inverse)
            if not inverse_def or inverse_def.get("inverse") != relation_name:
                findings.append(Finding(
                    "PDM-REGISTRY-INVERSE-INCOHERENT",
                    f"relation_types.{relation_name}.inverse",
                    f"inverse {inverse} does not point back to {relation_name}",
                ))

    return AuditResult(_classify(findings), tuple(findings))


def _has_inverse(
    source_id: str,
    relation: dict[str, Any],
    documents_by_id: dict[str, dict[str, Any]],
    registry: dict[str, Any],
) -> bool:
    relation_type = str(relation.get("type") or "")
    relation_def = (registry.get("relation_types") or {}).get(relation_type) or {}
    target_id = str(relation.get("target") or "")
    target = documents_by_id.get(target_id)
    if not target:
        return False
    if relation_def.get("symmetric"):
        inverse_type = relation_type
    else:
        inverse_type = relation_def.get("inverse")
    if not inverse_type:
        return True

    source_item = relation.get("source_item")
    target_item = relation.get("target_item")
    for candidate in target.get("relations") or []:
        if not isinstance(candidate, dict):
            continue
        if candidate.get("type") != inverse_type or candidate.get("target") != source_id:
            continue
        if relation_type == "promoted_to":
            if source_item and candidate.get("target_item") != source_item:
                continue
        elif relation_type == "promoted_from":
            if target_item and candidate.get("source_item") != target_item:
                continue
        return True
    return False


def _supersession_cycle(documents_by_id: dict[str, dict[str, Any]]) -> bool:
    graph: dict[str, list[str]] = {}
    for document_id, document in documents_by_id.items():
        graph[document_id] = [
            str(relation.get("target"))
            for relation in document.get("relations") or []
            if isinstance(relation, dict) and relation.get("type") == "supersedes" and relation.get("target")
        ]

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> bool:
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for target in graph.get(node, []):
            if target in graph and visit(target):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in graph if node not in visited)


def audit_graph(
    documents: list[dict[str, Any]] | None,
    translations: list[dict[str, Any]] | None,
    registry: dict[str, Any],
    *,
    execution_context: dict[str, Any] | None = None,
    computed: dict[str, Any] | None = None,
    document_revisions: dict[str, str] | None = None,
    root: pathlib.Path | str = ROOT,
) -> AuditResult:
    root = pathlib.Path(root)
    documents = copy.deepcopy(documents or [])
    translations = copy.deepcopy(translations or [])
    document_revisions = document_revisions or {}
    findings: list[Finding] = []

    registry_result = validate_registry(registry, root=root)
    findings.extend(registry_result.findings)
    if registry_result.result == "invalid":
        return AuditResult("invalid", tuple(findings))

    for index, document in enumerate(documents):
        findings.extend(_schema_findings(
            document,
            root / "schemas/document.schema.json",
            "PDM-SCHEMA-DOCUMENT-INVALID",
            f"documents[{index}]",
        ))
    for index, translation in enumerate(translations):
        metadata = {key: value for key, value in translation.items() if key != "path"}
        findings.extend(_schema_findings(
            metadata,
            root / "schemas/translation-companion.schema.json",
            "PDM-SCHEMA-TRANSLATION-INVALID",
            str(translation.get("path") or f"translations[{index}]"),
        ))

    documents_by_id: dict[str, dict[str, Any]] = {}
    duplicate_ids: set[str] = set()
    for document in documents:
        document_id = str(document.get("id") or "")
        if not document_id:
            continue
        if document_id in documents_by_id:
            duplicate_ids.add(document_id)
        else:
            documents_by_id[document_id] = document
    for document_id in sorted(duplicate_ids):
        findings.append(Finding(
            "PDM-IDENTITY-DUPLICATE",
            document_id,
            f"duplicate document id: {document_id}",
        ))

    document_types = registry.get("document_types") or {}
    lifecycles = registry.get("lifecycles") or {}
    relation_types = registry.get("relation_types") or {}

    for document in documents:
        document_id = str(document.get("id") or "-")
        type_name = str(document.get("type") or "")
        type_def = document_types.get(type_name)
        if type_name == "provisional.unknown":
            findings.append(Finding(
                "PDM-CLASSIFICATION-UNRESOLVED",
                document_id,
                "provisional document classification remains unresolved",
            ))
        if not type_def:
            findings.append(Finding(
                "PDM-TYPE-UNKNOWN",
                document_id,
                f"unregistered document type: {type_name}",
            ))
            continue

        lifecycle_name = type_def.get("lifecycle")
        lifecycle = lifecycles.get(lifecycle_name) or {}
        document_states = set(lifecycle.get("states") or [])
        item_lifecycle_name = type_def.get("item_lifecycle")
        item_states = set((lifecycles.get(item_lifecycle_name) or {}).get("states") or [])
        status = document.get("status")
        if status not in document_states:
            code = (
                "PDM-LIFECYCLE-DOCUMENT-ITEM-MIXED"
                if status in item_states
                else "PDM-LIFECYCLE-INVALID-STATE"
            )
            findings.append(Finding(code, document_id, f"invalid lifecycle state: {status}"))

        for entry in document.get("lifecycle_history") or []:
            if not isinstance(entry, dict):
                continue
            source = entry.get("from")
            target = entry.get("to")
            if source is None:
                allowed = {lifecycle.get("initial")}
            else:
                allowed = set((lifecycle.get("transitions") or {}).get(source) or [])
            if target not in allowed:
                findings.append(Finding(
                    "PDM-LIFECYCLE-INVALID-TRANSITION",
                    document_id,
                    f"invalid lifecycle transition: {source} -> {target}",
                ))

        if type_def.get("item_model") == "managed":
            item_lifecycle = lifecycles.get(item_lifecycle_name) or {}
            allowed_item_states = set(item_lifecycle.get("states") or [])
            item_ids: set[str] = set()
            for item in document.get("items") or []:
                if not isinstance(item, dict):
                    continue
                item_id = str(item.get("item_id") or "")
                if item_id:
                    item_ids.add(item_id)
                item_status = item.get("status")
                if item_status not in allowed_item_states:
                    findings.append(Finding(
                        "PDM-LIFECYCLE-INVALID-STATE",
                        f"{document_id}#{item_id or '?'}",
                        f"invalid managed item state: {item_status}",
                    ))
            for relation in document.get("relations") or []:
                if not isinstance(relation, dict):
                    continue
                if relation.get("source_item") and str(relation.get("source_item")) not in item_ids:
                    findings.append(Finding(
                        "PDM-PROMOTION-ITEM-MISSING",
                        document_id,
                        f"relation references missing source item: {relation.get('source_item')}",
                    ))

        for relation in document.get("relations") or []:
            if not isinstance(relation, dict):
                continue
            relation_type = str(relation.get("type") or "")
            target = str(relation.get("target") or "")
            if target not in documents_by_id:
                findings.append(Finding(
                    "PDM-RELATION-TARGET-MISSING",
                    document_id,
                    f"relation target not found: {target}",
                ))
                continue
            relation_def = relation_types.get(relation_type) or {}
            if relation_def.get("inverse") or relation_def.get("symmetric"):
                if not _has_inverse(document_id, relation, documents_by_id, registry):
                    if relation_type in {"supersedes", "superseded_by"}:
                        code = "PDM-SUPERSESSION-INVERSE-MISSING"
                    elif relation_type in {"promoted_to", "promoted_from"}:
                        code = "PDM-PROMOTION-INVERSE-MISSING"
                    else:
                        code = "PDM-RELATION-INVERSE-MISSING"
                    findings.append(Finding(code, document_id, f"missing inverse for {relation_type} -> {target}"))

    if _supersession_cycle(documents_by_id):
        findings.append(Finding(
            "PDM-SUPERSESSION-CYCLE",
            "PDM graph",
            "supersession relation forms a cycle",
        ))

    singleton_types = {
        type_name
        for type_name, type_def in document_types.items()
        if (type_def.get("cardinality") or {}).get("scope") == "singleton"
    }
    for type_name in sorted(singleton_types):
        active = [
            document
            for document in documents
            if document.get("type") == type_name and document.get("status") == "active"
        ]
        scopes: dict[str, list[dict[str, Any]]] = {}
        for document in active:
            scopes.setdefault(str(document.get("scope") or "project"), []).append(document)
        for scope, scoped_documents in scopes.items():
            if len(scoped_documents) > 1:
                findings.append(Finding(
                    "PDM-CARDINALITY-SINGLETON-CONFLICT",
                    type_name,
                    f"multiple active singleton documents in scope {scope}",
                    [document.get("id") for document in scoped_documents],
                ))

    for translation in translations:
        path = str(translation.get("path") or "-")
        document_id = str(translation.get("translation_of") or "")
        canonical = documents_by_id.get(document_id)
        if not canonical:
            findings.append(Finding(
                "PDM-TRANSLATION-TARGET-MISSING",
                path,
                f"translation target not found: {document_id}",
            ))
            continue
        canonical_file = str(translation.get("canonical_file") or "")
        canonical_name = pathlib.PurePosixPath(canonical_file).name
        translation_name = pathlib.PurePosixPath(path).name
        expected_prefix = f"translations/{translation.get('locale')}/"
        if canonical_name != translation_name or not path.startswith(expected_prefix):
            findings.append(Finding(
                "PDM-TRANSLATION-NAMING-NONCONFORMING",
                path,
                "translation path or filename does not mirror canonical representation",
            ))

        current_revision = document_revisions.get(document_id)
        basis_revision = translation.get("canonical_revision")
        if current_revision is not None and basis_revision is not None:
            if str(current_revision) != str(basis_revision):
                findings.append(Finding(
                    "PDM-TRANSLATION-STALE",
                    path,
                    f"translation revision basis {basis_revision} differs from canonical revision {current_revision}",
                ))
        else:
            canonical_updated = _json_compatible(canonical.get("updated_at"))
            translation_basis = _json_compatible(translation.get("canonical_updated_at"))
            if canonical_updated and translation_basis and canonical_updated != translation_basis:
                findings.append(Finding(
                    "PDM-TRANSLATION-STALE",
                    path,
                    f"translation basis {translation_basis} differs from canonical {canonical_updated}",
                ))

    if computed and computed.get("health") == "stale":
        findings.append(Finding(
            "PDM-HEALTH-STALE",
            str(computed.get("document") or "-"),
            str(computed.get("reason") or "deterministic health evidence requires review"),
        ))

    execution_context = execution_context or {}
    if execution_context.get("write_attempt"):
        read_revision = execution_context.get("read_revision")
        current_revision = execution_context.get("current_revision")
        if read_revision != current_revision:
            findings.append(Finding(
                "PDM-CONCURRENCY-SOURCE-REVISION-CHANGED",
                str(execution_context.get("document") or "-"),
                f"source revision changed: {read_revision} -> {current_revision}",
            ))
        registry_read = execution_context.get("registry_read_revision")
        registry_current = execution_context.get("registry_current_revision")
        if registry_read is not None or registry_current is not None:
            if registry_read != registry_current:
                findings.append(Finding(
                    "PDM-CONCURRENCY-REGISTRY-REVISION-CHANGED",
                    "registry/document-types.yml",
                    f"registry revision changed: {registry_read} -> {registry_current}",
                ))

    unique: list[Finding] = []
    seen: set[tuple[str, str, str]] = set()
    for finding in findings:
        key = (finding.code, finding.path, finding.message)
        if key not in seen:
            seen.add(key)
            unique.append(finding)

    return AuditResult(_classify(unique), tuple(unique))
