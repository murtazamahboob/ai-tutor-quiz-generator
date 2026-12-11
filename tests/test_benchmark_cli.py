"""Benchmark and CLI smoke tests."""

import json

from tutor.benchmark import run_benchmark
from tutor.cli import main


def test_adaptive_beats_random_on_questions_to_mastery():
    result = run_benchmark(seed=7)
    assert result["adaptive_wins"]
    assert result["adaptive_questions_to_mastery"] < result["random_questions_to_mastery"]
    assert result["questions_saved"] > 0


def test_benchmark_is_deterministic():
    assert run_benchmark(seed=7) == run_benchmark(seed=7)


def test_cli_demo(capsys):
    assert main(["demo"]) == 0
    out = capsys.readouterr().out
    assert "all mastered: True" in out
    assert "MASTERED" in out


def test_cli_benchmark(capsys):
    assert main(["benchmark"]) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["adaptive_wins"] is True


def test_cli_questions(capsys):
    assert main(["questions", "--skill", "planets"]) == 0
    out = capsys.readouterr().out
    assert "15 questions" in out
    assert "evidence:" in out


def test_cli_report(capsys):
    assert main(["report"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert set(report) >= {"skills", "retention_estimate", "all_mastered"}
