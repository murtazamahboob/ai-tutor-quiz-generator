"""Tutor session engine and simulated learner tests."""

from tutor.generator import build_bank
from tutor.notes import SKILLS
from tutor.tutor import SimulatedLearner, Tutor, run_session


def _mcq_with_misconception(tutor: Tutor, name: str):
    for question in tutor.bank:
        if question.qtype == "mcq" and question.misconception == name:
            return question
    raise AssertionError(f"no mcq with misconception {name}")


def test_correct_answer_updates_tracker_and_card():
    tutor = Tutor()
    question = tutor.next_question()
    feedback = tutor.answer(question, question.answer)
    assert feedback.correct
    tracker = tutor.trackers[question.skill]
    assert tracker.attempts == 1
    assert tracker.correct == 1
    assert tutor.cards[question.skill].due_day == 1


def test_tempting_wrong_answer_names_misconception():
    tutor = Tutor()
    question = _mcq_with_misconception(tutor, "earth_year_assumed")
    tempting = next(iter(question.option_misconceptions))
    feedback = tutor.answer(question, tempting)
    assert not feedback.correct
    assert feedback.misconception == "earth_year_assumed"
    assert "412" in feedback.explanation
    assert tutor.misconceptions.active()[0].name == "earth_year_assumed"


def test_other_wrong_option_has_no_misconception():
    tutor = Tutor()
    question = _mcq_with_misconception(tutor, "earth_year_assumed")
    tempting = next(iter(question.option_misconceptions))
    other = next(o for o in question.options if o not in {question.answer, tempting})
    feedback = tutor.answer(question, other)
    assert not feedback.correct
    assert feedback.misconception == ""


def test_next_question_targets_unmastered_skills():
    tutor = Tutor()
    for _ in range(15):
        tutor.trackers["planets"].update(True)
    assert tutor.trackers["planets"].mastered
    for _ in range(10):
        question = tutor.next_question()
        assert question.skill != "planets"
        tutor.answer(question, question.answer)


def test_next_question_is_none_when_all_mastered():
    tutor = Tutor()
    for skill in SKILLS:
        for _ in range(15):
            tutor.trackers[skill].update(True)
    assert tutor.all_mastered()
    assert tutor.next_question() is None


def test_least_recently_asked_question_first():
    tutor = Tutor()
    first = tutor.next_question()
    tutor.answer(first, first.answer)
    # Same skill may be picked again, but not the same question immediately
    # unless it is the only one left unasked in that skill.
    second = tutor.next_question()
    if second.skill == first.skill:
        assert second.qid != first.qid


def test_simulated_session_reaches_mastery_and_clears_misconceptions():
    tutor = Tutor()
    learner = SimulatedLearner()
    asked = run_session(tutor, learner)
    report = tutor.report()
    assert report["all_mastered"]
    assert asked > 0
    assert report["active_misconceptions"] == []
    assert "earth_year_assumed" in report["cleared_misconceptions"]


def test_session_is_deterministic():
    def run() -> dict:
        tutor = Tutor()
        learner = SimulatedLearner()
        run_session(tutor, learner)
        return tutor.report()

    assert run() == run()


def test_report_shape():
    tutor = Tutor()
    report = tutor.report()
    assert set(report["skills"]) == set(SKILLS)
    assert 0.0 <= report["retention_estimate"] <= 1.0
    assert report["all_mastered"] is False


def test_simulated_learner_picks_tempting_option_for_held_misconception():
    bank = build_bank()
    question = next(
        q for q in bank if q.qtype == "mcq" and q.misconception == "home_planet_first"
    )
    learner = SimulatedLearner(misconceptions=("home_planet_first",))
    learner.true_knowledge[question.skill] = 0.0
    tempting = next(iter(question.option_misconceptions))
    assert learner.respond(question) == tempting
