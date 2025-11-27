# Tutoriel 5 : Intégration MML dans une Application

## Objectif

Apprendre à intégrer MML dans une application réelle (Python, JavaScript, etc.).

## Prérequis

- Avoir complété les tutoriels précédents
- Connaissances de base en programmation

## Étape 1 : Parser MML en Python

### Parser Simple

```python
def parse_mml(mml_text):
    """Parse un message MML"""
    message = {
        'title': None,
        'metadata': {},
        'sections': [],
        'paragraphs': []
    }
    
    lines = mml_text.strip().split('\n')
    current_section = None
    
    for line in lines:
        if not line.strip():
            continue
        
        if line.startswith('T:'):
            message['title'] = line[2:].strip()
        elif line.startswith('M:'):
            if '|' in line:
                key, value = line[2:].split('|', 1)
                message['metadata'][key.strip()] = value.strip()
        elif line.startswith('H:'):
            current_section = line[2:].strip()
            message['sections'].append({
                'title': current_section,
                'content': []
            })
        elif line.startswith('P:'):
            content = line[2:].strip()
            if current_section:
                message['sections'][-1]['content'].append(content)
            else:
                message['paragraphs'].append(content)
    
    return message

# Utilisation
mml = """T:Mon Message
M:Sender|NODE-001
M:Recipient|NODE-002
P:Contenu
"""

parsed = parse_mml(mml)
print(parsed)
```

## Étape 2 : Créer un Message MML

```python
def create_mml(title, sender, recipient, content, metadata=None):
    """Crée un message MML"""
    from datetime import datetime
    
    lines = []
    lines.append(f"T:{title}")
    lines.append(f"M:Sender|{sender}")
    lines.append(f"M:Recipient|{recipient}")
    lines.append(f"M:Timestamp|{datetime.utcnow().isoformat()}Z")
    
    if metadata:
        for key, value in metadata.items():
            lines.append(f"M:{key}|{value}")
    
    if isinstance(content, list):
        for item in content:
            if item.startswith('H:'):
                lines.append(item)
            else:
                lines.append(f"P:{item}")
    else:
        lines.append(f"P:{content}")
    
    return '\n'.join(lines)

# Utilisation
message = create_mml(
    title="Test Message",
    sender="NODE-001",
    recipient="NODE-002",
    content=["Premier paragraphe", "Deuxième paragraphe"],
    metadata={"Priority": "HIGH", "Category": "TEST"}
)
print(message)
```

## Étape 3 : Validation MML

```python
def validate_mml(mml_text):
    """Valide un message MML"""
    errors = []
    lines = mml_text.strip().split('\n')
    
    required = {'T:', 'M:Sender|', 'M:Recipient|', 'M:Timestamp|'}
    found = set()
    
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        
        # Vérifier les éléments requis
        if line.startswith('T:'):
            found.add('T:')
        elif line.startswith('M:Sender|'):
            found.add('M:Sender|')
        elif line.startswith('M:Recipient|'):
            found.add('M:Recipient|')
        elif line.startswith('M:Timestamp|'):
            timestamp = line.split('|', 1)[1]
            if not validate_timestamp(timestamp):
                errors.append(f"Ligne {i}: Timestamp invalide")
            found.add('M:Timestamp|')
        
        # Vérifier le format des métadonnées
        if line.startswith('M:') and '|' not in line:
            errors.append(f"Ligne {i}: Métadonnée sans séparateur |")
    
    missing = required - found
    if missing:
        errors.append(f"Éléments manquants: {missing}")
    
    return len(errors) == 0, errors

def validate_timestamp(timestamp):
    """Valide le format ISO8601"""
    import re
    pattern = r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z'
    return bool(re.match(pattern, timestamp))
```

## Étape 4 : Intégration dans une API REST

### Flask (Python)

```python
from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/api/mml/send', methods=['POST'])
def send_mml():
    data = request.json
    
    # Créer le message MML
    mml = create_mml(
        title=data['title'],
        sender=data['sender'],
        recipient=data['recipient'],
        content=data.get('content', ''),
        metadata=data.get('metadata', {})
    )
    
    # Valider
    is_valid, errors = validate_mml(mml)
    if not is_valid:
        return jsonify({'error': errors}), 400
    
    # Traiter le message (ex: sauvegarder, envoyer)
    # ...
    
    return jsonify({'mml': mml, 'status': 'sent'}), 200

@app.route('/api/mml/parse', methods=['POST'])
def parse_mml_endpoint():
    mml_text = request.json.get('mml', '')
    parsed = parse_mml(mml_text)
    return jsonify(parsed), 200
```

## Étape 5 : Intégration JavaScript/Node.js

```javascript
// Parser MML
function parseMML(mmlText) {
    const message = {
        title: null,
        metadata: {},
        sections: [],
        paragraphs: []
    };
    
    const lines = mmlText.trim().split('\n');
    let currentSection = null;
    
    lines.forEach(line => {
        if (!line.trim()) return;
        
        if (line.startsWith('T:')) {
            message.title = line.substring(2).trim();
        } else if (line.startsWith('M:')) {
            const [key, value] = line.substring(2).split('|');
            message.metadata[key.trim()] = value.trim();
        } else if (line.startsWith('H:')) {
            currentSection = line.substring(2).trim();
            message.sections.push({
                title: currentSection,
                content: []
            });
        } else if (line.startsWith('P:')) {
            const content = line.substring(2).trim();
            if (currentSection) {
                message.sections[message.sections.length - 1].content.push(content);
            } else {
                message.paragraphs.push(content);
            }
        }
    });
    
    return message;
}

// Créer un message MML
function createMML(title, sender, recipient, content, metadata = {}) {
    const lines = [];
    lines.push(`T:${title}`);
    lines.push(`M:Sender|${sender}`);
    lines.push(`M:Recipient|${recipient}`);
    lines.push(`M:Timestamp|${new Date().toISOString()}`);
    
    Object.entries(metadata).forEach(([key, value]) => {
        lines.push(`M:${key}|${value}`);
    });
    
    if (Array.isArray(content)) {
        content.forEach(item => {
            if (item.startsWith('H:')) {
                lines.push(item);
            } else {
                lines.push(`P:${item}`);
            }
        });
    } else {
        lines.push(`P:${content}`);
    }
    
    return lines.join('\n');
}
```

## Étape 6 : Intégration avec Base de Données

### Sauvegarder un Message MML

```python
import sqlite3

def save_mml_to_db(mml_text, db_path='messages.db'):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Parser le message
    parsed = parse_mml(mml_text)
    
    # Insérer dans la base de données
    cursor.execute('''
        INSERT INTO messages (title, sender, recipient, timestamp, content, raw_mml)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        parsed['title'],
        parsed['metadata'].get('Sender'),
        parsed['metadata'].get('Recipient'),
        parsed['metadata'].get('Timestamp'),
        '\n'.join(parsed['paragraphs']),
        mml_text
    ))
    
    conn.commit()
    conn.close()
```

## Exercices Pratiques

### Exercice 1 : Parser Simple
Créez un parser MML dans votre langage préféré.

### Exercice 2 : API REST
Créez une API REST pour envoyer et recevoir des messages MML.

### Exercice 3 : Application Complète
Créez une application complète avec interface utilisateur pour créer et envoyer des messages MML.

## Ressources

- [Bibliothèques MML](../Partie_VI_Implementation_Ecosysteme/Chapitre_19_Bibliotheques_Implementations.md)
- [Intégration Systèmes](../Partie_VI_Implementation_Ecosysteme/Chapitre_20_Integration_Systemes.md)
- [Guide des Bonnes Pratiques](../BONNES_PRATIQUES.md)

---

**Retour :** [README.md](../README.md)

