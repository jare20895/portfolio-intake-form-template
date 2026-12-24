from __future__ import annotations

from pathlib import Path

import pytest

from portfolio_intake_form_template.io import ValidationError, load_packet


def test_load_packet_parses_fixture() -> None:
    packet = load_packet("examples/sample-intake.yaml")

    assert packet.portfolio_item.name == "Quarterly Intake for Customer Support Automation"
    assert packet.cost_profile.budget_estimate_usd == 85000.0
    assert packet.approval_status.legal_review == "waived"


def test_load_packet_rejects_invalid_extension(tmp_path: Path) -> None:
    fixture = tmp_path / "fixture.txt"
    fixture.write_text("nope", encoding="utf-8")

    with pytest.raises(ValidationError, match="Input file must use .json, .yaml, or .yml"):
        load_packet(fixture)


def test_load_packet_rejects_invalid_risk_severity(tmp_path: Path) -> None:
    fixture = tmp_path / "broken.yaml"
    fixture.write_text(
        """
portfolio_item:
  name: Test
  idea_type: workflow
  summary: Summary
  problem_statement: Problem
  target_outcome: Outcome
  requested_decision: decide
sponsor:
  executive_sponsor: Exec
  business_owner: Owner
  requested_by: Requester
  intake_date: 2026-01-01
value_case:
  strategic_alignment: Align
  expected_benefits: [One]
  success_metrics: [Two]
cost_profile:
  budget_estimate_usd: 10
  spend_type: opex
  target_start: 2026-02-01
  target_finish: 2026-03-01
  staffing_plan: Team
risks:
  - name: Risk
    severity: urgent
    mitigation: Fix it
dependencies:
  - name: Dependency
    owner: Ops
    status: blocked
approval_status:
  portfolio_stage: review
  funding_status: pending
  architecture_review: approved
  security_review: pending
  legal_review: waived
""".strip(),
        encoding="utf-8",
    )

    with pytest.raises(ValidationError, match="severity must be one of"):
        load_packet(fixture)
