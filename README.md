# Mythos Engine

**Deterministic combat simulation for mythology-inspired RPGs.**

[![Combat regression](https://github.com/bomi-67/mythos-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/bomi-67/mythos-engine/actions/workflows/ci.yml)

An experimental Python framework for evaluating RPG combat mechanics before implementing them in multiplayer games. Combat rules are separated from decision policies to enable repeatable balance experiments.

## Quick start

Requires Python 3.11+.

```bash
git clone https://github.com/bomi-67/mythos-engine.git
cd mythos-engine
python -m pip install -e ".[dev]"
python -m pytest -q
python -m mythos.simulator --seed 42 --trials 1000
```

The simulator reports win/draw counts and average battle duration as JSON.

## Architecture

```mermaid
flowchart LR
    A[Seeded policies] --> B[Action validation]
    S[Immutable snapshot] --> B
    B --> C[Simultaneous resolution]
    C --> D[New snapshot]
    C --> E[Combat events]
    D --> A
    E --> F[Analysis]
```

| Module | Responsibility |
| --- | --- |
| mythos.engine | Domain models, validation, combat transitions |
| mythos.simulator | Adaptive heuristic, seeded experiments, CLI |
| tests | Regression and reproducibility checks |
| docs | Architecture and Roblox integration decisions |

## Example API

```python
from mythos.engine import Action, Battle, Fighter, step
battle = Battle(Fighter("Storm"), Fighter("Guardian"))
next_state, events = step(battle, Action.SURGE, Action.GUARD)
assert next_state.right.hp == 93
```

## Engineering decisions

Immutable state prevents accidental mutation. Simultaneous resolution avoids first-mover bias. Seeded randomness enables reproducible experiments. The runtime has no third-party dependencies. CI targets Python 3.11–3.13.

## Roadmap

- [x] Combat transitions, stamina, cooldowns, guard and battle-local mastery
- [x] Heuristic opponent and batch simulator
- [x] Regression tests and CI configuration
- [ ] Configurable divine bloodlines and progression trees
- [ ] Loot analytics and replay export
- [ ] Browser visualization
- [ ] Luau implementation and parity tests

Early prototype (v0.1.0), not a production multiplayer server. Roblox integration is proposed, not implemented. See [architecture notes](docs/architecture.md).

Initial implementation developed with AI assistance; ongoing development and validation are part of the project.
