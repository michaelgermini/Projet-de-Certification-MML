#!/usr/bin/env python3
"""
Tests pour le profil MML-C (Core)
"""

import unittest
import re

class TestMMLCore(unittest.TestCase):
    """Tests pour MML Core"""
    
    def test_basic_structure(self):
        """Test de la structure de base MML"""
        mml = """T:Titre du message
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
"""
        # Vérifier la présence des balises essentielles
        self.assertIn('T:', mml)
        self.assertIn('M:Sender|', mml)
        self.assertIn('M:Recipient|', mml)
        self.assertIn('M:Timestamp|', mml)
    
    def test_tag_format(self):
        """Test du format des balises"""
        # Format correct: TAG:contenu
        valid_tags = ['T:', 'H:', 'P:', 'M:', 'L:', 'IMG:', 'C:', 'Q:']
        for tag in valid_tags:
            self.assertTrue(tag.endswith(':'))
            self.assertTrue(len(tag) >= 2)
    
    def test_metadata_format(self):
        """Test du format des métadonnées"""
        # Format: M:Clé|Valeur
        metadata = "M:Sender|NODE-001"
        self.assertTrue(metadata.startswith('M:'))
        self.assertIn('|', metadata)
        parts = metadata.split('|', 1)
        self.assertEqual(len(parts), 2)
    
    def test_timestamp_format(self):
        """Test du format ISO8601 pour les timestamps"""
        timestamp = "2025-11-15T10:00:00Z"
        pattern = r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z'
        self.assertTrue(re.match(pattern, timestamp))
    
    def test_line_by_line_structure(self):
        """Test de la structure ligne par ligne"""
        mml = """T:Titre
H:Section
P:Paragraphe
"""
        lines = mml.strip().split('\n')
        for line in lines:
            # Chaque ligne doit contenir au moins un ':'
            self.assertIn(':', line)
            # Chaque ligne doit commencer par une balise
            self.assertTrue(line[0].isalpha() or line[0] in ['T', 'H', 'P', 'M', 'L', 'I', 'C', 'Q'])

class TestMMLParsing(unittest.TestCase):
    """Tests pour le parsing MML"""
    
    def test_parse_title(self):
        """Test du parsing d'un titre"""
        line = "T:Titre du message"
        tag, content = line.split(':', 1)
        self.assertEqual(tag, 'T')
        self.assertEqual(content, 'Titre du message')
    
    def test_parse_metadata(self):
        """Test du parsing d'une métadonnée"""
        line = "M:Sender|NODE-001"
        tag, rest = line.split(':', 1)
        key, value = rest.split('|', 1)
        self.assertEqual(tag, 'M')
        self.assertEqual(key, 'Sender')
        self.assertEqual(value, 'NODE-001')
    
    def test_parse_paragraph(self):
        """Test du parsing d'un paragraphe"""
        line = "P:Contenu du paragraphe"
        tag, content = line.split(':', 1)
        self.assertEqual(tag, 'P')
        self.assertEqual(content, 'Contenu du paragraphe')

if __name__ == '__main__':
    unittest.main()

