"""
Infrastructure - Defensive Statistics Visualizer.

Creates charts for defensive and rebounding statistics analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Dict, Any
import os
from ...domain.visualizers import IChartVisualizer

# Set style
sns.set_style("whitegrid")


class DefensiveVisualizer(IChartVisualizer):
    """
    Visualizer for defensive statistics charts.
    Creates bar charts and radar charts for defensive analysis.
    """
    
    def __init__(self) -> None:
        """
        Initialize the defensive visualizer.
        """
        self._color_palette = sns.color_palette("coolwarm", 10)
    
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        """
        Create and save defensive statistics visualizations.
        
        Args:
            analysis_result: Dictionary containing defensive analysis results
            output_dir: Directory to save the chart images
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Chart 1: Top 10 Rebounders Bar Chart
        self._create_top_rebounders_chart(
            analysis_result['top_rebounders'],
            os.path.join(output_dir, '3_defensive_top_rebounders.png')
        )
        
        # Chart 2: Centers Defensive Stats Radar Chart
        self._create_centers_radar_chart(
            analysis_result['centers_defense'],
            os.path.join(output_dir, '4_defensive_centers_radar.png')
        )
        
        print(f"[SUCCESS] Defensive visualizations saved to: {output_dir}")
    
    def _create_top_rebounders_chart(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create bar chart for top 10 rebounders with ORB/DRB breakdown.
        
        Args:
            data: DataFrame with top rebounders
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(14, 7))
        
        x = np.arange(len(data))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, data['ORB'], width, label='Offensive Rebounds', 
                      color='#FF6B6B', alpha=0.8)
        bars2 = ax.bar(x + width/2, data['DRB'], width, label='Defensive Rebounds', 
                      color='#4ECDC4', alpha=0.8)
        
        # Customize chart
        ax.set_xlabel('Player', fontsize=12, fontweight='bold')
        ax.set_ylabel('Rebounds Per Game', fontsize=12, fontweight='bold')
        ax.set_title('Top 10 Rebounders - ORB vs DRB Breakdown', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(data['Player'], rotation=45, ha='right')
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add total rebound labels
        for i, (idx, row) in enumerate(data.iterrows()):
            ax.text(i, row['TRB'] + 0.3, f"{row['TRB']:.1f}", 
                   ha='center', fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
    
    def _create_centers_radar_chart(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create radar chart for top centers' defensive stats.
        
        Args:
            data: DataFrame with centers defensive stats
            filepath: Output file path
        """
        categories = ['TRB', 'BLK', 'STL']
        num_vars = len(categories)
        
        # Compute angle for each axis
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        angles += angles[:1]  # Complete the circle
        
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
        
        # Plot each player
        colors = plt.cm.Set3(np.linspace(0, 1, len(data)))
        for idx, (i, row) in enumerate(data.iterrows()):
            values = [row['TRB'], row['BLK'], row['STL']]
            values += values[:1]  # Complete the circle
            
            ax.plot(angles, values, 'o-', linewidth=2, label=row['Player'], 
                   color=colors[idx], alpha=0.7)
            ax.fill(angles, values, alpha=0.15, color=colors[idx])
        
        # Customize chart
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(categories, fontsize=12, fontweight='bold')
        ax.set_ylim(0, max(data[categories].max()) * 1.2)
        ax.set_title('Top 5 Centers - Defensive Statistics Comparison', 
                    fontsize=14, fontweight='bold', pad=30)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.1), fontsize=10)
        ax.grid(True)
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
