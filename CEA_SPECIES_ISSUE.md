# ⚠️ IMPORTANT: CEA Species Problem

## The Issue
CEA needs species (NC, NG, GAP, DEP, RDX) to be defined in its `thermo.lib` database.
These species are NOT in the standard CEA database.

## Solutions

### Option 1: Use CEA GUI to Add Custom Species (RECOMMENDED)
1. Open `CEAexec-win1\CEAexec-win1\CEAgui.jar` (Java GUI)
2. Go to "Species" menu → "Add Custom Species"
3. Add each species with:
   - **NC** (Nitrocellulose): C600H755N245O990, H=-766.5 kJ/mol
   - **NG** (Nitroglycerine): C3H5N3O9, H=-380.0 kJ/mol
   - **GAP** (Glycidyl Azide Polymer): C3H7N1O3, H=+441.7 kJ/mol
   - **DEP** (Diethyl Phthalate): C12H14O4, H=-681.6 kJ/mol
   - **RDX**: C3H6N6O6, H=-210.0 kJ/mol
4. Save the custom thermo.lib
5. Then run our script

### Option 2: Use Approximate Standard CEA Species
Use combinations of standard CEA species that approximate the chemical composition:
- **NC** → C(gr) + H2 + N2 + O2 (mixed stoichiometrically)
- **NG** → C3H5N3O9 (might be in database as NitroGlycerin)
- **GAP** → C3H7NO3 combination
- **DEP** → C12H14O4 combination
- **RDX** → RDX (might be in database)

### Option 3: Manually Edit thermo.lib (ADVANCED)
Add species definitions directly to `thermo.lib` file following NASA polynomial format.

### Option 4: Use RocketCEA Python Package (EASIEST!)
Instead of using FCEA2.exe directly, use the Python wrapper `rocketcea` which handles custom species better.

## Recommended Next Steps

1. **Check if species are in CEA database:**
   - Open thermo.lib in text editor
   - Search for "RDX", "NG", "Nitroglycerin", etc.

2. **If NOT found** → Use CEA GUI to add them OR use RocketCEA Python package

3. **For now** → I can create a script using approx species or help you set up RocketCEA

Would you like me to:
- A) Help check thermo.lib for available species?
- B) Create inputs with approximate standard CEA species?
- C) Set up RocketCEA Python package (easier)?
- D) Help you add custom species via CEA GUI?
