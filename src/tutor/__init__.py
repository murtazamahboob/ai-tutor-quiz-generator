"""AI Tutor & Quiz Generator.

Turns bundled study notes into an adaptive quiz: rule-based question
generation with source-line evidence, Bayesian Knowledge Tracing for
per-skill mastery, SM-2 spaced repetition, named-misconception
detection, and a deterministic simulated-learner benchmark. Standard
library only, fully offline.
"""

from .bkt import BKTParams, SkillTracker
from .generator import Question, build_bank, grade_text
from .notes import FACTS, SKILLS, validate_notes
from .scheduler import ScheduleCard
from .tutor import Feedback, SimulatedLearner, Tutor, run_session

__all__ = [
    "BKTParams",
    "FACTS",
    "Feedback",
    "Question",
    "SKILLS",
    "ScheduleCard",
    "SimulatedLearner",
    "SkillTracker",
    "Tutor",
    "build_bank",
    "grade_text",
    "run_session",
    "validate_notes",
]

__version__ = "1.0.0"
