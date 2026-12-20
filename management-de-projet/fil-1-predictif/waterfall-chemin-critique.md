---
id: Timmy-MGT-PRE-WCHE-001
titre: Waterfall et chemin critique : séquencer quand tout se tient
niveau: intermediaire
classe: BAC+1
filiere: [BUT]
tags: [industrie, waterfall, planning]
ordre: 3
resume: Mettre les tâches d'un projet dans l'ordre, calculer quand chacune peut commencer, et trouver celles qui fixent la date de fin. Le cours apprend aussi à mesurer les marges, à raccourcir un planning au moindre coût et à choisir une date que l'on peut tenir.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Vient de** : [Cycle de vie d'un projet](cycle-de-vie.md), [Cycle en V](cycle-en-v.md) · **Sert à** : [PRINCE2](prince2.md), [Stage-Gate](stage-gate.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel », partie gestion de projet (planification, Gantt, ressources) ; guide du métier : PMBOK Guide, 8e édition (Project Management Institute, 2025)

**À la fin de ce cours, vous saurez :**

- calculer les dates au plus tôt et la durée d'un projet (exercices 1 et 2) ;
- trouver le chemin critique et les marges totales (exercices 2 et 3) ;
- distinguer la marge totale de la marge libre, pour dire qui subit un retard (exercice 4) ;
- raccourcir un planning au moindre coût (exercices 5 et 6) ;
- choisir une date d'engagement quand les durées sont incertaines (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration sert à approfondir : vous pouvez la passer à la première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Une cascade : finir avant de commencer la suite

On ne monte pas une machine avant d'avoir coulé la dalle. On ne la câble pas avant de l'avoir montée. Sur un chantier, beaucoup de tâches ont un ordre imposé par la matière.

Le modèle **Waterfall** (« cascade » en anglais) organise le projet ainsi : une phase commence quand la précédente est terminée et acceptée. Il suppose que l'on sait décrire le résultat au départ.

La cascade donne l'ordre des phases. Elle ne dit pas :

- **quand** chaque tâche peut commencer ;
- **combien de retard** une tâche peut prendre sans décaler la fin ;
- **quelles tâches** il faut accélérer pour livrer plus tôt.

Le **chemin critique** répond à ces trois questions.

::: facile
Certaines tâches doivent attendre la fin d'autres tâches.
On les fait l'une après l'autre, comme une **cascade**.
On veut savoir quand chaque tâche peut commencer.
On veut aussi savoir quel retard elle peut prendre.
:::

## Le réseau : dessiner qui attend qui

On dessine une case par tâche, avec sa durée. Une flèche de A vers B se lit : « B ne peut pas commencer avant la fin de A ». A est alors un **prédécesseur** de B, et B un **successeur** de A.

Voici le réseau qui sert dans tout le cours : une usine de boissons installe une ligne de conditionnement. Les durées sont en jours ouvrés.

```mermaid
flowchart TB
    A["A Préparation du local<br/>10 j"] --> D["D Génie civil<br/>15 j"]
    B["B Commande des machines<br/>30 j"] --> C["C Réception<br/>5 j"]
    C --> E["E Montage<br/>10 j"]
    D --> E
    E --> F["F Câblage<br/>8 j"]
    E --> G["G Automatisme<br/>12 j"]
    F --> H["H Paramétrage<br/>4 j"]
    G --> H
    H --> I["I Contrôle de l'installation (QI)<br/>3 j"]
    H --> K["K Formation<br/>4 j"]
    I --> J["J Contrôle en marche (QO)<br/>5 j"]
    J --> L["L Lancement<br/>1 j"]
    K --> L
```

**Sur le schéma.**

- **Deux départs.** A et B n'attendent personne : elles commencent en même temps.
- **Une jonction.** E attend C **et** D : la plus lente des deux décide.
- **Deux contrôles.** La QI (qualification d'installation) vérifie que tout est bien posé, la QO (qualification opérationnelle) que tout marche.
- **Interprétation.** Les tâches de deux branches différentes avancent en même temps. La durée du projet n'est donc pas la somme des douze durées.

::: facile
Chaque tâche a une durée.
Une flèche dit : B commence quand A est finie.
On obtient un **réseau de tâches**.
Deux tâches sans flèche entre elles peuvent avancer ensemble.
:::

## Le chemin critique : la chaîne qui fixe la fin

Suivons les flèches du départ à l'arrivée. Plusieurs **chemins** sont possibles, et chacun a une durée : la somme de ses tâches. Le plus long s'appelle le **chemin critique**.

Le projet ne peut pas finir avant la fin de ce chemin. Si une de ses tâches prend un jour de retard, la fin recule d'un jour. Les autres tâches ont une **marge** : elles peuvent glisser un peu.

> **À retenir** : le chemin critique est la chaîne de tâches la plus longue du réseau.
>
> Il donne la durée du projet, et aucune de ses tâches n'a de marge.

::: facile
On cherche la chaîne de tâches la plus longue.
C'est le **chemin critique**.
Un retard sur ce chemin retarde tout le projet.
Les autres tâches peuvent attendre un peu : c'est leur **marge**.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | La méthode… | Quoi faire |
|---|---|---|
| Chantier, installation, construction | **aide** : l'ordre des tâches est imposé | dessiner le réseau et suivre les marges |
| Arrêt de production à raccourcir | **aide** : on sait quelle tâche accélérer | comparer les coûts par jour gagné |
| Durées très incertaines | **aide** à moitié : une seule durée par tâche rassure à tort | ajouter une réserve (exercice 7) |
| Peu de personnes pour beaucoup de tâches | **gêne** : le réseau suppose que chaque équipe est disponible | vérifier la charge de chaque personne |
| Produit dont le besoin change | **gêne** : la liste des tâches est fausse dès le premier mois | livrer par petits morceaux avec [Scrum](../fil-2-agilite/scrum.md) |

::: facile
La méthode marche bien pour un chantier.
Les tâches y ont un ordre obligatoire.
Elle marche mal quand le besoin change souvent.
Il faut aussi assez de monde pour faire les tâches en même temps.
:::

# Les règles et les indicateurs

## Règle 1 : les dates au plus tôt

Cette règle évite de promettre une date choisie au hasard. On numérote les jours à partir de 0. Pour chaque tâche de durée $d$, on calcule deux dates :

- $ES$, le **début au plus tôt** (de l'anglais *early start*) ;
- $EF$, la **fin au plus tôt** (*early finish*).

La fin est le début plus la durée :

$$EF = ES + d$$

On avance de gauche à droite dans le réseau. Une tâche sans prédécesseur commence au jour 0. Les autres attendent **le plus tardif** de leurs prédécesseurs :

$$ES = \max(EF \text{ des prédécesseurs})$$

**Ce que cela représente.**

- **Données.** La réception C finit au jour 35, le génie civil D au jour 25. Le montage E attend les deux et dure 10 jours.
- **Résultat.** $ES_E = \max(35\,;\,25) = 35$, puis $EF_E = 35 + 10 = 45$.
- **Interprétation.** Le génie civil fini dix jours plus tôt ne sert à rien : sans les machines, on ne monte pas.

La plus grande des fins au plus tôt est la durée du projet, notée $T$.

![Réseau de tâches du chantier de conditionnement avec les dates au plus tôt affichées sur chaque case, le chemin critique B → C → E → G → H → I → J → L en rouge et une durée totale de 70 jours](img/waterfall-reseau.svg)

**Sur le schéma.**

- **Cases.** Chacune donne la durée, puis les deux dates au plus tôt : « ES 35 · EF 45 » pour le montage.
- **Chaîne rouge.** B, C, E, G, H, I, J, L : le chemin critique.
- **Interprétation.** Le lancement finit au plus tôt au jour 70. Aucune organisation ne fait mieux avec ces durées.

::: demonstration La durée du projet est celle du plus long chemin

**Données.** Un réseau de tâches sans boucle. La tâche $i$ a une durée $d_i$. La longueur d'un chemin est la somme des durées de ses tâches. On note $T$ la plus grande des fins au plus tôt.

**On cherche.** À montrer que $T$ est la longueur du plus long chemin.

**Raisonnement.** Démonstration directe. On montre que $T$ ne peut pas être plus petit que la longueur d'un chemin, puis qu'un chemin a exactement la longueur $T$.

**Étape 1, aucun chemin n'est plus long que T.** Sur un chemin $1, 2, \dots, m$, chaque tâche attend la fin de la précédente. La règle du maximum donne donc :

$$EF_{i} \geq EF_{i-1} + d_i$$

On applique cette inégalité tâche après tâche, en partant de $EF_1 \geq d_1$ :

$$EF_m \geq d_1 + d_2 + \dots + d_m$$

Comme $T$ est la plus grande des fins, la longueur de ce chemin ne dépasse pas $T$.

**Étape 2, un chemin a exactement la longueur T.** On part de la tâche qui finit à $T$. Elle a commencé à la fin d'un de ses prédécesseurs, celui qui donne le maximum : on recule vers lui.

On recommence jusqu'à une tâche qui commence au jour 0. On s'arrête toujours, car le réseau n'a pas de boucle.

Sur la chaîne obtenue, chaque tâche commence à l'instant où la précédente finit. Il n'y a aucune attente, donc la somme des durées vaut exactement $T$.

**Conclusion.** La durée $T$ est la longueur du plus long chemin, dans la même unité que les durées. Ce chemin est le chemin critique. S'il y en a plusieurs, ils sont tous critiques.

**Source.** [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, Institut national de la recherche agronomique, 2012, partie « Problèmes de plus long chemin et ordonnancement »](https://miat.inrae.fr/schiex/Export/Sup2012.pdf)

:::

## Règle 2 : les dates au plus tard et la marge totale

Cette règle évite de surveiller toutes les tâches de la même façon. On repart de la fin du projet et on recule, pour savoir jusqu'à quand chaque tâche peut attendre :

- $LF$, la **fin au plus tard** (*late finish*) ;
- $LS$, le **début au plus tard** (*late start*).

Le début est la fin moins la durée :

$$LS = LF - d$$

La dernière tâche finit au plus tard à $T$. Les autres doivent finir avant **le plus pressé** de leurs successeurs :

$$LF = \min(LS \text{ des successeurs})$$

La **marge totale** $MT$ est le retard qu'une tâche peut prendre sans reculer la fin du projet :

$$MT = LS - ES$$

**Ce que cela représente.**

- **Données.** La formation K dure 4 jours. Elle peut commencer au jour 61, et le lancement l'attend au jour 69.
- **Résultat.** $LS_K = 69 - 4 = 65$, puis $MT_K = 65 - 61 = 4$ jours.
- **Interprétation.** Quatre jours de retard ne changent rien à la fin. Le cinquième retarde tout le projet.

Une tâche dont la marge totale est nulle est une **tâche critique**. Ces tâches forment le chemin critique : ce sont elles que l'on surveille chaque jour.

## Règle 3 : la marge libre

Cette règle évite de consommer la marge du voisin. La **marge libre** $ML$ est le retard qu'une tâche peut prendre sans décaler **aucune autre tâche** :

$$ML = \min(ES \text{ des successeurs}) - EF$$

**Ce que cela représente.**

- **Données.** La préparation A finit au jour 10, et le génie civil D commence au plus tôt ce jour-là. A a une marge totale de 10 jours.
- **Résultat.** $ML_A = 10 - 10 = 0$ jour.
- **Interprétation.** A et D se partagent les 10 jours de marge. Si A prend du retard, la fin du projet ne bouge pas, mais D commence plus tard et a moins de marge.

On sait alors qui subit un retard :

- **retard plus petit que la marge libre** : personne ;
- **retard entre la marge libre et la marge totale** : les tâches suivantes ;
- **retard plus grand que la marge totale** : le projet entier.

## Règle 4 : le diagramme de Gantt se dessine après le réseau

Le **diagramme de Gantt** place chaque tâche sur un calendrier : une ligne par tâche, une barre aussi longue que sa durée. C'est le document que tout le monde lit sur le chantier.

Cette règle évite les plannings impossibles. Un Gantt dessiné à la main peut faire commencer le câblage avant la fin du montage, sans que rien ne le signale. On calcule donc le réseau, puis on trace le Gantt. Si une durée change, on recommence dans le même ordre.

![Diagramme de Gantt du chantier de conditionnement : les 12 tâches en barres, les 8 tâches du chemin critique en rouge, les marges hachurées en gris derrière les barres bleues (10 jours pour la préparation et le génie civil, 4 jours pour le câblage et la formation), durée totale 70 jours](img/waterfall-gantt.svg)

**Sur le schéma.**

- **Barres rouges.** Les huit tâches critiques : elles se touchent, sans trou.
- **Hachures.** La marge totale. A et D montrent les mêmes 10 jours : ils se les partagent.
- **Interprétation.** La ligne du jour 70 vient du calcul. On ne l'a pas choisie.

## Règle 5 : raccourcir là où cela sert, et au moindre coût

Cette règle évite de payer pour rien : accélérer une tâche qui a de la marge ne fait pas gagner un seul jour. Pour livrer plus tôt, on agit sur le chemin critique, avec deux moyens :

- **la compression** : on ajoute des moyens pour raccourcir une tâche, ce qui coûte de l'argent ;
- **le chevauchement** : on commence une tâche avant la fin de la précédente, avec le risque de devoir refaire une partie du travail.

On compare les compressions avec leur **coût par jour gagné** $c$. Si une compression coûte $K$ euros et fait gagner $g$ jours :

$$c = \frac{K}{g}$$

**Ce que cela représente.**

- **Données.** Une livraison expresse coûte 12 000 € et fait gagner 6 jours.
- **Résultat.** $c = 12\,000/6 = 2\,000$ € par jour gagné.
- **Interprétation.** Ce nombre permet de classer des moyens très différents.

On avance pas à pas :

1. prendre la tâche critique dont le coût par jour gagné est le plus bas ;
2. la raccourcir, puis **recalculer** tous les chemins ;
3. recommencer tant que l'objectif n'est pas atteint.

Le recalcul est obligatoire : quand le chemin critique raccourcit, un autre chemin peut devenir critique à son tour.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple sur le chantier |
|---|---|---|
| $d$ | durée d'une tâche, en jours | montage E : 10 jours |
| $ES$, $EF$ | début et fin au plus tôt | E : 35 et 45 |
| $LS$, $LF$ | début et fin au plus tard | K : 65 et 69 |
| $T$ | durée du projet | 70 jours |
| $MT$ | marge totale : retard possible sans décaler la fin | D : 10 jours |
| $ML$ | marge libre : retard possible sans gêner personne | A : 0 jour ; F : 4 jours |
| Chemin critique | chaîne de tâches la plus longue | B, C, E, G, H, I, J, L |
| Jonction | tâche qui attend plusieurs prédécesseurs | E attend C et D |
| $c$ | coût par jour gagné, en euros par jour | commande expresse : 2 000 € par jour |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cycle de vie<br/>phases et jalons"] --> W["Waterfall et chemin critique<br/>ordre, dates et marges"]
    V["Cycle en V<br/>une preuve par document"] --> W
    W --> P["PRINCE2<br/>tolérances par étape"]
    W --> SG["Stage-Gate<br/>planning exigé à la porte"]
```

Le [cycle de vie](cycle-de-vie.md) donne les phases et le [cycle en V](cycle-en-v.md) les preuves. Le réseau leur donne des dates. Ici, le V dit que le contrôle en marche J prouve les besoins du client. Le réseau ajoute qu'il commence au jour 64 et qu'il n'a aucune marge.

Les maillons suivants s'appuient sur ces dates :

- **[PRINCE2](prince2.md).** Il fixe pour chaque étape un retard toléré. Les marges calculées disent si cette tolérance est réaliste.
- **[Stage-Gate](stage-gate.md).** Il demande un planning crédible avant d'ouvrir la porte du développement.

# Exemple travaillé

Reprenons la ligne de conditionnement. La direction demande : quand pourra-t-on produire, et que faut-il surveiller ?

**Étape 1, calculer les dates au plus tôt.** On va de gauche à droite.

- A va de 0 à 10, puis D de 10 à 25.
- B va de 0 à 30, puis C de 30 à 35.
- E attend C et D : $\max(35\,;\,25) = 35$. Il va de 35 à 45.
- F va de 45 à 53, G de 45 à 57.
- H attend F et G : $\max(53\,;\,57) = 57$. Il va de 57 à 61.
- I va de 61 à 64, K de 61 à 65, puis J de 64 à 69.
- L attend J et K : $\max(69\,;\,65) = 69$. Il va de 69 à 70.

Le projet dure $T = 70$ jours.

**Étape 2, calculer les dates au plus tard.** On va de droite à gauche. Par exemple, H doit finir avant le plus pressé de I et de K : $\min(61\,;\,65) = 61$.

| Tâche | A | B | C | D | E | F | G | H | I | J | K | L |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Début au plus tôt | 0 | 0 | 30 | 10 | 35 | 45 | 45 | 57 | 61 | 64 | 61 | 69 |
| Début au plus tard | 10 | 0 | 30 | 20 | 35 | 49 | 45 | 57 | 61 | 64 | 65 | 69 |
| Marge totale | 10 | 0 | 0 | 10 | 0 | 4 | 0 | 0 | 0 | 0 | 4 | 0 |

**Étape 3, lire le chemin critique.** Les tâches sans marge sont B, C, E, G, H, I, J et L. On contrôle avec leur somme :

$$30 + 5 + 10 + 12 + 4 + 3 + 5 + 1 = 70$$

On retrouve bien la durée du projet.

**Étape 4, choisir quoi surveiller.** La commande B vient en premier : elle est critique, c'est la plus longue, et elle dépend d'un fournisseur.

**Étape 5, raccourcir à 64 jours.** La direction veut gagner 6 jours. Trois moyens sont chiffrés :

| Moyen | Jours possibles | Coût par jour gagné |
|---|---|---|
| Commande expresse (B) | 6 | 2 000 € |
| Automatisme confié à un prestataire (G) | 3 | 2 800 € |
| Montage par une équipe doublée (E) | 3 | 3 500 € |

La commande expresse suffit seule : $6 \times 2\,000 = 12\,000$ €. Sans elle, il faudrait G et E réunis : $3 \times 2\,800 + 3 \times 3\,500 = 18\,900$ €.

On recalcule : B finit au jour 24 et C au jour 29. Le génie civil D finit au jour 25, donc il ne devient pas critique. La durée est bien de $70 - 6 = 64$ jours.

![Comparaison des trois moyens de raccourcir le chantier : barres du coût par jour gagné (commande expresse 2 000 €, automatisme 2 800 €, montage doublé 3 500 €) et coût total de chacun ; la commande expresse seule atteint 64 jours pour 12 000 €](img/waterfall-crashing.svg)

**Sur le schéma.**

- **Barres.** Elles se lisent en euros par jour gagné.
- **Choix.** La commande expresse est la moins chère, et elle offre les six jours demandés.
- **Interprétation.** G et E restent en réserve, si le fournisseur refuse la commande expresse.

**Étape 6, refaire le calcul pendant le chantier.** Finalement, la direction garde le planning de 70 jours. Au jour 20, la préparation A a déjà pris 3 jours de retard. On en prévoit 1 sur le génie civil D et 2 sur la commande B. Changez la ligne `delays` pour essayer d'autres retards :

```python run
durations = {"A": 10, "B": 30, "C": 5, "D": 15, "E": 10, "F": 8,
             "G": 12, "H": 4, "I": 3, "K": 4, "J": 5, "L": 1}
before = {"A": [], "B": [], "C": ["B"], "D": ["A"], "E": ["C", "D"],
          "F": ["E"], "G": ["E"], "H": ["F", "G"], "I": ["H"],
          "K": ["H"], "J": ["I"], "L": ["J", "K"]}
delays = {"A": 3, "D": 1, "B": 2}

finish = {}
for task in durations:              # tâches rangées dans l'ordre
    start = 0
    for previous in before[task]:
        start = max(start, finish[previous])
    finish[task] = start + durations[task] + delays.get(task, 0)

print(f"génie civil D : fin au jour {finish['D']}")
print(f"réception C : fin au jour {finish['C']}")
print(f"projet : fin au jour {finish['L']}")
```

La branche A, D a perdu $3 + 1 = 4$ jours sur ses 10 jours de marge : elle finit au jour 29, sans conséquence. La commande B n'avait aucune marge : ses 2 jours de retard repoussent la fin au jour 72.

# Pièges classiques

> **Piège classique** : prendre la tâche la plus longue pour la plus urgente.
>
> **Copie fautive.** « Le génie civil dure 15 jours, c'est long : accélérons-le. »
>
> **Diagnostic.** D a 10 jours de marge. Même réduit à 5 jours, il ne fait rien gagner : le montage attend toujours la réception C, au jour 35.
>
> **Correction.** On regarde la marge totale avant de payer. On n'accélère que les tâches de marge nulle.

> **Piège n°2** : additionner toutes les durées.
>
> **Copie fautive.** « Les douze tâches durent 107 jours en tout, donc le projet dure 107 jours. »
>
> **Diagnostic.** On a compté l'une après l'autre des tâches qui avancent en même temps.
>
> **Correction.** On additionne le long d'un seul chemin, et on garde le plus long : 70 jours.

> **Piège n°3** : compter deux fois la même marge.
>
> **Copie fautive.** « A a 10 jours de marge et D aussi : cette branche peut prendre 20 jours de retard. »
>
> **Diagnostic.** A et D se suivent : ce sont les mêmes 10 jours. La marge libre de A, nulle, le montre.
>
> **Correction.** On parle de la marge de la branche. Si A prend 3 jours, il en reste 7 pour D.

> **Piège n°4** : raccourcir sans recalculer.
>
> **Copie fautive.** « On gagne 12 jours sur B, donc le projet dure $70 - 12 = 58$ jours. »
>
> **Diagnostic.** C finirait au jour $18 + 5 = 23$, mais le montage attendrait le génie civil jusqu'au jour 25. On ne gagne que 10 jours.
>
> **Correction.** On recalcule tous les chemins après chaque changement.

> **Piège n°5** : promettre la date au plus tôt.
>
> **Copie fautive.** « Le calcul donne 70 jours : annonçons le jour 70. »
>
> **Diagnostic.** Cette date suppose que chacune des huit tâches critiques dure exactement le temps prévu. Un seul jour de pluie suffit à la manquer.
>
> **Correction.** On ajoute une réserve à la fin du réseau et on annonce la date qui la contient. L'exercice 7 la calcule.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les dates au plus tôt d'un changement d'outil

**Difficulté : 1/5**

Le changement d'outil d'une presse compte quatre tâches :

- A, démontage : 3 h ;
- B, réglage du nouvel outil : 5 h, après A ;
- C, nettoyage de la table : 2 h, après A ;
- D, essais : 4 h, après B et C.

1. Calculer le début et la fin au plus tôt de chaque tâche.
2. Donner la durée du changement d'outil et son chemin critique.
3. De combien d'heures le nettoyage peut-il glisser sans retarder les essais ?

**Solution**

1. A va de 0 à 3 h. B va de 3 à $3 + 5 = 8$ h et C de 3 à $3 + 2 = 5$ h. D attend la plus tardive : $\max(8\,;\,5) = 8$. Il va de 8 à 12 h.

2. Le changement dure 12 h. Le chemin critique est A, B, D : $3 + 5 + 4 = 12$.

3. C finit à 5 h et D commence à 8 h : C peut glisser de $8 - 5 = 3$ h.

![Exercice 1, Gantt exact du changement d'outil de 0 à 12 h : A de 0 à 3 h, B de 3 à 8 h et D de 8 à 12 h en rouge (chemin critique) ; C de 3 à 5 h en bleu, suivi de 3 h de marge hachurée jusqu'à 8 h](img/waterfall-changement-outil.svg)

**Sur le graphe.**

- **Barres rouges.** A, B et D s'enchaînent sans trou : 12 h.
- **Barre bleue.** Le nettoyage, suivi de ses 3 h de marge hachurées.
- **Interprétation.** Pour arrêter la presse moins longtemps, on travaille sur le réglage. Nettoyer plus vite ne change rien.

## Exercice 2 — Le chemin critique d'un convoyeur

**Difficulté : 2/5**

On installe un convoyeur entre deux ateliers :

| Tâche | Durée (jours) | Après |
|---|---|---|
| A, tranchée | 5 | rien |
| B, commande du convoyeur | 8 | rien |
| C, pose du câble | 3 | A |
| D, montage du convoyeur | 6 | B |
| E, raccordement | 2 | C et D |
| F, essais | 4 | E |

1. Calculer les dates au plus tôt et la durée du projet.
2. Calculer le début au plus tard et la marge totale de chaque tâche.
3. Donner le chemin critique, et le contrôler par une somme.

**Solution**

1. A va de 0 à 5 et C de 5 à 8. B va de 0 à 8 et D de 8 à 14. E attend la plus tardive : $\max(8\,;\,14) = 14$. Il va de 14 à 16, et F de 16 à 20. Le projet dure 20 jours.

2. On recule depuis le jour 20 :

| Tâche | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Début au plus tard | 6 | 0 | 11 | 8 | 14 | 16 |
| Début au plus tôt | 0 | 0 | 5 | 8 | 14 | 16 |
| Marge totale | 6 | 0 | 6 | 0 | 0 | 0 |

3. Le chemin critique est B, D, E, F. Contrôle : $8 + 6 + 2 + 4 = 20$ jours.

![Gantt de l'exercice 2 : convoyeur en 20 jours, chemin critique B → D → E → F en rouge, tranchée et câble en bleu avec 6 jours de marge hachurée](img/waterfall-ex1-gantt.svg)

**Sur le graphe.**

- **Barres rouges.** Commande, montage, raccordement et essais se suivent sans espace.
- **Hachures.** Les 6 jours que la tranchée et le câble se partagent.
- **Interprétation.** La tranchée peut attendre six jours, par exemple si le terrain est occupé. La commande, elle, part le premier jour.

## Exercice 3 — Deux retards, deux effets

**Difficulté : 3/5**

Sur la ligne de conditionnement, prévue en 70 jours, le câblage F et l'automatisme G commencent tous les deux au jour 45. Le câblage finit avec 2 jours de retard et l'automatisme avec 1 jour. Le paramétrage H attend les deux.

1. À quel jour finit le câblage ? Combien de jours de marge lui reste-t-il par rapport à la date prévue de H, le jour 57 ?
2. À quel jour commence le paramétrage ?
3. Quelle est la nouvelle date de fin du projet ?
4. Lequel des deux retards faut-il annoncer à la direction ? Justifier en une phrase.

**Solution**

1. Le câblage devait finir au jour 53. Il finit au jour $53 + 2 = 55$. Il lui reste $57 - 55 = 2$ jours sur les 4 du départ.

2. L'automatisme finit au jour $57 + 1 = 58$. Le paramétrage attend le plus tardif : $\max(55\,;\,58) = 58$.

3. Le paramétrage est critique, comme tout ce qui le suit. La fin recule d'autant : $70 + 1 = 71$.

4. Celui de l'automatisme : il est plus court, mais il est critique et il décale la fin du projet.

![Graphe de l'exercice 3 : marges restantes des tâches F et G au fil des jours, la marge du câblage qui descend de 4 à 2 jours sans effet sur le projet, puis le retard critique de l'automatisme qui décale la fin de 1 jour](img/waterfall-ex2-graphe.svg)

**Sur le graphe.**

- **Ligne bleue.** La marge du câblage passe de 4 à 2 jours. La fin reste au jour 70.
- **Ligne rouge.** L'automatisme n'a aucune marge : son retard passe directement sur la fin.
- **Interprétation.** Un petit retard critique compte plus qu'un grand retard avec de la marge. On note quand même les marges qui fondent : le câblage n'a plus que 2 jours.

## Exercice 4 — Qui subit le retard ?

**Difficulté : 3/5**

Une pièce spéciale demande cinq tâches, en jours :

| Tâche | Durée | Après |
|---|---|---|
| A, plans | 4 | rien |
| B, approvisionnement | 12 | rien |
| C, usinage | 3 | A |
| D, contrôle | 2 | C |
| E, montage | 5 | B et D |

1. Calculer les dates au plus tôt et la durée du projet.
2. Calculer la marge totale de A, de C et de D.
3. Calculer la marge libre de A, de C et de D.
4. A prend 2 jours de retard. Quelles tâches sont décalées ?
5. Sans ce retard, C prend 4 jours de retard. De combien le projet recule-t-il ?

**Solution**

1. A va de 0 à 4, C de 4 à 7 et D de 7 à 9. B va de 0 à 12. E attend $\max(12\,;\,9) = 12$ et va de 12 à 17. Le projet dure 17 jours.

2. Au plus tard, D commence à $12 - 2 = 10$, C à $10 - 3 = 7$ et A à $7 - 4 = 3$. Les marges totales valent $3 - 0 = 3$, $7 - 4 = 3$ et $10 - 7 = 3$ jours.

3. A finit quand C commence : $4 - 4 = 0$. C finit quand D commence : $7 - 7 = 0$. D finit au jour 9 et E commence au jour 12 : $12 - 9 = 3$ jours.

4. C et D sont décalées de 2 jours. E ne l'est pas : la branche utilise 2 de ses 3 jours de marge.

5. Le retard dépasse la marge totale : $4 - 3 = 1$. Le projet finit au jour 18.

![Exercice 4, Gantt exact du réseau de 0 à 18 jours : B de 0 à 12 et E de 12 à 17 en rouge (chemin critique) ; A de 0 à 4, C de 4 à 7 et D de 7 à 9 en bleu, puis 3 jours de marge hachurée de 9 à 12, placés après D ; en orange, C retardé de 4 jours finit à 11, D à 13 et E glisse à 18](img/waterfall-marge-partagee.svg)

**Sur le graphe.**

- **Hachures.** Les trois jours de marge sont au bout de la branche, après D.
- **Barres orange.** Avec 4 jours de retard, C pousse D jusqu'au jour 13, et E recule d'un jour.
- **Interprétation.** La marge appartient à la branche. Le premier qui la consomme la prend aux suivants : il doit donc les prévenir.

## Exercice 5 — Comprimer jusqu'à deux chemins critiques

**Difficulté : 4/5**

On reprend le convoyeur de l'exercice 2, mais la pose du câble C demande maintenant 4 jours. Les autres durées ne changent pas : A 5, B 8, D 6, E 2 et F 4 jours. Le client veut le convoyeur en 13 jours. Quatre compressions sont possibles :

| Tâche | Jours possibles | Coût par jour gagné |
|---|---|---|
| B, commande expresse | 3 | 400 € |
| D, montage doublé | 2 | 600 € |
| F, essais en deux équipes | 1 | 900 € |
| E, raccordement préparé | 1 | 1 500 € |

1. Calculer la durée de chacun des deux chemins du réseau.
2. Comprimer pas à pas jusqu'à 13 jours, en recalculant les deux chemins après chaque tâche.
3. Calculer le coût total.
4. Pourquoi ne peut-on pas descendre à 12 jours avec ces moyens ?

**Solution**

1. Le chemin B, D, E, F dure $8 + 6 + 2 + 4 = 20$ jours. Le chemin A, C, E, F dure $5 + 4 + 2 + 4 = 15$ jours.

2. On prend les compressions de la moins chère à la plus chère :

| Étape | B, D, E, F | A, C, E, F | Durée du projet | Coût ajouté |
|---|---|---|---|---|
| Départ | 20 | 15 | 20 | |
| B, 3 jours | 17 | 15 | 17 | 1 200 € |
| D, 2 jours | 15 | 15 | 15 | 1 200 € |
| F, 1 jour | 14 | 14 | 14 | 900 € |
| E, 1 jour | 13 | 13 | 13 | 1 500 € |

3. $1\,200 + 1\,200 + 900 + 1\,500 = 4\,800$ €.

4. À 13 jours, les quatre compressions sont épuisées et les deux chemins sont critiques. Il faudrait raccourcir les deux en même temps, or A et C n'ont aucun moyen chiffré.

Ce programme permet d'essayer d'autres coûts ou un autre objectif :

```python run
durations = {"A": 5, "B": 8, "C": 4, "D": 6, "E": 2, "F": 4}
levers = [("B", 3, 400), ("D", 2, 600), ("F", 1, 900), ("E", 1, 1500)]
TARGET = 13


def length():
    first = durations["B"] + durations["D"]
    second = durations["A"] + durations["C"]
    return max(first, second) + durations["E"] + durations["F"]


cost = 0
print(f"départ : {length()} jours")
for task, days, price in levers:    # du moins cher au plus cher
    for day in range(days):
        if length() > TARGET:
            durations[task] -= 1
            cost += price
    print(f"après {task} : {length()} jours, {cost} €")
```

![Exercice 5, graphe exact de la durée du projet en jours en fonction du coût cumulé de compression en euros, de 0 à 5 000 € : 20 jours au départ ; 17 après B (1 200 €) ; 15 après D (2 400 €), où les deux branches deviennent critiques (point violet) ; 14 après F (3 300 €) ; 13 après E (4 800 €) ; objectif 13 jours en tirets verts](img/waterfall-compression-convoyeur.svg)

**Sur le graphe.**

- **Début de la courbe.** Cinq jours gagnés pour 2 400 €.
- **Point violet.** À 15 jours, les deux chemins sont critiques.
- **Fin de la courbe.** Les deux jours suivants coûtent 2 400 € à eux seuls.
- **Interprétation.** Chaque jour gagné coûte plus cher que le précédent. On ne prolonge donc jamais un ancien prix : on refait le calcul.

## Exercice 6 — Tenir une date promise

**Difficulté : 4/5**

Le service commercial a promis la ligne de conditionnement au jour 60. Le réseau donne 70 jours, et quatre compressions sont possibles :

| Tâche | Jours possibles | Coût par jour gagné |
|---|---|---|
| B, commande expresse | 6 | 2 000 € |
| G, automatisme sous-traité | 3 | 2 800 € |
| E, montage doublé | 3 | 3 500 € |
| J, essais renforcés | 2 | 4 000 € |

1. Combien de jours faut-il gagner ?
2. Choisir les compressions au moindre coût.
3. Calculer le coût total.
4. Vérifier que ni le génie civil D ni le câblage F ne deviennent critiques.
5. Combien coûteraient 2 jours de réserve de plus ?

**Solution**

1. $70 - 60 = 10$ jours.

2. B offre 6 jours et G en offre 3, soit 9 jours. Il en manque un : on le prend sur E, moins cher que J.

3. $6 \times 2\,000 + 3 \times 2\,800 + 1 \times 3\,500 = 23\,900$ €.

4. La réception C finit au jour $24 + 5 = 29$, après le génie civil D, fini au jour 25. L'automatisme dure encore 9 jours, plus que les 8 jours du câblage. Le chemin critique n'a pas changé :

$$24 + 5 + 9 + 9 + 4 + 3 + 5 + 1 = 60$$

5. Il reste 2 jours possibles sur E : $2 \times 3\,500 = 7\,000$ €. Le projet durerait 58 jours.

![Situation de l'exercice 6 : les quatre moyens classés par coût par jour gagné, les choix B, G puis un seul jour de E cochés pour 10 jours gagnés à 23 900 €, et le chemin critique recalculé à 60 jours, sans réserve](img/waterfall-ex3-situation.svg)

**Sur le schéma.**

- **Cases cochées.** B et G en entier, et un seul des trois jours de E.
- **Barre grise.** J, la plus chère, n'est pas utilisée.
- **Interprétation.** Le plan atteint 60 jours exactement. Il n'a aucune réserve : il faut le dire à la direction avant de payer.

![Graphe de l'exercice 6 : durées du chemin critique au fil des compressions, 70 jours au départ, 64 après B, 61 après B et G, 60 après un jour de E, la ligne cible à 60 jours atteinte au troisième moyen et l'option à 58 jours en pointillés](img/waterfall-ex3-graphe.svg)

**Sur le graphe.**

- **Escalier bleu.** La durée passe de 70 à 64, puis à 61, puis à 60 jours.
- **Pointillés.** L'option à 58 jours, pour 7 000 € de plus.
- **Interprétation.** La direction a donc deux choix clairs : 23 900 € pour une date sans réserve, ou 30 900 € avec deux jours d'avance.

## Exercice 7 — Sur quelle date s'engager ? (exercice pivot : probabilités)

**Difficulté : 5/5**

Le chemin critique de la ligne de conditionnement dure 70 jours avec les durées les plus probables. L'équipe donne maintenant trois durées par tâche : optimiste $a$, la plus probable $m$ et pessimiste $b$.

| Tâche | $a$ | $m$ | $b$ |
|---|---|---|---|
| B, commande | 26 | 30 | 40 |
| C, réception | 4 | 5 | 6 |
| E, montage | 8 | 10 | 14 |
| G, automatisme | 10 | 12 | 20 |
| H, paramétrage | 3 | 4 | 5 |
| I, contrôle d'installation | 3 | 3 | 3 |
| J, contrôle en marche | 4 | 5 | 8 |
| L, lancement | 1 | 1 | 1 |

La **méthode PERT** (de l'anglais *program evaluation and review technique*) estime la moyenne $\mu$ et l'écart type $\sigma$ de chaque durée :

$$\mu = \frac{a + 4m + b}{6}$$

$$\sigma = \frac{b - a}{6}$$

On admet trois choses : les durées sont indépendantes, leur somme $S$ suit une loi normale, et les autres chemins restent plus courts.

1. Calculer la moyenne $\mu_S$ du chemin critique.
2. Calculer son écart type $\sigma_S$.
3. Quelle est la probabilité de finir en 70 jours ou moins ?
4. Sur quel jour entier s'engager pour avoir au moins 90 % de chances de tenir ?
5. Quelles sont les deux tâches à rendre plus sûres en premier ?

![Exercice 7 : chemin critique du chantier, à l'échelle des durées probables : B 30 j, C 5 j, E 10 j, G 12 j, H 4 j, I 3 j, J 5 j, L 1 j, soit 70 jours ; sous chaque tâche, ses estimations optimiste et pessimiste ; B (26 à 40) et G (10 à 20) ont les plus larges fourchettes](img/waterfall-chemin-incertain.svg)

**Rappel.** [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : si $S$ suit une loi normale de moyenne $\mu_S$ et d'écart type $\sigma_S$, alors $Z = (S - \mu_S)/\sigma_S$ suit la loi normale centrée réduite. On a $P(Z \leq 1{,}28) \approx 0{,}90$.

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : la moyenne d'une somme est la somme des moyennes. Pour des durées indépendantes, ce sont les **variances** $\sigma^2$ qui s'additionnent, pas les écarts types.

**Solution**

1. **Moyenne.** Pour B, $\mu = (26 + 4 \times 30 + 40)/6 = 186/6 = 31$ jours. On fait de même pour chaque tâche, puis on additionne :

$$\mu_S = 31 + 5 + \frac{62}{6} + 13 + 4 + 3 + \frac{32}{6} + 1 \approx 72{,}67$$

   C'est 2,67 jours de plus que les 70 jours : quand une tâche se passe mal, elle perd plus de temps qu'elle n'en gagne quand tout va bien.

2. **Écart type.** Les variances valent $(14/6)^2$ pour B, $(2/6)^2$ pour C et pour H, $(6/6)^2$ pour E, $(10/6)^2$ pour G et $(4/6)^2$ pour J. Celles de I et de L sont nulles :

$$\sigma_S^2 = \frac{196 + 4 + 36 + 100 + 4 + 16}{36} = \frac{356}{36} \approx 9{,}89$$

   Donc $\sigma_S \approx 3{,}14$ jours.

3. **Finir en 70 jours.** $Z = (70 - 72{,}67)/3{,}14 \approx -0{,}85$. La table de la loi normale donne une probabilité d'environ 0,20 : on manquerait la date quatre fois sur cinq.

4. **Date à 90 %.** $72{,}67 + 1{,}28 \times 3{,}14 \approx 76{,}7$. On arrondit au-dessus : le jour 77, tenu avec une probabilité d'environ 0,92.

5. **Tâches à surveiller.** B et G portent $(196 + 100)/356 \approx 83$ % de la variance.

**Décision.** On s'engage sur le jour 77, soit 7 jours de réserve placés à la fin du réseau. On demande aussi au fournisseur et à l'automaticien une fourchette plus étroite : c'est ce qui rapprochera la date.

Ce programme refait le calcul. Réduisez la durée pessimiste de B pour voir la date avancer :

```python run
import math

tasks = {"B": (26, 30, 40), "C": (4, 5, 6), "E": (8, 10, 14),
         "G": (10, 12, 20), "H": (3, 4, 5), "I": (3, 3, 3),
         "J": (4, 5, 8), "L": (1, 1, 1)}   # a, m, b en jours


def fr(value):
    return f"{value:.2f}".replace(".", ",")


def probability(day):
    z = (day - mean) / std
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


mean = sum((a + 4 * m + b) / 6 for a, m, b in tasks.values())
std = math.sqrt(sum(((b - a) / 6) ** 2 for a, m, b in tasks.values()))
print(f"moyenne {fr(mean)} j, écart type {fr(std)} j")
print(f"finir en 70 jours : probabilité {fr(probability(70))}")
day = 70
while probability(day) < 0.9:
    day += 1
print(f"engagement : jour {day}, probabilité {fr(probability(day))}")
```

![Exercice 7, densité exacte de la loi normale de la durée du chemin critique, moyenne 72,67 jours, écart type 3,14 jours, de 60 à 86 jours : aire bleue à gauche de 70 jours, 0,20 ; tirets rouges à 70 jours, durée probable ; tirets verts au jour 77, engagement, 92 % de l'aire à sa gauche ; réserve de 7 jours entre les deux](img/waterfall-engagement.svg)

**Sur le graphe.**

- **Aire bleue.** Les cas où l'on finit en 70 jours ou moins : 20 %.
- **Tirets verts.** Au jour 77, 92 % de l'aire est à gauche.
- **Interprétation.** Les 7 jours de réserve font passer la probabilité de 0,20 à 0,92. Le calcul reste optimiste, car un autre chemin peut devenir critique si les durées bougent.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Pour finir plus tôt, il faut accélérer la tâche la plus longue. » Vrai ou faux ? Justifiez par une phrase.
2. Une tâche attend deux prédécesseurs, qui finissent au plus tôt aux jours 12 et 17. Quel jour commence-t-elle au plus tôt ?
3. Une tâche peut commencer au jour 20 au plus tôt et au jour 26 au plus tard. Calculez sa marge totale.
4. Une tâche a 5 jours de marge totale et 2 jours de marge libre. Elle prend 4 jours de retard. Qui est décalé : personne, les tâches suivantes ou le projet ?
5. Gagner 4 jours sur une tâche critique coûte 3 200 €. Calculez le coût par jour gagné.

**Solution**

1. **Faux : il faut accélérer une tâche critique.** Une tâche longue peut avoir de la marge, et l'accélérer ne change alors rien à la fin. À revoir : [Règle 5](#regle-5-raccourcir-la-ou-cela-sert-et-au-moindre-cout).
2. **Le jour 17.** Elle attend le plus tardif : $\max(12\,;\,17) = 17$. À revoir : [Règle 1](#regle-1-les-dates-au-plus-tot).
3. **6 jours.** $26 - 20 = 6$. À revoir : [Règle 2](#regle-2-les-dates-au-plus-tard-et-la-marge-totale).
4. **Les tâches suivantes.** Le retard dépasse la marge libre, mais pas la marge totale. À revoir : [Règle 3](#regle-3-la-marge-libre).
5. **800 € par jour.** $3\,200/4 = 800$. À revoir : [Règle 5](#regle-5-raccourcir-la-ou-cela-sert-et-au-moindre-cout).

## L'essentiel

- Le chemin critique est la chaîne de tâches la plus longue. Il fixe la durée du projet.
- On calcule les dates au plus tôt de gauche à droite, en attendant le plus tardif des prédécesseurs :
  - $\boldsymbol{ES = \max(EF \text{ des prédécesseurs})}$
  - $\boldsymbol{EF = ES + d}$
- On calcule les dates au plus tard de droite à gauche, en servant le plus pressé des successeurs :
  - $\boldsymbol{LF = \min(LS \text{ des successeurs})}$
  - $\boldsymbol{LS = LF - d}$
- La marge totale est le retard possible sans décaler la fin. Elle est nulle sur le chemin critique :
  - $\boldsymbol{MT = LS - ES}$
- La marge libre est le retard possible sans gêner personne :
  - $\boldsymbol{ML = \min(ES \text{ des successeurs}) - EF}$
- On raccourcit une tâche critique, la moins chère par jour gagné, puis on recalcule tout.
- La date au plus tôt n'est pas une promesse : on s'engage sur une date qui contient une réserve.
- Image mentale : un groupe de randonneurs avance au rythme du plus lent. Faire courir les autres ne change pas l'heure d'arrivée.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quand une tâche peut commencer | la plus grande des fins au plus tôt de ses prédécesseurs | Règle 1 |
| Trouver la durée du projet | la plus grande des fins au plus tôt, ou la somme des durées du plus long chemin | Règle 1 |
| Trouver les tâches à surveiller | celles dont le début au plus tôt est égal au début au plus tard | Règle 2 |
| Savoir de combien une tâche peut glisser | début au plus tard − début au plus tôt | Règle 2 |
| Savoir qui subit un retard | comparer le retard à la marge libre, puis à la marge totale | Règle 3 |
| Tracer un Gantt juste | calculer le réseau d'abord, tracer les barres ensuite | Règle 4 |
| Comparer des moyens de raccourcir | coût ÷ jours gagnés, sur les tâches critiques seulement | Règle 5 |
| Raccourcir quand deux chemins sont critiques | agir sur une tâche commune aux deux, ou sur les deux à la fois | Exercice 5 |
| Estimer une durée incertaine | (optimiste + 4 × probable + pessimiste) ÷ 6 ; écart type : (pessimiste − optimiste) ÷ 6 | Exercice 7 |
| Choisir une date tenue 9 fois sur 10 | moyenne du chemin + 1,28 × son écart type ; on additionne les variances | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, Institut national de la recherche agronomique, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf) : preuve « La durée du projet est celle du plus long chemin ».

## Vidéos et liens

- [Le problème central de l'ordonnancement, exercices corrigés, AUNEGe, université numérique (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/3729/mod_resource/content/1/CorExercices5.pdf)
- [Programme du BUT Génie mécanique et productique, annexe 10 : la ressource R2.09 est page 100 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : calcul du chemin critique et des marges (YouTube)](https://www.youtube.com/results?search_query=chemin+critique+PERT+calcul)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
