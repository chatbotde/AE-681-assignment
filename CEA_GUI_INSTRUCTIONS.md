# 📋 CEA GUI Step-by-Step Instructions

## After Installing Java...

### 1️⃣ Launch CEA GUI

**Option A:** Double-click the file:
```
launch_cea_gui.bat
```
(I created this for you in the assignment folder)

**Option B:** Manual launch:
1. Open PowerShell
2. Run:
```powershell
cd "C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1"
java -jar CEAgui.jar
```

---

### 2️⃣ In CEA GUI - First Test Run

1. **File** → **New Problem**
2. **File** → **Open** → Navigate to:
   ```
   C:\Users\yadav\OneDrive\Desktop\assignment-681\inputs\comp1_NC_NG_10GAP_5pct.inp
   ```
3. Click **Run** or **Execute**
4. Check if it runs successfully

---

### 3️⃣ If You Get "Species Not Found" Error

This means NC, NG, GAP, DEP, RDX are not in CEA's database.

**Solution A - Add Custom Species (Recommended):**
1. In CEA GUI, go to **Database** or **Species** menu
2. Look for "Add Custom Species" or "User Defined Species"
3. Add each species:

| Name | Formula | Enthalpy (kJ/mol) |
|------|---------|-------------------|
| NC | C600H755N245O990 | -766.5 |
| NG | C3H5N3O9 | -380.0 |
| GAP | C3H7N1O3 | +441.7 |
| DEP | C12H14O4 | -681.6 |
| RDX | C3H6N6O6 | -210.0 |

4. Save the custom database
5. Try running again

**Solution B - Use My Modified Script:**
If CEA GUI doesn't support custom species easily, tell me and I'll create simplified input files using standard CEA species.

---

### 4️⃣ Batch Process All Files (After First Test Works)

**Option 1 - Manual (Tedious but works):**
1. Open each .inp file from `inputs/` folder (45 files)
2. Click Run
3. Save output to `outputs/` folder with same name (.out extension)

**Option 2 - Batch Mode (If CEA GUI supports it):**
1. Look for "Batch" or "Multiple Files" option in CEA GUI
2. Select all 45 .inp files from `inputs/` folder
3. Set output directory to `outputs/`
4. Run all at once

---

### 5️⃣ Verify Output Files

Check that you have 45 .out files in `outputs/` folder:
```powershell
dir "C:\Users\yadav\OneDrive\Desktop\assignment-681\outputs\*.out"
```

Should show:
- comp1_NC_NG_10GAP_5pct.out
- comp1_NC_NG_10GAP_10pct.out
- ... (43 more files)

---

### 6️⃣ Parse Results & Create Plots

Once all .out files are ready:
```powershell
cd "C:\Users\yadav\OneDrive\Desktop\assignment-681"
python all_in_one.py --mode parse
```

This will:
- ✅ Read all 45 output files
- ✅ Extract Isp, Temperature, c* data
- ✅ Create CSV file: `results/isp_results.csv`
- ✅ Generate 7 plots: `figures/*.png`

---

### 7️⃣ Create Final Report

1. Open `results/isp_results.csv` in Excel
2. Create the 3 tables required
3. Insert the 7 plots from `figures/` folder
4. Write 1-2 pages of analysis
5. Export as PDF: `22B0023.pdf`
6. Submit before Nov 6, 6:00 PM

---

## 🆘 Troubleshooting

### Problem: Java not found
**Solution:** Restart PowerShell after installing Java

### Problem: CEA GUI won't open
**Solution:** Make sure you're in the correct directory with thermo.lib and trans.lib files

### Problem: Species not recognized
**Solution:** Either add custom species OR let me know and I'll create simplified inputs

### Problem: Output files not parsing
**Solution:** Share one .out file with me and I'll check the format

---

## ⏰ Time Remaining

**Deadline:** Nov 6, 2025, 6:00 PM (Tomorrow!)
**Current:** Nov 5, 2025, Evening

**You have ~20 hours - plenty of time!** 🎉

---

## 📞 Next Steps

1. **Install Java** (downloading now from browser)
2. **Run:** `launch_cea_gui.bat`
3. **Test:** One input file
4. **Process:** All 45 files
5. **Parse:** Run Python script
6. **Report:** Create PDF

**Let me know when Java is installed and I'll help with the next step!** 🚀
