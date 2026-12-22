import pytest

from display import RING_CIRCUMFERENCE, THEMES, ring_html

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
