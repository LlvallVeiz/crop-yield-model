"""Markdown + HTML report generation with embedded SVG charts."""
from .svgplot import line_chart, bar_chart

DISCLAIMER = ("Educational model only -- NOT an agronomic recommendation tool. "
              "Synthetic weather, single soil layer, no nutrients/pests, no field calibration.")

def summary_table_md(results):
    lines = ["| Scenario | Days | Rain (mm) | Irrig. (mm) | ETa (mm) | Biomass RUE (g/m2) | Biomass WP (g/m2) | Yield RUE (t/ha) | Yield WP (t/ha) |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for r in results:
        s = r.summary
        lines.append(f"| {s['scenario']} | {s['days_simulated']} | {s['rain_total_mm']:.1f} | {s['irrigation_total_mm']:.1f} | {s['eta_total_mm']:.1f} | {s['biomass_rue_g_m2']:.1f} | {s['biomass_wp_g_m2']:.1f} | {s['yield_rue_t_ha']:.2f} | {s['yield_wp_t_ha']:.2f} |")
    return "\n".join(lines)

def report_md(results, checks=None):
    out = ["# Crop Yield Model -- Simulation Report", "", f"> {DISCLAIMER}", "", "## Scenario comparison", "", summary_table_md(results), ""]
    for r in results:
        s = r.summary
        out += [f"## {s['scenario']} -- {s['label']}", "",
                f"- ET0 method: {s['et0_method']}; final GDD {s['final_gdd']:.1f}; maturity day {s['maturity_day']}",
                f"- Water: rain {s['rain_total_mm']:.1f} mm, irrigation {s['irrigation_total_mm']:.1f} mm, ETa {s['eta_total_mm']:.1f} mm, drainage {s['drainage_total_mm']:.1f} mm",
                f"- Storage: {s['storage_initial_mm']:.1f} -> {s['storage_final_mm']:.1f} mm (TAW {s['taw_mm']:.1f} mm)",
                f"- Biomass: RUE pathway {s['biomass_rue_g_m2']:.1f} g/m2; AquaCrop WP* cross-check {s['biomass_wp_g_m2']:.1f} g/m2 (reported honestly, not forced to agree)",
                f"- Effective harvest index {s['harvest_index_effective']:.3f} (heat factor {s['heat_factor_season']:.3f})",
                f"- Yield: RUE {s['yield_rue_t_ha']:.2f} t/ha; WP {s['yield_wp_t_ha']:.2f} t/ha", ""]
    if checks:
        out += ["## Validation checks", ""] + [f"- {'PASS' if p else 'FAIL'} {n}: {d}" for n,p,d in checks] + [""]
    return "\n".join(out)

def report_html(results, checks=None):
    yield_svg = bar_chart([r.summary["scenario"] for r in results],
                          [r.summary["yield_rue_t_ha"] for r in results],
                          title="Yield by scenario (RUE pathway)", y_label="t/ha")
    first = results[0]
    biomass_svg = line_chart([("RUE", [d["biomass_rue"] for d in first.daily], "#2e7d32"),
                              ("WP*", [d["biomass_wp"] for d in first.daily], "#1565c0")],
                             title=f"Biomass accumulation -- {first.scenario}", y_label="g/m2")
    water_svg = line_chart([("storage", [d["storage"] for d in first.daily], "#6a1b9a")],
                           title=f"Soil water storage -- {first.scenario}", y_label="mm")
    rows = "".join(f"<tr><td>{r.summary['scenario']}</td><td>{r.summary['rain_total_mm']:.1f}</td>"
                   f"<td>{r.summary['eta_total_mm']:.1f}</td><td>{r.summary['biomass_rue_g_m2']:.1f}</td>"
                   f"<td>{r.summary['yield_rue_t_ha']:.2f}</td><td>{r.summary['yield_wp_t_ha']:.2f}</td></tr>" for r in results)
    check_html = ""
    if checks:
        check_html = "<h2>Validation</h2><ul>" + "".join(
            f"<li>{'PASS' if p else 'FAIL'} {n}: {d}</li>" for n,p,d in checks) + "</ul>"
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Crop Yield Model Report</title>
<style>body{{font-family:sans-serif;margin:2em;max-width:900px}}table{{border-collapse:collapse}}td,th{{border:1px solid #999;padding:4px 8px}}</style></head>
<body><h1>Crop Yield Model -- Simulation Report</h1><p><em>{DISCLAIMER}</em></p>
<table><tr><th>Scenario</th><th>Rain mm</th><th>ETa mm</th><th>Biomass RUE g/m2</th><th>Yield RUE t/ha</th><th>Yield WP t/ha</th></tr>{rows}</table>
{yield_svg}{biomass_svg}{water_svg}{check_html}</body></html>"""
