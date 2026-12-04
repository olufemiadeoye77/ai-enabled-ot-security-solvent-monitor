# PKC Solvent-Extraction Process — Simplified Block Flow

## Purpose

Simplified process overview for the 50 TPD PKC solvent-extraction
monitoring project. This is not a verified plant P&ID.

## Process Block Flow

```mermaid
flowchart TD
    A["PKC Feed"] --> B["Rotocel Solvent Extractor"]
    C["Recovered Hexane"] --> B
    B --> D["Wet Extracted Meal"]
    B --> E["Miscella: Oil + Hexane"]
    D --> F["DTDC Desolventising and Meal Treatment"]
    F --> G["Extracted Meal"]
    E --> H["Three-Stage Evaporation"]
    H --> I["Oil Stripping"]
    I --> J["Crude Palm Kernel Oil"]
    H --> K["Hexane Vapour Recovery"]
    I --> K
    F --> K
    K --> L["Condensation and Solvent Recovery"]
    L --> C
```

## Main Process Sections

1. **Extraction:** PKC is processed in the Rotocel extractor using SRG hexane.
2. **Meal treatment:** Wet extracted meal proceeds to the DTDC.
3. **Miscella recovery:** The oil-hexane mixture passes through three-stage evaporation and oil stripping.
4. **Oil output:** Crude palm kernel oil leaves the recovery section.
5. **Solvent recovery:** Hexane vapours are condensed and returned to the solvent circuit.

## Monitoring Context

The project provides a foundation for process measurements, data-quality checks, engineering calculations and reporting.

## Engineering Limitations

- Simplified process representation only.
- No detailed pipe routing or valve arrangements.
- No unverified equipment or instrument tags.
- No live plant telemetry or control connections.
- Detailed configuration must be confirmed against approved plant documentation.
