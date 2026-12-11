"""Seeded policy simulation for reproducible balance experiments."""
import argparse
import json
import random
from collections import Counter
from .engine import Action, Battle, Fighter, legal, step

def choose(me: Fighter, opponent: Fighter, rng: random.Random, adaptive: bool) -> Action:
    if adaptive:
        if me.stamina < 24:
            return Action.WAIT
        if opponent.cooldown == 0 and opponent.stamina >= 24 and rng.random() < .55:
            return Action.GUARD
        if legal(me, Action.SURGE):
            return Action.SURGE
        return Action.STRIKE
    return rng.choice([action for action in Action if legal(me, action)])

def simulate(seed: int, limit: int = 200) -> dict:
    rng = random.Random(seed)
    state = Battle(Fighter("Strategist"), Fighter("Challenger"))
    for _ in range(limit):
        if state.finished:
            break
        state, _ = step(state, choose(state.left, state.right, rng, True),
                        choose(state.right, state.left, rng, False))
    winner = "draw"
    if state.finished and state.left.hp != state.right.hp:
        winner = "strategist" if state.left.hp > state.right.hp else "challenger"
    return {"winner": winner, "turns": state.turn, "hp": [state.left.hp, state.right.hp]}

def experiment(seed: int, trials: int) -> dict:
    if trials < 1:
        raise ValueError("trials must be positive")
    results = [simulate(seed + i) for i in range(trials)]
    return {"seed": seed, "trials": trials,
            "outcomes": dict(Counter(r["winner"] for r in results)),
            "mean_turns": sum(r["turns"] for r in results) / trials}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--trials", type=int, default=1000)
    args = parser.parse_args()
    print(json.dumps(experiment(args.seed, args.trials), indent=2))

if __name__ == "__main__":
    main()
