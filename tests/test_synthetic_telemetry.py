
"""Tests for the synthetic process telemetry generator."""

import sys

import pytest
from datetime import datetime, timezone

import scripts.generate_synthetic_telemetry as telemetry

from scripts.generate_synthetic_telemetry import (
    SOURCE_ID,
    VARIABLES,
    generate_records,
)


def test_generates_expected_number_of_records():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=12,
        interval_minutes=5,
        start_time=start_time,
    )

    assert len(records) == 324


def test_generates_all_registered_variables():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=2,
        interval_minutes=5,
        start_time=start_time,
    )

    expected_variables = {item["variable_id"] for item in VARIABLES}
    actual_variables = {record["variable_id"] for record in records}

    assert actual_variables == expected_variables


def test_all_records_are_explicitly_simulated():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=2,
        interval_minutes=5,
        start_time=start_time,
    )

    for record in records:
        assert record["classification"] == "S"
        assert record["source_mode"] == "simulation"
        assert record["source_id"] == SOURCE_ID


def test_records_have_timezone_aware_timestamps():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=2,
        interval_minutes=5,
        start_time=start_time,
    )

    for record in records:
        observation = datetime.fromisoformat(record["timestamp"])
        ingestion = datetime.fromisoformat(record["ingestion_timestamp"])

        assert observation.tzinfo is not None
        assert ingestion.tzinfo is not None


def test_observation_timestamps_follow_sampling_interval():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=3,
        interval_minutes=5,
        start_time=start_time,
    )

    timestamps = sorted({record["timestamp"] for record in records})

    assert len(timestamps) == 3

    first = datetime.fromisoformat(timestamps[0])
    second = datetime.fromisoformat(timestamps[1])
    third = datetime.fromisoformat(timestamps[2])

    assert (second - first).total_seconds() == 300
    assert (third - second).total_seconds() == 300


def test_records_include_required_schema_fields():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=1,
        interval_minutes=5,
        start_time=start_time,
    )

    required_fields = {
        "variable_id",
        "equipment_id",
        "tag_id",
        "timestamp",
        "ingestion_timestamp",
        "value",
        "unit",
        "classification",
        "source_mode",
        "source_id",
        "quality_status",
        "quality_flags",
        "reporting_period",
        "calculation_reference",
    }

    for record in records:
        assert set(record) == required_fields


def test_variable_definitions_have_unique_ids():
    variable_ids = [
        item["variable_id"] for item in VARIABLES
    ]

    assert len(variable_ids) == 27
    assert len(variable_ids) == len(set(variable_ids))

def test_extraction_condenser_pressure_definition():
    pressure = next(
        item for item in VARIABLES
        if item["variable_id"] == "CND-003"
    )

    assert pressure["equipment_id"] == "CON-001"
    assert pressure["tag_id"] == "CON-PT-001"
    assert pressure["unit"] == "kPa"


def test_all_five_condensers_have_four_temperature_inputs():
    condenser_inputs = [
        item for item in VARIABLES
        if item["variable_id"].startswith("CND-")
        and item["variable_id"] not in {"CND-003", "CND-006", "CND-023"}
    ]

    assert len(condenser_inputs) == 20

    for condenser_number in range(1, 6):
        equipment_id = f"CON-{condenser_number:03d}"

        condenser_records = [
            item for item in condenser_inputs
            if item["equipment_id"] == equipment_id
        ]

        assert len(condenser_records) == 4
def test_measurement_values_are_repeatable():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    first_run = generate_records(
        periods=3,
        interval_minutes=5,
        start_time=start_time,
    )

    second_run = generate_records(
        periods=3,
        interval_minutes=5,
        start_time=start_time,
    )

    first_values = [
        (record["variable_id"], record["timestamp"], record["value"])
        for record in first_run
    ]

    second_values = [
        (record["variable_id"], record["timestamp"], record["value"])
        for record in second_run
    ]

    assert first_values == second_values


def test_all_variables_in_each_period_share_ingestion_timestamp():
    start_time = datetime(2026, 11, 26, 16, 0, tzinfo=timezone.utc)

    records = generate_records(
        periods=2,
        interval_minutes=5,
        start_time=start_time,
    )

    variables_per_period = len(VARIABLES)

    for period in range(2):
        period_records = records[
            period * variables_per_period:
            (period + 1) * variables_per_period
        ]

        ingestion_timestamps = {
            record["ingestion_timestamp"]
            for record in period_records
        }

        assert len(ingestion_timestamps) == 1


def test_rejects_timezone_naive_start_time():
    start_time = datetime(2026, 11, 26, 16, 0)

    with pytest.raises(ValueError, match="timezone-aware"):
        generate_records(
            periods=2,
            interval_minutes=5,
            start_time=start_time,
        )


def test_failed_generation_preserves_existing_output(
    tmp_path,
    monkeypatch,
):
    output_path = tmp_path / "process_telemetry.jsonl"
    temporary_path = output_path.with_suffix(".jsonl.tmp")

    original_content = "previous-valid-output\n"
    output_path.write_text(original_content, encoding="utf-8")

    monkeypatch.setattr(telemetry, "OUTPUT_PATH", output_path)
    monkeypatch.setattr(
        sys,
        "argv",
        ["generate_synthetic_telemetry.py", "--periods", "1"],
    )

    original_dumps = telemetry.json.dumps
    call_count = 0

    def failing_dumps(*args, **kwargs):
        nonlocal call_count
        call_count += 1

        if call_count == 2:
            raise OSError("Simulated serialization failure")

        return original_dumps(*args, **kwargs)

    monkeypatch.setattr(telemetry.json, "dumps", failing_dumps)

    with pytest.raises(OSError, match="Simulated serialization failure"):
        telemetry.main()

    assert output_path.read_text(encoding="utf-8") == original_content
    assert not temporary_path.exists()
