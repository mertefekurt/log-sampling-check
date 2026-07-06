# Log Sampling Check

![Log Sampling Check cover](assets/readme-cover.svg)

Check log sampling plans for rare-error loss and missing audit streams.

## The rule file is the product

- `rare-errors-lost` (high): rare errors may be dropped. Fix: always keep error classes.
- `missing-audit` (medium): audit stream missing. Fix: retain audit logs separately.
- `low-sample` (low): sample rate is low. Fix: verify debugging needs.

Everything else in the repo exists to feed records into those checks and render the answer in a way a person can act on.

## Shell session

```bash
git clone https://github.com/mertefekurt/log-sampling-check.git
cd log-sampling-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
log-sampling-check examples/sample.txt
log-sampling-check examples/sample.txt --json
```

## Repository shape

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
