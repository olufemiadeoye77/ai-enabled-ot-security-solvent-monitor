"""Engineering calculations for industrial process monitoring."""

import math
from datetime import datetime
from typing import Any


RATED_CAPACITY_TPD = 50.0
HOURS_PER_DAY = 24.0

CONDENSER_COOLING_WATER_INPUTS = {
    "CON-001": ("CND-004", "CND-005"),
    "CON-002": ("CND-015", "CND-016"),
    "CON-003": ("CND-017", "CND-018"),
    "CON-004": ("CND-019", "CND-020"),
    "CON-005": ("CND-021", "CND-022"),
}

CONDENSER_COOLING_WATER_TAGS = {
    "CON-001": ("CON-TT-003", "CON-TT-004"),
    "CON-002": ("CON-TT-013", "CON-TT-014"),
    "CON-003": ("CON-TT-015", "CON-TT-016"),
    "CON-004": ("CON-TT-017", "CON-TT-018"),
    "CON-005": ("CON-TT-019", "CON-TT-020"),
}

def calculate_plant_utilization(
    actual_throughput: float,
    throughput_unit: str,
    reporting_period: str,
) -> dict[str, Any]:
    """
    Calculate plant utilization against the 50 TPD design capacity.

    Hourly basis:
        Actual throughput (tonnes/hour)
        / (50 tonnes/day / 24 hours/day) * 100

    Daily basis:
        Actual PKC processed (tonnes/day)
        / 50 tonnes/day * 100
    """

    if isinstance(actual_throughput, bool) or not isinstance(
        actual_throughput, (int, float)
    ):
        raise ValueError("Throughput must be a numeric value.")

    if not math.isfinite(actual_throughput) or actual_throughput < 0:
        raise ValueError("Throughput must be finite and non-negative.")

    if not isinstance(reporting_period, str) or not reporting_period.strip():
        raise ValueError("A reporting period must be provided.")

    if throughput_unit == "tonnes/hour":
        rated_hourly_capacity = RATED_CAPACITY_TPD / HOURS_PER_DAY

        utilization = (
            actual_throughput / rated_hourly_capacity
        ) * 100

        formula_basis = (
            "Actual hourly throughput / (50 TPD / 24 hours) * 100"
        )

    elif throughput_unit == "tonnes/day":
        utilization = (
            actual_throughput / RATED_CAPACITY_TPD
        ) * 100

        formula_basis = (
            "Actual daily PKC processed / 50 TPD * 100"
        )

    else:
        raise ValueError(
            "Throughput unit must be 'tonnes/hour' or 'tonnes/day'."
        )

    return {
        "calculation_id": "CALC-001",
        "variable_id": "PRD-005",
        "value": utilization,
        "unit": "%",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "input_throughput": actual_throughput,
        "input_unit": throughput_unit,
        "rated_capacity_tpd": RATED_CAPACITY_TPD,
        "formula_basis": formula_basis,
    }
def calculate_fresh_solvent_makeup_intensity(
    fresh_solvent_makeup_litres: float,
    pkc_processed_tonnes: float,
    reporting_period: str,
    production_reporting_period: str,
) -> dict[str, Any]:
    """
    Calculate fresh solvent makeup intensity in litres per tonne.

    CALC-002:
        Fresh solvent makeup (L) / PKC processed (tonnes)
    """

    inputs = {
        "Fresh solvent makeup": fresh_solvent_makeup_litres,
        "PKC processed": pkc_processed_tonnes,
    }

    for name, value in inputs.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and non-negative.")

    if pkc_processed_tonnes == 0:
        raise ValueError("PKC processed must be greater than zero.")

    if (
        not isinstance(reporting_period, str)
        or not reporting_period.strip()
        or not isinstance(production_reporting_period, str)
        or not production_reporting_period.strip()
    ):
        raise ValueError("Both reporting periods must be provided.")

    if reporting_period != production_reporting_period:
        raise ValueError(
            "Fresh solvent makeup and PKC processed must "
            "cover the same reporting period."
        )

    intensity = (
        fresh_solvent_makeup_litres / pkc_processed_tonnes
    )

    return {
        "calculation_id": "CALC-002",
        "variable_id": "SLV-002",
        "value": intensity,
        "unit": "L/tonne",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "fresh_solvent_makeup_litres": fresh_solvent_makeup_litres,
        "pkc_processed_tonnes": pkc_processed_tonnes,
        "formula_basis": (
            "Fresh solvent makeup (L) / PKC processed (tonnes)"
        ),
    }
def calculate_apparent_oil_removal_efficiency(
    pkc_feed_mass_tonnes: float,
    feed_oil_percentage: float,
    desolventised_meal_mass_tonnes: float,
    residual_oil_percentage: float,
    reporting_period: str,
    feed_measurement_period: str,
    meal_measurement_period: str,
    measurement_bases_compatible: bool,
    basis_reference: str,
) -> dict[str, Any]:
    """
    Calculate apparent oil removal efficiency.

    CALC-003:
        Feed oil input = PKC feed mass * feed oil fraction
        Residual oil = meal mass * residual oil fraction

        Efficiency = (feed oil input - residual oil)
                     / feed oil input * 100

    This indicator does not independently establish recovered
    oil production.
    """

    inputs = {
        "PKC feed mass": pkc_feed_mass_tonnes,
        "Feed oil percentage": feed_oil_percentage,
        "Desolventised meal mass": desolventised_meal_mass_tonnes,
        "Residual oil percentage": residual_oil_percentage,
    }

    for name, value in inputs.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and non-negative.")

    if pkc_feed_mass_tonnes == 0:
        raise ValueError("PKC feed mass must be greater than zero.")

    if desolventised_meal_mass_tonnes == 0:
        raise ValueError(
            "Desolventised meal mass must be greater than zero."
        )

    if not 0 < feed_oil_percentage <= 100:
        raise ValueError("Feed oil percentage must be greater than zero and at most 100.")

    if not 0 <= residual_oil_percentage <= 100:
        raise ValueError("Residual oil percentage must be between 0 and 100.")

    periods = [
        reporting_period,
        feed_measurement_period,
        meal_measurement_period,
    ]

    if any(
        not isinstance(period, str) or not period.strip()
        for period in periods
    ):
        raise ValueError("All reporting and measurement periods are required.")

    if not (
        reporting_period
        == feed_measurement_period
        == meal_measurement_period
    ):
        raise ValueError(
            "Feed, meal and reporting periods must match."
        )

    if measurement_bases_compatible is not True:
        raise ValueError(
            "Compatible feed and meal mass and analytical bases "
            "must be confirmed before calculation."
        )

    if not isinstance(basis_reference, str) or not basis_reference.strip():
        raise ValueError(
            "A reference describing the measurement basis is required."
        )

    feed_oil_input_mass = (
        pkc_feed_mass_tonnes * feed_oil_percentage / 100
    )

    residual_oil_mass = (
        desolventised_meal_mass_tonnes
        * residual_oil_percentage / 100
    )

    efficiency = (
        (feed_oil_input_mass - residual_oil_mass)
        / feed_oil_input_mass
    ) * 100

    return {
        "calculation_id": "CALC-003",
        "variable_id": "EXT-009",
        "value": efficiency,
        "unit": "%",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "feed_oil_input_mass_tonnes": feed_oil_input_mass,
        "residual_oil_mass_tonnes": residual_oil_mass,
        "measurement_basis_compatible": True,
        "basis_reference": basis_reference,
        "formula_basis": (
            "(Feed oil input mass - Residual oil mass) "
            "/ Feed oil input mass * 100"
        ),
        "interpretation": (
            "Apparent oil removal indicator; "
            "not an independent measurement of recovered oil production."
        ),
    }
def calculate_gross_solvent_circulation_intensity(
    gross_solvent_circulation_litres: float,
    pkc_processed_tonnes: float,
    reporting_period: str,
    circulation_reporting_period: str,
    production_reporting_period: str,
    measurement_basis_reference: str,
) -> dict[str, Any]:
    """
    Calculate gross solvent circulation intensity.

    CALC-004:
        Gross solvent circulation (L) / PKC processed (tonnes)

    Gross internal solvent circulation is distinct from fresh
    solvent makeup. Internal circulation must not be counted
    as external solvent consumption.
    """

    inputs = {
        "Gross solvent circulation": gross_solvent_circulation_litres,
        "PKC processed": pkc_processed_tonnes,
    }

    for name, value in inputs.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and non-negative.")

    if pkc_processed_tonnes == 0:
        raise ValueError("PKC processed must be greater than zero.")

    periods = [
        reporting_period,
        circulation_reporting_period,
        production_reporting_period,
    ]

    if any(
        not isinstance(period, str) or not period.strip()
        for period in periods
    ):
        raise ValueError("All reporting periods must be provided.")

    if not (
        reporting_period
        == circulation_reporting_period
        == production_reporting_period
    ):
        raise ValueError(
            "Gross solvent circulation and PKC processed "
            "must cover the same reporting period."
        )

    if (
        not isinstance(measurement_basis_reference, str)
        or not measurement_basis_reference.strip()
    ):
        raise ValueError(
            "A gross circulation measurement basis reference is required."
        )

    intensity = (
        gross_solvent_circulation_litres
        / pkc_processed_tonnes
    )

    return {
        "calculation_id": "CALC-004",
        "variable_id": "SLV-006",
        "value": intensity,
        "unit": "L/tonne",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "gross_solvent_circulation_litres": (
            gross_solvent_circulation_litres
        ),
        "pkc_processed_tonnes": pkc_processed_tonnes,
        "measurement_basis_reference": measurement_basis_reference,
        "formula_basis": (
            "Gross solvent circulation (L) / PKC processed (tonnes)"
        ),
        "interpretation": (
            "Gross internal solvent circulation intensity; "
            "not fresh solvent makeup intensity."
        ),
    }
def calculate_unaccounted_solvent(
    opening_inventory_litres: float,
    external_receipts_litres: float,
    transfers_in_litres: float,
    closing_inventory_litres: float,
    accounted_external_outputs_litres: float,
    transfers_out_litres: float,
    reporting_period: str,
    input_reporting_periods: dict[str, str],
    accounting_boundary_reference: str,
    inventory_measurement_basis_reference: str,
    external_outputs_aggregation_reference: str,
) -> dict[str, Any]:
    """
    Calculate tank-inventory-based unaccounted solvent.

    CALC-005:

        Opening inventory
        + External receipts
        + Transfers in
        - Closing inventory
        - Accounted external outputs
        - Transfers out

    This is an accounting discrepancy, not a confirmed physical
    solvent loss.

    Solvent held inside process equipment and pipework is
    unquantified and excluded from measured tank inventory.
    Changes in process hold-up may therefore contribute to
    the calculated discrepancy.
    """

    inputs = {
        "Opening inventory": opening_inventory_litres,
        "External receipts": external_receipts_litres,
        "Transfers in": transfers_in_litres,
        "Closing inventory": closing_inventory_litres,
        "Accounted external outputs": accounted_external_outputs_litres,
        "Transfers out": transfers_out_litres,
    }

    for name, value in inputs.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be numeric.")

        if not math.isfinite(value) or value < 0:
            raise ValueError(f"{name} must be finite and non-negative.")

    if not isinstance(reporting_period, str) or not reporting_period.strip():
        raise ValueError("A reporting period must be provided.")

    required_period_keys = set(inputs)

    if not isinstance(input_reporting_periods, dict):
        raise ValueError("Input reporting periods must be provided as a dictionary.")

    if set(input_reporting_periods) != required_period_keys:
        raise ValueError(
            "Reporting periods must be provided for every reconciliation input."
        )

    for name, period in input_reporting_periods.items():
        if not isinstance(period, str) or not period.strip():
            raise ValueError(
                f"Reporting period for {name} must be provided."
            )

        if period != reporting_period:
            raise ValueError(
                f"{name} must cover the same reporting period."
            )

    references = {
        "Accounting boundary reference": accounting_boundary_reference,
        "Inventory measurement basis reference": (
            inventory_measurement_basis_reference
        ),
        "External outputs aggregation reference": (
            external_outputs_aggregation_reference
        ),
    }

    for name, reference in references.items():
        if not isinstance(reference, str) or not reference.strip():
            raise ValueError(f"{name} must be provided.")

    unaccounted_solvent = (
        opening_inventory_litres
        + external_receipts_litres
        + transfers_in_litres
        - closing_inventory_litres
        - accounted_external_outputs_litres
        - transfers_out_litres
    )

    return {
        "calculation_id": "CALC-005",
        "variable_id": "SLV-010",
        "value": unaccounted_solvent,
        "unit": "L",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "opening_inventory_litres": opening_inventory_litres,
        "external_receipts_litres": external_receipts_litres,
        "transfers_in_litres": transfers_in_litres,
        "closing_inventory_litres": closing_inventory_litres,
        "accounted_external_outputs_litres": (
            accounted_external_outputs_litres
        ),
        "transfers_out_litres": transfers_out_litres,
        "accounting_boundary_reference": accounting_boundary_reference,
        "inventory_measurement_basis_reference": (
            inventory_measurement_basis_reference
        ),
        "external_outputs_aggregation_reference": (
            external_outputs_aggregation_reference
        ),
        "inventory_scope": "Storage tank inventory only",
        "process_hold_up_quantified": False,
        "interpretation": (
            "Tank-inventory-based accounting discrepancy. "
            "Not a confirmed physical solvent loss or gain. "
            "Unquantified process and pipework hold-up changes "
            "may contribute to the discrepancy."
        ),
        "formula_basis": (
            "Opening inventory + External receipts + Transfers in "
            "- Closing inventory - Accounted external outputs "
            "- Transfers out"
        ),
    }
def calculate_unaccounted_solvent_intensity(
    unaccounted_solvent_result: dict[str, Any],
    pkc_processed_tonnes: float,
    reporting_period: str,
    production_reporting_period: str,
) -> dict[str, Any]:
    """
    Calculate unaccounted solvent intensity.

    CALC-006:

        Unaccounted solvent (L) / PKC processed (tonnes)

    The underlying CALC-005 result must be valid and cover
    the same reporting period as PKC production.

    The numerical sign must be preserved.
    """

    if not isinstance(unaccounted_solvent_result, dict):
        raise ValueError(
            "A valid CALC-005 result must be provided."
        )

    required_fields = {
        "calculation_id": "CALC-005",
        "variable_id": "SLV-010",
        "unit": "L",
        "classification": "C",
        "source_mode": "calculation",
    }

    for field, expected_value in required_fields.items():
        if unaccounted_solvent_result.get(field) != expected_value:
            raise ValueError(
                f"Underlying result has an invalid {field}."
            )

    unaccounted_solvent = unaccounted_solvent_result.get("value")

    if (
        isinstance(unaccounted_solvent, bool)
        or not isinstance(unaccounted_solvent, (int, float))
        or not math.isfinite(unaccounted_solvent)
    ):
        raise ValueError(
            "Unaccounted solvent result must be finite and numeric."
        )

    if (
        not isinstance(reporting_period, str)
        or not reporting_period.strip()
    ):
        raise ValueError("A reporting period must be provided.")

    if (
        not isinstance(production_reporting_period, str)
        or not production_reporting_period.strip()
    ):
        raise ValueError(
            "Production reporting period must be provided."
        )

    if unaccounted_solvent_result.get("reporting_period") != reporting_period:
        raise ValueError(
            "CALC-005 result must cover the specified reporting period."
        )

    if production_reporting_period != reporting_period:
        raise ValueError(
            "PKC production must cover the same reporting period."
        )

    if (
        isinstance(pkc_processed_tonnes, bool)
        or not isinstance(pkc_processed_tonnes, (int, float))
        or not math.isfinite(pkc_processed_tonnes)
        or pkc_processed_tonnes <= 0
    ):
        raise ValueError(
            "PKC processed tonnes must be finite and greater than zero."
        )

    intensity = unaccounted_solvent / pkc_processed_tonnes

    return {
        "calculation_id": "CALC-006",
        "variable_id": "SLV-011",
        "value": intensity,
        "unit": "L/tonne",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": reporting_period,
        "unaccounted_solvent_litres": unaccounted_solvent,
        "pkc_processed_tonnes": pkc_processed_tonnes,
        "interpretation": (
            "Tank-inventory-based unaccounted solvent intensity. "
            "Not confirmation of physical solvent loss or gain. "
            "The numerical sign is retained."
        ),
        "formula_basis": (
            "Unaccounted solvent (L) / PKC processed (tonnes)"
        ),
    }
def calculate_condenser_cooling_water_temperature_rise(
    condenser_equipment_id: str,
    inlet_record: dict[str, Any],
    outlet_record: dict[str, Any],
) -> dict[str, Any]:
    """
    Calculate cooling-water temperature rise across an individual condenser.

    CALC-011:
        Cooling-water outlet temperature
        - Cooling-water inlet temperature

    Each condenser produces a separate calculated result.
    """

    if condenser_equipment_id not in CONDENSER_COOLING_WATER_INPUTS:
        raise ValueError("Unsupported condenser equipment ID.")

    expected_inlet_id, expected_outlet_id = (
        CONDENSER_COOLING_WATER_INPUTS[condenser_equipment_id]
    )
    expected_inlet_tag, expected_outlet_tag = (
        CONDENSER_COOLING_WATER_TAGS[condenser_equipment_id]
    )

    if not isinstance(inlet_record, dict) or not isinstance(
        outlet_record, dict
    ):
        raise ValueError("Both input records must be dictionaries.")

    if inlet_record.get("variable_id") != expected_inlet_id:
        raise ValueError("Incorrect cooling-water inlet variable ID.")

    if outlet_record.get("variable_id") != expected_outlet_id:
        raise ValueError("Incorrect cooling-water outlet variable ID.")

    if inlet_record.get("tag_id") != expected_inlet_tag:
        raise ValueError("Incorrect cooling-water inlet tag ID.")

    if outlet_record.get("tag_id") != expected_outlet_tag:
        raise ValueError("Incorrect cooling-water outlet tag ID.")

    for name, record in (
        ("Inlet", inlet_record),
        ("Outlet", outlet_record),
    ):
        if record.get("equipment_id") != condenser_equipment_id:
            raise ValueError(
                f"{name} measurement belongs to a different condenser."
            )

        if record.get("unit") != "°C":
            raise ValueError(
                f"{name} measurement must use degrees Celsius."
            )

        if record.get("quality_status") != "VALID":
            raise ValueError(
                f"{name} measurement quality status must be VALID."
            )

        if record.get("quality_flags") != []:
            raise ValueError(
                f"{name} measurement must have no quality flags."
            )

        if record.get("classification") not in ("M", "S"):
            raise ValueError(
                f"{name} measurement must be measured or simulated."
            )

        value = record.get("value")

        if isinstance(value, bool) or not isinstance(
            value, (int, float)
        ):
            raise ValueError(
                f"{name} measurement value must be numeric."
            )

        if not math.isfinite(value):
            raise ValueError(
                f"{name} measurement value must be finite."
            )

        timestamp = record.get("timestamp")

        if not isinstance(timestamp, str) or not timestamp.strip():
            raise ValueError(
                f"{name} measurement timestamp is required."
            )

        try:
            parsed_timestamp = datetime.fromisoformat(timestamp)
        except ValueError as exc:
            raise ValueError(
                f"{name} measurement timestamp is invalid."
            ) from exc

        if (
            parsed_timestamp.tzinfo is None
            or parsed_timestamp.utcoffset() is None
        ):
            raise ValueError(
                f"{name} measurement timestamp must include a timezone offset."
            )

    if inlet_record["timestamp"] != outlet_record["timestamp"]:
        raise ValueError(
            "Inlet and outlet measurements must have matching timestamps."
        )

    temperature_rise = (
        outlet_record["value"] - inlet_record["value"]
    )

    return {
        "variable_id": "CND-023",
        "equipment_id": condenser_equipment_id,
        "tag_id": None,
        "timestamp": inlet_record["timestamp"],
        "ingestion_timestamp": datetime.now().astimezone().isoformat(),
        "value": round(temperature_rise, 3),
        "unit": "°C",
        "classification": "C",
        "source_mode": "calculation",
        "source_id": "CALC-011",
        "quality_status": "VALID",
        "quality_flags": [],
        "reporting_period": None,
        "calculation_reference": "CALC-011",
    }
