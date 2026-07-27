# Mermaid validation

## Local renderer

If `mmdc` is already available:

```bash
mmdc -i diagram.mmd -o diagram.svg
```

A zero exit plus an inspected SVG supports “rendered and visually checked.” A zero exit without inspection supports “rendered successfully,” not visual quality.

## Manual syntax review

When no parser is available:

- Start with exactly one valid declaration.
- Keep one diagram per file or fenced block.
- Quote labels containing parentheses, brackets, braces, colons, semicolons, or hashes.
- Do not use lowercase `end` as an unquoted flowchart node.
- Ensure brackets and quotes balance.
- Ensure node IDs contain no spaces and remain unique.
- Use `stateDiagram-v2`, not the older state declaration.
- Keep one root and consistent indentation in a mindmap.
- Use diagram-specific arrows in class and ER diagrams.
- Confirm every referenced node appears in a definition or edge.

Call this “syntax reviewed.” It is not parser validation.

## Remote renderers

Kroki and similar services receive the diagram content. Use them only when the user authorizes remote rendering or the content is clearly non-sensitive and the environment's policy permits it. Report which service was used.

## Visual review

After rendering, inspect:

- Clipped or overlapping labels.
- Edge crossings that obscure direction.
- Tiny type caused by excessive content.
- Branch labels detached from decisions.
- Color contrast and color-only semantics.
- Layout that visually implies a false order or boundary.

Revise and rerender after any defect.
