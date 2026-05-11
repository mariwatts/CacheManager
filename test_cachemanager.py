# test_cachemanager.py
"""
Tests for CacheManager module.
"""

import unittest
from cachemanager import CacheManager

class TestCacheManager(unittest.TestCase):
    """Test cases for CacheManager class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CacheManager()
        self.assertIsInstance(instance, CacheManager)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CacheManager()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
