# Annexe B : Liste Complète des Balises MML

## Balises MML Core

### `T:` — Titre (Title)
**Type :** Titre principal  
**Format :** `T:contenu`  
**Obligatoire :** Recommandé (SHOULD)  
**Exemple :** `T:Rapport d'urgence`

### `H:` — Section / En-tête (Header)
**Type :** Section ou sous-section  
**Format :** `H:contenu`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `H:Introduction`

### `P:` — Paragraphe (Paragraph)
**Type :** Texte principal  
**Format :** `P:contenu`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `P:Ceci est un paragraphe de texte.`

### `M:` — Métadonnée (Metadata)
**Type :** Information structurée clé-valeur  
**Format :** `M:Clé|Valeur`  
**Obligatoire :** Optionnel (MAY), recommandé pour routage  
**Exemples :**
- `M:Sender|NODE-001`
- `M:Recipient|NODE-002`
- `M:Timestamp|2025-11-15T10:00:00Z`
- `M:GPS|46.9481,7.4474`

**Métadonnées de Routage Recommandées :**
- `M:Sender|` : Identifiant de l'émetteur (SHOULD)
- `M:Recipient|` : Identifiant du destinataire (SHOULD), `ALL` pour broadcast
- `M:Timestamp|` : Horodatage ISO8601 UTC (SHOULD)

### `L:` — Lien (Link)
**Type :** Référence vers ressource  
**Format :** `L:Texte|URL`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `L:Documentation|https://example.com`

### `IMG:` — Image (Image)
**Type :** Référence d'image  
**Format :** `IMG:Description|URL`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `IMG:Carte du secteur|carte.png`

### `C:` — Code (Code)
**Type :** Bloc de code  
**Format :** `C:contenu`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `C:SELECT * FROM table WHERE id = 1`

### `Q:` — Citation (Quote)
**Type :** Citation ou information importante  
**Format :** `Q:contenu`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `Q:Protocole standard : isoler, identifier, traiter`

### `CFG:` — Configuration (Configuration)
**Type :** Section de configuration  
**Format :** `CFG:Section` suivi de `M:` pour paramètres  
**Obligatoire :** Optionnel (MAY)  
**Exemple :**
```
CFG:Réseau principal
M:IP|192.168.1.100
M:Masque|255.255.255.0
```

### `PKT:` — Conteneur DNF (Packet)
**Type :** Conteneur pour paquets DNF  
**Format :** `PKT:Identifiant`  
**Obligatoire :** Optionnel (MAY)  
**Exemple :** `PKT:URGENCE-MEDICAL-001`

## Balises de Sécurité

### `HASH:` — Hash (Intégrité)
**Type :** Empreinte cryptographique  
**Format :** `HASH:ALGORITHME:VALEUR_HEX`  
**Obligatoire :** Recommandé (SHOULD)  
**Algorithme recommandé :** SHA256  
**Exemple :** `HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**Algorithms supportés :**
- `SHA256` : SHA-256 (256 bits, 64 caractères hex)
- `SHA512` : SHA-512 (512 bits, 128 caractères hex)

### `SIGN:` — Signature (Authenticité)
**Type :** Signature cryptographique  
**Format :** `SIGN:ALGORITHME:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64`  
**Obligatoire :** Optionnel (MAY)  
**Algorithme recommandé :** ED25519 ou ECDSA-P256  
**Exemple :** `SIGN:ED25519:MEUCIQ...:MEUCIQ...`

**Algorithms supportés :**
- `ED25519` : Ed25519 (RFC 8032)
- `ECDSA-P256` : ECDSA avec courbe P-256 (FIPS 186-4)

### `ENCRYPT:` — Chiffrement (Confidentialité)
**Type :** Contenu chiffré  
**Format :** `ENCRYPT:ALGORITHME:KEY_ID` suivi de contenu Base64  
**Obligatoire :** Optionnel (MAY)  
**Algorithme recommandé :** AES256-GCM  
**Exemple :**
```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

**Algorithms supportés :**
- `AES256-GCM` : AES-256 en mode GCM (NIST SP 800-38D)
- `AES256` : AES-256 (déprécié, utiliser GCM)

## Balises MML-E (Emergency Profile)

Les balises MML-E utilisent principalement les balises Core avec des conventions spécifiques pour les métadonnées.

### Métadonnées MML-E Spécialisées

**`M:Status|`** — État de la situation  
**Format :** `M:Status|LEVEL`  
**Valeurs :** `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`  
**Exemple :** `M:Status|CRITICAL`

**`M:Type|`** — Type d'urgence  
**Format :** `M:Type|TYPE`  
**Valeurs :** `FIRE`, `MEDICAL`, `SEARCH`, `FLOOD`, `EARTHQUAKE`, etc.  
**Exemple :** `M:Type|FIRE`

**`M:GPS|`** — Coordonnées géographiques  
**Format :** `M:GPS|latitude,longitude`  
**Exemple :** `M:GPS|46.9481,7.4474`

**`M:Address|`** — Adresse textuelle  
**Format :** `M:Address|adresse complète`  
**Exemple :** `M:Address|Rue de la Gare 15, 1200 Genève`

**`M:Priority|`** — Niveau de priorité  
**Format :** `M:Priority|niveau`  
**Valeurs :** `1` (critique), `2` (élevé), `3` (moyen), `4` (faible)  
**Exemple :** `M:Priority|1`

**`M:Count|`** — Nombre de victimes total  
**Format :** `M:Count|nombre`  
**Exemple :** `M:Count|5`

**`M:Injured|`** — Nombre de blessés  
**Format :** `M:Injured|nombre`  
**Exemple :** `M:Injured|2`

**`M:Deceased|`** — Nombre de décès  
**Format :** `M:Deceased|nombre`  
**Exemple :** `M:Deceased|0`

**`M:Missing|`** — Nombre de disparus  
**Format :** `M:Missing|nombre`  
**Exemple :** `M:Missing|1`

**`M:Need|`** — Besoin identifié  
**Format :** `M:Need|description`  
**Exemple :** `M:Need|Équipes de recherche`

**`M:NeedPriority|`** — Priorité du besoin  
**Format :** `M:NeedPriority|priorité`  
**Valeurs :** `HIGH`, `MEDIUM`, `LOW`  
**Exemple :** `M:NeedPriority|HIGH`

## Balises MML-S (Secure Profile)

Le profil MML-S utilise les balises de sécurité standard (`HASH:`, `SIGN:`, `ENCRYPT:`) avec des exigences renforcées.

### Exigences MML-S

- **`HASH:`** : Obligatoire (MUST) pour MML-S
- **`SIGN:`** : Obligatoire (MUST) pour MML-S
- **`ENCRYPT:`** : Recommandé (SHOULD) pour contenu sensible

### Métadonnées MML-S Spécialisées

**`M:Classification|`** — Classification de sécurité  
**Format :** `M:Classification|niveau`  
**Valeurs :** `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `SECRET`  
**Exemple :** `M:Classification|CONFIDENTIAL`

**`M:KeyID|`** — Identifiant de clé  
**Format :** `M:KeyID|identifiant`  
**Exemple :** `M:KeyID|KEY-001`

## Table de Référence Rapide

| Balise | Profil | Obligatoire | Format | Exemple |
|--------|--------|-------------|--------|---------|
| `T:` | Core | SHOULD | `T:contenu` | `T:Rapport` |
| `H:` | Core | MAY | `H:contenu` | `H:Section` |
| `P:` | Core | MAY | `P:contenu` | `P:Paragraphe` |
| `M:` | Core | MAY (SHOULD pour routage) | `M:Clé\|Valeur` | `M:Sender\|NODE-001` |
| `L:` | Core | MAY | `L:Texte\|URL` | `L:Doc\|https://...` |
| `IMG:` | Core | MAY | `IMG:Desc\|URL` | `IMG:Carte\|map.png` |
| `C:` | Core | MAY | `C:contenu` | `C:code source` |
| `Q:` | Core | MAY | `Q:contenu` | `Q:Citation` |
| `CFG:` | Core | MAY | `CFG:Section` | `CFG:Réseau` |
| `PKT:` | Core | MAY | `PKT:ID` | `PKT:MSG-001` |
| `HASH:` | Core/S | SHOULD (MUST pour S) | `HASH:ALGO:VALEUR` | `HASH:SHA256:abc...` |
| `SIGN:` | Core/S | MAY (MUST pour S) | `SIGN:ALGO:KEY:SIG` | `SIGN:ED25519:key:sig` |
| `ENCRYPT:` | Core/S | MAY (SHOULD pour S) | `ENCRYPT:ALGO:KEY_ID` | `ENCRYPT:AES256-GCM:KEY-001` |

**Légende :**
- **Core** : MML Core
- **E** : MML-E (Emergency)
- **S** : MML-S (Secure)
- **MAY** : Optionnel
- **SHOULD** : Recommandé
- **MUST** : Obligatoire

## Correspondance MMLC (Compression)

| Balise MML | MMLC | Description |
|------------|------|-------------|
| `T:` | `1:` | Titre |
| `H:` | `2:` | Section |
| `M:` | `3:` | Métadonnée |
| `P:` | `4:` | Paragraphe |
| `L:` | `5:` | Lien |
| `IMG:` | `6:` | Image |
| `C:` | `7:` | Code |
| `Q:` | `8:` | Citation |
| `CFG:` | `9:` | Configuration |
| `PKT:` | `10:` | Packet |
| `HASH:` | `11:` | Hash |
| `SIGN:` | `12:` | Signature |
| `ENCRYPT:` | `13:` | Chiffrement |

## Règles de Format

### Format Général
- **Structure :** `TAG:contenu` ou `TAG:contenu|valeur`
- **Séparateur :** `:` entre TAG et contenu
- **Séparateur structuré :** `|` pour `M:`, `L:`, `IMG:`
- **Encodage :** UTF-8
- **Ligne :** Un élément par ligne

### Caractères Réservés
- **`:`** : Séparateur TAG/contenu (échapper avec `::`)
- **`\|`** : Séparateur dans `M:`, `L:`, `IMG:` (échapper avec `\|`)
- **`\n`** : Fin de ligne (implicite)

### Hiérarchie
- Hiérarchie par position (pas d'imbrication)
- Ordre d'apparition détermine la structure
- Lignes vides ignorées

---

**Retour :** [Table des Matières](../README.md) | [Annexe C : Exemples](../Annexe_C_Exemples_Messages_MML.md) | [Annexe A : Grammaire EBNF](../Annexe_A_Grammaire_EBNF_Complete.md)
