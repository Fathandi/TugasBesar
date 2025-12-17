"""
Infrastructure - Utility Statistics Visualizer.

Creates charts for usage and versatility statistics analysis.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from typing import Dict, Any
import os
from ...domain.visualizers import IChartVisualizer

# Set style
sns.set_style("whitegrid")


class UtilityVisualizer(IChartVisualizer):
    """
    Visualizer for utility statistics charts.
    Creates bar charts, heatmaps, and histograms for usage analysis.
    """
    
    def __init__(self) -> None:
        """
        Initialize the utility visualizer.
        """
        self._color_palette = sns.color_palette("rocket", 10)
    
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        """
        Create and save utility statistics visualizations.
        
        Args:
            analysis_result: Dictionary containing utility analysis results
            output_dir: Directory to save the chart images
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Chart 1: Minutes Leaders by Position
        self._create_minutes_by_position_chart(
            analysis_result['minutes_by_position'],
            os.path.join(output_dir, '7_utility_minutes_by_position.png')
        )
        
        # Chart 2: Usage Correlation Heatmap
        self._create_correlation_heatmap(
            analysis_result['usage_correlation'],
            os.path.join(output_dir, '8_utility_usage_correlation.png')
        )
        
        print(f"[SUCCESS] Utility visualizations saved to: {output_dir}")
    
    def _create_minutes_by_position_chart(self, data: pd.Series, filepath: str) -> None:
        """
        Create bar chart for average minutes by position.
        
        Args:
            data: Series with average minutes by position
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(12, 7))
        
        positions = data.index.tolist()
        minutes = data.values.tolist()
        
        bars = ax.bar(positions, minutes, color=self._color_palette[:len(positions)], 
                     alpha=0.8, edgecolor='black', linewidth=1.5)
        
        # Customize chart
        ax.set_xlabel('Position', fontsize=12, fontweight='bold')
        ax.set_ylabel('Average Minutes Per Game (MP)', fontsize=12, fontweight='bold')
        ax.set_title('Average Minutes Played by Position - NBA 2020', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, axis='y')
        
        # Add value labels
        for i, (pos, min_val) in enumerate(zip(positions, minutes)):
            ax.text(i, min_val + 0.5, f"{min_val:.1f}", 
                   ha='center', fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
    
    def _create_correlation_heatmap(self, data: pd.DataFrame, filepath: str) -> None:
        """
        Create heatmap for usage correlation.
        
        Args:
            data: DataFrame with correlation matrix
            filepath: Output file path
        """
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create heatmap
        sns.heatmap(data, 
                   annot=True, 
                   fmt='.2f', 
                   cmap='RdYlGn', 
                   center=0,
                   square=True,
                   linewidths=1,
                   cbar_kws={'label': 'Correlation Coefficient'},
                   ax=ax)
        
        # Customize chart
        ax.set_title('Usage Metrics Correlation Heatmap\n(MP, G, GS, PTS, PF)', 
                    fontsize=14, fontweight='bold', pad=20)
        plt.xticks(rotation=45, ha='right')
        plt.yticks(rotation=0)
        
        plt.tight_layout()
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"  ✓ Chart saved: {filepath}")
