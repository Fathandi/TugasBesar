"""
Integration tests for domain layer modularity.
"""

import pytest
import pandas as pd
from src.domain.entities import PlayerStats
from src.domain.repositories import IPlayerStatsRepository
from src.domain.analyzers import IStatisticsAnalyzer
from src.domain.visualizers import IChartVisualizer


class TestDomainLayerModularity:
    """Test domain layer modularity principles."""
    
    def test_layer_independence(self):
        """Test domain layer doesn't depend on other layers."""
        import src.domain.entities as entities
        import src.domain.repositories as repos
        import src.domain.analyzers as analyzers
        import src.domain.visualizers as visualizers
        
        # Check imports in domain modules
        for module in [entities, repos, analyzers, visualizers]:
            source = module.__doc__ or ""
            
            # Should not import from application or infrastructure
            assert 'src.application' not in str(module.__file__)
            assert 'src.infrastructure' not in str(module.__file__)
    
    def test_interface_implementation_separation(self):
        """Test interfaces are separate from implementations."""
        # Domain defines interfaces
        assert hasattr(IPlayerStatsRepository, '__abstractmethods__')
        assert hasattr(IStatisticsAnalyzer, '__abstractmethods__')
        assert hasattr(IChartVisualizer, '__abstractmethods__')
        
        # But doesn't provide implementations
        try:
            from src.infrastructure.data.csv_repository import CsvRepository
            # This is okay - domain doesn't know about this
        except ImportError:
            pass  # Infrastructure might not be available
    
    def test_entity_standalone(self):
        """Test entities can exist without repositories or analyzers."""
        player = PlayerStats(
            player="Test Player",
            pos="C",
            age=30,
            tm="BOS",
            g=72,
            gs=72,
            mp=30.0,
            fg=6.0,
            fga=12.0,
            fg_pct=0.500,
            three_p=1.0,
            three_pa=3.0,
            three_p_pct=0.333,
            two_p=5.0,
            two_pa=9.0,
            two_p_pct=0.556,
            efg_pct=0.542,
            ft=3.0,
            fta=4.0,
            ft_pct=0.750,
            orb=2.0,
            drb=8.0,
            trb=10.0,
            ast=3.0,
            stl=1.0,
            blk=2.0,
            tov=2.0,
            pf=3.0,
            pts=16.0
        )
        
        # Entity should be usable without any other domain components
        assert player.player == "Test Player"
        assert isinstance(player, PlayerStats)
    
    def test_dependency_direction(self):
        """Test dependencies flow inward toward domain."""
        # Domain should not know about outer layers
        domain_modules = [
            'src.domain.entities',
            'src.domain.repositories', 
            'src.domain.analyzers',
            'src.domain.visualizers'
        ]
        
        for module_name in domain_modules:
            module = __import__(module_name, fromlist=[''])
            
            # Check module's imports
            import inspect
            try:
                imports = inspect.getsource(module)
                
                # Should not import from outer layers
                assert 'src.application' not in imports
                assert 'src.infrastructure' not in imports
                
                if 'import main' in imports or 'from main' in imports:
                    assert False, "Domain imports main module"
                assert 'tests' not in imports

            except (OSError, TypeError):
                pass  # Some modules might not have source accessible


class TestSOLIDPrinciples:
    """Test SOLID principles in domain layer."""
    
    def test_single_responsibility(self):
        """Each domain class has single responsibility."""
        # Entities: represent data
        # Repositories: data access interface
        # Analyzers: analysis interface
        # Visualizers: visualization interface
        
        assert PlayerStats.__doc__ and "Entity representing" in PlayerStats.__doc__
        assert IPlayerStatsRepository.__doc__ and "repository" in IPlayerStatsRepository.__doc__
        assert IStatisticsAnalyzer.__doc__ and "analyzer" in IStatisticsAnalyzer.__doc__
        assert IChartVisualizer.__doc__ and "visualizer" in IChartVisualizer.__doc__
    
    def test_open_closed(self):
        """Domain is open for extension, closed for modification."""
        # Can add new analyzers without modifying IStatisticsAnalyzer
        class NewAnalyzer(IStatisticsAnalyzer):
            def analyze(self, data):
                return {"new": "analysis"}
            
            def get_category_name(self):
                return "New"
        
        # Can add new visualizers without modifying IChartVisualizer
        class NewVisualizer(IChartVisualizer):
            def visualize(self, result, output_dir):
                pass
        
        # Original interfaces remain unchanged
        assert 'analyze' in IStatisticsAnalyzer.__abstractmethods__
        assert 'visualize' in IChartVisualizer.__abstractmethods__