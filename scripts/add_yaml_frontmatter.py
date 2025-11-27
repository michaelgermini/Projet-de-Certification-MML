#!/usr/bin/env python3
"""
Script pour ajouter les métadonnées YAML front matter aux fichiers Markdown
"""

import os
import re
from pathlib import Path
from datetime import datetime

def extract_chapter_info(file_path):
    """Extrait les informations du chapitre depuis le nom du fichier"""
    file_name = os.path.basename(file_path)
    dir_path = os.path.dirname(file_path)
    
    # Extraire le numéro de chapitre
    chapter_match = re.search(r'Chapitre_(\d+)', file_name)
    chapter_num = chapter_match.group(1) if chapter_match else None
    
    # Extraire le numéro de partie
    partie_match = re.search(r'Partie_([IVX]+)', dir_path)
    partie = partie_match.group(1) if partie_match else None
    
    # Extraire le titre depuis le contenu
    title = None
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            first_line = f.readline().strip()
            if first_line.startswith('#'):
                title = first_line.lstrip('#').strip()
    except:
        pass
    
    return {
        'chapter': chapter_num,
        'partie': partie,
        'title': title or file_name.replace('.md', '').replace('_', ' ')
    }

def generate_frontmatter(file_path, info):
    """Génère le front matter YAML"""
    tags = ['mml', 'certification']
    
    if info['partie']:
        tags.append(f'partie-{info["partie"].lower()}')
    
    frontmatter = f"""---
title: "{info['title']}"
author: "Équipe MML"
date: "{datetime.now().strftime('%Y-%m-%d')}"
version: "1.0"
tags: {tags}
"""
    
    if info['partie']:
        frontmatter += f"partie: \"{info['partie']}\"\n"
    
    if info['chapter']:
        frontmatter += f"chapitre: \"{info['chapter']}\"\n"
    
    frontmatter += "---\n\n"
    
    return frontmatter

def add_frontmatter_to_file(file_path, dry_run=False):
    """Ajoute le front matter à un fichier"""
    info = extract_chapter_info(file_path)
    frontmatter = generate_frontmatter(file_path, info)
    
    if dry_run:
        print(f"Fichier: {file_path}")
        print(f"Front matter:\n{frontmatter}")
        return
    
    # Lire le contenu actuel
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Vérifier si le front matter existe déjà
        if content.startswith('---'):
            print(f"⚠️  {file_path} a déjà un front matter, ignoré")
            return
        
        # Ajouter le front matter
        new_content = frontmatter + content
        
        # Écrire le fichier
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✅ {file_path} mis à jour")
    except Exception as e:
        print(f"❌ Erreur pour {file_path}: {e}")

def find_markdown_files(root_dir):
    """Trouve tous les fichiers Markdown"""
    md_files = []
    for root, dirs, files in os.walk(root_dir):
        dirs[:] = [d for d in dirs if not d.startswith('MML-')]
        dirs[:] = [d for d in dirs if d not in ['scripts', 'tests']]
        for file in files:
            if file.endswith('.md') and not file.startswith('README'):
                md_files.append(os.path.join(root, file))
    return sorted(md_files)

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    dry_run = '--dry-run' in sys.argv
    
    if dry_run:
        print("Mode dry-run (simulation)\n")
    
    md_files = find_markdown_files(root)
    print(f"Traitement de {len(md_files)} fichiers...\n")
    
    for md_file in md_files:
        add_frontmatter_to_file(md_file, dry_run=dry_run)

