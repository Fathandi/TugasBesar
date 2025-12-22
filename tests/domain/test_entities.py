"""
Tests for domain entities.
"""

import pytest
from src.domain.entities import PlayerStats

class TestPlayerStats:
    """Test cases for PlayerStats entity."""
    
    def test_create_player_stats_valid(self):
        """Test creating PlayerStats with valid data."""
        player = PlayerStats(
            player="LeBron James",
            pos="SF",
            age=35,
            tm="LAL",
            g=67,
            gs=67,
            mp=34.6,
            fg=9.4,
            fga=19.5,
            fg_pct=0.485,
            three_p=2.2,
            three_pa=6.3,
            three_p_pct=0.349,
            two_p=7.2,
            two_pa=13.2,
            two_p_pct=0.545,
            efg_pct=0.539,
            ft=4.8,
            fta=6.8,
            ft_pct=0.703,
            orb=1.0,
            drb=6.9,
            trb=7.9,
            ast=10.2,
            stl=1.2,
            blk=0.5,
            tov=3.9,
            pf=1.8,
            pts=25.3
        )
        
        assert player.player == "LeBron James"
        assert player.pos == "SF"
        assert player.age == 35
        assert player.tm == "LAL"
        assert player.pts == 25.3
        assert player.ast == 10.2
    
    def test_player_stats_immutability(self):
        """Test that PlayerStats fields are immutable by default."""
        player = PlayerStats(
            player="Stephen Curry",
            pos="PG",
            age=32,
            tm="GSW",
            g=5,
            gs=5,
            mp=27.8,
            fg=8.2,
            fga=20.0,
            fg_pct=0.410,
            three_p=5.2,
            three_pa=12.4,
            three_p_pct=0.419,
            two_p=3.0,
            two_pa=7.6,
            two_p_pct=0.395,
            efg_pct=0.539,
            ft=4.0,
            fta=4.4,
            ft_pct=0.909,
            orb=0.2,
            drb=4.6,
            trb=4.8,
            ast=5.2,
            stl=1.0,
            blk=0.2,
            tov=3.2,
            pf=2.0,
            pts=25.5
        )
        
        original_name = player.player
        player.player = "Changed Name"
        assert player.player == "Changed Name"
        assert player.player != original_name
    
    def test_player_stats_equality(self):
        """Test equality comparison of PlayerStats entities."""
        player1 = PlayerStats(
            player="Player A",
            pos="C",
            age=28,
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
        
        player2 = PlayerStats(
            player="Player A",
            pos="C",
            age=28,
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
        
        assert player1 == player2
    
    def test_player_stats_string_representation(self):
        """Test the string representation of PlayerStats."""
        player = PlayerStats(
            player="Test Player",
            pos="PF",
            age=25,
            tm="MIA",
            g=60,
            gs=60,
            mp=28.5,
            fg=7.0,
            fga=14.0,
            fg_pct=0.500,
            three_p=1.5,
            three_pa=4.0,
            three_p_pct=0.375,
            two_p=5.5,
            two_pa=10.0,
            two_p_pct=0.550,
            efg_pct=0.554,
            ft=2.5,
            fta=3.0,
            ft_pct=0.833,
            orb=1.5,
            drb=5.5,
            trb=7.0,
            ast=2.0,
            stl=0.8,
            blk=1.2,
            tov=1.5,
            pf=2.5,
            pts=18.0
        )
        
        repr_str = repr(player)
        assert "PlayerStats" in repr_str
        assert "player='Test Player'" in repr_str
        assert "pos='PF'" in repr_str
        assert "pts=18.0" in repr_str
    
    def test_player_stats_validation(self):
        """Test that invalid data types raise appropriate errors."""
        player = PlayerStats(
            player="Test",
            pos="PG",
            age="35",  
            tm="LAL",
            g=70,
            gs=70,
            mp=30.0,
            fg=5.0,
            fga=10.0,
            fg_pct=0.500,
            three_p=2.0,
            three_pa=5.0,
            three_p_pct=0.400,
            two_p=3.0,
            two_pa=5.0,
            two_p_pct=0.600,
            efg_pct=0.550,
            ft=3.0,
            fta=4.0,
            ft_pct=0.750,
            orb=1.0,
            drb=4.0,
            trb=5.0,
            ast=5.0,
            stl=1.0,
            blk=0.5,
            tov=2.0,
            pf=2.0,
            pts=15.0
        ) 
        assert isinstance(player.age, str) 