"""Scenario definitions. 'normal' is the rainfed baseline; 'rainfed' aliases it."""
SCENARIOS = {
    "normal":    {"rain_scale": 1.0, "temp_offset": 0.0, "irrigated": False, "label": "Normal (rainfed baseline)"},
    "rainfed":   {"rain_scale": 1.0, "temp_offset": 0.0, "irrigated": False, "label": "Rainfed (alias of normal)"},
    "dry":       {"rain_scale": 0.6, "temp_offset": 0.0, "irrigated": False, "label": "Dry (rain x0.6)"},
    "wet":       {"rain_scale": 1.4, "temp_offset": 0.0, "irrigated": False, "label": "Wet (rain x1.4)"},
    "hot":       {"rain_scale": 1.0, "temp_offset": 2.0, "irrigated": False, "label": "Hot (+2 C)"},
    "irrigated": {"rain_scale": 1.0, "temp_offset": 0.0, "irrigated": True,  "label": "Scheduled irrigation"},
}
COMPARE_ORDER = ["normal", "dry", "wet", "hot", "irrigated"]
