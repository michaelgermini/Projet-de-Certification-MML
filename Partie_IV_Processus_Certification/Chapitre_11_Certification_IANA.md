# Chapitre 11 : Certification IANA

## 11.1 Rôle de l'IANA

### Mission et Responsabilités

L'**Internet Assigned Numbers Authority (IANA)** est l'organisme responsable de la coordination globale des identifiants uniques utilisés sur Internet. Elle gère les ressources critiques nécessaires au fonctionnement d'Internet.

### Domaines de Gestion

**1. Numéros de Ports**
- Ports de protocoles TCP/UDP
- Attribution de ports officiels
- Registre des ports assignés

**2. Types MIME (Media Types)**
- Types de contenu Internet
- Extensions de fichiers associées
- Encodages standardisés

**3. Codes de Caractères**
- Jeux de caractères
- Encodages de texte
- Standards Unicode

**4. Identifiants de Protocoles**
- Numéros de protocoles IP
- Identifiants de protocoles
- Paramètres de protocoles

**5. Noms de Domaines**
- Gestion de la racine DNS
- Délégation de TLD
- Coordination DNS globale

## 11.2 Enregistrement du Type MIME

### Type MIME pour MML

**Spécification Complète :**

**Type :** `application`  
**Sous-type :** `mml+xml`  
**Extension de fichier :** `.mml`  
**Encodage :** UTF-8  
**Paramètres requis :** Aucun  
**Paramètres optionnels :** Aucun

**Format Complet :**
```
application/mml+xml
```

### Justification du Type MIME

**Raison du Choix `application` :**
- MML est un format de données structuré
- Pas un type de média (image, audio, vidéo)
- Application générique appropriée

**Raison du Choix `mml+xml` :**
- Format basé sur XML
- Conformité avec convention `*-xml`
- Identification claire du format

**Raison de l'Extension `.mml` :**
- Court et mémorable
- Pas de conflit avec extensions existantes
- Identification immédiate du format

## 11.3 Processus d'Enregistrement

### Étapes du Processus

**1. Inclusion dans la RFC**
- Section IANA Considerations obligatoire
- Spécification complète du type MIME
- Justification et cas d'usage

**2. Révision IETF**
- Validation par les pairs
- Vérification de la conformité
- Approbation de la spécification

**3. Soumission IANA**
- Automatique lors de publication RFC
- Traitement par l'IANA
- Vérification des informations

**4. Enregistrement**
- Ajout dans le registre officiel
- Disponibilité publique
- Archivage permanent

### Section IANA Considerations dans la RFC

**Format Requis :**
```xml
<section anchor="iana" title="IANA Considerations">
    <t>
    This document requests the registration of the following media type:
    </t>
    
    <t>
    Type name: application
    </t>
    
    <t>
    Subtype name: mml+xml
    </t>
    
    <t>
    Required parameters: none
    </t>
    
    <t>
    Optional parameters: none
    </t>
    
    <t>
    Encoding considerations: binary
    </t>
    
    <t>
    Security considerations: See Section 6 of this document
    </t>
    
    <t>
    Interoperability considerations: None
    </t>
    
    <t>
    Published specification: This document
    </t>
    
    <t>
    Applications that use this media type: MML parsers and generators
    </t>
    
    <t>
    Fragment identifier considerations: N/A
    </t>
    
    <t>
    Person &amp; email address to contact for further information:
    [Author contact information]
    </t>
    
    <t>
    Intended usage: COMMON
    </t>
    
    <t>
    Restrictions on usage: None
    </t>
    
    <t>
    Author: [Author name]
    </t>
    
    <t>
    Change controller: IETF
    </t>
</section>
```

### Détails des Champs

**Type name :**
- Catégorie principale du type MIME
- Valeur : `application`

**Subtype name :**
- Identifiant spécifique du format
- Valeur : `mml+xml`

**Required parameters :**
- Paramètres obligatoires
- Valeur : `none` (aucun paramètre requis)

**Optional parameters :**
- Paramètres optionnels
- Valeur : `none` (aucun paramètre optionnel)

**Encoding considerations :**
- Considérations d'encodage
- Valeur : `binary` (données binaires)

**Security considerations :**
- Référence à la section sécurité
- Valeur : Référence à la section Security Considerations

**Interoperability considerations :**
- Considérations d'interopérabilité
- Valeur : `None` (pas de considérations spéciales)

**Published specification :**
- Spécification publiée
- Valeur : Référence au document RFC

**Applications that use this media type :**
- Applications utilisant ce type
- Valeur : `MML parsers and generators`

**Fragment identifier considerations :**
- Considérations d'identifiants de fragments
- Valeur : `N/A` (non applicable)

**Intended usage :**
- Usage prévu
- Valeur : `COMMON` (usage commun)

**Restrictions on usage :**
- Restrictions d'usage
- Valeur : `None` (aucune restriction)

**Change controller :**
- Contrôleur des changements
- Valeur : `IETF` (IETF contrôle les changements)

## 11.4 Références dans la RFC

### Intégration dans le Document

**Emplacement :**
- Section dédiée "IANA Considerations"
- Après "Security Considerations"
- Avant "References"

**Contenu :**
- Demande d'enregistrement formelle
- Spécification complète
- Justification technique

### Exemple Complet

```xml
<section anchor="iana" title="IANA Considerations">
    <t>
    This document requests the registration of the media type
    "application/mml+xml" in the "Media Types" registry.
    </t>
    
    <t>
    <list style="hanging">
        <t hangText="Type name:">application</t>
        <t hangText="Subtype name:">mml+xml</t>
        <t hangText="Required parameters:">none</t>
        <t hangText="Optional parameters:">none</t>
        <t hangText="Encoding considerations:">binary</t>
        <t hangText="Security considerations:">
        See <xref target="security"/> of this document.
        </t>
        <t hangText="Interoperability considerations:">None</t>
        <t hangText="Published specification:">
        <xref target="RFCXXXX"/>
        </t>
        <t hangText="Applications that use this media type:">
        MML parsers, generators, and applications that process
        Message Markup Language documents.
        </t>
        <t hangText="Fragment identifier considerations:">N/A</t>
        <t hangText="Person &amp; email address to contact for further information:">
        Michael Germini &lt;michael.germini@example.org&gt;
        </t>
        <t hangText="Intended usage:">COMMON</t>
        <t hangText="Restrictions on usage:">None</t>
        <t hangText="Author:">Michael Germini</t>
        <t hangText="Change controller:">IETF</t>
    </list>
    </t>
</section>
```

## 11.5 Registre IANA

### Accès au Registre

**URL du Registre :**
```
https://www.iana.org/assignments/media-types/
```

**Registre des Types MIME :**
```
https://www.iana.org/assignments/media-types/application/
```

### Format d'Enregistrement

**Après Enregistrement, l'entrée apparaîtra comme :**

```
Type: application
Subtype: mml+xml
Description: Message Markup Language
Reference: RFC XXXX
```

### Utilisation du Type MIME

**Dans les En-têtes HTTP :**
```
Content-Type: application/mml+xml; charset=utf-8
```

**Dans les En-têtes Email :**
```
Content-Type: application/mml+xml
Content-Disposition: attachment; filename="message.mml"
```

**Dans les Métadonnées de Fichier :**
- Identification automatique du format
- Association avec l'extension `.mml`
- Ouverture avec applications appropriées

## Conclusion du Chapitre

L'enregistrement IANA du type MIME `application/mml+xml` est essentiel pour l'adoption large du MML. Il permet l'identification standardisée du format dans tous les contextes Internet, facilitant l'interopérabilité et l'intégration dans les systèmes existants.

Le processus d'enregistrement est automatique lors de la publication de la RFC, garantissant une intégration harmonieuse dans l'écosystème Internet.

---

**Prochain Chapitre :** [Chapitre 12 : Certification ISO/IEC](./Chapitre_12_Certification_ISO_IEC.md)

