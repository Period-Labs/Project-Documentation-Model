"""Read-only Work Order execution projection: Markdown + optional GitHub -> MD/HTML/JSON.

This is NOT a PDM Work Breakdown lifecycle/status authority. A PR check or merge
never changes manually attested audit, human acceptance, or production release.
"""
from __future__ import annotations

import datetime as dt
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.request

ORDER = re.compile(r"^##\s+(WO-[A-Za-z0-9-]+)\s+[—–:-]\s+(.+?)\s*$")
FIELD = re.compile(r"^-\s+([a-z][a-z0-9_-]*):\s*(.*?)\s*$")
PR_URL = re.compile(r"^https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)/pull/([0-9]+)(?:/.*)?$")
REQUIRED = {"area", "priority", "owner", "state", "implementation", "verification",
            "audit", "integration", "release", "next", "updated"}
STATES = {"PLANNED", "WORKING", "REVIEW", "BLOCKED", "HOLD", "DONE"}
STAGES = {"done", "partial", "pending", "blocked", "unknown", "na"}
PRIORITIES = {"P0", "P1", "P2", "P3"}
STATE_NAMES = {"PLANNED": "未着手", "WORKING": "作業中", "REVIEW": "確認中",
               "BLOCKED": "阻害", "HOLD": "保留", "DONE": "完了"}


def parse_orders(source: str) -> list[dict]:
    """Parse an explicitly scoped operational ledger, without guessing statuses."""
    orders: list[dict] = []
    current: dict | None = None
    for lineno, line in enumerate(source.splitlines(), 1):
        match = ORDER.match(line)
        if match:
            if current is not None:
                orders.append(current)
            current = {"id": match[1], "title": match[2]}
            continue
        if line.startswith("## "):
            if current is not None:
                orders.append(current)
                current = None
            continue
        if current is None:
            continue
        field = FIELD.match(line)
        if field:
            if field[1] in current:
                raise ValueError(f"line {lineno}: duplicate {field[1]}")
            current[field[1]] = field[2]
    if current is not None:
        orders.append(current)
    if not orders:
        raise ValueError("no records: expected '## WO-ID — Title'")
    ids: set[str] = set()
    for row in orders:
        key = row["id"]
        if key in ids:
            raise ValueError(f"duplicate Work Order ID: {key}")
        ids.add(key)
        missing = REQUIRED - row.keys()
        if missing:
            raise ValueError(f"{key}: missing fields: {', '.join(sorted(missing))}")
        if row["state"] not in STATES or row["priority"] not in PRIORITIES:
            raise ValueError(f"{key}: invalid state/priority")
        try:
            dt.date.fromisoformat(row["updated"])
        except ValueError as exc:
            raise ValueError(f"{key}: invalid updated date") from exc
        stages = row.get("stages", "")
        if stages:
            values = [part.strip() for part in stages.split("|")]
            if len(values) != 6 or any(value not in STAGES for value in values):
                raise ValueError(f"{key}: stages must be six allowed values")
            row["stage_values"] = values
        else:
            row["stage_values"] = ["unknown"] * 6
        row["refs"] = [part.strip() for part in row.get("refs", "").split(",") if part.strip()]
        row["depends"] = [part.strip() for part in row.get("depends", "").split(",") if part.strip()]
        row["next_owner"] = row.get("next_owner") or row["owner"]
    for row in orders:
        unknown = set(row["depends"]) - ids
        if unknown:
            raise ValueError(f"{row['id']}: unknown dependencies: {sorted(unknown)}")
    return orders


def _github_get(path: str, token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com" + path,
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "pdm-progress/0.1", "Authorization": "Bearer " + token},
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.load(resp)


def collect_github(orders: list[dict], token: str | None, getter=None) -> dict:
    """Live GitHub facts. Fail the whole refresh on API errors: never fake freshness."""
    if not token and getter is None:
        raise ValueError("--github requires GH_TOKEN or GITHUB_TOKEN (read-only)")
    getter = getter or (lambda path: _github_get(path, token))
    results: dict[str, dict] = {}
    for row in orders:
        for url in row["refs"]:
            match = PR_URL.fullmatch(url)
            if not match or url in results:
                continue
            repo, number = match.groups()
            from urllib.parse import quote
            api_repo = quote(repo, safe="/")
            pr = getter(f"/repos/{api_repo}/pulls/{number}")
            head = (pr.get("head") or {}).get("sha") or ""
            if not head:
                raise ValueError(f"{url}: GitHub did not return head SHA")
            checks = getter(f"/repos/{api_repo}/commits/{head}/check-runs?per_page=100")
            if checks.get("total_count", 0) > len(checks.get("check_runs", [])):
                raise ValueError(f"{url}: incomplete check-runs page")
            runs = checks.get("check_runs", [])
            if not runs:
                ci = "NOT RUN / UNKNOWN"
            elif any(c.get("status") != "completed" for c in runs):
                ci = "RUNNING"
            elif any(c.get("conclusion") in {"failure", "timed_out", "cancelled", "action_required"} for c in runs):
                ci = "FAIL / REVIEW"
            elif all(c.get("conclusion") == "success" for c in runs):
                ci = "PASS"
            else:
                ci = "REVIEW / SKIPPED"
            results[url] = {
                "pr_state": "MERGED" if pr.get("merged_at") else
                            "DRAFT" if pr.get("draft") else str(pr.get("state", "UNKNOWN")).upper(),
                "head_sha": head, "base": (pr.get("base") or {}).get("ref"),
                "merged_at": pr.get("merged_at"), "ci": ci,
                "updated_at": pr.get("updated_at"),
            }
    return results


def _cell(value: object) -> str:
    return str(value or "—").replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def render_markdown(orders: list[dict], facts: dict, mode: str, timestamp: str) -> str:
    lines = [
        "# Work Order Progress",
        "",
        "<!-- GENERATED: edit the input ledger, not this projection. -->",
        f"Generated: {timestamp} (UTC) / GitHub: {mode}",
        "",
        "PR merge / CI PASS are external evidence, not audit acceptance, target integration, human approval or deployment.",
        "",
        "| Priority | Work Order | Owner | State | Implementation | Verification | Audit | Integration | Human approval | Release | Next action | GitHub PR / CI |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for row in sorted(orders, key=lambda x: (x["priority"], x["state"], x["id"])):
        pr_url = next((url for url in row["refs"] if PR_URL.fullmatch(url)), None)
        gh = facts.get(pr_url, {}) if pr_url else {}
        pr_info = (f"[{gh.get('pr_state', 'NOT FETCHED')}]({pr_url}) / {gh.get('ci', 'UNKNOWN')}"
                   if pr_url else "—")
        title = f"[{row['id']} {row['title']}]({pr_url})" if pr_url else f"{row['id']} {row['title']}"
        cells = [row["priority"], title, row["next_owner"], STATE_NAMES[row["state"]],
                 row["implementation"], row["verification"], row["audit"], row["integration"],
                 row.get("approval", "未確認"), row["release"], row["next"], pr_info]
        lines.append("| " + " | ".join(_cell(v) for v in cells) + " |")
    lines.append("")
    return "\n".join(lines)


def render_html(orders: list[dict], facts: dict, mode: str, timestamp: str) -> str:
    data = {"orders": orders, "facts": facts, "mode": mode, "at": timestamp}
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    html = """<!doctype html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PDM Work Order Progress</title>
<style>
:root{font-family:system-ui,sans-serif;color:#182334;background:#f6f8fa}
body{max-width:1450px;margin:auto;padding:22px}
h1{font-size:25px}p,small{color:#627086}.controls{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}
input,select{font:inherit;padding:9px 12px;border:1px solid #c4cfdb;border-radius:7px;background:#fff}
input{min-width:250px;flex:1}.wrap{overflow-x:auto;background:#fff;border:1px solid #e0e7ee;border-radius:10px}
table{border-collapse:collapse;width:100%;min-width:1150px;font-size:13px}
td,th{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid #e8edf3}
th{background:#edf2f7;position:sticky;top:0}tr:last-child td{border-bottom:0}
a{color:#145ca7}span.tag{display:inline-block;padding:2px 6px;border-radius:5px;background:#eef1f6}
</style></head><body>
<h1>Work Order Progress</h1><p id="meta"></p>
<div class="controls"><input id="query" type="search" placeholder="ID・作業・担当・次の作業を検索">
<select id="state"><option value="">全状態</option></select><select id="priority"><option value="">全優先度</option></select>
<select id="owner"><option value="">全担当</option></select></div>
<p id="count"></p><div class="wrap"><table><thead><tr><th>優先</th><th>Work Order</th><th>担当</th><th>状態</th><th>実装</th><th>検証</th><th>監査</th><th>統合</th><th>Owner</th><th>公開</th><th>次</th><th>PR/CI</th></tr></thead><tbody id="rows"></tbody></table></div>
<p><small>Source ledger is authoritative for assertions. GitHub CI and merge status do not authorize release.</small></p>
<script id="payload" type="application/json">@@DATA@@</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('payload').textContent);
const byId=id=>document.getElementById(id);
const el=(tag,text)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=String(text);return n};
const states={PLANNED:'未着手',WORKING:'作業中',REVIEW:'確認中',BLOCKED:'阻害',HOLD:'保留',DONE:'完了'};
function options(id,values){[...new Set(values)].sort().forEach(v=>{const n=el('option',v);n.value=v;byId(id).append(n)})}
options('state',data.orders.map(x=>x.state));options('priority',data.orders.map(x=>x.priority));
options('owner',data.orders.map(x=>x.next_owner));
byId('meta').textContent='生成 '+data.at+' UTC / GitHub '+data.mode+' / '+data.orders.length+'件';
function cell(tr,value){const td=el('td',value===undefined||value===null||value===''?'—':value);tr.append(td);return td}
function render(){const q=byId('query').value.trim().toLowerCase();const body=byId('rows');body.replaceChildren();let count=0;
for(const x of data.orders){if(byId('state').value&&x.state!==byId('state').value)continue;
if(byId('priority').value&&x.priority!==byId('priority').value)continue;
if(byId('owner').value&&x.next_owner!==byId('owner').value)continue;
if(![x.id,x.title,x.area,x.owner,x.next,x.audit,x.integration].join(' ').toLowerCase().includes(q))continue;
count++;const tr=el('tr');cell(tr,x.priority);const title=cell(tr,x.id+' '+x.title);cell(tr,x.next_owner);
cell(tr,states[x.state]||x.state);cell(tr,x.implementation);cell(tr,x.verification);cell(tr,x.audit);
cell(tr,x.integration);cell(tr,x.approval||'未確認');cell(tr,x.release);cell(tr,x.next);
const ref=(x.refs||[]).find(v=>v.startsWith('https://github.com/')&&v.includes('/pull/'));
const gh=(data.facts||{})[ref]||{};const td=cell(tr,gh.pr_state?gh.pr_state+' / '+gh.ci:'NOT FETCHED');
if(ref){const a=el('a',x.id);a.href=ref;a.target='_blank';a.rel='noopener noreferrer';title.replaceChildren(a);td.append(el('span',' '+(gh.head_sha||'').slice(0,8)));}
body.append(tr);}
byId('count').textContent=count+' / '+data.orders.length+'件';}
for(const id of ['query','state','priority','owner'])byId(id).addEventListener(id==='query'?'input':'change',render);
render();
</script></body></html>"""
    return html.replace("@@DATA@@", payload)


def generate(source: Path, output: Path, *, github: bool = False,
             token: str | None = None, getter=None) -> int:
    orders = parse_orders(source.read_text(encoding="utf-8"))
    mode = "LIVE" if github else "NOT FETCHED (offline)"
    facts = collect_github(orders, token or os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN"), getter) if github else {}
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    output.mkdir(parents=True, exist_ok=True)
    (output / "STATUS.md").write_text(render_markdown(orders, facts, mode, stamp), encoding="utf-8")
    (output / "index.html").write_text(render_html(orders, facts, mode, stamp), encoding="utf-8")
    (output / "status.json").write_text(json.dumps({"at": stamp, "mode": mode, "orders": orders, "github": facts},
                                                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(orders)
