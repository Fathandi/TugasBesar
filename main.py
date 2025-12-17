#!/usr/bin/env python3
"""
NBA 2020 Data Analysis Pipeline - Main Entry Point.

This script runs the complete data analysis pipeline:
1. Data cleaning (replace missing values with 0)
2. Data analysis (4 categories)
3. Data visualization (charts)

Usage:
    python main.py
"""

import sys
import subprocess
from pathlib import Path


def run_script(script_name: str, description: str) -> bool:
    """
    Run a Python script and handle errors.
    
    Args:
        script_name: Name of the script to run
        description: Description of what the script does
        
    Returns:
        True if successful, False otherwise
    """
    print(f"\n{'='*70}")
    print(f"STEP: {description}")
    print(f"{'='*70}")
    
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            check=True,
            capture_output=False,
            text=True
        )
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] Failed to run {script_name}")
        print(f"Error: {e}")
        return False
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        return False


def main() -> None:
    """
    Main function to run the complete analysis pipeline.
    """
    print("="*70)
    print("NBA 2020 DATA ANALYSIS PIPELINE")
    print("Complete Clean Architecture Implementation")
    print("="*70)
    
    # Step 1: Data Cleaning
    if not run_script("cleaner.py", "Data Cleaning (Replace missing values with 0)"):
        print("\n[ABORT] Pipeline stopped due to cleaning error.")
        sys.exit(1)
    
    # Step 2: Data Analysis & Visualization
    if not run_script("analyzer.py", "Data Analysis & Visualization (4 Categories)"):
        print("\n[ABORT] Pipeline stopped due to analysis error.")
        sys.exit(1)
    
    # Success
    print("\n" + "="*70)
    print("[SUCCESS] COMPLETE PIPELINE FINISHED SUCCESSFULLY!")
    print("="*70)
    print("""
Results:
  - Cleaned data: finalData/3. NBA_2020.csv
  - Visualizations: output/*.png (8 charts total)

Next steps:
  - Review the generated charts in the 'output/' directory
  - Examine cleaned data in 'finalData/' directory
  - Modify analyzers for custom analysis if needed
    """)
    print("="*70)


if __name__ == "__main__":
    main()
