# Contributing

Contributions should make a skill more portable, more accurate, or easier to invoke without turning it into a vendor-specific bundle.

## Propose a change

Open an issue or pull request that explains:

1. The real user request or failure mode.
2. Why the current instructions do not handle it.
3. The behavior you expect after the change.
4. Any new tool, service, privacy, installation, or licensing implications.

For a new skill, first show that the outcome is distinct from the five existing skills. Prefer a new mode or focused reference over another overlapping top-level skill.

## Edit a skill

- Keep `SKILL.md` concise and imperative.
- Put activation criteria in the frontmatter `description`.
- Use only `name` and `description` in frontmatter.
- Use lowercase kebab-case for the folder and skill name.
- Keep optional integrations optional and preserve a useful no-dependency path.
- Link detailed instructions from `references/`; do not duplicate them across skills.
- Preserve evidence and safety boundaries. Never imply that a check ran when it did not.
- Update `agents/openai.yaml` so its default prompt names the skill.

The public format is defined by the [Agent Skills specification](https://github.com/agentskills/agentskills). Tool-specific metadata may improve one client, but must not be required by the core instructions.

## Test the change

Add or update a case in `evals/cases.json` when the trigger, exclusion, or mode selection changes. Material workflow changes should be exercised by a fresh agent against a realistic task, with the result recorded under `evals/results/`.

Then run:

```bash
python3 scripts/validate_skills.py
python3 scripts/package_skills.py
python3 scripts/validate_packages.py
git diff --exit-code -- dist
```

Commit regenerated archives with their source changes. Do not edit archives directly.

## Pull request checklist

- The skill still works without optional third-party software.
- User-visible side effects and permission boundaries are explicit.
- New claims about an upstream project are current and recorded in `UPSTREAMS.md`.
- The README catalog still describes the actual behavior.
- Validation, packaging, and relevant behavior tests pass.

By contributing, you agree that your contribution is licensed under the repository's MIT License.
