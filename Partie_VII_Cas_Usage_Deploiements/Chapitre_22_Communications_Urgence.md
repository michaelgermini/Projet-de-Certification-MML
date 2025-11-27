# Chapitre 22 : Communications d'Urgence

## 22.1 Radioamateurs (HF/VHF/UHF)

### Réseaux ARES

**ARES (Amateur Radio Emergency Service)** utilise MML-E pour standardiser les communications d'urgence sur les bandes radioamateur.

**Avantages :**
- Format structuré uniforme
- Interopérabilité entre réseaux
- Traitement automatique possible
- Compatibilité équipements existants

**Exemple d'Usage :**
```
T:ALERTE INCENDIE
M:Sender|ARES-GENEVA-01
M:Recipient|ALL
M:Timestamp|2025-11-15T14:30:00Z
M:Status|CRITICAL
M:Type|FIRE
M:GPS|46.9481,7.4474
M:Address|Rue de la Gare 15, Genève
H:Situation
P:Incendie dans immeuble résidentiel
M:Priority|1
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Réseaux RAYNET

**RAYNET (Radio Amateurs Emergency Network)** au Royaume-Uni adopte MML-E pour ses communications de secours.

**Intégration :**
- Support VHF/UHF
- Modes numériques (Packet, JS8Call)
- Compatibilité avec systèmes existants

## 22.2 Réseaux ARES, RAYNET

### Standardisation

**Objectifs :**
- Format uniforme pour tous les réseaux
- Interopérabilité internationale
- Réduction des erreurs
- Efficacité accrue

**Déploiement :**
- Formation des opérateurs
- Mise à jour des équipements
- Tests et validation
- Adoption progressive

## 22.3 Sécurité Civile

### Services de Secours

**Pompiers :**
- Alertes structurées
- Rapports de situation
- Coordination des équipes
- Demandes de ressources

**Services Médicaux :**
- Alertes médicales
- Rapports de blessés
- Demandes d'ambulances
- Coordination hôpitaux

**Coordination :**
- Centre de coordination
- Répartition des ressources
- Suivi des opérations
- Rapports finaux

## 22.4 Liaisons Faible Débit

### Morse (CW)

**Transmission MMLC en Morse :**
```
1:Message
3:Sender|NODE-001
3:Recipient|NODE-002
3:Timestamp|2025-11-15T10:00Z
4:Message
```

**Encodage :**
- Conversion MMLC → Morse
- Transmission manuelle ou automatique
- Décodage et reconstruction

**Avantages :**
- Très robuste
- Portée maximale
- Faible consommation
- Fonctionne en conditions extrêmes

### HF Bruitée

**Transmission sur HF :**
- MMLC pour réduire taille
- Redondance pour robustesse
- Retransmission automatique
- Détection d'erreurs

## 22.5 Scénarios Réels

### Séisme

**Scénario :**
1. Détection du séisme
2. Alerte initiale (MML-E)
3. Rapports de dégâts
4. Coordination des secours
5. Demandes d'aide
6. Rapports de situation

**Message d'Alerte :**
```
T:ALERTE SISMIQUE
M:Sender|SEISMO-CH
M:Recipient|ALL
M:Timestamp|2025-11-15T12:00:00Z
M:Status|CRITICAL
M:Type|EARTHQUAKE
M:GPS|46.5000,6.5000
M:Zone|Région de Lausanne
H:Situation
P:Séisme de magnitude 5.2. Épicentre : 10km au nord de Lausanne.
M:Priority|1
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Inondation

**Scénario :**
1. Alerte préventive
2. Rapports de niveau d'eau
3. Évacuations
4. Besoins en ressources
5. Coordination logistique

**Message d'Alerte Inondation :**
```
T:ALERTE INONDATION
M:Sender|SEC-CIV-001
M:Recipient|ALL
M:Timestamp|2025-11-15T08:00:00Z
M:Status|HIGH
M:Type|FLOOD
M:GPS|46.2000,6.1500
M:Zone|Quartier des Eaux-Vives
H:Situation
P:Montée des eaux du Rhône. Niveau d'alerte orange.
P:Évacuation préventive recommandée.
M:Priority|2
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Blackout

**Scénario :**
1. Communications d'urgence
2. Coordination sans infrastructure
3. Rapports de situation
4. Restauration de service
5. Suivi des opérations

**Message Blackout :**
```
T:BLACKOUT DÉTECTÉ
M:Sender|POWER-GRID-001
M:Recipient|ALL
M:Timestamp|2025-11-15T20:00:00Z
M:Status|CRITICAL
M:Type|OTHER
M:GPS|46.9481,7.4474
H:Situation
P:Coupure générale d'électricité détectée.
P:Zone affectée : Centre-ville Genève.
P:Équipes de dépannage en route.
M:Priority|1
H:Besoins
M:Need|Équipes techniques
M:NeedPriority|HIGH
M:Need|Générateurs de secours
M:NeedPriority|HIGH
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## Conclusion du Chapitre

Les communications d'urgence bénéficient grandement du format structuré MML-E. La standardisation facilite la coordination et améliore l'efficacité des opérations de secours, tout en fonctionnant sur les canaux radio contraints disponibles.

---

**Prochain Chapitre :** [Chapitre 23 : IoT et Capteurs](./Chapitre_23_IoT_Capteurs.md)
