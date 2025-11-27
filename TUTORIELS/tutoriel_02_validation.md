# Tutoriel 2 : Validation des Messages MML

## Objectif

Apprendre à valider vos messages MML et comprendre les erreurs courantes.

## Prérequis

- Avoir complété le [Tutoriel 1](tutoriel_01_premiers_pas.md)

## Étape 1 : Structure de Base Requise

Un message MML valide doit contenir au minimum :

```
T:Titre
M:Sender|ID
M:Recipient|ID
M:Timestamp|ISO8601
```

**Vérification :**
- ✅ Titre présent (`T:`)
- ✅ Expéditeur présent (`M:Sender|`)
- ✅ Destinataire présent (`M:Recipient|`)
- ✅ Timestamp présent (`M:Timestamp|`)

## Étape 2 : Format du Timestamp

Le timestamp doit être au format ISO8601 UTC :

**✅ Correct :**
```
M:Timestamp|2025-11-15T10:00:00Z
M:Timestamp|2025-11-15T14:30:45Z
```

**❌ Incorrect :**
```
M:Timestamp|2025-11-15 10:00:00
M:Timestamp|15/11/2025
M:Timestamp|now
```

## Étape 3 : Format des Métadonnées

Les métadonnées utilisent le format `M:Clé|Valeur` :

**✅ Correct :**
```
M:Sender|NODE-001
M:GPS|46.9481,7.4474
M:Priority|HIGH
```

**❌ Incorrect :**
```
M:Sender=NODE-001
M:Sender NODE-001
M:Sender|NODE-001|EXTRA
```

## Étape 4 : Balises Valides

Les balises MML valides sont :

- `T:` - Titre
- `H:` - Section/En-tête
- `P:` - Paragraphe
- `M:` - Métadonnée
- `L:` - Lien
- `IMG:` - Image
- `C:` - Code
- `Q:` - Citation
- `CFG:` - Configuration
- `PKT:` - Packet
- `HASH:` - Hash de sécurité
- `SIGN:` - Signature
- `ENCRYPT:` - Chiffrement

**❌ Erreur :**
```
X:Balise invalide
```

## Étape 5 : Erreurs Courantes

### Erreur 1 : Espaces avant les balises
```
❌  T:Titre
✅ T:Titre
```

### Erreur 2 : Caractères spéciaux non échappés
```
❌ M:Message|Contenu avec | pipe
✅ M:Message|Contenu avec \| pipe échappé
```

### Erreur 3 : Lignes vides avec espaces
```
❌ [ligne vide avec espaces]
✅ [ligne vraiment vide]
```

## Étape 6 : Validation Automatique

### Utiliser le Validateur Python

```python
def validate_mml(mml_text):
    lines = mml_text.strip().split('\n')
    required = {'T:', 'M:Sender|', 'M:Recipient|', 'M:Timestamp|'}
    found = set()
    
    for line in lines:
        if line.startswith('T:'):
            found.add('T:')
        elif line.startswith('M:Sender|'):
            found.add('M:Sender|')
        elif line.startswith('M:Recipient|'):
            found.add('M:Recipient|')
        elif line.startswith('M:Timestamp|'):
            found.add('M:Timestamp|')
    
    missing = required - found
    if missing:
        return False, f"Éléments manquants: {missing}"
    
    return True, "Message valide"
```

## Exercices Pratiques

### Exercice 1 : Identifier les Erreurs
Trouvez les erreurs dans ce message :

```
T:Message avec erreurs
M:Sender|NODE-001
M:Recipient|NODE-002
  M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
X:Balise invalide
```

### Exercice 2 : Corriger un Message
Corrigez ce message :

```
T:Message à corriger
M:Sender=NODE-001
M:Recipient NODE-002
M:Timestamp|15/11/2025
P:Contenu
```

## Prochaines Étapes

- [Tutoriel 3 : MML-E pour Urgences](tutoriel_03_mml_e.md)
- [Tutoriel 4 : MML-S Sécurisé](tutoriel_04_mml_s.md)

---

**Retour :** [README.md](../README.md)

