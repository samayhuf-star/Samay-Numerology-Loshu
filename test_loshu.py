"""
Unit tests for the Loshu Numerology Calculator
"""

import unittest
from loshu import LoshuGrid, validate_date


class TestLoshuGrid(unittest.TestCase):
    """Test cases for LoshuGrid class."""
    
    def test_extract_digits(self):
        """Test digit extraction from birth date."""
        grid = LoshuGrid("15-08-1995")
        # Should extract: 1, 5, 8, 1, 9, 9, 5 (excluding zero)
        expected = [1, 5, 8, 1, 9, 9, 5]
        self.assertEqual(grid.digits, expected)
    
    def test_extract_digits_with_zeros(self):
        """Test that zeros are excluded."""
        grid = LoshuGrid("10-01-2000")
        # Should extract: 1, 1, 2 (excluding all zeros)
        expected = [1, 1, 2]
        self.assertEqual(grid.digits, expected)
    
    def test_different_date_formats(self):
        """Test different date format separators."""
        grid1 = LoshuGrid("15-08-1995")
        grid2 = LoshuGrid("15/08/1995")
        grid3 = LoshuGrid("15.08.1995")
        
        # All should extract the same digits
        self.assertEqual(grid1.digits, grid2.digits)
        self.assertEqual(grid2.digits, grid3.digits)
    
    def test_get_present_numbers(self):
        """Test getting present numbers."""
        grid = LoshuGrid("15-08-1995")
        present = grid.get_present_numbers()
        expected = [1, 5, 8, 9]
        self.assertEqual(present, expected)
    
    def test_get_missing_numbers(self):
        """Test getting missing numbers."""
        grid = LoshuGrid("15-08-1995")
        missing = grid.get_missing_numbers()
        expected = [2, 3, 4, 6, 7]
        self.assertEqual(missing, expected)
    
    def test_get_repeated_numbers(self):
        """Test getting repeated numbers."""
        grid = LoshuGrid("15-08-1995")
        repeated = grid.get_repeated_numbers()
        # 1, 5, 9 appear twice
        expected = [1, 5, 9]
        self.assertEqual(repeated, expected)
    
    def test_complete_grid(self):
        """Test a date with all numbers 1-9."""
        # This is a hypothetical example
        grid = LoshuGrid("12-03-1945678")  # Contains 1,2,3,4,5,6,7,8,9
        missing = grid.get_missing_numbers()
        self.assertEqual(missing, [])
    
    def test_analyze_structure(self):
        """Test that analyze returns proper structure."""
        grid = LoshuGrid("15-08-1995")
        analysis = grid.analyze()
        
        # Check that all required keys are present
        self.assertIn('birth_date', analysis)
        self.assertIn('digits', analysis)
        self.assertIn('present_numbers', analysis)
        self.assertIn('missing_numbers', analysis)
        self.assertIn('repeated_numbers', analysis)
        self.assertIn('strengths', analysis)
        self.assertIn('weaknesses', analysis)
        self.assertIn('observations', analysis)
    
    def test_analyze_strengths(self):
        """Test that repeated numbers are identified as strengths."""
        grid = LoshuGrid("11-11-1111")
        analysis = grid.analyze()
        
        # Number 1 appears 8 times, should be a strength
        self.assertTrue(len(analysis['strengths']) > 0)
        self.assertTrue(any('1' in s for s in analysis['strengths']))
    
    def test_analyze_weaknesses(self):
        """Test that missing numbers are identified as weaknesses."""
        grid = LoshuGrid("11-11-1111")
        analysis = grid.analyze()
        
        # Many numbers are missing, should have weaknesses
        self.assertTrue(len(analysis['weaknesses']) > 0)
    
    def test_grid_pattern(self):
        """Test that grid pattern is correct."""
        expected_pattern = [
            [4, 9, 2],
            [3, 5, 7],
            [8, 1, 6]
        ]
        self.assertEqual(LoshuGrid.GRID_PATTERN, expected_pattern)
    
    def test_meanings_exist(self):
        """Test that meanings exist for all numbers 1-9."""
        for i in range(1, 10):
            self.assertIn(i, LoshuGrid.MEANINGS)
            self.assertTrue(len(LoshuGrid.MEANINGS[i]) > 0)


class TestValidateDate(unittest.TestCase):
    """Test cases for date validation."""
    
    def test_valid_date_dash(self):
        """Test valid date with dashes."""
        self.assertTrue(validate_date("15-08-1995"))
    
    def test_valid_date_slash(self):
        """Test valid date with slashes."""
        self.assertTrue(validate_date("15/08/1995"))
    
    def test_valid_date_dot(self):
        """Test valid date with dots."""
        self.assertTrue(validate_date("15.08.1995"))
    
    def test_invalid_date_format(self):
        """Test invalid date format."""
        self.assertFalse(validate_date("1995-08-15"))  # Wrong order
        self.assertFalse(validate_date("15081995"))    # No separators
        self.assertFalse(validate_date("invalid"))     # Not a date
    
    def test_invalid_date_values(self):
        """Test invalid date values."""
        self.assertFalse(validate_date("32-01-1995"))  # Invalid day
        self.assertFalse(validate_date("15-13-1995"))  # Invalid month
        self.assertFalse(validate_date("29-02-1995"))  # Invalid leap year


class TestGridDisplay(unittest.TestCase):
    """Test cases for grid display functionality."""
    
    def test_grid_display_contains_header(self):
        """Test that grid display has proper header."""
        grid = LoshuGrid("15-08-1995")
        display = grid.get_grid_display()
        self.assertIn("LOSHU GRID", display)
    
    def test_grid_display_format(self):
        """Test that grid display is properly formatted."""
        grid = LoshuGrid("15-08-1995")
        display = grid.get_grid_display()
        
        # Should have multiple lines
        lines = display.split('\n')
        self.assertTrue(len(lines) > 5)
        
        # Should contain separators
        self.assertTrue(any('=' in line for line in lines))
        self.assertTrue(any('-' in line for line in lines))


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and special scenarios."""
    
    def test_all_zeros_date(self):
        """Test date with many zeros."""
        grid = LoshuGrid("10-10-2000")
        # Should only extract non-zero digits
        self.assertEqual(grid.digits, [1, 1, 2])
    
    def test_single_digit_repeated(self):
        """Test date with single digit repeated many times."""
        grid = LoshuGrid("11-11-1111")
        self.assertEqual(grid.digit_counts[1], 8)
    
    def test_no_repeated_numbers(self):
        """Test date with no repeated numbers."""
        grid = LoshuGrid("12-03-1987")
        # Digits: 1,2,3,1,9,8,7 - only 1 is repeated
        repeated = grid.get_repeated_numbers()
        self.assertEqual(repeated, [1])


if __name__ == '__main__':
    unittest.main()
