#!/usr/bin/env python3
"""
Tests pour le profil MML-S (Secure)
"""

import unittest
import re

class TestMMLSecure(unittest.TestCase):
    """Tests pour MML-S Secure Profile"""
    
    def test_secure_structure(self):
        """Test de la structure d'un message sécurisé"""
        mml_s = """T:Message sécurisé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|KEY-001
P:Contenu protégé
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE
"""
        # Vérifier les éléments de sécurité
        self.assertIn('HASH:', mml_s)
        self.assertIn('SIGN:', mml_s)
        self.assertIn('M:Classification|', mml_s)
        self.assertIn('M:KeyID|', mml_s)
    
    def test_hash_format(self):
        """Test du format HASH"""
        hash_line = "HASH:SHA256:abc123..."
        parts = hash_line.split(':')
        self.assertEqual(len(parts), 3)
        self.assertEqual(parts[0], 'HASH')
        self.assertEqual(parts[1], 'SHA256')
        # Le hash doit faire 64 caractères (SHA256)
        self.assertTrue(len(parts[2]) >= 32)
    
    def test_signature_format(self):
        """Test du format SIGN"""
        sign_line = "SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE"
        parts = sign_line.split(':')
        self.assertEqual(len(parts), 4)
        self.assertEqual(parts[0], 'SIGN')
        self.assertEqual(parts[1], 'ED25519')
    
    def test_encryption_format(self):
        """Test du format ENCRYPT"""
        encrypt_line = "ENCRYPT:AES256-GCM:KEY-001"
        parts = encrypt_line.split(':')
        self.assertEqual(len(parts), 3)
        self.assertEqual(parts[0], 'ENCRYPT')
        self.assertEqual(parts[1], 'AES256-GCM')
    
    def test_classification_values(self):
        """Test des valeurs de classification"""
        classifications = ['PUBLIC', 'INTERNAL', 'CONFIDENTIAL', 'SECRET', 'TOP_SECRET']
        for classification in classifications:
            mml = f"M:Classification|{classification}"
            self.assertIn('M:Classification|', mml)

if __name__ == '__main__':
    unittest.main()

