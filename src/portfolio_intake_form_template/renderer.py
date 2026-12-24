from __future__ import annotations

from .models import PortfolioPacket


def render_packet(packet: PortfolioPacket) -> str:
    item = packet.portfolio_item
    sponsor = packet.sponsor
    value_case = packet.value_case
    cost = packet.cost_profile
    approvals = packet.approval_status

    risk_lines = [
        f"| {risk.name} | {risk.severity} | {risk.mitigation} |" for risk in packet.risks
    ]
    dependency_lines = [
        f"| {dependency.name} | {dependency.owner} | {dependency.status} |"
        for dependency in packet.dependencies
    ]
    risk_table = "\n".join(risk_lines)
    dependency_table = "\n".join(dependency_lines)

    benefits = "\n".join(f"- {benefit}" for benefit in value_case.expected_benefits)
    metrics = "\n".join(f"- {metric}" for metric in value_case.success_metrics)

    return (
        f"# {item.name}\n\n"
        "## Intake Summary\n\n"
        f"- Idea type: {item.idea_type}\n"
        f"- Requested decision: {item.requested_decision}\n"
        f"- Executive sponsor: {sponsor.executive_sponsor}\n"
        f"- Business owner: {sponsor.business_owner}\n"
        f"- Requested by: {sponsor.requested_by}\n"
        f"- Intake date: {sponsor.intake_date}\n\n"
        "## Opportunity\n\n"
        f"**Summary**\n{item.summary}\n\n"
        f"**Problem statement**\n{item.problem_statement}\n\n"
        f"**Target outcome**\n{item.target_outcome}\n\n"
        "## Value Case\n\n"
        f"**Strategic alignment**\n{value_case.strategic_alignment}\n\n"
        "**Expected benefits**\n"
        f"{benefits}\n\n"
        "**Success metrics**\n"
        f"{metrics}\n\n"
        "## Cost Profile\n\n"
        f"- Budget estimate: {_format_currency(cost.budget_estimate_usd)}\n"
        f"- Spend type: {cost.spend_type}\n"
        f"- Target start: {cost.target_start}\n"
        f"- Target finish: {cost.target_finish}\n"
        f"- Staffing plan: {cost.staffing_plan}\n\n"
        "## Risk Register Seed\n\n"
        "| Risk | Severity | Mitigation |\n"
        "| --- | --- | --- |\n"
        f"{risk_table}\n\n"
        "## Dependency Snapshot\n\n"
        "| Dependency | Owner | Status |\n"
        "| --- | --- | --- |\n"
        f"{dependency_table}\n\n"
        "## Approval Status\n\n"
        f"- Portfolio stage: {approvals.portfolio_stage}\n"
        f"- Funding status: {approvals.funding_status}\n"
        f"- Architecture review: {approvals.architecture_review}\n"
        f"- Security review: {approvals.security_review}\n"
        f"- Legal review: {approvals.legal_review}\n"
    )


def _format_currency(value: float) -> str:
    return f"${value:,.2f}"
