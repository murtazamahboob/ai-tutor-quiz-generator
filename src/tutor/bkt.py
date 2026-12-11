"""Bayesian Knowledge Tracing (BKT), implemented from scratch.

BKT models each skill as a hidden binary state (learned / not learned) and
tracks the probability that the learner has learned it, P(L). Four classic
parameters per skill:

- ``p_init``  P(L0): probability the skill is already known at the start.
- ``p_learn`` P(T): probability of learning the skill after each practice
  opportunity.
- ``p_guess`` P(G): probability of answering correctly without knowing.
- ``p_slip``  P(S): probability of answering incorrectly despite knowing.

After each answer the posterior P(L | evidence) is computed with Bayes'
rule and then the learning transition is applied. The predicted chance of
a correct answer is ``P(L) * (1 - P(S)) + (1 - P(L)) * P(G)``.
"""

from __future__ import annotations

from dataclasses import dataclass

MASTERY_THRESHOLD = 0.95


@dataclass(frozen=True)
class BKTParams:
    p_init: float = 0.10
    p_learn: float = 0.15
    p_guess: float = 0.20
    p_slip: float = 0.10

    def __post_init__(self) -> None:
        for name in ("p_init", "p_learn", "p_guess", "p_slip"):
            value = getattr(self, name)
            if not 0.0 < value < 1.0:
                raise ValueError(f"{name} must be in (0, 1), got {value}")


class SkillTracker:
    """Tracks P(L) for a single skill across practice opportunities."""

    def __init__(self, params: BKTParams | None = None) -> None:
        self.params = params or BKTParams()
        self.p_learned = self.params.p_init
        self.attempts = 0
        self.correct = 0

    def predict_correct(self) -> float:
        """Predicted probability that the next answer is correct."""
        p = self.params
        return self.p_learned * (1.0 - p.p_slip) + (1.0 - self.p_learned) * p.p_guess

    def update(self, correct: bool) -> float:
        """Apply one observation; return the new P(L)."""
        p = self.params
        prior = self.p_learned
        if correct:
            numerator = prior * (1.0 - p.p_slip)
            denominator = numerator + (1.0 - prior) * p.p_guess
        else:
            numerator = prior * p.p_slip
            denominator = numerator + (1.0 - prior) * (1.0 - p.p_guess)
        posterior = numerator / denominator if denominator > 0 else prior
        # Learning transition: a chance to learn from the opportunity itself.
        self.p_learned = posterior + (1.0 - posterior) * p.p_learn
        self.p_learned = min(1.0, max(0.0, self.p_learned))
        self.attempts += 1
        if correct:
            self.correct += 1
        return self.p_learned

    @property
    def mastered(self) -> bool:
        return self.p_learned >= MASTERY_THRESHOLD
