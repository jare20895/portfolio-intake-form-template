from __future__ import annotations

from portfolio_intake_form_template import load_packet, render_packet


def test_render_packet_contains_expected_sections() -> None:
    rendered = render_packet(load_packet("examples/sample-intake.yaml"))

    assert "# Quarterly Intake for Customer Support Automation" in rendered
    assert "## Risk Register Seed" in rendered
    assert "| Support taxonomy cleanup | Service Operations | in-progress |" in rendered
    assert "- Budget estimate: $85,000.00" in rendered
