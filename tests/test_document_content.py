from __future__ import annotations

import pathlib

from pdm_toolchain import validate_document_content
from pdm_toolchain.validator import load_registry


ROOT = pathlib.Path(__file__).resolve().parent.parent


def metadata():
    return {
        "pdm_version": "0.1",
        "id": "checkout-human-e2e",
        "name": "Checkout Human E2E",
        "slug": "checkout-human-e2e",
        "type": "quality.verification-runbook",
        "status": "active",
        "created_at": "2026-09-23",
        "updated_at": "2026-09-23",
        "owners": ["period-labs"],
        "relations": [],
    }


def complete_body():
    return """
# Checkout Human E2E

## Purpose
Verify checkout acceptance.

## Target
Base URL: https://example.test/
Entry URL: https://example.test/checkout/

## Preconditions
The target deployment is complete.

## Access References
Use the staging customer credential from the approved secret store.

## Test Data
Use fixture customer-test and product-test.

## Procedure
1. Open the Entry URL.
2. Complete checkout.

## Expected Results
The confirmation page is displayed and an order ID is shown.

## Evidence
Capture the order ID and confirmation screenshot.

## Cleanup and Recovery
Cancel the test order after verification.

## Acceptance
All required steps pass and evidence is retained.
"""


def test_verification_runbook_content_valid():
    registry = load_registry(ROOT)
    result = validate_document_content(
        metadata(),
        complete_body(),
        registry,
        path="docs/checkout-verification-runbook.md",
        root=ROOT,
    )

    assert result.result == "valid"
    assert result.finding_codes == ()


def test_missing_required_section_is_invalid():
    registry = load_registry(ROOT)
    body = complete_body().replace(
        "## Evidence\nCapture the order ID and confirmation screenshot.\n",
        "",
    )
    result = validate_document_content(
        metadata(),
        body,
        registry,
        path="docs/checkout-verification-runbook.md",
        root=ROOT,
    )

    assert result.result == "invalid"
    assert "PDM-CONTENT-REQUIRED-SECTION-MISSING" in result.finding_codes


def test_empty_required_section_is_invalid():
    registry = load_registry(ROOT)
    body = complete_body().replace(
        "## Test Data\nUse fixture customer-test and product-test.",
        "## Test Data",
    )
    result = validate_document_content(
        metadata(),
        body,
        registry,
        path="docs/checkout-verification-runbook.md",
        root=ROOT,
    )

    assert result.result == "invalid"
    assert "PDM-CONTENT-REQUIRED-SECTION-EMPTY" in result.finding_codes


def test_verification_target_requires_execution_locator():
    registry = load_registry(ROOT)
    body = complete_body().replace(
        "Base URL: https://example.test/\nEntry URL: https://example.test/checkout/",
        "Use the normal checkout area.",
    )
    result = validate_document_content(
        metadata(),
        body,
        registry,
        path="docs/checkout-verification-runbook.md",
        root=ROOT,
    )

    assert result.result == "invalid"
    assert "PDM-CONTENT-TARGET-LOCATOR-MISSING" in result.finding_codes
