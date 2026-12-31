# test_supabasejs.py
"""
Tests for supabasejs module.
"""

import unittest
from supabasejs import supabasejs

class Testsupabasejs(unittest.TestCase):
    """Test cases for supabasejs class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = supabasejs()
        self.assertIsInstance(instance, supabasejs)
        
    def test_run_method(self):
        """Test the run method."""
        instance = supabasejs()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
