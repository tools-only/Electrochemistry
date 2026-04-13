from __future__ import annotations

import argparse
import json
import sys

from .compiler import compile_spec
from .evidence import apply_evidence
from .schemas import Evidence, EvidenceDelta, default_state
from .warmup import list_tasks


def _read_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _write_json(payload: dict) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, indent=2))
    sys.stdout.write("\n")


def cmd_init(args: argparse.Namespace) -> None:
    state = default_state(args.archetype_id)
    _write_json(state.to_dict())


def cmd_add_evidence(args: argparse.Namespace) -> None:
    state_data = _read_json(args.state_path)
    evidence_data = _read_json(args.evidence_path)

    state = default_state(state_data["archetype_id"])
    state.dims = state_data.get("dims", state.dims)
    state.manual_overrides = state_data.get("manual_overrides", state.manual_overrides)
    state.provenance = state_data.get("provenance", state.provenance)

    items = []
    for item in evidence_data.get("items", []):
        items.append(EvidenceDelta(
            deltas=item.get("deltas", {}),
            confidence=item.get("confidence", 1.0),
            active=item.get("active", True),
            source=item.get("source", "unknown"),
            created_at=item.get("created_at", ""),
        ))
    evidence = Evidence(items=items)
    updated = apply_evidence(state, evidence)
    _write_json(updated.to_dict())


def cmd_compile(args: argparse.Namespace) -> None:
    state_data = _read_json(args.state_path)
    state = default_state(state_data["archetype_id"])
    state.dims = state_data.get("dims", state.dims)
    state.manual_overrides = state_data.get("manual_overrides", state.manual_overrides)
    state.provenance = state_data.get("provenance", state.provenance)

    bundle = compile_spec(state)
    _write_json(bundle.to_dict())


def cmd_warmup_tasks(_: argparse.Namespace) -> None:
    _write_json({"tasks": list_tasks()})


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="harness-forge")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="initialize archetype state")
    p_init.add_argument("archetype_id")
    p_init.set_defaults(func=cmd_init)

    p_evidence = sub.add_parser("add-evidence", help="apply evidence to archetype state")
    p_evidence.add_argument("state_path")
    p_evidence.add_argument("evidence_path")
    p_evidence.set_defaults(func=cmd_add_evidence)

    p_compile = sub.add_parser("compile", help="compile spec bundle from archetype state")
    p_compile.add_argument("state_path")
    p_compile.set_defaults(func=cmd_compile)

    p_tasks = sub.add_parser("warmup-tasks", help="list warm-up tasks")
    p_tasks.set_defaults(func=cmd_warmup_tasks)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
