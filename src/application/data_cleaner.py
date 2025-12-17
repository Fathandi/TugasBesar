"""
Application - Data Cleaning Service.

This module provides data cleaning functionality following clean architecture principles.
"""

import pandas as pd
from typing import List
from ..domain.repositories import IPlayerStatsRepository


class DataCleanerService:
    """
    Service for cleaning NBA player statistics data.
    
    This service handles data cleaning operations including:
    - Replacing missing values with 0
    - Data validation
    - Data normalization
    """
    
    def __init__(self, repository: IPlayerStatsRepository) -> None:
        """
        Initialize the data cleaner service.
        
        Args:
            repository: Repository interface for data access
        """
        self._repository: IPlayerStatsRepository = repository
    
    def clean_data(self, input_filepath: str, output_filepath: str) -> pd.DataFrame:
        """
        Clean the raw data by replacing missing values with 0.
        
        Args:
            input_filepath: Path to the raw CSV file
            output_filepath: Path to save the cleaned CSV file
            
        Returns:
            Cleaned DataFrame
        """
        # Load raw data
        raw_data = self._repository.load_raw_data(input_filepath)
        
        print(f"[INFO] Data loaded: {len(raw_data)} rows, {len(raw_data.columns)} columns")
        print(f"[INFO] Missing values before cleaning:")
        missing_counts = raw_data.isnull().sum()
        for col, count in missing_counts[missing_counts > 0].items():
            print(f"  - {col}: {count} missing values")
        
        # Clean data: replace NaN/empty values with 0
        cleaned_data = raw_data.fillna(0)
        
        # Save cleaned data
        self._repository.save_cleaned_data(cleaned_data, output_filepath)
        
        print(f"[SUCCESS] Data cleaned and saved to: {output_filepath}")
        print(f"[INFO] Missing values after cleaning: {cleaned_data.isnull().sum().sum()}")
        
        return cleaned_data
    
    def get_data_summary(self) -> pd.DataFrame:
        """
        Get statistical summary of the cleaned data.
        
        Returns:
            DataFrame with statistical summary
        """
        data = self._repository.get_all_players()
        return data.describe()