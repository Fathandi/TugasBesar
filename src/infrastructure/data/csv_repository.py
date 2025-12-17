"""
Infrastructure - CSV Data Repository Implementation.

This module implements the repository interface for CSV file operations.
"""

import pandas as pd
from typing import List
from ...domain.repositories import IPlayerStatsRepository
from ...domain.entities import PlayerStats


class CSVPlayerStatsRepository(IPlayerStatsRepository):
    """
    Concrete implementation of IPlayerStatsRepository for CSV files.
    """
    
    def __init__(self) -> None:
        """
        Initialize the CSV repository.
        """
        self._data: pd.DataFrame = pd.DataFrame()
    
    def load_raw_data(self, filepath: str) -> pd.DataFrame:
        """
        Load raw data from CSV file.
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            DataFrame containing raw player statistics
        """
        self._data = pd.read_csv(filepath)
        return self._data.copy()
    
    def save_cleaned_data(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Save cleaned data to CSV file.
        
        Args:
            data: Cleaned DataFrame
            filepath: Destination file path
        """
        data.to_csv(filepath, index=False)
        self._data = data.copy()
    
    def get_all_players(self) -> pd.DataFrame:
        """
        Get all player statistics.
        
        Returns:
            DataFrame with all player statistics
        """
        return self._data.copy()
