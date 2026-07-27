# Coding policy

Apply this policy whenever project execution writes, reviews, or refactors code.

## Think before coding

- State assumptions that affect the implementation.
- Surface multiple interpretations when ambiguity is material.
- Prefer a simpler approach when it satisfies the request.
- Stop and clarify when uncertainty would produce divergent work.

## Simplicity first

- Write the minimum code that meets the acceptance criteria.
- Do not add speculative features, configurability, abstractions, or defensive cases.
- Prefer a direct local solution over a reusable framework for a single use.
- Reduce an implementation that is materially larger than the problem requires.

## Surgical changes

- Make every changed line trace to the requested outcome.
- Do not reformat, refactor, delete, or “improve” unrelated code.
- Match the existing style and architecture.
- Remove only the imports, variables, functions, or files made obsolete by the current change.
- Mention unrelated defects rather than changing them without authorization.

## Goal-driven execution

- Turn imperative tasks into observable success criteria.
- Reproduce a bug before fixing it when practical.
- Establish the relevant baseline before a refactor.
- Attach a verification check to every implementation step.
- Continue until the agreed checks pass; do not substitute “looks right.”

This policy is adapted from `multica-ai/andrej-karpathy-skills` under the MIT License. See the repository-level `UPSTREAMS.md` for source and attribution.
