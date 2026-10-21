# Work Order Progress Projection (Experimental Tooling)

## Purpose and boundary

Run **one deterministic command**, without a language model, to render human-readable
operational Work Order progress from a Markdown ledger plus optional read-only GitHub PR/CI
facts. The outputs are an HTML dashboard, a Markdown summary, and a machine-readable JSON
snapshot.

This is an **implementation/tooling projection**, not a new PDM document type and **not**
a change to the PDM Core model. It neither replaces an accepted Plan or
\`planning.work-breakdown\`, nor creates PDM managed item identities. The ledger's
\`WO-...\` IDs are local execution references unless a project explicitly connects
them to canonical item addresses (for example \`backlog-id#item-id\`).

The operational ledger's maintained author, next actor, human approval, audit verdict,
integration and release fields are externally governed assertions. The renderer copies
them without inference, and never writes them back. A merged PR or green CI does **not**
mean implementation, independent audit, integration into an intended final target,
human acceptance, or release is complete.

## Quick start

Install this repository with \`pip install -e .\` (or \`pip install -e '.[dev]'\`),
then use:

~~~sh
pdm progress fixtures/progress-work-orders.md --out build/work-orders
pdm progress fixtures/progress-work-orders.md --check

# Strict live GitHub overlay (read-only GitHub pull requests + check runs):
GH_TOKEN=... pdm progress /path/to/work-orders.md --out build/work-orders --github
~~~

The generated files are:
- \`build/work-orders/STATUS.md\`: no JavaScript; reviewable diff.
- \`build/work-orders/index.html\`: standalone and offline-openable; embeds snapshot.
- \`build/work-orders/status.json\`: structured projection with source and GitHub facts.

The HTML/JSON/MD are all generated derivatives; edit the source Markdown instead.
For a daily/current dashboard, run the command in a trusted scheduled job or on demand
and publish only to authorized viewers. **Private repository data must not be published
to public GitHub Pages.** Tokens must not appear in generated output or logs.

## Input contract (v0)

An execution ledger is normal Markdown with sections:

~~~md
## WO-EX-001 — Example payment checkout acceptance
- area: Payments
- priority: P0
- owner: Engineer A
- next_owner: Reviewer B
- state: REVIEW
- implementation: Implemented in Draft
- verification: 5/5 synthetic tests PASS
- audit: NOT RUN
- integration: NOT MERGED to final target
- approval: NOT VERIFIED
- release: NO GO
- next: Request independent review
- blocker:
- depends:
- stages: done | partial | pending | pending | pending | pending
- refs: https://github.com/org/repo/pull/42
- updated: 2026-10-21
~~~

Required fields: \`area\`, \`priority\`, \`owner\`, \`state\`, \`implementation\`,
\`verification\`, \`audit\`, \`integration\`, \`release\`, \`next\`, \`updated\`.

Allowed priorities: P0–P3. Allowed state values: PLANNED, WORKING, REVIEW, BLOCKED,
HOLD, DONE. Optional \`stages\` contains exactly six values corresponding to
implementation, verification, audit, integration, Owner acceptance and release;
each value is one of done, partial, pending, blocked, unknown, na. Omitted stages
become six unknowns, not PASS. \`depends\` is a comma-separated list of other
local Work Order IDs; unknown IDs fail validation. \`refs\` is a comma-separated
list of evidence URLs, including optional GitHub PR URLs. Maintain one Work Order
identity over actor changes.

## Current and stale evidence

With \`--github\`, the command requires GH_TOKEN or GITHUB_TOKEN and fetches each
unique referenced PR and the HEAD's check runs from GitHub. The snapshot captures
PR status, HEAD, base, merge date, CI summary and last update. If token is missing,
GitHub is unreachable, data is incomplete (including >100 check runs), or a PR is
inaccessible, the command fails rather than presenting a partially refreshed
dashboard as current.

Without \`--github\`, the output explicitly says **NOT FETCHED (offline)**; stored
manual attestation is still shown, but no live PR/CI claim is made.

Checks are HEAD-specific. A successful check may be for a different branch or
different acceptance scope than the intended Work Order. The projection only reports
external facts; it does not derive authoritative \`audit\`, \`integration\`,
\`approval\` or \`release\` status. Those require their own evidence and revision
reconciliation, in accordance with PDM Core, Verification and Orchestrate contracts.

## Future adapter contract

The generic converter can be extended with **read-only** adapters for PDM managed
backlog items, Work Breakdown/Plan references, Orchestrate execution archives and
other CI systems. Each adapter must preserve canonical document/item ID, revision,
status vs health, evidence provenance, and unresolved findings. The converter should
surface mismatches (for example PR HEAD newer than last audited SHA), not silently
advance lifecycle or assert completion.

The initial CLI is intended to provide an immediately reusable executor-free
projection while higher-level Core document graph readers and conformance tests
are completed. Its exact CLI syntax and Markdown ledger format are tooling
contracts, not normative PDM Core requirements.
