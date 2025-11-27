# Tutoriel 3 : Création d'Alertes d'Urgence avec MML-E

## Objectif

Apprendre à créer des alertes d'urgence avec le profil MML-E (Emergency).

## Prérequis

- Avoir complété les [Tutoriels 1](tutoriel_01_premiers_pas.md) et [2](tutoriel_02_validation.md)
- Comprendre les bases de MML

## Étape 1 : Métadonnées MML-E Essentielles

Le profil MML-E ajoute des métadonnées spécifiques pour les urgences :

```
M:Status|CRITICAL|HIGH|MEDIUM|LOW|INFO
M:Type|FIRE|FLOOD|EARTHQUAKE|MEDICAL|SECURITY|OTHER
M:Priority|1|2|3|HIGH|MEDIUM|LOW
M:GPS|latitude,longitude
```

## Étape 2 : Structure d'une Alerte de Base

```
T:ALERTE INCENDIE
M:Sender|FIRE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|CRITICAL
M:Type|FIRE
M:Priority|1
P:Incendie signalé dans un immeuble résidentiel.
```

## Étape 3 : Ajouter la Localisation GPS

```
T:ALERTE INCENDIE
M:Sender|FIRE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|CRITICAL
M:Type|FIRE
M:GPS|46.9481,7.4474
M:Priority|1
P:Incendie dans immeuble résidentiel à la position indiquée.
```

## Étape 4 : Alerte avec Détails

```
T:ALERTE MÉDICALE
M:Sender|MEDICAL-001
M:Recipient|AMBULANCE-ALL
M:Timestamp|2025-11-15T15:45:00Z
M:Status|HIGH
M:Type|MEDICAL
M:GPS|46.9481,7.4474
M:Priority|HIGH
M:Victims|2
M:Injured|1
M:Need|AMBULANCE
P:Accident de la route avec blessés.
P:Besoin urgent d'ambulance.
```

## Étape 5 : Métadonnées Avancées MML-E

```
T:ALERTE INONDATION
M:Sender|FLOOD-001
M:Recipient|ALL
M:Timestamp|2025-11-15T16:00:00Z
M:Status|CRITICAL
M:Type|FLOOD
M:GPS|46.9481,7.4474
M:Priority|1
M:Severity|SEVERE
M:Affected|50
M:Evacuation|REQUIRED
P:Inondation majeure détectée.
P:Évacuation requise immédiatement.
```

## Étape 6 : Types d'Alertes Supportés

| Type | Description | Exemple |
|------|-------------|---------|
| FIRE | Incendie | `M:Type|FIRE` |
| FLOOD | Inondation | `M:Type|FLOOD` |
| EARTHQUAKE | Séisme | `M:Type|EARTHQUAKE` |
| MEDICAL | Urgence médicale | `M:Type|MEDICAL` |
| SECURITY | Sécurité | `M:Type|SECURITY` |
| OTHER | Autre | `M:Type|OTHER` |

## Étape 7 : Niveaux de Priorité

| Priorité | Valeur | Usage |
|----------|--------|-------|
| Critique | `1` ou `CRITICAL` | Danger immédiat |
| Haute | `2` ou `HIGH` | Urgent |
| Moyenne | `3` ou `MEDIUM` | Important |
| Basse | `LOW` | Information |

## Exercices Pratiques

### Exercice 1 : Alerte Incendie Simple
Créez une alerte d'incendie avec localisation GPS.

### Exercice 2 : Alerte Médicale Complète
Créez une alerte médicale avec nombre de victimes et besoins.

### Exercice 3 : Alerte Sécurité
Créez une alerte de sécurité avec niveau de priorité.

## Cas d'Usage Réels

### Exemple 1 : Radioamateur
```
T:ALERTE ARES
M:Sender|HAM-001
M:Recipient|ARES-ALL
M:Timestamp|2025-11-15T17:00:00Z
M:Status|HIGH
M:Type|MEDICAL
M:GPS|46.9481,7.4474
M:Priority|HIGH
P:Besoin d'assistance médicale urgente.
```

### Exemple 2 : Protection Civile
```
T:ALERTE PROTECTION CIVILE
M:Sender|PC-001
M:Recipient|ALL
M:Timestamp|2025-11-15T18:00:00Z
M:Status|CRITICAL
M:Type|FLOOD
M:GPS|46.9481,7.4474
M:Priority|1
M:Evacuation|REQUIRED
P:Évacuation immédiate requise.
```

## Prochaines Étapes

- [Tutoriel 4 : MML-S Sécurisé](tutoriel_04_mml_s.md)
- [Tutoriel 5 : Intégration](tutoriel_05_integration.md)

---

**Retour :** [README.md](../README.md)

