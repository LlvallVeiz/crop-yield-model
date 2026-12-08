# Usage

```bash
python main.py weather                      # synthetic weather summary (JSON)
python main.py simulate --scenario dry      # one scenario summary (JSON)
python main.py simulate --scenario irrigated --out examples/output
python main.py compare                      # all scenarios, Markdown table
python main.py validate                     # hand-checkable validation checks
python main.py report --out examples/output # Markdown + HTML + SVG report
python scripts/run_tests.py                 # unit tests
python examples/run_examples.py             # regenerate all example outputs
```

Options: `--seed`, `--lat`, `--days`, `--et0 {auto,hargreaves,penman-monteith}`,
`--weather-csv PATH` (columns `doy,tmin,tmax,rs,rain[,rh,u2,date]`;
rs in MJ/m²/day, rain in mm, temperatures in °C).

Scenarios: `normal` (rainfed baseline), `rainfed` (alias), `dry` (rain ×0.6),
`wet` (rain ×1.4), `hot` (+2 °C), `irrigated` (30 mm every 7 days).
