#!/usr/bin/env python3
"""
Script de validation de tous les liens dans les fichiers Markdown
"""

import os
import re
from pathlib import Path
from urllib.parse import urlparse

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

def extract_links(content, file_path):
    """Extrait tous les liens d'un fichier Markdown"""
    links = []
    # Pattern pour les liens Markdown [texte](lien)
    pattern = r'\[([^\]]+)\]\(([^\)]+)\)'
    
    for match in re.finditer(pattern, content):
        link_text = match.group(1)
        link_url = match.group(2)
        line_num = content[:match.start()].count('\n') + 1
        links.append({
            'text': link_text,
            'url': link_url,
            'line': line_num,
            'file': file_path
        })
    
    return links

def validate_link(link, root_dir):
    """Valide un lien"""
    url = link['url']
    
    # Liens externes (http/https)
    if url.startswith('http://') or url.startswith('https://'):
        return {'valid': True, 'type': 'external', 'error': None}
    
    # Liens vers ancres (#section)
    if url.startswith('#'):
        return {'valid': True, 'type': 'anchor', 'error': None}
    
    # Liens relatifs
    file_path = Path(link['file']).parent / url
    absolute_path = (Path(root_dir) / file_path).resolve()
    
    # Vérifier si le fichier existe
    if absolute_path.exists() and absolute_path.is_file():
        return {'valid': True, 'type': 'file', 'error': None}
    
    # Vérifier si c'est un lien vers une section dans le même fichier
    if '#' in url:
        file_part, anchor = url.split('#', 1)
        if not file_part:  # Lien vers section dans le même fichier
            return {'valid': True, 'type': 'anchor', 'error': None}
    
    return {'valid': False, 'type': 'file', 'error': f'Fichier introuvable: {absolute_path}'}

def validate_all_links(root_dir='.'):
    """Valide tous les liens dans tous les fichiers Markdown"""
    md_files = find_markdown_files(root_dir)
    all_links = []
    broken_links = []
    
    print(f"Analyse de {len(md_files)} fichiers Markdown...\n")
    
    for md_file in md_files:
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                links = extract_links(content, md_file)
                all_links.extend(links)
                
                for link in links:
                    validation = validate_link(link, root_dir)
                    if not validation['valid']:
                        broken_links.append({
                            'link': link,
                            'error': validation['error']
                        })
        except Exception as e:
            print(f"Erreur lors de la lecture de {md_file}: {e}")
    
    # Rapport
    print(f"Total de liens trouvés: {len(all_links)}")
    print(f"Liens valides: {len(all_links) - len(broken_links)}")
    print(f"Liens cassés: {len(broken_links)}\n")
    
    if broken_links:
        print("=== LIENS CASSÉS ===\n")
        for broken in broken_links:
            link = broken['link']
            print(f"Fichier: {link['file']}")
            print(f"Ligne {link['line']}: [{link['text']}]({link['url']})")
            print(f"Erreur: {broken['error']}\n")
        return False
    
    print("✅ Tous les liens sont valides!")
    return True

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    success = validate_all_links(root)
    sys.exit(0 if success else 1)

