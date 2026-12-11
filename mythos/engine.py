"""Pure, immutable combat transitions. No rendering or network dependencies."""
from dataclasses import dataclass, replace
from enum import Enum
from typing import Mapping

class Action(str, Enum):
    STRIKE = "strike"
    GUARD = "guard"
    SURGE = "surge"
    WAIT = "wait"

@dataclass(frozen=True)
class Ability:
    damage: int
    cost: int
    cooldown: int

ABILITIES: Mapping[Action, Ability] = {
    Action.STRIKE: Ability(12, 8, 0),
    Action.SURGE: Ability(28, 24, 3),
}

@dataclass(frozen=True)
class Fighter:
    name: str
    hp: int = 100
    stamina: int = 100
    cooldown: int = 0
    mastery: int = 0

@dataclass(frozen=True)
class Battle:
    left: Fighter
    right: Fighter
    turn: int = 0

    @property
    def finished(self) -> bool:
        return min(self.left.hp, self.right.hp) == 0

@dataclass(frozen=True)
class Event:
    actor: str
    action: Action
    damage: int
    blocked: bool

def legal(fighter: Fighter, action: Action) -> bool:
    if fighter.hp <= 0:
        return False
    ability = ABILITIES.get(action)
    return ability is None or (
        fighter.stamina >= ability.cost
        and (action != Action.SURGE or fighter.cooldown == 0)
    )

def step(state: Battle, left: Action, right: Action) -> tuple[Battle, tuple[Event, Event]]:
    """Resolve simultaneous actions; invalid commands leave state untouched."""
    if state.finished:
        raise ValueError("battle already finished")
    if not legal(state.left, left) or not legal(state.right, right):
        raise ValueError("illegal action")

    def resolve(actor: Fighter, action: Action, defense: Action):
        ability = ABILITIES.get(action)
        damage = 0 if ability is None else ability.damage + min(actor.mastery // 5, 8)
        blocked = defense == Action.GUARD and damage > 0
        if blocked:
            damage //= 4
        cost = ability.cost if ability else 0
        recovery = 16 if action == Action.WAIT else 5
        cooldown = max(0, actor.cooldown - 1)
        if action == Action.SURGE:
            cooldown = ABILITIES[action].cooldown
        updated = replace(actor, stamina=min(100, actor.stamina - cost + recovery),
                          cooldown=cooldown, mastery=actor.mastery + int(damage > 0))
        return updated, Event(actor.name, action, damage, blocked)

    a, ea = resolve(state.left, left, right)
    b, eb = resolve(state.right, right, left)
    return Battle(replace(a, hp=max(0, a.hp - eb.damage)),
                  replace(b, hp=max(0, b.hp - ea.damage)),
                  state.turn + 1), (ea, eb)
