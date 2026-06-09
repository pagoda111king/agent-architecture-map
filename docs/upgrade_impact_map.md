# Upgrade Impact Map

Use this format before implementing a meaningful change.

```json
{
  "requested_change": "",
  "change_type": "",
  "risk_level": "low",
  "affected_nodes": [],
  "affected_edges": [],
  "affected_state_fields": [],
  "affected_files": [],
  "affected_tool_data_skill_subgraphs": [],
  "decision_path_impact": "none",
  "display_path_impact": "none",
  "trace_required": false,
  "validation_plan": [],
  "rollback_plan": [],
  "board_updates_required": []
}
```

## Change Types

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

## Risk Levels

```text
low
  Display-only, docs-only, or isolated helper behavior.

medium
  Changes state, tool behavior, or user-visible reports.

high
  Changes decision-critical paths, scoring, final recommendations, or provider fallbacks.
```

## Review Questions

```text
Can this reuse an existing node?
Can this reuse an existing provider or state field?
Can new evidence stay display-only until validated?
Does this require a real runtime trace?
Which board files must be updated after implementation?
```
