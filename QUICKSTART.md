# Quick Start Guide - Loshu Grid Calculator

## Installation
```bash
git clone https://github.com/samayhuf-star/Samay-Numerology-Loshu.git
cd Samay-Numerology-Loshu
```

## Basic Usage

### Interactive Mode
```bash
python3 loshu_grid.py
```

### Examples
```bash
python3 examples.py
```

### Run Tests
```bash
python3 -m unittest test_loshu_grid.py -v
```

## Quick API Reference

```python
from loshu_grid import LoshuGrid

# Create grid
grid = LoshuGrid("15/03/1990")

# Get information
grid.get_present_numbers()    # Returns: set of present numbers
grid.get_missing_numbers()    # Returns: set of missing numbers  
grid.get_repeated_numbers()   # Returns: dict {number: count}

# Display
print(grid.display_grid())    # Shows 3x3 grid
print(grid.get_analysis())    # Shows detailed analysis
print(grid.get_full_report()) # Shows complete report
```

## Supported Date Formats
- `DD/MM/YYYY` (e.g., 15/03/1990)
- `DD-MM-YYYY` (e.g., 15-03-1990)
- `DD.MM.YYYY` (e.g., 15.03.1990)

## Understanding Your Grid

### Grid Layout
```
4 9 2
3 5 7  
8 1 6
```

### Number Meanings
1. Leadership & Career
2. Emotions & Relationships
3. Creativity & Expression
4. Stability & Hard Work
5. Balance & Freedom
6. Responsibility & Family
7. Spirituality & Wisdom
8. Power & Knowledge
9. Compassion & Humanitarianism

### Interpretation
- **Present**: Your natural strengths
- **Missing**: Areas to develop (karmic lessons)
- **Repeated (2x)**: Strong traits
- **Repeated (3+ times)**: May be overexpressed

## Example Output
```
Birth Date: 15/03/1990

Grid:
  -   |  9(2) |   -  
  3   |   5   |   -  
  -   |  1(2) |   -  

Analysis:
• Present: 1, 3, 5, 9 (Strengths)
• Missing: 2, 4, 6, 7, 8 (Areas for growth)
• Repeated: 1(×2), 9(×2) (Dominant traits)
```

## Need Help?
See [README.md](README.md) for full documentation.
