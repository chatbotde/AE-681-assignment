# Roll 22B0047 - CEA Analysis Setup

## Overview
This directory contains a **modified CEA analysis script** for Roll **22B0047** with the following propellant compositions:

1. **ADN/HTPB/12B** - Ammonium dinitramide, HTPB binder, 12% Boron
2. **ADN/HTPB/12B/5Alane** - Same as above with 5% Aluminum hydride
3. **ADN/HTPB/12B/5RDX** - Same as above with 5% RDX

## Quick Start

```powershell
# Run everything (generate inputs, run CEA, parse, plot)
python all_in_one_22B0047.py --mode all
```

## What Changed from 22B0023?

| Component | 22B0023 | 22B0047 |
|-----------|---------|---------|
| **Oxidizer** | NG (Nitroglycerine) | **ADN** (Ammonium Dinitramide) |
| **Fuel** | NC (Nitrocellulose) | **HTPB** |
| **Primary Additive** | 10% GAP | **12% Boron** |
| **Comp 2 Additive** | 5% DEP | **5% Alane** |
| **Comp 3 Additive** | 5% RDX | **5% RDX** (same) |

## File Structure

```
assignment-681/
├── all_in_one_22B0047.py          # Modified script for your compositions
├── CHANGES_FOR_22B0047.md         # Detailed explanation of changes
├── QUICK_REF_22B0047.md          # Quick reference guide
├── inputs_22B0047/                # Generated CEA input files (45 files)
├── outputs_22B0047/               # CEA output files (45 files)
├── results_22B0047/               # CSV results
│   └── isp_results_22B0047.csv
└── figures_22B0047/               # Generated plots (7 PNG files)
    ├── Isp_comp1.png
    ├── Isp_comp2.png
    ├── Isp_comp3.png
    ├── AverageIsp_all_22B0047.png
    ├── FlameTemp_all_22B0047.png
    └── Cstar_all_22B0047.png
```

## Key Script Modifications

### 1. Compositions
```python
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}}
}
```

### 2. Species Definitions
```python
SPECIES = {
    "ADN":   ("N2H4N2O4", -150.0),    # Ammonium dinitramide
    "HTPB":  ("C10H16O2", -114.0),    # HTPB binder
    "12B":   ("B1", 0.0),             # Boron
    "Alane": ("AlH3", -11.4),         # Aluminum hydride
    "RDX":   ("C3H6N6O6", 83.8),      # RDX
}
```

### 3. Oxidizer and Fuel Tokens
```python
OX_TOKEN = "ADN"    # Changed from "NG"
FUEL_TOKEN = "HTPB"  # Changed from "NC"
```

## Mass Balance Examples

### Composition 1 at 50% oxidizer:
- ADN: 50%
- 12B: 12% (fixed)
- HTPB: 38% (remainder)

### Composition 2 at 50% oxidizer:
- ADN: 50%
- 12B: 12% (fixed)
- Alane: 5% (fixed)
- HTPB: 33% (remainder)

### Composition 3 at 50% oxidizer:
- ADN: 50%
- 12B: 12% (fixed)
- RDX: 5% (fixed)
- HTPB: 33% (remainder)

## Usage Options

### Full Automated Run
```powershell
python all_in_one_22B0047.py --mode all
```
Generates inputs, runs CEA, parses outputs, creates plots.

### Step-by-Step
```powershell
# 1. Generate input files only
python all_in_one_22B0047.py --mode gen

# 2. Run CEA and parse outputs
python all_in_one_22B0047.py --mode run

# 3. Generate plots from existing CSV
python all_in_one_22B0047.py --mode plot
```

### Custom Oxidizer Range
```powershell
# Sweep from 20% to 60% in steps of 10%
python all_in_one_22B0047.py --mode all --oxmin 20 --oxmax 60 --oxstep 10
```

## Output Files

### Results CSV
**Location:** `results_22B0047/isp_results_22B0047.csv`

**Columns:**
- `composition` - Composition label (comp1, comp2, comp3)
- `ox_pct` - Oxidizer percentage
- `frozen_Isp_s` - Frozen specific impulse (seconds)
- `equilibrium_Isp_s` - Equilibrium specific impulse (seconds)
- `average_Isp_s` - Average of frozen and equilibrium
- `flame_T_K` - Adiabatic flame temperature (Kelvin)
- `cstar_m_s` - Characteristic velocity (m/s)
- `inp_file` - Input file path
- `out_file` - Output file path

### Generated Plots (200 DPI)
1. **Isp_comp1.png** - Frozen/Equilibrium/Average Isp vs oxidizer % for Composition 1
2. **Isp_comp2.png** - Frozen/Equilibrium/Average Isp vs oxidizer % for Composition 2
3. **Isp_comp3.png** - Frozen/Equilibrium/Average Isp vs oxidizer % for Composition 3
4. **AverageIsp_all_22B0047.png** - Compare average Isp across all compositions
5. **FlameTemp_all_22B0047.png** - Compare flame temperatures
6. **Cstar_all_22B0047.png** - Compare characteristic velocities

## Important: Verify Chemical Data

⚠️ **Before running**, verify these values with authoritative sources:

| Species | Current Formula | Current ΔHf | Status |
|---------|----------------|-------------|--------|
| ADN | N₂H₄N₂O₄ | -150.0 kJ/mol | ⚠️ VERIFY |
| HTPB | C₁₀H₁₆O₂ | -114.0 kJ/mol | ⚠️ VERIFY |
| 12B | B | 0.0 kJ/mol | ⚠️ VERIFY |
| Alane | AlH₃ | -11.4 kJ/mol | ✅ OK |
| RDX | C₃H₆N₆O₆ | 83.8 kJ/mol | ✅ OK |

**Sources to check:**
- CEA thermodynamic database (`thermo.lib`)
- NIST Chemistry WebBook
- Your assignment specifications
- NASA CEA documentation

## Operating Conditions

- **Chamber Pressure:** 7 MPa (70 bar)
- **Nozzle Area Ratio:** 10
- **Exit Pressure:** 1 bar (ambient)
- **Temperature:** 298.15 K (25°C)

## Troubleshooting

### No input files generated
```powershell
python all_in_one_22B0047.py --mode gen
```

### CEA fails to run
Check `CEA_CMD` path in script (line 44):
```python
CEA_CMD = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1\FCEA2.exe"
```

### Parsing errors
Verify that CEA outputs use **SI units** (M/SEC for Isp, not seconds)

### Fuel percentage negative
Reduce max oxidizer percentage:
```powershell
python all_in_one_22B0047.py --mode all --oxmax 70
```

## Documentation Files

1. **CHANGES_FOR_22B0047.md** - Comprehensive guide to all modifications
2. **QUICK_REF_22B0047.md** - Quick reference card with examples
3. **all_in_one_22B0047.py** - The modified script itself

## Next Steps

1. ✅ Verify chemical species data (formulas and enthalpies)
2. ✅ Run the script: `python all_in_one_22B0047.py --mode all`
3. ✅ Check one output file to verify CEA ran correctly
4. ✅ Review the generated plots
5. ✅ Analyze the CSV results
6. ✅ Create your report using the data and figures

## Coexistence with 22B0023 Data

Both roll numbers can coexist in the same directory:

| Roll | Input Dir | Output Dir | Results Dir | Figures Dir |
|------|-----------|------------|-------------|-------------|
| 22B0023 | `inputs/` | `outputs/` | `results/` | `figures/` |
| 22B0047 | `inputs_22B0047/` | `outputs_22B0047/` | `results_22B0047/` | `figures_22B0047/` |

No conflicts! 🎉

---

**Ready to run?**
```powershell
python all_in_one_22B0047.py --mode all
```
