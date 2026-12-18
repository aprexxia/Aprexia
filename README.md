# Aprexia
Aprexia: a simpler UI language that compiles to HTML.

# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.

## CLI Commands

Quick reference for the `apx` command-line tool (Chapter 1).

| Command | What it does |
| --- | --- |
| `apx build test1.apx` | Compile one `.apx` file into `dist/test1.html`. No setup needed. Best for beginners. |
| `apx build` | Compile a full project (uses `apx.config`), or a lone `index.apx` in the current folder. |
| `apx init mysite` | Create a full project folder: `src/`, `dist/`, `apx.config`, and a starter `index.apx`. |
| `apx dev` | Watch and rebuild on save. Coming in a later chapter; currently only prints a message. |
| `apx --version` | Show the installed Aprexia version (`0.1.0`). |
| `apx --help` | Show the list of commands. |

## Beginner Workflow

| Step | Action | Command or detail |
| --- | --- | --- |
| 1 | Create a file | Make a file named `test1.apx` (or `index.apx`) and write your code in it. |
| 2 | Save | Press `Ctrl+S`. Unsaved edits are not built. |
| 3 | Build | Run: `apx build test1.apx` |
| 4 | View | Run: `start dist\test1.html` (or double-click it) |
| 5 | Repeat | After every edit: save, build, then refresh the browser (`Ctrl+F5`). |

> **Tip:** Only the `page`, `title`, and `text` keywords work so far. Other keywords show an error until later chapters.
