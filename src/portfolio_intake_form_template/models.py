from __future__ import annotations

from dataclasses import dataclass

VALID_RISK_SEVERITIES = {"low", "medium", "high"}
VALID_DEPENDENCY_STATUSES = {"not-started", "in-progress", "complete", "blocked"}
VALID_APPROVAL_STATES = {"not-started", "pending", "approved", "waived"}


@dataclass(frozen=True)
class PortfolioItem:
    name: str
    idea_type: str
    summary: str
    problem_statement: str
    target_outcome: str
    requested_decision: str


@dataclass(frozen=True)
class Sponsor:
    executive_sponsor: str
    business_owner: str
    requested_by: str
    intake_date: str


@dataclass(frozen=True)
class ValueCase:
    strategic_alignment: str
    expected_benefits: list[str]
    success_metrics: list[str]


@dataclass(frozen=True)
class CostProfile:
    budget_estimate_usd: float
    spend_type: str
    target_start: str
    target_finish: str
    staffing_plan: str


@dataclass(frozen=True)
class Risk:
    name: str
    severity: str
    mitigation: str


@dataclass(frozen=True)
class Dependency:
    name: str
    owner: str
    status: str


@dataclass(frozen=True)
class ApprovalStatus:
    portfolio_stage: str
    funding_status: str
    architecture_review: str
    security_review: str
    legal_review: str


@dataclass(frozen=True)
class PortfolioPacket:
    portfolio_item: PortfolioItem
    sponsor: Sponsor
    value_case: ValueCase
    cost_profile: CostProfile
    risks: list[Risk]
    dependencies: list[Dependency]
    approval_status: ApprovalStatus
