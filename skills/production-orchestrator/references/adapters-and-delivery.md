# Optional adapters and manual delivery

Default semi-automatic mode; no new subscription required by this skill. Integrations are optional and selected per task. Do not assume MCP/API access, tool controls, media support, credit pricing, local execution, or that a chat subscription includes programmatic access.

| Adapter type | Contract |
|---|---|
| Text model / specialist | package request, exact input revisions, requested output, limits, actual result |
| Image/video provider (e.g. Higgsfield or Flow where supported) | authorized references, shot/asset IDs, tool settings, estimate and units, job ID, actual cost, output pointers |
| Local assembly (e.g. Python/FFmpeg where available) | ordered accepted clips, timebase, trim in/out, audio/voice/music rights and timing, subtitles, aspect ratio, output location |
| QC | exact output revision, evidence, findings, pass/blocked/unverified, repair owner |
| Manual publisher | final delivery bundle, no publishing action |

Provider-specific options are maintained outside the core skill. Confirm current official documentation and tool responses before claiming capabilities. Do not use scraping, unofficial endpoints or automation that bypasses tool restrictions. An optional future n8n flow may persist jobs and dispatch supported adapters; this skill does not build or start that flow. Do not make paid API calls simply because another model lacks a feature.

Assembly is not creative editing: preserve approved rhythm and shot intent; produce an edit decision list first, resolve missing clips and audio, then assemble only when authorized. Retain original sources and non-destructive edits. Prefer local FFmpeg for deterministic trim, concat, overlays, audio mix and export where appropriate; complex animation and transitions may require human editing. Normalize resolution, frame rate and audio as needed; inspect actual media, not just filenames. Never claim lip sync, pacing, accessibility or render quality without evidence.

Delivery: export master and optional captions/subtitles, thumbnail, title/description drafts, rights/disclosure checklist, intended audience setting for owner review, and QC report. Owner uploads to YouTube manually. No OAuth setup or YouTube upload/publish action. If generation or editing tools are unavailable, deliver an executable plan and list missing pieces rather than claiming media was made.
