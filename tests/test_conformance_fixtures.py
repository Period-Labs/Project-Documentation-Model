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
    parts = dotted_path.split(".")
    current = value
    for part in parts[:-1]:
        current = current[part]
    current[parts[-1]] = replacement


CORE_CASES = load_yaml("fixtures/core-cases.yml")["cases"]
REGISTRY_CASES = load_yaml("fixtures/registry-cases.yml")["cases"]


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
