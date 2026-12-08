"""CSV/JSON writers (stdlib)."""
import csv, json, os

def write_daily_csv(result, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    fields = ["day","doy","tmin","tmax","rain","irrigation","rs","et0","gdd","stage","lai",
              "f_intercepted","par_intercepted","kc","etc","ks","eta","transpiration",
              "evaporation","drainage","storage","heat_factor","biomass_rue","biomass_wp"]
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader()
        for d in result.daily: w.writerow({k: d[k] for k in fields})
    return path

def write_json(obj, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh: json.dump(obj, fh, indent=2)
    return path

def write_text(text, path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh: fh.write(text)
    return path
