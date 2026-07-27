# Minimal persistent workspace

Use an existing project-management convention first. Otherwise create:

```text
.project/
├── PLAN.md
├── DECISIONS.md
├── CONVENTIONS.md
├── stages/
│   └── <stage>.md
└── tasks/
    └── <stage>-<task>.md
```

## PLAN.md

```markdown
# Goal
<deliverable and definition of done>

## Constraints and exclusions
- ...

## Acceptance checks
- [ ] <check>

## Stages and tasks
- [ ] 1.1 <task> — output: <path> — verify: <check>

## Risks and blockers
- ...

## Change log
- <date>: <plan change and reason>
```

## Stage summary

Keep one rolling page per stage:

```markdown
# <Stage>
Status: <pending|active|blocked|verified>

## Verified results
- <task> → <result and evidence path>

## Open work
- ...

## Handoff
<what the next stage must know>
```

## Task record

```markdown
# <Task>

## Outcome and dependencies
## Work and decisions
## Output
## Verification evidence
## Unchecked assumptions
## Handoff
```

Keep summaries short. Task files hold detail; the plan and stage page are the resumption context.
