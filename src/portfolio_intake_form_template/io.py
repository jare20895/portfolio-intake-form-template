from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path
from typing import Any

import yaml

from .models import (
    VALID_APPROVAL_STATES,
    VALID_DEPENDENCY_STATUSES,
    VALID_RISK_SEVERITIES,
    ApprovalStatus,
    CostProfile,
    Dependency,
    PortfolioItem,
    PortfolioPacket,
    Risk,
    Sponsor,
    ValueCase,
)


class ValidationError(ValueError):
    """Raised when the input fixture is invalid."""


def load_packet(path: str | Path) -> PortfolioPacket:
    file_path = Path(path)
    payload = _load_payload(file_path)
    return _parse_packet(payload)


def _load_payload(path: Path) -> dict[str, Any]:
    if path.suffix.lower() not in {".json", ".yaml", ".yml"}:
        raise ValidationError("Input file must use .json, .yaml, or .yml")

    raw_text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        data = json.loads(raw_text)
    else:
        data = yaml.safe_load(raw_text)

    if not isinstance(data, dict):
        raise ValidationError("Input file must contain a top-level object")
    return data


def _parse_packet(payload: dict[str, Any]) -> PortfolioPacket:
    portfolio_item_data = _require_mapping(payload, "portfolio_item")
    sponsor_data = _require_mapping(payload, "sponsor")
    value_case_data = _require_mapping(payload, "value_case")
    cost_profile_data = _require_mapping(payload, "cost_profile")
    approval_status_data = _require_mapping(payload, "approval_status")

    risks_data = _require_list(payload, "risks")
    dependencies_data = _require_list(payload, "dependencies")

    packet = PortfolioPacket(
        portfolio_item=PortfolioItem(
            name=_require_text(portfolio_item_data, "name"),
            idea_type=_require_text(portfolio_item_data, "idea_type"),
            summary=_require_text(portfolio_item_data, "summary"),
            problem_statement=_require_text(portfolio_item_data, "problem_statement"),
            target_outcome=_require_text(portfolio_item_data, "target_outcome"),
            requested_decision=_require_text(portfolio_item_data, "requested_decision"),
        ),
        sponsor=Sponsor(
            executive_sponsor=_require_text(sponsor_data, "executive_sponsor"),
            business_owner=_require_text(sponsor_data, "business_owner"),
            requested_by=_require_text(sponsor_data, "requested_by"),
            intake_date=_require_date_text(sponsor_data, "intake_date"),
        ),
        value_case=ValueCase(
            strategic_alignment=_require_text(value_case_data, "strategic_alignment"),
            expected_benefits=_require_text_list(value_case_data, "expected_benefits"),
            success_metrics=_require_text_list(value_case_data, "success_metrics"),
        ),
        cost_profile=CostProfile(
            budget_estimate_usd=_require_non_negative_number(
                cost_profile_data, "budget_estimate_usd"
            ),
            spend_type=_require_text(cost_profile_data, "spend_type"),
            target_start=_require_date_text(cost_profile_data, "target_start"),
            target_finish=_require_date_text(cost_profile_data, "target_finish"),
            staffing_plan=_require_text(cost_profile_data, "staffing_plan"),
        ),
        risks=[_parse_risk(item, index) for index, item in enumerate(risks_data, start=1)],
        dependencies=[
            _parse_dependency(item, index) for index, item in enumerate(dependencies_data, start=1)
        ],
        approval_status=ApprovalStatus(
            portfolio_stage=_require_text(approval_status_data, "portfolio_stage"),
            funding_status=_require_enum(
                approval_status_data, "funding_status", VALID_APPROVAL_STATES
            ),
            architecture_review=_require_enum(
                approval_status_data, "architecture_review", VALID_APPROVAL_STATES
            ),
            security_review=_require_enum(
                approval_status_data, "security_review", VALID_APPROVAL_STATES
            ),
            legal_review=_require_enum(
                approval_status_data, "legal_review", VALID_APPROVAL_STATES
            ),
        ),
    )

    if not packet.risks:
        raise ValidationError("risks must contain at least one item")
    if not packet.dependencies:
        raise ValidationError("dependencies must contain at least one item")

    return packet


def _parse_risk(item: Any, index: int) -> Risk:
    mapping = _expect_mapping(item, f"risks[{index}]")
    return Risk(
        name=_require_text(mapping, "name"),
        severity=_require_enum(mapping, "severity", VALID_RISK_SEVERITIES),
        mitigation=_require_text(mapping, "mitigation"),
    )


def _parse_dependency(item: Any, index: int) -> Dependency:
    mapping = _expect_mapping(item, f"dependencies[{index}]")
    return Dependency(
        name=_require_text(mapping, "name"),
        owner=_require_text(mapping, "owner"),
        status=_require_enum(mapping, "status", VALID_DEPENDENCY_STATUSES),
    )


def _require_mapping(payload: dict[str, Any], key: str) -> dict[str, Any]:
    value = payload.get(key)
    if not isinstance(value, dict):
        raise ValidationError(f"{key} must be an object")
    return value


def _require_list(payload: dict[str, Any], key: str) -> list[Any]:
    value = payload.get(key)
    if not isinstance(value, list):
        raise ValidationError(f"{key} must be a list")
    return value


def _expect_mapping(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValidationError(f"{label} must be an object")
    return value


def _require_text(payload: dict[str, Any], key: str) -> str:
    value = payload.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(f"{key} must be a non-empty string")
    return value.strip()


def _require_date_text(payload: dict[str, Any], key: str) -> str:
    value = payload.get(key)
    if isinstance(value, str) and value.strip():
        return value.strip()
    if isinstance(value, date | datetime):
        return value.isoformat()
    raise ValidationError(f"{key} must be an ISO date string")


def _require_text_list(payload: dict[str, Any], key: str) -> list[str]:
    value = payload.get(key)
    if not isinstance(value, list) or not value:
        raise ValidationError(f"{key} must be a non-empty list")
    items: list[str] = []
    for index, item in enumerate(value, start=1):
        if not isinstance(item, str) or not item.strip():
            raise ValidationError(f"{key}[{index}] must be a non-empty string")
        items.append(item.strip())
    return items


def _require_non_negative_number(payload: dict[str, Any], key: str) -> float:
    value = payload.get(key)
    if not isinstance(value, int | float):
        raise ValidationError(f"{key} must be a number")
    number = float(value)
    if number < 0:
        raise ValidationError(f"{key} must be non-negative")
    return number


def _require_enum(payload: dict[str, Any], key: str, allowed: set[str]) -> str:
    value = _require_text(payload, key).lower()
    if value not in allowed:
        allowed_text = ", ".join(sorted(allowed))
        raise ValidationError(f"{key} must be one of: {allowed_text}")
    return value
