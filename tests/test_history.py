from __future__ import annotations

from collections.abc import Iterator
from datetime import date, datetime
from pathlib import Path
from typing import TYPE_CHECKING

import pytest
from anki.collection import Collection
from anki.decks import DeckId

from history import daily_counts

# Type-only: importing anki.cards before anki.collection at runtime is circular.
if TYPE_CHECKING:
    from anki.cards import CardId

DAY: int = 86400


@pytest.fixture
def col(tmp_path: Path) -> Iterator[Collection]:
    collection: Collection = Collection(str(tmp_path / "test.anki2"))
    yield collection
    collection.close()


def add_card(col: Collection, deck_name: str) -> CardId:
    """Add a Basic note to a deck and return its card's ID."""
    deck_id: DeckId | None = col.decks.id(deck_name)
    basic = col.models.by_name("Basic")
    assert deck_id is not None and basic is not None
    note = col.new_note(basic)
    note["Front"] = deck_name
    col.add_note(note, deck_id)
    return note.cards()[0].id


def review(col: Collection, card_id: int, days_ago: int, review_type: int = 1) -> None:
    """Log one review an hour before the end of the Anki day `days_ago` days back."""
    seconds: int = col.sched.day_cutoff - days_ago * DAY - 3600
    millis: int = seconds * 1000 + card_id % 1000
    assert col.db is not None
    col.db.execute(
        "INSERT INTO revlog VALUES (?, ?, -1, 3, 1, 0, 2500, 5000, ?)",
        millis,
        card_id,
        review_type,
    )


def test_empty_collection_has_no_history(col: Collection):
    assert daily_counts(col, None, None) == ([], 0)


def test_collection_counts_every_deck(col: Collection):
    review(col, add_card(col, "Japanese"), days_ago=2)
    review(col, add_card(col, "Anatomy"), days_ago=1)
    assert daily_counts(col, None, None) == ([1, 1], 0)


def test_deck_counts_only_its_own_reviews(col: Collection):
    review(col, add_card(col, "Japanese"), days_ago=2)
    review(col, add_card(col, "Anatomy"), days_ago=1)
    assert daily_counts(col, col.decks.id("Japanese"), None) == ([1, 0], 0)


def test_parent_deck_includes_subdecks(col: Collection):
    review(col, add_card(col, "Lang"), days_ago=2)
    review(col, add_card(col, "Lang::Japanese"), days_ago=1)
    review(col, add_card(col, "Anatomy"), days_ago=0)
    assert daily_counts(col, col.decks.id("Lang"), None) == ([1, 1], 0)


def test_subdeck_excludes_its_parent(col: Collection):
    review(col, add_card(col, "Lang"), days_ago=2)
    review(col, add_card(col, "Lang::Japanese"), days_ago=1)
    assert daily_counts(col, col.decks.id("Lang::Japanese"), None) == ([1], 0)


def test_today_is_split_from_completed_days(col: Collection):
    card: int = add_card(col, "Japanese")
    review(col, card, days_ago=3)
    review(col, card + 1, days_ago=0)
    review(col, card + 2, days_ago=0)
    assert daily_counts(col, None, None) == ([1, 0, 0], 2)


def test_reschedules_are_not_counted(col: Collection):
    card: int = add_card(col, "Japanese")
    review(col, card, days_ago=1)
    review(col, card + 1, days_ago=1, review_type=4)
    assert daily_counts(col, None, None) == ([1], 0)


def test_deleted_cards_count_for_collection_not_deck(col: Collection):
    review(col, add_card(col, "Japanese"), days_ago=2)
    deleted: CardId = add_card(col, "Japanese")
    review(col, deleted, days_ago=1)
    col.remove_notes([col.get_card(deleted).nid])
    assert daily_counts(col, None, None) == ([1, 1], 0)
    assert daily_counts(col, col.decks.id("Japanese"), None) == ([1, 0], 0)


def test_ignore_before_drops_older_reviews(col: Collection):
    card: int = add_card(col, "Japanese")
    review(col, card, days_ago=5)
    review(col, card + 1, days_ago=1)
    two_days_ago: date = datetime.fromtimestamp(col.sched.day_cutoff - 3 * DAY).date()
    assert daily_counts(col, None, two_days_ago) == ([1], 0)
