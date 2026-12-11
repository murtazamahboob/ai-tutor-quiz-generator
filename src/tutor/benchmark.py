"""Benchmark: adaptive question selection vs random question order.

Both strategies teach the same simulated learner (same seed, same held
misconceptions, same learning rate) from the same question bank. The
metric is *questions-to-mastery*: how many questions until Bayesian
Knowledge Tracing reports every skill mastered, capped at
``MAX_QUESTIONS``. The adaptive tutor should need fewer questions
because it always practises the skill closest to the 70% success
target and respects the spaced-repetition schedule.
"""

from __future__ import annotations

import random

from .generator import build_bank
from .tutor import SimulatedLearner, Tutor, run_session

MAX_QUESTIONS = 400


def _run_adaptive(seed: int) -> int:
    tutor = Tutor(seed=seed)
    learner = SimulatedLearner(seed=seed)
    return run_session(tutor, learner, max_questions=MAX_QUESTIONS)


def _run_random(seed: int) -> int:
    tutor = Tutor(seed=seed)
    learner = SimulatedLearner(seed=seed)
    rng = random.Random(seed)
    bank = list(build_bank(seed=seed))
    asked = 0
    while asked < MAX_QUESTIONS and not tutor.all_mastered():
        question = rng.choice(bank)
        feedback = tutor.answer(question, learner.respond(question))
        if feedback.misconception:
            learner.hear_explanation(feedback.misconception)
        asked += 1
        if asked % 10 == 0:
            tutor.advance_day(1)
    return asked


def run_benchmark(seed: int = 7) -> dict:
    adaptive = _run_adaptive(seed)
    random_order = _run_random(seed)
    return {
        "seed": seed,
        "adaptive_questions_to_mastery": adaptive,
        "random_questions_to_mastery": random_order,
        "adaptive_wins": adaptive < random_order,
        "questions_saved": random_order - adaptive,
        "max_questions_cap": MAX_QUESTIONS,
    }
