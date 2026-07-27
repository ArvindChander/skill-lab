# Skill Lab

Skill Lab is a small, tested collection of reusable instructions for AI agents. The skills help an agent understand a project, make a consequential decision, execute a long project, create a diagram, or summarize a project in one PowerPoint slide.

The repository uses the open [Agent Skills specification](https://github.com/agentskills/agentskills): each skill is a directory whose entry point is `SKILL.md`, with optional references and tool-specific metadata. The core instructions are plain Markdown, so they remain useful even when an agent does not implement native skill discovery.

## Skill catalog

| Skill | What it does | Use it when |
|---|---|---|
| [`project-understanding`](project-understanding/SKILL.md) | Builds a source-grounded mental model of a snippet, component, codebase, or whole project | “Explain this repository to a new contributor” or “Walk me through this function” |
| [`decision-planner`](decision-planner/SKILL.md) | Surfaces missing constraints, expands the options, simulates downstream consequences, and recommends a testable next action | “What are we missing?” or “Which architecture should we choose?” |
| [`project-execution`](project-execution/SKILL.md) | Drives multi-stage work from a definition of done through persistent state, integration, and evidence-backed verification | “Build this project end to end and keep the work organized across sessions” |
| [`diagramming`](diagramming/SKILL.md) | Selects and creates a clear editable diagram, using Mermaid by default and distinguishing rendered validation from syntax review | “Map this workflow” or “Show the system architecture” |
| [`project-one-slider`](project-one-slider/SKILL.md) | Turns local project evidence into exactly one editable executive-summary PPTX slide | “Create a one-slide project summary for leadership” |

These are outcome-oriented skills, not language- or framework-specific recipes. A Python service, hardware prototype, research report, policy project, or data analysis can use the same planning and execution skills.

## How to use a skill

### With a native Agent Skills client

Install or copy the complete skill directory into a location supported by your client, then ask for it by name or make a request matching its description. Keep the directory intact because `SKILL.md` links to files under `references/`.

Examples:

```text
Use project-understanding to explain this repository to a new team member.
Use decision-planner to compare these deployment options and recommend a reversible next step.
Use project-execution to define done, stage this research project, and carry it through verification.
```

Common client locations and workflows include:

- **GitHub Copilot:** project skills can live in `.github/skills`, `.claude/skills`, or `.agents/skills`; personal skills can live in `~/.copilot/skills` or `~/.agents/skills`. See [GitHub's Agent Skills documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills).
- **Claude Code:** use `.claude/skills/<skill-name>/` for a project skill or `~/.claude/skills/<skill-name>/` for a personal skill. See [Claude Code skills](https://code.claude.com/docs/en/slash-commands).
- **Codex and ChatGPT:** import a packaged skill through the available Skills interface or place the source folder in the skills location configured by your Codex environment. OpenAI follows the same open format; see [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt/) and [Codex skills](https://openai.com/index/introducing-the-codex-app/).
- **Other agents:** consult the client's Agent Skills support. If it has none, use the manual method below.

Client discovery paths and interfaces can change, so the linked vendor documentation is authoritative.

### With any Markdown-capable agent

Native installation is optional. Give the agent access to the repository and say:

```text
Read project-understanding/SKILL.md and its linked references completely.
Follow those instructions to explain the project in ./my-project.
Treat optional tools as optional and tell me which checks you actually ran.
```

For an agent without filesystem access, paste `SKILL.md` and only the linked reference files needed for the task. The optional `agents/openai.yaml` files provide interface metadata for compatible clients; they are not required to understand or follow a skill.

### From a packaged archive

Reproducible `.skill` ZIP archives are committed under [`dist/`](dist/). Download the required archive and import it into a client that accepts packaged skills. You can also unzip it and use the contained directory directly.

Before using third-party skills on sensitive work, inspect their instructions and references. Some skills can invoke tools, create files, or use optional external systems. This collection does not silently install dependencies, initialize external controllers, or send project content to remote renderers.

## What each skill produces

### Project Understanding

Chooses among component, codebase, project-briefing, indexed-exploration, and diagnostic modes. It separates observed facts from inference and unknowns, cites local evidence, and scales from a chat explanation to durable onboarding documentation. Existing code indexes such as Understand Anything can accelerate navigation, but direct source inspection remains the default and final authority.

### Decision Planner

Uses Discover mode when constraints and options are incomplete, Choose mode when alternatives are already known, and Full mode when both are needed. Its deliverable includes downstream effects, failure signals, a recommendation with calibrated confidence, and the cheapest useful next test—not merely a pros-and-cons list.

### Project Execution

Defines measurable completion, decomposes the work into verified stages, records durable state, integrates outputs, and closes only after a fresh check. It is cross-domain. Existing software workflows such as GSD or Superpowers can be used when already installed, but are not requirements.

### Diagramming

Selects the smallest diagram that explains the important relationship and produces editable Mermaid by default. It reports whether the result was actually rendered and inspected or only reviewed for syntax. Local or maintained rendering backends are optional.

### Project One-Slider

Creates an evidence brief, final slide copy, optional diagram source, and exactly one editable 16:9 PPTX slide. It never invents metrics or status and reports structural and visual quality assurance separately. A presentation backend may be used when available.

## Repository layout

```text
<skill-name>/
  SKILL.md                 # canonical instructions and trigger description
  references/              # detailed guidance loaded only when relevant
  agents/openai.yaml       # optional client-facing metadata
dist/                      # generated .skill archives
evals/                     # routing cases, fixture project, and forward-test results
scripts/                   # validation and deterministic packaging
```

The source directories are canonical; do not edit `dist/*.skill` directly.

## Validate and package

Only Python's standard library is required:

```bash
python3 scripts/validate_skills.py
python3 scripts/package_skills.py
python3 scripts/validate_packages.py
```

Packaging is deterministic. After changing a skill, regenerate `dist/` and commit the matching archive. The GitHub Actions workflow runs the same checks and fails if generated archives are stale.

## Design principles

- Describe when a skill should and should not activate.
- Keep the core workflow useful without a particular vendor, model, plugin, or hosted service.
- Treat optional integrations as accelerators rather than hidden dependencies.
- Prefer evidence, explicit uncertainty, and verified outputs over confident prose.
- Put detailed or conditional material in references so agents load only what they need.
- Test routing and behavior, not just file syntax.

See [`MIGRATION.md`](MIGRATION.md) for the consolidation from the earlier seven-skill catalog, [`UPSTREAMS.md`](UPSTREAMS.md) for reviewed integrations and attribution, and [`CONTRIBUTING.md`](CONTRIBUTING.md) before proposing changes.

## License

Skill Lab is available under the [MIT License](LICENSE). Adapted material and optional upstream integrations are identified in [`NOTICE`](NOTICE) and [`UPSTREAMS.md`](UPSTREAMS.md).
