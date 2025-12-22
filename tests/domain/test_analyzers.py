"""
Tests for analyzer interfaces.
"""

import pytest
from abc import ABC, abstractmethod
from typing import Dict, Any
import pandas as pd
from src.domain.analyzers import IStatisticsAnalyzer


class TestIStatisticsAnalyzer:
    """Test cases for IStatisticsAnalyzer interface."""
    
    def test_interface_is_abstract(self):
        """Test that IStatisticsAnalyzer is abstract."""
        with pytest.raises(TypeError):
            IStatisticsAnalyzer()
    
    def test_interface_methods(self):
        """Test that interface has required methods."""
        methods = IStatisticsAnalyzer.__abstractmethods__
        
        assert 'analyze' in methods
        assert 'get_category_name' in methods
    
    def test_concrete_implementation(self):
        """Test concrete implementation of analyzer interface."""
        
        class TestAnalyzer(IStatisticsAnalyzer):
            def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
                return {"test": "result"}
            
            def get_category_name(self) -> str:
                return "Test Category"
        
        analyzer = TestAnalyzer()
        assert isinstance(analyzer, IStatisticsAnalyzer)
        
        # Test methods
        test_data = pd.DataFrame({'col': [1, 2, 3]})
        result = analyzer.analyze(test_data)
        assert result == {"test": "result"}
        assert analyzer.get_category_name() == "Test Category"
    
    def test_analyzer_signatures(self):
        """Test method signatures are correct."""
        # Check analyze signature
        analyze_sig = IStatisticsAnalyzer.analyze.__annotations__
    
        # Method 1: Check keys exist
        assert 'data' in analyze_sig
        assert 'return' in analyze_sig
    
        # Method 2: Check type objects (lebih robust)
        from typing import Dict, Any
        import pandas as pd
    
        assert analyze_sig['data'] == pd.DataFrame
        assert analyze_sig['return'] == Dict[str, Any]
    
        # Check get_category_name signature
        name_sig = IStatisticsAnalyzer.get_category_name.__annotations__
        assert 'return' in name_sig
        assert name_sig['return'] == str


class TestAnalyzerPattern:
    """Test analyzer pattern principles."""
    
    def test_single_responsibility(self):
        """Test each analyzer has single responsibility."""
        # This is enforced by having separate analyzer classes
        # for different categories
        
        class OffensiveAnalyzer(IStatisticsAnalyzer):
            def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
                # Should only analyze offensive stats
                return {"points": data.get('pts', [])}
            
            def get_category_name(self) -> str:
                return "Offensive"
        
        class DefensiveAnalyzer(IStatisticsAnalyzer):
            def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
                # Should only analyze defensive stats
                return {"rebounds": data.get('trb', [])}
            
            def get_category_name(self) -> str:
                return "Defensive"
        
        offensive = OffensiveAnalyzer()
        defensive = DefensiveAnalyzer()
        
        assert offensive.get_category_name() != defensive.get_category_name()
    
    def test_open_closed_principle(self):
        """Test analyzers are open for extension but closed for modification."""
        # Base analyzer interface should be stable
        original_methods = IStatisticsAnalyzer.__abstractmethods__
        
        # New analyzers can be added without modifying interface
        class NewStatsAnalyzer(IStatisticsAnalyzer):
            def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
                return {"new_stat": "value"}
            
            def get_category_name(self) -> str:
                return "New Category"
        
        # Interface remains unchanged
        assert IStatisticsAnalyzer.__abstractmethods__ == original_methods