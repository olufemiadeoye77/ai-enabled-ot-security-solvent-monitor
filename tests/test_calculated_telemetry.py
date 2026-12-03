
from datetime import datetime, timezone

import pytest

from scripts.generate_synthetic_telemetry import generate_records
from scripts.generate_calculated_telemetry import generate_calculated_records
from src.data.process_calculations import (
    CONDENSER_COOLING_WATER_INPUTS,
    CONDENSER_COOLING_WATER_TAGS,
)
from src.data.schema_validator import ProcessRecordValidator


@pytest.fixture
def synthetic_input_records():
    start_time = datetime(2026, 11, 30, 0, 0, tzinfo=timezone.utc)

    return generate_records(
        periods=12,
        interval_minutes=5,
        start_time=start_time,
    )


def test_condenser_input_tag_mappings_match_synthetic_records(synthetic_input_records
):
    for condenser_id, variable_ids in CONDENSER_COOLING_WATER_INPUTS.items():
        expected_tags = CONDENSER_COOLING_WATER_TAGS[condenser_id]

        for variable_id, expected_tag in zip(
            variable_ids, expected_tags
        ):
            actual_tags = {
                record["tag_id"]
                for record in synthetic_input_records
                if record["variable_id"] == variable_id
                and record["equipment_id"] == condenser_id
            }

            assert actual_tags == {expected_tag}, (
                f"{condenser_id} / {variable_id}: expected "
                f"tag {expected_tag}, found {actual_tags}"
            )


def test_generates_60_calculated_records(synthetic_input_records):
    results = generate_calculated_records(synthetic_input_records)

    assert len(results) == 60


def test_generates_12_records_for_each_condenser(synthetic_input_records):
    results = generate_calculated_records(synthetic_input_records)

    for number in range(1, 6):
        condenser_id = f"CON-{number:03d}"

        condenser_results = [
            record for record in results
            if record["equipment_id"] == condenser_id
        ]

        assert len(condenser_results) == 12


def test_calculated_records_have_correct_metadata(synthetic_input_records):
    results = generate_calculated_records(synthetic_input_records)

    for record in results:
        assert record["variable_id"] == "CND-023"
        assert record["classification"] == "C"
        assert record["source_mode"] == "calculation"
        assert record["source_id"] == "CALC-011"
        assert record["calculation_reference"] == "CALC-011"
        assert record["quality_status"] == "VALID"
        assert record["quality_flags"] == []
        assert record["unit"] == "°C"
        assert record["reporting_period"] is None


def test_calculated_records_pass_schema_validation(synthetic_input_records):
    validator = ProcessRecordValidator()
    results = generate_calculated_records(synthetic_input_records)

    for record in results:
        assert validator.validate(record) == []


def test_calculation_uses_outlet_minus_inlet(synthetic_input_records):
    results = generate_calculated_records(synthetic_input_records)

    result = next(
        record for record in results
        if record["equipment_id"] == "CON-001"
    )

    assert result["value"] == 5.0


def test_rejects_missing_inlet_record(synthetic_input_records):
    modified_records = [
        record for record in synthetic_input_records
        if not (
            record["variable_id"] == "CND-004"
            and record["equipment_id"] == "CON-001"
            and record["timestamp"] == synthetic_input_records[0]["timestamp"]
        )
    ]

    with pytest.raises(ValueError, match="expected exactly one inlet record"):
        generate_calculated_records(modified_records)


def test_rejects_duplicate_inlet_record(synthetic_input_records):
    duplicate = next(
        record.copy() for record in synthetic_input_records
        if record["variable_id"] == "CND-004"
        and record["equipment_id"] == "CON-001"
    )

    synthetic_input_records.append(duplicate)

    with pytest.raises(ValueError, match="expected exactly one inlet record"):
        generate_calculated_records(synthetic_input_records)


def test_rejects_measured_inputs(synthetic_input_records):
    modified_records = [record.copy() for record in synthetic_input_records]

    inlet = next(
        record for record in modified_records
        if record["variable_id"] == "CND-004"
        and record["equipment_id"] == "CON-001"
    )

    inlet["classification"] = "M"
    inlet["source_mode"] = "instrument"

    with pytest.raises(ValueError, match="must be simulated telemetry"):
        generate_calculated_records(modified_records)


def test_rejects_timestamp_with_all_condenser_inputs_missing(
    synthetic_input_records,
):
    from src.data.process_calculations import (
        CONDENSER_COOLING_WATER_INPUTS,
    )

    missing_timestamp = synthetic_input_records[0]["timestamp"]

    condenser_input_ids = {
        variable_id
        for pair in CONDENSER_COOLING_WATER_INPUTS.values()
        for variable_id in pair
    }

    modified_records = [
        record for record in synthetic_input_records
        if not (
            record["timestamp"] == missing_timestamp
            and record["variable_id"] in condenser_input_ids
        )
    ]

    with pytest.raises(
        ValueError,
        match="expected exactly one inlet record",
    ):
        generate_calculated_records(modified_records)


@pytest.mark.parametrize(
    "variable_id,equipment_id,incorrect_tag",
    [
        ("CND-004", "CON-001", "CON-TT-001"),
        ("CND-005", "CON-001", "CON-TT-002"),
    ],
)
def test_rejects_incorrect_condenser_input_tag(
    synthetic_input_records,
    variable_id,
    equipment_id,
    incorrect_tag,
):
    modified_records = [
        record.copy() for record in synthetic_input_records
    ]

    target = next(
        record for record in modified_records
        if record["variable_id"] == variable_id
        and record["equipment_id"] == equipment_id
    )

    target["tag_id"] = incorrect_tag

    with pytest.raises(ValueError, match="input tag ID must be"):
        generate_calculated_records(modified_records)
