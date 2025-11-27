# Chapitre 21 : MML-Schema

## 21.1 Définition du Schéma MML

### Concept

**MML-Schema** définit la structure et les contraintes des messages MML, similaire à JSON-Schema ou XML-Schema mais conçu pour être minimaliste, transmissible en radio et ultra-simple.

### Objectifs

**1. Minimalisme**
- Syntaxe réduite au strict nécessaire
- Lisible par l'humain
- Facile à parser

**2. Transmissibilité**
- Transmissible sur canaux radio
- Taille minimale
- Encodage compact

**3. Simplicité**
- Structure claire
- Pas de complexité inutile
- Facile à comprendre

**4. Validation**
- Validation automatique possible
- Contraintes définies
- Types de données spécifiés

## 21.2 Structure Minimale

### Syntaxe de Base (Textuelle)

**Format :**
```
SCHEMA:NOM_SCHEMA
FIELD:NOM|TYPE|[contraintes]
FIELD:NOM|TYPE|[contraintes]
...
```

**Exemple Simple :**
```
SCHEMA:GPS
FIELD:lat|float|min=-90,max=90,required
FIELD:lon|float|min=-180,max=180,required
FIELD:level|enum|values=LOW,MEDIUM,HIGH,required
```

**Format Alternatif (Plus Lisible) :**
```
SCHEMA:GPS
FIELD:lat
TYPE:float
MIN:-90
MAX:90
REQUIRED:true

FIELD:lon
TYPE:float
MIN:-180
MAX:180
REQUIRED:true

FIELD:level
TYPE:enum
VALUES:LOW,MEDIUM,HIGH
REQUIRED:true
```

### Types de Données

**Types Supportés :**
- `string` : Chaîne de caractères
- `integer` : Nombre entier
- `float` : Nombre décimal
- `boolean` : Booléen
- `enum` : Énumération
- `date` : Date ISO8601
- `base64` : Données Base64
- `hex` : Données hexadécimales

### Contraintes

**Contraintes Disponibles :**
- `required` : Champ obligatoire (true/false)
- `min` : Valeur minimale
- `max` : Valeur maximale
- `length` : Longueur exacte
- `minLength` : Longueur minimale
- `maxLength` : Longueur maximale
- `pattern` : Expression régulière
- `values` : Liste de valeurs (pour enum)

## 21.3 Validation Automatique

### Processus de Validation

**Étape 1 : Charger le Schéma**
```python
from mml.schema import Schema

schema = Schema.load("emergency.sch")
```

**Étape 2 : Valider le Message**
```python
message = parse_mml("message.mml")
result = schema.validate(message)

if result.is_valid():
    print("Message conforme au schéma")
else:
    print("Erreurs:", result.errors)
```

### Exemple Complet

**Schéma (Syntaxe Textuelle) :**
```
SCHEMA:Emergency
FIELD:sender
TYPE:string
MINLENGTH:1
MAXLENGTH:256
REQUIRED:true

FIELD:recipient
TYPE:string
MINLENGTH:1
MAXLENGTH:256
REQUIRED:true

FIELD:timestamp
TYPE:date
REQUIRED:true

FIELD:lat
TYPE:float
MIN:-90
MAX:90

FIELD:lon
TYPE:float
MIN:-180
MAX:180

FIELD:level
TYPE:enum
VALUES:LOW,MEDIUM,HIGH,CRITICAL
REQUIRED:true
```

**Message MML à Valider :**
```
T:ALERTE
M:Sender|NODE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T10:00:00Z
M:Status|CRITICAL
M:GPS|46.9481,7.4474
M:Priority|1
```

**Validation :**
```python
schema = Schema.load("emergency.sch")
message = parse_mml("message.mml")

result = schema.validate(message)
# Vérifie tous les champs selon le schéma
# - sender: présent ✓
# - recipient: présent ✓
# - timestamp: format valide ✓
# - lat: dans plage [-90, 90] ✓
# - lon: dans plage [-180, 180] ✓
# - level: valeur CRITICAL valide ✓
```

## 21.4 Génération d'API

### Génération de Structures de Données

**Python :**
```python
from mml.schema import generate_classes

# Générer classes Python depuis schéma
classes = generate_classes("emergency.sch")

# Utilisation
message = classes.EmergencyMessage(
    sender="NODE-001",
    recipient="NODE-002",
    timestamp="2025-11-15T10:00:00Z",
    lat=46.9481,
    lon=7.4474,
    level="HIGH"
)

# Générer MML
mml_text = message.to_mml()
# Résultat:
# T:ALERTE
# M:Sender|NODE-001
# M:Recipient|NODE-002
# M:Timestamp|2025-11-15T10:00:00Z
# M:GPS|46.9481,7.4474
# M:Status|HIGH
```

**Go :**
```go
// Générer structures Go depuis schéma
type EmergencyMessage struct {
    Sender    string  `mml:"required"`
    Recipient string  `mml:"required"`
    Timestamp string  `mml:"required,type=date"`
    Lat       float64 `mml:"min=-90,max=90"`
    Lon       float64 `mml:"min=-180,max=180"`
    Level     string  `mml:"required,enum=LOW,MEDIUM,HIGH"`
}

// Générer MML
func (m *EmergencyMessage) ToMML() string {
    // Génère syntaxe textuelle MML
}
```

### Génération de Validateurs

**Validateur Automatique :**
```python
from mml.schema import generate_validator

validator = generate_validator("emergency.sch")
result = validator.validate(message)
```

**Exemple de Validation :**
```python
# Message à valider
message_text = """
T:ALERTE
M:Sender|NODE-001
M:Recipient|ALL
M:Timestamp|2025-11-15T10:00:00Z
M:Status|CRITICAL
M:GPS|46.9481,7.4474
"""

message = parse_mml(message_text)
result = validator.validate(message)

if result.is_valid():
    print("✓ Message conforme")
else:
    for error in result.errors:
        print(f"✗ {error}")
```

## 21.5 Compatibilité Entreprise

### Intégration dans Systèmes Existants

**Avantages :**
- Validation stricte
- Intégration facile
- Support de workflows complexes
- Compatibilité avec outils existants

### Cas d'Usage Entreprise

**1. Validation de Données**
- Validation automatique des messages entrants
- Rejet des messages non conformes
- Logging des erreurs

**Exemple :**
```python
from mml.schema import Schema

schema = Schema.load("enterprise.sch")

def process_message(mml_text):
    message = parse_mml(mml_text)
    result = schema.validate(message)
    
    if not result.is_valid():
        log_errors(result.errors)
        return None
    
    return process_valid_message(message)
```

**2. Génération de Code**
- Génération automatique de structures
- Réduction des erreurs
- Productivité accrue

**Exemple :**
```python
# Générer classes depuis schéma
generate_classes("enterprise.sch", output="enterprise_messages.py")

# Utilisation générée
from enterprise_messages import OrderMessage

order = OrderMessage(
    sender="CLIENT-001",
    recipient="SERVER",
    timestamp="2025-11-15T10:00:00Z",
    order_id="ORD-12345",
    amount=1000.00
)

# Génère automatiquement MML conforme
mml_text = order.to_mml()
```

**3. Documentation Automatique**
- Documentation générée depuis schéma
- Toujours à jour
- Format standardisé

**Exemple de Documentation Générée :**
```
SCHEMA: OrderMessage

Champs:
- sender (string, required, minLength=1, maxLength=256)
  Description: Identifiant de l'émetteur
  
- recipient (string, required, minLength=1, maxLength=256)
  Description: Identifiant du destinataire
  
- timestamp (date, required)
  Description: Horodatage ISO8601 UTC
  
- order_id (string, required, pattern=^ORD-[0-9]+$)
  Description: Identifiant de commande
  
- amount (float, required, min=0)
  Description: Montant de la commande
```

**4. Tests Automatiques**
- Génération de tests depuis schéma
- Couverture complète
- Maintenance facilitée

**Exemple :**
```python
from mml.schema import generate_tests

# Générer tests depuis schéma
tests = generate_tests("emergency.sch")

# Tests générés incluent:
# - Test champs requis présents
# - Test valeurs dans plages valides
# - Test formats corrects
# - Test énumérations valides
```

## 21.6 Exemples de Schémas

### Schéma MML Core

```
SCHEMA:MML-Core
FIELD:Sender
TYPE:string
MINLENGTH:1
MAXLENGTH:256
REQUIRED:true

FIELD:Recipient
TYPE:string
MINLENGTH:1
MAXLENGTH:256
REQUIRED:true

FIELD:Timestamp
TYPE:date
REQUIRED:true
```

### Schéma MML-E

```
SCHEMA:MML-Emergency
FIELD:Sender
TYPE:string
REQUIRED:true

FIELD:Recipient
TYPE:string
REQUIRED:true

FIELD:Timestamp
TYPE:date
REQUIRED:true

FIELD:Status
TYPE:enum
VALUES:CRITICAL,HIGH,MEDIUM,LOW
REQUIRED:true

FIELD:Type
TYPE:enum
VALUES:FIRE,FLOOD,EARTHQUAKE,MEDICAL,SEARCH,RESCUE,EVACUATION,OTHER
REQUIRED:true

FIELD:Priority
TYPE:integer
MIN:1
MAX:5
REQUIRED:true
```

### Schéma MML-S

```
SCHEMA:MML-Secure
FIELD:Sender
TYPE:string
REQUIRED:true

FIELD:Recipient
TYPE:string
REQUIRED:true

FIELD:Timestamp
TYPE:date
REQUIRED:true

FIELD:KeyID
TYPE:string
REQUIRED:true

FIELD:Classification
TYPE:enum
VALUES:PUBLIC,INTERNAL,CONFIDENTIAL,SECRET
REQUIRED:true

FIELD:Hash
TYPE:hex
LENGTH:64
REQUIRED:true

FIELD:Signature
TYPE:base64
REQUIRED:true
```

## Conclusion du Chapitre

MML-Schema offre un système de validation et de génération de code puissant tout en restant simple et transmissible. Sa syntaxe textuelle le rend compatible avec la transmission radio et facile à parser. Son intégration dans les systèmes d'entreprise facilite l'adoption et garantit la conformité des messages MML.

---

**Prochain Chapitre :** [Chapitre 22 : Communications d'Urgence](../Partie_VII_Cas_Usage_Deploiements/Chapitre_22_Communications_Urgence.md)
