"""Bayesian Knowledge Tracing tests."""

import pytest

from tutor.bkt import BKTParams, SkillTracker


def test_params_must_be_probabilities():
    with pytest.raises(ValueError):
        BKTParams(p_init=0.0)
    with pytest.raises(ValueError):
        BKTParams(p_slip=1.0)


def test_initial_prediction_matches_formula():
    tracker = SkillTracker()
    # P(L)=0.10, P(S)=0.10, P(G)=0.20 -> 0.10*0.90 + 0.90*0.20 = 0.27
    assert tracker.predict_correct() == pytest.approx(0.27)


def test_correct_answer_raises_mastery():
    tracker = SkillTracker()
    before = tracker.p_learned
    after = tracker.update(True)
    assert after > before


def test_incorrect_answer_lowers_posterior_before_learning():
    # With a tiny learning rate, a wrong answer must lower P(L).
    tracker = SkillTracker(BKTParams(p_init=0.5, p_learn=0.01))
    after = tracker.update(False)
    assert after < 0.5


def test_correct_streak_reaches_mastery():
    tracker = SkillTracker()
    for _ in range(12):
        tracker.update(True)
    assert tracker.mastered
    assert tracker.p_learned <= 1.0


def test_incorrect_streak_never_reaches_mastery():
    tracker = SkillTracker()
    for _ in range(20):
        tracker.update(False)
    assert not tracker.mastered
    assert tracker.p_learned >= 0.0


def test_attempts_and_correct_are_counted():
    tracker = SkillTracker()
    tracker.update(True)
    tracker.update(False)
    tracker.update(True)
    assert tracker.attempts == 3
    assert tracker.correct == 2


def test_prediction_rises_with_mastery():
    tracker = SkillTracker()
    low = tracker.predict_correct()
    for _ in range(10):
        tracker.update(True)
    assert tracker.predict_correct() > low
