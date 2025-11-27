# Chapitre 4 : Grammaire Formelle et Conformité

## 4.1 EBNF Complète (ISO/IEC 14977)

### Introduction à la Notation EBNF

La **Extended Backus-Naur Form (EBNF)** est une notation métasyntaxique utilisée pour décrire formellement la syntaxe d'un langage. La version standardisée par **ISO/IEC 14977** garantit une notation non ambiguë et universellement comprise.

### Avantages de la Grammaire Formelle

**1. Non-Ambiguïté**
- Chaque construction syntaxique a une interprétation unique
- Élimination des interprétations multiples
- Parsing déterministe garanti

**2. Complétude**
- Toutes les constructions valides sont définies
- Aucune construction non documentée
- Couverture exhaustive de la syntaxe

**3. Vérifiabilité**
- Tests de conformité automatisables
- Validation par outils spécialisés
- Génération automatique de parsers

**4. Standardisation**
- Conformité ISO/IEC 14977
- Reconnaissance internationale
- Compatibilité avec outils existants

### Grammaire MML v1.0 Complète (Syntaxe Textuelle)

```
(* ============================================ *)
(* MML v1.0 - Grammaire EBNF ISO/IEC 14977     *)
(* Syntaxe Textuelle Ligne par Ligne           *)
(* ============================================ *)

document        = { line } , [ newline ] ;
line            = element-line | empty-line ;
element-line    = tag , ":" , content ;
empty-line      = newline ;

tag             = title-tag
                | header-tag
                | paragraph-tag
                | link-tag
                | metadata-tag
                | image-tag
                | code-tag
                | quote-tag
                | config-tag
                | packet-tag
                | security-tag ;

title-tag       = "T" ;
header-tag      = "H" ;
paragraph-tag   = "P" ;
link-tag        = "L" ;
metadata-tag    = "M" ;
image-tag       = "IMG" ;
code-tag        = "C" ;
quote-tag       = "Q" ;
config-tag      = "CFG" ;
packet-tag      = "PKT" ;

security-tag    = hash-tag
                | sign-tag
                | encrypt-tag ;
hash-tag        = "HASH" ;
sign-tag        = "SIGN" ;
encrypt-tag     = "ENCRYPT" ;

content         = simple-content | structured-content ;

simple-content  = { any-char-except-colon } ;

structured-content = link-content | metadata-content | image-content ;

link-content    = link-text , "|" , link-target ;
link-text       = { any-char-except-pipe } ;
link-target     = { any-char } ;

metadata-content = metadata-key , "|" , metadata-value ;
metadata-key    = { any-char-except-pipe } ;
metadata-value  = { any-char } ;

image-content   = image-description , "|" , image-url ;
image-description = { any-char-except-pipe } ;
image-url       = { any-char } ;

(* Caractères et Types de Base *)
any-char        = ? Tous caractères UTF-8 sauf newline ? ;
any-char-except-colon = ? Tous caractères UTF-8 sauf ':' et newline ? ;
any-char-except-pipe = ? Tous caractères UTF-8 sauf '|' et newline ? ;
newline         = "\n" | "\r\n" | "\r" ;

(* Métadonnées de Routage *)
routing-metadata = sender-metadata | recipient-metadata | timestamp-metadata ;
sender-metadata = "M:Sender|" , identifier ;
recipient-metadata = "M:Recipient|" , ( identifier | "ALL" ) ;
timestamp-metadata = "M:Timestamp|" , iso8601-utc ;

identifier      = { letter | digit | "_" | "-" } ;
iso8601-utc     = year , "-" , month , "-" , day , "T" , hour , ":" , minute , ":" , second , "Z" ;
year            = digit , digit , digit , digit ;
month           = "0" , ( "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" )
                | "1" , ( "0" | "1" | "2" ) ;
day             = "0" , ( "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" )
                | ( "1" | "2" ) , digit
                | "3" , ( "0" | "1" ) ;
hour            = ( "0" | "1" ) , digit
                | "2" , ( "0" | "1" | "2" | "3" ) ;
minute          = ( "0" | "1" | "2" | "3" | "4" | "5" ) , digit ;
second          = ( "0" | "1" | "2" | "3" | "4" | "5" ) , digit ;

(* Caractères *)
letter          = "A" | "B" | "C" | "D" | "E" | "F" | "G" | "H" | "I" | "J" | "K" | "L" | "M" 
                | "N" | "O" | "P" | "Q" | "R" | "S" | "T" | "U" | "V" | "W" | "X" | "Y" | "Z"
                | "a" | "b" | "c" | "d" | "e" | "f" | "g" | "h" | "i" | "j" | "k" | "l" | "m"
                | "n" | "o" | "p" | "q" | "r" | "s" | "t" | "u" | "v" | "w" | "x" | "y" | "z" ;
digit           = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;

(* Sécurité *)
hash-content    = hash-algorithm , ":" , hash-value ;
hash-algorithm  = "SHA256" | "SHA512" | token ;
hash-value      = { hex-digit } ;
hex-digit       = digit | "A" | "B" | "C" | "D" | "E" | "F" | "a" | "b" | "c" | "d" | "e" | "f" ;

sign-content    = sign-algorithm , ":" , sign-key , ":" , sign-value ;
sign-algorithm  = "ED25519" | "ECDSA-P256" | token ;
sign-key        = base64-string ;
sign-value      = base64-string ;
base64-string   = { base64-char } ;
base64-char     = letter | digit | "+" | "/" | "=" ;

encrypt-content = encrypt-algorithm , ":" , key-id ;
encrypt-algorithm = "AES256" | "AES256-GCM" | token ;
key-id          = identifier ;

token           = { letter | digit | "_" | "-" } ;
```

### Explication des Symboles EBNF

- `=` : Définition (le symbole de gauche est défini par la règle de droite)
- `,` : Concatenation (éléments dans l'ordre)
- `|` : Alternative (un des éléments)
- `{ }` : Répétition zéro ou plusieurs fois
- `[ ]` : Optionnel (zéro ou une fois)
- `( )` : Groupement
- `"..."` : Littéral (chaîne exacte)
- `? ... ?` : Commentaire ou définition informelle

### Structure Hiérarchique

```
document
  └── { line }
      ├── element-line
      │   ├── tag
      │   ├── ":"
      │   └── content
      └── empty-line
```

Cette structure garantit que tout document MML valide suit cette hiérarchie exacte.

### Règles de Production Principales

**Document :**
```
document = { line } , [ newline ] ;
```

**Ligne :**
```
line = element-line | empty-line ;
element-line = tag , ":" , content ;
```

**Balises :**
```
tag = title-tag | header-tag | paragraph-tag | link-tag | metadata-tag | ...
```

**Contenu Structuré :**
```
link-content = link-text , "|" , link-target ;
metadata-content = metadata-key , "|" , metadata-value ;
```

### Validation de la Grammaire

Un parser conforme **MUST** implémenter cette grammaire exactement telle que définie. Toute déviation constitue une non-conformité au standard.

## 4.2 Règles de Conformité (RFC 2119 / 8174)

### Introduction aux Mots-Clés Normatifs

Les spécifications MML utilisent les mots-clés définis dans **RFC 2119** et clarifiés dans **RFC 8174** pour exprimer les niveaux d'exigence de manière non ambiguë.

### Mots-Clés et Signification

**MUST / MUST NOT**
- **Signification** : Exigence absolue, non négociable
- **Usage** : Règles critiques pour la conformité
- **Conséquence** : Non-conformité si non respecté
- **Exemple** : "Un document MML **MUST** utiliser l'encodage UTF-8"

**SHOULD / SHOULD NOT**
- **Signification** : Recommandation forte avec justification requise pour non-conformité
- **Usage** : Bonnes pratiques fortement recommandées
- **Conséquence** : Conformité possible mais déconseillée si non respecté
- **Exemple** : "Les métadonnées de routage **SHOULD** être présentes"

**MAY**
- **Signification** : Option permise à la discrétion de l'implémentation
- **Usage** : Fonctionnalités optionnelles
- **Conséquence** : Absence acceptable
- **Exemple** : "Un document **MAY** contenir plusieurs éléments `H:`"

### Application aux Éléments MML

#### Éléments Obligatoires

**Aucun élément n'est strictement obligatoire**, mais :

- **T:** (Titre) : **SHOULD** être présent (recommandé)
- **M:Sender**, **M:Recipient**, **M:Timestamp** : **SHOULD** être présents pour le routage

#### Éléments Optionnels

Tous les autres éléments sont **MAY** (optionnels) :
- **H:** (Section)
- **P:** (Paragraphe)
- **L:** (Lien)
- **M:** (Métadonnées autres que routage)
- **IMG:** (Image)
- **C:** (Code)
- **Q:** (Citation)
- **CFG:** (Configuration)
- **PKT:** (Packet)

#### Règles de Format

- Format TAG:contenu **MUST** être respecté
- Séparateur `:` **MUST** être présent
- Séparateur `|` **MUST** être présent dans `L:` et `M:`
- Encodage UTF-8 **MUST** être utilisé
- Un élément par ligne **MUST** être respecté

## 4.3 Validation Structurelle

### Processus de Validation

**Étape 1 : Parsing Lexical**
- Détection des balises
- Identification des séparateurs
- Extraction du contenu

**Étape 2 : Parsing Syntaxique**
- Vérification de la grammaire EBNF
- Validation de la structure
- Détection des erreurs de format

**Étape 3 : Validation Sémantique**
- Vérification des métadonnées de routage
- Validation des formats (timestamp, coordonnées)
- Contrôle de cohérence

**Étape 4 : Validation de Sécurité**
- Vérification des checksums (si présents)
- Validation des signatures (si présentes)
- Contrôle d'intégrité

### Erreurs Communes

**Erreur 1 : Séparateur `:` manquant**
```
T Titre sans deux-points
```
**Correction :**
```
T:Titre avec deux-points
```

**Erreur 2 : Plusieurs éléments sur une ligne**
```
T:Titre P:Paragraphe
```
**Correction :**
```
T:Titre
P:Paragraphe
```

**Erreur 3 : Séparateur `|` manquant dans `M:`**
```
M:Clé Valeur
```
**Correction :**
```
M:Clé|Valeur
```

**Erreur 4 : Format timestamp invalide**
```
M:Timestamp|2025-11-15 10:00:00
```
**Correction :**
```
M:Timestamp|2025-11-15T10:00:00Z
```

## 4.4 Gestion des Erreurs

### Stratégies de Parsing Tolérant

**Mode Strict :**
- Rejet immédiat en cas d'erreur
- Utilisé pour validation formelle
- Conformité totale requise

**Mode Tolérant :**
- Ignore les lignes invalides
- Continue le parsing
- Utilisé pour récupération partielle

**Mode Hybride :**
- Validation stricte des éléments critiques
- Tolérance pour éléments optionnels
- Recommandé pour la plupart des cas

### Récupération d'Erreurs

**Ligne invalide :**
- Ignorer la ligne
- Continuer avec la ligne suivante
- Logger l'erreur pour diagnostic

**Balise inconnue :**
- Traiter comme texte brut
- Conserver pour compatibilité future
- Avertir l'utilisateur

**Contenu malformé :**
- Parser partiellement si possible
- Utiliser le contenu valide
- Marquer comme partiellement valide

## Conclusion du Chapitre

La grammaire EBNF formelle garantit la non-ambiguïté et la conformité du MML. Les règles de conformité (MUST/SHOULD/MAY) définissent clairement les exigences et les options, permettant une implémentation flexible tout en maintenant la cohérence du standard.

La validation structurelle et la gestion d'erreurs robuste permettent une utilisation fiable du MML dans des environnements variés, des systèmes stricts aux environnements dégradés.

---

**Prochain Chapitre :** [Chapitre 5 : Sécurité et Intégrité](./Chapitre_05_Securite_Integrite.md)
