# Formulas

All equation numbers refer to FAO-56 (Allen et al. 1998) unless noted.

## Solar geometry / Ra (Eq. 21-24)
- dr = 1 + 0.033 cos(2πJ/365)
- δ = 0.409 sin(2πJ/365 − 1.39)
- ωs = acos(−tanφ tanδ)
- Ra = (24·60/π) Gsc dr [ωs sinφ sinδ + cosφ cosδ sinωs], Gsc = 0.0820 MJ m⁻² min⁻¹

## ET0
- Hargreaves-Samani: ET0 = 0.0023 (Tmean + 17.8) √(Tmax−Tmin) Ra(mm), Ra(mm) = Ra/2.45
- Penman-Monteith (Eq. 6): ET0 = [0.408Δ(Rn−G) + γ 900/(T+273) u2 (es−ea)] / [Δ + γ(1+0.34u2)], G=0 daily
- es (Eq. 11), Δ (Eq. 13), γ from pressure (Eq. 7-8), Rn = Rns − Rnl (Eq. 38-40)

## Phenology
- GDD = max(0, (min(Tmax,30) + max(Tmin,10))/2 − 10)
- Stages by accumulated GDD: emergence <80, vegetative <750, flowering <950,
  grain fill <1500, maturity ≥1500
- Kc (FAO-56 maize): 0.30 until 200 GDD, ramp to 1.20 at 700, hold to 1200,
  ramp down to 0.35 at maturity

## Canopy
- LAI = LAI_max / (1 + exp(−0.01 (GDD − 500))), senescence factor after 1200 GDD
- f = 1 − exp(−k LAI), k = 0.65; PAR = 0.48 Rs; PAR_int = PAR × f

## Soil water
- TAW = (θFC − θWP) × root depth × 1000 mm; RAW = p × TAW, p = 0.55
- Ks = 1 if depletion ≤ RAW else (TAW − depletion)/((1−p) TAW) (Eq. 84)
- ETc = Kc ET0; ETa = min(Ks ETc, available water); drainage = excess above TAW
- Tr = ETa × f; E = ETa − Tr (simple partition, documented simplification)
- Conservation: rain + irrigation − ETa − drainage = Δstorage (exact)

## Biomass and yield
- RUE pathway: dB = RUE × PAR_int × Ks × heat factor (Monteith 1977)
- WP* pathway: dB = WP* × Tr/ET0 (Steduto et al. 2009)
- Heat factor (flowering only): 1 − 0.05 (Tmax − 35) for Tmax > 35 °C, floor 0.5
- Yield (t/ha) = B (g/m²) × HI_eff × 0.01; HI_eff = 0.50 × mean flowering heat factor
