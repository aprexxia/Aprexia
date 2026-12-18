<div align="center">

<img src="assets/aprexia-icon.svg" width="120" alt="Aprexia logo">

# Aprexia

**Design interfaces in a few readable lines. Compile them to clean HTML.**

![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-chapter%201-8B5CF6)
![License](https://img.shields.io/badge/license-MIT-22C55E)
![Version](https://img.shields.io/badge/version-0.1.0-0EA5E9)

`.apx` files · the `apx` CLI · by [Hemanth Yadav](https://github.com/)

</div>

---

## Why Aprexia?

Building a simple screen in HTML means wrapping everything in tags, nesting `<div>`s, and repeating class names. Aprexia cuts that down to what you actually mean.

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

No closing tags. No boilerplate. Just the content and its structure.

---

## ⚡ Quick start

**1. Install**

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac / Linux
pip install -e .
apx --version
```

**2. Write a page**: save this as `hello.apx`

```
page "Hello"
  title "Hello, Aprexia"
  text "Your first screen, compiled."
```

**3. Build it**

```bash
apx build hello.apx           # writes dist/hello.html
```

Open `dist/hello.html` in your browser. That's it.

---

## 🧭 Commands

| Command | What it does |
|---|---|
| `apx build <file.apx>` | Compile one file into `dist/`, no setup needed |
| `apx build` | Compile the project in the current folder |
| `apx init <name>` | Create a full project with `src/`, `dist/`, and `apx.config` |
| `apx dev` | Live rebuild on save *(coming soon)* |
| `apx --version` | Show the installed version |

---

## 🧩 Keywords

| Keyword | Becomes | Status |
|---|---|---|
| `page` | `<main>` | ✅ Chapter 1 |
| `title` | `<h1>` | ✅ Chapter 1 |
| `text` | `<p>` | ✅ Chapter 1 |
| `row`, `col`, `center`, `grid`, `card` | layout | 🔜 Chapter 4 |
| `pad`, `gap`, `radius`, `shadow` | styling | 🔜 Chapters 5–7 |
| `button`, `image`, `label`, `icon` | components | 🔜 Chapter 8 |
| `on click`, `toggle`, `show`, `hide` | interactions | 🔜 Chapters 9–10 |
| `component`, `phone`, `tablet`, `desktop` | reuse & responsive | 🔜 Chapters 11–12 |
| `modal`, `nav` | app patterns | 🔜 Chapter 13 |

---

## 🗺️ Roadmap

- [x] **Chapter 1**: Toolchain, CLI, and Hello World
- [ ] **Chapter 2**: Lexer
- [ ] **Chapter 3**: Parser and AST
- [ ] **Chapter 4**: Layout primitives
- [ ] **Chapters 5–7**: Styling, design tokens, typography
- [ ] **Chapters 8–10**: Components, states, and events
- [ ] **Chapters 11–13**: Reuse, responsiveness, and app patterns
- [ ] **Chapter 14**: Build optimization and v0.1 release

---

## 🏗️ Project structure

```
mysite/
├── apx.config       # project settings
├── src/
│   └── index.apx    # your source
└── dist/            # generated HTML
```

---

<div align="center">

Built one chapter at a time · **Hemanth Yadav**

</div>
