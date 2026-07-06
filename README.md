# Log Sampling Check

| Detail | Value |
| --- | --- |
| Area | developer tool |
| Entry | `log-sampling-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

![Log Sampling Check cover](assets/readme-cover.svg)

## Use it when

Log Sampling Check is meant for quick pull-request checks around developer tooling. It favors explicit rules over a bulky dashboard.

## Signal route

![Workflow diagram](assets/readme-diagram.svg)

## Checks in plain language

- `rare-errors-lost` - rare errors may be dropped (high); always keep error classes.
- `missing-audit` - audit stream missing (medium); retain audit logs separately.
- `low-sample` - sample rate is low (low); verify debugging needs.

## Run the sample

```bash
git clone https://github.com/mertefekurt/log-sampling-check.git
cd log-sampling-check
python -m pip install -e ".[dev]"
log-sampling-check examples/sample.txt
```
