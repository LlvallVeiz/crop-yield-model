# Design decisions

- **Stdlib only.** No numpy/pandas: every formula stays readable and the
  project runs anywhere Python 3.10+ runs.
- **Two biomass pathways.** RUE (Monteith) is the primary yield pathway;
  AquaCrop WP* is an independent cross-check. Both are reported; neither is
  tuned to match the other.
- **ET0 auto-selection.** Penman-Monteith when humidity and wind exist,
  Hargreaves-Samani otherwise; the method used is stored in the summary so
  results are never ambiguous about which ET0 produced them.
- **Deterministic weather.** `random.Random(seed)` with a Markov rain chain:
  same seed, same season, byte-identical outputs. Scenario differences come
  only from the documented scale/offset/irrigation changes.
- **Single soil layer.** A bucket keeps the water balance exactly
  conservative and hand-checkable, at the cost of realism (see Limitations
  in the README).
- **CSV weather input.** Real station data can replace the generator via
  `--weather-csv` (columns `doy,tmin,tmax,rs,rain[,rh,u2,date]`).
