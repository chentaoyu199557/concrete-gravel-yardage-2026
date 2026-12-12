# concrete-gravel-yardage-2026

Zero-dependency Python contractor estimator for **concrete slabs (exact cubic yards + Quikrete 80lb/60lb/40lb bag counts)**, **driveway gravel/aggregate tonnage**, and **roof pitch multipliers**.

- **Live Concrete Slab Calculator (48 standard slab sizes):** [https://yardagecalcpro.com/concrete-slab-calculator](https://yardagecalcpro.com/concrete-slab-calculator)
- **Driveway Gravel, Mulch & Material Yardage Calculator (45 driveway presets):** [https://yardagecalcpro.com/](https://yardagecalcpro.com/)
- **Free Embeddable Calculator Widget for Contractor & Landscaping Sites:** [https://yardagecalcpro.com/embed](https://yardagecalcpro.com/embed)

## Quick Start

```python
from concrete_gravel_2026 import calculate_concrete_slab, calculate_gravel_tonnage

# 20x20 ft concrete slab, 4 inches thick, +10% waste rule
slab = calculate_concrete_slab(length_ft=20, width_ft=20, thickness_in=4.0, waste_pct=10.0)
print(slab)

# 50x12 ft driveway with 4 inches of #57 crushed stone
gravel = calculate_gravel_tonnage(length_ft=50, width_ft=12, depth_in=4.0, material="crushed_stone_57")
print(gravel)
```

## Official Quikrete Concrete Bag Yields Used
| Bag Weight | Published Yield (cu ft) | Bags per Cubic Yard (27 cu ft) |
|---|---|---|
| **80 lb** | 0.60 cu ft | 45 bags |
| **60 lb** | 0.45 cu ft | 60 bags |
| **40 lb** | 0.30 cu ft | 90 bags |

## Standard Aggregate Densities (Tons per Cubic Yard)
| Material Key | Density (tons / yd³) |
|---|---|
| `road_base_abc` | 1.50 |
| `decomposed_granite` | 1.48 |
| `river_rock` | 1.45 |
| `crushed_stone_57` | 1.40 |
| `pea_gravel` | 1.35 |
| `sand` | 1.35 |
| `topsoil` | 1.10 |
| `mulch_hardwood` | 0.40 |

## License
MIT — maintained by [YardageCalcPro.com](https://yardagecalcpro.com/).
