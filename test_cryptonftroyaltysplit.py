# test_cryptonftroyaltysplit.py
"""
Tests for CryptoNFTRoyaltySplit module.
"""

import unittest
from cryptonftroyaltysplit import CryptoNFTRoyaltySplit

class TestCryptoNFTRoyaltySplit(unittest.TestCase):
    """Test cases for CryptoNFTRoyaltySplit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTRoyaltySplit()
        self.assertIsInstance(instance, CryptoNFTRoyaltySplit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTRoyaltySplit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
