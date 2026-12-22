# Contributing to Personal Python Projects

Thanks for helping! This repository is used by many people who are learning Python, so clear, simple and working code matters more than clever code.

## Ways to contribute

- **Fix a bug** in an existing project. Please open an issue first describing how to reproduce it.
- **Improve a README**: clearer explanations, screenshots, typo fixes.
- **Add a new project.** Open a *New project idea* issue first so we can agree it fits the collection (beginner to intermediate level, small and self-contained).

Please don't open pull requests that only add your name, test PRs, or projects unrelated to learning Python. They will be closed.

## Project checklist

Every project lives in its own folder and contains:

- [ ] The script(s) or notebook
- [ ] A `README.md` following the template below
- [ ] A `requirements.txt`, **only if** the project needs packages from pip
- [ ] No personal file paths (like `C:\Users\you\...`), API keys or passwords. Ask for paths with `input()` and read secrets from environment variables.

Also add the project to the correct table in the main [README](README.md).

### README template

```markdown
# Project Name 🔥

One or two sentences about what the project does.

## 📌 What you'll learn
- ...

## 📌 Requirements
- Python 3.10+
- `pip install -r requirements.txt` (or: standard library only)

## 📌 How to run
    cd "Project Name"
    python "script.py"

## 📌 Example
    (real output from running the script)

## 📌 How it works
...

## 📌 Ideas to extend
- ...
```

## Before opening a pull request

```bash
pip install pytest ruff
python -m compileall -q .
ruff check . --select E9,F63,F7,F82 --exclude "*.ipynb"
pytest -q
```

If you changed a console project that runs without internet, please add or update its case in [`tests/test_console_projects.py`](tests/test_console_projects.py).

- Keep each pull request focused on one project or one change.
- Run the project yourself and paste the output in the pull request.
