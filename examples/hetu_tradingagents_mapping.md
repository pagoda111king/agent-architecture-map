# Hetu / TradingAgents-CN Case Study

This is a real adoption example of Agent Architecture Map.

It is not the identity of the template. The template should stay useful for LangGraph, Dify, DeerFlow, coding-agent, and custom workflow projects.

## Project

```text
TradingAgents-CN / Hetu fact-card edition
```

## Adopted Files

```text
PROJECT.md
workflow/agent_readable_project_map.json
workflow/tradingagents_cn_node_board.json
workflow/generated_graph_snapshot.json
workflow/runtime_trace_schema.json
node-board/
docs/节点看板/TradingAgents-CN_持久节点看板.md
runs/
```

## Topology Finding

```text
The system is not purely linear.
It is not only a parallel DAG.
It is dynamic serial execution with conditional tool loops,
research debate loops, risk discussion loops, and optional node insertion.
```

## Runtime Trace Sample

```text
TradingAgents-CN/data/runtime_traces/20260610-044945_600186_direct-trace-20260610-fundamentals.json
```

Observed path:

```text
fundamentals_analyst
-> tools_fundamentals
-> fundamentals_analyst
-> msg_clear_fundamentals
-> premium_fundamentals
-> bull_researcher
-> bear_researcher
-> research_manager
-> trader
-> risky_analyst
-> safe_analyst
-> neutral_analyst
-> risk_judge
```

## Key Lessons

```text
1. API preflight is not a LangGraph node, but it affects task pending state and data sync.
2. ToolNode must be expanded into Toolkit / DataSourceManager / Provider / Formatter.
3. Premium Fundamentals was safest as a display-first node before entering final decisions.
4. Runtime trace is essential for preventing false structure assumptions.
```
