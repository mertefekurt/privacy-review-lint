from __future__ import annotations

from privacy_review_lint.models import Rule

PROJECT_NAME = 'privacy-review-lint'
DESCRIPTION = 'Lint privacy review notes for retention, purpose, and deletion gaps.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = 'collect user email purpose TBD retention forever deletion not supported'
MEDIUM_SAMPLE = '\\b(retention\\s*[:=]\\s*(forever|indefinite)|no retention limit)\\b'
CLEAN_SAMPLE = 'collect account email purpose login retention 90 days deletion supported'

RULES = (
    Rule(
        code='purpose-tbd',
        severity='high',
        pattern='\\b(purpose\\s*[:=]\\s*(tbd|unknown)|purpose tbd)\\b',
        message='data purpose is unclear',
        recommendation='State the specific product purpose for collection.',
    ),
    Rule(
        code='retention-forever',
        severity='medium',
        pattern='\\b(retention\\s*[:=]\\s*(forever|indefinite)|no retention limit)\\b',
        message='retention period is too broad',
        recommendation='Define retention window and deletion trigger.',
    ),
    Rule(
        code='deletion-gap',
        severity='low',
        pattern='\\b(deletion not supported|delete unsupported|no deletion path)\\b',
        message='deletion path is missing',
        recommendation='Document deletion workflow or exception.',
    ),
)
