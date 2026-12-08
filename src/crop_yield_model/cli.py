"""CLI: simulate / compare / validate / report / weather."""
import argparse, json, os, sys
from .config import SimConfig
from .simulate import run_simulation, compare_scenarios
from .validate import run_checks
from .report import report_md, report_html, summary_table_md
from .weather import generate_weather, load_weather_csv, weather_summary
from .scenarios import SCENARIOS
from .io_utils import write_daily_csv, write_json, write_text
from .svgplot import bar_chart, line_chart

def _cfg(args):
    return SimConfig(seed=args.seed, latitude_deg=args.lat, season_days=args.days)

def main(argv=None):
    p = argparse.ArgumentParser(prog="crop-yield-model", description="Educational maize crop yield model (stdlib only). Not agronomic advice.")
    sub = p.add_subparsers(dest="cmd", required=True)
    def common(sp):
        sp.add_argument("--seed", type=int, default=42); sp.add_argument("--lat", type=float, default=-7.0)
        sp.add_argument("--days", type=int, default=180); sp.add_argument("--et0", choices=["auto","hargreaves","penman-monteith"], default="auto")
        sp.add_argument("--weather-csv", default=None); sp.add_argument("--out", default=None)
    sp = sub.add_parser("simulate"); sp.add_argument("--scenario", default="normal", choices=sorted(SCENARIOS)); common(sp)
    sp = sub.add_parser("compare"); common(sp)
    sp = sub.add_parser("validate"); common(sp)
    sp = sub.add_parser("report"); sp.add_argument("--scenario", default="normal", choices=sorted(SCENARIOS)); common(sp)
    sp = sub.add_parser("weather"); common(sp)
    args = p.parse_args(argv); cfg = _cfg(args)
    weather = load_weather_csv(args.weather_csv) if getattr(args, "weather_csv", None) else None
    if args.cmd == "weather":
        w = weather or generate_weather(seed=cfg.seed, days=cfg.season_days, start_doy=cfg.start_doy)
        print(json.dumps(weather_summary(w), indent=2)); return 0
    if args.cmd == "validate":
        checks = run_checks(cfg); ok = all(c[1] for c in checks)
        for n, passed, d in checks: print(f"{'PASS' if passed else 'FAIL'} {n}: {d}")
        print(f"{sum(1 for c in checks if c[1])}/{len(checks)} checks passed")
        return 0 if ok else 1
    if args.cmd == "simulate":
        r = run_simulation(args.scenario, cfg=cfg, weather=weather, et0_method=args.et0)
        print(json.dumps(r.summary, indent=2))
        if args.out:
            write_daily_csv(r, os.path.join(args.out, f"{args.scenario}_daily.csv"))
            write_json(r.summary, os.path.join(args.out, f"{args.scenario}_summary.json"))
        return 0
    if args.cmd == "compare":
        results = compare_scenarios(cfg=cfg, et0_method=args.et0) if weather is None else [run_simulation(s, cfg=cfg, weather=weather, et0_method=args.et0) for s in ["normal","dry","wet","hot","irrigated"]]
        print(summary_table_md(results))
        if args.out:
            for r in results: write_daily_csv(r, os.path.join(args.out, f"{r.scenario}_daily.csv"))
            write_json([r.summary for r in results], os.path.join(args.out, "compare_summary.json"))
            write_text(summary_table_md(results), os.path.join(args.out, "compare_table.md"))
        return 0
    if args.cmd == "report":
        results = compare_scenarios(cfg=cfg, et0_method=args.et0)
        checks = run_checks(cfg)
        out = args.out or "examples/output"
        write_text(report_md(results, checks), os.path.join(out, "report.md"))
        write_text(report_html(results, checks), os.path.join(out, "report.html"))
        write_text(bar_chart([r.summary["scenario"] for r in results], [r.summary["yield_rue_t_ha"] for r in results], title="Yield by scenario", y_label="t/ha"), os.path.join(out, "yield_by_scenario.svg"))
        first = results[0]
        write_text(line_chart([("RUE",[d["biomass_rue"] for d in first.daily],"#2e7d32"),("WP*",[d["biomass_wp"] for d in first.daily],"#1565c0")], title="Biomass accumulation", y_label="g/m2"), os.path.join(out, "biomass_curve.svg"))
        write_text(line_chart([("storage",[d["storage"] for d in first.daily],"#6a1b9a")], title="Soil storage", y_label="mm"), os.path.join(out, "storage_curve.svg"))
        print(f"Report written to {out}/report.md and {out}/report.html")
        return 0
    return 0

if __name__ == "__main__":
    sys.exit(main())
