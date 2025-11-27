# Scripts d'Automatisation - Documentation

## Scripts Disponibles

### 1. `scripts/validate_all_links.py`
**Description :** Valide tous les liens dans les fichiers Markdown

**Usage :**
```bash
python scripts/validate_all_links.py
python scripts/validate_all_links.py [répertoire]
```

**Fonctionnalités :**
- Détecte les liens cassés
- Vérifie les liens internes et externes
- Génère un rapport détaillé

---

### 2. `scripts/check_formatting.py`
**Description :** Vérifie le formatage uniforme des fichiers Markdown

**Usage :**
```bash
python scripts/check_formatting.py
python scripts/check_formatting.py [répertoire]
```

**Vérifications :**
- Format des en-têtes
- Formatage des blocs de code
- Formatage des tableaux
- Espaces en fin de ligne

---

### 3. `scripts/extract_examples.py`
**Description :** Extrait tous les exemples MML depuis la documentation

**Usage :**
```bash
python scripts/extract_examples.py
python scripts/extract_examples.py [répertoire]
```

**Résultat :**
- Génère `EXEMPLES_EXTRAITS.md` avec tous les exemples

---

### 4. `scripts/generate_toc.py`
**Description :** Génère automatiquement la table des matières

**Usage :**
```bash
python scripts/generate_toc.py
python scripts/generate_toc.py [répertoire]
```

**Résultat :**
- Génère `TABLE_DES_MATIERES_AUTO.md`

---

### 5. `scripts/add_yaml_frontmatter.py`
**Description :** Ajoute les métadonnées YAML front matter aux fichiers

**Usage :**
```bash
# Mode simulation
python scripts/add_yaml_frontmatter.py --dry-run

# Mode réel
python scripts/add_yaml_frontmatter.py
```

**Fonctionnalités :**
- Extrait automatiquement les informations du fichier
- Génère le front matter YAML
- Ajoute les métadonnées si absentes

---

## Tests Automatisés

### Exécuter tous les tests
```bash
python -m pytest tests/
```

### Tests individuels
```bash
python tests/test_mml_core.py
python tests/test_mml_e.py
python tests/test_mml_s.py
python tests/test_mmlc.py
python tests/test_examples.py
```

### Tests disponibles
- **test_mml_core.py** - Tests pour MML-C (Core Profile)
- **test_mml_e.py** - Tests pour MML-E (Emergency Profile)
- **test_mml_s.py** - Tests pour MML-S (Secure Profile)
- **test_mmlc.py** - Tests pour MMLC (Compressed)
- **test_examples.py** - Validation des exemples dans la documentation

---

## Installation des Dépendances

```bash
pip install pytest
```

---

## Intégration CI/CD

Ces scripts peuvent être intégrés dans GitHub Actions :

```yaml
name: Validation
on: [push, pull_request]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate links
        run: python scripts/validate_all_links.py
      - name: Check formatting
        run: python scripts/check_formatting.py
      - name: Run tests
        run: python -m pytest tests/
```

---

**Note :** Tous les scripts sont compatibles Python 3.6+

