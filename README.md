<div align="center">

<img src="assets/aprexia-banner.svg" width="100%" alt="Aprexia banner">

**Design interfaces in a few readable lines. Compile them to clean HTML.**

![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-chapter%201-8B5CF6)
![License](https://img.shields.io/badge/license-MIT-22C55E)
![Version](https://img.shields.io/badge/version-0.1.0-0EA5E9)

`.apx` files · the `apx` CLI · by **Alluri Hemanth Yadav**

</div>

---

## Why Aprexia?

Building even a simple screen in HTML means wrapping content in tags, nesting `<div>`s, and repeating class names. Aprexia keeps only what you mean.

**HTML**
```html
<main>
  <h1>Hello, Aprexia</h1>
  <p>Your first screen, compiled.</p>
</main>
```

**Aprexia**
```
page "Hello"
  title "Hello, Aprexia"
  text "Your first screen, compiled."
```

### Benefits

- **Less to write.** No closing tags, no `<div>` soup, no boilerplate.
- **Easier to read.** The structure of the screen is visible at a glance, which helps when you come back to a file later.
- **Plain output.** The compiler produces standard HTML you can open in any browser, host anywhere, or extend by hand.
- **Small toolchain.** One command (`apx`) and one language. No bundler, no framework, no config files to learn before your first page.
- **Built to be taught.** Each chapter of the project adds a small, working piece, so the compiler is easy to follow from the inside.

---

## Requirements

- Python **3.10 or newer** (check with `python --version`)
- Windows, macOS, or Linux
- A text editor (VS Code recommended)

---

## Install

Run these from inside the `chapter 1` folder.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
apx --version
```

If PowerShell reports that scripts are disabled, run this once and try the activate line again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
apx --version
```

`apx --version` should print `apx 0.1.0`.

> **Keep this folder in place.** `pip install -e .` links the `apx` command to it. If you move or delete the folder, reinstall from the new location.

### Run without installing

If you'd rather not install, run the compiler directly from this folder:

```bash
python apx.py build hello.apx
```

---

## Usage

There are two ways to use Aprexia. Start with the first.

### 1. Single file (no setup)

Create a folder, put one `.apx` file in it, and build:

```bash
apx build hello.apx           # writes dist/hello.html next to it
```

Open `dist/hello.html` in a browser. The output folder is created for you.

If the folder contains a single file named `index.apx`, you can just run:

```bash
apx build                     # builds index.apx into dist/index.html
```

### 2. Full project

For a site with its own layout and settings:

```bash
apx init mysite               # creates src/, dist/, apx.config, and a starter page
cd mysite
apx build                     # compiles src/index.apx into dist/index.html
```

### The edit loop

Aprexia does not rebuild automatically yet. After every change:

1. Save the `.apx` file (**Ctrl+S**)
2. Run `apx build`
3. Refresh the browser (**Ctrl+F5**)

Opening the result from the terminal:

```powershell
start dist\hello.html         # Windows
open dist/hello.html          # macOS
```

---

## Commands

| Command | What it does |
|---|---|
| `apx build <file.apx>` | Compile one file into `dist/` next to it |
| `apx build` | Compile the project in this folder, or a lone `index.apx` |
| `apx init <name>` | Create a full project folder |
| `apx dev` | Live rebuild on save *(coming in a later chapter)* |
| `apx --version` | Show the installed version |
| `apx --help` | Show the list of commands |

---

## Keywords

Chapter 1 supports three keywords. Others are planned.

| Keyword | Becomes | Status |
|---|---|---|
| `page` | `<main>` | ✅ Chapter 1 |
| `title` | `<h1>` | ✅ Chapter 1 |
| `text` | `<p>` | ✅ Chapter 1 |
| `row`, `col`, `center`, `grid`, `card` | layout | 🔜 Chapter 4 |
| `pad`, `gap`, `radius`, `shadow` | styling | 🔜 Chapters 5–7 |
| `button`, `image`, `label`, `icon` | components | 🔜 Chapter 8 |
| `on click`, `toggle`, `show`, `hide` | interactions | 🔜 Chapters 9–10 |
| `component`, `phone`, `tablet`, `desktop` | reuse and responsive | 🔜 Chapters 11–12 |
| `modal`, `nav` | app patterns | 🔜 Chapter 13 |

Indentation uses **2 spaces per level**. Any other indent size stops the build with an error.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `apx : The term 'apx' is not recognized` | Activate the environment (`.venv\Scripts\Activate.ps1`), then try again. |
| `running scripts is disabled` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again. |
| `file not found: hello.apx` | Run the command from the folder that contains the file. |
| `No such file or directory: 'src\index.apx'` | You're in a folder with no project. Use `apx build <file.apx>`, or run `apx init` first. |
| `unknown element 'button'` | That keyword isn't in Chapter 1 yet. Use `page`, `title`, or `text`. |
| Browser shows the old page | Run `apx build` again, then refresh with **Ctrl+F5**. |
| Saved file, but build shows old text | Make sure the editor tab has no unsaved dot, then build again. |
| Filename ends in `.apx.txt` | Windows hid the extension. Rename the file to end in `.apx`. |

---

## Project structure

**Compiler (this folder)**

```
chapter 1/
├── apx/              # the compiler: lexer, parser, code generator, CLI
├── tests/            # automated tests
├── assets/           # logo and banner
├── apx.py            # run the compiler without installing
├── pyproject.toml    # package setup
├── LICENSE
└── README.md
```

**A project you build with it**

```
mysite/
├── apx.config        # project settings
├── src/
│   └── index.apx     # your source
└── dist/             # generated HTML
```

---

## Tests

Install pytest, then run the tests from this folder:

```bash
pip install pytest
python -m pytest tests
```

A passing run ends with `1 passed`.

---

## Roadmap

- [x] **Chapter 1:** toolchain, CLI, and Hello World
- [ ] **Chapter 2:** lexer
- [ ] **Chapter 3:** parser and AST
- [ ] **Chapter 4:** layout primitives
- [ ] **Chapters 5–7:** styling, design tokens, typography
- [ ] **Chapters 8–10:** components, states, and events
- [ ] **Chapters 11–13:** reuse, responsiveness, and app patterns
- [ ] **Chapter 14:** build optimization and v0.1 release

---

## License

MIT. See [LICENSE](LICENSE).

---

<div align="center">

Built one chapter at a time · **Alluri Hemanth Yadav**

</div>
