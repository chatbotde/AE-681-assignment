# Changes Required for Roll 22B0047

## Your New Compositions
For Roll **22B0047**, you need to analyze these three composite propellants:
1. **ADN/HTPB/12B** (Composition 1)
2. **ADN/HTPB/12B/5Alane** (Composition 2)
3. **ADN/HTPB/12B/5RDX** (Composition 3)

Where:
- **ADN** = Ammonium Dinitramide (NH₄N(NO₂)₂) - **Oxidizer**
- **HTPB** = Hydroxyl-terminated polybutadiene - **Fuel/Binder**
- **12B** = 12% Boron (by mass) - **Metal fuel additive**
- **Alane** = Aluminum Hydride (AlH₃) - **Metal fuel additive**
- **RDX** = Cyclotrimethylenetrinitramine (C₃H₆N₆O₆) - **Energetic additive**

---

## Quick Start - Use the New Script

I've created a **pre-configured script** for you: `all_in_one_22B0047.py`

### How to Run:

```powershell
# Step 1: Generate input files, run CEA, parse outputs, and create plots
python all_in_one_22B0047.py --mode all

# Or run step-by-step:
python all_in_one_22B0047.py --mode gen     # Generate .inp files
python all_in_one_22B0047.py --mode run     # Run CEA and parse
python all_in_one_22B0047.py --mode plot    # Create plots
```

### Output Directories:
- **Input files**: `inputs_22B0047/`
- **Output files**: `outputs_22B0047/`
- **Results CSV**: `results_22B0047/isp_results_22B0047.csv`
- **Figures**: `figures_22B0047/`

---

## Key Changes Made in the New Script

### 1. **COMPOSITIONS Dictionary** (Lines 75-79)
**OLD (22B0023):**
```python
COMPOSITIONS = {
    "comp1_NC_NG_10GAP": {"fixed": {"GAP": 10}},
    "comp2_NC_NG_10GAP_5DEP": {"fixed": {"GAP": 10, "DEP": 5}},
    "comp3_NC_NG_10GAP_5RDX": {"fixed": {"GAP": 10, "RDX": 5}}
}
```

**NEW (22B0047):**
```python
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}}
}
```

**Explanation:**
- `"fixed"` dict contains additives with **fixed mass percentages**
- The **oxidizer (ADN)** percentage will sweep from 5% to 75%
- The **fuel (HTPB)** will be the remainder: `100% - oxidizer% - fixed%`

**Example for Comp1 at 50% oxidizer:**
- ADN: 50%
- 12B: 12% (fixed)
- HTPB: 38% (100 - 50 - 12)

---

### 2. **SPECIES Dictionary** (Lines 133-150)
**NEW Species Added:**
```python
SPECIES = {
    "ADN":   ("N2H4N2O4", -150.0),    # Ammonium dinitramide
    "HTPB":  ("C10H16O2", -114.0),    # HTPB binder
    "12B":   ("B1", 0.0),             # Boron (standard state)
    "Alane": ("AlH3", -11.4),         # Alane
    "RDX":   ("C3H6N6O6", 83.8),      # RDX
}
```

**Format:** `"Species_Name": ("Chemical_Formula", enthalpy_kJ/mol)`

**⚠️ IMPORTANT:** You may need to update these values with **accurate data** from:
- CEA thermodynamic database
- Literature (NIST, NASA CEA documentation)
- Your assignment specifications

---

### 3. **Oxidizer and Fuel Tokens** (Lines 152-153)
**OLD:**
```python
OX_TOKEN = "NG"    # Nitroglycerine
FUEL_TOKEN = "NC"  # Nitrocellulose
```

**NEW:**
```python
OX_TOKEN = "ADN"   # Ammonium Dinitramide
FUEL_TOKEN = "HTPB"  # Hydroxyl-terminated polybutadiene
```

These tokens define which species acts as the **oxidizer** (varied) and **fuel** (remainder).

---

### 4. **Molecular Weights** (Lines 82-93)
Added/updated:
```python
MOLECULAR_WEIGHTS = {
    "ADN":   124.06,   # NH4N(NO2)2
    "HTPB":  168.24,   # C10H16O2
    "12B":   10.81,    # B (atomic)
    "Alane": 30.01,    # AlH3
    "RDX":   222.12,   # C3H6N6O6
}
```

Used for converting cal/g → kJ/mol if needed.

---

### 5. **Formula Parser Update** (Lines 166-179)
Enhanced to handle **Boron (B)** and **Aluminum (Al)**:
```python
def parse_formula(formula_str):
    counts = {'C': 0, 'H': 0, 'N': 0, 'O': 0, 'B': 0, 'Al': 0}
    # ... parsing logic ...
```

This ensures CEA input files correctly specify all elements.

---

## What You Need to Verify/Update

### ✅ **Critical: Chemical Formulas and Enthalpies**

Check and update these values in the `SPECIES` dictionary:

| Species | Current Formula | Current ΔHf (kJ/mol) | Action Required |
|---------|----------------|---------------------|-----------------|
| **ADN** | N2H4N2O4 | -150.0 | ⚠️ Verify from literature |
| **HTPB** | C10H16O2 | -114.0 | ⚠️ Verify from literature |
| **12B** | B1 | 0.0 | ⚠️ Verify (standard state?) |
| **Alane** | AlH3 | -11.4 | ✅ Probably OK |
| **RDX** | C3H6N6O6 | 83.8 | ✅ Probably OK |

**Where to find accurate data:**
1. **CEA thermodynamic database** (`thermo.lib` file)
2. **NIST Chemistry WebBook** (https://webbook.nist.gov/)
3. **Your assignment specification** document
4. **NASA CEA documentation**

### Example: Finding Correct Values
For ADN (Ammonium Dinitramide):
- Check if CEA has a built-in species name (e.g., `ADN` or `NH4N(NO2)2`)
- If yes, you might not need custom definition
- If no, use literature values for formula and enthalpy

---

## Step-by-Step Usage Guide

### **Option 1: Automated (Recommended)**
```powershell
# Run everything at once
python all_in_one_22B0047.py --mode all
```

This will:
1. Generate 45 input files (3 compositions × 15 oxidizer percentages)
2. Run CEA on each input file
3. Parse outputs for Isp, temperature, c*
4. Create plots and CSV results

---

### **Option 2: Manual Control**

#### Step 1: Generate Input Files Only
```powershell
python all_in_one_22B0047.py --mode gen
```
**Output:** Creates `.inp` files in `inputs_22B0047/`

**Check one file** to verify correctness:
```powershell
cat inputs_22B0047\comp1_ADN_HTPB_12B_10pct.inp
```

#### Step 2: Run CEA
```powershell
python all_in_one_22B0047.py --mode run
```
**Output:** Creates `.out` files in `outputs_22B0047/`

#### Step 3: Parse and Generate Results
```powershell
python all_in_one_22B0047.py --mode parse
```
**Output:** Creates `results_22B0047/isp_results_22B0047.csv`

#### Step 4: Create Plots
```powershell
python all_in_one_22B0047.py --mode plot
```
**Output:** Creates PNG files in `figures_22B0047/`

---

## Expected Output Files

### Input Files (45 total)
```
inputs_22B0047/
├── comp1_ADN_HTPB_12B_5pct.inp
├── comp1_ADN_HTPB_12B_10pct.inp
├── ...
├── comp1_ADN_HTPB_12B_75pct.inp
├── comp2_ADN_HTPB_12B_5Alane_5pct.inp
├── ...
├── comp3_ADN_HTPB_12B_5RDX_75pct.inp
```

### Output Files (45 total)
```
outputs_22B0047/
├── comp1_ADN_HTPB_12B_5pct.out
├── ...
```

### Results
```
results_22B0047/
└── isp_results_22B0047.csv
```

### Figures (7 total)
```
figures_22B0047/
├── Isp_comp1.png               # Frozen/Equilibrium/Average Isp for Comp1
├── Isp_comp2.png               # Frozen/Equilibrium/Average Isp for Comp2
├── Isp_comp3.png               # Frozen/Equilibrium/Average Isp for Comp3
├── AverageIsp_all_22B0047.png  # Average Isp comparison
├── FlameTemp_all_22B0047.png   # Flame temperature comparison
└── Cstar_all_22B0047.png       # Characteristic velocity comparison
```

---

## Understanding the Mass Balance

### **Composition 1: ADN/HTPB/12B**
For **50% oxidizer**:
- **ADN (oxidizer)**: 50%
- **12B (fixed)**: 12%
- **HTPB (fuel)**: 38% ← calculated as 100 - 50 - 12

### **Composition 2: ADN/HTPB/12B/5Alane**
For **50% oxidizer**:
- **ADN (oxidizer)**: 50%
- **12B (fixed)**: 12%
- **Alane (fixed)**: 5%
- **HTPB (fuel)**: 33% ← calculated as 100 - 50 - 12 - 5

### **Composition 3: ADN/HTPB/12B/5RDX**
For **50% oxidizer**:
- **ADN (oxidizer)**: 50%
- **12B (fixed)**: 12%
- **RDX (fixed)**: 5%
- **HTPB (fuel)**: 33% ← calculated as 100 - 50 - 12 - 5

---

## Customizing Parameters

### Change Oxidizer Sweep Range
```powershell
# Sweep from 10% to 60% in steps of 10%
python all_in_one_22B0047.py --mode all --oxmin 10 --oxmax 60 --oxstep 10
```

### Edit Operating Conditions
In the script (lines 49-52):
```python
CHAMBER_PRESSURE_PA = int(7e6)  # 7 MPa
NOZZLE_AREA_RATIO = 10
EXIT_PRESSURE_BAR = 1.0
```

---

## Troubleshooting

### ❌ Issue: "No .inp files found"
**Solution:** Run generation first:
```powershell
python all_in_one_22B0047.py --mode gen
```

### ❌ Issue: CEA fails to run
**Solution:** Check that `CEA_CMD` path is correct (line 44):
```python
CEA_CMD = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1\FCEA2.exe"
```

### ❌ Issue: Parsing errors in output
**Solution:** Check if `.out` files are in SI units. The parser expects:
- Isp in **M/SEC**
- Temperature in **K**
- C* in **M/SEC**

### ❌ Issue: Wrong composition percentages
**Solution:** Verify the `fixed` dictionary adds up correctly:
- For Comp1: 12% fixed → max oxidizer = 88%
- For Comp2/3: 17% fixed → max oxidizer = 83%

---

## Comparison with Original Script

| Feature | Original (22B0023) | New (22B0047) |
|---------|-------------------|---------------|
| **Oxidizer** | NG (Nitroglycerine) | ADN (Ammonium Dinitramide) |
| **Fuel** | NC (Nitrocellulose) | HTPB |
| **Additive 1** | 10% GAP | 12% Boron (12B) |
| **Additive 2** | 5% DEP or 5% RDX | 5% Alane or 5% RDX |
| **Output Dir** | `inputs/`, `outputs/`, etc. | `inputs_22B0047/`, etc. |
| **CSV Name** | `isp_results.csv` | `isp_results_22B0047.csv` |

---

## What If You Need to Modify Further?

### Add More Compositions
Edit `COMPOSITIONS` dictionary:
```python
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}},
    "comp4_ADN_HTPB_15B": {"fixed": {"12B": 15}},  # New composition
}
```

### Add New Species
1. Add to `MOLECULAR_WEIGHTS` dictionary
2. Add to `SPECIES` dictionary with formula and enthalpy
3. Use in `COMPOSITIONS` dictionary

### Change Oxidizer or Fuel
Update these lines:
```python
OX_TOKEN = "NEW_OXIDIZER"
FUEL_TOKEN = "NEW_FUEL"
```

---

## Next Steps

1. ✅ **Verify species data** (formulas and enthalpies)
2. ✅ **Run the script**: `python all_in_one_22B0047.py --mode all`
3. ✅ **Check one output file** to ensure CEA ran correctly
4. ✅ **Review plots** in `figures_22B0047/`
5. ✅ **Analyze results** from CSV file
6. ✅ **Create your report** using the generated data and plots

---

## Summary of Changes

To adapt the program for your new compositions (22B0047), these are the **essential changes**:

| What to Change | From (22B0023) | To (22B0047) |
|---------------|----------------|--------------|
| **Oxidizer Token** | `OX_TOKEN = "NG"` | `OX_TOKEN = "ADN"` |
| **Fuel Token** | `FUEL_TOKEN = "NC"` | `FUEL_TOKEN = "HTPB"` |
| **Composition 1** | `{"GAP": 10}` | `{"12B": 12}` |
| **Composition 2** | `{"GAP": 10, "DEP": 5}` | `{"12B": 12, "Alane": 5}` |
| **Composition 3** | `{"GAP": 10, "RDX": 5}` | `{"12B": 12, "RDX": 5}` |
| **Add Species** | - | `ADN`, `HTPB`, `12B` |
| **Output Dirs** | `inputs/`, `outputs/` | `inputs_22B0047/`, `outputs_22B0047/` |

All these changes have been made in **`all_in_one_22B0047.py`** for you! 🎉
