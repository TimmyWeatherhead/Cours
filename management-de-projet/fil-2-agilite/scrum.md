---
titre: Scrum : livrer un incrément toutes les deux semaines
niveau: intermediaire
tags: [informatique, scrum, agilite]
ordre: 2
resume: Le cadre Scrum complet — rôles, événements, artefacts — appliqué au développement d'une application web pour un client interne : backlog priorisé, Definition of Done, vélocité et burndown chiffrés, et détection du « Scrum de nom seulement » (Water-Scrum-Fall).
---

> **Fil rouge 2 (agilité)** · **Référentiel : Scrum Guide (2020)** · **Vient de** : [MVP et PoC](mvp-poc.md) · **Sert à** : [Kanban](kanban.md), [SAFe](safe.md)

# Ce que la méthode représente

## Le problème que Scrum résout

Une équipe développe une application web de gestion des congés pour un client interne, la DRH. En prédictif, le cahier des charges est signé, l'équipe part six mois, et la DRH découvre le résultat à la fin : les besoins ont changé en route, personne n'a pu le dire, et la moitié des écrans sont faux. L'échec n'est pas technique, il est organisationnel : **le retour d'expérience arrive trop tard pour servir à quoi que ce soit**.

Le fil 2 a déjà montré, avec le MVP et la PoC, qu'on peut prouver la valeur sur un petit périmètre avant d'investir. Scrum transforme cette intuition en rythme permanent : au lieu d'un grand test de valeur une fois par projet, on livre un incrément utilisable **toutes les deux semaines**, et on laisse le client re-prioriser à chaque cycle. Le plan n'est plus un contrat, c'est une hypothèse que chaque sprint vient tester.

::: facile
Dans un projet classique, le client voit le résultat à la fin.
Parfois, le résultat lui plaît peu.
La méthode **Scrum** montre un résultat régulièrement.
Le client peut changer d'avis à temps.
:::

## Le sprint : une boîte de temps de deux semaines

Le sprint est une période **fixe** — ici 2 semaines, soit 10 jours ouvrés — au bout de laquelle l'équipe doit présenter un **incrément** : un bout d'application terminé, testé, démontrable, conforme à la Definition of Done. La cadence ne bouge pas : c'est elle qui rend les mesures comparables d'un sprint à l'autre (dessin 1).

![Cycle du sprint : backlog produit, Sprint Planning, 10 jours avec Daily Scrum, incrément conforme au DoD, Sprint Review et rétrospective, puis sprint suivant](img/scrum-cycle.svg)

Les événements Scrum s'enchaînent dans cette boîte :

```mermaid
flowchart TB
    BP["Backlog produit<br/>ordonné par la valeur"] --> SP["Sprint Planning<br/>jour 1"]
    SP --> SB["Sprint Backlog<br/>34 points retenus"]
    SB --> DS["Daily Scrum<br/>15 min par jour"]
    DS --> INC["Incrément<br/>conforme au DoD"]
    INC --> RE["Sprint Review<br/>avec la DRH"]
    RE --> RT["Rétrospective<br/>1 amélioration actée"]
    RT --> BP
```

Chaque événement a une question et une durée maximale : le Planning décide **quoi et pourquoi** (une demi-journée), le Daily Scrum synchronise **aujourd'hui** (15 minutes), la Review montre **le résultat au client** (deux heures), la rétrospective améliore **la façon de travailler** (une heure et demie). Supprimer un événement, c'est supprimer une boucle d'apprentissage.

::: facile
Un **sprint** dure 2 semaines.
À la fin, l'équipe montre un morceau qui marche : l'**incrément**.
Au début, l'équipe choisit le travail.
Chaque jour, elle fait un point de 15 minutes.
À la fin, elle montre le résultat et cherche à s'améliorer.
:::

## L'incrément est la seule mesure qui compte

Un point de situation prédictif peut dire « 70 % fait ». En Scrum, il n'y a pas de pourcentage : une story est **Terminée** (au sens du DoD) ou elle ne compte pas. Cette règle brutale est ce qui rend la vélocité, le burndown et les prévisions honnêtes. C'est aussi ce qui distingue un incrément d'une démonstration : le code non testé, non relu, non déployé n'est pas un progrès, c'est une dette.

> **À retenir** : Scrum ne transforme pas le travail en plus rapide, il transforme le retour d'expérience en plus fréquent — un incrément Terminé toutes les deux semaines, discuté avec le client, et un plan qui en tient compte.

::: facile
Une tâche est finie, ou elle reste à faire.
Les tâches finies à moitié comptent pour 0.
Seul le morceau qui marche compte.
:::

# Les règles et les indicateurs

## Trois rôles, une seule équipe

Le Product Owner, le Scrum Master et les Developers ne sont pas trois hiérarchies : ce sont trois responsabilités d'une seule équipe, dessinées dans le dessin 2. Le Product Owner (souvent un représentant de la DRH appuyé par un product owner expérimenté) ordonne le backlog et tranche : sans lui, l'équipe developpe « ce qui était prévu » au lieu de « ce qui vaut le plus ». Le Scrum Master n'est pas un chef de projet : il ne distribue pas les tâches, il lève les obstacles et protège le cadre (par exemple en faisant retirer un développeur d'une tâche de support qui dévore le sprint). Les Developers s'organisent seuls et estiment eux-mêmes : celui qui fait estime.

![Trois colonnes : Product Owner qui ordonne le backlog, Scrum Master qui lève les obstacles, Developers qui s'organisent ; le client interne s'adresse au Product Owner](img/scrum-roles.svg)

Ce que cela représente. Le dessin 2 montre que le client interne n'a qu'une porte d'entrée, le Product Owner : c'est ce qui empêche les injonctions contradictoires (« le DSI veut ceci, la DRH cela »). La règle prévient l'échec classique des projets en matrixe : trois chefs, zéro responsable de la valeur.

## Le backlog produit priorisé

Le backlog est **une seule liste, ordonnée**. Pas de priorités P1, P2, P3 qui se valent : l'ordre est strict, le haut de liste est affiné et estimé, le bas reste grossier (dessin 3, panneau 1). La règle existe parce que « tout est prioritaire » est la pathologie la plus courante des projets internes : si deux items peuvent être premiers, il n'y a pas de priorité.

![Backlog produit ordonné : stories affinées et estimées en haut (13, 8, 5, 5 points), épics grossiers en bas ; à droite, la porte DoD avec ses cinq cases à cocher avant qu'une story soit Terminée](img/scrum-backlog-dod.svg)

Ce que cela représente. Le panneau 1 du dessin 3 est un entonnoir : les quatre premières stories sont prêtes pour un sprint, l'épic « statistiques » en bas ne sera découpée que si elle remonte. Le Product Owner y gagne un levier d'arbitrage : dire non en bas de liste plutôt que oui à tout.

## La Definition of Done

Le DoD est une checklist partagée par toute l'équipe et valable pour toutes les stories : code relu, tests unitaires à 80 % de couverture, déploiement en recette, documentation à jour, critères d'acceptation validés par la DRH (dessin 3, panneau 2). La règle prévient l'échec « c'est fini, sauf les tests » : un projet où 90 % des stories sont « finies à 80 % » n'a rien fini du tout. Le DoD est une **porte** : une story qui ne passe pas toutes les cases retourne au sprint backlog, et son poids ne compte nulle part.

Ce que cela représente. Une porte à cases à cocher, pas un jugement. Si l'équipe se dispute sur « est-ce fini ? », c'est que le DoD est incomplet : on ajoute la case manquante plutôt que de négocier story par story.

## La vélocité

La vélocité mesure la quantité de travail **Terminé** par sprint, en story points :

$$\text{Vélocité} = \sum \text{points des stories conformes au DoD, terminées dans le sprint}$$

Sur les cinq premiers sprints de l'application congés, l'équipe a livré 30, 33, 34, 36 et 37 points. On divise la somme par le nombre de sprints :

$$\text{Vélocité moyenne} = \frac{30 + 33 + 34 + 36 + 37}{5} = \frac{170}{5} = 34 \text{ points}$$

✓ L'ordre de grandeur est cohérent avec la capacité : 5 développeurs × 10 jours × 6 h = 300 h par sprint, soit environ 8,8 h par point (300 ÷ 34). Cette vélocité sert à **prévoir**, jamais à juger : si le backlog restant compte 170 points, la fin arrive dans $170 \div 34 = 5$ sprints, soit 10 semaines. Deux interdits accompagnent le chiffre : on ne compare pas deux équipes (les points sont une unité locale, estimée par chaque équipe pour elle-même), et on ne fixe pas d'objectif de vélocité (une cible se satisfait en gonflant les estimations, pas en produisant plus — voir le piège n° 2).

![Histogramme de vélocité sur cinq sprints : 30, 33, 34, 36, 37 points, avec la ligne de moyenne à 34](img/scrum-velocity.svg)

Ce que cela représente. Le dessin 4 est la ligne de base de l'équipe : chaque barre est un fait passé (des points réellement Terminés), la pointillée à 34 est la moyenne qui sert de plancher de planification au sprint 6.

## Le burndown de sprint

Le burndown trace, chaque jour du sprint, le **reste à faire** : points du sprint moins points Terminés. La ligne idéale descend régulièrement de 34 à 0 sur 10 jours, soit un pas de $34 \div 10 = 3{,}4$ point par jour. La ligne réelle, elle, raconte ce qui se passe vraiment : un plateau signifie qu'une story bloque, une remontée signifie qu'on a ajouté du périmètre, une pente raide qu'une grosse story est tombée d'un coup. C'est l'indicateur d'alerte **à l'intérieur** du sprint, là où la vélocité ne parle qu'après coup ; il se dessine en détail dans l'exemple travaillé (dessin 6), tracé à partir des données réelles du sprint 6.

Ce que cela représente. Un thermomètre de sprint : tant que la courbe réelle reste près de l'idéale, le sprint tient ; dès que l'écart dépasse quelques points, le Daily Scrum doit trouver la cause avant que le sprint ne soit perdu.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Story point | Unité relative d'effort estimée par l'équipe | US4 « workflow » = 13 points, US3 « notification » = 3 |
| Vélocité | Points Terminés (DoD) par sprint | Moyenne de 34 points sur les sprints 1 à 5 |
| Backlog produit | Liste unique ordonnée par la valeur | 204 points restants au 1er décembre |
| Sprint Backlog | Stories et tâches retenues pour le sprint | 6 stories, 34 points au sprint 6 |
| Incrément | Somme des stories Terminées, livrable | Solde + demande + validation, démontrables |
| Definition of Done | Checklist commune de fin de story | Tests ≥ 80 %, recette, doc, critères client |
| Daily Scrum | Point quotidien de 15 min | « US4 est bloquée : accès LDAP manquant » |
| Sprint Review | Démo de l'incrément au client | La DRH voit l'écran de validation au J10 |
| Rétrospective | Amélioration du fonctionnement | Acter : « demander les accès avant le sprint » |
| Objectif de sprint | But unique qui tient les stories ensemble | « Poser et valider un congé de bout en bout » |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["MVP et PoC<br/>prouver la valeur en petit"] --> S["Scrum<br/>un incrément<br/>toutes les 2 semaines"]
    S --> K["Kanban<br/>flux continu, sans sprint"]
    S --> SB["Scrumban<br/>cadence Scrum + limites de WIP"]
    S --> SF["SAFe<br/>plusieurs équipes, à l'échelle"]
```

Scrum est l'extension directe du MVP : le MVP prouve la valeur une fois, sur un périmètre réduit ; Scrum répète la manœuvre toutes les deux semaines, avec un client qui re-trie le backlog à chaque Review. C'est le premier maillon « organisé » du fil 2 : avant Scrum, on apprend à livrer petit ; avec Scrum, on apprend à **livrer petit en équipe, à cadence fixe, avec des mesures** (vélocité, burndown).

Les maillons suivants lèvent les limites que ce chapitre laisse ouvertes. Quand le travail n'a pas de fin de sprint naturelle — support, maintenance, évolutions continues — la boîte de temps devient une contrainte artificielle : [Kanban](kanban.md) remplace le sprint par un flux continu et des limites de WIP. Quand plusieurs équipes de 5 à 9 personnes doivent coordonner un même produit — trois équipes sur l'ensemble RH, par exemple — la cadence locale ne suffit plus : [SAFe](safe.md) met des dizaines d'équipes Scrum au même train de releases. Entre les deux, le Scrumban garde la cadence Scrum en y ajoutant les limites de WIP de Kanban. Scrum brille quand les besoins bougent et qu'un client arbitre ; il trébuche quand le travail est un flux continu, quand le périmètre est contractuellement gelé (voir l'exercice 3), ou quand aucune personne ne peut réellement jouer le rôle de Product Owner.

# Exemple travaillé

**Terrain.** L'application web de gestion des congés pour la DRH. Au 1er décembre, le backlog produit contient 204 points restants, la vélocité moyenne de l'équipe (5 développeurs, sprints de 2 semaines) est de 34 points. Mise en production visée avant l'été du personnel.

**Étape 1 — Prévoir avec la vélocité.** On divise le backlog restant par la vélocité moyenne :

$$\text{Sprints nécessaires} = \frac{204}{34} = 6 \text{ sprints, soit } 12 \text{ semaines}$$

✓ Vérification : 6 sprints à 34 points couvrent bien $6 \times 34 = 204$ points. Fin de développement estimée fin février, production en mars.

**Étape 2 — Planifier le sprint 6.** En Sprint Planning, l'équipe retient les stories qui portent l'objectif « poser et valider un congé de bout en bout » : US2 (8), US4 (13), US1 (5), US3 (3) et US6 (5), soit $8 + 13 + 5 + 3 + 5 = 34$ points — ni plus, ni moins que sa moyenne (dessin 5). La cohérence capacité/vélocité est vérifiée : 300 h disponibles, 34 points ≈ 8,8 h/point.

![Plan du sprint 6 : objectif de sprint, cinq stories pour 34 points (8, 13, 5, 3, 5), capacité de 300 heures](img/scrum-exemple.svg)

**Étape 3 — Suivre le sprint avec le burndown.** Chaque soir, on relève le reste à faire. La ligne idéale descend de 3,4 points par jour ($34 \div 10$). Les relevés réels du sprint 6 :

| Jour | J0 | J1 | J2 | J3 | J4 | J5 | J6 | J7 | J8 | J9 | J10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Réel (points) | 34 | 34 | 31 | 27 | 27 | 24 | 20 | 16 | 10 | 4 | 0 |
| Idéal (points) | 34 | 30,6 | 27,2 | 23,8 | 20,4 | 17 | 13,6 | 10,2 | 6,8 | 3,4 | 0 |

![Burndown du sprint 6 : courbe réelle de 34 à 0 points contre ligne idéale, écart de 7 points à mi-sprint, annoté avec le rythme requis](img/scrum-burndown.svg)

**Sur le graphe.** À J5 (mi-sprint), le reste réel vaut 24 points contre 17 à l'idéal : l'écart vaut $24 - 17 = 7$ points de retard. Le Daily Scrum identifie la cause : US4 (workflow, 13 points) est bloquée faute d'accès LDAP. Le rythme requis pour finir est $24 \div 5 = 4{,}8$ points par jour, contre 3,4 prévus : atteignable seulement si l'obstacle tombe vite. Le Scrum Master obtient l'accès en 24 h ; les points brûlés passent à 4, 6 et 6 par jour sur J7 à J9 (visible sur la pente du dessin 6), et la courbe touche 0 à J10 ✓.

**Étape 4 — Clore et mettre la vélocité à jour.** Les 34 points sont Terminés (DoD complet) et démontrés à la DRH en Sprint Review ; la rétrospective acte une seule amélioration : « demander les accès (LDAP, serveurs de recette) au lancement du sprint, plus au milieu ». La vélocité moyenne devient $\frac{170 + 34}{6} = \frac{204}{6} = 34$ points — stable, donc la prévision de l'étape 1 tient toujours ✓.

```python run
velocites = [30, 33, 34, 36, 37]
moyenne = sum(velocites) / len(velocites)
backlog = 204
sprints = -(-backlog // round(moyenne))   # plafond

reste = [34, 34, 31, 27, 27, 24, 20, 16, 10, 4, 0]
ideal  = [round(34 - 3.4 * j, 1) for j in range(11)]

print(f"Vélocité moyenne : {moyenne:.1f} points")
print(f"Prévision : {sprints} sprints, soit {2 * sprints} semaines")
print(f"Retard à J5 : {reste[5] - ideal[5]:.1f} points")
print(f"Rythme requis après J5 : {reste[5] / 5:.1f} pts/jour")
```

Le script affiche : vélocité moyenne 34,0 points ; prévision 6 sprints, soit 12 semaines ; retard à J5 de 7,0 points ; rythme requis de 4,8 points par jour — les mêmes chiffres que les étapes 1 et 3.

# Pièges classiques

> **Piège classique** : le « Scrum de nom seulement » (Water-Scrum-Fall). L'organisation fait des sprints, mais le cahier des charges est gelé avant, la recette est confiée à une équipe test en fin de parcours, et la mise en production a lieu une fois par an. Les sprints produisent des incréments que personne ne voit : au sprint 1 terminé le 12 avril, l'application n'arrive en production que le 15 décembre — 8 mois d'attente — et la recette découvre 45 points à refaire sur 190 produits, soit $\frac{45}{190} \approx 24\ \%$ du travail perdu. Détection : mesurez le délai entre « Terminé » et « en production ». S'il se compte en mois, vous êtes en Water-Scrum-Fall, même si tous les événements Scrum ont lieu. Voir l'exercice 3 pour la décision.

> **Piège n°2** : la vélocité devenue objectif. Un manager décide : « +10 % de vélocité par trimestre ». À la pression de l'indicateur, les estimations gonflent — l'US2 « demande de congé », estimée 8 points, passe à 10 sans qu'une ligne de plus soit produite — et la moyenne monte à 38 points sans aucune valeur supplémentaire. Pire : comparer les équipes « à 34 » et « à 38 » pousse à aligner les échelles de points, qui ne sont pas des unités communes. Détection : suivez le nombre de stories Terminées **et** leur taille estimée ; si la moyenne des points monte tandis que le nombre de stories livrées stagne, l'échelle est en train de gonfler. La vélocité se mesure, elle ne se pilote pas.

> **Piège n°3** : le Product Owner fantôme. Le Product Owner est nominatif mais absent des Daily Scrums, des arbitrages et des Reviews ; les questions « est-ce le bon écran ? » attendent sa réponse trois semaines. Au sprint 7, la DRH découvre en Review que 10 points sur 34 ne correspondent pas au besoin réel : ils sont refaits au sprint 8, la vélocité effective tombe à 24 points, et la prévision du projet glisse d'un sprint (2 semaines). Détection : comptez les décisions prises en sprint et leur délai d'attente ; si le taux de stories refusées en Review dépasse 10 à 15 %, le PO ne fait pas son travail d'arbitrage au fil de l'eau.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Compter la vélocité sans tricher

Au sprint 8 de l'application congés, l'équipe a travaillé sur quatre stories : A (8 points) terminée et conforme au DoD ; B (5 points) terminée et conforme au DoD ; C (13 points) : le code est écrit mais 12 tests unitaires échouent ; D (3 points) : en attente de revue de code. Les vélocités des sprints 5 à 7 valaient 30, 34 et 33 points. Le backlog restant après le sprint 8 compte 85 points.

1. Quelle est la vélocité honnête du sprint 8 ?
2. Que vaudrait la moyenne des sprints 5 à 8 avec ce compte, et que vaudrait-elle si l'on comptait aussi C et D ?
3. Chaque moyenne promet une fin différente pour les 85 points restants. Quel est l'écart de promesse ?

**Solution complète.** 1. Le DoD est une porte : C échoue sur les tests (12 en échec) et D échoue sur la revue — aucune des deux n'est Terminée. La vélocité vaut donc $8 + 5 = 13$ points. 2. Moyenne honnête : $\frac{30 + 34 + 33 + 13}{4} = \frac{110}{4} = 27{,}5$ points. Moyenne gonflée (en comptant C et D, soit $13 + 13 = 26$) : $\frac{30 + 34 + 33 + 26}{4} = \frac{123}{4} = 30{,}75$ points. 3. Pour les 85 points restants : au compte honnête, $\frac{85}{27{,}5} = 3{,}09$ sprints, c'est-à-dire 4 sprints ; au compte gonflé, $\frac{85}{30{,}75} = 2{,}76$ sprints, c'est-à-dire 3 sprints annoncés. L'écart vaut 1 sprint, soit 2 semaines de promesse fausse dès le départ ✓. On corrige C au sprint 9 — c'est elle qui remonte en tête du backlog — et on ne comptera que ce qui passera la porte du DoD.

![Vélocité des sprints 5 à 8 : barres réelles 30, 34, 33, 13 contre barre gonflée de 26 au sprint 8, moyennes 27,5 et 30,75](img/scrum-ex1.svg)

**Sur le graphe.** Les trois premières barres bleues sont des faits ; la barre pleine du sprint 8 (13 points) est la seule valeur conforme au DoD. La barre en pointillé orange (26 points) est un chiffre qui n'existe pas : elle fait passer la moyenne de la ligne grise (27,5) à la ligne orange (30,75), et chaque point de moyenne gagné de cette façon achète une promesse de livraison que le sprint 9 ne tiendra pas.

## Exercice 2 — Réagir à un burndown à mi-sprint

Le sprint 9 dure 10 jours ouvrés et contient 40 points. Les relevés du soir : J0 : 40, J1 : 40, J2 : 36, J3 : 33, J4 : 33, J5 : 30, J6 : 26, J7 : 26. Le rythme maximal observé depuis J0 est de 4 points brûlés en un jour.

1. Où devrait en être l'équipe à J7 si elle suivait la ligne idéale ?
2. Quel est l'écart réel-idéal à J7, et quel rythme faudrait-il pour finir sans rien changer ?
3. Ce rythme est-il atteignable ? Que proposez-vous, chiffré à l'appui ?

**Solution complète.** 1. La ligne idéale descend de $40 \div 10 = 4$ points par jour ; à J7 il devrait rester $40 - 7 \times 4 = 12$ points. 2. L'écart vaut $26 - 12 = 14$ points de retard. Finir sans rien changer exige $\frac{26}{3} = 8{,}7$ points par jour sur les 3 derniers jours. 3. Le maximum jamais observé est 4 points par jour : 8,7 est hors d'atteinte, le sprint est déjà perdu s'il ne change pas. La seule action qui agit sur le reste à faire est d'en retirer : en découpant 16 points du sprint (la story « workflow » de 13, bloquée, et « export » de 3), le reste tombe à $26 - 16 = 10$ points, soit $\frac{10}{3} \approx 3{,}3$ points par jour — sous le maximum observé ✓. La Product Owner est prévenue à J7, pas à la review : les 16 points reviennent au backlog, où elle les re-priorise.

![Burndown du sprint 9 : reste réel à 26 points à J7 contre idéal à 12, rythme requis de 8,7 points par jour impossible, scénario avec découpe de 16 points](img/scrum-ex2.svg)

**Sur le graphe.** À J7, la courbe réelle (bleue) stagne à 26 points là où l'idéale (orange) passe à 12 : l'écart de 14 points se lit sur le trait vertical. Le trait vert montre la décision : une remontée à 10 points à J7 (on retire du périmètre, la ligne « monte »), puis une pente de 3,3 points par jour qui touche 0 à J10. Chaque pente du dessin se retrouve par une division : $26 \div 3 = 8{,}7$ impossible, $10 \div 3 = 3{,}3$ atteignable.

## Exercice 3 — Détecter et traiter un Water-Scrum-Fall (exercice pivot : décision)

Un prestataire développe l'application congés pour la DRH « en Scrum ». Faits relevés sur six mois : le cahier des charges de 214 points a été signé et gelé avant le sprint 1 ; six sprints de 2 semaines ont livré 190 points Terminés entre avril et juin ; la recette est confiée à une équipe test séparée de juillet à novembre ; la mise en production a lieu le 15 décembre ; la Product Owner de la DRH ne voit l'application qu'à la recette, et 45 points doivent être refaits à cette occasion.

1. Quels éléments de Scrum existent, et lesquels manquent ?
2. Quel est le délai entre « Terminé » et « en production » ?
3. Quelle fraction du travail produit est perdue en reprise ?
4. **Décision** : quels sont les trois premiers changements à imposer, et dans quel ordre ?

**Solution complète.** 1. Existants : sprints à cadence fixe, vélocité, (probablement) Planning, Daily et rétrospective. Manquants : l'incrément n'atteint jamais la production, la Review n'a pas de client (la DRH n'y vient pas), le backlog n'est pas réordonné (il est gelé), le DoD n'inclut pas « en production ». C'est du Water-Scrum-Fall : la cascade d'avant et d'après, avec des sprints au milieu. 2. Sprint 1 terminé le 12 avril, production le 15 décembre : environ 8 mois d'attente entre le travail fait et la valeur livrée. 3. $\frac{45}{190} = 0{,}237$, soit environ 24 % du travail produit refait à la recette — c'est le prix du feedback tardif. 4. Les trois changements, du plus urgent au plus structurel : (a) livrer chaque sprint en production — le délai passe de 8 mois à 0,5 mois et le DoD s'étend jusqu'à la production ; (b) la DRH à chaque Sprint Review, avec pouvoir de re-prioriser — le feedback redevient bimensuel et les 24 % de reprise fondent ; (c) dégeler le cahier des charges : les 24 points restants ($214 - 190$) sont réordonnés par la valeur à chaque review, et on renonce à ce qui ne vaut plus rien. Les sprints, eux, restent : ce n'est pas le rythme qui manquait, c'est la boucle de valeur.

![Water-Scrum-Fall : cahier des charges gelé, six sprints, recette séparée, une production par an ; délai de 8 mois contre 0,5 mois cible et les trois décisions](img/scrum-ex3.svg)

**Sur le graphe.** Le panneau 1 montre que les événements Scrum sont prisonniers entre deux cascades : le « gel » en amont et la recette-unique en aval. Le panneau 2 chiffre ce que vaut la décision (a) : la barre orange (8 mois) tombe à la barre verte (0,5 mois), soit un délai divisé par 16 ; c'est ce raccourcissement qui rend les 24 % de reprise détectables au sprint suivant au lieu de six mois plus tard.

# Ce qu'il faut retenir

- L'incrément est la seule mesure : une story est Terminée (DoD) ou ne compte pas.
  - $\boldsymbol{\text{Vélocité} = \sum \text{points Terminés (conformes au DoD) par sprint}}$
- La vélocité sert à prévoir, jamais à juger ni à comparer deux équipes.
  - $\boldsymbol{\text{Sprints nécessaires} = \dfrac{\text{backlog restant}}{\text{vélocité moyenne}}}$ — ici $\frac{204}{34} = 6$ sprints
- Le burndown alerte à l'intérieur du sprint, avant que la review ne le constate.
  - $\boldsymbol{\text{Reste idéal}(j) = \text{points du sprint} - j \times \frac{\text{points du sprint}}{\text{jours du sprint}}}$ — soit $34 - 3{,}4\,j$
- L'écart au milieu du sprint est l'information qui vaut de l'or : agir à J5, pas à J10.
  - $\boldsymbol{\text{Retard}(j) = \text{reste réel}(j) - \text{reste idéal}(j)}$ — soit $24 - 17 = 7$ points à J5
- Finir exige un rythme atteignable ; sinon, on retire du périmètre et on prévient.
  - $\boldsymbol{\text{Rythme requis} = \dfrac{\text{reste}}{\text{jours restants}}}$ — à comparer au maximum observé
- Un Scrum sans incrément livré et sans client en review est une cascade déguisée.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Organiser l'équipe et ses responsabilités | 3 rôles, un client → Product Owner (dessin 2) | Les règles et les indicateurs |
| Trier ce qu'on fait en premier | Backlog unique, strictement ordonné (dessin 3) | Les règles et les indicateurs |
| Définir « fini » sans discuter | Definition of Done, porte à cases à cocher | Les règles et les indicateurs |
| Planifier un sprint réaliste | Vélocité moyenne × capacité — 34 points sur 300 h | Les règles et les indicateurs |
| Prévoir la fin du projet | $\text{Sprints} = \dfrac{\text{backlog restant}}{\text{vélocité}}$ — 204 ÷ 34 = 6 | Exemple travaillé |
| Voir si le sprint tient | Burndown, écart réel-idéal — 7 points à J5 | Exemple travaillé |
| Réagir à un retard | Rythme requis vs maximum observé, sinon découpe | Exercice 2 |
| Reprendre un faux Scrum | Délai Terminé → production, Water-Scrum-Fall | Piège classique, exercice 3 |
| Choisir un autre cadre | Flux continu → [Kanban](kanban.md) ; plusieurs équipes → [SAFe](safe.md) | Le lien dans le fil rouge |

# Ressources et liens

- [Scrum Guide 2020 expliqué en français (YouTube)](https://www.youtube.com/results?search_query=scrum+guide+2020+expliqu%C3%A9+fran%C3%A7ais)
- [La vélocité et les story points en pratique (YouTube)](https://www.youtube.com/results?search_query=v%C3%A9locit%C3%A9+scrum+story+points+estimation)
- [Lire un burndown chart de sprint (YouTube)](https://www.youtube.com/results?search_query=burndown+chart+scrum+sprint+explication)
- [Water-Scrum-Fall : le faux agile (YouTube)](https://www.youtube.com/results?search_query=water+scrum+fall+agile+anti+pattern)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
