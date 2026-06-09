# Project Intake Checklist

Use this checklist when mapping an Agent / LLM / workflow project for the first time.

## Scope

```text
[ ] Project purpose is clear.
[ ] Main user entrypoint is clear.
[ ] Final output or artifact is clear.
[ ] Non-goals are listed.
[ ] Original framework code and local additions are separated.
```

## Entrypoints

```text
[ ] Frontend entrypoint
[ ] API route
[ ] CLI command
[ ] Worker / queue entrypoint
[ ] Graph / workflow builder
[ ] Config loader
[ ] Export / report entrypoint
```

## Formal Nodes

```text
[ ] Formal node registration files found.
[ ] Node count recorded.
[ ] Mainline order recorded.
[ ] Parallel branches recorded.
[ ] Conditional edges recorded.
[ ] Tool-return loops recorded.
[ ] Debate / reflection / retry loops recorded.
[ ] Optional insertions recorded.
```

## Runtime Boundaries

```text
[ ] Auth / permission checks
[ ] API preflight
[ ] Task creation
[ ] Queue dispatch
[ ] Cache hit / miss
[ ] Data sync
[ ] Tool registry setup
[ ] Sandbox / workspace setup
[ ] Artifact export
[ ] Trace persistence
```

## State / Context

```text
[ ] State schema files found.
[ ] Each node reads fields.
[ ] Each node writes fields.
[ ] Mutated fields are distinct from written fields.
[ ] Message append / clear / summarize behavior is recorded.
[ ] Memory reads and writes are recorded.
[ ] Artifacts and report paths are recorded.
```

## Tools / Data / Skills

```text
[ ] Tool registry / toolkit found.
[ ] ToolNode or skill call path found.
[ ] Interface / adapter files found.
[ ] Provider / API / browser / MCP path found.
[ ] Cache / database behavior found.
[ ] Standardizer / formatter found.
[ ] ToolMessage or structured output path found.
[ ] Decision-critical tools are marked.
```

## Runtime Evidence

```text
[ ] Selected-path simulator exists, or is marked missing.
[ ] Runtime trace files exist, or are marked missing.
[ ] Error trace files exist, or are marked missing.
[ ] Node timings are available, or marked missing.
[ ] Tool call counts are available, or marked missing.
[ ] Trace quality is declared.
```

## Minimum First Board

```text
[ ] agent_readable_project_map.json created.
[ ] <project>_node_board.json created.
[ ] One markdown board or visual board exists.
[ ] One checkpoint exists in runs/.
[ ] Known gaps are listed.
```
