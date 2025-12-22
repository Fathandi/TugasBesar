"""
Tests for repository interfaces.
"""

import pytest
from abc import abstractmethod
from src.domain.repositories import IPlayerStatsRepository


class TestIPlayerStatsRepository:
    """Test cases for IPlayerStatsRepository interface."""
    
    def test_interface_is_abstract(self):
        """Test that IPlayerStatsRepository is abstract."""
        # Can't instantiate abstract class
        with pytest.raises(TypeError):
            IPlayerStatsRepository()
    
    def test_interface_has_required_methods(self):
        """Test that interface has all required abstract methods."""
        methods = IPlayerStatsRepository.__abstractmethods__
        
        assert 'load_raw_data' in methods
        assert 'save_cleaned_data' in methods
        assert 'get_all_players' in methods
        
        # Check method signatures
        load_method = IPlayerStatsRepository.load_raw_data
        assert load_method.__isabstractmethod__ == True
        
        save_method = IPlayerStatsRepository.save_cleaned_data
        assert save_method.__isabstractmethod__ == True
    
    def test_concrete_implementation_requirements(self):
        """Test that concrete implementations must implement all methods."""
        
        class IncompleteRepository(IPlayerStatsRepository):
            def load_raw_data(self, filepath: str):
                return None
        
        # Should raise TypeError when instantiated
        with pytest.raises(TypeError):
            IncompleteRepository()
    
    def test_complete_concrete_implementation(self):
        """Test that complete implementation can be instantiated."""
        
        class CompleteRepository(IPlayerStatsRepository):
            def load_raw_data(self, filepath: str):
                return None
            
            def save_cleaned_data(self, data, filepath: str):
                pass
            
            def get_all_players(self):
                return None
        
        # Should instantiate without error
        repo = CompleteRepository()
        assert isinstance(repo, IPlayerStatsRepository)
    
    def test_interface_method_signatures(self):
        """Test method signatures match expected parameters."""
        # Check load_raw_data signature
        sig = IPlayerStatsRepository.load_raw_data.__annotations__
        assert 'filepath' in str(sig)
        assert 'return' in str(sig)
        
        # Check save_cleaned_data signature
        sig = IPlayerStatsRepository.save_cleaned_data.__annotations__
        assert 'data' in str(sig)
        assert 'filepath' in str(sig)
        assert 'return' in str(sig) and 'None' in str(sig)
        
        # Check get_all_players signature
        sig = IPlayerStatsRepository.get_all_players.__annotations__
        assert 'return' in str(sig)


class TestRepositoryPattern:
    """Test Repository pattern principles."""
    
    def test_dependency_inversion(self):
        """Test that interface doesn't depend on concrete implementations."""
        # The interface should not import concrete implementations
        import inspect
        source = inspect.getsource(IPlayerStatsRepository)
        
        # Should not contain concrete class names from infrastructure
        assert 'CsvRepository' not in source
        assert 'csv_repository' not in source
    
    def test_interface_segregation(self):
        """Test that interface is focused and cohesive."""
        methods = IPlayerStatsRepository.__abstractmethods__
        
        # Should have only data access methods
        assert len(methods) == 3
        assert 'load_raw_data' in methods
        assert 'save_cleaned_data' in methods
        assert 'get_all_players' in methods
        
        # Should not have analysis or visualization methods
        assert 'analyze' not in methods
        assert 'visualize' not in methods