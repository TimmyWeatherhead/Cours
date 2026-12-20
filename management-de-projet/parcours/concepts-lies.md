---
titre: Concepts liés : au-delà des méthodes
niveau: intermediaire
tags: [transversal, concepts]
ordre: 5
resume: Quatre concepts qui débordent le cadre des cours — produit contre projet, agilité à grande échelle au-delà de SAFe, gestion de crise, et comment choisir ses méthodes en connaissance de cause.
---

> **Page transversale** · complète le [Mode d'emploi](mode-demploi.md) et l'[Antisèche des méthodes](antiseche-methodes.md)

# Produit vs projet

Un **projet** a une date de fin : on construit quelque chose, puis on s'en va. Un **produit** vit tant qu'il a des utilisateurs : il évolue en continu. La confusion entre les deux est l'une des causes les plus coûteuses de mauvais pilotage.

- Une **ligne de produit** se pilote par sa roadmap et ses OKR (voir [OKR](../fil-4-pilotage/okr.md)) ; les projets sont des moyens temporaires au service du produit.
- Symptôme classique : un « projet » logiciel livré puis abandonné faute d'avoir pensé l'après. Sur un produit, la maintenance continue après la livraison : chiffrez-la sur plusieurs années, avec la construction, avant de décider.
- Règle simple : si ce que vous construisez sera encore modifié dans deux ans, vous gérez un produit ; nommez un responsable produit, pas seulement un chef de projet.

# Les frameworks agiles à grande échelle au-delà de SAFe

[SAFe](../fil-2-agilite/safe.md) est le plus connu des frameworks d'agilité à l'échelle, mais pas le seul. Deux autres approches, opposées dans l'esprit :

- **LeSS (Large-Scale Scrum)** : le moins de structure possible. Une backlog produit unique, plusieurs équipes (2 à 8) sur le même produit, un seul Product Owner. Pas de couches de management intermédiaires. Convient aux organisations prêtes à changer leurs rôles ; s'effondre si le management ne lâche rien.
- **Nexus** (Scrum.org) : le minimum viable pour 3 à 9 équipes. Une équipe d'intégration Nexus qui résout les dépendances entre équipes, une backlog unique, un événement de raffinement inter-équipes. Plus léger que SAFe, plus cadré que LeSS.

| Cadre | Équipes | Poids | Choisir si… |
|---|---|---|---|
| [Scrum](../fil-2-agilite/scrum.md) | 1 | — | une équipe suffit |
| Nexus | 3–9 | léger | dépendances entre équipes, culture Scrum |
| LeSS | 2–8 | léger mais exigeant | management prêt à changer de rôle |
| [SAFe](../fil-2-agilite/safe.md) | 50–150+ (ART) | lourd | grande organisation, besoin de cadrement |

# Gestion de crise

Une crise n'est pas un gros risque : c'est un événement non géré qui impose un autre mode de fonctionnement. Le passage du mode projet au mode crise change trois choses :

- **La structure** : un commandement unique remplace les comités. Une cellule de crise décide en heures, pas en semaines ; le chef de projet y a un rôle défini (fournir les faits, pas défendre son plan).
- **Les indicateurs** : on abandonne CPI et SPI au profit de trois questions : quelles personnes sont en danger, quelle capacité de production est perdue, quel client est impacté (lien avec l'analyse des [parties prenantes](../fil-1-predictif/parties-prenantes.md)).
- **La sortie** : une crise finit par une revue post-mortem qui alimente le registre des risques (voir [Risques](../fil-4-pilotage/risques.md)). Une crise sans post-mortem se répète.

# Méta-amélioration : améliorer sa façon d'améliorer

Les méthodes d'amélioration ([Lean](../fil-3-qualite-lean/lean.md), [Kaizen](../fil-3-qualite-lean/kaizen.md), [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md)) ont un angle mort : elles améliorent le travail, pas la manière d'améliorer. Trois pratiques pour combler ce manque :

- **Mesurer l'amélioration** : chaque chantier Kaizen a un gain chiffré et une date ; sans cela, on ne sait pas si le programme d'amélioration progresse (cible usuelle : 2 à 4 % de gain annuel sur les indicateurs clés).
- **Garder ce qu'on a appris** : un standard (le A3 du Lean, l'Analyse du Lean Six Sigma) qui reste dans un dossier ne sert qu'une fois ; une base de retour d'expérience consultable au démarrage d'un nouveau projet multiplie leur valeur.
- **Remettre en cause la méthode elle-même** : en rétrospective annuelle, demandez aussi « nos rituels nous servent-ils encore ? ». Le droit d'arrêter une réunion ou un tableau de bord devenu rituel vide fait partie de l'esprit Kaizen.

# Ce qu'il faut retenir

- Distinguer projet (finit) et produit (vit) : les OKR pilotent le produit, les projets sont des moyens.

  - $\boldsymbol{\text{coût d'un produit} = \text{construction} + \text{maintenance de chaque année}}$

- Au-delà de SAFe : Nexus (léger, 3–9 équipes) et LeSS (exigeant, une seule backlog).

- Une crise remplace les comités par un commandement unique et les indicateurs par trois questions : personnes, capacité, clients.

- L'amélioration doit s'améliorer elle-même : gains chiffrés, capitalisation, remise en cause des rituels.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / concept | Section |
|---|---|---|
| Savoir si je gère un projet ou un produit | Test des deux ans | Produit vs projet |
| Passer à l'agile avec plusieurs équipes | Nexus, LeSS vs SAFe | Frameworks à grande échelle |
| Réagir à un événement non géré | Cellule de crise, 3 questions | Gestion de crise |
| Faire progresser le programme d'amélioration | Gains chiffrés, REX, rétrospective | Méta-amélioration |

# Ressources et liens

- [LeSS — site officiel](https://less.works/)
- [Nexus framework — Scrum.org](https://www.scrum.org/resources/nexus-guide)
- [Gestion de crise — Manager-Go](https://www.manager-go.com/gestion-de-projet/gestion-de-crise.htm)
- [Annuaire des ressources de management de projet](ressources.md)
