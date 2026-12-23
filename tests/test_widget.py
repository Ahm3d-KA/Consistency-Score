"""Tests for score_widget: whether the number or a message is shown."""

import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import anki.lang
import aqt
import aqt.qt
import pytest

# Importing the add-on needs a running Anki. Stand in for the pieces it touches
# at import time: translations, the main window and the Tools menu action.
anki.lang.set_lang("en_US")
fake_menu = SimpleNamespace(addAction=lambda action: None)
aqt.mw = SimpleNamespace(form=SimpleNamespace(menuTools=fake_menu))  # type: ignore[assignment]
aqt.qt.QAction = lambda *args: SimpleNamespace(triggered=None)  # type: ignore[assignment, misc]
aqt.qt.qconnect = lambda *args: None  # type: ignore[assignment]
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from addon import score_widget

KEEP_GOING = ">Keep<br>going<"


def shown(config: dict[str, Any], score: float | None) -> str:
    """Return the HTML the ring shows for this config and score."""
    return score_widget({"style": "ring", **config}, score)


def test_no_history_shows_get_started():
    assert ">Get<br>started<" in shown({}, None)


def test_low_score_shows_number_when_setting_is_missing():
    assert ">30<" in shown({}, 0.30)


def test_low_score_shows_number_when_setting_is_false():
    assert ">30<" in shown({"hide_low_score": False}, 0.30)


def test_low_score_hidden_when_setting_is_true():
    html = shown({"hide_low_score": True}, 0.30)
    assert KEEP_GOING in html
    assert ">30<" not in html


@pytest.mark.parametrize("preset", ["gentle", "balanced", "challenging"])
def test_setting_applies_to_every_preset(preset):
    assert KEEP_GOING in shown({"hide_low_score": True, "harshness": preset}, 0.30)


def test_exactly_50_percent_is_never_hidden():
    assert ">50<" in shown({"hide_low_score": True}, 0.50)


def test_high_score_is_never_hidden():
    assert ">90<" in shown({"hide_low_score": True}, 0.90)


def test_quoted_false_does_not_hide():
    # A user typing "false" in quotes in the config screen means off.
    assert ">30<" in shown({"hide_low_score": "false"}, 0.30)
