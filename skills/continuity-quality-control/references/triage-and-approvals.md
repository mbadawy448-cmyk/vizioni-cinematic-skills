# Severity, repair triage and approval

Severity is impact relative to the intended deliverable, not the reviewer's aesthetic preferences.

| Severity | Meaning | Action |
|---|---|---|
| blocker | Required dependency/permission missing, serious safety or rights issue, or unusable essential output | Stop affected gate; escalate |
| major | Material contradiction, loss of required action/dialogue, significant visual drift or technical defect | Fix or explicitly resolve before ready recommendation |
| minor | Local defect with limited impact, not a required acceptance failure | Prioritize by cost and value; document disposition |
| advisory | Optional creative improvement or nonblocking observation | Offer without imposing |

Use status `open`, `repair-proposed`, `repair-pending-review`, `verified-fixed`, `accepted-deviation`, or `not-an-issue`. Only verify a fix after checking new evidence. Accepted deviation requires an explicit accountable approval note for the specific revision; safety/legal requirements cannot be waived through this workflow. If no evidence yet, mark `unverified` or `risk` in evidence kind, never fabricate observations. Close false positives with reasoning.

Use gate verdict `blocked`, `changes-required`, `review-incomplete`, or `ready-for-owner-review`. Blocker findings that remain open dominate; major findings that remain open require changes; missing critical checks prevent a ready recommendation even if no defects were observed. A ready recommendation does not grant publication, budget, creative or legal approval. No single quality score can override a gate.

## Change control
Create a proposed repair with exact affected IDs and revisions, owner, minimal action, alternatives if genuinely different, risk of collateral changes, and acceptance/retest criteria. Prefer fixing a root cause to repeated local patches when multiple downstream defects share that cause. Preserve working files; never overwrite approved output without permission. Compare actual cost only if quote, credit consumption or rate and units are known; otherwise report relative effort and uncertainty. Escalate when a repair would change story/identity or require budget. After repair, review changed items and their dependencies, neighboring cuts and affected delivery checks; record evidence, revision and result. Do not claim efficiency gains without measured comparisons.
