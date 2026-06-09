# Agent Architecture Map Standard v1

This document defines the minimum architecture contract for an Agent Architecture Map.

The standard is designed for two readers:

```text
humans
  Need a fast, trustworthy way to understand and upgrade an Agent system.

coding agents
  Need a machine-readable map before editing code.
```

## 1. Node Model

Do not treat "node" as only a framework term. Agent Architecture Map uses three node layers.

### Formal Node

A node explicitly registered by the framework.

Examples:

```text
LangGraph StateGraph.add_node
Dify workflow block
DeerFlow planner / researcher / writer node
CrewAI task or agent step
```

### Runtime Boundary

Runtime behavior that changes the system path or state, even when it is not a formal node.

Examples:

```text
auth and permission checks
API preflight
task creation
queue dispatch
cache hit or cache miss
data sync
tool registry setup
sandbox creation
workspace checkout
artifact export
trace persistence
```

### Inner Workflow Step

A meaningful step inside a node or boundary.

Examples:

```text
prompt assembly
memory retrieval
tool binding
model selection
provider fallback
tool-call parsing
structured output validation
formatter
LLM second pass
report section merge
```

## 2. Edge Model

Every edge must have a type.

```text
main
  Primary sequence.

conditional
  Branch selected by a condition function, expression, score, or user choice.

loop
  Retry, debate, reflection, tool loop, or task continuation.

tool
  Node-to-tool call.

tool-return
  Tool result returning to node, state, message list, or artifact.

optional
  Optional insertion that can be enabled by config, user selection, or feature flag.

runtime
  Edge observed only in a real or simulated run.

data
  Data dependency that affects node behavior but is not control flow.

display
  Report, UI, export, or visualization path.
```

Conditional and loop edges must include:

```text
condition source
true / false or named exits
thresholds
counters
exit condition
failure path
risk note
```

## 3. State Contract

State is not generic context. It is the contract between nodes.

Each node must record:

```text
reads
  Fields the node depends on.

writes
  Fields the node creates or replaces.

mutates
  Fields the node changes in place.

messages
  Whether it reads, appends, clears, or summarizes messages.

memory
  Whether it reads or writes long-term memory.

artifacts
  Reports, tables, charts, files, traces, logs, or exported objects.
```

State fields should be named precisely enough that a coding agent can avoid inventing near-duplicates.

## 4. Tool / Data / Skill Subgraph

Do not stop at a tool name. Expand the path.

Minimum shape:

```text
node or ToolNode
-> tool registry or skill resolver
-> interface / adapter
-> cache or database
-> provider / API / browser / MCP / local skill
-> standardizer
-> formatter or template
-> ToolMessage / state artifact / report artifact
```

For each subgraph, record:

```text
owner files
input state fields
output state fields
cache behavior
provider fallback
error behavior
decision-critical or display-only status
```

## 5. Runtime Trace

Static maps describe possible paths. Runtime traces describe what actually happened.

Trace records should capture:

```text
task_id
run_id
started_at
ended_at
selected inputs
node sequence
edge sequence
event count
node timings
state update keys
tool calls
artifact paths
errors
trace quality
```

Trace quality values:

```text
node_events
  Real node-level event path. Can be used to highlight actual execution.

tool_events
  Real tool-level evidence, but node path may need reconstruction.

timings_only
  Timings exist, but path should not be treated as a verified graph trace.

simulated_path
  A selected-path simulation. Useful for UX, not evidence of a real run.

none
  No trace evidence yet.
```

Never present a simulated path as a real runtime trace.

## 6. Upgrade Impact Map

Before changing code, create or update an impact map.

Minimum fields:

```text
requested_change
change_type
affected_nodes
affected_edges
affected_state_fields
affected_files
affected_tool_data_skill_subgraphs
decision_path_impact
display_path_impact
trace_required
validation_plan
rollback_plan
board_updates_required
```

Change types:

```text
reuse_existing_node
extend_existing_node
add_formal_node
add_runtime_boundary
add_inner_workflow_step
add_tool_data_skill_subgraph
change_state_contract
change_provider_or_adapter
change_report_or_display
change_decision_critical_path
```

Risk priorities:

```text
P0: Do not break the existing main path.
P1: Do not duplicate an existing node, tool, data source, or state field.
P2: Do not push unverified data into a decision-critical path.
P3: Add new capability as an independent node first when risk is unclear.
P4: Keep scoring, evidence, and judgement traceable.
```

## 7. Required Board Views

A complete board should support these views, even if some are markdown-only:

```text
Timeline
  Startup to final output.

Graph Map
  Topology, branches, loops, optional insertions.

Node Drawer
  Files, source locations, state contract, inner workflow.

Tool / Data / Skill Subgraph
  Tools, adapters, providers, caches, formatters, artifacts.

Runtime Path Simulator
  Possible path based on selected nodes or options.

Runtime Trace
  Actual observed path, with trace quality.

Agent Map
  Machine-readable JSON that coding agents read first.

Upgrade Impact Map
  What a change touches and how to validate it.
```

## 8. Required Files

Recommended project files:

```text
PROJECT.md
workflow/agent_architecture_map.json
workflow/<project>_node_board.json
workflow/runtime_trace_schema.json
docs/<project>_persistent_node_board.md
runs/YYYY-MM-DD_<checkpoint>.md
```

Optional files:

```text
node-board/board-data.js
node-board/index.html
workflow/upgrade_impact_map.json
workflow/generated_graph_snapshot.json
```

If your project uses different paths, record them in `agent_architecture_map.json`.

## 9. Completion Criteria

A project has successfully adopted Agent Architecture Map when:

```text
humans can understand the main system path from the board
coding agents can recover the structure from the architecture map
new features are checked against existing nodes before implementation
state reads and writes are explicit
tools and data providers are mapped beyond their surface names
runtime trace quality is declared honestly
upgrade impact can be scoped before code changes
board files and checkpoints are updated after upgrades
```
