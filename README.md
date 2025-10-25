# Samay-Numerology-Loshu

A Python-based Loshu Grid numerology calculator that analyzes birth dates using the ancient Chinese Lo Shu magic square.

## What is Loshu?

The Lo Shu (洛書) is a 3x3 magic square from Chinese numerology where numbers 1-9 are arranged in a specific pattern. In Samay numerology, your birth date digits are mapped to this grid to reveal insights about your personality, strengths, and areas for development.

### The Traditional Loshu Grid Pattern:
```
4  9  2
3  5  7
8  1  6
```

Each number has a specific meaning:
- **1**: Communication, Speech, Expression
- **2**: Intuition, Mental Balance, Wisdom
- **3**: Family, Relationships, Creativity
- **4**: Wealth, Fortune, Stability
- **5**: Health, Mind, Central Balance
- **6**: Travel, Foreign Relations, Movement
- **7**: Emotions, Spiritual Growth, Introspection
- **8**: Knowledge, Education, Learning
- **9**: Fame, Recognition, Leadership

## Installation

No external dependencies required! Just Python 3.6+.

```bash
git clone https://github.com/samayhuf-star/Samay-Numerology-Loshu.git
cd Samay-Numerology-Loshu
```

## Usage

### Interactive Mode

Run the calculator interactively:

```bash
python loshu.py
```

You'll be prompted to enter your birth date in the format `DD-MM-YYYY` or `DD/MM/YYYY`.

### Example

```bash
$ python loshu.py

==================================================
  SAMAY LOSHU NUMEROLOGY CALCULATOR
==================================================

Enter your birth date (DD-MM-YYYY or DD/MM/YYYY): 15-08-1995

=========================
   LOSHU GRID ANALYSIS
=========================
  -  | 9(2)|  -  
-------------------------
  -  | 5(2)|  -  
-------------------------
  8  | 1(2)|  -  
-------------------------

Birth Date: 15-08-1995
Digits extracted: 1, 5, 8, 1, 9, 9, 5

Present Numbers: 1, 5, 8, 9
Missing Numbers: 2, 3, 4, 6, 7
Repeated Numbers: 1, 5, 9

STRENGTHS:
  ✓ Strong Communication, Speech, Expression (Number 1 appears 2 times)
  ✓ Strong Health, Mind, Central Balance (Number 5 appears 2 times)
  ✓ Strong Fame, Recognition, Leadership (Number 9 appears 2 times)

AREAS TO DEVELOP:
  ○ Need to work on Intuition, Mental Balance, Wisdom (Number 2 is missing)
  ○ Need to work on Family, Relationships, Creativity (Number 3 is missing)
  ○ Need to work on Wealth, Fortune, Stability (Number 4 is missing)
  ○ Need to work on Travel, Foreign Relations, Movement (Number 6 is missing)
  ○ Need to work on Emotions, Spiritual Growth, Introspection (Number 7 is missing)
```

### Programmatic Usage

You can also use the `LoshuGrid` class in your own Python code:

```python
from loshu import LoshuGrid

# Create a grid for a birth date
grid = LoshuGrid("15-08-1995")

# Display the analysis
grid.display_analysis()

# Or get analysis data programmatically
analysis = grid.analyze()
print(analysis['strengths'])
print(analysis['weaknesses'])
```

## Running Tests

Run the comprehensive test suite:

```bash
python -m unittest test_loshu -v
```

## Features

- ✨ Extract and analyze digits from birth dates
- 📊 Visual representation of the Loshu Grid
- 💪 Identify strengths (repeated numbers)
- 🎯 Identify areas to develop (missing numbers)
- 📈 Comprehensive numerological interpretation
- ✅ Input validation for dates
- 🧪 Comprehensive test coverage

## How It Works

1. **Digit Extraction**: The calculator extracts all non-zero digits from your birth date
2. **Grid Mapping**: Digits are mapped to their positions in the traditional Loshu grid
3. **Analysis**: 
   - Numbers appearing multiple times indicate strong areas
   - Missing numbers indicate areas needing development
   - Single occurrences are balanced traits

## License

This project is open source and available under the MIT License.

## Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## Author

Built with ❤️ for numerology enthusiasts