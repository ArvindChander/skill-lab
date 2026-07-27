# Optional software execution backends

Use an external controller only when it is already installed and its state model fits the request.

## GSD

Prefer GSD for a long software project that needs milestones, slices, tasks, worktrees, resumability, and automated phase transitions.

- Inspect existing `.gsd/` or `.planning/` state before initializing anything.
- Do not create a second competing project plan.
- Map the user's acceptance criteria into GSD's requirements and verification artifacts.
- Preserve the coding policy and report actual verification evidence.
- Let GSD own software phase state; do not duplicate every task in `.project/`.

## Superpowers

Prefer Superpowers for a bounded implementation that benefits from design approval, a written implementation plan, task execution, worktree isolation, and branch-completion checks.

- Follow its workflow order rather than invoking isolated steps out of sequence.
- Use its plan as the execution source of truth.
- Do not require subagents when the harness does not support them; choose the compatible execution route.

## Fallback

If neither backend exists, use the native workflow in `project-execution`. Never block ordinary execution on an optional dependency.

## Installation boundary

Installing plugins, package managers, global CLIs, hooks, daemons, or model-provider credentials is separate from running this skill. Explain the impact and obtain authorization before installation.
