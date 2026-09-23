from __future__ import annotations

import pathlib
import re
from typing import Any

import yaml

from .validator import AuditResult, Finding, _classify, _schema_findings


_FRONT_MATTER_RE = re.compile(r"\A---\s*\n(?P<meta>.*?)\n---\s*(?:\n|\Z)", re.DOTALL)
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)


def _normalize_heading(value: str) -> str:
    value = re.sub(r"[\`*_~]", "", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value.casefold()


def parse_markdown_document(text: str) -> tuple[dict[str, Any] | None, str, list[Finding]]:
    findings: list[Finding] = []
    match = _FRONT_MATTER_RE.match(text)
    if not match:
        findings.append(Finding(
            "PDM-CONTENT-FRONT-MATTER-MISSING",
            "-",
            "managed Markdown document must begin with YAML front matter",
        ))
        return None, text, findings

    try:
        metadata = yaml.safe_load(match.group("meta")) or {}
    except yaml.YAMLError as exc:
        findings.append(Finding(
            "PDM-CONTENT-FRONT-MATTER-INVALID",
            "-",
            f"invalid YAML front matter: {exc}",
        ))
        return None, text[match.end():], findings

    if not isinstance(metadata, dict):
        findings.append(Finding(
            "PDM-CONTENT-FRONT-MATTER-INVALID",
            "-",
            "YAML front matter must be a mapping",
        ))
        return None, text[match.end():], findings

    return metadata, text[match.end():], findings


def _section_map(body: str) -> dict[str, str]:
    headings = list(_HEADING_RE.finditer(body))
    sections: dict[str, str] = {}
    for index, match in enumerate(headings):
        title = _normalize_heading(match.group(2))
        start = match.end()
        end = headings[index + 1].start() if index + 1 < len(headings) else len(body)
        sections.setdefault(title, body[start:end].strip())
    return sections


def validate_document_content(
    metadata: dict[str, Any],
    body: str,
    registry: dict[str, Any],
    *,
    path: str = "-",
    root: pathlib.Path | str,
) -> AuditResult:
    root = pathlib.Path(root)
    findings: list[Finding] = []

    findings.extend(_schema_findings(
        metadata,
        root / "schemas/document.schema.json",
        "PDM-SCHEMA-DOCUMENT-INVALID",
        path,
    ))

    type_name = str(metadata.get("type") or "")
    type_def = (registry.get("document_types") or {}).get(type_name)
    if not type_def:
        findings.append(Finding(
            "PDM-TYPE-UNKNOWN",
            path,
            f"unregistered document type: {type_name}",
        ))
        return AuditResult(_classify(findings), tuple(findings))

    sections = _section_map(body)
    required_sections = ((type_def.get("sections") or {}).get("required") or [])
    content_rules = ((type_def.get("validation") or {}).get("content") or {})
    require_nonempty = bool(content_rules.get("require_nonempty_sections", True))

    for required in required_sections:
        key = _normalize_heading(str(required))
        if key not in sections:
            findings.append(Finding(
                "PDM-CONTENT-REQUIRED-SECTION-MISSING",
                path,
                f"required section missing for {type_name}: {required}",
                {"section": required, "type": type_name},
            ))
            continue
        if require_nonempty and not sections[key].strip():
            findings.append(Finding(
                "PDM-CONTENT-REQUIRED-SECTION-EMPTY",
                path,
                f"required section is empty for {type_name}: {required}",
                {"section": required, "type": type_name},
            ))

    for rule in content_rules.get("required_markers") or []:
        if not isinstance(rule, dict):
            continue
        section_name = str(rule.get("section") or "")
        section = sections.get(_normalize_heading(section_name))
        if section is None:
            continue
        markers = [str(value) for value in (rule.get("any_of") or []) if str(value)]
        if markers and not any(marker.casefold() in section.casefold() for marker in markers):
            findings.append(Finding(
                str(rule.get("finding_code") or "PDM-CONTENT-REQUIRED-MARKER-MISSING"),
                path,
                f"section {section_name} lacks any required execution locator: {', '.join(markers)}",
                {"section": section_name, "any_of": markers},
            ))

    return AuditResult(_classify(findings), tuple(findings))


def validate_document_file(
    path: pathlib.Path | str,
    registry: dict[str, Any],
    *,
    root: pathlib.Path | str,
) -> AuditResult:
    path = pathlib.Path(path)
    text = path.read_text(encoding="utf-8")
    metadata, body, parse_findings = parse_markdown_document(text)
    if metadata is None:
        return AuditResult(_classify(parse_findings), tuple(parse_findings))

    result = validate_document_content(
        metadata,
        body,
        registry,
        path=str(path),
        root=root,
    )
    findings = [*parse_findings, *result.findings]
    return AuditResult(_classify(findings), tuple(findings))
