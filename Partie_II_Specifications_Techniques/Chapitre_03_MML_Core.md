# Chapitre 3 : MML Core - Le Cœur du Langage

## 3.1 Structure de Base

### Architecture Fondamentale

Un document MML valide **MUST** respecter une structure textuelle ligne par ligne. Chaque ligne représente un élément de contenu précédé d'une balise courte. Cette structure garantit la cohérence, la lisibilité et la facilité de parsing.

### Structure Textuelle

Un document MML est composé de **lignes de texte** organisées selon une structure hiérarchique implicite.

**Structure de base :**
```
T:Titre principal du document
H:Section de premier niveau
P:Paragraphe de contenu
H:Sous-section
P:Contenu de la sous-section
```

### Règles Fondamentales de Structure

#### Règle 1 : Un élément par ligne
Chaque ligne ne contient qu'un seul élément MML.

**Valide :**
```
T:Mon titre
P:Mon paragraphe
```

**Invalide :**
```
T:Mon titre P:Mon paragraphe
```

#### Règle 2 : Hiérarchie par position
La hiérarchie est déterminée par l'ordre d'apparition, pas par l'imbrication.

**Structure implicite :**
```
T:Document principal
H:Chapitre 1
P:Contenu chapitre 1
H:Chapitre 2
P:Contenu chapitre 2
```

#### Règle 3 : Encodage UTF-8
Tous les documents MML utilisent l'encodage UTF-8.

### Format Canonique

**Syntaxe élémentaire :**
```
TAG:contenu
```

**Composants :**
- **TAG** : Balise courte (1-4 caractères, généralement majuscules)
- **:** : Séparateur obligatoire (deux points)
- **contenu** : Texte libre (peut être vide)

### Gestion des Retours Ligne

**Règles des sauts de ligne :**
- Chaque élément occupe exactement une ligne
- Les lignes vides sont ignorées
- Le document se termine par un retour ligne optionnel

**Exemple valide :**
```
T:Mon document
P:Ligne 1
P:Ligne 2

P:Ligne 4
```

### Gestion des Espaces

**Espaces significatifs :**
- **Avant le TAG** : Ignorés (indentation permise)
- **Après le :** : Ignorés
- **Dans le contenu** : Préservés

**Exemples :**
```
  T:  Mon titre
P:   Contenu avec espaces
```

**Équivaut à :**
```
T:Mon titre
P:Contenu avec espaces
```

## 3.2 Les Balises Fondamentales

### T: — Titre (Title)

**Usage :** Définit le titre principal du document.

**Syntaxe :**
```
T:Texte du titre
```

**Exemples :**
```
T:Rapport d'urgence
T:Guide de survie
T:Inventaire médical
```

**Règles de Conformité :**
- Un seul `T:` par document (recommandé)
- Place en début de document
- Texte court et descriptif

### H: — Section / En-tête (Header)

**Usage :** Définit les sections et sous-sections du document.

**Syntaxe :**
```
H:Texte de la section
```

**Exemples :**
```
H:Introduction
H:Matériel requis
H:Procédure d'urgence
H:Chapitre 1 : Les bases
```

**Hiérarchie implicite :**
La hiérarchie est déterminée par l'ordre d'apparition :
```
T:Manuel de survie
H:Chapitre 1
H:Section 1.1
H:Section 1.2
H:Chapitre 2
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Hiérarchie déterminée par position

### P: — Paragraphe (Paragraph)

**Usage :** Contient le texte principal du document.

**Syntaxe :**
```
P:Texte du paragraphe
```

**Exemples :**
```
P:Ceci est un paragraphe de texte normal.
P:En cas d'urgence, suivez cette procédure.
P:Le patient présente les symptômes suivants.
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Texte peut être multiligne (mais reste sur une ligne physique)
- Pas de limitation de longueur
- Support des espaces et ponctuation

### L: — Lien (Link)

**Usage :** Crée des références vers d'autres ressources.

**Syntaxe :**
```
L:Texte du lien|URL ou référence
```

**Exemples :**
```
L:Consulter la carte|https://maps.example.com/sector-alpha
L:Manuel complet|manuel-survie.pdf
L:Coordonnées GPS|48.8566,2.3522
L:Contact radio|Fréquence 145.500 MHz
```

**Formats supportés :**
- **URLs web** : http://, https://
- **Fichiers locaux** : .pdf, .doc, etc.
- **Coordonnées** : latitude,longitude
- **Fréquences radio** : MHz, kHz
- **Références internes** : autres documents MML

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Format : `L:Texte|URL` (séparateur `|` obligatoire)

### M: — Métadonnée (Metadata)

**Usage :** Ajoute des informations structurées sur le document ou ses éléments.

**Syntaxe :**
```
M:Clé|Valeur
```

**Exemples :**
```
M:Auteur|Dr. Marie Dubois
M:Date|2025-11-15
M:Version|1.2
M:Priorité|CRITIQUE
M:ID|PATIENT-001
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Format clé-valeur avec séparateur `|`
- Clés en majuscules (convention)
- Valeurs peuvent contenir des espaces
- Métadonnées de routage recommandées : `Sender`, `Recipient`, `Timestamp`

### IMG: — Image (Image)

**Usage :** Référence des images ou diagrammes.

**Syntaxe :**
```
IMG:Description de l'image|URL ou chemin
```

**Exemples :**
```
IMG:Carte du secteur|carte-secteur.png
IMG:Schéma électrique|schema-branchement.jpg
IMG:Diagramme de procédure|flowchart-process.svg
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Description obligatoire (accessibilité)
- Support des formats courants : PNG, JPG, SVG, GIF

### C: — Bloc de Code (Code)

**Usage :** Présente du code informatique ou des commandes techniques.

**Syntaxe :**
```
C:Contenu du code
```

**Exemples :**
```
C:SELECT * FROM patients WHERE status = 'critical'
C:function backupData() { return database.save(); }
C:scp fichier.txt user@server:/backup/
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Préservation exacte des espaces et caractères spéciaux
- Pas d'échappement nécessaire (sauf pour `:`)

### Q: — Citation (Quote)

**Usage :** Marque du texte cité ou des informations importantes.

**Syntaxe :**
```
Q:Texte de la citation
```

**Exemples :**
```
Q:En cas d'urgence, restez calme et suivez les procédures établies.
Q:D'après le Dr. Smith : "La vaccination sauve des vies"
Q:Protocole standard : isoler, identifier, traiter
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Usage spécial pour messages d'alerte ou protocoles standard

### CFG: — Configuration (Configuration)

**Usage :** Définit des paramètres de configuration système.

**Syntaxe :**
```
CFG:Section de configuration
M:Paramètre|Valeur
M:Paramètre2|Valeur2
```

**Exemples :**
```
CFG:Paramètres réseau
M:IP|192.168.1.100
M:Masque|255.255.255.0
M:DNS|8.8.8.8

CFG:Paramètres radio
M:Fréquence|145.500
M:Mode|FM
M:Puissance|5W
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Suivi de métadonnées `M:` pour les paramètres

### PKT: — Conteneur DNF (Packet)

**Usage :** Définit un conteneur pour les paquets DNF (Distributed Node Framework).

**Syntaxe :**
```
PKT:Identifiant du paquet
[contenu du paquet]
```

**Exemples :**
```
PKT:URGENCE-MEDICAL
T:Rapport médical d'urgence
H:Patient A
M:État|Critique
P:Nécessite évacuation immédiate
```

**Règles de Conformité :**
- **MAY** être présent zéro ou plusieurs fois
- Utilisé pour encapsulation DNF

## 3.3 Métadonnées de Routage

### Métadonnées Recommandées

Pour les communications structurées, les métadonnées suivantes sont **SHOULD** être présentes :

**Sender (Émetteur) :**
```
M:Sender|NODE-001
```

**Recipient (Destinataire) :**
```
M:Recipient|NODE-002
M:Recipient|ALL
```

**Timestamp (Horodatage) :**
```
M:Timestamp|2025-11-15T10:00:00Z
```

**Format Timestamp :**
- Format ISO8601 UTC : `YYYY-MM-DDTHH:mm:ssZ`
- Fuseau horaire **MUST** être UTC (indiqué par 'Z')
- Précision : Secondes (recommandé)

**Exemple Complet avec Métadonnées :**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
```

## 3.4 Gestion des Caractères Spéciaux

### Caractères Réservés

| Caractère | Usage | Échappement |
|-----------|-------|-------------|
| `:` | Séparateur TAG/contenu | `::` pour `:` dans contenu |
| `\|` | Séparateur dans M:, L: | `\|` pour `\|` dans texte |
| `\n` | Fin de ligne | Implicite |

### Échappement du Caractère `:`

**Problème :** Le caractère `:` peut apparaître dans le contenu normal.

**Solution :** Le premier `:` d'une ligne sépare toujours TAG du contenu. Pour utiliser `:` dans le contenu, doubler le caractère `::`.

**Exemples :**
```
P:Heure : 14h30
P:Format JSON : {"key": "value"}
P:Voici un exemple :: T:Titre dans le texte
```

### Échappement du Caractère `|`

**Dans les métadonnées :** La barre `|` sépare les composants des `M:` et `L:`.

**Échappement :** Pour utiliser `|` dans le contenu :
```
M:Description|Texte avec \| caractère spécial
```

## 3.5 Exemples Complets

### Exemple Minimal Valide

```
T:Message minimal
M:Sender|ALICE
M:Recipient|BOB
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
```

### Exemple Complet Typique

```
T:Rapport d'incident
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
M:ID|INC-2025-001
M:Date|2025-11-15
M:Lieu|Secteur Alpha
M:Gravité|CRITIQUE

H:Circonstances
P:À 14h30, explosion dans le secteur de stockage.
P:Cause probable : fuite de gaz.

H:Conséquences
P:2 blessés légers
P:Matériel endommagé : rack A3-A5
P:Évacuation du secteur en cours

H:Actions entreprises
P:Équipe médicale déployée
P:Sécurisation de la zone
P:Investigation en cours

L:Photos de l'incident|photos-incident.zip
L:Rapport technique détaillé|rapport-complet.pdf
```

### Exemple avec Configuration

```
T:Configuration serveur de secours
M:Version|2.1
M:Dernière modification|2025-11-15T10:30:00Z

CFG:Réseau principal
M:Interface|eth0
M:IP|192.168.1.100
M:Masque|255.255.255.0
M:Passerelle|192.168.1.1

CFG:Réseau de secours
M:Interface|eth1
M:IP|10.0.0.100
M:Masque|255.255.255.0
M:Passerelle|10.0.0.1

CFG:Services critiques
M:Web|actif
M:Base de données|actif
M:Monitoring|actif
```

## Conclusion du Chapitre

Le MML Core définit la structure fondamentale et les éléments de base du langage. La structure textuelle ligne par ligne garantit la simplicité, la robustesse et la facilité de parsing. Les balises courtes (`T:`, `H:`, `P:`, `M:`, `L:`, etc.) permettent une syntaxe minimaliste optimisée pour les environnements contraints.

Les métadonnées de routage (`M:Sender`, `M:Recipient`, `M:Timestamp`) fournissent les informations essentielles au routage, tandis que les autres balises permettent la flexibilité nécessaire pour différents cas d'usage.

---

**Prochain Chapitre :** [Chapitre 4 : Grammaire Formelle et Conformité](./Chapitre_04_Grammaire_Formelle.md)
