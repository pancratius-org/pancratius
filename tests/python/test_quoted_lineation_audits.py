from pathlib import Path

from audit.lineation_breaks import _check_lineated_wrappers
from audit.markdown_structure import _scan_lineated_wrappers


def test_audits_keep_a_quoted_wrapper_separate_from_the_following_chapter() -> None:
    text = (
        '> <div class="lineated">\n> \n> First line  \n'
        '> Last line\n> \n> </div>\n\n## Next chapter\n\n'
        '<div class="lineated">\n\nAnother line  \nAnother ending\n\n</div>\n'
    )
    failures: list[str] = []
    path = Path("book.md")

    assert _check_lineated_wrappers(path, text, failures) == 2
    _scan_lineated_wrappers(path, text, failures)

    assert failures == []


def test_audits_report_breaks_and_headings_inside_a_quoted_wrapper() -> None:
    text = (
        '> <div class="lineated verse">\n> \n> Missing break\n'
        '> ## Heading inside verse\n> \n> </div>\n'
    )
    failures: list[str] = []
    path = Path("book.md")

    assert _check_lineated_wrappers(path, text, failures) == 1
    _scan_lineated_wrappers(path, text, failures)

    assert failures == [
        "book.md:3: lineated verse wrapper line lost its two-space hard break: 'Missing break'",
        "book.md:4: lineated verse wrapper contains ATX heading syntax: '## Heading inside verse'",
    ]
