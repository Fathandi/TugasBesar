"""
Application - Offensive Statistics Analyzer.

Analyzes player scoring and offensive efficiency statistics.
"""

import pandas as pd
from typing import Dict, Any
from ...domain.analyzers import IStatisticsAnalyzer


class OffensiveAnalyzer(IStatisticsAnalyzer):
    """
    Analyzer for offensive statistics:
    - PTS (Points per game)
    - FG% (Field goal percentage)
    - 3P% (3-point percentage)
    - FT% (Free throw percentage)
    - eFG% (Effective field goal percentage)
    """
    
    def __init__(self) -> None:
        """
        Initialize the offensive analyzer.
        """
        self._category_name: str = "Offensive Statistics (Scoring & Efficiency)"
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze offensive statistics.
        
        Args:
            data: DataFrame containing player statistics
            
        Returns:
            Dictionary containing:
            - top_scorers: Top 10 players by points
            - pts_vs_efg: Data for scatter plot (PTS vs eFG%)
            - efficiency_leaders: Top 10 players by eFG%
            - shooting_stats: Average shooting percentages
        """
        # Top 10 scorers
        top_scorers = data.nlargest(10, 'PTS')[['Player', 'Pos', 'PTS', 'FG%', 'eFG%']].copy()
        
        # PTS vs eFG% relationship (filter players with min 10 MPG)
        qualified_players = data[data['MP'] >= 10.0].copy()
        pts_vs_efg = qualified_players[['Player', 'PTS', 'eFG%', 'MP']].copy()
        
        # Top 10 efficiency leaders (min 10 MPG)
        efficiency_leaders = qualified_players.nlargest(10, 'eFG%')[['Player', 'Pos', 'eFG%', 'FG%', 'PTS']].copy()
        
        # Average shooting statistics
        shooting_stats = {
            'avg_fg_pct': data['FG%'].mean(),
            'avg_3p_pct': data['3P%'].mean(),
            'avg_ft_pct': data['FT%'].mean(),
            'avg_efg_pct': data['eFG%'].mean(),
        }
        
        return {
            'top_scorers': top_scorers,
            'pts_vs_efg': pts_vs_efg,
            'efficiency_leaders': efficiency_leaders,
            'shooting_stats': shooting_stats,
        }
    
    def get_category_name(self) -> str:
        """
        Get the name of the analysis category.
        
        Returns:
            Category name
        """
        return self._category_name
