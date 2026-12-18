"""Lexer: turns .apx text into tokens. Full version arrives in Chapter 2.

For now it splits each line into indentation depth and a list of words.
"""
from dataclasses import dataclass


@dataclass
class Line:
    number: int
    indent: int
    words: list[str]


def tokenize(source: str, filename: str = "<input>") -> list[Line]:
    lines = []
    for number, raw in enumerate(source.splitlines(), start=1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        if indent % 2:
            raise SyntaxError(f"{filename}:{number}: indent must be a multiple of 2 spaces")
        lines.append(Line(number, indent // 2, _split_words(stripped)))
    return lines


def _split_words(text: str) -> list[str]:
    words, current, in_quote = [], "", False
    for ch in text:
        if ch == '"':
            in_quote = not in_quote
            current += ch
        elif ch == " " and not in_quote:
            if current:
                words.append(current)
                current = ""
        else:
            current += ch
    if current:
        words.append(current)
    return words
