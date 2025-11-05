#!/usr/bin/env python3
"""
all_in_one_22B0047.py
All-in-one helper for AE681 assignment (Roll 22B0047).

Modified for compositions:
1. ADN/HTPB/12B
2. ADN/HTPB/12B/5Alane
3. ADN/HTPB/12B/5RDX

What this script does:
1. Defines species (default table included) -> you can replace formulas/enthalpies.
2. Generates CEA .inp files for each composition and oxidizer % sweep.
3. If a CEA binary is available, it can call it to create .out files automatically.
   Otherwise, place .out files (CEA outputs) into outputs/ yourself and the parser will read them.
4. Parses .out files for Frozen/Equilibrium Isp, adiabatic flame temperature, and c*.
5. Saves results to results/isp_results_22B0047.csv and generates plots in figures/ (200 dpi).

How to use:
- Edit the SPECIES dict below if you want exact formulas/enthalpies for 12B.
- If you have a local CEA executable, set CEA_CMD to its path (e.g., "cea" or "C:\\cea\\cea.exe").
- Run: python all_in_one_22B0047.py
- If you don't have CEA binary: run gen only, then run CEA externally, drop .out files in outputs/, then run parse+plot mode:
    python all_in_one_22B0047.py --mode gen
    (run CEA externally)
    python all_in_one_22B0047.py --mode parse
- Or run everything: python all_in_one_22B0047.py --mode all

Notes:
- The default oxidizer sweep is 5% -> 75% in steps of 5%.
- Average Isp = (Frozen + Equilibrium)/2 (default).
- This script attempts to handle common CEA output formats; if your .out differs, paste a snippet and I'll adapt regexes.
"""

import os
import argparse
import subprocess
import re
import csv
from glob import glob
from math import isfinite
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# USER CONFIGURATION
# ----------------------------

# Project layout (script assumes you run from scripts-level or project root)
ROOT = os.path.abspath(".")
INPUTS_DIR = os.path.join(ROOT, "inputs_22B0047")
OUTPUTS_DIR = os.path.join(ROOT, "outputs_22B0047")
RESULTS_DIR = os.path.join(ROOT, "results_22B0047")
FIGURES_DIR = os.path.join(ROOT, "figures_22B0047")

os.makedirs(INPUTS_DIR, exist_ok=True)
os.makedirs(OUTPUTS_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(FIGURES_DIR, exist_ok=True)

# CEA executable command (set to actual path if you have it), or leave None to skip auto-run
# Example: CEA_CMD = r"C:\cea\cea.exe" or "cea" if on PATH
CEA_CMD = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1\FCEA2.exe"  # <-- CEA executable path

# Operating conditions from assignment
CHAMBER_PRESSURE_PA = int(7e6)  # 7 MPa
NOZZLE_AREA_RATIO = 10
EXIT_PRESSURE_BAR = 1.0  # 1 bar (for info)

# Sweep settings (default 5% -> 75% step 5)
OX_MIN = 5
OX_MAX = 75
OX_STEP = 5

# Average Isp definition: arithmetic mean of Frozen and Equilibrium Isp
def average_isp(frozen, eq):
    if frozen is None and eq is None:
        return None
    if frozen is None:
        return eq
    if eq is None:
        return frozen
    return 0.5 * (frozen + eq)

# Compositions assigned to roll 22B0047 (mass %):
# The entries are dicts of fixed additives; oxidizer % will be varied; fuel (HTPB) is the remainder to 100%
COMPOSITIONS = {
    "comp1_ADN_HTPB_12B": {"fixed": {"12B": 12}},                     # ADN/HTPB/12B (12% boron)
    "comp2_ADN_HTPB_12B_5Alane": {"fixed": {"12B": 12, "Alane": 5}},  # ADN/HTPB/12B/5Alane
    "comp3_ADN_HTPB_12B_5RDX": {"fixed": {"12B": 12, "RDX": 5}}       # ADN/HTPB/12B/5RDX
}

# Molecular weights (g/mol) for each species
MOLECULAR_WEIGHTS = {
    "ADN":   124.06,   # NH4N(NO2)2 - ammonium dinitramide
    "HTPB":  168.24,   # C10H16O2 - HTPB (repeat unit)
    "12B":   10.81,    # B - boron (atomic)
    "Alane": 30.01,    # AlH3 - alane
    "RDX":   222.12,   # C3H6N6O6 - RDX
    "NC":    297.14,   # C6H7N3O11 - nitrocellulose (for reference)
    "NG":    227.09,   # C3H5N3O9 - nitroglycerine (for reference)
    "GAP":   187.15,   # C6H9N3O4 - glycidyl azide polymer (for reference)
    "DEP":   222.24,   # C12H14O4 - diethyl phthalate (for reference)
    "AP":    117.49,   # NH4ClO4 - ammonium perchlorate (for reference)
}

def cal_per_g_to_kJ_per_mol(cal_per_g, molecular_weight_g_per_mol):
    """
    Convert heat of formation from cal/g to kJ/mol
    
    Args:
        cal_per_g: Heat of formation in cal/g
        molecular_weight_g_per_mol: Molecular weight in g/mol
    
    Returns:
        Heat of formation in kJ/mol
    
    Example:
        If you have NG with heat of formation = -370 cal/g:
        >>> cal_per_g_to_kJ_per_mol(-370, MOLECULAR_WEIGHTS["NG"])
        -351.68 kJ/mol
    """
    # 1 cal = 4.184 J = 0.004184 kJ
    kJ_per_g = cal_per_g * 0.004184
    kJ_per_mol = kJ_per_g * molecular_weight_g_per_mol
    return kJ_per_mol

# Default species table. Replace formulas/enthalpies with your authoritative values.
# species_token: (chemical_formula, enthalpy_kJ_per_mol)
# Note: ADN, HTPB, 12B values are converted from cal/g to kJ/mol
SPECIES = {
    # Main propellant components for 22B0047 (converted from cal/g using molecular weights):
    "ADN":   ("N2H4N2O4", cal_per_g_to_kJ_per_mol(-148, MOLECULAR_WEIGHTS["ADN"])),   # Ammonium dinitramide
    "HTPB":  ("C10H16O2", cal_per_g_to_kJ_per_mol(123, MOLECULAR_WEIGHTS["HTPB"])),  # HTPB binder
    "12B":   ("B1", cal_per_g_to_kJ_per_mol(564, MOLECULAR_WEIGHTS["12B"])),          # Boron (12% additive)
    
    # These values are kept as-is (already in kJ/mol or placeholder values):
    "Alane": ("AlH3", -92),         # Alane - keep as-is
    "RDX":   ("C3H6N6O6", 83.8),      # RDX energetic additive - keep as-is
    
}


# Tokens used for CEA species naming. Adjust if your CEA thermo uses different tokens.
OX_TOKEN = "ADN"      # Changed from "NG" to "ADN"
FUEL_TOKEN = "HTPB"   # Changed from "NC" to "HTPB"

# Template for .inp file - CEA format
# Using "name" keyword for custom species with chemical formula and enthalpy
CEA_TEMPLATE = """problem case={case_name},
    rocket equilibrium frozen nfz=2
  p,bar={p_bar},
  supar={ae},
react
  name={fuel_name} C {fuel_C} H {fuel_H} N {fuel_N} O {fuel_O} wt%={fuel_pct} h,kj/mol={fuel_h} t,k=298.15
  name={ox_name} C {ox_C} H {ox_H} N {ox_N} O {ox_O} wt%={ox_pct} h,kj/mol={ox_h} t,k=298.15{add_lines}
output siunits
end
"""

# ----------------------------
# Helper functions
# ----------------------------

def parse_formula(formula_str):
    """Parse chemical formula to extract C, H, N, O, B, Al counts"""
    import re
    counts = {'C': 0, 'H': 0, 'N': 0, 'O': 0, 'B': 0, 'Al': 0}
    
    # Find all element-number pairs
    # Handle both single letters (C, H, N, O, B) and two-letter symbols (Al)
    pattern = r'([A-Z][a-z]?)(\d*\.?\d*)'
    matches = re.findall(pattern, formula_str)
    
    for element, count in matches:
        if element in counts:
            counts[element] = float(count) if count else 1
        elif element in ['C', 'H', 'N', 'O', 'B']:
            counts[element] = float(count) if count else 1
    
    return counts

def make_add_lines(fixed_dict):
    """Create additional reactant lines for CEA input"""
    lines = ""
    for name, pct in fixed_dict.items():
        formula, enthalpy = SPECIES.get(name, (name, 0))
        counts = parse_formula(formula)
        
        # Build the reactant line with all elements present
        elements = []
        if counts['C'] > 0:
            elements.append(f"C {counts['C']}")
        if counts['H'] > 0:
            elements.append(f"H {counts['H']}")
        if counts['N'] > 0:
            elements.append(f"N {counts['N']}")
        if counts['O'] > 0:
            elements.append(f"O {counts['O']}")
        if counts['B'] > 0:
            elements.append(f"B {counts['B']}")
        if counts['Al'] > 0:
            elements.append(f"Al {counts['Al']}")
        
        element_str = " ".join(elements)
        lines += f"\n  name={name} {element_str} wt%={pct} h,kj/mol={enthalpy} t,k=298.15"
    return lines

def generate_inp_files(ox_values=None):
    """Generates CEA .inp files for all compositions and oxidizer values."""
    if ox_values is None:
        ox_values = list(range(OX_MIN, OX_MAX + 1, OX_STEP))
    print("[gen] Generating .inp files for oxidizer sweep:", ox_values)
    created = []
    for comp_label, info in COMPOSITIONS.items():
        fixed = info.get("fixed", {})
        sum_fixed = sum(fixed.values())
        for ox in ox_values:
            fuel_pct = 100.0 - ox - sum_fixed
            if fuel_pct <= 0:
                print(f"[gen] Skipping {comp_label} at ox={ox}% (fuel <= 0: {fuel_pct})")
                continue
            add_lines = make_add_lines(fixed)
            case_name = f"{comp_label}_{ox}pct"
            
            # Get fuel and oxidizer data
            fuel_formula, fuel_h = SPECIES[FUEL_TOKEN]
            ox_formula, ox_h = SPECIES[OX_TOKEN]
            fuel_counts = parse_formula(fuel_formula)
            ox_counts = parse_formula(ox_formula)
            
            inp_text = CEA_TEMPLATE.format(
                case_name=case_name,
                ox=ox,
                ox_name=OX_TOKEN,
                ox_pct=ox,
                ox_C=ox_counts['C'], ox_H=ox_counts['H'], ox_N=ox_counts['N'], ox_O=ox_counts['O'],
                ox_h=ox_h,
                fuel_name=FUEL_TOKEN,
                fuel_pct=round(fuel_pct, 6),
                fuel_C=fuel_counts['C'], fuel_H=fuel_counts['H'], fuel_N=fuel_counts['N'], fuel_O=fuel_counts['O'],
                fuel_h=fuel_h,
                add_lines=add_lines,
                p_bar=CHAMBER_PRESSURE_PA / 1e5,  # Convert Pa to bar
                ae=NOZZLE_AREA_RATIO
            )
            fname = os.path.join(INPUTS_DIR, f"{case_name}.inp")
            with open(fname, "w") as f:
                f.write(inp_text)
            created.append(fname)
    print(f"[gen] Created {len(created)} .inp files in {INPUTS_DIR}")
    return created

# Regex parsing helpers (try to be liberal; adapt if your CEA output is different)
RE_FROZEN_ISP = re.compile(r"Frozen\s+Isp.*?([0-9]+\.?[0-9]*)", re.I)
RE_EQ_ISP = re.compile(r"Equilibrium\s+Isp.*?([0-9]+\.?[0-9]*)", re.I)
RE_ISP_ANY = re.compile(r"Isp\s*\(s\)\s*=\s*([0-9]+\.?[0-9]*)", re.I)
RE_ISP_ALT = re.compile(r"Isp\s*=\s*([0-9]+\.?[0-9]*)\s*s", re.I)
RE_TEMP = re.compile(r"Flame\s+Temperature\s*\(?K\)?\s*[:=]?\s*([0-9]+\.?[0-9]*)", re.I)
RE_TEMP_ALT = re.compile(r"Total\s+Temperature\s*\(?K\)?\s*[:=]?\s*([0-9]+\.?[0-9]*)", re.I)
RE_CSTAR = re.compile(r"Characteristic\s+Velocity.*?([0-9]+\.?[0-9]*)", re.I)
RE_CSTAR_ALT = re.compile(r"c\*\s*=\s*([0-9]+\.?[0-9]*)", re.I)

def parse_cea_output_text(txt):
    """Parse Frozen Isp, Equilibrium Isp, flame temp (K), and c* from CEA output text (SI units, M/SEC format)."""
    frozen = None
    eq = None
    tempK = None
    cstar = None
    
    # Split into lines for easier parsing
    lines = txt.split('\n')
    
    # Find EQUILIBRIUM section
    in_eq_section = False
    in_frozen_section = False
    
    for i, line in enumerate(lines):
        # Detect equilibrium performance section
        if 'THEORETICAL ROCKET PERFORMANCE ASSUMING EQUILIBRIUM' in line:
            in_eq_section = True
            in_frozen_section = False
        # Detect frozen performance section
        elif 'THEORETICAL ROCKET PERFORMANCE ASSUMING FROZEN' in line:
            in_eq_section = False
            in_frozen_section = True
        
        # Parse chamber temperature (first value after "T, K")
        if 'T, K' in line and tempK is None:
            # Extract the first numeric value after "T, K"
            parts = line.split()
            for j, part in enumerate(parts):
                if part in ['T,', 'K'] and j + 1 < len(parts):
                    try:
                        tempK = float(parts[j + 1])
                        break
                    except:
                        pass
        
        # Parse Isp, M/SEC (third column value = exit conditions)
        if 'Isp, M/SEC' in line:
            parts = line.split()
            # The line format is: "Isp, M/SEC   value1   value2   value3"
            # We want the 3rd value (exit, index -1)
            try:
                isp_value = float(parts[-1])
                if in_eq_section and eq is None:
                    eq = isp_value / 9.81  # Convert m/s to seconds (divide by g)
                elif in_frozen_section and frozen is None:
                    frozen = isp_value / 9.81  # Convert m/s to seconds
            except:
                pass
        
        # Parse CSTAR, M/SEC
        if 'CSTAR, M/SEC' in line:
            parts = line.split()
            try:
                # CSTAR value is typically after "M/SEC"
                cstar_value = float(parts[-1])
                if cstar is None:
                    cstar = cstar_value  # Already in m/s
            except:
                pass
    
    return frozen, eq, tempK, cstar

def run_cea_on_inp(inp_path):
    """If CEA_CMD set, run CEA on inp_path and capture stdout to outputs/<basename>.out.
       Returns path to out file (existing or created) or None if not found/created.
    """
    if CEA_CMD is None:
        # No auto-run capability
        print("[run] CEA_CMD not set; skipping auto-run. Expect outputs/<case>.out to exist.")
        out_expected = os.path.join(OUTPUTS_DIR, os.path.splitext(os.path.basename(inp_path))[0] + ".out")
        if os.path.exists(out_expected):
            return out_expected
        return None

    out_name = os.path.splitext(os.path.basename(inp_path))[0] + ".out"
    out_path = os.path.join(OUTPUTS_DIR, out_name)
    try:
        print(f"[run] Running: {CEA_CMD} {inp_path} -> {out_path}")
        with open(out_path, "w") as fout:
            subprocess.run([CEA_CMD, inp_path], stdout=fout, stderr=subprocess.STDOUT, check=True, timeout=300)
        print("[run] Created:", out_path)
        return out_path
    except subprocess.CalledProcessError as e:
        print("[run] CEA returned error:", e)
        if os.path.exists(out_path):
            return out_path
        return None
    except Exception as e:
        print("[run] Could not run CEA:", e)
        return None

def run_all_and_parse():
    """For each .inp in inputs/, try to run CEA (if CEA_CMD set) and parse outputs/ for results."""
    inp_files = sorted(glob(os.path.join(INPUTS_DIR, "*.inp")))
    if not inp_files:
        print("[run_all] No .inp files found in", INPUTS_DIR)
        return

    rows = []
    for inp in inp_files:
        base = os.path.splitext(os.path.basename(inp))[0]
        out_path = run_cea_on_inp(inp)
        if out_path is None:
            # try to find an existing out with same base name
            candidate = os.path.join(OUTPUTS_DIR, base + ".out")
            if os.path.exists(candidate):
                out_path = candidate

        if out_path is None:
            print(f"[run_all] No output found for {inp} -- skipping parse. (Place {base}.out in {OUTPUTS_DIR})")
            continue

        try:
            txt = open(out_path, "r", errors="ignore").read()
        except Exception as e:
            print("[run_all] Could not read", out_path, ":", e)
            continue

        frozen, eq, tempK, cstar = parse_cea_output_text(txt)

        # Extract composition label and oxidizer % from filename
        parts = base.split("_")
        # For comp1_ADN_HTPB_12B_10pct, we want "comp1"
        comp_label = parts[0]
        ox_pct = None
        for p in parts:
            if p.endswith("pct"):
                try:
                    ox_pct = float(p.replace("pct", ""))
                except:
                    ox_pct = None

        avg = average_isp(frozen, eq)
        rows.append({
            "composition": comp_label,
            "ox_pct": ox_pct,
            "frozen_Isp_s": frozen,
            "equilibrium_Isp_s": eq,
            "average_Isp_s": avg,
            "flame_T_K": tempK,
            "cstar_m_s": cstar,
            "inp_file": inp,
            "out_file": out_path
        })

    # write CSV
    csv_path = os.path.join(RESULTS_DIR, "isp_results_22B0047.csv")
    if rows:
        rows_sorted = sorted(rows, key=lambda r: (r["composition"], r["ox_pct"] if r["ox_pct"] is not None else 0))
        with open(csv_path, "w", newline="") as cf:
            fieldnames = ["composition", "ox_pct", "frozen_Isp_s", "equilibrium_Isp_s", "average_Isp_s", "flame_T_K", "cstar_m_s", "inp_file", "out_file"]
            writer = csv.DictWriter(cf, fieldnames=fieldnames)
            writer.writeheader()
            for r in rows_sorted:
                writer.writerow(r)
        print("[run_all] Wrote results CSV to", csv_path)
    else:
        print("[run_all] No parsed rows to write.")

    return os.path.join(RESULTS_DIR, "isp_results_22B0047.csv")

def parse_only_from_outputs():
    """Parse all .out files in outputs/ (use this if you ran CEA externally)."""
    out_files = sorted(glob(os.path.join(OUTPUTS_DIR, "*.out")))
    rows = []
    for outp in out_files:
        base = os.path.splitext(os.path.basename(outp))[0]
        try:
            txt = open(outp, "r", errors="ignore").read()
        except:
            continue
        frozen, eq, tempK, cstar = parse_cea_output_text(txt)
        parts = base.split("_")
        comp_label = parts[0]
        ox_pct = None
        for p in parts:
            if p.endswith("pct"):
                try:
                    ox_pct = float(p.replace("pct", ""))
                except:
                    ox_pct = None
        avg = average_isp(frozen, eq)
        rows.append({
            "composition": comp_label,
            "ox_pct": ox_pct,
            "frozen_Isp_s": frozen,
            "equilibrium_Isp_s": eq,
            "average_Isp_s": avg,
            "flame_T_K": tempK,
            "cstar_m_s": cstar,
            "inp_file": os.path.join(INPUTS_DIR, base + ".inp"),
            "out_file": outp
        })
    csv_path = os.path.join(RESULTS_DIR, "isp_results_22B0047.csv")
    if rows:
        rows_sorted = sorted(rows, key=lambda r: (r["composition"], r["ox_pct"] if r["ox_pct"] is not None else 0))
        with open(csv_path, "w", newline="") as cf:
            fieldnames = ["composition", "ox_pct", "frozen_Isp_s", "equilibrium_Isp_s", "average_Isp_s", "flame_T_K", "cstar_m_s", "inp_file", "out_file"]
            writer = csv.DictWriter(cf, fieldnames=fieldnames)
            writer.writeheader()
            for r in rows_sorted:
                writer.writerow(r)
        print("[parse] Wrote results CSV to", csv_path)
        return csv_path
    else:
        print("[parse] No .out files parsed.")
        return None

# ----------------------------
# Plotting
# ----------------------------
def plot_results(csv_path):
    if csv_path is None or not os.path.exists(csv_path):
        print("[plot] CSV path not found:", csv_path)
        return
    df = pd.read_csv(csv_path)
    # ensure numeric
    df['ox_pct'] = pd.to_numeric(df['ox_pct'], errors='coerce')
    df = df.sort_values(['composition','ox_pct'])
    comps = df['composition'].unique()
    plt.rcParams.update({'font.size': 12})

    # Figures 1a,1b,1c: for each composition, plot frozen/equilibrium/average Isp vs oxidizer %
    for comp in comps:
        sub = df[df['composition'] == comp]
        if sub.empty:
            continue
        fig, ax = plt.subplots(figsize=(8,5), dpi=200)
        ax.plot(sub['ox_pct'], sub['frozen_Isp_s'], marker='o', linestyle=':', label='Frozen Isp')
        ax.plot(sub['ox_pct'], sub['equilibrium_Isp_s'], marker='s', linestyle=':', label='Equilibrium Isp')
        ax.plot(sub['ox_pct'], sub['average_Isp_s'], marker='^', linestyle=':', label='Average Isp')
        ax.set_xlabel('Oxidizer % (mass)')
        ax.set_ylabel('Isp (s)')
        ax.set_title(f'Isp vs Oxidizer % — {comp}')
        ax.grid(which='major', linestyle='--', linewidth=0.5)
        ax.set_xticks(sub['ox_pct'].unique())
        ax.legend()
        fig.tight_layout()
        outf = os.path.join(FIGURES_DIR, f"Isp_{comp}.png")
        fig.savefig(outf)
        plt.close(fig)
        print("[plot] Saved", outf)

    # Figure 2: Average Isp vs oxidizer % for all compositions
    fig, ax = plt.subplots(figsize=(9,5), dpi=200)
    for comp in comps:
        sub = df[df['composition'] == comp]
        if sub.empty:
            continue
        ax.plot(sub['ox_pct'], sub['average_Isp_s'], marker='o', linestyle=':', label=comp)
    ax.set_xlabel('Oxidizer % (mass)')
    ax.set_ylabel('Average Isp (s)')
    ax.set_title('Average Isp vs Oxidizer % (All compositions) - Roll 22B0047')
    ax.grid(which='major', linestyle='--', linewidth=0.5)
    ax.legend()
    fig.tight_layout()
    outf = os.path.join(FIGURES_DIR, "AverageIsp_all_22B0047.png")
    fig.savefig(outf)
    plt.close(fig)
    print("[plot] Saved", outf)

    # Figure 3: Adiabatic flame temperature vs oxidizer %
    fig, ax = plt.subplots(figsize=(9,5), dpi=200)
    for comp in comps:
        sub = df[df['composition'] == comp]
        if sub.empty:
            continue
        ax.plot(sub['ox_pct'], sub['flame_T_K'], marker='o', linestyle=':', label=comp)
    ax.set_xlabel('Oxidizer % (mass)')
    ax.set_ylabel('Adiabatic Flame Temp (K)')
    ax.set_title('Adiabatic Flame Temperature vs Oxidizer % (All compositions) - Roll 22B0047')
    ax.grid(which='major', linestyle='--', linewidth=0.5)
    ax.legend()
    fig.tight_layout()
    outf = os.path.join(FIGURES_DIR, "FlameTemp_all_22B0047.png")
    fig.savefig(outf)
    plt.close(fig)
    print("[plot] Saved", outf)

    # Figure 4: Characteristic velocity vs oxidizer %
    fig, ax = plt.subplots(figsize=(9,5), dpi=200)
    for comp in comps:
        sub = df[df['composition'] == comp]
        if sub.empty:
            continue
        ax.plot(sub['ox_pct'], sub['cstar_m_s'], marker='o', linestyle=':', label=comp)
    ax.set_xlabel('Oxidizer % (mass)')
    ax.set_ylabel('Characteristic velocity (m/s)')
    ax.set_title('Characteristic Velocity vs Oxidizer % (All compositions) - Roll 22B0047')
    ax.grid(which='major', linestyle='--', linewidth=0.5)
    ax.legend()
    fig.tight_layout()
    outf = os.path.join(FIGURES_DIR, "Cstar_all_22B0047.png")
    fig.savefig(outf)
    plt.close(fig)
    print("[plot] Saved", outf)

# ----------------------------
# CLI and main
# ----------------------------
def main():
    parser = argparse.ArgumentParser(description="AE681 helper script for Roll 22B0047: generate .inp, run/parse CEA, and plot results.")
    parser.add_argument("--mode", choices=["gen", "run", "parse", "plot", "all"], default="all",
                        help="Mode: gen (generate inp), run (run cea and parse), parse (parse outputs only), plot (plot from CSV), all (gen->run->parse->plot)")
    parser.add_argument("--oxmin", type=int, default=OX_MIN, help="minimum oxidizer %")
    parser.add_argument("--oxmax", type=int, default=OX_MAX, help="maximum oxidizer %")
    parser.add_argument("--oxstep", type=int, default=OX_STEP, help="oxidizer step %")
    args = parser.parse_args()

    ox_vals = list(range(args.oxmin, args.oxmax + 1, args.oxstep))

    if args.mode in ("gen", "all"):
        generate_inp_files(ox_values=ox_vals)

    csv_path = os.path.join(RESULTS_DIR, "isp_results_22B0047.csv")
    if args.mode in ("run", "all"):
        csv_path = run_all_and_parse()

    if args.mode in ("parse",):
        csv_path = parse_only_from_outputs()

    if args.mode in ("plot", "all"):
        # If CSV from parse/run step exists, use it, else try default csv_path
        if not os.path.exists(csv_path):
            # try parse-only
            csv_guess = os.path.join(RESULTS_DIR, "isp_results_22B0047.csv")
            if os.path.exists(csv_guess):
                csv_path = csv_guess
            else:
                print("[main] No CSV found to plot. Run parse first.")
                return
        plot_results(csv_path)

if __name__ == "__main__":
    main()
