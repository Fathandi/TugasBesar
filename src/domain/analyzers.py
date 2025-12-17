"""
Domain Analyzers - Abstract interfaces for data analysis.

This module defines the analyzer interfaces for different statistical categories.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any
import pandas as pd


class IStatisticsAnalyzer(ABC):
    """
    Abstract interface for statistical analyzers.
    """
    
    @abstractmethod
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Perform statistical analysis on the data.
        
        Args:
            data: DataFrame containing player statistics
            
        Returns:
            Dictionary containing analysis results
        """
        pass
    
    @abstractmethod
    def get_category_name(self) -> str:
        """
        Get the name of the analysis category.
        
        Returns:
            Category name
        """
        pass
