# privacy-review-lint

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check privacy-review-lint`. This repository is archived.

Lint privacy review notes for retention, purpose, and deletion gaps.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `purpose-tbd` | high | Data purpose is unclear | State the specific product purpose for collection |
| `retention-forever` | medium | Retention period is too broad | Define retention window and deletion trigger |
| `deletion-gap` | low | Deletion path is missing | Document deletion workflow or exception |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/privacy-review-lint.git
cd privacy-review-lint
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
collect user email purpose TBD retention forever deletion not supported
```

```bash
privacy-review-lint examples/sample.txt
```

```text
# privacy-review-lint report

Risk level: **medium**
Risk score: `6`
Records scanned: `1`

## Findings

- **high** `purpose-tbd` in `line:1`: data purpose is unclear
  Recommendation: State the specific product purpose for collection.
- **low** `deletion-gap` in `line:1`: deletion path is missing
  Recommendation: Document deletion workflow or exception.
```

A record that passes every check looks like this:

```text
collect account email purpose login retention 90 days deletion supported
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/privacy_review_lint/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
