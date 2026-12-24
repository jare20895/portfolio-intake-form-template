from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner

from portfolio_intake_form_template.cli import app

runner = CliRunner()


def test_cli_renders_packet_to_stdout() -> None:
    result = runner.invoke(app, ["examples/sample-intake.yaml"])

    assert result.exit_code == 0
    assert "# Quarterly Intake for Customer Support Automation" in result.stdout
    assert "## Approval Status" in result.stdout


def test_cli_writes_packet_to_output_file(tmp_path: Path) -> None:
    output = tmp_path / "packet.md"

    result = runner.invoke(app, ["examples/sample-intake.yaml", "--output", str(output)])

    assert result.exit_code == 0
    assert output.exists()
    assert "Wrote packet to" in result.stdout
    assert "- Requested decision: approve discovery sprint" in output.read_text(encoding="utf-8")


def test_cli_surfaces_validation_errors(tmp_path: Path) -> None:
    fixture = tmp_path / "bad.json"
    fixture.write_text('{"portfolio_item": {}}', encoding="utf-8")

    result = runner.invoke(app, [str(fixture)])

    assert result.exit_code != 0
    assert "sponsor must be an object" in result.output
