"""Command-line interface for the AI Tutor & Quiz Generator.

Commands:
    tutor demo        Run the simulated-learner demo and print the report.
    tutor benchmark   Adaptive vs random questions-to-mastery.
    tutor questions   List the generated question bank with evidence.
    tutor quiz        Interactive quiz in the terminal.
    tutor report      Print the progress report after a scripted session.
"""

from __future__ import annotations

import argparse
import json
import sys

from .benchmark import run_benchmark
from .generator import build_bank
from .notes import SKILLS, validate_notes
from .tutor import SimulatedLearner, Tutor, run_session


def _print_report(report: dict) -> None:
    print(f"Day {report['day']}  retention estimate: {report['retention_estimate']:.3f}")
    for skill, info in report["skills"].items():
        mark = "MASTERED" if info["mastered"] else "learning"
        print(
            f"  {skill:<12} mastery {info['mastery']:.3f} [{mark}] "
            f"attempts {info['attempts']} correct {info['correct']} "
            f"next due day {info['next_due_day']}"
        )
    print(f"  active misconceptions: {report['active_misconceptions'] or 'none'}")
    print(f"  cleared misconceptions: {report['cleared_misconceptions'] or 'none'}")
    print(f"  all mastered: {report['all_mastered']}")


def cmd_demo(_args: argparse.Namespace) -> int:
    problems = validate_notes()
    if problems:  # pragma: no cover - notes are validated by tests
        print("Notes problems:", problems)
        return 1
    tutor = Tutor()
    learner = SimulatedLearner()
    print("Before the session:")
    _print_report(tutor.report())
    asked = run_session(tutor, learner)
    print(f"\nSimulated learner answered {asked} questions.")
    print("After the session:")
    _print_report(tutor.report())
    return 0


def cmd_benchmark(_args: argparse.Namespace) -> int:
    result = run_benchmark()
    print(json.dumps(result, indent=2))
    return 0


def cmd_questions(args: argparse.Namespace) -> int:
    bank = build_bank()
    shown = 0
    for question in bank:
        if args.skill and question.skill != args.skill:
            continue
        print(f"[{question.qid}] ({question.qtype}) {question.prompt}")
        if question.options:
            for option in question.options:
                print(f"    - {option}")
        print(f"    answer: {question.answer}")
        print(f"    evidence: {question.evidence}")
        shown += 1
    print(f"{shown} questions")
    return 0


def cmd_report(_args: argparse.Namespace) -> int:
    tutor = Tutor()
    learner = SimulatedLearner()
    run_session(tutor, learner, max_questions=60)
    print(json.dumps(tutor.report(), indent=2))
    return 0


def cmd_quiz(_args: argparse.Namespace) -> int:
    tutor = Tutor()
    print("Verdian Astronomy quiz. Type 'quit' to stop.\n")
    while True:
        question = tutor.next_question()
        if question is None:
            print("Every skill mastered. Well done!")
            break
        print(f"[{question.skill}] {question.prompt}")
        if question.options:
            for number, option in enumerate(question.options, start=1):
                print(f"  {number}. {option}")
        try:
            raw = input("> ").strip()
        except EOFError:
            print()
            break
        if raw.lower() in {"quit", "exit"}:
            break
        response = raw
        if question.options and raw.isdigit():
            index = int(raw) - 1
            if 0 <= index < len(question.options):
                response = question.options[index]
        feedback = tutor.answer(question, response)
        if feedback.correct:
            print("Correct!")
        else:
            print(f"Not quite -- the answer is: {feedback.expected}")
            print(f"From the notes: {feedback.evidence}")
            if feedback.explanation:
                print(f"Why: {feedback.explanation}")
        if feedback.cleared:
            print(f"Misconception cleared: {', '.join(feedback.cleared)}")
        print()
    _print_report(tutor.report())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tutor",
        description="AI Tutor & Quiz Generator: adaptive quizzes with Bayesian "
        "Knowledge Tracing, SM-2 spaced repetition and misconception detection.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("demo", help="run the simulated-learner demo").set_defaults(
        func=cmd_demo
    )
    subparsers.add_parser("benchmark", help="adaptive vs random benchmark").set_defaults(
        func=cmd_benchmark
    )
    questions = subparsers.add_parser("questions", help="list the question bank")
    questions.add_argument("--skill", choices=SKILLS, help="only show one skill")
    questions.set_defaults(func=cmd_questions)
    subparsers.add_parser("quiz", help="interactive terminal quiz").set_defaults(
        func=cmd_quiz
    )
    subparsers.add_parser("report", help="progress report after a scripted session").set_defaults(
        func=cmd_report
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
