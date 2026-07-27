# Optional code-intelligence backends

Read this reference only when a repository index or code-intelligence tool is available or the user is deciding whether to create one.

## Understand Anything

Look for `.ua/knowledge-graph.json`; use `.understand-anything/knowledge-graph.json` only when that legacy directory already exists.

Before relying on the graph:

1. Inspect `.ua/meta.json` or the legacy equivalent when present.
2. Compare its recorded commit with the current `git rev-parse HEAD` when Git metadata is available.
3. Check `git status --short` for working-tree changes that postdate the graph.
4. Warn when the graph is stale. Use unaffected portions cautiously and verify relevant files directly.
5. Search the JSON for target nodes before reading large sections. Follow relevant `contains`, `imports`, `calls`, `depends_on`, `configures`, `documents`, `deploys`, and `triggers` edges.
6. Read the actual target source, configuration, or tests before explaining precise behavior.

If the graph is absent, do not tell the user it is required. Continue with direct inspection. Offer indexing only when repeated exploration or repository size justifies its setup and token cost.

## Other backends

- **GitNexus** — prefer process traces, functional areas, entry points, blast radius, and generated architecture maps.
- **Graphify** — prefer scoped graph queries and confidence/evidence annotations; use its broad report only for an initial map.
- **Gortex** — prefer symbol, call-chain, data-flow, and multi-repository queries when already configured.
- **Language servers/static analyzers** — use definition/reference/call hierarchy results for targeted code questions.

Do not claim that a tool covers languages or relationships it did not successfully index. When tools disagree, inspect source and report the disagreement.

## Initialization boundary

Installing a plugin, running a whole-repository LLM analysis, starting a daemon, writing hooks, or creating persistent index state is a separate action. Explain the expected state directory, dependencies, privacy implications, and likely cost; obtain the user's authorization before doing it.
