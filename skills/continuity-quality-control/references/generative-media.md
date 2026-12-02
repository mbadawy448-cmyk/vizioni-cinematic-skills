# Generative image and video QC

## Review without claiming automated metrics
For stills inspect the supplied pixels at relevant scale. For clips with access to playback, inspect beginning/end, action transitions and suspicious intervals; review full motion when possible. If only sampled frames are supplied, report the actual sample coverage and leave motion, audio and between-frame defects unchecked. A video filename, prompt or thumbnail is not evidence of actual clip quality. Log artifact ID, revision, model/config only when known, timecode basis (source or timeline), observed frame/interval and reference revision.

Review subject and background stability, facial/design drift, anatomy and joint plausibility, hand-object contact, object persistence, occlusion, geometry, temporal flicker, smoothness, intended camera movement, spatial relationships, text and symbols, action completeness and agreement with the approved shot purpose. Evaluate stylized worlds against their own established rules, not strict photorealism. Distinguish aesthetic quality from compliance with intent; a beautiful clip with the wrong costume is still a defect.

VBench and related research provide useful evaluation dimensions, not project-specific scores. Do not report identity percentages, flicker frequency or physics metrics unless actually computed with a described validated method. No facial recognition or face-matching service is required. Avoid claiming that any model, seed, lens keyword or reference count guarantees identity retention.

## Diagnosis and least-cost repair
Classify likely causes as hypotheses: missing/stale anchor, overcomplicated motion, competing prompt requirements, inconsistent start/end frame, unsupported control, temporal drift, edit mismatch, or post artifact. Preserve the accepted clip and provenance. Compare fixes:
- Existing take/trim/crop or cutaway, if it preserves continuity and framing.
- Local compositing, cleanup, retime or color match, with risks to text, face geometry and motion.
- Targeted regeneration of one affected shot using approved anchors and one changed variable when feasible.
- Upstream revision only if the original design/shot is infeasible, with owner approval and dependency review.

Log what changed, why, actual usage if supplied, and what must be retested. Stop when the required acceptance criteria are met or the authorized retry budget is reached. Never start a paid retry, upload a reference or publish footage without distinct user authorization.
