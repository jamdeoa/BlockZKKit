# test_blockzkkit.py
"""
Tests for BlockZKKit module.
"""

import unittest
from blockzkkit import BlockZKKit

class TestBlockZKKit(unittest.TestCase):
    """Test cases for BlockZKKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockZKKit()
        self.assertIsInstance(instance, BlockZKKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockZKKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
