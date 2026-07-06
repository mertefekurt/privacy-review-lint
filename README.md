<p align="center">
  <img src="assets/readme-cover.svg" alt="Privacy Review Lint cover" width="100%" />
</p>

# Privacy Review Lint

![stack](https://img.shields.io/badge/stack-Python-0891b2?style=flat-square) ![python](https://img.shields.io/badge/python-3.11-b45309?style=flat-square) ![license](https://img.shields.io/badge/license-MIT-be185d?style=flat-square) ![ci](https://img.shields.io/badge/ci-GitHub%20Actions-4b5563?style=flat-square)

Lint privacy review notes for retention, purpose, and deletion gaps.

## Why it exists

Small review tasks are easy to skip when the signal lives in notes, spreadsheets, or loosely formatted exports. `privacy-review-lint` turns those checks into a repeatable command with plain findings and CI-friendly exit codes.

## Quick run

```bash
python -m pip install -e ".[dev]"
privacy-review-lint examples/sample.txt
privacy-review-lint examples/sample.txt --json --fail-on medium
```

## Rule set

| Rule | Severity | What it catches |
| --- | --- | --- |
| `purpose-tbd` | high | data purpose is unclear |
| `retention-forever` | medium | retention period is too broad |
| `deletion-gap` | low | deletion path is missing |

## Input

The reader accepts plain text, JSON, JSONL, and CSV. That keeps it useful for hand-written notes, review exports, and small automation jobs.

## Sample risky input

```text
examples/sample.txt
```

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m privacy_review_lint --help
```

`cli.py` handles arguments, `core.py` reads and evaluates records, and `rules.py` keeps the Privacy Review Lint policy easy to review.
