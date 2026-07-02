from __future__ import annotations

from log_sampling_check.models import Rule

PROJECT_NAME = 'log-sampling-check'
SUMMARY = 'Check log sampling plans for rare-error loss and missing audit streams.'
SAMPLE_RISK = 'sample_rate 1% audit none rare_errors lost'
SAMPLE_CLEAN = 'sample_rate 25% audit retained rare_errors always_keep'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='rare-errors-lost',
        severity='high',
        pattern='rare_errors\\s+lost',
        message='rare errors may be dropped',
        recommendation='always keep error classes',
    ),
    Rule(
        code='missing-audit',
        severity='medium',
        pattern='audit\\s+(none|missing|unknown)',
        message='audit stream missing',
        recommendation='retain audit logs separately',
    ),
    Rule(
        code='low-sample',
        severity='low',
        pattern='sample_rate\\s+1%',
        message='sample rate is low',
        recommendation='verify debugging needs',
    ),
)
