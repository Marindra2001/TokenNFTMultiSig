# test_tokennftmultisig.py
"""
Tests for TokenNFTMultiSig module.
"""

import unittest
from tokennftmultisig import TokenNFTMultiSig

class TestTokenNFTMultiSig(unittest.TestCase):
    """Test cases for TokenNFTMultiSig class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenNFTMultiSig()
        self.assertIsInstance(instance, TokenNFTMultiSig)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenNFTMultiSig()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
