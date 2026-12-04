# AI-Enabled Industrial OT Security and Process Monitoring Platform

## 1. Project Overview

An engineering-led, read-only industrial process monitoring and defensive OT cybersecurity project, initially focused on a 50-tonne-per-day palm kernel cake (PKC) solvent-extraction plant using an SRG hexane extraction process.

The project establishes a structured industrial data foundation for process monitoring, engineering calculations, measurement-quality validation and future OT cybersecurity integration.

The initial implementation uses synthetic process telemetry and project-defined engineering measurement points. It does not represent verified live plant instrumentation or actual production telemetry.

The long-term objective is to develop an integrated industrial intelligence platform combining process engineering, OT cybersecurity, data analytics and explainable AI.

## 2. Engineering Design Basis

- Process: Palm kernel cake solvent extraction.
- Design capacity: 50 tonnes per day.
- Extraction system: Rotocel extractor.
- Solvent: SRG hexane.
- Operating assumption: 24-hour operation.
- Initial scope: Extraction plant monitoring.
- Future scope: Separate palm kernel oil refinery monitoring module.

The engineering definitions and proposed measurement points are documented in the Plant Engineering Specification, Process Data Dictionary and Equipment Tag Register.

Project-defined equipment IDs and instrument tags are proposed monitoring references. They must not be interpreted as confirmed installed plant tags.

## 3. Implemented Capabilities

### 3.1 Engineering and Process Data Foundation

- Structured process variable definitions.
- Equipment identification and proposed monitoring tag register.
- Measured, calculated and simulated data classifications.
- Process measurement data schema.
- Standardised measurement quality statuses and flags.
- Data traceability and source identification requirements.

### 3.2 Synthetic Process Telemetry

- Synthetic process telemetry generation.
- Configurable sampling periods and intervals.
- Timezone-aware observation timestamps.
- Reproducible synthetic measurement values.
- Explicit simulation source identification.
- Atomic output-file replacement.

All generated process measurements are classified as simulated (S), not actual plant measurements.

### 3.3 Engineering Calculations

The current calculation implementation includes condenser cooling-water temperature rise (CALC-011).

The calculation is performed independently for five defined condenser systems, retaining the associated equipment identity, input references and timestamps.

The output records are classified as calculated (C). They retain traceability to their simulated source measurements.

Other engineering calculations are defined in the Process Data Dictionary, but should not be assumed to have production-ready software implementations unless separately identified as implemented.

### 3.4 Data Validation and Testing

- JSON Schema validation using Draft 2020-12.
- Measurement quality status and flag validation.
- Required-field and data-type checks.
- Timestamp and duplicate-record checks.
- Automated tests for synthetic telemetry generation.
- Automated tests for engineering calculations and calculated telemetry.

## 4. Technology Stack

**Runtime**
- Python
- JSON Schema
- `jsonschema`

**Development and testing**
- Pytest

## 5. Repository Structure

```text
.
├── data/
│   ├── schemas/
│   └── synthetic/
├── docs/
│   ├── operations/
│   └── process-data/
├── scripts/
├── src/
│   └── data/
├── tests/
├── requirements.txt
└── requirements-dev.txt
```

### 5.1 Architecture Documentation

The following diagrams explain the current monitoring design, PKC process context and proposed OT cybersecurity architecture:

- [System Architecture](docs/architecture/system-architecture.md)
- [PKC Extraction Process Flow](docs/architecture/pkc-extraction-process-flow.md)
- [Conceptual OT Cybersecurity Architecture](docs/architecture/ot-cybersecurity-architecture.md)

## 6. Running the Project

### 6.1 Install dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 6.2 Generate synthetic process telemetry

```bash
python scripts/generate_synthetic_telemetry.py
```

### 6.3 Generate calculated condenser telemetry

```bash
python scripts/generate_calculated_telemetry.py
```

### 6.4 Run automated tests

```bash
python -m pytest -q
```

## 7. Safety and Security Boundaries

This project is an educational and engineering portfolio implementation.

- No live PLC or SCADA connection is implemented.
- No direct industrial network connection is implemented.
- No operational control commands are issued.
- No plant operating conditions are changed.
- Synthetic measurements are not actual plant telemetry.
- Calculated outputs are illustrative and depend on their source measurements.
- Proposed equipment IDs and monitoring tags require engineering verification.
- Calculated indicators do not independently establish equipment failure or process abnormalities.

The platform is intended for read-only monitoring and analytical development, not as a replacement for process control systems, safety instrumented systems, approved operating procedures or operator judgement.

## 8. Current Development Status

**Implemented foundation**
- Engineering documentation and proposed equipment/tag definitions.
- Process measurement schema and validation.
- Synthetic telemetry generation.
- CALC-011 condenser cooling-water temperature-rise calculation.
- Automated test suite.

**Future development**
- Solvent inventory reconciliation engine.
- Broader extraction performance calculations.
- Process anomaly detection.
- Equipment condition monitoring.
- Synthetic PLC/SCADA data integration.
- OT asset inventory and cybersecurity event ingestion.
- Process and cybersecurity event correlation.
- Explainable AI-assisted investigation.
- SOC-oriented reporting.
- Interactive operational dashboards.

### Verification Evidence

The current software verification results are documented in:

[Stage 7 — Software Verification Evidence](docs/testing/stage7-verification.md)

The recorded verification run passed all 151 automated tests. The process-telemetry quality inspection assessed 324 simulated records from `data/synthetic/process_telemetry.jsonl`; all 324 passed schema validation, with no reported data-quality findings. The separate calculated-telemetry dataset is not included in this quality report.

Palm kernel oil refinery monitoring is planned as a separate future development phase.

## 9. Disclaimer

This project does not provide operational control, safety protection or autonomous process diagnosis.

Analytical outputs are indicators for engineering review and human verification. They do not independently confirm solvent loss, equipment failure, process faults or cyberattacks.
