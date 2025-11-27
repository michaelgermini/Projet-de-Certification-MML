# Annexe A : Grammaire EBNF Complète

## Grammaire MML v1.0 - ISO/IEC 14977

### Grammaire Complète (Syntaxe Textuelle)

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

## Explication des Symboles EBNF

- `=` : Définition (le symbole de gauche est défini par la règle de droite)
- `,` : Concatenation (éléments dans l'ordre)
- `|` : Alternative (un des éléments)
- `{ }` : Répétition zéro ou plusieurs fois
- `[ ]` : Optionnel (zéro ou une fois)
- `( )` : Groupement
- `"..."` : Littéral (chaîne exacte)
- `? ... ?` : Commentaire ou définition informelle

## Structure Hiérarchique

```
document
  └── { line }
      ├── element-line
      │   ├── tag
      │   ├── ":"
      │   └── content
      └── empty-line
```

## Règles de Production Principales

### Document
```
document = { line } , [ newline ] ;
```

### Ligne
```
line = element-line | empty-line ;
element-line = tag , ":" , content ;
```

### Balises
```
tag = title-tag | header-tag | paragraph-tag | link-tag | metadata-tag | ...
```

### Contenu Structuré
```
link-content = link-text , "|" , link-target ;
metadata-content = metadata-key , "|" , metadata-value ;
```

## Exemples de Parsing

### Exemple 1 : Message Simple

**Document MML :**
```
T:Message de test
M:Sender|ALICE
M:Recipient|BOB
P:Contenu du message
```

**Parsing selon la grammaire :**
- Ligne 1 : `title-tag` (`T`) + `:` + `simple-content` (`Message de test`)
- Ligne 2 : `metadata-tag` (`M`) + `:` + `metadata-content` (`Sender|ALICE`)
- Ligne 3 : `metadata-tag` (`M`) + `:` + `metadata-content` (`Recipient|BOB`)
- Ligne 4 : `paragraph-tag` (`P`) + `:` + `simple-content` (`Contenu du message`)

### Exemple 2 : Message avec Lien

**Document MML :**
```
T:Titre
L:Documentation|https://example.com
```

**Parsing selon la grammaire :**
- Ligne 1 : `title-tag` (`T`) + `:` + `simple-content` (`Titre`)
- Ligne 2 : `link-tag` (`L`) + `:` + `link-content` (`Documentation|https://example.com`)
  - `link-text` = `Documentation`
  - `|` = séparateur
  - `link-target` = `https://example.com`

### Exemple 3 : Message avec Sécurité

**Document MML :**
```
T:Message sécurisé
P:Contenu
HASH:SHA256:abc123def456...
SIGN:ED25519:key:signature
```

**Parsing selon la grammaire :**
- Ligne 1 : `title-tag` (`T`) + `:` + `simple-content` (`Message sécurisé`)
- Ligne 2 : `paragraph-tag` (`P`) + `:` + `simple-content` (`Contenu`)
- Ligne 3 : `hash-tag` (`HASH`) + `:` + `hash-content` (`SHA256:abc123def456...`)
- Ligne 4 : `sign-tag` (`SIGN`) + `:` + `sign-content` (`ED25519:key:signature`)

## Validation de la Grammaire

Un parser conforme **MUST** implémenter cette grammaire exactement telle que définie. Toute déviation constitue une non-conformité au standard.

### Points de Validation

1. **Structure de ligne** : Chaque ligne **MUST** respecter `tag ":" content`
2. **Balises valides** : Le tag **MUST** être une balise reconnue
3. **Séparateurs** : Les balises structurées **MUST** utiliser `|` correctement
4. **Encodage** : Le document **MUST** être en UTF-8
5. **Métadonnées** : Les métadonnées de routage **SHOULD** être présentes

## Conformité ISO/IEC 14977

Cette grammaire est conforme à la norme **ISO/IEC 14977** pour la notation EBNF, garantissant :
- Non-ambiguïté syntaxique
- Complétude de la définition
- Vérifiabilité automatisable
- Compatibilité avec outils standards

---

**Retour :** [Table des Matières](../README.md) | [Annexe B : Liste des Balises](../Annexe_B_Liste_Balises_MML.md) | [Chapitre 4 : Grammaire Formelle](../Partie_II_Specifications_Techniques/Chapitre_04_Grammaire_Formelle.md)
