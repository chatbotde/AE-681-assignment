# Quick Reference: Roll 22B0047 vs 22B0023

## Quick Start Command
```powershell
python all_in_one_22B0047.py --mode all
```

---

## Key Differences

### Propellant Components

| Component | Roll 22B0023 | Roll 22B0047 |
|-----------|--------------|--------------|
| **Oxidizer** | NG (Nitroglycerine) | **ADN** (Ammonium Dinitramide) |
| **Fuel/Binder** | NC (Nitrocellulose) | **HTPB** (Hydroxyl-terminated polybutadiene) |
| **Primary Additive** | 10% GAP | **12% Boron (12B)** |
| **Secondary Additive (Comp2)** | 5% DEP | **5% Alane** |
| **Secondary Additive (Comp3)** | 5% RDX | **5% RDX** (same) |

---

## Three Compositions for 22B0047

### **Composition 1: ADN/HTPB/12B**
- ADN: Variable (5-75%)
- 12B: 12% (fixed)
- HTPB: Remainder

**Example at 50% oxidizer:**
- ADN: 50%
- 12B: 12%
- HTPB: 38%

---

### **Composition 2: ADN/HTPB/12B/5Alane**
- ADN: Variable (5-75%)
- 12B: 12% (fixed)
- Alane: 5% (fixed)
- HTPB: Remainder

**Example at 50% oxidizer:**
- ADN: 50%
- 12B: 12%
- Alane: 5%
- HTPB: 33%

---

### **Composition 3: ADN/HTPB/12B/5RDX**
- ADN: Variable (5-75%)
- 12B: 12% (fixed)
- RDX: 5% (fixed)
- HTPB: Remainder

**Example at 50% oxidizer:**
- ADN: 50%
- 12B: 12%
- RDX: 5%
- HTPB: 33%

---

## Code Changes Summary

### 1. Oxidizer & Fuel Tokens
```python
# OLD (22B0023)
OX_TOKEN = "NG"
FUEL_TOKEN = "NC"

# NEW (22B0047)
OX_TOKEN = "ADN"
FUEL_TOKEN = "HTPB"
```

---

### 2. Compositions Dictionary
```python
# OLD (22B0023)
COMPOSITIONS = {
    "comp1_NC_NG_10GAP": {"fixed": {"GAP": 10}},
    "comp2_NC_NG_10GAP_5DEP": {"fixed": {"GAP": 10, "DEP": 5}},
    "comp3_NC_NG_10GAP_5RDX": {"fixed": {"GAP": 10, "RDX": 5}}
}

# NEW (22B0047)
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}}
}
```

---

### 3. New Species Added
```python
SPECIES = {
    "ADN":   ("N2H4N2O4", -150.0),    # Oxidizer
    "HTPB":  ("C10H16O2", -114.0),    # Fuel/Binder
    "12B":   ("B1", 0.0),             # Metal fuel
    "Alane": ("AlH3", -11.4),         # Metal fuel
    "RDX":   ("C3H6N6O6", 83.8),      # Energetic additive
}
```

⚠️ **VERIFY THESE VALUES** with CEA database or literature!

---

## Output Directory Structure

### 22B0023 (Original)
```
inputs/
outputs/
results/
figures/
```

### 22B0047 (New)
```
inputs_22B0047/
outputs_22B0047/
results_22B0047/
figures_22B0047/
```

**Benefit:** Both can coexist without conflicts!

---

## File Naming Convention

### Input/Output Files
**Format:** `{comp_label}_{oxidizer_pct}pct.inp`

**Examples:**
- `comp1_ADN_HTPB_12B_10pct.inp`
- `comp2_ADN_HTPB_12B_5Alane_50pct.inp`
- `comp3_ADN_HTPB_12B_5RDX_75pct.inp`

---

## Results Files

### CSV File
**Location:** `results_22B0047/isp_results_22B0047.csv`

**Columns:**
- composition
- ox_pct
- frozen_Isp_s
- equilibrium_Isp_s
- average_Isp_s
- flame_T_K
- cstar_m_s
- inp_file
- out_file

### Plots (7 PNG files)
1. `Isp_comp1.png` - Isp vs oxidizer % for Composition 1
2. `Isp_comp2.png` - Isp vs oxidizer % for Composition 2
3. `Isp_comp3.png` - Isp vs oxidizer % for Composition 3
4. `AverageIsp_all_22B0047.png` - Compare all compositions
5. `FlameTemp_all_22B0047.png` - Flame temperature comparison
6. `Cstar_all_22B0047.png` - Characteristic velocity comparison

---

## Step-by-Step Workflow

### Option A: Full Automation
```powershell
python all_in_one_22B0047.py --mode all
```
✅ Does everything in one command

---

### Option B: Step-by-Step
```powershell
# 1. Generate input files
python all_in_one_22B0047.py --mode gen

# 2. Run CEA and parse outputs
python all_in_one_22B0047.py --mode run

# 3. Generate plots
python all_in_one_22B0047.py --mode plot
```
✅ More control, easier to debug

---

## Verification Checklist

Before running, verify:

- [ ] CEA executable path is correct in script (line 44)
- [ ] Species chemical formulas are accurate
- [ ] Species enthalpies are from reliable source
- [ ] Operating conditions match assignment (7 MPa, area ratio 10)
- [ ] Oxidizer sweep range is correct (5-75%, step 5%)

After running, check:

- [ ] All 45 input files generated (15 per composition)
- [ ] All 45 output files created by CEA
- [ ] CSV file contains 45 rows of data
- [ ] 7 plot files created with meaningful data
- [ ] No warning/error messages in terminal

---

## Common Issues & Solutions

### ❌ Fuel percentage goes negative
**Cause:** Fixed additives + oxidizer > 100%

**Solution:** Reduce `--oxmax` or adjust fixed percentages
```powershell
python all_in_one_22B0047.py --mode all --oxmax 70
```

---

### ❌ CEA crashes or gives errors
**Cause:** Invalid chemical formula or missing species in CEA database

**Solution:** 
1. Check `.inp` file format
2. Verify species formulas match CEA thermodynamic library
3. Try using CEA's built-in species names if available

---

### ❌ Plots are empty or wrong
**Cause:** Parsing failed to extract data from `.out` files

**Solution:**
1. Check one `.out` file manually
2. Verify it uses SI units (M/SEC for Isp)
3. Adjust parsing regex if format differs

---

## Advanced Customization

### Change Boron Percentage
```python
# In COMPOSITIONS dictionary
"comp1_ADN_HTPB_12B": {"fixed": {"12B": 15}},  # Changed from 12% to 15%
```

### Add 4th Composition
```python
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}},
    "comp4_ADN_HTPB_10B_10RDX": {"fixed": {"12B": 10, "RDX": 10}},  # NEW
}
```

### Custom Oxidizer Range
```powershell
# Sweep 20% to 60% in steps of 5%
python all_in_one_22B0047.py --mode all --oxmin 20 --oxmax 60 --oxstep 5
```

---

## Comparison Table: Files Generated

| Roll Number | Input Dir | Output Dir | Results CSV | Figures Dir |
|------------|-----------|------------|-------------|-------------|
| **22B0023** | `inputs/` | `outputs/` | `results/isp_results.csv` | `figures/` |
| **22B0047** | `inputs_22B0047/` | `outputs_22B0047/` | `results_22B0047/isp_results_22B0047.csv` | `figures_22B0047/` |

✅ Both can run independently in the same workspace!

---

## Chemical Species Reference

| Species | Name | Formula | MW (g/mol) | ΔHf (kJ/mol) | Notes |
|---------|------|---------|-----------|--------------|-------|
| **ADN** | Ammonium Dinitramide | NH₄N(NO₂)₂ | 124.06 | -150.0 | ⚠️ Verify |
| **HTPB** | Hydroxyl-terminated polybutadiene | C₁₀H₁₆O₂ | 168.24 | -114.0 | ⚠️ Verify |
| **12B** | Boron | B | 10.81 | 0.0 | Standard state |
| **Alane** | Aluminum Hydride | AlH₃ | 30.01 | -11.4 | ✅ OK |
| **RDX** | Cyclotrimethylenetrinitramine | C₃H₆N₆O₆ | 222.12 | 83.8 | ✅ OK |

---

## Important Notes

1. **"12B"** likely means **12% Boron by mass**, not Boron-12 isotope
2. **ADN** is a green oxidizer (less toxic than traditional ones)
3. **HTPB** is a common binder in solid propellants
4. **Alane** is a high-energy metal fuel
5. **Boron** increases specific impulse and combustion temperature

---

## Need Help?

### Check These Files
- `CHANGES_FOR_22B0047.md` - Detailed explanation
- `all_in_one_22B0047.py` - Modified script
- `inputs_22B0047/comp1_ADN_HTPB_12B_10pct.inp` - Example input file

### Test One Case
```powershell
# Generate just one input file
python all_in_one_22B0047.py --mode gen --oxmin 50 --oxmax 50

# Check it
cat inputs_22B0047\comp1_ADN_HTPB_12B_50pct.inp

# Run CEA on it manually if needed
```

---

**You're ready to go! Just run:**
```powershell
python all_in_one_22B0047.py --mode all
```
