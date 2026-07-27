# Skill migration

The catalog was consolidated on 2026-07-27.

| Previous skill | Replacement | Notes |
|---|---|---|
| `code-explainer` | `project-understanding` | Component mode preserves direct code teaching; codebase mode adds optional index routing |
| `general-explainer` | `project-understanding` | Project-briefing mode preserves status, artifacts, risks, and next-step synthesis |
| `hidden-constraint-surfacer` | `decision-planner` | Use Discover mode |
| `forward-simulation-planner` | `decision-planner` | Use Choose mode; Full mode runs both stages |
| `structured-project-execution` | `project-execution` | Persistent cross-domain workflow retained; Karpathy policy applies to code; GSD/Superpowers are optional |
| `mermaid-explainer` | `diagramming` | Maintains a no-dependency Mermaid fallback and can delegate rendering/validation |
| `project-one-slider` | `project-one-slider` | Name retained; editorial workflow separated from generic PPTX mechanics |

## Behavioral changes

- Repository explanations no longer create Markdown, HTML, or slides by default; durable artifacts are created when requested or clearly required for onboarding.
- External indexing, plugin installation, package installation, remote rendering, and persistent state initialization require an explicit scope decision.
- Diagram validation distinguishes actual rendering from manual syntax review.
- One-slider requests still require a PPTX, but generic deck creation is delegated to an available maintained presentation backend.
- Canonical `.skill` archives are generated into `dist/`; archives inside source folders are no longer used.
