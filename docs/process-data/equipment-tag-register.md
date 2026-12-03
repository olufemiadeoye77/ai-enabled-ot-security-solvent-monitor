# Equipment Tag Register

## 1. Document Purpose

This document defines the equipment identification structure, project monitoring tag conventions and equipment-to-monitoring-point relationships for the AI-Enabled OT Security and Solvent-Loss Monitoring System.

The register provides a structured reference for:

- Identifying process equipment and operational areas.
- Assigning consistent project equipment identifiers.
- Defining project monitoring point identifiers.
- Linking equipment to process variables in the Process Data Dictionary.
- Supporting synthetic PLC/SCADA telemetry development.
- Supporting process anomaly detection and solvent reconciliation.
- Supporting OT cybersecurity asset and event correlation.
- Maintaining traceability between equipment, measurements and monitoring records.

This document establishes project-defined identifiers. It does not constitute a verified plant equipment list, approved instrumentation register or actual installed instrument tag schedule.

## 2. Plant Design Basis

The initial project design basis is:

| Parameter | Specification |
|---|---|
| Plant capacity | 50 tonnes/day |
| Feedstock | Palm Kernel Cake (PKC) |
| Extraction process | Continuous solvent extraction |
| Extractor type | Rotocel |
| Solvent | SRG hexane |
| Operating assumption | 24-hour continuous operation |
| Rated hourly feed capacity | 2.083 tonnes/hour |
| Initial project scope | Solvent extraction |
| Future scope | Palm kernel oil refinery integration |

The rated hourly feed capacity of 2.083 tonnes/hour is a
rounded display value derived from the 50 tonnes/day
design basis and the 24-hour operating assumption.

Calculations using rated hourly feed capacity shall use
the exact 50 tonnes/day divided by 24 hours, rather than
the rounded display value.

Actual equipment configurations, installed instrumentation, equipment capacities and plant connections must be verified against approved plant drawings and engineering records.

## 3. Scope

### 3.1 Included Equipment Areas

The initial equipment register covers the following logical process areas:

1. PKC feed preparation and conveying.
2. Rotocel extraction.
3. Miscella collection, pumping and filtration.
4. Miscella evaporation and oil-solvent separation.
5. Desolventising and toasting.
6. Solvent vapour condensation and recovery.
7. Solvent storage and distribution.
8. Process utilities.
9. Supporting monitoring and OT infrastructure.

### 3.2 Exclusions

The following are outside the initial implementation scope:

- Direct connection to operational PLCs.
- Direct connection to live SCADA systems.
- Remote equipment control.
- Automated modification of plant operating conditions.
- Safety instrumented system intervention.
- Automatic changes to equipment operating states.
- Production control commands.

The monitoring architecture shall remain read-only and defensive.

### 3.3 Future Refinery Integration

A separate refinery equipment register shall be developed during the refinery expansion phase.

The project architecture shall preserve the distinction between extraction and refinery equipment identifiers.

Refinery development shall remain a planned future phase and shall not be treated as part of the initial extraction implementation.

## 4. Equipment Identification Convention

### 4.1 Equipment ID Structure

Each logical equipment item shall have a unique project equipment identifier.

The proposed format is:

PREFIX-EQUIPMENT NUMBER

The prefix identifies either a process area or a defined equipment class, according to the project equipment identification convention.

Examples:

- EXT-001: Rotocel extractor.
- PMP-001: Miscella transfer pump.
- FIL-001: Miscella filter.
- EVA-001: Miscella evaporator.
- DTD-001: DTDC equipment.
- CON-001: Extraction condenser.
- CON-002: Desolventizer condenser.
- CON-003: First-stage evaporator condenser.
- CON-004: Second-stage evaporator condenser.
- CON-005: Stripper condenser.
- TNK-001: Solvent storage vessel.
- OIL-001: Recovered oil collection vessel.

These identifiers are project conventions and must not be interpreted as confirmed plant equipment numbers.

### 4.2 Proposed Area Prefixes

| Prefix | Process area |
|---|---|
| FEE | Feed preparation and conveying |
| EXT | Rotocel extraction |
| MSC | Miscella handling |
| EVA | Evaporation and oil separation |
| DTD | Desolventising and toasting |
| CON | Condensation and solvent recovery |
| CWT | Cooling water tower system |
| SOL | Solvent storage and distribution |
| UTL | Utilities |
| OT | OT monitoring infrastructure |

The equipment-class prefixes PMP (pump) and FIL (filter) are also used for logical equipment identification. They are not process-area prefixes. For example, PMP-001 and FIL-001 belong to the MSC (Miscella handling) process area. Their associated process area shall be recorded separately in the equipment register. Monitoring tags continue to use the applicable process-area prefix, such as MSC.

### 4.3 Equipment Identifier Rules

Each equipment identifier shall:

- Be unique within the project.
- Remain stable across project software modules.
- Identify one logical equipment item.
- Be associated with a defined process area.
- Be linked to its applicable monitoring points.
- Retain its project identification status.

Equipment identifiers shall not be reused for different equipment items.

Where the actual plant equipment number becomes available, it shall be recorded separately from the project equipment identifier.

## 5. Monitoring Tag Identification Convention

### 5.1 Project Monitoring Tag Format

The proposed project monitoring tag format is:

AREA-MEASUREMENT-SERIAL NUMBER

Where:

- AREA identifies the process area.
- MEASUREMENT identifies the measured variable or signal type.
- SERIAL NUMBER provides a unique sequential identifier
  within the applicable area and measurement category.

Examples:

- FEE-FT-001: PKC feed flow measurement.
- EXT-TT-001: Extractor temperature measurement.
- EXT-PT-001: Extractor pressure measurement.
- SOL-LT-001: Solvent tank level measurement.
- DTD-TT-001: DTDC temperature measurement.
- CON-TT-001: Extraction condenser vapor inlet temperature.
- CON-TT-002: Extraction condenser condensed-liquid outlet temperature.
- CWT-TT-001: Cooling tower supply water temperature measurement.
- CWT-TT-002: Cooling tower return water temperature measurement.

The identifiers are project-defined monitoring tags, not confirmed installed instrument tags.

### 5.2 Proposed Measurement Suffixes

| Suffix | Measurement or signal |
|---|---|
| FT | Flow measurement |
| TT | Temperature measurement |
| PT | Pressure measurement |
| PG | Local pressure gauge (pressure indication) |
| LT | Level measurement |
| AT | Analytical measurement |
| MT | Motor current measurement |
| ET | Electrical energy measurement |
| ST | Equipment status |
| CT | Calculated or derived variable |

These suffixes provide a project naming convention. They do not replace the actual instrumentation tag convention adopted by the plant.

### 5.3 Tag Uniqueness

Every monitoring tag shall:

- Have one unique project identifier.
- Be associated with an equipment ID or defined process boundary.
- Have a corresponding data dictionary entry.
- Retain its engineering unit.
- Identify its measurement or calculation type.
- Retain its source and quality information.
- Have an explicit verification status.

### 5.4 Identifier Namespace Separation

The project uses three distinct identifier namespaces:

- Equipment ID identifies a logical physical equipment item.
- PDD Variable ID identifies a process measurement or calculated variable
  defined in the Process Data Dictionary.
- Monitoring tag identifies a proposed physical measurement point or signal.

Identifiers may have identical text in different namespaces without
representing the same project object.

For example:

| Identifier namespace | Example | Meaning |
|---|---|---|
| Equipment ID | CWT-001 | Cooling tower system |
| PDD Variable ID | CWT-001 | Cooling water temperature leaving the tower |
| Monitoring tag | CWT-TT-001 | Proposed cooling tower supply temperature measurement |

These identifiers shall remain separately identifiable in the data model
and their relationships shall be explicitly maintained.

## 6. Equipment Register

The following table establishes the initial logical equipment register.

The listed equipment represents proposed monitoring entities based on the process architecture. Actual installation and configuration require verification.

| Equipment ID | Equipment description | Process area | Verification status |
|---|---|---|---|
| FEE-001 | PKC feed preparation system | Feed preparation | PROPOSED |
| FEE-002 | PKC feed conveyor | Feed preparation | PROPOSED |
| EXT-001 | Rotocel extractor | Extraction | DESIGN_BASIS |
| MSC-001 | Miscella collection vessel | Miscella handling | PROPOSED |
| PMP-001 | Miscella transfer pump | Miscella handling | PROPOSED |
| FIL-001 | Miscella filtration equipment | Miscella handling | PROPOSED |
| EVA-001 | Miscella evaporator | Oil separation | PROPOSED |
| OIL-001 | Recovered oil collection vessel | Oil separation | PROPOSED |
| DTD-001 | Desolventiser-toaster-dryer-cooler | Desolventising | DESIGN_BASIS |
| CON-001 | Extraction condenser | Solvent recovery | PROPOSED |
| CON-002 | Desolventizer condenser | Solvent recovery | PROPOSED |
| CON-003 | First-stage evaporator condenser | Solvent recovery | PROPOSED |
| CON-004 | Second-stage evaporator condenser | Solvent recovery | PROPOSED |
| CON-005 | Stripper condenser | Solvent recovery | PROPOSED |
| CWT-001 | Cooling tower system | Utilities | PROPOSED |
| TNK-001 | Solvent storage vessel | Solvent storage | PROPOSED |
| TNK-002 | Recovered solvent collection vessel | Solvent recovery | PROPOSED |
| SOL-001 | Fresh solvent transfer system | Solvent storage and distribution | PROPOSED |
| SOL-002 | Recovered solvent transfer system | Solvent storage and distribution | PROPOSED |
| UTL-001 | Steam utility monitoring boundary | Utilities | PROPOSED |
| UTL-002 | Cooling water utility monitoring boundary | Utilities | PROPOSED |
| UTL-003 | Electrical utility monitoring boundary | Utilities | PROPOSED |

The PROPOSED status indicates a logical project equipment entity
awaiting confirmation against approved plant documentation
or field verification.

The actual number of pumps, vessels, conveyors, condensers and other equipment items shall be established during engineering verification.

## 7. Equipment Monitoring Point Register

### 7.1 Feed Preparation and Conveying

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| FEE-FT-001 | FEE-001 | PKC feed throughput | tonnes/hour | Measured |
| FEE-MT-001 | FEE-002 | Feed conveyor motor current | A | Measured |
| FEE-ST-001 | FEE-002 | Feed conveyor operating status | State | Measured |
| FEE-AT-001 | FEE-001 | PKC feed moisture | % | Measured |

### 7.2 Rotocel Extraction

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| EXT-TT-001 | EXT-001 | Extractor temperature | °C | Measured |
| EXT-PT-001 | EXT-001 | Extractor pressure | Pressure unit to be verified | Measured |
| EXT-MT-001 | EXT-001 | Extractor motor current | A | Measured |
| EXT-ST-001 | EXT-001 | Extractor operating status | State | Measured |
| EXT-AT-001 | EXT-001 | Miscella concentration at extractor discharge sampling point | % or approved basis | Measured |

### 7.3 Miscella Handling and Filtration

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| MSC-FT-001 | PMP-001 | Miscella flow | L/hour or approved basis | Measured |
| MSC-MT-001 | PMP-001 | Miscella pump motor current | A | Measured |
| MSC-ST-001 | PMP-001 | Miscella pump operating status | State | Measured |
| MSC-ST-002 | FIL-001 | Filtration equipment status | State | Measured |

### 7.4 Evaporation and Oil Separation

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| EVA-TT-001 | EVA-001 | Evaporator temperature | °C | Measured |
| EVA-PT-001 | EVA-001 | Evaporator pressure | Pressure unit to be verified | Measured |
| EVA-ST-001 | EVA-001 | Evaporator operating status | State | Measured |
| OIL-LT-001 | OIL-001 | Recovered oil vessel level | % or approved basis | Measured |

### 7.5 Desolventising and Toasting

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| DTD-TT-001 | DTD-001 | DTDC temperature | °C | Measured |
| DTD-PT-001 | DTD-001 | DTDC pressure | Pressure unit to be verified | Measured |
| DTD-AT-001 | DTD-001 | Desolventised meal moisture | % | Measured |
| DTD-AT-002 | DTD-001 | Meal residual solvent | Approved laboratory unit | Measured |
| DTD-ST-001 | DTD-001 | DTDC operating status | State | Measured |


### 7.6 Condensation and Solvent Recovery

Each condenser is an independent process system with
dedicated process-side and cooling-water-side temperature
measurement points.

The five condenser systems are:

- CON-001: Extraction condenser.
- CON-002: Desolventizer condenser.
- CON-003: First-stage evaporator condenser.
- CON-004: Second-stage evaporator condenser.
- CON-005: Stripper condenser.

All condenser temperature measurements use Pt100 RTDs.

Each condenser has four dedicated temperature measurement
points:

- Vapor inlet temperature on the vapor line entering the
  condenser shell.
- Condensed-liquid outlet temperature approximately
  5–10 pipe diameters downstream of the condenser outlet,
  before the water separator, in a flooded section of pipe.
- Cooling-water inlet temperature at the condenser
  cooling-water inlet.
- Cooling-water outlet temperature at the condenser
  cooling-water outlet.

The proposed measurement locations and installation details
require verification against approved engineering drawings
and field conditions.

| Monitoring tag | PDD variable ID | Equipment ID | Variable | Unit | Instrument | Data type |
|---|---|---|---|---|---|---|
| CON-TT-001 | CND-001 | CON-001 | Extraction condenser vapor inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-002 | CND-002 | CON-001 | Extraction condenser condensed-liquid outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-003 | CND-004 | CON-001 | Extraction condenser cooling-water inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-004 | CND-005 | CON-001 | Extraction condenser cooling-water outlet temperature | °C | Pt100 RTD | Measured |
| CON-PT-001 | CND-003 | CON-001 | Extraction condenser operating pressure | kPa | Pressure transmitter, specification to be confirmed | Measured |
| CON-TT-005 | CND-007 | CON-002 | Desolventizer condenser vapor inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-006 | CND-008 | CON-002 | Desolventizer condenser condensed-liquid outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-007 | CND-009 | CON-003 | First-stage evaporator condenser vapor inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-008 | CND-010 | CON-003 | First-stage evaporator condenser condensed-liquid outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-009 | CND-011 | CON-004 | Second-stage evaporator condenser vapor inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-010 | CND-012 | CON-004 | Second-stage evaporator condenser condensed-liquid outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-011 | CND-013 | CON-005 | Stripper condenser vapor inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-012 | CND-014 | CON-005 | Stripper condenser condensed-liquid outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-013 | CND-015 | CON-002 | Desolventizer condenser cooling-water inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-014 | CND-016 | CON-002 | Desolventizer condenser cooling-water outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-015 | CND-017 | CON-003 | First-stage evaporator condenser cooling-water inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-016 | CND-018 | CON-003 | First-stage evaporator condenser cooling-water outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-017 | CND-019 | CON-004 | Second-stage evaporator condenser cooling-water inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-018 | CND-020 | CON-004 | Second-stage evaporator condenser cooling-water outlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-019 | CND-021 | CON-005 | Stripper condenser cooling-water inlet temperature | °C | Pt100 RTD | Measured |
| CON-TT-020 | CND-022 | CON-005 | Stripper condenser cooling-water outlet temperature | °C | Pt100 RTD | Measured |
| CON-ST-001 | Not assigned | CON-001 | Extraction condenser operating status | State | PLC status signal | Measured |

#### Local cooling-water pressure indication

Each condenser cooling-water inlet and outlet shall have
a separate local pressure gauge for local indication.

These gauges are not PLC pressure-transmitter measurements
and shall not be represented as such in the monitoring
data stream.

| Local instrument tag | Equipment ID | Location | Variable | Unit | Instrument |
|---|---|---|---|---|---|
| CON-PG-001 | CON-001 | Extraction condenser cooling-water inlet | Cooling-water inlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-002 | CON-001 | Extraction condenser cooling-water outlet | Cooling-water outlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-003 | CON-002 | Desolventizer condenser cooling-water inlet | Cooling-water inlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-004 | CON-002 | Desolventizer condenser cooling-water outlet | Cooling-water outlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-005 | CON-003 | First-stage evaporator condenser cooling-water inlet | Cooling-water inlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-006 | CON-003 | First-stage evaporator condenser cooling-water outlet | Cooling-water outlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-007 | CON-004 | Second-stage evaporator condenser cooling-water inlet | Cooling-water inlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-008 | CON-004 | Second-stage evaporator condenser cooling-water outlet | Cooling-water outlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-009 | CON-005 | Stripper condenser cooling-water inlet | Cooling-water inlet pressure | To be confirmed | Local pressure gauge |
| CON-PG-010 | CON-005 | Stripper condenser cooling-water outlet | Cooling-water outlet pressure | To be confirmed | Local pressure gauge |

Each local pressure gauge shall have its own suitable
independent process connection. A local pressure gauge
and a pressure transmitter shall not share one tapping
point where both are required.

Temperature sensors shall have suitable installation
connections and thermowells as determined by the approved
instrumentation design.

The existing CON-PT-001 pressure measurement applies only
to the extraction condenser in this project definition.
It shall not be assumed to represent the other four
condenser systems or their cooling-water pressures.

The five condenser systems shall retain their individual
equipment associations throughout data acquisition,
processing, monitoring and reporting.

The condensed-liquid outlet temperature is an important
indicator for monitoring condenser operation. It shall
be evaluated alongside available pressure and
cooling-water measurements.

Condenser-specific cooling-water inlet and outlet
temperatures shall remain distinct from the cooling-tower
supply and return temperature measurements.

Cooling-water temperature difference may be calculated
and trended separately for each condenser. It is an
operating indicator, not a standalone measurement of
heat duty, condenser efficiency or fouling. Interpretation
requires consideration of cooling-water flow, inlet
temperature and process heat load.

The proposed measurement locations, instrument
specifications, pressure ranges, installation arrangements
and equipment associations require verification against
approved engineering drawings and field conditions.


### 7.7 Solvent Storage and Distribution

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| SOL-LT-001 | TNK-001 | Solvent storage tank level | % or approved basis | Measured |
| SOL-LT-002 | TNK-002 | Recovered solvent vessel level | % or approved basis | Measured |
| SOL-FT-001 | SOL-001 | Fresh solvent makeup flow | L/hour | Measured |
| SOL-FT-002 | SOL-002 | Recovered solvent transfer flow | L/hour | Measured |
| SOL-ST-001 | SOL-001 | Fresh solvent transfer system status | State | Measured |
| SOL-ST-002 | SOL-002 | Recovered solvent transfer system status | State | Measured |

The actual measurement configuration, tank calibration, flow measurement basis and equipment associations must be confirmed before these monitoring points are treated as plant instrumentation.

### 7.8 Utilities

| Monitoring tag | Equipment ID | Variable | Unit | Data type |
|---|---|---|---|---|
| UTL-FT-001 | UTL-001 | Steam consumption rate | kg/hour | Measured |
| CWT-TT-001 | CWT-001 | Cooling water temperature leaving cooling tower (supply to process) | °C | Measured |
| CWT-TT-002 | CWT-001 | Cooling water temperature returning to cooling tower | °C | Measured |
| UTL-ET-001 | UTL-003 | Electrical energy consumption | kWh | Measured |

The monitoring points above are proposed project definitions.
The actual measurement locations, utility boundaries,
instrumentation and source associations must be confirmed
against approved plant documentation or field verification.

Where a utility measurement is also used for equipment-specific
monitoring, its source identity and measurement location shall
be retained to prevent duplicate representation of the same
physical measurement.

## 8. Calculated Monitoring Variables

Calculated variables shall be assigned project calculation identifiers and shall not be represented as direct instrument measurements.

| Calculation ID | Variable | Related engineering document |
|---|---|---|
| CALC-001 | Plant utilization | Process Data Dictionary |
| CALC-002 | Fresh solvent makeup intensity | Process Data Dictionary |
| CALC-003 | Apparent oil removal efficiency | Process Data Dictionary |
| CALC-004 | Gross solvent circulation intensity | Process Data Dictionary |
| CALC-005 | Unaccounted solvent | Process Data Dictionary |
| CALC-006 | Unaccounted solvent intensity | Process Data Dictionary |
| CALC-007 | Solvent recovery percentage (reserved; definition and calculation basis not approved for production use) | Process Data Dictionary |
| CALC-008 | Solvent inventory deviation | Process Data Dictionary |
| CALC-009 | Condenser performance indicator (reserved; calculation not approved for production use) | Process Data Dictionary |
| CALC-010 | Cooling tower temperature range (CWT-003) | Process Data Dictionary |
| CALC-011 | Condenser cooling-water temperature rise (CND-023) | Process Data Dictionary |

Calculation identifiers and calculated monitoring tags serve
different identification purposes.

A CALC identifier uniquely identifies a project calculation
definition in the Process Data Dictionary.

A calculated monitoring tag using the CT suffix identifies a
calculated variable exposed by the monitoring system.

Where a calculated variable is assigned a monitoring tag, the
tag shall retain its association with the applicable CALC
identifier, process area, calculation inputs and reporting
period.

A calculation identifier shall not automatically be treated
as a monitoring tag.

The assignment of calculated monitoring tags shall be
established during data model implementation.

The calculation methods, measurement requirements and limitations shall remain governed by the Process Data Dictionary.

Where a calculation basis is not approved, the associated variable shall remain undefined for production use.

## 9. Measurement and Signal Classification

Each monitoring point shall be assigned one of the following classifications:

Each monitoring value shall retain its assigned classification
throughout data acquisition, processing, storage and reporting.

Where a measured or simulated input is used to produce a
calculated output, the output shall receive its own
classification of C.

The original input values and their classifications shall
remain traceable and shall not be overwritten by the
calculated output.

| Classification | Description |
|---|---|
| M | Measured value obtained from an identified measurement source |
| C | Calculated value derived from approved input measurements or records |
| S | Simulated value generated for project testing |

Simulated values shall be explicitly identified as synthetic project data.

They must never be presented as actual plant telemetry.

Simulated data shall retain an explicit indication of its
synthetic origin and shall remain distinguishable from
measured plant data in reports, dashboards and analytical
outputs.

Simulated values shall not be used as evidence of actual
plant operating conditions.

Calculated values shall retain their input references, calculation identifier, measurement period and calculation status.

## 10. Equipment Operating Status

Where equipment operating status is included, the project shall support clearly defined equipment states.

Proposed logical states include:

- RUNNING
- STOPPED
- STARTING
- STOPPING
- FAULT
- UNKNOWN

The logical equipment states describe the interpreted
operating condition and shall not be treated as confirmed
plant states until their signal mappings have been verified.

The monitoring system shall distinguish equipment operating
state from signal availability and data quality.

Missing, stale, invalid or unavailable status signals shall
be identified separately and shall not be converted into
assumed operating states.

Where the actual equipment state cannot be established,
the monitoring system shall report UNKNOWN or an equivalent
defined status, together with the applicable signal quality
or availability condition.

The actual available equipment status signals and their state mappings shall be verified against the installed control system documentation.

An unavailable or unverified status shall not automatically be interpreted as STOPPED.

The monitoring platform shall not issue equipment start, stop, reset or control commands.

## 11. OT Asset and Cybersecurity Identification

The equipment register shall provide a logical asset reference for future OT cybersecurity monitoring.

Where available, cybersecurity records may reference:

- Project equipment ID.
- Actual verified asset identifier.
- Process area.
- Event timestamp.
- Event source.
- Security event identifier.
- Evidence reference.
- Investigation status.

OT cybersecurity assets shall be identified separately from process measurement points.

A project equipment ID shall not automatically be treated as a PLC, HMI, engineering workstation, network switch or other cybersecurity asset identifier.

The future OT asset register shall maintain separate identifiers for computing devices, network equipment, control-system components and process equipment.

Each OT cybersecurity asset shall have a unique project
asset identifier within the future OT asset register.

Where an OT asset supports or monitors a process equipment
item, the relationship shall be recorded as an association
rather than by reusing the process equipment ID.

Asset associations shall retain their verification status
and supporting engineering or cybersecurity evidence.

Actual device names, network addresses, firmware versions
and control-system identifiers shall only be recorded as
verified information when supported by approved
documentation or authorised asset discovery.

The monitoring platform shall support correlation between process events and cybersecurity events without modifying the original records.

No direct connection to live plant control systems is authorised by this register.

## 12. Data Traceability Requirements

Each monitoring record shall retain the following information where applicable:

- Project monitoring tag ID.
- Associated equipment ID.
- Process area.
- Variable description.
- Engineering unit.
- Measurement classification.
- Source identification.
- Observation timestamp.
- Ingestion timestamp.
- Reporting period where applicable.
- Measurement quality status.
- Calibration status where available.
- Verification status.
- Simulation indicator where applicable.

Each timestamp shall retain its applicable time zone or
standardised time reference.

Where source timestamps and ingestion timestamps differ,
both values shall be retained to support latency analysis
and event correlation.

Missing or unavailable metadata shall be explicitly
identified and shall not be silently replaced with assumed
values.

Corrections or transformations shall preserve the original
source value and retain a traceable reference to the
resulting value and the operation performed.

The monitoring platform shall preserve the distinction between original measurements and derived values.

Where measurement quality is insufficient for an intended calculation, the system shall retain the quality condition and prevent an unsupported result.

Missing, invalid, stale or unverified measurements shall
not be silently treated as valid inputs.

Where calibration information is unavailable, the
calibration status shall be recorded as unknown or
not verified, as applicable.

The monitoring platform shall retain the reason for
rejecting, excluding or flagging a measurement used
in an intended calculation.

## 13. Verification and Approval Status

Each equipment item and monitoring point shall have an explicit verification status.

Proposed statuses:

| Status | Meaning |
|---|---|
| PROJECT_DEFINED | Identifier created for project purposes |
| PROPOSED | Equipment or monitoring point proposed but not confirmed |
| DESIGN_BASIS | Identified from the approved or applicable plant design basis but not yet field verified |
| DOCUMENT_VERIFIED | Confirmed against an approved engineering document |
| FIELD_VERIFIED | Confirmed against actual plant installation |
| APPROVED_FOR_MONITORING | Authorised for the intended monitoring application |
| RETIRED | No longer applicable to the project or verified plant configuration |

A status change shall retain its supporting evidence and review information.

Verification and approval status changes shall be based
on documented evidence and an applicable review process.

Verification of an equipment item or monitoring point
shall not automatically imply approval for production
monitoring use.

APPROVED_FOR_MONITORING shall indicate authorisation
for the defined monitoring application and shall not
automatically establish calibration validity, measurement
accuracy or cybersecurity approval.

The applicable verification or approval status shall
remain traceable to its supporting evidence, reviewer
and review date where available.

Project-defined identifiers shall not be promoted to verified plant tags without supporting documentation or field verification.

## 14. Engineering Verification Requirements

The following information requires confirmation before actual plant deployment:

- Installed equipment list.
- Approved process flow diagrams.
- Piping and instrumentation diagrams.
- Actual equipment identification numbers.
- Installed instrument tags.
- Instrument measurement ranges.
- Instrument locations and process boundaries.
- Pressure reference conventions.
- Tank calibration and strapping tables.
- Flow measurement methods.
- Equipment operating status signal definitions.
- Instrument calibration records.
- PLC/SCADA signal mappings.
- Approved OT asset inventory.
- Authorised data acquisition interfaces.
- Measurement units, signal scaling and engineering
  interpretation.
- Data acquisition method and applicable security boundary.
- Data quality, timestamp handling and communication
  failure behaviour.
- Read-only access requirements for monitoring interfaces.
- Data source authentication and access authorisation
  requirements, where applicable.

No unverified equipment configuration, instrument tag or signal address shall be represented as confirmed plant information.

Any future plant data acquisition interface shall be
subject to documented engineering, operational and
cybersecurity review before implementation.

Monitoring interfaces shall use an authorised read-only
data acquisition approach and shall not introduce
unauthorised control paths into plant control systems.

Communication failures, unavailable data sources and
acquisition errors shall be explicitly identified and
shall not be interpreted as confirmed process conditions.

## 15. Future Development

This register shall support subsequent implementation activities:

1. Synthetic PLC/SCADA telemetry generation.
2. Process measurement data schemas.
3. Equipment-to-variable mapping.
4. Solvent reconciliation engine.
5. Process anomaly detection.
6. Equipment condition monitoring.
7. OT asset inventory integration.
8. Cybersecurity event ingestion.
9. Process and security event correlation.
10. SOC investigation and evidence reporting.
11. Explainable AI assistance.
12. Development of a separate refinery equipment and
    monitoring register during a later project phase.

The refinery module shall be developed as a separate process area and integrated into the wider industrial monitoring architecture during a later project phase.

## 16. Document Control

| Item | Value |
|---|---|
| Document | Equipment Tag Register |
| Document ID | ETR-001 |
| Version | 1.0 |
| Status | Initial engineering definition |
| Parent document | Plant Engineering Specification |
| Related document | Process Data Dictionary |
| Primary scope | PKC solvent extraction |
| Future scope | Palm kernel oil refinery |
| Identifier authority | Project-defined conventions pending verification |

Changes to equipment identification, monitoring tag conventions, process boundaries and verified instrumentation mappings shall be documented and reviewed before implementation.

This document shall be updated when approved engineering
documentation, field verification or authorised monitoring
implementation establishes new or revised equipment and
instrumentation information.

**End of Document**
