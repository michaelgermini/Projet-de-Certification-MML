# Chapitre 18 : Exemples et Cas de Test

## 18.1 Exemples Valides MML Core

### Exemple 1 : Message Texte Simple

```
T:Message de test
M:Sender|ALICE
M:Recipient|BOB
M:Timestamp|2025-11-15T10:00:00Z
P:Bonjour, ceci est un message de test.
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Structure minimale valide
- Texte simple
- Hash pour intégrité
- Conforme MML Core

### Exemple 2 : Message avec Commande

```
T:Synchronisation requise
M:Sender|SERVER
M:Recipient|CLIENT-001
M:Timestamp|2025-11-15T10:00:00Z
M:Command|SYNC
M:Level|MEDIUM
P:Synchronisation des données requise
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Caractéristiques :**
- Commande structurée via métadonnées
- Texte explicatif
- Traitement automatique possible

### Exemple 3 : Message avec GPS

```
T:Position actuelle
M:Sender|GPS-TRACKER-01
M:Recipient|BASE
M:Timestamp|2025-11-15T10:00:00Z
M:GPS|46.9481,7.4474
P:Position actuelle
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Coordonnées GPS précises via métadonnée
- Métadonnées textuelles
- Usage pour tracking

### Exemple 4 : Message avec Lien et Image

```
T:Rapport d'incident
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
H:Circonstances
P:À 14h30, explosion dans le secteur de stockage.
H:Conséquences
P:2 blessés légers
P:Évacuation du secteur en cours
L:Photos de l'incident|photos-incident.zip
L:Rapport technique|rapport-complet.pdf
IMG:Carte du secteur|carte-secteur.png
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Structure avec sections
- Liens vers ressources
- Image référencée
- Hash pour intégrité

## 18.2 Exemples Valides MML-E

### Exemple 1 : Alerte Incendie

```
T:ALERTE INCENDIE
M:Sender|FIRE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|CRITICAL
M:Type|FIRE
M:GPS|46.9481,7.4474
M:Address|Rue de la Gare 15, 1200 Genève
H:Situation
P:Incendie dans un immeuble résidentiel.
P:Évacuation en cours. Fumée dense visible.
H:Victimes
M:Count|0
M:Injured|2
M:Deceased|0
M:Missing|0
H:Besoins
M:Need|Pompiers - 2 équipes
M:NeedPriority|HIGH
M:Need|Ambulances - 2 unités
M:NeedPriority|HIGH
M:Priority|1
H:Unités
P:Pompiers : 2 équipes en route
P:Ambulances : 2 unités demandées
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Métadonnées MML-E complètes
- Structure claire et organisée
- Informations de localisation
- Besoins identifiés avec priorités

### Exemple 2 : Recherche et Sauvetage

```
T:RECHERCHE ET SAUVETAGE
M:Sender|SAR-001
M:Recipient|ALL
M:Timestamp|2025-11-15T16:00:00Z
M:Status|HIGH
M:Type|SEARCH
M:GPS|46.3000,7.2000
M:Landmark|Massif du Jura, secteur Crêt de la Neige
H:Situation
P:Randonneur disparu depuis hier soir.
P:Dernière position connue : sommet du Crêt de la Neige.
P:Conditions météo : brouillard dense.
H:Victimes
M:Count|1
M:Injured|0
M:Deceased|0
M:Missing|1
H:Besoins
M:Need|Équipes de recherche
M:NeedPriority|HIGH
M:Need|Hélicoptère de secours
M:NeedPriority|HIGH
M:Priority|2
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Type SEARCH spécifié
- Localisation précise avec point de repère
- Besoins critiques identifiés
- Priorité élevée

### Exemple 3 : Urgence Médicale

```
T:URGENCE MÉDICALE PRIORITAIRE
M:Sender|MED-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:45:00Z
M:Status|CRITICAL
M:Type|MEDICAL
M:GPS|46.9481,7.4474
H:Victime 1 - Enfant 8 ans
M:État|Critique
M:Symptômes|Chute de tension, convulsions
M:Diagnostic|Déshydratation sévère
M:Traitement|Perfusion immédiate, oxygène
P:Évacuation héliportée requise dans l'heure
H:Victime 2 - Adulte 35 ans
M:État|Stable
M:Symptômes|Fracture ouverte jambe droite
M:Traitement|Immobilisation, antibiotiques
P:Peut attendre transport terrestre
H:Ressources disponibles
P:2 médecins, 1 infirmière
P:Médicaments de base disponibles
P:Oxygène : 3 bouteilles restantes
M:Priority|1
Q:URGENT : Besoin renforts médicaux et évacuation aérienne
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Type MEDICAL spécifié
- Détails médicaux structurés
- Priorité critique
- Citation pour alerte urgente

## 18.3 Exemples Valides MML-S

### Exemple 1 : Message Signé

```
T:Message sécurisé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
P:Message sécurisé
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Signature Ed25519 présente
- KeyID pour identification de clé
- Hash pour intégrité
- Conforme MML-S

### Exemple 2 : Message Chiffré

```
T:Message chiffré
M:Sender|ENCRYPTED-001
M:Recipient|ENCRYPTED-002
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|key-001
M:Classification|CONFIDENTIAL
ENCRYPT:AES256-GCM:key-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Chiffrement AES-256-GCM
- Contenu chiffré en Base64
- Signature pour authenticité
- Hash pour intégrité
- Classification CONFIDENTIAL

### Exemple 3 : Message Complet Sécurisé

```
T:Document confidentiel
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|SECURE-KEY-001
M:KeyVersion|2
H:Section 1
P:Informations sensibles protégées
H:Section 2
P:Données à caractère confidentiel
ENCRYPT:AES256-GCM:SECURE-KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Structure complète avec sections
- Chiffrement et signature
- Gestion de version de clé
- Classification de sécurité

## 18.4 Exemples MMLC Compressés

### Exemple 1 : Message Simple Compressé

**MML Standard :**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Message de test
M:GPS|46.9481,7.4474
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Version MMLC :**
```
1:Message de test
3:Sender|NODE-001
3:Recipient|NODE-002
3:Timestamp|2025-11-15T10:00Z
4:Message de test
3:GPS|46.9481,7.4474
11:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Gain :** ~40% de réduction

**Correspondance MMLC :**
- `1:` = `T:` (Titre)
- `3:` = `M:` (Métadonnée)
- `4:` = `P:` (Paragraphe)
- `11:` = `HASH:` (Hash)

### Exemple 2 : Message MML-E Compressé

**MML-E Standard :**
```
T:ALERTE INCENDIE
M:Sender|ALERT-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|HIGH
M:Type|FIRE
M:Priority|1
M:GPS|46.9481,7.4474
```

**Version MMLC :**
```
1:ALERTE INCENDIE
3:Sender|ALERT-001
3:Recipient|ALL
3:Timestamp|2025-11-15T14:30Z
3:Status|HIGH
3:Type|FIRE
3:Priority|1
3:GPS|46.9481,7.4474
```

**Gain :** ~35% de réduction

### Exemple 3 : Message avec Sécurité Compressé

**MML Standard :**
```
T:Rapport sécurisé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu protégé
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
SIGN:ED25519:key:signature
```

**Version MMLC :**
```
1:Rapport securise
3:Sender|SECURE-001
3:Recipient|SECURE-002
3:Timestamp|2025-11-15T10:00Z
4:Contenu protege
11:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
12:ED25519:key:signature
```

**Gain :** ~40% de réduction

**Correspondance MMLC :**
- `12:` = `SIGN:` (Signature)

## 18.5 Exemples Invalides (pour Tests Négatifs)

### Exemple 1 : Message sans Métadonnées de Routage

```
P:Message sans métadonnées
```

**Erreur :** Métadonnées de routage (`M:Sender|`, `M:Recipient|`, `M:Timestamp|`) manquantes (recommandées SHOULD)

**Validation :** ⚠️ Avertissement (non bloquant mais recommandé)

### Exemple 2 : Message sans `M:Sender|`

```
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Test
```

**Erreur :** Métadonnée `M:Sender|` manquante (recommandée SHOULD)

**Validation :** ⚠️ Avertissement

### Exemple 3 : Timestamp Invalide

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|invalid-date
P:Test
```

**Erreur :** Format timestamp invalide (doit être ISO8601 UTC)

**Validation :** ❌ Erreur

**Format attendu :** `2025-11-15T10:00:00Z`

### Exemple 4 : GPS Hors Plage

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:GPS|200.0,300.0
P:Test
```

**Erreur :** Valeurs GPS hors plage valide
- Latitude doit être entre -90 et 90
- Longitude doit être entre -180 et 180

**Validation :** ❌ Erreur

### Exemple 5 : Balise Invalide

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
INVALID:Contenu invalide
P:Test
```

**Erreur :** Balise `INVALID` non reconnue

**Validation :** ❌ Erreur

**Balises valides :** `T:`, `H:`, `P:`, `M:`, `L:`, `IMG:`, `C:`, `Q:`, `CFG:`, `PKT:`, `HASH:`, `SIGN:`, `ENCRYPT:`

### Exemple 6 : Format Métadonnée Incorrect

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:InvalidFormat
P:Test
```

**Erreur :** Format métadonnée incorrect (doit être `M:Clé|Valeur`)

**Validation :** ❌ Erreur

**Format attendu :** `M:Clé|Valeur`

### Exemple 7 : Hash Invalide (Longueur)

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Test
HASH:SHA256:abc123
```

**Erreur :** Hash SHA256 invalide (doit faire 64 caractères hexadécimaux)

**Validation :** ❌ Erreur

**Format attendu :** `HASH:SHA256:[64 caractères hex]`

### Exemple 8 : Signature Format Incorrect

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Test
SIGN:ED25519:signature_incomplete
```

**Erreur :** Format signature incorrect (doit être `SIGN:ALGORITHME:CLÉ:SIGNATURE`)

**Validation :** ❌ Erreur

**Format attendu :** `SIGN:ED25519:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64`

### Exemple 9 : Chiffrement sans Contenu

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
ENCRYPT:AES256-GCM:KEY-001
P:Test
```

**Erreur :** `ENCRYPT:` présent mais contenu chiffré manquant (doit être suivi d'une ligne Base64)

**Validation :** ❌ Erreur

**Format attendu :**
```
ENCRYPT:AES256-GCM:KEY-001
[données chiffrées en Base64]
```

### Exemple 10 : Métadonnée MML-E dans MML-C

```
T:Test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:Status|HIGH
M:Type|FIRE
P:Test
```

**Erreur :** Métadonnées MML-E (`M:Status|`, `M:Type|`) utilisées dans un message MML-C

**Validation :** ❌ Erreur (si profil MML-C strict)

**Note :** Les métadonnées MML-E sont réservées au profil MML-E

## 18.6 Cas de Test pour Validation

### Test 1 : Message Minimal Valide

**Entrée :**
```
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
```

**Résultat attendu :** ✅ Valide (message minimal conforme)

### Test 2 : Message Complet MML-C

**Entrée :**
```
T:Message complet
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
H:Section 1
P:Paragraphe 1
P:Paragraphe 2
H:Section 2
P:Paragraphe 3
L:Lien|https://example.com
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Résultat attendu :** ✅ Valide MML-C

### Test 3 : Message MML-E Complet

**Entrée :**
```
T:ALERTE
M:Sender|ALERT-001
M:Recipient|ALL
M:Timestamp|2025-11-15T10:00:00Z
M:Status|CRITICAL
M:Type|FIRE
M:Priority|1
M:GPS|46.9481,7.4474
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Résultat attendu :** ✅ Valide MML-E

### Test 4 : Message MML-S Complet

**Entrée :**
```
T:Message sécurisé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|KEY-001
P:Contenu
SIGN:ED25519:CLÉ:SIGNATURE
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Résultat attendu :** ✅ Valide MML-S

## Conclusion du Chapitre

Ces exemples illustrent les différents cas d'usage du MML et servent de référence pour la validation et les tests de conformité. Ils couvrent tous les profils (Core, Emergency, Secure) et formats (standard et compressé).

Les exemples valides démontrent la syntaxe textuelle correcte, tandis que les exemples invalides servent de cas de test négatifs pour valider la robustesse des validateurs MML.

---

**Prochain Chapitre :** [Chapitre 19 : Bibliothèques et Implémentations](../Partie_VI_Implementation_Ecosysteme/Chapitre_19_Bibliotheques_Implementations.md)
