"""Tests for telemetry data-quality checks."""

import json
from pathlib import Path

import pytest

from src.data.data_quality import TelemetryQualityChecker


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TELEMETRY_PATH = (
    PROJECT_ROOT / "data" / "synthetic" / "process_telemetry.jsonl"
)


from scripts.generate_synthetic_telemetry import VARIABLES


EXPECTED_VARIABLES = {
    item["variable_id"] for item in VARIABLES
}

@pytest.fixture
def records():
    with TELEMETRY_PATH.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


@pytest.fixture
def checker():
    return TelemetryQualityChecker(
        expected_variables=EXPECTED_VARIABLES,
        sampling_interval_minutes=5,
    )


def test_generated_dataset_passes_quality_checks(records, checker):
    result = checker.check(records)

    assert result["quality_check_passed"] is True
    assert result["finding_count"] == 0
    assert result["total_records"] == 324


def test_detects_duplicate_timestamp(records, checker):
    records.append(records[0].copy())

    result = checker.check(records)

    assert any(
        finding["check"] == "DUPLICATE_RECORD"
        for finding in result["findings"]
    )


def test_detects_missing_variable(records, checker):
    records = [
        record
        for record in records
        if not (
            record["timestamp"] == records[0]["timestamp"]
            and record["variable_id"] == "PRD-001"
        )
    ]

    result = checker.check(records)

    assert any(
        finding["check"] == "MISSING_VARIABLES"
        for finding in result["findings"]
    )


def test_detects_unexpected_variable(records, checker):
    unexpected = records[0].copy()
    unexpected["variable_id"] = "UNKNOWN-001"
    unexpected["tag_id"] = "UNKNOWN-TAG-001"

    records.append(unexpected)

    result = checker.check(records)

    assert any(
        finding["check"] == "UNEXPECTED_VARIABLES"
        for finding in result["findings"]
    )


def test_detects_sampling_gap(records, checker):
    records[8]["timestamp"] = "2026-11-26T18:00:00+00:00"

    result = checker.check(records)

    assert any(
        finding["check"] == "SAMPLING_GAP"
        for finding in result["findings"]
    )


def test_detects_ingestion_before_observation(records, checker):
    records[0]["ingestion_timestamp"] = "2026-11-26T00:00:00+00:00"

    result = checker.check(records)

    assert any(
        finding["check"] == "INGESTION_BEFORE_OBSERVATION"
        for finding in result["findings"]
    )
