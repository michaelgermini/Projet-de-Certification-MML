# Chapitre 17 : Suite de Tests de Conformité

## 17.1 Tests Structurels

### Tests de Base

**Test 1 : Document avec Métadonnées Valides**
```python
def test_valid_mml_structure():
    mml = """
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message
"""
    result = validate(mml)
    assert result.is_valid()
    assert result.has_routing_metadata()
```

**Test 2 : Document sans Métadonnées de Routage**
```python
def test_missing_routing_metadata():
    mml = """
P:Message sans métadonnées
"""
    result = validate(mml)
    assert result.is_valid()  # Valide mais avertissement
    assert result.warnings  # Avertissements présents
    assert "Missing M:Sender|" in result.warnings
```

**Test 3 : Format de Ligne Invalide**
```python
def test_invalid_line_format():
    mml = """
T:Message
INVALID_FORMAT
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid line format" in result.errors
```

**Test 4 : Métadonnée Format Incorrect**
```python
def test_invalid_metadata_format():
    mml = """
T:Message
M:Sender|A
M:InvalidFormat
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid metadata format" in result.errors
```

**Test 5 : Balise Inconnue**
```python
def test_unknown_tag():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
UNKNOWN:Contenu
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Unknown tag: UNKNOWN" in result.errors
```

## 17.2 Tests de Métadonnées Obligatoires

### Tests Métadonnées de Routage

**Test 1 : `M:Sender|` Manquant**
```python
def test_missing_sender():
    mml = """
T:Message
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""
    result = validate(mml)
    assert result.is_valid()  # Valide mais avertissement
    assert "Missing M:Sender|" in result.warnings
```

**Test 2 : `M:Recipient|` Manquant**
```python
def test_missing_recipient():
    mml = """
T:Message
M:Sender|A
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""
    result = validate(mml)
    assert result.is_valid()  # Valide mais avertissement
    assert "Missing M:Recipient|" in result.warnings
```

**Test 3 : `M:Timestamp|` Manquant**
```python
def test_missing_timestamp():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
P:Contenu
"""
    result = validate(mml)
    assert result.is_valid()  # Valide mais avertissement
    assert "Missing M:Timestamp|" in result.warnings
```

**Test 4 : `M:Timestamp|` Invalide**
```python
def test_invalid_timestamp():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|invalid-date
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid timestamp format" in result.errors
```

**Test 5 : `M:Timestamp|` Format Correct**
```python
def test_valid_timestamp():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""
    result = validate(mml)
    assert result.is_valid()
    assert result.timestamp_valid()
```

## 17.3 Tests de Profils

### Tests MML-E

**Test 1 : Message avec Métadonnées MML-E Valides**
```python
def test_mml_e_metadata():
    mml = """
T:ALERTE
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:Status|HIGH
M:Type|FIRE
M:Priority|1
P:Incendie
"""
    result = validate(mml, profile="emergency")
    assert result.is_valid()
    assert result.has_status_metadata()
    assert result.has_type_metadata()
```

**Test 2 : Message MML-E Incomplet**
```python
def test_mml_e_incomplete():
    mml = """
T:ALERTE
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:Status|HIGH
M:Type|FIRE
# M:Priority| manquant pour profil complet
P:Incendie
"""
    result = validate(mml, profile="emergency", strict=True)
    # Selon règles strictes, peut être valide ou non
```

**Test 3 : Métadonnée MML-E dans MML-C**
```python
def test_mml_e_in_core():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:Status|HIGH
P:Contenu
"""
    result = validate(mml, profile="core", strict=True)
    assert not result.is_valid()
    assert "MML-E metadata not allowed in MML-C" in result.errors
```

### Tests MML-S

**Test 1 : Message avec `SIGN:` Valide**
```python
def test_mml_s_signature():
    mml = """
T:Message sécurisé
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|KEY-001
P:Message sécurisé
SIGN:ED25519:MEUCIQ...:MEUCIQ...
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml, profile="secure")
    assert result.is_valid()
    assert result.has_signature()
```

**Test 2 : Signature Invalide**
```python
def test_invalid_signature():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
SIGN:ED25519:INVALID_SIGNATURE
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml, verify_signature=True)
    assert not result.signature_valid()
```

**Test 3 : Message MML-S sans Signature**
```python
def test_mml_s_without_signature():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml, profile="secure", strict=True)
    assert not result.is_valid()
    assert "SIGN: required for MML-S" in result.errors
```

## 17.4 Tests de Compression (MMLC)

### Tests MMLC

**Test 1 : Compression MML → MMLC**
```python
def test_compress_mml_to_mmlc():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
"""
    mmlc = compress(mml)
    assert mmlc.startswith("1:")  # T: devient 1:
    assert "3:Sender|A" in mmlc  # M: devient 3:
    assert "4:Message" in mmlc  # P: devient 4:
```

**Test 2 : Décompression MMLC → MML**
```python
def test_decompress_mmlc_to_mml():
    mmlc = """
1:Message
3:Sender|A
3:Recipient|B
3:Timestamp|2025-11-15T10:00Z
4:Message
"""
    mml = decompress(mmlc)
    assert "T:Message" in mml
    assert "M:Sender|A" in mml
    assert "M:Recipient|B" in mml
    assert "P:Message" in mml
```

**Test 3 : Round-trip sans Perte**
```python
def test_round_trip():
    mml_original = """
T:Message de test
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message de test
M:GPS|46.9481,7.4474
"""
    mmlc = compress(mml_original)
    mml_decompressed = decompress(mmlc)
    assert normalize(mml_original) == normalize(mml_decompressed)
```

**Test 4 : MMLC Invalide**
```python
def test_invalid_mmlc():
    mmlc = "INVALID_FORMAT"
    result = decompress(mmlc)
    assert not result.is_valid()
    assert "Invalid MMLC format" in result.errors
```

## 17.5 Tests Négatifs

### Messages Intentionnellement Invalides

**Test 1 : Format de Ligne Invalide**
```python
def test_invalid_line_format():
    mml = """
T:Message
M:Sender|A
INVALID LINE FORMAT
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid line format" in result.errors
```

**Test 2 : Métadonnées Manquantes**
```python
def test_missing_metadata():
    mml = """
T:Message
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu
"""
    result = validate(mml, strict=True)
    assert not result.is_valid()
    assert "Missing required metadata" in result.errors
```

**Test 3 : Valeurs Hors Limites**
```python
def test_out_of_range_values():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:GPS|200.0,300.0
P:Contenu
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "GPS value out of range" in result.errors
```

**Test 4 : Hash Format Incorrect**
```python
def test_invalid_hash_format():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
HASH:SHA256:INVALID_HASH
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid hash format" in result.errors
```

**Test 5 : Signature Format Incorrect**
```python
def test_invalid_signature_format():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
SIGN:ED25519:INCOMPLETE
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml)
    assert not result.is_valid()
    assert "Invalid signature format" in result.errors
```

## 17.6 Tests de Performance

### Métriques

**Test 1 : Temps de Parsing**
```python
import time

def test_parsing_performance():
    mml = load_large_mml_file()  # Fichier de 100KB
    start = time.time()
    result = parse(mml)
    duration = time.time() - start
    assert duration < 1.0  # Moins d'une seconde
    assert result.is_valid()
```

**Test 2 : Utilisation Mémoire**
```python
import tracemalloc

def test_memory_usage():
    tracemalloc.start()
    mml = load_large_mml_file()
    result = parse(mml)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert peak < 10 * 1024 * 1024  # Moins de 10MB
```

**Test 3 : Scalabilité**
```python
def test_scalability():
    for size in [1, 10, 100, 1000]:
        mml = generate_mml(size)  # Générer message de taille variable
        start = time.time()
        result = parse(mml)
        duration = time.time() - start
        assert duration < size * 0.001  # Temps linéaire
```

## 17.7 Tests de Sécurité

### Tests Cryptographiques

**Test 1 : Validation SHA-256**
```python
def test_sha256_validation():
    mml = """
T:Message
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml)
    assert result.hash_valid()
```

**Test 2 : Détection de Corruption**
```python
def test_corruption_detection():
    mml = """
T:Message modifié
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
P:Message modifié
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml)
    assert not result.hash_valid()
    assert "Hash mismatch" in result.errors
```

**Test 3 : Validation de Signature**
```python
def test_signature_validation():
    mml = load_signed_mml()
    public_key = load_public_key("sender")
    result = validate(mml, public_key=public_key)
    assert result.signature_valid()
```

**Test 4 : Chiffrement Format Correct**
```python
def test_encrypt_format():
    mml = """
T:Message chiffré
M:Sender|A
M:Recipient|B
M:Timestamp|2025-11-15T10:00:00Z
M:KeyID|KEY-001
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:CLÉ:SIGNATURE
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
"""
    result = validate(mml)
    assert result.is_valid()
    assert result.has_encryption()
```

## Conclusion du Chapitre

La suite de tests de conformité couvre tous les aspects du MML : structure, métadonnées, profils, compression, performance et sécurité. Ces tests garantissent la conformité des implémentations et la qualité des messages MML.

---

**Prochain Chapitre :** [Chapitre 18 : Exemples et Cas de Test](./Chapitre_18_Exemples_Cas_Test.md)
