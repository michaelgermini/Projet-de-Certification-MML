# Annexe E : Profils Cryptographiques

## Profil Basique

### Configuration

**Intégrité :**
- Algorithme : SHA-256
- Standard : FIPS 180-4
- Usage : `HASH:SHA256:VALEUR_HEX`

**Authenticité :**
- Algorithme : ECDSA P-256
- Standard : FIPS 186-4
- Usage : `SIGN:ECDSA-P256:CLÉ_PUBLIQUE:SIGNATURE`

**Confidentialité :**
- Aucun (optionnel)

### Exemple de Message

```
T:Message basique
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
SIGN:ECDSA-P256:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

### Cas d'Usage

- Applications générales
- Communications non sensibles
- Validation d'intégrité et authenticité

## Profil Avancé

### Configuration

**Intégrité :**
- Algorithme : SHA-256
- Standard : FIPS 180-4
- Usage : `HASH:SHA256:VALEUR_HEX`

**Authenticité :**
- Algorithme : Ed25519
- Standard : RFC 8032
- Usage : `SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE`

**Confidentialité :**
- Algorithme : AES-256-GCM
- Standard : FIPS 197, SP 800-38D
- Usage : `ENCRYPT:AES256-GCM:KEY_ID`

### Exemple de Message

```
T:Message avancé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Cas d'Usage

- Applications sensibles
- Données confidentielles
- Sécurité renforcée

## Profil Critique

### Configuration

**Intégrité :**
- Algorithme : SHA-256
- Modules : FIPS 140-3 Niveau 3-4
- Usage : `HASH:SHA256:VALEUR_HEX` (obligatoire)

**Authenticité :**
- Algorithme : Ed25519 ou ECDSA P-256
- Modules : FIPS 140-3 Niveau 3-4
- HSM : Obligatoire pour clés critiques
- Usage : `SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE` (obligatoire)

**Confidentialité :**
- Algorithme : AES-256-GCM
- Modules : FIPS 140-3 Niveau 3-4
- HSM : Obligatoire
- Usage : `ENCRYPT:AES256-GCM:KEY_ID` (obligatoire)

### Exemple de Message

```
T:Message critique
M:Sender|CRITICAL-001
M:Recipient|CRITICAL-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|SECRET
M:KeyID|HSM-KEY-001
ENCRYPT:AES256-GCM:HSM-KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Cas d'Usage

- Applications critiques
- Données hautement sensibles
- Conformité réglementaire stricte

## Paramètres Recommandés

### SHA-256

**Paramètres :**
- Taille hash : 256 bits
- Format sortie : Hexadécimal (64 caractères)
- Performance : ~100 MB/s (CPU moderne)
- Format MML : `HASH:SHA256:VALEUR_HEX`

**Exemple :**
```
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Ed25519

**Paramètres :**
- Taille clé : 256 bits (32 bytes)
- Taille signature : 512 bits (64 bytes)
- Performance : Très rapide
- Sécurité : Équivalent 128 bits
- Format MML : `SIGN:ED25519:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64`

**Exemple :**
```
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

### ECDSA P-256

**Paramètres :**
- Courbe : NIST P-256 (secp256r1)
- Taille clé : 256 bits
- Taille signature : Variable (64-72 bytes)
- Performance : Rapide
- Sécurité : Équivalent 128 bits
- Format MML : `SIGN:ECDSA-P256:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64`

**Exemple :**
```
SIGN:ECDSA-P256:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

### AES-256-GCM

**Paramètres :**
- Taille clé : 256 bits (32 bytes)
- Taille nonce : 96 bits (12 bytes)
- Taille tag : 128 bits (16 bytes)
- Performance : ~500 MB/s (CPU avec AES-NI)
- Format MML : `ENCRYPT:AES256-GCM:KEY_ID` suivi de contenu Base64

**Exemple :**
```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

## Gestion des Clés

### Génération

**Recommandations :**
- Générateurs cryptographiquement sécurisés
- Entropie suffisante
- Validation des clés générées

**Exemple Python (Ed25519) :**
```python
from cryptography.hazmat.primitives.asymmetric import ed25519

# Générer paire de clés
private_key = ed25519.Ed25519PrivateKey.generate()
public_key = private_key.public_key()

# Sauvegarder clés
private_key_bytes = private_key.private_bytes_raw()
public_key_bytes = public_key.public_bytes_raw()
```

### Stockage

**Niveaux :**
- Niveau 1 : Mémoire uniquement
- Niveau 2 : Chiffré sur disque
- Niveau 3 : HSM
- Niveau 4 : HSM certifié FIPS 140-3

### Rotation

**Stratégie :**
- Rotation périodique (3-12 mois)
- Rotation après compromission
- Support multiples clés actives
- Révocation anciennes clés

**Exemple de Gestion :**
```
M:KeyID|KEY-001
M:KeyVersion|2
M:KeyRotation|2025-11-15T10:00:00Z
SIGN:ED25519:CLÉ_PUBLIQUE_V2:SIGNATURE_V2
```

## Conformité Standards

### FIPS 180-4 (SHA-256)
- ✅ Conformité : `HASH:SHA256:` conforme FIPS 180-4
- ✅ Validation : Hash validé selon standard NIST

### FIPS 186-4 (ECDSA P-256)
- ✅ Conformité : `SIGN:ECDSA-P256:` conforme FIPS 186-4
- ✅ Validation : Signature validée selon standard NIST

### RFC 8032 (Ed25519)
- ✅ Conformité : `SIGN:ED25519:` conforme RFC 8032
- ✅ Validation : Signature validée selon standard IETF

### NIST SP 800-38D (AES-GCM)
- ✅ Conformité : `ENCRYPT:AES256-GCM:` conforme NIST SP 800-38D
- ✅ Validation : Chiffrement validé selon standard NIST

### FIPS 140-3
- ✅ Modules cryptographiques certifiés FIPS 140-3
- ✅ Niveaux 1-4 supportés
- ✅ HSM pour applications critiques

## Recommandations par Contexte

### Contexte Général
- **Intégrité :** `HASH:SHA256:` (recommandé)
- **Authenticité :** Optionnel
- **Confidentialité :** Optionnel

### Contexte Sensible
- **Intégrité :** `HASH:SHA256:` (obligatoire)
- **Authenticité :** `SIGN:ED25519:` ou `SIGN:ECDSA-P256:` (recommandé)
- **Confidentialité :** `ENCRYPT:AES256-GCM:` (recommandé)

### Contexte Critique
- **Intégrité :** `HASH:SHA256:` (obligatoire, FIPS 140-3)
- **Authenticité :** `SIGN:ED25519:` ou `SIGN:ECDSA-P256:` (obligatoire, HSM)
- **Confidentialité :** `ENCRYPT:AES256-GCM:` (obligatoire, HSM)

---

**Retour :** [Table des Matières](../README.md) | [Chapitre 5 : Sécurité](../Partie_II_Specifications_Techniques/Chapitre_05_Securite_Integrite.md)
