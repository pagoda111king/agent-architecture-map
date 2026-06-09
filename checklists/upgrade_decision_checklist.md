# Upgrade Decision Checklist

Use this before implementing any new feature, tool, node, data source, or report section.

## 1. Search Before Building

```text
[ ] Similar formal node already exists.
[ ] Similar runtime boundary already exists.
[ ] Similar inner workflow step already exists.
[ ] Similar tool / skill already exists.
[ ] Similar provider / adapter already exists.
[ ] Similar state field already exists.
[ ] Similar report or UI section already exists.
```

## 2. Classify The Change

```text
[ ] reuse_existing_node
[ ] extend_existing_node
[ ] add_formal_node
[ ] add_runtime_boundary
[ ] add_inner_workflow_step
[ ] add_tool_data_skill_subgraph
[ ] change_state_contract
[ ] change_provider_or_adapter
[ ] change_report_or_display
[ ] change_decision_critical_path
```

## 3. Map The Impact

```text
[ ] Affected nodes listed.
[ ] Affected edges listed.
[ ] Affected state fields listed.
[ ] Affected files listed.
[ ] Affected tool / data / skill subgraphs listed.
[ ] Decision path impact listed.
[ ] Display path impact listed.
[ ] Trace requirement listed.
[ ] Rollback path listed.
```

## 4. Risk Check

```text
[ ] Does this affect final user decisions?
[ ] Does this alter existing reports?
[ ] Does this alter state schema?
[ ] Does this alter tool budget or provider cost?
[ ] Does this alter cache or data fallback behavior?
[ ] Does this introduce untraceable scoring or judgement?
[ ] Does this create duplicate concepts under a new name?
```

## 5. Smallest Safe Implementation

```text
[ ] Reuse existing node if possible.
[ ] Extend existing node only when ownership is clear.
[ ] Add independent node first when risk is unclear.
[ ] Save new data beside existing state before feeding it into decisions.
[ ] Display new evidence before using it in final judgement.
[ ] Validate with trace before promoting to core path.
```

## 6. Finish The Upgrade

```text
[ ] Update node board JSON.
[ ] Update agent-readable map.
[ ] Update markdown docs or visual board data.
[ ] Write runs checkpoint.
[ ] Run schema validation.
[ ] Run project tests or static checks.
[ ] Run real trace, or explain why it is unavailable.
```
