from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any, Dict


DIM_KEYS = (
    "memory_depth",
    "evidence_bar",
    "openness",
    "autonomy",
    "decomposition",
    "style_sensitivity",
)


def clamp(value: float) -> float:
    return max(0.0, min(1.0, value))


@dataclass
class EvidenceDelta:
    deltas: Dict[str, float]
    confidence: float = 1.0
    active: bool = True
    source: str = "unknown"
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Evidence:
    items: list[EvidenceDelta] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {"items": [item.to_dict() for item in self.items]}


@dataclass
class ArchetypeState:
    archetype_id: str
    dims: Dict[str, float]
    manual_overrides: Dict[str, float] = field(default_factory=dict)
    provenance: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        return payload


@dataclass
class OperatorSpec:
    memory: Dict[str, float]
    knowledge: Dict[str, float]
    tools: Dict[str, float]
    execution: Dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class ReviewerSpec:
    rubric_weights: Dict[str, float]
    review_posture: Dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SurfaceBias:
    memory_bias: Dict[str, float]
    knowledge_bias: Dict[str, float]
    tool_bias: Dict[str, float]
    execution_bias: Dict[str, float]
    evaluation_bias: Dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class SpecBundle:
    surface_bias: SurfaceBias
    operator_spec: OperatorSpec
    reviewer_spec: ReviewerSpec

    def to_dict(self) -> dict[str, Any]:
        return {
            "surface_bias": self.surface_bias.to_dict(),
            "operator_spec": self.operator_spec.to_dict(),
            "reviewer_spec": self.reviewer_spec.to_dict(),
        }


ARCHETYPE_CARDS: Dict[str, Dict[str, float]] = {
    "archivist": {
        "memory_depth": 0.65,
        "evidence_bar": 0.90,
        "openness": 0.25,
        "autonomy": 0.45,
        "decomposition": 0.80,
        "style_sensitivity": 0.35,
    },
    "pathfinder": {
        "memory_depth": 0.35,
        "evidence_bar": 0.40,
        "openness": 0.85,
        "autonomy": 0.80,
        "decomposition": 0.45,
        "style_sensitivity": 0.30,
    },
    "comparator": {
        "memory_depth": 0.55,
        "evidence_bar": 0.70,
        "openness": 0.40,
        "autonomy": 0.50,
        "decomposition": 0.90,
        "style_sensitivity": 0.25,
    },
    "tuner": {
        "memory_depth": 0.70,
        "evidence_bar": 0.50,
        "openness": 0.55,
        "autonomy": 0.55,
        "decomposition": 0.50,
        "style_sensitivity": 0.90,
    },
}


def default_state(archetype_id: str) -> ArchetypeState:
    if archetype_id not in ARCHETYPE_CARDS:
        raise ValueError(f"unknown archetype_id: {archetype_id}")
    dims = {k: ARCHETYPE_CARDS[archetype_id][k] for k in DIM_KEYS}
    return ArchetypeState(
        archetype_id=archetype_id,
        dims=dims,
        manual_overrides={k: 0.0 for k in DIM_KEYS},
        provenance={"initialized_from": f"archetype_card:{archetype_id}"},
    )
