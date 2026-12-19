<div align="center">

<img src="chap 1 (Setting Up the Toolchain)/assets/aprexia-banner.svg" width="100%" alt="Aprexia banner">

### Design interfaces in a few readable lines. Compile them to clean HTML.

<p>
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/status-chapter%201-8B5CF6" alt="Status: Chapter 1">
  <img src="https://img.shields.io/badge/license-MIT-22C55E" alt="MIT License">
  <img src="https://img.shields.io/badge/version-0.1.0-0EA5E9" alt="Version 0.1.0">
</p>

**[Why](#-why-aprexia) · [Install](#-install) · [Usage](#-usage) · [Commands](#-commands) · [Keywords](#-keywords) · [Troubleshooting](#-troubleshooting) · [Roadmap](#-roadmap)**

<sub>`.apx` files · the `apx` CLI · by **Alluri Hemanth Yadav**</sub>

</div>

---

## ✦ Why Aprexia?

Building even a simple screen in HTML means wrapping content in tags, nesting `<div>`s, and repeating class names. Aprexia keeps only what you mean.

<table>
<tr>
<td width="50%" valign="top">

**🌐 HTML**

```html
<main>
  <h1>Hello, Aprexia</h1>
  <p>Your first screen, compiled.</p>
</main>
```

</td>
<td width="50%" valign="top">

**✨ Aprexia**

```
page "Hello"
  title "Hello, Aprexia"
  text "Your first screen, compiled."
```

</td>
</tr>
</table>

### 🚀 Benefits

| | |
|:--|:--|
| ✍️ **Less to write** | No closing tags, no `<div>` soup, no boilerplate. |
| 👀 **Easy to read** | The structure of the screen is visible at a glance. |
| 🌍 **Plain output** | Standard HTML you can open anywhere, host anywhere, or extend by hand. |
| 🧰 **Small toolchain** | One command (`apx`) and one language. No bundler, no framework. |
| 🎓 **Built to be taught** | Each chapter adds a small, working piece you can follow. |

---

## 📋 Requirements

- 🐍 Python **3.10 or newer** (check with `python --version`)
- 💻 Windows, macOS, or Linux
- 📝 A text editor (VS Code recommended)

---

## 📦 Install

> Run these from inside the `chapter 1` folder.

<details open>
<summary><b>🪟 Windows (PowerShell)</b></summary>

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
apx --version
```

If PowerShell says scripts are disabled, run this once, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

</details>

<details>
<summary><b>🍎 macOS / 🐧 Linux</b></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
apx --version
```

</details>

`apx --version` should print `apx 0.1.0`.

> ⚠️ **Keep this folder in place.** `pip install -e .` links the `apx` command to it. If you move or delete the folder, reinstall from the new location.

<details>
<summary><b>▶️ Run without installing</b></summary>

```bash
python apx.py build hello.apx
```

</details>

---

## 🛠️ Usage

<details open>
<summary><b>1️⃣ Single file (no setup)</b></summary>

Put one `.apx` file in a folder and build it:

```bash
apx build hello.apx           # writes dist/hello.html next to it
```

Open `dist/hello.html` in a browser. The output folder is created for you.

If the folder holds one file named `index.apx`, you can run just:

```bash
apx build                     # builds index.apx into dist/index.html
```

</details>

<details>
<summary><b>2️⃣ Full project</b></summary>

```bash
apx init mysite               # creates src/, dist/, apx.config, and a starter page
cd mysite
apx build                     # compiles src/index.apx into dist/index.html
```

</details>

### 🔁 The edit loop

Aprexia doesn't rebuild on save yet. After every change:

1. 💾 Save the `.apx` file (**Ctrl+S**)
2. ⚙️ Run `apx build`
3. 🔄 Refresh the browser (**Ctrl+F5**)

```powershell
start dist\hello.html         # Windows
open dist/hello.html          # macOS
```

---

## 🧭 Commands

| Command | What it does |
|:--|:--|
| `apx build <file.apx>` | Compile one file into `dist/` next to it |
| `apx build` | Compile the project here, or a lone `index.apx` |
| `apx init <name>` | Create a full project folder |
| `apx dev` | Live rebuild on save *(coming in a later chapter)* |
| `apx --version` | Show the installed version |
| `apx --help` | Show the list of commands |

---

## 🧩 Keywords

Chapter 1 supports three keywords. The rest are planned.

| Keyword | Becomes | Status |
|:--|:--|:--|
| `page` | `<main>` | ✅ Chapter 1 |
| `title` | `<h1>` | ✅ Chapter 1 |
| `text` | `<p>` | ✅ Chapter 1 |
| `row`, `col`, `center`, `grid`, `card` | layout | 🔜 Chapter 4 |
| `pad`, `gap`, `radius`, `shadow` | styling | 🔜 Chapters 5–7 |
| `button`, `image`, `label`, `icon` | components | 🔜 Chapter 8 |
| `on click`, `toggle`, `show`, `hide` | interactions | 🔜 Chapters 9–10 |
| `component`, `phone`, `tablet`, `desktop` | reuse and responsive | 🔜 Chapters 11–12 |
| `modal`, `nav` | app patterns | 🔜 Chapter 13 |

> Indentation uses **2 spaces per level**. Any other indent size stops the build with an error.

---

## 🩹 Troubleshooting

<details>
<summary><b>Show common errors and fixes</b></summary>

| Problem | Fix |
|:--|:--|
| `apx : The term 'apx' is not recognized` | Activate the environment (`.venv\Scripts\Activate.ps1`), then try again. |
| `running scripts is disabled` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then activate again. |
| `file not found: hello.apx` | Run the command from the folder that contains the file. |
| `No such file or directory: 'src\index.apx'` | You're in a folder with no project. Use `apx build <file.apx>`, or run `apx init` first. |
| `unknown element 'button'` | That keyword isn't in Chapter 1 yet. Use `page`, `title`, or `text`. |
| Browser shows the old page | Run `apx build` again, then refresh with **Ctrl+F5**. |
| Saved file, but build shows old text | Make sure the editor tab has no unsaved dot, then build again. |
| Filename ends in `.apx.txt` | Windows hid the extension. Rename the file to end in `.apx`. |

</details>

---

## 🗂️ Project structure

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

## ✅ Tests

```bash
pip install pytest
python -m pytest tests
```

A passing run ends with `1 passed`.

---

## 🗺️ Roadmap

- [x] **Chapter 1:** toolchain, CLI, and Hello World
- [ ] **Chapter 2:** lexer
- [ ] **Chapter 3:** parser and AST
- [ ] **Chapter 4:** layout primitives
- [ ] **Chapters 5–7:** styling, design tokens, typography
- [ ] **Chapters 8–10:** components, states, and events
- [ ] **Chapters 11–13:** reuse, responsiveness, and app patterns
- [ ] **Chapter 14:** build optimization and v0.1 release

---

## 📄 License

MIT. See [LICENSE](LICENSE).

---

<div align="center">

**Built one chapter at a time · Alluri Hemanth Yadav**

<sub>⭐ If this project is useful, a star helps others find it.</sub>

</div>
