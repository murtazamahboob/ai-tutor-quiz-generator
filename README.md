# AI Tutor & Quiz Generator — Adaptive Quizzes with Bayesian Knowledge Tracing, SM-2 Spaced Repetition and Misconception Detection

An offline AI tutor built from scratch in pure Python (standard library only, no LLM, no API key): it turns study notes into a quiz bank, tracks per-skill mastery with **Bayesian Knowledge Tracing**, schedules reviews with **SM-2 spaced repetition**, detects **named misconceptions** from wrong answers, and adaptively picks the next question to target a 70% chance of success. Every generated question carries its source sentence as evidence, so every answer key is verifiable against the notes.

The bundled course is *Astronomy of the Verdian System* — a completely fictional planetary system (6 skills, 30 facts). Because the facts are invented, the project makes no real-world claims, and a test proves that every answer appears verbatim in its source sentence.

## Features

- **Quiz generation from notes** — 3 question types per fact (90 questions): multiple choice with 4 options, fill-in-the-blank (the source sentence with the answer blanked), and short answer graded by normalised matching (case, punctuation and leading articles ignored).
- **Bayesian Knowledge Tracing from scratch** — per-skill P(L) with classic P(L0)/P(T)/P(G)/P(S) parameters, Bayes-rule posterior after every answer, learning transition, and predicted P(correct) = P(L)·(1−P(S)) + (1−P(L))·P(G). Mastery at P(L) ≥ 0.95.
- **SM-2 spaced repetition** — per-skill schedule cards: ease factor (bounded 1.3–2.8), intervals 1 day → 6 days → × ease factor, lapses reset the card. Time runs on a simple integer day clock, so everything stays deterministic.
- **Named-misconception detection** — each fact's most tempting wrong answer is tagged with a misconception (e.g. `earth_year_assumed`: "365 days is Earth's year; a Verdian year lasts 412 days"). Picking it records the misconception with a targeted explanation; it clears after 2 correct answers on that skill.
- **Adaptive selection** — among due, unmastered skills, the tutor asks the skill whose predicted success is closest to 70%, least-recently-asked question first.
- **Simulated learner + benchmark** — a deterministic simulated student with known misconceptions studies with the tutor; the benchmark compares adaptive selection against random question order on questions-to-mastery.
- **Progress report** — mastery per skill, attempts/correct, next due day, active vs cleared misconceptions, and a retention estimate (mean predicted P(correct)).

## Example output

```text
$ tutor demo
Simulated learner 'Mira' starts with misconceptions:
  ['earth_year_assumed', 'home_planet_first']

After 58 questions over 5 study days:
  planets      mastery 0.972 [MASTERED] (4/11 correct)
  moons        mastery 0.984 [MASTERED] (5/10 correct)
  stars        mastery 0.986 [MASTERED] (5/7 correct)
  orbits       mastery 0.984 [MASTERED] (4/11 correct)
  telescopes   mastery 0.974 [MASTERED] (3/8 correct)
  missions     mastery 0.976 [MASTERED] (4/11 correct)
  active misconceptions: none
  cleared misconceptions: [15 named misconceptions cleared]
  retention estimate: 0.885
  all mastered: True

$ tutor benchmark
{
  "seed": 7,
  "adaptive_questions_to_mastery": 58,
  "random_questions_to_mastery": 101,
  "adaptive_wins": true,
  "questions_saved": 43
}
```

Adaptive selection reaches full BKT mastery in **58 questions vs 101 for random order** (43 saved), with the same simulated learner, seed and question bank.

## Installation

```bash
git clone https://github.com/murtazamahboob/ai-tutor-quiz-generator.git
cd ai-tutor-quiz-generator
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

Runtime dependencies: none (Python ≥ 3.10 standard library). `requirements.txt` pins `pytest==9.2.0` for the test suite only.

## Usage

```bash
tutor demo                      # simulated-learner demo + progress report
tutor benchmark                 # adaptive vs random questions-to-mastery
tutor questions --skill orbits  # list the generated bank with evidence
tutor quiz                      # interactive quiz in the terminal
tutor report                    # JSON progress report after a scripted session
python -m tutor demo            # same CLI without installing the script
python examples/demo.py         # demo script (needs PYTHONPATH=src if not installed)
```

## How it works

1. **Notes** (`notes.py`) — 30 fictional facts across 6 skills (planets, moons, stars, orbits, telescopes, missions). Each fact has a question, an answer, the source sentence containing the answer verbatim, a tempting wrong answer, and its named misconception + explanation. `validate_notes()` checks all of this.
2. **Generation** (`generator.py`) — builds the 90-question bank deterministically (seeded option shuffle). MCQ distractors: the tempting answer plus two answers from other facts in the same skill.
3. **Mastery** (`bkt.py`) — Bayesian Knowledge Tracing per skill; see the module docstring for the equations.
4. **Scheduling** (`scheduler.py`) — SM-2 cards per skill; correct → grade 4, incorrect → grade 1.
5. **Tutoring** (`tutor.py`) — adaptive selection, grading, misconception logging, progress report, plus the simulated learner used by the demo and benchmark.
6. **Benchmark** (`benchmark.py`) — adaptive vs random order, questions-to-mastery, capped at 400.

## Tests

```bash
pip install -r requirements.txt
python -m pytest -q   # 46 tests
```

Coverage includes: every answer verifiable in its evidence sentence, MCQ shape (4 distinct options, exactly one correct, tempting distractor tagged), fill-blank round-trip, BKT update direction and bounds, SM-2 intervals/ease bounds/lapse reset, misconception record/clear rules, adaptive selection skipping mastered skills, deterministic sessions, and the adaptive-beats-random benchmark.

## Honest limitations

- Generation is **rule-based over the bundled notes**, not an LLM: questions follow the authored templates, and short-answer grading is normalised exact matching, not semantic grading.
- The simulated learner is a **toy model** (per-skill true-knowledge probability + fixed learning rate). The benchmark shows the *selection strategy* helps within this simulation; it is not evidence about real students.
- BKT "mastery" (P(L) ≥ 0.95) is reached after only 3–5 correct answers per skill here because the learning transition compounds quickly — it is a model-confidence threshold, not proof of deep knowledge.
- All course content is fictional by design.

## Tech stack

Python 3.10+ standard library only (`dataclasses`, `random`, `re`, `argparse`, `json`). No network, no API keys, fully offline and deterministic.

## Project structure

```text
src/tutor/
  notes.py           fictional syllabus: 6 skills x 5 facts + validation
  generator.py       question bank: MCQ / fill-blank / short answer
  bkt.py             Bayesian Knowledge Tracing
  scheduler.py       SM-2 spaced repetition
  misconceptions.py  named-misconception log
  tutor.py           adaptive session engine + simulated learner
  benchmark.py       adaptive vs random questions-to-mastery
  cli.py             tutor demo | benchmark | questions | quiz | report
examples/demo.py     simulated-learner demo script
tests/               46 tests
```

## License

MIT — see [LICENSE](LICENSE).
