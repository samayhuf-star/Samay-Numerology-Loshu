#!/usr/bin/env python3
"""
Loshu Grid Numerology Calculator

This module implements a Loshu Grid calculator based on birth dates.
The Loshu Grid is an ancient Chinese numerology system that uses a 3x3 magic square
to analyze personality traits, strengths, and weaknesses.
"""

from datetime import datetime
from typing import Dict, List, Set


class LoshuGrid:
    """
    A Loshu Grid numerology calculator.
    
    The traditional Loshu Grid layout is:
    4 9 2
    3 5 7
    8 1 6
    """
    
    # Traditional Loshu Grid positions
    GRID_LAYOUT = [
        [4, 9, 2],
        [3, 5, 7],
        [8, 1, 6]
    ]
    
    # Meanings for each number
    NUMBER_MEANINGS = {
        1: "Leadership, Career, Independence",
        2: "Emotions, Relationships, Intuition",
        3: "Creativity, Imagination, Expression",
        4: "Stability, Hard Work, Discipline",
        5: "Balance, Freedom, Adaptability",
        6: "Responsibility, Family, Care",
        7: "Spirituality, Wisdom, Introspection",
        8: "Power, Knowledge, Ambition",
        9: "Compassion, Humanitarianism, Global View"
    }
    
    def __init__(self, birth_date: str):
        """
        Initialize the Loshu Grid with a birth date.
        
        Args:
            birth_date: Birth date in DD/MM/YYYY or DD-MM-YYYY format
        """
        self.birth_date = birth_date
        self.digits = self._extract_digits()
        self.grid = self._create_grid()
        
    def _extract_digits(self) -> List[int]:
        """Extract all digits from the birth date, excluding zeros."""
        # Remove common separators
        date_str = self.birth_date.replace('/', '').replace('-', '').replace('.', '')
        # Extract only non-zero digits
        digits = [int(d) for d in date_str if d.isdigit() and d != '0']
        return digits
    
    def _create_grid(self) -> Dict[int, List[int]]:
        """
        Create the Loshu Grid by distributing birth date digits.
        
        Returns:
            A dictionary mapping each number (1-9) to a list of occurrences
        """
        grid = {i: [] for i in range(1, 10)}
        
        for digit in self.digits:
            if 1 <= digit <= 9:
                grid[digit].append(digit)
        
        return grid
    
    def get_present_numbers(self) -> Set[int]:
        """Get numbers that are present in the birth date."""
        return {num for num in range(1, 10) if self.grid[num]}
    
    def get_missing_numbers(self) -> Set[int]:
        """Get numbers that are missing from the birth date."""
        return {num for num in range(1, 10) if not self.grid[num]}
    
    def get_repeated_numbers(self) -> Dict[int, int]:
        """Get numbers that appear more than once and their counts."""
        return {num: len(occurrences) 
                for num, occurrences in self.grid.items() 
                if len(occurrences) > 1}
    
    def display_grid(self) -> str:
        """
        Display the Loshu Grid in a formatted 3x3 layout.
        
        Returns:
            A formatted string representation of the grid
        """
        output = []
        output.append("=" * 40)
        output.append("LOSHU GRID NUMEROLOGY CHART")
        output.append(f"Birth Date: {self.birth_date}")
        output.append("=" * 40)
        output.append("")
        
        # Build the visual grid
        for row in self.GRID_LAYOUT:
            row_display = []
            for num in row:
                count = len(self.grid[num])
                if count == 0:
                    cell = "  -  "
                elif count == 1:
                    cell = f"  {num}  "
                else:
                    cell = f" {num}({count})"
                row_display.append(cell)
            output.append(" | ".join(row_display))
            output.append("-" * 40)
        
        output.append("")
        return "\n".join(output)
    
    def get_analysis(self) -> str:
        """
        Generate a detailed analysis of the Loshu Grid.
        
        Returns:
            A formatted analysis string
        """
        output = []
        output.append("ANALYSIS")
        output.append("=" * 40)
        output.append("")
        
        # Present numbers
        present = sorted(self.get_present_numbers())
        if present:
            output.append("PRESENT NUMBERS (Your Strengths):")
            for num in present:
                count = len(self.grid[num])
                repetition = f" (appears {count} times)" if count > 1 else ""
                output.append(f"  {num}: {self.NUMBER_MEANINGS[num]}{repetition}")
            output.append("")
        
        # Missing numbers
        missing = sorted(self.get_missing_numbers())
        if missing:
            output.append("MISSING NUMBERS (Areas for Development):")
            for num in missing:
                output.append(f"  {num}: {self.NUMBER_MEANINGS[num]}")
            output.append("")
        
        # Repeated numbers
        repeated = self.get_repeated_numbers()
        if repeated:
            output.append("REPEATED NUMBERS (Dominant Traits):")
            for num in sorted(repeated.keys()):
                count = repeated[num]
                output.append(f"  {num}: {self.NUMBER_MEANINGS[num]} (appears {count} times)")
                if count >= 3:
                    output.append(f"      Warning: This trait may be overexpressed")
            output.append("")
        
        # Summary
        output.append("SUMMARY:")
        output.append(f"  Total unique numbers: {len(present)}/9")
        output.append(f"  Missing numbers: {len(missing)}")
        output.append(f"  Repeated numbers: {len(repeated)}")
        output.append("")
        
        return "\n".join(output)
    
    def get_full_report(self) -> str:
        """
        Generate a complete Loshu Grid report.
        
        Returns:
            Complete formatted report with grid and analysis
        """
        return self.display_grid() + "\n" + self.get_analysis()


def validate_date(date_str: str) -> bool:
    """
    Validate if the date string is in a valid format.
    
    Args:
        date_str: Date string to validate
        
    Returns:
        True if valid, False otherwise
    """
    formats = ['%d/%m/%Y', '%d-%m-%Y', '%d.%m.%Y']
    for fmt in formats:
        try:
            datetime.strptime(date_str, fmt)
            return True
        except ValueError:
            continue
    return False


def main():
    """Main entry point for the CLI application."""
    print("=" * 50)
    print("LOSHU GRID NUMEROLOGY CALCULATOR")
    print("=" * 50)
    print()
    print("Enter your birth date to generate your Loshu Grid.")
    print("Supported formats: DD/MM/YYYY, DD-MM-YYYY, DD.MM.YYYY")
    print()
    
    while True:
        birth_date = input("Enter birth date (or 'quit' to exit): ").strip()
        
        if birth_date.lower() in ['quit', 'exit', 'q']:
            print("Thank you for using Loshu Grid Calculator!")
            break
        
        if not validate_date(birth_date):
            print("Invalid date format. Please use DD/MM/YYYY, DD-MM-YYYY, or DD.MM.YYYY")
            print()
            continue
        
        # Generate and display the Loshu Grid
        grid = LoshuGrid(birth_date)
        print()
        print(grid.get_full_report())
        print()
        
        # Ask if user wants to calculate another
        another = input("Calculate another? (y/n): ").strip().lower()
        if another not in ['y', 'yes']:
            print("Thank you for using Loshu Grid Calculator!")
            break
        print()


if __name__ == "__main__":
    main()
