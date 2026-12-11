"""Rule-based quiz generation from the bundled study notes.

Three question types are generated per fact, deterministically:

- ``mcq``: multiple choice with four options -- the correct answer, the
  fact's tempting distractor (tagged with its named misconception), and
  two further distractors drawn from other facts in the same skill.
- ``fill_blank``: the source sentence with the answer replaced by a blank.
- ``short_answer``: the fact's question, graded by normalised matching.

Every question carries its source sentence as evidence, so every answer
key is verifiable against the notes. Option order is shuffled with a
seeded RNG, so the same seed always produces the same bank.
"""

from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

from .notes import FACTS, Fact

QUESTION_TYPES = ("mcq", "fill_blank", "short_answer")
BLANK = "_____"


@dataclass(frozen=True)
class Question:
    qid: str
    skill: str
    qtype: str
    prompt: str
    answer: str
    evidence: str
    options: tuple[str, ...] = ()
    # Maps a wrong option's text to the misconception it reveals.
    option_misconceptions: dict[str, str] = field(default_factory=dict)
    misconception: str = ""
    explanation: str = ""


def normalize(text: str) -> str:
    """Normalise an answer for grading: lowercase, collapse space, strip
    punctuation and a leading article."""
    cleaned = re.sub(r"[^a-z0-9 ]+", " ", text.lower())
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    for article in ("the ", "a ", "an "):
        if cleaned.startswith(article):
            cleaned = cleaned[len(article):]
            break
    return cleaned


def grade_text(expected: str, given: str) -> bool:
    """Grade a free-text answer against the expected answer."""
    return normalize(expected) == normalize(given)


def _distractors(fact: Fact, rng: random.Random) -> list[str]:
    """Pick two extra distractors from other facts in the same skill."""
    pool = [
        other.answer
        for other in FACTS
        if other.skill == fact.skill
        and other.answer != fact.answer
        and other.answer != fact.tempting
    ]
    pool = sorted(set(pool))
    rng.shuffle(pool)
    chosen = pool[:2]
    if len(chosen) < 2:  # pragma: no cover - notes validation prevents this
        raise ValueError(f"not enough distractors for skill {fact.skill!r}")
    return chosen


def build_bank(seed: int = 42) -> tuple[Question, ...]:
    """Build the full question bank (3 questions per fact)."""
    rng = random.Random(seed)
    questions: list[Question] = []
    for index, fact in enumerate(FACTS):
        base = f"q{index:02d}"
        options = [fact.answer, fact.tempting, *_distractors(fact, rng)]
        rng.shuffle(options)
        questions.append(
            Question(
                qid=f"{base}-mcq",
                skill=fact.skill,
                qtype="mcq",
                prompt=fact.question,
                answer=fact.answer,
                evidence=fact.sentence,
                options=tuple(options),
                option_misconceptions={fact.tempting: fact.misconception},
                misconception=fact.misconception,
                explanation=fact.explanation,
            )
        )
        questions.append(
            Question(
                qid=f"{base}-fill",
                skill=fact.skill,
                qtype="fill_blank",
                prompt=fact.sentence.replace(fact.answer, BLANK, 1),
                answer=fact.answer,
                evidence=fact.sentence,
                misconception=fact.misconception,
                explanation=fact.explanation,
            )
        )
        questions.append(
            Question(
                qid=f"{base}-short",
                skill=fact.skill,
                qtype="short_answer",
                prompt=fact.question,
                answer=fact.answer,
                evidence=fact.sentence,
                misconception=fact.misconception,
                explanation=fact.explanation,
            )
        )
    return tuple(questions)


def bank_stats(bank: tuple[Question, ...]) -> dict[str, int]:
    """Count questions per type."""
    stats = {qtype: 0 for qtype in QUESTION_TYPES}
    for question in bank:
        stats[question.qtype] += 1
    return stats
