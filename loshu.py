"""
Samay Loshu Numerology Calculator

This module implements a Loshu Grid numerology calculator based on birth dates.
The Loshu Grid is a 3x3 magic square from Chinese numerology where numbers 1-9
are arranged in a specific pattern. In Samay numerology, birth dates are used
to populate and analyze the grid.
"""

from collections import Counter
from datetime import datetime


class LoshuGrid:
    """Represents a Loshu Grid for numerological analysis."""
    
    # Traditional Loshu grid positions (1-9 mapped to grid positions)
    # Grid layout:
    #   4 9 2
    #   3 5 7
    #   8 1 6
    GRID_PATTERN = [
        [4, 9, 2],
        [3, 5, 7],
        [8, 1, 6]
    ]
    
    # Numerological meanings for each number
    MEANINGS = {
        1: "Communication, Speech, Expression",
        2: "Intuition, Mental Balance, Wisdom",
        3: "Family, Relationships, Creativity",
        4: "Wealth, Fortune, Stability",
        5: "Health, Mind, Central Balance",
        6: "Travel, Foreign Relations, Movement",
        7: "Emotions, Spiritual Growth, Introspection",
        8: "Knowledge, Education, Learning",
        9: "Fame, Recognition, Leadership"
    }
    
    def __init__(self, birth_date):
        """
        Initialize the Loshu Grid with a birth date.
        
        Args:
            birth_date: Birth date string in format 'DD-MM-YYYY' or 'DD/MM/YYYY'
        """
        self.birth_date = birth_date
        self.digits = self._extract_digits(birth_date)
        self.digit_counts = Counter(self.digits)
        
    def _extract_digits(self, date_str):
        """Extract individual digits from the birth date."""
        # Remove separators and extract only digits
        digits = [int(d) for d in date_str if d.isdigit()]
        # Filter out zeros as they're not used in Loshu
        return [d for d in digits if d != 0]
    
    def get_grid_display(self):
        """
        Generate a visual representation of the Loshu grid with counts.
        
        Returns:
            String representation of the grid
        """
        grid_lines = []
        grid_lines.append("=" * 25)
        grid_lines.append("   LOSHU GRID ANALYSIS")
        grid_lines.append("=" * 25)
        
        for row in self.GRID_PATTERN:
            row_display = []
            for num in row:
                count = self.digit_counts.get(num, 0)
                if count == 0:
                    cell = f"  -  "
                elif count == 1:
                    cell = f"  {num}  "
                else:
                    cell = f" {num}({count})"
                row_display.append(cell)
            grid_lines.append("|".join(row_display))
            grid_lines.append("-" * 25)
        
        return "\n".join(grid_lines)
    
    def get_present_numbers(self):
        """Get numbers that appear in the birth date."""
        return sorted(self.digit_counts.keys())
    
    def get_missing_numbers(self):
        """Get numbers (1-9) that don't appear in the birth date."""
        all_numbers = set(range(1, 10))
        present = set(self.digit_counts.keys())
        return sorted(all_numbers - present)
    
    def get_repeated_numbers(self):
        """Get numbers that appear more than once."""
        return sorted([num for num, count in self.digit_counts.items() if count > 1])
    
    def analyze(self):
        """
        Perform a complete numerological analysis.
        
        Returns:
            Dictionary containing analysis results
        """
        analysis = {
            'birth_date': self.birth_date,
            'digits': self.digits,
            'present_numbers': self.get_present_numbers(),
            'missing_numbers': self.get_missing_numbers(),
            'repeated_numbers': self.get_repeated_numbers(),
            'strengths': [],
            'weaknesses': [],
            'observations': []
        }
        
        # Identify strengths (repeated numbers)
        for num in self.get_repeated_numbers():
            count = self.digit_counts[num]
            analysis['strengths'].append(
                f"Strong {self.MEANINGS[num]} (Number {num} appears {count} times)"
            )
        
        # Identify weaknesses (missing numbers)
        for num in self.get_missing_numbers():
            analysis['weaknesses'].append(
                f"Need to work on {self.MEANINGS[num]} (Number {num} is missing)"
            )
        
        # Special observations
        if len(self.get_present_numbers()) == 9:
            analysis['observations'].append("Complete grid - all numbers present!")
        
        if len(self.get_missing_numbers()) > 5:
            analysis['observations'].append("Many missing numbers - focus on personal development")
        
        if len(self.get_repeated_numbers()) > 3:
            analysis['observations'].append("Multiple strong areas - good balance of strengths")
        
        return analysis
    
    def display_analysis(self):
        """Display a formatted analysis report."""
        print(self.get_grid_display())
        print()
        
        analysis = self.analyze()
        
        print(f"Birth Date: {analysis['birth_date']}")
        print(f"Digits extracted: {', '.join(map(str, analysis['digits']))}")
        print()
        
        print("Present Numbers:", ', '.join(map(str, analysis['present_numbers'])) or "None")
        print("Missing Numbers:", ', '.join(map(str, analysis['missing_numbers'])) or "None")
        print("Repeated Numbers:", ', '.join(map(str, analysis['repeated_numbers'])) or "None")
        print()
        
        if analysis['strengths']:
            print("STRENGTHS:")
            for strength in analysis['strengths']:
                print(f"  ✓ {strength}")
            print()
        
        if analysis['weaknesses']:
            print("AREAS TO DEVELOP:")
            for weakness in analysis['weaknesses']:
                print(f"  ○ {weakness}")
            print()
        
        if analysis['observations']:
            print("OBSERVATIONS:")
            for obs in analysis['observations']:
                print(f"  • {obs}")
            print()


def validate_date(date_str):
    """Validate and parse a date string."""
    # Try different date formats
    formats = ['%d-%m-%Y', '%d/%m/%Y', '%d.%m.%Y']
    
    for fmt in formats:
        try:
            datetime.strptime(date_str, fmt)
            return True
        except ValueError:
            continue
    
    return False


def main():
    """Main function to run the Loshu calculator interactively."""
    print("=" * 50)
    print("  SAMAY LOSHU NUMEROLOGY CALCULATOR")
    print("=" * 50)
    print()
    print("Welcome! This tool analyzes your birth date using")
    print("the ancient Loshu Grid from Chinese numerology.")
    print()
    
    while True:
        date_input = input("Enter your birth date (DD-MM-YYYY or DD/MM/YYYY): ").strip()
        
        if not date_input:
            print("Please enter a valid date.")
            continue
        
        if not validate_date(date_input):
            print("Invalid date format. Please use DD-MM-YYYY or DD/MM/YYYY")
            continue
        
        break
    
    print()
    grid = LoshuGrid(date_input)
    grid.display_analysis()
    
    print("=" * 50)
    print("Thank you for using Samay Loshu Numerology Calculator!")
    print("=" * 50)


if __name__ == "__main__":
    main()
