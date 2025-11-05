# 🎯 AE 681 Assignment Completion Guide
**Roll Number: 22B0023**  
**Deadline: November 6, 2025, 6:00 PM**

---

## ✅ COMPLETED STEPS

### Step 1: Data Entry ✓
- Heat of formation values entered (cal/g)
- Auto-conversion to kJ/mol configured
- Chemical formulas verified

### Step 2: Python Environment ✓
- pandas, numpy, matplotlib installed
- Script tested and working

### Step 3: CEA Input Files Generated ✓
- **45 input files created** in `inputs/` folder
- 3 compositions × 15 oxidizer percentages (5% to 75%)
- Operating conditions set:
  - Chamber Pressure: 7 MPa
  - Nozzle Area Ratio: 10
  - Exit Pressure: 1 bar

---

## 🚀 NEXT STEPS TO COMPLETE

### Step 4: Run CEA Analysis (CRITICAL - DO THIS NEXT!)

You have **THREE OPTIONS**:

#### **Option A: If CEA is installed on your computer**
1. Find your CEA executable (e.g., `C:\CEA\FCEA2.exe`)
2. Edit `all_in_one.py` line 59:
   ```python
   CEA_CMD = r"C:\path\to\FCEA2.exe"  # Replace with actual path
   ```
3. Run:
   ```bash
   python all_in_one.py --mode run
   ```

#### **Option B: Use Online CEA** (Easiest)
1. Go to NASA CEA online tools or web interface
2. Upload each `.inp` file from `inputs/` folder (45 files)
3. Download the output files
4. Save them as `.out` files in `outputs/` folder with **same names**
   - Example: `comp1_NC_NG_10GAP_5pct.inp` → `comp1_NC_NG_10GAP_5pct.out`

#### **Option C: Use Lab Computers**
1. Copy `inputs/` folder to USB drive
2. Go to lab computer with CEA installed
3. Run CEA on all input files
4. Copy output files back to `outputs/` folder

---

### Step 5: Parse Results and Generate Plots

Once you have all `.out` files in the `outputs/` folder:

```bash
python all_in_one.py --mode parse
```

This will:
- Parse all 45 output files
- Extract Frozen Isp, Equilibrium Isp, Flame Temperature, and c*
- Create `results/isp_results.csv` with all data
- Generate 7 high-quality plots (200 dpi) in `figures/` folder:
  - `Isp_comp1.png` - Composition 1 Isp curves
  - `Isp_comp2.png` - Composition 2 Isp curves
  - `Isp_comp3.png` - Composition 3 Isp curves
  - `AverageIsp_all.png` - Average Isp comparison
  - `FlameTemp_all.png` - Flame temperature comparison
  - `Cstar_all.png` - Characteristic velocity comparison

---

### Step 6: Create Report Tables

Open `results/isp_results.csv` in Excel/Google Sheets and create:

**Table 1: Isp vs Oxidizer %**
| Oxidizer % | Comp1 Frozen | Comp1 Eq | Comp1 Avg | Comp2 Frozen | Comp2 Eq | Comp2 Avg | Comp3 Frozen | Comp3 Eq | Comp3 Avg |
|------------|--------------|----------|-----------|--------------|----------|-----------|--------------|----------|-----------|
| 5          |              |          |           |              |          |           |              |          |           |
| 10         |              |          |           |              |          |           |              |          |           |
| ...        |              |          |           |              |          |           |              |          |           |

**Table 2: Adiabatic Flame Temperature (K) vs Oxidizer %**
| Oxidizer % | Composition 1 | Composition 2 | Composition 3 |
|------------|---------------|---------------|---------------|
| 5          |               |               |               |
| 10         |               |               |               |
| ...        |               |               |               |

**Table 3: Characteristic Velocity (m/s) vs Oxidizer %**
| Oxidizer % | Composition 1 | Composition 2 | Composition 3 |
|------------|---------------|---------------|---------------|
| 5          |               |               |               |
| 10         |               |               |               |
| ...        |               |               |               |

---

### Step 7: Write Report Analysis

Include brief discussion on:
1. **Isp Trends**: How does Isp change with oxidizer %? Which composition performs best?
2. **Optimal Oxidizer %**: At what percentage is Isp maximized for each composition?
3. **Temperature Analysis**: Relationship between flame temperature and Isp
4. **Effect of Additives**: How do DEP and RDX affect performance compared to baseline?

---

### Step 8: Compile Final PDF

1. Create Word/LaTeX document with:
   - Cover page (Name, Roll Number, Course)
   - Introduction (brief problem statement)
   - Tables 1, 2, 3
   - Figures 1a, 1b, 1c, 2, 3, 4 (from `figures/` folder)
   - Analysis and discussion (1-2 pages)
   - Conclusions

2. **Export as PDF named: `22B0023.pdf`**

3. **Submit using LDAP ID ONLY** (10 marks penalty for wrong ID!)

---

## 📁 File Organization

```
assignment-681/
├── all_in_one.py          # Main script
├── inputs/                # CEA input files (45 files) ✓
├── outputs/               # CEA output files (45 files) - NEED TO ADD
├── results/               # CSV with parsed data (will be created)
├── figures/               # PNG plots at 200 dpi (will be created)
└── 22B0023.pdf           # Final submission (CREATE THIS)
```

---

## ⚠️ CHECKLIST BEFORE SUBMISSION

- [ ] All 45 CEA output files in `outputs/` folder
- [ ] `results/isp_results.csv` generated successfully
- [ ] All 7 figures generated at 200 dpi
- [ ] Tables 1, 2, 3 created from CSV data
- [ ] Analysis and discussion written
- [ ] All figures embedded in report with proper captions
- [ ] PDF named exactly `22B0023.pdf`
- [ ] File size reasonable (<10 MB)
- [ ] Submitted using LDAP ID only

---

## 🆘 TROUBLESHOOTING

**Problem**: CEA not available
- **Solution**: Use online CEA tools or lab computers

**Problem**: Script errors when parsing
- **Solution**: Check that .out files are in `outputs/` with correct names

**Problem**: Plots look wrong
- **Solution**: Verify CSV data is complete and numeric

**Problem**: Missing data points
- **Solution**: Check that all 45 CEA runs completed successfully

---

## 📞 NEED HELP?

If you run into issues:
1. Check error messages carefully
2. Verify all input/output files are present
3. Test with one composition first before running all
4. Ask me for help with specific error messages!

---

**Good luck! You're almost done! 🎉**
