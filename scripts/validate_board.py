#!/usr/bin/env python3
"""Lightweight validator for Agent Architecture Map JSON files.

The script intentionally avoids third-party dependencies so it can run in a
fresh clone. It validates the most important contract rules and catches common
mapping mistakes before a board is committed.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


EDGE_TYPES = {
    "main",
    "conditional",
    "loop",
    "tool",
    "tool-return",
    "optional",
    "runtime",
    "data",
    "display",
}

NODE_LAYERS = {"formal_node", "runtime_boundary", "inner_workflow_step"}
TRACE_QUALITIES = {"node_events", "tool_events", "timings_only", "simulated_path", "none"}


def load_json(path: Path) -> dict:
    try:
        with path.open("r", encoding="utf-8") as handle:
            value = json.load(handle)
    except FileNotFoundError:
        fail(f"Missing file: {path}")
    except json.JSONDecodeError as exc:
        fail(f"Invalid JSON in {path}: {exc}")
    if not isinstance(value, dict):
        fail(f"Expected JSON object in {path}")
    return value


def require(obj: dict, keys: list[str], label: str) -> None:
    for key in keys:
        if key not in obj:
            fail(f"{label} missing required key: {key}")


def validate_map(project_map: dict) -> None:
    require(
        project_map,
        [
            "schema_version",
            "standard",
            "updated_at",
            "project",
            "read_order",
            "canonical_files",
            "graph_contract",
            "state_contract",
            "tool_data_skill_contract",
            "runtime_trace_contract",
            "upgrade_protocol",
            "current_status",
        ],
        "architecture map",
    )

    if project_map["schema_version"] != 1:
        fail("architecture map schema_version must be 1")
    if project_map["standard"] != "agent-architecture-map":
        fail("architecture map standard must be agent-architecture-map")
    if not isinstance(project_map["read_order"], list) or not project_map["read_order"]:
        fail("architecture map read_order must be a non-empty list")

    require(
        project_map["project"],
        ["name", "description", "primary_frameworks", "entry_summary", "final_outputs", "non_goals"],
        "project",
    )

    trace_quality = project_map.get("runtime_trace_contract", {}).get("trace_quality", "none")
    if trace_quality not in TRACE_QUALITIES:
        fail(f"runtime_trace_contract.trace_quality must be one of {sorted(TRACE_QUALITIES)}")


def validate_board(board: dict) -> None:
    require(
        board,
        [
            "schema_version",
            "standard",
            "name",
            "updated_at",
            "source",
            "topology",
            "nodes",
            "edges",
            "tool_data_skill_subgraphs",
            "runtime_trace",
        ],
        "node board",
    )

    if board["schema_version"] != 1:
        fail("node board schema_version must be 1")
    if board["standard"] != "agent-architecture-map":
        fail("node board standard must be agent-architecture-map")
    if not isinstance(board["nodes"], list) or not board["nodes"]:
        fail("node board must contain at least one node")

    node_ids: set[str] = set()
    for index, node in enumerate(board["nodes"]):
        if not isinstance(node, dict):
            fail(f"nodes[{index}] must be an object")
        require(
            node,
            [
                "id",
                "label",
                "node_layer",
                "runtime_role",
                "risk_level",
                "owner_file",
                "source_locations",
                "state_contract",
                "inner_workflow",
                "files",
            ],
            f"node {index}",
        )
        if node["id"] in node_ids:
            fail(f"Duplicate node id: {node['id']}")
        node_ids.add(node["id"])
        if node["node_layer"] not in NODE_LAYERS:
            fail(f"Node {node['id']} has invalid node_layer: {node['node_layer']}")
        require(
            node["state_contract"],
            ["reads", "writes", "mutates", "messages", "memory", "artifacts"],
            f"node {node['id']} state_contract",
        )

    for index, edge in enumerate(board["edges"]):
        if not isinstance(edge, dict):
            fail(f"edges[{index}] must be an object")
        require(edge, ["from", "to", "type", "label", "condition", "evidence"], f"edge {index}")
        if edge["type"] not in EDGE_TYPES:
            fail(f"Edge {index} has invalid type: {edge['type']}")
        if edge["from"] not in node_ids:
            fail(f"Edge {index} references missing from node: {edge['from']}")
        if edge["to"] not in node_ids:
            fail(f"Edge {index} references missing to node: {edge['to']}")

    trace_quality = board.get("runtime_trace", {}).get("quality", "none")
    if trace_quality not in TRACE_QUALITIES:
        fail(f"runtime_trace.quality must be one of {sorted(TRACE_QUALITIES)}")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Architecture Map JSON files.")
    parser.add_argument("--map", dest="map_path", type=Path, required=True, help="Path to agent_architecture_map.json")
    parser.add_argument("--board", dest="board_path", type=Path, required=True, help="Path to node board JSON")
    args = parser.parse_args()

    project_map = load_json(args.map_path)
    board = load_json(args.board_path)

    validate_map(project_map)
    validate_board(board)

    print("Agent Architecture Map validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
