# Example operational Work Order ledger

This file is a test fixture, not a planning.work-breakdown document or canonical task state.

## WO-EX-001 — Sample checkout validation
- area: Checkout
- priority: P0
- owner: Implementer A
- next_owner: Reviewer B
- state: REVIEW
- implementation: Draft PR
- verification: local tests PASS
- audit: NOT RUN
- integration: NOT MERGED
- approval: NOT VERIFIED
- release: NO GO
- next: Independent review of payment guard
- blocker:
- depends:
- stages: done | done | pending | pending | pending | pending
- refs: https://github.com/example-org/example-repo/pull/42
- updated: 2026-10-21

## WO-EX-002 — Sample release gate
- area: Operations
- priority: P1
- owner: Owner
- state: HOLD
- implementation: Pending
- verification: NOT RUN
- audit: NOT RUN
- integration: NOT MERGED
- release: NO GO
- next: Wait for verified rollback receipt
- depends: WO-EX-001
- updated: 2026-10-21
