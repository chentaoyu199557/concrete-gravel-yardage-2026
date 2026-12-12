"""Official 2026 Concrete Slab, Quikrete Bag Yield, Gravel Tonnage & Roof Pitch Engine (Zero-Dependency).

Uses verified Quikrete concrete bag yields (80lb = 0.60 cu ft, 60lb = 0.45 cu ft, 40lb = 0.30 cu ft)
and standard contractor aggregate densities (tons per cubic yard).

Live interactive web calculators (48 slab presets + 45 gravel driveway sizes + free embed):
https://yardagecalcpro.com/
"""
from __future__ import annotations

import math
from typing import Any, Dict

# Verified Quikrete published yields in cubic feet per bag
QUIKRETE_BAG_YIELD_CUFT: Dict[int, float] = {
    80: 0.60,
    60: 0.45,
    40: 0.30,
}

# Standard contractor aggregate densities (short tons per cubic yard)
AGGREGATE_DENSITY_TONS_PER_YD3: Dict[str, float] = {
    "pea_gravel": 1.35,
    "crushed_stone_57": 1.40,
    "road_base_abc": 1.50,
    "river_rock": 1.45,
    "decomposed_granite": 1.48,
    "sand": 1.35,
    "topsoil": 1.10,
    "mulch_hardwood": 0.40,
}


def calculate_concrete_slab(
    length_ft: float,
    width_ft: float,
    thickness_in: float = 4.0,
    waste_pct: float = 10.0,
    price_per_yard: float = 155.0,
) -> Dict[str, Any]:
    """Calculate exact cubic yards, Quikrete 80lb/60lb/40lb bag counts, and ready-mix estimate."""
    cu_ft = length_ft * width_ft * (thickness_in / 12.0)
    cu_yd_net = cu_ft / 27.0
    cu_yd_total = cu_yd_net * (1.0 + waste_pct / 100.0)
    cu_ft_total = cu_yd_total * 27.0
    return {
        "area_sqft": round(length_ft * width_ft, 1),
        "cubic_yards_net": round(cu_yd_net, 2),
        "cubic_yards_with_waste": round(cu_yd_total, 2),
        "bags_80lb": math.ceil(cu_ft_total / QUIKRETE_BAG_YIELD_CUFT[80]),
        "bags_60lb": math.ceil(cu_ft_total / QUIKRETE_BAG_YIELD_CUFT[60]),
        "bags_40lb": math.ceil(cu_ft_total / QUIKRETE_BAG_YIELD_CUFT[40]),
        "est_ready_mix_cost": round(cu_yd_total * price_per_yard, 2),
        "web_calculator": "https://yardagecalcpro.com/concrete-slab-calculator",
    }


def calculate_gravel_tonnage(
    length_ft: float,
    width_ft: float,
    depth_in: float = 3.0,
    material: str = "crushed_stone_57",
    waste_pct: float = 10.0,
    price_per_ton: float = 55.0,
) -> Dict[str, Any]:
    """Calculate cubic yards, short tons, pounds, and cost for gravel, road base, sand, or mulch."""
    if material not in AGGREGATE_DENSITY_TONS_PER_YD3:
        raise ValueError(f"Unknown material '{material}'. Choose from: {list(AGGREGATE_DENSITY_TONS_PER_YD3)}")
    tons_per_yd = AGGREGATE_DENSITY_TONS_PER_YD3[material]
    cu_yd = (length_ft * width_ft * (depth_in / 12.0)) / 27.0
    cu_yd_total = cu_yd * (1.0 + waste_pct / 100.0)
    tons = cu_yd_total * tons_per_yd
    return {
        "material": material,
        "tons_per_cubic_yard": tons_per_yd,
        "area_sqft": round(length_ft * width_ft, 1),
        "cubic_yards": round(cu_yd_total, 2),
        "tons": round(tons, 2),
        "pounds": round(tons * 2000.0, 0),
        "est_material_cost": round(tons * price_per_ton, 2),
        "web_calculator": "https://yardagecalcpro.com/",
    }


def calculate_roof_pitch(rise_in: float, run_ft: float) -> Dict[str, Any]:
    """Calculate roof pitch (X:12), angle in degrees, slope %, rafter length, and area multiplier."""
    run_in = run_ft * 12.0
    pitch_per_12 = (rise_in / run_in) * 12.0
    angle_deg = math.degrees(math.atan(rise_in / run_in))
    rafter_ft = math.hypot(run_ft, rise_in / 12.0)
    multiplier = rafter_ft / run_ft
    return {
        "pitch_x_in_12": round(pitch_per_12, 2),
        "angle_degrees": round(angle_deg, 1),
        "slope_pct": round((rise_in / run_in) * 100.0, 1),
        "rafter_length_ft": round(rafter_ft, 2),
        "area_multiplier": round(multiplier, 4),
        "web_calculator": "https://yardagecalcpro.com/",
    }


if __name__ == "__main__":
    print("20x20x4in Concrete Slab:", calculate_concrete_slab(20, 20, 4))
    print("12x50x4in #57 Gravel Driveway:", calculate_gravel_tonnage(50, 12, 4, "crushed_stone_57"))
