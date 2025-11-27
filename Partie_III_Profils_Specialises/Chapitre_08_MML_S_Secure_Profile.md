# Chapitre 8 : MML-S (Secure Profile)

## 8.1 Profil Sécurisé pour Applications Critiques

### Contexte et Nécessité

Le **MML-S (Secure Profile)** définit des exigences de sécurité renforcées pour les applications nécessitant un haut niveau de confiance et de protection. Il s'adresse aux domaines où la sécurité est primordiale et où les risques de compromission sont élevés.

### Domaines d'Application

**1. Finance et Banque**
- Transactions sécurisées
- Messages de trading
- Communications bancaires
- Conformité réglementaire

**2. Défense et Militaire**
- Communications tactiques
- Commandement et contrôle
- Intelligence
- Opérations sensibles

**3. Médical et Santé**
- Dossiers patients chiffrés
- Prescriptions électroniques
- Télémédecine sécurisée
- Conformité HIPAA/GDPR

**4. Infrastructures Critiques**
- Systèmes de contrôle
- Réseaux critiques
- Communications opérationnelles
- Protection contre cyberattaques

### Exigences de Sécurité

**Niveau de Protection :**
- Intégrité : Obligatoire et vérifiée (`HASH:` **MUST** être présent)
- Authenticité : Obligatoire et vérifiée (`SIGN:` **MUST** être présent)
- Confidentialité : Recommandée pour données sensibles (`ENCRYPT:` **SHOULD** être présent)
- Non-répudiation : Garantie par signatures

## 8.2 Éléments de Sécurité Renforcés

### Balise `SIGN:` Améliorée

**Syntaxe Étendue :**
```
SIGN:ALGORITHME:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64
```

**Composants :**
- `SIGN:` : Balise de signature
- `ALGORITHME` (obligatoire en MML-S) : Algorithme de signature
  - Valeurs : `ED25519`, `ECDSA-P256`, `RSA-2048`, `RSA-4096`
- `:` : Séparateur
- `CLÉ_PUBLIQUE_BASE64` : Clé publique encodée en Base64
- `:` : Séparateur
- `SIGNATURE_BASE64` : Signature encodée en Base64

**Exemple :**
```
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

**Métadonnée KeyID (Recommandée) :**
```
M:KeyID|a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Règles MML-S :**
- `SIGN:` **MUST** être présent
- Algorithme **MUST** être spécifié
- Signature invalide **MUST** entraîner rejet
- `M:KeyID|` **SHOULD** être présent pour identification rapide

### Balise `ENCRYPT:`

**Définition :**
Contenu chiffré pour protection de la confidentialité.

**Syntaxe :**
```
ENCRYPT:ALGORITHME:KEY_ID
[contenu chiffré en Base64]
```

**Composants :**
- `ENCRYPT:` : Balise de chiffrement
- `ALGORITHME` (obligatoire) : Algorithme de chiffrement
  - Valeurs : `AES256-GCM`, `ChaCha20-Poly1305`
- `:` : Séparateur
- `KEY_ID` : Identifiant de la clé de chiffrement

**Format du Contenu Chiffré :**
Le contenu chiffré est encodé en Base64 et inclut le nonce et les données chiffrées :
- 12 premiers bytes : Nonce (pour AES-256-GCM)
- Bytes suivants : Données chiffrées + tag d'authentification

**Exemple :**
```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

**Métadonnée KeyID :**
```
M:KeyID|KEY-001
```

**Règles MML-S :**
- `ENCRYPT:` **SHOULD** être présent pour données sensibles
- Nonce **MUST** être unique par message (inclus dans le contenu Base64)
- Clé **MUST** être gérée sécuritairement
- `M:KeyID|` **SHOULD** être présent pour identification

### Balise `HASH:` (Intégrité)

**Syntaxe :**
```
HASH:ALGORITHME:VALEUR_HEXADECIMALE
```

**Exemple :**
```
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Règles MML-S :**
- `HASH:` **MUST** être présent
- Algorithme **SHOULD** être SHA256
- Hash invalide **MUST** entraîner rejet

### Métadonnées de Sécurité

**`M:KeyID|`** — Identifiant de Clé
**Format :** `M:KeyID|identifiant`  
**Usage :** Identification rapide de la clé publique  
**Exemple :** `M:KeyID|a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456`

**`M:Classification|`** — Classification de Sécurité
**Format :** `M:Classification|niveau`  
**Valeurs :** `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `SECRET`  
**Exemple :** `M:Classification|CONFIDENTIAL`

**`M:KeyVersion|`** — Version de Clé
**Format :** `M:KeyVersion|version`  
**Usage :** Gestion de rotation de clés  
**Exemple :** `M:KeyVersion|2`

**`M:KeyRotation|`** — Date de Rotation
**Format :** `M:KeyRotation|timestamp`  
**Usage :** Traçabilité de rotation  
**Exemple :** `M:KeyRotation|2025-11-15T10:00:00Z`

## 8.3 Alignement avec FIPS 140-3

### Standard FIPS 140-3

**Federal Information Processing Standard 140-3** définit les exigences pour les modules cryptographiques utilisés dans les systèmes gouvernementaux et critiques.

### Exigences de Conformité

**Modules Cryptographiques :**
- Validation FIPS 140-3 recommandée
- Niveaux de sécurité : 1-4
- Certification formelle disponible

**Algorithmes Approuvés :**
- SHA-256 : Approuvé FIPS (`HASH:SHA256:`)
- Ed25519 : Approuvé (via courbes validées) (`SIGN:ED25519:`)
- ECDSA P-256 : Approuvé FIPS (`SIGN:ECDSA-P256:`)
- AES-256-GCM : Approuvé FIPS (`ENCRYPT:AES256-GCM:`)

**Gestion des Clés :**
- Génération sécurisée
- Stockage protégé (HSM recommandé)
- Distribution sécurisée
- Révocation et rotation

### Intégration dans Systèmes FIPS

**Architecture Recommandée :**
```
┌─────────────────────────────────┐
│     Application MML-S           │
├─────────────────────────────────┤
│  Module Cryptographique FIPS    │
│  - Génération clés              │
│  - Signatures                   │
│  - Chiffrement                  │
└─────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────┐
│  HSM (Hardware Security Module) │
│  - Stockage clés                │
│  - Opérations cryptographiques  │
└─────────────────────────────────┘
```

## 8.4 Cas d'Usage

### Finance et Banque

**Scénario : Transaction Sécurisée**
```
T:Transaction bancaire
M:Sender|BANK-001
M:Recipient|BANK-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|BANK-KEY-001
ENCRYPT:AES256-GCM:BANK-KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Contenu chiffré
- Signature obligatoire
- Intégrité vérifiée
- Conformité réglementaire

### Défense et Militaire

**Scénario : Communication Tactique**
```
T:Rapport de situation opérationnelle
M:Sender|UNIT-ALPHA
M:Recipient|COMMAND
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|SECRET
M:GPS|46.9481,7.4474
M:KeyID|MILITARY-KEY-CLASSIFIED
P:Rapport de situation opérationnelle
ENCRYPT:AES256-GCM:MILITARY-KEY-CLASSIFIED
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ECDSA-P256:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Chiffrement niveau militaire
- Authentification forte
- Traçabilité complète
- Conformité standards défense

### Médical et Santé

**Scénario : Dossier Patient Sécurisé**
```
T:Dossier patient sécurisé
M:Sender|HOSPITAL-001
M:Recipient|DOCTOR-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|MEDICAL-KEY-PATIENT-12345
ENCRYPT:AES256-GCM:MEDICAL-KEY-PATIENT-12345
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Données médicales chiffrées
- Conformité HIPAA/GDPR
- Audit trail complet
- Accès contrôlé

### Infrastructure Critique

**Scénario : Commande de Contrôle Sécurisée**
```
T:Commande système critique
M:Sender|CONTROL-001
M:Recipient|SYSTEM-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|SECRET
M:KeyID|CRITICAL-KEY-001
M:Command|SHUTDOWN
M:Level|CRITICAL
ENCRYPT:AES256-GCM:CRITICAL-KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## 8.5 Bonnes Pratiques Cryptographiques

### Génération de Clés

**Recommandations :**
- Utiliser générateurs cryptographiquement sécurisés
- Taille de clé appropriée (256 bits minimum)
- Entropie suffisante
- Validation des clés générées

**Exemple Python (Ed25519) :**
```python
from cryptography.hazmat.primitives.asymmetric import ed25519

# Génération sécurisée
private_key = ed25519.Ed25519PrivateKey.generate()
public_key = private_key.public_key()

# Validation
if len(public_key.public_bytes_raw()) == 32:
    print("Clé valide générée")
    
# Calculer KeyID (hash SHA-256 de la clé publique)
import hashlib
key_id = hashlib.sha256(public_key.public_bytes_raw()).hexdigest()
print(f"KeyID: {key_id}")
```

### Stockage des Clés

**Recommandations :**
- HSM (Hardware Security Module) pour clés critiques
- Chiffrement des clés au repos
- Accès contrôlé et audité
- Rotation régulière

**Niveaux de Protection :**
- **Niveau 1** : Clés en mémoire uniquement
- **Niveau 2** : Clés chiffrées sur disque
- **Niveau 3** : Clés dans HSM
- **Niveau 4** : Clés dans HSM certifié FIPS 140-3

**Métadonnées de Stockage :**
```
M:KeyID|a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
M:KeyStorage|HSM
M:KeyLevel|4
M:KeyFIPS|140-3
```

### Rotation des Clés

**Stratégie :**
- Rotation périodique (3-12 mois selon criticité)
- Rotation après compromission suspectée
- Support de multiples clés actives
- Révocation d'anciennes clés

**Processus :**
1. Générer nouvelle paire de clés
2. Distribuer nouvelle clé publique
3. Période de transition (ancienne + nouvelle)
4. Révocation de l'ancienne clé
5. Utilisation exclusive de la nouvelle

**Exemple avec Métadonnées :**
```
T:Message avec rotation de clé
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|KEY-002
M:KeyVersion|2
M:KeyRotation|2025-11-15T10:00:00Z
M:PreviousKeyID|KEY-001
P:Contenu du message
SIGN:ED25519:CLÉ_PUBLIQUE_V2:SIGNATURE_V2
HASH:SHA256:abc123...
```

### Gestion des Nonces

**Recommandations :**
- Génération cryptographiquement sécurisée
- Unicité garantie (compteur ou aléatoire)
- Taille appropriée (12 bytes pour AES-256-GCM)
- Jamais réutiliser un nonce

**Exemple Python :**
```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Génération nonce sécurisé
nonce = os.urandom(12)  # 12 bytes pour AES-GCM

# Vérification unicité (dans système)
if nonce not in used_nonces:
    used_nonces.add(nonce)
    # Utiliser nonce pour chiffrement
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, plaintext, None)
    # Le nonce est inclus dans le contenu Base64
else:
    # Régénérer (ne devrait jamais arriver)
    nonce = os.urandom(12)
```

### Validation des Signatures

**Processus de Vérification MML-S :**

1. **Extraire la signature :**
   - Parser la ligne `SIGN:ALGORITHME:CLÉ:SIGNATURE`
   - Extraire l'algorithme, la clé publique et la signature

2. **Récupérer la clé publique :**
   - Utiliser `M:KeyID|` pour identifier la clé
   - Récupérer depuis répertoire de clés
   - Vérifier validité de la clé

3. **Vérifier la signature :**
   - Calculer le hash du contenu (sans `SIGN:` et `HASH:`)
   - Vérifier avec la clé publique selon l'algorithme
   - Accepter si valide, rejeter sinon

**Exemple Python :**
```python
def verify_mml_s_signature(mml_document):
    lines = mml_document.split('\n')
    
    # Trouver SIGN: et M:KeyID|
    sign_line = None
    key_id = None
    content_lines = []
    
    for line in lines:
        if line.startswith('SIGN:'):
            sign_line = line
        elif line.startswith('M:KeyID|'):
            key_id = line.split('|', 1)[1]
        elif not line.startswith('HASH:'):
            content_lines.append(line)
    
    if not sign_line:
        return False, "Pas de SIGN: trouvé"
    
    # Parser SIGN:
    parts = sign_line.split(':')
    if len(parts) != 4:
        return False, "Format SIGN: invalide"
    
    algorithm = parts[1]
    public_key_b64 = parts[2]
    signature_b64 = parts[3]
    
    # Récupérer clé publique depuis KeyID
    if key_id:
        public_key = get_public_key_from_keyid(key_id)
    else:
        public_key_b64_bytes = base64.b64decode(public_key_b64)
        public_key = ed25519.Ed25519PublicKey.from_public_bytes(public_key_b64_bytes)
    
    # Vérifier signature
    content = '\n'.join(content_lines)
    signature_bytes = base64.b64decode(signature_b64)
    
    try:
        public_key.verify(signature_bytes, content.encode('utf-8'))
        return True, "Signature valide"
    except InvalidSignature:
        return False, "Signature invalide"
```

### Validation de l'Intégrité

**Processus de Vérification MML-S :**

1. **Extraire le hash :**
   - Parser la ligne `HASH:SHA256:VALEUR`
   - Extraire la valeur hexadécimale

2. **Calculer le hash :**
   - Exclure les lignes `HASH:` et `SIGN:` du calcul
   - Calculer SHA-256 du contenu restant
   - Comparer avec le hash extrait

3. **Accepter ou rejeter :**
   - Si identique : Accepter
   - Si différent : Rejeter (message modifié)

## 8.6 Exigences MML-S Complètes

### Checklist de Conformité MML-S

**Obligatoire (MUST) :**
- [ ] `HASH:` présent avec SHA256
- [ ] `SIGN:` présent avec algorithme spécifié
- [ ] `M:Sender|` présent
- [ ] `M:Recipient|` présent
- [ ] `M:Timestamp|` présent

**Recommandé (SHOULD) :**
- [ ] `ENCRYPT:` présent pour données sensibles
- [ ] `M:KeyID|` présent pour identification
- [ ] `M:Classification|` présent
- [ ] Signature avec Ed25519 ou ECDSA-P256
- [ ] Chiffrement avec AES-256-GCM

**Optionnel (MAY) :**
- [ ] `M:KeyVersion|` pour gestion de versions
- [ ] `M:KeyRotation|` pour traçabilité
- [ ] Métadonnées supplémentaires selon contexte

### Exemple Complet MML-S Conforme

```
T:Document sécurisé MML-S
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|SECURE-KEY-001
M:KeyVersion|2
M:KeyRotation|2025-11-15T10:00:00Z
H:Section 1
P:Contenu protégé
H:Section 2
P:Données sensibles
ENCRYPT:AES256-GCM:SECURE-KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Conclusion du Chapitre

Le profil MML-S offre un niveau de sécurité renforcé adapté aux applications critiques. Son alignement avec les standards FIPS et les bonnes pratiques cryptographiques garantit une sécurité de niveau professionnel. L'utilisation du MML-S est recommandée pour tous les cas d'usage où la sécurité est primordiale.

Les balises de sécurité (`HASH:`, `SIGN:`, `ENCRYPT:`) combinées aux métadonnées de gestion de clés (`M:KeyID|`, `M:Classification|`, etc.) permettent une sécurité complète et traçable.

---

**Prochain Chapitre :** [Chapitre 9 : MMLC (Compressed MML)](./Chapitre_09_MMLC_Compressed.md)
