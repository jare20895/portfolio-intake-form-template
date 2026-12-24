from __future__ import annotations

from pathlib import Path

import typer

from .io import ValidationError, load_packet
from .renderer import render_packet

app = typer.Typer(add_completion=False, help="Render a portfolio intake packet from YAML or JSON.")


@app.command()
def main(
    input_path: Path = typer.Argument(..., exists=True, dir_okay=False, readable=True),
    output: Path | None = typer.Option(
        None, "--output", "-o", dir_okay=False, help="Write the rendered packet to a file."
    ),
) -> None:
    """Render the intake packet."""
    try:
        packet = load_packet(input_path)
    except ValidationError as exc:
        raise typer.BadParameter(str(exc)) from exc

    rendered = render_packet(packet)
    if output is None:
        typer.echo(rendered)
        return

    output.write_text(rendered, encoding="utf-8")
    typer.echo(f"Wrote packet to {output}")


if __name__ == "__main__":
    app()
