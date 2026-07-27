# Repository guidance

This repository publishes portable Agent Skills. Apply these instructions to every file in the repository.

## Canonical content

- First-level directories containing `SKILL.md` are the canonical skill sources.
- Keep `SKILL.md` frontmatter limited to `name` and `description` for broad compatibility.
- Keep the instructions agent-neutral. A skill may name optional integrations, but its core workflow must remain useful without them.
- Treat `agents/openai.yaml` as optional interface metadata, not as a dependency of the skill.
- Put detailed, conditional guidance in `references/` and link to it directly from `SKILL.md`.
- Never edit `dist/*.skill` by hand. Regenerate archives after source changes.

## Change requirements

- Make trigger descriptions state both positive use cases and important exclusions.
- Do not add silent package installation, persistent initialization, destructive actions, or remote transmission.
- When adding or changing an upstream integration, review its current behavior and license, then update `UPSTREAMS.md`.
- Update `evals/cases.json` when routing behavior changes and add a dated forward-test result for material workflow changes.
- Update `README.md` and `MIGRATION.md` when a public name or replacement path changes.

## Required checks

Run these from the repository root:

```bash
python3 scripts/validate_skills.py
python3 scripts/package_skills.py
python3 scripts/validate_packages.py
git diff --exit-code -- dist
```

Report the checks actually run and any unverified behavior.
