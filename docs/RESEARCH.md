# Research background

> **Educational model only.** This project teaches how the major blocks of a
> crop model fit together. It is **not** an agronomic recommendation tool:
> weather is synthetic (or user-supplied), the soil is a single bucket, there
> are no nutrients, pests, diseases, or field calibration.

## Why these components?

Operational crop models (DSSAT, APSIM, AquaCrop) differ in detail but share a
common skeleton: weather drives development (thermal time) and water demand
(ET0); the canopy intercepts radiation; a soil water balance limits
transpiration; biomass accumulates from intercepted light or from
transpiration; yield is biomass times a harvest index. This project
implements that skeleton with textbook formulations so every step can be
checked by hand.

## Reference evapotranspiration (ET0)

- **FAO-56 Penman-Monteith** (Allen et al. 1998) is the FAO standard for a
  hypothetical grass reference surface. It needs temperature, radiation,
  humidity, and wind.
- **Hargreaves-Samani (1985)** needs only temperature and extraterrestrial
  radiation Ra, so it is the fallback when humidity/wind are unavailable.
- This project computes Ra from latitude and day-of-year with the FAO-56
  solar-geometry equations, uses Penman-Monteith when `rh` and `u2` are
  present (`--et0 auto`), and otherwise Hargreaves-Samani. The choice is
  recorded in every summary.

## Phenology and canopy

Maize development is driven by growing degree days with base 10 °C and an
upper cap of 30 °C (capped method). Leaf area index follows a logistic curve
in thermal time with late-season senescence; intercepted photosynthetically
active radiation (PAR) uses Beer-Lambert attenuation, with PAR approximated
as 0.48 × incoming shortwave radiation.

## Soil water and stress

A single-layer bucket holds plant-available water between wilting point and
field capacity. Crop demand is ETc = Kc × ET0 with FAO-56 maize coefficients
(Kc ini 0.30, mid 1.20, end 0.35, FAO-56 Table 12). The water-stress
coefficient Ks follows FAO-56: Ks = 1 while depletion stays within readily
available water RAW = p × TAW (p = 0.55 for maize, FAO-56 Table 22), then
declines linearly. This is the same conceptual family as the Ky yield-response
framework of Doorenbos & Kassam (1979, FAO Paper 33).

## Biomass: two pathways, reported honestly

1. **Radiation-use efficiency (Monteith 1977):** dB = RUE × intercepted PAR ×
   stress. Maize is a C4 crop; RUE values around 3.5-4.0 g/MJ of intercepted
   PAR are commonly reported (see Sinclair & Muchow 1999 review). Default
   3.8 g/MJ, configurable.
2. **AquaCrop water productivity (Steduto et al. 2009; Raes et al. 2009):**
   B = WP* × Σ(Tr/ET0), with normalized WP* = 33.7 g/m² for maize.

Both pathways are computed and reported side by side. They are *not* forced
to agree; their difference is itself informative about model structure.

## Yield

Yield = biomass × harvest index, with maize HI = 0.50 by default, reduced by
a simple heat-stress factor when flowering coincides with Tmax > 35 °C.
Unit conversion: 100 g/m² = 1 t/ha.

## References

- Allen, R.G., Pereira, L.S., Raes, D., Smith, M. (1998). *Crop
  evapotranspiration: guidelines for computing crop water requirements.*
  FAO Irrigation and Drainage Paper 56. FAO, Rome.
- Doorenbos, J., Kassam, A.H. (1979). *Yield response to water.* FAO
  Irrigation and Drainage Paper 33. FAO, Rome.
- Hargreaves, G.H., Samani, Z.A. (1985). Reference crop evapotranspiration
  from temperature. *Applied Engineering in Agriculture* 1(2): 96-99.
- Jones, J.W., Hoogenboom, G., Porter, C.H., et al. (2003). The DSSAT
  cropping system model. *European Journal of Agronomy* 18(3-4): 235-265.
- Monteith, J.L. (1977). Climate and the efficiency of crop production in
  Britain. *Philosophical Transactions of the Royal Society B* 281:
  277-294.
- Raes, D., Steduto, P., Hsiao, T.C., Fereres, E. (2009). AquaCrop: the FAO
  crop model to simulate yield response to water. II. Main algorithms and
  software description. *Agronomy Journal* 101: 438-447.
- Sinclair, T.R., Muchow, R.C. (1999). Radiation use efficiency. *Advances in
  Agronomy* 65: 215-265.
- Steduto, P., Hsiao, T.C., Raes, D., Fereres, E. (2009). AquaCrop: the FAO
  crop model to simulate yield response to water. I. Concepts and underlying
  principles. *Agronomy Journal* 101: 426-437.
- FAO (2023). *AquaCrop Reference Manual.* FAO, Rome. (WP* parameterization.)
