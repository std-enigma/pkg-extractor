# 🧩 Package Extractor

A simple command‑line utility for parsing **package list files** and generating a flattened, unique manifest of package names.  
Originally built for managing packages declaratively across multiple systems (Arch Linux, WSL, Windows) using Chezmoi, it now works as a standalone script.

---

## ✨ Overview

This tool reads one or more package list files that may contain:

- Comments (`# this is ignored`)
- Section headers (`[common.cli]`, `[arch]`, etc.)
- Conditional chains separated by pipes (`bat|zsh` → count both)
  
It extracts all unique package names, sorts them alphabetically, and outputs either:
- a newline‑separated list to **stdout**, or
- to a specified file if you provide `-o/--output`.

---

## 🚀 Usage

### Basic example
```bash
python pkg_extractor.py -i packages_arch.txt -i packages_windows.txt
```

### Output to file
```bash
python pkg_extractor.py -i packages_arch.txt -i packages_windows.txt -o manifest.txt
```

### Verbose logging
```bash
python pkg_extractor.py -i packages.txt --verbose
```

### Help
```bash
python pkg_extractor.py -h
```

---

## 🧠 How it works

- Lines beginning with `#` or `[section]` are ignored.  
- Each remaining line is split on `|` or whitespace.  
- All atomic package names are collected, deduplicated, sorted, and printed or written.  
- Optional logging gives insight into every step of parsing.

Example input:
```text
# Common tools
neovim
git
bat|zsh
fzf
```

Output:
```text
bat
fzf
git
neovim
zsh
```

---

## 🧰 Requirements

- Python ≥ 3.8
- Standard library only (no external modules)

Optional:  
- [PyInstaller](https://pyinstaller.org/) for building a portable binary  
  ```bash
  python -m pyinstaller --onefile pkg_extractor.py
  ```

This will produce an executable at `dist/pkg_extractor`.

---

## 🧩 Example workflow

You can integrate it with your package management or dotfile repo:

```bash
# Extract packages and pipe directly into installer
python pkg_extractor.py -i packages_arch.txt | xargs sudo pacman -S --
```

---

## 📝 License

Licensed under the MIT License.  
See [`LICENSE`](LICENSE) for details.

---

## 🧑‍💻 Author

Built and maintained by **[std-enigma](https://github.com/std-enigma)**.  
Feedback and contributions are welcome — open issues or PRs for improvements.

---
