# START HERE - Roll 22B0047 Setup Guide

## 🎯 What You Need to Do

You have **3 new propellant compositions** to analyze for Roll **22B0047**:

1. **ADN/HTPB/12B**
2. **ADN/HTPB/12B/5Alane**
3. **ADN/HTPB/12B/5RDX**

I've created a **ready-to-run script** for you!

---

## ⚡ Quick Start (TL;DR)

```powershell
# Just run this command:
python all_in_one_22B0047.py --mode all
```

**That's it!** The script will:
- ✅ Generate 45 CEA input files
- ✅ Run CEA on all of them
- ✅ Parse the outputs
- ✅ Create plots and CSV results

---

## 📋 What Changed From 22B0023 to 22B0047?

| Component | 22B0023 | 22B0047 |
|-----------|---------|---------|
| **Oxidizer** | NG | **ADN** |
| **Fuel** | NC | **HTPB** |
| **Additive** | 10% GAP | **12% Boron** |
| **Comp2 Extra** | 5% DEP | **5% Alane** |
| **Comp3 Extra** | 5% RDX | **5% RDX** |

---

## 🔍 What the Script Does

### Input: Your Compositions
```
Composition 1: ADN/HTPB/12B
  - ADN varies from 5% to 75%
  - Boron fixed at 12%
  - HTPB is remainder

Composition 2: ADN/HTPB/12B/5Alane
  - ADN varies from 5% to 75%
  - Boron fixed at 12%
  - Alane fixed at 5%
  - HTPB is remainder

Composition 3: ADN/HTPB/12B/5RDX
  - ADN varies from 5% to 75%
  - Boron fixed at 12%
  - RDX fixed at 5%
  - HTPB is remainder
```

### Output: Results You Need
```
✅ CSV file with:
   - Frozen Isp
   - Equilibrium Isp
   - Average Isp
   - Flame temperature
   - Characteristic velocity

✅ 7 High-quality plots (200 DPI):
   - Individual Isp plots for each composition
   - Comparison plots for all compositions
   - Temperature and C* comparisons
```

---

## 📁 Files Created for You

I've created these files in your workspace:

| File | Purpose |
|------|---------|
| **`all_in_one_22B0047.py`** | ⭐ Main script - runs everything |
| **`CHANGES_FOR_22B0047.md`** | Detailed explanation of changes |
| **`QUICK_REF_22B0047.md`** | Quick reference guide |
| **`README_22B0047.md`** | Complete documentation |
| **`VISUAL_CHANGES_22B0047.md`** | Visual diagrams |
| **`START_HERE_22B0047.md`** | This file! |

---

## 🚦 Step-by-Step Instructions

### Step 1: Verify CEA Path (Optional)
Open `all_in_one_22B0047.py` and check line 44:
```python
CEA_CMD = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1\FCEA2.exe"
```
✅ This should already be correct!

---

### Step 2: Run the Script
```powershell
python all_in_one_22B0047.py --mode all
```

**What happens:**
- Generates input files in `inputs_22B0047/`
- Runs CEA on each file
- Saves outputs to `outputs_22B0047/`
- Parses results
- Creates CSV in `results_22B0047/`
- Generates plots in `figures_22B0047/`

**Time:** About 2-5 minutes

---

### Step 3: Check Your Results

#### Look at the CSV:
```powershell
cat results_22B0047\isp_results_22B0047.csv
```

#### Look at the plots:
```powershell
explorer figures_22B0047
```

You should see **7 PNG files**:
1. `Isp_comp1.png` - Comp1 performance
2. `Isp_comp2.png` - Comp2 performance
3. `Isp_comp3.png` - Comp3 performance
4. `AverageIsp_all_22B0047.png` - Compare all
5. `FlameTemp_all_22B0047.png` - Temperature comparison
6. `Cstar_all_22B0047.png` - C* comparison

---

## ⚠️ Important: Verify Chemical Data

Before you use the results for your report, **verify these values**:

| Species | What to Check | Where to Check |
|---------|---------------|----------------|
| **ADN** | Chemical formula & enthalpy | CEA database or NIST |
| **HTPB** | Chemical formula & enthalpy | CEA database or literature |
| **Boron (12B)** | Enthalpy value | CEA database |

**Current values in script:**
- ADN: `N2H4N2O4`, ΔHf = -150.0 kJ/mol ⚠️
- HTPB: `C10H16O2`, ΔHf = -114.0 kJ/mol ⚠️
- Boron: `B`, ΔHf = 0.0 kJ/mol ⚠️

**To update:** Edit the `SPECIES` dictionary in `all_in_one_22B0047.py` (around line 133)

---

## 🎓 Example: Mass Balance

**Composition 2 at 50% oxidizer:**
```
ADN (oxidizer):  50%  ← varies
Boron (12B):     12%  ← fixed
Alane:            5%  ← fixed
HTPB (fuel):     33%  ← calculated (100 - 50 - 12 - 5)
─────────────────────
Total:          100%
```

---

## 🔧 Troubleshooting

### ❌ Problem: Script gives errors
**Solution:** Check that CEA path is correct

### ❌ Problem: No input files created
**Solution:** Run generation only:
```powershell
python all_in_one_22B0047.py --mode gen
```

### ❌ Problem: CEA fails
**Solution:** 
1. Check one `.inp` file manually
2. Verify chemical formulas are valid
3. Check CEA can run independently

### ❌ Problem: Empty plots
**Solution:**
1. Check that `.out` files exist
2. Verify CEA ran successfully
3. Check one `.out` file has data

---

## 📖 Need More Details?

Read these files in order:

1. **`VISUAL_CHANGES_22B0047.md`** - See exactly what changed (with diagrams)
2. **`QUICK_REF_22B0047.md`** - Quick reference card
3. **`CHANGES_FOR_22B0047.md`** - Complete explanation
4. **`README_22B0047.md`** - Full documentation

---

## 🎯 Key Differences Summary

### Code Changes Made:
```python
# 1. Changed oxidizer and fuel
OX_TOKEN = "ADN"    # was "NG"
FUEL_TOKEN = "HTPB"  # was "NC"

# 2. Updated compositions
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}}
}

# 3. Added new species
SPECIES = {
    "ADN": ("N2H4N2O4", -150.0),
    "HTPB": ("C10H16O2", -114.0),
    "12B": ("B1", 0.0),
    "Alane": ("AlH3", -11.4),
    "RDX": ("C3H6N6O6", 83.8),
}
```

---

## ✅ Pre-Flight Checklist

Before running:
- [ ] CEA executable exists at specified path
- [ ] Python is working (`python --version`)
- [ ] Required packages installed (pandas, matplotlib, numpy)

To install packages if needed:
```powershell
pip install pandas matplotlib numpy
```

---

## 🚀 Ready to Run!

**Just copy and paste this:**
```powershell
python all_in_one_22B0047.py --mode all
```

**Expected output:**
```
[gen] Generating .inp files for oxidizer sweep: [5, 10, 15, ..., 75]
[gen] Created 45 .inp files in inputs_22B0047
[run] Running: CEA...
[run_all] Wrote results CSV to results_22B0047/isp_results_22B0047.csv
[plot] Saved figures_22B0047/Isp_comp1.png
[plot] Saved figures_22B0047/Isp_comp2.png
...
```

**Time to complete:** ~2-5 minutes

---

## 📊 What You'll Get

### Results CSV
Location: `results_22B0047/isp_results_22B0047.csv`

Columns:
- `composition` - comp1, comp2, or comp3
- `ox_pct` - Oxidizer percentage (5-75%)
- `frozen_Isp_s` - Frozen Isp in seconds
- `equilibrium_Isp_s` - Equilibrium Isp in seconds
- `average_Isp_s` - Average Isp
- `flame_T_K` - Flame temperature in Kelvin
- `cstar_m_s` - Characteristic velocity in m/s

### Plots (200 DPI PNG)
All in `figures_22B0047/`:
- Individual Isp curves for each composition
- Comparison plots across all compositions
- Temperature and C* trends

---

## 🎉 That's It!

You're ready to:
1. ✅ Run the analysis
2. ✅ Get your results
3. ✅ Create your report

**Start now:**
```powershell
python all_in_one_22B0047.py --mode all
```

---

## 💡 Tips

### Want to test with fewer data points?
```powershell
# Try just 20-60% range in steps of 10%
python all_in_one_22B0047.py --mode all --oxmin 20 --oxmax 60 --oxstep 10
```

### Want to run step-by-step?
```powershell
# Step 1: Generate inputs
python all_in_one_22B0047.py --mode gen

# Step 2: Run CEA and parse
python all_in_one_22B0047.py --mode run

# Step 3: Make plots
python all_in_one_22B0047.py --mode plot
```

### Want to check one input file first?
```powershell
# Generate inputs only
python all_in_one_22B0047.py --mode gen

# Check first file
cat inputs_22B0047\comp1_ADN_HTPB_12B_5pct.inp
```

---

## 📞 Need Help?

1. Check the output directory exists
2. Verify CEA executable path
3. Look at error messages carefully
4. Check one `.inp` file format
5. Read the detailed docs in `CHANGES_FOR_22B0047.md`

---

## 🎊 You're All Set!

**Everything is ready.** Just run:

```powershell
python all_in_one_22B0047.py --mode all
```

**Good luck with your assignment!** 🚀
