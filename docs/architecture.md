# Architecture decisions

## Deterministic domain core

The combat transition accepts an immutable snapshot and two commands, returning a new snapshot and event records. Validation precedes resolution. Both attacks resolve against the original state, avoiding first-mover bias. Randomness belongs to policy selection, not damage resolution.

## Roblox integration boundary

Port the transition rules to a server-side Luau module. Clients submit intent, never damage or stamina values. Validate ownership, cooldown, sequence number and rate limits server-side. Replicate authoritative events for animation and effects. Python remains an offline balance harness; shared JSON fixtures should verify parity between implementations.

## Trade-offs

Integer arithmetic makes replay comparisons straightforward. Turn-based simultaneous resolution is an abstraction, not a real-time physics implementation. The adaptive policy is a heuristic baseline, not machine learning. Mastery is battle-local in this prototype.

## Roadmap

- Versioned ability and bloodline definitions.
- Shared replay fixtures and Luau parity tests.
- Progression persistence and loot distribution experiments.
- Real-time command scheduling and latency-aware validation.
- Browser-based combat visualization.
