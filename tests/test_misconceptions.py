"""Misconception log tests."""

from tutor.misconceptions import CLEAR_AFTER, MisconceptionLog


def test_wrong_answer_creates_active_record():
    log = MisconceptionLog()
    record = log.record_wrong("earth_year_assumed", "orbits", "A Verdian year is 412 days.")
    assert record.times_seen == 1
    assert not record.cleared
    assert [r.name for r in log.active()] == ["earth_year_assumed"]


def test_repeated_wrong_answer_counts_and_reopens():
    log = MisconceptionLog()
    log.record_wrong("earth_year_assumed", "orbits", "expl")
    for _ in range(CLEAR_AFTER):
        log.record_correct("orbits")
    assert log.cleared_names() == ["earth_year_assumed"]
    log.record_wrong("earth_year_assumed", "orbits", "expl")
    assert log.cleared_names() == []
    assert log.records["earth_year_assumed"].times_seen == 2


def test_correct_answers_clear_only_matching_skill():
    log = MisconceptionLog()
    log.record_wrong("earth_year_assumed", "orbits", "expl")
    log.record_wrong("home_planet_first", "planets", "expl")
    cleared = []
    for _ in range(CLEAR_AFTER):
        cleared = log.record_correct("orbits")
    assert cleared == ["earth_year_assumed"]
    assert [r.name for r in log.active()] == ["home_planet_first"]


def test_clearing_reports_name_once():
    log = MisconceptionLog()
    log.record_wrong("earth_year_assumed", "orbits", "expl")
    results = [log.record_correct("orbits") for _ in range(CLEAR_AFTER + 2)]
    assert results[CLEAR_AFTER - 1] == ["earth_year_assumed"]
    assert all(r == [] for r in results[CLEAR_AFTER:])
