import pytest

from display import RING_CIRCUMFERENCE, THEMES, bar_html, pill_html, ring_html

HIDDEN_ROW = 'class="cs-ring-row cs-hidden"'


@pytest.mark.parametrize("theme", list(THEMES))
@pytest.mark.parametrize("message", [None, "Keep<br>going", "Start<br>here"])
def test_every_theme_renders(theme: str, message: str | None):
    html: str = ring_html(0.87, theme, message)
    assert "cs-ring-row" in html


def test_shown_ring_has_number_and_no_blur():
    html: str = ring_html(0.87, "green", message=None)
    assert ">87<" in html
    assert HIDDEN_ROW not in html


def test_low_score_ring_shows_message_not_number():
    html: str = ring_html(0.11, "green", message="Keep<br>going")
    assert HIDDEN_ROW in html
    assert ">Keep<br>going<" in html
    assert ">11<" not in html


def test_empty_history_ring_shows_start_message():
    html: str = ring_html(0, "green", message="Start<br>here")
    assert HIDDEN_ROW in html
    assert ">Start<br>here<" in html


def test_message_ring_is_drawn_full():
    html: str = ring_html(0.11, "green", message="Keep<br>going")
    assert f'stroke-dasharray="{RING_CIRCUMFERENCE} {RING_CIRCUMFERENCE}"' in html


def test_unknown_theme_falls_back_to_green():
    html: str = ring_html(0.87, "purple", message=None)
    assert THEMES["green"]["fill"] in html


def test_ring_fill_matches_score():
    html: str = ring_html(0.5, "green", message=None)
    assert f'stroke-dasharray="{0.5 * RING_CIRCUMFERENCE} {RING_CIRCUMFERENCE}"' in html


HIDDEN_PILL = 'class="cs-pill-row cs-hidden"'


@pytest.mark.parametrize("theme", list(THEMES))
@pytest.mark.parametrize("message", [None, "Keep<br>going", "Get<br>started"])
def test_every_theme_renders_as_pill(theme: str, message: str | None):
    html: str = pill_html(0.84, theme, message)
    assert 'class="cs-pill"' in html


def test_shown_pill_has_percent_and_no_blur():
    html: str = pill_html(0.84, "green", message=None)
    assert ">84%<" in html
    assert HIDDEN_PILL not in html


def test_hidden_pill_shows_message_on_one_line():
    html: str = pill_html(0.11, "green", message="Keep<br>going")
    assert HIDDEN_PILL in html
    assert ">Keep going<" in html
    assert "11%" not in html


def test_hidden_pill_ring_is_drawn_full():
    html: str = pill_html(0.11, "green", message="Keep<br>going")
    assert f'stroke-dasharray="{RING_CIRCUMFERENCE} {RING_CIRCUMFERENCE}"' in html


@pytest.mark.parametrize("theme", list(THEMES))
def test_pill_has_light_and_dark_shades(theme: str):
    html: str = pill_html(0.84, theme, message=None)
    assert THEMES[theme]["fill"] in html
    assert ".nightMode .cs-pill-row" in html
    assert THEMES[theme]["fill_dark"] in html


def test_pill_does_not_get_the_ring_blur():
    html: str = pill_html(0.11, "green", message="Keep<br>going")
    assert "blur(2px)" not in html


HIDDEN_BAR = 'class="cs-bar-row cs-hidden"'


@pytest.mark.parametrize("theme", list(THEMES))
@pytest.mark.parametrize("message", [None, "Keep<br>going", "Get<br>started"])
def test_every_theme_renders_as_bar(theme: str, message: str | None):
    html: str = bar_html(0.84, theme, message)
    assert 'class="cs-bar-track"' in html


def test_shown_bar_fills_to_score():
    html: str = bar_html(0.84, "green", message=None)
    assert "width: 84.0%" in html
    assert ">84%<" in html
    assert HIDDEN_BAR not in html


def test_hidden_bar_is_full_with_message():
    html: str = bar_html(0.11, "green", message="Keep<br>going")
    assert HIDDEN_BAR in html
    assert "width: 100%" in html
    assert ">Keep going<" in html
    assert "11%" not in html


def test_bar_sits_in_the_pill_capsule():
    html: str = bar_html(0.84, "green", message=None)
    assert 'class="cs-pill"' in html
    assert ".cs-pill {" in html
