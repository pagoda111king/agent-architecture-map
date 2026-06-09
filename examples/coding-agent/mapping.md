# Coding-Agent Mapping Example

Coding agents often do not expose a framework graph, but they still have a graph-shaped runtime.

## Typical Topology

```text
thread_intake
-> project_map_read
-> planner
-> file_search
-> patch_editor
-> test_runner
-> verifier
-> final_response
```

Loops:

```text
planner -> file_search -> planner
patch_editor -> test_runner -> patch_editor
verifier -> planner
```

## Runtime Boundaries

```text
workspace permission check
AGENTS.md instruction loading
dependency discovery
tool permission boundary
test process boundary
git dirty-state check
final response handoff
```

## State Contract

```text
user_request
project_instructions
file_index
affected_files
patches_applied
commands_run
test_results
open_questions
final_summary
```

## Tool / Data / Skill Subgraph

```text
planner
-> tool selection
-> shell / search / apply_patch / browser / app connector
-> command output
-> evidence summary
-> working state
```

## Upgrade Impact Questions

```text
Does this change how files are discovered?
Does this change how patches are applied?
Does this change test selection?
Does this need a new skill or connector?
Does this affect final user reporting?
```
