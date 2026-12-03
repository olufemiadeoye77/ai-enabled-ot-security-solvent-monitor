"""Inspect synthetic process telemetry and report data quality."""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.data.data_quality import TelemetryQualityChecker
from scripts.generate_synthetic_telemetry import VARIABLES

TELEMETRY_PATH = (
    PROJECT_ROOT / "data" / "synthetic" / "process_telemetry.jsonl"
)

EXPECTED_VARIABLES = {
    variable["variable_id"] for variable in VARIABLES
}


def load_records(path: Path) -> list[dict]:
    """Load JSONL telemetry records."""

    with path.open(encoding="utf-8") as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


def main() -> None:
    records = load_records(TELEMETRY_PATH)

    checker = TelemetryQualityChecker(
        expected_variables=EXPECTED_VARIABLES,
        sampling_interval_minutes=5,
    )

    report = checker.check(records)

    print("\nINDUSTRIAL TELEMETRY DATA-QUALITY REPORT")
    print("=" * 45)
    print(f"Input file: {TELEMETRY_PATH.name}")
    print(f"Total records: {report['total_records']}")
    print(f"Schema-valid records: {report['valid_schema_records']}")
    print(f"Findings: {report['finding_count']}")
    print(
        "Quality check: "
        + ("PASSED" if report["quality_check_passed"] else "REVIEW REQUIRED")
    )

    if report["findings"]:
        print("\nFINDINGS")
        print("-" * 45)

        for finding in report["findings"]:
            print(f"Check: {finding['check']}")
            print(f"Record: {finding['record']}")
            print(f"Details: {finding['details']}")
            print("-" * 45)

    report_path = (
        PROJECT_ROOT / "data" / "synthetic" / "telemetry_quality_report.json"
    )

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"\nReport saved to: {report_path.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
