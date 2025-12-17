"""
Application - Playmaking Statistics Analyzer.

Analyzes player assist and ball handling statistics.
"""

import pandas as pd
from typing import Dict, Any
from ...domain.analyzers import IStatisticsAnalyzer


class PlaymakingAnalyzer(IStatisticsAnalyzer):
    """
    Analyzer for playmaking statistics:
    - AST (Assists per game)
    - TOV (Turnovers per game)
    - MP (Minutes per game)
    - AST/TOV ratio (efficiency metric)
    """
    
    def __init__(self) -> None:
        """
        Initialize the playmaking analyzer.
        """
        self._category_name: str = "Playmaking Statistics (Assist & Ball Handling)"
    
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        """
        Analyze playmaking statistics.
        
        Args:
            data: DataFrame containing player statistics
            
        Returns:
            Dictionary containing:
            - top_assist_leaders: Top 10 assist leaders
            - ast_vs_tov: AST vs TOV scatter data
            - efficient_playmakers: Players with high AST/TOV ratio
            - position_assists: Average assists by position
        """
        # Top 10 assist leaders
        top_assist_leaders = data.nlargest(10, 'AST')[['Player', 'Pos', 'AST', 'TOV', 'MP']].copy()
        
        # AST vs TOV relationship (min 5 AST)
        qualified_playmakers = data[data['AST'] >= 5.0].copy()
        ast_vs_tov = qualified_playmakers[['Player', 'AST', 'TOV', 'MP']].copy()
        
        # Calculate AST/TOV ratio for efficiency
        data_copy = data.copy()
        data_copy['AST_TOV_RATIO'] = data_copy.apply(
            lambda row: row['AST'] / row['TOV'] if row['TOV'] > 0 else row['AST'],
            axis=1
        )
        efficient_playmakers = data_copy[data_copy['AST'] >= 5.0].nlargest(10, 'AST_TOV_RATIO')[
            ['Player', 'Pos', 'AST', 'TOV', 'AST_TOV_RATIO']
        ].copy()
        
        # Average assists by position
        position_assists = data.groupby('Pos')['AST'].mean().sort_values(ascending=False)
        
        return {
            'top_assist_leaders': top_assist_leaders,
            'ast_vs_tov': ast_vs_tov,
            'efficient_playmakers': efficient_playmakers,
            'position_assists': position_assists,
        }
    
    def get_category_name(self) -> str:
        """
        Get the name of the analysis category.
        
        Returns:
            Category name
        """
        return self._category_name