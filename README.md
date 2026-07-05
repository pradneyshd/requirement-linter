# requirement-linter
hhhhhhhhhh
A small, dependency-free Python tool that lints **natural-language software
requirements** for common quality problems, so requirements are clear,
testable, and unambiguous.

## What it checks

| Rule                    | Severity | Catches                                                        |
|-------------------------|----------|---------------------------------------------------------------|
| `incomplete`            | error    | Placeholders like `TBD`, `TODO`, `FIXME`, `???`               |
| `weak-word`             | warning  | Vague terms: *fast*, *user-friendly*, *robust*, *approximately* |
| `missing-modal`         | warning  | Sentences with no `shall`/`must`/`should`/`may` (not testable) |
| `ambiguous-quantifier`  | info     | Absolutes: *all*, *any*, *always*, *never*                    |
| `passive-voice`         | info     | Passive constructions that hide the actor                     |

## Install

Requires Python 3.9+.

```bash
# from the project root
pip install -e .
```

## Usage

```bash
# Lint a file
reqlint examples/sample_requirements.md

# JSON output (for CI / tooling)
reqlint --format json examples/sample_requirements.md

# Read from stdin
echo "The app must be fast." | reqlint -

# Fail the build only on errors
reqlint --max-severity error examples/sample_requirements.md
```

Exit code is `1` if any issue at or above `--max-severity` (default: `warning`)
is found, otherwise `0`.

## Example output

```
examples/sample_requirements.md:4:12 [warning] weak-word: Vague/weak term 'fast' ...
examples/sample_requirements.md:6:38 [error] incomplete: Placeholder 'TBD' ...
```

## Extending

Rules live in [`src/requirement_linter/rules.py`](src/requirement_linter/rules.py).
A rule is just a function `(line: str, lineno: int) -> Iterable[Issue]`. Write
one and append it to `ALL_RULES`.

## Development

```bash
pip install -e ".[dev]"
pytest
```
