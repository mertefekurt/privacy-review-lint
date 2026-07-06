# Privacy Review Lint

Lint privacy review notes for retention, purpose, and deletion gaps.

## First impression

![Privacy Review Lint cover](assets/readme-cover.svg)

When this tool reports something, I want the finding to be boringly explicit: what matched, how severe it is, and what a reviewer should clean up.

## Tripwires

- `purpose-tbd` (high): data purpose is unclear. Fix: State the specific product purpose for collection..
- `retention-forever` (medium): retention period is too broad. Fix: Define retention window and deletion trigger..
- `deletion-gap` (low): deletion path is missing. Fix: Document deletion workflow or exception..

## Runbook

```bash
git clone https://github.com/mertefekurt/privacy-review-lint.git
cd privacy-review-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Then:

```bash
privacy-review-lint examples/sample.txt
privacy-review-lint examples/sample.txt --json
```

## Development note

The policy lives in `rules.py`; parsing and rendering stay separate so the rule list is easy to audit.
