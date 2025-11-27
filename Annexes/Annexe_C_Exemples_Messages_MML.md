# Annexe C : Exemples de Messages MML

## Exemples MML Core

### Exemple 1 : Message Texte Simple

```
T:Message de test
M:Sender|ALICE
M:Recipient|BOB
M:Timestamp|2025-11-15T10:00:00Z
P:Bonjour, ceci est un message de test.
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Exemple 2 : Message avec Métadonnées et GPS

```
T:Synchronisation requise
M:Sender|SERVER
M:Recipient|CLIENT-001
M:Timestamp|2025-11-15T10:00:00Z
M:Command|SYNC
M:Level|MEDIUM
M:GPS|46.9481,7.4474
P:Synchronisation requise à cette position
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

### Exemple 3 : Message avec Lien et Image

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
```

### Exemple 4 : Message avec Code et Citation

```
T:Configuration système
M:Sender|ADMIN
M:Recipient|SERVER-001
M:Timestamp|2025-11-15T10:00:00Z
H:Paramètres réseau
CFG:Réseau principal
M:IP|192.168.1.100
M:Masque|255.255.255.0
M:Passerelle|192.168.1.1
H:Commandes système
C:systemctl restart network
C:ifconfig eth0 up
Q:Important : Redémarrer après modification
```

## Exemples MML-E (Emergency Profile)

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
P:Incendie dans un immeuble résidentiel. Évacuation en cours.
H:Victimes
M:Count|0
M:Injured|2
M:Deceased|0
M:Missing|0
M:Priority|1
Q:URGENT : Besoin renforts pompiers et ambulances
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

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
P:Randonneur disparu depuis hier soir. Conditions météo difficiles.
H:Victimes
M:Count|1
M:Missing|1
H:Besoins
M:Need|Équipes de recherche
M:NeedPriority|HIGH
M:Need|Hélicoptère
M:NeedPriority|HIGH
M:Priority|2
Q:URGENT : Recherche en cours, conditions difficiles
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

### Exemple 3 : Alerte Médicale

```
T:ALERTE MÉDICALE PRIORITAIRE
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
L:Coordonnées GPS|46.9481,7.4474
L:Fréquence radio|148.500 MHz
```

## Exemples MML-S (Secure Profile)

### Exemple 1 : Message Signé

```
T:Message sécurisé
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Contenu du message sécurisé
P:Données confidentielles à protéger
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Explication :**
- `SIGN:ED25519:` : Signature Ed25519
- Format : `SIGN:ALGORITHME:CLÉ_PUBLIQUE_BASE64:SIGNATURE_BASE64`
- La signature couvre tout le contenu sauf elle-même

### Exemple 2 : Message Chiffré

```
ENCRYPT:AES256-GCM:KEY-001
U2FsdGVkX1+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
SIGN:ED25519:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEUCIQDx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

**Explication :**
- `ENCRYPT:AES256-GCM:KEY-001` : Chiffrement AES-256-GCM avec clé identifiée par KEY-001
- Ligne suivante : Contenu chiffré encodé en Base64
- La signature et le hash couvrent le contenu chiffré

### Exemple 3 : Message Complet Sécurisé

```
T:Document confidentiel
M:Sender|SECURE-001
M:Recipient|SECURE-002
M:Timestamp|2025-11-15T10:00:00Z
M:Classification|CONFIDENTIAL
H:Section 1
P:Informations sensibles protégées
H:Section 2
P:Données à caractère confidentiel
SIGN:ECDSA-P256:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6:MEQCIHx+JEZgZGHYlE3jF3xY5Q5K7x8Y9Z0a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Exemples MMLC (Compressed)

### Exemple 1 : Message Simple Compressé

**MML Standard :**
```
T:Message de test
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
P:Message de test
M:GPS|46.9481,7.4474
```

**Version MMLC :**
```
1:Message de test
3:Sender|NODE-001
3:Recipient|NODE-002
3:Timestamp|2025-11-15T10:00Z
4:Message de test
3:GPS|46.9481,7.4474
```

**Gain :** ~30% de réduction de taille

### Exemple 2 : Message MML-E Compressé

**MML-E Standard :**
```
T:ALERTE INCENDIE
M:Sender|ALERT-001
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|HIGH
M:Type|FIRE
M:GPS|46.9481,7.4474
M:Priority|1
```

**Version MMLC :**
```
1:ALERTE INCENDIE
3:Sender|ALERT-001
3:Recipient|ALL
3:Timestamp|2025-11-15T14:30Z
3:Status|HIGH
3:Type|FIRE
3:GPS|46.9481,7.4474
3:Priority|1
```

**Gain :** ~35% de réduction de taille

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

**Gain :** ~40% de réduction de taille

## Exemples Avancés

### Exemple 1 : Configuration Système Complète

```
T:Configuration serveur de secours
M:Version|2.1
M:Dernière modification|2025-11-15T10:30:00Z

CFG:Réseau principal
M:Interface|eth0
M:IP|192.168.1.100
M:Masque|255.255.255.0
M:Passerelle|192.168.1.1

CFG:Réseau de secours
M:Interface|eth1
M:IP|10.0.0.100
M:Masque|255.255.255.0
M:Passerelle|10.0.0.1

CFG:Services critiques
M:Web|actif
M:Base de données|actif
M:Monitoring|actif

CFG:Paramètres de sécurité
M:Firewall|actif
M:SSH|clé uniquement
M:Mises à jour|automatiques

H:Procédures de basculement
P:En cas de panne du réseau principal :
P:1. Vérifier la connectivité eth1
P:2. Exécuter le script failover.sh
P:3. Notifier l'équipe technique
P:4. Tester les services critiques

C:# Script de basculement automatique
C:if ! ping -c 1 192.168.1.1; then
C:    systemctl restart network
C:    /usr/local/bin/failover.sh
C:fi
```

### Exemple 2 : Rapport Médical Structuré

```
T:Rapport médical patient
M:Sender|Dr. Marie Dubois
M:Recipient|HOPITAL-CENTRAL
M:Timestamp|2025-11-15T10:00:00Z
M:Patient|PATIENT-001
M:Date|2025-11-15

H:Informations patient
M:Nom|Jean Dupont
M:Âge|45 ans
M:Sexe|M
M:Numéro sécurité sociale|1 23 45 67 890 12 34

H:Examen clinique
M:Date examen|2025-11-15T09:00:00Z
M:Tension artérielle|140/90
M:Pouls|72 bpm
M:Température|37.2°C
M:Poids|75 kg

H:Symptômes
P:Douleur thoracique depuis ce matin
P:Essoufflement à l'effort
P:Nausées légères

H:Diagnostic
M:Diagnostic principal|Suspicion d'infarctus
M:Diagnostic secondaire|Hypertension artérielle

H:Traitement
M:Médicament 1|Aspirine 100mg
M:Médicament 2|Clopidogrel 75mg
M:Médicament 3|Atorvastatine 20mg
P:Surveillance cardiaque continue
P:Repos strict

H:Recommandations
P:Contrôle dans 48 heures
P:Éviter efforts physiques
P:Appeler urgence si douleur persiste

Q:URGENT : Transfert vers unité de soins intensifs recommandé
```

### Exemple 3 : Message DNF (Distributed Node Framework)

```
PKT:URGENCE-MEDICAL-001
T:Rapport médical d'urgence
M:Sender|NODE-001
M:Recipient|NODE-002
M:Timestamp|2025-11-15T10:00:00Z
M:PacketID|URGENCE-MEDICAL-001
M:Sequence|1
M:Total|1
H:Patient
M:État|Critique
M:Symptômes|Chute de tension, convulsions
M:Diagnostic|Déshydratation sévère
M:Traitement|Perfusion immédiate, oxygène
P:Nécessite évacuation immédiate
M:GPS|46.9481,7.4474
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Notes sur les Exemples

### Format Standard
- Tous les exemples utilisent la syntaxe textuelle MML
- Format : `TAG:contenu` ou `TAG:contenu|valeur` pour balises structurées
- Encodage UTF-8
- Un élément par ligne

### Métadonnées de Routage
- `M:Sender|` : Identifiant de l'émetteur
- `M:Recipient|` : Identifiant du destinataire (ou `ALL` pour broadcast)
- `M:Timestamp|` : Horodatage ISO8601 UTC

### Sécurité
- `HASH:` : Intégrité (SHA-256 recommandé)
- `SIGN:` : Authenticité (Ed25519 ou ECDSA-P256)
- `ENCRYPT:` : Confidentialité (AES-256-GCM)

### Compression MMLC
- Balises remplacées par numéros (1:, 2:, 3:, etc.)
- Réduction de taille de 30-60%
- Conversion bidirectionnelle sans perte

---

**Retour :** [Table des Matières](../README.md) | [Annexe B : Liste des Balises](../Annexe_B_Liste_Balises_MML.md)
