"""
Domain Entities - NBA Player Statistics Entity.

This module defines the core business entities for NBA player statistics.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class PlayerStats:
    """
    Entity representing NBA player statistics for the 2020 season.
    
    Attributes:
        player: Player name
        pos: Position (C, PF, SF, SG, PG)
        age: Player age
        tm: Team abbreviation
        g: Games played
        gs: Games started
        mp: Minutes per game
        fg: Field goals per game
        fga: Field goal attempts per game
        fg_pct: Field goal percentage
        three_p: 3-point field goals per game
        three_pa: 3-point field goal attempts per game
        three_p_pct: 3-point field goal percentage
        two_p: 2-point field goals per game
        two_pa: 2-point field goal attempts per game
        two_p_pct: 2-point field goal percentage
        efg_pct: Effective field goal percentage
        ft: Free throws per game
        fta: Free throw attempts per game
        ft_pct: Free throw percentage
        orb: Offensive rebounds per game
        drb: Defensive rebounds per game
        trb: Total rebounds per game
        ast: Assists per game
        stl: Steals per game
        blk: Blocks per game
        tov: Turnovers per game
        pf: Personal fouls per game
        pts: Points per game
    """
    
    player: str
    pos: str
    age: int
    tm: str
    g: int
    gs: int
    mp: float
    fg: float
    fga: float
    fg_pct: float
    three_p: float
    three_pa: float
    three_p_pct: float
    two_p: float
    two_pa: float
    two_p_pct: float
    efg_pct: float
    ft: float
    fta: float
    ft_pct: float
    orb: float
    drb: float
    trb: float
    ast: float
    stl: float
    blk: float
    tov: float
    pf: float
    pts: float