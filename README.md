# log-sampling-check

> Check log sampling plans for rare-error loss and missing audit streams.

## Spec sheet Overview

Check log sampling plans for rare-error loss and missing audit streams. It solves review drift by turning plain-text plans into deterministic CI-friendly findings.

## Input Contract 47

Accepts log sampling config. The reader supports plain text, JSON, JSONL, and CSV so the
tool can fit into scripts, CI jobs, and review exports.

## CLI Walkthrough 47

```bash
python -m pip install -e ".[dev]"
log-sampling-check examples/sample.txt
log-sampling-check examples/sample.txt --json --fail-on medium
python -m log_sampling_check --help
```

## Rule Surface 47

| Rule | Severity | Meaning |
|---|---:|---|
| `rare-errors-lost` | high | rare errors may be dropped |
| `missing-audit` | medium | audit stream missing |
| `low-sample` | low | sample rate is low |

## Validation Notes 47

```bash
ruff check .
pytest
python -m log_sampling_check --help
```

Example risky input:

```text
sample_rate 1% audit none rare_errors lost
```

Architecture: `cli.py` handles arguments, `core.py` reads and evaluates records, and
`rules.py` keeps the project-specific policy explicit.

License: MIT.
