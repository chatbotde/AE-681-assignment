# 🚀 QUICK REFERENCE - Assignment Completion

## Commands You Need

### 1️⃣ Generate Input Files (DONE ✓)
```bash
python all_in_one.py --mode gen
```
**Result**: 45 .inp files in `inputs/` folder

---

### 2️⃣ Run CEA (DO THIS NEXT!)
**Option 1 - If CEA installed:**
```bash
python all_in_one.py --mode run
```

**Option 2 - Manual CEA:**
1. Take files from `inputs/` folder
2. Run through CEA (online or desktop)
3. Put .out files in `outputs/` folder

---

### 3️⃣ Parse Results & Create Plots
```bash
python all_in_one.py --mode parse
```
**Result**: 
- `results/isp_results.csv` (all data)
- 7 plots in `figures/` folder (200 dpi)

---

## What You Need to Submit

**File Name**: `22B0023.pdf`  
**Deadline**: Nov 6, 2025, 6:00 PM

**Contents**:
- ✅ Table 1: Isp vs Oxidizer %
- ✅ Table 2: Flame Temperature vs Oxidizer %
- ✅ Table 3: Characteristic Velocity vs Oxidizer %
- ✅ Figure 1a: Comp1 Isp curves
- ✅ Figure 1b: Comp2 Isp curves  
- ✅ Figure 1c: Comp3 Isp curves
- ✅ Figure 2: Average Isp comparison (all comps)
- ✅ Figure 3: Flame Temp comparison (all comps)
- ✅ Figure 4: C* comparison (all comps)
- ✅ Analysis & Discussion (1-2 pages)

---

## Data You Have

| Species | Formula | Heat of Formation |
|---------|---------|-------------------|
| NC | C600H755N245O990 | -617 cal/g → -766.5 kJ/mol |
| NG | C3H5N3O9 | -400 cal/g → -380.0 kJ/mol |
| GAP | C3H7N1O3 | +564 cal/g → +441.7 kJ/mol |
| DEP | C12H14O4 | -733 cal/g → -681.6 kJ/mol |
| RDX | C3H6N6O6 | -210.0 kJ/mol |

---

## Your 3 Compositions

1. **Comp1**: NC/NG/10GAP
2. **Comp2**: NC/NG/10GAP/5DEP
3. **Comp3**: NC/NG/10GAP/5RDX

Oxidizer (NG): 5%, 10%, 15%, ..., 75%

---

## Files Generated So Far

```
✅ inputs/comp1_NC_NG_10GAP_5pct.inp
✅ inputs/comp1_NC_NG_10GAP_10pct.inp
   ... (43 more files)

❌ outputs/comp1_NC_NG_10GAP_5pct.out  <- YOU NEED TO CREATE THESE
❌ outputs/comp1_NC_NG_10GAP_10pct.out
   ... (43 more files)

⏳ results/isp_results.csv  <- Will be auto-created
⏳ figures/*.png            <- Will be auto-created
```

---

## ⚠️ CRITICAL REMINDERS

1. **Use LDAP ID for submission** (not any other ID!)
2. **PDF name must be exactly**: `22B0023.pdf`
3. **Figures must be 200 dpi** (script does this automatically)
4. **Use markers + dotted lines** (script does this automatically)
5. **Don't use Excel for plotting** (using Python - correct!)

---

## Next Immediate Action

🔥 **RUN CEA ON THE 45 INPUT FILES** 🔥

Choose your method:
- Lab computer with CEA installed
- Online CEA tool
- Ask instructor for CEA access
