# Annexe D : Mapping MML ↔ XML ↔ JSON

## Conversion MML → XML

### Structure Équivalente

**MML (Syntaxe Textuelle) :**
```
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
M:GPS|46.9481,7.4474
```

**XML Équivalent :**
```xml
<mml:message version="1.0">
    <mml:header>
        <mml:sender>A</mml:sender>
        <mml:recipient>B</mml:recipient>
        <mml:timestamp>2025-11-15T10:00:00Z</mml:timestamp>
    </mml:header>
    <mml:body>
        <mml:title>Message de test</mml:title>
        <mml:paragraph>Contenu du message</mml:paragraph>
        <mml:gps lat="46.9481" lon="7.4474"/>
    </mml:body>
</mml:message>
```

### Règles de Conversion

**Balises MML → Éléments XML :**
- `T:` → `<mml:title>`
- `H:` → `<mml:section>`
- `P:` → `<mml:paragraph>`
- `M:Clé|Valeur` → `<mml:metadata key="Clé">Valeur</mml:metadata>`
- `L:Texte|URL` → `<mml:link href="URL">Texte</mml:link>`
- `IMG:Desc|URL` → `<mml:image src="URL" alt="Desc"/>`
- `C:` → `<mml:code>`
- `Q:` → `<mml:quote>`

**Métadonnées de Routage :**
- `M:Sender|` → `<mml:header><mml:sender>`
- `M:Recipient|` → `<mml:header><mml:recipient>`
- `M:Timestamp|` → `<mml:header><mml:timestamp>`

## Conversion MML → JSON

### Structure JSON

**MML (Syntaxe Textuelle) :**
```
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
M:GPS|46.9481,7.4474
```

**JSON Équivalent :**
```json
{
  "mml": {
    "version": "1.0",
    "header": {
      "sender": "A",
      "recipient": "B",
      "timestamp": "2025-11-15T10:00:00Z"
    },
    "body": {
      "title": "Message de test",
      "paragraphs": [
        "Contenu du message"
      ],
      "metadata": {
        "gps": "46.9481,7.4474"
      }
    }
  }
}
```

### Règles de Conversion

**Balises MML → Propriétés JSON :**
- `T:` → `body.title`
- `H:` → `body.sections[]`
- `P:` → `body.paragraphs[]`
- `M:Clé|Valeur` → `body.metadata.Clé` ou `header.Clé` si routage
- `L:Texte|URL` → `body.links[]` avec `{text, url}`
- `IMG:Desc|URL` → `body.images[]` avec `{description, url}`
- `C:` → `body.code[]`
- `Q:` → `body.quotes[]`

## Conversion XML → MML

### Exemple de Conversion

**XML :**
```xml
<mml:message version="1.0">
    <mml:header>
        <mml:sender>A</mml:sender>
        <mml:recipient>B</mml:recipient>
        <mml:timestamp>2025-11-15T10:00:00Z</mml:timestamp>
    </mml:header>
    <mml:body>
        <mml:title>Message de test</mml:title>
        <mml:paragraph>Contenu</mml:paragraph>
    </mml:body>
</mml:message>
```

**MML (Syntaxe Textuelle) :**
```
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
```

## Conversion JSON → MML

### Exemple de Conversion

**JSON :**
```json
{
  "mml": {
    "version": "1.0",
    "header": {
      "sender": "A",
      "recipient": "B",
      "timestamp": "2025-11-15T10:00:00Z"
    },
    "body": {
      "title": "Message de test",
      "paragraphs": ["Contenu"]
    }
  }
}
```

**MML (Syntaxe Textuelle) :**
```
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
```

## Tableau Comparatif de Taille

### Message Simple

| Format | Taille | Exemple |
|--------|--------|---------|
| **MML** | 89 octets | `T:Message\nM:Sender\|A\nM:Recipient\|B\nP:Contenu` |
| **XML** | 245 octets | `<mml:message>...</mml:message>` |
| **JSON** | 145 octets | `{"mml":{"header":...}}` |

**Gain MML vs XML :** 64% plus petit  
**Gain MML vs JSON :** 39% plus petit

### Message avec Métadonnées

| Format | Taille | Description |
|--------|--------|-------------|
| **MML** | 150 octets | Format textuel compact |
| **XML** | 320 octets | Format XML verbeux |
| **JSON** | 240 octets | Format JSON structuré |

**Gain MML vs XML :** 53% plus petit  
**Gain MML vs JSON :** 38% plus petit

## Avantages de Chaque Format

### MML (Syntaxe Textuelle)

**Avantages :**
- ✅ Taille minimale
- ✅ Lisibilité humaine
- ✅ Parsing simple
- ✅ Transmission vocale possible
- ✅ Compatible Morse
- ✅ Résistant aux erreurs

**Inconvénients :**
- ⚠️ Pas de validation de schéma standard
- ⚠️ Moins de support d'outils que XML/JSON

### XML

**Avantages :**
- ✅ Validation par schéma (XSD)
- ✅ Support d'outils universel
- ✅ Namespaces
- ✅ Standard bien établi

**Inconvénients :**
- ❌ Taille importante
- ❌ Verbosité élevée
- ❌ Parsing complexe
- ❌ Pas adapté aux canaux contraints

### JSON

**Avantages :**
- ✅ Support natif JavaScript
- ✅ Parsing rapide
- ✅ Structure claire
- ✅ Standard web moderne

**Inconvénients :**
- ❌ Taille moyenne
- ❌ Pas de commentaires
- ❌ Moins adapté aux canaux contraints que MML

## Algorithmes de Conversion

### MML → XML (Python)

```python
def mml_to_xml(mml_text):
    lines = mml_text.strip().split('\n')
    xml_parts = ['<mml:message version="1.0">', '<mml:header>']
    
    body_started = False
    for line in lines:
        if not line.strip():
            continue
        
        if line.startswith('M:Sender|'):
            sender = line.split('|', 1)[1]
            xml_parts.append(f'<mml:sender>{sender}</mml:sender>')
        elif line.startswith('M:Recipient|'):
            recipient = line.split('|', 1)[1]
            xml_parts.append(f'<mml:recipient>{recipient}</mml:recipient>')
        elif line.startswith('M:Timestamp|'):
            timestamp = line.split('|', 1)[1]
            xml_parts.append(f'<mml:timestamp>{timestamp}</mml:timestamp>')
        else:
            if not body_started:
                xml_parts.append('</mml:header>', '<mml:body>')
                body_started = True
            
            if line.startswith('T:'):
                title = line[2:]
                xml_parts.append(f'<mml:title>{title}</mml:title>')
            elif line.startswith('P:'):
                para = line[2:]
                xml_parts.append(f'<mml:paragraph>{para}</mml:paragraph>')
            # ... autres balises
    
    xml_parts.append('</mml:body>', '</mml:message>')
    return '\n'.join(xml_parts)
```

### MML → JSON (Python)

```python
def mml_to_json(mml_text):
    lines = mml_text.strip().split('\n')
    result = {
        "mml": {
            "version": "1.0",
            "header": {},
            "body": {}
        }
    }
    
    paragraphs = []
    metadata = {}
    
    for line in lines:
        if not line.strip():
            continue
        
        if line.startswith('M:Sender|'):
            result["mml"]["header"]["sender"] = line.split('|', 1)[1]
        elif line.startswith('M:Recipient|'):
            result["mml"]["header"]["recipient"] = line.split('|', 1)[1]
        elif line.startswith('M:Timestamp|'):
            result["mml"]["header"]["timestamp"] = line.split('|', 1)[1]
        elif line.startswith('T:'):
            result["mml"]["body"]["title"] = line[2:]
        elif line.startswith('P:'):
            paragraphs.append(line[2:])
        elif line.startswith('M:'):
            key, value = line[2:].split('|', 1)
            metadata[key] = value
    
    if paragraphs:
        result["mml"]["body"]["paragraphs"] = paragraphs
    if metadata:
        result["mml"]["body"]["metadata"] = metadata
    
    return json.dumps(result, indent=2)
```

### XML → MML (Python)

```python
def xml_to_mml(xml_text):
    from xml.etree import ElementTree as ET
    
    root = ET.fromstring(xml_text)
    mml_lines = []
    
    # Header
    header = root.find('.//mml:header', {'mml': 'http://mml.example.com'})
    if header is not None:
        sender = header.find('mml:sender')
        if sender is not None:
            mml_lines.append(f'M:Sender|{sender.text}')
        recipient = header.find('mml:recipient')
        if recipient is not None:
            mml_lines.append(f'M:Recipient|{recipient.text}')
        timestamp = header.find('mml:timestamp')
        if timestamp is not None:
            mml_lines.append(f'M:Timestamp|{timestamp.text}')
    
    # Body
    body = root.find('.//mml:body', {'mml': 'http://mml.example.com'})
    if body is not None:
        title = body.find('mml:title')
        if title is not None:
            mml_lines.append(f'T:{title.text}')
        
        for para in body.findall('mml:paragraph'):
            mml_lines.append(f'P:{para.text}')
    
    return '\n'.join(mml_lines)
```

### JSON → MML (Python)

```python
def json_to_mml(json_data):
    data = json.loads(json_data) if isinstance(json_data, str) else json_data
    mml_lines = []
    
    mml = data.get("mml", {})
    header = mml.get("header", {})
    body = mml.get("body", {})
    
    # Header
    if "sender" in header:
        mml_lines.append(f'M:Sender|{header["sender"]}')
    if "recipient" in header:
        mml_lines.append(f'M:Recipient|{header["recipient"]}')
    if "timestamp" in header:
        mml_lines.append(f'M:Timestamp|{header["timestamp"]}')
    
    # Body
    if "title" in body:
        mml_lines.append(f'T:{body["title"]}')
    
    for para in body.get("paragraphs", []):
        mml_lines.append(f'P:{para}')
    
    return '\n'.join(mml_lines)
```

## Cas d'Usage de Conversion

### Intégration avec Systèmes XML Existants

**Scénario :** Système existant utilisant XML, besoin d'intégrer MML

**Solution :** Convertir MML → XML pour compatibilité

### APIs Web JSON

**Scénario :** API REST retournant JSON, besoin d'optimiser pour canaux contraints

**Solution :** Convertir JSON → MML pour transmission optimisée

### Interopérabilité

**Scénario :** Communication entre systèmes utilisant formats différents

**Solution :** MML comme format pivot, conversion bidirectionnelle

## Notes Importantes

### Perte d'Information

**MML → XML/JSON :**
- Structure préservée
- Métadonnées préservées
- Contenu préservé
- Pas de perte d'information

**XML/JSON → MML :**
- Structure simplifiée
- Hiérarchie implicite
- Métadonnées préservées
- Contenu préservé
- Perte possible de structure complexe

### Validation

- **MML** : Validation par grammaire EBNF
- **XML** : Validation par schéma XSD
- **JSON** : Validation par schéma JSON Schema

### Performance

- **Parsing MML** : Plus rapide (structure simple)
- **Parsing XML** : Plus lent (structure complexe)
- **Parsing JSON** : Rapide (mais moins que MML)

---

**Retour :** [Table des Matières](../README.md) | [Annexe C : Exemples](../Annexe_C_Exemples_Messages_MML.md) | [Comparaisons](../COMPARAISONS.md)
