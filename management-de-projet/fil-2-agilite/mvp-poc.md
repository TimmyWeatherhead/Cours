---
id: Timmy-MGT-AGI-MPOC-001
titre: MVP et PoC : prouver la valeur avant d'investir
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [informatique, mvp, poc]
ordre: 1
resume: Distinguer PoC, prototype, MVP et produit, chiffrer le coût d'un apprentissage en jours-homme et fixer un seuil de valeur avant d'investir : le premier maillon du fil agilité, qui prépare Scrum.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Lean Startup (Eric Ries, 2011)** · **Vient de** : aucun maillon — premier du fil, la pratique vient du *test and learn* et du Lean Startup · **Sert à** : [Scrum](scrum.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (conduite de projet, validation d'un besoin) ; référentiel du métier : Lean Startup (E. Ries, 2011), pratique d'entreprise sans norme officielle

# Ce que la méthode représente

## Le problème : investir avant de savoir

Une équipe produit développe une application de gestion des interventions pour des techniciens de maintenance. Deux fonctionnalités sont candidates :

- **F1**, un algorithme de suggestion qui priorise les interventions : l'incertitude est **technique** (est-ce seulement faisable ?) ;
- **F2**, un socle minimal de saisie et de clôture : l'incertitude porte sur l'**usage** (les techniciens l'utiliseront-ils ?).

Construire les deux coûte 75 jours-homme (JH). Un **jour-homme** est le travail d'une personne pendant une journée : c'est l'unité de charge du projet.

Le risque n'est pas de construire mal. Le risque est de construire **avant de savoir**, puis de découvrir au déploiement que l'algorithme ne tient pas, ou que personne n'ouvre l'application.

Le *test and learn* (tester, puis apprendre), popularisé par le Lean Startup d'Eric Ries, retourne le problème : chaque investissement devient une **hypothèse mesurable**, que l'on teste au prix le plus bas possible.

La PoC et le MVP sont les deux instruments de ce test :

- la PoC achète une réponse **technique** à petit prix ;
- le MVP achète une réponse **d'usage** sur un vrai produit réduit.

::: facile
Une équipe a beaucoup d'idées.
Elle ignore lesquelles plaisent aux utilisateurs.
Chaque idée devient une **hypothèse** à tester.
On teste vite et à petit prix.
Puis on apprend du résultat.
:::

## Quatre objets à ne pas confondre

Quatre mots se confondent sans arrêt, alors qu'ils ne posent pas la même question et ne coûtent pas le même prix (dessin 1) :

- la **PoC** (*proof of concept*, preuve de concept) répond à une question de **faisabilité** : « l'algorithme classe-t-il mieux que le tri par date ? ». Son code est jetable, personne ne l'utilise ;
- le **prototype** est une maquette, souvent cliquable : il répond à « l'écran se comprend-il ? », mais ne mesure **aucun usage réel** ;
- le **MVP** (*minimum viable product*, produit minimum viable) est un **vrai produit**, réduit au strict minimum, que de vrais utilisateurs emploient pendant plusieurs semaines ;
- le **produit** est maintenu, supporté et amélioré : on y entre seulement quand une hypothèse de valeur a survécu.

Eric Ries définit le MVP comme la version d'un produit qui permet de recueillir le plus d'**apprentissage validé** (*validated learning*) sur les clients pour le moins d'effort. La PoC, elle, ne vient pas du Lean Startup : c'est une pratique d'ingénierie, plus ancienne.

![Dessin 1 : entonnoir de la preuve, PoC (12 jours-homme), prototype (8 jours-homme), MVP (30 jours-homme), produit (120 jours-homme), avec des coûts cumulés de 12, 20, 50 et 170 jours-homme et une porte de sortie « arrêter ou pivoter » à chaque étage](img/mvp-entonnoir.svg)

**Ce que cela représente.**

- **Données.** Coûts des étages : PoC 12 JH, prototype 8 JH, MVP 30 JH, produit 120 JH.
- **Méthode.** On cumule étage par étage : $C_2 = 12 + 8$, $C_3 = 20 + 30$, $C_4 = 50 + 120$.
- **Résultat.** Les coûts cumulés valent $C_1 = 12$, $C_2 = 20$, $C_3 = 50$ et $C_4 = 170$ JH.
- **Interprétation.** Entrer dans le produit engage d'un coup $\frac{120}{50} = 2{,}4$ fois tout ce qui précède : on teste l'hypothèse la plus risquée à l'étage le moins cher.

```mermaid
flowchart TB
    H["Hypothèse<br/>la plus risquée"] --> P["PoC<br/>faisabilité technique<br/>12 jours-homme"]
    P --> G1{"Réponse<br/>franche ?"}
    G1 -->|"non"| S["Arrêter<br/>ou pivoter"]
    G1 -->|"oui"| M["MVP<br/>version minimale réelle<br/>30 jours-homme"]
    M --> G2{"Seuil de valeur<br/>atteint ?"}
    G2 -->|"non"| S
    G2 -->|"oui"| PR["Produit<br/>120 jours-homme"]
```

> **À retenir** : une PoC achète une réponse technique, un MVP achète une réponse d'usage ; l'un et l'autre ne valent que par le seuil chiffré fixé **avant** le lancement.

::: facile
Il existe 4 objets différents.
La **preuve de concept** vérifie qu'une idée marche techniquement.
Le **prototype** est une maquette pour voir si on comprend l'écran.
Le **produit minimum viable** est un vrai produit, très simple, testé par de vrais utilisateurs.
Le **produit** complet vient après.
:::

# Les règles et les indicateurs

## Règle 1 — Un cycle apprend, il ne produit pas

La boucle **construire – mesurer – apprendre** (*Build-Measure-Learn* chez Ries) est le moteur du test and learn (dessin 2) :

- **construire** le plus petit objet qui teste l'hypothèse ;
- **mesurer** des faits d'usage, pas des impressions ;
- **apprendre** : décider de **pivoter** (changer de cap) ou de **persévérer**, puis repartir avec l'hypothèse suivante.

La règle prévient l'échec le plus banal des projets internes : six mois de construction, puis la découverte que l'hypothèse de départ était fausse. Un livrable qui n'apporte **aucun apprentissage** est un gaspillage, même s'il est beau et livré dans les temps.

![Dessin 2 : cercle construire–mesurer–apprendre, construire le produit minimal, mesurer sur des faits d'usage, apprendre en pivotant ou en persévérant ; chaque tour de boucle coûte 12 à 30 jours-homme](img/mvp-cycle-apprentissage.svg)

**Sur le schéma.**

- **Centre.** L'hypothèse testée : « 60 % des 20 pilotes utiliseront la version minimale chaque semaine », soit $0{,}60 \times 20 = 12$ pilotes.
- **Trois flèches.** Construire, mesurer, apprendre : on construit pour faire tourner la boucle, pas pour livrer.
- **Prix d'un tour.** De 12 JH (PoC) à 30 JH (MVP).
- **Interprétation.** Un « tour » à 120 JH n'est plus un test, c'est un pari.

## Règle 2 — La PoC répond à une seule question, puis se jette

Une PoC qui traîne devient un socle. L'équipe a passé 12 JH dessus, alors on la « termine », on la sécurise, on l'intègre : l'objet jetable devient le cœur du système, sans avoir été conçu pour cela.

La règle coupe court : une PoC porte **une question**, un **critère de réussite chiffré** et une **date de fin**. Son coût se chiffre avant de commencer, profil par profil :

$$\text{Coût de la PoC} = \sum_{\text{profils}} \text{jours-homme} \times \text{taux journalier}$$

Ordre de grandeur de terrain : une PoC coûte 10 à 15 JH, soit un développeur pendant deux à trois semaines de 5 jours. Au-delà de 20 JH, la « PoC » est déjà un produit qui s'ignore.

**Ce que cela représente.**

- **Données.** PoC de l'algorithme F1 : 12 JH ; construction de F1 : 45 JH.
- **Méthode.** On compare ce que coûte un « non » à chaque étage : $\frac{12}{45} \approx 0{,}27$.
- **Résultat.** Un échec en PoC coûte 12 JH au lieu de 45 JH, soit $45 - 12 = 33$ JH épargnés.
- **Interprétation.** Une PoC qui échoue n'est pas un échec de projet : c'est exactement son travail.

## Règle 3 — La valeur minimale se chiffre avant le lancement

« Minimal » ne veut pas dire « à l'aveugle ». Le MVP se définit par **trois nombres** fixés avant le lancement :

- un **seuil d'adoption** ;
- une **population** de pilotes ;
- une **durée** d'observation.

Sans eux, n'importe quel résultat se raconte en succès. Le taux d'adoption d'une semaine est la part des pilotes qui ont utilisé le produit cette semaine-là :

$$a = \frac{\text{utilisateurs actifs dans la semaine}}{\text{nombre de pilotes}}$$

L'hypothèse est validée si $a \geq$ seuil **chaque semaine** de la durée d'observation.

**Ce que cela représente.**

- **Données.** Application Interventions : 20 pilotes, seuil 0,60, durée 4 semaines.
- **Méthode.** Le seuil en effectif vaut $0{,}60 \times 20 = 12$ utilisateurs actifs.
- **Résultat.** Il faut au moins 12 actifs chaque semaine : $13 \geq 12$ en semaine 1, puis $11 < 12$.
- **Interprétation.** Un seuil est une **ligne de décision**, pas un objectif de communication : il transforme « ça a plu ? » en un « oui » ou un « non ».

Le budget du MVP se fixe de la même façon : 30 JH, au-delà desquels on n'a plus le droit de « compléter » l'écran qui manque. L'exemple travaillé (dessin 5) montre la courbe et la décision qui en sort.

## Règle 4 — Apprendre n'est pas vendre

Un MVP ne sert pas à convaincre un sponsor : il sert à produire un apprentissage. Ries oppose deux familles de mesures (dessin 3) :

- les **métriques de vanité** (*vanity metrics*) : téléchargements, visites, applaudissements en réunion. Elles montent toujours et ne décident jamais ;
- les **métriques d'apprentissage** (*actionable metrics*, sur lesquelles on peut agir) : adoption hebdomadaire, temps avant la première action utile, remarques structurées. On les compare au seuil.

La règle prévient le pilote transformé en vitrine : on choisit des pilotes **représentatifs**, et on publie la courbe, pas le total.

![Dessin 3 : deux colonnes, à gauche les métriques de vanité (1 200 téléchargements, « les pilotes adorent », un total sans tendance, aucune décision possible) ; à droite les métriques d'apprentissage (13 actifs sur 20, temps avant la première action utile, tendance par semaine, seuil décidé avant le lancement)](img/mvp-metriques.svg)

**Sur le schéma.**

- **Colonne de gauche.** « 1 200 téléchargements » : un total qui ne peut que monter.
- **Colonne de droite.** « 13 actifs sur 20 », soit $\frac{13}{20} = 0{,}65$, comparé au seuil de 0,60.
- **Interprétation.** Une réunion de pilotage qui cite des totaux et jamais de tendance a fait du MVP un objet de vente.

## Règle 5 — Le MVP n'est pas le produit : prévoir la sortie

Le risque le plus coûteux du MVP est son succès : faute de refonte financée, l'objet jetable devient **le produit définitif**.

Trois ans plus tard, il faut le reprendre. Sur l'application Interventions, la reprise du socle MVP est estimée à 180 JH, soit neuf mois d'un développeur à 20 jours ouvrés par mois.

La courbe des coûts explique pourquoi on apprend tôt (dessin 4) : un tour de boucle coûte 12 JH au stade PoC, 30 JH au stade MVP, 120 JH pour la première version (V1) et environ 400 JH une fois le produit déployé chez tous les utilisateurs.

![Dessin 4 : deux panneaux, 1. coût d'un cycle d'apprentissage selon le stade (PoC 12, MVP 30, V1 120, déploiement 400 jours-homme) ; 2. le MVP livré en 30 jours-homme qui, sans refonte financée, devient le produit de fait, avec une reprise estimée à 180 jours-homme](img/mvp-cout-iteration.svg)

**Ce que cela représente.**

- **Données.** Coût d'un tour de boucle : 12, 30, 120 puis 400 JH.
- **Méthode.** On rapporte le dernier stade au premier : $r = \frac{400}{12}$.
- **Résultat.** $r \approx 33$ : une erreur découverte après déploiement coûte environ 33 PoC.
- **Interprétation.** Les écarts entre stades grandissent (18, 90, puis 280 JH) : apprendre tôt coûte des jours, apprendre tard coûte des mois.

Il en sort deux règles de sortie :

- une ligne budgétaire de **refonte**, inscrite dès le MVP ;
- un **critère de passage** en produit : le seuil tient sur la durée. On ne passe pas au produit parce que « ça tourne », mais parce que l'hypothèse de valeur a été confirmée.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| PoC | Test de faisabilité technique, code jetable | Algorithme de suggestion : 12 JH, précision attendue ≥ 0,70 |
| Prototype | Maquette cliquable, sans usage réel | 8 JH, sert aux entretiens, ne mesure rien |
| MVP | Vrai produit minimal, mesuré sur la durée | 3 écrans, 30 JH, 20 pilotes, 4 semaines |
| Produit | Maintenu, supporté, amélioré | +120 JH, engagement de service |
| Hypothèse risquée | Celle qui, si elle tombe, invalide l'investissement | « l'algorithme bat le tri par date » |
| Apprentissage validé | Ce que la mesure a confirmé ou réfuté | « la saisie fait double emploi » |
| Seuil d'adoption | Part de pilotes actifs, décidée avant le lancement | 12 actifs sur 20, soit 0,60 |
| Pivot | Changement de cap décidé par la mesure | Garder la clôture, retirer la saisie |
| JH | Jour-homme, unité de charge | PoC de 12 JH : $12 / 5 = 2{,}4$ semaines d'un développeur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    TL["Test and learn<br/>Lean Startup<br/>pratique de terrain,<br/>pas encore de cours"] --> MVP["MVP et PoC<br/>prouver la valeur<br/>avant d'investir"]
    MVP --> SC["Scrum<br/>un incrément<br/>à chaque Sprint"]
    SC --> KB["Kanban"]
    KB --> SB2["Scrumban"]
    SB2 --> SA["SAFe<br/>à l'échelle"]
```

MVP et PoC est le **premier maillon** du fil 2 : il vient du terrain et du Lean Startup. Il apporte au fil son socle : **toute méthode agile raccourcit la boucle construire – mesurer – apprendre**. Tant que la boucle ne tourne pas, le reste est de la cérémonie.

[Scrum](scrum.md) transforme cette boucle en rythme permanent. Chaque Sprint, d'un mois au plus selon le Guide Scrum (2020), livre un Incrément qui respecte la Definition of Done :

- la Sprint Review joue le rôle du « mesurer » ;
- la Sprint Retrospective joue le rôle de l'« apprendre » ;
- le Product Backlog est réordonné à chaque Sprint.

En aval, [Kanban](kanban.md) applique la même boucle au flux de travail, et [SAFe](safe.md) à toute l'organisation.

# Exemple travaillé

L'équipe Interventions (4 développeurs) doit trancher entre F1 (algorithme de suggestion, 45 JH si on le construit) et F2 (socle minimal de saisie et de clôture, 30 JH). Elle refuse de parier les 75 JH d'un coup et déroule la séquence PoC, puis MVP.

**Étape 1 — Formuler les hypothèses et choisir la plus risquée.** Les deux hypothèses sont chiffrées :

- **H1 (faisabilité).** L'algorithme classe les interventions urgentes avec une précision d'au moins 0,70, contre 0,55 pour le tri par date.
- **H2 (valeur).** Au moins 60 % des 20 pilotes utilisent l'application chaque semaine, pendant 4 semaines.

Si H1 tombe, toute F1 est perdue : c'est l'hypothèse la plus risquée, elle passe en premier.

**Étape 2 — La PoC (12 JH).** Un développeur y travaille 12 jours ouvrés, soit environ deux semaines et demie, sur 4 800 interventions historiques. Résultat : une précision de 0,78 sur les données de test, au-dessus du seuil de 0,70. H1 est validée.

Rien ne dit pourtant que les techniciens utiliseront l'outil : les 45 JH de F1 attendent la preuve d'usage.

**Étape 3 — Le MVP (30 JH).** Trois développeurs le construisent en deux semaines : $3 \times 10 = 30$ JH. Trois écrans seulement : saisie, liste, clôture. Il est lancé auprès de 20 pilotes, avec le seuil fixé **avant** : 12 utilisateurs actifs par semaine.

**Étape 4 — Mesurer semaine par semaine.** Les relevés donnent 13, 11, 9 puis 8 actifs.

:::: calcul Les taux d'adoption des quatre semaines

- [3] Le taux d'une semaine divise les actifs par les pilotes : $a = \dfrac{\text{actifs}}{20}$.

- [4] Semaine 1 : $a_1 = \dfrac{13}{20} = 0{,}65$, et $0{,}65 \geq 0{,}60$.

- [4] Semaine 2 : $a_2 = \dfrac{11}{20} = 0{,}55$, et $0{,}55 < 0{,}60$.

- [4] Semaines 3 et 4 : $a_3 = \dfrac{9}{20} = 0{,}45$ et $a_4 = \dfrac{8}{20} = 0{,}40$.

- [2] La baisse entre la première et la dernière semaine vaut :

  $$a_1 - a_4 = 0{,}65 - 0{,}40 = 0{,}25$$

- [1] Résultat : le seuil est franchi en semaine 1 seulement, puis perdu ; la baisse de 0,25 représente $0{,}25 \times 20 = 5$ pilotes.

::::

**Étape 5 — Apprendre et décider.** Les traces montrent que 14 pilotes sur 20 n'ont utilisé que l'écran de clôture (temps médian : 40 secondes). L'écran de saisie fait double emploi avec l'outil existant.

Décision : **pivoter le périmètre**. On garde la clôture mobile, avec une notification par courriel, on retire la saisie, et on mesure de nouveau pendant 4 semaines.

L'apprentissage a coûté $12 + 30 = 42$ JH, contre 75 JH pour le pari complet, sans compter le support. Surtout, les 45 JH de F1 ne sont pas engagés tant que l'usage n'est pas prouvé.

```python run
PILOTS = 20
THRESHOLD = 0.60
POC_COST = 12
MVP_COST = 30
FULL_BET = 75
DEPLOYED_LOOP_COST = 400

active_users = {"S1": 13, "S2": 11, "S3": 9, "S4": 8}
for week, active in active_users.items():
    rate = active / PILOTS
    verdict = "au-dessus du seuil" if rate >= THRESHOLD else "sous le seuil"
    print(f"{week} : {active} actifs, taux = {rate:.2f} ({verdict})")
drop = (active_users["S1"] - active_users["S4"]) / PILOTS
print(f"baisse S1 - S4 : {drop:.2f}, soit {drop * PILOTS:.0f} pilotes")
learning_cost = POC_COST + MVP_COST
print(f"coût de l'apprentissage : {learning_cost} JH, contre {FULL_BET} JH pour le pari complet")
print(f"erreur après déploiement : {DEPLOYED_LOOP_COST / POC_COST:.0f} fois le prix d'une PoC")
```

![Dessin 5 : à gauche les deux options F1 (algorithme, 45 JH, PoC à 12 JH) et F2 (socle minimal, MVP à 30 JH, seuil de 12 actifs par semaine) ; à droite la courbe d'adoption hebdomadaire des 20 pilotes, 13, 11, 9 et 8, avec la ligne de seuil à 12 (0,60) franchie en S1 puis perdue](img/mvp-cas-adoption.svg)

**Sur le graphe.**

- **Ligne pointillée verte.** Le seuil, tracé à $0{,}60 \times 20 = 12$ utilisateurs actifs.
- **Point S1.** $\frac{13}{20} = 0{,}65$ : au-dessus de la ligne.
- **Points S2 à S4.** $0{,}55$, $0{,}45$ et $0{,}40$ : sous la ligne, de plus en plus bas.
- **Interprétation.** La pente, $0{,}65 - 0{,}40 = 0{,}25$, soit 5 pilotes perdus, déclenche le pivot ; le total d'utilisateurs ne le dirait pas.

# Pièges classiques

> **Piège classique** : confondre prototype et MVP. L'équipe montre une maquette cliquable de 8 JH en réunion, entend « très bien, on adore », et lance la construction complète.
>
> Conséquence : aucune donnée d'usage n'existe, la décision repose sur des impressions.
>
> Détection : si la seule « mesure » est un compte rendu de réunion, et non une courbe d'adoption hebdomadaire, on a testé l'enthousiasme, pas la valeur.

> **Piège n°2** : fixer le seuil après le lancement, ou ne pas le fixer. Le MVP sort, 9 pilotes sur 20 sont actifs ($\frac{9}{20} = 0{,}45$), et le sponsor proclame « presque un sur deux, bon démarrage ».
>
> Conséquence : sans seuil écrit, 0,45 se raconte en succès aussi bien que 0,90. Le projet continue six mois avant d'être arrêté, pour 60 JH perdus.
>
> Détection : demander le seuil chiffré, écrit et **daté d'avant** la mise à disposition. S'il n'existe pas, on arrête les frais ou on en fixe un tout de suite, avant la mesure suivante.

> **Piège n°3** : laisser le MVP devenir le produit définitif. Le socle de 30 JH tourne, aucune refonte n'est budgétée, et l'objet jetable devient le système de référence.
>
> Conséquence : à 3 ans, la reprise est estimée à 180 JH, et chaque évolution coûte le double du prévu.
>
> Détection : un produit dont le code date du MVP et qui n'a reçu aucun jour-homme d'évolution structurelle en 24 mois. La ligne « refonte » doit exister au budget dès le premier jour.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Chiffrer le coût d'une PoC avant de la lancer

Une équipe envisage une PoC sur un moteur de classement automatique des demandes. Un développeur senior y consacrera 10 jours, un alternant 8 jours ; le taux journalier est de 640 € pour le senior et de 320 € pour l'alternant. Si la PoC est concluante, la fonctionnalité complète demandera 90 JH au tarif senior.

1. Quel est le coût de la PoC en jours-homme ?
2. Quel est son coût en euros ?
3. Quelle part ce coût représente-t-il de la construction directe ($90 \times 640$ €) ?
4. La probabilité que l'approche échoue vaut 0,25. On suppose que la PoC détecte toujours l'échec, et qu'une construction ratée est entièrement perdue. La PoC est-elle rentable en espérance ?

**Solution.**

1. La charge s'additionne quel que soit le profil : $10 + 8 = 18$ JH.

2. Le senior coûte $10 \times 640 = 6\,400$ € et l'alternant $8 \times 320 = 2\,560$ € : la PoC coûte $8\,960$ €.

3. La construction directe coûte $90 \times 640 = 57\,600$ €. La PoC en vaut $\frac{8\,960}{57\,600} \approx 0{,}16$, soit 16 %. En jours-homme, le rapport serait $\frac{18}{90} = 0{,}20$ : l'alternant, moins cher, fait baisser la part en euros.

4. Oui. La construction directe perd en moyenne $0{,}25 \times 57\,600 = 14\,400$ € ; la PoC ne coûte que $8\,960$ €, et économise donc $14\,400 - 8\,960 = 5\,440$ € en espérance. Son pire cas est borné : on perd au plus 8 960 € au lieu de 57 600 €.

::: demonstration

**Données.** Charges 10 JH (senior) et 8 JH (alternant), taux 640 €/JH et 320 €/JH ; construction directe 90 JH à 640 €/JH ; probabilité d'échec $p = 0{,}25$.

**On cherche.** La charge et le coût de la PoC, leur part dans la construction directe, et l'économie espérée.

**Raisonnement.** Démonstration directe : on additionne les coûts par profil, puis on compare les coûts espérés avec et sans PoC.

La charge de la PoC est la somme des jours des deux profils :

$$N = 10 + 8 = 18$$

Le coût de chaque profil est sa charge multipliée par son taux journalier, puis on additionne :

$$C_{\text{PoC}} = 10 \times 640 + 8 \times 320 = 6\,400 + 2\,560 = 8\,960$$

La construction directe coûte :

$$C_{\text{dir}} = 90 \times 640 = 57\,600$$

On divise le coût de la PoC par celui de la construction directe :

$$\frac{C_{\text{PoC}}}{C_{\text{dir}}} = \frac{8\,960}{57\,600} \approx 0{,}16$$

Sans PoC, on paie toujours la construction directe, et on la perd avec la probabilité $p$. La perte espérée vaut :

$$p \times C_{\text{dir}} = 0{,}25 \times 57\,600 = 14\,400$$

Avec la PoC, on paie toujours la PoC, mais on ne construit que si elle réussit, avec la probabilité $1 - p = 0{,}75$ :

$$C_{\text{PoC}} + (1 - p) \times C_{\text{dir}} = 8\,960 + 0{,}75 \times 57\,600 = 52\,160$$

L'économie espérée est la différence des deux coûts espérés :

$$57\,600 - 52\,160 = 5\,440$$

**Conclusion.** La PoC coûte 18 JH, soit 8 960 €, environ 16 % de la construction directe ; elle fait économiser 5 440 € en espérance : elle est rentable.

:::

```python run
SENIOR_DAYS = 10
JUNIOR_DAYS = 8
SENIOR_RATE = 640
JUNIOR_RATE = 320
FULL_BUILD_DAYS = 90
FAILURE_PROBABILITY = 0.25

poc_days = SENIOR_DAYS + JUNIOR_DAYS
poc_cost = SENIOR_DAYS * SENIOR_RATE + JUNIOR_DAYS * JUNIOR_RATE
direct_cost = FULL_BUILD_DAYS * SENIOR_RATE
share = poc_cost / direct_cost
expected_loss = FAILURE_PROBABILITY * direct_cost
cost_with_poc = poc_cost + (1 - FAILURE_PROBABILITY) * direct_cost
saving = direct_cost - cost_with_poc
print(f"charge de la PoC : {poc_days} JH")
print(f"coût de la PoC : {poc_cost} €, construction directe : {direct_cost} €")
print(f"part : {share:.2f} (en JH : {poc_days / FULL_BUILD_DAYS:.2f})")
print(f"perte espérée sans PoC : {expected_loss:.0f} €")
print(f"coût espéré avec PoC : {cost_with_poc:.0f} €, économie : {saving:.0f} €")
```

![Dessin 6 : comparaison des coûts, la PoC à 18 jours-homme coûte 8 960 €, la construction directe à 90 jours-homme coûte 57 600 €, soit un ratio d'environ 0,16](img/mvp-ex1-couts.svg)

**Sur le graphe.**

- **Barre de la PoC.** Sa longueur vaut $\frac{8\,960}{57\,600} \approx 16\ \%$ de celle de la construction directe.
- **Rapport inverse.** $\frac{57\,600}{8\,960} \approx 6{,}4$.
- **Interprétation.** On peut se permettre six PoC ratées pour le prix d'une seule construction directe ratée.

## Exercice 2 — Poser le seuil d'adoption et lire les résultats

Un portail interne de gestion des absences part en pilote avec 40 utilisateurs. Le seuil, décidé avant le lancement, est une adoption hebdomadaire d'au moins 0,70 pendant 4 semaines. Utilisateurs actifs mesurés : S1 = 24, S2 = 29, S3 = 31, S4 = 28.

1. Combien d'utilisateurs actifs le seuil représente-t-il ?
2. Quel est le taux de la semaine 1 ?
3. Quel est le nombre moyen d'actifs sur les 4 semaines, et le taux moyen ?
4. Le seuil est-il atteint durablement ? Que décidez-vous ?

**Solution.**

1. Le seuil en effectif vaut $0{,}70 \times 40 = 28$ utilisateurs actifs par semaine.

2. $\frac{24}{40} = 0{,}60$ : la semaine 1 passe **sous** le seuil.

3. La moyenne vaut $\frac{24 + 29 + 31 + 28}{4} = \frac{112}{4} = 28$ actifs, soit un taux de $\frac{28}{40} = 0{,}70$ : exactement le seuil.

4. Non. Le seuil exige 0,70 **chaque** semaine, et S1 vaut 0,60 ; une moyenne pile au seuil ne laisse aucune marge. On prolonge l'observation de 4 semaines en étudiant la semaine 1 (montée en charge, formation manquée ?), et on ne valide que si chaque semaine compte au moins 28 actifs.

::: demonstration

**Données.** $n = 40$ pilotes, seuil $s = 0{,}70$, actifs $(24\,;\,29\,;\,31\,;\,28)$ sur les semaines S1 à S4.

**On cherche.** Le seuil en effectif, les taux hebdomadaires, la moyenne, et si l'hypothèse est validée.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le seuil en effectif, puis on examine chaque semaine.

Le seuil en effectif est le seuil multiplié par le nombre de pilotes :

$$s \times n = 0{,}70 \times 40 = 28$$

Cas de la semaine 1 : le nombre d'actifs reste sous le seuil.

$$24 < 28$$

Son taux vaut donc :

$$a_1 = \frac{24}{40} = 0{,}60$$

Cas des semaines 2 à 4 : chaque nombre d'actifs atteint le seuil.

$$29 \geq 28 \qquad 31 \geq 28 \qquad 28 \geq 28$$

La moyenne des actifs vaut :

$$\bar{x} = \frac{24 + 29 + 31 + 28}{4} = \frac{112}{4} = 28$$

Le taux moyen est la moyenne rapportée aux pilotes :

$$\frac{28}{40} = 0{,}70$$

**Conclusion.** Le seuil vaut 28 actifs ; la semaine 1 est à 0,60, sous le seuil, et la moyenne tombe pile à 0,70 : le seuil n'est pas atteint durablement, on prolonge l'observation de 4 semaines.

:::

```python run
PILOTS = 40
THRESHOLD = 0.70

active_users = {"S1": 24, "S2": 29, "S3": 31, "S4": 28}
threshold_users = round(THRESHOLD * PILOTS)
print(f"seuil en effectif : {threshold_users:.0f} actifs")
for week, active in active_users.items():
    rate = active / PILOTS
    verdict = "atteint" if active >= threshold_users else "non atteint"
    print(f"{week} : {active} actifs, taux = {rate:.3f} ({verdict})")
mean_users = sum(active_users.values()) / len(active_users)
print(f"moyenne : {mean_users:.0f} actifs, taux moyen = {mean_users / PILOTS:.2f}")
durable = all(active >= threshold_users for active in active_users.values())
print("seuil atteint chaque semaine :", "oui" if durable else "non")
```

![Dessin 7 : adoption hebdomadaire du portail absences, 24, 29, 31 et 28 pilotes actifs sur 40, avec la ligne de seuil à 28 (0,70) ; la moyenne tombe exactement sur le seuil mais la semaine 1 passe dessous](img/mvp-ex2-adoption.svg)

**Sur le graphe.**

- **Points S2 à S4.** $\frac{29}{40} = 0{,}725$, $\frac{31}{40} = 0{,}775$ et $\frac{28}{40} = 0{,}70$ : au-dessus de la ligne verte ou dessus.
- **Point S1.** $\frac{24}{40} = 0{,}60$ : le seul sous la ligne, à $28 - 24 = 4$ utilisateurs.
- **Interprétation.** Ces 4 utilisateurs empêchent de valider l'hypothèse, malgré une moyenne de 28.

## Exercice 3 — PoC d'abord ou tout construire ? (exercice pivot : décision)

Le socle MVP contient un module d'aide à la décision dont la faisabilité est incertaine : sa probabilité de succès est estimée à 0,5.

- **Option A** : tout construire d'un coup (60 JH). Si le module échoue, il faut reprendre le parcours utilisateur pour 25 JH de plus.
- **Option B** : une PoC de 10 JH d'abord. Si elle réussit, le MVP complet coûte 60 JH ; si elle échoue, on bascule sur une variante simple qui coûte 45 JH.

1. Quel est le coût moyen de l'option A ?
2. Quel est le coût moyen de l'option B ?
3. Quels sont les pires cas de chaque option ?
4. Quelle option retenir, et pourquoi ?

**Solution.**

1. On pondère le surcoût par sa probabilité : $60 + 0{,}5 \times 25 = 72{,}5$ JH.

2. On pondère les deux issues de la PoC, $10 + 60 = 70$ JH et $10 + 45 = 55$ JH : $0{,}5 \times 70 + 0{,}5 \times 55 = 62{,}5$ JH.

3. Pire cas de A : l'échec, $60 + 25 = 85$ JH. Pire cas de B : la réussite, 70 JH, car l'échec ne coûte que 55 JH.

4. On retient B. Elle coûte $72{,}5 - 62{,}5 = 10$ JH de moins en moyenne, et son pire cas, 70 JH, reste sous celui de A, 85 JH. Si tout va bien, B coûte 10 JH de plus que A (70 contre 60) : c'est le prix de l'information. Si tout va mal, B en économise 30 (55 contre 85).

::: demonstration

**Données.** Probabilité de succès $p = 0{,}5$. Option A : 60 JH, plus 25 JH en cas d'échec. Option B : PoC de 10 JH, puis 60 JH en cas de succès ou 45 JH en cas d'échec.

**On cherche.** Le coût moyen et le pire cas de chaque option.

**Raisonnement.** Raisonnement par disjonction de cas : on chiffre chaque option dans le cas du succès et dans le cas de l'échec, puis on pondère par les probabilités.

Cas du succès : A coûte 60 JH et B coûte la PoC plus le MVP.

$$10 + 60 = 70$$

Cas de l'échec : A coûte la construction plus la reprise.

$$60 + 25 = 85$$

Dans le même cas, B coûte la PoC plus la variante simple :

$$10 + 45 = 55$$

Le coût moyen pondère chaque cas par sa probabilité.

:::: calcul Les coûts moyens des deux options

- [3] Le coût moyen d'une option est la somme des coûts de chaque cas multipliés par leur probabilité : $\bar{C} = p \times C_{\text{succès}} + (1 - p) \times C_{\text{échec}}$.

- [4] Les deux cas couvrent toutes les possibilités : $p + (1 - p) = 0{,}5 + 0{,}5 = 1$.

- [4] Pour A : $\bar{C}_A = 0{,}5 \times 60 + 0{,}5 \times 85 = 30 + 42{,}5$.

- [4] Pour B : $\bar{C}_B = 0{,}5 \times 70 + 0{,}5 \times 55 = 35 + 27{,}5$.

- [2] On additionne, puis on compare :

  $$\bar{C}_A - \bar{C}_B = 72{,}5 - 62{,}5 = 10$$

- [1] Résultat : $\bar{C}_A = 72{,}5$ JH et $\bar{C}_B = 62{,}5$ JH.

::::

Le pire cas de chaque option est le plus grand de ses deux coûts. Pour A et pour B :

$$\max(60\,;\,85) = 85 \qquad \max(70\,;\,55) = 70$$

**Conclusion.** L'option B coûte 62,5 JH en moyenne contre 72,5 JH pour A, et son pire cas vaut 70 JH contre 85 JH : on retient B.

:::

```python run
SUCCESS_PROBABILITY = 0.5
BUILD_ALL = 60
REWORK = 25
POC = 10
FULL_MVP = 60
SIMPLE_VARIANT = 45

option_a = {"succès": BUILD_ALL, "échec": BUILD_ALL + REWORK}
option_b = {"succès": POC + FULL_MVP, "échec": POC + SIMPLE_VARIANT}
for name, costs in (("A", option_a), ("B", option_b)):
    mean = SUCCESS_PROBABILITY * costs["succès"] + (1 - SUCCESS_PROBABILITY) * costs["échec"]
    worst = max(costs.values())
    print(f"option {name} : succès {costs['succès']} JH, échec {costs['échec']} JH, "
          f"moyenne {mean:.1f} JH, pire cas {worst} JH")
```

![Dessin 8 : arbre de décision, option A tout construire (60 JH, échec à 0,5 donnant 85 JH, moyenne 72,5 JH) contre option B PoC d'abord (10 JH, réussite 70 JH ou échec 55 JH à 0,5 chacun, moyenne 62,5 JH) ; verdict : option B, 10 JH d'économie en moyenne et un pire cas à 70 contre 85](img/mvp-ex3-decision.svg)

**Sur le graphe.**

- **Branche de l'option A.** $60 + 0{,}5 \times 25 = 72{,}5$ JH en moyenne.
- **Branche de l'option B.** $\frac{70 + 55}{2} = 62{,}5$ JH en moyenne.
- **Écart moyen.** $0{,}5 \times (60 - 70) + 0{,}5 \times (85 - 55) = -5 + 15 = 10$ JH en faveur de B.
- **Interprétation.** La PoC coûte 10 JH de plus quand tout va bien, mais en épargne 30 quand tout va mal : elle plafonne le scénario défavorable.

# Ce qu'il faut retenir

- Une PoC achète une réponse technique, un MVP achète une réponse d'usage ; ni l'un ni l'autre ne vend.

  - $\boldsymbol{\text{PoC} \rightarrow \text{faisabilité} \qquad \text{MVP} \rightarrow \text{valeur d'usage}}$

- La valeur minimale se définit par un seuil chiffré, une population et une durée, fixés avant le lancement.

  - $\boldsymbol{a = \dfrac{\text{actifs}}{\text{pilotes}} \geq \text{seuil, chaque semaine}}$

- Le coût d'un apprentissage croît avec le stade : apprendre tôt coûte des jours, apprendre tard coûte des mois.

  - $\boldsymbol{\dfrac{400 \text{ JH (après déploiement)}}{12 \text{ JH (PoC)}} \approx 33}$

- Une décision sous incertitude se chiffre en espérance, et le test préalable plafonne le pire cas.

  - $\boldsymbol{\bar{C} = \sum_i p_i \times C_i}$

- Le MVP n'est pas le produit : sans refonte budgétée, l'objet jetable devient le système définitif.

  - $\boldsymbol{\text{reprise} = 180 \text{ JH} = 9 \text{ mois de } 20 \text{ jours d'un développeur}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer PoC, prototype, MVP, produit | Entonnoir de la preuve, coûts cumulés 12 → 170 JH | Ce que la méthode représente |
| Faire tourner la boucle | Construire – mesurer – apprendre, pivoter ou persévérer | Règle 1 |
| Choisir quoi tester en premier | L'hypothèse la plus risquée, au stade le moins cher | Règles 1 et 2 |
| Budgéter une PoC | $\sum \text{JH} \times \text{taux}$ ; 10 à 15 JH, code jetable | Règle 2 |
| Fixer un seuil de valeur | $a = \text{actifs} / \text{pilotes} \geq$ seuil, avant le lancement | Règle 3 |
| Reconnaître une fausse mesure | Métriques de vanité contre métriques d'apprentissage | Règle 4 |
| Décider de construire ou de tester d'abord | Coût moyen $\bar{C} = \sum p_i C_i$, pire cas plafonné | Exercice 3 |
| Éviter le MVP définitif | Ligne de refonte dès le MVP (180 JH ici) | Règle 5, piège n°3 |

# Ressources et liens

- [Le cycle construire–mesurer–apprendre du Lean Startup (Eric Ries)](https://www.youtube.com/results?search_query=lean+startup+eric+ries+construire+mesurer+apprendre)
- [MVP : exemples et contre-exemples de produits minimum viables](https://www.youtube.com/results?search_query=mvp+minimum+viable+product+exemples+fran%C3%A7ais)
- [PoC, prototype, MVP : les différences expliquées](https://www.youtube.com/results?search_query=proof+of+concept+vs+prototype+vs+mvp+diff%C3%A9rence)
- [Le test and learn en gestion de produit](https://www.youtube.com/results?search_query=test+and+learn+m%C3%A9thode+produit)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
