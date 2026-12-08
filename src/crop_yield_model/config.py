"""Simulation configuration (dataclass, stdlib only)."""
from dataclasses import dataclass

@dataclass
class SimConfig:
    latitude_deg: float = -7.0
    start_doy: int = 100
    season_days: int = 180
    seed: int = 42
    tbase: float = 10.0
    tupper: float = 30.0
    lai_max: float = 5.0
    k_extinction: float = 0.65
    rue: float = 3.8
    wp_star: float = 33.7
    harvest_index: float = 0.50
    root_depth_m: float = 1.0
    theta_fc: float = 0.32
    theta_wp: float = 0.15
    p_depletion: float = 0.55
    initial_storage_frac: float = 0.80
    kc_ini: float = 0.30
    kc_mid: float = 1.20
    kc_end: float = 0.35
    elevation_m: float = 100.0
    gdd_emergence_end: float = 80.0
    gdd_flowering_start: float = 750.0
    gdd_flowering_end: float = 950.0
    gdd_maturity: float = 1500.0
    irrigation_mm: float = 30.0
    irrigation_interval_days: int = 7

    def taw_mm(self):
        return (self.theta_fc - self.theta_wp) * self.root_depth_m * 1000.0

    def raw_mm(self):
        return self.p_depletion * self.taw_mm()

    def validate(self):
        if not -90 <= self.latitude_deg <= 90: raise ValueError("latitude out of range")
        if self.theta_fc <= self.theta_wp: raise ValueError("theta_fc must exceed theta_wp")
        if self.season_days <= 0: raise ValueError("season_days must be positive")
        if not 0 <= self.initial_storage_frac <= 1: raise ValueError("initial_storage_frac 0..1")
        if self.rue <= 0 or self.wp_star <= 0: raise ValueError("rue/wp_star must be positive")
        if not 0 < self.harvest_index <= 1: raise ValueError("harvest_index in (0,1]")
        return True
