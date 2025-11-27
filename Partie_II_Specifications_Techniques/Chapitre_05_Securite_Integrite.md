# Chapitre 5 : Sécurité et Intégrité

## 5.1 Modèle de Sécurité MML

### Principes Fondamentaux

Le modèle de sécurité MML repose sur trois piliers essentiels qui garantissent la confiance dans les communications :

**1. Intégrité**
- Garantit que le message n'a pas été modifié
- Détection de corruption ou altération
- Vérification systématique recommandée

**2. Authenticité**
- Garantit l'identité de l'émetteur
- Prévention de l'usurpation d'identité
- Traçabilité des communications

**3. Confidentialité**
- Protection du contenu contre l'écoute
- Chiffrement optionnel du message
- Contrôle d'accès au contenu

### Architecture de Sécurité

```
┌─────────────────────────────────────┐
│         Message MML                  │
├─────────────────────────────────────┤
│  Métadonnées de Routage              │
│  └─ M:Sender, M:Recipient, M:Timestamp│
├─────────────────────────────────────┤
│  Contenu                              │
│  ├─ T:, H:, P:, L:, M:, etc.         │
│  ├─ HASH: (intégrité)                │
│  └─ SIGN: (authenticité)             │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│    Chiffrement Optionnel            │
│    ENCRYPT: (confidentialité)        │
└─────────────────────────────────────┘
```

### Niveaux de Sécurité

**Niveau 1 : Intégrité de Base**
- `HASH:` présent
- Vérification SHA-256
- Détection de corruption

**Niveau 2 : Authenticité**
- `SIGN:` présent
- Vérification cryptographique
- Authentification de l'émetteur

**Niveau 3 : Confidentialité**
- `ENCRYPT:` présent
- Chiffrement du contenu
- Protection contre l'écoute

## 5.2 Intégrité : SHA-256 pour `HASH:`

### Principe de Fonctionnement

Le `HASH:` utilise un algorithme de hachage cryptographique pour générer une empreinte unique du contenu du message. Toute modification du contenu résulte en un hash différent, permettant la détection d'altérations.

### Algorithme Recommandé : SHA-256

**SHA-256 (Secure Hash Algorithm 256-bit)**
- Standard : FIPS 180-4
- Taille du hash : 256 bits (64 caractères hexadécimaux)
- Résistance : Résistant aux collisions
- Performance : Efficace sur matériel contraint

**Pourquoi SHA-256 ?**
- Standard largement adopté
- Sécurité cryptographique éprouvée
- Support universel
- Performance optimale

### Format de la Balise `HASH:`

**Syntaxe :**
```
HASH:ALGORITHME:VALEUR_HEXADECIMALE
```

**Exemple :**
```
HASH:SHA256:a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3
```

**Composants :**
- `HASH:` : Balise de hachage
- `ALGORITHME` : Algorithme utilisé (SHA256 recommandé)
- `:` : Séparateur
- `VALEUR_HEXADECIMALE` : Hash en hexadécimal (64 caractères pour SHA-256)

### Processus de Calcul

**Étape 1 : Préparation du Contenu**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
P:Autre ligne de contenu
```

**Étape 2 : Exclusion du Hash**
- Retirer la ligne `HASH:` si présente
- Conserver toutes les autres lignes

**Étape 3 : Sérialisation**
- Joindre toutes les lignes avec `\n`
- Normaliser l'encodage (UTF-8)
- Normaliser les fins de ligne (optionnel)

**Étape 4 : Calcul du Hash**
```python
import hashlib

def calculate_hash(content_lines):
    # Exclure les lignes HASH:
    content = '\n'.join([line for line in content_lines if not line.startswith('HASH:')])
    
    # Calculer SHA-256
    sha256 = hashlib.sha256()
    sha256.update(content.encode('utf-8'))
    return sha256.hexdigest()
```

**Étape 5 : Insertion du Hash**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
P:Autre ligne de contenu
HASH:SHA256:a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3
```

### Vérification de l'Intégrité

**Processus de Vérification :**
1. Extraire la ligne `HASH:` du document
2. Calculer le hash du contenu restant
3. Comparer le hash calculé avec le hash extrait
4. Accepter si identique, rejeter sinon

**Exemple de Vérification :**
```python
def verify_hash(mml_document):
    lines = mml_document.split('\n')
    
    # Trouver la ligne HASH:
    hash_line = None
    content_lines = []
    for line in lines:
        if line.startswith('HASH:'):
            hash_line = line
        else:
            content_lines.append(line)
    
    if not hash_line:
        return False, "Pas de HASH: trouvé"
    
    # Extraire le hash attendu
    parts = hash_line.split(':')
    if len(parts) != 3:
        return False, "Format HASH: invalide"
    
    algorithm = parts[1]
    expected_hash = parts[2]
    
    # Calculer le hash actuel
    content = '\n'.join(content_lines)
    calculated_hash = hashlib.sha256(content.encode('utf-8')).hexdigest()
    
    # Comparer
    if calculated_hash.lower() == expected_hash.lower():
        return True, "Hash valide"
    else:
        return False, f"Hash invalide: attendu {expected_hash}, calculé {calculated_hash}"
```

### Règles de Conformité

- **SHOULD** : Un document **SHOULD** contenir une ligne `HASH:` pour validation d'intégrité
- **MAY** : Un document **MAY** contenir zéro ou une ligne `HASH:`
- **MUST** : Si présent, le format **MUST** être `HASH:ALGORITHME:VALEUR`
- **SHOULD** : L'algorithme **SHOULD** être SHA256
- **MUST** : La valeur **MUST** être en hexadécimal

## 5.3 Authenticité : Signatures Cryptographiques avec `SIGN:`

### Principe de Fonctionnement

La balise `SIGN:` permet d'authentifier l'émetteur d'un message en utilisant une signature cryptographique. Seul le détenteur de la clé privée peut générer une signature valide pour un contenu donné.

### Algorithmes Recommandés

**1. Ed25519**
- Standard : RFC 8032
- Taille clé : 32 octets (clé privée), 32 octets (clé publique)
- Taille signature : 64 octets
- Performance : Très rapide, optimisé pour matériel contraint
- Sécurité : Niveau de sécurité élevé (128 bits)

**2. ECDSA P-256**
- Standard : FIPS 186-4, NIST SP 800-186
- Courbe : secp256r1 (NIST P-256)
- Taille clé : 32 octets (clé privée), 64 octets (clé publique)
- Taille signature : 64 octets (r + s)
- Performance : Rapide, largement supporté
- Sécurité : Niveau de sécurité élevé (128 bits)

### Format de la Balise `SIGN:`

**Syntaxe :**
```
SIGN:ALGORITHME:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64
```

**Exemple Ed25519 :**
```
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

**Composants :**
- `SIGN:` : Balise de signature
- `ALGORITHME` : Algorithme utilisé (ED25519 ou ECDSA-P256)
- `:` : Séparateur
- `CLÉ_PUBLIQUE_BASE64` : Clé publique encodée en Base64
- `:` : Séparateur
- `SIGNATURE_BASE64` : Signature encodée en Base64

### Processus de Signature

**Étape 1 : Préparation du Contenu**
```
T:Message signé
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu à signer
```

**Étape 2 : Exclusion de la Signature**
- Retirer la ligne `SIGN:` si présente
- Conserver toutes les autres lignes

**Étape 3 : Sérialisation**
- Joindre toutes les lignes avec `\n`
- Normaliser l'encodage (UTF-8)

**Étape 4 : Génération de la Signature**
```python
from cryptography.hazmat.primitives.asymmetric import ed25519
import base64

def sign_message(content_lines, private_key):
    # Exclure les lignes SIGN:
    content = '\n'.join([line for line in content_lines if not line.startswith('SIGN:')])
    
    # Signer avec Ed25519
    signature_bytes = private_key.sign(content.encode('utf-8'))
    
    # Encoder en Base64
    signature_b64 = base64.b64encode(signature_bytes).decode('utf-8')
    public_key_b64 = base64.b64encode(private_key.public_key().public_bytes_raw()).decode('utf-8')
    
    return f"SIGN:ED25519:{public_key_b64}:{signature_b64}"
```

**Étape 5 : Insertion de la Signature**
```
T:Message signé
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu à signer
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

### Vérification de la Signature

**Processus de Vérification :**
1. Extraire la ligne `SIGN:` du document
2. Parser l'algorithme, la clé publique et la signature
3. Calculer la signature du contenu restant
4. Vérifier avec la clé publique
5. Accepter si valide, rejeter sinon

**Exemple de Vérification :**
```python
def verify_signature(mml_document):
    lines = mml_document.split('\n')
    
    # Trouver la ligne SIGN:
    sign_line = None
    content_lines = []
    for line in lines:
        if line.startswith('SIGN:'):
            sign_line = line
        else:
            content_lines.append(line)
    
    if not sign_line:
        return False, "Pas de SIGN: trouvé"
    
    # Parser la ligne SIGN:
    parts = sign_line.split(':')
    if len(parts) != 4:
        return False, "Format SIGN: invalide"
    
    algorithm = parts[1]
    public_key_b64 = parts[2]
    signature_b64 = parts[3]
    
    # Décoder
    public_key_bytes = base64.b64decode(public_key_b64)
    signature_bytes = base64.b64decode(signature_b64)
    
    # Vérifier selon l'algorithme
    content = '\n'.join(content_lines)
    content_bytes = content.encode('utf-8')
    
    if algorithm == 'ED25519':
        public_key = ed25519.Ed25519PublicKey.from_public_bytes(public_key_bytes)
        try:
            public_key.verify(signature_bytes, content_bytes)
            return True, "Signature valide"
        except InvalidSignature:
            return False, "Signature invalide"
    else:
        return False, f"Algorithme non supporté: {algorithm}"
```

### Règles de Conformité

- **MAY** : Un document **MAY** contenir zéro ou une ligne `SIGN:`
- **MUST** : Si présent, le format **MUST** être `SIGN:ALGORITHME:CLÉ:SIGNATURE`
- **SHOULD** : L'algorithme **SHOULD** être ED25519 ou ECDSA-P256
- **MUST** : La clé publique et la signature **MUST** être en Base64
- **SHOULD** : La signature **SHOULD** couvrir tout le contenu sauf elle-même

## 5.4 Confidentialité : Chiffrement avec `ENCRYPT:`

### Principe de Fonctionnement

La balise `ENCRYPT:` indique que le contenu suivant est chiffré. Le chiffrement protège la confidentialité du message contre l'écoute non autorisée.

### Algorithme Recommandé : AES-256-GCM

**AES-256-GCM (Advanced Encryption Standard 256-bit Galois/Counter Mode)**
- Standard : NIST SP 800-38D
- Taille clé : 256 bits (32 octets)
- Mode : GCM (authenticated encryption)
- Sécurité : Niveau de sécurité élevé (256 bits)
- Performance : Efficace, support matériel disponible

**Pourquoi AES-256-GCM ?**
- Standard largement adopté
- Chiffrement authentifié (intégrité incluse)
- Performance optimale
- Support universel

### Format de la Balise `ENCRYPT:`

**Syntaxe :**
```
ENCRYPT:ALGORITHME:KEY_ID
[contenu chiffré en Base64]
```

**Exemple :**
```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

**Composants :**
- `ENCRYPT:` : Balise de chiffrement
- `ALGORITHME` : Algorithme utilisé (AES256-GCM recommandé)
- `:` : Séparateur
- `KEY_ID` : Identifiant de la clé de chiffrement
- Lignes suivantes : Contenu chiffré encodé en Base64

### Processus de Chiffrement

**Étape 1 : Préparation du Contenu**
```
T:Message chiffré
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu sensible à chiffrer
```

**Étape 2 : Chiffrement**
```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os
import base64

def encrypt_content(content_lines, key):
    # Joindre le contenu
    content = '\n'.join(content_lines)
    content_bytes = content.encode('utf-8')
    
    # Générer nonce (12 bytes pour GCM)
    nonce = os.urandom(12)
    
    # Chiffrer avec AES-256-GCM
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, content_bytes, None)
    
    # Encoder nonce + ciphertext en Base64
    encrypted_data = nonce + ciphertext
    encrypted_b64 = base64.b64encode(encrypted_data).decode('utf-8')
    
    return f"ENCRYPT:AES256-GCM:KEY-001\n{encrypted_b64}"
```

**Étape 3 : Insertion du Contenu Chiffré**
```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
```

### Processus de Déchiffrement

**Étape 1 : Extraction**
- Identifier la ligne `ENCRYPT:`
- Extraire l'algorithme et le KEY_ID
- Extraire le contenu chiffré Base64

**Étape 2 : Déchiffrement**
```python
def decrypt_content(encrypted_lines, key):
    # Parser la ligne ENCRYPT:
    encrypt_line = encrypted_lines[0]
    parts = encrypt_line.split(':')
    algorithm = parts[1]
    key_id = parts[2]
    
    # Décoder le contenu chiffré
    encrypted_b64 = '\n'.join(encrypted_lines[1:])
    encrypted_data = base64.b64decode(encrypted_b64)
    
    # Extraire nonce (12 premiers bytes) et ciphertext
    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]
    
    # Déchiffrer avec AES-256-GCM
    aesgcm = AESGCM(key)
    plaintext_bytes = aesgcm.decrypt(nonce, ciphertext, None)
    
    # Décoder en texte
    plaintext = plaintext_bytes.decode('utf-8')
    return plaintext.split('\n')
```

### Règles de Conformité

- **MAY** : Un document **MAY** contenir zéro ou plusieurs lignes `ENCRYPT:`
- **MUST** : Si présent, le format **MUST** être `ENCRYPT:ALGORITHME:KEY_ID`
- **SHOULD** : L'algorithme **SHOULD** être AES256-GCM
- **MUST** : Le contenu chiffré **MUST** être en Base64
- **SHOULD** : Le KEY_ID **SHOULD** permettre de récupérer la clé de déchiffrement

## 5.5 Considérations de Sécurité (RFC-style)

### Attaques Potentielles et Mitigations

**1. Modification de Contenu**
- **Attaque** : Altération malveillante du message
- **Détection** : Vérification du `HASH:`
- **Mitigation** : Utilisation systématique de `HASH:`

**2. Usurpation d'Identité**
- **Attaque** : Envoi de messages avec identité falsifiée
- **Détection** : Vérification de la `SIGN:`
- **Mitigation** : Signature obligatoire pour messages critiques

**3. Écoute Non Autorisée**
- **Attaque** : Interception et lecture du contenu
- **Protection** : Utilisation de `ENCRYPT:`
- **Mitigation** : Chiffrement pour contenu sensible

**4. Replay Attack**
- **Attaque** : Réutilisation de messages valides
- **Détection** : Vérification du `M:Timestamp`
- **Mitigation** : Rejet des messages trop anciens

**5. Déni de Service**
- **Attaque** : Saturation avec messages invalides
- **Protection** : Validation stricte et filtrage
- **Mitigation** : Limitation de débit et validation précoce

### Bonnes Pratiques

**1. Utilisation Systématique du Hash**
- **SHOULD** : Toujours inclure `HASH:` pour validation d'intégrité
- **Bénéfice** : Détection immédiate de corruption

**2. Signature pour Messages Critiques**
- **SHOULD** : Utiliser `SIGN:` pour messages importants
- **Bénéfice** : Authentification garantie

**3. Chiffrement pour Contenu Sensible**
- **SHOULD** : Utiliser `ENCRYPT:` pour données confidentielles
- **Bénéfice** : Protection contre l'écoute

**4. Gestion des Clés**
- **MUST** : Protéger les clés privées
- **SHOULD** : Rotation périodique des clés
- **SHOULD** : Distribution sécurisée des clés publiques

**5. Validation Temporelle**
- **SHOULD** : Vérifier `M:Timestamp` pour rejet des messages anciens
- **Bénéfice** : Protection contre replay attacks

## 5.6 Alignement avec Standards Cryptographiques

### Standards NIST/FIPS

**FIPS 180-4** : SHA-256
- Conformité : `HASH:SHA256:` conforme FIPS 180-4
- Validation : Hash validé selon standard NIST

**FIPS 186-4** : ECDSA P-256
- Conformité : `SIGN:ECDSA-P256:` conforme FIPS 186-4
- Validation : Signature validée selon standard NIST

**NIST SP 800-38D** : AES-GCM
- Conformité : `ENCRYPT:AES256-GCM:` conforme NIST SP 800-38D
- Validation : Chiffrement validé selon standard NIST

### Standards IETF

**RFC 8032** : Ed25519
- Conformité : `SIGN:ED25519:` conforme RFC 8032
- Validation : Signature validée selon standard IETF

## Conclusion du Chapitre

Le modèle de sécurité MML offre trois niveaux de protection : intégrité (`HASH:`), authenticité (`SIGN:`), et confidentialité (`ENCRYPT:`). Ces mécanismes sont conçus pour être légers, efficaces et adaptés aux environnements contraints tout en respectant les standards cryptographiques internationaux.

La sécurité MML est proportionnée au contexte d'utilisation, permettant une communication fiable même dans des conditions dégradées, tout en offrant des options de sécurité renforcée pour les applications critiques.

---

**Prochain Chapitre :** [Chapitre 6 : MML-C (Core Profile)](../Partie_III_Profils_Specialises/Chapitre_06_MML_C_Core_Profile.md)
