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
- cours : [Fatigue et courbe de Wöhler](resistance-des-materiaux/fil-5-fatigue/fatigue-wohler.md)

## Secteur : Automobile

- description : Grandes séries, cadences élevées et maîtrise statistique des procédés.
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)

## Secteur : Ferroviaire

- description : Matériel roulant à longue durée de vie, maintenance et disponibilité.
- cours : [Fiabilité](mathematiques/fil-4-statistiques/fiabilite.md)
- cours : [Fatigue et courbe de Wöhler](resistance-des-materiaux/fil-5-fatigue/fatigue-wohler.md)

## Secteur : Énergie

- description : Production et réseaux, machines tournantes et régimes transitoires.
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)
- cours : [Bernoulli](physique/fil-8-mecanique-fluides/bernoulli-fluide-parfait.md)
- cours : [Pertes de charge](physique/fil-8-mecanique-fluides/pertes-de-charge-fluides-reels.md)
- cours : [Quantité de mouvement et pompes](physique/fil-8-mecanique-fluides/quantite-mouvement-pompes-reseau.md)
- cours : [Chaleur et transferts thermiques](physique/fil-6-thermique/chaleur-transferts.md)
- cours : [Moteurs électriques](physique/fil-5-electricite-signaux/electromecanique-moteurs.md)
- cours : [Simuler la chaleur dans une pièce](conception-industrielle/fil-5-signaux-energie-robots/equation-chaleur-simulation.md)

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
- cours : [Sécurité des machines et marquage CE](conception-industrielle/fil-3-acquisition-et-integration/securite-machine-marquage-ce.md)
- cours : [AMDEC procédé](conception-industrielle/fil-2-analyse-technique/amdec-processus-fabrication.md)
- cours : [Rentabilité d'un investissement](management-de-projet/fil-4-pilotage/rentabilite-investissement.md)
- cours : [AMDEC du moyen neuf, chantier et réception](conception-industrielle/fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)
- cours : [Le milieu extérieur et la pieuvre](conception-industrielle/fil-1-analyse-besoin/milieu-exterieur-pieuvre.md)
- cours : [Fonctions de service](conception-industrielle/fil-1-analyse-besoin/fonctions-de-service.md)
- cours : [Critères, niveaux et flexibilité](conception-industrielle/fil-1-analyse-besoin/criteres-niveaux-flexibilite.md)
- cours : [Cycle de vie d'un projet](management-de-projet/fil-1-predictif/cycle-de-vie.md)
- cours : [Prévention d'un chantier](conception-industrielle/fil-3-acquisition-et-integration/prevention-chantier.md)
- cours : [Bâtiment, réseaux et protection d'un site](conception-industrielle/fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md)
- cours : [Démonter, louer et déplacer un moyen](conception-industrielle/fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md)
- cours : [Arrêter, céder ou éliminer un moyen](conception-industrielle/fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md)
- cours : [Mettre en conformité une machine en service](conception-industrielle/fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md)
- cours : [Ergonomie d'un poste de travail](conception-industrielle/fil-3-acquisition-et-integration/ergonomie-poste-travail.md)
- cours : [Préparer la maintenance d'un moyen neuf](conception-industrielle/fil-3-acquisition-et-integration/maintenance-moyen-neuf.md)
- cours : [Cybersécurité d'une machine connectée](conception-industrielle/fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md)
- cours : [Négociation et coût complet d'achat](management-de-projet/fil-1-predictif/negociation-cout-complet.md)
- cours : [Calculer la capacité d'une ligne](conception-industrielle/fil-3-acquisition-et-integration/calculer-capacite-ligne.md)
- cours : [Implanter un atelier](conception-industrielle/fil-3-acquisition-et-integration/implanter-un-atelier.md)
- cours : [Automatismes d'une machine](conception-industrielle/fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md)
- cours : [Fiabilité des commandes de sécurité](conception-industrielle/fil-3-acquisition-et-integration/fiabilite-commandes-securite.md)
- cours : [Qualifier un moyen de production](conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md)
- cours : [Suivre la fabrication chez le fournisseur](conception-industrielle/fil-3-acquisition-et-integration/suivre-fabrication-fournisseur.md)
- cours : [Documents et preuves d'une machine achetée](conception-industrielle/fil-3-acquisition-et-integration/documents-preuves-acquisition.md)
- cours : [Coût rendu, transport et entrepôt](conception-industrielle/fil-4-flux-et-qualite/cout-rendu-transport-entrepot.md)
- cours : [Géométrie d'un robot](conception-industrielle/fil-5-signaux-energie-robots/geometrie-robot.md)
- cours : [Pompe à chaleur et rendement](conception-industrielle/fil-6-matiere-et-energie/pompe-a-chaleur-et-rendement.md)
- cours : [Transformateur et réseau](conception-industrielle/fil-6-matiere-et-energie/transformateur-et-reseau.md)
- cours : [Bruit dans l'atelier](conception-industrielle/fil-6-matiere-et-energie/bruit-atelier.md)
- cours : [Échangeur de chaleur](conception-industrielle/fil-6-matiere-et-energie/echangeur-de-chaleur.md)

## Fonction : Achats industriels

- famille : Industrie
- sous-famille : Acquisition
- description : Choisit les fournisseurs, négocie les prix et les délais, rédige et suit les contrats d'achat.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Parties prenantes](management-de-projet/fil-1-predictif/parties-prenantes.md)
- cours : [Estimation](management-de-projet/fil-4-pilotage/estimation.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Statistiques descriptives](mathematiques/fil-4-statistiques/statistiques-descriptives.md)
- cours : [Négociation et coût complet d'achat](management-de-projet/fil-1-predictif/negociation-cout-complet.md)
- cours : [Le cahier des charges fonctionnel](conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md)
- cours : [Sécurité des machines et marquage CE](conception-industrielle/fil-3-acquisition-et-integration/securite-machine-marquage-ce.md)
- cours : [Rentabilité d'un investissement](management-de-projet/fil-4-pilotage/rentabilite-investissement.md)
- cours : [Suivre la fabrication chez le fournisseur](conception-industrielle/fil-3-acquisition-et-integration/suivre-fabrication-fournisseur.md)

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
- cours : [Calcul des besoins (MRP)](mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md)
- cours : [Prévoir la demande](conception-industrielle/fil-4-flux-et-qualite/prevision-demande.md)
- cours : [Ordonnancer un atelier](conception-industrielle/fil-4-flux-et-qualite/ordonnancer-un-atelier.md)
- cours : [Coût rendu, transport et entrepôt](conception-industrielle/fil-4-flux-et-qualite/cout-rendu-transport-entrepot.md)

## Fonction : Qualité fournisseurs

- famille : Industrie
- sous-famille : Acquisition
- description : Qualifie les fournisseurs, contrôle les lots reçus et les fait progresser.
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)
- cours : [MSP et capabilité](mathematiques/fil-4-statistiques/msp-capabilite.md)
- cours : [Décision de conformité](mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md)
- cours : [Kaizen](management-de-projet/fil-3-qualite-lean/kaizen.md)
- cours : [Plans d'échantillonnage](mathematiques/fil-4-statistiques/plans-echantillonnage-controle-reception.md)
- cours : [Coût rendu, transport et entrepôt](conception-industrielle/fil-4-flux-et-qualite/cout-rendu-transport-entrepot.md)
- cours : [Résoudre un problème en 8D](conception-industrielle/fil-4-flux-et-qualite/resoudre-probleme-8d.md)

## Fonction : Conception mécanique et calcul

- famille : Industrie
- sous-famille : Conception
- description : Conçoit les pièces et les machines au bureau d'études, puis vérifie par le calcul qu'elles tiennent.
- cours : [Des fonctions de service aux fonctions techniques](conception-industrielle/fil-2-analyse-technique/analyse-fonctionnelle-interne.md)
- cours : [Diagramme FAST](conception-industrielle/fil-2-analyse-technique/diagramme-fast.md)
- cours : [Diagramme de blocs](conception-industrielle/fil-2-analyse-technique/diagramme-de-blocs.md)
- cours : [Des fonctions techniques à l'AMDEC](conception-industrielle/fil-2-analyse-technique/vers-amdec.md)
- cours : [Chaînes de cotes](mathematiques/fil-7-dimensionnel/chaine-de-cotes-extremes-rss.md)
- cours : [Dynamique du solide](physique/fil-2-mouvement/dynamique-solide.md)
- cours : [Bilans de puissance et choix d'un moteur](physique/fil-3-energie-puissance/energetique-bilans-puissance.md)
- cours : [Contraintes normales en flexion](resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md)
- cours : [Cisaillement en flexion](resistance-des-materiaux/fil-2-flexion/cisaillement-flexion.md)
- cours : [Flexion et torsion des arbres](resistance-des-materiaux/fil-3-composees/flexion-torsion-arbres.md)
- cours : [Flexion composée et flexion déviée](resistance-des-materiaux/fil-3-composees/flexion-traction-deviee.md)
- cours : [Treillis plans](resistance-des-materiaux/fil-4-stabilite-energie/treillis-plans.md)
- cours : [Critères de Tresca et de von Mises](resistance-des-materiaux/fil-3-composees/criteres-tresca-von-mises.md)
- cours : [Poutres hyperstatiques](resistance-des-materiaux/fil-4-stabilite-energie/poutres-hyperstatiques.md)
- cours : [Flambement](resistance-des-materiaux/fil-4-stabilite-energie/flambement.md)
- cours : [Concentrations de contraintes](resistance-des-materiaux/fil-5-fatigue/concentrations-contraintes.md)
- cours : [Haigh, Goodman et Miner](resistance-des-materiaux/fil-5-fatigue/haigh-goodman-miner.md)
- cours : [Éléments finis de poutre](resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md)
- cours : [Éléments finis plans](resistance-des-materiaux/fil-6-elements-finis/elements-finis-plans.md)
- cours : [Vibrations des poutres](resistance-des-materiaux/fil-6-elements-finis/vibrations-poutres.md)
- cours : [Au-delà du linéaire](resistance-des-materiaux/fil-6-elements-finis/au-dela-lineaire.md)
- cours : [Formes quadratiques et éléments finis](mathematiques/fil-1-linearite/polynomes-formes-quadratiques-elements-finis.md)
- cours : [Simuler la chaleur dans une pièce](conception-industrielle/fil-5-signaux-energie-robots/equation-chaleur-simulation.md)
- cours : [Traitements thermiques des aciers](conception-industrielle/fil-6-matiere-et-energie/traitements-thermiques-aciers.md)
- cours : [Choisir un matériau avec un calcul](conception-industrielle/fil-6-matiere-et-energie/choisir-un-materiau.md)
- cours : [Motoriser un axe](conception-industrielle/fil-5-signaux-energie-robots/motoriser-un-axe.md)
- cours : [Représentation d'état](conception-industrielle/fil-5-signaux-energie-robots/representation-d-etat.md)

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
- cours : [AMDEC procédé](conception-industrielle/fil-2-analyse-technique/amdec-processus-fabrication.md)
- cours : [Prévention d'un chantier](conception-industrielle/fil-3-acquisition-et-integration/prevention-chantier.md)
- cours : [Bâtiment, réseaux et protection d'un site](conception-industrielle/fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md)
- cours : [Démonter, louer et déplacer un moyen](conception-industrielle/fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md)
- cours : [Arrêter, céder ou éliminer un moyen](conception-industrielle/fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md)
- cours : [Mettre en conformité une machine en service](conception-industrielle/fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md)
- cours : [Ergonomie d'un poste de travail](conception-industrielle/fil-3-acquisition-et-integration/ergonomie-poste-travail.md)
- cours : [Préparer la maintenance d'un moyen neuf](conception-industrielle/fil-3-acquisition-et-integration/maintenance-moyen-neuf.md)
- cours : [Sécurité des machines et marquage CE](conception-industrielle/fil-3-acquisition-et-integration/securite-machine-marquage-ce.md)
- cours : [Calculer la capacité d'une ligne](conception-industrielle/fil-3-acquisition-et-integration/calculer-capacite-ligne.md)
- cours : [Implanter un atelier](conception-industrielle/fil-3-acquisition-et-integration/implanter-un-atelier.md)
- cours : [Automatismes d'une machine](conception-industrielle/fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md)
- cours : [Qualifier un moyen de production](conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md)
- cours : [Prévoir la demande](conception-industrielle/fil-4-flux-et-qualite/prevision-demande.md)
- cours : [Ordonnancer un atelier](conception-industrielle/fil-4-flux-et-qualite/ordonnancer-un-atelier.md)
- cours : [Plans d'expériences](conception-industrielle/fil-4-flux-et-qualite/plans-experiences.md)
- cours : [Résoudre un problème en 8D](conception-industrielle/fil-4-flux-et-qualite/resoudre-probleme-8d.md)
- cours : [Géométrie d'un robot](conception-industrielle/fil-5-signaux-energie-robots/geometrie-robot.md)
- cours : [Simuler la chaleur dans une pièce](conception-industrielle/fil-5-signaux-energie-robots/equation-chaleur-simulation.md)
- cours : [Suivre un modèle en service](informatique/intelligence-artificielle/suivre-un-modele-en-service.md)
- cours : [Traitements thermiques des aciers](conception-industrielle/fil-6-matiere-et-energie/traitements-thermiques-aciers.md)
- cours : [Choisir un matériau avec un calcul](conception-industrielle/fil-6-matiere-et-energie/choisir-un-materiau.md)
- cours : [Pompe à chaleur et rendement](conception-industrielle/fil-6-matiere-et-energie/pompe-a-chaleur-et-rendement.md)
- cours : [Bruit dans l'atelier](conception-industrielle/fil-6-matiere-et-energie/bruit-atelier.md)
- cours : [Échangeur de chaleur](conception-industrielle/fil-6-matiere-et-energie/echangeur-de-chaleur.md)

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
- cours : [Capteurs et mesure](physique/fil-5-electricite-signaux/capteurs-mesure.md)
- cours : [Moteurs électriques](physique/fil-5-electricite-signaux/electromecanique-moteurs.md)
- cours : [Puissance hydraulique et vérins](physique/fil-7-fluides/puissance-hydraulique-verins.md)
- cours : [Des fonctions techniques à l'AMDEC](conception-industrielle/fil-2-analyse-technique/vers-amdec.md)
- cours : [Fatigue et courbe de Wöhler](resistance-des-materiaux/fil-5-fatigue/fatigue-wohler.md)
- cours : [Prévention d'un chantier](conception-industrielle/fil-3-acquisition-et-integration/prevention-chantier.md)
- cours : [Bâtiment, réseaux et protection d'un site](conception-industrielle/fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md)
- cours : [Démonter, louer et déplacer un moyen](conception-industrielle/fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md)
- cours : [Arrêter, céder ou éliminer un moyen](conception-industrielle/fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md)
- cours : [Mettre en conformité une machine en service](conception-industrielle/fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md)
- cours : [Ergonomie d'un poste de travail](conception-industrielle/fil-3-acquisition-et-integration/ergonomie-poste-travail.md)
- cours : [Préparer la maintenance d'un moyen neuf](conception-industrielle/fil-3-acquisition-et-integration/maintenance-moyen-neuf.md)
- cours : [Maintenance prévisionnelle](conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md)
- cours : [Cybersécurité d'une machine connectée](conception-industrielle/fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md)
- cours : [Sécurité des machines et marquage CE](conception-industrielle/fil-3-acquisition-et-integration/securite-machine-marquage-ce.md)
- cours : [Implanter un atelier](conception-industrielle/fil-3-acquisition-et-integration/implanter-un-atelier.md)
- cours : [Automatismes d'une machine](conception-industrielle/fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md)
- cours : [Fiabilité des commandes de sécurité](conception-industrielle/fil-3-acquisition-et-integration/fiabilite-commandes-securite.md)
- cours : [Du signal au spectre](conception-industrielle/fil-5-signaux-energie-robots/signal-spectre-fourier.md)
- cours : [Électronique de puissance](conception-industrielle/fil-5-signaux-energie-robots/electronique-puissance.md)
- cours : [Réagir à un incident de sécurité](informatique/securite/reagir-a-un-incident.md)
- cours : [Pompe à chaleur et rendement](conception-industrielle/fil-6-matiere-et-energie/pompe-a-chaleur-et-rendement.md)
- cours : [Transformateur et réseau](conception-industrielle/fil-6-matiere-et-energie/transformateur-et-reseau.md)
- cours : [Bruit dans l'atelier](conception-industrielle/fil-6-matiere-et-energie/bruit-atelier.md)
- cours : [Motoriser un axe](conception-industrielle/fil-5-signaux-energie-robots/motoriser-un-axe.md)
- cours : [Représentation d'état](conception-industrielle/fil-5-signaux-energie-robots/representation-d-etat.md)
- cours : [Échangeur de chaleur](conception-industrielle/fil-6-matiere-et-energie/echangeur-de-chaleur.md)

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
- cours : [Traction et compression](resistance-des-materiaux/fil-1-bases/traction-compression.md)
- cours : [Cisaillement](resistance-des-materiaux/fil-1-bases/cisaillement.md)
- cours : [Frottement et adhérence](physique/fil-1-forces-equilibre/frottement-adherence.md)
- cours : [Traitements thermiques des aciers](conception-industrielle/fil-6-matiere-et-energie/traitements-thermiques-aciers.md)
- cours : [Choisir un matériau avec un calcul](conception-industrielle/fil-6-matiere-et-energie/choisir-un-materiau.md)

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
- cours : [Qualifier un moyen de production](conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md)
- cours : [Ordonnancer un atelier](conception-industrielle/fil-4-flux-et-qualite/ordonnancer-un-atelier.md)
- cours : [Plans d'expériences](conception-industrielle/fil-4-flux-et-qualite/plans-experiences.md)
- cours : [Fonction de transfert et Laplace](conception-industrielle/fil-5-signaux-energie-robots/fonction-transfert-laplace.md)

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
- cours : [Boucles en Python](informatique/python/boucles-python.md)
- cours : [Capteurs et mesure](physique/fil-5-electricite-signaux/capteurs-mesure.md)
- cours : [Moteurs électriques](physique/fil-5-electricite-signaux/electromecanique-moteurs.md)
- cours : [Asservissements](physique/fil-5-electricite-signaux/asservissements.md)
- cours : [Préparer la maintenance d'un moyen neuf](conception-industrielle/fil-3-acquisition-et-integration/maintenance-moyen-neuf.md)
- cours : [Cybersécurité d'une machine connectée](conception-industrielle/fil-3-acquisition-et-integration/cybersecurite-machine-connectee.md)
- cours : [Sécurité des machines et marquage CE](conception-industrielle/fil-3-acquisition-et-integration/securite-machine-marquage-ce.md)
- cours : [Mettre en conformité une machine en service](conception-industrielle/fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md)
- cours : [Automatismes d'une machine](conception-industrielle/fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md)
- cours : [Programmer un automate](conception-industrielle/fil-3-acquisition-et-integration/programmer-automate-langages.md)
- cours : [Réseaux industriels et supervision](conception-industrielle/fil-3-acquisition-et-integration/reseaux-industriels-supervision.md)
- cours : [Maintenance prévisionnelle](conception-industrielle/fil-3-acquisition-et-integration/maintenance-previsionnelle.md)
- cours : [Jumeau numérique d'une machine](conception-industrielle/fil-3-acquisition-et-integration/jumeau-numerique.md)
- cours : [Fiabilité des commandes de sécurité](conception-industrielle/fil-3-acquisition-et-integration/fiabilite-commandes-securite.md)
- cours : [Du signal au spectre](conception-industrielle/fil-5-signaux-energie-robots/signal-spectre-fourier.md)
- cours : [Fonction de transfert et Laplace](conception-industrielle/fil-5-signaux-energie-robots/fonction-transfert-laplace.md)
- cours : [Électronique de puissance](conception-industrielle/fil-5-signaux-energie-robots/electronique-puissance.md)
- cours : [Géométrie d'un robot](conception-industrielle/fil-5-signaux-energie-robots/geometrie-robot.md)
- cours : [Motoriser un axe](conception-industrielle/fil-5-signaux-energie-robots/motoriser-un-axe.md)
- cours : [Représentation d'état](conception-industrielle/fil-5-signaux-energie-robots/representation-d-etat.md)

## Fonction : Électricité

- famille : Industrie
- sous-famille : Production
- description : Installe et dépanne les équipements électriques des machines.
- cours : [Nombres complexes](mathematiques/fil-3-trigonometrie/nombres-complexes.md)
- cours : [Transmissions et vibrations](mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md)
- cours : [Équations différentielles](mathematiques/fil-1-linearite/equations-differentielles.md)
- cours : [Circuits électriques simples, série et dérivation](physique/fil-5-electricite-signaux/circuits-electriques-simples.md)
- cours : [Loi d'Ohm, puissance et énergie électriques](physique/fil-5-electricite-signaux/tension-courant-ohm.md)
- cours : [Signaux sinusoïdaux](physique/fil-5-electricite-signaux/signaux-sinusoidaux.md)
- cours : [Moteurs électriques](physique/fil-5-electricite-signaux/electromecanique-moteurs.md)
- cours : [Fiabilité des commandes de sécurité](conception-industrielle/fil-3-acquisition-et-integration/fiabilite-commandes-securite.md)
- cours : [Électronique de puissance](conception-industrielle/fil-5-signaux-energie-robots/electronique-puissance.md)
- cours : [Transformateur et réseau](conception-industrielle/fil-6-matiere-et-energie/transformateur-et-reseau.md)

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
- cours : [Écart type](mathematiques/fil-4-statistiques/ecart-type-dispersion.md)
- cours : [Incertitude thermique de mesure](physique/fil-6-thermique/incertitude-thermique-mesure.md)
- cours : [Qualifier un moyen de production](conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md)
- cours : [Plans d'expériences](conception-industrielle/fil-4-flux-et-qualite/plans-experiences.md)
- cours : [Résoudre un problème en 8D](conception-industrielle/fil-4-flux-et-qualite/resoudre-probleme-8d.md)
- cours : [Apprendre par l'exemple](informatique/intelligence-artificielle/apprendre-par-l-exemple.md)
- cours : [Réduire les dimensions](informatique/intelligence-artificielle/reduire-les-dimensions.md)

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
- cours : [UML 2 : comportement](informatique/uml/uml-diagrammes-comportement.md)
- cours : [Patrons structurels](informatique/design-patterns/design-patterns-structurels.md)
- cours : [Patrons comportementaux](informatique/design-patterns/design-patterns-comportementaux.md)
- cours : [Jointures SQL](informatique/bases-de-donnees/jointures-sql.md)
- cours : [Virtualisation et cloud](informatique/architecture/virtualisation-et-cloud.md)
- cours : [Architecture en trois couches](informatique/architecture/architecture-trois-couches.md)
- cours : [Contrats d'API](informatique/architecture/contrats-api-openapi.md)
- cours : [Couplage, cohésion et tests](informatique/architecture/couplage-cohesion-tests.md)
- cours : [Monolithe ou microservices](informatique/architecture/monolithe-ou-microservices.md)
- cours : [Conteneurs et Kubernetes](informatique/architecture/conteneurs-kubernetes.md)
- cours : [Déploiement continu](informatique/architecture/integration-deploiement-continus.md)
- cours : [Architecture événementielle](informatique/architecture/architecture-evenementielle.md)
- cours : [Monter en charge](informatique/architecture/monter-en-charge.md)
- cours : [Authentification et jetons](informatique/architecture/authentification-oauth-jwt.md)
- cours : [Observabilité et fiabilité](informatique/architecture/observabilite-fiabilite.md)
- cours : [Choisir son architecture](informatique/architecture/choisir-son-architecture.md)
- cours : [Apprendre par l'exemple](informatique/intelligence-artificielle/apprendre-par-l-exemple.md)
- cours : [Réseaux de neurones](informatique/intelligence-artificielle/reseaux-de-neurones.md)
- cours : [Suivre un modèle en service](informatique/intelligence-artificielle/suivre-un-modele-en-service.md)
- cours : [Réagir à un incident de sécurité](informatique/securite/reagir-a-un-incident.md)
- cours : [Clés, signatures et certificats](informatique/securite/cles-signatures-certificats.md)
- cours : [Livrer sans ouvrir la porte](informatique/securite/livrer-sans-ouvrir-la-porte.md)

## Fonction : Web design

- famille : Numérique
- description : Conçoit des sites clairs, accessibles et agréables.
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Thalès et mise à l'échelle](mathematiques/fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)
- cours : [HTML sémantique](informatique/developpement-web/html-semantique.md)
- cours : [CSS et mise en page](informatique/developpement-web/css-mise-en-page.md)
- cours : [Accessibilité et RGAA](informatique/developpement-web/accessibilite-rgaa.md)
- cours : [HTTP et API REST](informatique/developpement-web/http-api-rest.md)
- cours : [MVP et PoC](management-de-projet/fil-2-agilite/mvp-poc.md)
- cours : [Architecture en trois couches](informatique/architecture/architecture-trois-couches.md)
- cours : [Contrats d'API](informatique/architecture/contrats-api-openapi.md)

## Fonction : Bases de données

- famille : Numérique
- description : Modélise, interroge et administre les données.
- cours : [UML 2](informatique/uml/uml2-par-la-pratique.md)
- cours : [Probabilités](mathematiques/fil-4-statistiques/probabilites-simples.md)
- cours : [Bases relationnelles et SQL](informatique/bases-de-donnees/bases-relationnelles-sql.md)
- cours : [Entités, objets-valeurs, agrégats](informatique/conception-logicielle/entites-objets-valeurs-agregats.md)
- cours : [Jointures SQL](informatique/bases-de-donnees/jointures-sql.md)
- cours : [Bases orientées graphe](informatique/bases-de-donnees/bases-orientees-graphe.md)
- cours : [Concevoir une base](informatique/bases-de-donnees/concevoir-une-base.md)
- cours : [Normaliser une base](informatique/bases-de-donnees/normaliser-une-base.md)
- cours : [Regrouper et comparer en SQL](informatique/bases-de-donnees/sql-groupes-fenetres-vues.md)
- cours : [Transactions et accès simultanés](informatique/bases-de-donnees/transactions-acces-simultanes.md)
- cours : [Index et requêtes rapides](informatique/bases-de-donnees/index-requetes-rapides.md)
- cours : [Protéger une base](informatique/bases-de-donnees/proteger-une-base.md)
- cours : [Choisir une base NoSQL](informatique/bases-de-donnees/choisir-base-nosql.md)
- cours : [Répartir une base](informatique/bases-de-donnees/repartir-une-base.md)
- cours : [Entrepôt de données](informatique/bases-de-donnees/entrepot-de-donnees.md)
- cours : [Mesures en continu](informatique/bases-de-donnees/mesures-en-continu.md)
- cours : [Recherche par le sens](informatique/bases-de-donnees/recherche-par-le-sens.md)
- cours : [Données justes et vie privée](informatique/bases-de-donnees/qualite-donnees-vie-privee.md)
- cours : [Sauvegarder et dimensionner](informatique/bases-de-donnees/sauvegarder-dimensionner.md)
- cours : [Algèbre relationnelle](informatique/bases-de-donnees/algebre-relationnelle.md)
- cours : [Calculer sur un très grand graphe](informatique/bases-de-donnees/calculer-sur-un-grand-graphe.md)
- cours : [Protéger une base en profondeur](informatique/bases-de-donnees/proteger-une-base-en-profondeur.md)
- cours : [Une base SQL sur plusieurs villes](informatique/bases-de-donnees/base-sql-sur-plusieurs-villes.md)
- cours : [Réagir à un incident de sécurité](informatique/securite/reagir-a-un-incident.md)
- cours : [Réduire les dimensions](informatique/intelligence-artificielle/reduire-les-dimensions.md)
- cours : [Clés, signatures et certificats](informatique/securite/cles-signatures-certificats.md)

## Fonction : Développement avec l'IA

- famille : Numérique
- description : Développe en s'appuyant sur des assistants d'IA.
- cours : [Python : objets](informatique/python/poo.md)
- cours : [Tests d'abord](informatique/conception-logicielle/tests-d-abord.md)
- cours : [Architecture hexagonale](informatique/conception-logicielle/architecture-hexagonale.md)
- cours : [Algèbre linéaire](mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md)
- cours : [Moindres carrés](mathematiques/fil-5-algorithmique/moindres-carres.md)
- cours : [Boucles en Python](informatique/python/boucles-python.md)
- cours : [Graphes de connaissance](informatique/bases-de-donnees/graphes-de-connaissance.md)
- cours : [Couplage, cohésion et tests](informatique/architecture/couplage-cohesion-tests.md)
- cours : [Déploiement continu](informatique/architecture/integration-deploiement-continus.md)
- cours : [Modèle de langage local](informatique/architecture/modele-de-langage-local.md)
- cours : [Apprendre par l'exemple](informatique/intelligence-artificielle/apprendre-par-l-exemple.md)
- cours : [Réseaux de neurones](informatique/intelligence-artificielle/reseaux-de-neurones.md)
- cours : [Suivre un modèle en service](informatique/intelligence-artificielle/suivre-un-modele-en-service.md)
- cours : [Réduire les dimensions](informatique/intelligence-artificielle/reduire-les-dimensions.md)
- cours : [Livrer sans ouvrir la porte](informatique/securite/livrer-sans-ouvrir-la-porte.md)

## Poste : Compagnon

- description : Ouvrier qualifié : réalise et règle ; lit les plans et les gammes.
- classe visée : Terminale

## Poste : Technicien supérieur

- description : Prépare, programme, contrôle ; BTS ou BUT.
- classe visée : BAC+2

## Poste : Ingénieur

- description : Conçoit et calcule.
- classe visée : BAC+5
- cours : [Fonctions de plusieurs variables](mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md)

## Poste : Chef de projet

- description : Pilote un projet précis : budget, planning, équipe ; au quotidien avec les équipes métiers et informatiques du client.
- classe visée : BAC+2
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Cycle de vie d'un projet](management-de-projet/fil-1-predictif/cycle-de-vie.md)
- cours : [PMBOK](management-de-projet/fil-1-predictif/pmbok.md)
- cours : [Prévention d'un chantier](conception-industrielle/fil-3-acquisition-et-integration/prevention-chantier.md)
- cours : [Bâtiment, réseaux et protection d'un site](conception-industrielle/fil-3-acquisition-et-integration/batiment-reseaux-protection-site.md)
- cours : [Démonter, louer et déplacer un moyen](conception-industrielle/fil-3-acquisition-et-integration/demonter-louer-deplacer-moyen.md)
- cours : [Arrêter, céder ou éliminer un moyen](conception-industrielle/fil-3-acquisition-et-integration/arreter-ceder-eliminer-moyen.md)
- cours : [Mettre en conformité une machine en service](conception-industrielle/fil-3-acquisition-et-integration/mise-en-conformite-machine-en-service.md)
- cours : [Ergonomie d'un poste de travail](conception-industrielle/fil-3-acquisition-et-integration/ergonomie-poste-travail.md)
- cours : [Négociation et coût complet d'achat](management-de-projet/fil-1-predictif/negociation-cout-complet.md)
- cours : [Rentabilité d'un investissement](management-de-projet/fil-4-pilotage/rentabilite-investissement.md)
- cours : [Calculer la capacité d'une ligne](conception-industrielle/fil-3-acquisition-et-integration/calculer-capacite-ligne.md)
- cours : [Implanter un atelier](conception-industrielle/fil-3-acquisition-et-integration/implanter-un-atelier.md)
- cours : [Automatismes d'une machine](conception-industrielle/fil-3-acquisition-et-integration/automatismes-grafcet-modes-marche.md)
- cours : [Fiabilité des commandes de sécurité](conception-industrielle/fil-3-acquisition-et-integration/fiabilite-commandes-securite.md)
- cours : [Qualifier un moyen de production](conception-industrielle/fil-3-acquisition-et-integration/qualifier-moyen-production.md)

## Poste : PMO

- description : Project Management Officer : structure, suit et consolide l'avancement, les risques et les budgets de plusieurs projets.
- classe visée : BAC+2
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Chemin critique](management-de-projet/fil-1-predictif/waterfall-chemin-critique.md)
- cours : [Risques](management-de-projet/fil-4-pilotage/risques.md)
- cours : [Portefeuille de projets](management-de-projet/fil-4-pilotage/portefeuille.md)
- cours : [Estimation et tests d'hypothèse](mathematiques/fil-4-statistiques/estimation-tests-hypothese.md)
- cours : [PRINCE2](management-de-projet/fil-1-predictif/prince2.md)

## Poste : Delivery Manager

- description : Garantit l'exécution des engagements de l'ESN chez ses clients : satisfaction, marge, staffing.
- classe visée : BAC+2
- cours : [Contrats et achats](management-de-projet/fil-1-predictif/contrats-achats.md)
- cours : [Valeur acquise (EVM)](management-de-projet/fil-4-pilotage/evm.md)
- cours : [Scrum](management-de-projet/fil-2-agilite/scrum.md)
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Scrumban](management-de-projet/fil-2-agilite/scrumban.md)

## Poste : Product Owner

- description : Porte la vision du produit et priorise les besoins des utilisateurs.
- classe visée : BAC+3
- cours : [Analyse du besoin](informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md)
- cours : [Scrum](management-de-projet/fil-2-agilite/scrum.md)
- cours : [OKR](management-de-projet/fil-4-pilotage/okr.md)
