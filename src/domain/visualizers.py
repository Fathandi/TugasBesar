"""
Domain Visualizers - Abstract interfaces for data visualization.

This module defines the visualizer interfaces for creating charts.
"""

from abc import ABC, abstractmethod
from typing import Dict, Any


class IChartVisualizer(ABC):
    """
    Abstract interface for chart visualizers.
    """
    
    @abstractmethod
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        """
        Create and save visualization charts.
        
        Args:
            analysis_result: Dictionary containing analysis results
            output_dir: Directory to save the chart images
        """
        pass
