"""Tests for the canonical process measurement schema validator."""

from copy import deepcopy

import pytest

from src.data.schema_validator import ProcessRecordValidator


@pytest.fixture
def validator():
    return ProcessRecordValidator()


@pytest.fixture
def valid_record():
    return {
        "variable_id": "CWT-001",
        "equipment_id": "CWT-001",
        "tag_id": "CWT-TT-001",
        "timestamp": "2026-11-26T10:00:00Z",
        "ingestion_timestamp": "2026-11-26T10:00:05+01:00",
        "value": 32.5,
        "unit": "°C",
        "classification": "M",
        "source_mode": "instrument",
        "source_id": "SIM-PLC-001",
        "quality_status": "VALID",
        "quality_flags": [],
        "reporting_period": "2026-11-26",
        "calculation_reference": None,
    }


def test_valid_measured_record(validator, valid_record):
    assert validator.is_valid(valid_record)


def test_valid_calculated_record(validator, valid_record):
    record = deepcopy(valid_record)
    record.update({
        "variable_id": "CWT-003",
        "tag_id": None,
        "value": 5.0,
        "classification": "C",
        "source_mode": "calculation",
        "calculation_reference": "CALC-010",
    })

    assert validator.is_valid(record)


def test_valid_simulated_record(validator, valid_record):
    record = deepcopy(valid_record)
    record.update({
        "classification": "S",
        "source_mode": "simulation",
    })

    assert validator.is_valid(record)


def test_valid_missing_measurement(validator, valid_record):
    record = deepcopy(valid_record)
    record.update({
        "value": None,
        "quality_status": "MISSING",
        "quality_flags": ["MISSING"],
    })

    assert validator.is_valid(record)


@pytest.mark.parametrize(
    "changes",
    [
        {
            "classification": "S",
            "source_mode": "instrument",
        },
        {
            "value": None,
            "quality_status": "VALID",
        },
        {
            "classification": "C",
            "source_mode": "calculation",
            "calculation_reference": None,
        },
        {
            "timestamp": "2026-11-26T10:00:00",
        },
        {
            "ingestion_timestamp": "2026-11-26T10:00:05",
        },
    ],
)
def test_rejects_invalid_records(validator, valid_record, changes):
    record = deepcopy(valid_record)
    record.update(changes)

    assert not validator.is_valid(record)


def test_validation_returns_field_errors(validator, valid_record):
    record = deepcopy(valid_record)
    record["unit"] = ""

    errors = validator.validate(record)

    assert errors
    assert any("unit" in error for error in errors)

@pytest.mark.parametrize(
    "status",
    [
        "MISSING",
        "STALE",
        "INVALID",
        "UNVERIFIED",
        "CONFLICTING",
    ],
)
def test_rejects_non_valid_status_without_matching_flag(
    validator, valid_record, status
):
    record = deepcopy(valid_record)
    record.update({
        "value": None if status == "MISSING" else 32.5,
        "quality_status": status,
        "quality_flags": [],
    })

    assert not validator.is_valid(record)


def test_accepts_additional_applicable_quality_flags(
    validator, valid_record
):
    record = deepcopy(valid_record)
    record.update({
        "quality_status": "STALE",
        "quality_flags": ["STALE", "UNVERIFIED"],
    })

    assert validator.is_valid(record)


def test_rejects_valid_status_with_non_empty_quality_flags(
    validator, valid_record
):
    record = deepcopy(valid_record)
    record["quality_flags"] = ["STALE"]

    assert not validator.is_valid(record)


@pytest.mark.parametrize(
    ("status", "flags"),
    [
        ("STALE", ["STALE"]),
        ("INVALID", ["INVALID"]),
        ("UNVERIFIED", ["UNVERIFIED"]),
        ("CONFLICTING", ["CONFLICTING"]),
        ("STALE", ["STALE", "UNVERIFIED"]),
    ],
)
def test_quality_validation_preserves_measurement_value(
    validator, valid_record, status, flags
):
    record = deepcopy(valid_record)
    original_record = deepcopy(record)

    record.update({
        "quality_status": status,
        "quality_flags": flags,
    })
    original_record.update({
        "quality_status": status,
        "quality_flags": flags,
    })

    assert validator.is_valid(record)
    assert record["value"] == 32.5
    assert record == original_record
