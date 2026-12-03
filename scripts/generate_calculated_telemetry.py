
"""Generate CALC-011 condenser cooling-water temperature-rise records.

The input records are synthetic measurements (classification S).
The output records are calculated values (classification C).

These outputs are illustrative and are not verified plant telemetry.
No live plant connection or control action is involved.
"""

import json
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data.process_calculations import (
    CONDENSER_COOLING_WATER_INPUTS,
    CONDENSER_COOLING_WATER_TAGS,
    calculate_condenser_cooling_water_temperature_rise,
)

from src.data.schema_validator import ProcessRecordValidator


INPUT_PATH = (
    PROJECT_ROOT / "data" / "synthetic" / "process_telemetry.jsonl"
)

OUTPUT_PATH = (
    PROJECT_ROOT / "data" / "synthetic" / "calculated_telemetry.jsonl"
)


def load_records(input_path: Path) -> list[dict[str, Any]]:
    """Load JSONL input records and reject malformed JSON."""

    records = []

    with input_path.open(encoding="utf-8") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            if not line.strip():
                continue

            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON on input line {line_number}."
                ) from exc

            if not isinstance(record, dict):
                raise ValueError(
                    f"Input line {line_number} must contain a JSON object."
                )

            records.append(record)

    return records


def generate_calculated_records(
    input_records: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Generate one CALC-011 output per condenser and timestamp."""

    validator = ProcessRecordValidator()

    indexed_records = defaultdict(list)

    for record in input_records:
        key = (
            record.get("variable_id"),
            record.get("equipment_id"),
            record.get("timestamp"),
        )
        indexed_records[key].append(record)

    condenser_input_ids = {
        variable_id
        for pair in CONDENSER_COOLING_WATER_INPUTS.values()
        for variable_id in pair
    }

    if not any(
        record.get("variable_id") in condenser_input_ids
        for record in input_records
    ):
        raise ValueError("No condenser cooling-water input records found.")

    timestamps = {
        record.get("timestamp")
        for record in input_records
        if record.get("timestamp")
    }

    calculated_records = []

    for timestamp in sorted(timestamps):
        for condenser_id, variable_pair in (
            CONDENSER_COOLING_WATER_INPUTS.items()
        ):
            inlet_id, outlet_id = variable_pair

            inlet_matches = indexed_records[
                (inlet_id, condenser_id, timestamp)
            ]
            outlet_matches = indexed_records[
                (outlet_id, condenser_id, timestamp)
            ]

            if len(inlet_matches) != 1:
                raise ValueError(
                    f"{condenser_id} at {timestamp}: expected exactly "
                    f"one inlet record for {inlet_id}; "
                    f"found {len(inlet_matches)}."
                )

            if len(outlet_matches) != 1:
                raise ValueError(
                    f"{condenser_id} at {timestamp}: expected exactly "
                    f"one outlet record for {outlet_id}; "
                    f"found {len(outlet_matches)}."
                )

            inlet_record = inlet_matches[0]
            outlet_record = outlet_matches[0]

            expected_inlet_tag, expected_outlet_tag = (
                CONDENSER_COOLING_WATER_TAGS[condenser_id]
            )

            for name, record, expected_tag in (
                ("Inlet", inlet_record, expected_inlet_tag),
                ("Outlet", outlet_record, expected_outlet_tag),
            ):
                if record.get("tag_id") != expected_tag:
                    raise ValueError(
                        f"{condenser_id} at {timestamp}: {name} "
                        f"input tag ID must be {expected_tag}; "
                        f"found {record.get('tag_id')}."
                    )

                if (
                    record.get("classification") != "S"
                    or record.get("source_mode") != "simulation"
                ):
                    raise ValueError(
                        f"{condenser_id} at {timestamp}: {name} "
                        "input must be simulated telemetry (S)."
                    )

                input_errors = validator.validate(record)
                if input_errors:
                    raise ValueError(
                        f"{condenser_id} at {timestamp}: invalid "
                        f"{name.lower()} input: {input_errors}"
                    )

            calculated_record = (
                calculate_condenser_cooling_water_temperature_rise(
                    condenser_id,
                    inlet_record,
                    outlet_record,
                )
            )

            output_errors = validator.validate(calculated_record)

            if output_errors:
                raise ValueError(
                    f"Invalid CALC-011 output for {condenser_id}: "
                    f"{output_errors}"
                )

            calculated_records.append(calculated_record)

    return calculated_records


def write_records_atomically(
    records: list[dict[str, Any]],
    output_path: Path,
) -> None:
    """Write validated records without leaving a partial output file."""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=output_path.parent,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)

            for record in records:
                temporary_file.write(
                    json.dumps(record, ensure_ascii=False) + "\n"
                )

        temporary_path.replace(output_path)

    except Exception:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
        raise


def main() -> None:
    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            f"Synthetic input file not found: {INPUT_PATH}"
        )

    input_records = load_records(INPUT_PATH)

    calculated_records = generate_calculated_records(input_records)

    expected_count = len(
        {
            record["timestamp"]
            for record in calculated_records
        }
    ) * len(CONDENSER_COOLING_WATER_INPUTS)

    if len(calculated_records) != expected_count:
        raise ValueError(
            "Calculated record count does not match the expected "
            "number of condenser results."
        )

    write_records_atomically(calculated_records, OUTPUT_PATH)

    period_count = len({
        record["timestamp"] for record in calculated_records
    })

    print(f"Input records: {len(input_records)}")
    print(f"Calculated records: {len(calculated_records)}")
    print(f"Condenser systems: {len(CONDENSER_COOLING_WATER_INPUTS)}")
    print(f"Sampling periods: {period_count}")
    print("Calculation: CALC-011")
    print("Input classification: SIMULATED (S)")
    print("Output classification: CALCULATED (C)")
    print(f"Output: {OUTPUT_PATH.relative_to(PROJECT_ROOT)}")
    print("Live plant connection: NONE")


if __name__ == "__main__":
    main()
