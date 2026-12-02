# Vizioni Cinematic Agent Skills

Open-source, modular Agent Skills for narrative and cinematic production. **v0.6.0 pre-release** contains six skills. No private series assets or personal reference photos belong in this repository.

| Skill | State |
|---|---|
| [Screenwriting & Story Architecture](skills/screenwriting-story-architecture/) | Implemented; static validation |
| [Cinematic Directing](skills/cinematic-directing/) | Implemented; static validation |
| [Art Direction & Visual Development](skills/art-direction-visual-development/) | Implemented; static validation |
| [Cinematography & Camera Techniques](skills/cinematography/) | Implemented; static validation |
| [Continuity & Quality Control](skills/continuity-quality-control/) | Implemented; static validation |
| [Production Orchestrator](skills/production-orchestrator/) | Implemented; structural checks |

## Installation
See the [getting-started guide](docs/getting-started.md) and [GitHub Releases](https://github.com/mbadawy448-cmyk/vizioni-cinematic-skills/releases). Use the standalone skill ZIP in Claude's Customize → Skills upload flow, or copy the chosen skill folder into `.claude/skills/` (project) or `~/.claude/skills/` (personal) for Claude Code. Other clients may support the [Agent Skills specification](https://agentskills.io/specification); consult client docs. No runtime dependencies for these skills; install each selected skill folder separately. The repository ZIP is source, not the Claude upload package.

## Design principles
Human approval gates, original sources and attribution, focused reference loading, stable scene/asset IDs, creative criticism and cross-skill handoffs. Platform-specific generation adapters are intentionally separate. The story, direction, visual, shot, QC and production manifest JSON contracts are provisional and not industry standards.

## Maintainer checks
Python 3.10+; install `requirements-dev.txt` in a local environment and run `python tools/validate.py`. Checks metadata, references and schema/example consistency. The [integrated preflight fixture](examples/integrated-preflight/) checks illustrative links across all five contracts. CI is configured to run these checks on push and pull request. This is structural validation, not a model benchmark, evidence of actual token savings, or audience testing. See [contribution rules](CONTRIBUTING.md), [security](SECURITY.md), [changes](CHANGELOG.md), and [release checklist](docs/release.md).

## License
Apache-2.0 for original repository material. External sources remain under their own rights. See the skill's THIRD_PARTY_NOTICES and bibliography. Release candidates are source snapshots; standalone installation ZIPs are separate from the repository.
