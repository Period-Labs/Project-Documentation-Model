from __future__ import annotations

import json
from pathlib import Path

import pytest

from pdm_toolchain.cli import main
from pdm_toolchain.progress import collect_github, generate, parse_orders, render_html

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "fixtures" / "progress-work-orders.md"


def test_parse_and_dependency_validation():
    text = FIXTURE.read_text(encoding="utf-8")
    orders = parse_orders(text)
    assert len(orders) == 2
    assert orders[0]["next_owner"] == "Reviewer B"
    assert orders[1]["depends"] == ["WO-EX-001"]
    with pytest.raises(ValueError, match="duplicate Work Order ID"):
        parse_orders(text + "\n" + text)
    with pytest.raises(ValueError, match="unknown dependencies"):
        parse_orders(text.replace("WO-EX-001\n- updated", "WO-EX-999\n- updated"))


def test_stages_and_status_not_derived_from_pr():
    rows = parse_orders(FIXTURE.read_text(encoding="utf-8"))

    def fake(path):
        if "/pulls/" in path:
            return {"head": {"sha": "abc123"}, "base": {"ref": "somewhere"},
                    "draft": False, "merged_at": "2026-10-21T00:00:00Z", "state": "closed"}
        return {"total_count": 1, "check_runs": [
            {"status": "completed", "conclusion": "success"}]}

    result = collect_github(rows, None, fake)
    assert result[rows[0]["refs"][0]]["pr_state"] == "MERGED"
    assert result[rows[0]["refs"][0]]["ci"] == "PASS"
    assert rows[0]["state"] == "REVIEW"
    assert rows[0]["audit"] == "NOT RUN"
    assert rows[0]["integration"] == "NOT MERGED"
    assert rows[0]["release"] == "NO GO"


def test_incomplete_live_api_fails_closed():
    rows = parse_orders(FIXTURE.read_text(encoding="utf-8"))
    def fake(path):
        if "/pulls/" in path:
            return {"head": {"sha": "abc123"}, "draft": True, "state": "open"}
        return {"total_count": 101, "check_runs": [{"status": "completed", "conclusion": "success"}]}
    with pytest.raises(ValueError, match="incomplete check-runs"):
        collect_github(rows, None, fake)
    with pytest.raises(ValueError, match="GH_TOKEN"):
        collect_github(rows, None)


def test_command_generates_offline_all_three_formats(tmp_path):
    assert main(["progress", str(FIXTURE), "--check"]) == 0
    assert main(["progress", str(FIXTURE), "--out", str(tmp_path)]) == 0
    md = (tmp_path / "STATUS.md").read_text(encoding="utf-8")
    html = (tmp_path / "index.html").read_text(encoding="utf-8")
    data = json.loads((tmp_path / "status.json").read_text(encoding="utf-8"))
    assert "NOT FETCHED" in md
    assert "NOT FETCHED (offline)" in html
    assert "WO-EX-001" in md
    assert len(data["orders"]) == 2
    assert data["mode"].startswith("NOT FETCHED")


def test_html_payload_escaped():
    rows = parse_orders(FIXTURE.read_text(encoding="utf-8"))
    rows[0]["title"] = '</script><script>window.pwned=true</script>'
    html = render_html(rows, {}, "OFFLINE", "2026-10-21")
    assert rows[0]["title"] not in html
    assert "\\u003c/script" in html
