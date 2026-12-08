#!/usr/bin/env python3
"""Regenerate all example outputs from real runs (no hand-written numbers)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from crop_yield_model.config import SimConfig
from crop_yield_model.simulate import compare_scenarios
from crop_yield_model.validate import run_checks
from crop_yield_model.report import report_md, report_html, summary_table_md
from crop_yield_model.io_utils import write_daily_csv, write_json, write_text
from crop_yield_model.svgplot import bar_chart, line_chart

def main():
    out = os.path.join(ROOT, "examples", "output")
    cfg = SimConfig()
    results = compare_scenarios(cfg=cfg)
    checks = run_checks(cfg)
    for r in results:
        write_daily_csv(r, os.path.join(out, f"{r.scenario}_daily.csv"))
    write_json([r.summary for r in results], os.path.join(out, "compare_summary.json"))
    write_json([{"name": n, "passed": p, "detail": d} for n, p, d in checks], os.path.join(out, "validation.json"))
    write_text(report_md(results, checks), os.path.join(out, "report.md"))
    write_text(report_html(results, checks), os.path.join(out, "report.html"))
    write_text(bar_chart([r.summary["scenario"] for r in results], [r.summary["yield_rue_t_ha"] for r in results], title="Yield by scenario (RUE)", y_label="t/ha"), os.path.join(out, "yield_by_scenario.svg"))
    write_text(bar_chart([r.summary["scenario"] for r in results], [r.summary["yield_wp_t_ha"] for r in results], title="Yield by scenario (WP*)", y_label="t/ha", color="#1565c0"), os.path.join(out, "yield_wp_by_scenario.svg"))
    first = results[0]
    write_text(line_chart([("RUE",[d["biomass_rue"] for d in first.daily],"#2e7d32"),("WP*",[d["biomass_wp"] for d in first.daily],"#1565c0")], title="Biomass accumulation (normal)", y_label="g/m2"), os.path.join(out, "biomass_curve.svg"))
    write_text(line_chart([("storage",[d["storage"] for d in first.daily],"#6a1b9a")], title="Soil water storage (normal)", y_label="mm"), os.path.join(out, "storage_curve.svg"))
    write_text(line_chart([("LAI",[d["lai"] for d in first.daily],"#ef6c00"),("Ks",[d["ks"]*5 for d in first.daily],"#00838f")], title="LAI and Ks x5 (normal)", y_label="LAI / Ks*5"), os.path.join(out, "lai_ks_curve.svg"))
    print(summary_table_md(results))
    print(f"{sum(1 for c in checks if c[1])}/{len(checks)} validation checks passed")
    print(f"Outputs in {out}")

if __name__ == "__main__":
    main()
