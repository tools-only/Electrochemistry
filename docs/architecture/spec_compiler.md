# Spec Compiler (MVP)

The compiler maps ArchetypeState to high-level surface biases, then to operator/reviewer specs.
The MVP uses explicit linear mappings with clamping to keep it simple and predictable.

## Inputs

- `memory_depth`
- `evidence_bar`
- `openness`
- `autonomy`
- `decomposition`
- `style_sensitivity`

## Outputs

- `surface_bias`
- `operator_spec`
- `reviewer_spec`

See `harness_forge/compiler.py` for the explicit formulae.
