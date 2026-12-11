"""Notes consistency and question-bank generation tests."""

from tutor.generator import BLANK, bank_stats, build_bank, grade_text, normalize
from tutor.notes import FACTS, SKILLS, facts_for_skill, validate_notes


def test_notes_are_consistent():
    assert validate_notes() == []


def test_every_skill_has_five_facts():
    for skill in SKILLS:
        assert len(facts_for_skill(skill)) == 5


def test_bank_has_three_questions_per_fact():
    bank = build_bank()
    assert len(bank) == 3 * len(FACTS)
    stats = bank_stats(bank)
    assert stats == {"mcq": len(FACTS), "fill_blank": len(FACTS), "short_answer": len(FACTS)}


def test_every_answer_is_verifiable_in_evidence():
    for question in build_bank():
        assert question.answer in question.evidence


def test_mcq_shape():
    for question in build_bank():
        if question.qtype != "mcq":
            continue
        assert len(question.options) == 4
        assert len(set(question.options)) == 4
        assert question.options.count(question.answer) == 1


def test_mcq_tempting_distractor_is_tagged():
    for question in build_bank():
        if question.qtype != "mcq":
            continue
        tagged = list(question.option_misconceptions)
        assert len(tagged) == 1
        assert tagged[0] in question.options
        assert tagged[0] != question.answer
        assert question.option_misconceptions[tagged[0]] == question.misconception


def test_fill_blank_blanks_the_answer():
    for question in build_bank():
        if question.qtype != "fill_blank":
            continue
        assert BLANK in question.prompt
        assert question.prompt.replace(BLANK, question.answer, 1) == question.evidence


def test_bank_is_deterministic():
    assert build_bank(seed=42) == build_bank(seed=42)


def test_bank_seed_changes_option_order_somewhere():
    bank_a = build_bank(seed=1)
    bank_b = build_bank(seed=2)
    assert any(a.options != b.options for a, b in zip(bank_a, bank_b) if a.options)


def test_normalize_strips_case_punctuation_and_articles():
    assert normalize("  The Giant Eye! ") == "giant eye"
    assert normalize("412   Days.") == "412 days"


def test_grade_text_accepts_case_and_article_variants():
    assert grade_text("the Giant Eye", "Giant Eye")
    assert grade_text("Pyra", "pyra")
    assert not grade_text("Pyra", "Verdia")
