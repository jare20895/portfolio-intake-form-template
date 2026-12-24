# portfolio-intake-form-template

`portfolio-intake-form-template` is a local Python CLI that turns structured intake data into a deterministic markdown packet for portfolio review.

It is designed for lightweight business intake workflows where a team wants one repeatable format covering the idea, sponsor, value, cost, risks, dependencies, and approval state.

## What it does

- loads intake data from `.yaml`, `.yml`, or `.json`
- validates required sections and key enums
- renders a markdown packet suitable for review in Git, email, or shared docs
- writes to stdout by default or to a file with `--output`

## Non-goals

- no web UI
- no workflow engine
- no persistence layer
- no approval automation
- no scoring model beyond the supplied input

## Install

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[dev]'
```

## Usage

```bash
portfolio-intake examples/sample-intake.yaml
portfolio-intake examples/sample-intake.yaml --output examples/generated-packet.md
```

## Input shape

The CLI expects these top-level sections:

- `portfolio_item`
- `sponsor`
- `value_case`
- `cost_profile`
- `risks`
- `dependencies`
- `approval_status`

See [`examples/sample-intake.yaml`](examples/sample-intake.yaml) for a complete fixture.

## Validation

Run the local checks:

```bash
pytest -q
ruff check .
portfolio-intake examples/sample-intake.yaml --output examples/generated-packet.md
diff -u examples/expected-packet.md examples/generated-packet.md
```
