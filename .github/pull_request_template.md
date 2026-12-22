## What does this PR change?

<!-- Which project, and what did you fix or add? Link the issue, e.g. "Fixes #12". -->

## How did you test it?

<!-- Paste the output of running the project, plus the result of the checks below. -->

## Checklist

- [ ] I ran the project and it works
- [ ] `python -m compileall -q .` passes
- [ ] `ruff check . --select E9,F63,F7,F82 --exclude "*.ipynb"` passes
- [ ] `pytest -q` passes
- [ ] The project's README is up to date (and new projects are added to the main README)
- [ ] No personal file paths, API keys or passwords are committed
