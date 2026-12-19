# test_chainnftlink.py
"""
Tests for ChainNFTLink module.
"""

import unittest
from chainnftlink import ChainNFTLink

class TestChainNFTLink(unittest.TestCase):
    """Test cases for ChainNFTLink class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTLink()
        self.assertIsInstance(instance, ChainNFTLink)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTLink()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
