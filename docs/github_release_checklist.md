# GitHub Release Checklist

Use this when publishing Agent Node Board as an open template project.

## Repository

```text
Recommended repo name:
agent-node-board

Recommended description:
A template for mapping, tracing, and safely upgrading Agent / LLM / workflow systems.

Recommended visibility:
public

Recommended topics:
agent
llm
langgraph
dify
workflow
agents
architecture
ai-agents
developer-tools
codex
claude-code
```

## Before First Commit

```text
[ ] README is clear for new users.
[ ] STANDARD defines the contract.
[ ] Templates are valid JSON.
[ ] Schemas exist.
[ ] Examples cover at least LangGraph, Dify, DeerFlow, and coding-agent projects.
[ ] LICENSE exists.
[ ] CONTRIBUTING exists.
[ ] CHANGELOG exists.
[ ] Validation script passes.
[ ] Hetu is framed as a case study, not the template identity.
```

## Local Commands

```bash
cd agent-node-board-standard
python3 scripts/validate_board.py \
  --map examples/langgraph/agent_readable_project_map.example.json \
  --board examples/langgraph/node_board.example.json

git init
git add .
git commit -m "Initial Agent Node Board template"
```

## GitHub Commands

Only run these after confirming the repo name and GitHub authentication:

```bash
gh repo create agent-node-board \
  --public \
  --description "A template for mapping, tracing, and safely upgrading Agent / LLM / workflow systems." \
  --source . \
  --remote origin \
  --push

gh repo edit agent-node-board \
  --add-topic agent \
  --add-topic llm \
  --add-topic langgraph \
  --add-topic dify \
  --add-topic workflow \
  --add-topic ai-agents \
  --add-topic developer-tools
```
