# System Architecture — PKC Extraction Monitoring Platform

## Purpose

This diagram describes the project's current software architecture
and intended future development. It does not represent a live
plant connection.

## System Architecture

```mermaid
flowchart TD
    A["Synthetic Process Telemetry"] --> B["Data Input"]
    B --> C["JSON Schema Validation"]
    C --> D["Measurement Quality Checks"]
    D --> E["Engineering Calculations"]
    E --> F["Process Monitoring Results"]
    F --> G["Reports and Verification Evidence"]

    H["Automated Software Tests"] --> C
    H --> D
    H --> E

    I["Read-Only Design Principle"] --- B
    I --- F

    F -.-> J["Future AI Anomaly Detection"]
    K["Future OT Security Event Sources"] -.-> L["Future Event Correlation"]
    J -.-> L

    style A fill:#e8f1fb,stroke:#376a9b
    style G fill:#e8f1fb,stroke:#376a9b
    style J stroke-dasharray: 5 5
    style K stroke-dasharray: 5 5
    style L stroke-dasharray: 5 5
```

## Current Implementation

- Synthetic telemetry is used for development and testing.
- Measurements are checked against a defined JSON schema.
- Data-quality checks identify invalid or questionable records.
- Engineering calculations produce separately identified calculated data.
- Reports and automated tests provide verification evidence.
- The platform does not issue PLC or SCADA control commands.
## Future Development

AI-based anomaly detection and OT security event correlation are
future capabilities, not claims of completed deployment.
## Operational Boundary

No live plant connection or control-system write capability is
implemented in this project.
