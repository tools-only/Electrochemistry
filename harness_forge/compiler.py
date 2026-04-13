from __future__ import annotations

from .schemas import (
    ArchetypeState,
    OperatorSpec,
    ReviewerSpec,
    SpecBundle,
    SurfaceBias,
    clamp,
)


def compile_spec(state: ArchetypeState) -> SpecBundle:
    d = state.dims
    memory_depth = d["memory_depth"]
    evidence_bar = d["evidence_bar"]
    openness = d["openness"]
    autonomy = d["autonomy"]
    decomposition = d["decomposition"]
    style_sensitivity = d["style_sensitivity"]

    memory_bias = {
        "long_term_read_weight": clamp(0.75 * memory_depth + 0.15 * style_sensitivity),
        "semantic_promotion_weight": clamp(0.70 * memory_depth + 0.20 * decomposition),
        "taste_retention_weight": clamp(0.75 * style_sensitivity + 0.15 * memory_depth),
    }

    knowledge_bias = {
        "authority_weight": clamp(0.75 * evidence_bar + 0.10 * (1 - openness)),
        "source_diversity_weight": clamp(0.80 * openness + 0.10 * (1 - evidence_bar)),
        "traceability_weight": clamp(0.70 * evidence_bar + 0.15 * decomposition),
    }

    tool_bias = {
        "restricted_tool_preference": clamp(0.70 * evidence_bar + 0.15 * (1 - openness)),
        "exploration_tool_weight": clamp(0.75 * openness + 0.15 * autonomy),
        "execution_threshold": clamp(0.65 * (1 - autonomy) + 0.20 * evidence_bar),
    }

    execution_bias = {
        "proactiveness_weight": clamp(0.80 * autonomy),
        "planning_granularity_weight": clamp(0.75 * decomposition + 0.10 * evidence_bar),
        "contract_weight": clamp(0.80 * decomposition),
        "refinement_weight": clamp(0.70 * style_sensitivity + 0.15 * memory_depth),
    }

    evaluation_bias = {
        "evidence_weight": clamp(0.80 * evidence_bar),
        "history_consistency_weight": clamp(0.75 * memory_depth),
        "novelty_weight": clamp(0.70 * openness),
        "initiative_fit_weight": clamp(0.70 * autonomy),
        "contract_adherence_weight": clamp(0.80 * decomposition),
        "style_alignment_weight": clamp(0.80 * style_sensitivity),
    }

    surface_bias = SurfaceBias(
        memory_bias=memory_bias,
        knowledge_bias=knowledge_bias,
        tool_bias=tool_bias,
        execution_bias=execution_bias,
        evaluation_bias=evaluation_bias,
    )

    operator_spec = OperatorSpec(
        memory=memory_bias,
        knowledge=knowledge_bias,
        tools=tool_bias,
        execution=execution_bias,
    )

    reviewer_spec = ReviewerSpec(
        rubric_weights=evaluation_bias,
        review_posture={
            "traceability_weight": knowledge_bias["traceability_weight"],
            "skepticism_bias": clamp(
                0.60 * evaluation_bias["evidence_weight"]
                + 0.20 * evaluation_bias["contract_adherence_weight"]
            ),
            "tolerance_for_exploration": clamp(0.70 * evaluation_bias["novelty_weight"] + 0.20 * openness),
        },
    )

    return SpecBundle(surface_bias=surface_bias, operator_spec=operator_spec, reviewer_spec=reviewer_spec)
