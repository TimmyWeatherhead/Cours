---
titre: Signaux d'alerte : repérer un projet en dérive avant qu'il ne soit trop tard
niveau: intermediaire
tags: [transversal, alerte, pilotage]
ordre: 4
resume: Les chiffres et comportements qui annoncent la dérive d'un projet, les seuils à fixer, et l'action associée à chaque zone d'alerte.
---

> **Page transversale** · utilise [EVM](../fil-4-pilotage/evm.md), [Portefeuille](../fil-4-pilotage/portefeuille.md), [Risques](../fil-4-pilotage/risques.md) et [Stage-Gate](../fil-1-predictif/stage-gate.md)

# Pourquoi des seuils explicites

Un projet ne dérive pas d'un coup : il glisse. La dérive devient visible quand on la cherche, invisible quand on se fie aux impressions (« ça va, on rattrapera »). Les seuils transforment un jugement en règle : **en dessous de X, l'action Y se déclenche automatiquement**. C'est le même principe qu'un contrôle statistique de processus (voir [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md)) appliqué au pilotage.

# Les seuils EVM

Les deux indicateurs de base (voir [EVM](../fil-4-pilotage/evm.md)) : CPI = EV/AC pour l'argent, SPI = EV/PV pour le calendrier. On fixe un seuil de tolérance — souvent 0,95 — et on obtient une carte en quatre zones.

![Seuils d'alerte CPI/SPI à 0,95 : coût en dérive en haut à gauche, surveillance normale en haut à droite, alerte comité en bas à gauche, planning en dérive en bas à droite ; le point d'exemple CPI 0,92 et SPI 0,97 tombe dans la zone coût en dérive](img/signaux-alerte.svg)

**Ce que cela représente.** Chaque zone du plan CPI/SPI est une décision déjà prise. Zone verte : rapport mensuel. CPI seul en dérive : recalculer l'EAC = BAC/CPI et rouvrir le budget. SPI seul : accélérer (crash, fast-track) ou renégocier la date. Les deux en même temps : le projet va mal sur les deux axes, c'est l'ordre du jour du comité de pilotage — plan de rattrapage chiffré, ou kill si la porte Stage-Gate l'exige.

Exemple chiffré : un projet à BAC = 2 400 k€ avec CPI = 0,92 et SPI = 0,97. Le coût final prévu est EAC = 2 400 / 0,92 = 2 609 k€, soit 209 k€ de dérive. Le planning tient encore ; l'action est budgétaire, pas une renégociation de date. Si SPI passait à 0,90, la date glisserait d'environ 10 % : sur 14 mois, plus d'un mois — là, l'action devient calendaire.

# Les signaux hors chiffres

Les chiffres arrivent avec un mois de retard ; ces signaux arrivent avant :

- **Le planning glisse sans être renégocié** : des jalons internes bougent « de deux semaines » trois fois de suite. Trois glissements de deux semaines = six semaines perdues, mais aucun signal rouge tant que le jalon contractuel n'est pas touché.
- **Les livrables deviennent flous** : le compte rendu parle d'avancement, plus de contenu. Un projet qui ne montre plus rien (pas de démo, pas d'essai) accumule de l'incertitude.
- **Le même risque revient trois revues de suite** au registre sans action ni sortie (voir [Risques](../fil-4-pilotage/risques.md)) : la gestion des risques est devenue un document, pas un outil.
- **La rotation de l'équipe** : plus de 20 % de départs en un trimestre, c'est déjà 2 personnes sur une équipe de 8 (25 %) ; 2 personnes × 1 mois de courbe d'apprentissage = 2 mois-homme perdus.
- **Les décisions attendues s'empilent** : plus de 10 décisions en attente au comité, c'est le signe que la gouvernance ne décide plus (voir [Parties prenantes](../fil-1-predictif/parties-prenantes.md)).

# Ce qu'il faut retenir

- Un seuil sans action associée ne sert à rien : la règle est « en dessous de X, on fait Y ».

  - $\\boldsymbol{\\text{CPI} = \\dfrac{\\text{EV}}{\\text{AC}}} \\qquad \\text{seuil} : 0{,}95$

- L'EAC donne la dérive en euros : $\\boldsymbol{\\text{EAC} = \\text{BAC} / \\text{CPI}}$ — c'est le chiffre qui déclenche la revue budget.

- Les signaux comportementaux (jalons qui glissent, livrables flous, risques récurrents) devancent les chiffres d'un mois environ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Classer un projet par zone d'action | Plan CPI/SPI à seuil 0,95 | Les seuils EVM |
| Chiffrer la dérive finale | EAC = BAC / CPI | Les seuils EVM |
| Détecter avant les chiffres | 5 signaux comportementaux | Les signaux hors chiffres |
| Décider rattrapage ou arrêt | Porte Stage-Gate, plan de rattrapage | Les seuils EVM |

# Ressources et liens

- [Earned value management — seuils de tolérance (APM)](https://www.apm.org.uk/resources/find-a-resource/earned-value-management/)
- [Contrôle statistique des processus — Manager-Go](https://www.manager-go.com/qualite/msp.htm)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
