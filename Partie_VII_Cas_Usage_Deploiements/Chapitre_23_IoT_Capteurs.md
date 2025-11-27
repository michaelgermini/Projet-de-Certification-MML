# Chapitre 23 : IoT et Capteurs

## 23.1 Messages Structurés pour Capteurs

### Architecture IoT avec MML

**Avantages MML pour IoT :**
- Format structuré standardisé
- Taille optimisée (MMLC)
- Parsing efficace
- Interopérabilité garantie

**Architecture :**
```
┌──────────┐      ┌──────────┐      ┌──────────┐
│ Capteur  │ ───→ │ Gateway  │ ───→ │  Cloud   │
│   MML    │      │   MML    │      │   MML    │
└──────────┘      └──────────┘      └──────────┘
```

### Format de Message Capteur

**Exemple :**
```
T:Données capteur
M:Sender|SENSOR-001
M:Recipient|GATEWAY
M:Timestamp|2025-11-15T10:00:00Z
M:Command|DATA
M:Level|LOW
P:Température: 22.5°C, Humidité: 65%
M:GPS|46.9481,7.4474
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Version MMLC :**
```
1:Donnees capteur
3:Sender|SENSOR-001
3:Recipient|GATEWAY
3:Timestamp|2025-11-15T10:00Z
3:Command|DATA
3:Level|LOW
4:Temperature: 22.5°C, Humidite: 65%
3:GPS|46.9481,7.4474
11:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

**Gain de taille :** ~40% de réduction avec MMLC

## 23.2 Environnement et Monitoring

### Qualité de l'Air

**Capteurs de Pollution :**
- PM2.5, PM10
- NO2, O3, CO
- Données structurées MML
- Transmission périodique

**Exemple :**
```
T:Qualité de l'air
M:Sender|AIR-Q-001
M:Recipient|MONITORING
M:Timestamp|2025-11-15T10:00:00Z
H:Mesures
M:PM25|15
M:PM10|25
M:NO2|30
M:O3|45
M:CO|2
M:Unit|µg/m³
M:GPS|46.9481,7.4474
P:PM2.5: 15µg/m³, PM10: 25µg/m³, NO2: 30ppb
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Niveau d'Eau

**Capteurs de Niveau :**
- Surveillance rivières
- Détection inondations
- Alertes automatiques
- Données historiques

**Exemple :**
```
T:Niveau d'eau
M:Sender|WATER-LEVEL-001
M:Recipient|MONITORING
M:Timestamp|2025-11-15T10:00:00Z
M:Level|2.5
M:Unit|m
M:Threshold|2.0
M:Status|WARNING
M:GPS|46.2000,6.1500
P:Niveau d'eau : 2.5m (seuil : 2.0m)
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Température

**Réseaux de Capteurs :**
- Monitoring température
- Détection anomalies
- Alertes automatiques
- Cartographie thermique

**Exemple :**
```
T:Température
M:Sender|TEMP-SENSOR-001
M:Recipient|MONITORING
M:Timestamp|2025-11-15T10:00:00Z
M:Temperature|22.5
M:Unit|°C
M:Humidity|65
M:HumidityUnit|%
M:GPS|46.9481,7.4474
P:Température: 22.5°C, Humidité: 65%
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## 23.3 Infrastructures Critiques

### Ponts et Tunnels

**Monitoring Structurel :**
- Vibrations
- Déformations
- Corrosion
- Alertes préventives

**Exemple :**
```
T:Alerte structurelle
M:Sender|BRIDGE-SENSOR-01
M:Recipient|CONTROL
M:Timestamp|2025-11-15T10:00:00Z
M:Command|ALERT
M:Level|MEDIUM
M:Vibration|0.5
M:VibrationUnit|g
M:Deformation|2
M:DeformationUnit|mm
M:GPS|46.9481,7.4474
P:Vibration: 0.5g, Déformation: 2mm
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Barrages

**Surveillance Continue :**
- Pression eau
- Déformations
- Fuites
- Sécurité critique

**Exemple :**
```
T:Surveillance barrage
M:Sender|DAM-SENSOR-01
M:Recipient|CONTROL
M:Timestamp|2025-11-15T10:00:00Z
M:Pressure|150
M:PressureUnit|bar
M:Deformation|0.5
M:DeformationUnit|mm
M:Leakage|0
M:LeakageUnit|L/min
M:GPS|46.5000,6.5000
H:Mesures
P:Pression: 150 bar, Déformation: 0.5mm, Fuite: 0 L/min
M:Status|NORMAL
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Réseaux Électriques

**Monitoring Réseau :**
- Tension, courant
- Charge réseau
- Détection pannes
- Optimisation distribution

**Exemple :**
```
T:État réseau électrique
M:Sender|GRID-SENSOR-01
M:Recipient|CONTROL
M:Timestamp|2025-11-15T10:00:00Z
M:Voltage|230
M:VoltageUnit|V
M:Current|50
M:CurrentUnit|A
M:Power|11.5
M:PowerUnit|kW
M:Frequency|50
M:FrequencyUnit|Hz
M:GPS|46.9481,7.4474
H:Mesures
P:Tension: 230V, Courant: 50A, Puissance: 11.5kW, Fréquence: 50Hz
M:Status|NORMAL
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## 23.4 Applications Industrielles

### Industrie 4.0

**Machines Connectées :**
- État des machines
- Maintenance prédictive
- Optimisation production
- Qualité produits

**Exemple :**
```
T:État machine
M:Sender|MACHINE-001
M:Recipient|MES
M:Timestamp|2025-11-15T10:00:00Z
M:Command|STATUS
M:Level|LOW
M:State|RUNNING
M:Temperature|45
M:TemperatureUnit|°C
M:Vibration|Normal
M:Status|OK
P:État: RUNNING, Température: 45°C, Vibration: Normal
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Maintenance Prédictive

**Surveillance Continue :**
- Détection anomalies
- Prédiction pannes
- Planification maintenance
- Réduction coûts

**Exemple :**
```
T:Alerte maintenance
M:Sender|MACHINE-002
M:Recipient|MAINTENANCE
M:Timestamp|2025-11-15T10:00:00Z
M:Command|ALERT
M:Level|MEDIUM
M:Anomaly|Vibration élevée
M:Vibration|1.2
M:VibrationUnit|g
M:Threshold|0.8
M:Prediction|Panne probable dans 48h
M:GPS|46.9481,7.4474
H:Alerte
P:Vibration élevée détectée : 1.2g (seuil : 0.8g)
P:Prédiction : Panne probable dans 48h
Q:URGENT : Maintenance préventive recommandée
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Qualité de Production

**Contrôle Qualité :**
- Mesures qualité
- Détection défauts
- Traçabilité
- Conformité standards

**Exemple :**
```
T:Contrôle qualité
M:Sender|QC-SENSOR-001
M:Recipient|QUALITY
M:Timestamp|2025-11-15T10:00:00Z
M:ProductID|PROD-12345
M:BatchID|BATCH-001
M:Measurement|OK
M:Value|98.5
M:ValueUnit|%
M:Standard|ISO-9001
M:GPS|46.9481,7.4474
H:Mesures
P:Produit PROD-12345, Lot BATCH-001
P:Mesure qualité : 98.5% (conforme ISO-9001)
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Traçabilité

**Chaîne de Production :**
- Suivi produits
- Historique complet
- Conformité réglementaire
- Rappels produits

**Exemple :**
```
T:Traçabilité produit
M:Sender|TRACE-SYSTEM-001
M:Recipient|TRACEABILITY
M:Timestamp|2025-11-15T10:00:00Z
M:ProductID|PROD-12345
M:BatchID|BATCH-001
M:Step|PACKAGING
M:Location|WAREHOUSE-A
M:Operator|OP-001
M:GPS|46.9481,7.4474
H:Étape
P:Produit PROD-12345, Lot BATCH-001
P:Étape : Emballage
P:Localisation : Entrepôt A
P:Opérateur : OP-001
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Conclusion du Chapitre

Le MML offre un format standardisé idéal pour l'IoT, permettant l'interopérabilité entre différents capteurs et systèmes. Son optimisation (MMLC) le rend particulièrement adapté aux contraintes des réseaux IoT à faible consommation.

---

**Prochain Chapitre :** [Chapitre 24 : Défense et Sécurité](./Chapitre_24_Defense_Securite.md)
