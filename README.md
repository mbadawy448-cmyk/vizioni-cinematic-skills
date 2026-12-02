# Vizioni Cinematic Agent Skills

Open-source, modular Agent Skills for narrative and cinematic production. **v0.1.0 release candidate** contains the first skill only. No private series assets or personal reference photos belong in this repository.

| Skill | State |
|---|---|
| [Screenwriting & Story Architecture](skills/screenwriting-story-architecture/) | Implemented; static validation |
| Cinematic Directing | Planned |
| Art Direction & Visual Development | Planned |
| Cinematography | Planned |
| Continuity & Quality Control | Planned |
| Production orchestration | Optional; not committed |

## Installation
Use the standalone skill ZIP in Claude's Customize → Skills upload flow, or copy `skills/screenwriting-story-architecture` into `.claude/skills/` (project) or `~/.claude/skills/` (personal) for Claude Code. Other clients may support the [Agent Skills specification](https://agentskills.io/specification); consult client docs. No runtime dependencies for the writing skill. The repository ZIP is source, not the Claude upload package.

## Design principles
Human approval gates, original sources and attribution, focused reference loading, stable scene/asset IDs, creative criticism and cross-skill handoffs. Platform-specific generation adapters are intentionally separate. The contract in `assets/story-package.schema.json` is provisional and not an industry standard.

## Maintainer checks
Python 3.10+; install `requirements-dev.txt` in a local environment and run `python tools/validate.py`. Checks metadata, references and schema/example consistency. CI runs these checks when published. This is structural validation, not a model benchmark, evidence of actual token savings, or audience testing. See [contribution rules](CONTRIBUTING.md), [security](SECURITY.md), [changes](CHANGELOG.md), and [release checklist](docs/release.md).

## License
Apache-2.0 for original repository material. External sources remain under their own rights. See the skill's THIRD_PARTY_NOTICES and bibliography. Release candidate prepared for owner approval; no repository is published by this package.
