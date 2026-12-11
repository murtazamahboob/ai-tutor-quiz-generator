"""Named-misconception tracking.

When a learner picks the tempting distractor on a multiple-choice
question, the wrong answer is mapped to a named misconception (for
example ``earth_year_assumed``) with a targeted explanation taken from
the notes. A misconception is *active* until the learner answers that
skill correctly ``CLEAR_AFTER`` times, at which point it is marked
cleared. The log keeps counts so the progress report can show which
misconceptions are still active and which have cleared.
"""

from __future__ import annotations

from dataclasses import dataclass, field

CLEAR_AFTER = 2


@dataclass
class MisconceptionRecord:
    name: str
    skill: str
    explanation: str
    times_seen: int = 0
    correct_since: int = 0
    cleared: bool = False


@dataclass
class MisconceptionLog:
    records: dict[str, MisconceptionRecord] = field(default_factory=dict)

    def record_wrong(self, name: str, skill: str, explanation: str) -> MisconceptionRecord:
        record = self.records.get(name)
        if record is None:
            record = MisconceptionRecord(name=name, skill=skill, explanation=explanation)
            self.records[name] = record
        record.times_seen += 1
        record.correct_since = 0
        record.cleared = False
        return record

    def record_correct(self, skill: str) -> list[str]:
        """Count a correct answer toward clearing that skill's misconceptions.

        Returns the names of misconceptions cleared by this answer.
        """
        newly_cleared: list[str] = []
        for record in self.records.values():
            if record.skill == skill and not record.cleared:
                record.correct_since += 1
                if record.correct_since >= CLEAR_AFTER:
                    record.cleared = True
                    newly_cleared.append(record.name)
        return newly_cleared

    def active(self) -> list[MisconceptionRecord]:
        return [r for r in self.records.values() if not r.cleared]

    def cleared_names(self) -> list[str]:
        return sorted(r.name for r in self.records.values() if r.cleared)
