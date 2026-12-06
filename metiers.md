# Profils métier

Ce fichier sert à la page **Métiers** du site : le visiteur choisit un secteur, une fonction et un poste, et le site lui montre les cours utiles, dans l'ordre où les lire (feuille de route) et reliés par leurs prérequis (graphe en couches).

Une entrée par choix possible, sous un titre qui dit son genre :

- `## Secteur : Nom`, `## Fonction : Nom` ou `## Poste : Nom` ;
- `famille` (fonctions seulement) : le grand domaine qui regroupe les fonctions dans le menu ;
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
- à venir : Électricité, lois de base

## Secteur : Agroalimentaire

- description : Lignes de conditionnement, hygiène, contrôle des lots.
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Statistiques descriptives](mathematiques/fil-4-statistiques/statistiques-descriptives.md)

## Secteur : ESN, services numériques

- description : Prestations chez des clients, au forfait ou en régie.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)

## Fonction : Méthodes

- famille : Industrie : acquisition et production
- description : Prépare la fabrication : gammes, posages, temps, choix des machines.
- cours : [Repères et vecteurs](mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- cours : [Torseurs et statique](mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- cours : [Trigonométrie du triangle](mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Courbes paramétrées](mathematiques/fil-2-geometrie-vecteurs/courbes-parametrees.md)
- cours : [Formule de Taylor](mathematiques/fil-1-linearite/formule-taylor.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)

## Fonction : Maintenance

- famille : Industrie : acquisition et production
- description : Garde les machines en état : préventif, diagnostic, dépannage.
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Transmissions et vibrations](mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Moindres carrés](mathematiques/fil-5-algorithmique/moindres-carres.md)
- à venir : Électricité, lois de base

## Fonction : Outillage

- famille : Industrie : acquisition et production
- description : Conçoit et réalise les outillages, moules et montages.
- cours : [Géométrie dans l'espace](mathematiques/fil-2-geometrie-vecteurs/geometrie-espace.md)
- cours : [Torseurs et statique](mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- à venir : Statique et résistance des matériaux

## Fonction : Réglage machine

- famille : Industrie : acquisition et production
- description : Règle et met au point les machines pour produire des pièces bonnes.
- cours : [Trigonométrie du triangle](mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)
- cours : [Repères et vecteurs](mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)

## Fonction : Programmation machine-outil

- famille : Industrie : acquisition et production
- description : Écrit et optimise les programmes des machines à commande numérique.
- cours : [Courbes paramétrées](mathematiques/fil-2-geometrie-vecteurs/courbes-parametrees.md)
- cours : [Formule de Taylor](mathematiques/fil-1-linearite/formule-taylor.md)
- cours : [Radians et cercle trigonométrique](mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md)
- cours : [Changement de base](mathematiques/fil-2-geometrie-vecteurs/changement-de-base-complexes.md)

## Fonction : Automatisme

- famille : Industrie : acquisition et production
- description : Programme les automates et les régulations des lignes.
- cours : [Dichotomie](mathematiques/fil-5-algorithmique/dichotomie.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Python : objets](informatique/python/poo.md)
- à venir : Électricité, lois de base

## Fonction : Électricité

- famille : Industrie : acquisition et production
- description : Installe et dépanne les équipements électriques des machines.
- cours : [Nombres complexes](mathematiques/fil-3-trigonometrie/nombres-complexes.md)
- cours : [Transmissions et vibrations](mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- à venir : Électricité, lois de base

## Fonction : Qualité

- famille : Industrie : acquisition et production
- description : Mesure, contrôle et fait progresser la qualité des produits.
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Binomiale](mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md)

## Fonction : Applications métier

- famille : Numérique
- description : Informatique de gestion : analyse, conception et développement d'applications.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [UML 2](informatique/uml/uml2-par-la-pratique.md)
- cours : [Design patterns](informatique/design-patterns/design-patterns.md)
- à venir : Bases de données, SQL

## Fonction : Web design

- famille : Numérique
- description : Conçoit des sites clairs, accessibles et agréables.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- cours : [Un site en une requête](informatique/prompt/site-cours-en-une-requete.md)
- à venir : Web : HTML, CSS, accessibilité

## Fonction : Bases de données

- famille : Numérique
- description : Modélise, interroge et administre les données.
- cours : [UML 2](informatique/uml/uml2-par-la-pratique.md)
- cours : [Probabilités](mathematiques/fil-4-statistiques/probabilites-simples.md)
- à venir : Bases de données, SQL

## Fonction : Développement avec l'IA

- famille : Numérique
- description : Développe en s'appuyant sur des assistants d'IA.
- cours : [Un site en une requête](informatique/prompt/site-cours-en-une-requete.md)
- cours : [Python : objets](informatique/python/poo.md)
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
