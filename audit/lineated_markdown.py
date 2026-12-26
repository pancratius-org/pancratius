"""Read the canonical lineated wrappers emitted by the Markdown lowerer."""

from __future__ import annotations

import re
from collections.abc import Iterator

_WRAPPER_RE = re.compile(
    r'^(?P<quote>(?:> )*)[ ]{0,3}<div\b[^>]*\bclass=(?P<mark>["\'])'
    r'(?P<class>[^"\']*\blineated\b[^"\']*)(?P=mark)[^>]*>\n'
    r"(?P<body>.*?)^(?P=quote)[ ]{0,3}</div>[ \t]*$",
    re.M | re.S,
)


def lineated_wrappers(text: str) -> Iterator[tuple[str, int, list[str]]]:
    """Yield the class, first body line number, and lines inside each wrapper."""
    for match in _WRAPPER_RE.finditer(text):
        prefix = match.group("quote")
        quote_separator = prefix.rstrip(" ")
        lines = [
            "" if line == quote_separator else line.removeprefix(prefix)
            for line in match.group("body").splitlines()
        ]
        yield match.group("class"), text.count("\n", 0, match.start("body")) + 1, lines
