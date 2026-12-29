# `A-02` — Open-Source Pinch Analysis & Automated HEN Retrofit Engine for Textile Dye-Houses

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Design & Optimization | **Tier:** Intermediate | **Priority Score:** 8.42/10 (Rank #19)  
> **Contribution Class:** `Integration + Domain Case Study` | **Data Provenance:** `synthetic_industrial_stream_table`

## Engineering Problem
Small-to-medium textile dyeing units (e.g., Tamil Nadu clusters) dump hot dye-bath effluent (60–95 °C) while burning firewood/coal/steam to heat cold makeup water, inflating boiler fuel bills and CO₂ emissions.

## Scope & Implementation Summary
Automated Pinch Analysis Problem Table Algorithm (PTA), Grand Composite Curve (GCC), minimum hot/cold utility targeting (Q_Hmin, Q_Cmin), and ΔT_min economic trade-off for textile dye-house effluents.

## Mathematical Model & Governing Equations
- Shifted temperatures: $T_{hot}^* = T_{hot} - \Delta T_{min}/2,\ T_{cold}^* = T_{cold} + \Delta T_{min}/2$
- Interval heat balance: $\Delta H_k = (\sum CP_{cold} - \sum CP_{hot}) \Delta T_k$
- Cascaded deficit: $Q_{H,min} = \max(0, -\min R_k)$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/pinch-hen-textile-retrofit.git
cd pinch-hen-textile-retrofit
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m pinch_hen.cli --out-dir results
```

## Repository Layout
```text
pinch-hen-textile-retrofit/
├── src/pinch_hen/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Kemp, I. C. (2007). *Pinch Analysis and Process Integration* (2nd ed.). Butterworth-Heinemann.
- Linnhoff, B., & Hindmarsh, E. (1983). *Chem. Eng. Sci.*, 38(5), 745-763.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/pinch-hen-textile-retrofit`.
