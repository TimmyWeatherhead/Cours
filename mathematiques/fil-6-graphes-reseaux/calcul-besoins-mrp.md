---
id: Timmy-MAT-GRA-CBES-001
titre: Calcul des besoins (MRP) : quoi commander, combien et quand
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, MRP, calcul des besoins, nomenclature, besoin net, taille de lot, délai]
metiers: [Approvisionnement et logistique, Acquisition de moyens industriels, Méthodes]
ordre: 11
resume: Soixante chariots à livrer dans trois semaines, et une vis qui manque arrête tout. Le calcul des besoins part du programme de livraison, descend la nomenclature, retire ce que l'on a déjà et remonte le temps. Il dit pour chaque pièce combien en commander, et quelle semaine.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [PERT et chemin critique](graphes-ordonnancement-pert.md) · [lot économique de Wilson](gestion-stocks-wilson.md) · **Sert à** : [files d'attente et dimensionnement](files-attente-dimensionnement.md), [calculer la capacité d'une ligne](../../conception-industrielle/fil-3-acquisition-et-integration/calculer-capacite-ligne.md) (conception industrielle), [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressource R3.08 « Organisation et pilotage industriel » : « Gestion des stocks, calcul des besoins et des charges (MRP - GPAO - ERP) »

**À la fin de ce cours, vous saurez :**

- dire quel stock compte, et calculer un besoin net (exercices 1 et 2) ;
- descendre une nomenclature à plusieurs niveaux (exercices 3 et 7) ;
- arrondir à un lot et prévoir les rebuts (exercice 4) ;
- dater un ordre et corriger une proposition fausse (exercice 5) ;
- expliquer pourquoi une pièce de plus peut bousculer tout un plan (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** L'entreprise et les valeurs des exemples sont inventées. Les semaines sont notées S1, S2, S3…

# Ce que la notion représente

## Les sandwichs du samedi

Samedi midi, il faut 24 sandwichs. Chacun prend 2 tranches de pain, donc il faut 48 tranches.

Dans la cuisine, il en reste 10. Mais 4 sont promises au petit déjeuner : on ne peut compter que sur 6. Il manque 42 tranches. La boulangerie vend des sachets de 20 : on en prend 3, et il restera 18 tranches.

Reste la date. Le pain se commande la veille, et les sandwichs se préparent le samedi matin. La commande part donc **vendredi matin**. Samedi midi, il serait trop tard.

![Du besoin à la commande : 24 sandwichs demandent 48 tranches ; on retire 6 tranches libres, il en manque 42 ; trois sachets de 20 en donnent 60 et il en reste 18](img/mrp-sandwichs.svg)

**Sur le schéma.**

- **Barre bleue.** Le **besoin brut** : tout ce que la recette demande.
- **Barre orange.** Le **besoin net** : ce qui manque, une fois retiré le stock libre.
- **Barre verte.** La quantité commandée, arrondie au sachet.
- **Interprétation.** Trois nombres différents pour la même tranche de pain. Les confondre, c'est commander trop, ou pas assez.

::: facile
On part de ce que l'on veut livrer.
On compte les pièces nécessaires.
On retire celles que l'on a déjà.
On commande le reste assez tôt.
:::

## Un besoin que l'on prévoit, un besoin que l'on calcule

Combien de clients achèteront un chariot le mois prochain ? Personne ne le sait : c'est une **demande indépendante**. On la prévoit, ou on lit le carnet de commandes.

Combien de roulettes faudra-t-il ? Quatre par chariot, ni plus ni moins. C'est une **demande dépendante** : elle se calcule. La prévoir avec une moyenne serait ajouter un doute là où il n'y en a pas.

Le **calcul des besoins** (MRP), en anglais *material requirements planning*, exploite cette différence. On prévoit les produits finis, et l'on calcule tout le reste.

| Situation | Le calcul des besoins… | Quoi utiliser |
|---|---|---|
| Produit assemblé, plusieurs niveaux de pièces | **convient bien** | ce cours |
| Gants, colle, vis de tous les jours | **est trop lourd** | seuil de commande et [lot de Wilson](gestion-stocks-wilson.md) |
| Consommation régulière entre deux postes voisins | **peut être remplacé** | [Kanban](../../management-de-projet/fil-2-agilite/kanban.md) |
| Pièce unique, jamais refaite | **sert peu** : tout est nouveau | [PERT](graphes-ordonnancement-pert.md) |

::: facile
On devine combien de chariots seront vendus.
On calcule le nombre de roulettes.
Un chariot a toujours 4 roulettes.
Il suffit donc de multiplier.
:::

## La recette, le placard et le calendrier

Le calcul a besoin de trois documents, comme en cuisine :

- **La recette.** C'est la **nomenclature** : la liste des pièces d'un produit, avec leurs quantités, niveau par niveau.
- **Le placard.** C'est l'état des stocks, avec ce qui est promis, ce qui est bloqué et ce qui doit arriver.
- **Le calendrier.** C'est le **programme directeur de production** : combien de produits finis, et pour quelle semaine.

On y ajoute deux réglages par article : son délai, et sa taille de lot.

Le résultat est une liste de propositions. « Lancer 140 roulettes en S4 » n'est pas encore un ordre. Un planificateur vérifie que l'atelier a le temps, et que le fournisseur suit.

```mermaid
flowchart TB
    P["Programme :<br/>combien, quand"] --> C["Calcul des<br/>besoins"]
    N["Nomenclature :<br/>quelles pièces"] --> C
    S["Stocks et<br/>arrivées"] --> C
    C --> O["Propositions<br/>d'ordres"]
    O --> V["Vérification,<br/>puis lancement"]
```

::: facile
Il faut 3 documents.
La recette dit quelles pièces il faut.
Le placard dit ce que l'on a.
Le calendrier dit pour quand.
Le calcul propose, une personne décide.
:::

> **À retenir** : on multiplie en descendant la nomenclature, on soustrait le stock à chaque étage, et l'on recule dans le temps.

# Les formules

Toutes les formules suivent le même produit. AeroRive monte des chariots d'atelier : un châssis, quatre roulettes et des vis. Chaque roulette arrive en pièces et se monte avec deux vis.

## Descendre la nomenclature

La nomenclature est un **graphe orienté** : un sommet par article, une flèche du produit vers chaque pièce qu'il contient. Le nombre écrit sur la flèche est la quantité par produit.

![Nomenclature du chariot : 1 châssis, 4 roulettes et 4 vis directement ; chaque roulette contient 2 vis ; la vis est reliée à deux articles et se range au niveau le plus bas, le niveau 2](img/mrp-nomenclature.svg)

Pour savoir combien un produit contient d'exemplaires d'une pièce, on multiplie le long de chaque chemin, puis on additionne les chemins :

$$n_X = \sum_{\text{chemins}} q_1 \times q_2 \times \dots \times q_k$$

- $n_X$ : le nombre de pièces X dans un produit fini ;
- $q_1, \dots, q_k$ : les quantités écrites sur les flèches d'un chemin.

**Ce que cela représente.**

- **Données.** Deux chemins vont du chariot à la vis : l'un direct (4 vis), l'autre par les roulettes (4 roulettes, 2 vis chacune).
- **Résultat.** $n_V = 4 + 4 \times 2 = 12$ vis par chariot.
- **Interprétation.** Celui qui oublie un chemin commande 4 ou 8 vis. Le montage s'arrête au premier chariot.

Dans le calcul semaine par semaine, on ne multiplie pas d'un coup. On traite les articles **niveau par niveau**, car chaque étage a son stock et son délai. Un article présent à plusieurs niveaux se range au plus bas : la vis attend que le chariot et la roulette soient calculés.

Le **besoin brut** d'une pièce vient alors des lancements de ses parents :

$$B_X(t) = \sum_{P} q_{P,X}\, L_P(t)$$

- $B_X(t)$ : le besoin brut de la pièce X, en semaine $t$ ;
- $L_P(t)$ : la quantité du parent P que l'on lance en semaine $t$ ;
- $q_{P,X}$ : le nombre de pièces X dans un parent P.

::: demonstration Multiplier sur un chemin, additionner les chemins

**Données.** Une nomenclature sans boucle. Le produit fini contient $q_{P}$ exemplaires de chaque article P du niveau 1, et chaque article P contient $n_{P,X}$ pièces X.

**On cherche.** Le nombre $n_X$ de pièces X dans un produit fini.

**Raisonnement.** Démonstration par récurrence sur le nombre de niveaux.

**Étape 1, un seul niveau.** Il n'y a qu'une flèche du produit vers X. Le nombre de pièces est la quantité écrite sur cette flèche, et la formule est vraie.

**Étape 2, on ajoute un niveau.** On suppose la formule vraie pour chaque article P du niveau 1. Les $q_P$ exemplaires de P apportent chacun $n_{P,X}$ pièces. On additionne sur tous les articles P :

$$n_X = \sum_{P} q_P\, n_{P,X}$$

**Étape 3, on reconnaît les chemins.** Par hypothèse, $n_{P,X}$ est une somme de produits, un par chemin de P vers X. Multiplier par $q_P$ ajoute la première flèche à chacun de ces chemins. On obtient tous les chemins du produit vers X, une seule fois chacun.

**Conclusion.** Le nombre $n_X$ est la somme, sur tous les chemins, des produits des quantités. C'est un nombre de pièces par produit fini. Lancer $L_P(t)$ parents consomme de même $q_{P,X} L_P(t)$ pièces X, d'où le besoin brut.

**Source.** [Stanley B. Gershwin, *Material Requirements Planning*, MIT OpenCourseWare (Massachusetts Institute of Technology), 2016 (en anglais), parties « Bill of Materials » et « BOM Explosion » : les lancements d'un niveau sont les besoins bruts du suivant](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/4eec617bb52d64f4ea1bed6d9905bc00_MIT2_854F16_MatrialRequire.pdf)

:::

## Calculer le besoin net

Tout le stock n'est pas disponible. Avant de soustraire, on trie :

| Ce que montre l'ordinateur | Compte-t-il ? |
|---|---|
| stock libre | oui |
| stock réservé à une autre commande | non |
| lot en contrôle, ou bloqué par la qualité | non, tant qu'il n'est pas libéré |
| commande ferme, date confirmée par le fournisseur | oui, à partir de sa semaine d'arrivée |
| commande sans date confirmée | non, mais on la signale |

On avance ensuite semaine par semaine :

$$N(t) = \max\bigl(0 \,;\, B(t) - S(t-1) - A(t)\bigr)$$

Le stock de fin de semaine se met à jour avec la quantité reçue :

$$S(t) = S(t-1) + A(t) + R(t) - B(t)$$

- $B(t)$, $N(t)$ : le besoin brut et le besoin net de la semaine $t$ ;
- $S(t)$ : le stock libre prévu à la fin de la semaine $t$ ;
- $A(t)$ : les arrivées déjà commandées, utilisables en semaine $t$ ;
- $R(t)$ : la réception que le calcul propose, au moins égale à $N(t)$.

**Ce que cela représente.**

- **Données.** 90 roulettes en stock, 50 attendues en S4. Besoins bruts : 120 en S5, 160 en S6.
- **Résultat.** $S(5) = 90 + 50 - 120 = 20$, puis $N(6) = 160 - 20 = 140$.
- **Interprétation.** La S5 passe avec ce que l'on a. En S6, il manque 140 roulettes, pas 160.

::: demonstration Le besoin net est la plus petite réception qui évite la rupture

**Données.** Le stock $S(t-1)$, les arrivées $A(t)$ et le besoin $B(t)$, en pièces.

**On cherche.** La plus petite réception $R(t)$, positive ou nulle, qui garde un stock $S(t)$ positif ou nul.

**Raisonnement.** Raisonnement par disjonction de cas, selon que les pièces présentes suffisent ou non.

**Étape 1, écrire la condition.** Le stock final ne doit pas être négatif.

:::: calcul La réception minimale
- [3] Le stock de fin est ce qui était là, plus ce qui arrive, moins ce qui sort :

  $$S(t) = S(t-1) + A(t) + R(t) - B(t)$$

- [4] Il doit être positif ou nul :

  $$S(t-1) + A(t) + R(t) - B(t) \geq 0$$

- [1] On isole la réception :

  $$R(t) \geq B(t) - S(t-1) - A(t)$$

::::

**Étape 2, premier cas.** Si le membre de droite est négatif ou nul, les pièces présentes suffisent. La plus petite réception est 0.

**Étape 3, second cas.** Si le membre de droite est positif, c'est lui la plus petite réception possible.

**Conclusion.** Dans les deux cas, la plus petite réception est le plus grand des deux nombres 0 et $B(t) - S(t-1) - A(t)$. C'est le besoin net $N(t)$, en pièces.

**Source.** [Stanley B. Gershwin, *Material Requirements Planning*, MIT OpenCourseWare (Massachusetts Institute of Technology), 2016 (en anglais), partie « Netting »](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/4eec617bb52d64f4ea1bed6d9905bc00_MIT2_854F16_MatrialRequire.pdf)

:::

**Stock de sécurité.** Pour garder toujours $S_s$ pièces, on remplace $B(t)$ par $B(t) + S_s$ dans la première formule. On ne le fait qu'une fois : ces pièces restent au magasin, elles ne se consomment pas chaque semaine.

## Arrondir au lot, prévoir les rebuts

Le fournisseur vend rarement à la pièce. Et une fabrication perd des pièces en route. La quantité lancée tient compte des deux :

$$Q = a \left\lceil \frac{N}{a\,\rho} \right\rceil$$

- $Q$ : la quantité à lancer ;
- $a$ : la taille d'un lot ou d'un carton ;
- $\rho$ : le **rendement**, la part de pièces bonnes (1 si l'on n'attend aucun rebut) ;
- $\lceil x \rceil$ : le plus petit entier supérieur ou égal à $x$, l'arrondi au-dessus.

**Ce que cela représente.**

- **Données.** Il manque 300 vis, vendues par boîtes de 500, sans rebut.
- **Résultat.** $Q = 500 \times \lceil 0{,}6 \rceil = 500$ vis.
- **Interprétation.** Les 200 vis en trop ne sont pas perdues : elles entrent dans $S(t)$ et baissent les besoins nets suivants.

::: demonstration La plus petite quantité permise

**Données.** Un besoin net $N$ de pièces bonnes, un rendement $\rho$ compris entre 0 (exclu) et 1, un lot de $a$ pièces. On lance $k$ lots, avec $k$ entier.

**On cherche.** Le plus petit $k$ qui donne en moyenne au moins $N$ pièces bonnes.

**Raisonnement.** Démonstration directe : on compte les pièces bonnes, puis on isole $k$.

**Étape 1, les pièces bonnes.** Sur $k\,a$ pièces lancées, on en attend $k\,a\,\rho$ bonnes. La condition s'écrit :

$$k\,a\,\rho \geq N$$

**Étape 2, isoler le nombre de lots.** On divise par $a\,\rho$, qui est positif :

$$k \geq \frac{N}{a\,\rho}$$

**Étape 3, prendre un entier.** Le plus petit entier qui convient est l'arrondi au-dessus de ce quotient.

**Conclusion.** On lance $k = \lceil N/(a\rho) \rceil$ lots, soit $Q = k\,a$ pièces. Le rendement est une moyenne : le nombre réel de pièces bonnes peut tomber en dessous de $N$.

**Source.** [Stanley B. Gershwin, *Material Requirements Planning*, MIT OpenCourseWare (Massachusetts Institute of Technology), 2016 (en anglais), parties « Lot Sizing » et « Yield Loss »](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/4eec617bb52d64f4ea1bed6d9905bc00_MIT2_854F16_MatrialRequire.pdf)

:::

On choisit la règle de lot article par article :

| Règle | Ce que l'on lance | Avantage | Défaut |
|---|---|---|---|
| lot pour lot | le besoin net, chaque semaine | presque pas de stock | beaucoup de lancements |
| lot fixe | toujours la même quantité, par exemple le [lot de Wilson](gestion-stocks-wilson.md) | peu de lancements | du stock, et un plan qui saute |
| période fixe | les besoins de deux ou trois semaines | commandes régulières | du stock |

## Reculer dans le temps

Une pièce demandée en semaine $t$ se lance plus tôt, de la valeur de son **délai** $d$ :

$$t_{\text{lancement}} = t_{\text{besoin}} - d$$

Le délai va du lancement jusqu'à la pièce **utilisable**. Il contient l'attente, la fabrication, le transport et le contrôle à l'arrivée.

Quand les étages s'enchaînent, les délais s'ajoutent. Pour partir de zéro, sans aucun stock, il faut le plus long des chemins :

$$D = \max_{\text{chemins}} (d_1 + d_2 + \dots + d_k)$$

![Calendrier d'un chariot livré en S7 sans aucun stock : montage du chariot en S6, montage des roulettes en S4 et S5, achat des vis en S3, achat du châssis en S4 et S5 ; le chemin le plus long dure 4 semaines](img/mrp-calendrier.svg)

**Ce que cela représente.**

- **Données.** Délais, en semaines : chariot 1, châssis 2, roulette 2, vis 1.
- **Résultat.** $D = 1 + 2 + 1 = 4$ semaines, par la roulette et ses vis.
- **Interprétation.** Le châssis n'en demande que 3. Une vis à trois sous fixe la date du chariot.

::: demonstration Le délai total est le plus long chemin

**Données.** Une nomenclature sans boucle, sans aucun stock. Chaque article a un délai, et ne se lance que lorsque toutes ses pièces sont là.

**On cherche.** Le temps minimal $D$ entre le premier lancement et le produit fini.

**Raisonnement.** Démonstration directe : on remonte depuis la date de livraison $T$.

**Étape 1, le long d'un chemin.** Le produit fini se lance à $T - d_1$. Sa pièce doit être là à cette date, donc elle se lance à :

$$T - d_1 - d_2$$

On continue jusqu'au dernier article du chemin, lancé à $T - (d_1 + \dots + d_k)$.

**Étape 2, comparer les chemins.** Le premier lancement est la plus petite de ces dates. Elle correspond à la plus grande somme de délais.

**Conclusion.** Le délai total $D$ est la plus grande somme de délais sur un chemin, en semaines. C'est le calcul du chemin critique, sur le graphe de la nomenclature.

**Source.** [Stanley B. Gershwin, *Material Requirements Planning*, MIT OpenCourseWare (Massachusetts Institute of Technology), 2016 (en anglais), partie « Planning Algorithm »](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/4eec617bb52d64f4ea1bed6d9905bc00_MIT2_854F16_MatrialRequire.pdf)

:::

Si une date de lancement tombe avant aujourd'hui, le plan est en retard avant d'avoir commencé. On ne l'efface pas : on la traite comme une urgence.

## Vérifier le plan avant de lancer

Le calcul suppose que l'atelier peut tout faire et que les délais sont tenus. Quatre vérifications restent à faire à la main :

1. **La charge.** On compare les heures demandées aux heures disponibles, poste par poste. Le cours [Calculer la capacité d'une ligne](../../conception-industrielle/fil-3-acquisition-et-integration/calculer-capacite-ligne.md) apprend à trouver le goulot.
2. **Les données.** Un stock faux de 10 pièces donne un plan faux de 10 pièces, à tous les étages du dessous.
3. **La version.** Si une pièce est remplacée, la nouvelle nomenclature s'applique à partir d'une date écrite. On décide aussi quoi faire de l'ancien stock.
4. **La stabilité.** Un petit changement peut déplacer beaucoup d'ordres : c'est la **nervosité** du plan. On fige donc les premières semaines, et l'on n'y touche qu'avec un accord.

| Symbole | Signification | Exemple |
|---|---|---|
| $B(t)$ | besoin brut de la semaine $t$ | 160 roulettes en S6 |
| $N(t)$ | besoin net de la semaine $t$ | 140 roulettes en S6 |
| $S(t)$ | stock libre prévu en fin de semaine | 20 roulettes en S5 |
| $A(t)$ | arrivées déjà commandées | 50 roulettes en S4 |
| $R(t)$ | réception proposée par le calcul | 500 vis en S5 |
| $L_P(t)$ | lancement du parent P en semaine $t$ | 30 chariots en S5 |
| $d$, $D$ | délai d'un article, délai total | 2 semaines ; 4 semaines |
| $a$, $Q$ | taille de lot, quantité lancée | 500 vis |
| $\rho$ | rendement, part de pièces bonnes | 0,92 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    G["Graphes orientés,<br/>PERT"] --> M["Calcul des<br/>besoins"]
    W["Lot de<br/>Wilson"] --> M
    M --> A["Achats et<br/>ateliers"]
    M --> C["Charge et<br/>capacité"]
    A --> R["Contrôle à la<br/>réception"]
```

Le [PERT](graphes-ordonnancement-pert.md) enchaîne des tâches et cherche le plus long chemin. Ici, les sommets sont des pièces, et le même calcul donne le délai total. Le [lot de Wilson](gestion-stocks-wilson.md) suppose une demande régulière ; le calcul des besoins accepte une demande qui change chaque semaine.

À l'autre bout, le lot reçu passe au contrôle. Tant qu'il est bloqué, il ne compte pas dans le stock. Le cours [Plans d'échantillonnage](../fil-4-statistiques/plans-echantillonnage-controle-reception.md) montre comment on décide de l'accepter.

# Exemple travaillé

On est au début de la S3. AeroRive doit livrer 60 chariots en S6, 40 en S7 et 50 en S8.

| Article | Délai | Stock libre | Déjà commandé | Lot |
|---|---|---|---|---|
| Chariot | 1 semaine | 10 | 20 pour S5 | lot pour lot |
| Châssis | 2 semaines | 45 | rien | lot pour lot |
| Roulette | 2 semaines | 90 | 50 pour S4 | lot pour lot |
| Vis | 1 semaine | 500 | rien | boîte de 500 |

**Étape 1, les chariots.** Les 10 en stock et les 20 attendus donnent 30 chariots avant la S6.

| Chariot | S5 | S6 | S7 | S8 |
|---|---|---|---|---|
| besoin brut | 0 | 60 | 40 | 50 |
| arrivée prévue | 20 | 0 | 0 | 0 |
| besoin net | 0 | **30** | **40** | **50** |
| lancement | 30 | 40 | 50 | |

**Étape 2, les châssis et les roulettes.** Leurs besoins bruts sont datés du **lancement** des chariots : S5, S6 et S7. Un chariot prend 1 châssis et 4 roulettes.

| Châssis | S4 | S5 | S6 | S7 |
|---|---|---|---|---|
| besoin brut | 0 | 30 | 40 | 50 |
| stock de fin | 45 | 15 | 0 | 0 |
| besoin net | 0 | 0 | **25** | **50** |
| lancement | 25 | 50 | | |

| Roulette | S4 | S5 | S6 | S7 |
|---|---|---|---|---|
| besoin brut | 0 | 120 | 160 | 200 |
| arrivée prévue | 50 | 0 | 0 | 0 |
| stock de fin | 140 | 20 | 0 | 0 |
| besoin net | 0 | 0 | **140** | **200** |
| lancement | 140 | 200 | | |

**Étape 3, les vis.** Elles servent aux roulettes lancées en S4 et S5, et aux chariots lancés en S5, S6 et S7. C'est pourquoi on les calcule en dernier.

| Vis | S4 | S5 | S6 | S7 |
|---|---|---|---|---|
| pour les roulettes (2 chacune) | 280 | 400 | 0 | 0 |
| pour les chariots (4 chacun) | 0 | 120 | 160 | 200 |
| besoin brut | 280 | 520 | 160 | 200 |
| besoin net | 0 | **300** | 0 | **160** |
| réception, par boîte de 500 | 0 | 500 | 0 | 500 |
| stock de fin | 220 | 200 | 40 | 340 |
| lancement | 500 | 0 | 500 | |

![Stock de vis en fin de semaine : 500 au départ, 220 en S4, 200 en S5 et 340 en S7 après réception d'une boîte de 500, 40 en S6 ; sans la première boîte, il manquerait 300 vis en S5](img/mrp-vis.svg)

**Sur le graphe.**

- **Barres bleues.** Le stock de vis à la fin de chaque semaine.
- **Flèches vertes.** Une boîte de 500 arrive en S5, une autre en S7. Elles sont commandées une semaine plus tôt.
- **Pointillé rouge.** Sans la première boîte, il manquerait 300 vis en S5.
- **Interprétation.** En S6, le surplus de la première boîte évite une commande : il reste 40 vis.

**Étape 4, vérifier par un autre chemin.** On lance 120 chariots en tout. Sans stock de roulettes, il faudrait $120 \times 12 = 1\,440$ vis. Les 140 roulettes déjà montées en économisent $140 \times 2 = 280$. Il reste 1 160 vis, et le tableau donne bien $280 + 520 + 160 + 200 = 1\,160$. Le stock final suit : $500 + 2 \times 500 - 1\,160 = 340$.

**Étape 5, décider.** Rien n'est à lancer en S3. En S4 partent 25 châssis, 140 roulettes et une boîte de vis. Le planificateur demande à l'atelier s'il peut monter 200 roulettes la semaine suivante. Sinon, il en avance une partie.

Ce programme refait les quatre tableaux, article par article :

```python run
from math import ceil

WEEKS = range(3, 9)
# article : délai, stock, arrivées, lot, parents
ITEMS = {
    "chariot": (1, 10, {5: 20}, 1, {}),
    "châssis": (2, 45, {}, 1, {"chariot": 1}),
    "roulette": (2, 90, {4: 50}, 1, {"chariot": 4}),
    "vis": (1, 500, {}, 500, {"chariot": 4, "roulette": 2}),
}
DELIVERIES = {"chariot": {6: 60, 7: 40, 8: 50}}

releases = {}
for item, (delay, stock, due, lot, parents) in ITEMS.items():
    releases[item] = {}
    for week in WEEKS:
        gross = DELIVERIES.get(item, {}).get(week, 0)
        for parent, quantity in parents.items():
            gross += quantity * releases[parent].get(week, 0)
        available = stock + due.get(week, 0)
        net = max(0, gross - available)
        receipt = lot * ceil(net / lot)
        stock = available + receipt - gross
        if receipt:
            releases[item][week - delay] = receipt
    plan = ", ".join(
        f"{quantity} en S{week}"
        for week, quantity in releases[item].items()
    )
    print(f"{item} : lancer {plan}")
```

# Pièges classiques

> **Piège classique** : dater les pièces de la livraison du produit.
>
> - **Copie fautive.** « 60 chariots en S6, donc 240 roulettes en S6. »
> - **Diagnostic.** Le chariot se monte une semaine avant. En S6, les roulettes arrivent quand il devrait partir.
> - **Correction.** Le besoin brut d'une pièce est daté du **lancement** de son parent.

> **Piège n°2** : multiplier jusqu'en bas, puis soustraire les stocks une seule fois.
>
> - **Copie fautive.** « 120 chariots à 12 vis, moins 500 vis en stock : il en faut 940. »
> - **Diagnostic.** Les roulettes déjà montées contiennent leurs vis. On les commande une seconde fois.
> - **Correction.** On retire le stock à chaque étage avant de descendre au suivant.

> **Piège n°3** : compter le stock de l'écran.
>
> - **Copie fautive.** « L'écran affiche 120 pièces, donc j'en ai 120. »
> - **Diagnostic.** Une partie est promise à une autre commande, une autre attend le contrôle.
> - **Correction.** On ne compte que le stock libre, et les commandes dont la date est confirmée.

> **Piège n°4** : oublier le surplus après l'arrondi.
>
> - **Copie fautive.** « Besoin net de 300, je prends une boîte de 500. La semaine suivante, besoin de 160 : une autre boîte. »
> - **Diagnostic.** Les 200 vis de trop sont au magasin.
> - **Correction.** On met le stock à jour avec la quantité **reçue**, pas avec le besoin net.

> **Piège n°5** : croire qu'un plan calculé est un plan possible.
>
> - **Copie fautive.** « Le logiciel dit 200 roulettes en S5, donc l'atelier les fera. »
> - **Diagnostic.** Le calcul ne regarde pas les heures disponibles.
> - **Correction.** On compare la charge à la capacité, puis on avance ou l'on étale les lancements.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel stock compte vraiment ?

**Difficulté : 1/5**

**Énoncé.** Il faut 150 roulements en S5. L'écran affiche 120 roulements en magasin. Parmi eux, 30 sont réservés à une autre commande et 25 attendent le contrôle. Une commande ferme de 40 arrive en S4, date confirmée.

1. Combien de roulements sont libres aujourd'hui ?
2. Calculer le besoin net en S5.
3. Le contrôle libère les 25 roulements. Que devient le besoin net ?

**Solution**

1. $120 - 30 - 25 = 65$ roulements libres.
2. $N = 150 - 65 - 40 = 45$ roulements.
3. $45 - 25 = 20$ roulements. Si la commande des 45 est déjà partie, on demande s'il est encore temps de la réduire.

::: demonstration

**Données.** Besoin brut $B = 150$ ; stock affiché 120, dont 30 réservés et 25 en contrôle ; arrivée $A = 40$.

**On cherche.** Le stock libre $S$ et le besoin net $N$.

**Raisonnement.** Démonstration directe : on trie le stock, puis on applique la formule du besoin net.

**Étape 1, la formule.** Le stock libre et l'arrivée sont tous deux là avant la S5 :

$$N = \max(0 \,;\, B - S - A)$$

**Étape 2, le stock libre.** On retire ce qui est promis et ce qui est bloqué : $S = 120 - 30 - 25 = 65$.

**Étape 3, en nombres.** On remplace : $N = 150 - 65 - 40 = 45$.

**Conclusion.** Il manque 45 roulements en S5, et 20 seulement si les 25 du contrôle sont libérés à temps.

:::

![Exercice 1 : les 120 roulements affichés se partagent en 65 libres, 30 réservés et 25 en contrôle ; 65 libres et 40 attendus couvrent 105 des 150 roulements demandés, il en manque 45](img/mrp-ex-stock.svg)

**Sur le graphe.**

- **Barre du haut.** Les 120 roulements de l'écran. Seule la partie bleue compte.
- **Barre du bas.** Le besoin de 150, couvert par le stock libre et la commande ferme.
- **Partie orange.** Les 45 roulements qui manquent.
- **Interprétation.** L'écran annonce presque assez de pièces. Il en manque pourtant près d'un tiers.

## Exercice 2 — Remplir un tableau

**Difficulté : 2/5**

**Énoncé.** Une bride a un stock libre de 40 pièces. Une commande de 20 arrive en S2. Le délai est d'une semaine, et l'on commande lot pour lot.

| | S1 | S2 | S3 | S4 | S5 |
|---|---|---|---|---|---|
| besoin brut | 20 | 35 | 0 | 50 | 30 |

1. Calculer le stock de fin et le besoin net, semaine par semaine.
2. Donner les lancements.
3. Vérifier le total des pièces.

**Solution**

1. Le stock couvre les trois premières semaines :

   | | S1 | S2 | S3 | S4 | S5 |
   |---|---|---|---|---|---|
   | stock de fin | 20 | 5 | 5 | 0 | 0 |
   | besoin net | 0 | 0 | 0 | **45** | **30** |

2. On lance 45 brides en S3 et 30 en S4.

3. Les besoins font 135 pièces. Le stock et la commande en donnent 60. Il en manque $135 - 60 = 75$, et l'on a bien $45 + 30 = 75$.

::: demonstration

**Données.** $S(0) = 40$ ; $A(2) = 20$ ; besoins 20, 35, 0, 50 et 30 ; délai $d = 1$ semaine.

**On cherche.** Les besoins nets et les semaines de lancement.

**Raisonnement.** Démonstration directe : on fait avancer le stock d'une semaine à l'autre.

**Étape 1, la formule.** Tant que le stock suffit, rien n'est à recevoir :

$$S(t) = S(t-1) + A(t) - B(t)$$

**Étape 2, les semaines couvertes.** On déroule les trois premières semaines.

:::: calcul Le stock de S1 à S3
- [3] En S1, on sort 20 brides :

  $$S(1) = 40 - 20 = 20$$

- [4] En S2, 20 brides arrivent et 35 sortent :

  $$S(2) = 20 + 20 - 35 = 5$$

- [1] En S3, rien ne bouge :

  $$S(3) = 5 - 0 = 5$$

::::

**Étape 3, la première rupture.** En S4, il reste 5 brides pour un besoin de 50, donc $N(4) = 50 - 5 = 45$.

**Étape 4, la semaine suivante.** Lot pour lot, le stock retombe à zéro en S4, donc $N(5) = 30$.

**Conclusion.** On reçoit 45 brides en S4 et 30 en S5. Avec une semaine de délai, on les lance en S3 et en S4.

:::

![Exercice 2 : stock de brides en fin de semaine, 20 en S1, 5 en S2, 5 en S3, 0 en S4, 0 en S5 ; besoins nets de 45 en S4 et 30 en S5, lancés une semaine plus tôt](img/mrp-ex-bride.svg)

**Sur le graphe.**

- **Barres bleues.** Le stock de fin : 20, puis 5. Il est nul ensuite.
- **Barres orange.** Les besoins nets, 45 puis 30.
- **Flèches.** Chaque réception est lancée une semaine plus tôt.
- **Interprétation.** Lot pour lot, le stock reste à zéro après la première rupture.

## Exercice 3 — La table et ses vingt-deux vis

**Difficulté : 3/5**

**Énoncé.** Une table se compose d'un plateau, de 2 cadres et de 8 vis. Un plateau prend 6 vis. Un cadre prend 4 tubes et 4 vis. Délais, en semaines : table 1, plateau 3, cadre 1, tube 2, vis 1.

1. Combien de vis et de tubes contient une table ?
2. Combien en faut-il pour 50 tables, sans aucun stock ?
3. On retrouve 30 cadres déjà montés. Recalculer les tubes et les vis.
4. Quel est le délai total, en partant de zéro ?

**Solution**

1. Trois chemins vont de la table à la vis : $8 + 1 \times 6 + 2 \times 4 = 22$ vis. Un seul mène au tube : $2 \times 4 = 8$ tubes.

2. $50 \times 22 = 1\,100$ vis et $50 \times 8 = 400$ tubes.

3. Il faut 100 cadres, et 30 sont prêts : on en monte 70. Il faut alors $70 \times 4 = 280$ tubes, et $50 \times 8 + 50 \times 6 + 70 \times 4 = 980$ vis.

4. Par le plateau et ses vis : $1 + 3 + 1 = 5$ semaines. Par le cadre et ses tubes : $1 + 1 + 2 = 4$ semaines. Le délai total est de **5 semaines**.

**À retenir.** Les 30 cadres retrouvés économisent 120 tubes et 120 vis. On ne le voit qu'en soustrayant au bon étage.

::: demonstration

**Données.** Les quantités et les délais de l'énoncé ; 50 tables ; 30 cadres en stock.

**On cherche.** Les quantités de vis et de tubes, puis le délai total.

**Raisonnement.** Démonstration directe : on suit les chemins de la nomenclature, étage par étage.

**Étape 1, la formule.** On note $L_T$, $L_P$ et $L_C$ les nombres de tables, de plateaux et de cadres à monter. Le besoin de vis additionne ces trois parents, chacun avec sa quantité $q$ :

$$B_{\text{vis}} = q_T L_T + q_P L_P + q_C L_C$$

**Étape 2, pour une table.** On monte 1 table, 1 plateau et 2 cadres : $8 + 6 + 2 \times 4 = 22$ vis.

**Étape 3, avec les cadres en stock.** Il reste $50 \times 2 - 30 = 70$ cadres à monter. Le besoin vaut $50 \times 8 + 50 \times 6 + 70 \times 4 = 980$ vis.

**Étape 4, le délai.** Les autres chemins sont plus courts que celui du plateau et de ses vis, qui dure 5 semaines.

**Conclusion.** Sans stock, il faut 1 100 vis et 400 tubes. Avec 30 cadres, il en faut 980 et 280. Le délai total est de 5 semaines.

:::

![Exercice 3 : nomenclature de la table avec 1 plateau, 2 cadres et 8 vis ; 6 vis par plateau, 4 tubes et 4 vis par cadre ; 22 vis et 8 tubes par table](img/mrp-ex-table.svg)

**Sur le graphe.**

- **Flèches violettes.** Les trois chemins vers la vis : 8, puis $1 \times 6$, puis $2 \times 4$.
- **Flèches grises.** Les autres liens. Un seul chemin mène au tube.
- **Interprétation.** La vis est au niveau le plus bas : on la calcule en dernier.

## Exercice 4 — Des rebuts et des lots

**Difficulté : 3/5**

**Énoncé.** L'atelier doit fournir 190 boîtiers moulés en S6. Il en a 14 en stock. Le rendement du moulage est de 92 %, et l'on coule par lots de 40.

1. Calculer le besoin net.
2. Combien de boîtiers faut-il couler ? Combien de bons peut-on attendre ?
3. Le rendement tombe à 85 % ce jour-là. Que se passe-t-il ?
4. Un collègue propose d'inscrire 100 % dans le logiciel, « pour ne pas surcharger le four ». Que répondre ?

**Solution**

1. $N = 190 - 14 = 176$ boîtiers bons.

2. $176/0{,}92 \approx 191{,}3$. En lots de 40, cela fait $\lceil 4{,}78 \rceil = 5$ lots, soit **200 boîtiers**. On en attend $200 \times 0{,}92 = 184$ bons, donc 8 de plus que le besoin.

3. $200 \times 0{,}85 = 170$ bons : il en manque 6. Un lot de plus en donnerait 204.

4. Le logiciel proposerait 5 lots quand même : ici, l'arrondi cache l'erreur. Avec un besoin de 200, il proposerait 5 lots au lieu de 6, et il manquerait 16 boîtiers. Le rendement se mesure, il ne se choisit pas.

::: demonstration

**Données.** $B = 190$ ; $S = 14$ ; $\rho = 0{,}92$ ; $a = 40$.

**On cherche.** La quantité $Q$ à couler et le nombre de pièces bonnes attendu.

**Raisonnement.** Démonstration directe : besoin net, puis rendement, puis arrondi au lot.

**Étape 1, les formules.** Le besoin net est $N = B - S$. On le divise par les pièces bonnes d'un lot, puis on arrondit au-dessus :

$$k = \left\lceil \frac{B - S}{a\,\rho} \right\rceil$$

On coule $Q = k\,a$ boîtiers, et l'on en attend $Q\,\rho$ bons.

**Étape 2, en nombres.** On remplace :

$$\frac{190 - 14}{40 \times 0{,}92} \approx 4{,}78$$

Il faut 5 lots, soit $Q = 200$ boîtiers. On en attend $200 \times 0{,}92 = 184$ bons.

**Étape 3, si le rendement baisse.** Avec 0,85, on attend 170 pièces bonnes. L'écart au besoin net est $176 - 170 = 6$.

**Conclusion.** On coule 200 boîtiers pour en avoir environ 184 bons. À 85 % de rendement, il en manque 6.

:::

![Exercice 4 : cinq lots de 40 font 200 boîtiers coulés ; à 92 %, 184 bons pour 176 demandés ; à 85 %, 170 bons, il en manque 6](img/mrp-ex-rebuts.svg)

**Sur le graphe.**

- **Trait orange.** Les 176 boîtiers bons qu'il faut.
- **Barre verte.** À 92 %, on en attend 184 : le trait est dépassé.
- **Barre rouge.** À 85 %, on en attend 170 : il en manque 6.
- **Interprétation.** L'arrondi au lot donne une petite marge. Elle ne couvre pas une vraie dérive.

## Exercice 5 — La proposition à corriger

**Difficulté : 3/5**

**Énoncé.** AeroRive livre 80 armoires en S7. Le montage dure 2 semaines. Chaque armoire a 2 portes, dont le délai est de 3 semaines. Le magasin affiche 30 portes, dont 12 bloquées par la qualité.

On est au début de la S2. Un collègue écrit : « Portes : 160 en S7, moins 30 en stock. Lancer 130 portes en S4. »

1. Relever les deux erreurs.
2. Refaire le calcul.
3. Que se passe-t-il si l'on suit la proposition ?
4. Le même plan est refait en S3. Que doit afficher le tableau ?

**Solution**

1. Le besoin est daté de la livraison, au lieu du lancement des armoires. Et les 12 portes bloquées sont comptées.

2. Les armoires se lancent en S5. Il faut donc 160 portes en S5. Le stock libre est de 18 portes, et $N = 160 - 18 = 142$. On les lance en **S2**, cette semaine.

3. Les portes lancées en S4 arrivent en S7. Le montage dure ensuite 2 semaines : les armoires complètes sortent en S9 au lieu de S7. Il manque encore 12 portes, donc 6 armoires.

4. Le lancement est daté de S2, qui est passée. Le tableau doit l'afficher **en retard d'une semaine**. Le planificateur choisit : payer un délai plus court, livrer en deux fois, ou prévenir le client.

::: demonstration

**Données.** 80 armoires en S7 ; délais 2 et 3 semaines ; 2 portes par armoire ; 30 portes affichées, 12 bloquées.

**On cherche.** La quantité de portes à lancer et la semaine.

**Raisonnement.** Démonstration directe : on recule de la livraison au lancement, puis on calcule le besoin net.

**Étape 1, la date.** On note $T$ la semaine de livraison, $d_1$ le délai de l'armoire et $d_2$ celui de la porte. Les portes doivent être là en $T - d_1$, donc on les lance en :

$$t = T - d_1 - d_2$$

**Étape 2, la quantité.** On note $q$ le nombre de portes par armoire et $L$ le nombre d'armoires. On retire le stock libre $S$ :

$$N = q\,L - S$$

**Étape 3, en nombres.** Le stock libre vaut $30 - 12 = 18$ portes. On trouve $t = 7 - 2 - 3 = 2$ et $N = 2 \times 80 - 18 = 142$.

**Conclusion.** Il faut lancer 142 portes en S2. La proposition en lançait 130, deux semaines trop tard.

:::

![Exercice 5 : plan juste, portes lancées en S2, armoires montées en S5 et S6, livraison en S7 ; proposition fausse, portes lancées en S4, armoires montées en S7 et S8, livraison en S9](img/mrp-ex-armoires.svg)

**Sur le graphe.**

- **En haut.** Le plan juste : portes de S2 à S4, montage en S5 et S6, livraison en S7.
- **En bas.** La proposition : tout glisse de 2 semaines.
- **Interprétation.** Dater les portes de la livraison revient à oublier le temps de montage.

## Exercice 6 — Une pièce de plus, et tout bouge

**Difficulté : 4/5**

**Énoncé.** Un joint se commande par lots de 80, avec 3 semaines de délai. On est au début de la S3, avec 80 joints en stock. Il en faut 40 par semaine, de S4 à S7.

1. Faire le plan : besoins nets, réceptions, lancements.
2. Le client demande 41 joints en S5, au lieu de 40. Refaire le plan.
3. Comparer les deux plans : dates, nombre de lots, stock à la fin de S7.
4. Que proposer au client et au planificateur ?

**Solution**

1. Le stock couvre S4 et S5. En S6, il manque 40 joints : on reçoit un lot de 80, qui couvre aussi S7. On le lance en **S3**, cette semaine.

2. En S5, il manque maintenant 1 joint :

   | | S4 | S5 | S6 | S7 |
   |---|---|---|---|---|
   | besoin brut | 40 | 41 | 40 | 40 |
   | besoin net | 0 | **1** | 0 | **1** |
   | réception | 0 | 80 | 0 | 80 |
   | stock de fin | 40 | 79 | 39 | 79 |

   Les lancements seraient en **S2** et en **S4**. La S2 est déjà passée.

3. Pour un seul joint, le premier lot avance d'une semaine, et le second apparaît. On achète 160 joints au lieu de 80. À la fin de S7, il en reste 79 au lieu de 0.

4. On livre 40 joints en S5 et le dernier en S6. Le premier lot reste lancé en S3, comme prévu. Il manquera toujours un joint en S7, mais la décision peut attendre la S4. On figera ensuite les premières semaines du plan, et l'on gardera quelques joints de sécurité.

![Exercice 6 : à gauche, 40 joints en S5, un seul lot de 80 reçu en S6 et lancé en S3 ; à droite, 41 joints en S5, deux lots reçus en S5 et S7, à lancer en S2, déjà passée, et en S4](img/mrp-ex-nervosite.svg)

**Sur le graphe.**

- **Barres bleues.** Le stock de joints à la fin de chaque semaine.
- **Flèches vertes.** Les réceptions d'un lot de 80. À droite, il y en a deux.
- **Étiquette rouge.** Un lancement à faire en S2, alors que l'on est en S3.
- **Interprétation.** Le plan amplifie un changement minuscule. Avec un lot fixe, un joint déplace 80 joints.

::: demonstration

**Données.** $S(3) = 80$ ; lot $a = 80$ ; délai $d = 3$ semaines ; besoins 40, 41, 40 et 40.

**On cherche.** Les réceptions et les lancements après le changement.

**Raisonnement.** Démonstration directe : on fait avancer le stock avec le nouveau besoin.

**Étape 1, les formules.** Quand le stock ne suffit pas, on reçoit un lot $a$ :

$$N(t) = B(t) - S(t-1) \qquad S(t) = S(t-1) + a - B(t)$$

**Étape 2, les semaines S5 à S7.** Il reste 40 joints après S4.

:::: calcul Le stock après le changement
- [3] En S5, il manque un joint, donc un lot arrive :

  $$N(5) = 41 - 40 = 1 \qquad S(5) = 40 + 80 - 41 = 79$$

- [4] En S6, le stock suffit :

  $$S(6) = 79 - 40 = 39$$

- [1] En S7, il manque encore un joint, et un second lot arrive :

  $$N(7) = 40 - 39 = 1 \qquad S(7) = 39 + 80 - 40 = 79$$

::::

**Étape 3, les lancements.** On recule de 3 semaines : S5 donne S2, et S7 donne S4.

**Conclusion.** Un joint de plus fait passer de un à deux lots. Il demande aussi un lancement en S2, une semaine avant aujourd'hui.

:::

## Exercice 7 — La nomenclature en matrice (exercice pivot : inverse d'une matrice)

**Difficulté : 5/5**

**Énoncé.** On reprend le chariot de l'exemple, sans stock ni date. On range les articles dans l'ordre chariot, châssis, roulette, vis. Le nombre $a_{ij}$ est la quantité de l'article $i$ dans un article $j$. Le vecteur $d$ contient les ventes, et $x$ les quantités à produire ou à acheter en tout.

![Le chariot vu par ses étages : 100 chariots vendus, 200 roulettes vendues seules ; chaque chariot prend 1 châssis, 4 roulettes et 4 vis, chaque roulette prend 2 vis](img/mrp-pivot.svg)

**Rappel.** On sait multiplier deux matrices et reconnaître une inverse. Voir le cours [Algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md).

1. Écrire la matrice $A$, puis expliquer l'égalité $x = Ax + d$.
2. Calculer $A^2$ et $A^3$. Que compte $A^2$ ?
3. Montrer que $(I - A)^{-1} = I + A + A^2$.
4. On vend 100 chariots, et 200 roulettes en pièces de rechange. Calculer $x$.
5. Que se passerait-il si une nomenclature contenait une boucle ?

**Solution**

1. Un chariot prend 1 châssis, 4 roulettes et 4 vis ; une roulette prend 2 vis :

   $$A = \begin{pmatrix} 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 4 & 0 & 0 & 0 \\ 4 & 0 & 2 & 0 \end{pmatrix}$$

   Chaque article est soit monté dans un parent (c'est $Ax$), soit vendu tel quel (c'est $d$).

2. Le seul terme non nul de $A^2$ est celui de la vis dans le chariot : $2 \times 4 = 8$. Il compte les vis atteintes par un chemin de **deux** flèches. $A^3$ est nulle, car aucun chemin n'a trois flèches.

3. On développe $(I - A)(I + A + A^2) = I - A^3$, et $A^3$ est nulle. Il reste $I$.

4. On calcule $x = d + Ad + A^2 d$ :

   | Article | Vendu | Un étage | Deux étages | Total |
   |---|---|---|---|---|
   | chariot | 100 | 0 | 0 | **100** |
   | châssis | 0 | 100 | 0 | **100** |
   | roulette | 200 | 400 | 0 | **600** |
   | vis | 0 | 800 | 800 | **1 600** |

5. Une pièce se contiendrait elle-même. Aucune puissance de $A$ ne serait nulle, et l'ordre des niveaux n'existerait plus. Un logiciel doit refuser cette nomenclature.

::: demonstration

**Données.** La matrice $A$ de la question 1 ; $d$ contient 100 chariots et 200 roulettes.

**On cherche.** Le vecteur $x$ tel que $x = Ax + d$.

**Raisonnement.** Démonstration directe : on isole $x$, puis on inverse $I - A$.

**Étape 1, isoler $x$.** On passe $Ax$ dans le premier membre :

$$(I - A)\,x = d$$

**Étape 2, trouver l'inverse.** On développe le produit suivant ; les termes $A$ et $A^2$ s'annulent deux à deux :

$$(I - A)(I + A + A^2) = I - A^3$$

La matrice $A^3$ est nulle, donc ce produit vaut $I$. L'inverse cherchée est $I + A + A^2$.

**Étape 3, calculer les vis.** On additionne les trois lignes de la vis : rien de vendu, puis les vis directes, puis celles des roulettes du chariot.

$$x_V = 0 + (4 \times 100 + 2 \times 200) + 8 \times 100$$

**Conclusion.** Il faut 100 chariots, 100 châssis, 600 roulettes et 1 600 vis. On vérifie : $4 \times 100 + 2 \times 600 = 1\,600$.

:::

```python run
NAMES = ["chariot", "châssis", "roulette", "vis"]
A = [
    [0, 0, 0, 0],
    [1, 0, 0, 0],
    [4, 0, 0, 0],
    [4, 0, 2, 0],
]
SOLD = [100, 0, 200, 0]


def times(matrix, vector):
    return [
        sum(a * v for a, v in zip(row, vector)) for row in matrix
    ]


total, layer = SOLD[:], SOLD[:]
while any(layer):  # on descend d'un étage à chaque tour
    layer = times(A, layer)
    total = [t + v for t, v in zip(total, layer)]
for name, quantity in zip(NAMES, total):
    print(f"{name} : {quantity:,}".replace(",", " "))
```

![Exercice 7 : quantités totales, 100 chariots, 100 châssis, 600 roulettes dont 200 vendues seules, et 1 600 vis dont 1 200 dans les roulettes](img/mrp-ex-matrice.svg)

**Sur le graphe.**

- **Barres bleues.** Ce qui part dans les chariots, directement ou non.
- **Partie verte.** Ce que demandent les 200 roulettes de rechange : elles-mêmes, et leurs 400 vis.
- **Interprétation.** Vendre 200 roulettes seules ajoute 400 vis, que personne n'a commandées par leur nom.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Karim affirme : « Le besoin net, c'est ce que je commande. » Vrai ou faux ? Justifiez.
2. De quelle semaine date-t-on le besoin brut d'une pièce ?
3. Un produit contient 3 modules et 2 écrous. Chaque module contient 5 écrous. Combien d'écrous par produit ?
4. Le besoin brut est de 90, le stock libre de 25, et 30 pièces attendent le contrôle. Quel est le besoin net ?
5. Cette question vient du cours sur le lot de Wilson. Quand on commande des lots de $Q$ pièces, quel est le stock moyen ?

**Solution**

1. **Faux.** On arrondit ensuite au lot, et l'on prévoit les rebuts. À revoir : [Arrondir au lot, prévoir les rebuts](#arrondir-au-lot-prevoir-les-rebuts).
2. **De la semaine où l'on lance son parent**, pas de celle où on le livre. À revoir : [Descendre la nomenclature](#descendre-la-nomenclature).
3. **17** : $2 + 3 \times 5$. À revoir : [Descendre la nomenclature](#descendre-la-nomenclature).
4. **65** : les 30 pièces en contrôle ne comptent pas encore. À revoir : [Calculer le besoin net](#calculer-le-besoin-net).
5. **$Q/2$**, la moitié d'un lot. À revoir : [Le lot économique de Wilson](gestion-stocks-wilson.md).

## L'essentiel

- On prévoit les produits finis. On **calcule** leurs pièces.
- On multiplie le long d'un chemin de la nomenclature, et l'on additionne les chemins.
- Le besoin brut d'une pièce est daté du lancement de son parent.
- Besoin net, avec le stock libre seulement :
  - $\boldsymbol{N(t) = \max\bigl(0 \,;\, B(t) - S(t-1) - A(t)\bigr)}$
- Quantité lancée, avec des lots de $a$ et un rendement $\rho$ :
  - $\boldsymbol{Q = a \left\lceil \dfrac{N}{a\,\rho} \right\rceil}$
- On lance un délai avant le besoin. Le délai total est le plus long chemin.
- Le calcul ignore la capacité : quelqu'un vérifie avant de lancer.
- Image mentale : les sandwichs du samedi, et le pain commandé vendredi matin.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Compter les pièces d'un produit | produit sur un chemin, somme des chemins | Descendre la nomenclature |
| Dater un besoin brut | lancement du parent | Descendre la nomenclature |
| Trier le stock | libre et arrivées confirmées seulement | Calculer le besoin net |
| Calculer ce qui manque | $N(t) = \max(0 ; B(t) - S(t-1) - A(t))$ | Calculer le besoin net |
| Choisir la quantité | $Q = a \lceil N/(a\rho) \rceil$ | Arrondir au lot |
| Dater le lancement | besoin moins délai | Reculer dans le temps |
| Trouver le délai total | plus long chemin | Reculer dans le temps |
| Éviter un plan nerveux | premières semaines figées, stock de sécurité | Exercice 6 |
| Traiter toute la nomenclature | $x = (I - A)^{-1} d$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Stanley B. Gershwin, *Material Requirements Planning*, MIT OpenCourseWare, 2016 (en anglais)](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/4eec617bb52d64f4ea1bed6d9905bc00_MIT2_854F16_MatrialRequire.pdf) : nomenclature, besoin net, règles de lot, rendement, stock de sécurité et nervosité.
- [Everette S. Gardner, *Material Requirements Planning*, université de Houston (en anglais)](https://www.bauer.uh.edu/egardner/3301H%20Operations%20Management/OM%20Text/4MRP-1.pdf) : un tableau de calcul avec lots et stock de sécurité.
- [Programme national du BUT Génie mécanique et productique, annexe 10](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf) : ressource R3.08.

## Vidéos et liens

- [Vidéo — Pr. Ridha Derrouiche : exercice simple MRP-PDP-CBN avec sa correction](https://youtu.be/8g6Tm3iLGAk)
- [Vidéos : calcul des besoins nets, exercice corrigé (YouTube)](https://www.youtube.com/results?search_query=calcul+des+besoins+nets+MRP+exercice+corrig%C3%A9)
- [Le lot économique de Wilson](gestion-stocks-wilson.md) : quand la demande est régulière.
- [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md) : produire à la demande, plutôt qu'au plan.
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
