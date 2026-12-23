import pytest
from pytest import approx

from scoring import PRESETS, current_score, daily_scores, day_credits

# Defaults from config.json: cards_target 1, base_credit 50 (%).
DEFAULT_TARGET = 1
DEFAULT_BASE = 0.5


def test_partial_credit_rises_to_target_and_caps():
    assert day_credits([1, 10, 20, 40], target=20, base=0.5) == approx(
        [0.525, 0.75, 1.0, 1.0]
    )


def test_single_missed_day_between_active_days_is_forgiven():
    assert day_credits([5, 0, 5], DEFAULT_TARGET, DEFAULT_BASE) == approx([1, 0.5, 1])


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


ACTIVE = 1
MISSED = 0


def final_percent(counts: list[int], preset: str = "balanced") -> int:
    """Run the whole pipeline and return the last day's score as a percent."""
    credits = day_credits(counts, DEFAULT_TARGET, DEFAULT_BASE)
    return round(daily_scores(credits, PRESETS[preset])[-1] * 100)


def test_bootstrap_is_average_of_credits():
    assert final_percent([ACTIVE] * 8 + [MISSED] * 2) == 80


def test_bootstrap_includes_forgiven_day():
    assert final_percent([ACTIVE, MISSED, ACTIVE]) == 83


def test_bootstrap_two_misses_not_forgiven():
    assert final_percent([ACTIVE, MISSED, MISSED, ACTIVE]) == 50


def test_thirty_active_days_is_perfect():
    assert final_percent([ACTIVE] * 30) == 100


def test_day_31_is_first_smoothed_day():
    assert final_percent([ACTIVE] * 30 + [MISSED]) == 90


@pytest.mark.parametrize(
    ("preset", "expected"), [("gentle", 85), ("balanced", 48), ("challenging", 5)]
)
def test_week_break_after_two_months(preset, expected):
    assert final_percent([ACTIVE] * 60 + [MISSED] * 7, preset) == expected


@pytest.mark.parametrize(
    ("preset", "expected"), [("gentle", 50), ("balanced", 4), ("challenging", 0)]
)
def test_month_break_after_two_months(preset, expected):
    assert final_percent([ACTIVE] * 60 + [MISSED] * 30, preset) == expected


def test_regular_single_misses_stay_high():
    assert final_percent(([ACTIVE] * 9 + [MISSED]) * 6) == 87


BALANCED = PRESETS["balanced"]


def shown_percent(counts: list[int], today: int, target: int = DEFAULT_TARGET) -> int:
    """Return the displayed score as a whole-number percent."""
    score = current_score(counts, today, target, DEFAULT_BASE, BALANCED)
    assert score is not None
    return round(score * 100)


def test_partial_day_today_does_not_lower_score():
    assert shown_percent([20] * 60, today=1, target=20) == 100


def test_nothing_yet_today_shows_score_up_to_yesterday():
    assert shown_percent([ACTIVE] * 30 + [MISSED], today=0) == 90


def test_reviewing_today_forgives_yesterday():
    assert shown_percent([ACTIVE] * 30 + [MISSED], today=1) == 96


def test_no_history_returns_none():
    assert current_score([], 0, DEFAULT_TARGET, DEFAULT_BASE, BALANCED) is None


def test_only_today_scores_today_alone():
    assert shown_percent([], today=1) == 100


def test_gentle_recovers_from_a_week_off_within_a_month():
    assert final_percent([ACTIVE] * 60 + [MISSED] * 7 + [ACTIVE] * 30, "gentle") == 100


def test_balanced_recovers_more_slowly_than_gentle():
    assert final_percent([ACTIVE] * 60 + [MISSED] * 7 + [ACTIVE] * 30, "balanced") == 98


def test_bootstrapping_presets_reach_100_in_a_perfect_first_month():
    assert final_percent([ACTIVE] * 30, "balanced") == 100


def test_challenging_starts_at_zero_and_climbs_slowly():
    assert final_percent([ACTIVE] * 30, "challenging") == 14
    assert final_percent([ACTIVE] * 365, "challenging") == 84


def test_challenging_brand_new_user_starts_near_zero():
    score = current_score([], 1, DEFAULT_TARGET, DEFAULT_BASE, PRESETS["challenging"])
    assert score is not None
    assert round(score * 100) == 0


def test_impossible_takes_about_10_years_of_daily_study_to_reach_100():
    assert final_percent([ACTIVE] * 365, "impossible") == 41
    assert final_percent([ACTIVE] * 3640, "impossible") == 99
    assert final_percent([ACTIVE] * 3652, "impossible") == 100


def test_impossible_starts_at_zero():
    score = current_score([], 1, DEFAULT_TARGET, DEFAULT_BASE, PRESETS["impossible"])
    assert score is not None
    assert round(score * 100) == 0


def test_impossible_falls_as_fast_as_challenging():
    assert PRESETS["impossible"].fall == PRESETS["challenging"].fall
