# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Important: the repo is in a split state

There are effectively **two projects** here, and they do not match:

1. **Documented but not implemented — a CLI linter.** `README.md`, `pyproject.toml`,
   and `tests/test_linter.py` all describe a dependency-free package
   `requirement_linter` living under `src/`, exposing `lint_text`, `Severity`, a
   `rules.py` module (`weak_word_rule`, `tbd_rule`, `missing_modal_rule`, `ALL_RULES`),
   and a `reqlint` console script. **None of this source exists** — there is no `src/`
   directory. Consequently `pip install -e .` and `pytest` both fail at import time.

2. **Actually implemented — a Flask web app.** `app.py` is a small Flask server that
   renders two static HTML pages. The `dependencies` in `pyproject.toml` are empty, but
   the running app needs Flask; real runtime deps live in `requirements.txt`
   (flask, werkzeug, pytest, pytest-flask).

Before acting on a task, determine which of these two the user means. If asked to
"run the tests" or "install," expect failures until the `requirement_linter` package is
actually created under `src/`. If asked to "run the app," use the Flask commands below.

## Environment & commands

A virtualenv already exists at `venv/`. The system `python`/`python3` are Windows Store
stubs — use the venv interpreter (or the `py` launcher) directly.

```powershell
# Run the Flask app (serves on http://127.0.0.1:5001, debug mode on)
.\venv\Scripts\python.exe .\app.py

# Install runtime deps into the venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# Run tests (currently fail: the requirement_linter package is missing)
.\venv\Scripts\python.exe -m pytest
.\venv\Scripts\python.exe -m pytest tests/test_linter.py::test_tbd_is_error   # single test
```

## Architecture

### Flask app (`app.py`)
Two routes, each rendering a template from `templates/`:
- `/` → `landing.html` — marketing landing page for the "reqlint" product.
- `/analytics` → `analytics.html` — an analytics dashboard mockup.

Each route's view function name must be unique (Flask keys endpoints by function name).
Both templates are fully self-contained static HTML/CSS (fonts pulled from Google Fonts,
data hard-coded) — there is no template context passed from Flask and no live data.

### `database/` package
`database/__init__.py` and `database/db.py` both exist but are **empty**. No persistence
layer is wired up yet; the app is presentation-only.

### The linter design (per README, not yet built)
The intended CLI reads natural-language requirements line by line and applies rules, each
a function `(line: str, lineno: int) -> Iterable[Issue]` collected in `ALL_RULES`. Planned
rules: `incomplete` (error, catches TBD/TODO/FIXME/???), `weak-word` (warning), `missing-modal`
(warning — sentence lacks shall/must/should/may), `ambiguous-quantifier` (info), `passive-voice`
(info). Output supports text and `--format json`; exit code is 1 when any issue at or above
`--max-severity` (default `warning`) is found. `examples/sample_requirements.md` is the sample
input. When implementing, place the package under `src/requirement_linter/` so `pyproject.toml`'s
`packages.find` (`where = ["src"]`) and the test imports resolve.
