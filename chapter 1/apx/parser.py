"""Parser: turns tokens into an AST. Full version arrives in Chapter 3.

For now it builds a tree of Node objects from indentation depth.
"""
from dataclasses import dataclass, field


@dataclass
class Node:
    kind: str
    args: list[str] = field(default_factory=list)
    children: list["Node"] = field(default_factory=list)
    line: int = 0


def parse(lines) -> Node:
    root = Node("Document")
    stack = [(-1, root)]
    for line in lines:
        if not line.words:
            continue
        kind, *args = line.words
        node = Node(kind, args, line=line.number)
        while stack[-1][0] >= line.indent:
            stack.pop()
        stack[-1][1].children.append(node)
        stack.append((line.indent, node))
    return root
