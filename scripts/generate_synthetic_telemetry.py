
"""Generate synthetic process telemetry for the PKC solvent extraction project.

All generated measurements are simulated and must not be represented
as verified plant instrumentation or live plant telemetry.
"""

import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = PROJECT_ROOT / "data" / "synthetic" / "process_telemetry.jsonl"

SOURCE_ID = "SYNTHETIC-TELEMETRY-GENERATOR"

VARIABLES = [
    {
        "variable_id": "PRD-001",
        "equipment_id": "FEE-001",
        "tag_id": "FEE-FT-001",
        "unit": "tonnes/hour",
        "base": 2.0,
        "variation": 0.15,
    },
    {
        "variable_id": "EXT-001",
        "equipment_id": "EXT-001",
        "tag_id": "EXT-TT-001",
        "unit": "°C",
        "base": 55.0,
        "variation": 1.5,
    },
    {
        "variable_id": "EXT-003",
        "equipment_id": "EXT-001",
        "tag_id": "EXT-MT-001",
        "unit": "A",
        "base": 18.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-001",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-001",
        "unit": "°C",
        "base": 65.0,
        "variation": 2.0,
    },
    {
        "variable_id": "CND-002",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-002",
        "unit": "°C",
        "base": 35.0,
        "variation": 1.5,
    },
    {
        "variable_id": "CND-003",
        "equipment_id": "CON-001",
        "tag_id": "CON-PT-001",
        "unit": "kPa",
        "base": 20.0,
        "variation": 0.5,
    },
    {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-003",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-004",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CWT-001",
        "equipment_id": "CWT-001",
        "tag_id": "CWT-TT-001",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CWT-002",
        "equipment_id": "CWT-001",
        "tag_id": "CWT-TT-002",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },
    {
        "variable_id": "SLV-003",
        "equipment_id": "TNK-001",
        "tag_id": "SOL-LT-001",
        "unit": "%",
        "base": 70.0,
        "variation": 2.0,
    },
    # Desolventizer condenser cooling-water temperatures.
    {
        "variable_id": "CND-015",
        "equipment_id": "CON-002",
        "tag_id": "CON-TT-013",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-016",
        "equipment_id": "CON-002",
        "tag_id": "CON-TT-014",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },

    # First-stage evaporator condenser process-side temperatures.
    {
        "variable_id": "CND-009",
        "equipment_id": "CON-003",
        "tag_id": "CON-TT-007",
        "unit": "°C",
        "base": 65.0,
        "variation": 2.0,
    },
    {
        "variable_id": "CND-010",
        "equipment_id": "CON-003",
        "tag_id": "CON-TT-008",
        "unit": "°C",
        "base": 35.0,
        "variation": 1.5,
    },

    # Second-stage evaporator condenser process-side temperatures.
    {
        "variable_id": "CND-011",
        "equipment_id": "CON-004",
        "tag_id": "CON-TT-009",
        "unit": "°C",
        "base": 65.0,
        "variation": 2.0,
    },
    {
        "variable_id": "CND-012",
        "equipment_id": "CON-004",
        "tag_id": "CON-TT-010",
        "unit": "°C",
        "base": 35.0,
        "variation": 1.5,
    },

    # Stripper condenser process-side temperatures.
    {
        "variable_id": "CND-013",
        "equipment_id": "CON-005",
        "tag_id": "CON-TT-011",
        "unit": "°C",
        "base": 65.0,
        "variation": 2.0,
    },
    {
        "variable_id": "CND-014",
        "equipment_id": "CON-005",
        "tag_id": "CON-TT-012",
        "unit": "°C",
        "base": 35.0,
        "variation": 1.5,
    },

    # First-stage evaporator condenser cooling-water temperatures.
    {
        "variable_id": "CND-017",
        "equipment_id": "CON-003",
        "tag_id": "CON-TT-015",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-018",
        "equipment_id": "CON-003",
        "tag_id": "CON-TT-016",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },

    # Second-stage evaporator condenser cooling-water temperatures.
    {
        "variable_id": "CND-019",
        "equipment_id": "CON-004",
        "tag_id": "CON-TT-017",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-020",
        "equipment_id": "CON-004",
        "tag_id": "CON-TT-018",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },

    # Stripper condenser cooling-water temperatures.
    {
        "variable_id": "CND-021",
        "equipment_id": "CON-005",
        "tag_id": "CON-TT-019",
        "unit": "°C",
        "base": 29.0,
        "variation": 1.0,
    },
    {
        "variable_id": "CND-022",
        "equipment_id": "CON-005",
        "tag_id": "CON-TT-020",
        "unit": "°C",
        "base": 34.0,
        "variation": 1.0,
    },

    # Desolventizer condenser process-side temperatures.
    {
        "variable_id": "CND-007",
        "equipment_id": "CON-002",
        "tag_id": "CON-TT-005",
        "unit": "°C",
        "base": 65.0,
        "variation": 2.0,
    },
    {
        "variable_id": "CND-008",
        "equipment_id": "CON-002",
        "tag_id": "CON-TT-006",
        "unit": "°C",
        "base": 35.0,
        "variation": 1.5,
    },
]


def generate_records(
    periods: int,
    interval_minutes: int,
    start_time: datetime,
) -> list[dict[str, Any]]:
    """Generate simulated records for each variable and time interval."""

    if start_time.tzinfo is None or start_time.utcoffset() is None:
        raise ValueError("start_time must be timezone-aware.")

    records = []

    for period in range(periods):
        timestamp = start_time + timedelta(
            minutes=period * interval_minutes
        )
        ingestion_timestamp = datetime.now(timezone.utc).isoformat()

        for variable in VARIABLES:
            # Deterministic variation keeps initial tests reproducible.
            offset = ((period % 5) - 2) / 2
            value = variable["base"] + (
                offset * variable["variation"]
            )

            records.append(
                {
                    "variable_id": variable["variable_id"],
                    "equipment_id": variable["equipment_id"],
                    "tag_id": variable["tag_id"],
                    "timestamp": timestamp.isoformat(),
                    "ingestion_timestamp": ingestion_timestamp,
                    "value": round(value, 3),
                    "unit": variable["unit"],
                    "classification": "S",
                    "source_mode": "simulation",
                    "source_id": SOURCE_ID,
                    "quality_status": "VALID",
                    "quality_flags": [],
                    "reporting_period": None,
                    "calculation_reference": None,
                }
            )

    return records


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate synthetic industrial process telemetry."
    )
    parser.add_argument(
        "--periods",
        type=int,
        default=12,
        help="Number of sampling periods (default: 12).",
    )
    parser.add_argument(
        "--interval-minutes",
        type=int,
        default=5,
        help="Sampling interval in minutes (default: 5).",
    )
    args = parser.parse_args()

    if args.periods < 1:
        parser.error("--periods must be at least 1.")

    if args.interval_minutes < 1:
        parser.error("--interval-minutes must be at least 1.")

    start_time = (
        datetime.now(timezone.utc).replace(second=0, microsecond=0)
        - timedelta(minutes=(args.periods - 1) * args.interval_minutes)
    )

    records = generate_records(
        periods=args.periods,
        interval_minutes=args.interval_minutes,
        start_time=start_time,
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = OUTPUT_PATH.with_suffix(
        OUTPUT_PATH.suffix + ".tmp"
    )

    try:
        with temporary_path.open("w", encoding="utf-8", newline="\n") as output_file:
            for record in records:
                output_file.write(
                    json.dumps(record, ensure_ascii=False) + "\n"
                )

        temporary_path.replace(OUTPUT_PATH)

    finally:
        if temporary_path.exists():
            temporary_path.unlink()

    print(f"Generated records: {len(records)}")
    print(f"Variables: {len(VARIABLES)}")
    print(f"Sampling interval: {args.interval_minutes} minutes")
    print(f"Output: {OUTPUT_PATH.relative_to(PROJECT_ROOT)}")
    print("Classification: SIMULATED (S)")
    print("Live plant connection: NONE")


if __name__ == "__main__":
    main()
