# Exemples de Code Pratiques - MML

## Table des Matières

- [Création de Messages MML](#création-de-messages-mml)
- [Parsing et Validation](#parsing-et-validation)
- [Manipulation des Profils](#manipulation-des-profils)
- [Sécurité et Cryptographie](#sécurité-et-cryptographie)
- [Compression MMLC](#compression-mmlc)
- [Intégration Systèmes](#intégration-systèmes)
- [Tests et Validation](#tests-et-validation)

---

## Création de Messages MML

### Python - Message Simple

```python
from mml import Message, Header, Body, Text, GPS, Checksum
from datetime import datetime

# Créer un message MML simple
header = Header(
    sender="NODE-001",
    recipient="NODE-002",
    timestamp=datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
)

body = Body()
body.add(Text("Message de test depuis Python"))
body.add(GPS(lat=46.9481, lon=7.4474))
body.add_checksum()

message = Message(header=header, body=body)
mml_xml = message.to_xml()
print(mml_xml)
```

### Python - Message avec Commande

```python
from mml import Message, Header, Body, Text, Command, Checksum

header = Header(
    sender="SERVER",
    recipient="CLIENT-001",
    timestamp="2025-11-15T10:00:00Z"
)

body = Body()
body.add(Command(type="SYNC", level="MEDIUM"))
body.add(Text("Synchronisation des données requise"))
body.add_checksum()

message = Message(header=header, body=body)
```

### Go - Message Complet

```go
package main

import (
    "fmt"
    "github.com/mml-lang/go-mml"
    "time"
)

func main() {
    header := mml.Header{
        Sender:    "NODE-001",
        Recipient: "NODE-002",
        Timestamp: time.Now().UTC().Format("2006-01-02T15:04:05Z"),
    }
    
    body := mml.Body{
        Elements: []mml.Element{
            mml.Text{Content: "Message depuis Go"},
            mml.GPS{Lat: 46.9481, Lon: 7.4474},
        },
    }
    
    message := mml.Message{
        Version: "1.0",
        Header:  header,
        Body:    body,
    }
    
    mmlXML, err := mml.Generate(message)
    if err != nil {
        panic(err)
    }
    
    fmt.Println(mmlXML)
}
```

### Rust - Message avec Fichier

```rust
use mml::{Message, Header, Body, Text, File, Checksum};
use std::time::SystemTime;

fn main() {
    let header = Header {
        sender: "NODE-001".to_string(),
        recipient: "NODE-002".to_string(),
        timestamp: format!("{:?}", SystemTime::now()),
    };
    
    let mut body = Body::new();
    body.add(Text::new("Message avec fichier attaché"));
    
    // Ajouter fichier encodé Base64
    let file_data = base64::encode(b"Contenu du fichier");
    body.add(File::new("document.txt", "base64", Some("text/plain"), file_data));
    
    body.add_checksum();
    
    let message = Message {
        version: "1.0".to_string(),
        header,
        body,
    };
    
    let mml_xml = message.to_xml();
    println!("{}", mml_xml);
}
```

### JavaScript/TypeScript - Message Dynamique

```javascript
const mml = require('mml-lang');

// Créer message dynamiquement
function createMessage(sender, recipient, text, gps) {
    const header = {
        sender: sender,
        recipient: recipient,
        timestamp: new Date().toISOString()
    };
    
    const body = {
        text: text ? { content: text } : null,
        gps: gps ? { lat: gps.lat, lon: gps.lon } : null
    };
    
    return mml.generate({
        version: "1.0",
        header: header,
        body: body
    });
}

// Utilisation
const message = createMessage(
    "ALICE",
    "BOB",
    "Message dynamique",
    { lat: 46.9481, lon: 7.4474 }
);

console.log(message);
```

---

## Parsing et Validation

### Python - Parser Complet

```python
from mml import Parser, Validator

# Parser un message MML
parser = Parser()
message = parser.parse_file("message.mml")

# Accéder aux éléments
print(f"De: {message.header.sender}")
print(f"À: {message.header.recipient}")
print(f"Timestamp: {message.header.timestamp}")

# Parcourir le body
for element in message.body.elements:
    if isinstance(element, Text):
        print(f"Texte: {element.content}")
    elif isinstance(element, GPS):
        print(f"GPS: {element.lat}, {element.lon}")
    elif isinstance(element, Command):
        print(f"Commande: {element.type} ({element.level})")

# Valider le message
validator = Validator()
result = validator.validate(message)
if result.is_valid:
    print("✓ Message valide")
else:
    print(f"✗ Erreurs: {result.errors}")
```

### Python - Validation Stricte avec Profil

```python
from mml import Parser, Validator

parser = Parser()
message = parser.parse_file("emergency.mml")

# Valider avec profil MML-E
validator = Validator(profile="emergency", strict=True)
result = validator.validate(message)

if result.is_valid:
    print("✓ Message MML-E valide")
    
    # Vérifier éléments requis MML-E
    if message.body.has_element("STATUS"):
        status = message.body.get_element("STATUS")
        print(f"Statut: {status.level} - {status.type}")
    
    if message.body.has_element("PRIORITY"):
        priority = message.body.get_element("PRIORITY")
        print(f"Priorité: {priority.level}")
else:
    print("✗ Message invalide:")
    for error in result.errors:
        print(f"  - {error}")
```

### Go - Parser avec Gestion d'Erreurs

```go
package main

import (
    "fmt"
    "github.com/mml-lang/go-mml"
)

func main() {
    parser := mml.NewParser()
    message, err := parser.ParseFile("message.mml")
    if err != nil {
        fmt.Printf("Erreur de parsing: %v\n", err)
        return
    }
    
    // Valider
    validator := mml.NewValidator()
    result := validator.Validate(message)
    
    if result.IsValid {
        fmt.Println("✓ Message valide")
        
        // Accéder aux éléments
        for _, elem := range message.Body.Elements {
            switch e := elem.(type) {
            case mml.Text:
                fmt.Printf("Texte: %s\n", e.Content)
            case mml.GPS:
                fmt.Printf("GPS: %.4f, %.4f\n", e.Lat, e.Lon)
            }
        }
    } else {
        fmt.Println("✗ Message invalide:")
        for _, err := range result.Errors {
            fmt.Printf("  - %s\n", err)
        }
    }
}
```

### JavaScript - Parser Asynchrone

```javascript
const mml = require('mml-lang');
const fs = require('fs').promises;

async function parseAndValidate(filename) {
    try {
        // Lire fichier
        const content = await fs.readFile(filename, 'utf-8');
        
        // Parser
        const parser = new mml.Parser();
        const message = parser.parse(content);
        
        // Valider
        const validator = new mml.Validator();
        const result = validator.validate(message);
        
        if (result.isValid) {
            console.log('✓ Message valide');
            console.log(`De: ${message.header.sender}`);
            console.log(`À: ${message.header.recipient}`);
            
            // Parcourir éléments
            message.body.elements.forEach(elem => {
                if (elem.type === 'TEXT') {
                    console.log(`Texte: ${elem.content}`);
                } else if (elem.type === 'GPS') {
                    console.log(`GPS: ${elem.lat}, ${elem.lon}`);
                }
            });
        } else {
            console.log('✗ Message invalide:');
            result.errors.forEach(err => {
                console.log(`  - ${err}`);
            });
        }
    } catch (error) {
        console.error(`Erreur: ${error.message}`);
    }
}

// Utilisation
parseAndValidate('message.mml');
```

---

## Manipulation des Profils

### Python - Création Message MML-E

```python
from mml import Message, Header, Body
from mml.profiles import EmergencyProfile

# Créer message d'urgence
header = Header(
    sender="FIRE-001",
    recipient="ALL",
    timestamp="2025-11-15T14:30:00Z"
)

# Utiliser profil Emergency
emergency = EmergencyProfile()
emergency.set_status(level="CRITICAL", type="FIRE")
emergency.set_location(lat=46.9481, lon=7.4474, address="Rue de la Gare 15")
emergency.set_situation("Incendie dans immeuble résidentiel")
emergency.set_victims(count=0, injured=2, deceased=0, missing=0)
emergency.set_priority(level=1)
emergency.add_need("Pompiers - 2 équipes", priority="HIGH")
emergency.add_need("Ambulances - 2 unités", priority="HIGH")

body = emergency.build_body()
message = Message(header=header, body=body)

mml_xml = message.to_xml()
```

### Python - Création Message MML-S

```python
from mml import Message, Header, Body
from mml.profiles import SecureProfile
from cryptography.hazmat.primitives.asymmetric import ed25519

# Générer clés
private_key = ed25519.Ed25519PrivateKey.generate()
public_key = private_key.public_key()

# Créer message sécurisé
header = Header(
    sender="SECURE-001",
    recipient="SECURE-002",
    timestamp="2025-11-15T10:00:00Z"
)

secure = SecureProfile()
secure.add_text("Message sécurisé")
secure.encrypt_content("Données sensibles", algorithm="aes-256-gcm")
secure.sign_message(private_key, algorithm="ed25519")
secure.add_checksum()

body = secure.build_body()
message = Message(header=header, body=body)
```

### Go - Conversion entre Profils

```go
package main

import (
    "github.com/mml-lang/go-mml"
    "github.com/mml-lang/go-mml/profiles"
)

func main() {
    // Parser message MML-C
    parser := mml.NewParser()
    message, _ := parser.ParseFile("message_core.mml")
    
    // Convertir en MML-E
    emergencyProfile := profiles.NewEmergencyProfile()
    emergencyProfile.SetStatus("HIGH", "MEDICAL")
    emergencyProfile.SetPriority(2)
    
    // Migrer éléments existants
    for _, elem := range message.Body.Elements {
        emergencyProfile.AddElement(elem)
    }
    
    // Construire nouveau body
    message.Body = emergencyProfile.BuildBody()
    
    // Générer XML
    mmlXML, _ := mml.Generate(message)
    fmt.Println(mmlXML)
}
```

---

## Sécurité et Cryptographie

### Python - Calcul et Vérification Checksum

```python
import hashlib
from xml.etree import ElementTree as ET

def calculate_checksum(body_element):
    """Calcule le checksum SHA-256 du BODY"""
    # Sérialiser BODY sans CHECKSUM
    body_xml = ET.tostring(body_element, encoding='utf-8')
    
    # Retirer le checksum s'il existe
    if b'<CHECKSUM>' in body_xml:
        parts = body_xml.split(b'<CHECKSUM>')
        body_xml = parts[0]
        if b'</CHECKSUM>' in parts[1]:
            body_xml += parts[1].split(b'</CHECKSUM>')[1]
    
    # Calculer SHA-256
    sha256 = hashlib.sha256()
    sha256.update(body_xml)
    return sha256.hexdigest()

def verify_checksum(body_element, checksum_value):
    """Vérifie le checksum du BODY"""
    calculated = calculate_checksum(body_element)
    return calculated.lower() == checksum_value.lower()

# Utilisation
body = ET.fromstring("""
<BODY>
    <TEXT>Message de test</TEXT>
    <CHECKSUM>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</CHECKSUM>
</BODY>
""")

checksum_elem = body.find('CHECKSUM')
if checksum_elem is not None:
    checksum_value = checksum_elem.text
    checksum_elem.text = ""  # Retirer pour calcul
    
    if verify_checksum(body, checksum_value):
        print("✓ Checksum valide")
    else:
        print("✗ Checksum invalide")
```

### Python - Signature et Vérification Ed25519

```python
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import hashes
import base64

def sign_message(message_bytes, private_key):
    """Signe un message avec Ed25519"""
    signature_bytes = private_key.sign(message_bytes)
    return base64.b64encode(signature_bytes).decode('utf-8')

def verify_signature(message_bytes, signature_b64, public_key):
    """Vérifie une signature Ed25519"""
    try:
        signature_bytes = base64.b64decode(signature_b64)
        public_key.verify(signature_bytes, message_bytes)
        return True
    except Exception:
        return False

# Générer clés
private_key = ed25519.Ed25519PrivateKey.generate()
public_key = private_key.public_key()

# Signer message
message = b"Message a signer"
signature = sign_message(message, private_key)
print(f"Signature: {signature}")

# Vérifier signature
is_valid = verify_signature(message, signature, public_key)
print(f"Signature valide: {is_valid}")
```

### Python - Chiffrement AES-256-GCM

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os
import base64

def encrypt_data(data, key):
    """Chiffre des données avec AES-256-GCM"""
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)  # 12 bytes pour GCM
    ciphertext = aesgcm.encrypt(nonce, data.encode('utf-8'), None)
    return {
        'nonce': base64.b64encode(nonce).decode('utf-8'),
        'data': base64.b64encode(ciphertext).decode('utf-8')
    }

def decrypt_data(encrypted_data, key):
    """Déchiffre des données avec AES-256-GCM"""
    aesgcm = AESGCM(key)
    nonce = base64.b64decode(encrypted_data['nonce'])
    ciphertext = base64.b64decode(encrypted_data['data'])
    plaintext = aesgcm.decrypt(nonce, ciphertext, None)
    return plaintext.decode('utf-8')

# Générer clé (32 bytes pour AES-256)
key = os.urandom(32)

# Chiffrer
data = "Données sensibles à chiffrer"
encrypted = encrypt_data(data, key)
print(f"Nonce: {encrypted['nonce']}")
print(f"Données chiffrées: {encrypted['data']}")

# Déchiffrer
decrypted = decrypt_data(encrypted, key)
print(f"Données déchiffrées: {decrypted}")
```

### Go - Gestion Complète de Sécurité

```go
package main

import (
    "crypto/ed25519"
    "crypto/rand"
    "encoding/base64"
    "fmt"
    "github.com/mml-lang/go-mml/security"
)

func main() {
    // Générer paire de clés
    publicKey, privateKey, _ := ed25519.GenerateKey(rand.Reader)
    
    // Message à signer
    message := []byte("Message sécurisé")
    
    // Signer
    signature := ed25519.Sign(privateKey, message)
    signatureB64 := base64.StdEncoding.EncodeToString(signature)
    
    fmt.Printf("Signature: %s\n", signatureB64)
    
    // Vérifier
    isValid := ed25519.Verify(publicKey, message, signature)
    fmt.Printf("Signature valide: %v\n", isValid)
    
    // Calculer checksum SHA-256
    checksum := security.CalculateSHA256(message)
    fmt.Printf("Checksum: %s\n", checksum)
}
```

---

## Compression MMLC

### Python - Compression MML → MMLC

```python
from mml import compress_to_mmlc, decompress_from_mmlc

# Message MML standard
mml_xml = """
<MML version="1.0">
    <HEADER sender="NODE-001" recipient="NODE-002" timestamp="2025-11-15T10:00:00Z"/>
    <BODY>
        <TEXT>Message de test</TEXT>
        <GPS lat="46.9481" lon="7.4474"/>
        <COMMAND type="SYNC" level="MEDIUM"/>
    </BODY>
</MML>
"""

# Compresser
mmlc = compress_to_mmlc(mml_xml)
print("MMLC:")
print(mmlc)
print(f"\nTaille originale: {len(mml_xml)} octets")
print(f"Taille compressée: {len(mmlc)} octets")
print(f"Gain: {100 * (1 - len(mmlc)/len(mml_xml)):.1f}%")

# Décompresser
mml_decompressed = decompress_from_mmlc(mmlc)
print("\nMML décompressé:")
print(mml_decompressed)
```

### Python - Compression avec Optimisations

```python
from mml import MMLCCompressor

compressor = MMLCCompressor(
    optimize_whitespace=True,
    shorten_attributes=True,
    binary_mode=False
)

mml_xml = load_mml_file("message.mml")

# Compresser avec options
mmlc = compressor.compress(mml_xml)

# Calculer gain
original_size = len(mml_xml.encode('utf-8'))
compressed_size = len(mmlc.encode('utf-8'))
gain = 100 * (1 - compressed_size / original_size)

print(f"Compression: {original_size} → {compressed_size} octets")
print(f"Gain: {gain:.1f}%")
```

### Go - Compression Efficace

```go
package main

import (
    "fmt"
    "github.com/mml-lang/go-mml/compression"
)

func main() {
    mmlXML := `<MML version="1.0">
        <HEADER sender="A" recipient="B" timestamp="2025-11-15T10:00:00Z"/>
        <BODY>
            <TEXT>Message</TEXT>
        </BODY>
    </MML>`
    
    // Compresser
    compressor := compression.NewMMLCCompressor()
    mmlc, err := compressor.Compress(mmlXML)
    if err != nil {
        panic(err)
    }
    
    fmt.Printf("MMLC: %s\n", mmlc)
    fmt.Printf("Taille: %d → %d octets\n", len(mmlXML), len(mmlc))
    
    // Décompresser
    decompressor := compression.NewMMLCDecompressor()
    mml, err := decompressor.Decompress(mmlc)
    if err != nil {
        panic(err)
    }
    
    fmt.Printf("Décompressé: %s\n", mml)
}
```

---

## Intégration Systèmes

### Python - Intégration Radio AX.25

```python
import ax25
from mml import Message, Header, Body, Text

def send_mml_over_ax25(message, destination, source):
    """Envoie un message MML via AX.25"""
    # Générer XML MML
    mml_xml = message.to_xml()
    
    # Créer frame AX.25
    frame = ax25.Frame(
        destination=destination,
        source=source,
        data=mml_xml.encode('utf-8')
    )
    
    # Transmettre
    ax25.send(frame)
    return True

# Créer message
header = Header(sender="RADIO-001", recipient="RADIO-002", timestamp="2025-11-15T10:00:00Z")
body = Body()
body.add(Text("Message radio"))
message = Message(header=header, body=body)

# Envoyer
send_mml_over_ax25(message, "RADIO-002", "RADIO-001")
```

### Python - Intégration LoRa

```python
import lora
from mml import compress_to_mmlc

def send_mml_over_lora(message, port=1):
    """Envoie un message MML via LoRa"""
    # Compresser en MMLC pour réduire taille
    mml_xml = message.to_xml()
    mmlc = compress_to_mmlc(mml_xml)
    
    # Envoyer via LoRa
    lora.send(mmlc.encode('utf-8'), port=port)
    return True

# Utilisation
header = Header(sender="SENSOR-001", recipient="GATEWAY", timestamp="2025-11-15T10:00:00Z")
body = Body()
body.add(Text("Température: 22.5°C"))
body.add(GPS(lat=46.9481, lon=7.4474))
message = Message(header=header, body=body)

send_mml_over_lora(message)
```

### Python - Serveur DNF Simple

```python
from mml.dnf import DNFNode, Message
import threading
import time

class SimpleDNFNode(DNFNode):
    def __init__(self, node_id):
        super().__init__(node_id)
        self.routing_table = {}
        self.message_queue = []
    
    def handle_message(self, message):
        """Traite un message reçu"""
        print(f"[{self.node_id}] Message reçu de {message.header.sender}")
        print(f"  Contenu: {message.body.get_text()}")
        
        # Traitement selon type
        if message.body.has_command():
            cmd = message.body.get_command()
            if cmd.type == "PING":
                self.send_pong(message.header.sender)
        
        return "ACK"
    
    def send_pong(self, recipient):
        """Envoie réponse PONG"""
        header = Header(sender=self.node_id, recipient=recipient, timestamp=time.strftime("%Y-%m-%dT%H:%M:%SZ"))
        body = Body()
        body.add(Command(type="PONG", level="LOW"))
        message = Message(header=header, body=body)
        self.send(message)
    
    def route_message(self, message):
        """Route un message vers sa destination"""
        recipient = message.header.recipient
        
        if recipient == "ALL":
            # Broadcast
            return self.broadcast(message)
        elif recipient in self.routing_table:
            # Routage direct
            next_hop = self.routing_table[recipient]
            return self.send_to(next_hop, message)
        else:
            # Routage par défaut
            return self.broadcast(message)

# Créer et démarrer nœud
node = SimpleDNFNode("NODE-001")
node.start()
```

### Go - Client DNF Complet

```go
package main

import (
    "fmt"
    "github.com/mml-lang/go-mml"
    "github.com/mml-lang/go-mml/dnf"
    "time"
)

type MyNode struct {
    *dnf.Node
    routingTable map[string]string
}

func (n *MyNode) HandleMessage(msg mml.Message) string {
    fmt.Printf("[%s] Message de %s\n", n.ID(), msg.Header.Sender)
    
    // Traitement
    if msg.Body.HasCommand() {
        cmd := msg.Body.GetCommand()
        if cmd.Type == "PING" {
            n.SendPong(msg.Header.Sender)
        }
    }
    
    return "ACK"
}

func (n *MyNode) SendPong(recipient string) {
    header := mml.Header{
        Sender:    n.ID(),
        Recipient: recipient,
        Timestamp: time.Now().UTC().Format("2006-01-02T15:04:05Z"),
    }
    
    body := mml.Body{
        Elements: []mml.Element{
            mml.Command{Type: "PONG", Level: "LOW"},
        },
    }
    
    msg := mml.Message{
        Version: "1.0",
        Header:  header,
        Body:    body,
    }
    
    n.Send(msg)
}

func main() {
    node := &MyNode{
        Node:         dnf.NewNode("NODE-001"),
        routingTable: make(map[string]string),
    }
    
    node.Start()
    fmt.Println("Nœud DNF démarré")
}
```

---

## Tests et Validation

### Python - Tests Unitaires Complets

```python
import unittest
from mml import Parser, Validator, Message, Header, Body, Text, GPS

class TestMMLParsing(unittest.TestCase):
    def setUp(self):
        self.parser = Parser()
        self.validator = Validator()
    
    def test_valid_message(self):
        """Test parsing message valide"""
        mml_xml = """
        <MML version="1.0">
            <HEADER sender="A" recipient="B" timestamp="2025-11-15T10:00:00Z"/>
            <BODY>
                <TEXT>Test</TEXT>
            </BODY>
        </MML>
        """
        message = self.parser.parse(mml_xml)
        self.assertIsNotNone(message)
        self.assertEqual(message.header.sender, "A")
    
    def test_missing_header(self):
        """Test message sans HEADER"""
        mml_xml = """
        <MML version="1.0">
            <BODY></BODY>
        </MML>
        """
        with self.assertRaises(ParseError):
            self.parser.parse(mml_xml)
    
    def test_invalid_timestamp(self):
        """Test timestamp invalide"""
        mml_xml = """
        <MML version="1.0">
            <HEADER sender="A" recipient="B" timestamp="invalid"/>
            <BODY></BODY>
        </MML>
        """
        message = self.parser.parse(mml_xml)
        result = self.validator.validate(message)
        self.assertFalse(result.is_valid)
        self.assertIn("timestamp", str(result.errors))

class TestMMLValidation(unittest.TestCase):
    def test_checksum_validation(self):
        """Test validation checksum"""
        # Message avec checksum valide
        mml_xml = create_valid_message_with_checksum()
        message = parser.parse(mml_xml)
        result = validator.validate(message)
        self.assertTrue(result.checksum_valid)
    
    def test_signature_validation(self):
        """Test validation signature"""
        # Message avec signature valide
        mml_xml = create_signed_message()
        message = parser.parse(mml_xml)
        public_key = load_public_key("sender")
        result = validator.validate(message, public_key=public_key)
        self.assertTrue(result.signature_valid)

if __name__ == '__main__':
    unittest.main()
```

### Python - Tests d'Intégration

```python
import pytest
from mml import Message, Header, Body
from mml.profiles import EmergencyProfile

class TestEmergencyProfile:
    def test_create_emergency_message(self):
        """Test création message d'urgence"""
        emergency = EmergencyProfile()
        emergency.set_status("CRITICAL", "FIRE")
        emergency.set_priority(1)
        
        body = emergency.build_body()
        assert body.has_element("STATUS")
        assert body.has_element("PRIORITY")
    
    def test_emergency_validation(self):
        """Test validation message d'urgence"""
        emergency = EmergencyProfile()
        emergency.set_status("HIGH", "MEDICAL")
        # Oublier PRIORITY (requis en mode strict)
        
        body = emergency.build_body()
        validator = Validator(profile="emergency", strict=True)
        result = validator.validate_body(body)
        
        # Devrait échouer car PRIORITY manquant
        assert not result.is_valid

class TestCompression:
    def test_round_trip(self):
        """Test compression/décompression sans perte"""
        mml_xml = create_test_message()
        
        # Compresser
        mmlc = compress_to_mmlc(mml_xml)
        
        # Décompresser
        mml_decompressed = decompress_from_mmlc(mmlc)
        
        # Vérifier équivalence
        assert normalize_xml(mml_xml) == normalize_xml(mml_decompressed)
    
    def test_compression_gain(self):
        """Test gain de compression"""
        mml_xml = create_large_message()
        mmlc = compress_to_mmlc(mml_xml)
        
        original_size = len(mml_xml)
        compressed_size = len(mmlc)
        gain = 100 * (1 - compressed_size / original_size)
        
        assert gain > 30  # Au moins 30% de gain
```

### Python - Tests de Performance

```python
import time
import statistics
from mml import Parser

def benchmark_parsing():
    """Benchmark performance parsing"""
    parser = Parser()
    mml_xml = create_large_message()
    
    times = []
    for _ in range(100):
        start = time.time()
        message = parser.parse(mml_xml)
        elapsed = time.time() - start
        times.append(elapsed * 1000)  # en millisecondes
    
    print(f"Moyenne: {statistics.mean(times):.2f}ms")
    print(f"Médiane: {statistics.median(times):.2f}ms")
    print(f"Min: {min(times):.2f}ms")
    print(f"Max: {max(times):.2f}ms")

def benchmark_compression():
    """Benchmark performance compression"""
    mml_xml = create_large_message()
    
    times = []
    for _ in range(100):
        start = time.time()
        mmlc = compress_to_mmlc(mml_xml)
        elapsed = time.time() - start
        times.append(elapsed * 1000)
    
    print(f"Compression moyenne: {statistics.mean(times):.2f}ms")

if __name__ == '__main__':
    print("Benchmark Parsing:")
    benchmark_parsing()
    print("\nBenchmark Compression:")
    benchmark_compression()
```

---

## Exemples Avancés

### Python - Gestionnaire de Messages Complet

```python
from mml import Message, Parser, Validator
from mml.profiles import EmergencyProfile, SecureProfile
from typing import Dict, List
import queue

class MessageHandler:
    def __init__(self):
        self.parser = Parser()
        self.validator = Validator()
        self.message_queue = queue.Queue()
        self.handlers = {}
    
    def register_handler(self, message_type, handler_func):
        """Enregistre un handler pour un type de message"""
        self.handlers[message_type] = handler_func
    
    def process_message(self, mml_xml):
        """Traite un message MML"""
        # Parser
        message = self.parser.parse(mml_xml)
        
        # Valider
        result = self.validator.validate(message)
        if not result.is_valid:
            return {"status": "error", "errors": result.errors}
        
        # Déterminer type
        msg_type = self.determine_type(message)
        
        # Appeler handler approprié
        if msg_type in self.handlers:
            return self.handlers[msg_type](message)
        else:
            return {"status": "unhandled", "type": msg_type}
    
    def determine_type(self, message):
        """Détermine le type de message"""
        if message.body.has_element("STATUS"):
            return "emergency"
        elif message.body.has_element("ENCRYPTED"):
            return "secure"
        elif message.body.has_command():
            cmd = message.body.get_command()
            return f"command_{cmd.type.lower()}"
        else:
            return "standard"

# Utilisation
handler = MessageHandler()

def handle_emergency(message):
    status = message.body.get_element("STATUS")
    print(f"ALERTE: {status.type} - Niveau {status.level}")
    return {"status": "processed", "action": "alert_sent"}

def handle_command_sync(message):
    print("Synchronisation requise")
    return {"status": "processed", "action": "sync_initiated"}

handler.register_handler("emergency", handle_emergency)
handler.register_handler("command_sync", handle_command_sync)

# Traiter message
mml_xml = create_emergency_message()
result = handler.process_message(mml_xml)
```

### Python - Conversion MML ↔ JSON

```python
from mml import Message, Parser
import json

def mml_to_json(mml_xml):
    """Convertit MML en JSON"""
    parser = Parser()
    message = parser.parse(mml_xml)
    
    json_obj = {
        "mml": {
            "version": message.version,
            "header": {
                "sender": message.header.sender,
                "recipient": message.header.recipient,
                "timestamp": message.header.timestamp
            },
            "body": {}
        }
    }
    
    # Convertir éléments
    for elem in message.body.elements:
        if isinstance(elem, Text):
            json_obj["mml"]["body"]["text"] = elem.content
        elif isinstance(elem, GPS):
            json_obj["mml"]["body"]["gps"] = {
                "lat": elem.lat,
                "lon": elem.lon
            }
        # ... autres éléments
    
    return json.dumps(json_obj, indent=2)

def json_to_mml(json_str):
    """Convertit JSON en MML"""
    data = json.loads(json_str)
    mml_data = data["mml"]
    
    header = Header(
        sender=mml_data["header"]["sender"],
        recipient=mml_data["header"]["recipient"],
        timestamp=mml_data["header"]["timestamp"]
    )
    
    body = Body()
    if "text" in mml_data["body"]:
        body.add(Text(mml_data["body"]["text"]))
    if "gps" in mml_data["body"]:
        gps_data = mml_data["body"]["gps"]
        body.add(GPS(lat=gps_data["lat"], lon=gps_data["lon"]))
    
    message = Message(version=mml_data["version"], header=header, body=body)
    return message.to_xml()
```

### Python - Client DNF avec Routage Intelligent

```python
from mml.dnf import DNFNode, Message
from collections import deque

class SmartDNFNode(DNFNode):
    def __init__(self, node_id):
        super().__init__(node_id)
        self.routing_table = {}
        self.message_cache = {}  # Anti-replay
        self.hop_count = {}  # Compteur de sauts
    
    def find_route(self, destination):
        """Trouve le meilleur chemin vers destination"""
        if destination in self.routing_table:
            return self.routing_table[destination]
        
        # Recherche dans voisins
        for neighbor in self.neighbors:
            if neighbor.has_route(destination):
                return neighbor
        
        return None
    
    def route_message(self, message):
        """Route intelligent avec gestion de sauts"""
        recipient = message.header.recipient
        
        # Vérifier anti-replay
        msg_id = self.get_message_id(message)
        if msg_id in self.message_cache:
            return "DUPLICATE"
        
        self.message_cache[msg_id] = True
        
        # Limiter nombre de sauts
        hops = self.hop_count.get(msg_id, 0)
        if hops > 10:  # Max 10 sauts
            return "MAX_HOPS"
        
        self.hop_count[msg_id] = hops + 1
        
        # Routage
        if recipient == "ALL":
            return self.broadcast(message)
        else:
            route = self.find_route(recipient)
            if route:
                return self.send_to(route, message)
            else:
                return "NO_ROUTE"
```

---

## Exemples par Cas d'Usage

### Radioamateur - Message d'Alerte

```python
from mml import Message, Header, Body
from mml.profiles import EmergencyProfile

def create_radio_alert(sender, location, situation, priority=1):
    """Crée une alerte radioamateur"""
    header = Header(
        sender=sender,
        recipient="ALL",
        timestamp=datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    
    emergency = EmergencyProfile()
    emergency.set_status("CRITICAL", "ALERT")
    emergency.set_location(**location)
    emergency.set_situation(situation)
    emergency.set_priority(priority)
    
    body = emergency.build_body()
    message = Message(header=header, body=body)
    
    # Compresser pour transmission radio
    mml_xml = message.to_xml()
    mmlc = compress_to_mmlc(mml_xml)
    
    return mmlc

# Utilisation
alert = create_radio_alert(
    sender="ARES-GENEVA-01",
    location={"lat": 46.9481, "lon": 7.4474, "address": "Rue de la Gare 15"},
    situation="Incendie dans immeuble résidentiel",
    priority=1
)
```

### IoT - Message Capteur

```python
def create_sensor_message(sensor_id, sensor_type, value, location=None):
    """Crée un message depuis un capteur IoT"""
    header = Header(
        sender=f"SENSOR-{sensor_id}",
        recipient="GATEWAY",
        timestamp=datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    
    body = Body()
    body.add(Text(f"{sensor_type}: {value}"))
    
    if location:
        body.add(GPS(lat=location["lat"], lon=location["lon"]))
    
    body.add(Command(type="DATA", level="LOW"))
    body.add_checksum()
    
    message = Message(header=header, body=body)
    
    # Compresser pour LoRa/Sigfox
    mml_xml = message.to_xml()
    return compress_to_mmlc(mml_xml)

# Utilisation
temp_message = create_sensor_message(
    sensor_id="001",
    sensor_type="Temperature",
    value="22.5°C",
    location={"lat": 46.9481, "lon": 7.4474}
)
```

### Sécurité - Message Chiffré

```python
def create_secure_message(sender, recipient, content, encrypt=True, sign=True):
    """Crée un message sécurisé"""
    header = Header(
        sender=sender,
        recipient=recipient,
        timestamp=datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
    )
    
    secure = SecureProfile()
    
    if encrypt:
        secure.encrypt_content(content, algorithm="aes-256-gcm")
    else:
        secure.add_text(content)
    
    if sign:
        private_key = load_private_key(sender)
        secure.sign_message(private_key, algorithm="ed25519")
    
    secure.add_checksum()
    
    body = secure.build_body()
    message = Message(header=header, body=body)
    
    return message.to_xml()
```

---

## Exemples de Bonnes Pratiques

### Gestion d'Erreurs Robuste

```python
from mml import Parser, ValidationError, ParseError

def safe_parse_mml(mml_xml):
    """Parse MML avec gestion d'erreurs complète"""
    parser = Parser()
    
    try:
        message = parser.parse(mml_xml)
        return {"success": True, "message": message}
    
    except ParseError as e:
        return {
            "success": False,
            "error": "parse_error",
            "message": str(e),
            "line": e.line if hasattr(e, 'line') else None
        }
    
    except ValidationError as e:
        return {
            "success": False,
            "error": "validation_error",
            "message": str(e),
            "errors": e.errors
        }
    
    except Exception as e:
        return {
            "success": False,
            "error": "unknown_error",
            "message": str(e)
        }

# Utilisation
result = safe_parse_mml(mml_xml)
if result["success"]:
    process_message(result["message"])
else:
    handle_error(result)
```

### Pool de Parsers pour Performance

```python
from queue import Queue
from threading import Thread
from mml import Parser

class ParserPool:
    def __init__(self, pool_size=5):
        self.pool_size = pool_size
        self.parser_queue = Queue()
        
        # Créer pool de parsers
        for _ in range(pool_size):
            self.parser_queue.put(Parser())
    
    def parse(self, mml_xml):
        """Parse avec parser du pool"""
        parser = self.parser_queue.get()
        try:
            message = parser.parse(mml_xml)
            return message
        finally:
            self.parser_queue.put(parser)  # Remettre dans le pool

# Utilisation
pool = ParserPool(pool_size=10)

# Parsing parallèle
messages = []
for mml_xml in mml_files:
    message = pool.parse(mml_xml)
    messages.append(message)
```

---

**Retour :** [README.md](README.md) | **Table des Matières :** [TABLE_DES_MATIERES.md](TABLE_DES_MATIERES.md)

