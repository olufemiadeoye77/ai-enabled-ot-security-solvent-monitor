# Process Data Dictionary

**Document ID:** PDD-001  
**Version:** 1.0  
**Status:** Initial engineering definition  
**Project:** AI-Enabled OT Security and Solvent-Loss Monitoring  
**Plant:** 50 TPD Palm Kernel Cake Solvent Extraction Plant  
**Solvent:** SRG Hexane  
**Primary Extractor:** Rotocel  

---

## 1. Purpose

This document defines the process variables, calculated indicators,
data classifications, measurement sources, units and data quality
requirements used by the industrial monitoring platform.

It provides a common reference for:

- Process engineering.
- Industrial data acquisition.
- PLC/SCADA simulation.
- Process analytics.
- Solvent inventory reconciliation.
- OT cybersecurity event correlation.
- AI-assisted investigation.

This document supplements the Plant Engineering Specification.
It does not replace approved plant operating procedures or
instrumentation documentation.

## 2. Scope

Version 1.0 covers palm kernel cake solvent extraction.

The process areas include:

1. PKC reception and preparation.
2. Feed conveying.
3. Rotocel extraction.
4. Miscella collection and filtration.
5. Miscella evaporation.
6. DTDC meal desolventisation and drying.
7. Solvent condensation and recovery.
8. Solvent storage and distribution.
9. Recovered oil collection.
10. Plant utilities and supporting equipment.

Refinery monitoring remains a planned future development.

## 3. Data Classification

The following classifications shall be retained.

| Code | Classification | Definition |
|---|---|---|
| M | Measured | Obtained from an instrument, laboratory or operating record |
| C | Calculated | Derived using a documented engineering calculation |
| S | Simulated | Generated synthetically for project testing |

A variable that supports both actual measurement and simulation
shall retain its permitted source classifications.

Each individual data record shall identify its actual source mode.

Simulated values must never be represented as actual plant telemetry.

Calculated values must retain references to their contributing
input measurements and calculation method.

## 4. Standard Data Record Requirements

Process measurement records should support the following fields:

| Field | Description |
|---|---|
| variable_id | Unique process variable identifier |
| tag_id | Associated equipment or instrument tag, where available |
| timestamp | Original observation timestamp |
| ingestion_timestamp | Time the monitoring platform received the record |
| value | Recorded numerical or categorical value |
| unit | Engineering unit |
| classification | M, C or S |
| source_mode | Instrument, laboratory, operator, calculation or simulation |
| source_id | Identifiable measurement or data source |
| quality_status | Measurement quality classification |
| quality_flags | Additional applicable quality conditions |
| reporting_period | Applicable production or reconciliation period |
| calculation_reference | Formula or calculation identifier, where applicable |

The observation timestamp and ingestion timestamp must remain
separate.

Timestamps shall use ISO 8601 format with timezone information.
UTC is the preferred standard for system storage and correlation.
Original source timestamps and timezone context shall be retained
where available.

Missing values must not be silently substituted with zero.

## 5. Process Variable Register

### 5.1 Production and Feedstock

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| PRD-001 | PKC feed throughput | tonnes/hour | M/S | 5 minutes |
| PRD-002 | Daily PKC feed total | tonnes/day | C | Daily |
| PRD-003 | Feed moisture | % | M/S | Per sample |
| PRD-004 | Feed oil content | % | M/S | Per sample |
| PRD-005 | Plant utilization | % | C | Hourly/daily |
| PRD-006 | Feed operating status | ON/OFF | M/S | Event-based |

### 5.2 Rotocel Extraction

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| EXT-001 | Extractor temperature | °C | M/S | 5 minutes |
| EXT-002 | Extractor pressure | kPa | M/S | 5 minutes |
| EXT-003 | Extractor motor current | A | M/S | 5 minutes |
| EXT-004 | Extractor operating status | ON/OFF | M/S | Event-based |
| EXT-005 | Miscella concentration | % | M/S | Per sample or approved acquisition interval |
| EXT-006 | Miscella flow | m³/hour | M/S | 5 minutes |
| EXT-007 | Meal residual oil | % | M/S | Per sample |
| EXT-008 | Desolventised meal mass | tonnes | M/S | Per reporting period |
| EXT-009 | Apparent oil removal efficiency | % | C | Per reporting period |

### 5.3 Solvent Management

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| SLV-001 | Fresh solvent makeup | L | M/S | Event-based/shift |
| SLV-002 | Fresh solvent makeup intensity | L/tonne | C | Shift/daily |
| SLV-003 | Solvent tank level | % | M/S | 5 minutes |
| SLV-004 | Solvent tank inventory | L | M/C/S | 5 minutes or inventory event |
| SLV-005 | Gross solvent circulation flow | L/hour | M/S | 5 minutes |
| SLV-006 | Gross solvent circulation intensity | L/tonne | C | Shift/daily |
| SLV-007 | Solvent recovery quantity | L | M/S | Shift/daily |
| SLV-008 | Solvent recovery percentage (reserved; CALC-007 not approved for production use) | % | C | Not assigned |
| SLV-009 | Solvent inventory deviation | L | C | Shift/daily |
| SLV-010 | Unaccounted solvent | L | C | Shift/daily |
| SLV-011 | Unaccounted solvent intensity | L/tonne | C | Shift/daily |
| SLV-012 | Solvent pump status | ON/OFF | M/S | Event-based |

### 5.4 DTDC

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| DTD-001 | DTDC temperature | °C | M/S | 5 minutes |
| DTD-002 | DTDC pressure | kPa | M/S | 5 minutes |
| DTD-003 | Meal outlet moisture | % | M/S | Per sample |
| DTD-004 | Meal residual solvent | ppm | M/S | Per sample |
| DTD-005 | DTDC operating status | ON/OFF | M/S | Event-based |


### 5.5 Condensation Systems

Each condenser is treated as an independent process system.
Each system has four dedicated temperature measurement points:

- Vapor inlet temperature, measured on the vapor line
  entering the condenser shell.
- Condensed-liquid outlet temperature, measured approximately
  5–10 pipe diameters downstream of the condenser outlet
  and before the water separator, in a flooded section of pipe.
- Cooling-water inlet temperature at the condenser inlet.
- Cooling-water outlet temperature at the condenser outlet.

All four temperature measurements use Pt100 RTDs.

The five condenser systems are:

- CON-001: Extraction condenser.
- CON-002: Desolventizer condenser.
- CON-003: First-stage evaporator condenser.
- CON-004: Second-stage evaporator condenser.
- CON-005: Stripper condenser.

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| CND-001 | Extraction condenser vapor inlet temperature | °C | M/S | 5 minutes |
| CND-002 | Extraction condenser condensed-liquid outlet temperature | °C | M/S | 5 minutes |
| CND-003 | Extraction condenser operating pressure | kPa | M/S | 5 minutes |
| CND-004 | Extraction condenser cooling-water inlet temperature | °C | M/S | 5 minutes |
| CND-005 | Extraction condenser cooling-water outlet temperature | °C | M/S | 5 minutes |
| CND-006 | Condenser performance indicator (reserved; calculation not yet approved) | TBD | C | Not defined |
| CND-007 | Desolventizer condenser vapor inlet temperature | °C | M/S | 5 minutes |
| CND-008 | Desolventizer condenser condensed-liquid outlet temperature | °C | M/S | 5 minutes |
| CND-009 | First-stage evaporator condenser vapor inlet temperature | °C | M/S | 5 minutes |
| CND-010 | First-stage evaporator condenser condensed-liquid outlet temperature | °C | M/S | 5 minutes |
| CND-011 | Second-stage evaporator condenser vapor inlet temperature | °C | M/S | 5 minutes |
| CND-012 | Second-stage evaporator condenser condensed-liquid outlet temperature | °C | M/S | 5 minutes |
| CND-013 | Stripper condenser vapor inlet temperature | °C | M/S | 5 minutes |
| CND-014 | Stripper condenser condensed-liquid outlet temperature | °C | M/S | 5 minutes |
| CND-015 | Desolventizer condenser cooling-water inlet temperature | °C | M/S | 5 minutes |
| CND-016 | Desolventizer condenser cooling-water outlet temperature | °C | M/S | 5 minutes |
| CND-017 | First-stage evaporator condenser cooling-water inlet temperature | °C | M/S | 5 minutes |
| CND-018 | First-stage evaporator condenser cooling-water outlet temperature | °C | M/S | 5 minutes |
| CND-019 | Second-stage evaporator condenser cooling-water inlet temperature | °C | M/S | 5 minutes |
| CND-020 | Second-stage evaporator condenser cooling-water outlet temperature | °C | M/S | 5 minutes |
| CND-021 | Stripper condenser cooling-water inlet temperature | °C | M/S | 5 minutes |
| CND-022 | Stripper condenser cooling-water outlet temperature | °C | M/S | 5 minutes |
| CND-023 | Condenser cooling-water temperature rise | °C | C | 5 minutes or approved interval |

The five condenser systems are independent equipment entities.
Their measurements shall retain their individual equipment
associations throughout data acquisition, processing and reporting.

Each condenser's cooling-water inlet and outlet measurements
shall be associated with that condenser's equipment ID.
They shall not be substituted with the cooling-tower supply
and return measurements.

Local cooling-water pressure gauges are local indication
instruments. They are not PLC-acquired pressure measurements
unless a separate pressure transmitter is installed and
approved for data acquisition.

The condensed-liquid outlet temperature is an important
monitoring indicator of condenser operation. It shall be
evaluated alongside operating pressure, cooling-water
conditions and other available process measurements.

The proposed temperature locations and installation
arrangements require engineering verification against
approved piping and instrumentation drawings.

The corresponding proposed physical monitoring tags and
their PDD variable ID associations are defined in the
Equipment Tag Register. Each condenser measurement shall
retain its associated equipment ID and monitoring tag.

CND-023 is the calculated output for CALC-011 and is not
a separate physical temperature measurement. CND-006 is
reserved for the condenser performance indicator under
CALC-009 and shall remain undefined until its engineering
calculation basis is approved.

### 5.6 Cooling Tower

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| CWT-001 | Cooling water temperature leaving cooling tower (supply to process) | °C | M/S | 5 minutes |
| CWT-002 | Cooling water temperature returning to cooling tower | °C | M/S | 5 minutes |
| CWT-003 | Cooling tower temperature range | °C | C | 5 minutes or approved interval |

The corresponding proposed physical monitoring tags are defined
in the Equipment Tag Register:

- CWT-001 maps to CWT-TT-001 (cooling water leaving the tower).
- CWT-002 maps to CWT-TT-002 (cooling water returning to the tower).
- CWT-003 is calculated using CALC-010 and is not a separate
  physical temperature measurement.

### 5.7 Equipment and Utilities

| Variable ID | Variable | Unit | Class | Frequency |
|---|---|---|---|---|
| UTL-001 | Pump motor current | A | M/S | 5 minutes |
| UTL-002 | Fan motor current | A | M/S | 5 minutes |
| UTL-003 | Pump running status | ON/OFF | M/S | Event-based |
| UTL-004 | Fan running status | ON/OFF | M/S | Event-based |
| UTL-005 | Steam consumption | kg/hour | M/S | 5 minutes |
| UTL-006 | Electrical energy | kWh | M/S | Hourly/daily |

## 6. Calculated Engineering Variables

### 6.1 Plant Utilization

Calculation ID: CALC-001

Plant utilization (%) =

Actual PKC throughput (tonnes/hour)
÷ (50 tonnes/day ÷ 24 hours/day) × 100

The rated hourly capacity shall be derived directly from the
50 TPD design basis and 24-hour operating assumption.

The rounded value of 2.083 tonnes/hour may be displayed for
reference but shall not be used as the underlying calculation
constant.

Hourly utilization shall use actual PKC throughput in
tonnes/hour against the rated hourly capacity derived
from the 50 TPD design basis.

Daily utilization shall use actual PKC processed in
tonnes/day against the rated daily capacity of 50 tonnes.

The reporting period and production totals used in each
calculation shall be documented.

### 6.2 Fresh Solvent Makeup Intensity

Calculation ID: CALC-002

Fresh solvent makeup intensity (L/tonne) =

Fresh solvent makeup (L)
÷ PKC processed (tonnes)

Fresh solvent makeup must not be confused with gross solvent
circulation.

Fresh solvent makeup and PKC processed shall cover the
same reporting period and use compatible measurement bases.

A zero or unavailable production denominator must prevent
a valid intensity calculation.

### 6.3 Apparent Oil Removal Efficiency

Calculation ID: CALC-003

Feed oil input mass (tonnes) =

PKC feed mass × Feed oil fraction

Residual oil in meal mass (tonnes) =

Desolventised meal mass × Residual oil fraction

Apparent oil removal efficiency (%) =

(Feed oil input mass - Residual oil in meal mass)
÷ Feed oil input mass × 100

Oil percentages must be converted to decimal fractions.

Each oil fraction shall correspond to the representative
laboratory measurement applicable to its respective
feed or meal mass.

Feed and meal measurements must cover the same reporting
period and use compatible mass, analytical and moisture
bases.

Where feed and meal measurements use different moisture
or mass bases, an approved conversion method shall be
applied before calculating the respective oil masses.

The measurement basis and any conversion method shall
be retained with the calculation record.

A zero, missing, invalid or unsuitable feed oil input mass
shall prevent a valid efficiency calculation.

This indicator does not independently establish recovered
oil production.

### 6.4 Gross Solvent Circulation Intensity

Calculation ID: CALC-004

Gross solvent circulation intensity (L/tonne) =

Gross solvent circulation (L)
÷ PKC processed (tonnes)

Internal circulation is not fresh solvent makeup.

Gross solvent circulation shall use an approved measurement
point, aggregation method and reporting period.

Where circulation is derived from multiple flow measurements,
the calculation basis shall be documented to prevent
double-counting of the same solvent stream.

### 6.5 Unaccounted Solvent

Calculation ID: CALC-005

Unaccounted solvent (L) =

Opening solvent inventory
+ External solvent receipts
+ Transfers into accounting boundary
- Closing solvent inventory
- Accounted external solvent outputs
- Transfers out of accounting boundary

The calculation shall use the same defined solvent accounting
boundary and reporting period for all contributing inputs.

For this project, opening and closing solvent inventories
represent measured storage-tank inventory only.

Solvent held within process equipment and pipework is not
quantified and is therefore not included as a measured
inventory quantity in this calculation.

Consequently, the calculated discrepancy may include the
effect of changes in unquantified process hold-up. It shall
be interpreted as a tank-inventory-based accounting
discrepancy, not a complete measurement of physical solvent
loss from the plant.

The opening and closing inventories shall represent the
beginning and end of the same reporting period respectively.

All contributing quantities shall use a consistent solvent
measurement basis.

REC-005 shall represent the aggregate of applicable accounted
external solvent outputs. Supporting components REC-007
through REC-010 shall not be subtracted again when already
included in REC-005.

REC-006 represents transfers out of the accounting boundary
and shall be accounted for separately.

REC-011 is qualitative supporting information describing
unquantified solvent hold-up within process equipment and
pipework. It shall not be added to or subtracted from the
calculated reconciliation.

Internal solvent recovery and recirculation within the
accounting boundary shall not be treated as new external
inputs or outputs.

Where required inputs are missing, stale, invalid, conflicting
or unverified for the calculation, the result shall not be
presented as a confirmed reconciliation result.

The calculated discrepancy shall retain its numerical sign.
A positive result indicates an accounting discrepancy
requiring investigation. It does not independently establish
physical solvent loss or leakage.

A negative result also requires investigation and does not
independently establish physical solvent gain.

### 6.6 Unaccounted Solvent Intensity

Calculation ID: CALC-006

Unaccounted solvent intensity (L/tonne) =

Unaccounted solvent (L)
÷ PKC processed (tonnes)

The PKC processed quantity shall cover the same reporting
period as the unaccounted solvent calculation.

A zero, missing or invalid production denominator shall
prevent a valid intensity calculation.

The result shall not be calculated where the underlying
unaccounted solvent result is unavailable or unsuitable
for intensity calculation.

The numerical result must retain its sign.

A positive result indicates a positive unaccounted
solvent discrepancy within the defined accounting
boundary. It does not independently establish physical
solvent loss or leakage.

A negative discrepancy requires investigation and does not
independently establish physical solvent gain.

### 6.7 Solvent Recovery Percentage

Calculation ID: CALC-007

Solvent recovery percentage shall be calculated only after
the engineering team defines and approves the recovery
accounting basis.

The denominator, numerator, measurement period and
measurement boundary must be documented.

The system must not treat an arbitrary ratio of internal
recycle flow to fresh solvent makeup as a verified recovery
percentage.

### 6.8 Solvent Inventory Deviation

Calculation ID: CALC-008

Solvent inventory deviation (L) =

Actual solvent inventory (L)
- Approved reference solvent inventory (L)

Actual inventory shall be obtained from an identified and
suitably validated measurement or approved inventory
calculation method.

The reference inventory shall be established using
an approved engineering or inventory accounting basis.
It shall not automatically be interpreted as tank
capacity, maximum operating level or design capacity.

Actual and reference inventories shall use the same
accounting boundary, measurement basis and applicable
reference time.

Where tank level measurements are converted into volume,
the approved tank calibration or strapping table and
applicable conversion method shall be retained.

A positive result indicates actual inventory above the
approved reference inventory.

A negative result indicates actual inventory below the
approved reference inventory.

Missing, stale, invalid, conflicting or unverified inputs
shall prevent a valid inventory deviation result where
they are unsuitable for the calculation.

Solvent inventory deviation shall remain distinct from
unaccounted solvent calculated under CALC-005.

The reference basis, calculation method and applicable
reporting period or reference time must be documented
before production use.

### 6.9 Condenser Performance Indicator

Calculation ID: CALC-009

The condenser performance indicator requires an approved
engineering calculation and operating basis.

The calculation definition, required measurements, units,
calculation method, validation criteria, and applicable
reporting period or reference time must be documented
and approved before production use.

Until the calculation basis is approved, the variable shall
remain undefined and shall not be calculated or used for
operational decisions.

### 6.10 Cooling Tower Temperature Range

Calculation ID: CALC-010

Cooling tower temperature range (°C) =

Cooling water temperature returning to cooling tower (°C)
− Cooling water temperature leaving cooling tower (°C)

Using the Process Data Dictionary variable IDs:

CWT-003 = CWT-002 − CWT-001

Where:

- CWT-001 represents cooling water temperature leaving the cooling tower and supplying the process.
- CWT-002 represents cooling water temperature returning from the process to the cooling tower.
- CWT-003 represents the calculated temperature reduction across the cooling tower.

Both input measurements shall use the same engineering unit and compatible measurement timestamps.

Missing, stale, invalid, conflicting or unverified input measurements shall prevent a valid calculation where they are unsuitable for the calculation.

A negative calculated temperature range shall be flagged for investigation of measurement validity, sensor identification, operating conditions or process configuration. It shall not be silently converted to zero.

The temperature range indicates the temperature reduction achieved across the cooling tower under the recorded operating conditions. It does not independently establish cooling tower efficiency, thermal duty or approach temperature.

Ambient wet-bulb temperature and cooling-water flow rate are not currently included in the defined measurement scope. Additional engineering measurements and an approved calculation basis would be required for those performance assessments.

The calculation shall remain subject to engineering review before production use.

### 6.11 Condenser Cooling-Water Temperature Rise

Calculation ID: CALC-011

Condenser cooling-water temperature rise (°C) =

Cooling-water outlet temperature (°C)
− Cooling-water inlet temperature (°C)

Using the Process Data Dictionary variable IDs:

CND-023 = Cooling-water outlet temperature − Cooling-water inlet temperature

The calculation shall be performed separately for each condenser using its own cooling-water inlet and outlet measurements:

| Condenser equipment ID | Cooling-water inlet | Cooling-water outlet | Calculated output |
|---|---|---|---|
| CON-001 — Extraction condenser | CND-004 | CND-005 | CND-023 |
| CON-002 — Desolventizer condenser | CND-015 | CND-016 | CND-023 |
| CON-003 — First-stage evaporator condenser | CND-017 | CND-018 | CND-023 |
| CON-004 — Second-stage evaporator condenser | CND-019 | CND-020 | CND-023 |
| CON-005 — Stripper condenser | CND-021 | CND-022 | CND-023 |

CND-023 is a reusable calculated variable definition. Each calculated result shall retain its associated condenser equipment ID, input variable IDs and measurement timestamp or reporting interval. The five condenser results shall remain separately identifiable and shall not be combined into one plant-wide value.

Both input measurements shall:

- Belong to the same condenser.
- Use the same engineering unit.
- Have compatible timestamps and reporting intervals.
- Meet the applicable measurement-quality and freshness requirements.

Missing, stale, invalid, conflicting or unverified input measurements shall prevent a valid calculation where they are unsuitable for the calculation.

A negative calculated temperature rise shall be flagged for investigation of measurement validity, sensor identification, operating conditions or process configuration. It shall not be silently converted to zero.

The calculated temperature rise is an operating and trending indicator of the cooling-water temperature change across an individual condenser. It does not independently establish condenser thermal duty, efficiency or fouling.

Interpretation shall consider cooling-water flow, cooling-water inlet temperature and process heat load. Cooling-water flow and the additional measurements required to determine thermal duty are outside the current defined measurement scope.

The calculation interval shall follow the approved measurement and reporting interval. The calculation method and its use in production monitoring shall remain subject to engineering review.

## 7. Solvent Reconciliation Input Register

The following inputs must be separately identifiable.

REC-005 represents the aggregate of applicable accounted
external solvent outputs. REC-007 through REC-010 may be
recorded as supporting components of REC-005 where applicable.

The reconciliation calculation shall subtract the aggregate
external output quantity only once. Supporting components
shall not be subtracted again when already included in REC-005.

### 7.1 Reconciliation Input Interpretation and Measurement Basis

REC-001 through REC-010 shall represent applicable quantified
solvent inventory, receipts, transfers and external output
quantities associated with the defined accounting boundary
during the reporting period. Opening and closing inventory
measurements are limited to the designated solvent storage
tanks. Unquantified process hold-up is documented separately
under REC-011 and shall not be treated as a numerical input.

REC-011 is qualitative supporting information on process
hold-up and is not a quantified reconciliation input.

REC-012 represents reporting-period PKC throughput.

REC-005 shall represent the aggregate of applicable accounted
external solvent outputs. It shall exclude REC-006, which
represents transfers out of the accounting boundary and is
accounted for separately.

REC-007 through REC-010 shall identify supporting components
of REC-005 where applicable. Their quantities shall only be
included in REC-005 once.

Solvent quantities shall use a consistent measurement basis
and reporting period.

Where measurements are obtained under different temperature,
pressure or physical conditions, an approved conversion method
shall be documented before the quantities are combined.

Vapour or gaseous solvent quantities expressed as liquid-volume
equivalents shall retain the conversion method, assumptions
and supporting measurement or estimation source.

Estimated quantities must remain distinguishable from directly
measured quantities.

The accounting boundary, measurement basis and reporting
period shall be established before reconciliation results
are interpreted.

| Input ID | Description | Unit |
|---|---|---|
| REC-001 | Opening solvent inventory | L |
| REC-002 | External solvent receipts | L |
| REC-003 | Transfers into accounting boundary | L |
| REC-004 | Closing solvent inventory | L |
| REC-005 | Accounted external outputs | L |
| REC-006 | Transfers out of accounting boundary | L |
| REC-007 | Solvent in meal discharge | L |
| REC-008 | Solvent in recovered oil | L |
| REC-009 | Recorded emissions or vapour losses | L |
| REC-010 | Solvent in drainage and waste streams | L |
| REC-011 | Process hold-up assessment (unquantified) | Text/status |
| REC-012 | Reporting period PKC throughput | tonnes |

Every input must retain its source, measurement method,
observation time, reporting period and quality information
where available.

Process hold-up shall be recorded as an unquantified
operational limitation. No numerical value shall be assigned
unless an approved measurement or estimation method
is established.

Opening and closing solvent inventories are based on
storage-tank measurements only. Process hold-up within
equipment and pipework is not quantified or included in
these inventory measurements.

REC-011 shall document this limitation as supporting
operational information. It shall not be added to or
subtracted from the solvent reconciliation.

Unavailable quantities must remain explicitly unavailable.

Internal recovery and recirculation must not be double-counted.

## 8. Measurement Quality Classification

The following quality conditions shall be supported.

| Quality status | Meaning |
|---|---|
| VALID | Passes applicable validation checks |
| MISSING | Required measurement or record unavailable |
| STALE | Measurement exceeds approved freshness limit |
| INVALID | Fails applicable validation or consistency checks |
| UNVERIFIED | Source, accuracy or reliability insufficiently established |
| CONFLICTING | Relevant measurements disagree beyond approved comparison limits |

Multiple non-valid quality flags may coexist.

The following consistency rules shall apply between quality
status and quality flags:

- Where quality status is VALID, quality flags shall be empty.
- Where quality status is non-valid, the corresponding quality
  flag shall be present in the quality flags.
- Additional applicable non-valid quality flags may coexist
  with the flag corresponding to the primary quality status.

Quality status and quality flags are separate data-quality
metadata. They shall not replace, overwrite or be used as
substitutes for the numerical measurement value.

Quality status must remain separate from the numerical
measurement value.

A measurement may be valid for one calculation and unsuitable
for another calculation requiring different accuracy or
measurement conditions.

## 9. Reconciliation Status Classification

| Status | Meaning |
|---|---|
| COMPLETE_WITHIN_TOLERANCE | Valid required inputs and discrepancy within approved tolerance |
| REVIEW_REQUIRED | Valid required inputs and discrepancy outside approved tolerance |
| INCOMPLETE | Required data missing, stale, invalid or unreliable |
| NOT_EVALUATED | Essential calculation basis or accounting boundary unavailable |
| CALCULATED_TOLERANCE_UNAVAILABLE | Discrepancy calculated but approved tolerance unavailable |

The underlying quality flags and status reasons must be retained.

The software must not invent tolerance limits.

An incomplete, unevaluated or tolerance-unavailable result
must not be presented as a confirmed solvent-loss event.

## 10. Acquisition Frequency

The initial project acquisition assumptions are:

| Data category | Frequency |
|---|---|
| Temperature and pressure | 5 minutes |
| Throughput and flow | 5 minutes |
| Motor current | 5 minutes |
| Equipment status | Event-based |
| Tank level | 5 minutes |
| Laboratory quality | Per sample |
| Production totals | Hourly and daily |
| Solvent reconciliation | Per shift and daily |
| OT security events | Event-based |

These frequencies are initial project simulation and portfolio
development assumptions. They are not confirmed installed
plant acquisition rates, PLC scan rates, historian settings
or mandatory deployment requirements.

Acquisition frequency shall be configurable by process
variable, equipment, source and applicable monitoring
requirement. Actual acquisition frequencies shall be
established through approved instrumentation, process
engineering, operational and OT architecture requirements.

Event-based records shall retain the event occurrence time
and source timestamp where available.

Calculated variables shall use input measurements with
compatible timestamps and reporting intervals. Their
calculation intervals shall follow the approved measurement
and reporting basis.

Changes to acquisition settings shall be documented and
version-controlled.

## 11. Engineering Validation Requirements

The monitoring platform shall support:

- Missing timestamp detection.
- Duplicate record detection.
- Missing value detection.
- Numerical type and validity checks.
- Equipment state validation.
- Measurement freshness checks.
- Unexpected measurement change detection.
- Unit consistency checks.
- Laboratory result availability checks.
- Mass-balance input consistency checks.
- Source identification.
- Measurement uncertainty documentation.
- Instrument calibration status where available.

The validation functions above are data-quality and
engineering monitoring capabilities. They do not, by
themselves, establish approved plant operating limits,
process alarms or equipment protection functions.

Unexpected measurement changes shall be assessed against
approved engineering criteria where such criteria exist.
The system shall not invent rate-of-change limits,
instrument operating ranges, alarm thresholds or equipment
fault conditions.

Measurement freshness limits and validation thresholds
shall be configurable and subject to authorised engineering
approval before production use.

The monitoring platform shall not replace plant control
systems, safety instrumented systems, operator judgement
or approved operating procedures.

## 12. OT and Cybersecurity Data Separation

Process variables and cybersecurity events shall remain
separate data domains.

Process monitoring classifications include:

- INVALID_DATA
- PROCESS_WARNING

Cybersecurity monitoring classifications include:

- SECURITY_ALERT

An abnormal process measurement alone does not establish
a cyberattack.

Relevant security indicators may be correlated with process
events using timestamps, asset references and evidence
identifiers.

The system shall retain the original process measurement
and original security event independently.

## 13. Engineering Verification Register

The following require confirmation before real plant deployment:

- Installed instrument tags.
- Instrument measurement ranges.
- Pressure reference: gauge or absolute.
- Actual process operating temperatures and pressures.
- Tank calibration and strapping tables.
- Tank level-to-volume relationships.
- Approved solvent accounting boundary and included or
  excluded material streams, explicitly documenting that
  opening and closing inventory is based on storage-tank
  measurements and process equipment and pipework hold-up
  is currently unquantified and excluded from inventory
  measurements.
- Temperature correction and density basis.
- Laboratory sampling procedures.
- Measurement accuracy and uncertainty.
- Approved process alarm limits.
- Solvent reconciliation tolerance.
- Solvent recovery calculation basis.
- Condenser performance calculation.
- Cooling tower temperature-range measurement basis and calculation validation.
- Potential process hold-up measurement or estimation
  method, if introduced under a future approved
  accounting basis.
- Approved measurement freshness requirements.

## 14. Future Development

The data dictionary will be extended to support:

1. Field verification, approval and controlled extension
   of ETR-001, the project equipment and instrument tag
   register.
2. Synthetic PLC/SCADA telemetry.
3. Process data validation schemas.
4. Solvent reconciliation engine.
5. Process anomaly detection.
6. OT cybersecurity event ingestion.
7. Process and security event correlation.
8. SOC investigation and evidence reporting.
9. Explainable AI assistance.
10. Future refinery monitoring integration.

## 15. Document Control

| Item | Value |
|---|---|
| Document | Process Data Dictionary |
| Document ID | PDD-001 |
| Version | 1.0 |
| Status | Initial engineering definition |
| Parent document | Plant Engineering Specification |
| Primary scope | PKC solvent extraction |
| Future scope | Palm kernel oil refinery |

Changes to process variable definitions, equipment and
instrument tag mappings, measurement classifications,
units, data-quality rules, acquisition settings, calculation
methods and approved operating limits shall be documented,
version-controlled and reviewed by authorised personnel
before implementation.

Changes shall preserve traceability to previous definitions
and affected records where applicable.
