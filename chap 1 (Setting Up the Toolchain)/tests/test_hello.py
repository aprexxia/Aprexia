from apx.lexer import tokenize
from apx.parser import parse
from apx.codegen import generate

SAMPLE = '''page "Hello"
  title "Hello, Aprexia"
  text "Your first screen, compiled."
'''

def test_hello_world_compiles():
    out = generate(parse(tokenize(SAMPLE)))
    assert "<h1>Hello, Aprexia</h1>" in out
    assert "<p>Your first screen, compiled.</p>" in out
    assert "<title>Hello</title>" in out
