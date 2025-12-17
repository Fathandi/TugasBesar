"""
Infrastructure - Playmaking Statistics Visualizer.

Creates charts for playmaking and assist statistics analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Dict, Any
import os
from ...domain.visualizers import IChartVisualizer

# Set style
sns.set_style("whitegrid")


class PlaymakingVisualizer(IChartVisualizer):
    """
    Visualizer for playmaking statistics charts.
    Creates bar charts and scatter plots for assist and ball handling analysis.
    """
    
    def __init__(self) -> None:
        """
        Initialize the playmaking visualizer.
        """
        self._color_palette = sns.color_palette("mako", 10)
    
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        """
        Create and save playmaking statistics visualizations.
        
        Args:
            analysis_result: Dictionary containing playmaking analysis results
            output_dir: Directory to save the chart images
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Chart 1: Top 10 Assist Leaders Bar Chart
        self._create_assist_leaders_chart(
            analysis_result['top_assist_leaders'],
            os.path.join(output_dir, '5_playmaking_assist_leaders.png')
        )
        
        # Chart 2: AST vs TOV Scatter Plot
        self._create_ast_tov_scatter(
            analysis_result['ast_vs_tov'],
            os.path.join(output_dir, '6_playmaking_ast_vs_tov.png')
        )
        
        print(f"[SUCCESS] Playmaking visualizations saved to: {output_dir}")
    
    def _create_assist_leaders_chart(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create bar chart for top 10 assist leaders.
        
        Args:
            data: DataFrame with top assist leaders
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(14, 7))
        
        bars = ax.barh(data['Player'], data['AST'], color=self._color_palette)
        
        # Customize chart
        ax.set_xlabel('Assists Per Game (AST)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Player', fontsize=12, fontweight='bold')
        ax.set_title('Top 10 Assist Leaders - NBA 2020 Season', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.invert_yaxis()
        ax.grid(True, alpha=0.3, axis='x')
        
        # Add value labels
        for i, (idx, row) in enumerate(data.iterrows()):
            ax.text(row['AST'] + 0.1, i, f"{row['AST']:.1f}", 
                   va='center', fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
    
    def _create_ast_tov_scatter(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create scatter plot for AST vs TOV relationship.
        
        Args:
            data: DataFrame with AST and TOV data
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Create scatter plot
        scatter = ax.scatter(data['TOV'], data['AST'], 
                           s=data['MP']*5,  # Size based on minutes played
                           c=data['AST'], 
                           cmap='YlGnBu',
                           alpha=0.6,
                           edgecolors='black',
                           linewidth=0.5)
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Assists Per Game (AST)', fontsize=11, fontweight='bold')
        
        # Add ideal efficiency line (AST/TOV = 2:1)
        max_tov = data['TOV'].max()
        x_line = [0, max_tov]
        y_line = [0, max_tov * 2]
        ax.plot(x_line, y_line, 'r--', linewidth=2, alpha=0.5, 
               label='Ideal Ratio (2:1)')
        
        # Customize chart
        ax.set_xlabel('Turnovers Per Game (TOV)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Assists Per Game (AST)', fontsize=12, fontweight='bold')
        ax.set_title('Playmaking Efficiency: AST vs TOV\n(Bubble size = Minutes Played)', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")