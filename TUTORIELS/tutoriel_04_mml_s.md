# Tutoriel 4 : Sécurisation des Messages avec MML-S

## Objectif

Apprendre à sécuriser vos messages MML avec le profil MML-S (Secure).

## Prérequis

- Avoir complété les tutoriels précédents
- Comprendre les concepts de base de la cryptographie

## Étape 1 : Éléments de Sécurité MML-S

Le profil MML-S ajoute trois éléments de sécurité :

1. **HASH** - Vérification d'intégrité
2. **SIGN** - Authentification
3. **ENCRYPT** - Confidentialité

## Étape 2 : Hash pour Intégrité

Le hash SHA-256 permet de vérifier que le message n'a pas été modifié :

```
T:Message avec Hash
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Calcul du hash :**
```python
import hashlib

content = """T:Message avec Hash
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message"""

hash_value = hashlib.sha256(content.encode()).hexdigest()
print(f"HASH:SHA256:{hash_value}")
```

## Étape 3 : Signature pour Authentification

La signature Ed25519 permet de vérifier l'expéditeur :

```
T:Message Signé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu authentifié
SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE_BASE64
HASH:SHA256:abc123...
```

**Format :**
- `SIGN:` - Balise de signature
- `ED25519` - Algorithme (ou `ECDSA`, `RSA`)
- `CLÉ_PUBLIQUE` - Clé publique de l'expéditeur
- `SIGNATURE_BASE64` - Signature en Base64

## Étape 4 : Chiffrement pour Confidentialité

Le chiffrement AES-256-GCM protège le contenu :

```
T:Message Chiffré
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|KEY-001
P:Contenu protégé
ENCRYPT:AES256-GCM:KEY-001
[données chiffrées en Base64]
SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE
HASH:SHA256:abc123...
```

## Étape 5 : Message Sécurisé Complet

```
T:Message Sécurisé Complet
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|KEY-001
P:Contenu sensible protégé
ENCRYPT:AES256-GCM:KEY-001
[données chiffrées en Base64]
SIGN:ED25519:CLÉ_PUBLIQUE:SIGNATURE_BASE64
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Étape 6 : Niveaux de Classification

| Classification | Description | Usage |
|----------------|-------------|-------|
| PUBLIC | Public | Aucune protection requise |
| INTERNAL | Interne | Hash recommandé |
| CONFIDENTIAL | Confidentiel | Chiffrement requis |
| SECRET | Secret | Chiffrement + Signature |
| TOP_SECRET | Très Secret | Toutes les protections |

## Étape 7 : Bonnes Pratiques de Sécurité

### ✅ À Faire

- Toujours inclure un HASH pour vérifier l'intégrité
- Utiliser SIGN pour les messages critiques
- Chiffrer les données sensibles avec ENCRYPT
- Utiliser des clés fortes (256 bits minimum)
- Stocker les clés privées de manière sécurisée

### ❌ À Éviter

- Ne pas réutiliser les mêmes clés
- Ne pas transmettre les clés privées
- Ne pas utiliser des algorithmes faibles
- Ne pas ignorer les erreurs de vérification

## Exercices Pratiques

### Exercice 1 : Message avec Hash
Créez un message avec hash SHA-256.

### Exercice 2 : Message Signé
Créez un message avec signature Ed25519.

### Exercice 3 : Message Chiffré
Créez un message avec chiffrement AES-256-GCM.

## Cas d'Usage Réels

### Exemple 1 : Communication Militaire
```
T:Ordre Sécurisé
M:Sender|MILITARY-001
M:Recipient|UNIT-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|SECRET
M:KeyID|MIL-KEY-001
P:Ordre opérationnel
ENCRYPT:AES256-GCM:MIL-KEY-001
[données chiffrées]
SIGN:ED25519:MIL-PUB-KEY:SIGNATURE
HASH:SHA256:abc123...
```

### Exemple 2 : Données Financières
```
T:Transaction Sécurisée
M:Sender|BANK-001
M:Recipient|BANK-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|BANK-KEY-001
P:Données transaction
ENCRYPT:AES256-GCM:BANK-KEY-001
[données chiffrées]
SIGN:ED25519:BANK-PUB-KEY:SIGNATURE
HASH:SHA256:abc123...
```

## Prochaines Étapes

- [Tutoriel 5 : Intégration](tutoriel_05_integration.md)
- [Guide des Bonnes Pratiques](../BONNES_PRATIQUES.md)

---

**Retour :** [README.md](../README.md)

