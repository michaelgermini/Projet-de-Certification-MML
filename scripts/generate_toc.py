#!/usr/bin/env python3
"""
Script de génération automatique de la table des matières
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
        # Ignorer scripts et tests
        dirs[:] = [d for d in dirs if d not in ['scripts', 'tests']]
        for file in files:
            if file.endswith('.md') and file != 'TABLE_DES_MATIERES.md':
                md_files.append(os.path.join(root, file))
    return sorted(md_files)

def extract_headers(content, file_path):
    """Extrait les en-têtes d'un fichier"""
    headers = []
    lines = content.split('\n')
    relative_path = os.path.relpath(file_path)
    
    for i, line in enumerate(lines, 1):
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            title = line.lstrip('#').strip()
            if title:
                anchor = re.sub(r'[^\w\s-]', '', title.lower())
                anchor = re.sub(r'[-\s]+', '-', anchor)
                headers.append({
                    'level': level,
                    'title': title,
                    'anchor': anchor,
                    'line': i,
                    'file': relative_path
                })
    
    return headers

def generate_toc(root_dir='.'):
    """Génère la table des matières"""
    md_files = find_markdown_files(root_dir)
    all_headers = []
    
    # Organiser par répertoire
    files_by_dir = {}
    for md_file in md_files:
        dir_path = os.path.dirname(md_file)
        if dir_path not in files_by_dir:
            files_by_dir[dir_path] = []
        files_by_dir[dir_path].append(md_file)
    
    # Extraire les en-têtes
    for md_file in md_files:
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                headers = extract_headers(content, md_file)
                if headers:
                    all_headers.append({
                        'file': md_file,
                        'headers': headers
                    })
        except Exception as e:
            print(f"Erreur lors de la lecture de {md_file}: {e}")
    
    # Générer la TOC
    output = []
    output.append("# Table des Matières\n\n")
    output.append("> Générée automatiquement\n\n")
    
    # Organiser par partie
    current_dir = None
    for file_info in all_headers:
        file_dir = os.path.dirname(file_info['file'])
        file_name = os.path.basename(file_info['file'])
        
        if file_dir != current_dir:
            if current_dir is not None:
                output.append("\n")
            if file_dir:
                dir_name = os.path.basename(file_dir) if file_dir != '.' else 'Racine'
                output.append(f"## {dir_name}\n\n")
            current_dir = file_dir
        
        # Lien vers le fichier
        relative_path = file_info['file'].replace('\\', '/')
        output.append(f"- [{file_name}]({relative_path})\n")
        
        # Sous-en-têtes (niveau 2 et 3)
        for header in file_info['headers']:
            if header['level'] <= 3:
                indent = "  " * (header['level'] - 1)
                link = f"{relative_path}#{header['anchor']}"
                output.append(f"{indent}- [{header['title']}]({link})\n")
    
    # Sauvegarder
    output_file = Path(root_dir) / 'TABLE_DES_MATIERES_AUTO.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(''.join(output))
    
    print(f"✅ Table des matières générée: {output_file}")
    print(f"   {len(all_headers)} fichiers traités")
    print(f"   {sum(len(h['headers']) for h in all_headers)} en-têtes extraits")

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    generate_toc(root)

