# Tutoriel 1 : Premiers Pas avec MML

## Objectif

Créer votre premier message MML et comprendre les bases du langage.

## Prérequis

- Aucun ! Ce tutoriel est pour débutants complets.

## Étape 1 : Comprendre la Structure MML

MML utilise une syntaxe textuelle simple, ligne par ligne :

```
T:Titre du message
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
```

**Explication :**
- `T:` = Titre
- `M:` = Métadonnée (format: `M:Clé|Valeur`)
- `P:` = Paragraphe

## Étape 2 : Créer votre Premier Message

Créez un fichier `mon_premier_message.mml` :

```
T:Mon Premier Message MML
M:Sender|MOI
M:Recipient|TOI
M:Timestamp|2025-11-15T10:00:00Z
P:Bonjour ! Ceci est mon premier message MML.
P:J'apprends à utiliser ce langage minimaliste.
```

## Étape 3 : Ajouter des Sections

Ajoutez des sections avec `H:` :

```
T:Message avec Sections
M:Sender|MOI
M:Recipient|TOI
M:Timestamp|2025-11-15T10:00:00Z
H:Introduction
P:Voici l'introduction.
H:Corps
P:Voici le corps du message.
H:Conclusion
P:Voici la conclusion.
```

## Étape 4 : Ajouter des Métadonnées

Les métadonnées permettent d'ajouter des informations supplémentaires :

```
T:Message avec Métadonnées
M:Sender|MOI
M:Recipient|TOI
M:Timestamp|2025-11-15T10:00:00Z
M:Location|Paris, France
M:Priority|HIGH
M:Category|Personnel
P:Message avec plusieurs métadonnées.
```

## Étape 5 : Valider votre Message

Utilisez le validateur MML (si disponible) ou vérifiez manuellement :

**Vérifications :**
- ✅ Chaque ligne commence par une balise valide
- ✅ Les métadonnées utilisent le format `M:Clé|Valeur`
- ✅ Le timestamp est au format ISO8601
- ✅ Pas d'espaces avant les balises

## Exercices Pratiques

### Exercice 1 : Message Simple
Créez un message avec un titre et un paragraphe.

### Exercice 2 : Message avec Sections
Créez un message avec 3 sections différentes.

### Exercice 3 : Message Complet
Créez un message avec titre, sections, paragraphes et métadonnées.

## Prochaines Étapes

- [Tutoriel 2 : Validation](tutoriel_02_validation.md)
- [Tutoriel 3 : MML-E pour Urgences](tutoriel_03_mml_e.md)

---

**Retour :** [README.md](../README.md)

