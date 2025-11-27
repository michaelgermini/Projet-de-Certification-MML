# Chapitre 6 : MML-C (Core Profile)

## 6.1 Définition du Profil Core

### Concept Fondamental

Le **MML-C (Core Profile)** représente la version minimale et standard du Message Markup Language. Il définit uniquement les éléments essentiels nécessaires pour la communication de base, sans extensions ni fonctionnalités spécialisées.

### Philosophie de Conception

**Principe de Minimalisme :**
- Seulement les éléments strictement nécessaires
- Aucune fonctionnalité superflue
- Base solide pour extensions futures

**Principe d'Universalité :**
- Applicable à tous les cas d'usage de base
- Pas de spécialisation sectorielle
- Format générique et polyvalent

**Principe d'Extensibilité :**
- Base pour profils spécialisés (MML-E, MML-S)
- Compatibilité ascendante garantie
- Évolutivité contrôlée

## 6.2 Éléments Autorisés dans MML-C

### Liste Complète des Éléments

Le profil MML-C autorise uniquement les balises suivantes :

**1. `T:` — Titre**
- Texte titre principal
- Usage : Titre du message
- Présence : Optionnelle, unique recommandée

**2. `H:` — Section/En-tête**
- Section ou sous-section
- Usage : Structuration du contenu
- Présence : Optionnelle, multiple autorisée

**3. `P:` — Paragraphe**
- Texte lisible par l'utilisateur
- Usage : Messages textuels standards
- Présence : Optionnelle, multiple autorisée

**4. `M:` — Métadonnée**
- Information structurée clé-valeur
- Usage : Métadonnées de routage et autres informations
- Format : `M:Clé|Valeur`
- Présence : Optionnelle, multiple autorisée
- Métadonnées de routage recommandées : `M:Sender|`, `M:Recipient|`, `M:Timestamp|`

**5. `L:` — Lien**
- Référence vers ressource
- Format : `L:Texte|URL`
- Usage : Liens vers documents ou ressources
- Présence : Optionnelle, multiple autorisée

**6. `IMG:` — Image**
- Référence d'image
- Format : `IMG:Description|URL`
- Usage : Images et graphiques
- Présence : Optionnelle, multiple autorisée

**7. `C:` — Code**
- Bloc de code
- Usage : Commandes et code source
- Présence : Optionnelle, multiple autorisée

**8. `Q:` — Citation**
- Citation ou information importante
- Usage : Citations et alertes
- Présence : Optionnelle, multiple autorisée

**9. `CFG:` — Configuration**
- Section de configuration
- Usage : Paramètres de configuration
- Présence : Optionnelle, multiple autorisée

**10. `PKT:` — Conteneur DNF**
- Conteneur pour paquets DNF
- Usage : Messages DNF
- Présence : Optionnelle

**11. `HASH:` — Hash (Intégrité)**
- Empreinte cryptographique
- Format : `HASH:SHA256:VALEUR_HEX`
- Usage : Validation de l'intégrité
- Présence : Recommandée, unique

**12. `SIGN:` — Signature (Authenticité)**
- Signature cryptographique
- Format : `SIGN:ALGORITHME:CLÉ_PUBLIQUE:SIGNATURE`
- Usage : Authentification
- Présence : Optionnelle, unique

### Éléments Exclus du MML-C

Les balises suivantes **NE SONT PAS** autorisées dans MML-C (réservées aux profils spécialisés) :

- Métadonnées MML-E spécialisées (`M:Status|`, `M:Type|`, `M:Priority|`, `M:Count|`, `M:Injured|`, `M:Deceased|`, `M:Missing|`, `M:Need|`, etc.)
- `ENCRYPT:` (MML-S uniquement, bien que optionnel en Core)

## 6.3 Cas d'Usage Standards

### Communication Générale

**Scénario : Message Textuel Simple**
```
T:Message de test
M:Sender|ALICE
M:Recipient|BOB
M:Timestamp|2025-11-15T10:00:00Z
P:Bonjour, ceci est un message de test.
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Structure minimale
- Contenu textuel uniquement
- Hash pour intégrité
- Taille optimale

### Communication avec Commande

**Scénario : Instruction Machine**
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
- Texte explicatif optionnel
- Traitement automatique possible

### Communication avec Localisation

**Scénario : Partage de Position**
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

### Communication avec Lien

**Scénario : Envoi de Document**
```
T:Document demandé
M:Sender|SENDER
M:Recipient|RECEIVER
M:Timestamp|2025-11-15T10:00:00Z
P:Veuillez trouver ci-joint le document demandé.
L:Document PDF|https://example.com/document.pdf
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Caractéristiques :**
- Lien vers ressource externe
- Référence plutôt que contenu intégré
- Taille optimisée

## 6.4 Exigences Minimales

### Structure Obligatoire

**Métadonnées de Routage Recommandées (SHOULD) :**
- `M:Sender|` : Identifiant émetteur
- `M:Recipient|` : Identifiant destinataire
- `M:Timestamp|` : Horodatage ISO8601 UTC

**Contenu Minimal :**
- Au moins une balise de contenu recommandée (`T:`, `P:`, `H:`, etc.)
- Aucun élément obligatoire dans le corps du message
- Ordre des éléments libre (sauf contraintes spécifiques)

### Message Minimal Valide

**Message avec Métadonnées Seulement :**
```
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
```

**Remarque :** Message minimal valide mais peu utile en pratique. Un titre ou paragraphe est recommandé.

### Validation MML-C

**Règles de Conformité :**
1. Structure conforme syntaxe textuelle MML
2. Métadonnées de routage présentes (recommandé)
3. Seulement balises MML-C autorisées
4. Pas de métadonnées de profils spécialisés
5. Format valide (syntaxe textuelle correcte)

**Tests de Conformité :**
```python
def validate_mml_c(document):
    lines = document.strip().split('\n')
    
    # Balises autorisées en MML-C
    allowed_tags = ['T', 'H', 'P', 'M', 'L', 'IMG', 'C', 'Q', 'CFG', 'PKT', 'HASH', 'SIGN']
    
    # Métadonnées MML-E interdites
    forbidden_metadata = ['Status', 'Type', 'Priority', 'Count', 'Injured', 
                         'Deceased', 'Missing', 'Need', 'NeedPriority']
    
    has_sender = False
    has_recipient = False
    has_timestamp = False
    
    for line in lines:
        if not line.strip():
            continue
        
        # Parser la ligne
        if ':' not in line:
            return False, f"Ligne invalide : {line}"
        
        tag = line.split(':', 1)[0]
        
        # Vérifier balise autorisée
        if tag not in allowed_tags:
            return False, f"Balise {tag} non autorisée en MML-C"
        
        # Vérifier métadonnées de routage
        if line.startswith('M:Sender|'):
            has_sender = True
        elif line.startswith('M:Recipient|'):
            has_recipient = True
        elif line.startswith('M:Timestamp|'):
            has_timestamp = True
        
        # Vérifier métadonnées MML-E interdites
        if tag == 'M':
            if '|' in line:
                key = line.split('|', 1)[0].split(':', 1)[1]
                if key in forbidden_metadata:
                    return False, f"Métadonnée MML-E {key} non autorisée en MML-C"
    
    # Vérifier métadonnées de routage (recommandées)
    if not has_sender:
        return False, "M:Sender| recommandé mais absent"
    if not has_recipient:
        return False, "M:Recipient| recommandé mais absent"
    if not has_timestamp:
        return False, "M:Timestamp| recommandé mais absent"
    
    return True, "Valid MML-C"
```

## 6.5 Exemples de Conformité

### Exemple 1 : Message Minimal Valide

```
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
```

**Conformité :** ✓ Valide MML-C  
**Remarque :** Message minimal mais structure conforme

### Exemple 2 : Message Standard

```
T:Message de test standard
M:Sender|USER-001
M:Recipient|USER-002
M:Timestamp|2025-11-15T10:00:00Z
P:Message de test standard
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Conformité :** ✓ Valide MML-C  
**Éléments :** `T:` (autorisé), `P:` (autorisé), `HASH:` (autorisé)

### Exemple 3 : Message avec Tous les Éléments Autorisés

```
T:Message complet MML-C
M:Sender|COMPLETE
M:Recipient|TEST
M:Timestamp|2025-11-15T10:00:00Z
H:Section 1
P:Message complet avec tous les éléments MML-C
H:Section 2
C:systemctl restart network
L:Documentation|https://example.com/doc
IMG:Carte|https://example.com/map.png
Q:Important : Redémarrer après modification
CFG:Réseau
M:IP|192.168.1.100
PKT:MSG-001
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Conformité :** ✓ Valide MML-C  
**Éléments :** Tous les éléments autorisés présents

### Exemple 4 : Message Non Conforme (Métadonnée MML-E)

```
T:Message avec élément non autorisé
M:Sender|ERROR
M:Recipient|TEST
M:Timestamp|2025-11-15T10:00:00Z
P:Message avec métadonnée MML-E
M:Status|HIGH
M:Type|ALERT
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Conformité :** ✗ Non conforme MML-C  
**Raison :** `M:Status|` et `M:Type|` sont des métadonnées MML-E, non autorisées en MML-C

## 6.6 Avantages du Profil Core

### Simplicité

**Avantages :**
- Structure minimale et claire
- Facile à comprendre et implémenter
- Faible courbe d'apprentissage
- Parsing rapide et efficace

### Universalité

**Avantages :**
- Applicable à tous les cas d'usage de base
- Pas de spécialisation restrictive
- Format générique et polyvalent
- Adoption large facilitée

### Performance

**Avantages :**
- Taille minimale des messages
- Parsing optimisé
- Faible consommation de ressources
- Transmission rapide

### Extensibilité

**Avantages :**
- Base solide pour extensions
- Compatibilité ascendante garantie
- Migration vers profils spécialisés facile
- Évolutivité contrôlée

## 6.7 Migration vers Profils Spécialisés

### Migration vers MML-E

**Processus :**
1. Conserver tous les éléments MML-C existants
2. Ajouter métadonnées MML-E nécessaires
3. Validation MML-E requise
4. Compatibilité préservée

**Exemple :**
```
# MML-C de base
T:Message de base
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message de base
M:GPS|46.9481,7.4474

# Migration vers MML-E
T:Message de base
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message de base
M:GPS|46.9481,7.4474
# Ajout métadonnées MML-E
M:Status|HIGH
M:Type|ALERT
M:Priority|2
```

### Migration vers MML-S

**Processus :**
1. Conserver tous les éléments MML-C existants
2. Ajouter balises de sécurité MML-S nécessaires
3. Validation MML-S requise
4. Sécurité renforcée

**Exemple :**
```
# MML-C de base
T:Message de base
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message de base
HASH:SHA256:abc123...

# Migration vers MML-S
T:Message de base
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
M:KeyID|KEY-001
P:Message de base
ENCRYPT:AES256-GCM:KEY-001
[données chiffrées en Base64]
SIGN:ED25519:CLÉ:SIGNATURE
HASH:SHA256:abc123...
```

## Conclusion du Chapitre

Le profil MML-C constitue la base fondamentale du Message Markup Language. Sa simplicité et son universalité en font le choix idéal pour les communications générales, tout en servant de fondation solide pour les profils spécialisés. La conformité stricte au MML-C garantit l'interopérabilité et la compatibilité avec toutes les implémentations standard.

---

**Prochain Chapitre :** [Chapitre 7 : MML-E (Emergency Profile)](./Chapitre_07_MML_E_Emergency_Profile.md)
