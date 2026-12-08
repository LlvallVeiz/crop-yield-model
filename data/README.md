# Data

`sample_weather.csv` is a 10-row format example only (illustrative values,
not station observations). Weather CSV format for `--weather-csv`:

```
doy,tmin,tmax,rs,rain[,rh,u2,date]
```

- `doy` day of year (1-365), `tmin`/`tmax` in °C, `rs` solar radiation in
  MJ/m²/day, `rain` in mm, optional `rh` (%) and `u2` (m/s at 2 m).
- When `rh` and `u2` are present, `--et0 auto` selects FAO-56
  Penman-Monteith; otherwise Hargreaves-Samani is used.
