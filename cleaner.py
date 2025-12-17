#!/usr/bin/env python3
"""
NBA 2020 Data Cleaner - Main Script.

This script cleans the raw NBA 2020 dataset by replacing missing values with 0.
Follows clean architecture principles with dependency injection.

Usage:
    python cleaner.py
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.infrastructure.data.csv_repository import CSVPlayerStatsRepository
from src.application.data_cleaner import DataCleanerService


def main() -> None:
    """
    Main function to execute data cleaning.
    """
    print("="*70)
    print("NBA 2020 DATA CLEANER")
    print("="*70)
    
    # Define file paths
    raw_data_path: str = "rawData/3. NBA_2020.csv"
    cleaned_data_path: str = "finalData/3. NBA_2020.csv"
    
    # Dependency injection: Create repository and service
    repository = CSVPlayerStatsRepository()
    cleaner_service = DataCleanerService(repository)
    
    # Clean the data
    try:
        cleaned_data = cleaner_service.clean_data(raw_data_path, cleaned_data_path)
        
        print("\n" + "="*70)
        print("DATA SUMMARY")
        print("="*70)
        summary = cleaner_service.get_data_summary()
        print(summary)
        
        print("\n" + "="*70)
        print("[SUCCESS] Data cleaning completed successfully!")
        print("="*70)
        
    except FileNotFoundError as e:
        print(f"\n[ERROR] File not found: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
