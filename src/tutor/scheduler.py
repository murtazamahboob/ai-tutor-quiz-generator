"""SM-2-style spaced-repetition scheduling, from scratch.

Each skill gets a schedule card. After a review the learner's answer is
graded 0-5 (this project maps correct -> 4, incorrect -> 1). The classic
SM-2 rules then apply:

- ease factor starts at 2.5, is adjusted by grade, and never drops
  below 1.3;
- the first successful interval is 1 day, the second is 6 days, later
  intervals are ``round(previous_interval * ease_factor)``;
- a lapse (grade < 3) resets repetitions and the interval back to 1 day.

Time is tracked in whole days on a simple integer clock so the whole
system stays deterministic and offline.
"""

from __future__ import annotations

from dataclasses import dataclass

MIN_EASE = 1.3
MAX_EASE = 2.8
INITIAL_EASE = 2.5


def grade_for(correct: bool) -> int:
    """Map a binary answer to an SM-2 quality grade."""
    return 4 if correct else 1


@dataclass
class ScheduleCard:
    skill: str
    ease_factor: float = INITIAL_EASE
    interval_days: int = 0
    repetitions: int = 0
    due_day: int = 0
    lapses: int = 0

    def review(self, quality: int, today: int) -> None:
        """Record a review on day ``today`` with grade ``quality`` (0-5)."""
        if not 0 <= quality <= 5:
            raise ValueError(f"quality must be 0..5, got {quality}")
        if quality < 3:
            self.repetitions = 0
            self.interval_days = 1
            self.lapses += 1
        else:
            if self.repetitions == 0:
                self.interval_days = 1
            elif self.repetitions == 1:
                self.interval_days = 6
            else:
                self.interval_days = max(1, round(self.interval_days * self.ease_factor))
            self.repetitions += 1
        # SM-2 ease update, applied on every review.
        self.ease_factor += 0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)
        self.ease_factor = min(MAX_EASE, max(MIN_EASE, self.ease_factor))
        self.due_day = today + self.interval_days

    def is_due(self, today: int) -> bool:
        return today >= self.due_day
