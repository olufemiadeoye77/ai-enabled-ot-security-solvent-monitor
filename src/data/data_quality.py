"""Data-quality checks for industrial process telemetry."""

from collections import defaultdict
from datetime import datetime
from typing import Any

from src.data.schema_validator import ProcessRecordValidator


class TelemetryQualityChecker:
    """Check telemetry schema validity and dataset-level consistency."""

    def __init__(
        self,
        expected_variables: set[str],
        sampling_interval_minutes: int = 5,
    ) -> None:
        self.expected_variables = expected_variables
        self.sampling_interval_minutes = sampling_interval_minutes
        self.validator = ProcessRecordValidator()

    def check(self, records: list[dict[str, Any]]) -> dict[str, Any]:
        """Return record-level and dataset-level quality findings."""

        findings: list[dict[str, Any]] = []
        variable_timestamps: dict[str, set[str]] = defaultdict(set)
        period_variables: dict[str, set[str]] = defaultdict(set)
        previous_timestamps: dict[str, datetime] = {}

        seen_records: set[tuple[str, str]] = set()

        for index, record in enumerate(records):
            record_id = index + 1

            schema_errors = self.validator.validate(record)

            if schema_errors:
                findings.append({
                    "record": record_id,
                    "check": "SCHEMA_VALIDATION",
                    "details": schema_errors,
                })
                continue

            variable_id = record["variable_id"]
            timestamp_text = record["timestamp"]
            timestamp = datetime.fromisoformat(timestamp_text)

            duplicate_key = (variable_id, timestamp_text)

            if duplicate_key in seen_records:
                findings.append({
                    "record": record_id,
                    "check": "DUPLICATE_RECORD",
                    "details": (
                        f"Duplicate timestamp for {variable_id}: "
                        f"{timestamp_text}"
                    ),
                })

            seen_records.add(duplicate_key)
            variable_timestamps[variable_id].add(timestamp_text)

            period_variables[timestamp_text].add(variable_id)

            previous = previous_timestamps.get(variable_id)

            if previous is not None:
                interval_seconds = (
                    timestamp - previous
                ).total_seconds()

                expected_seconds = (
                    self.sampling_interval_minutes * 60
                )

                if interval_seconds > expected_seconds:
                    findings.append({
                        "record": record_id,
                        "check": "SAMPLING_GAP",
                        "details": (
                            f"{variable_id}: observed interval "
                            f"{interval_seconds / 60:.1f} minutes; "
                            f"expected {self.sampling_interval_minutes}"
                        ),
                    })

                elif interval_seconds <= 0:
                    findings.append({
                        "record": record_id,
                        "check": "TIMESTAMP_ORDER",
                        "details": (
                            f"{variable_id}: timestamp is not "
                            "strictly increasing"
                        ),
                    })

            if previous is None or timestamp > previous:
                previous_timestamps[variable_id] = timestamp

            ingestion_timestamp = datetime.fromisoformat(
                record["ingestion_timestamp"]
            )

            if ingestion_timestamp < timestamp:
                findings.append({
                    "record": record_id,
                    "check": "INGESTION_BEFORE_OBSERVATION",
                    "details": (
                        f"{variable_id}: ingestion timestamp "
                        "precedes observation timestamp"
                    ),
                })

            expected_status = record["quality_status"]
            flags = record["quality_flags"]

            if expected_status == "VALID" and flags:
                findings.append({
                    "record": record_id,
                    "check": "QUALITY_STATUS_FLAGS",
                    "details": (
                        f"{variable_id}: VALID record has quality flags"
                    ),
                })

        for timestamp, observed_variables in period_variables.items():
            missing_variables = (
                self.expected_variables - observed_variables
            )

            if missing_variables:
                findings.append({
                    "record": None,
                    "check": "MISSING_VARIABLES",
                    "details": {
                        "timestamp": timestamp,
                        "variables": sorted(missing_variables),
                    },
                })

        unexpected_variables = (
            set(variable_timestamps) - self.expected_variables
        )

        if unexpected_variables:
            findings.append({
                "record": None,
                "check": "UNEXPECTED_VARIABLES",
                "details": sorted(unexpected_variables),
            })

        return {
            "total_records": len(records),
            "valid_schema_records": (
                len(records)
                - sum(
                    finding["check"] == "SCHEMA_VALIDATION"
                    for finding in findings
                )
            ),
            "finding_count": len(findings),
            "findings": findings,
            "quality_check_passed": not findings,
        }
