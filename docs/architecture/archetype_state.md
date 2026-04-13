# Archetype State (MVP)

ArchetypeState is the single source of truth. Warm-up and live interactions only
produce evidence. Evidence updates archetype dims. Specs are always compiled from dims.

## Core Rules

- Archetype dims are the quantized expression of the user's interaction pattern.
- Evidence aggregation is the only automatic update path.
- Manual edits override and immediately affect compiled specs.
- Removing or down-weighting old evidence must reduce its impact on dims.

## Data Shape

```yaml
archetype_state:
  archetype_id: archivist
  dims:
    memory_depth: 0.62
    evidence_bar: 0.78
    openness: 0.33
    autonomy: 0.55
    decomposition: 0.71
    style_sensitivity: 0.41
  manual_overrides:
    memory_depth: 0.00
    evidence_bar: 0.10
    openness: 0.00
    autonomy: -0.05
    decomposition: 0.00
    style_sensitivity: 0.00
```
