import pytest

from src.data.schema_validator import ProcessRecordValidator

from src.data.process_calculations import (
    calculate_plant_utilization,
    calculate_fresh_solvent_makeup_intensity,
    calculate_apparent_oil_removal_efficiency,
    calculate_gross_solvent_circulation_intensity,
    calculate_unaccounted_solvent,
    calculate_unaccounted_solvent_intensity,
    calculate_condenser_cooling_water_temperature_rise,
)

def test_hourly_plant_utilization():
    result = calculate_plant_utilization(
        actual_throughput=2.0,
        throughput_unit="tonnes/hour",
        reporting_period="2026-11-26T10:00:00+01:00",
    )

    assert result["calculation_id"] == "CALC-001"
    assert result["variable_id"] == "PRD-005"
    assert result["value"] == pytest.approx(96.0)
    assert result["unit"] == "%"
    assert result["classification"] == "C"


def test_daily_plant_utilization():
    result = calculate_plant_utilization(
        actual_throughput=40.0,
        throughput_unit="tonnes/day",
        reporting_period="2026-11-26",
    )

    assert result["value"] == pytest.approx(80.0)


def test_utilization_can_exceed_100_percent():
    result = calculate_plant_utilization(
        actual_throughput=2.5,
        throughput_unit="tonnes/hour",
        reporting_period="2026-11-26T10:00:00+01:00",
    )

    assert result["value"] > 100


@pytest.mark.parametrize(
    "throughput",
    [-1, float("inf"), float("-inf"), float("nan"), True],
)
def test_rejects_invalid_throughput(throughput):
    with pytest.raises(ValueError):
        calculate_plant_utilization(
            actual_throughput=throughput,
            throughput_unit="tonnes/hour",
            reporting_period="2026-11-26T10:00:00+01:00",
        )


def test_rejects_unsupported_unit():
    with pytest.raises(ValueError):
        calculate_plant_utilization(
            actual_throughput=2.0,
            throughput_unit="kg/hour",
            reporting_period="2026-11-26T10:00:00+01:00",
        )


def test_rejects_missing_reporting_period():
    with pytest.raises(ValueError):
        calculate_plant_utilization(
            actual_throughput=2.0,
            throughput_unit="tonnes/hour",
            reporting_period="",
        )
def test_fresh_solvent_makeup_intensity():
    result = calculate_fresh_solvent_makeup_intensity(
        fresh_solvent_makeup_litres=3100,
        pkc_processed_tonnes=10,
        reporting_period="2026-11-26",
        production_reporting_period="2026-11-26",
    )

    assert result["calculation_id"] == "CALC-002"
    assert result["variable_id"] == "SLV-002"
    assert result["value"] == pytest.approx(310.0)
    assert result["unit"] == "L/tonne"
    assert result["classification"] == "C"


def test_rejects_zero_production_for_solvent_intensity():
    with pytest.raises(ValueError):
        calculate_fresh_solvent_makeup_intensity(
            fresh_solvent_makeup_litres=3100,
            pkc_processed_tonnes=0,
            reporting_period="2026-11-26",
            production_reporting_period="2026-11-26",
        )


def test_rejects_mismatched_reporting_periods():
    with pytest.raises(ValueError):
        calculate_fresh_solvent_makeup_intensity(
            fresh_solvent_makeup_litres=3100,
            pkc_processed_tonnes=10,
            reporting_period="2026-11-26",
            production_reporting_period="2026-11-25",
        )


@pytest.mark.parametrize(
    "solvent,production",
    [
        (-1, 10),
        (3100, -1),
        (float("inf"), 10),
        (3100, float("nan")),
        (True, 10),
    ],
)
def test_rejects_invalid_solvent_intensity_inputs(solvent, production):
    with pytest.raises(ValueError):
        calculate_fresh_solvent_makeup_intensity(
            fresh_solvent_makeup_litres=solvent,
            pkc_processed_tonnes=production,
            reporting_period="2026-11-26",
            production_reporting_period="2026-11-26",
        )
def test_calculate_apparent_oil_removal_efficiency():
    result = calculate_apparent_oil_removal_efficiency(
        pkc_feed_mass_tonnes=10,
        feed_oil_percentage=20,
        desolventised_meal_mass_tonnes=8,
        residual_oil_percentage=2,
        reporting_period="2026-11-01",
        feed_measurement_period="2026-11-01",
        meal_measurement_period="2026-11-01",
        measurement_bases_compatible=True,
        basis_reference="Compatible mass and laboratory measurement bases",
    )

    assert result["calculation_id"] == "CALC-003"
    assert result["variable_id"] == "EXT-009"
    assert result["feed_oil_input_mass_tonnes"] == 2.0
    assert result["residual_oil_mass_tonnes"] == 0.16
    assert result["value"] == 92.0
    assert result["classification"] == "C"


def test_calculate_apparent_oil_removal_efficiency_rejects_zero_feed_mass():
    with pytest.raises(ValueError):
        calculate_apparent_oil_removal_efficiency(
            0, 20, 8, 2, "2026-11-01", "2026-11-01",
            "2026-11-01", True, "Compatible measurement bases"
        )


def test_calculate_apparent_oil_removal_efficiency_rejects_zero_feed_oil_percentage():
    with pytest.raises(ValueError):
        calculate_apparent_oil_removal_efficiency(
            10, 0, 8, 2, "2026-11-01", "2026-11-01",
            "2026-11-01", True, "Compatible measurement bases"
        )


def test_calculate_apparent_oil_removal_efficiency_rejects_incompatible_bases():
    with pytest.raises(ValueError):
        calculate_apparent_oil_removal_efficiency(
            10, 20, 8, 2, "2026-11-01", "2026-11-01",
            "2026-11-01", False, "Measurement bases not confirmed"
        )


def test_calculate_apparent_oil_removal_efficiency_rejects_mismatched_periods():
    with pytest.raises(ValueError):
        calculate_apparent_oil_removal_efficiency(
            10, 20, 8, 2, "2026-11-01", "2026-11-01",
            "2026-11-02", True, "Compatible measurement bases"
        )


def test_calculate_apparent_oil_removal_efficiency_rejects_missing_basis_reference():
    with pytest.raises(ValueError):
        calculate_apparent_oil_removal_efficiency(
            10, 20, 8, 2, "2026-11-01", "2026-11-01",
            "2026-11-01", True, " "
        )
def test_gross_solvent_circulation_intensity():
    result = calculate_gross_solvent_circulation_intensity(
        gross_solvent_circulation_litres=10000,
        pkc_processed_tonnes=10,
        reporting_period="2026-11-26",
        circulation_reporting_period="2026-11-26",
        production_reporting_period="2026-11-26",
        measurement_basis_reference="Approved circulation measurement basis",
    )

    assert result["calculation_id"] == "CALC-004"
    assert result["variable_id"] == "SLV-006"
    assert result["value"] == 1000.0
    assert result["unit"] == "L/tonne"
    assert result["classification"] == "C"


def test_gross_solvent_circulation_rejects_zero_production():
    with pytest.raises(ValueError):
        calculate_gross_solvent_circulation_intensity(
            10000, 0, "2026-11-26", "2026-11-26",
            "2026-11-26", "Approved measurement basis"
        )


def test_gross_solvent_circulation_rejects_mismatched_periods():
    with pytest.raises(ValueError):
        calculate_gross_solvent_circulation_intensity(
            10000, 10, "2026-11-26", "2026-11-26",
            "2026-11-27", "Approved measurement basis"
        )


def test_gross_solvent_circulation_rejects_missing_basis_reference():
    with pytest.raises(ValueError):
        calculate_gross_solvent_circulation_intensity(
            10000, 10, "2026-11-26", "2026-11-26",
            "2026-11-26", " "
        )


@pytest.mark.parametrize(
    "circulation,production",
    [
        (-1, 10),
        (10000, -1),
        (float("inf"), 10),
        (10000, float("nan")),
        (True, 10),
    ],
)
def test_gross_solvent_circulation_rejects_invalid_inputs(
    circulation, production
):
    with pytest.raises(ValueError):
        calculate_gross_solvent_circulation_intensity(
            circulation, production, "2026-11-26",
            "2026-11-26", "2026-11-26",
            "Approved measurement basis"
        )
def test_calculate_unaccounted_solvent():
    periods = {
        "Opening inventory": "2026-11-26",
        "External receipts": "2026-11-26",
        "Transfers in": "2026-11-26",
        "Closing inventory": "2026-11-26",
        "Accounted external outputs": "2026-11-26",
        "Transfers out": "2026-11-26",
    }

    result = calculate_unaccounted_solvent(
        opening_inventory_litres=10000,
        external_receipts_litres=2000,
        transfers_in_litres=500,
        closing_inventory_litres=9000,
        accounted_external_outputs_litres=2500,
        transfers_out_litres=200,
        reporting_period="2026-11-26",
        input_reporting_periods=periods,
        accounting_boundary_reference="Approved accounting boundary",
        inventory_measurement_basis_reference="Storage tank inventory records",
        external_outputs_aggregation_reference="REC-005 aggregate; components counted once",
    )

    assert result["calculation_id"] == "CALC-005"
    assert result["variable_id"] == "SLV-010"
    assert result["value"] == 800
    assert result["unit"] == "L"
    assert result["classification"] == "C"
    assert result["process_hold_up_quantified"] is False
    assert result["inventory_scope"] == "Storage tank inventory only"
    assert "Not a confirmed physical solvent loss" in result["interpretation"]


def test_unaccounted_solvent_preserves_negative_discrepancy():
    periods = {
        name: "2026-11-26"
        for name in (
            "Opening inventory",
            "External receipts",
            "Transfers in",
            "Closing inventory",
            "Accounted external outputs",
            "Transfers out",
        )
    }

    result = calculate_unaccounted_solvent(
        1000, 0, 0, 1500, 0, 0,
        "2026-11-26",
        periods,
        "Boundary reference",
        "Tank measurement reference",
        "Output aggregation reference",
    )

    assert result["value"] == -500


def test_unaccounted_solvent_rejects_mismatched_period():
    periods = {
        name: "2026-11-26"
        for name in (
            "Opening inventory",
            "External receipts",
            "Transfers in",
            "Closing inventory",
            "Accounted external outputs",
            "Transfers out",
        )
    }
    periods["Closing inventory"] = "2026-11-27"

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent(
            1000, 0, 0, 900, 100, 0,
            "2026-11-26",
            periods,
            "Boundary",
            "Tank basis",
            "Output aggregation",
        )


def test_unaccounted_solvent_rejects_missing_input_period():
    periods = {
        name: "2026-11-26"
        for name in (
            "Opening inventory",
            "External receipts",
            "Transfers in",
            "Closing inventory",
            "Accounted external outputs",
            "Transfers out",
        )
    }
    periods.pop("Transfers out")

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent(
            1000, 0, 0, 900, 100, 0,
            "2026-11-26",
            periods,
            "Boundary",
            "Tank basis",
            "Output aggregation",
        )


def test_unaccounted_solvent_rejects_missing_references():
    periods = {
        name: "2026-11-26"
        for name in (
            "Opening inventory",
            "External receipts",
            "Transfers in",
            "Closing inventory",
            "Accounted external outputs",
            "Transfers out",
        )
    }

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent(
            1000, 0, 0, 900, 100, 0,
            "2026-11-26",
            periods,
            "Boundary",
            " ",
            "Output aggregation",
        )


@pytest.mark.parametrize(
    "opening,receipts,transfers_in,closing,outputs,transfers_out",
    [
        (-1, 0, 0, 0, 0, 0),
        (0, -1, 0, 0, 0, 0),
        (0, 0, -1, 0, 0, 0),
        (0, 0, 0, -1, 0, 0),
        (0, 0, 0, 0, -1, 0),
        (0, 0, 0, 0, 0, -1),
        (float("inf"), 0, 0, 0, 0, 0),
        (0, float("nan"), 0, 0, 0, 0),
        (True, 0, 0, 0, 0, 0),
    ],
)
def test_unaccounted_solvent_rejects_invalid_inputs(
    opening, receipts, transfers_in, closing, outputs, transfers_out
):
    periods = {
        name: "2026-11-26"
        for name in (
            "Opening inventory",
            "External receipts",
            "Transfers in",
            "Closing inventory",
            "Accounted external outputs",
            "Transfers out",
        )
    }

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent(
            opening, receipts, transfers_in, closing, outputs, transfers_out,
            "2026-11-26",
            periods,
            "Boundary",
            "Tank basis",
            "Output aggregation",
        )
def valid_unaccounted_solvent_result():
    return {
        "calculation_id": "CALC-005",
        "variable_id": "SLV-010",
        "value": 800,
        "unit": "L",
        "classification": "C",
        "source_mode": "calculation",
        "reporting_period": "2026-11-26",
    }


def test_calculate_unaccounted_solvent_intensity():
    result = calculate_unaccounted_solvent_intensity(
        unaccounted_solvent_result=valid_unaccounted_solvent_result(),
        pkc_processed_tonnes=40,
        reporting_period="2026-11-26",
        production_reporting_period="2026-11-26",
    )

    assert result["calculation_id"] == "CALC-006"
    assert result["variable_id"] == "SLV-011"
    assert result["value"] == pytest.approx(20.0)
    assert result["unit"] == "L/tonne"
    assert result["classification"] == "C"
    assert result["source_mode"] == "calculation"


def test_unaccounted_solvent_intensity_preserves_negative_result():
    unaccounted_result = valid_unaccounted_solvent_result()
    unaccounted_result["value"] = -500

    result = calculate_unaccounted_solvent_intensity(
        unaccounted_solvent_result=unaccounted_result,
        pkc_processed_tonnes=10,
        reporting_period="2026-11-26",
        production_reporting_period="2026-11-26",
    )

    assert result["value"] == pytest.approx(-50.0)


@pytest.mark.parametrize(
    "production",
    [0, -1, float("inf"), float("-inf"), float("nan"), True],
)
def test_unaccounted_solvent_intensity_rejects_invalid_production(
    production,
):
    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            valid_unaccounted_solvent_result(),
            production,
            "2026-11-26",
            "2026-11-26",
        )


def test_unaccounted_solvent_intensity_rejects_non_dictionary_result():
    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            None,
            40,
            "2026-11-26",
            "2026-11-26",
        )


@pytest.mark.parametrize(
    "field, invalid_value",
    [
        ("calculation_id", "CALC-004"),
        ("variable_id", "SLV-009"),
        ("unit", "kg"),
        ("classification", "M"),
        ("source_mode", "measurement"),
    ],
)
def test_unaccounted_solvent_intensity_rejects_invalid_result_metadata(
    field, invalid_value
):
    unaccounted_result = valid_unaccounted_solvent_result()
    unaccounted_result[field] = invalid_value

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            unaccounted_result,
            40,
            "2026-11-26",
            "2026-11-26",
        )


@pytest.mark.parametrize(
    "invalid_value",
    [None, True, float("inf"), float("-inf"), float("nan"), "800"],
)
def test_unaccounted_solvent_intensity_rejects_invalid_result_value(
    invalid_value,
):
    unaccounted_result = valid_unaccounted_solvent_result()
    unaccounted_result["value"] = invalid_value

    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            unaccounted_result,
            40,
            "2026-11-26",
            "2026-11-26",
        )


def test_unaccounted_solvent_intensity_rejects_mismatched_periods():
    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            valid_unaccounted_solvent_result(),
            40,
            "2026-11-26",
            "2026-11-27",
        )


def test_unaccounted_solvent_intensity_rejects_missing_reporting_period():
    with pytest.raises(ValueError):
        calculate_unaccounted_solvent_intensity(
            valid_unaccounted_solvent_result(),
            40,
            "",
            "2026-11-26",
        )
@pytest.mark.parametrize(
    "equipment_id,inlet_variable,outlet_variable,inlet_tag,outlet_tag",
    [
        ("CON-001", "CND-004", "CND-005", "CON-TT-003", "CON-TT-004"),
        ("CON-002", "CND-015", "CND-016", "CON-TT-013", "CON-TT-014"),
        ("CON-003", "CND-017", "CND-018", "CON-TT-015", "CON-TT-016"),
        ("CON-004", "CND-019", "CND-020", "CON-TT-017", "CON-TT-018"),
        ("CON-005", "CND-021", "CND-022", "CON-TT-019", "CON-TT-020"),
    ],
)
def test_condenser_cooling_water_temperature_rise(
    equipment_id,
    inlet_variable,
    outlet_variable,
    inlet_tag,
    outlet_tag,
):
    timestamp = "2026-11-29T10:00:00+01:00"

    inlet_record = {
        "variable_id": inlet_variable,
        "equipment_id": equipment_id,
        "timestamp": timestamp,
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": inlet_tag,
    }

    outlet_record = {
        "variable_id": outlet_variable,
        "equipment_id": equipment_id,
        "timestamp": timestamp,
        "value": 36.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": outlet_tag,
    }

    result = calculate_condenser_cooling_water_temperature_rise(
        equipment_id,
        inlet_record,
        outlet_record,
    )

    assert result["variable_id"] == "CND-023"
    assert result["equipment_id"] == equipment_id
    assert result["value"] == pytest.approx(6.0)
    assert result["unit"] == "°C"
    assert result["classification"] == "C"
    assert result["source_mode"] == "calculation"
    assert result["source_id"] == "CALC-011"
    assert result["calculation_reference"] == "CALC-011"
    assert result["quality_status"] == "VALID"
    assert result["quality_flags"] == []
    validator = ProcessRecordValidator()
    errors = validator.validate(result)

    assert errors == [], f"CALC-011 output failed schema validation: {errors}"

def test_condenser_temperature_rise_preserves_negative_result():
    inlet_record = {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:00:00+01:00",
        "value": 35.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-003",
    }

    outlet_record = {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:00:00+01:00",
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-004",
    }

    result = calculate_condenser_cooling_water_temperature_rise(
        "CON-001",
        inlet_record,
        outlet_record,
    )

    assert result["value"] == pytest.approx(-5.0)


def test_condenser_temperature_rise_rejects_mismatched_timestamps():
    inlet_record = {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:00:00+01:00",
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-003",
    }

    outlet_record = {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:05:00+01:00",
        "value": 36.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-004",
    }

    with pytest.raises(ValueError, match="matching timestamps"):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001",
            inlet_record,
            outlet_record,
        )

def test_condenser_temperature_rise_rejects_timezone_naive_timestamp():
    timestamp = "2026-11-29T10:00:00"

    inlet_record = {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "timestamp": timestamp,
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-003",
    }

    outlet_record = {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "timestamp": timestamp,
        "value": 36.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-004",
    }

    with pytest.raises(ValueError, match="timezone offset"):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001",
            inlet_record,
            outlet_record,
        )

def test_condenser_temperature_rise_rejects_invalid_quality():
    inlet_record = {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:00:00+01:00",
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "STALE",
        "quality_flags": ["STALE"],
        "tag_id": "CON-TT-003",
    }

    outlet_record = {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "timestamp": "2026-11-29T10:00:00+01:00",
        "value": 36.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
        "tag_id": "CON-TT-004",
    }

    with pytest.raises(ValueError, match="quality status must be VALID"):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001",
            inlet_record,
            outlet_record,
        )


def _valid_condenser_temperature_records():
    timestamp = "2026-11-29T10:00:00+01:00"

    inlet_record = {
        "variable_id": "CND-004",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-003",
        "timestamp": timestamp,
        "value": 30.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
    }

    outlet_record = {
        "variable_id": "CND-005",
        "equipment_id": "CON-001",
        "tag_id": "CON-TT-004",
        "timestamp": timestamp,
        "value": 36.0,
        "unit": "°C",
        "classification": "S",
        "quality_status": "VALID",
        "quality_flags": [],
    }

    return inlet_record, outlet_record


@pytest.mark.parametrize("side", ["inlet", "outlet"])
def test_condenser_temperature_rise_rejects_incorrect_unit(side):
    inlet, outlet = _valid_condenser_temperature_records()
    record = inlet if side == "inlet" else outlet
    record["unit"] = "K"

    with pytest.raises(ValueError, match="degrees Celsius"):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001", inlet, outlet
        )


@pytest.mark.parametrize(
    "invalid_value",
    ["30.0", True, float("nan"), float("inf"), float("-inf")],
)
@pytest.mark.parametrize("side", ["inlet", "outlet"])
def test_condenser_temperature_rise_rejects_invalid_numeric_values(
    side, invalid_value
):
    inlet, outlet = _valid_condenser_temperature_records()
    record = inlet if side == "inlet" else outlet
    record["value"] = invalid_value

    with pytest.raises(ValueError):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001", inlet, outlet
        )


@pytest.mark.parametrize("side", ["inlet", "outlet"])
def test_condenser_temperature_rise_rejects_unsupported_classification(side):
    inlet, outlet = _valid_condenser_temperature_records()
    record = inlet if side == "inlet" else outlet
    record["classification"] = "C"

    with pytest.raises(ValueError, match="measured or simulated"):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001", inlet, outlet
        )


@pytest.mark.parametrize(
    "side,field,value,error_message",
    [
        ("inlet", "variable_id", "CND-005", "inlet variable ID"),
        ("outlet", "variable_id", "CND-004", "outlet variable ID"),
        ("inlet", "equipment_id", "CON-002", "different condenser"),
        ("outlet", "equipment_id", "CON-002", "different condenser"),
    ],
)
def test_condenser_temperature_rise_rejects_incorrect_input_mapping(
    side, field, value, error_message
):
    inlet, outlet = _valid_condenser_temperature_records()
    record = inlet if side == "inlet" else outlet
    record[field] = value

    with pytest.raises(ValueError, match=error_message):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001", inlet, outlet
        )


@pytest.mark.parametrize(
    "side,invalid_tag,error_message",
    [
        ("inlet", "CON-TT-004", "inlet tag ID"),
        ("outlet", "CON-TT-003", "outlet tag ID"),
    ],
)
def test_condenser_temperature_rise_rejects_incorrect_input_tags(
    side, invalid_tag, error_message
):
    inlet, outlet = _valid_condenser_temperature_records()
    record = inlet if side == "inlet" else outlet
    record["tag_id"] = invalid_tag

    with pytest.raises(ValueError, match=error_message):
        calculate_condenser_cooling_water_temperature_rise(
            "CON-001", inlet, outlet
        )
