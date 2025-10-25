#!/usr/bin/env python3
"""
Example usage of the Loshu Grid Calculator

This script demonstrates various ways to use the LoshuGrid class.
"""

from loshu_grid import LoshuGrid


def example_basic_usage():
    """Basic usage example."""
    print("=" * 60)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 60)
    
    birth_date = "15/03/1990"
    grid = LoshuGrid(birth_date)
    print(grid.get_full_report())


def example_multiple_dates():
    """Analyze multiple birth dates."""
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Multiple Birth Dates")
    print("=" * 60)
    
    dates = ["01/01/2000", "25/12/1995", "07/07/1987"]
    
    for date in dates:
        grid = LoshuGrid(date)
        print(f"\nBirth Date: {date}")
        print("-" * 40)
        
        present = grid.get_present_numbers()
        missing = grid.get_missing_numbers()
        repeated = grid.get_repeated_numbers()
        
        print(f"Present: {sorted(present)}")
        print(f"Missing: {sorted(missing)}")
        print(f"Repeated: {dict(sorted(repeated.items()))}")


def example_detailed_analysis():
    """Show detailed analysis for a specific date."""
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Detailed Analysis")
    print("=" * 60)
    
    birth_date = "23/04/1987"
    grid = LoshuGrid(birth_date)
    
    print(f"\nAnalyzing birth date: {birth_date}")
    print(f"Extracted digits: {grid.digits}")
    print()
    
    print("Grid distribution:")
    for num in range(1, 10):
        count = len(grid.grid[num])
        if count > 0:
            print(f"  Number {num}: appears {count} time(s)")
        else:
            print(f"  Number {num}: missing")
    
    print("\n" + grid.display_grid())


def example_strength_analysis():
    """Analyze strengths and weaknesses."""
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Strength Analysis")
    print("=" * 60)
    
    birth_date = "11/11/1991"
    grid = LoshuGrid(birth_date)
    
    present = grid.get_present_numbers()
    missing = grid.get_missing_numbers()
    repeated = grid.get_repeated_numbers()
    
    print(f"\nBirth Date: {birth_date}")
    print()
    
    print("STRENGTHS:")
    if present:
        for num in sorted(present):
            print(f"  ✓ {grid.NUMBER_MEANINGS[num]}")
    
    print("\nAREAS FOR DEVELOPMENT:")
    if missing:
        for num in sorted(missing):
            print(f"  ○ {grid.NUMBER_MEANINGS[num]}")
    
    print("\nDOMINANT TRAITS:")
    if repeated:
        for num in sorted(repeated.keys()):
            count = repeated[num]
            print(f"  • {grid.NUMBER_MEANINGS[num]} (×{count})")
            if count >= 3:
                print(f"    ⚠ May be overexpressed")


def main():
    """Run all examples."""
    example_basic_usage()
    example_multiple_dates()
    example_detailed_analysis()
    example_strength_analysis()
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
