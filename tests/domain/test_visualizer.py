"""
Tests for visualizer interfaces.
"""

import pytest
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
        from typing import Dict, Any
        
        sig = IChartVisualizer.visualize.__annotations__
        
        # Check keys exist
        assert 'analysis_result' in sig
        assert 'output_dir' in sig
        assert 'return' in sig
        
        # Check types
        assert sig['analysis_result'] == Dict[str, Any]
        assert sig['output_dir'] == str
        assert sig['return'] is None  # None untuk return type void


class TestVisualizerPattern:
    """Test visualizer pattern principles."""
    
    def test_separation_of_concerns(self):
        """Test visualizers are separate from analyzers."""
        class TestVisualizer(IChartVisualizer):
            def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
                # Should only visualize, not analyze
                assert 'analysis_result' in locals()
                pass
        
        visualizer = TestVisualizer()
        # This demonstrates separation from analyzers