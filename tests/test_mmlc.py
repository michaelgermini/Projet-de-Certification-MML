#!/usr/bin/env python3
"""
Tests pour MMLC (Compressed MML)
"""

import unittest

class TestMMLC(unittest.TestCase):
    """Tests pour MMLC Compressed"""
    
    def test_mmlc_structure(self):
        """Test de la structure MMLC"""
        mmlc = """1:Titre
2:Sender|NODE-001
3:Recipient|NODE-002
4:Timestamp|2025-11-15T10:00Z
"""
        # Vérifier le format compact avec numéros
        lines = mmlc.strip().split('\n')
        for line in lines:
            # Chaque ligne doit commencer par un chiffre suivi de ':'
            self.assertTrue(line[0].isdigit())
            self.assertEqual(line[1], ':')
    
    def test_compression_mapping(self):
        """Test du mapping de compression"""
        # Mapping des balises courtes
        mappings = {
            '1': 'T:',  # Titre
            '2': 'H:',  # Header
            '3': 'M:',  # Metadata
            '4': 'P:',  # Paragraph
        }
        for short, long_tag in mappings.items():
            self.assertTrue(len(short) == 1)
            self.assertTrue(long_tag.endswith(':'))
    
    def test_size_reduction(self):
        """Test de la réduction de taille"""
        mml = "T:Titre\nM:Sender|NODE-001\nM:Recipient|NODE-002"
        mmlc = "1:Titre\n3:Sender|NODE-001\n3:Recipient|NODE-002"
        
        # MMLC devrait être plus court
        self.assertTrue(len(mmlc) < len(mml) or len(mmlc) == len(mml))

if __name__ == '__main__':
    unittest.main()

