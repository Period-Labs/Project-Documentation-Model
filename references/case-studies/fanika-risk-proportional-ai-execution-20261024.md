# Case Study: Risk-Proportional AI Execution and Release Gates — Fanika (2026-10-24)

**Status:** Informational case study / proposed operating guidance, **not a normative PDM Core specification**.  
**Origin:** Fanika release recovery, Owner discussion and linked GitHub evidence on 2026-10-24 JST.  
**Purpose:** Help project owners and AI executors apply already-defined PDM verification principles to actual release, environment, and migration trade-offs without mistaking the number of warnings for the importance of the work.

## 1. Problem: exhaustive correctness can displace the intended outcome

AI executors may optimize for local certifiability: resolve every flagged test, build stronger isolation, expand the evidence matrix, or demand another review. Those steps are not automatically wrong, but they can increase delay and operational risk or conceal the difference between a *release-critical defect* and a *historical, noncritical presentation issue*.

**PDM already contains the general principle.** [Verification selection rule](../../spec/verification-and-evidence.md) states that the verification set comes from changed behavior and risk, not ritual, and asks which lowest-cost layer can detect a regression reliably. Its specialized verification layers are required when warranted by system risk, not universally. This case illustrates how to operationalize that principle rather than proposing a new mandatory Core property or blanket reduction of rigor.

A proper risk-based decision needs both:
- **Failure severity**: what harm could occur if the issue is real? Consider money, permissions, user identity, essential workflows, irreversible data/state, and legal/operational obligations.
- **Execution priority**: must this particular problem block *this release scope*, with this available evidence, timing and recovery plan? A pre-existing issue is not automatically safe, and a test failure is not automatically a release blocker.

Do not equate PDM's own document-audit `severity` or planning `blocked` status with a product's release-blocker determination; these are different models/authorities.

## 2. Concrete evidence and boundaries

### A. Fanika UI: browser failures versus functional impact

- [#845, real-WP/Chromium report](https://github.com/ELYSION-Co/fanika/pull/845): on QA-first candidate `#840@95332512`, the admin-bar port made the 375 px staff admin navigation tappable; before the port, that operation was obstructed. The candidate report was **19 PASS / 4 REVIEW / 2 FAIL**, not all-PASS.
- **R1**: an existing 46 px gap after a mobile admin bar disappears when scrolling (4 REVIEW).
- **R2**: an existing nonadministrator mobile-search spacing/overlap finding, approximately 15.2 px.
- **Guest overflow**: 783 px viewport rendered ~868 px content, 375 px viewport ~399 px content (2 FAIL), also observed in the pre-port baseline.
- These results *do not prove that overflow is harmless*. Inspect whether a necessary action/content is off-screen or otherwise unusable. If not, treat cosmetic/layout debt as a documented follow-up rather than requiring the release to correct every historical fail count.
- The [Owner's limited task supplement](https://github.com/ELYSION-Co/fanika/pull/845#issuecomment-6377109329) explicitly instructs Claude C to reuse evidence, assess real usability/essential information, correct only release-critical defects and seek Yano's judgment for unresolved UI choices. The supplement does **not** waive critical security/payment/Finance gates.

**Illustrative classification:**

| Finding | Practical decision | Why |
| --- | --- | --- |
| Staff administrator cannot tap the actual staff management route on mobile | Release BLOCK until fixed/tested | Critical operation inaccessible (actual regression) |
| R1 gap / R2 search spacing | Normally FOLLOW-UP or UI-authority REVIEW after impact check | Pre-existing presentation issue, not independently proven to block a workflow |
| Guest horizontal overflow | INVESTIGATE impact first; BLOCK if required content/controls are lost; otherwise FOLLOW-UP | "FAIL" label alone does not tell the product risk |
| Organizer can edit a Creator's login email, including a dual administrator+Creator account | Release BLOCK | Account identity / authorization takeover risk |

### B. Payment acceptance: a fresh disposable VM is not an intrinsic requirement

- [Fanika #630 disposable-VM Draft](https://github.com/ELYSION-Co/fanika/pull/630) connected existing payment harnesses to a VM-isolated run. It documented 5 test/procedure files and +758 lines; the actual VM launch, DB and browser verification were **NOT RUN** at that Draft checkpoint. The PR states it followed an Owner-approved simplified approach.
- **Do not retroactively label this specific approved VM proposal a mistake.** Payment data, raw artifacts or shared-host effects may justify isolation. The operational lesson is about the *decision process* before requiring another VM or a new harness.
- Start by defining the threat/side effect the new VM would contain: destructive DB writes, access to production-like secrets, untrusted raw data, network egress, irreversible host changes, or isolation evidence that an existing stack cannot provide. Determine whether an already isolated disposable environment can meet the same requirement with deterministic cleanup and reliable proof.
- Compare **reuse an existing WP/DB test stack with verified teardown** versus **new dedicated VM** on required isolation, test fidelity, setup time, owner/operator burden, resources, reproducibility and residual risk. Use a VM when that comparison demonstrates material benefit; do not construct it solely to make the executor feel more certain or to achieve an aesthetic form of perfect isolation.
- A clean success report must identify **what was actually run**; source/AST/unit proof is not VM runtime proof. Conversely, the absence of a new VM does not automatically make well-contained tests unacceptable.

### C. Finance: preserve safety while simplifying historical migration

- The [Finance F-01/F-24 implementation #838](https://github.com/ELYSION-Co/fanika/pull/838) introduces forward-only rights/cutover, but historical orders/withdrawal requests do not contain sufficient per-order-item payout attribution for unconditional backfilling. Product-code/isolated DB evidence exists; independent and historical release gates remain.
- The Owner **proposed**, and sought Yano's review of, a bounded alternative: a fixed transaction-origin cutover for new rights; keep earlier orders in legacy settlement; compare prior *receivable*, *requested*, *approved-but-unpaid*, and *actually transferred* amounts; record auditable office adjustments for differences. This was **a candidate, not an accepted final Finance Decision or permission to deploy**.
- A rigorous financial invariant remains: prevent any pre-cutover sale from being claimable twice through legacy windows/new rights or across Creator/Organizer. Do not infer missing historical attribution, equate a withdrawal request with a bank transfer, or automatically settle unproven balances. Unknown amounts must be held for individual reconciliation.
- The lesson is to **protect high-impact invariants strictly while allowing a simpler, reviewable business reconciliation instead of requiring artificial perfect historical reconstruction**.

## 3. Suggested decision procedure for human/AI release work

These steps are **reference operating guidance**, not new PDM Core requirements:

1. **Define the actual goal and authorized scope.** What user-visible outcome must ship? Which branch/release and what explicit Owner gates apply? State the decision deadline or practical constraint only if known; do not invent one.
2. **Name the concrete failure mode.** Who is affected, what action/state can fail, what loss occurs, and is it reversible? Describe a reproducible negative example rather than an abstract warning.
3. **Classify provenance and confidence.** New regression vs pre-existing defect; changed vs identical code/dependency; source hypothesis vs unit vs actual WP/DB/HTTP/browser vs production proof. No treating `[skip ci]` or submitted results as independent execution.
4. **Assess severity *and* release applicability.** Block for proven or credible money, authentication, permission, entitlement, corruption, migration or essential-operation harm. Noncritical unchanged cosmetics may be deferred after a usability check. Uncertainty with severe downside requires bounded negative testing or explicit HOLD, not optimistic PASS.
5. **Choose the lowest-cost *sufficient* verification or remedy.** Reuse existing evidence only for identical behavior/dependencies; prefer a focused test to a repeated full matrix; reuse an already controlled test stack unless another VM has a concrete safety justification. Compare time, resource use, cleanup/recovery capability and added complexity.
6. **Pick and record a disposition, not merely a warning count:**
   - `RELEASE_BLOCK` — release-critical; fix/test before affected scope ships.
   - `SCOPE_HOLD` — isolate only the uncertain feature/transaction *if* its writers, hooks, dependencies and legacy fallback are demonstrably inert/safe; otherwise release remains blocked.
   - `FOLLOW_UP` — safe-to-defer defect with impact and Owner/UI review explicitly noted.
   - `REVIEW_BY_AUTHORITY` — product/UI/business choice the executor must not settle on its own.
   These are **illustrative operational categories**, not additions to the PDM lifecycle/health registry. Do not replace formal `PASS/FAIL/REVIEW/SKIP/NOT RUN` test-evidence labels with them.
7. **Keep implementation and acceptance separate.** An implementer's local PASS and the fact that a code change is merged into an integration branch are not independent release ACCEPT. Use one integration writer and audit the final composed exact SHA. Do not repeat audits of identical surfaces without a concrete changed dependency or risk.
8. **Require explicit GO where authority belongs.** Integration branch updates, Test2 deployment, production, financial activation, migration and actual money movement may have separate authorization boundaries. Decision pressure does not silently waive them.

### Minimal agent instruction / executor handoff example

> Prioritize the release goal over collecting a perfect zero-warning report. For each issue, report: affected user/operation, real impact and reversibility, new-or-existing status, confidence/evidence, why it blocks or does not block the **specified release scope**, least-cost reliable corrective/verification option, estimated added complexity if material, decision owner, and `RELEASE_BLOCK / SCOPE_HOLD / FOLLOW_UP / REVIEW_BY_AUTHORITY` recommendation. Never downgrade money, authorization, privacy or irreversible-state risks to cosmetics. Do not set up a new VM or broad E2E suite without stating what existing setup or evidence cannot safely establish. Never claim a test or real payment ran when it did not. Keep the final merged SHA's independent acceptance and Owner deploy permissions separate.

## 4. What PDM should and should not encode

**PDM-native concepts already supporting this workflow:**
- `quality.test-plan`: verification scope, protected risks, applicable layers and acceptance criteria ([verification spec](../../spec/verification-and-evidence.md)).
- `planning.work-breakdown`: bounded packages and actual completion mapping, **not** automatically a day-to-day ticket queue ([work-breakdown type](../../spec/document-types/work-breakdown.md)).
- Document `authority`, `status`, `health`, `relations` and revision evidence: prevent obsolete instruction and self-acceptance from being interpreted as current approval ([Why](../../spec/why-and-principles.md)).
- Execution authorizations, risk scoring and release dispositions may be **project-specific procedure/policy**, not PDM documentation-graph lifecycle states.

**Do not** add a universal “all FAILs block” rule, a global threshold based on test counts, an automatic permission to skip tests, or a mandatory VM isolation layer. Likewise, a PDM audit finding's severity is not itself product release priority. The Project/Owner decides business impact; an executor supplies evidence and a bounded recommendation.

If this case motivates future normative work, derive it from the PDM Why and update a separately reviewed specification/registry/fixture proposal, rather than using this reference case as an implicit normative override. Relevant discussions may include [PDM #20 development continuity](https://github.com/Period-Labs/Project-Documentation-Model/issues/20) and [#9 execution authorization](https://github.com/Period-Labs/Project-Documentation-Model/issues/9). No schema change is proposed here.

## 5. Evidence / cross-project references

- [PDM verification and evidence boundary](../../spec/verification-and-evidence.md) — existing governing principle.
- [PDM Why and Design Principles](../../spec/why-and-principles.md).
- [Fanika temporary risk-based RC release Work Order](https://github.com/ELYSION-Co/fanika-docs/blob/main/docs/work-orders/rc-risk-based-release-operation-20261024.md) — project-specific, active work instruction; **not authority for PDM Core**.
- [Fanika #845](https://github.com/ELYSION-Co/fanika/pull/845) and [Owner follow-up](https://github.com/ELYSION-Co/fanika/pull/845#issuecomment-6377109329) — UI evidence and risk-based triage.
- [Fanika #630](https://github.com/ELYSION-Co/fanika/pull/630) — documented disposable VM candidate; **not evidence of a completed runtime VM trial**.
- [Fanika Finance #838](https://github.com/ELYSION-Co/fanika/pull/838), [Release Gate #645](https://github.com/ELYSION-Co/fanika/issues/645) — high-impact invariant and unresolved cutover.
- Fanika Owner conversation (2026-10-24 JST): raised the meta-problem of AI choosing exhaustive checks or new environments without weighting block importance. This case study is a generalization, **not a claim that all AI executors behave this way**.

**Review condition:** This case is a reference for operational judgment. Do not mark the Fanika release as GO, UI findings as harmless, #630 as technically unjustified, or historical Finance cutover as accepted merely because this article exists.
