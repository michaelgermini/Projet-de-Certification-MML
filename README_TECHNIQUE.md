# README Technique - Projet de Certification MML

![Python](https://img.shields.io/badge/python-3.6+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-yellow.svg)
![Status](https://img.shields.io/badge/status-production-green.svg)

## 📋 Table des Matières

- [Prérequis](#prérequis)
- [Installation](#installation)
- [Structure Technique](#structure-technique)
- [Scripts d'Automatisation](#scripts-dautomatisation)
- [Tests](#tests)
- [Architecture](#architecture)
- [Dépendances](#dépendances)
- [Workflow de Développement](#workflow-de-développement)
- [CI/CD](#cicd)
- [Contribution Technique](#contribution-technique)

---

## 🔧 Prérequis

### Logiciels Requis

- **Python** : 3.6 ou supérieur
- **Git** : 2.0 ou supérieur
- **Système d'exploitation** : Windows, Linux, ou macOS

### Vérification de l'Installation

```bash
# Vérifier Python
python --version
# ou
python3 --version

# Vérifier Git
git --version
```

---

## 📦 Installation

### 1. Cloner le Repository

```bash
git clone https://github.com/michaelgermini/Projet-de-Certification-MML.git
cd Projet-de-Certification-MML
```

### 2. Configuration de l'Environnement (Optionnel)

```bash
# Créer un environnement virtuel (recommandé)
python -m venv venv

# Activer l'environnement virtuel
# Sur Windows:
venv\Scripts\activate
# Sur Linux/macOS:
source venv/bin/activate
```

### 3. Installation des Dépendances

```bash
# Installer pytest pour les tests (optionnel)
pip install pytest

# Les scripts utilisent uniquement la bibliothèque standard Python
# Aucune dépendance externe requise
```

---

## 🏗️ Structure Technique

```
.
├── .gitignore                 # Fichiers ignorés par Git
├── README.md                  # Documentation générale
├── README_TECHNIQUE.md        # Ce fichier
├── README_SCRIPTS.md          # Documentation des scripts
│
├── scripts/                   # Scripts d'automatisation Python
│   ├── validate_all_links.py  # Validation des liens Markdown
│   ├── check_formatting.py    # Vérification du formatage
│   ├── extract_examples.py    # Extraction des exemples MML
│   ├── generate_index.py      # Génération de l'index
│   ├── generate_toc.py         # Génération de la table des matières
│   └── add_yaml_frontmatter.py # Ajout de métadonnées YAML
│
├── tests/                     # Suite de tests automatisés
│   ├── test_mml_core.py       # Tests MML-C (Core Profile)
│   ├── test_mml_e.py          # Tests MML-E (Emergency Profile)
│   ├── test_mml_s.py          # Tests MML-S (Secure Profile)
│   ├── test_mmlc.py           # Tests MMLC (Compressed)
│   └── test_examples.py       # Validation des exemples
│
├── templates/                 # Modèles de fichiers
│   └── chapitre_template.md   # Template pour nouveaux chapitres
│
└── [Documentation Markdown]   # Fichiers de documentation .md
```

---

## 🤖 Scripts d'Automatisation

Tous les scripts sont écrits en Python 3 et utilisent uniquement la bibliothèque standard.

### 1. Validation des Liens

Valide tous les liens internes et externes dans les fichiers Markdown.

```bash
# Valider tous les liens
python scripts/validate_all_links.py

# Valider un répertoire spécifique
python scripts/validate_all_links.py Partie_I_Introduction/
```

**Fonctionnalités :**
- Détection des liens cassés
- Vérification des liens internes (fichiers locaux)
- Vérification des liens externes (URLs)
- Génération d'un rapport détaillé

### 2. Vérification du Formatage

Vérifie la cohérence du formatage Markdown.

```bash
python scripts/check_formatting.py
python scripts/check_formatting.py Partie_II_Specifications_Techniques/
```

**Vérifications :**
- Format des en-têtes (H1-H6)
- Formatage des blocs de code
- Formatage des tableaux
- Espaces en fin de ligne
- Cohérence des styles

### 3. Extraction des Exemples

Extrait tous les exemples MML depuis la documentation.

```bash
python scripts/extract_examples.py
```

**Résultat :** Génère `EXEMPLES_EXTRAITS.md` avec tous les exemples organisés.

### 4. Génération de la Table des Matières

Génère automatiquement une table des matières complète.

```bash
python scripts/generate_toc.py
```

**Résultat :** Génère `TABLE_DES_MATIERES_AUTO.md`

### 5. Génération de l'Index

Génère un index alphabétique des termes techniques.

```bash
python scripts/generate_index.py
```

### 6. Ajout de Métadonnées YAML

Ajoute des métadonnées YAML front matter aux fichiers Markdown.

```bash
# Mode simulation (dry-run)
python scripts/add_yaml_frontmatter.py --dry-run

# Mode réel
python scripts/add_yaml_frontmatter.py
```

---

## 🧪 Tests

### Exécution des Tests

```bash
# Exécuter tous les tests avec unittest
python -m unittest discover tests/

# Exécuter tous les tests avec pytest (si installé)
python -m pytest tests/

# Exécuter un test spécifique
python tests/test_mml_core.py
python tests/test_mml_e.py
python tests/test_mml_s.py
python tests/test_mmlc.py
python tests/test_examples.py

# Exécuter avec verbosité
python -m unittest discover tests/ -v
```

### Structure des Tests

- **test_mml_core.py** : Tests de validation pour le profil MML-C (Core)
  - Structure de base
  - Format des balises
  - Validation des métadonnées
  - Parsing des messages

- **test_mml_e.py** : Tests pour le profil MML-E (Emergency)
  - Priorités d'urgence
  - Métadonnées spécifiques
  - Formatage des alertes

- **test_mml_s.py** : Tests pour le profil MML-S (Secure)
  - Chiffrement
  - Signatures cryptographiques
  - Intégrité des messages

- **test_mmlc.py** : Tests pour MMLC (Compressed)
  - Compression/décompression
  - Préservation de l'intégrité
  - Performance

- **test_examples.py** : Validation des exemples de code
  - Syntaxe MML
  - Cohérence avec la documentation
  - Exemples fonctionnels

### Exemple de Test

```python
# Structure d'un test typique
import unittest

class TestMMLCore(unittest.TestCase):
    def test_basic_structure(self):
        mml = """T:Titre
M:Sender|NODE-001
P:Contenu"""
        self.assertIn('T:', mml)
        self.assertIn('M:Sender|', mml)
```

---

## 🏛️ Architecture

### Format des Fichiers

- **Markdown (.md)** : Format principal de documentation
- **UTF-8** : Encodage des fichiers
- **LF/CRLF** : Fin de ligne selon le système d'exploitation

### Conventions de Nommage

- **Fichiers** : `Chapitre_XX_Nom_Descriptif.md`
- **Répertoires** : `Partie_X_Nom/`
- **Scripts** : `nom_fonction.py` (snake_case)
- **Tests** : `test_nom_module.py`

### Standards de Code

- **Python** : PEP 8
- **Markdown** : CommonMark / GitHub Flavored Markdown
- **Commentaires** : En français pour la documentation

---

## 📚 Dépendances

### Bibliothèque Standard Python

Les scripts utilisent uniquement des modules de la bibliothèque standard :

- `os` : Opérations système
- `re` : Expressions régulières
- `pathlib` : Manipulation de chemins
- `urllib.parse` : Parsing d'URLs
- `unittest` : Framework de tests
- `sys` : Paramètres système
- `argparse` : Parsing d'arguments (si utilisé)

### Dépendances Optionnelles

- **pytest** : Pour une meilleure expérience de test (optionnel)
  ```bash
  pip install pytest
  ```

### Aucune Dépendance Externe Requise

Le projet est conçu pour être autonome et ne nécessite aucune installation de packages tiers pour fonctionner.

---

## 🔄 Workflow de Développement

### 1. Création d'une Nouvelle Fonctionnalité

```bash
# Créer une nouvelle branche
git checkout -b feature/nom-fonctionnalite

# Faire les modifications
# ...

# Valider les liens
python scripts/validate_all_links.py

# Vérifier le formatage
python scripts/check_formatting.py

# Exécuter les tests
python -m unittest discover tests/

# Commiter
git add .
git commit -m "feat: description de la fonctionnalité"

# Pousser
git push origin feature/nom-fonctionnalite
```

### 2. Ajout d'un Nouveau Chapitre

```bash
# Utiliser le template
cp templates/chapitre_template.md Partie_X_Nom/Chapitre_XX_Nom.md

# Éditer le fichier
# ...

# Valider les liens
python scripts/validate_all_links.py

# Régénérer la table des matières
python scripts/generate_toc.py
```

### 3. Correction de Bugs

```bash
# Créer une branche de correction
git checkout -b fix/description-bug

# Corriger le bug
# ...

# Exécuter les tests
python -m unittest discover tests/

# Valider
python scripts/validate_all_links.py
python scripts/check_formatting.py
```

---

## 🚀 CI/CD

### GitHub Actions (Exemple)

Créez `.github/workflows/ci.yml` :

```yaml
name: CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  validate:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Validate links
      run: python scripts/validate_all_links.py
    
    - name: Check formatting
      run: python scripts/check_formatting.py
    
    - name: Run tests
      run: python -m unittest discover tests/ -v
```

### Validation Locale Avant Push

```bash
# Script de validation complète
#!/bin/bash
python scripts/validate_all_links.py
python scripts/check_formatting.py
python -m unittest discover tests/
```

---

## 🤝 Contribution Technique

### Standards de Contribution

1. **Code Python** : Respecter PEP 8
2. **Documentation** : Commentaires en français
3. **Tests** : Ajouter des tests pour toute nouvelle fonctionnalité
4. **Commits** : Messages clairs et descriptifs

### Format des Messages de Commit

```
type: description courte

Description détaillée si nécessaire

Types:
- feat: nouvelle fonctionnalité
- fix: correction de bug
- docs: documentation
- test: ajout/modification de tests
- refactor: refactorisation
- style: formatage
```

### Checklist Avant Pull Request

- [ ] Code testé localement
- [ ] Tests passent (`python -m unittest discover tests/`)
- [ ] Liens validés (`python scripts/validate_all_links.py`)
- [ ] Formatage vérifié (`python scripts/check_formatting.py`)
- [ ] Documentation à jour
- [ ] Pas de fichiers temporaires commités

---

## 🔍 Dépannage Technique

### Problèmes Courants

#### Les scripts ne s'exécutent pas

```bash
# Vérifier les permissions d'exécution (Linux/macOS)
chmod +x scripts/*.py

# Utiliser python explicitement
python scripts/validate_all_links.py
```

#### Erreurs d'encodage

```bash
# Vérifier l'encodage des fichiers
file -i *.md

# Les fichiers doivent être en UTF-8
```

#### Tests qui échouent

```bash
# Exécuter avec verbosité pour plus de détails
python -m unittest discover tests/ -v

# Exécuter un test spécifique
python tests/test_mml_core.py -v
```

---

## 📊 Métriques Techniques

- **Langages** : Python 3.6+, Markdown
- **Scripts** : 6 scripts d'automatisation
- **Tests** : 5 suites de tests
- **Fichiers de documentation** : 70+ fichiers Markdown
- **Lignes de code** : ~2000+ lignes (scripts + tests)
- **Couverture** : Tests unitaires pour tous les profils MML

---

## 📞 Support Technique

Pour toute question technique :

1. Consulter [README_SCRIPTS.md](README_SCRIPTS.md) pour les scripts
2. Consulter [FAQ.md](FAQ.md) pour les questions fréquentes
3. Ouvrir une issue sur GitHub
4. Contacter : michael@germini.info

---

## 📄 Licence

[À définir selon vos besoins]

---

**Dernière mise à jour technique :** 2026

