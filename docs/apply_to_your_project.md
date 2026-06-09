# Apply Agent Architecture Map To Your Project

This guide keeps the first adoption small.

## 1. Define Scope

Create or update `PROJECT.md`:

```text
project purpose
main users
entrypoints
final outputs
non-goals
known risks
```

## 2. Find Entrypoints

Search for:

```text
API routes
CLI commands
frontend submit handlers
queue workers
graph builders
workflow definitions
config loaders
exporters
```

Recommended commands:

```bash
rg "add_node|add_edge|workflow|tool|registry|router|queue|trace|export"
rg --files
```

## 3. Create The Agent-Readable Map

Copy:

```text
templates/agent_architecture_map.template.json
```

to:

```text
workflow/agent_architecture_map.json
```

Fill only the fields you know. Mark gaps as `not_started` or `unknown`.

Compatibility note: if your project already uses `agent_readable_project_map.json`, you can keep that filename. Record the canonical path in the map and migrate later only if it helps.

## 4. Create The Node Board

Copy:

```text
templates/node_board.template.json
```

to:

```text
workflow/<project>_node_board.json
```

For each node, record:

```text
id
label
node_layer
runtime_role
owner_file
source_locations
state_contract
inner_workflow
files
```

## 5. Map One Tool Path

Pick the most important tool or data provider and expand it:

```text
node
-> tool registry
-> adapter
-> provider
-> cache
-> formatter
-> state artifact
```

This is often where duplicate implementation starts, so map it early.

## 6. Add Runtime Evidence

If real traces exist, link them.

If not, mark:

```text
"quality": "none"
```

or:

```text
"quality": "simulated_path"
```

Do not overstate trace quality.

## 7. Validate

Run:

```bash
python3 scripts/validate_board.py \
  --map workflow/agent_architecture_map.json \
  --board workflow/<project>_node_board.json
```

## 8. Upgrade Safely

Before any change:

```text
read map
search existing nodes
classify change
write impact map
implement smallest change
validate
update board and checkpoint
```
