# DeerFlow-Style Mapping Example

For DeerFlow-style systems, map planner, researcher, browser/tool use, writer, and human feedback as separate nodes or boundaries.

## Typical Topology

```text
api_preflight
-> planner
-> researcher
-> tool_data_skill_subgraph
-> researcher
-> writer
-> human_feedback_boundary
-> exporter
```

## Formal Nodes

```text
planner
researcher
coder_or_executor
writer
reviewer
```

## Runtime Boundaries

```text
thread creation
workspace setup
browser session setup
MCP/tool registry setup
human feedback wait state
artifact export
trace persistence
```

## Tool / Data / Skill Subgraph

```text
researcher
-> tool router
-> browser / search / MCP adapter
-> provider
-> evidence normalizer
-> citation formatter
-> research state
```

## Upgrade Pattern

When adding a new research provider, prefer:

```text
add provider adapter
record provider in tool subgraph
keep state output shape unchanged
validate with trace
only then adjust writer prompt if needed
```
