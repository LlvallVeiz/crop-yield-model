# Validation

`python main.py validate` runs hand-checkable checks; the unit-test suite
(`python scripts/run_tests.py`) covers each module. Checks include:

1. Capped GDD by hand: GDD(20, 32) = 15 exactly.
2. GDD = 0 below base temperature.
3. Ra at equator near equinox in the plausible 33-42 MJ/m²/day band.
4. Hargreaves-Samani ET0 recomputed independently in the check.
5. Seasonal water conservation: inputs − outputs = Δstorage (1e-6 mm).
6. Interception f(LAI=0) = 0 and f(LAI=10) > 0.99.
7. One-day RUE biomass = RUE × PAR_int exactly (19 g/m² for the test values).
8. Yield conversion: 2000 g/m² × HI 0.5 = 10 t/ha.
9. Ks = 1 at field capacity and Ks < 1 when dry.
10. Irrigated yield ≥ rainfed yield under identical weather seed.
11. GDD accumulation is monotone non-decreasing.
12. Dry scenario (rain ×0.6) receives less rain than normal.
13. Both biomass pathways positive.
14. Single soil-step conservation residual < 1e-9 mm.

These are *internal-consistency* checks. They do not validate the model
against field data; no field calibration is claimed anywhere in this repo.
