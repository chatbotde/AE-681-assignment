# AE 681 Assignment - Rocket Propulsion Performance Analysis
**Roll Number: 22B0023**  
**Deadline: November 6, 2025, 6:00 PM**

---

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Assignment Requirements](#assignment-requirements)
- [Quick Start Guide](#quick-start-guide)
- [Installation & Setup](#installation--setup)
- [Running the Analysis](#running-the-analysis)
- [Project Structure](#project-structure)
- [Results & Deliverables](#results--deliverables)
- [Troubleshooting](#troubleshooting)
- [Important Notes](#important-notes)

---

## 🎯 Project Overview

This project analyzes the performance of three solid propellant compositions using NASA's Chemical Equilibrium with Applications (CEA) program. The goal is to determine optimal oxidizer-to-fuel ratios by evaluating specific impulse (Isp), adiabatic flame temperature, and characteristic velocity across different compositions.

### Compositions Analyzed
1. **Composition 1**: NC/NG/10GAP
2. **Composition 2**: NC/NG/10GAP/5DEP  
3. **Composition 3**: NC/NG/10GAP/5RDX

### Key Ingredients
- **NC** (Nitrocellulose): Fuel, C₆₀₀H₇₅₅N₂₄₅O₉₉₀
- **NG** (Nitroglycerine): Oxidizer, C₃H₅N₃O₉
- **GAP** (Glycidyl Azide Polymer): Energetic binder, C₃H₇N₁O₃
- **DEP** (Diethyl Phthalate): Plasticizer, C₁₂H₁₄O₄
- **RDX** (Cyclotrimethylenetrinitramine): Energetic material, C₃H₆N₆O₆

---

## 📝 Assignment Requirements

### Operating Conditions
- **Chamber Pressure**: 7 MPa
- **Nozzle Area Ratio**: 10
- **Exit Pressure**: 1 bar
- **Expansion Type**: Optimum expansion

### Parameter Sweep
- **Oxidizer (NG) Variation**: 5% to 75% in 5% steps
- **Fixed Components**:
  - Comp 1: GAP = 10%
  - Comp 2: GAP = 10%, DEP = 5%
  - Comp 3: GAP = 10%, RDX = 5%
- **Fuel (NC)**: Remainder to make 100%

### Required Outputs

#### Tables
1. **Table 1**: Isp vs Oxidizer % (Frozen, Equilibrium, Average for all 3 compositions)
2. **Table 2**: Adiabatic Flame Temperature (K) vs Oxidizer %
3. **Table 3**: Characteristic Velocity (m/s) vs Oxidizer %

#### Figures (200 dpi minimum)
1. **Figures 1a, 1b, 1c**: Individual Isp plots for each composition
2. **Figure 2**: Average Isp comparison (all compositions)
3. **Figure 3**: Flame temperature comparison (all compositions)
4. **Figure 4**: Characteristic velocity comparison (all compositions)

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.7+ installed
- Required Python packages: pandas, numpy, matplotlib
- NASA CEA executable (or use online CEA tools)

### Installation

1. **Clone/Navigate to Project Directory**
```powershell
cd C:\Users\yadav\OneDrive\Desktop\assignment-681
```

2. **Install Required Python Packages**
```powershell
pip install pandas numpy matplotlib
```

3. **Verify CEA Executable Path**
The CEA executable is already configured in `all_in_one.py`:
```python
CEA_CMD = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1\FCEA2.exe"
```

---

## ⚙️ Installation & Setup

### Option A: Using Local CEA Executable (Recommended)

1. **Verify CEA Installation**
```powershell
cd CEAexec-win1\CEAexec-win1
.\FCEA2.exe -v
```

2. **Ensure Python Environment**
```powershell
python --version  # Should be 3.7+
pip list | findstr "pandas numpy matplotlib"
```

### Option B: Using Online CEA Tools

If CEA executable doesn't work:
1. Edit `all_in_one.py` line 59:
   ```python
   CEA_CMD = None  # Disable auto-run
   ```
2. Use online CEA tools: https://cearun.grc.nasa.gov/
3. Manually place output files in `outputs/` folder

---

## 🔬 Running the Analysis

### Complete Workflow (Automated)

Run the entire pipeline in one command:
```powershell
python all_in_one.py --mode all
```

This will:
1. Generate 45 CEA input files (3 compositions × 15 oxidizer percentages)
2. Run CEA simulations on all input files
3. Parse output files and extract performance data
4. Generate CSV results file
5. Create all required plots at 200 dpi

### Step-by-Step Execution

#### Step 1: Generate Input Files Only
```powershell
python all_in_one.py --mode gen
```
Creates 45 `.inp` files in `inputs/` folder.

#### Step 2: Run CEA Simulations
```powershell
python all_in_one.py --mode run
```
Executes CEA on all input files, creates `.out` files in `outputs/` folder.

#### Step 3: Parse Results (If Using External CEA)
If you ran CEA manually or online, place `.out` files in `outputs/` then:
```powershell
python all_in_one.py --mode parse
```
Extracts data from output files, creates `results/isp_results.csv`.

#### Step 4: Generate Plots
```powershell
python all_in_one.py --mode plot
```
Creates 7 high-quality plots (200 dpi) in `figures/` folder.

### Custom Parameter Sweep

To change oxidizer range:
```powershell
python all_in_one.py --oxmin 10 --oxmax 60 --oxstep 10
```

---

## 📁 Project Structure

```
assignment-681/
├── README.md                       # This comprehensive guide
├── all_in_one.py                   # Main automation script
├── batch_run_cea.py                # Batch processing alternative
├── generate_tables.py              # Table generation helper
├── export_to_excel.py              # Excel export utility
├── online_cea_helper.py            # Online CEA interface helper
│
├── inputs/                         # Generated CEA input files (45 files)
│   ├── comp1_NC_NG_10GAP_5pct.inp
│   ├── comp1_NC_NG_10GAP_10pct.inp
│   ├── ...
│   ├── comp3_NC_NG_10GAP_5RDX_75pct.inp
│
├── outputs/                        # CEA output files (45 files)
│   ├── comp1_NC_NG_10GAP_5pct.out
│   ├── comp1_NC_NG_10GAP_10pct.out
│   ├── ...
│   ├── comp3_NC_NG_10GAP_5RDX_75pct.out
│
├── results/                        # Parsed data
│   └── isp_results.csv             # Complete results table
│
├── figures/                        # Generated plots (200 dpi)
│   ├── Isp_comp1.png               # Composition 1 Isp curves
│   ├── Isp_comp2.png               # Composition 2 Isp curves
│   ├── Isp_comp3.png               # Composition 3 Isp curves
│   ├── AverageIsp_all.png          # Average Isp comparison
│   ├── FlameTemp_all.png           # Temperature comparison
│   └── Cstar_all.png               # Characteristic velocity comparison
│
├── CEAexec-win1/                   # CEA executable directory
│   └── CEAexec-win1/
│       └── FCEA2.exe               # Windows CEA executable
│
└── docs/                           # Documentation files
    ├── AE681-assignment.pdf        # Original assignment
    ├── assignment.md               # Assignment details
    ├── STEP_BY_STEP_GUIDE.md       # Detailed workflow
    ├── CEA_INSTALLATION_GUIDE.md   # CEA setup
    └── QUICK_REFERENCE.md          # Quick commands
```

---

## 📊 Results & Deliverables

### Generated Files

After running the complete analysis, you'll have:

1. **CSV Data File**: `results/isp_results.csv`
   - Contains all parsed performance metrics
   - Columns: composition, ox_pct, frozen_Isp_s, equilibrium_Isp_s, average_Isp_s, flame_T_K, cstar_m_s

2. **7 High-Quality Plots** (200 dpi PNG):
   - Individual Isp plots for each composition (3 figures)
   - Comparative plots for all compositions (3 figures)
   - All with proper axis labels, legends, and grid

### Creating Your Report

#### 1. Import Data to Excel/Word

Open `results/isp_results.csv` in Excel and create the required tables:

**Table 1 Format:**
| Oxidizer % | Comp1 Frozen | Comp1 Eq | Comp1 Avg | Comp2 Frozen | Comp2 Eq | Comp2 Avg | Comp3 Frozen | Comp3 Eq | Comp3 Avg |
|------------|--------------|----------|-----------|--------------|----------|-----------|--------------|----------|-----------|

**Table 2 Format:**
| Oxidizer % | Composition 1 | Composition 2 | Composition 3 |
|------------|---------------|---------------|---------------|

**Table 3 Format:**
| Oxidizer % | Composition 1 | Composition 2 | Composition 3 |
|------------|---------------|---------------|---------------|

#### 2. Insert Figures

Copy all 7 PNG files from `figures/` folder into your report with proper captions:
- Figure 1a: Isp vs Oxidizer % for Composition 1
- Figure 1b: Isp vs Oxidizer % for Composition 2
- Figure 1c: Isp vs Oxidizer % for Composition 3
- Figure 2: Average Isp Comparison
- Figure 3: Adiabatic Flame Temperature Comparison
- Figure 4: Characteristic Velocity Comparison

#### 3. Write Analysis Section

Include discussion on:
- Isp trends with oxidizer percentage
- Optimal oxidizer ratios for each composition
- Effect of DEP and RDX additives on performance
- Temperature vs Isp relationship
- Recommendations for propellant selection

#### 4. Export Final PDF

**CRITICAL**: Name your PDF exactly as **`22B0023.pdf`**

---

## 🛠️ Troubleshooting

### Common Issues

#### CEA Executable Not Found
**Error**: `FileNotFoundError: CEA_CMD path not found`

**Solution**:
1. Verify CEA path in `all_in_one.py` line 59
2. Or set `CEA_CMD = None` and use online CEA tools

#### Missing Python Packages
**Error**: `ModuleNotFoundError: No module named 'pandas'`

**Solution**:
```powershell
pip install pandas numpy matplotlib
```

#### Parsing Errors
**Error**: `No values extracted from CEA output`

**Solution**:
1. Check that `.out` files are in correct format
2. Verify CEA ran with SI units output
3. Check for CEA runtime errors in output files

#### Empty Results CSV
**Error**: `No parsed rows to write`

**Solution**:
1. Ensure all 45 `.out` files exist in `outputs/` folder
2. Verify filename format: `compX_NC_NG_10GAP_XXpct.out`
3. Check that output files contain performance data

#### Plotting Fails
**Error**: `KeyError: 'ox_pct'`

**Solution**:
1. Ensure `results/isp_results.csv` exists and has data
2. Re-run parsing step: `python all_in_one.py --mode parse`
3. Check CSV has proper headers

---

## ⚠️ Important Notes

### Heat of Formation Values

The script uses the following values (converted from cal/g to kJ/mol):

| Species | Formula | Heat of Formation | Source |
|---------|---------|-------------------|--------|
| NC | C₆₀₀H₇₅₅N₂₄₅O₉₉₀ | -617 cal/g | Assignment |
| NG | C₃H₅N₃O₉ | -400 cal/g | Assignment |
| GAP | C₃H₇N₁O₃ | +564 cal/g | Assignment |
| DEP | C₁₂H₁₄O₄ | -733 cal/g | Assignment |
| RDX | C₃H₆N₆O₆ | 83.8 kJ/mol | Standard |

### Submission Requirements

✅ **DO:**
- Name PDF exactly `22B0023.pdf`
- Use LDAP ID for submission
- Ensure figures are 200 dpi minimum
- Use professional plotting tools (Python/MATLAB, NOT Excel)
- Include all required tables and figures

❌ **DON'T:**
- Use unauthorized submission ID (10 marks penalty!)
- Submit after deadline (November 6, 2025, 6:00 PM)
- Use Microsoft Excel for plotting
- Use spline interpolation (use dotted lines with markers)
- Submit low-resolution figures (<150 dpi)

### Pre-Submission Checklist

- [ ] All 45 CEA simulations completed successfully
- [ ] `results/isp_results.csv` generated with complete data
- [ ] All 7 figures generated at 200 dpi in `figures/` folder
- [ ] Tables 1, 2, 3 created from CSV data
- [ ] Analysis and discussion section written (1-2 pages)
- [ ] All figures embedded with proper captions
- [ ] PDF named exactly `22B0023.pdf`
- [ ] File size reasonable (<10 MB)
- [ ] Submitted using LDAP ID only

---

## 📚 Additional Resources

### Script Functions

The `all_in_one.py` script provides these key functions:

- **`generate_inp_files()`**: Creates CEA input files for all compositions
- **`run_cea_on_inp()`**: Executes CEA on a single input file
- **`parse_cea_output_text()`**: Extracts performance metrics from CEA output
- **`plot_results()`**: Generates all required plots at 200 dpi
- **`average_isp()`**: Calculates average Isp from frozen and equilibrium values

### Data Format

CSV output format:
```csv
composition,ox_pct,frozen_Isp_s,equilibrium_Isp_s,average_Isp_s,flame_T_K,cstar_m_s,inp_file,out_file
comp1,5,245.3,243.1,244.2,2845.2,1520.5,inputs/comp1_NC_NG_10GAP_5pct.inp,outputs/comp1_NC_NG_10GAP_5pct.out
...
```

### Alternative Methods

If automated script fails:
1. **Manual CEA**: Use CEA GUI to run individual cases
2. **Online CEA**: Use https://cearun.grc.nasa.gov/ web interface
3. **Batch Scripts**: Use `batch_run_cea.py` for batch processing
4. **Excel Import**: Use `export_to_excel.py` for Excel integration

---

## 🤝 Support

If you encounter issues:

1. **Check error messages** carefully
2. **Verify file paths** and permissions
3. **Review this README** for solutions
4. **Check documentation files** in workspace
5. **Test with single composition** before running all

### Useful Commands

```powershell
# Check Python environment
python --version
pip list

# Verify CEA executable
cd CEAexec-win1\CEAexec-win1
.\FCEA2.exe

# List generated files
dir inputs\*.inp
dir outputs\*.out

# View results
type results\isp_results.csv

# Clean outputs (start fresh)
del outputs\*.out
del results\*.csv
del figures\*.png
```

---

## 📄 License & Credits

- **Assignment**: AE 681, Indian Institute of Technology Bombay
- **CEA Program**: NASA Glenn Research Center
- **Student**: Roll Number 22B0023
- **Date**: November 2025

---

## 🎓 Final Notes

This project demonstrates:
- Automated CEA workflow for propellant analysis
- Data parsing and visualization with Python
- Professional technical report generation
- Systematic performance optimization methodology

**Remember**: Quality figures, complete data, and insightful analysis are key to a successful submission!

**Good luck with your assignment! 🚀**

---

*Last Updated: November 5, 2025*
