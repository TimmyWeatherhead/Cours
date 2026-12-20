---
id: Timmy-TEC-3EM-PTEC-001
titre: Le projet technique — du cahier des charges à la recette
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, projet, planning, maquette, prototype, échelle, protocole de test, recette]
ordre: 10
resume: Un projet technique part d'un besoin et finit par des essais. Ce chapitre montre comment ranger les tâches dans un planning, fabriquer une maquette à l'échelle, écrire un protocole de test et décider si l'objet est accepté.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · [la représentation fonctionnelle](04-representation-fonctionnelle.md) · [les matériaux et les essais](05-materiaux-essais.md) · **Sert à** : [le cahier des charges en BUT](../../conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) · [le chemin critique](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · élaborer un processus de conception et de réalisation dans une durée, avec des tâches identifiées ; proposer et fabriquer un ensemble de solutions pour produire un nouvel objet ; proposer un protocole de test pour valider le comportement et les performances d'un objet technique

**À la fin de ce cours, vous saurez :**

- ranger les étapes d'un projet et dire à quoi sert une revue de projet (exercice 1) ;
- calculer les dimensions d'une maquette à l'échelle (exercices 2 et 6) ;
- écrire un protocole de test et conclure avec une mesure (exercices 3 et 5) ;
- construire un planning et trouver la tâche qui retarde tout (exercice 4) ;
- choisir une correction en tenant compte du temps et de l'argent (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les étapes d'un projet

Votre classe doit présenter un stand à la fête du collège. Vous n'allez pas acheter la peinture avant de savoir ce que vous montrez. Un **projet** est un travail qui a un but, un début et une fin, et dont les étapes se suivent dans un ordre utile.

```mermaid
flowchart TB
    A["1. Besoin<br/>et cahier des charges"] --> B["2. Recherche<br/>de solutions"]
    B --> C["3. Prototype<br/>ou maquette"]
    C --> D["4. Essais"]
    D --> E{"Les exigences<br/>sont respectées ?"}
    E -->|"non : on corrige"| B
    E -->|"oui"| F["5. Livraison"]
```

La flèche du retour est normale. Un essai raté coûte peu sur un prototype, et beaucoup sur l'objet livré.

Entre deux étapes, l'équipe s'arrête pour une **revue de projet**. C'est une réunion courte avec trois questions : qu'est-ce qui est fait ? qu'est-ce qui bloque ? passe-t-on à la suite ?

::: facile
Un projet a un but, un début et une fin.
On écrit d'abord ce que l'on veut.
On cherche des idées, puis on fabrique un essai.
On teste, puis on corrige.
La **revue de projet** décide si l'on continue.
:::

## Le planning : qui attend qui ?

Un **planning** montre les tâches sur une ligne de temps. Chaque tâche a un nom, une durée et parfois une **contrainte** : elle attend qu'une autre soit finie.

Pour un gâteau, on peut préchauffer le four pendant que l'on mélange la pâte. On ne peut pas cuire avant d'avoir mélangé. Deux tâches qui ne s'attendent pas peuvent se faire **en même temps**.

Voici les tâches de la cellule de palettisation, la machine du [chapitre 1](01-objet-technique-besoin-bete-a-cornes.md) qui range des cartons sur une palette.

| Tâche | Durée | Attend |
|---|---|---|
| A. Cahier des charges | 2 semaines | rien |
| B. Dessins et maquette | 3 semaines | A |
| C. Commande du robot | 4 semaines | A |
| D. Montage | 3 semaines | B et C |
| E. Essais | 1 semaine | D |

![Planning de la cellule : A de 0 à 2, B de 2 à 5, C de 2 à 6, D de 6 à 9, E de 9 à 10 semaines ; B et C se font en même temps, et B a une semaine de réserve](img/10-planning-gantt.svg)

**Sur le schéma.**

- **Une ligne par tâche.** La longueur de la barre est la durée.
- **B et C l'une sous l'autre.** Elles commencent ensemble, car elles attendent seulement A.
- **Barre hachée.** B finit une semaine avant C : elle a une semaine de **réserve**.
- **Interprétation.** Le projet dure 10 semaines. Si la commande C prend du retard, tout le projet prend le même retard.

Ce dessin s'appelle un **diagramme de Gantt**, du nom de l'ingénieur Henry Gantt.

::: facile
Un **planning** montre les tâches dans le temps.
Une barre longue est une tâche longue.
Certaines tâches en attendent d'autres.
2 tâches qui ne s'attendent pas vont ensemble.
Le projet finit avec la dernière barre.
:::

## Maquette et prototype

Avant de construire en vrai, on fabrique un modèle.

- Une **maquette** montre la forme et la place. Elle est souvent plus petite, et elle ne fonctionne pas forcément.
- Un **prototype** fonctionne. Il sert à essayer l'objet et à mesurer ses performances.

L'**échelle** dit de combien on réduit. À l'échelle $1/10$, 1 cm sur la maquette représente 10 cm en vrai.

![Vue de dessus de la cellule, 2,0 m sur 1,4 m, et de sa maquette au dixième, 20 cm sur 14 cm ; dix maquettes côte à côte font la longueur réelle](img/10-maquette-echelle.svg)

**Sur le schéma.**

- **Grand rectangle.** La surface de la vraie machine, vue de dessus.
- **Petit rectangle orange.** La maquette au dixième, dessinée dans les mêmes proportions.
- **Interprétation.** Il faut 10 maquettes pour couvrir la longueur, et 10 rangées pour couvrir la largeur. La surface est donc 100 fois plus petite, et pas 10 fois.

::: facile
Une **maquette** montre la forme.
Un **prototype** fonctionne.
L'**échelle** dit de combien on réduit.
Échelle 1/10 : chaque longueur est 10 fois plus petite.
La surface, elle, est 100 fois plus petite.
:::

## Tester pour de vrai : le protocole

« On a essayé, ça marche » ne prouve rien. Un **protocole de test** est une recette que n'importe qui peut refaire. Il répond à cinq questions :

1. **Quelle exigence** vérifie-t-on ?
2. **Avec quel matériel** ?
3. **Que fait-on**, dans quel ordre, et combien de fois ?
4. **Que note-t-on**, avec quelle unité ?
5. **À partir de quelle valeur** dit-on oui ou non ? On l'écrit **avant** l'essai.

Quand toutes les exigences sont testées, le client dit s'il accepte l'objet. Cette étape s'appelle la **recette**.

::: facile
Un **protocole** dit comment faire l'essai.
On écrit le matériel et les étapes.
On mesure plusieurs fois.
On fixe la limite avant de commencer.
La **recette** est le oui ou le non du client.
:::

## Penser à la fin de vie dès le début

L'**écoconception** consiste à réduire l'effet de l'objet sur l'environnement dès le dessin. Trois questions suffisent pour commencer.

- **Moins de matière.** Peut-on alléger la pièce sans la rendre fragile ?
- **Réparable.** Peut-on changer un moteur avec un tournevis, sans casser le capot ?
- **Recyclable.** Peut-on séparer l'acier, le plastique et l'électronique ?

Sur la cellule, un châssis vissé se démonte et se trie. Un châssis collé part à la benne.

::: facile
On pense à la fin de l'objet dès le dessin.
On utilise moins de matière.
On peut démonter et réparer.
On peut trier les matériaux.
Cela s'appelle l'**écoconception**.
:::

# Les formules

## La durée d'un projet

On remplit un tableau, tâche par tâche :

1. **Début.** Une tâche commence quand **toutes** celles qu'elle attend sont finies. On prend donc la fin la plus tardive.
2. **Fin.** On ajoute la durée au début.
3. **Durée du projet.** C'est la fin de la dernière tâche.

La **réserve** d'une tâche est le retard qu'elle peut prendre sans retarder le projet. Une tâche sans réserve s'appelle une tâche **critique**.

## L'échelle d'une maquette

On note $e$ l'échelle, par exemple $e = 1/10$. On note $L$, $A$ et $V$ la longueur, l'aire et le volume réels, et $L'$, $A'$ et $V'$ ceux de la maquette :

$$L' = e \times L \qquad A' = e^2 \times A \qquad V' = e^3 \times V$$

**Ce que cela représente.**

- **Données.** Une machine de 2,0 m de long, 1,4 m de large et 1,5 m de haut ; une échelle de $1/10$.
- **Résultat.** La maquette mesure 20 cm, 14 cm et 15 cm. Son aire au sol vaut $20 \times 14 = 280$ cm².
- **Interprétation.** L'aire réelle vaut $200 \times 140 = 28\,000$ cm² : c'est bien 100 fois plus.

::: demonstration Effet de l'échelle sur l'aire et le volume

**Données.** Un pavé droit de longueur $a$, de largeur $b$ et de hauteur $h$. Sur la maquette, chaque longueur est multipliée par $e$.

**On cherche.** Par combien l'aire au sol et le volume sont multipliés.

**Raisonnement.** Démonstration directe : on calcule l'aire et le volume de la maquette, puis on regroupe les facteurs $e$.

**Étape 1, l'aire au sol.** Les deux côtés de la maquette mesurent $e \times a$ et $e \times b$ :

$$A' = (e \times a) \times (e \times b) = e^2 \times (a \times b) = e^2 \times A$$

**Étape 2, le volume.** On multiplie encore par la hauteur de la maquette, $e \times h$ :

$$V' = e^2 \times (a \times b) \times (e \times h) = e^3 \times (a \times b \times h) = e^3 \times V$$

**Conclusion.** L'aire est multipliée par $e^2$ et le volume par $e^3$. L'échelle n'a pas d'unité : $A'$ et $V'$ gardent les unités de $A$ et de $V$, par exemple le cm² et le cm³.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol, effet d'une réduction sur les aires et les volumes](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf)

:::

## Le taux de réussite

Quand un essai donne seulement « réussi » ou « raté », on compte. Le **taux de réussite** est le nombre d'essais réussis divisé par le nombre total d'essais, en pourcentage.

19 essais réussis sur 20 donnent $19 \div 20 = 0{,}95$, soit 95 %.

# Le lien dans le fil rouge

Ce chapitre réunit les autres. Chaque exigence du cahier des charges se vérifie avec une mesure vue dans un chapitre précédent.

| Ce que l'on vérifie | La grandeur | Le chapitre |
|---|---|---|
| La machine va assez vite | cadence, en cartons par minute | [1. L'objet technique](01-objet-technique-besoin-bete-a-cornes.md) |
| Elle ne gaspille pas l'énergie | énergie, en joules | [2. La chaîne d'énergie](02-chaine-energie.md) |
| Les capteurs répondent bien | information | [3. La chaîne d'information](03-chaine-information.md) |
| La structure résiste | contrainte, en pascals | [5. Les matériaux](05-materiaux-essais.md) |

- **Après la 3e.** Le [cahier des charges en BUT](../../conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) ajoute une marge de négociation à chaque exigence. Le [chemin critique](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md) calcule les réserves de plannings de plusieurs centaines de tâches.

# Exemple travaillé

**La situation.** La cellule doit être livrée en 12 semaines au plus. On suit le projet du planning jusqu'à la recette.

**Étape 1, calculer le planning.** On reprend le tableau des tâches, dans l'ordre :

| Tâche | Début | Durée | Fin |
|---|---|---|---|
| A | 0 | 2 | 2 |
| B | 2 | 3 | 5 |
| C | 2 | 4 | 6 |
| D | 6, car C finit après B | 3 | 9 |
| E | 9 | 1 | 10 |

Le projet dure 10 semaines. Il reste $12 - 10 = 2$ semaines. Ajouter toutes les durées donnerait 13 semaines : c'est faux, car B et C se font en même temps.

**Étape 2, fabriquer la maquette.** À l'échelle $1/10$, la machine de 2,0 m sur 1,4 m devient un rectangle de 20 cm sur 14 cm. On la pose sur un plan de l'atelier à la même échelle. On voit alors que le chariot a la place de tourner.

**Étape 3, tester le prototype.** Le protocole demande 20 prises de carton. La machine en réussit 19. Le taux vaut 95 %, et l'exigence est d'au moins 90 % : c'est bon.

**Étape 4, faire la recette.** On calcule chaque [marge](04-representation-fonctionnelle.md#la-marge-d-une-exigence) dans le sens de la limite :

| Exigence | Limite | Mesure | Marge | Décision |
|---|---|---|---|---|
| Cadence | au moins 6 cartons/min | 5,5 | −0,5 | ratée |
| Masse soulevée | au moins 12 kg | 13,5 kg | 1,5 kg | respectée |
| Prises réussies | au moins 90 % | 95 % | 5 points | respectée |
| Surface | au plus 3,0 m² | 2,8 m² | 0,2 m² | respectée |
| Coût | au plus 15 000 € | 14 700 € | 300 € | respectée |

**Étape 5, conclure.** La machine n'est pas encore acceptée : elle est trop lente. Il reste 300 € et 2 semaines pour corriger. L'exercice 7 choisit la correction.

Ce programme calcule un planning. Écrivez vos tâches dans l'ordre, avec leur durée et celles qu'elles attendent :

```python run
TASKS = {            # durée, tâches attendues
    "A": (2, []),
    "B": (3, ["A"]),
    "C": (4, ["A"]),
    "D": (3, ["B", "C"]),
    "E": (1, ["D"]),
}

end = {}
for name, (length, before) in TASKS.items():
    start = max([end[b] for b in before], default=0)
    end[name] = start + length
    print(f"{name} : début {start}, fin {end[name]}")
print("durée du projet :", max(end.values()), "semaines")
```

# Pièges classiques

> **Piège classique** : additionner toutes les durées.
>
> **Copie fautive.** « Le projet dure 2 + 3 + 4 + 3 + 1 = 13 semaines. »
>
> **Diagnostic.** On a compté l'une après l'autre deux tâches qui se font en même temps.
>
> **Correction.** On regarde la fin la plus tardive : 10 semaines.

> **Piège n°2** : faire commencer une tâche quand la première des tâches attendues est finie.
>
> **Copie fautive.** « Le montage attend B et C. B finit à 5, donc le montage commence à 5. »
>
> **Diagnostic.** À la semaine 5, le robot n'est pas encore livré. On ne peut rien monter.
>
> **Correction.** On attend la dernière : C finit à 6, donc le montage commence à 6.

> **Piège n°3** : réduire une aire comme une longueur.
>
> **Copie fautive.** « À l'échelle 1/10, une surface de 28 000 cm² devient 2 800 cm². »
>
> **Diagnostic.** La maquette mesure 20 cm sur 14 cm. Sa surface vaut 280 cm².
>
> **Correction.** La longueur et la largeur sont divisées par 10 : l'aire est divisée par 100.

> **Piège n°4** : fixer la limite après avoir vu la mesure.
>
> **Copie fautive.** « On a mesuré 5,5 cartons par minute. Finalement, 5,5 suffit. »
>
> **Diagnostic.** Avec cette méthode, aucun objet ne rate jamais un essai.
>
> **Correction.** La limite vient du cahier des charges. Seul le client peut la changer, par écrit.

> **Piège n°5** : conclure après un seul essai.
>
> **Copie fautive.** « Le robot a pris un carton, donc il les prend tous. »
>
> **Diagnostic.** Un carton peut être pris par chance. L'essai doit montrer que cela recommence.
>
> **Correction.** On répète l'essai, dans les mêmes conditions, et on compte les réussites.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Remettre un projet dans l'ordre

**Difficulté : 1/5**

Un club fabrique une mangeoire pour les oiseaux. Voici les étapes, dans le désordre :

- poser la mangeoire dans le jardin ;
- dessiner deux idées ;
- écrire ce que la mangeoire doit respecter ;
- vérifier qu'elle reste sèche sous un arrosoir ;
- fabriquer un premier modèle.

1. Remettre les étapes dans l'ordre.
2. L'eau entre pendant l'essai. À quelle étape revient-on ?
3. Où placer une revue de projet utile ? Quelle question y poser ?

**Solution**

1. Écrire ce qu'elle doit respecter, dessiner deux idées, fabriquer un modèle, vérifier sous l'arrosoir, poser dans le jardin.

2. On revient au dessin : il faut un toit plus large ou une pente. On garde ce qui marchait.

3. Par exemple après les deux dessins, avant d'acheter le matériel. La question est : « quelle idée respecte le mieux notre liste ? »

## Exercice 2 — Les dimensions d'une maquette

**Difficulté : 2/5**

Une cabane de jardin mesure 3,0 m de long, 2,4 m de large et 2,1 m de haut.

1. Calculer les dimensions de sa maquette à l'échelle $1/10$, puis à l'échelle $1/20$.
2. La maquette doit tenir sur une feuille de 21 cm sur 29,7 cm. Quelle échelle choisir ?
3. Sur la maquette au vingtième, la porte mesure 10 cm de haut. Quelle est sa vraie hauteur ?

**Solution**

1. On convertit en centimètres : 300 cm, 240 cm et 210 cm.

   - À $1/10$ : 30 cm, 24 cm et 21 cm.
   - À $1/20$ : 15 cm, 12 cm et 10,5 cm.

2. À $1/10$, la base de 30 cm sur 24 cm dépasse la feuille. À $1/20$, la base de 15 cm sur 12 cm tient. On choisit $1/20$.

3. La vraie hauteur est 20 fois plus grande : $10 \times 20 = 200$ cm, soit 2,0 m. C'est moins que les 2,1 m de la cabane : le résultat est possible.

## Exercice 3 — Écrire un protocole de test

**Difficulté : 3/5**

Une lampe de vélo doit éclairer pendant au moins 6 heures avec une pile neuve.

1. Écrire un protocole de test en répondant aux cinq questions du cours.
2. Trois lampes tiennent 6,4 h, 6,1 h et 6,3 h. Calculer la moyenne, puis la marge de la plus mauvaise lampe.
3. Peut-on dire que l'exigence est respectée ?
4. Un élève a fait l'essai avec une lampe, sur une pile déjà utilisée : 5,2 h. Que faire de cette mesure ?

**Solution**

1. Un protocole possible :

   - **Exigence.** Éclairer pendant au moins 6 heures.
   - **Matériel.** Trois lampes du même modèle, trois piles neuves de la même marque, une horloge, un appareil photo.
   - **Étapes.** Mettre les piles, allumer les trois lampes en même temps, dans la même pièce. Prendre une photo toutes les 6 minutes.
   - **Mesure.** L'heure à laquelle chaque lampe s'éteint, en heures.
   - **Décision.** L'exigence est respectée si les trois lampes durent au moins 6 heures.

2. La moyenne vaut $\dfrac{6{,}4 + 6{,}1 + 6{,}3}{3} = \dfrac{18{,}8}{3} \approx 6{,}3$ h. La plus mauvaise lampe a une marge de $6{,}1 - 6 = 0{,}1$ h, soit 6 minutes.

3. Oui, car les trois lampes dépassent 6 heures. La plus petite marge est égale à l'intervalle entre deux photos : il serait prudent de tester d'autres lampes.

4. On la note, mais on ne la mélange pas aux autres. Elle ne respecte pas le protocole, qui demande une pile neuve.

## Exercice 4 — Le planning du stand

**Difficulté : 3/5**

Une classe prépare un stand en 8 séances au plus.

| Tâche | Durée | Attend |
|---|---|---|
| A. Choisir le sujet | 1 séance | rien |
| B. Dessiner le stand | 1 séance | A |
| C. Construire les panneaux | 3 séances | B |
| D. Écrire les textes | 2 séances | B |
| E. Coller les textes sur les panneaux | 1 séance | C et D |
| F. Répéter la présentation | 1 séance | E |

1. Calculer le début et la fin de chaque tâche. La classe sera-t-elle prête ?
2. Quelle tâche a une réserve ? De combien ?
3. Les panneaux prennent 2 séances de retard. Que se passe-t-il ?
4. Proposer une façon de rattraper ce retard.

**Solution**

1. Les dates, en séances :

   | Tâche | Début | Fin |
   |---|---|---|
   | A | 0 | 1 |
   | B | 1 | 2 |
   | C | 2 | 5 |
   | D | 2 | 4 |
   | E | 5 | 6 |
   | F | 6 | 7 |

   Le stand est prêt en 7 séances, pour 8 au plus. Il reste 1 séance.

2. La tâche D finit à 4, et E commence à 5. D a donc 1 séance de réserve. Les autres tâches n'en ont pas.

3. C finit à 7, E à 8 et F à 9. Il faut 9 séances : la classe dépasse d'une séance.

4. Les élèves qui ont fini les textes à la séance 4 peuvent aider aux panneaux. On peut aussi répéter la présentation pendant que d'autres collent.

![Planning du stand : C de 2 à 5 et D de 2 à 4 se font en même temps ; E de 5 à 6, F de 6 à 7 ; la limite est à 8 séances](img/10-ex-planning.svg)

**Sur le schéma.**

- **Barres orange.** Les tâches critiques : tout retard sur elles retarde le stand.
- **Barre bleue.** La tâche D, suivie de sa réserve hachée.
- **Interprétation.** La limite est une séance après la fin. Un retard d'une séance passe, un retard de deux ne passe pas.

## Exercice 5 — Combien d'essais pour convaincre ?

**Difficulté : 4/5**

Le robot a réussi 19 prises sur 20. Un nouveau client demande un taux de réussite d'au moins 97 %.

1. Calculer le taux actuel. Le client accepte-t-il ?
2. On améliore les ventouses et on continue les essais. Les 10 essais suivants sont tous réussis. Calculer le nouveau taux.
3. On note $n$ le nombre d'essais réussis de suite après les 20 premiers. Écrire le taux en fonction de $n$.
4. Trouver le plus petit $n$ qui atteint 97 %.
5. Est-il juste de garder les 20 premiers essais dans le calcul ?

**Solution**

1. $19 \div 20 = 0{,}95$, soit 95 %. C'est moins que 97 % : le client n'accepte pas.

2. On a 29 réussites sur 30 : $29 \div 30 \approx 0{,}967$, soit 96,7 %. Ce n'est pas encore assez.

3. Le taux vaut $\dfrac{19 + n}{20 + n}$.

4. On cherche $19 + n \geq 0{,}97 \times (20 + n)$. On développe : $19 + n \geq 19{,}4 + 0{,}97\,n$. On regroupe : $0{,}03\,n \geq 0{,}4$, donc $n \geq 13{,}3$ environ. Le plus petit entier est **14**. On vérifie : $33 \div 34 \approx 0{,}971$, soit 97,1 %.

5. Non, si les ventouses ont changé : les 20 premiers essais parlent d'une autre machine. Le plus honnête est de refaire une série complète, et de garder l'ancienne dans le dossier.

## Exercice 6 — Peser une machine grâce à sa maquette

**Difficulté : 4/5**

Le châssis en acier de la cellule a un volume de 0,020 m³. La masse volumique de l'acier est de 7 850 kg/m³. On fabrique une maquette de ce châssis à l'échelle $1/10$, en plastique imprimé de masse volumique 1 250 kg/m³.

1. Calculer la masse du vrai châssis.
2. Calculer le volume de la maquette, en cm³.
3. Calculer la masse de la maquette en plastique, en grammes.
4. Un élève annonce : « la maquette pèse 10 fois moins que la machine ». Que lui répondre ?

**Solution**

1. $0{,}020 \times 7\,850 = 157$ kg.

2. Un mètre cube contient 1 000 000 cm³, donc le châssis occupe $0{,}020 \times 1\,000\,000 = 20\,000$ cm³. À l'échelle $1/10$, le volume est divisé par $10^3 = 1\,000$. La maquette occupe $20\,000 \div 1\,000 = 20$ cm³.

3. La masse volumique de 1 250 kg/m³ correspond à 1,25 g/cm³. La maquette pèse $20 \times 1{,}25 = 25$ g.

4. Même en acier, la maquette pèserait 1 000 fois moins, soit 157 g, car la masse suit le volume. En plastique, elle est encore plus légère.

**À retenir.** Une maquette ne permet donc pas de tester la masse ni la solidité. Elle sert à vérifier les formes et la place.

## Exercice 7 — Corriger la machine trop lente (exercice pivot : décision)

**Difficulté : 5/5**

**Rappel.** Une [mesure](../physique-chimie-3eme/10-mesures-incertitudes-ordres-grandeur.md) n'est jamais exacte. Un chronomètre tenu à la main donne une durée à 1 seconde près : 499 s peut être en réalité entre 498 et 500 s.

À la recette, la cellule fait 5,5 cartons par minute au lieu de 6. Il reste 300 € et 2 semaines. Deux corrections sont possibles :

- **Correction 1.** Raccourcir le trajet du robot. Gain : 1,0 s par carton. Coût : 250 €. Durée : 2 semaines.
- **Correction 2.** Régler la pompe des ventouses. Gain : 0,5 s par carton. Coût : 100 €. Durée : 1 semaine.

1. Calculer la durée d'un carton aujourd'hui, au dixième de seconde, puis la durée à ne pas dépasser.
2. Pour chaque correction, puis pour les deux ensemble, dire si la cadence, le budget et le délai sont respectés.
3. Après la correction choisie, on chronomètre cinq séries de 50 cartons : 492 s, 499 s, 495 s, 497 s et 492 s. Calculer la moyenne, puis la cadence moyenne.
4. Quelle durée ne faut-il pas dépasser pour une série ? Conclure, en tenant compte du chronomètre.

**Solution**

1. Une minute compte 60 s. Aujourd'hui : $60 \div 5{,}5 \approx 10{,}9$ s par carton. Pour 6 cartons par minute : $60 \div 6 = 10$ s au plus.

2. On compare les trois possibilités :

   | Choix | Durée par carton | Coût | Délai | Décision |
   |---|---|---|---|---|
   | Correction 1 | $10{,}9 - 1{,}0 = 9{,}9$ s | 250 € | 2 semaines | tout est respecté |
   | Correction 2 | $10{,}9 - 0{,}5 = 10{,}4$ s | 100 € | 1 semaine | trop lente |
   | Les deux | $10{,}9 - 1{,}5 = 9{,}4$ s | 350 € | 3 semaines | trop chère et trop longue |

   On choisit la correction 1.

3. La somme vaut $492 + 499 + 495 + 497 + 492 = 2\,475$ s. La moyenne vaut $2\,475 \div 5 = 495$ s. Pour un carton : $495 \div 50 = 9{,}9$ s. La cadence vaut $60 \div 9{,}9 \approx 6{,}06$ cartons par minute.

4. Pour 50 cartons à 10 s, il ne faut pas dépasser 500 s. La plus mauvaise série dure 499 s, soit 500 s au pire avec le chronomètre. Les cinq séries respectent donc l'exigence, mais sans réserve. On accepte la machine, et on prévoit une nouvelle mesure après un mois.

![Durée des cinq séries de 50 cartons : 492, 499, 495, 497 et 492 secondes, avec une barre d'une seconde de chaque côté ; toutes restent sous la limite de 500 secondes](img/10-ex-series.svg)

**Sur le graphe.**

- **Points bleus.** Les cinq durées mesurées.
- **Petites barres.** Le doute d'une seconde dû au chronomètre.
- **Trait rouge.** La limite de 500 secondes.
- **Interprétation.** La deuxième série touche la limite. La moyenne seule, 495 s, aurait caché ce point faible.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Quelle différence y a-t-il entre une maquette et un prototype ? Donnez un usage de chacun.
2. La tâche F attend D, qui finit au jour 6, et E, qui finit au jour 9. F dure 2 jours. Quand commence-t-elle et quand finit-elle ?
3. Une table mesure 1,2 m de long. Combien mesure-t-elle sur une maquette à l'échelle 1/20 ?
4. Un élève écrit : « Protocole : on allume la lampe et on regarde si elle dure longtemps. » Citez deux choses qui manquent.
5. Cette question vient du chapitre 4. Un sac doit porter au moins 8 kg. Il se déchire à 7,5 kg. Calculez la marge et concluez.

**Solution**

1. **La maquette montre la forme, le prototype fonctionne.** Avec une maquette, on vérifie la place. Avec un prototype, on mesure une performance. À revoir : [Maquette et prototype](#maquette-et-prototype).
2. **Du jour 9 au jour 11.** Elle attend la plus tardive des deux. À revoir : [La durée d'un projet](#la-duree-d-un-projet).
3. **6 cm.** 1,2 m font 120 cm, et 120 divisé par 20 donne 6. À revoir : [L'échelle d'une maquette](#l-echelle-d-une-maquette).
4. **La limite en heures et le nombre d'essais**, par exemple. Il manque aussi le matériel et ce que l'on note. À revoir : [Tester pour de vrai](#tester-pour-de-vrai-le-protocole).
5. **Il manque 0,5 kg, exigence ratée.** La limite est « au moins » : 7,5 moins 8 donne un nombre négatif. À revoir : [la marge d'une exigence](04-representation-fonctionnelle.md#la-marge-d-une-exigence).

## L'essentiel

- Un projet : besoin, recherche de solutions, prototype, essais, livraison. On revient en arrière si un essai rate.
- Une tâche commence quand **toutes** celles qu'elle attend sont finies.
- À l'échelle $e$ :
  - longueur : $\boldsymbol{L' = e \times L}$
  - aire : $\boldsymbol{A' = e^2 \times A}$
  - volume : $\boldsymbol{V' = e^3 \times V}$
- Un protocole fixe le matériel, les étapes, la mesure et la limite avant l'essai.
- Une seule exigence ratée suffit pour refuser l'objet.
- Image mentale : un projet est une recette de cuisine. On lit tout avant de commencer, on goûte en route, et on ne sert pas un plat raté.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver quand une tâche commence | la fin la plus tardive des tâches attendues | Les formules, exercice 4 |
| Trouver la durée du projet | la fin de la dernière tâche | Exemple travaillé |
| Savoir quelle tâche surveiller | celle qui n'a pas de réserve | Exercice 4 |
| Trouver une dimension de maquette | $L' = e \times L$, en centimètres | Les formules, exercice 2 |
| Réduire une aire ou un volume | $e^2$ pour l'aire, $e^3$ pour le volume | Les formules, exercice 6 |
| Écrire un protocole | exigence, matériel, étapes, mesure, limite | Exercice 3 |
| Calculer un taux de réussite | essais réussis ÷ essais faits | Les formules, exercice 5 |
| Passer d'une cadence à une durée | 60 ÷ cadence par minute, en secondes | Exercice 7 |
| Choisir une correction | tableau : performance, coût, délai | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : planification des tâches, revue de projet, prototype, protocole de test.
- [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : preuve « Effet de l'échelle sur l'aire et le volume ».
- [Éduscol STI, *Cahier des charges et contraintes*, fiche de connaissances du cycle 4](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/18030/18030-cahier-des-charges-contraintes.pdf) : exigences, délais et budget.

## Vidéos et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
