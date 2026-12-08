# Example results

Produced by `python examples/run_examples.py` (seed 42, latitude -7.0,
ET0 auto → Penman-Monteith because synthetic weather carries humidity/wind).
Numbers below are copied from that run's output; regenerate to reproduce.

| Scenario | Days | Rain (mm) | Irrig. (mm) | ETa (mm) | Biomass RUE (g/m2) | Biomass WP (g/m2) | Yield RUE (t/ha) | Yield WP (t/ha) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 96 | 200.0 | 0.0 | 266.9 | 1884.2 | 1677.3 | 9.42 | 8.39 |
| dry | 96 | 120.0 | 0.0 | 214.6 | 1498.3 | 1276.9 | 7.49 | 6.38 |
| wet | 96 | 280.0 | 0.0 | 316.4 | 2253.8 | 2063.6 | 11.27 | 10.32 |
| hot | 91 | 170.8 | 0.0 | 258.4 | 1718.0 | 1530.3 | 8.59 | 7.65 |
| irrigated | 96 | 200.0 | 390.0 | 348.4 | 2538.5 | 2276.3 | 12.69 | 11.38 |

Validation: 16/16 checks passed (see `output/validation.json`).
Unit tests: 115 tests, OK (`python scripts/run_tests.py`).

Notes on reading these numbers:

- The RUE and WP* pathways differ by roughly 1 t/ha in every scenario; both
  are reported as-is rather than tuned to agree.
- The `hot` season ends earlier (91 vs 96 days) because +2 °C accumulates
  GDD faster, so its rain total covers fewer days.
- Irrigation (390 mm over the season) removes most water stress, which is
  why the irrigated yield is the ceiling in this synthetic setup.

Outputs in `output/`: per-scenario daily CSVs, `compare_summary.json`,
`validation.json`, `report.md`, `report.html`, and SVG charts
(`yield_by_scenario.svg`, `yield_wp_by_scenario.svg`, `biomass_curve.svg`,
`storage_curve.svg`, `lai_ks_curve.svg`).
