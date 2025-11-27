#!/usr/bin/env python3
"""
Script de génération automatique de l'index alphabétique
"""

import os
import re
from pathlib import Path
from collections import defaultdict

def find_markdown_files(root_dir):
    """Trouve tous les fichiers Markdown dans le répertoire"""
    md_files = []
    for root, dirs, files in os.walk(root_dir):
        # Ignorer les dossiers MML-*
        dirs[:] = [d for d in dirs if not d.startswith('MML-')]
        # Ignorer scripts et tests
        dirs[:] = [d for d in dirs if d not in ['scripts', 'tests', 'templates']]
        for file in files:
            if file.endswith('.md'):
                md_files.append(os.path.join(root, file))
    return sorted(md_files)

def extract_terms(content, file_path):
    """Extrait les termes importants d'un fichier"""
    terms = []
    relative_path = os.path.relpath(file_path).replace('\\', '/')
    
    # Mots-clés techniques MML
    mml_keywords = [
        'MML', 'MML-C', 'MML-E', 'MML-S', 'MMLC',
        'T:', 'H:', 'P:', 'M:', 'L:', 'IMG:', 'C:', 'Q:', 'CFG:', 'PKT:',
        'HASH:', 'SIGN:', 'ENCRYPT:',
        'DNF', 'RFC', 'IETF', 'IANA', 'ISO', 'IEC', 'ITU', 'NIST', 'FIPS',
        'SHA256', 'ED25519', 'ECDSA', 'AES256-GCM',
        'EBNF', 'XML', 'JSON', 'YAML', 'CBOR', 'MessagePack', 'Protobuf'
    ]
    
    # Extraire les termes techniques
    for keyword in mml_keywords:
        if keyword.lower() in content.lower():
            terms.append({
                'term': keyword,
                'file': relative_path,
                'type': 'technical'
            })
    
    # Extraire les en-têtes comme termes
    lines = content.split('\n')
    for line in lines:
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            if level <= 3:  # Seulement les en-têtes principaux
                title = line.lstrip('#').strip()
                if len(title) > 3:  # Ignorer les titres trop courts
                    # Extraire les mots importants du titre
                    words = re.findall(r'\b[A-Z][a-z]+\b|\b[A-Z]{2,}\b', title)
                    for word in words:
                        if len(word) > 3:
                            terms.append({
                                'term': word,
                                'file': relative_path,
                                'type': 'header',
                                'title': title
                            })
    
    return terms

def categorize_terms(terms):
    """Catégorise les termes"""
    categories = {
        'Technique': ['MML', 'MML-C', 'MML-E', 'MML-S', 'MMLC', 'DNF', 'EBNF'],
        'Balises': ['T:', 'H:', 'P:', 'M:', 'L:', 'IMG:', 'C:', 'Q:', 'CFG:', 'PKT:', 'HASH:', 'SIGN:', 'ENCRYPT:'],
        'Certification': ['RFC', 'IETF', 'IANA', 'ISO', 'IEC', 'ITU', 'NIST', 'FIPS'],
        'Sécurité': ['SHA256', 'ED25519', 'ECDSA', 'AES256-GCM', 'HASH:', 'SIGN:', 'ENCRYPT:'],
        'Formats': ['XML', 'JSON', 'YAML', 'CBOR', 'MessagePack', 'Protobuf']
    }
    
    categorized = defaultdict(list)
    
    for term in terms:
        term_name = term['term']
        categorized_in = False
        
        for category, keywords in categories.items():
            if any(kw.lower() in term_name.lower() for kw in keywords):
                categorized[category].append(term)
                categorized_in = True
                break
        
        if not categorized_in:
            categorized['Général'].append(term)
    
    return categorized

def generate_index(root_dir='.'):
    """Génère l'index alphabétique"""
    md_files = find_markdown_files(root_dir)
    all_terms = []
    
    print(f"Analyse de {len(md_files)} fichiers pour générer l'index...\n")
    
    for md_file in md_files:
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                terms = extract_terms(content, md_file)
                all_terms.extend(terms)
        except Exception as e:
            print(f"Erreur lors de la lecture de {md_file}: {e}")
    
    # Regrouper par terme
    terms_dict = defaultdict(list)
    for term in all_terms:
        terms_dict[term['term']].append({
            'file': term['file'],
            'type': term.get('type', 'general'),
            'title': term.get('title', '')
        })
    
    # Générer l'index
    output = []
    output.append("# Index Alphabétique\n\n")
    output.append("> Généré automatiquement\n\n")
    
    # Index par catégories
    categorized = categorize_terms(all_terms)
    
    output.append("## Index par Catégories\n\n")
    for category, terms in sorted(categorized.items()):
        if terms:
            output.append(f"### {category}\n\n")
            unique_terms = {}
            for term in terms:
                term_name = term['term']
                if term_name not in unique_terms:
                    unique_terms[term_name] = []
                unique_terms[term_name].append(term)
            
            for term_name in sorted(unique_terms.keys()):
                occurrences = unique_terms[term_name]
                output.append(f"- **{term_name}**\n")
                for occ in occurrences[:5]:  # Limiter à 5 occurrences
                    link = f"[{occ['file']}]({occ['file']})"
                    if occ.get('title'):
                        link += f" - {occ['title']}"
                    output.append(f"  - {link}\n")
                if len(occurrences) > 5:
                    output.append(f"  - ... et {len(occurrences) - 5} autres occurrences\n")
            output.append("\n")
    
    # Index alphabétique complet
    output.append("## Index Alphabétique Complet\n\n")
    for term_name in sorted(terms_dict.keys()):
        occurrences = terms_dict[term_name]
        output.append(f"### {term_name}\n\n")
        for occ in occurrences[:10]:  # Limiter à 10 occurrences
            link = f"[{occ['file']}]({occ['file']})"
            if occ.get('title'):
                link += f" - {occ['title']}"
            output.append(f"- {link}\n")
        if len(occurrences) > 10:
            output.append(f"- ... et {len(occurrences) - 10} autres occurrences\n")
        output.append("\n")
    
    # Sauvegarder
    output_file = Path(root_dir) / 'INDEX_AUTO.md'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(''.join(output))
    
    print(f"✅ Index généré: {output_file}")
    print(f"   {len(terms_dict)} termes uniques")
    print(f"   {len(all_terms)} occurrences totales")

if __name__ == '__main__':
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else '.'
    generate_index(root)

