"""
Export tables to Excel file for easy copying to Word
"""
import pandas as pd

# Read the CSV
df = pd.read_csv('results/isp_results.csv')

# Create Excel writer
with pd.ExcelWriter('results/assignment_tables.xlsx', engine='openpyxl') as writer:
    
    # TABLE 1: Isp data
    table1_data = []
    for ox_pct in sorted(df['ox_pct'].unique()):
        row = {'Oxidizer %': ox_pct}
        for comp in ['comp1', 'comp2', 'comp3']:
            comp_data = df[(df['composition'] == comp) & (df['ox_pct'] == ox_pct)].iloc[0]
            comp_num = comp[-1]
            row[f'Comp-{comp_num} Frozen Isp (s)'] = round(comp_data['frozen_Isp_s'], 2)
            row[f'Comp-{comp_num} Equilibrium Isp (s)'] = round(comp_data['equilibrium_Isp_s'], 2)
            row[f'Comp-{comp_num} Average Isp (s)'] = round(comp_data['average_Isp_s'], 2)
        table1_data.append(row)
    
    table1_df = pd.DataFrame(table1_data)
    table1_df.to_excel(writer, sheet_name='Table 1 - Isp', index=False)
    
    # TABLE 2: Temperature
    table2_data = []
    for ox_pct in sorted(df['ox_pct'].unique()):
        row = {'Oxidizer %': ox_pct}
        for comp in ['comp1', 'comp2', 'comp3']:
            comp_data = df[(df['composition'] == comp) & (df['ox_pct'] == ox_pct)].iloc[0]
            comp_num = comp[-1]
            row[f'Composition-{comp_num} (K)'] = round(comp_data['flame_T_K'], 2)
        table2_data.append(row)
    
    table2_df = pd.DataFrame(table2_data)
    table2_df.to_excel(writer, sheet_name='Table 2 - Temperature', index=False)
    
    # TABLE 3: C*
    table3_data = []
    for ox_pct in sorted(df['ox_pct'].unique()):
        row = {'Oxidizer %': ox_pct}
        for comp in ['comp1', 'comp2', 'comp3']:
            comp_data = df[(df['composition'] == comp) & (df['ox_pct'] == ox_pct)].iloc[0]
            comp_num = comp[-1]
            row[f'Composition-{comp_num} (m/s)'] = round(comp_data['cstar_m_s'], 2)
        table3_data.append(row)
    
    table3_df = pd.DataFrame(table3_data)
    table3_df.to_excel(writer, sheet_name='Table 3 - Cstar', index=False)

print("✓ Excel file created: results/assignment_tables.xlsx")
print()
print("You can now:")
print("1. Open assignment_tables.xlsx")
print("2. Copy each table into your Word document")
print("3. Insert the 6 plots from figures/ folder")
print("4. Write your analysis")
print("5. Export as 22B0023.pdf")
