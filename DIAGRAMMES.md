# Diagrammes Visuels - Architecture et Processus MML

## Architecture MML

### Structure d'un Message MML

```mermaid
graph TD
    A[Message MML] --> B[Élément Racine MML]
    B --> C[HEADER Métadonnées]
    B --> D[BODY Contenu]
    
    C --> C1[sender]
    C --> C2[recipient]
    C --> C3[timestamp]
    
    D --> D1[TEXT]
    D --> D2[COMMAND]
    D --> D3[GPS]
    D --> D4[FILE]
    D --> D5[CHECKSUM]
    D --> D6[SIGNATURE]
    
    style A fill:#e1f5ff
    style B fill:#b3e5fc
    style C fill:#81d4fa
    style D fill:#81d4fa
```

### Architecture de Sécurité MML

```mermaid
graph LR
    A[Message MML] --> B{Validation}
    B -->|Structure OK| C{Intégrité}
    B -->|Structure KO| E[Rejet]
    
    C -->|CHECKSUM OK| D{Authenticité}
    C -->|CHECKSUM KO| E
    
    D -->|SIGNATURE OK| F{Confidentialité}
    D -->|SIGNATURE KO| G[Rejet Optionnel]
    
    F -->|Chiffré| H[Déchiffrement]
    F -->|Non chiffré| I[Traitement]
    H --> I
    
    I --> J[Message Traité]
    
    style E fill:#ffcdd2
    style G fill:#fff9c4
    style J fill:#c8e6c9
```

## Processus de Certification

### Processus IETF RFC

```mermaid
flowchart TD
    A[Développement Spécification] --> B[Préparation Draft]
    B --> C[Validation xml2rfc]
    C --> D{Soumission Datatracker}
    D --> E[Publication Internet-Draft]
    E --> F[Révision par Pairs]
    F --> G{Commentaires?}
    G -->|Oui| H[Révisions -01, -02, etc.]
    H --> F
    G -->|Non| I[Last Call]
    I --> J[Approbation IESG]
    J --> K[Publication RFC]
    
    style K fill:#c8e6c9
    style E fill:#fff9c4
```

### Processus de Certification Multi-Organismes

```mermaid
graph TB
    A[Spécification MML] --> B[IETF Internet-Draft]
    A --> C[ISO/IEC Proposition]
    A --> D[ITU Soumission]
    A --> E[NIST/FIPS Tests]
    
    B --> B1[RFC Publication]
    C --> C1[Norme ISO/IEC]
    D --> D1[Recommandation ITU]
    E --> E1[Certification FIPS]
    
    B1 --> F[Standard Reconnu]
    C1 --> F
    D1 --> F
    E1 --> F
    
    style F fill:#c8e6c9
    style A fill:#e1f5ff
```

## Flux de Validation

### Processus de Validation MML

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant V as Validateur
    participant P as Parser
    participant C as Checker
    
    U->>V: message.mml
    V->>P: Parse XML
    P->>P: Vérifier Structure
    P-->>V: Structure OK/KO
    
    alt Structure OK
        V->>C: Valider Attributs
        C->>C: Vérifier sender, recipient, timestamp
        C-->>V: Attributs OK/KO
        
        alt Attributs OK
            V->>C: Valider Checksum
            C->>C: Calculer SHA-256
            C-->>V: Checksum OK/KO
            
            alt Checksum OK
                V->>C: Valider Signature (si présente)
                C->>C: Vérifier signature
                C-->>V: Signature OK/KO
                V-->>U: Message Valide
            else Checksum KO
                V-->>U: Erreur: Checksum invalide
            end
        else Attributs KO
            V-->>U: Erreur: Attributs manquants/invalides
        end
    else Structure KO
        V-->>U: Erreur: Structure invalide
    end
```

## Architecture Réseau DNF

### Routage Distribué

```mermaid
graph TB
    A[Node A] -->|Message pour Node D| B[Node B]
    B -->|Relaye| C[Node C]
    C -->|Relaye| D[Node D]
    
    D -->|ACK| C
    C -->|ACK| B
    B -->|ACK| A
    
    E[Node E] -.->|Découverte| B
    F[Node F] -.->|Découverte| C
    
    style A fill:#e3f2fd
    style D fill:#c8e6c9
    style B fill:#fff9c4
    style C fill:#fff9c4
```

## Processus de Compression MMLC

### Conversion MML → MMLC

```mermaid
flowchart LR
    A[MML Standard] --> B[Parser]
    B --> C[Extraction Éléments]
    C --> D[Table de Compression]
    D --> E[Remplacement Balises]
    E --> F[Format Compact]
    F --> G[MMLC]
    
    H[MMLC] --> I[Parser MMLC]
    I --> J[Table de Décompression]
    J --> K[Reconstruction]
    K --> L[MML Standard]
    
    style A fill:#e1f5ff
    style G fill:#c8e6c9
    style H fill:#fff9c4
    style L fill:#e1f5ff
```

## Architecture Sécurité MML-S

### Processus de Signature et Chiffrement

```mermaid
sequenceDiagram
    participant S as Sender
    participant E as Encryption
    participant Sig as Signature
    participant N as Network
    participant D as Decryption
    participant R as Receiver
    
    S->>E: Message + Clé
    E->>E: Chiffrer AES-256-GCM
    E->>Sig: Message Chiffré
    Sig->>Sig: Signer Ed25519
    Sig->>N: Message Sécurisé
    
    N->>D: Message Sécurisé
    D->>Sig: Vérifier Signature
    Sig-->>D: Signature Valide
    D->>D: Déchiffrer AES-256-GCM
    D->>R: Message Déchiffré
```

## Architecture IoT avec MML

### Flux de Données Capteur → Cloud

```mermaid
graph TB
    A[Capteur IoT] -->|MMLC| B[Gateway LoRa]
    B -->|MML Standard| C[Réseau LPWAN]
    C -->|MML Standard| D[Gateway Cloud]
    D -->|MML Standard| E[Plateforme Cloud]
    
    E --> F[Base de Données]
    E --> G[Analytics]
    E --> H[Alertes]
    
    style A fill:#e3f2fd
    style E fill:#c8e6c9
```

## Processus de Certification ISO

### Étapes de Normalisation ISO

```mermaid
flowchart TD
    A[Proposition Nouveau Travail] --> B{Vote Comité}
    B -->|Approuvé| C[Création Groupe Travail]
    B -->|Rejeté| Z[Fin]
    
    C --> D[Développement Projet Norme]
    D --> E[Révisions Successives]
    E --> F[Enquête Publique DIS]
    F --> G{Commentaires?}
    
    G -->|Oui| H[Révision selon Commentaires]
    H --> E
    G -->|Non| I[Vote Final]
    
    I --> J{Approuvé?}
    J -->|Oui| K[Publication Norme ISO/IEC]
    J -->|Non| Z
    
    style K fill:#c8e6c9
    style A fill:#e1f5ff
```

## Architecture Radioamateur

### Réseau ARES avec MML-E

```mermaid
graph TB
    A[Station ARES Locale] -->|MML-E| B[Répéteur VHF]
    B -->|MML-E| C[Station Base]
    C -->|MML-E| D[Centre Coordination]
    
    E[Station HF] -->|MMLC| F[Réseau HF]
    F -->|MMLC| C
    
    D --> G[Services Secours]
    D --> H[Pompiers]
    D --> I[Ambulances]
    
    style D fill:#c8e6c9
    style A fill:#e3f2fd
    style E fill:#e3f2fd
```

## Comparaison Formats

### Taille Relative des Messages

```mermaid
pie title Comparaison Taille Messages (octets)
    "MMLC" : 100
    "MML" : 250
    "JSON" : 300
    "XML" : 400
```

### Performance Parsing

```mermaid
graph LR
    A[MML] -->|Rapide| B[Parsing]
    C[JSON] -->|Moyen| B
    D[XML] -->|Lent| B
    
    style A fill:#c8e6c9
    style C fill:#fff9c4
    style D fill:#ffcdd2
```

---

**Retour :** [README.md](README.md) | **Table des Matières :** [TABLE_DES_MATIERES.md](TABLE_DES_MATIERES.md)

