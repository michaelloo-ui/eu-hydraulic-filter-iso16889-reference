# European Industrial Filtration & ISO 16889 Beta-Ratio Reference (Hydraulic, AISI 316L & Vacuum Oil-Mist)

> Open-data engineering reference tables, CSV/JSON metric specification datasets, multilingual industrial terminology (EN / DE / ES / FR), and a zero-dependency Python verification CLI — maintained by **[FilterElements](https://filterelements.eu/en/)** (industrial supply desk of **TCS NEXUS, S.L.**, Valencia, Spain · EU VIES `ESB27533330`).

## What Is Included

- `data/flagship_metric_specifications.csv` & `.json` — Structured metric technical specifications (`18` industrial reference configurations, zero pricing, strictly technical engineering fields).
- `tools/iso16889_beta_calculator.py` — Zero-dependency Python 3 engineering calculator for quick bench/workshop verification.
- `docs/multilingual_glossary_en_de_es_fr.md` — Verified English, German, Spanish, and French industrial terminology across all product families and standards.
- Interactive web calculators, vector engineering drawings, and printable single-page A4 technical datasheets are hosted live at **[https://filterelements.eu/en/](https://filterelements.eu/en/)** (also in [Deutsch](https://filterelements.eu/de/), [Español](https://filterelements.eu/es/), and [Français](https://filterelements.eu/fr/)).

## Quick CLI Usage

```bash
python3 tools/iso16889_beta_calculator.py --help
python3 tools/iso16889_beta_calculator.py
```

## European Industrial Filter Cross-Reference Summary

| OEM / Housing Reference | Metric Dimensions | Rating / Beta | Collapse / ΔP | Seal Elastomers |
| :--- | :--- | :--- | :--- | :--- |
| `Hydac 0110 D 010 ON / 1250488` | Ø47 × Ø22 × 155 mm | 10 µm · β10(c) ≥ 200 | 20 bar ON (210 bar BH4HC opt.) | NBR / FKM (FPM) |
| `Hydac 0160 D 010 ON / 1250490` | Ø69 × Ø34 × 115 mm | 10 µm · β10(c) ≥ 200 | 20 bar ON (210 bar BH4HC opt.) | NBR / FKM (FPM) |
| `Hydac 0240 D 010 ON / 1250491` | Ø69 × Ø34 × 175 mm | 10 µm · β10(c) ≥ 200 | 20 bar ON (210 bar BH4HC opt.) | NBR / FKM (FPM) |
| `Hydac 0330 D 010 ON / 1250493` | Ø91 × Ø48 × 164 mm | 10 µm · β10(c) ≥ 200 | 20 bar ON (210 bar BH4HC opt.) | NBR / FKM (FPM) |
| `Hydac 0330 R 010 ON / 1262993` | Ø95 × Ø48 × 195 mm | 10 µm · β10(c) ≥ 200 | 20 bar (Return) | NBR / FKM |
| `Hydac 0660 R 020 ON / 1263018` | Ø114 × Ø68 × 334 mm | 20 µm · β20(c) ≥ 200 | 20 bar (Return) | NBR / FKM |
| `10" DOE 316L Sintered Mesh (10 µm)` | Ø64 × Ø30 × 250 mm | 10 µm · ISO 4003 BP | 10 bar ΔP | EPDM / FKM / PTFE |
| `20" Code 222 316L Sintered (25 µm)` | Ø64 × Ø30 × 508 mm | 25 µm · ISO 4003 BP | 10 bar ΔP | Dual AS568-222 FKM/EPDM |
| `10" Code 222 316L Sintered (50 µm)` | Ø64 × Ø30 × 250 mm | 50 µm · Open-Mesh | 10 bar ΔP | Dual AS568-222 FKM/EPDM |
| `10" DOE Pleated 316L Mesh (40 µm)` | Ø65 × Ø28 × 250 mm | 40 µm · High-Area | 15 bar ΔP | FKM / PTFE / Metal |
| `20" Code 226 Pleated 316L (10 µm)` | Ø68 × Ø28 × 508 mm | 10 µm · High-Temp | 15 bar ΔP | Code 226 FKM / PTFE |
| `Busch 0532140154 (RA0010E–0020D)` | Ø53 × 120 mm | 0.3 µm Coalescing | ΔP ≤ 0.15 bar | FKM (FPM) O-Ring |
| `Busch 0532140155 (RA0021)` | Ø72 × 130 mm | 0.3 µm Coalescing | ΔP ≤ 0.15 bar | FKM (FPM) O-Ring |
| `Busch 0532140159 (RA0160–RA0302)` | Ø72 × 373 mm | 0.3 µm Coalescing | ΔP ≤ 0.15 bar | FKM (FPM) O-Ring |
| `Size 2 Strainer / Bag (Ø180×810 mm)` | Size 2 (Bag Ø180×810 · Basket ~660–760 mm) | 25 µm Bag / 3 mm Basket | 6 bar Housing | Welded PP / EPDM / FKM |
| `Dust Cartridge 325×215×660 ePTFE` | Ø325 × Ø215 × 660 mm | 99.9% @ 0.5 µm | Pulse-Jet 6 bar | Molded EPDM Gasket |


## Deep Engineering Guides (EN / DE / ES / FR)

- [ISO 16889 Beta Ratio & Micron Selection Guide for Hydraulic Systems](https://filterelements.eu/en/guides/iso-16889-beta-ratio-micron-selection-guide/)
- [316L Sintered Wire Mesh vs. Pleated Mesh: Backwash Life & Bubble-Point Limits](https://filterelements.eu/en/guides/316l-sintered-wire-mesh-vs-pleated-mesh-bubble-point/)
- [Vacuum Pump Oil-Mist Separator Changeout: Stopping Exhaust Smoke & Oil Loss](https://filterelements.eu/en/guides/vacuum-pump-oil-mist-separator-changeout-troubleshooting/)
- [NBR vs. FKM (FPM) vs. EPDM Seals in Hydraulic & Chemical Filtration](https://filterelements.eu/en/guides/nbr-vs-fkm-fpm-vs-epdm-filter-seals-compatibility/)
- [DOE vs. Code 222 vs. Code 226 Cartridge End-Cap Identification Guide](https://filterelements.eu/en/guides/doe-vs-code-222-vs-code-226-cartridge-end-cap-guide/)
- [Spunbond Polyester vs. ePTFE-Membrane Dust Cartridges for Fine Fumes](https://filterelements.eu/en/guides/spunbond-polyester-vs-ptfe-membrane-dust-cartridges/)

## Open Technical Resources

- **Live Web Reference & Calculators**: https://filterelements.eu/en/
- **Machine-Readable Knowledge Base (`llms.txt`)**: https://filterelements.eu/llms.txt
- **Full Technical Specification Dump (`llms-full.txt`)**: https://filterelements.eu/llms-full.txt
- **European B2B Supply & Ordering Documentation**: https://filterelements.eu/en/eu-b2b-ordering/

---

*Maintained by FilterElements — TCS NEXUS, S.L., Calle Turia 53, Bajo Izquierda, 46008 Valencia, Spain (EU VIES: `ESB27533330` · Technical Desk: `info@filterelements.eu`). All third-party OEM names or standard references are cited strictly for dimensional and engineering compatibility identification.*
