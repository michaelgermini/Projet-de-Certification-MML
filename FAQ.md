# FAQ - Questions Fréquentes sur la Certification MML

## Questions Générales

### Q1 : Qu'est-ce que le MML ?
**R :** Le MML (Message Markup Language) est un langage de balisage minimaliste conçu pour les communications structurées dans des environnements contraints (radio, IoT, réseaux d'urgence). Voir [Chapitre 1](../Partie_I_Introduction/Chapitre_01_Qu_est_ce_que_le_MML.md).

### Q2 : Pourquoi certifier le MML ?
**R :** La certification apporte crédibilité technique, interopérabilité garantie, adoption large et support institutionnel. Voir [Chapitre 1, section 1.3](../Partie_I_Introduction/Chapitre_01_Qu_est_ce_que_le_MML.md#13-pourquoi-certifier-le-mml).

### Q3 : Quels sont les différents profils MML ?
**R :** Il existe 4 profils principaux :
- **MML-C** : Profil Core (base)
- **MML-E** : Profil Emergency (urgence)
- **MML-S** : Profil Secure (sécurisé)
- **MMLC** : Format compressé

Voir [Partie III](../Partie_III_Profils_Specialises/).

## Questions Techniques

### Q4 : Quelle est la différence entre MML et XML/JSON ?
**R :** Le MML est plus léger, plus robuste aux erreurs et optimisé pour canaux contraints. Voir [Annexe D](../Annexes/Annexe_D_Mapping_MML_XML_JSON.md) pour comparaisons détaillées.

### Q5 : Comment valider un message MML ?
**R :** Utilisez le validateur officiel : `mml-validate message.mml`. Voir [Chapitre 16](../Partie_V_Validation_Tests/Chapitre_16_Validateur_MML_Officiel.md).

### Q6 : Quels algorithmes cryptographiques sont supportés ?
**R :** SHA-256 (intégrité), Ed25519/ECDSA P-256 (signatures), AES-256-GCM (chiffrement). Voir [Chapitre 5](../Partie_II_Specifications_Techniques/Chapitre_05_Securite_Integrite.md) et [Annexe E](../Annexes/Annexe_E_Profils_Cryptographiques.md).

### Q7 : Comment compresser un message MML ?
**R :** Utilisez MMLC : `mml-compress message.mml -o message.mmlc`. Voir [Chapitre 9](../Partie_III_Profils_Specialises/Chapitre_09_MMLC_Compressed.md).

## Questions sur la Certification

### Q8 : Comment soumettre un Internet-Draft à l'IETF ?
**R :** Le processus complet est détaillé dans [Chapitre 10](../Partie_IV_Processus_Certification/Chapitre_10_Certification_IETF_RFC.md#102-processus-internet-draft).

### Q9 : Combien de temps prend la certification IETF ?
**R :** Généralement 6-18 mois de l'Internet-Draft à la RFC. Voir [Chapitre 10, section 10.5](../Partie_IV_Processus_Certification/Chapitre_10_Certification_IETF_RFC.md#105-passage-internet-draft--rfc-standards-track).

### Q10 : Quels sont les coûts de certification ?
**R :** Les coûts varient selon l'organisme. IETF/IANA sont généralement gratuits, ISO peut avoir des frais. Voir [Chapitre 12, section 12.5](../Partie_IV_Processus_Certification/Chapitre_12_Certification_ISO_IEC.md#125-processus-de-normalisation-iso).

## Questions d'Implémentation

### Q11 : Quelles bibliothèques sont disponibles ?
**R :** Bibliothèques officielles en Python, Go, Rust, JavaScript et C++. Voir [Chapitre 19](../Partie_VI_Implementation_Ecosysteme/Chapitre_19_Bibliotheques_Implementations.md).

### Q12 : Comment intégrer MML dans mon application ?
**R :** Consultez [Chapitre 20](../Partie_VI_Implementation_Ecosysteme/Chapitre_20_Integration_Systemes.md) pour l'intégration dans différents systèmes.

### Q13 : MML fonctionne-t-il sur radio HF ?
**R :** Oui, particulièrement avec MMLC pour réduire la taille. Voir [Chapitre 9](../Partie_III_Profils_Specialises/Chapitre_09_MMLC_Compressed.md#95-cas-dusage).

## Questions sur les Cas d'Usage

### Q14 : MML peut-il être utilisé pour les communications d'urgence ?
**R :** Oui, c'est l'usage principal du profil MML-E. Voir [Chapitre 7](../Partie_III_Profils_Specialises/Chapitre_07_MML_E_Emergency_Profile.md) et [Chapitre 22](../Partie_VII_Cas_Usage_Deploiements/Chapitre_22_Communications_Urgence.md).

### Q15 : MML est-il adapté à l'IoT ?
**R :** Oui, particulièrement avec MMLC pour réduire consommation. Voir [Chapitre 23](../Partie_VII_Cas_Usage_Deploiements/Chapitre_23_IoT_Capteurs.md).

### Q16 : MML peut-il être utilisé en environnement militaire ?
**R :** Oui, avec le profil MML-S pour sécurité renforcée. Voir [Chapitre 8](../Partie_III_Profils_Specialises/Chapitre_08_MML_S_Secure_Profile.md) et [Chapitre 24](../Partie_VII_Cas_Usage_Deploiements/Chapitre_24_Defense_Securite.md).

## Questions sur la Sécurité

### Q17 : Comment gérer les clés cryptographiques ?
**R :** Voir [Chapitre 8, section 8.5](../Partie_III_Profils_Specialises/Chapitre_08_MML_S_Secure_Profile.md#85-bonnes-pratiques-cryptographiques).

### Q18 : MML est-il conforme FIPS 140-3 ?
**R :** MML-S peut s'intégrer dans systèmes FIPS 140-3. Voir [Chapitre 14](../Partie_IV_Processus_Certification/Chapitre_14_Certification_NIST_FIPS.md#142-intégration-dans-systèmes-fips-140-3).

## Questions sur l'Évolution

### Q19 : Quelle est la feuille de route MML ?
**R :** Voir [Chapitre 28](../Partie_IX_Feuille_Route_Evolution/Chapitre_28_Feuille_Route_MML.md).

### Q20 : Y aura-t-il des versions futures incompatibles ?
**R :** Non, compatibilité ascendante garantie. Voir [Chapitre 29, section 29.2](../Partie_IX_Feuille_Route_Evolution/Chapitre_29_Evolution_Extensions_Futures.md#292-compatibilité-ascendante).

## Questions de Dépannage

### Q21 : Mon message MML est rejeté, pourquoi ?
**R :** Vérifiez avec `mml-validate --strict`. Erreurs courantes : attributs manquants, format timestamp invalide, structure incorrecte. Voir [Chapitre 16](../Partie_V_Validation_Tests/Chapitre_16_Validateur_MML_Officiel.md).

### Q22 : Comment convertir MML vers JSON ?
**R :** Utilisez `mml-convert message.mml --to json`. Voir [Annexe D](../Annexes/Annexe_D_Mapping_MML_XML_JSON.md).

### Q23 : Le checksum est invalide, que faire ?
**R :** Vérifiez que le message n'a pas été modifié. Le checksum couvre tout le `<BODY>` sauf lui-même. Voir [Chapitre 5, section 5.2](../Partie_II_Specifications_Techniques/Chapitre_05_Securite_Integrite.md#52-intégrité--sha-256-pour-checksum).

---

**Retour :** [README.md](README.md) | **Index :** [INDEX.md](INDEX.md)

