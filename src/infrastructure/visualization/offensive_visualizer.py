"""
Infrastructure - Offensive Statistics Visualizer.

Creates charts for offensive statistics analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Dict, Any
import os
from ...domain.visualizers import IChartVisualizer

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


class OffensiveVisualizer(IChartVisualizer):
    """
    Visualizer for offensive statistics charts.
    Creates bar charts and scatter plots for scoring and efficiency analysis.
    """
    
    def __init__(self) -> None:
        """
        Initialize the offensive visualizer.
        """
        self._color_palette = sns.color_palette("viridis", 10)
    
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        """
        Create and save offensive statistics visualizations.
        
        Args:
            analysis_result: Dictionary containing offensive analysis results
            output_dir: Directory to save the chart images
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Chart 1: Top 10 Scorers Bar Chart
        self._create_top_scorers_chart(
            analysis_result['top_scorers'],
            os.path.join(output_dir, '1_offensive_top_scorers.png')
        )
        
        # Chart 2: PTS vs eFG% Scatter Plot
        self._create_pts_efg_scatter(
            analysis_result['pts_vs_efg'],
            os.path.join(output_dir, '2_offensive_pts_vs_efg.png')
        )
        
        print(f"[SUCCESS] Offensive visualizations saved to: {output_dir}")
    
    def _create_top_scorers_chart(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create bar chart for top 10 scorers.
        
        Args:
            data: DataFrame with top scorers
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(14, 7))
        
        bars = ax.barh(data['Player'], data['PTS'], color=self._color_palette)
        
        # Customize chart
        ax.set_xlabel('Points Per Game (PTS)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Player', fontsize=12, fontweight='bold')
        ax.set_title('Top 10 Scorers - NBA 2020 Season', fontsize=14, fontweight='bold', pad=20)
        ax.invert_yaxis()
        
        # Add value labels
        for i, (idx, row) in enumerate(data.iterrows()):
            ax.text(row['PTS'] + 0.3, i, f"{row['PTS']:.1f}", 
                   va='center', fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
    
    def _create_pts_efg_scatter(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create scatter plot for PTS vs eFG% relationship.
        
        Args:
            data: DataFrame with PTS and eFG% data
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Create scatter plot
        scatter = ax.scatter(data['eFG%'], data['PTS'], 
                           s=data['MP']*3,  # Size based on minutes played
                           c=data['PTS'], 
                           cmap='plasma',
                           alpha=0.6,
                           edgecolors='black',
                           linewidth=0.5)
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=ax)
        cbar.set_label('Points Per Game (PTS)', fontsize=11, fontweight='bold')
        
        # Customize chart
        ax.set_xlabel('Effective Field Goal Percentage (eFG%)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Points Per Game (PTS)', fontsize=12, fontweight='bold')
        ax.set_title('Scoring vs Efficiency: PTS vs eFG%\n(Bubble size = Minutes Played)', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")