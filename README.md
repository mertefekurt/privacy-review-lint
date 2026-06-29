# privacy-review-lint

`privacy-review-lint` is a small local CLI that lint privacy review notes for retention, purpose, and deletion gaps.

## Why it is useful

Privacy reviews are more useful when core questions are answered consistently. This CLI checks review notes for missing purpose and retention signals.

## Key features

- reads text, JSON, JSONL, or CSV inputs
- returns Markdown or JSON reports
- supports severity-based CI exit codes
- keeps all checks deterministic and offline
- includes focused rules for this project:
- `purpose-tbd`: data purpose is unclear
- `retention-forever`: retention period is too broad
- `deletion-gap`: deletion path is missing

## Installation

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
privacy-review-lint examples/sample.txt
privacy-review-lint examples/sample.txt --json
privacy-review-lint path/to/input.txt --fail-on medium --out report.md
python -m privacy_review_lint --help
```

Example input:

```text
collect user email purpose TBD retention forever deletion not supported
```

## CLI options

```text
privacy-review-lint INPUT [--format auto|text|jsonl|csv|json] [--json]
             [--fail-on low|medium|high] [--out PATH]
```

`INPUT` is any privacy review markdown or intake text. The tool exits with code `2` when findings meet the selected
threshold, which makes it easy to use in GitHub Actions or release checks.

## Workflow

```mermaid
flowchart LR
    A[input file] --> B[format reader]
    B --> C[project-specific rules]
    C --> D[risk score]
    D --> E[Markdown or JSON report]
```

## Tests

```bash
ruff check .
pytest
python -m privacy_review_lint --help
```

## License

MIT
