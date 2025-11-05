"""
Generate formatted tables from CEA results for the assignment report
"""
import pandas as pd

# Read the CSV file
df = pd.read_csv('results/isp_results.csv')

# Round all numeric values to 2 decimal places for cleaner presentation
df_rounded = df.round(2)

print("=" * 100)
print("TABLE 1: Isp vs oxidizer % (for Frozen, Equilibrium, and Average Isp)")
print("=" * 100)
print()

# Create Table 1: Isp data
table1 = df.pivot_table(
    index='ox_pct',
    columns='composition',
    values=['frozen_Isp_s', 'equilibrium_Isp_s', 'average_Isp_s']
)

# Format the output
print("Oxidizer % | Comp-1 Frozen | Comp-1 Eq | Comp-1 Avg | Comp-2 Frozen | Comp-2 Eq | Comp-2 Avg | Comp-3 Frozen | Comp-3 Eq | Comp-3 Avg")
print("-" * 150)

for ox_pct in sorted(df['ox_pct'].unique()):
    comp1_data = df[(df['composition'] == 'comp1') & (df['ox_pct'] == ox_pct)].iloc[0]
    comp2_data = df[(df['composition'] == 'comp2') & (df['ox_pct'] == ox_pct)].iloc[0]
    comp3_data = df[(df['composition'] == 'comp3') & (df['ox_pct'] == ox_pct)].iloc[0]
    
    print(f"{ox_pct:6.0f}     | {comp1_data['frozen_Isp_s']:9.2f}     | {comp1_data['equilibrium_Isp_s']:9.2f} | {comp1_data['average_Isp_s']:10.2f} | "
          f"{comp2_data['frozen_Isp_s']:9.2f}     | {comp2_data['equilibrium_Isp_s']:9.2f} | {comp2_data['average_Isp_s']:10.2f} | "
          f"{comp3_data['frozen_Isp_s']:9.2f}     | {comp3_data['equilibrium_Isp_s']:9.2f} | {comp3_data['average_Isp_s']:10.2f}")

print()
print()
print("=" * 100)
print("TABLE 2: Adiabatic Flame Temperature (K) vs oxidizer %")
print("=" * 100)
print()

print("Oxidizer % | Composition-1 | Composition-2 | Composition-3")
print("-" * 65)

for ox_pct in sorted(df['ox_pct'].unique()):
    comp1_temp = df[(df['composition'] == 'comp1') & (df['ox_pct'] == ox_pct)]['flame_T_K'].iloc[0]
    comp2_temp = df[(df['composition'] == 'comp2') & (df['ox_pct'] == ox_pct)]['flame_T_K'].iloc[0]
    comp3_temp = df[(df['composition'] == 'comp3') & (df['ox_pct'] == ox_pct)]['flame_T_K'].iloc[0]
    
    print(f"{ox_pct:6.0f}     | {comp1_temp:10.2f}    | {comp2_temp:10.2f}    | {comp3_temp:10.2f}")

print()
print()
print("=" * 100)
print("TABLE 3: Characteristic Velocity (m/s) vs oxidizer %")
print("=" * 100)
print()

print("Oxidizer % | Composition-1 | Composition-2 | Composition-3")
print("-" * 65)

for ox_pct in sorted(df['ox_pct'].unique()):
    comp1_cstar = df[(df['composition'] == 'comp1') & (df['ox_pct'] == ox_pct)]['cstar_m_s'].iloc[0]
    comp2_cstar = df[(df['composition'] == 'comp2') & (df['ox_pct'] == ox_pct)]['cstar_m_s'].iloc[0]
    comp3_cstar = df[(df['composition'] == 'comp3') & (df['ox_pct'] == ox_pct)]['cstar_m_s'].iloc[0]
    
    print(f"{ox_pct:6.0f}     | {comp1_cstar:10.2f}    | {comp2_cstar:10.2f}    | {comp3_cstar:10.2f}")

print()
print()
print("=" * 100)
print("SUMMARY: Key Findings")
print("=" * 100)
print()

# Find maximum Isp values
max_isp = df.loc[df['average_Isp_s'].idxmax()]
print(f"HIGHEST Average Isp: {max_isp['average_Isp_s']:.2f} s")
print(f"  Composition: {max_isp['composition']}")
print(f"  Oxidizer %: {max_isp['ox_pct']:.0f}%")
print()

# Temperature range
print(f"Temperature Range: {df['flame_T_K'].min():.2f} K to {df['flame_T_K'].max():.2f} K")
print()

# C* range
print(f"Characteristic Velocity Range: {df['cstar_m_s'].min():.2f} m/s to {df['cstar_m_s'].max():.2f} m/s")
print()

print("=" * 100)
print("Your plots are ready in the 'figures/' folder:")
print("=" * 100)
print("  - Isp_comp1.png (Figure 1a)")
print("  - Isp_comp2.png (Figure 1b)")
print("  - Isp_comp3.png (Figure 1c)")
print("  - AverageIsp_all.png (Figure 2)")
print("  - FlameTemp_all.png (Figure 3)")
print("  - Cstar_all.png (Figure 4)")
print()
print("All figures are 200 DPI with proper formatting!")
print("=" * 100)
