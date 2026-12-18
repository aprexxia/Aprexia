"""Code generator: walks the AST and writes HTML.

Chapter 1 only knows the Hello World elements: page, title, text.
"""
import html
from .parser import Node

TAGS = {"title": "h1", "text": "p"}


def _unquote(word: str) -> str:
    return word[1:-1] if len(word) >= 2 and word[0] == word[-1] == '"' else word


def _render(node: Node) -> str:
    if node.kind == "page":
        return "\n".join(_render(child) for child in node.children)
    if node.kind in TAGS:
        content = html.escape(_unquote(node.args[0])) if node.args else ""
        return f"<{TAGS[node.kind]}>{content}</{TAGS[node.kind]}>"
    raise ValueError(f"line {node.line}: unknown element '{node.kind}'")


def generate(doc: Node) -> str:
    pages = doc.children
    page = pages[0] if pages else Node("page")
    title = _unquote(page.args[0]) if page.args else "Aprexia"
    body = _render(page)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
</head>
<body>
  <main>
{body}
  </main>
</body>
</html>
"""
