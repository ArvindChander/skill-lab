# Diagram type selection

| Relationship to show | Mermaid type | Key rule |
|---|---|---|
| Branching process, algorithm, pipeline | `flowchart TD` or `flowchart LR` | Label decisions and loop-backs |
| Actors exchanging messages over time | `sequenceDiagram` | Show calls, returns, and alternatives |
| Named lifecycle states | `stateDiagram-v2` | Label every transition trigger |
| Classes and type relationships | `classDiagram` | Use UML-specific relationship arrows |
| Database entities and cardinality | `erDiagram` | Verify both ends of every cardinality |
| Topic hierarchy | `mindmap` | One root; indentation defines structure |
| Chronological events | `timeline` | Use actual time/order evidence |
| Scheduled work and dependencies | `gantt` | Use real dates or label estimates |
| Git branching strategy | `gitGraph` | Keep to the branch behavior being explained |
| System context | `C4Context` when supported; otherwise flowchart | Show people/systems and trust boundary, not internal detail |

## Flowchart shapes

- `A([Start])` — terminal.
- `B[Process]` — action.
- `C{Decision?}` — decision with at least two labeled exits.
- `D[/Input or output/]` — input/output.
- `E[(Datastore)]` — persistent store.

## Split rule

Split a diagram when it exceeds roughly:

- 12–15 nodes in an overview.
- Three nested subgraphs.
- Two different relationship types that require different reading directions.
- A caption longer than the diagram source is able to clarify.

Prefer overview plus focused detail over shrinking text.
