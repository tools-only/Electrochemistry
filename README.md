# Harness Forge (MVP)

Minimal, independent framework that turns an archetype state into operator/reviewer harness specs.
This MVP keeps the architecture simple:

1. ArchetypeState is the single source of truth.
2. Evidence updates ArchetypeState.
3. ArchetypeState compiles into operator/reviewer specs.
4. No extra models or complex rule trees.

## Quick Start

```bash
cd /root/harness-forge
python -m harness_forge.cli init archivist > state.json
python -m harness_forge.cli add-evidence state.json evidence.json > state_updated.json
python -m harness_forge.cli compile state_updated.json > spec.json
```

## Archetype Cards (MVP)

- archivist
- pathfinder
- comparator
- tuner

## Files

- `harness_forge/schemas.py`: data structures and archetype defaults
- `harness_forge/evidence.py`: evidence aggregation logic
- `harness_forge/compiler.py`: explicit spec compiler
- `harness_forge/warmup.py`: warm-up task metadata
- `harness_forge/cli.py`: minimal CLI

## Design Principles

- ArchetypeState is first-class.
- Warm-up and live interaction are just evidence.
- Spec is always compiled from archetype state.
- Keep mappings explicit and minimal in MVP.
