"""
Batch CEA Runner
Runs all .inp files through CEA FCEA2.exe
"""
import os
import subprocess
import shutil
from pathlib import Path

# Paths
CEA_DIR = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\CEAexec-win1\CEAexec-win1"
INPUTS_DIR = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\inputs"
OUTPUTS_DIR = r"C:\Users\yadav\OneDrive\Desktop\assignment-681\outputs"
CEA_EXE = os.path.join(CEA_DIR, "FCEA2.exe")

def run_cea_file(inp_file):
    """Run a single CEA input file"""
    basename = os.path.splitext(os.path.basename(inp_file))[0]
    
    # Copy input file to CEA directory (CEA expects files in its directory)
    cea_inp = os.path.join(CEA_DIR, f"{basename}.inp")
    shutil.copy2(inp_file, cea_inp)
    
    print(f"Processing: {basename}")
    
    try:
        # Run CEA - it expects just the filename without extension via stdin
        process = subprocess.Popen(
            [CEA_EXE],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=CEA_DIR,
            text=True
        )
        
        # Send filename (without .inp extension) to CEA
        stdout, stderr = process.communicate(input=f"{basename}\n", timeout=30)
        
        # Check if output file was created
        cea_out = os.path.join(CEA_DIR, f"{basename}.out")
        if os.path.exists(cea_out):
            # Copy output to our outputs directory
            final_out = os.path.join(OUTPUTS_DIR, f"{basename}.out")
            shutil.copy2(cea_out, final_out)
            print(f"  [OK] Success: {basename}.out")
            
            # Clean up CEA directory
            try:
                os.remove(cea_inp)
                os.remove(cea_out)
                plt_file = os.path.join(CEA_DIR, f"{basename}.plt")
                if os.path.exists(plt_file):
                    os.remove(plt_file)
            except:
                pass
            
            return True
        else:
            print(f"  [FAIL] Failed: No output file created")
            print(f"    stdout: {stdout[:200]}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"  [TIMEOUT] Timeout")
        process.kill()
        return False
    except Exception as e:
        print(f"  [ERROR] Error: {e}")
        return False

def main():
    print("=" * 60)
    print("CEA Batch Runner")
    print("=" * 60)
    print()
    
    # Get all input files
    inp_files = sorted([f for f in Path(INPUTS_DIR).glob("*.inp")])
    
    if not inp_files:
        print("No .inp files found in inputs/ directory!")
        return
    
    print(f"Found {len(inp_files)} input files")
    print()
    
    # Process each file
    success_count = 0
    for inp_file in inp_files:
        if run_cea_file(str(inp_file)):
            success_count += 1
        print()
    
    print("=" * 60)
    print(f"Completed: {success_count}/{len(inp_files)} successful")
    print("=" * 60)
    
    if success_count > 0:
        print()
        print("Next step: Run parsing and plotting")
        print("  python all_in_one.py --mode parse")

if __name__ == "__main__":
    main()
