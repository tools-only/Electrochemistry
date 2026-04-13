from __future__ import annotations

from typing import Dict

from .schemas import ArchetypeState, Evidence, DIM_KEYS, clamp


def apply_evidence(state: ArchetypeState, evidence: Evidence) -> ArchetypeState:
    """Aggregate evidence deltas into archetype dims (simple weighted sum + clamp)."""
    base_dims = dict(state.dims)
    manual = state.manual_overrides or {k: 0.0 for k in DIM_KEYS}

    agg: Dict[str, float] = {k: 0.0 for k in DIM_KEYS}
    total_weight = 0.0

    for item in evidence.items:
        if not item.active:
            continue
        weight = max(0.0, min(1.0, item.confidence))
        if weight == 0:
            continue
        total_weight += weight
        for key, delta in item.deltas.items():
            if key not in DIM_KEYS:
                continue
            agg[key] += delta * weight

    if total_weight > 0:
        for key in DIM_KEYS:
            agg[key] = agg[key] / total_weight

    new_dims: Dict[str, float] = {}
    for key in DIM_KEYS:
        base = base_dims.get(key, 0.0)
        new_dims[key] = clamp(base + agg[key] + manual.get(key, 0.0))

    return ArchetypeState(
        archetype_id=state.archetype_id,
        dims=new_dims,
        manual_overrides=manual,
        provenance=state.provenance,
    )
