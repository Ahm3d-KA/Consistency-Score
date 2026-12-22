import pytest

from display import RING_CIRCUMFERENCE, THEMES, ring_html


@pytest.mark.parametrize("theme", list(THEMES))
@pytest.mark.parametrize("hide_score", [True, False])
def test_every_theme_renders(theme: str, hide_score: bool):
    html: str = ring_html(0.87, theme, hide_score)
    assert "cs-ring-row" in html


def test_shown_ring_has_number_and_no_blur():
    html: str = ring_html(0.87, "green", hide_score=False)
    assert ">87<" in html
    assert 'class="cs-ring-row cs-hidden"' not in html


def test_hidden_ring_has_blur_and_no_number():
    html: str = ring_html(0.11, "green", hide_score=True)
    assert 'class="cs-ring-row cs-hidden"' in html
    assert ">11<" not in html


def test_unknown_theme_falls_back_to_green():
    html: str = ring_html(0.87, "purple", hide_score=False)
    assert THEMES["green"]["fill"] in html


def test_ring_fill_matches_score():
    html: str = ring_html(0.5, "green", hide_score=False)
    assert f'stroke-dasharray="{0.5 * RING_CIRCUMFERENCE} {RING_CIRCUMFERENCE}"' in html
