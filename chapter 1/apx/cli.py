"""The `apx` command: init, build, dev."""
import sys
from pathlib import Path

from . import __version__
from .lexer import tokenize
from .parser import parse
from .codegen import generate

CONFIG_TEMPLATE = 'name "{name}"\nentry "src/index.apx"\nout "dist"\n'
STARTER = '''page "Hello"
  title "Hello, Aprexia"
  text "Your first screen, compiled."
'''


def _read_config(root: Path) -> dict:
    config = {"entry": "src/index.apx", "out": "dist"}
    cfg = root / "apx.config"
    if cfg.exists():
        for line in cfg.read_text().splitlines():
            parts = line.split(None, 1)
            if len(parts) == 2:
                config[parts[0]] = parts[1].strip('"')
    return config


def _compile(source_path: Path, target: Path) -> None:
    html_out = generate(parse(tokenize(source_path.read_text(), str(source_path))))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html_out)
    print(f"apx: built {target}")


def build_file(source_path: Path) -> Path:
    """Single-file mode: compile one .apx file into dist/ next to it. No config needed."""
    if not source_path.exists():
        raise ValueError(f"file not found: {source_path}")
    target = source_path.parent / "dist" / (source_path.stem + ".html")
    _compile(source_path, target)
    return target


def init(name: str) -> None:
    root = Path(name)
    if root.exists() and any(root.iterdir()):
        sys.exit(f"apx: '{name}' already exists and is not empty")
    (root / "src").mkdir(parents=True, exist_ok=True)
    (root / "dist").mkdir(exist_ok=True)
    (root / "apx.config").write_text(CONFIG_TEMPLATE.format(name=name))
    (root / "src" / "index.apx").write_text(STARTER)
    print(f"apx: created project '{name}'")


def build(root: Path = Path(".")) -> Path:
    config = _read_config(root)
    target = root / config["out"] / "index.html"
    _compile(root / config["entry"], target)
    return target


def dev() -> None:
    print("apx dev: live rebuild arrives in a later chapter. Run `apx build` for now.")


USAGE = """usage: apx <command>

  build                 compile the project in this folder (src/ -> dist/)
  build <file.apx>      compile one file into dist/ next to it (no setup needed)
  init <name>           create a full project folder
  dev                   watch and rebuild (coming soon)
  --version             show version
"""


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args or args[0] in ("-h", "--help"):
        print(USAGE)
        return 0
    if args[0] == "--version":
        print(f"apx {__version__}")
        return 0
    command, rest = args[0], args[1:]
    try:
        if command == "init" and rest:
            init(rest[0])
        elif command == "build" and rest:
            build_file(Path(rest[0]))
        elif command == "build":
            # No file given: use the project config, or a lone index.apx in this folder.
            if not (Path("apx.config").exists()) and Path("index.apx").exists():
                build_file(Path("index.apx"))
            else:
                build()
        elif command == "dev":
            dev()
        else:
            print(USAGE)
            return 1
    except (SyntaxError, ValueError) as err:
        print(f"apx: error: {err}", file=sys.stderr)
        return 1
    return 0
