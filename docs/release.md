# Release checklist

- Confirm owner authorization for public source and license; exclude private data and third-party content.
- Run python tools/validate.py; confirm GitHub Actions structural checks. No claim of model testing or measured savings.
- Run python tools/package_release.py to generate one ZIP per skill and SHA256SUMS in dist/. Each ZIP contains exactly one skill folder. Source archives are separate.
- For v0.6.0 use the Publish skill pre-release workflow. It can run on the explicitly versioned push or be dispatched manually on main. It validates before packaging, creates a GitHub pre-release only if that tag does not already have a release, and never replaces existing release assets. Review Actions and the Releases page; if disabled or blocked, create the pre-release manually with the generated assets and release/notes-v0.6.0.md. Do not label it stable or latest.
- Change the version and notes deliberately for a new release; review workflow permissions. Keep the five specialist contracts backward compatible within their version policy.
