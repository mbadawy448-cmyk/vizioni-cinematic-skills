# Shot handoff and review

Read the approved story, direction and visual package revisions. If an upstream artifact is absent, use explicit assumptions, not invented approval. Direction scene IDs, beat IDs and coverage IDs should be reused; character and asset IDs and revisions come from visual package. A standalone shot can omit upstream revisions with a documented reason. A shot ID remains stable across edits; a revision changes when its contents change.

For a human, deliver an ordered shot table: scene/shot ID; beat/coverage purpose; subject action and focal point; composition, lens and movement; light/focus; duration; entry/exit state; assets/revisions; dependencies/risks/priority. Keep technical fields relevant. For machine handoff use the supplied schema and example; do not add unknown values merely to satisfy a field. Null means unavailable or not applicable; explain important unknowns. Approval note must reflect real approval, not a self-assessment.

## Review actual or planned shots
- Compare shot to direction objective and locked asset revisions; flag unapproved substitutions, changed props, costume details, character proportions and unauthorized uploads.
- Compare start and end pose, action axis, eyelines, screen travel, geography, light direction, source state, crop and time. Inspect frame evidence, including middle frames where available; a first/last image is not proof of consistency throughout.
- Check exposure/focus, unwanted motion blur, visible warping, jitter, rolling artifacts, reflection/shadow errors, audio sync if supplied, cadence and editorial readability. Do not infer measured camera parameters from generated pixels.
- Report issue ID, evidence, severity (blocker/major/minor), likely cause (hypothesis), smallest repair, affected shots, approval needed and recheck criteria. Mark unobserved checks not assessed. No silent edits or reruns.
- Keep runtime estimate distinct from rendered length. Overlap and editorial handles are not part of the final duration unless explicitly selected. Preserve alternate shots separately; do not add alternate durations to the primary sequence total.

The JSON schema is an internal contract, not a standard. Schema validation does not establish upstream references, actual visual quality, model capabilities, or real approval; compare IDs/revisions to source packages during use.
