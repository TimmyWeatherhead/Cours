---
titre: Progression en conception industrielle, du besoin à la production
niveau: avance
tags: [parcours, progression, conception, industrie]
ordre: 1
resume: Les 52 cours de conception industrielle dans l'ordre de lecture, fil par fil, avec ce que chacun apprend à faire et par où commencer selon votre question.
---

> Une histoire principale relie les cours : l'entreprise fictive **AeroRive** veut une **cellule robotisée de palettisation**. On part de son besoin, on choisit et on décrit une solution, puis on l'installe dans l'atelier.

# Les six fils rouges

```mermaid
flowchart TB
    F1["Fil 1 · Le besoin<br/>à quoi ça doit servir"] --> F2["Fil 2 · La technique<br/>comment ça marche,<br/>comment ça peut échouer"]
    F2 --> F3["Fil 3 · L'intégration<br/>chantier, essais,<br/>réception"]
    F3 --> F4["Fil 4 · La production<br/>flux et qualité"]
    F3 --> F5["Fil 5 · Le calcul<br/>signaux, énergie,<br/>robots"]
    F3 --> F6["Fil 6 · La matière<br/>acier, chaleur,<br/>courant, bruit"]
```

# Fil 1 · Analyse fonctionnelle du besoin

On décrit ce que le produit doit faire, sans parler de solution.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Le besoin et sa validation : la bête à cornes](../fil-1-analyse-besoin/besoin-bete-a-cornes.md) | BAC+1 | Énoncer un besoin et vérifier qu'il est réel |
| 2 | [Le milieu extérieur et le diagramme pieuvre](../fil-1-analyse-besoin/milieu-exterieur-pieuvre.md) | BAC+1 | Lister ce qui entoure le produit, à chaque étape de sa vie |
| 3 | [Les fonctions de service et leur hiérarchie](../fil-1-analyse-besoin/fonctions-de-service.md) | BAC+1 | Écrire les fonctions attendues et les classer par importance |
| 4 | [Critères, niveaux et flexibilité](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md) | BAC+2 | Chiffrer chaque fonction : critère, niveau, marge de négociation |
| 5 | [Le cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) | BAC+2 | Rédiger le cahier des charges et comparer les offres |

# Fil 2 · Analyse fonctionnelle technique

La solution est choisie : on décrit comment elle marche, puis comment elle peut échouer.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [De la fonction de service à la fonction technique](../fil-2-analyse-technique/analyse-fonctionnelle-interne.md) | BAC+2 | Relier chaque fonction attendue aux organes qui l'assurent |
| 2 | [Le diagramme FAST](../fil-2-analyse-technique/diagramme-fast.md) | BAC+2 | Passer d'une fonction aux solutions, par « comment ? » et « pourquoi ? » |
| 3 | [SADT et IDEF0 : modéliser les activités](../fil-2-analyse-technique/sadt-idef0.md) | BAC+2 | Décrire les activités d'un système et les découper |
| 4 | [Le diagramme de blocs : flux et interfaces](../fil-2-analyse-technique/diagramme-de-blocs.md) | BAC+2 | Montrer les flux et spécifier les interfaces |
| 5 | [Des fonctions techniques à l'AMDEC](../fil-2-analyse-technique/vers-amdec.md) | BAC+3 | Classer les défaillances d'une conception et choisir les actions |
| 6 | [AMDEC procédé : maîtriser les risques d'une fabrication](../fil-2-analyse-technique/amdec-processus-fabrication.md) | BAC+3 | Classer les défaillances d'une fabrication et bâtir le plan de contrôle |

# Fil 3 · Acquisition et intégration d'un moyen neuf

Une demande arrive : on la vérifie, on consulte les fournisseurs, puis on prépare l'arrivée de la machine, on l'essaie et on la réceptionne. Les deux premiers cours suivent une autre entreprise inventée, la fonderie **Alucast**, qui doit sécuriser un poste de contrôle.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Réceptionner une demande de moyen industriel](../fil-3-acquisition-et-integration/reception-demande-moyen.md) | BAC+3 | Trier une demande, vérifier sa cause et décider de lancer ou non |
| 2 | [Consulter les fournisseurs avec des exigences vérifiables](../fil-3-acquisition-et-integration/exigences-consultation-fournisseurs.md) | BAC+3 | Écrire des exigences qu'un essai tranche et comparer les offres loyalement |
| 3 | [AMDEC du moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md) | BAC+3 | Préparer le chantier, conduire les essais et prononcer la réception |
| 4 | [Sécurité des machines et marquage CE](../fil-3-acquisition-et-integration/securite-machine-marquage-ce.md) | BAC+3 | Relire l'analyse des risques, la déclaration et la notice, puis contrôler la machine |
| 5 | [Prévention d'un chantier en entreprise](../fil-3-acquisition-et-integration/prevention-chantier.md) | BAC+3 | Préparer l'intervention d'une entreprise extérieure et consigner les énergies |
| 6 | [Préparer la maintenance d'un moyen neuf](../fil-3-acquisition-et-integration/maintenance-moyen-neuf.md) | BAC+3 | Obtenir le dossier technique, le plan préventif, les pièces et la formation |
| 7 | [Cybersécurité d'une machine connectée](../fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md) | BAC+3 | Demander et vérifier le réseau, les comptes, les mises à jour et les sauvegardes |
| 8 | [Bâtiment, réseaux et protection d'un site](../fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md) | BAC+3 | Demander les études du sol, de l'amiante et de l'incendie, puis relire les épreuves et les plans |
| 9 | [Démonter, louer et déplacer un moyen](../fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md) | BAC+3 | Écrire un constat, comparer une location et un achat, lever, attacher et remettre en service |
| 10 | [Arrêter, céder ou éliminer un moyen](../fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md) | BAC+3 | Comparer quatre issues, écrire l'acte de cession et réunir les preuves d'élimination |
| 11 | [Mettre en conformité une machine en service](../fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md) | BAC+3 | Relever et classer les écarts, protéger tout de suite et tenir un plan d'action |
| 12 | [Ergonomie d'un poste de travail](../fil-3-acquisition-et-integration/ergonomie-poste-travail.md) | BAC+3 | Mesurer masses, gestes et postures, puis choisir et essayer une aide |
| 13 | [Calculer la capacité d'une ligne](../fil-3-acquisition-et-integration/calculer-capacite-ligne.md) | BAC+3 | Trouver le poste qui limite, calculer son rendement et compter les machines |
| 14 | [Implanter un atelier](../fil-3-acquisition-et-integration/implanter-un-atelier.md) | BAC+3 | Comparer des plans par les distances et garder les largeurs de passage |
| 15 | [Automatismes d'une machine](../fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md) | BAC+2 | Lire un Grafcet, écrire un cycle et prévoir les modes de marche et d'arrêt |
| 16 | [Fiabilité des commandes de sécurité](../fil-3-acquisition-et-integration/fiabilite-commandes-securite.md) | BAC+4 | Fixer le niveau de fiabilité d'un circuit d'arrêt et le vérifier par le calcul |
| 17 | [Qualifier un moyen de production](../fil-3-acquisition-et-integration/qualifier-moyen-production.md) | BAC+4 | Prouver qu'une machine produit bon, dans la durée, et fixer la taille des essais |
| 18 | [Programmer un automate](../fil-3-acquisition-et-integration/programmer-automate-langages.md) | BAC+2 | Écrire un programme simple, garder un ordre en mémoire, compter des pièces et lire un capteur |
| 19 | [Réseaux industriels et supervision](../fil-3-acquisition-et-integration/reseaux-industriels-supervision.md) | BAC+2 | Calculer l'âge d'une valeur affichée, lire une table d'échange et prévoir une coupure |
| 20 | [Maintenance prévisionnelle](../fil-3-acquisition-et-integration/maintenance-previsionnelle.md) | BAC+4 | Prévoir une date de panne avec sa fourchette, et compter les fausses alarmes |
| 21 | [Jumeau numérique d'une machine](../fil-3-acquisition-et-integration/jumeau-numerique.md) | BAC+5 | Construire un modèle simple, le corriger avec une mesure et repérer une dérive |
| 22 | [Suivre la fabrication chez le fournisseur](../fil-3-acquisition-et-integration/suivre-fabrication-fournisseur.md) | BAC+4 | Placer des contrôles, mesurer un avancement prouvé et prévoir la vraie date |
| 23 | [Documents et preuves d'une machine achetée](../fil-3-acquisition-et-integration/documents-preuves-acquisition.md) | BAC+4 | Demander les bons documents, juger une preuve et suivre un changement |

# Fil 4 · Flux et qualité en production

La machine tourne. Il reste à lui donner le bon travail, dans le bon ordre, et à empêcher les défauts de revenir. Les exemples prennent des entreprises inventées.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Prévoir la demande](../fil-4-flux-et-qualite/prevision-demande.md) | BAC+3 | Comparer trois méthodes sur le passé et fixer un stock de sécurité |
| 2 | [Ordonnancer un atelier](../fil-4-flux-et-qualite/ordonnancer-un-atelier.md) | BAC+3 | Choisir une règle de priorité et ranger des pièces sur deux machines |
| 3 | [Plans d'expériences](../fil-4-flux-et-qualite/plans-experiences.md) | BAC+3 | Trouver un réglage en peu d'essais et repérer deux facteurs qui agissent ensemble |
| 4 | [Coût rendu, transport et entrepôt](../fil-4-flux-et-qualite/cout-rendu-transport-entrepot.md) | BAC+3 | Comparer deux offres à l'arrivée, douane et délai compris |
| 5 | [Résoudre un problème en 8D](../fil-4-flux-et-qualite/resoudre-probleme-8d.md) | BAC+3 | Protéger le client, prouver la cause et prouver que l'action marche |

# Fil 5 · Signaux, énergie et robots

Ce fil ouvre le capot. Il donne les calculs qui expliquent une vibration, un réglage, un variateur, un robot ou un refroidissement.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Du signal au spectre](../fil-5-signaux-energie-robots/signal-spectre-fourier.md) | BAC+3 | Régler une mesure de vibration et lire quelles pièces parlent |
| 2 | [Fonction de transfert et Laplace](../fil-5-signaux-energie-robots/fonction-transfert-laplace.md) | BAC+3 | Prévoir si une machine réglée se calme, oscille ou s'emballe |
| 3 | [Électronique de puissance](../fil-5-signaux-energie-robots/electronique-puissance.md) | BAC+3 | Choisir un hacheur ou un variateur, et vérifier sa chaleur et son freinage |
| 4 | [Géométrie d'un robot](../fil-5-signaux-energie-robots/geometrie-robot.md) | BAC+3 | Passer des angles à la pince, et lire une fiche technique de robot |
| 5 | [Simuler la chaleur dans une pièce](../fil-5-signaux-energie-robots/equation-chaleur-simulation.md) | BAC+3 | Choisir le bon modèle, découper en cases et vérifier une simulation |
| 6 | [Motoriser un axe](../fil-5-signaux-energie-robots/motoriser-un-axe.md) | BAC+2 | Choisir un moteur et un réducteur, phase par phase |
| 7 | [Représentation d'état](../fil-5-signaux-energie-robots/representation-d-etat.md) | BAC+3 | Régler un axe avec sa position et sa vitesse, et deviner ce que l'on ne mesure pas |

# Fil 6 · Matière, énergie et bruit d'atelier

Ce fil regarde ce que la machine reçoit et ce qu'elle rejette : du métal, de la chaleur, du courant et du bruit.

| Ordre | Cours | Classe | Ce qu'on sait faire à la fin |
|---|---|---|---|
| 1 | [Traitements thermiques des aciers](../fil-6-matiere-et-energie/traitements-thermiques-aciers.md) | BAC+2 | Choisir trempe, revenu, recuit ou cémentation, et régler un revenu |
| 2 | [Choisir un matériau avec un calcul](../fil-6-matiere-et-energie/choisir-un-materiau.md) | BAC+2 | Trouver le bon critère et comparer masse, taille et prix |
| 3 | [Pompe à chaleur et rendement](../fil-6-matiere-et-energie/pompe-a-chaleur-et-rendement.md) | BAC+3 | Calculer la limite d'une machine thermique et chiffrer une récupération de chaleur |
| 4 | [Transformateur et réseau](../fil-6-matiere-et-energie/transformateur-et-reseau.md) | BAC+3 | Calculer un courant, corriger un facteur de puissance et choisir un transformateur |
| 5 | [Bruit dans l'atelier](../fil-6-matiere-et-energie/bruit-atelier.md) | BAC+3 | Additionner des niveaux sonores et calculer une exposition |
| 6 | [Échangeur de chaleur](../fil-6-matiere-et-energie/echangeur-de-chaleur.md) | BAC+3 | Calculer une surface et repérer un appareil encrassé |

# Par où commencer

| Votre question | Commencez par |
|---|---|
| Je découvre l'analyse fonctionnelle | [La bête à cornes](../fil-1-analyse-besoin/besoin-bete-a-cornes.md) |
| Je reçois une demande de machine | [Réceptionner une demande](../fil-3-acquisition-et-integration/reception-demande-moyen.md) |
| Je dois consulter des fournisseurs | [Le cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md), puis [Consulter les fournisseurs](../fil-3-acquisition-et-integration/exigences-consultation-fournisseurs.md) |
| La machine est commandée et je veux tenir la date | [Suivre la fabrication chez le fournisseur](../fil-3-acquisition-et-integration/suivre-fabrication-fournisseur.md) |
| Le dossier de la machine est épais et je dois signer | [Documents et preuves d'une machine achetée](../fil-3-acquisition-et-integration/documents-preuves-acquisition.md) |
| Je dois expliquer comment marche une machine | [Le diagramme FAST](../fil-2-analyse-technique/diagramme-fast.md) |
| Je dois réduire les risques d'une fabrication | [L'AMDEC procédé](../fil-2-analyse-technique/amdec-processus-fabrication.md) |
| Je réceptionne une machine neuve | [Chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md), puis [Sécurité et marquage CE](../fil-3-acquisition-et-integration/securite-machine-marquage-ce.md) |
| Une entreprise extérieure vient travailler chez nous | [Prévention d'un chantier](../fil-3-acquisition-et-integration/prevention-chantier.md) |
| Je veux que nos équipes sachent réparer la machine | [Préparer la maintenance](../fil-3-acquisition-et-integration/maintenance-moyen-neuf.md) |
| La machine sera reliée au réseau | [Cybersécurité d'une machine connectée](../fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md) |
| Je pose une machine dans un ancien bâtiment | [Bâtiment, réseaux et protection d'un site](../fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md) |
| Je dois louer, déménager ou déclarer un sinistre | [Démonter, louer et déplacer un moyen](../fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md) |
| Une vieille machine prend de la place | [Arrêter, céder ou éliminer un moyen](../fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md) |
| Une machine ancienne me semble dangereuse | [Mettre en conformité une machine en service](../fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md) |
| On me demande un bras de levage | [Ergonomie d'un poste de travail](../fil-3-acquisition-et-integration/ergonomie-poste-travail.md) |
| La ligne doit produire plus | [Calculer la capacité d'une ligne](../fil-3-acquisition-et-integration/calculer-capacite-ligne.md) |
| Je dois placer des machines dans un atelier | [Implanter un atelier](../fil-3-acquisition-et-integration/implanter-un-atelier.md) |
| Je dois décrire le cycle d'une machine | [Automatismes d'une machine](../fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md) |
| Je dois lire ou contrôler le programme d'un automate | [Programmer un automate](../fil-3-acquisition-et-integration/programmer-automate-langages.md) |
| Je dois relier une machine à une supervision | [Réseaux industriels et supervision](../fil-3-acquisition-et-integration/reseaux-industriels-supervision.md) |
| Je dois prévoir une panne avant qu'elle arrive | [Maintenance prévisionnelle](../fil-3-acquisition-et-integration/maintenance-previsionnelle.md) |
| On me propose un jumeau numérique | [Jumeau numérique d'une machine](../fil-3-acquisition-et-integration/jumeau-numerique.md) |
| Je dois dire combien commander le mois prochain | [Prévoir la demande](../fil-4-flux-et-qualite/prevision-demande.md) |
| Trop de commandes attendent la même machine | [Ordonnancer un atelier](../fil-4-flux-et-qualite/ordonnancer-un-atelier.md) |
| Je cherche le bon réglage d'une machine | [Plans d'expériences](../fil-4-flux-et-qualite/plans-experiences.md) |
| Un fournisseur lointain est moins cher | [Coût rendu, transport et entrepôt](../fil-4-flux-et-qualite/cout-rendu-transport-entrepot.md) |
| Un client me renvoie des pièces | [Résoudre un problème en 8D](../fil-4-flux-et-qualite/resoudre-probleme-8d.md) |
| Une machine vibre et je cherche quelle pièce | [Du signal au spectre](../fil-5-signaux-energie-robots/signal-spectre-fourier.md) |
| Mon four ou mon axe oscille | [Fonction de transfert et Laplace](../fil-5-signaux-energie-robots/fonction-transfert-laplace.md) |
| Je dois faire varier la vitesse d'un moteur | [Électronique de puissance](../fil-5-signaux-energie-robots/electronique-puissance.md) |
| Je dois choisir ou placer un robot | [Géométrie d'un robot](../fil-5-signaux-energie-robots/geometrie-robot.md) |
| Je dois savoir quand une pièce sera froide | [Simuler la chaleur dans une pièce](../fil-5-signaux-energie-robots/equation-chaleur-simulation.md) |
| Une pièce casse, ou le plan demande une dureté | [Traitements thermiques des aciers](../fil-6-matiere-et-energie/traitements-thermiques-aciers.md) |
| Je dois alléger une pièce | [Choisir un matériau avec un calcul](../fil-6-matiere-et-energie/choisir-un-materiau.md) |
| Je veux réduire la facture de chauffage | [Pompe à chaleur et rendement](../fil-6-matiere-et-energie/pompe-a-chaleur-et-rendement.md) |
| Je dois raccorder une machine puissante | [Transformateur et réseau](../fil-6-matiere-et-energie/transformateur-et-reseau.md) |
| L'atelier est trop bruyant | [Bruit dans l'atelier](../fil-6-matiere-et-energie/bruit-atelier.md) |
| Je dois choisir un moteur pour un axe | [Motoriser un axe](../fil-5-signaux-energie-robots/motoriser-un-axe.md) |
| Un réglage classique ne suffit plus | [Représentation d'état](../fil-5-signaux-energie-robots/representation-d-etat.md) |
| Mon refroidisseur faiblit, ou je jette de l'eau chaude | [Échangeur de chaleur](../fil-6-matiere-et-energie/echangeur-de-chaleur.md) |
| Je dois juger un circuit de sécurité | [Fiabilité des commandes de sécurité](../fil-3-acquisition-et-integration/fiabilite-commandes-securite.md) |
| Je dois prouver qu'une machine produit bon | [Qualifier un moyen de production](../fil-3-acquisition-et-integration/qualifier-moyen-production.md) |

# Les liens avec les autres matières

- **Chiffrer et acheter** : [négociation et coût complet](../../management-de-projet/fil-1-predictif/negociation-cout-complet.md), [rentabilité d'un investissement](../../management-de-projet/fil-4-pilotage/rentabilite-investissement.md).
- **Piloter le projet** : [contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md), [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md), [risques](../../management-de-projet/fil-4-pilotage/risques.md).
- **Dimensionner les pièces** : [progression en résistance des matériaux](../../resistance-des-materiaux/parcours/progression.md).
- **Coter et contrôler** : [cotes limites et tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md), premier cours du fil 7 de mathématiques.
