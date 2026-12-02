# Asset workflow and generation handoff
## Asset manifest
Every reusable asset gets an immutable ID, type, revision, owner/parent ID if applicable, status, approval note, reference pointers, locked features, allowed variation, usage constraints and dependencies pinned to specific revisions. Use explicit IDs already supplied by story/direction packages. Do not encode personal identities in public paths. Keep original images and project data outside the skill folder.

Recommended private layout: `assets/<asset-id>/<revision>/<view-or-state>.<ext>` with a project manifest mapping paths and checksums where available. Never replace an approved revision in place. Use a candidate version for edits; compare before approving. Track which derived views, scenes and generation prompts use the master anchor. If an anchor, render style or locked wardrobe changes, mark dependents stale until reviewed; do not automatically discard the previous approved version. Identify the exact reason and the smallest repair.

## Reference bundle for a shot
Select by scene requirements: approved identity anchor, matching outfit/state, angle-specific view when useful, environment view and narrative prop only if visible. Avoid conflicting or redundant references. Separate: (a) locked identity and materials, (b) current look and state, (c) scene-specific pose/action, (d) allowed environmental variation. Provide a concise visual spec independent of the generator. Tool-specific parameters and actual calls belong to an adapter or production operator and must follow current tool docs and user permission. Never assume a seed or reference weight transfers across platforms.

## Budget controls
Reuse existing accepted assets when suitable; generate only missing coverage. Prioritize identity and silhouette before detail variants. Check output resolution requirements and reference limits with the actual platform, not guesses. Use a small approved anchor set for iterations. Inspect candidates before requesting more images; local edit/inpaint/crop may be appropriate when only one detail is wrong, subject to available tools and authorization. Do not claim measured credit savings. If cost is unknown, mark it unknown; request user approval before spending. Maintain a record of tool, model/version if known, inputs, prompt, seed if supported, output and review status in the private project, not this public package.

## Change control
A change to a lock is a proposal with reason and affected IDs. An accepted change creates a revision and identifies stale dependents. A scene-specific adjustment is a state, not a redesign. Review each dependency against the current approved revision before handoff. Never use a rejected candidate as a production reference simply because it is attractive.
