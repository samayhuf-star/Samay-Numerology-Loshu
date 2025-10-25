#!/usr/bin/env python3
"""
Unit tests for Loshu Grid Numerology Calculator
"""

import unittest
from loshu_grid import LoshuGrid, validate_date


class TestLoshuGrid(unittest.TestCase):
    """Test cases for LoshuGrid class."""
    
    def test_digit_extraction(self):
        """Test extraction of digits from birth date."""
        grid = LoshuGrid("15/03/1990")
        # Should extract: 1, 5, 3, 1, 9, 9 (zeros excluded)
        self.assertEqual(sorted(grid.digits), [1, 1, 3, 5, 9, 9])
    
    def test_digit_extraction_different_format(self):
        """Test digit extraction with different date formats."""
        grid1 = LoshuGrid("15/03/1990")
        grid2 = LoshuGrid("15-03-1990")
        grid3 = LoshuGrid("15.03.1990")
        
        self.assertEqual(grid1.digits, grid2.digits)
        self.assertEqual(grid1.digits, grid3.digits)
    
    def test_grid_creation(self):
        """Test grid creation from birth date."""
        grid = LoshuGrid("15/03/1990")
        
        # Check that 1 appears twice
        self.assertEqual(len(grid.grid[1]), 2)
        # Check that 3 appears once
        self.assertEqual(len(grid.grid[3]), 1)
        # Check that 5 appears once
        self.assertEqual(len(grid.grid[5]), 1)
        # Check that 9 appears twice
        self.assertEqual(len(grid.grid[9]), 2)
        # Check that 2 is missing
        self.assertEqual(len(grid.grid[2]), 0)
    
    def test_present_numbers(self):
        """Test identification of present numbers."""
        grid = LoshuGrid("15/03/1990")
        present = grid.get_present_numbers()
        
        self.assertIn(1, present)
        self.assertIn(3, present)
        self.assertIn(5, present)
        self.assertIn(9, present)
        self.assertNotIn(2, present)
        self.assertNotIn(4, present)
    
    def test_missing_numbers(self):
        """Test identification of missing numbers."""
        grid = LoshuGrid("15/03/1990")
        missing = grid.get_missing_numbers()
        
        # Numbers 2, 4, 6, 7, 8 should be missing
        self.assertIn(2, missing)
        self.assertIn(4, missing)
        self.assertIn(6, missing)
        self.assertIn(7, missing)
        self.assertIn(8, missing)
        self.assertEqual(len(missing), 5)
    
    def test_repeated_numbers(self):
        """Test identification of repeated numbers."""
        grid = LoshuGrid("15/03/1990")
        repeated = grid.get_repeated_numbers()
        
        # 1 and 9 appear twice
        self.assertIn(1, repeated)
        self.assertIn(9, repeated)
        self.assertEqual(repeated[1], 2)
        self.assertEqual(repeated[9], 2)
    
    def test_all_numbers_present(self):
        """Test with a date containing all numbers 1-9."""
        grid = LoshuGrid("23/04/1987")
        # Digits: 2, 3, 4, 1, 9, 8, 7
        present = grid.get_present_numbers()
        missing = grid.get_missing_numbers()
        
        self.assertEqual(len(present), 7)
        self.assertIn(5, missing)  # 5 and 6 are missing
        self.assertIn(6, missing)
    
    def test_multiple_repetitions(self):
        """Test with numbers appearing multiple times."""
        grid = LoshuGrid("11/11/1111")
        repeated = grid.get_repeated_numbers()
        
        # 1 should appear 8 times
        self.assertIn(1, repeated)
        self.assertEqual(repeated[1], 8)
    
    def test_zeros_excluded(self):
        """Test that zeros are properly excluded."""
        grid = LoshuGrid("10/10/2000")
        # Should extract: 1, 1, 2 (all zeros excluded)
        self.assertEqual(sorted(grid.digits), [1, 1, 2])
    
    def test_display_grid(self):
        """Test that grid display generates output."""
        grid = LoshuGrid("15/03/1990")
        display = grid.display_grid()
        
        self.assertIn("LOSHU GRID", display)
        self.assertIn("15/03/1990", display)
        self.assertIsInstance(display, str)
        self.assertTrue(len(display) > 0)
    
    def test_analysis(self):
        """Test that analysis generates output."""
        grid = LoshuGrid("15/03/1990")
        analysis = grid.get_analysis()
        
        self.assertIn("ANALYSIS", analysis)
        self.assertIn("PRESENT NUMBERS", analysis)
        self.assertIn("MISSING NUMBERS", analysis)
        self.assertIsInstance(analysis, str)
        self.assertTrue(len(analysis) > 0)
    
    def test_full_report(self):
        """Test that full report combines grid and analysis."""
        grid = LoshuGrid("15/03/1990")
        report = grid.get_full_report()
        
        self.assertIn("LOSHU GRID", report)
        self.assertIn("ANALYSIS", report)
        self.assertIsInstance(report, str)


class TestValidateDate(unittest.TestCase):
    """Test cases for date validation function."""
    
    def test_valid_date_slash(self):
        """Test valid date with slashes."""
        self.assertTrue(validate_date("15/03/1990"))
        self.assertTrue(validate_date("01/01/2000"))
        self.assertTrue(validate_date("31/12/1999"))
    
    def test_valid_date_dash(self):
        """Test valid date with dashes."""
        self.assertTrue(validate_date("15-03-1990"))
        self.assertTrue(validate_date("01-01-2000"))
        self.assertTrue(validate_date("31-12-1999"))
    
    def test_valid_date_dot(self):
        """Test valid date with dots."""
        self.assertTrue(validate_date("15.03.1990"))
        self.assertTrue(validate_date("01.01.2000"))
        self.assertTrue(validate_date("31.12.1999"))
    
    def test_invalid_date_format(self):
        """Test invalid date formats."""
        self.assertFalse(validate_date("1990/03/15"))  # Wrong order
        self.assertFalse(validate_date("15-3-90"))     # 2-digit year
        self.assertFalse(validate_date("invalid"))     # Not a date
        self.assertFalse(validate_date(""))            # Empty string
    
    def test_invalid_date_values(self):
        """Test invalid date values."""
        self.assertFalse(validate_date("32/01/2000"))  # Invalid day
        self.assertFalse(validate_date("15/13/2000"))  # Invalid month
        self.assertFalse(validate_date("29/02/2001"))  # Invalid leap year


class TestLoshuGridNumberMeanings(unittest.TestCase):
    """Test that all numbers have meanings defined."""
    
    def test_all_numbers_have_meanings(self):
        """Test that meanings exist for numbers 1-9."""
        grid = LoshuGrid("01/01/2000")
        
        for num in range(1, 10):
            self.assertIn(num, grid.NUMBER_MEANINGS)
            self.assertIsInstance(grid.NUMBER_MEANINGS[num], str)
            self.assertTrue(len(grid.NUMBER_MEANINGS[num]) > 0)


if __name__ == "__main__":
    unittest.main()
