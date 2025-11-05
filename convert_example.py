"""
Example: How to convert your heat of formation values from cal/g to kJ/mol

Replace the cal/g values below with your actual data, then run:
    python convert_example.py

This will print the converted values that you can copy into all_in_one.py
"""

# Import from the main script
import sys
sys.path.insert(0, '.')
from all_in_one import cal_per_g_to_kJ_per_mol, MOLECULAR_WEIGHTS

# ============================================
# REPLACE THESE WITH YOUR ACTUAL VALUES (cal/g)
# ============================================
HEAT_OF_FORMATION_CAL_PER_G = {
    "NC":   -350.0,  # Replace with your value
    "NG":   -370.0,  # Replace with your value  
    "GAP":  -150.0,  # Replace with your value
    "DEP":  -250.0,  # Replace with your value
    "RDX":  -210.0,  # Replace with your value
}

# ============================================
# Conversion happens here
# ============================================
print("\n" + "="*60)
print("HEAT OF FORMATION CONVERSION: cal/g → kJ/mol")
print("="*60 + "\n")

print(f"{'Species':<8} {'cal/g':<12} {'MW (g/mol)':<15} {'kJ/mol':<12}")
print("-" * 60)

converted_values = {}
for species, cal_g in HEAT_OF_FORMATION_CAL_PER_G.items():
    if species in MOLECULAR_WEIGHTS:
        mw = MOLECULAR_WEIGHTS[species]
        kJ_mol = cal_per_g_to_kJ_per_mol(cal_g, mw)
        converted_values[species] = kJ_mol
        print(f"{species:<8} {cal_g:<12.2f} {mw:<15.2f} {kJ_mol:<12.2f}")
    else:
        print(f"{species:<8} {cal_g:<12.2f} {'NOT FOUND':<15} {'N/A':<12}")

print("\n" + "="*60)
print("Copy these values into the SPECIES dict in all_in_one.py:")
print("="*60 + "\n")

print('SPECIES = {')
for species, kJ_mol in converted_values.items():
    formula = {
        "NC": "C6H7N3O11",
        "NG": "C3H5N3O9",
        "GAP": "C6H9N3O4",
        "DEP": "C12H14O4",
        "RDX": "C3H6N6O6"
    }.get(species, "UNKNOWN")
    print(f'    "{species}":   ("{formula}", {kJ_mol:.2f}),')
print('    ...')
print('}')
print()
