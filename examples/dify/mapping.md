# Dify Workflow Mapping Example

Use Agent Architecture Map to map Dify projects by treating workflow blocks as Formal Nodes and deployment/runtime behavior as Runtime Boundaries.

## Suggested Layers

```text
Formal Nodes:
- Start block
- Classifier block
- LLM block
- Knowledge retrieval block
- Tool block
- Answer block

Runtime Boundaries:
- app input validation
- dataset indexing status
- credential availability
- provider quota / fallback
- conversation persistence
- answer export

Inner Workflow Steps:
- prompt variable binding
- retrieval query construction
- rerank step
- tool input mapping
- output variable mapping
```

## State Contract Names

```text
inputs.query
conversation_id
workflow_variables
retrieval_results
tool_outputs
answer
metadata
```

## Common Upgrade Impact Questions

```text
Is this a new block or a change to an existing block?
Does it change retrieval quality or only answer formatting?
Does it require a new dataset, tool credential, or provider?
Does it affect conversation memory?
Can it be tested with a saved workflow run?
```
