# Chapitre 7 : MML-E (Emergency Profile)

## 7.1 Introduction au Profil d'Urgence

### Contexte et Motivation

Le **MML-E (Emergency Profile)** est une extension spécialisée du MML Core conçue spécifiquement pour les communications d'urgence et de secours. Il répond aux besoins critiques des situations d'urgence où la rapidité, la clarté et la structuration des informations sont essentielles.

### Domaines d'Application

**1. Radioamateur d'Urgence**
- Réseaux ARES (Amateur Radio Emergency Service)
- Réseaux RAYNET (Radio Amateurs Emergency Network)
- Communications HF/VHF/UHF en situation d'urgence

**2. Sécurité Civile**
- Services de secours et pompiers
- Services médicaux d'urgence
- Coordination des secours

**3. Organisations Humanitaires**
- ONG sur le terrain
- Coordination logistique
- Rapports d'activité

**4. Gestion de Catastrophes**
- Alertes et notifications
- Rapports de situation
- Demandes d'assistance

### Avantages du Profil MML-E

**Standardisation :**
- Format uniforme pour toutes les communications d'urgence
- Interopérabilité entre différents systèmes
- Réduction des erreurs d'interprétation

**Efficacité :**
- Messages structurés et complets
- Traitement automatique possible
- Intégration dans systèmes existants

**Robustesse :**
- Fonctionne sur canaux contraints
- Résistant aux erreurs de transmission
- Compatible avec MMLC pour faible débit

## 7.2 Métadonnées Spécifiques MML-E

### Métadonnée `M:Status|`

**Définition :**
Indique l'état actuel de la situation d'urgence.

**Format :** `M:Status|LEVEL`

**Valeurs de `LEVEL` :**
- `CRITICAL` : Situation critique, vies en danger
- `HIGH` : Situation urgente, réponse rapide requise
- `MEDIUM` : Situation importante, réponse normale
- `LOW` : Situation mineure, réponse différée

**Exemples :**
```
M:Status|CRITICAL
M:Status|HIGH
```

### Métadonnée `M:Type|`

**Définition :**
Type de situation d'urgence.

**Format :** `M:Type|TYPE`

**Valeurs de `TYPE` :**
- `FIRE` : Incendie
- `FLOOD` : Inondation
- `EARTHQUAKE` : Séisme
- `MEDICAL` : Urgence médicale
- `SEARCH` : Recherche
- `RESCUE` : Sauvetage
- `EVACUATION` : Évacuation
- `OTHER` : Autre

**Exemples :**
```
M:Type|FIRE
M:Type|MEDICAL
M:Type|SEARCH
```

### Métadonnée `M:Priority|`

**Définition :**
Niveau de priorité du message d'urgence.

**Format :** `M:Priority|NIVEAU`

**Valeurs de `NIVEAU` :**
- `1` : Critique - Réponse immédiate requise, vies en danger
- `2` : Élevée - Réponse urgente, situation critique
- `3` : Moyenne - Réponse rapide, situation importante
- `4` : Normale - Réponse normale, situation contrôlée
- `5` : Faible - Réponse différée, situation mineure

**Exemples :**
```
M:Priority|1
M:Priority|2
```

### Métadonnées `M:Count|`, `M:Injured|`, `M:Deceased|`, `M:Missing|`

**Définition :**
Informations sur les victimes de la situation d'urgence.

**Formats :**
- `M:Count|nombre` : Nombre total de victimes (obligatoire)
- `M:Injured|nombre` : Nombre de blessés (optionnel)
- `M:Deceased|nombre` : Nombre de décédés (optionnel)
- `M:Missing|nombre` : Nombre de disparus (optionnel)

**Règles :**
- `M:Count|` **MUST** être égal ou supérieur à la somme des autres
- Valeurs **MAY** être mises à jour dans messages successifs
- Absence d'attributs optionnels signifie valeur inconnue

**Exemples :**
```
M:Count|5
M:Injured|3
M:Deceased|1
M:Missing|1

M:Count|0
M:Injured|0
M:Deceased|0
M:Missing|0
```

### Métadonnées `M:Need|` et `M:NeedPriority|`

**Définition :**
Liste des besoins identifiés pour répondre à la situation d'urgence.

**Formats :**
- `M:Need|description` : Description du besoin
- `M:NeedPriority|PRIORITY` : Priorité du besoin (HIGH, MEDIUM, LOW)

**Priorités :**
- `HIGH` : Besoin critique, réponse immédiate requise
- `MEDIUM` : Besoin important, réponse rapide
- `LOW` : Besoin secondaire, réponse normale

**Exemples :**
```
M:Need|Pompiers - 2 équipes
M:NeedPriority|HIGH
M:Need|Ambulances - 3 unités
M:NeedPriority|HIGH
M:Need|Équipement de sauvetage
M:NeedPriority|MEDIUM
M:Need|Nourriture et eau
M:NeedPriority|LOW
```

### Métadonnées de Localisation

**`M:GPS|`** — Coordonnées GPS  
**Format :** `M:GPS|latitude,longitude`  
**Exemple :** `M:GPS|46.9481,7.4474`

**`M:Address|`** — Adresse textuelle  
**Format :** `M:Address|adresse complète`  
**Exemple :** `M:Address|Rue de la Gare 15, 1200 Genève, Suisse`

**`M:Landmark|`** — Point de repère  
**Format :** `M:Landmark|description`  
**Exemple :** `M:Landmark|Près de la gare CFF`

**`M:Zone|`** — Zone géographique  
**Format :** `M:Zone|zone`  
**Exemple :** `M:Zone|Quartier des Eaux-Vives`

**`M:Elevation|`** — Altitude  
**Format :** `M:Elevation|altitude`  
**Exemple :** `M:Elevation|375m`

## 7.3 Cas d'Usage

### Radioamateur d'Urgence

**Scénario : Réseau ARES**
```
Émetteur : Station ARES locale
Canal : VHF 146.520 MHz
Message : Alerte incendie
```

**Message MML-E :**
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
P:Incendie dans immeuble résidentiel. Fumée dense visible.
P:Évacuation en cours.
H:Victimes
M:Count|0
M:Injured|2
M:Deceased|0
M:Missing|0
H:Besoins
M:Need|Pompiers - 2 équipes
M:NeedPriority|HIGH
M:Need|Ambulances - 2 unités
M:NeedPriority|HIGH
M:Priority|1
H:Unités
P:Pompiers : 2 équipes en route
P:Ambulances : 2 unités demandées
HASH:SHA256:a1b2c3d4e5f6789012345678901234567890abcdef1234567890abcdef123456
```

### Sécurité Civile

**Scénario : Inondation**
```
Émetteur : Centre de coordination
Canal : Réseau sécurisé
Message : Alerte inondation
```

**Message MML-E :**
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
H:Victimes
M:Count|0
M:Injured|0
M:Deceased|0
M:Missing|0
H:Besoins
M:Need|Équipes d'évacuation
M:NeedPriority|MEDIUM
M:Need|Hébergement d'urgence
M:NeedPriority|LOW
M:Priority|2
H:Rapport
P:Niveau d'eau : 2.5m au-dessus de la normale.
P:Prévisions : montée continue prévue.
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## 7.4 RFC MML-E

### Document de Spécification

Le profil MML-E est spécifié dans le document **`draft-germini-mml-e-00.txt`** soumis à l'IETF comme Internet-Draft.

### Structure RFC

**Sections Principales :**
1. **Introduction** : Contexte et motivation
2. **Conformance Requirements** : Exigences de conformité
3. **Extended Elements** : Métadonnées supplémentaires MML-E
4. **Examples** : Exemples d'utilisation
5. **Security Considerations** : Considérations de sécurité
6. **IANA Considerations** : Enregistrements IANA

### Statut de Normalisation

- **Internet-Draft** : Soumis à l'IETF
- **Révision** : En cours de révision par les pairs
- **Objectif** : Publication comme RFC Standards Track

## 7.5 Exemples Concrets d'Alertes

### Exemple 1 : Alerte Sismique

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
P:Séisme de magnitude 5.2 sur l'échelle de Richter.
P:Épicentre : 10km au nord de Lausanne.
P:Profondeur : 8km.
H:Victimes
M:Count|0
M:Injured|0
M:Deceased|0
M:Missing|0
M:Priority|1
H:Rapport
P:Pas de dégâts majeurs signalés pour l'instant.
P:Vérifications en cours.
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
P:Randonneur disparu depuis hier soir.
P:Dernière position connue : sommet du Crêt de la Neige.
P:Conditions météo : brouillard dense, visibilité réduite.
H:Victimes
M:Count|1
M:Injured|0
M:Deceased|0
M:Missing|1
H:Besoins
M:Need|Équipes de recherche
M:NeedPriority|HIGH
M:Need|Hélicoptère de secours
M:NeedPriority|HIGH
M:Need|Équipement de localisation
M:NeedPriority|MEDIUM
M:Priority|2
H:Unités
P:Équipes de secours en montagne : 3 équipes présentes
P:Ambulance : 1 unité en attente
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

### Exemple 3 : Urgence Médicale

```
T:URGENCE MÉDICALE PRIORITAIRE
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
HASH:SHA256:e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

## 7.6 Structure Recommandée des Messages MML-E

### Format Standard

**Ordre Recommandé :**
1. `T:` — Titre de l'alerte
2. Métadonnées de routage (`M:Sender|`, `M:Recipient|`, `M:Timestamp|`)
3. Métadonnées MML-E (`M:Status|`, `M:Type|`, `M:Priority|`)
4. Métadonnées de localisation (`M:GPS|`, `M:Address|`, etc.)
5. `H:` — Sections structurées (Situation, Victimes, Besoins, etc.)
6. `P:` — Paragraphes descriptifs
7. Métadonnées de victimes (`M:Count|`, `M:Injured|`, etc.)
8. Métadonnées de besoins (`M:Need|`, `M:NeedPriority|`)
9. `HASH:` — Intégrité

### Exemple de Structure Complète

```
T:[TITRE ALERTE]
M:Sender|[IDENTIFIANT]
M:Recipient|ALL
M:Timestamp|[ISO8601]
M:Status|[LEVEL]
M:Type|[TYPE]
M:Priority|[NIVEAU]
M:GPS|[lat,lon]
M:Address|[adresse]
H:Situation
P:[description détaillée]
H:Victimes
M:Count|[nombre]
M:Injured|[nombre]
M:Deceased|[nombre]
M:Missing|[nombre]
H:Besoins
M:Need|[description]
M:NeedPriority|[PRIORITY]
H:Unités
P:[description unités]
HASH:SHA256:[hash]
```

## Conclusion du Chapitre

Le profil MML-E étend le MML Core avec des métadonnées spécialisées pour les communications d'urgence, permettant une standardisation efficace des messages de secours. Sa structure claire et complète facilite le traitement automatique tout en restant lisible par les opérateurs humains.

L'adoption du MML-E dans les réseaux radioamateurs et de sécurité civile permettra une meilleure coordination et une réponse plus efficace aux situations d'urgence.

---

**Prochain Chapitre :** [Chapitre 8 : MML-S (Secure Profile)](./Chapitre_08_MML_S_Secure_Profile.md)
