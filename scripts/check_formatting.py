#!/usr/bin/env python3
"""
Script de vérification du formatage uniforme des fichiers Markdown
"""

import os
import re
from pathlib import Path

def find_markdown_files(root_dir):
    """Trouve tous les fichiers Markdown dans le répertoire"""
    md_files = []
    for root, dirs, files in os.walk(root_dir):
        # Ignorer les dossiers MML-*
        dirs[:] = [d for d in dirs if not d.startswith('MML-')]
        for file in files:
            if file.endswith('.md'):
                md_files.append(os.path.join(root, file))
    return md_files

def check_header_format(content, file_path):
    """Vérifie le format des en-têtes"""
    issues = []
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        # Vérifier les en-têtes de niveau 1
        if line.startswith('# ') and not line.startswith('# '):
            issues.append(f"Ligne {i}: En-tête H1 doit commencer par '# '")
        
        # Vérifier les en-têtes de niveau 2
        if line.startswith('## ') and len(line) > 3:
            # Vérifier qu'il n'y a pas d'espace après ##
            if not line[3].isalnum() and line[3] != ' ':
                issues.append(f"Ligne {i}: Format d'en-tête H2 incorrect")
    
    return issues

def check_code_blocks(content, file_path):
    """Vérifie le formatage des blocs de code"""
    issues = []
    lines = content.split('\n')
    in_code_block = False
    code_block_lang = None
    
    for i, line in enumerate(lines, 1):
        if line.startswith('```'):
            if not in_code_block:
                # Début de bloc de code
                lang = line[3:].strip()
                if lang and not lang.isalnum() and '-' not in lang:
                    issues.append(f"Ligne {i}: Langage de code invalide: {lang}")
                code_block_lang = lang
                in_code_block = True
            else:
                # Fin de bloc de code
                in_code_block = False
                code_block_lang = None
    
    return issues

def check_table_format(content, file_path):
    """Vérifie le formatage des tableaux"""
    issues = []
    lines = content.split('\n')
    in_table = False
    
    for i, line in enumerate(lines, 1):
        if '|' in line:
            if not in_table:
                in_table = True
            # Vérifier que la ligne de séparation existe après l'en-tête
            if i > 1 and '|' in lines[i-2] and not any(c in line for c in ['-', ':']):
                if '|' in line:
                    issues.append(f"Ligne {i}: Tableau sans ligne de séparation")
        else:
            if in_table and line.strip():
                in_table = False
    
    return issues

def check_trailing_whitespace(content, file_path):
    """Vérifie les espaces en fin de ligne"""
    issues = []
    lines = content.split('\n')
    
    for i, line in enumerate(lines, 1):
        if line.rstrip() != line:
            issues.append(f"Ligne {i}: Espaces en fin de ligne")
    
    return issues

def check_file_formatting(file_path):
    """Vérifie le formatage d'un fichier"""
    issues = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        issues.extend(check_header_format(content, file_path))
        issues.extend(check_code_blocks(content, file_path))
        issues.extend(check_table_format(content, file_path))
        issues.extend(check_trailing_whitespace(content, file_path))
        
    except Exception as e:
        issues.append(f"Erreur lors de la lecture: {e}")
    
    return issues

def check_all_formatting(root_dir='.'):
    """Vérifie le formatage de tous les fichiers"""
    md_files = find_markdown_files(root_dir)
    all_issues = []
    
    print(f"Vérification du formatage de {len(md_files)} fichiers...\n")
    
    for md_file in md_files:
        issues = check_file_formatting(md_file)
        if issues:
            all_issues.append({
                'file': md_file,
                'issues': issues
            })
    
    # Rapport
    if all_issues:
        print(f"=== PROBLÈMES DE FORMATAGE TROUVÉS ===\n")
        for file_issues in all_issues:
            print(f"Fichier: {file_issues['file']}")
            for issue in file_issues['issues']:
                print(f"  - {issue}")
            print()
        return False
    
    print("✅ Tous les fichiers respectent le formatage uniforme!")
    return True

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    success = check_all_formatting(root)
    sys.exit(0 if success else 1)

