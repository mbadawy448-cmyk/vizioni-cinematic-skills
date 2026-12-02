# Workflow and decision ownership

Default sequence: brief → story → direction → visual → shot → preflight QC → authorized generation → edit/assembly → delivery QC → manual handoff. Direction and visual proposals can iterate; lock compatible revisions before shots. Adapt for single tasks, documentary, ads and other formats. Never manufacture a mandatory stage just to load a skill.

| Owner | Output | Authority boundary |
|---|---|---|
| Creative owner | approved brief, canon, spend and final sign-off | sole authority for scope or creative lock changes |
| Screenwriting | story-package | events, dialogue, character story |
| Directing | direction-package | dramatic intent, performance, staging and coverage |
| Art direction | visual-package | character/environment/prop identity, rights and asset locks |
| Cinematography | shot-package | optics, framing, movement, lighting and technical intent |
| QC | qc-report | findings and readiness evidence; no automatic creative approval |
| Orchestrator | production-manifest | routing, dependencies, status, scoped approval and receipts |

Preserve source package schemas; the manifest refers to them, not copies them. Use project_id, episode_id and canon_revision as scope; compare revision and status in each package, then validate internal scene/asset/beat/shot IDs. For current v0.1.0 package contracts see repository examples/integrated-preflight. A creative decision in a specialist's domain goes back to that specialist. Resolve conflict by asking one material question or proposing alternatives; do not regenerate while waiting.

A draft can be useful without downstream approval. For paid production, verify exact approved inputs, resolved references and a current preflight QC verdict; a blocked report stops the affected generation. Delivery requires QC of actual outputs, not the plan. For a later change, traverse dependent packages and job records; mark them stale, preserve accepted versions, and request targeted review. No silent changes to approved canon.
