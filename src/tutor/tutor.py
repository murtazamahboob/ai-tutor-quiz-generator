"""Adaptive tutoring session engine and a simulated learner.

The :class:`Tutor` combines the three models in this project:

- Bayesian Knowledge Tracing estimates mastery per skill;
- SM-2 schedule cards decide which skills are due for review;
- the misconception log names *why* a wrong answer was wrong.

Question selection is adaptive: among skills that are due and not yet
mastered, the tutor picks the skill whose predicted success probability
is closest to ``TARGET_SUCCESS`` (0.70) -- hard enough to learn from,
easy enough to stay motivated -- and then asks that skill's
least-recently-asked question.

The :class:`SimulatedLearner` is a deterministic stand-in for a real
student, used by the demo and benchmark: it has a true knowledge level
per skill, learns a little from every question, and holds named
misconceptions that make it pick the tempting distractor until the
tutor's explanations clear them.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from .bkt import SkillTracker
from .generator import Question, build_bank, grade_text
from .misconceptions import MisconceptionLog
from .notes import SKILLS
from .scheduler import ScheduleCard, grade_for

TARGET_SUCCESS = 0.70


@dataclass(frozen=True)
class Feedback:
    correct: bool
    expected: str
    evidence: str
    misconception: str = ""
    explanation: str = ""
    cleared: tuple[str, ...] = ()


class Tutor:
    def __init__(self, bank: tuple[Question, ...] | None = None, seed: int = 42) -> None:
        self.bank = bank if bank is not None else build_bank(seed=seed)
        self.trackers = {skill: SkillTracker() for skill in SKILLS}
        self.cards = {skill: ScheduleCard(skill=skill) for skill in SKILLS}
        self.misconceptions = MisconceptionLog()
        self.day = 0
        self._asked: dict[str, int] = {}
        self._by_skill: dict[str, list[Question]] = {skill: [] for skill in SKILLS}
        for question in self.bank:
            self._by_skill[question.skill].append(question)

    # -- selection ---------------------------------------------------------
    def _candidate_skills(self) -> list[str]:
        due = [
            skill
            for skill in SKILLS
            if not self.trackers[skill].mastered and self.cards[skill].is_due(self.day)
        ]
        if due:
            return due
        # Nothing due today: fall back to any unmastered skill so a session
        # can always continue.
        return [skill for skill in SKILLS if not self.trackers[skill].mastered]

    def next_question(self) -> Question | None:
        """Pick the next question, or None when every skill is mastered."""
        candidates = self._candidate_skills()
        if not candidates:
            return None
        skill = min(
            candidates,
            key=lambda s: abs(self.trackers[s].predict_correct() - TARGET_SUCCESS),
        )
        questions = self._by_skill[skill]
        question = min(questions, key=lambda q: self._asked.get(q.qid, 0))
        return question

    # -- grading -----------------------------------------------------------
    def answer(self, question: Question, response: str) -> Feedback:
        """Grade one answer and update BKT, the schedule and misconceptions."""
        self._asked[question.qid] = self._asked.get(question.qid, 0) + 1
        correct = grade_text(question.answer, response)
        tracker = self.trackers[question.skill]
        tracker.update(correct)
        self.cards[question.skill].review(grade_for(correct), self.day)

        misconception = ""
        explanation = ""
        cleared: tuple[str, ...] = ()
        if correct:
            cleared = tuple(self.misconceptions.record_correct(question.skill))
        else:
            name = question.option_misconceptions.get(response.strip())
            if name is None and question.qtype != "mcq":
                name = question.misconception
            if name:
                self.misconceptions.record_wrong(name, question.skill, question.explanation)
                misconception = name
                explanation = question.explanation
        return Feedback(
            correct=correct,
            expected=question.answer,
            evidence=question.evidence,
            misconception=misconception,
            explanation=explanation,
            cleared=cleared,
        )

    def advance_day(self, days: int = 1) -> None:
        self.day += days

    # -- reporting ---------------------------------------------------------
    def all_mastered(self) -> bool:
        return all(t.mastered for t in self.trackers.values())

    def retention_estimate(self) -> float:
        """Mean predicted probability of a correct answer across skills."""
        return sum(t.predict_correct() for t in self.trackers.values()) / len(self.trackers)

    def report(self) -> dict:
        skills = {}
        for skill in SKILLS:
            tracker = self.trackers[skill]
            card = self.cards[skill]
            skills[skill] = {
                "mastery": round(tracker.p_learned, 3),
                "mastered": tracker.mastered,
                "attempts": tracker.attempts,
                "correct": tracker.correct,
                "next_due_day": card.due_day,
                "interval_days": card.interval_days,
            }
        return {
            "day": self.day,
            "skills": skills,
            "active_misconceptions": sorted(r.name for r in self.misconceptions.active()),
            "cleared_misconceptions": self.misconceptions.cleared_names(),
            "retention_estimate": round(self.retention_estimate(), 3),
            "all_mastered": self.all_mastered(),
        }


class SimulatedLearner:
    """A deterministic simulated student with known misconceptions."""

    def __init__(
        self,
        seed: int = 7,
        misconceptions: tuple[str, ...] = ("earth_year_assumed", "home_planet_first"),
        learn_rate: float = 0.15,
    ) -> None:
        self.rng = random.Random(seed)
        self.true_knowledge = {skill: 0.05 for skill in SKILLS}
        self.held_misconceptions = set(misconceptions)
        self.learn_rate = learn_rate

    def respond(self, question: Question) -> str:
        """Produce an answer string for one question."""
        knows = self.rng.random() < self.true_knowledge[question.skill]
        # Learn a little from every practice opportunity, right or wrong.
        self.true_knowledge[question.skill] += (
            1.0 - self.true_knowledge[question.skill]
        ) * self.learn_rate
        if knows:
            return question.answer
        if question.qtype == "mcq":
            for option, name in question.option_misconceptions.items():
                if name in self.held_misconceptions:
                    return option
            wrong = [o for o in question.options if o != question.answer]
            return self.rng.choice(wrong)
        return "I don't know"

    def hear_explanation(self, misconception: str) -> None:
        """A targeted explanation clears the misconception it addresses."""
        self.held_misconceptions.discard(misconception)


def run_session(
    tutor: Tutor,
    learner: SimulatedLearner,
    max_questions: int = 200,
    questions_per_day: int = 10,
) -> int:
    """Run a simulated study session; return the number of questions asked."""
    asked = 0
    while asked < max_questions and not tutor.all_mastered():
        question = tutor.next_question()
        if question is None:
            break
        feedback = tutor.answer(question, learner.respond(question))
        if feedback.misconception:
            learner.hear_explanation(feedback.misconception)
        asked += 1
        if asked % questions_per_day == 0:
            tutor.advance_day(1)
    return asked
