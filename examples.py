"""
Example usage of the Loshu Grid calculator
"""

from loshu import LoshuGrid

# Example 1: Basic usage
print("Example 1: Basic Analysis")
print("-" * 50)
grid1 = LoshuGrid("15-08-1995")
grid1.display_analysis()

print("\n" + "=" * 50 + "\n")

# Example 2: Accessing analysis data programmatically
print("Example 2: Programmatic Access")
print("-" * 50)
grid2 = LoshuGrid("21-12-1990")
analysis = grid2.analyze()

print(f"Birth Date: {analysis['birth_date']}")
print(f"\nNumbers Present: {analysis['present_numbers']}")
print(f"Numbers Missing: {analysis['missing_numbers']}")
print(f"Repeated Numbers: {analysis['repeated_numbers']}")

print("\nStrengths:")
for strength in analysis['strengths']:
    print(f"  • {strength}")

print("\nAreas to Develop:")
for weakness in analysis['weaknesses']:
    print(f"  • {weakness}")

print("\n" + "=" * 50 + "\n")

# Example 3: Different date formats
print("Example 3: Different Date Formats")
print("-" * 50)
date_formats = ["01-01-2000", "01/01/2000", "01.01.2000"]

for date in date_formats:
    grid = LoshuGrid(date)
    print(f"{date}: Digits = {grid.digits}")

print("\n" + "=" * 50 + "\n")

# Example 4: Complete grid (all numbers present)
print("Example 4: Date with All Numbers")
print("-" * 50)
grid4 = LoshuGrid("12-03-1945678")  # Contains all digits 1-9
analysis4 = grid4.analyze()

if not analysis4['missing_numbers']:
    print("✨ Complete Loshu Grid! All numbers 1-9 are present.")
    print(f"Present numbers: {analysis4['present_numbers']}")
else:
    print(f"Present: {analysis4['present_numbers']}")
    print(f"Missing: {analysis4['missing_numbers']}")

print("\n" + "=" * 50 + "\n")

# Example 5: Grid visualization only
print("Example 5: Grid Visualization Only")
print("-" * 50)
grid5 = LoshuGrid("07-07-1977")
print(grid5.get_grid_display())
