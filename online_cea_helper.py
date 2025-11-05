#!/usr/bin/env python3
"""
Online CEA Helper - Guide for using online CEA services
This script helps you prepare and organize files for online CEA processing
"""

import os
import shutil
from pathlib import Path

def create_online_batch_folders():
    """Create organized folders for online CEA batch processing"""
    
    # Create folders
    folders = {
        'online_batch_1': list(range(0, 15)),   # Files 1-15
        'online_batch_2': list(range(15, 30)),  # Files 16-30
        'online_batch_3': list(range(30, 45))   # Files 31-45
    }
    
    inputs_dir = Path('inputs')
    inp_files = sorted(inputs_dir.glob('*.inp'))
    
    print(f"Found {len(inp_files)} input files")
    print("\nCreating batch folders for easier online processing...\n")
    
    for folder_name, indices in folders.items():
        folder_path = Path(folder_name)
        folder_path.mkdir(exist_ok=True)
        
        batch_files = [inp_files[i] for i in indices if i < len(inp_files)]
        
        for inp_file in batch_files:
            dest = folder_path / inp_file.name
            shutil.copy2(inp_file, dest)
        
        print(f"✅ {folder_name}: {len(batch_files)} files")
        print(f"   Location: {folder_path.absolute()}")
    
    print("\n" + "="*60)
    print("ONLINE CEA PROCESSING INSTRUCTIONS")
    print("="*60)
    print("""
1. Open each batch folder (online_batch_1, online_batch_2, online_batch_3)
2. For each .inp file in the batch:
   a. Open an online CEA calculator
   b. Copy/paste the .inp file content OR upload it
   c. Run CEA
   d. Download/copy the output
   e. Save as .out file in 'outputs/' folder with same name
   
Example: comp1_NC_NG_10GAP_5pct.inp → comp1_NC_NG_10GAP_5pct.out

3. After processing all batches, run:
   python all_in_one.py --mode parse

ONLINE CEA TOOLS TO TRY:
- Search: "CEA calculator online"
- Search: "NASA CEA web interface"
- Ask your instructor for institutional access
- Try: http://cearun.grc.nasa.gov (if available)
""")

if __name__ == "__main__":
    create_online_batch_folders()
    print("\n✨ Batch folders created! Ready for online CEA processing.")
