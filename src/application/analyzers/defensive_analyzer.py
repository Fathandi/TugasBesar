"""
Application - Defensive Statistics Analyzer.

Analyzes player rebounding and defensive statistics.
"""

import pandas as pd
from typing import Dict, Any
from ...domain.analyzers import IStatisticsAnalyzer


class DefensiveAnalyzer(IStatisticsAnalyzer):
    """
    Analyzer for defensive and rebounding statistics:
    - TRB (Total rebounds per game)
    - ORB (Offensive rebounds)
    - DRB (Defensive rebounds)
    - BLK (Blocks per game)
    - STL (Steals per game)
    """
    
    def __init__(self) -> None:
        """
        Initialize the defensive analyzer.
        """
        self._category_name: str = "Defensive Statistics (Rebounding & Defense)"
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze defensive statistics.
        
        Args:
            data: DataFrame containing player statistics
            
        Returns:
            Dictionary containing:
            - top_rebounders: Top 10 players by total rebounds
            - defensive_leaders: Top defenders by BLK and STL
            - centers_defense: Defensive stats for center position
            - rebound_breakdown: ORB vs DRB comparison
        """
        # Top 10 rebounders
        top_rebounders = data.nlargest(10, 'TRB')[['Player', 'Pos', 'TRB', 'ORB', 'DRB']].copy()
        
        # Top defensive players (combined BLK + STL)
        data_copy = data.copy()
        data_copy['DEF_SCORE'] = data_copy['BLK'] + data_copy['STL']
        defensive_leaders = data_copy.nlargest(10, 'DEF_SCORE')[['Player', 'Pos', 'BLK', 'STL', 'TRB']].copy()
        
        # Centers defensive stats (top 5 centers)
        centers = data[data['Pos'].str.contains('C', na=False)].copy()
        centers_defense = centers.nlargest(5, 'BLK')[['Player', 'TRB', 'BLK', 'STL']].copy()
        
        # Rebound breakdown (ORB vs DRB for top rebounders)
        rebound_breakdown = data.nlargest(10, 'TRB')[['Player', 'ORB', 'DRB', 'TRB']].copy()
        
        return {
            'top_rebounders': top_rebounders,
            'defensive_leaders': defensive_leaders,
            'centers_defense': centers_defense,
            'rebound_breakdown': rebound_breakdown,
        }
    
    def get_category_name(self) -> str:
        """
        Get the name of the analysis category.
        
        Returns:
            Category name
        """
        return self._category_name