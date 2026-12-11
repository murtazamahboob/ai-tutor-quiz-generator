"""SM-2 spaced-repetition scheduler tests."""

import pytest

from tutor.scheduler import MAX_EASE, MIN_EASE, ScheduleCard, grade_for


def test_grade_mapping():
    assert grade_for(True) == 4
    assert grade_for(False) == 1


def test_first_two_intervals_are_1_then_6():
    card = ScheduleCard(skill="planets")
    card.review(4, today=0)
    assert card.interval_days == 1
    assert card.due_day == 1
    card.review(4, today=1)
    assert card.interval_days == 6
    assert card.due_day == 7


def test_later_intervals_grow_by_ease_factor():
    card = ScheduleCard(skill="planets")
    card.review(4, today=0)
    card.review(4, today=1)
    ease_before = card.ease_factor
    card.review(4, today=7)
    assert card.interval_days == max(1, round(6 * ease_before))


def test_lapse_resets_repetitions_and_interval():
    card = ScheduleCard(skill="planets")
    card.review(4, today=0)
    card.review(4, today=1)
    card.review(1, today=7)
    assert card.repetitions == 0
    assert card.interval_days == 1
    assert card.lapses == 1
    assert card.due_day == 8


def test_ease_factor_stays_in_bounds():
    card = ScheduleCard(skill="planets")
    for day in range(30):
        card.review(0, today=day)
    assert card.ease_factor == MIN_EASE
    card2 = ScheduleCard(skill="moons")
    for day in range(30):
        card2.review(5, today=day)
    assert card2.ease_factor == MAX_EASE


def test_is_due():
    card = ScheduleCard(skill="planets")
    assert card.is_due(0)
    card.review(4, today=0)
    assert not card.is_due(0)
    assert card.is_due(1)


def test_invalid_quality_rejected():
    card = ScheduleCard(skill="planets")
    with pytest.raises(ValueError):
        card.review(6, today=0)
