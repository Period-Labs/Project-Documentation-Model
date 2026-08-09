from __future__ import annotations

import copy
import pathlib

import pytest
import yaml

from pdm_toolchain import audit_graph, validate_registry
from pdm_toolchain.validator import load_registry


ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_yaml(relative_path):
    return yaml.safe_load((ROOT / relative_path).read_text(encoding="utf-8")) or {}


def set_path(value, dotted_path, replacement):
    """Apply fixture mutations while allowing dots inside registry keys.

    Registry keys such as ``specification.core`` and ``planning.backlog`` are
    semantic identifiers, while fixture mutation paths also use dots as path
    separators. At each dictionary level, consume the longest prefix that
    matches an existing key. The final key may be newly introduced by a
    mutation, as in the symmetric-relation inverse fixture.
    """
    parts = dotted_path.split(".")
    current = value
    index = 0

    while index < len(parts) - 1:
        if not isinstance(current, dict):
            raise KeyError(dotted_path)

        matched_key = None
        matched_end = None
        for end in range(len(parts) - 1, index, -1):
            candidate = ".".join(parts[index:end])
            if candidate in current:
                matched_key = candidate
                matched_end = end
                break

        if matched_key is None:
            raise KeyError(dotted_path)

        current = current[matched_key]
        index = matched_end

    final_key = ".".join(parts[index:])
    if not isinstance(current, dict):
        raise KeyError(dotted_path)
    current[final_key] = replacement


CORE_CASES = load_yaml("fixtures/core-cases.yml")["cases"]
REGISTRY_CASES = load_yaml("fixtures/registry-cases.yml")["cases"]
TRANSLATION_REVISION_CASES = load_yaml("fixtures/translation-revision-cases.yml")["cases"]


@pytest.mark.parametrize("case", CORE_CASES, ids=lambda case: case["id"])
def test_core_fixture(case):
    registry = load_registry(ROOT)
    result = audit_graph(
        case.get("documents"),
        case.get("translations"),
        registry,
        execution_context=case.get("execution_context"),
        computed=case.get("computed"),
        root=ROOT,
    )

    assert result.result == case["expect"]
    for code in case.get("findings") or []:
        assert code in result.finding_codes


@pytest.mark.parametrize("case", REGISTRY_CASES, ids=lambda case: case["id"])
def test_registry_fixture(case):
    registry = copy.deepcopy(load_registry(ROOT))
    mutation = case.get("mutation")
    if isinstance(mutation, dict):
        set_path(registry, mutation["path"], mutation["value"])

    result = validate_registry(registry, root=ROOT)

    assert result.result == case["expect"]
    for code in case.get("findings") or []:
        assert code in result.finding_codes


@pytest.mark.parametrize("case", TRANSLATION_REVISION_CASES, ids=lambda case: case["id"])
def test_translation_revision_fixture(case):
    registry = load_registry(ROOT)
    result = audit_graph(
        case.get("documents"),
        case.get("translations"),
        registry,
        execution_context=case.get("execution_context"),
        computed=case.get("computed"),
        document_revisions=case.get("document_revisions"),
        root=ROOT,
    )

    assert result.result == case["expect"]
    for code in case.get("findings") or []:
        assert code in result.finding_codes
