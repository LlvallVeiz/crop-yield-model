# crop-yield-model

An educational, end-to-end **maize crop-yield simulation** in pure Python
(standard library only — no numpy/pandas). It wires together the classic
building blocks of crop models: synthetic or CSV weather → FAO-56 reference
evapotranspiration → thermal-time phenology → canopy light interception →
single-layer soil water balance → biomass by two independent pathways →
yield via harvest index.

> **Disclaimer:** This is a teaching model, **not** an agronomic
> recommendation tool. Weather is synthetic by default, the soil is one
> bucket layer, and there are no nutrients, pests, diseases, or field
> calibration. Do not use its yields for planting or irrigation decisions.

## Headline results (real run, seed 42)

| Scenario | Days | Rain (mm) | Irrig. (mm) | ETa (mm) | Biomass RUE (g/m2) | Biomass WP (g/m2) | Yield RUE (t/ha) | Yield WP (t/ha) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 96 | 200.0 | 0.0 | 266.9 | 1884.2 | 1677.3 | 9.42 | 8.39 |
| dry | 96 | 120.0 | 0.0 | 214.6 | 1498.3 | 1276.9 | 7.49 | 6.38 |
| wet | 96 | 280.0 | 0.0 | 316.4 | 2253.8 | 2063.6 | 11.27 | 10.32 |
| hot | 91 | 170.8 | 0.0 | 258.4 | 1718.0 | 1530.3 | 8.59 | 7.65 |
| irrigated | 96 | 200.0 | 390.0 | 348.4 | 2538.5 | 2276.3 | 12.69 | 11.38 |

Reproduce with `python examples/run_examples.py`; full outputs (daily CSVs,
JSON, Markdown/HTML report, SVG charts) land in `examples/output/`, and
`examples/RESULTS.md` documents the run. Validation: 16/16 hand-checkable
checks pass; 115 unit tests pass.

## How it works

- **Weather:** deterministic seeded generator (Markov-chain rainfall,
  seasonal temperature/radiation) or your own CSV
  (`doy,tmin,tmax,rs,rain[,rh,u2,date]`).
- **ET0:** FAO-56 Penman-Monteith when humidity + wind are available,
  Hargreaves-Samani otherwise; extraterrestrial radiation Ra from FAO-56
  solar geometry. The method used is recorded in every summary.
- **Phenology:** capped growing degree days (Tbase 10 °C, Tupper 30 °C);
  stages emergence → vegetative → flowering → grain fill → maturity.
- **Canopy:** logistic LAI in thermal time, Beer-Lambert interception
  f = 1 − exp(−k·LAI), PAR ≈ 0.48 × Rs.
- **Soil water:** one bucket between wilting point and field capacity;
  ETc = Kc·ET0 with FAO-56 maize Kc (0.30 / 1.20 / 0.35); FAO-56 stress
  coefficient Ks with RAW = p·TAW (p = 0.55). Water conservation is exact.
- **Biomass, two pathways:** Monteith radiation-use efficiency
  (RUE 3.8 g/MJ intercepted PAR, C4 maize) **and** AquaCrop normalized
  water productivity B = WP*·Σ(Tr/ET0) (WP* 33.7 g/m²) as an independent
  cross-check. Both are reported honestly — they are not forced to agree.
- **Yield:** biomass × harvest index (0.50 default, reduced by a simple
  flowering heat-stress factor above 35 °C); 100 g/m² = 1 t/ha.
- **Scenarios:** normal (rainfed baseline), dry (rain ×0.6), wet (×1.4),
  hot (+2 °C), irrigated (30 mm every 7 days), rainfed (alias of normal).

## Quick start

```bash
python main.py weather                       # synthetic weather summary
python main.py simulate --scenario dry       # single scenario (JSON)
python main.py compare                       # all scenarios (table)
python main.py validate                      # 16 hand-checkable checks
python main.py report --out examples/output  # Markdown + HTML + SVG
python scripts/run_tests.py                  # 115 unit tests
python examples/run_examples.py              # regenerate example outputs
```

Use real weather: `python main.py simulate --weather-csv data/sample_weather.csv`
(the sample file only demonstrates the format).

## Project structure

```
src/crop_yield_model/   weather, et0, phenology, canopy, soil, biomass,
                        stress, scenarios, simulate, validate, report,
                        svgplot, io_utils, config, constants, cli
tests/                  115 unit tests across 7 files
docs/                   RESEARCH.md, FORMULAS.md, VALIDATION.md,
                        DESIGN.md, USAGE.md
examples/               run_examples.py, RESULTS.md, output/
data/                   sample weather CSV + format notes
scripts/run_tests.py    test runner
main.py                 CLI entry point
```

## Design decisions

- Stdlib only, so every formula stays readable and hand-checkable.
- Deterministic seeds: scenario differences come only from the documented
  rain scale / temperature offset / irrigation schedule.
- ET0 method is explicit in outputs; `--et0` can force either method.
- The WP* pathway exists to cross-check RUE, not to be averaged with it.

## Limitations

- Single soil layer; no runoff curve number, capillary rise, or root growth.
- No nitrogen/phosphorus limitation, pests, diseases, or lodging.
- Synthetic weather is not station data; yields are illustrative.
- No field calibration: parameters are literature defaults for maize, and
  validation here means internal consistency (hand checks, conservation),
  not agreement with measured yields.

## References

Allen et al. (1998) FAO Irrigation and Drainage Paper 56; Doorenbos &
Kassam (1979) FAO Paper 33; Hargreaves & Samani (1985); Monteith (1977)
*Phil. Trans. R. Soc. B* 281:277-294; Steduto et al. (2009) *Agron. J.*
101:426-437; Raes et al. (2009) *Agron. J.* 101:438-447; Sinclair &
Muchow (1999) RUE review; Jones et al. (2003) DSSAT; FAO AquaCrop
Reference Manual. Full citations in `docs/RESEARCH.md`.

## License

MIT — see `LICENSE`.
