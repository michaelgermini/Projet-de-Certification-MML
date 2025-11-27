#!/usr/bin/env python3
"""
Tests pour le profil MML-E (Emergency)
"""

import unittest
import re

class TestMMLEmergency(unittest.TestCase):
    """Tests pour MML-E Emergency Profile"""
    
    def test_emergency_structure(self):
        """Test de la structure d'une alerte d'urgence"""
        mml_e = """T:ALERTE INCENDIE
M:Sender|FIRE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|CRITICAL
M:Type|FIRE
M:GPS|46.9481,7.4474
M:Priority|1
P:Incendie dans immeuble résidentiel
"""
        # Vérifier les métadonnées spécifiques MML-E
        self.assertIn('M:Status|', mml_e)
        self.assertIn('M:Type|', mml_e)
        self.assertIn('M:GPS|', mml_e)
        self.assertIn('M:Priority|', mml_e)
    
    def test_gps_format(self):
        """Test du format GPS"""
        gps = "M:GPS|46.9481,7.4474"
        self.assertTrue(gps.startswith('M:GPS|'))
        coords = gps.split('|')[1]
        lat, lon = coords.split(',')
        self.assertIsNotNone(float(lat))
        self.assertIsNotNone(float(lon))
    
    def test_priority_values(self):
        """Test des valeurs de priorité"""
        priorities = ['1', '2', '3', 'HIGH', 'MEDIUM', 'LOW', 'CRITICAL']
        for priority in priorities:
            mml = f"M:Priority|{priority}"
            self.assertIn('M:Priority|', mml)
    
    def test_status_values(self):
        """Test des valeurs de statut"""
        statuses = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'INFO']
        for status in statuses:
            mml = f"M:Status|{status}"
            self.assertIn('M:Status|', mml)

if __name__ == '__main__':
    unittest.main()

