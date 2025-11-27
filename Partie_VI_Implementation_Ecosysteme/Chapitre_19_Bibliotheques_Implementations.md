# Chapitre 19 : Bibliothèques et Implémentations

## 19.1 Bibliothèques Officielles

### Python

**Installation :**
```bash
pip install mml-lang
```

**Usage de Base :**
```python
import mml

# Parser
parser = mml.Parser()
message = parser.parse_file("message.mml")
print(f"De: {message.metadata.get('Sender')}")
print(f"À: {message.metadata.get('Recipient')}")
print(f"Message: {message.get_title()}")

# Générateur
generator = mml.Generator()
mml_text = generator.generate(message)
print(mml_text)
```

**Exemple de Message Parsé :**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
```

**Fonctionnalités :**
- Parsing complet MML Core, MML-E, MML-S
- Génération de messages MML (syntaxe textuelle)
- Validation de conformité
- Support MMLC (compression/décompression)
- Vérification de hashs et signatures

**Documentation :**
- https://github.com/mml-lang/python-mml
- Documentation complète en ligne
- Exemples d'utilisation

### Go

**Installation :**
```bash
go get github.com/mml-lang/go-mml
```

**Usage de Base :**
```go
package main

import (
    "fmt"
    "github.com/mml-lang/go-mml"
)

func main() {
    // Parser
    message, err := mml.ParseFile("message.mml")
    if err != nil {
        panic(err)
    }
    
    fmt.Printf("De: %s\n", message.Metadata["Sender"])
    fmt.Printf("À: %s\n", message.Metadata["Recipient"])
    
    // Générateur
    mmlText := mml.Generate(message)
    fmt.Println(mmlText)
}
```

**Fonctionnalités :**
- Parsing performant
- Génération efficace (syntaxe textuelle)
- Support complet des profils
- Validation intégrée

### Rust

**Installation :**
```toml
[dependencies]
mml-lang = "1.0"
```

**Usage de Base :**
```rust
use mml::Parser;

fn main() {
    let parser = Parser::new();
    let message = parser.parse_file("message.mml")
        .expect("Failed to parse MML");
    
    println!("De: {}", message.metadata().get("Sender").unwrap());
    println!("À: {}", message.metadata().get("Recipient").unwrap());
}
```

**Fonctionnalités :**
- Sécurité mémoire garantie
- Performance optimale
- Support complet (syntaxe textuelle)
- Pas de dépendances unsafe

### JavaScript/TypeScript

**Installation :**
```bash
npm install mml-lang
```

**Usage de Base :**
```javascript
const mml = require('mml-lang');

// Parser
const parser = new mml.Parser();
const message = parser.parse(mmlText);

console.log(`De: ${message.metadata.Sender}`);
console.log(`À: ${message.metadata.Recipient}`);

// Générateur
const generator = new mml.Generator();
const mmlText = generator.generate(message);
```

**TypeScript :**
```typescript
import { Parser, Message } from 'mml-lang';

const parser = new Parser();
const message: Message = parser.parse(mmlText);
```

**Fonctionnalités :**
- Support navigateur et Node.js
- Types TypeScript complets
- Validation côté client
- Intégration facile

### C++

**Installation :**
```cmake
find_package(mml REQUIRED)
target_link_libraries(myapp mml::mml)
```

**Usage de Base :**
```cpp
#include <mml/parser.hpp>
#include <mml/generator.hpp>

int main() {
    mml::Parser parser;
    auto message = parser.parse_file("message.mml");
    
    std::cout << "De: " << message.metadata().at("Sender") << std::endl;
    std::cout << "À: " << message.metadata().at("Recipient") << std::endl;
    
    mml::Generator generator;
    std::string mml_text = generator.generate(message);
    return 0;
}
```

**Fonctionnalités :**
- Performance maximale
- Intégration native
- Support complet (syntaxe textuelle)
- Pas de dépendances lourdes

## 19.2 Parsers de Référence

### Parser de Référence Python

**Caractéristiques :**
- Implémentation de référence officielle
- Conformité stricte aux spécifications (syntaxe textuelle)
- Tests exhaustifs
- Documentation complète

**Usage :**
```python
from mml.reference import ReferenceParser

parser = ReferenceParser()
message = parser.parse(mml_text)

# Validation stricte
if parser.validate(message):
    print("Message conforme")
else:
    print("Erreurs:", parser.errors)
```

**Exemple de Parsing :**
```python
mml_text = """
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""

message = parser.parse(mml_text)
print(f"Titre: {message.title}")
print(f"Émetteur: {message.metadata['Sender']}")
print(f"Destinataire: {message.metadata['Recipient']}")
```

### Parser de Référence Go

**Caractéristiques :**
- Performance optimale
- Validation complète (syntaxe textuelle)
- Support tous profils
- Tests de conformité

## 19.3 Générateurs MML

### Générateur Python

**Usage :**
```python
from mml import Generator, Message

generator = Generator()

# Créer message
message = Message()
message.set_title("Message de test")
message.add_metadata("Sender", "NODE-001")
message.add_metadata("Recipient", "NODE-002")
message.add_metadata("Timestamp", "2025-11-15T10:00:00Z")
message.add_paragraph("Contenu du message")
message.add_metadata("GPS", "46.9481,7.4474")
message.calculate_hash()

# Générer texte MML
mml_text = generator.generate(message)
print(mml_text)
```

**Sortie :**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
M:GPS|46.9481,7.4474
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Générateur avec Validation

**Usage :**
```python
from mml import Generator, Validator

generator = Generator(validate=True)
message = create_message()
mml_text = generator.generate(message)

# Validation automatique
validator = Validator()
if validator.validate(mml_text):
    print("Message valide")
```

### Générateur MML-E

**Usage :**
```python
from mml import Generator, EmergencyMessage

generator = Generator()
message = EmergencyMessage()
message.set_title("ALERTE INCENDIE")
message.add_metadata("Sender", "FIRE-001")
message.add_metadata("Recipient", "ALL")
message.add_metadata("Timestamp", "2025-11-15T14:30:00Z")
message.add_metadata("Status", "CRITICAL")
message.add_metadata("Type", "FIRE")
message.add_metadata("Priority", "1")
message.add_metadata("GPS", "46.9481,7.4474")
message.add_section("Situation")
message.add_paragraph("Incendie dans immeuble résidentiel")
message.calculate_hash()

mml_text = generator.generate(message)
```

## 19.4 Outils CLI

### mml-validate

**Installation :**
```bash
pip install mml-validator
```

**Usage :**
```bash
mml-validate message.mml
mml-validate --profile emergency message.mml
mml-validate --strict message.mml
mml-validate --schema emergency.sch message.mml
```

**Exemple de Sortie :**
```
✓ Message valide (MML Core)
  - Structure : OK
  - Métadonnées : OK
  - Hash : OK
```

### mml-convert

**Conversion entre formats :**
```bash
mml-convert message.mml --to json
mml-convert message.mml --to xml
mml-convert message.json --from json --to mml
```

**Exemple :**
```bash
# MML → JSON
mml-convert message.mml --to json > message.json

# JSON → MML
mml-convert message.json --from json --to mml > message.mml
```

### mml-compress

**Compression MML → MMLC :**
```bash
mml-compress message.mml -o message.mmlc
mml-compress --decompress message.mmlc -o message.mml
```

**Exemple :**
```bash
# Compression
mml-compress message.mml -o message.mmlc
# Taille réduite de ~40%

# Décompression
mml-compress --decompress message.mmlc -o message.mml
```

### mml-sign

**Signature de messages :**
```bash
mml-sign message.mml --key private.key -o signed.mml
mml-sign --verify signed.mml --key public.key
```

**Exemple :**
```bash
# Signer
mml-sign message.mml --key private_ed25519.key -o signed.mml

# Vérifier
mml-sign --verify signed.mml --key public_ed25519.key
# Output: ✓ Signature valide (ed25519)
```

## 19.5 Serveurs et Nœuds DNF

### Serveur DNF Python

**Architecture :**
```python
from mml.dnf import DNFServer, Node

class MyNode(Node):
    def handle_message(self, message):
        print(f"Message reçu de {message.metadata.get('Sender')}")
        print(f"Titre: {message.title}")
        # Traitement du message
        return "ACK"

server = DNFServer(node_id="NODE-001")
server.add_node(MyNode("NODE-002"))
server.start()
```

**Exemple de Message Reçu :**
```
T:Message de test
M:Sender|NODE-002
M:Recipient|NODE-001
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Fonctionnalités :**
- Routage distribué
- Relève multi-sauts
- Gestion de graphe
- ACK/NACK automatique

### Serveur DNF Go

**Architecture :**
```go
package main

import (
    "github.com/mml-lang/go-mml/dnf"
)

func main() {
    server := dnf.NewServer("NODE-001")
    server.AddNode(dnf.NewNode("NODE-002"))
    server.Start()
}
```

## Conclusion du Chapitre

Les bibliothèques officielles MML offrent une implémentation complète et conforme dans plusieurs langages de programmation. Toutes les bibliothèques utilisent la syntaxe textuelle MML conforme aux spécifications officielles. Les outils CLI facilitent le développement et la validation, tandis que les serveurs DNF permettent la création de réseaux distribués MML.

---

**Prochain Chapitre :** [Chapitre 20 : Intégration dans les Systèmes](./Chapitre_20_Integration_Systemes.md)
