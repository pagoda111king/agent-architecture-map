# Concepts

Agent Architecture Map exists because Agent systems rarely fit into one diagram type.

The same project may contain a formal graph, API preflight logic, hidden runtime setup, tool loops, provider fallbacks, report exporters, and trace files. The board makes those layers explicit.

## Formal Node

A Formal Node is a unit registered by the framework or workflow engine.

Examples:

```text
LangGraph add_node("planner", planner_node)
Dify LLM block
DeerFlow researcher node
CrewAI task
Semantic Kernel planner step
```

Formal nodes are usually the first layer to map, but they are not the full system.

## Runtime Boundary

A Runtime Boundary is an important behavior boundary that may not appear in the framework graph.

Examples:

```text
auth
input validation
API preflight
task queue creation
cache hit or miss
data sync
tool registry construction
sandbox setup
workspace checkout
artifact export
trace persistence
```

Runtime boundaries often explain bugs that a graph-only map misses.

## Inner Workflow Step

An Inner Workflow Step is a meaningful sub-step inside a node.

Examples:

```text
load memory
assemble prompt
bind tools
select model
call LLM
parse tool call
call provider fallback
validate structured output
format report section
```

These steps help coding agents modify the right part of an existing node instead of creating a duplicate node.

## Tool / Data / Skill Subgraph

Tool names are not enough. A useful board expands the full path:

```text
node
-> tool registry
-> adapter
-> provider or skill
-> cache
-> standardizer
-> formatter
-> ToolMessage or state artifact
```

This prevents duplicate provider code and makes data provenance visible.

## State Contract

The State Contract records how nodes interact through shared state.

```text
reads
writes
mutates
messages
memory
artifacts
```

Good state contracts reduce ambiguous fields like `result`, `data`, or `context` and make upgrades safer.

## Conditional Edge

A Conditional Edge is any branch, loop, retry, optional insertion, or tool return path.

Each conditional edge should record:

```text
condition source
named exits
thresholds
counters
failure path
exit condition
risk note
```

## Runtime Trace

A Runtime Trace is evidence from a real or simulated run.

Trace quality must be explicit:

```text
node_events
tool_events
timings_only
simulated_path
none
```

A simulated path is useful, but it is not proof that the system executed that way.

## Upgrade Impact Map

An Upgrade Impact Map is the bridge between architecture understanding and implementation.

Before coding, list:

```text
requested change
change type
affected nodes
affected edges
affected state fields
affected files
affected tool / data / skill subgraphs
decision path impact
display path impact
trace requirement
validation plan
rollback path
board updates required
```

The map should answer: "Where does this change belong, what could it break, and how do we prove it worked?"
