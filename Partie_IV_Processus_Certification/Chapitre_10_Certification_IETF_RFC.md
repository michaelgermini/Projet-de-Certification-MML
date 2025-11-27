# Chapitre 10 : Certification IETF / RFC

## 10.1 Introduction à l'IETF

### Rôle et Mission

L'**Internet Engineering Task Force (IETF)** est l'organisme principal responsable du développement et de la maintenance des standards Internet. Fondé en 1986, l'IETF produit les **RFC (Request for Comments)** qui définissent les protocoles et standards utilisés sur Internet.

### Structure Organisationnelle

**Working Groups (WG) :**
- Groupes de travail spécialisés par domaine
- Développement de standards spécifiques
- Révision par les pairs

**Area Directors (AD) :**
- Supervision des domaines techniques
- Coordination entre working groups
- Décisions stratégiques

**Internet Engineering Steering Group (IESG) :**
- Comité directeur de l'IETF
- Approbation finale des RFC
- Gestion du processus de standardisation

### Types de RFC

**Standards Track :**
- Protocoles et standards normatifs
- Niveaux : Proposed Standard, Draft Standard, Internet Standard
- Processus de maturation progressif

**Informational :**
- Documentation informative
- Guides et bonnes pratiques
- Pas de statut normatif

**Experimental :**
- Travaux expérimentaux
- Recherche et développement
- Pas de garantie de stabilité

**Best Current Practice (BCP) :**
- Pratiques recommandées
- Guides opérationnels
- Statut normatif pour les pratiques

## 10.2 Processus Internet-Draft

### Vue d'Ensemble du Processus

```
┌─────────────────────┐
│  Préparation Draft  │
│  (TXT, XML, HTML)   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Validation xml2rfc │
│  (Vérification)     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Soumission IETF    │
│  (Datatracker)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Publication Draft  │
│  (Lundi/Mercredi)   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Révision par Pairs │
│  (Commentaires)      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Révisions (-01,    │
│  -02, etc.)         │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Last Call          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Approbation IESG   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Publication RFC    │
│  (Numéro assigné)   │
└─────────────────────┘
```

### Étape 1 : Création du Compte Datatracker

**Procédure :**
1. Aller sur https://datatracker.ietf.org/accounts/create/
2. Remplir le formulaire d'inscription
3. Vérifier l'email
4. Activer le compte

**Informations Requises :**
- Nom complet (Unicode et ASCII)
- Adresse email (sera publique)
- Organisation (optionnel)
- Pays

**Important :**
- L'email sera public dans la RFC
- Utiliser une adresse professionnelle
- Vérifier la réception des emails

### Étape 2 : Préparation des Fichiers

**Fichiers Requis :**

**1. Fichier TXT (Format RFC 79 colonnes)**
- Format texte avec lignes de 79 caractères maximum
- Nom : `draft-germini-mml-00.txt`
- Généré depuis XML avec xml2rfc

**2. Fichier XML (RFCXML v3)**
- Format XML conforme RFC 7991
- Nom : `draft-germini-mml-00.xml`
- Source principale du document

**3. Fichier HTML (Optionnel mais recommandé)**
- Version HTML pour visualisation
- Nom : `draft-germini-mml-00.html`
- Généré depuis XML avec xml2rfc

**Structure des Noms :**
```
draft-{auteur}-{sujet}-{version}.{extension}
```

Exemple :
- `draft-germini-mml-00.txt`
- `draft-germini-mml-00.xml`
- `draft-germini-mml-00.html`

### Étape 3 : Validation avec xml2rfc

**Installation :**
```bash
pip install xml2rfc
```

**Validation :**
```bash
# Validation XML
xml2rfc draft-germini-mml-00.xml --text
xml2rfc draft-germini-mml-00.xml --html

# Vérification des erreurs
xml2rfc draft-germini-mml-00.xml --check
```

**Outil en Ligne :**
- https://xml2rfc.tools.ietf.org/
- Upload du fichier XML
- Génération automatique TXT/HTML
- Validation en ligne

**Erreurs Courantes :**
- Balises XML mal fermées
- Attributs manquants
- Références invalides
- Format de date incorrect

### Étape 4 : Soumission sur Datatracker

**Procédure Complète :**

1. **Accès au Formulaire**
   - Aller sur https://datatracker.ietf.org/submit/
   - Se connecter avec compte Datatracker

2. **Upload du Fichier**
   - Sélectionner `draft-germini-mml-00.txt`
   - Upload du fichier
   - Vérification de l'upload

3. **Métadonnées**
   - Titre : "MML: The Minimal Universal Markup Language"
   - Auteurs : Nom complet et email
   - Type : "Individual Submission"
   - Working Group : "None" (soumission indépendante)

4. **Révision**
   - Vérifier toutes les métadonnées
   - Corriger les erreurs éventuelles
   - Confirmer la soumission

5. **Confirmation**
   - Email de confirmation reçu
   - Numéro de suivi généré
   - Statut : "Active Internet-Draft"

### Étape 5 : Publication du Draft

**Calendrier de Publication :**
- Publication automatique chaque **lundi** et **mercredi**
- Délai : 15-30 minutes après soumission
- Disponibilité immédiate sur datatracker.ietf.org

**Lien Officiel :**
```
https://datatracker.ietf.org/doc/draft-germini-mml-00/
```

**Archivage :**
- tools.ietf.org/html/draft-germini-mml-00
- tools.ietf.org/txt/draft-germini-mml-00.txt
- Archivage permanent

## 10.3 Structure RFC Requise

### Sections Obligatoires

**1. Status of This Memo**
```xml
<section title="Status of This Memo">
    <t>
    This Internet-Draft is submitted in full conformance with the
    provisions of BCP 78 and BCP 79.
    </t>
    <t>
    Internet-Drafts are working documents of the Internet Engineering
    Task Force (IETF).  Note that other groups may also distribute
    working documents as Internet-Drafts.
    </t>
    <!-- Suite du texte standard -->
</section>
```

**2. Abstract**
- Résumé en 1-2 paragraphes
- Objectifs principaux
- Public cible

**3. Introduction**
- Contexte et motivation
- Problèmes résolus
- Cas d'usage

**4. Conformance Requirements**
- Exigences MUST/SHOULD/MAY
- Niveaux de conformité
- Règles de validation

**5. Syntax Specification (EBNF)**
- Grammaire formelle complète
- Conformité ISO/IEC 14977
- Définitions précises

**6. Error Handling**
- Gestion des erreurs
- Comportements attendus
- Stratégies de récupération

**7. Security Considerations**
- Considérations de sécurité
- Modèle de menaces
- Stratégies de mitigation

**8. IANA Considerations**
- Enregistrements requis
- Types MIME
- Extensions de fichiers

**9. Examples**
- Exemples concrets
- Cas d'usage
- Messages valides

**10. References**
- Références normatives
- Références informatives
- Standards cités

### Format XML RFC (RFCXML v3)

**Structure de Base :**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE rfc SYSTEM "rfc2629.dtd">

<rfc category="std" ipr="trust200902"
     docName="draft-germini-mml-00"
     submissionType="IETF"
     consensus="true"
     xml:lang="en">

  <front>
    <title abbrev="MML">MML: The Minimal Universal Markup Language</title>
    
    <author fullname="Michael Germini" initials="M." surname="Germini">
      <organization>Germini Research</organization>
      <address>
        <email>michael.germini@example.org</email>
      </address>
    </author>

    <date year="2026" month="February"/>

    <abstract>
      <t>
      The Minimal Markup Language (MML) is a universal, lightweight,
      structure-preserving markup language designed for constrained
      environments...
      </t>
    </abstract>
  </front>

  <middle>
    <!-- Sections du document -->
  </middle>

  <back>
    <references>
      <!-- Références -->
    </references>
  </back>

</rfc>
```

## 10.4 Documents MML pour IETF

### draft-germini-mml-00.txt (MML Core)

**Contenu :**
- Spécification complète du langage MML Core
- Grammaire EBNF formelle
- Exigences de conformité
- Considérations de sécurité
- Exemples d'utilisation

**Statut :**
- Internet-Draft soumis
- Révision par les pairs en cours
- Objectif : RFC Standards Track

### draft-germini-mml-e-00.txt (MML-E)

**Contenu :**
- Extension pour profil d'urgence
- Balises supplémentaires MML-E
- Cas d'usage spécifiques
- Exemples d'alertes

**Statut :**
- Internet-Draft soumis
- Dépend de MML Core
- Objectif : RFC Standards Track

## 10.5 Passage Internet-Draft → RFC Standards Track

### Processus de Maturation

**1. Révision par les Pairs**
- Commentaires des experts
- Suggestions d'amélioration
- Corrections requises

**2. Révisions Successives**
- Incorporation des commentaires
- Nouvelle version (-01, -02, etc.)
- Itération jusqu'à consensus

**3. Adoption par Working Group (Optionnel)**
- Proposition à un WG pertinent
- Discussion et adoption
- Support institutionnel

**4. Last Call**
- Période de commentaires finaux
- Dernière chance pour objections
- Préparation à l'approbation

**5. Approbation IESG**
- Révision par Internet Engineering Steering Group
- Validation finale
- Décision d'approbation

**6. Publication RFC**
- Numéro RFC assigné
- Publication officielle
- Archivage permanent

### Durée Typique

- **Internet-Draft → RFC** : 6-18 mois
- **Révisions** : 2-6 mois
- **Last Call** : 2-4 semaines
- **Approbation IESG** : 1-2 mois

## 10.6 Working Groups Pertinents

### ART (Applications and Real-Time)

**Domaine :**
- Applications temps réel
- Formats de données
- Protocoles applicatifs

**Pertinence MML :**
- Format de message structuré
- Applications temps réel
- Intégration dans protocoles

### SEC (Security)

**Domaine :**
- Aspects sécurité
- Cryptographie
- Authentification

**Pertinence MML :**
- Sécurité intégrée
- Signatures cryptographiques
- Chiffrement

### TSV (Transport)

**Domaine :**
- Protocoles de transport
- Optimisations
- Performance

**Pertinence MML :**
- Transport sur différents canaux
- Optimisation de taille
- Performance

### IoT (LPWAN, CORE)

**Domaine :**
- Internet des Objets
- Réseaux contraints
- Protocoles légers

**Pertinence MML :**
- Messages structurés pour IoT
- Optimisation pour contraintes
- Intégration LPWAN

## Conclusion du Chapitre

Le processus de certification IETF/RFC est structuré et bien documenté. La soumission d'un Internet-Draft est la première étape vers la reconnaissance internationale du MML comme standard Internet. Le processus, bien que rigoureux, est prévisible et permet une évolution contrôlée du standard.

---

**Prochain Chapitre :** [Chapitre 11 : Certification IANA](./Chapitre_11_Certification_IANA.md)

