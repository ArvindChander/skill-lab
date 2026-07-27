# Verification and honesty

## Evidence hierarchy

Prefer, in order:

1. Executable acceptance test or deterministic recomputation.
2. Independent implementation, checker, or authoritative comparison.
3. Domain invariant, boundary case, schema, or reference value.
4. Direct inspection of the produced artifact.
5. Self-review alone, clearly labeled as such.

## Rules

- Claim only checks run in the current execution context.
- Never tune outputs, omit inconvenient results, or invent evidence to match expectations.
- Show a load-bearing derivation or label it unverified.
- Verify citations individually rather than trusting a generated bibliography.
- After a fix, rerun the full relevant suite, not only the check that failed.
- Stop after a complete independent pass finds no new issue; for high-risk work, repeat once.

## Verification report

```markdown
Checks run:
- <check> → PASS/FAIL — <actual evidence>

Mismatches:
- ...

Still unverified:
- ...

Verdict: <verified|partially verified|not verified>
```
