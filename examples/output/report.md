# Crop Yield Model -- Simulation Report

> Educational model only -- NOT an agronomic recommendation tool. Synthetic weather, single soil layer, no nutrients/pests, no field calibration.

## Scenario comparison

| Scenario | Days | Rain (mm) | Irrig. (mm) | ETa (mm) | Biomass RUE (g/m2) | Biomass WP (g/m2) | Yield RUE (t/ha) | Yield WP (t/ha) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| normal | 96 | 200.0 | 0.0 | 266.9 | 1884.2 | 1677.3 | 9.42 | 8.39 |
| dry | 96 | 120.0 | 0.0 | 214.6 | 1498.3 | 1276.9 | 7.49 | 6.38 |
| wet | 96 | 280.0 | 0.0 | 316.4 | 2253.8 | 2063.6 | 11.27 | 10.32 |
| hot | 91 | 170.8 | 0.0 | 258.4 | 1718.0 | 1530.3 | 8.59 | 7.65 |
| irrigated | 96 | 200.0 | 390.0 | 348.4 | 2538.5 | 2276.3 | 12.69 | 11.38 |

## normal -- Normal (rainfed baseline)

- ET0 method: penman-monteith; final GDD 1501.8; maturity day 96
- Water: rain 200.0 mm, irrigation 0.0 mm, ETa 266.9 mm, drainage 0.0 mm
- Storage: 136.0 -> 69.1 mm (TAW 170.0 mm)
- Biomass: RUE pathway 1884.2 g/m2; AquaCrop WP* cross-check 1677.3 g/m2 (reported honestly, not forced to agree)
- Effective harvest index 0.500 (heat factor 1.000)
- Yield: RUE 9.42 t/ha; WP 8.39 t/ha

## dry -- Dry (rain x0.6)

- ET0 method: penman-monteith; final GDD 1501.8; maturity day 96
- Water: rain 120.0 mm, irrigation 0.0 mm, ETa 214.6 mm, drainage 0.0 mm
- Storage: 136.0 -> 41.4 mm (TAW 170.0 mm)
- Biomass: RUE pathway 1498.3 g/m2; AquaCrop WP* cross-check 1276.9 g/m2 (reported honestly, not forced to agree)
- Effective harvest index 0.500 (heat factor 1.000)
- Yield: RUE 7.49 t/ha; WP 6.38 t/ha

## wet -- Wet (rain x1.4)

- ET0 method: penman-monteith; final GDD 1501.8; maturity day 96
- Water: rain 280.0 mm, irrigation 0.0 mm, ETa 316.4 mm, drainage 0.0 mm
- Storage: 136.0 -> 99.6 mm (TAW 170.0 mm)
- Biomass: RUE pathway 2253.8 g/m2; AquaCrop WP* cross-check 2063.6 g/m2 (reported honestly, not forced to agree)
- Effective harvest index 0.500 (heat factor 1.000)
- Yield: RUE 11.27 t/ha; WP 10.32 t/ha

## hot -- Hot (+2 C)

- ET0 method: penman-monteith; final GDD 1515.7; maturity day 91
- Water: rain 170.8 mm, irrigation 0.0 mm, ETa 258.4 mm, drainage 0.0 mm
- Storage: 136.0 -> 48.4 mm (TAW 170.0 mm)
- Biomass: RUE pathway 1718.0 g/m2; AquaCrop WP* cross-check 1530.3 g/m2 (reported honestly, not forced to agree)
- Effective harvest index 0.500 (heat factor 1.000)
- Yield: RUE 8.59 t/ha; WP 7.65 t/ha

## irrigated -- Scheduled irrigation

- ET0 method: penman-monteith; final GDD 1501.8; maturity day 96
- Water: rain 200.0 mm, irrigation 390.0 mm, ETa 348.4 mm, drainage 209.1 mm
- Storage: 136.0 -> 168.5 mm (TAW 170.0 mm)
- Biomass: RUE pathway 2538.5 g/m2; AquaCrop WP* cross-check 2276.3 g/m2 (reported honestly, not forced to agree)
- Effective harvest index 0.500 (heat factor 1.000)
- Yield: RUE 12.69 t/ha; WP 11.38 t/ha

## Validation checks

- PASS gdd_capped_hand: GDD(20,32)=15.0 expected 15
- PASS gdd_below_base_zero: GDD(5,9)=0.0
- PASS ra_equator_equinox: Ra=37.82 MJ/m2/day
- PASS et0_hargreaves_hand: ET0=4.661 expected 4.661 mm/day
- PASS water_conservation: in-out=-66.8698 dStorage=-66.8698
- PASS interception_zero_lai: f(LAI=0)=0
- PASS interception_large_lai: f(LAI=10)=0.9985
- PASS rue_one_day_exact: dB=19.0 g/m2 expected 19
- PASS yield_conversion: yield=10.0 t/ha expected 10
- PASS ks_full_when_wet: Ks=1 at FC
- PASS ks_below_one_when_dry: Ks(dry)=0.222
- PASS irrigated_beats_rainfed: irrigated=12.693 rainfed=9.421 t/ha
- PASS gdd_monotone: final GDD=1501.8
- PASS dry_less_rain: dry=120.0 normal=200.0 mm
- PASS biomass_positive: RUE=1884.2 WP=1677.3 g/m2
- PASS soil_step_conservation: residual=0.00e+00
