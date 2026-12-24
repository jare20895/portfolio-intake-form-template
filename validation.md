# Validation

Environment:

- Python `3.12`
- local virtual environment with `pip install -e '.[dev]'`

## 1. Automated tests

Command:

```bash
. .venv/bin/activate && pytest -q
```

Observed output:

```text
7 passed in 0.24s
```

Why this is correct:

- The test suite covers parsing, enum validation, markdown rendering, stdout behavior, output-file writing, and CLI error handling.

## 2. Lint checks

Command:

```bash
. .venv/bin/activate && ruff check .
```

Observed output:

```text
All checks passed!
```

Why this is correct:

- The implementation and tests pass the configured static checks with no lint errors.

## 3. Fixture rendering

Command:

```bash
. .venv/bin/activate && portfolio-intake examples/sample-intake.yaml --output examples/generated-packet.md
```

Input used:

- [`examples/sample-intake.yaml`](examples/sample-intake.yaml)

Observed output:

```text
Wrote packet to examples/generated-packet.md
```

Why this is correct:

- The command accepted the structured intake fixture and produced a markdown packet with the expected sections for summary, value, cost, risks, dependencies, and approval status.

## 4. Expected-output match

Command:

```bash
diff -u examples/expected-packet.md examples/generated-packet.md
```

Observed output:

```text
<no output>
```

Why this is correct:

- A zero-diff result shows the generated packet exactly matches the checked-in expected artifact, which is strong evidence that the tool outputs the intended markdown for the sample intake.
