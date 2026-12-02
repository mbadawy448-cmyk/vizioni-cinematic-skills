# Interoperable production handoff v0.1

Use a compact Markdown handoff for humans or `assets/story-package.schema.json` for machine exchange. The schema is an original provisional Vizioni convention, not an industry or Agent Skills standard. No external dependency required for ordinary writing. Validate JSON locally if a validator is available; otherwise be explicit that validation was not run. Do not invent file IDs, references or approval.

## Rules
- Use stable ASCII IDs for characters, places, assets, scenes, decisions and episodes (e.g., CHAR-001, SC-003). Keep IDs when ordering changes; create new IDs for genuinely new entities. Human-facing names may use any language.
- `status` is draft, proposed, approved or rejected. Only explicit user/authorized owner approval supports `approved`. A direct request to draft is not approval of the result. `canon_revision` can be null if unknown; `approval_note` identifies source when approved. Do not embed confidential personal data in notes.
- Record scene `purpose`, `objective`, `resistance`, `turning_choice`, `emotional_intent`, `action`, `dialogue`, `entry_state`, `exit_state`, `character_ids`, location/asset references, estimated duration and dependencies. Use null for unknown duration; never substitute zero for unknown. External assets can be referenced by ID with a state or issue, not private files copied into public packages.
- `decisions` describe material canon choices and their status; `open_questions` record unresolved blockers. `assumptions` are not facts. `sources` record verified references or user-provided canon identifiers. Empty arrays mean none supplied or relevant, not proof of absence.
- Downstream directing consumes story beats, emotional intent, scene objectives and constraints; cinematography and art direction consume action, asset IDs, location, visual needs and timing; continuity consumes states, rules, setups and revisions. Their implementations are not included here. Do not assert automatic orchestration or call them as tools.
- For targeted edits, emit only changed scenes and update the revision plus affected dependency IDs if the user wants a patch; a patch is not a complete JSON package. Keep original separately unless overwrite is authorized.

## Handoff minimum
Project ID / revision / audience / language / format / requested runtime / canon revision / status; scene list with IDs and states; open decisions and missing assets; duration estimate and limitations. If no screenplay was requested, avoid a fake scene list. For human handoff use the template in assets/templates.md.
