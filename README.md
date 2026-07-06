# Privacy Review Lint

| Field | Value |
| --- | --- |
| Area | data quality |
| Command | `privacy-review-lint` |
| Example | `examples/sample.txt` |

![Privacy Review Lint cover](assets/readme-cover.svg)

Lint privacy review notes for retention, purpose, and deletion gaps. The command is intentionally direct so it can sit in a local review, a CI step, or a one-off audit.

## Signals

- `purpose-tbd` - data purpose is unclear (high); State the specific product purpose for collection..
- `retention-forever` - retention period is too broad (medium); Define retention window and deletion trigger..
- `deletion-gap` - deletion path is missing (low); Document deletion workflow or exception..

## Signal route

![Policy flow](assets/readme-diagram.svg)

## Try the fixture

```bash
git clone https://github.com/mertefekurt/privacy-review-lint.git
cd privacy-review-lint
python -m pip install -e ".[dev]"
privacy-review-lint examples/sample.txt
```
