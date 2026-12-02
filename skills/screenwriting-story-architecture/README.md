# Screenwriting & Story Architecture — v0.1.0
Vizioni AI Studio | Apache-2.0 | Initial release candidate

An Agent Skill for original narrative development, screenplays, episodic animation, advertising, dialogue, constructive criticism and production handoff. It does not generate media or require external services. The core instructions route to focused references only when needed. Content is English; output follows the user's language.

## Install
In Claude, enable skills and code execution/file creation where required, then Customize → Skills → create/upload skill. Upload the standalone ZIP containing the `screenwriting-story-architecture/` folder. See [Claude Help](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Availability varies by plan and admin settings.

For Claude Code, copy this folder into `.claude/skills/` in a project or `~/.claude/skills/` for personal use. For another Agent Skills-compatible client, follow its own installation instructions. Compatibility is designed around the open format, not verified in every client.

## Use
Ask for a film logline, family-animation episode outline, series bible, character story sheet, dialogue revision, screenplay or JSON production handoff. Specify the current stage, audience, duration, language and locked canon where relevant. You can ask for critique before drafting. Do not upload private child references into public repositories.

## Contents and validation
`SKILL.md` is the entry point. `references/` contains modular craft, audience and evidence guides; `assets/` contains reusable templates and the provisional v0.1 JSON schema and fictional example. See `references/sources.md` for sources and evidence limits. No runtime scripts, network access, paid generation, or bundled third-party excerpts. The parent repository has a static validation utility. This release has not been installed in Claude or benchmarked; no quality, token-saving or runtime guarantee is claimed.
