# Decision outputs and ledgers

## Full output

```markdown
**Decision:** <fork> · **Goal:** <optimization target> · **Horizon:** <timescale>

## Constraint discovery

### Execution-day walkthrough
<concrete episode and friction>

### Expert lenses
- <specialist>: <constraint>

### Reference-class bite-list
- <class>: <recurring trap>

### Design for surprise
- Assumed fixed: <assumption> → Variation: <how> → Robustness move: <response>

### Synthesis
- Act now:
- Robustify:
- Monitor:
- Cheapest probes:

## Options and rollouts

**Option A: <action>**
└─ immediate: <effect>
   └─ then: <second-order effect>
      ├─ if <uncertainty resolves one way> (<band>): <branch>
      └─ if <other way> (<band>): <branch>

Forecloses: <cost of commitment>

## Pre-mortem
- A: <failure> → warning: <early signal> → response: <action>

## Recommendation
<committed choice and tradeoff>

- Confidence: <level and basis>
- Would change my mind: <pivotal unknown>
- Cheapest next test: <probe>
```

Omit the discovery sections in Choose mode when the supplied constraint set is demonstrably sufficient. In Discover mode without a live choice, end after synthesis and explicitly identify decisions that remain.

## Constraint registry

For a decision that spans turns, maintain a compact registry:

```text
constraint | source/lens | status: act/robustify/monitor | owner or next probe
```

Move monitored constraints to `act` when evidence materializes. Do not re-derive settled entries every turn.

## Decision ledger

Record resolved forks in one line:

```text
YYYY-MM-DD: chose <X> over <Y> because <Z>; revisit if <W>.
```

Reason forward from this ledger. Reopen a choice only when new evidence touches its revisit condition.
