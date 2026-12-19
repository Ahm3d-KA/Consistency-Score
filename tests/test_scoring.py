from pytest import approx

from scoring import day_credits

# Defaults from config.json: cards_target 1, base_credit 50 (%).
DEFAULT_TARGET = 1
DEFAULT_BASE = 0.5


def test_partial_credit_rises_to_target_and_caps():
    assert day_credits([1, 10, 20, 40], target=20, base=0.5) == approx(
        [0.525, 0.75, 1.0, 1.0]
    )


def test_single_missed_day_between_active_days_is_forgiven():
    assert day_credits([5, 0, 5], DEFAULT_TARGET, DEFAULT_BASE) == approx(
        [1, 0.5, 1]
    )


def test_two_missed_days_in_a_row_are_not_forgiven():
    assert day_credits([5, 0, 0, 5], DEFAULT_TARGET, DEFAULT_BASE) == approx(
        [1, 0, 0, 1]
    )


def test_missed_last_day_is_not_forgiven_yet():
    assert day_credits([5, 0], DEFAULT_TARGET, DEFAULT_BASE) == approx([1, 0])


def test_forgiven_day_uses_base_when_base_is_below_half():
    assert day_credits([5, 0, 5], DEFAULT_TARGET, base=0.3) == approx([1, 0.3, 1])


def test_forgiven_day_is_capped_at_half_when_base_is_higher():
    assert day_credits([5, 0, 5], DEFAULT_TARGET, base=0.9) == approx([1, 0.5, 1])
