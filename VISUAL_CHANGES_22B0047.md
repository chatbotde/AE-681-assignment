# Visual Change Summary: 22B0023 → 22B0047

## 🎯 Main Changes at a Glance

```
OLD (22B0023)                    NEW (22B0047)
═══════════════                  ═══════════════
Oxidizer: NG  ───────────────►  Oxidizer: ADN
Fuel: NC      ───────────────►  Fuel: HTPB
Additive: 10% GAP ────────────►  Additive: 12% Boron (12B)
```

---

## 📋 Three Compositions Side-by-Side

### 22B0023 (Original Assignment)
```
┌─────────────────────────────────────┐
│ Composition 1: NC/NG/10GAP         │
│   • NG (oxidizer): Variable        │
│   • GAP: 10% (fixed)               │
│   • NC (fuel): Remainder           │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Composition 2: NC/NG/10GAP/5DEP    │
│   • NG (oxidizer): Variable        │
│   • GAP: 10% (fixed)               │
│   • DEP: 5% (fixed)                │
│   • NC (fuel): Remainder           │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Composition 3: NC/NG/10GAP/5RDX    │
│   • NG (oxidizer): Variable        │
│   • GAP: 10% (fixed)               │
│   • RDX: 5% (fixed)                │
│   • NC (fuel): Remainder           │
└─────────────────────────────────────┘
```

### 22B0047 (Your New Assignment)
```
┌─────────────────────────────────────┐
│ Composition 1: ADN/HTPB/12B        │
│   • ADN (oxidizer): Variable       │
│   • 12B (boron): 12% (fixed)       │
│   • HTPB (fuel): Remainder         │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Composition 2: ADN/HTPB/12B/5Alane │
│   • ADN (oxidizer): Variable       │
│   • 12B (boron): 12% (fixed)       │
│   • Alane: 5% (fixed)              │
│   • HTPB (fuel): Remainder         │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│ Composition 3: ADN/HTPB/12B/5RDX   │
│   • ADN (oxidizer): Variable       │
│   • 12B (boron): 12% (fixed)       │
│   • RDX: 5% (fixed)                │
│   • HTPB (fuel): Remainder         │
└─────────────────────────────────────┘
```

---

## 🔄 Code Changes Diagram

```python
# ═══════════════════════════════════════════════════════════════════
# CHANGE 1: Oxidizer and Fuel Tokens
# ═══════════════════════════════════════════════════════════════════

OLD:                              NEW:
OX_TOKEN = "NG"        ────►     OX_TOKEN = "ADN"
FUEL_TOKEN = "NC"      ────►     FUEL_TOKEN = "HTPB"


# ═══════════════════════════════════════════════════════════════════
# CHANGE 2: Compositions Dictionary
# ═══════════════════════════════════════════════════════════════════

OLD:                                              NEW:
COMPOSITIONS = {                                  COMPOSITIONS = {
    "comp1_NC_NG_10GAP": {           ────►           "comp1_ADN_HTPB_12B": {
        "fixed": {"GAP": 10}                             "fixed": {"12B": 12}
    },                                               },
    "comp2_NC_NG_10GAP_5DEP": {      ────►           "comp2_ADN_HTPB_12B_5Alane": {
        "fixed": {"GAP": 10, "DEP": 5}                   "fixed": {"12B": 12, "Alane": 5}
    },                                               },
    "comp3_NC_NG_10GAP_5RDX": {      ────►           "comp3_ADN_HTPB_12B_5RDX": {
        "fixed": {"GAP": 10, "RDX": 5}                   "fixed": {"12B": 12, "RDX": 5}
    }                                                }
}                                                 }


# ═══════════════════════════════════════════════════════════════════
# CHANGE 3: Species Dictionary (Add New Species)
# ═══════════════════════════════════════════════════════════════════

OLD:                                              NEW:
SPECIES = {                                       SPECIES = {
    "NC": ("C600H755N245O990", -767.08),             # OLD SPECIES KEPT FOR REFERENCE
    "NG": ("C3H5N3O9", -380.06),                     "NC": ("C600H755N245O990", -767.08),
    "GAP": ("C3H7N1O3", 441.63),                     "NG": ("C3H5N3O9", -380.06),
    "DEP": ("C12H14O4", -679.82),                    "GAP": ("C3H7N1O3", 441.63),
    "RDX": ("C3H6N6O6", 83.8),                       "DEP": ("C12H14O4", -679.82),
}                                                     "RDX": ("C3H6N6O6", 83.8),
                                                      
                                                      # NEW SPECIES ADDED ───────────┐
                                                      "ADN": ("N2H4N2O4", -150.0),   │
                                                      "HTPB": ("C10H16O2", -114.0),  │◄─ ADD
                                                      "12B": ("B1", 0.0),            │   THESE
                                                      "Alane": ("AlH3", -11.4),      │
                                                  }                                   │
                                                                                      │
                                                  ⚠️ VERIFY THESE VALUES! ────────────┘


# ═══════════════════════════════════════════════════════════════════
# CHANGE 4: Directory Names (to avoid conflicts)
# ═══════════════════════════════════════════════════════════════════

OLD:                              NEW:
INPUTS_DIR = "inputs"     ────►  INPUTS_DIR = "inputs_22B0047"
OUTPUTS_DIR = "outputs"   ────►  OUTPUTS_DIR = "outputs_22B0047"
RESULTS_DIR = "results"   ────►  RESULTS_DIR = "results_22B0047"
FIGURES_DIR = "figures"   ────►  FIGURES_DIR = "figures_22B0047"
```

---

## 📊 Mass Balance Example: Composition 2 at Different Oxidizer %

### 22B0023: NC/NG/10GAP/5DEP
```
Oxidizer = 50%
┌────────────────────────────────────────────┐
│ NG (oxidizer)     │ 50.0%  │ Variable     │
├────────────────────────────────────────────┤
│ GAP (additive)    │ 10.0%  │ Fixed        │
├────────────────────────────────────────────┤
│ DEP (additive)    │  5.0%  │ Fixed        │
├────────────────────────────────────────────┤
│ NC (fuel)         │ 35.0%  │ Remainder    │
├────────────────────────────────────────────┤
│ TOTAL             │ 100.0% │              │
└────────────────────────────────────────────┘

Formula: NC% = 100 - 50 - 10 - 5 = 35%
```

### 22B0047: ADN/HTPB/12B/5Alane
```
Oxidizer = 50%
┌────────────────────────────────────────────┐
│ ADN (oxidizer)    │ 50.0%  │ Variable     │
├────────────────────────────────────────────┤
│ 12B (additive)    │ 12.0%  │ Fixed        │
├────────────────────────────────────────────┤
│ Alane (additive)  │  5.0%  │ Fixed        │
├────────────────────────────────────────────┤
│ HTPB (fuel)       │ 33.0%  │ Remainder    │
├────────────────────────────────────────────┤
│ TOTAL             │ 100.0% │              │
└────────────────────────────────────────────┘

Formula: HTPB% = 100 - 50 - 12 - 5 = 33%
```

---

## 🔢 Fixed Percentages Comparison

| Composition | 22B0023 Fixed % | 22B0047 Fixed % | Difference |
|-------------|----------------|----------------|------------|
| **Comp 1**  | 10% (GAP)      | 12% (12B)      | +2%        |
| **Comp 2**  | 15% (GAP+DEP)  | 17% (12B+Alane)| +2%        |
| **Comp 3**  | 15% (GAP+RDX)  | 17% (12B+RDX)  | +2%        |

**Impact:** For 22B0047, the fuel (HTPB) will be ~2% less at each oxidizer level compared to 22B0023.

---

## 📁 File Naming Convention

### Input Files
```
22B0023:                              22B0047:
comp1_NC_NG_10GAP_10pct.inp    ───►  comp1_ADN_HTPB_12B_10pct.inp
comp2_NC_NG_10GAP_5DEP_50pct.inp ►  comp2_ADN_HTPB_12B_5Alane_50pct.inp
comp3_NC_NG_10GAP_5RDX_75pct.inp ►  comp3_ADN_HTPB_12B_5RDX_75pct.inp
```

### Output Files
```
22B0023:                              22B0047:
comp1_NC_NG_10GAP_10pct.out    ───►  comp1_ADN_HTPB_12B_10pct.out
comp2_NC_NG_10GAP_5DEP_50pct.out ►  comp2_ADN_HTPB_12B_5Alane_50pct.out
comp3_NC_NG_10GAP_5RDX_75pct.out ►  comp3_ADN_HTPB_12B_5RDX_75pct.out
```

---

## 🎨 Generated Plots Comparison

### 22B0023 Plots
```
figures/
├── Isp_comp1.png                  ◄─── NC/NG/10GAP
├── Isp_comp2.png                  ◄─── NC/NG/10GAP/5DEP
├── Isp_comp3.png                  ◄─── NC/NG/10GAP/5RDX
├── AverageIsp_all.png
├── FlameTemp_all.png
└── Cstar_all.png
```

### 22B0047 Plots
```
figures_22B0047/
├── Isp_comp1.png                  ◄─── ADN/HTPB/12B
├── Isp_comp2.png                  ◄─── ADN/HTPB/12B/5Alane
├── Isp_comp3.png                  ◄─── ADN/HTPB/12B/5RDX
├── AverageIsp_all_22B0047.png
├── FlameTemp_all_22B0047.png
└── Cstar_all_22B0047.png
```

---

## 🧪 Chemical Species Properties

### New Species for 22B0047

```
┌────────────────────────────────────────────────────────────────┐
│ ADN (Ammonium Dinitramide)                                    │
├────────────────────────────────────────────────────────────────┤
│ Formula:   NH₄N(NO₂)₂                                         │
│ MW:        124.06 g/mol                                        │
│ ΔHf:       -150.0 kJ/mol  ⚠️ VERIFY                           │
│ Role:      Oxidizer (replaces NG)                             │
│ Notes:     Green oxidizer, less toxic than traditional ones   │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ HTPB (Hydroxyl-Terminated Polybutadiene)                      │
├────────────────────────────────────────────────────────────────┤
│ Formula:   C₁₀H₁₆O₂                                           │
│ MW:        168.24 g/mol                                        │
│ ΔHf:       -114.0 kJ/mol  ⚠️ VERIFY                           │
│ Role:      Fuel/Binder (replaces NC)                          │
│ Notes:     Common binder in solid propellants                 │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ 12B (Boron)                                                    │
├────────────────────────────────────────────────────────────────┤
│ Formula:   B                                                   │
│ MW:        10.81 g/mol                                         │
│ ΔHf:       0.0 kJ/mol (standard state)  ⚠️ VERIFY            │
│ Role:      Metal fuel additive                                │
│ Notes:     Increases Isp and combustion temperature           │
│            "12B" means 12% by mass, not B-12 isotope          │
└────────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────────┐
│ Alane (Aluminum Hydride)                                       │
├────────────────────────────────────────────────────────────────┤
│ Formula:   AlH₃                                                │
│ MW:        30.01 g/mol                                         │
│ ΔHf:       -11.4 kJ/mol  ✅ OK                                │
│ Role:      High-energy metal fuel                             │
│ Notes:     Reactive, high energy density                      │
└────────────────────────────────────────────────────────────────┘
```

---

## ⚙️ Running the Script

### Side-by-Side Command Comparison

```bash
# 22B0023 (Original)                  # 22B0047 (New)
python all_in_one.py --mode all  ──►  python all_in_one_22B0047.py --mode all
```

### Both Can Run Simultaneously!

```
Workspace Structure:
├── all_in_one.py              ◄─── For 22B0023
├── all_in_one_22B0047.py      ◄─── For 22B0047
├── inputs/                    ◄─── 22B0023 inputs
├── inputs_22B0047/            ◄─── 22B0047 inputs
├── outputs/                   ◄─── 22B0023 outputs
├── outputs_22B0047/           ◄─── 22B0047 outputs
├── results/                   ◄─── 22B0023 results
├── results_22B0047/           ◄─── 22B0047 results
├── figures/                   ◄─── 22B0023 figures
└── figures_22B0047/           ◄─── 22B0047 figures
```

**No conflicts!** Both assignments can coexist. 🎉

---

## 📈 Expected Results Files

### CSV Structure Comparison

```
isp_results.csv (22B0023):              isp_results_22B0047.csv:
composition, ox_pct, ...                composition, ox_pct, ...
comp1, 5, ...                           comp1, 5, ...
comp1, 10, ...                          comp1, 10, ...
...                                     ...
comp3, 75, ...                          comp3, 75, ...
```

**45 rows each** (3 compositions × 15 oxidizer percentages)

---

## ✅ Verification Checklist

Before running `all_in_one_22B0047.py`:

```
[ ] CEA executable path is correct (line 44 of script)
[ ] ADN chemical formula verified
[ ] ADN enthalpy of formation verified
[ ] HTPB chemical formula verified
[ ] HTPB enthalpy of formation verified
[ ] 12B (Boron) data verified
[ ] Alane data verified (should be OK)
[ ] RDX data verified (should be OK)
[ ] Operating conditions match assignment (7 MPa, area ratio 10)
[ ] Oxidizer sweep range is appropriate (5-75%, step 5%)
```

After running:

```
[ ] 45 input files generated in inputs_22B0047/
[ ] 45 output files created in outputs_22B0047/
[ ] CSV file has 45 rows in results_22B0047/
[ ] 7 PNG plots created in figures_22B0047/
[ ] No errors or warnings in terminal
[ ] Spot-check one .inp file for correctness
[ ] Spot-check one .out file for valid results
[ ] Plots show reasonable trends
```

---

## 🚀 Quick Start Command

```powershell
# Just run this!
python all_in_one_22B0047.py --mode all
```

**That's it!** Everything else is automated. ✨

---

## 📚 Documentation Files

1. **`CHANGES_FOR_22B0047.md`** - Detailed explanation of all changes
2. **`QUICK_REF_22B0047.md`** - Quick reference guide with examples
3. **`README_22B0047.md`** - Overview and setup instructions
4. **`VISUAL_CHANGES_22B0047.md`** - This file (visual diagrams)

---

**Ready? Run it now!**
```powershell
python all_in_one_22B0047.py --mode all
```
