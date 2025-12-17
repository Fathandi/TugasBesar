#!/usr/bin/env python3
"""
NBA 2020 Data Analyzer - Main Script.

This script analyzes cleaned NBA 2020 data across 4 categories:
1. Offensive Statistics (Scoring & Efficiency)
2. Defensive Statistics (Rebounding & Defense)
3. Playmaking Statistics (Assist & Ball Handling)
4. Utility Statistics (Usage & Versatility)

Follows clean architecture principles with dependency injection.

Usage:
    python analyzer.py
"""

import sys
from pathlib import Path
from typing import List, Dict, Any

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.infrastructure.data.csv_repository import CSVPlayerStatsRepository
from src.domain.analyzers import IStatisticsAnalyzer
from src.domain.visualizers import IChartVisualizer

# Import analyzers
from src.application.analyzers.offensive_analyzer import OffensiveAnalyzer
from src.application.analyzers.defensive_analyzer import DefensiveAnalyzer
from src.application.analyzers.playmaking_analyzer import PlaymakingAnalyzer
from src.application.analyzers.utility_analyzer import UtilityAnalyzer

# Import visualizers
from src.infrastructure.visualization.offensive_visualizer import OffensiveVisualizer
from src.infrastructure.visualization.defensive_visualizer import DefensiveVisualizer
from src.infrastructure.visualization.playmaking_visualizer import PlaymakingVisualizer
from src.infrastructure.visualization.utility_visualizer import UtilityVisualizer


def main() -> None:
    """
    Main function to execute NBA data analysis and visualization.
    """
    print("="*70)
    print("NBA 2020 DATA ANALYZER & VISUALIZER")
    print("="*70)
    
    # Configuration
    cleaned_data_path: str = "finalData/3. NBA_2020.csv"
    output_dir: str = "output"
    
    # Load cleaned data
    print("\n[INFO] Loading cleaned data...")
    repository = CSVPlayerStatsRepository()
    try:
        data = repository.load_raw_data(cleaned_data_path)
        print(f"[SUCCESS] Loaded {len(data)} player records")
    except FileNotFoundError:
        print(f"\n[ERROR] Cleaned data not found at: {cleaned_data_path}")
        print("[INFO] Please run 'python cleaner.py' first to clean the data.")
        sys.exit(1)
    
    # Define analyzers and visualizers
    analyzers: List[tuple[IStatisticsAnalyzer, IChartVisualizer]] = [
        (OffensiveAnalyzer(), OffensiveVisualizer()),
        (DefensiveAnalyzer(), DefensiveVisualizer()),
        (PlaymakingAnalyzer(), PlaymakingVisualizer()),
        (UtilityAnalyzer(), UtilityVisualizer()),
    ]
    
    # Process each category
    print("\n" + "="*70)
    print("ANALYZING DATA & CREATING VISUALIZATIONS")
    print("="*70)
    
    for i, (analyzer, visualizer) in enumerate(analyzers, 1):
        print(f"\n[{i}/4] Processing: {analyzer.get_category_name()}")
        
        # Analyze
        analysis_result: Dict[str, Any] = analyzer.analyze(data)
        print(f"  ✓ Analysis completed")
        
        # Visualize
        visualizer.visualize(analysis_result, output_dir)
    
    print("\n" + "="*70)
    print("[SUCCESS] All analyses and visualizations completed!")
    print(f"[INFO] Charts saved to: {output_dir}/")
    print("="*70)
    
    # Print summary
    print("\n" + "="*70)
    print("GENERATED CHARTS SUMMARY")
    print("="*70)
    print("""
1. OFFENSIVE STATISTICS (Scoring & Efficiency):
   - 1_offensive_top_scorers.png: Bar chart of top 10 scorers
   - 2_offensive_pts_vs_efg.png: Scatter plot of PTS vs eFG%

2. DEFENSIVE STATISTICS (Rebounding & Defense):
   - 3_defensive_top_rebounders.png: Bar chart of top 10 rebounders (ORB/DRB)
   - 4_defensive_centers_radar.png: Radar chart of top 5 centers' defense

3. PLAYMAKING STATISTICS (Assist & Ball Handling):
   - 5_playmaking_assist_leaders.png: Bar chart of top 10 assist leaders
   - 6_playmaking_ast_vs_tov.png: Scatter plot of AST vs TOV efficiency

4. UTILITY STATISTICS (Usage & Versatility):
   - 7_utility_minutes_by_position.png: Bar chart of average minutes by position
   - 8_utility_usage_correlation.png: Heatmap of usage metrics correlation
    """)
    print("="*70)


if __name__ == "__main__":
    main()
