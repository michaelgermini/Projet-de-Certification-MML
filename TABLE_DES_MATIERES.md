# Table des Matières Détaillée - Certification MML

## Navigation Rapide

- [Introduction](#partie-i-introduction-au-mml-et-à-la-certification)
- [Spécifications Techniques](#partie-ii-spécifications-techniques-mml)
- [Profils Spécialisés](#partie-iii-profils-spécialisés-mml)
- [Processus de Certification](#partie-iv-processus-de-certification)
- [Validation et Tests](#partie-v-validation-et-tests)
- [Implémentation](#partie-vi-implémentation-et-écosystème)
- [Cas d'Usage](#partie-vii-cas-dusage-et-déploiements)
- [Documentation](#partie-viii-documentation-et-ressources)
- [Feuille de Route](#partie-ix-feuille-de-route-et-évolution)
- [Annexes](#annexes)

---

## PARTIE I : INTRODUCTION AU MML ET À LA CERTIFICATION

### Chapitre 1 : Qu'est-ce que le MML ?
📄 [Lire le chapitre](./Partie_I_Introduction/Chapitre_01_Qu_est_ce_que_le_MML.md)

- 1.1 Définition et objectifs
- 1.2 Historique et contexte
- 1.3 Pourquoi certifier le MML ?
- 1.4 Avantages de la certification

### Chapitre 2 : Vue d'ensemble de la certification
📄 [Lire le chapitre](./Partie_I_Introduction/Chapitre_02_Vue_d_ensemble_certification.md)

- 2.1 Qu'est-ce qu'une certification technique ?
- 2.2 Les organismes de normalisation
- 2.3 Processus de certification
- 2.4 Standards applicables au MML

---

## PARTIE II : SPÉCIFICATIONS TECHNIQUES MML

### Chapitre 3 : MML Core - Le Cœur du Langage
📄 [Lire le chapitre](./Partie_II_Specifications_Techniques/Chapitre_03_MML_Core.md)

- 3.1 Structure de base
- 3.2 Syntaxe EBNF conforme ISO/IEC 14977
- 3.3 Éléments obligatoires
- 3.4 Attributs obligatoires
- 3.5 Éléments optionnels

### Chapitre 4 : Grammaire Formelle et Conformité
📄 [Lire le chapitre](./Partie_II_Specifications_Techniques/Chapitre_04_Grammaire_Formelle.md)

- 4.1 EBNF complète (ISO/IEC 14977)
- 4.2 Règles de conformité (RFC 2119 / 8174)
- 4.3 Validation structurelle
- 4.4 Gestion des erreurs

### Chapitre 5 : Sécurité et Intégrité
📄 [Lire le chapitre](./Partie_II_Specifications_Techniques/Chapitre_05_Securite_Integrite.md)

- 5.1 Modèle de sécurité MML
- 5.2 Intégrité : SHA-256 pour `<CHECKSUM>`
- 5.3 Authenticité : signatures cryptographiques
- 5.4 Confidentialité : chiffrement AES-256-GCM
- 5.5 Considérations de sécurité (RFC-style)
- 5.6 Alignement avec standards cryptographiques

---

## PARTIE III : PROFILS SPÉCIALISÉS MML

### Chapitre 6 : MML-C (Core Profile)
📄 [Lire le chapitre](./Partie_III_Profils_Specialises/Chapitre_06_MML_C_Core_Profile.md)

- 6.1 Définition du profil Core
- 6.2 Éléments autorisés dans MML-C
- 6.3 Cas d'usage standards
- 6.4 Exigences minimales
- 6.5 Exemples de conformité
- 6.6 Avantages du profil Core
- 6.7 Migration vers profils spécialisés

### Chapitre 7 : MML-E (Emergency Profile)
📄 [Lire le chapitre](./Partie_III_Profils_Specialises/Chapitre_07_MML_E_Emergency_Profile.md)

- 7.1 Introduction au profil d'urgence
- 7.2 Balises spécifiques MML-E
- 7.3 Cas d'usage
- 7.4 RFC MML-E
- 7.5 Exemples concrets d'alertes

### Chapitre 8 : MML-S (Secure Profile)
📄 [Lire le chapitre](./Partie_III_Profils_Specialises/Chapitre_08_MML_S_Secure_Profile.md)

- 8.1 Profil sécurisé pour applications critiques
- 8.2 Éléments de sécurité renforcés
- 8.3 Alignement avec FIPS 140-3
- 8.4 Cas d'usage
- 8.5 Bonnes pratiques cryptographiques

### Chapitre 9 : MMLC (Compressed MML)
📄 [Lire le chapitre](./Partie_III_Profils_Specialises/Chapitre_09_MMLC_Compressed.md)

- 9.1 Motivation de la compression
- 9.2 Balises raccourcies
- 9.3 Format compact détaillé
- 9.4 Performance mesurée
- 9.5 Cas d'usage
- 9.6 Compatibilité ascendante

---

## PARTIE IV : PROCESSUS DE CERTIFICATION

### Chapitre 10 : Certification IETF / RFC
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_10_Certification_IETF_RFC.md)

- 10.1 Introduction à l'IETF
- 10.2 Processus Internet-Draft
- 10.3 Structure RFC requise
- 10.4 Documents MML pour IETF
- 10.5 Passage Internet-Draft → RFC Standards Track
- 10.6 Working Groups pertinents

### Chapitre 11 : Certification IANA
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_11_Certification_IANA.md)

- 11.1 Rôle de l'IANA
- 11.2 Enregistrement du type MIME
- 11.3 Processus d'enregistrement
- 11.4 Références dans la RFC
- 11.5 Registre IANA

### Chapitre 12 : Certification ISO / IEC
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_12_Certification_ISO_IEC.md)

- 12.1 Positionnement ISO/IEC JTC1
- 12.2 Grammaire EBNF conforme ISO/IEC 14977
- 12.3 Exigences de conformité
- 12.4 Tests de validation
- 12.5 Processus de normalisation ISO
- 12.6 Comités sectoriels pertinents

### Chapitre 13 : Certification ITU
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_13_Certification_ITU.md)

- 13.1 Alignement avec recommandations ITU
- 13.2 ITU-R : Communications radioamateur
- 13.3 ITU-T : Formats d'alerte
- 13.4 Interopérabilité avec CAP/EDXL
- 13.5 Processus ITU

### Chapitre 14 : Certification NIST / FIPS
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_14_Certification_NIST_FIPS.md)

- 14.1 Alignement avec primitives cryptographiques
- 14.2 Intégration dans systèmes FIPS 140-3
- 14.3 Recommandations de profils cryptographiques
- 14.4 Processus de certification FIPS

### Chapitre 15 : Autres Certifications
📄 [Lire le chapitre](./Partie_IV_Processus_Certification/Chapitre_15_Autres_Certifications.md)

- 15.1 ETSI / 3GPP : Réseaux mobiles et IoT
- 15.2 Common Criteria : Profils de protection
- 15.3 Certifications industrielles
- 15.4 Certifications militaires

---

## PARTIE V : VALIDATION ET TESTS

### Chapitre 16 : Validateur MML Officiel
📄 [Lire le chapitre](./Partie_V_Validation_Tests/Chapitre_16_Validateur_MML_Officiel.md)

- 16.1 Outil CLI : `mml-validate.py`
- 16.2 Fonctionnalités
- 16.3 Usage et exemples
- 16.4 Intégration dans pipelines CI/CD

### Chapitre 17 : Suite de Tests de Conformité
📄 [Lire le chapitre](./Partie_V_Validation_Tests/Chapitre_17_Suite_Tests_Conformite.md)

- 17.1 Tests structurels
- 17.2 Tests d'attributs obligatoires
- 17.3 Tests de profils
- 17.4 Tests de compression (MMLC)
- 17.5 Tests négatifs
- 17.6 Tests de performance
- 17.7 Tests de sécurité

### Chapitre 18 : Exemples et Cas de Test
📄 [Lire le chapitre](./Partie_V_Validation_Tests/Chapitre_18_Exemples_Cas_Test.md)

- 18.1 Exemples valides MML Core
- 18.2 Exemples valides MML-E
- 18.3 Exemples valides MML-S
- 18.4 Exemples MMLC compressés
- 18.5 Exemples invalides (pour tests négatifs)

---

## PARTIE VI : IMPLÉMENTATION ET ÉCOSYSTÈME

### Chapitre 19 : Bibliothèques et Implémentations
📄 [Lire le chapitre](./Partie_VI_Implementation_Ecosysteme/Chapitre_19_Bibliotheques_Implementations.md)

- 19.1 Bibliothèques officielles
- 19.2 Parsers de référence
- 19.3 Générateurs MML
- 19.4 Outils CLI
- 19.5 Serveurs et nœuds DNF

### Chapitre 20 : Intégration dans les Systèmes
📄 [Lire le chapitre](./Partie_VI_Implementation_Ecosysteme/Chapitre_20_Integration_Systemes.md)

- 20.1 Protocole DNF (Distributed Node Framework)
- 20.2 Intégration radioamateur
- 20.3 Intégration IoT
- 20.4 Intégration réseaux maillés
- 20.5 Intégration satellite

### Chapitre 21 : MML-Schema
📄 [Lire le chapitre](./Partie_VI_Implementation_Ecosysteme/Chapitre_21_MML_Schema.md)

- 21.1 Définition du schéma MML
- 21.2 Structure minimale
- 21.3 Validation automatique
- 21.4 Génération d'API
- 21.5 Compatibilité entreprise

---

## PARTIE VII : CAS D'USAGE ET DÉPLOIEMENTS

### Chapitre 22 : Communications d'Urgence
📄 [Lire le chapitre](./Partie_VII_Cas_Usage_Deploiements/Chapitre_22_Communications_Urgence.md)

- 22.1 Radioamateurs (HF/VHF/UHF)
- 22.2 Réseaux ARES, RAYNET
- 22.3 Sécurité civile
- 22.4 Liaisons faible débit
- 22.5 Scénarios réels

### Chapitre 23 : IoT et Capteurs
📄 [Lire le chapitre](./Partie_VII_Cas_Usage_Deploiements/Chapitre_23_IoT_Capteurs.md)

- 23.1 Messages structurés pour capteurs
- 23.2 Environnement et monitoring
- 23.3 Infrastructures critiques
- 23.4 Applications industrielles

### Chapitre 24 : Défense et Sécurité
📄 [Lire le chapitre](./Partie_VII_Cas_Usage_Deploiements/Chapitre_24_Defense_Securite.md)

- 24.1 Langage pivot multi-vecteurs
- 24.2 Radio, fibre, satellite
- 24.3 Réseaux ad hoc
- 24.4 Applications militaires

---

## PARTIE VIII : DOCUMENTATION ET RESSOURCES

### Chapitre 25 : Documentation Officielle
📄 [Lire le chapitre](./Partie_VIII_Documentation_Ressources/Chapitre_25_Documentation_Officielle.md)

- 25.1 Spécifications normatives
- 25.2 RFC Internet-Drafts
- 25.3 Guides d'implémentation
- 25.4 Documentation API

### Chapitre 26 : Site Web et Écosystème
📄 [Lire le chapitre](./Partie_VIII_Documentation_Ressources/Chapitre_26_Site_Web_Ecosysteme.md)

- 26.1 Site officiel (mml-lang.org)
- 26.2 Playground Web
- 26.3 Documentation en ligne
- 26.4 Générateur MML
- 26.5 Validateur en ligne

### Chapitre 27 : Ressources et Références
📄 [Lire le chapitre](./Partie_VIII_Documentation_Ressources/Chapitre_27_Ressources_References.md)

- 27.1 Références RFC
- 27.2 Standards ISO/IEC
- 27.3 Recommandations ITU
- 27.4 Documentation cryptographique
- 27.5 Liens utiles

---

## PARTIE IX : FEUILLE DE ROUTE ET ÉVOLUTION

### Chapitre 28 : Feuille de Route MML
📄 [Lire le chapitre](./Partie_IX_Feuille_Route_Evolution/Chapitre_28_Feuille_Route_MML.md)

- 28.1 Version 1.0 → 3.0
- 28.2 Axes de développement
- 28.3 Calendrier de certification
- 28.4 Objectifs à long terme

### Chapitre 29 : Évolution et Extensions Futures
📄 [Lire le chapitre](./Partie_IX_Feuille_Route_Evolution/Chapitre_29_Evolution_Extensions_Futures.md)

- 29.1 Extensions prévisées
- 29.2 Compatibilité ascendante
- 29.3 Processus de révision
- 29.4 Gestion des versions

---

## ANNEXES

### Annexe A : Grammaire EBNF Complète
📄 [Lire l'annexe](./Annexes/Annexe_A_Grammaire_EBNF_Complete.md)

### Annexe B : Liste Complète des Balises MML
📄 [Lire l'annexe](./Annexes/Annexe_B_Liste_Balises_MML.md)

### Annexe C : Exemples de Messages MML
📄 [Lire l'annexe](./Annexes/Annexe_C_Exemples_Messages_MML.md)

### Annexe D : Mapping MML ↔ XML ↔ JSON
📄 [Lire l'annexe](./Annexes/Annexe_D_Mapping_MML_XML_JSON.md)

### Annexe E : Profils Cryptographiques
📄 [Lire l'annexe](./Annexes/Annexe_E_Profils_Cryptographiques.md)

### Annexe F : Checklist de Certification
📄 [Lire l'annexe](./Annexes/Annexe_F_Checklist_Certification.md)

### Annexe G : Glossaire
📄 [Lire l'annexe](./Annexes/Annexe_G_Glossaire.md)

### Annexe H : Références Normatives
📄 [Lire l'annexe](./Annexes/Annexe_H_References_Normatives.md)

---

## Documents Complémentaires

- [README.md](README.md) - Guide de navigation principal
- [INDEX.md](INDEX.md) - Index alphabétique complet
- [FAQ.md](FAQ.md) - Questions fréquentes
- [STRUCTURE.md](STRUCTURE.md) - État d'avancement du projet
- [AMELIORATIONS.md](AMELIORATIONS.md) - Liste des améliorations possibles

---

**Dernière mise à jour :** 2026

