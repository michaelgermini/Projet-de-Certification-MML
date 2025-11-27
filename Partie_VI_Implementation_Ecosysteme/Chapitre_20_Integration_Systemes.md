# Chapitre 20 : Intégration dans les Systèmes

## 20.1 Protocole DNF (Distributed Node Framework)

### Architecture DNF

**Concept :**
Le **Distributed Node Framework (DNF)** est le protocole de transport pour MML dans les réseaux distribués. Il gère le routage, la relève et la gestion des messages entre nœuds.

**Caractéristiques :**
- Routage distribué
- Relève multi-sauts
- Gestion de graphe de nœuds
- ACK/NACK automatique
- Découverte de nœuds

### Structure du Réseau DNF

```
┌─────────┐      ┌─────────┐      ┌─────────┐
│ Node A  │ ──── │ Node B  │ ──── │ Node C  │
└─────────┘      └─────────┘      └─────────┘
     │                │                │
     └────────────────┴────────────────┘
              │
         ┌─────────┐
         │ Node D  │
         └─────────┘
```

**Fonctionnement :**
1. Node A envoie message à Node C
2. Node B relaie le message
3. Node C confirme réception (ACK)
4. ACK remonte jusqu'à Node A

### Format de Message DNF

**Message MML Standard :**
```
PKT:MSG-001
T:Message de test
M:Sender|NODE-A
M:Recipient|NODE-C
M:Timestamp|2025-11-15T10:00:00Z
M:PacketID|MSG-001
M:Sequence|1
M:Total|1
P:Contenu du message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Implémentation DNF

**Python :**
```python
from mml.dnf import DNFNode, Message

class MyDNFNode(DNFNode):
    def __init__(self, node_id):
        super().__init__(node_id)
        self.routing_table = {}
    
    def route_message(self, message):
        recipient = message.metadata.get('Recipient')
        if recipient in self.routing_table:
            next_hop = self.routing_table[recipient]
            return self.send_to(next_hop, message)
        else:
            return self.broadcast(message)
```

**Exemple de Routage :**
```python
# Message à router
message_text = """
T:Message de test
M:Sender|NODE-A
M:Recipient|NODE-C
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""

# Node B route vers Node C
node_b.route_message(parse_mml(message_text))
```

## 20.2 Intégration Radioamateur

### AX.25 Packet

**Encapsulation MML dans AX.25 :**
```python
import ax25
import mml

# Créer message MML (syntaxe textuelle)
mml_message = """
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
"""

# Encapsuler dans AX.25
ax25_frame = ax25.Frame(
    destination="NODE-002",
    source="NODE-001",
    data=mml_message.encode('utf-8')
)

# Transmettre
ax25.send(ax25_frame)
```

**Caractéristiques :**
- Support 1200/9600 bauds
- Compatibilité équipements existants
- Routage automatique

### JS8Call

**Transmission MML via JS8Call :**
```python
import js8call
import mml

# Créer message MML
mml_message = """
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""

# Compresser en MMLC
mmlc = compress_to_mmlc(mml_message)
# Résultat: "1:Message de test\n3:Sender|NODE-001\n..."

# Transmettre via JS8Call
js8call.send(mmlc, frequency=7076000)
```

**Avantages :**
- Mode faible puissance
- Portée étendue
- Robustesse

### FT8

**Profil MMLC pour FT8 :**
```python
# FT8 limite : 13 caractères
# Utiliser MMLC ultra-compressé
mml_message = """
T:ALERT
M:Sender|NODE-001
M:Recipient|ALL
M:Status|HIGH
"""

mmlc_ft8 = create_ft8_mmlc(mml_message)
# Format ultra-compact pour FT8
ft8.send(mmlc_ft8)
```

**Optimisations :**
- Messages très courts
- Encodage optimisé
- Redondance minimale

### VARA / Olivia

**Modes Numériques Robustes :**
```python
# Créer message MML
mml_message = """
T:Message robuste
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
"""

# VARA : mode robuste HF
vara.send(mml_message)

# Olivia : mode très robuste
olivia.send(mml_message)
```

**Avantages :**
- Très robuste au bruit
- Support messages longs
- Performance excellente

## 20.3 Intégration IoT

### LoRa

**Messages MMLC sur LoRaWAN :**
```python
import lora
import mml

# Créer message MML
mml_message = """
T:Données capteur
M:Sender|SENSOR-001
M:Recipient|GATEWAY
M:Timestamp|2025-11-15T10:00:00Z
M:Temperature|22.5
M:Humidity|65
"""

# Compresser en MMLC
mmlc = compress_to_mmlc(mml_message)
# Résultat: "1:Donnees capteur\n3:Sender|SENSOR-001\n..."

# Transmettre via LoRa
lora.send(mmlc, port=1)
```

**Optimisations :**
- Réduction consommation énergétique
- Transmission plus rapide
- Moins de collisions

### Sigfox

**Messages Courts MMLC :**
```python
# Créer message MML minimal
mml_message = """
T:ALERT
M:Sender|SENSOR-001
M:Status|HIGH
M:Value|25
"""

# Sigfox limite : 12 octets par message
# Utiliser MMLC ultra-compact
sigfox_message = create_sigfox_mmlc(mml_message)
sigfox.send(sigfox_message)
```

**Contraintes :**
- Messages très courts
- Optimisation maximale
- Fragmentation si nécessaire

### NB-IoT

**Support MML Standard :**
```python
# Créer message MML complet
mml_message = """
T:Données complètes
M:Sender|SENSOR-001
M:Recipient|GATEWAY
M:Timestamp|2025-11-15T10:00:00Z
H:Mesures
M:Temperature|22.5
M:Humidity|65
M:Pressure|1013.25
P:Données environnementales complètes
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""

# NB-IoT : support messages plus longs
nbiot.send(mml_message)
```

**Avantages :**
- Support messages complets
- Intégration réseaux cellulaires
- Couverture étendue

## 20.4 Intégration Réseaux Maillés

### Mesh Networks

**Architecture :**
```python
from mml.mesh import MeshNode

class MeshMMLNode(MeshNode):
    def __init__(self, node_id):
        super().__init__(node_id)
        self.mesh_protocol = "BATMAN-ADV"
    
    def route_mml(self, message):
        # Message MML en syntaxe textuelle
        mml_text = """
T:Message maillé
M:Sender|NODE-001
M:Recipient|NODE-003
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""
        # Routage dans réseau maillé
        return self.mesh_route(mml_text)
```

**Avantages :**
- Communications résilientes
- Routage dynamique
- Auto-configuration

## 20.5 Intégration Satellite

### Transmission Satellite

**Architecture :**
```python
from mml.satellite import SatelliteGateway

gateway = SatelliteGateway(
    satellite="IRIDIUM",
    frequency=1626000000
)

# Créer message MML
mml_message = """
T:Message satellite
M:Sender|GROUND-001
M:Recipient|GROUND-STATION-01
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
P:Données critiques
ENCRYPT:AES256-GCM:SAT-KEY-001
[données chiffrées en Base64]
SIGN:ED25519:CLÉ:SIGNATURE
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""

# Transmettre message MML
gateway.send(mml_message, destination="GROUND-STATION-01")
```

**Caractéristiques :**
- Communications longue distance
- Couverture globale
- Latence variable
- Sécurité renforcée (MML-S)

## Conclusion du Chapitre

L'intégration du MML dans différents systèmes (radioamateur, IoT, réseaux maillés, satellite) démontre sa polyvalence et son adaptabilité. Le protocole DNF facilite le routage distribué, tandis que MMLC optimise la transmission sur canaux contraints. Tous les exemples utilisent la syntaxe textuelle MML conforme aux spécifications officielles.

---

**Prochain Chapitre :** [Chapitre 21 : MML-Schema](./Chapitre_21_MML_Schema.md)
