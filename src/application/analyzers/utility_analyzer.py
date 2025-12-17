"""
Application - Utility Statistics Analyzer.

Analyzes player usage, versatility, and overall contribution statistics.
"""

import pandas as pd
from typing import Dict, Any
from ...domain.analyzers import IStatisticsAnalyzer


class UtilityAnalyzer(IStatisticsAnalyzer):
    """
    Analyzer for utility and usage statistics:
    - MP (Minutes per game)
    - G (Games played)
    - GS (Games started)
    - PF (Personal fouls)
    - Age (Player age)
    """
    
    def __init__(self) -> None:
        """
        Initialize the utility analyzer.
        """
        self._category_name: str = "Utility Statistics (Usage & Versatility)"
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze utility statistics.
        
        Args:
            data: DataFrame containing player statistics
            
        Returns:
            Dictionary containing:
            - top_minutes_leaders: Top 10 players by minutes per game
            - minutes_by_position: Average minutes by position
            - age_distribution: Age statistics
            - usage_correlation: Correlation between MP, G, GS, and PTS
        """
        # Top 10 minutes leaders
        top_minutes_leaders = data.nlargest(10, 'MP')[['Player', 'Pos', 'MP', 'G', 'GS']].copy()
        
        # Average minutes by position
        minutes_by_position = data.groupby('Pos')['MP'].mean().sort_values(ascending=False)
        
        # Age distribution
        age_stats = {
            'youngest': data['Age'].min(),
            'oldest': data['Age'].max(),
            'average': data['Age'].mean(),
            'median': data['Age'].median(),
        }
        age_distribution = data['Age'].value_counts().sort_index()
        
        # Correlation between usage metrics and performance
        usage_cols = ['MP', 'G', 'GS', 'PTS', 'PF']
        usage_correlation = data[usage_cols].corr()
        
        # High usage players (MP > 30, G > 50)
        high_usage_players = data[(data['MP'] > 30) & (data['G'] > 50)].copy()
        high_usage_summary = high_usage_players[['Player', 'Pos', 'Age', 'MP', 'G', 'GS', 'PTS']].copy()
        
        return {
            'top_minutes_leaders': top_minutes_leaders,
            'minutes_by_position': minutes_by_position,
            'age_stats': age_stats,
            'age_distribution': age_distribution,
            'usage_correlation': usage_correlation,
            'high_usage_players': high_usage_summary,
        }
    
    def get_category_name(self) -> str:
        """
        Get the name of the analysis category.
        
        Returns:
            Category name
        """
        return self._category_name
