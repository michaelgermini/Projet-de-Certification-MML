# Guide de Style et Formatage - Certification MML

## Standards de Formatage

### En-têtes de Chapitres

**Format Standard :**
```markdown
# Chapitre X : Titre du Chapitre

## X.1 Section Principale

### X.1.1 Sous-section

#### X.1.1.1 Sous-sous-section
```

### Format des Liens

**Liens Internes :**
```markdown
[Texte du lien](./Fichier.md)
[Texte du lien](./Dossier/Fichier.md)
[Texte du lien](../Dossier/Fichier.md)
```

**Liens vers Sections :**
```markdown
[Section](#section-id)
```

### Format des Blocs de Code

**Code Inline :**
```markdown
`code`
```

**Blocs de Code :**
````markdown
```langage
code
```
````

**Blocs de Code avec Titre :**
````markdown
**Exemple :**
```xml
<MML>...</MML>
```
````

### Format des Tableaux

**Format Standard :**
```markdown
| Colonne 1 | Colonne 2 | Colonne 3 |
|-----------|----------|----------|
| Donnée 1  | Donnée 2 | Donnée 3 |
```

### Format des Listes

**Listes Non Ordonnées :**
```markdown
- Élément 1
- Élément 2
  - Sous-élément 2.1
  - Sous-élément 2.2
```

**Listes Ordonnées :**
```markdown
1. Élément 1
2. Élément 2
   1. Sous-élément 2.1
   2. Sous-élément 2.2
```

### Format des Notes et Avertissements

**Note :**
```markdown
> **Note :** Texte de la note
```

**Avertissement :**
```markdown
> **⚠️ Avertissement :** Texte de l'avertissement
```

**Important :**
```markdown
> **⚠️ Important :** Texte important
```

### Format des Exemples

**Structure Standard :**
```markdown
### Exemple X : Titre de l'Exemple

**Description :**
Description de l'exemple

**Code :**
```langage
code de l'exemple
```

**Résultat :**
Résultat attendu
```

### Format des Liens de Navigation

**En Bas de Chapitre :**
```markdown
---

**Prochain Chapitre :** [Chapitre X : Titre](./Chapitre_X.md)

**Retour :** [Table des Matières](../README.md)
```

### Format des Références

**Références aux Chapitres :**
```markdown
Voir [Chapitre X](../Partie_X/Chapitre_X.md)
```

**Références aux Sections :**
```markdown
Voir [Section X.Y](#x-y-section)
```

### Format des Métadonnées

**En-tête de Fichier (Optionnel) :**
```markdown
---
title: Titre du Chapitre
partie: Partie X
chapitre: Chapitre Y
date: 2026
---
```

## Règles de Style

### Titres
- Utiliser titre de niveau 1 (`#`) uniquement pour le titre principal
- Titres de niveau 2 (`##`) pour sections principales
- Titres de niveau 3 (`###`) pour sous-sections
- Titres de niveau 4 (`####`) pour sous-sous-sections

### Emphase
- **Gras** pour termes importants, concepts clés
- *Italique* pour citations, termes techniques
- `Code` pour noms de fichiers, commandes, code

### Espacement
- Ligne vide avant et après les titres
- Ligne vide avant et après les blocs de code
- Ligne vide avant et après les tableaux

### Numérotation
- Numérotation cohérente (X.Y.Z)
- Numérotation continue dans chaque chapitre

### Liens
- Tous les liens doivent être fonctionnels
- Utiliser chemins relatifs
- Vérifier liens régulièrement

## Checklist de Formatage

### Avant Publication
- [ ] Tous les titres correctement formatés
- [ ] Tous les liens fonctionnels
- [ ] Code correctement formaté
- [ ] Tableaux correctement formatés
- [ ] Espacement cohérent
- [ ] Numérotation cohérente
- [ ] Références croisées correctes
- [ ] Navigation cohérente

---

**Retour :** [README.md](README.md)

