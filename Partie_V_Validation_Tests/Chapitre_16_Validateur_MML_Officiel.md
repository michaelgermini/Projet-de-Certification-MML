# Chapitre 16 : Validateur MML Officiel

## 16.1 Outil CLI : `mml-validate.py`

### Présentation

Le **validateur MML officiel** est un outil en ligne de commande permettant de vérifier la conformité des documents MML selon les spécifications du standard. Il constitue la référence pour la validation de conformité.

### Installation

**Via pip :**
```bash
pip install mml-validator
```

**Depuis Source :**
```bash
git clone https://github.com/mml-lang/validator.git
cd validator
python setup.py install
```

**Vérification :**
```bash
mml-validate --version
# Output: mml-validate 1.0.0
```

## 16.2 Fonctionnalités

### Vérification de la Structure

**Fonctionnalités :**
- Vérification de la syntaxe textuelle MML
- Présence des métadonnées de routage recommandées (`M:Sender|`, `M:Recipient|`, `M:Timestamp|`)
- Format des balises correct (`TAG:contenu` ou `TAG:contenu|valeur`)
- Structure ligne par ligne valide

**Exemple :**
```bash
mml-validate message.mml
# Output: ✓ Structure valide
```

### Vérification des Métadonnées Obligatoires

**Fonctionnalités :**
- `M:Sender|` présent (recommandé SHOULD)
- `M:Recipient|` présent (recommandé SHOULD)
- `M:Timestamp|` présent (recommandé SHOULD)
- Format valide du timestamp (ISO8601 UTC)
- Valeurs dans plages autorisées
- Métadonnées optionnelles valides

**Exemple :**
```bash
mml-validate message.mml
# Output: ✓ Métadonnées de routage présentes et valides
```

### Validation du Profil MML-E

**Fonctionnalités :**
- Détection automatique du profil
- Vérification des métadonnées spécifiques MML-E (`M:Status|`, `M:Type|`, `M:Priority|`, etc.)
- Conformité aux règles MML-E
- Validation des métadonnées requises

**Exemple :**
```bash
mml-validate --profile emergency message.mml
# Output: ✓ Message valide (MML-E)
```

### Vérification des Hashs

**Fonctionnalités :**
- Calcul et comparaison SHA-256
- Détection d'erreurs d'intégrité
- Validation du format hexadécimal (64 caractères)
- Rapport d'erreurs détaillé

**Exemple :**
```bash
mml-validate message.mml
# Output: ✓ Hash valide (SHA-256)
```

### Vérification des Signatures

**Fonctionnalités :**
- Validation cryptographique
- Vérification des certificats
- Support Ed25519 et ECDSA P-256
- Gestion des clés publiques
- Format `SIGN:ALGORITHME:CLÉ:SIGNATURE`

**Exemple :**
```bash
mml-validate --verify-signature message.mml
# Output: ✓ Signature valide (ed25519)
```

### Validation des Schémas

**Fonctionnalités :**
- Conformité à MML-Schema
- Validation des types de données
- Vérification des contraintes
- Rapports d'erreurs structurés

**Exemple :**
```bash
mml-validate --schema emergency.sch message.mml
# Output: ✓ Conforme au schéma emergency.sch
```

## 16.3 Usage et Exemples

### Validation Basique

**Commande :**
```bash
mml-validate message.mml
```

**Sortie :**
```
✓ Message valide (MML Core)
  - Structure : OK
  - Métadonnées : OK
  - Hash : OK
```

### Validation avec Profil

**Commande :**
```bash
mml-validate --profile emergency message.mml
```

**Sortie :**
```
✓ Message valide (MML-E)
  - Structure : OK
  - Métadonnées : OK
  - Profil MML-E : OK
    - M:Status| : Présent
    - M:Type| : Présent
    - M:Priority| : Présent
  - Hash : OK
```

### Validation Stricte

**Commande :**
```bash
mml-validate --strict message.mml
```

**Sortie :**
```
✗ Message invalide
  Erreurs détectées :
  - [FATAL] [STRUCTURE] [line 2] : Missing recommended metadata 'M:Sender|'
  - [ERROR] [VALIDATION] [HASH] : Invalid hash format
```

### Validation de Schéma

**Commande :**
```bash
mml-validate --schema emergency.sch message.mml
```

**Sortie :**
```
✓ Conforme au schéma emergency.sch
  - Tous les champs requis présents
  - Types de données valides
  - Contraintes respectées
```

### Décodage MMLC

**Commande :**
```bash
mml-validate --decode-mmlc packet.bin
```

**Sortie :**
```
✓ MMLC décodé avec succès
  Format détecté : MMLC
  Taille originale : 150 octets
  Taille décodée : 250 octets
  Message valide (MML Core)
```

### Validation en Mode Verbose

**Commande :**
```bash
mml-validate --verbose message.mml
```

**Sortie :**
```
[INFO] Parsing document...
[INFO] Validating structure...
[INFO] Validating metadata...
[INFO] Validating hash...
[INFO] Validating signature...
✓ Message valide (MML Core)
  Détails :
  - Émetteur : NODE-001
  - Destinataire : NODE-002
  - Timestamp : 2025-11-15T10:00:00Z
  - Balises : T, P, M, HASH
```

## 16.4 Intégration dans Pipelines CI/CD

### GitHub Actions

**Configuration :**
```yaml
name: Validate MML

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Setup Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install validator
        run: pip install mml-validator
      - name: Validate MML files
        run: |
          mml-validate --strict examples/**/*.mml
```

### GitLab CI

**Configuration :**
```yaml
mml-validation:
  image: python:3.9
  script:
    - pip install mml-validator
    - mml-validate --strict examples/**/*.mml
  only:
    - merge_requests
    - main
```

### Jenkins Pipeline

**Configuration :**
```groovy
pipeline {
    agent any
    stages {
        stage('Validate MML') {
            steps {
                sh 'pip install mml-validator'
                sh 'mml-validate --strict examples/**/*.mml'
            }
        }
    }
}
```

### Pre-commit Hook

**Configuration :**
```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: mml-validate
        name: Validate MML
        entry: mml-validate
        language: system
        files: \.mml$
        args: [--strict]
```

## Conclusion du Chapitre

Le validateur MML officiel est un outil essentiel pour garantir la conformité des implémentations MML. Son intégration dans les pipelines CI/CD permet une validation automatique continue, assurant la qualité et la conformité des messages MML dans les projets.

---

**Prochain Chapitre :** [Chapitre 17 : Suite de Tests de Conformité](./Chapitre_17_Suite_Tests_Conformite.md)
