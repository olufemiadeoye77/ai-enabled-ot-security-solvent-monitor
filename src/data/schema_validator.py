"""Validation utilities for industrial process measurement records."""

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = PROJECT_ROOT / "data" / "schemas" / "process_measurement.schema.json"


class ProcessRecordValidator:
    """Load and apply the canonical process measurement JSON Schema."""

    def __init__(self, schema_path: Path = SCHEMA_PATH) -> None:
        self.schema_path = Path(schema_path)

        with self.schema_path.open(encoding="utf-8") as schema_file:
            self.schema = json.load(schema_file)

        Draft202012Validator.check_schema(self.schema)

        self.validator = Draft202012Validator(
            self.schema,
            format_checker=FormatChecker(),
        )

    def validate(self, record: dict[str, Any]) -> list[str]:
        """Return validation errors; an empty list means the record is valid."""

        errors = sorted(
            self.validator.iter_errors(record),
            key=lambda error: tuple(str(part) for part in error.absolute_path),
        )

        messages = []

        for error in errors:
            field = ".".join(str(part) for part in error.absolute_path)
            location = field or "record"
            messages.append(f"{location}: {error.message}")

        return messages

    def is_valid(self, record: dict[str, Any]) -> bool:
        """Return True when the record passes schema validation."""

        return not self.validate(record)
