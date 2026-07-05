from requirement_linter import lint_text, Severity
from requirement_linter.rules import weak_word_rule, tbd_rule, missing_modal_rule


def rules_hit(text):
    return {i.rule for i in lint_text(text)}


def test_weak_word_detected():
    issues = list(weak_word_rule("The system shall be fast and user-friendly.", 1))
    rules = {i.snippet.lower() for i in issues}
    assert "fast" in rules
    assert "user-friendly" in rules


def test_tbd_is_error():
    issues = list(tbd_rule("The response time shall be TBD.", 3))
    assert len(issues) == 1
    assert issues[0].severity is Severity.ERROR
    assert issues[0].line == 3


def test_missing_modal_flagged():
    issues = list(missing_modal_rule("The system logs every transaction daily.", 1))
    assert any(i.rule == "missing-modal" for i in issues)


def test_good_requirement_has_modal():
    issues = list(missing_modal_rule("The system shall log every transaction daily.", 1))
    assert issues == []


def test_columns_and_lines_are_one_based():
    text = "Line one is fine.\nThe app must be quick."
    issues = lint_text(text)
    quick = [i for i in issues if i.snippet == "quick"]
    assert quick and quick[0].line == 2
    assert quick[0].column == text.splitlines()[1].index("quick") + 1


def test_headings_skipped_for_missing_modal():
    assert "missing-modal" not in rules_hit("# Section: Performance requirements")
