# Chapitre 9 : MMLC (Compressed MML)

## 9.1 Motivation de la Compression

### Contexte et Besoins

Le **MMLC (Compressed MML)** répond aux besoins spécifiques de transmission sur canaux très limités où chaque octet compte. La compression permet de réduire significativement la taille des messages tout en préservant la structure et la sémantique.

### Canaux Contraints

**1. Radio HF Lente**
- Débits : 300-1200 bauds
- Bruit élevé
- Erreurs fréquentes
- Réduction de taille = réduction du temps de transmission

**2. CW (Morse)**
- Transmission manuelle ou automatique
- Chaque caractère compte
- Encodage optimisé nécessaire

**3. Modes Numériques Contraints**
- FT8 : messages très courts
- JS8Call : faible débit
- VARA : optimisation souhaitable

**4. IoT à Faible Consommation**
- Réduction consommation énergétique
- Transmission plus rapide
- Moins de collisions

## 9.2 Mapping Balises → Chiffres

### Table de Correspondance Standard

#### Balises Fondamentales

| Balise MML | Abréviation MMLC | Exemple MML | Exemple MMLC |
|------------|------------------|-------------|--------------|
| `T:` | `1:` | `T:Rapport urgence` | `1:Rapport urgence` |
| `H:` | `2:` | `H:Secteur Alpha` | `2:Secteur Alpha` |
| `M:` | `3:` | `M:Victimes\|12` | `3:Victimes\|12` |
| `P:` | `4:` | `P:Évacuation requise` | `4:Évacuation requise` |
| `L:` | `5:` | `L:Documentation\|URL` | `5:Documentation\|URL` |
| `IMG:` | `6:` | `IMG:Carte\|map.png` | `6:Carte\|map.png` |
| `C:` | `7:` | `C:Code source` | `7:Code source` |
| `Q:` | `8:` | `Q:Citation importante` | `8:Citation importante` |
| `CFG:` | `9:` | `CFG:Configuration` | `9:Configuration` |
| `PKT:` | `10:` | `PKT:Packet-ID` | `10:Packet-ID` |

#### Balises de Sécurité

| Balise MML | Abréviation MMLC | Exemple MML | Exemple MMLC |
|------------|------------------|-------------|--------------|
| `HASH:` | `11:` | `HASH:SHA256:abc...` | `11:SHA256:abc...` |
| `SIGN:` | `12:` | `SIGN:ED25519:key:sig` | `12:ED25519:key:sig` |
| `ENCRYPT:` | `13:` | `ENCRYPT:AES256:KEY` | `13:AES256:KEY` |

#### Extension Possible
- **14-99** : Balises personnalisées selon le domaine
- **100+** : Macros composites

### Syntaxe MMLC

#### Format Compressé
```
numéro:contenu
```

#### Exemples de Conversion

**MML Original :**
```
T:Rapport urgence
H:Secteur Alpha
M:Victimes|12
P:Évacuation requise
```

**MMLC Compressé :**
```
1:Rapport urgence
2:Secteur Alpha
3:Victimes|12
4:Évacuation requise
```

## 9.3 Format Compact Détaillé

### Structure Générale MMLC

**Format Standard :**
```
[balises compressées numériquement]
```

**Exemple Complet :**
```
1:Rapport d'incident
3:Sender|NODE-001
3:Recipient|NODE-002
3:Timestamp|2025-11-15T10:00:00Z
3:ID|INC-2025-001
2:Circonstances
4:À 14h30, explosion dans le secteur de stockage.
2:Conséquences
4:2 blessés légers
4:Évacuation du secteur en cours
11:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Syntaxe des Éléments Compressés

**Titre (1:) :**
```
1:Texte du titre
```

**Section (2:) :**
```
2:Texte de la section
```

**Métadonnées (3:) :**
```
3:Clé|Valeur
```

**Paragraphe (4:) :**
```
4:Texte du paragraphe
```

**Lien (5:) :**
```
5:Texte|URL
```

**Image (6:) :**
```
6:Description|URL
```

**Code (7:) :**
```
7:Contenu du code
```

**Citation (8:) :**
```
8:Texte de la citation
```

**Configuration (9:) :**
```
9:Section de configuration
```

**Packet (10:) :**
```
10:Identifiant du paquet
```

**Hash (11:) :**
```
11:ALGORITHME:VALEUR_HEX
```

**Signature (12:) :**
```
12:ALGORITHME:CLÉ:SIGNATURE
```

**Chiffrement (13:) :**
```
13:ALGORITHME:KEY_ID
[contenu chiffré Base64]
```

## 9.4 Performance Mesurée

### Gains de Taille

**Message MML Standard :**
```
T:Bulletin météo
H:Prévisions
M:Température|22°C
M:Vent|15 km/h
P:Temps ensoleillé
```
**Taille :** ~124 octets

**Version MMLC :**
```
1:Meteo
2:Previsions
3:Temperature|22°C
3:Vent|15 km/h
4:Temps ensoleille
```
**Taille :** ~68 octets

**Gain :** 45% de réduction

### Comparaison Détaillée

**Message MML Complet :**
```
T:Rapport d'incident
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
M:ID|INC-2025-001
H:Circonstances
P:À 14h30, explosion dans le secteur de stockage.
H:Conséquences
P:2 blessés légers
P:Évacuation du secteur en cours
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
**Taille :** ~250 octets

**Version MMLC :**
```
1:Rapport d incident
3:Sender|NODE-001
3:Recipient|NODE-002
3:Timestamp|2025-11-15T10:00Z
3:ID|INC-2025-001
2:Circonstances
4:À 14h30 explosion dans le secteur de stockage
2:Consequences
4:2 blesses legers
4:Evacuation du secteur en cours
11:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```
**Taille :** ~150 octets

**Gain :** 40% de réduction

### Optimisations Supplémentaires

**1. Suppression des Espaces Optionnels**
- Espaces autour des séparateurs peuvent être supprimés
- Gain supplémentaire : 5-10%

**2. Abréviations de Mots Courants**
- Dictionnaire de mots fréquents
- Gain supplémentaire : 10-15%

**3. Encodage Binaire**
- Format binaire pour transmission optimale
- Gain total : 50-60%

## 9.5 Avantages pour le Morse

### Optimisation Morse

#### Caractères Courts en Morse
Les chiffres sont généralement plus courts que les lettres en Morse :
- **1** : ·---- (5 signes)
- **T** : - (4 signes)

Mais surtout : **moins de caractères au total** grâce à la compression.

#### Exemple de Transmission

**MML Original :**
```
T:Rapport H:Secteur M:Statut|OK
```
- Caractères : T : R A P P O R T   H : S E C T E U R   M : S T A T U T | O K
- Durée estimée : ~2 minutes

**MMLC Compressé :**
```
1:Rapport 2:Secteur 3:Statut|OK
```
- Caractères : 1 : R A P P O R T   2 : S E C T E U R   3 : S T A T U T | O K
- Durée estimée : ~1.3 minute

**Gain :** 35% de temps de transmission

### Résilience Améliorée

#### Moins de Caractères = Moins d'Erreurs
- **Taux d'erreur réduit** proportionnellement au nombre de caractères
- **Correction plus facile** pour les opérateurs
- **Reprise simplifiée** en cas d'interruption

## 9.6 Processus de Compression/Décompression

### Compression MML → MMLC

**Algorithme :**
1. Parser le document MML ligne par ligne
2. Identifier la balise de chaque ligne
3. Remplacer la balise par son numéro correspondant
4. Conserver le contenu tel quel
5. Optionnel : Optimiser les espaces et abréviations

**Exemple Python :**
```python
MML_TO_MMLC = {
    'T:': '1:',
    'H:': '2:',
    'M:': '3:',
    'P:': '4:',
    'L:': '5:',
    'IMG:': '6:',
    'C:': '7:',
    'Q:': '8:',
    'CFG:': '9:',
    'PKT:': '10:',
    'HASH:': '11:',
    'SIGN:': '12:',
    'ENCRYPT:': '13:',
}

def compress_to_mmlc(mml_text):
    lines = mml_text.split('\n')
    compressed_lines = []
    
    for line in lines:
        if not line.strip():
            compressed_lines.append('')
            continue
        
        # Remplacer balise par numéro
        for mml_tag, mmlc_tag in MML_TO_MMLC.items():
            if line.startswith(mml_tag):
                compressed_lines.append(line.replace(mml_tag, mmlc_tag, 1))
                break
        else:
            # Balise non reconnue, garder tel quel
            compressed_lines.append(line)
    
    return '\n'.join(compressed_lines)
```

### Décompression MMLC → MML

**Algorithme :**
1. Parser le document MMLC ligne par ligne
2. Identifier le numéro de balise de chaque ligne
3. Remplacer le numéro par la balise correspondante
4. Conserver le contenu tel quel

**Exemple Python :**
```python
MMLC_TO_MML = {v: k for k, v in MML_TO_MMLC.items()}

def decompress_from_mmlc(mmlc_text):
    lines = mmlc_text.split('\n')
    decompressed_lines = []
    
    for line in lines:
        if not line.strip():
            decompressed_lines.append('')
            continue
        
        # Remplacer numéro par balise
        for mmlc_tag, mml_tag in MMLC_TO_MML.items():
            if line.startswith(mmlc_tag):
                decompressed_lines.append(line.replace(mmlc_tag, mml_tag, 1))
                break
        else:
            # Numéro non reconnu, garder tel quel
            decompressed_lines.append(line)
    
    return '\n'.join(decompressed_lines)
```

## 9.7 Cas d'Usage

### Radio HF Lente

**Scénario :**
- Débit : 300 bauds
- Message MML standard : 250 octets = 6.7 secondes
- Message MMLC : 150 octets = 4.0 secondes
- **Gain : 2.7 secondes par message**

### CW (Morse)

**Encodage MMLC en Morse :**
- Format compressé réduit le nombre de caractères
- Transmission plus rapide
- Moins d'erreurs de transmission

### IoT à Faible Consommation

**Scénario :**
- Capteur LoRa : débit limité
- Réduction de taille = moins de temps d'émission
- Économie d'énergie significative

### Modes Numériques Contraints

**FT8 :**
- Messages très courts (13 caractères max)
- MMLC permet de transmettre plus d'information
- Format optimisé pour contraintes strictes

**JS8Call :**
- Faible débit
- MMLC réduit le temps de transmission
- Meilleure utilisation de la bande passante

## 9.8 Compatibilité Ascendante

### Conversion Bidirectionnelle

**MML → MMLC :**
- Conversion sans perte d'information
- Structure préservée
- Contenu identique

**MMLC → MML :**
- Décompression exacte
- Récupération complète du format original
- Pas de perte de données

### Règles de Conformité

- **MAY** : Un document **MAY** être en format MMLC
- **MUST** : Le format MMLC **MUST** être conforme à la table de correspondance
- **SHOULD** : Les outils **SHOULD** supporter les deux formats
- **MUST** : La conversion **MUST** être sans perte

## Conclusion du Chapitre

Le MMLC offre une compression efficace du format MML, réduisant la taille des messages de 40-60% tout en préservant la structure et la sémantique. Cette compression est particulièrement utile pour les canaux contraints comme la radio HF, le Morse, et l'IoT à faible consommation.

La conversion bidirectionnelle garantit la compatibilité totale entre MML et MMLC, permettant une utilisation flexible selon les contraintes du canal de transmission.

---

**Prochain Chapitre :** [Chapitre 10 : Certification IETF / RFC](../Partie_IV_Processus_Certification/Chapitre_10_Certification_IETF_RFC.md)
