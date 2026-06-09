# Agent Architecture Map

Map, trace, and safely upgrade Agent / LLM workflow architecture.

Agent Architecture Map is an open template for understanding, documenting, and evolving complex agent systems before humans or coding agents change the code.

It turns a complex codebase into a durable architecture map:

```text
source code
-> formal nodes
-> runtime boundaries
-> inner workflow steps
-> state contracts
-> tool / data / skill subgraphs
-> conditional edges
-> runtime traces
-> upgrade impact maps
```

The goal is simple: help humans and coding agents stop guessing the shape of an Agent system before changing it.

## Why This Exists

Modern LLM projects are easy to prototype and hard to maintain. After a few rounds of iteration, the real system structure is often scattered across graph builders, prompts, tool registries, providers, adapters, state schemas, caches, UI code, and trace files.

That creates predictable failures:

```text
LLMs add duplicate nodes because they do not see the existing graph.
Tools are rebuilt instead of reused.
State fields become vague and unsafe.
Runtime-only behavior is missed because it is not a formal graph node.
Upgrades touch decision-critical paths without a clear impact map.
```

Agent Architecture Map gives every project a shared architecture map that both people and coding agents can read before they modify the system.

## Who It Is For

Use this template if you work on:

```text
LangGraph / LangChain projects
Dify workflows
DeerFlow-style planner / executor systems
AutoGen, CrewAI, Semantic Kernel, OpenManus, or similar multi-agent systems
Claude Code / Codex-style coding agents
custom workflow engines with tools, memory, queues, sandboxes, or reports
```

It is usually overkill for:

```text
single-file scripts
static websites
plain CRUD apps without meaningful state flow
one-off experiments with no reuse value
```

## Core Concepts

```text
Formal Node
  A node registered in the framework, such as LangGraph add_node or a Dify workflow block.

Runtime Boundary
  Important runtime behavior that may not be a formal node: auth, preflight, cache hit,
  data sync, task queue, sandbox setup, export, or trace persistence.

Inner Workflow Step
  A meaningful step inside a node: prompt assembly, tool binding, provider fallback,
  formatter, second-pass LLM call, or structured output validation.

Tool / Data / Skill Subgraph
  The path from a node to a tool registry, adapter, provider, cache, formatter,
  ToolMessage, or state artifact.

State Contract
  The exact fields a node reads, writes, mutates, or appends to.

Conditional Edge
  A branch, loop, retry, tool-return path, threshold gate, or optional insertion.

Runtime Trace
  Evidence of what happened in a real or simulated run, with explicit quality labels.

Upgrade Impact Map
  A change plan that lists affected nodes, files, tools, state fields, traces, and docs.
```

See [docs/concepts.md](docs/concepts.md) for the full model.

## Quick Start

1. Copy this directory into your project, or use it as a GitHub template.
2. Read [STANDARD.md](STANDARD.md) to understand the mapping contract.
3. Start with [checklists/project_intake_checklist.md](checklists/project_intake_checklist.md).
4. Create your first map from:
   - [templates/agent_architecture_map.template.json](templates/agent_architecture_map.template.json)
   - [templates/node_board.template.json](templates/node_board.template.json)
5. Validate the JSON:

```bash
python3 scripts/validate_board.py \
  --map workflow/agent_architecture_map.json \
  --board workflow/<project>_node_board.json
```

6. Before every upgrade, use [checklists/upgrade_decision_checklist.md](checklists/upgrade_decision_checklist.md).
7. After every upgrade, write a checkpoint from [templates/checkpoint.template.md](templates/checkpoint.template.md).

## Recommended Project Layout

```text
your-project/
├── PROJECT.md
├── workflow/
│   ├── agent_architecture_map.json
│   ├── <project>_node_board.json
│   └── runtime_trace_schema.json
├── node-board/
│   └── board-data.js
├── docs/
│   └── <project>_persistent_node_board.md
└── runs/
    └── YYYY-MM-DD_<checkpoint>.md
```

If your project already has different names, keep them. The important part is that your coding agents know where the canonical map lives.

## What To Map First

For a first pass, map only the high-signal pieces:

```text
entrypoints
graph or workflow builders
formal nodes
runtime boundaries
state schema
tool registries and providers
conditional edges and loops
report or artifact exporters
one real runtime trace, if available
```

Do not try to document every helper file on day one. A useful board is better than a perfect board that never ships.

## Examples

```text
examples/langgraph/
  Minimal LangGraph-style planner / tool / reporter map.

examples/dify/
  Dify workflow mapping notes.

examples/deerflow/
  Planner / researcher / writer map for DeerFlow-style projects.

examples/coding-agent/
  Coding-agent loop map for planner, tool execution, patching, and verification.

examples/hetu_tradingagents_mapping.md
  Hetu / TradingAgents-CN case study. This is an example, not the template's identity.
```

## How Coding Agents Should Use This

Before editing code, an agent should read:

```text
1. PROJECT.md
2. workflow/agent_architecture_map.json
3. workflow/<project>_node_board.json
4. the latest runs/ checkpoint
5. the files listed by affected nodes
```

Then it should classify the requested change:

```text
reuse existing node
extend existing node
add independent node
add tool / data / skill subgraph
change state contract
change report / display only
change decision-critical path
```

This prevents hallucinated architecture work and duplicate implementation.

## FAQ

### Is this only for LangGraph?

No. LangGraph makes formal nodes obvious, but the standard works for any Agent or workflow system with meaningful runtime behavior.

### Do I need a visual board?

No. The machine-readable JSON is the canonical contract. A visual board is useful, but optional.

### What if my framework has no explicit graph?

Map runtime boundaries and inner workflow steps. Many coding agents, API workers, and queue systems behave like graphs even when they are not implemented with a graph framework.

### How detailed should each node be?

Detailed enough for another person or coding agent to answer: "Where should this change go, what state does it touch, and what could it break?"

### Why this name?

The name is intentionally literal:

```text
Agent
  The target system type.

Architecture
  Broader than graph or node. It includes tools, state, runtime boundaries, providers, traces, and reports.

Map
  The thing this template creates: a shared structure map for humans and coding agents.
```
Recommended GitHub description:

```text
A template for mapping, tracing, and safely upgrading Agent / LLM workflow architecture.
```

Recommended topics:

```text
agent llm langgraph dify workflow agents architecture ai-agents developer-tools codex claude-code
```

## License

MIT. See [LICENSE](LICENSE).
