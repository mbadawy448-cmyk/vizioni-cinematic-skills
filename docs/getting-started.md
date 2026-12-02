# Getting started

## What this project is
Six independently installable Agent Skills for cinematic production: five specialist roles and a lightweight orchestrator. They provide instructions, craft references, templates and provisional JSON handoffs. No model API, MCP, editor, paid provider or automation engine is bundled. They are not autonomous background workers and cannot guarantee generation quality, consistency or savings.

## Install
Download the desired standalone ZIP from [Releases](https://github.com/mbadawy448-cmyk/vizioni-cinematic-skills/releases). Each archive contains exactly one skill folder. In Claude, use Customize → Skills → Create skill → Upload (see [official instructions](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)); enable the selected skills. In Claude Code, copy each folder under .claude/skills/ in the project or ~/.claude/skills/ for personal use. Other Agent Skills clients: consult their installation instructions. Do not upload the full repository archive as one skill.

## Choose a workflow
For one task, use one skill. For a full episode, start with the orchestrator and the current brief, then use the five specialists as needed. Keep a private workspace for real assets, approvals, media and credentials; never add them to this public repository. Example instruction:

> Use the production orchestrator to plan a 60-second family animation. Keep my supplied character sheets and canon unchanged. List the current stage, required package revisions, blockers, and next action. No external generation, paid calls or publication. Ask before any material creative change.

Then ask screenwriting for a story package; approve or revise. Directing turns approved story into dramatic beats and coverage. Art direction resolves identity/asset references and design locks; cinematography turns approved requirements into shot plans. QC reviews the current packages and returns evidence-based findings; repair the affected stage. Human approval is separate. Use the orchestrator to assemble scoped generation task packets only after prerequisites and budget are verified. Higgsfield and Flow are optional; actual integration, cost and supported controls must be verified with their own tools.

## Semi-automated production
Use existing authorized assets; generate only the needed shots through supported tools. Record provider job IDs and costs. Approve the edit decision list; local editing/FFmpeg may assemble accepted clips if available. Review the actual master, captions, audio and metadata. Owner uploads to YouTube manually. No new subscription or paid generation is triggered by installing these skills. Optional future n8n integration is outside this release.

## Handoffs and revisions
The story, direction, visual, shot and QC schemas are v0.1.0; the orchestrator manifest references their IDs and revisions. See [integrated preflight](../examples/integrated-preflight/README.md) and the manifest example under the orchestrator assets. The example is deliberately blocked due to an unapproved reference. Do not infer that structural validity authorizes production or confirms real media quality. Store approvals with exact revisions and budget scope. On an upstream change, mark dependents stale and review only affected work.

## Troubleshooting
If a skill does not activate, verify it is installed/enabled and request it explicitly. If a tool is unavailable, produce a task packet instead of inventing execution. If a paid job times out, reconcile before retrying. If output differs from an approved reference, route an evidence-based finding to the responsible specialist. If quality cannot be inspected, mark unverified. Report reproducible issues without private images, keys, or third-party material.

## Maintainers
Install requirements-dev.txt and run python tools/validate.py. For packaging, run python tools/package_release.py. These are offline structural checks and archive creation, not model or audience benchmarks. See release.md and CONTRIBUTING.md.
