# Profils métier

Ce fichier sert à la page **Métiers** du site : le visiteur choisit un secteur, une fonction et un poste, et le site lui montre les cours utiles, dans l'ordre où les lire (feuille de route) et reliés par leurs prérequis (graphe en couches).

Une entrée par choix possible, sous un titre qui dit son genre :

- `## Secteur : Nom`, `## Fonction : Nom` ou `## Poste : Nom` ;
- `famille` (fonctions seulement) : le grand domaine qui regroupe les fonctions dans le menu, par exemple Industrie ou Numérique ;
- `sous-famille` (fonctions seulement, facultatif) : le sous-domaine dans la famille, par exemple Besoin, Acquisition ou Production dans Industrie ;
- `description` : une phrase qui présente le choix ;
- `classe visée` (postes seulement, facultatif) : la classe la plus haute attendue pour ce poste, une des `classes` de `index.md` ; un cours essentiel plus difficile est remplacé par ses prérequis ;
- `cours` : un lien vers un cours essentiel, un par ligne ; le site ajoute lui-même les cours à lire avant (« Vient de ») ;
- `à venir` : le nom d'un cours qui n'est pas encore écrit, un par ligne ; il est montré en pointillé.

Le vérificateur (`tools/check_format.py`) contrôle ce format et que chaque lien mène à un cours.

## Secteur : Aéronautique

- description : Pièces de sécurité, tolérances serrées, traçabilité et maintenance programmée.
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)

## Secteur : Automobile

- description : Grandes séries, cadences élevées et maîtrise statistique des procédés.
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)

## Secteur : Ferroviaire

- description : Matériel roulant à longue durée de vie, maintenance et disponibilité.
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)

## Secteur : Énergie

- description : Production et réseaux, machines tournantes et régimes transitoires.
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)

## Secteur : Agroalimentaire

- description : Lignes de conditionnement, hygiène, contrôle des lots.
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Statistiques descriptives](mathematiques/fil-4-statistiques/statistiques-descriptives.md)

## Secteur : ESN, services numériques

- description : Prestations chez des clients, au forfait ou en régie.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)

## Fonction : Acquisition de moyens industriels

- famille : Industrie
- sous-famille : Besoin
- description : Traduit le besoin de la production en cahier des charges, consulte les fournisseurs, suit la fabrication et réceptionne les machines, robots et lignes neufs ou rénovés, sûrs et conformes.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Parties prenantes](management-de-projet/fil-1-predictif/parties-prenantes.md)
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Cycle en V](management-de-projet/fil-1-predictif/cycle-en-v.md)
- cours : [Stage-Gate](management-de-projet/fil-1-predictif/stage-gate.md)
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Estimation](management-de-projet/fil-4-pilotage/estimation.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Portefeuille de projets](management-de-projet/fil-4-pilotage/portefeuille.md)
- cours : [Lean Six Sigma](management-de-projet/fil-3-qualite-lean/lean-six-sigma.md)
- cours : [Files d'attente](mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Décision de conformité](mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)
- cours : [Le besoin et sa validation](conception-industrielle/fil-1-analyse-besoin/besoin-bete-a-cornes.md)
- cours : [Le cahier des charges fonctionnel](conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md)
- à venir : Sécurité des machines et marquage CE
- cours : [AMDEC procédé](conception-industrielle/fil-2-analyse-technique/amdec-processus-fabrication.md)
- cours : [AMDEC du moyen neuf, chantier et réception](conception-industrielle/fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)
- à venir : Rentabilité d'un investissement (coût global, temps de retour, VAN)

## Fonction : Achats industriels

- famille : Industrie
- sous-famille : Acquisition
- description : Choisit les fournisseurs, négocie les prix et les délais, rédige et suit les contrats d'achat.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Parties prenantes](management-de-projet/fil-1-predictif/parties-prenantes.md)
- cours : [Estimation](management-de-projet/fil-4-pilotage/estimation.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Statistiques descriptives](mathematiques/fil-4-statistiques/statistiques-descriptives.md)
- à venir : Négociation et coût complet d'achat

## Fonction : Approvisionnement et logistique

- famille : Industrie
- sous-famille : Acquisition
- description : Commande au bon moment et en bonne quantité, gère les stocks et les flux jusqu'aux postes de travail.
- cours : [Kanban](management-de-projet/fil-2-agilite/kanban.md)
- cours : [Lean](management-de-projet/fil-3-qualite-lean/lean.md)
- cours : [Proportionnalité et fonctions](mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- cours : [Statistiques descriptives](mathematiques/fil-4-statistiques/statistiques-descriptives.md)
- cours : [Loi normale et échantillonnage](mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md)
- cours : [Lot économique de Wilson](mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md)
- cours : [Plus court chemin (Dijkstra)](mathematiques/fil-6-graphes-reseaux/graphes-pondere-dijkstra.md)
- à venir : Calcul des besoins (MRP)

## Fonction : Qualité fournisseurs

- famille : Industrie
- sous-famille : Acquisition
- description : Qualifie les fournisseurs, contrôle les lots reçus et les fait progresser.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Décision de conformité](mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)
- cours : [Kaizen](management-de-projet/fil-3-qualite-lean/kaizen.md)
- à venir : Plans d'échantillonnage pour le contrôle de réception

## Fonction : Méthodes

- famille : Industrie
- sous-famille : Production
- description : Prépare la fabrication : gammes, posages, temps, choix des machines.
- cours : [Repères et vecteurs](mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- cours : [Torseurs et statique](mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- cours : [Trigonométrie du triangle](mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Courbes paramétrées](mathematiques/fil-2-geometrie-vecteurs/courbes-parametrees.md)
- cours : [Formule de Taylor](mathematiques/fil-1-linearite/formule-taylor.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Ordonnancement PERT](mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md)
- cours : [Programmation linéaire](mathematiques/fil-6-graphes-reseaux/programmation-lineaire.md)
- cours : [Files d'attente](mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md)
- cours : [Chaînes de cotes](mathematiques/fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md)
- cours : [Tolérancement ISO 1101](mathematiques/fil-7-dimensionnel/tolerancement-geometrique-iso-1101.md)
- cours : [État de surface](mathematiques/fil-7-dimensionnel/etat-surface-rugosite.md)

## Fonction : Maintenance

- famille : Industrie
- sous-famille : Production
- description : Garde les machines en état : préventif, diagnostic, dépannage.
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Transmissions et vibrations](mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Moindres carrés](mathematiques/fil-5-algorithmique/moindres-carres.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)

## Fonction : Outillage

- famille : Industrie
- sous-famille : Production
- description : Conçoit et réalise les outillages, moules et montages.
- cours : [Géométrie dans l'espace](mathematiques/fil-2-geometrie-vecteurs/geometrie-espace.md)
- cours : [Torseurs et statique](mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- cours : [Torseur de cohésion](resistance-des-materiaux/fil-1-bases/torseur-cohesion.md)
- cours : [Contraintes normales en flexion](resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md)
- cours : [Déformée et flèche d'une poutre](resistance-des-materiaux/fil-2-flexion/deformee-fleche.md)

## Fonction : Réglage machine

- famille : Industrie
- sous-famille : Production
- description : Règle et met au point les machines pour produire des pièces bonnes.
- cours : [Trigonométrie du triangle](mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- cours : [Repères et vecteurs](mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- cours : [Tolérances et cotes limites](mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md)
- cours : [État de surface](mathematiques/fil-7-dimensionnel/etat-surface-rugosite.md)

## Fonction : Programmation machine-outil

- famille : Industrie
- sous-famille : Production
- description : Écrit et optimise les programmes des machines à commande numérique.
- cours : [Courbes paramétrées](mathematiques/fil-2-geometrie-vecteurs/courbes-parametrees.md)
- cours : [Formule de Taylor](mathematiques/fil-1-linearite/formule-taylor.md)
- cours : [Radians et cercle trigonométrique](mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md)
- cours : [Changement de base](mathematiques/fil-2-geometrie-vecteurs/changement-de-base-complexes.md)

## Fonction : Automatisme

- famille : Industrie
- sous-famille : Production
- description : Programme les automates et les régulations des lignes.
- cours : [Dichotomie](mathematiques/fil-5-algorithmique/dichotomie.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Python : objets](informatique/python/poo.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)

## Fonction : Électricité

- famille : Industrie
- sous-famille : Production
- description : Installe et dépanne les équipements électriques des machines.
- cours : [Nombres complexes](mathematiques/fil-3-trigonometrie/nombres-complexes.md)
- cours : [Transmissions et vibrations](mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)

## Fonction : Qualité

- famille : Industrie
- sous-famille : Production
- description : Mesure, contrôle et fait progresser la qualité des produits.
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Binomiale](mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md)
- cours : [Budget d'incertitude GUM](mathematiques/fil-7-dimensionnel/incertitude-gum-budget.md)
- cours : [Incertitude sur MMT](mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md)
- cours : [Décision de conformité](mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)
- cours : [Tolérancement ISO 1101](mathematiques/fil-7-dimensionnel/tolerancement-geometrique-iso-1101.md)
- cours : [Contrôle géométrique sur MMT](mathematiques/fil-7-dimensionnel/controle-geometrique-mmt.md)

## Fonction : Applications métier

- famille : Numérique
- description : Informatique de gestion : analyse, conception et développement d'applications.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [UML 2](informatique/uml/uml2-par-la-pratique.md)
- cours : [Design patterns](informatique/design-patterns/design-patterns.md)
- cours : [Langage omniprésent et contextes](informatique/conception-logicielle/ddd-langage-et-contextes.md)
- cours : [Entités, objets-valeurs, agrégats](informatique/conception-logicielle/entites-objets-valeurs-agregats.md)
- cours : [Tests d'abord](informatique/conception-logicielle/tests-d-abord.md)
- cours : [Architecture hexagonale](informatique/conception-logicielle/architecture-hexagonale.md)
- cours : [HTTP et API REST](informatique/developpement-web/http-api-rest.md)
- cours : [Bases relationnelles et SQL](informatique/bases-de-donnees/bases-relationnelles-sql.md)

## Fonction : Web design

- famille : Numérique
- description : Conçoit des sites clairs, accessibles et agréables.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- cours : [HTML sémantique](informatique/developpement-web/html-semantique.md)
- cours : [CSS et mise en page](informatique/developpement-web/css-mise-en-page.md)
- cours : [Accessibilité et RGAA](informatique/developpement-web/accessibilite-rgaa.md)
- cours : [HTTP et API REST](informatique/developpement-web/http-api-rest.md)

## Fonction : Bases de données

- famille : Numérique
- description : Modélise, interroge et administre les données.
- cours : [UML 2](informatique/uml/uml2-par-la-pratique.md)
- cours : [Probabilités](mathematiques/fil-4-statistiques/probabilites-simples.md)
- cours : [Bases relationnelles et SQL](informatique/bases-de-donnees/bases-relationnelles-sql.md)
- cours : [Entités, objets-valeurs, agrégats](informatique/conception-logicielle/entites-objets-valeurs-agregats.md)

## Fonction : Développement avec l'IA

- famille : Numérique
- description : Développe en s'appuyant sur des assistants d'IA.
- cours : [Python : objets](informatique/python/poo.md)
- cours : [Tests d'abord](informatique/conception-logicielle/tests-d-abord.md)
- cours : [Architecture hexagonale](informatique/conception-logicielle/architecture-hexagonale.md)
- cours : [Algèbre linéaire](mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md)
- cours : [Moindres carrés](mathematiques/fil-5-algorithmique/moindres-carres.md)

## Poste : Compagnon

- description : Ouvrier qualifié : réalise et règle ; lit les plans et les gammes.
- classe visée : Terminale

## Poste : Technicien supérieur

- description : Prépare, programme, contrôle ; BTS ou BUT.
- classe visée : BAC+2

## Poste : Ingénieur

- description : Conçoit et calcule.
- classe visée : BAC+3
- cours : [Fonctions de plusieurs variables](mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md)

## Poste : Chef de projet

- description : Pilote un projet précis : budget, planning, équipe ; au quotidien avec les équipes métiers et informatiques du client.
- classe visée : BAC+1
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)

## Poste : PMO

- description : Project Management Officer : structure, suit et consolide l'avancement, les risques et les budgets de plusieurs projets.
- classe visée : BAC+1
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Portefeuille de projets](management-de-projet/fil-4-pilotage/portefeuille.md)
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)

## Poste : Delivery Manager

- description : Garantit l'exécution des engagements de l'ESN chez ses clients : satisfaction, marge, staffing.
- classe visée : BAC+2
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Scrum](management-de-projet/fil-2-agilite/scrum.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)

## Poste : Product Owner

- description : Porte la vision du produit et priorise les besoins des utilisateurs.
- classe visée : BAC+1
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Scrum](management-de-projet/fil-2-agilite/scrum.md)
- cours : [OKR](management-de-projet/fil-4-pilotage/okr.md)
