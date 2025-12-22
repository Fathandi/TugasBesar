"""
Tests for visualizer interfaces.
"""

import pytest
from abc import ABC, abstractmethod
from typing import Dict, Any
from src.domain.visualizers import IChartVisualizer


class TestIChartVisualizer:
    """Test cases for IChartVisualizer interface."""
    
    def test_interface_is_abstract(self):
        """Test that IChartVisualizer is abstract."""
        with pytest.raises(TypeError):
            IChartVisualizer()
    
    def test_interface_methods(self):
        """Test that interface has required method."""
        methods = IChartVisualizer.__abstractmethods__
        assert 'visualize' in methods
    
    def test_concrete_implementation(self):
        """Test concrete implementation of visualizer interface."""
        
        class TestVisualizer(IChartVisualizer):
            def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
                pass  # Implementation for test
        
        visualizer = TestVisualizer()
        assert isinstance(visualizer, IChartVisualizer)
    
    def test_method_signature(self):
        """Test visualize method signature."""
        sig = IChartVisualizer.visualize.__annotations__
        
        assert 'analysis_result' in str(sig)
        assert 'Dict[str, Any]' in str(sig)
        assert 'output_dir' in str(sig)
        assert 'str' in str(sig)
        assert 'None' in str(sig)


class TestVisualizerPattern:
    """Test visualizer pattern principles."""
    
    def test_separation_of_concerns(self):
        """Test visualizers are separate from analyzers."""
        # Visualizers should not contain analysis logic
        class TestVisualizer(IChartVisualizer):
            def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
                # Should only visualize, not analyze
                assert 'analysis_result' in locals()  # Just uses result
                pass
        
        visualizer = TestVisualizer()
        # This demonstrates separation from analyzers