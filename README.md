# Samay Loshu Grid Numerology Calculator

A Python-based Loshu Grid numerology calculator that analyzes your birth date to reveal insights about your personality, strengths, and areas for development.

## What is Loshu Grid Numerology?

The Loshu Grid (also known as Lo Shu Square or Magic Square) is an ancient Chinese numerology system over 4,000 years old. It uses a 3×3 grid to analyze personality traits and life patterns based on your birth date. Each number from 1 to 9 has specific meanings and is positioned in a traditional pattern:

```
4 9 2
3 5 7
8 1 6
```

## Features

- ✨ Extract and analyze digits from birth dates
- 🎯 Identify present numbers (strengths)
- 📊 Identify missing numbers (areas for development)
- 🔁 Identify repeated numbers (dominant traits)
- 📋 Generate comprehensive numerology reports
- 💻 Interactive command-line interface
- ✅ Support for multiple date formats (DD/MM/YYYY, DD-MM-YYYY, DD.MM.YYYY)

## Installation

No external dependencies required! This calculator uses only Python standard library.

```bash
git clone https://github.com/samayhuf-star/Samay-Numerology-Loshu.git
cd Samay-Numerology-Loshu
```

## Usage

### Interactive Mode

Run the calculator in interactive mode:

```bash
python3 loshu_grid.py
```

Follow the prompts to enter your birth date and view your personalized Loshu Grid analysis.

### As a Python Module

You can also use the `LoshuGrid` class in your own Python scripts:

```python
from loshu_grid import LoshuGrid

# Create a Loshu Grid for a birth date
grid = LoshuGrid("15/03/1990")

# Display the grid
print(grid.display_grid())

# Get detailed analysis
print(grid.get_analysis())

# Get full report
print(grid.get_full_report())

# Access specific information
present = grid.get_present_numbers()
missing = grid.get_missing_numbers()
repeated = grid.get_repeated_numbers()
```

## Example Output

```
========================================
LOSHU GRID NUMEROLOGY CHART
Birth Date: 15/03/1990
========================================

  -   |  9(2) |   -  
----------------------------------------
  3   |   5   |   -  
----------------------------------------
  -   |  1(2) |   -  
----------------------------------------

ANALYSIS
========================================

PRESENT NUMBERS (Your Strengths):
  1: Leadership, Career, Independence (appears 2 times)
  3: Creativity, Imagination, Expression
  5: Balance, Freedom, Adaptability
  9: Compassion, Humanitarianism, Global View (appears 2 times)

MISSING NUMBERS (Areas for Development):
  2: Emotions, Relationships, Intuition
  4: Stability, Hard Work, Discipline
  6: Responsibility, Family, Care
  7: Spirituality, Wisdom, Introspection
  8: Power, Knowledge, Ambition

REPEATED NUMBERS (Dominant Traits):
  1: Leadership, Career, Independence (appears 2 times)
  9: Compassion, Humanitarianism, Global View (appears 2 times)

SUMMARY:
  Total unique numbers: 4/9
  Missing numbers: 5
  Repeated numbers: 2
```

## Number Meanings

| Number | Life Area | Traits |
|--------|-----------|--------|
| 1 | Career, Independence | Leadership, Initiative |
| 2 | Relationships, Emotion | Sensitivity, Intuition |
| 3 | Creativity, Expression | Imagination, Joy |
| 4 | Stability, Hard Work | Discipline, Organization |
| 5 | Balance, Change | Adaptability, Freedom |
| 6 | Responsibility, Family | Nurturing, Care |
| 7 | Spirituality, Wisdom | Insight, Introspection |
| 8 | Power, Motivation | Ambition, Knowledge |
| 9 | Compassion, Global View | Humanitarianism |

## Running Tests

To run the comprehensive test suite:

```bash
python3 -m unittest test_loshu_grid.py -v
```

All tests should pass successfully.

## How It Works

1. **Extract Digits**: All digits from your birth date are extracted (zeros are excluded)
2. **Create Grid**: Digits are placed in their corresponding positions in the 3×3 grid
3. **Analysis**: The calculator identifies:
   - Present numbers (your natural strengths)
   - Missing numbers (areas requiring conscious development)
   - Repeated numbers (dominant traits that may be overexpressed)

## Interpretation Guide

- **Present Numbers**: Indicate your natural abilities and strengths
- **Missing Numbers**: Represent "karmic lessons" or areas for personal growth
- **Repeated Numbers**: Show dominant characteristics; if a number appears 3+ times, it may be overexpressed
- **Empty Grid Cells**: Shown as "-" in the display

## Requirements

- Python 3.6 or higher
- No external dependencies

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## License

This project is open source and available for educational and personal use.

## Acknowledgments

Based on the ancient Chinese Loshu Grid system, used in numerology and Feng Shui for thousands of years.