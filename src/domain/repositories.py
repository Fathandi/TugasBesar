"""
Domain Repositories - Abstract interfaces for data access.

This module defines the repository interfaces following the Repository pattern.
"""

from abc import ABC, abstractmethod
from typing import List
import pandas as pd
from .entities import PlayerStats


class IPlayerStatsRepository(ABC):
    """
    Abstract repository interface for player statistics data access.
    """
    
    @abstractmethod
    def load_raw_data(self, filepath: str) -> pd.DataFrame:
        """
        Load raw data from CSV file.
        
        Args:
            filepath: Path to the CSV file
            
        Returns:
            DataFrame containing raw player statistics
        """
        pass
    
    @abstractmethod
    def save_cleaned_data(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Save cleaned data to CSV file.
        
        Args:
            data: Cleaned DataFrame
            filepath: Destination file path
        """
        pass
    
    @abstractmethod
    def get_all_players(self) -> pd.DataFrame:
        """
        Get all player statistics.
        
        Returns:
            DataFrame with all player statistics
        """
        pass
