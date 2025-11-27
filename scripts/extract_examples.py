#!/usr/bin/env python3
"""
Script d'extraction des exemples de code MML depuis les fichiers Markdown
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

def extract_mml_examples(content, file_path):
    """Extrait les exemples MML d'un fichier"""
    examples = []
    lines = content.split('\n')
    in_code_block = False
    code_block_content = []
    code_block_lang = None
    code_block_start = 0
    
    for i, line in enumerate(lines, 1):
        if line.startswith('```'):
            if not in_code_block:
                # Début de bloc de code
                code_block_lang = line[3:].strip()
                code_block_start = i
                code_block_content = []
                in_code_block = True
            else:
                # Fin de bloc de code
                if code_block_lang in ['', 'mml', 'text'] or 'mml' in code_block_lang.lower():
                    # Vérifier si c'est un exemple MML
                    code_text = '\n'.join(code_block_content)
                    if any(tag in code_text for tag in ['T:', 'H:', 'P:', 'M:', 'L:', 'IMG:', 'C:', 'Q:', 'CFG:', 'PKT:', 'HASH:', 'SIGN:', 'ENCRYPT:']):
                        examples.append({
                            'file': file_path,
                            'line_start': code_block_start,
                            'line_end': i,
                            'language': code_block_lang,
                            'content': code_text
                        })
                in_code_block = False
                code_block_content = []
                code_block_lang = None
        elif in_code_block:
            code_block_content.append(line)
    
    return examples

def extract_all_examples(root_dir='.'):
    """Extrait tous les exemples MML"""
    md_files = find_markdown_files(root_dir)
    all_examples = []
    
    print(f"Extraction des exemples depuis {len(md_files)} fichiers...\n")
    
    for md_file in md_files:
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                examples = extract_mml_examples(content, md_file)
                all_examples.extend(examples)
        except Exception as e:
            print(f"Erreur lors de la lecture de {md_file}: {e}")
    
    # Rapport
    print(f"Total d'exemples MML trouvés: {len(all_examples)}\n")
    
    # Sauvegarder dans un fichier
    output_file = Path(root_dir) / 'EXEMPLES_EXTRAITS.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# Exemples MML Extraits\n\n")
        f.write(f"Total: {len(all_examples)} exemples\n\n")
        f.write("---\n\n")
        
        for i, example in enumerate(all_examples, 1):
            f.write(f"## Exemple {i}\n\n")
            f.write(f"**Fichier:** `{example['file']}`\n")
            f.write(f"**Lignes:** {example['line_start']}-{example['line_end']}\n\n")
            f.write("```mml\n")
            f.write(example['content'])
            f.write("\n```\n\n")
            f.write("---\n\n")
    
    print(f"✅ Exemples extraits et sauvegardés dans {output_file}")
    return all_examples

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    extract_all_examples(root)

