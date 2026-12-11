"""Demo: a simulated learner studies Verdian Astronomy with the tutor.

Run from the project root after installing (``pip install -e .``) or with
``PYTHONPATH=src python examples/demo.py``. Fully offline and
deterministic: the same seed always produces the same session.
"""

from tutor import SimulatedLearner, Tutor, run_session


def main() -> None:
    tutor = Tutor()
    learner = SimulatedLearner()
    print("Simulated learner 'Mira' starts with misconceptions:")
    print(f"  {sorted(learner.held_misconceptions)}")
    asked = run_session(tutor, learner)
    report = tutor.report()
    print(f"\nAfter {asked} questions over {report['day']} study days:")
    for skill, info in report["skills"].items():
        mark = "MASTERED" if info["mastered"] else "learning"
        print(
            f"  {skill:<12} mastery {info['mastery']:.3f} [{mark}] "
            f"({info['correct']}/{info['attempts']} correct)"
        )
    print(f"  active misconceptions: {report['active_misconceptions'] or 'none'}")
    print(f"  cleared misconceptions: {report['cleared_misconceptions'] or 'none'}")
    print(f"  retention estimate: {report['retention_estimate']:.3f}")
    print(f"  all mastered: {report['all_mastered']}")


if __name__ == "__main__":
    main()
