# Upstream compatibility and attribution

Audit date: 2026-07-27.

These projects are optional integrations or sources of adapted policy. They are not vendored runtime dependencies. A commit pin records what was reviewed; users may install a newer upstream independently.

| Upstream | Reviewed commit | License/use here | Local integration |
|---|---|---|---|
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | `2cda14e89535049e49120198886bc0b82e9e630f` | MIT; optional tool, no copied implementation | `project-understanding` can query an existing fresh `.ua` graph |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | `2c606141936f1eeef17fa3043a72095b4765b9c2` | MIT; four principles adapted with attribution | `project-execution/references/coding-policy.md` |
| [Agents365-ai/mermaid-skill](https://github.com/Agents365-ai/mermaid-skill) | `150d8d00e7b0b5457a26277d146d5ab5f6fa2e1f` | MIT; optional maintained renderer workflow | `diagramming` delegates validation/rendering when installed |
| [open-gsd/gsd-pi](https://github.com/open-gsd/gsd-pi) | `58106036fe0c5a412e82a29036185b6ba2be1aef` | Optional external software controller | `project-execution` may route long software projects to an existing installation |
| [obra/superpowers](https://github.com/obra/superpowers) | `3dcbd5c4b48e02263fbf4a3c01e3fe4f81d584d9` | MIT; optional external workflow | `project-execution` may route bounded software implementation |
| [anthropics/skills](https://github.com/anthropics/skills) | `b29e7cf65e5cb78a5ac33d582270551bc74a14eb` | Optional external PPTX backend; observe the upstream skill's own license | `project-one-slider` delegates generic PPTX creation and QA when available |

## Update policy

1. Query the upstream default branch and compare it with the reviewed commit.
2. Review changes affecting referenced behavior, state layout, invocation, safety, or licensing.
3. Update the compatibility instructions and eval cases before changing the pin.
4. Do not automatically execute an upstream installer, initialize persistent state, or transmit project content to a hosted service.
5. Preserve copyright and license notices if upstream text or code is later vendored.
