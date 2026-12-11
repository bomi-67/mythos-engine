import pytest
from mythos.engine import Action, Battle, Fighter, step
from mythos.simulator import experiment, simulate

def fresh():
    return Battle(Fighter("A"), Fighter("B"))

def test_guard_mitigates():
    result, events = step(fresh(), Action.SURGE, Action.GUARD)
    assert result.right.hp == 93
    assert events[0].blocked

def test_immutable_transition():
    initial = fresh()
    result, _ = step(initial, Action.STRIKE, Action.STRIKE)
    assert initial.left.hp == 100
    assert result.left.hp == result.right.hp == 88

def test_cooldown_rejects_repeat():
    result, _ = step(fresh(), Action.SURGE, Action.WAIT)
    with pytest.raises(ValueError):
        step(result, Action.SURGE, Action.WAIT)

def test_simultaneous_knockout():
    initial = Battle(Fighter("A", hp=10), Fighter("B", hp=10))
    result, _ = step(initial, Action.STRIKE, Action.STRIKE)
    assert result.finished and result.left.hp == result.right.hp == 0
    with pytest.raises(ValueError):
        step(result, Action.WAIT, Action.WAIT)

@pytest.mark.parametrize("seed", range(30))
def test_replay_and_bounds(seed):
    result = simulate(seed)
    assert result == simulate(seed)
    assert all(0 <= hp <= 100 for hp in result["hp"])
    assert 0 < result["turns"] <= 200

def test_experiment_accounting():
    result = experiment(42, 100)
    assert sum(result["outcomes"].values()) == 100

def test_insufficient_stamina():
    initial = Battle(Fighter("A", stamina=0), Fighter("B"))
    with pytest.raises(ValueError):
        step(initial, Action.STRIKE, Action.WAIT)
