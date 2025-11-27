#!/usr/bin/env python3
"""
Tests pour valider les exemples de code dans la documentation
"""

import unittest
import os
import re
from pathlib import Path

def find_markdown_files(root_dir):
    """Trouve tous les fichiers Markdown"""
    md_files = []
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if not d.startswith('MML-')]
        dirs[:] = [d for d in dirs if d not in ['scripts', 'tests']]
        for file in files:
            if file.endswith('.md'):
                md_files.append(os.path.join(root, file))
    return md_files

def extract_mml_examples(content):
    """Extrait les exemples MML"""
    examples = []
    lines = content.split('\n')
    in_code_block = False
    code_block_content = []
    
    for line in lines:
        if line.startswith('```'):
            if not in_code_block:
                in_code_block = True
                code_block_content = []
            else:
                if code_block_content:
                    examples.append('\n'.join(code_block_content))
                in_code_block = False
        elif in_code_block:
            code_block_content.append(line)
    
    return examples

def validate_mml_syntax(mml_text):
    """Valide la syntaxe MML basique"""
    if not mml_text.strip():
        return False, "Texte vide"
    
    lines = mml_text.strip().split('\n')
    valid_tags = ['T:', 'H:', 'P:', 'M:', 'L:', 'IMG:', 'C:', 'Q:', 'CFG:', 'PKT:', 'HASH:', 'SIGN:', 'ENCRYPT:']
    
    for line in lines:
        if not line.strip():
            continue
        # Vérifier qu'il y a au moins un ':'
        if ':' not in line:
            return False, f"Ligne sans ':' : {line[:50]}"
        
        tag_part = line.split(':')[0]
        # Vérifier que la balise est valide ou commence par un chiffre (MMLC)
        if not tag_part.isdigit() and tag_part not in [t.rstrip(':') for t in valid_tags]:
            # Peut être une balise MMLC (chiffre)
            if not tag_part.isdigit():
                return False, f"Balise invalide : {tag_part}"
    
    return True, "OK"

class TestDocumentationExamples(unittest.TestCase):
    """Tests pour valider les exemples dans la documentation"""
    
    def test_all_examples_valid(self):
        """Test que tous les exemples MML sont valides"""
        root_dir = Path(__file__).parent.parent
        md_files = find_markdown_files(str(root_dir))
        
        invalid_examples = []
        
        for md_file in md_files:
            try:
                with open(md_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                    examples = extract_mml_examples(content)
                    
                    for example in examples:
                        # Vérifier si c'est un exemple MML
                        if any(tag in example for tag in ['T:', 'H:', 'P:', 'M:', '1:', '2:', '3:', 'HASH:', 'SIGN:', 'ENCRYPT:']):
                            is_valid, message = validate_mml_syntax(example)
                            if not is_valid:
                                invalid_examples.append({
                                    'file': md_file,
                                    'example': example[:100],
                                    'error': message
                                })
            except Exception as e:
                invalid_examples.append({
                    'file': md_file,
                    'example': None,
                    'error': str(e)
                })
        
        if invalid_examples:
            for invalid in invalid_examples:
                print(f"\nFichier: {invalid['file']}")
                print(f"Erreur: {invalid['error']}")
                if invalid['example']:
                    print(f"Exemple: {invalid['example']}...")
        
        self.assertEqual(len(invalid_examples), 0, f"{len(invalid_examples)} exemples invalides trouvés")

if __name__ == '__main__':
    unittest.main()

