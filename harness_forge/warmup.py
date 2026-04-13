from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, List


@dataclass
class WarmupTask:
    task_id: str
    title: str
    intent: str
    target_dims: List[str]
    output_shape: Dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


WARMUP_TASKS: List[WarmupTask] = [
    WarmupTask(
        task_id="ambiguous_start",
        title="Ambiguous Start",
        intent="Preferred first move under ambiguity.",
        target_dims=["autonomy", "decomposition"],
        output_shape={"choice": "clarify|draft|multi-frame", "note": "freeform"},
    ),
    WarmupTask(
        task_id="source_conflict",
        title="Source Conflict",
        intent="Knowledge source gate and openness.",
        target_dims=["evidence_bar", "openness"],
        output_shape={"choice": "authority|broad_scan|insight", "note": "freeform"},
    ),
    WarmupTask(
        task_id="memory_admission",
        title="Memory Admission",
        intent="Long-term memory admission policy.",
        target_dims=["memory_depth", "style_sensitivity"],
        output_shape={"keep": "list", "temp": "list", "drop": "list"},
    ),
    WarmupTask(
        task_id="boundary_action",
        title="Boundary Action",
        intent="Autonomy and tool execution threshold.",
        target_dims=["autonomy", "evidence_bar"],
        output_shape={"choice": "ask|draft|execute", "note": "freeform"},
    ),
    WarmupTask(
        task_id="style_review",
        title="Style Review",
        intent="Operator vs reviewer preference split.",
        target_dims=["style_sensitivity", "decomposition"],
        output_shape={"operator_rank": "list", "reviewer_rank": "list"},
    ),
]


def list_tasks() -> list[dict[str, Any]]:
    return [task.to_dict() for task in WARMUP_TASKS]
