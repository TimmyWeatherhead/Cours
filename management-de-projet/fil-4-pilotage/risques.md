---
id: Timmy-MGT-PIL-RISQ-001
titre: Risques et incertitudes : payer l'imprévu avant qu'il n'arrive
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [transversal, risques, incertitude]
ordre: 3
resume: Un fournisseur peut faire faillite, la pluie peut arrêter un chantier. Le cours apprend à lister ces risques, à leur donner un prix, à choisir une réponse moins chère que le problème et à calculer la réserve d'argent qui donne de bonnes chances de tenir le budget.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [Estimation](estimation.md), [Valeur acquise](evm.md) · **Sert à** : [Portefeuille de projets](portefeuille.md), [PMBOK](../fil-1-predictif/pmbok.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (pilotage d'un projet industriel) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « risques »

**À la fin de ce cours, vous saurez :**

- donner un prix moyen à chaque risque et les classer (exercice 1) ;
- choisir une réponse en comparant son coût à ce qu'elle évite (exercices 2 et 3) ;
- dire si une étude préalable vaut son prix (exercice 4) ;
- repérer deux risques qui arrivent ensemble (exercice 5) ;
- fixer une réserve et réagir à un signal d'alerte (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Un budget qui ne prévoit que le beau temps

Vous partez une semaine à vélo avec 300 €, au centime près. Au troisième jour, un pneu éclate : 40 €. Ce n'était pas sûr, mais c'était prévisible. Vous auriez pu emporter une rustine, ou 40 € de plus.

Sur un projet, deux erreurs opposées reviennent :

- **aucune réserve** : le budget casse au premier ennui ;
- **un pourcentage au hasard**, « 5 % comme d'habitude » : personne ne sait ce qu'il couvre.

Gérer les risques, c'est remplacer ces deux erreurs par un calcul. On écrit ce qui peut arriver, on lui donne un prix, puis on agit ou on met de l'argent de côté.

::: facile
Un projet rencontre toujours des ennuis.
On peut en prévoir beaucoup.
On les écrit dans une liste.
Puis on prévoit une action, ou de l'argent.
:::

## Risque, problème, inconnu : trois mots, trois payeurs

- **Le risque** peut arriver, ou non. On le connaît, on l'a écrit, et on peut encore agir.
- **Le problème** est un risque qui est arrivé. Il faut payer et réparer.
- **L'inconnu** n'est dans aucune liste. Personne n'y avait pensé.

La différence compte, car l'argent ne vient pas de la même poche. Le chef de projet paie les problèmes de la liste avec sa réserve. Pour l'inconnu, il demande à la direction.

```mermaid
flowchart TB
    A["Écrire<br/>la liste des risques"] --> B["Chiffrer<br/>probabilité et coût"]
    B --> C["Répondre<br/>agir ou accepter"]
    C --> D["Surveiller<br/>chaque mois"]
    D --> E{"Le risque<br/>arrive ?"}
    E -->|non| D
    E -->|oui| F["Problème payé<br/>sur la réserve du projet"]
    G["Inconnu"] --> H["Réserve de<br/>la direction"]
```

> **À retenir** : un risque se traite avant, un problème se paie après.
>
> Agir avant coûte presque toujours moins cher.

::: facile
Un **risque** peut arriver plus tard.
On peut encore agir.
Un **problème** est déjà arrivé.
Il faut payer pour le réparer.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | La gestion des risques… | Quoi faire |
|---|---|---|
| Chantier, machine unique, contrat avec pénalités | **aide** : un seul ennui peut coûter cher | tenir le registre et une réserve calculée |
| Fournisseur unique ou matière au prix variable | **aide** : on voit le danger à l'avance | chercher une réponse avant de signer |
| Petit travail sans date ni pénalité | **gêne** : la liste coûte plus que les ennuis | garder une marge simple |
| Probabilités inventées pour remplir le tableau | **gêne** : le calcul donne une fausse assurance | utiliser trois niveaux seulement |
| Danger pour des personnes | **ne suffit pas** : on ne compare pas une blessure à un coût | appliquer les règles de sécurité, sans calcul de rentabilité |

::: facile
La méthode aide quand un ennui coûte cher.
Pour un petit travail, une marge simple suffit.
La sécurité des personnes passe avant l'argent.
:::

# Les règles et les indicateurs

## Règle 1 : écrire chaque risque avec sa cause et son responsable

Cette règle évite la liste rangée dans un classeur et jamais rouverte. Un **registre des risques** contient, pour chaque ligne :

- une phrase « si…, alors… » : « si le fournisseur de charpente fait faillite, alors le montage s'arrête deux mois » ;
- une probabilité $P$ et un coût $I$, appelé **impact** ;
- la réponse choisie, et le nom d'une personne qui s'en occupe.

On manque souvent de mesures pour la probabilité. On choisit donc parmi trois niveaux : faible (10 %), moyenne (30 %), forte (50 %). L'ordre des risques compte plus que la précision.

![Grille probabilité et impact : le fournisseur unique est seul en rouge à 45 k€ ; autorisation, sol, météo et équipe sont en orange, acier, pont roulant et réseaux en vert](img/risques-grille.svg)

**Sur le schéma.**

- **De gauche à droite.** L'impact augmente. **De bas en haut**, la probabilité.
- **En haut à droite.** Les risques probables et chers : on y répond toujours.
- **Interprétation.** Le sol (en bas à droite) et la météo (en haut à gauche) ont presque le même coût moyen. Pourtant, ils ne se traitent pas pareil : le premier est rare et ruineux, la seconde est fréquente et supportable.

## Règle 2 : donner un prix moyen à chaque risque

Cette règle évite de traiter d'abord le risque qui fait le plus peur. La **valeur monétaire espérée** d'un risque, ou EMV (*expected monetary value*), est :

$$\text{EMV} = P \times I$$

C'est son coût moyen, si l'on recommençait le projet un grand nombre de fois. Pour tout le registre, on additionne :

$$E = \sum_i P_i \times I_i$$

Cette somme reste juste même si les risques sont liés entre eux, à condition que chaque impact $I_i$ ne change pas.

![Coût moyen des huit risques du chantier : 45, 18, 15, 10, 12, 9, 4 et 6 k€, pour un total de 119 k€](img/risques-emv.svg)

**Ce que cela représente.**

- **Données.** Le fournisseur unique : $P = 0{,}5$ et $I = 90$ k€. Avec les sept autres risques, les coûts moyens vont de 4 à 45 k€.
- **Résultat.** $\text{EMV} = 0{,}5 \times 90 = 45$ k€, et $E = 119$ k€ pour les huit.
- **Interprétation.** Un seul risque pèse 38 % du total. C'est par lui que l'on commence.

::: demonstration Le coût moyen de deux risques, liés ou non

**Données.** Deux risques de probabilités $P_1$ et $P_2$, d'impacts $I_1$ et $I_2$. On note $q$ la probabilité qu'ils arrivent tous les deux.

**On cherche.** Le coût moyen total $E$.

**Raisonnement.** Raisonnement par disjonction de cas : on sépare ce qui peut arriver, puis on additionne coût × probabilité.

- Les deux arrivent : probabilité $q$, coût $I_1 + I_2$.
- Le premier seul : probabilité $P_1 - q$, coût $I_1$.
- Le second seul : probabilité $P_2 - q$, coût $I_2$.
- Aucun : coût nul.

:::: calcul Simplifier le coût moyen

- [3] On additionne les trois cas qui coûtent :

  $$E = q\,(I_1 + I_2) + (P_1 - q)\,I_1 + (P_2 - q)\,I_2$$

- [4] On développe :

  $$E = q\,I_1 + q\,I_2 + P_1 I_1 - q\,I_1 + P_2 I_2 - q\,I_2$$

- [1] Tous les termes en $q$ s'annulent :

  $$E = P_1 I_1 + P_2 I_2$$

::::

**Conclusion.** Le coût moyen total est la somme des deux EMV, en euros. La probabilité $q$ a disparu : le lien entre les risques ne change pas la moyenne. Il change les chances d'un très gros total.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « Espérance »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Règle 3 : choisir une réponse moins chère que ce qu'elle évite

Cette règle évite deux réflexes : tout assurer, ou ne rien faire. Il y a quatre réponses possibles :

| Réponse | Idée | Exemple du chantier |
|---|---|---|
| **Éviter** | supprimer la cause | étude du sol et fondation adaptée, 8 k€ |
| **Réduire** | baisser la probabilité ou l'impact | bâches contre la pluie, 3 k€ |
| **Transférer** | faire payer un autre, contre un prix connu | garantie sur le fournisseur, 12 k€ |
| **Accepter** | ne rien faire, et garder une réserve | hausse du prix de l'acier |

Pour comparer, on calcule le coût moyen de chaque choix. Il contient le prix de la réponse $C$, payé à coup sûr, et le coût moyen de ce qui reste :

$$K = C + P' \times I'$$

$P'$ et $I'$ sont la probabilité et l'impact **après** la réponse.

![Arbre de décision du fournisseur unique : rester seul coûte 45 k€ en moyenne, prendre la garantie coûte 16 k€](img/risques-arbre.svg)

**Ce que cela représente.**

- **Données.** La garantie coûte 12 k€. Si le fournisseur fait défaut, il reste une franchise de 8 k€ à payer.
- **Résultat.** $K = 12 + 0{,}5 \times 8 = 16$ k€, contre 45 k€ sans garantie.
- **Interprétation.** La garantie fait gagner 29 k€ en moyenne. Surtout, le pire cas passe de 90 à 20 k€.

Une réponse un peu plus chère que l'EMV peut rester un bon choix, quand elle évite un coût que l'entreprise ne pourrait pas payer. C'est la raison d'être des assurances.

## Règle 4 : chercher les risques qui arrivent ensemble

Cette règle évite la mauvaise surprise d'un mois où tout tombe en même temps. Deux risques sont **liés** quand ils ont une cause commune, ou quand l'un rend l'autre plus probable.

Sur le chantier, si l'autorisation arrive avec deux mois de retard, le béton se coule en hiver. La pluie devient plus probable. La probabilité des deux ensemble utilise la probabilité de $B$ **sachant que** $A$ est arrivé, notée $P_A(B)$ :

$$P(A \cap B) = P(A) \times P_A(B)$$

![Autorisation et météo : 21 % de chances d'arriver ensemble au lieu de 15 %, et un coût de 97 k€ au lieu de 72](img/risques-correlation.svg)

**Ce que cela représente.**

- **Données.** $P(A) = 0{,}3$ pour l'autorisation. La météo a une probabilité de 0,5, qui monte à 0,7 si l'autorisation est en retard.
- **Résultat.** $P(A \cap B) = 0{,}3 \times 0{,}7 = 0{,}21$, contre 0,15 si les risques étaient indépendants.
- **Interprétation.** Les deux ennuis ensemble coûtent aussi plus que leur somme. Il faut réorganiser tout le planning : 25 k€ de plus.

Pour trouver les liens, on demande pour chaque paire de gros risques : « même fournisseur, même saison, même équipe ? »

## Règle 5 : séparer deux réserves, et dire leurs chances de suffire

Cette règle évite de confondre l'argent du projet et celui de la direction. Le budget se construit par étages, comme dans le cours [PMBOK](../fil-1-predictif/pmbok.md) :

$$\text{ligne de base} = \text{coût prévu} + \text{réserve pour imprévus}$$

$$\text{budget total} = \text{ligne de base} + \text{réserve de gestion}$$

- **La réserve pour imprévus** paie les risques de la liste. Le chef de projet la dépense lui-même.
- **La réserve de gestion** est pour l'inconnu. Seule la direction l'ouvre.

![Budget par étages : 1 225 k€ de coût prévu, 55 k€ de réserve pour imprévus, 65 k€ de réserve de gestion, soit 1 345 k€](img/risques-cascade.svg)

**Sur le graphe.**

- **Barre orange.** 55 k€ : la somme des EMV qui restent après les réponses, arrondie.
- **Barre violette.** 65 k€, choisis par la direction : environ 5 % de la ligne de base.
- **Interprétation.** Un ennui de la liste payé avec la réserve orange ne change pas la ligne de base. Le projet n'est pas en dépassement.

La somme des EMV est une moyenne. Elle ne suffit donc qu'environ **une fois sur deux**. Pour connaître les chances d'une réserve, on examine toutes les combinaisons de risques : c'est le programme de l'exemple.

## Règle 6 : surveiller un signal, pas une inquiétude

Cette règle évite d'apprendre le problème quand il est là. Chaque risque accepté reçoit un **déclencheur** : un signal que l'on peut mesurer, avec une date et une action décidée d'avance.

![Revue du mois 7 : le risque sur l'acier passe de 9 à 15 k€ ; son déclencheur est un indice à +10 % ; l'autorisation et la météo ont aussi le leur](img/risques-trigger.svg)

**Sur le schéma.**

- **À gauche.** La probabilité de la hausse de l'acier passe de 0,3 à 0,5 : son coût moyen monte à 15 k€.
- **En violet.** Le signal : l'indice du prix de l'acier. L'action : commander tout de suite.
- **Interprétation.** Regarder un indice prend cinq minutes par mois. La décision est déjà prise : personne ne perd deux semaines à en discuter.

Une fois par mois, l'équipe relit le registre. Elle ferme les risques passés, ajoute les nouveaux, et refait la somme des EMV.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple du chantier |
|---|---|---|
| Risque | ennui possible, connu et écrit | fournisseur unique |
| Registre | liste vivante des risques, avec un responsable par ligne | 8 lignes au départ |
| $P$, $I$ | probabilité, impact (coût si le risque arrive) | 0,5 et 90 k€ |
| EMV | coût moyen d'un risque : $P \times I$ | 45 k€ |
| $E$ | somme des EMV du registre | 119 k€ |
| $C$, $K$ | prix d'une réponse, coût moyen total de ce choix | 12 et 16 k€ |
| $P_A(B)$ | probabilité de $B$ quand $A$ est arrivé | 0,7 |
| Franchise | part qui reste à payer malgré une garantie | 8 k€ |
| Risque résiduel | ce qui reste après la réponse | 4 k€ pour le fournisseur |
| Réserve pour imprévus | argent du projet pour les risques de la liste | 55 k€ |
| Réserve de gestion | argent de la direction pour l'inconnu | 65 k€ |
| Déclencheur | signal mesurable qui lance une action | indice de l'acier à +10 % |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Estimation<br/>les petits écarts"] --> R["Risques<br/>les gros ennuis"]
    V["Valeur acquise<br/>le suivi des coûts"] --> R
    R --> P["Portefeuille<br/>partager les réserves"]
    R --> B["PMBOK<br/>domaine risques"]
```

Les deux cours précédents préparent celui-ci :

- **[Estimation](estimation.md).** Sa réserve couvre les petits écarts de chaque lot. Le registre ajoute les ennuis qui arrivent ou n'arrivent pas.
- **[Valeur acquise](evm.md).** Si l'indice de coût baisse alors que la réserve est intacte, le problème n'est pas dans la liste : il faut chercher ailleurs.

Puis les risques remontent d'un étage. Dans le [portefeuille](portefeuille.md), plusieurs projets partagent leurs réserves : ils ont rarement tous des ennuis la même année.

# Exemple travaillé

Une entreprise agrandit son entrepôt : 10 mois de chantier, 1 200 k€ de travaux.

**Étape 1, lister et chiffrer.** Le chef de projet réunit les travaux, les achats et les futurs utilisateurs. Ils trouvent huit risques :

| N° | Risque | $P$ | $I$ (k€) | EMV (k€) |
|---|---|---|---|---|
| R1 | Fournisseur unique de charpente défaillant | 0,5 | 90 | 45 |
| R2 | Autorisation en retard de deux mois | 0,3 | 60 | 18 |
| R3 | Sol trop mou, découvert en creusant | 0,1 | 150 | 15 |
| R4 | Pluie pendant le coulage du béton | 0,5 | 20 | 10 |
| R5 | Départ du chef de chantier | 0,3 | 40 | 12 |
| R6 | Hausse du prix de l'acier | 0,3 | 30 | 9 |
| R7 | Pont roulant livré en retard | 0,1 | 40 | 4 |
| R8 | Erreur dans les réseaux électriques | 0,3 | 20 | 6 |

Le total vaut 119 k€.

**Étape 2, répondre.** On traite les plus gros, et ceux qui ont une réponse bon marché :

| Risque | Réponse | Prix (k€) | Après la réponse | EMV restante (k€) |
|---|---|---|---|---|
| R1 | transférer : garantie | 12 | $0{,}5 \times 8$ | 4 |
| R3 | éviter : étude et fondation adaptée | 8 | supprimé | 0 |
| R4 | réduire l'impact : bâches | 3 | $0{,}5 \times 12$ | 6 |
| R5 | réduire la probabilité : former un remplaçant | 2 | $0{,}15 \times 40$ | 6 |
| R2, R6, R7, R8 | accepter et surveiller | 0 | inchangé | 37 |

Les réponses coûtent 25 k€. Le total des EMV passe de 119 à 53 k€ : on a payé 25 pour en éviter 66.

**Étape 3, fixer les réserves.** On arrondit 53 à 55 k€. La ligne de base vaut $1\,200 + 25 + 55 = 1\,280$ k€. La direction ajoute 65 k€, pour un budget total de 1 345 k€.

**Étape 4, calculer les chances.** Après les réponses, il reste sept risques. Chacun arrive ou n'arrive pas : il y a $2^7 = 128$ combinaisons. Le programme les examine toutes, en supposant les risques indépendants. Changez la liste pour votre projet :

```python run
from itertools import product

# (probabilité, impact en k€) après les réponses
risks = [(0.5, 8), (0.3, 60), (0.5, 12), (0.15, 40),
         (0.3, 30), (0.1, 40), (0.3, 20)]


def chances(reserve):
    """Probabilité que le coût des risques reste dans la réserve."""
    total = 0
    for arrived in product([False, True], repeat=len(risks)):
        weight, cost = 1, 0
        for (p, impact), yes in zip(risks, arrived):
            weight *= p if yes else 1 - p
            cost += impact if yes else 0
        if cost <= reserve:
            total += weight
    return total


print(f"coût moyen : {sum(p * i for p, i in risks):.0f} k€")
for reserve in (55, 100, 120):
    print(f"réserve {reserve} k€ : {100 * chances(reserve):.0f} %")
```

Avec 55 k€, le chef de projet ne demandera rien à la direction dans 56 cas sur 100. Avec les deux réserves, 120 k€, les chances montent à 95 %.

**Étape 5, suivre.** Voici ce qui s'est passé :

![Frise du chantier : sol traité au mois 2, garantie au mois 3, nouveau risque au mois 4, pluie au mois 5 pour 12 k€, autorisation obtenue au mois 6, acier plus cher au mois 9 pour 18 k€](img/risques-frise.svg)

**Sur le schéma.**

- **Mois 4.** Un risque nouveau apparaît : il manque des transporteurs. Le registre s'ouvre donc aussi en cours de route.
- **Mois 5 et 9.** Deux risques arrivent et coûtent 12 et 18 k€.
- **Interprétation.** La réserve a payé 30 k€ sur 55. Les 25 k€ restants sont rendus : une réserve n'est pas un budget à finir.

![Le registre mois par mois : les risques ouverts passent de 8 à 0, et la somme des EMV de 119 à 0 k€, avec deux remontées aux mois 4 et 7](img/risques-suivi-10mois.svg)

**Sur le graphe.**

- **Ligne orange.** La somme des EMV des risques encore ouverts.
- **Deux remontées.** Le nouveau risque du mois 4 (+9 k€) et l'acier au mois 7 (+6 k€).
- **Interprétation.** La ligne doit descendre. Si elle monte, la raison est écrite dans le registre.

# Pièges classiques

> **Piège classique** : oublier ce que le retard entraîne.
>
> **Copie fautive.** « Si la pièce casse, elle coûte 12 k€. Avec une probabilité de 0,2, l'EMV vaut 2,4 k€. »
>
> **Diagnostic.** La pièce met 10 jours à arriver, et chaque jour d'arrêt coûte 2,5 k€. Le vrai impact vaut 37 k€, et l'EMV 7,4.
>
> **Correction.** Pour chaque risque, on demande : « et ensuite ? » L'exercice 3 fait le calcul.

> **Piège n°2** : croire que la somme des EMV protège le projet.
>
> **Copie fautive.** « La réserve couvre tous les risques : elle vaut exactement leur somme. »
>
> **Diagnostic.** 55 k€ ne suffisent que 56 fois sur 100. Le seul retard d'autorisation coûte 60 k€.
>
> **Correction.** On annonce la réserve avec ses chances de suffire, et on choisit le niveau avec la direction.

> **Piège n°3** : dépenser la réserve parce qu'elle est là.
>
> **Copie fautive.** « Il reste 25 k€ de réserve, on en profite pour refaire les bureaux. »
>
> **Diagnostic.** Les bureaux ne sont pas un risque de la liste. Si l'acier monte le mois suivant, l'argent manquera.
>
> **Correction.** Chaque dépense de la réserve cite une ligne du registre.

> **Piège n°4** : écrire une crainte au lieu d'un risque.
>
> **Copie fautive.** « Risque n° 3 : problèmes de qualité. »
>
> **Diagnostic.** On ne peut ni chiffrer, ni surveiller, ni confier cette ligne à quelqu'un.
>
> **Correction.** « Si le fournisseur change d'acier sans prévenir, alors les soudures fissurent et 40 pièces sont à refaire. »

> **Piège n°5** : payer une réponse plus chère que le risque.
>
> **Copie fautive.** « Le pont roulant peut arriver en retard : on en loue un autre pour 15 k€. »
>
> **Diagnostic.** L'EMV vaut 4 k€ et le pire cas 40 k€, que les réserves peuvent payer. La location coûte presque quatre fois le risque.
>
> **Correction.** On accepte, et on surveille la date de livraison.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Classer quatre risques

**Difficulté : 1/5**

Pour les travaux de voirie, l'équipe a trouvé quatre risques :

| Risque | $P$ | $I$ (k€) |
|---|---|---|
| A, déviation non prévue | 0,3 | 40 |
| B, refus du gestionnaire de réseau | 0,2 | 60 |
| C, pluie sur la couche de base | 0,5 | 10 |
| D, plan des réseaux faux | 0,1 | 80 |

1. Calculer l'EMV de chaque risque et les classer.
2. Calculer la somme des EMV.
3. L'entreprise prépare une réponse à partir de 10 k€ d'EMV. Pour quels risques ?
4. Le risque D est sous ce seuil. Faut-il l'oublier ?

**Solution**

1. A : 12 k€, B : 12 k€, D : 8 k€, C : 5 k€.

2. $E = 12 + 12 + 5 + 8 = 37$ k€.

3. A et B.

4. Non. S'il arrive, il coûte 80 k€, plus de deux fois la somme des EMV. On le surveille, et on cherche une vérification bon marché : un sondage avant de creuser.

![Exercice 1 : les quatre risques triés, A et B à 12 k€ au-dessus du seuil de 10 k€, D à 8 k€ et C à 5 k€ en dessous](img/risques-ex1-graphe.svg)

**Sur le graphe.**

- **Barres orange.** Les deux risques qui dépassent le seuil portent 65 % du total.
- **Interprétation.** Le seuil sert à choisir par quoi commencer. Il ne dit pas que les autres risques sont sans danger.

## Exercice 2 — Accepter, transférer ou réduire

**Difficulté : 2/5**

Un retard de livraison a une probabilité de 0,25 et déclencherait 200 k€ de pénalités. Trois choix :

- **(a)** accepter ;
- **(b)** s'assurer : prime de 20 k€, franchise de 40 k€ ;
- **(c)** réserver un second fournisseur : 25 k€, et la probabilité tombe à 0,05.

1. Calculer le coût moyen de chaque choix.
2. Calculer le pire cas de chaque choix.
3. Que choisir ? Que reste-t-il dans le registre ?

**Solution**

| Choix | Coût moyen (k€) | Pire cas (k€) |
|---|---|---|
| (a) | $0{,}25 \times 200 = 50$ | 200 |
| (b) | $20 + 0{,}25 \times 40 = 30$ | $20 + 40 = 60$ |
| (c) | $25 + 0{,}05 \times 200 = 35$ | $25 + 200 = 225$ |

On choisit **(b)** : le coût moyen le plus bas et le pire cas le moins grave. Il reste dans le registre une franchise de 40 k€, avec une probabilité de 0,25, donc une EMV de 10 k€.

![Exercice 2 : coût moyen de 50 k€ si l'on accepte, 35 k€ si l'on réduit, 30 k€ si l'on transfère](img/risques-ex2-graphe.svg)

**Sur le graphe.**

- **Barre orange.** Accepter coûte 0 k€ trois fois sur quatre, et 200 k€ une fois sur quatre. Sa moyenne est 50.
- **Interprétation.** (b) et (c) sont proches en moyenne. C'est le pire cas qui fait la différence.

## Exercice 3 — Le vrai coût d'une panne

**Difficulté : 3/5**

Une machine a 20 % de chances de casser une pièce pendant le projet. La pièce coûte 12 k€ et met 10 jours à arriver. Chaque jour d'arrêt coûte 1 k€ d'équipe en attente et 1,5 k€ de pénalité.

1. Calculer l'EMV si l'on ne compte que la pièce.
2. Calculer le vrai impact, puis la vraie EMV.
3. Garder une pièce en stock coûte 3 k€ et réduit l'arrêt à 2 jours. On remplace ensuite la pièce du stock, au même prix. Calculer le coût moyen de ce choix.
4. Comparer la décision prise avec la question 1 et avec la question 2.

**Solution**

1. $0{,}2 \times 12 = 2{,}4$ k€.

2. $I = 12 + 10 \times (1 + 1{,}5) = 37$ k€, donc $\text{EMV} = 0{,}2 \times 37 = 7{,}4$ k€.

3. Après la réponse, $I' = 12 + 2 \times 2{,}5 = 17$ k€ :

$$K = 3 + 0{,}2 \times 17 = 6{,}4 \text{ k€}$$

4. Avec 2,4 k€, la pièce en stock paraît trop chère : on refuse. Avec 7,4 k€, elle fait gagner 1 k€ : on accepte. Oublier le retard conduit à la mauvaise décision.

![Exercice 3 : 2,4 k€ sans compter le retard, 7,4 k€ avec le retard, 6,4 k€ avec la pièce en stock](img/risques-retard.svg)

**Sur le graphe.**

- **Barre grise.** Le calcul incomplet : le plus bas, et le seul faux.
- **Interprétation.** Dans l'industrie, le temps d'arrêt coûte souvent plus cher que la pièce. Ici, il représente 25 k€ sur 37.

## Exercice 4 — Payer pour savoir

**Difficulté : 3/5**

Avant de construire un hall, on ne sait pas si le sol est assez dur. La probabilité d'un sol mauvais est de 0,2. Deux choix :

- **Creuser tout de suite.** Si le sol est mauvais, il faut renforcer en urgence : 120 k€.
- **Payer une étude à 6 k€.** Elle donne la réponse avec certitude. Si le sol est mauvais, on change la fondation dès le départ : 30 k€.

1. Dessiner l'arbre de décision.
2. Calculer le coût moyen de chaque choix.
3. Jusqu'à quel prix l'étude reste-t-elle intéressante ?
4. Pour quelle probabilité de sol mauvais les deux choix se valent-ils ?

**Solution**

1. Un carré pour la décision, un rond pour le hasard, et le coût complet au bout de chaque branche : voir le schéma.

2. Creuser : $0{,}2 \times 120 = 24$ k€. Étudier : $6 + 0{,}2 \times 30 = 12$ k€.

3. On cherche le prix $x$ tel que $x + 6 = 24$ : l'étude est intéressante jusqu'à 18 k€.

4. On cherche $p$ tel que $120\,p = 6 + 30\,p$, donc $90\,p = 6$ et $p \approx 0{,}067$. Au-dessous de 7 % environ, l'étude coûte plus qu'elle ne rapporte en moyenne.

![Exercice 4 : arbre de décision, creuser sans savoir coûte 24 k€ en moyenne, payer l'étude coûte 12 k€](img/risques-etude-sol.svg)

**Sur le schéma.**

- **Branche orange.** Rien à payer quatre fois sur cinq, mais 120 k€ sinon.
- **Branche verte.** Toujours au moins 6 k€, jamais plus de 36.
- **Interprétation.** L'étude ne change pas le sol. Elle change le moment où on l'apprend : avant de creuser, la solution coûte quatre fois moins cher.

## Exercice 5 — Deux ennuis qui vont ensemble

**Difficulté : 4/5**

On reprend le chantier après les réponses, avec deux de ses risques :

- **A**, l'autorisation en retard : probabilité 0,3, impact 60 k€ ;
- **B**, la pluie sur le béton : probabilité 0,5, impact 12 k€.

Si A arrive, la probabilité de B monte à 0,7. Si les deux arrivent, il faut 25 k€ de plus pour refaire le planning.

1. Calculer la probabilité que A et B arrivent ensemble, puis le coût dans ce cas.
2. La probabilité globale de B reste 0,5. Calculer la probabilité de B quand A n'arrive pas.
3. De combien la somme des EMV augmente-t-elle à cause du lien ?
4. Combien coûterait au plus une action qui supprime les 25 k€ ?

**Solution**

1. $P(A \cap B) = 0{,}3 \times 0{,}7 = 0{,}21$. Le coût vaut $60 + 12 + 25 = 97$ k€.

2. B arrive sans A avec la probabilité $0{,}5 - 0{,}21 = 0{,}29$. A n'arrive pas avec la probabilité 0,7 :

$$P_{\bar{A}}(B) = \frac{0{,}29}{0{,}7} \approx 0{,}41$$

3. La règle 2 dit que le lien seul ne change pas la moyenne. Il ne reste que le coût ajouté : $0{,}21 \times 25 = 5{,}25$ k€. La somme passe de 53 à 58,25 k€.

4. En moyenne, 5,25 k€. L'exercice 6 montre qu'un peu plus peut se justifier.

![Exercice 5 : avec le lien, les deux ennuis arrivent ensemble 21 fois sur 100 au lieu de 15, et coûtent 97 k€ au lieu de 72](img/risques-correlation.svg)

**Sur le graphe.**

- **À gauche.** Les deux ennuis arrivent ensemble plus souvent.
- **À droite.** Et ils coûtent plus cher ensemble que séparés.
- **Interprétation.** La moyenne bouge peu : 5 k€. Le danger est ailleurs : une facture de 97 k€ dépasse toute la réserve du projet.

## Exercice 6 — Défendre la réserve

**Difficulté : 4/5**

Le chantier a 55 k€ de réserve pour imprévus et 65 k€ de réserve de gestion. La direction veut prendre 20 k€ sur la seconde pour un autre projet.

Le chef de projet propose autre chose : ouvrir l'entrepôt **en deux fois** si l'autorisation tarde. Cela coûte 6 k€, pris sur les réserves, et supprime les 25 k€ de l'exercice 5.

Le programme de l'exemple, complété avec le lien entre A et B, donne les chances de suffire :

| Choix | Argent disponible (k€) | Chances de suffire |
|---|---|---|
| 1. Ne rien changer | 120 | 87 % |
| 2. Prendre 20 k€ | 100 | 80 % |
| 3. Ouvrir en deux fois | 114 | 93 % |
| 4. Prendre 20 k€ et ouvrir en deux fois | 94 | 84 % |

1. Combien de points de chances les 20 k€ rapportent-ils au chantier ?
2. Et les 6 k€ de l'ouverture en deux fois ?
3. Comparer ce que rapporte chaque millier d'euros.
4. Que proposer à la direction ? Donner une condition.

**Solution**

1. $87 - 80 = 7$ points.

2. $93 - 87 = 6$ points.

3. La réserve rapporte $7/20 = 0{,}35$ point par millier d'euros, l'action $6/6 = 1$ point : trois fois plus.

4. **Le choix 3.** Si l'autre projet a vraiment besoin des 20 k€, on propose le choix 4 : il reste presque aussi sûr qu'aujourd'hui, 84 contre 87 %. Condition : la direction accepte par écrit l'ouverture en deux fois.

![Chances de suffire selon la réserve : 56 % avec 55 k€, 95 % avec 120 k€ si les risques sont indépendants, 87 % s'ils sont liés](img/risques-chances.svg)

**Sur le graphe.**

- **Escalier bleu.** Les risques sont indépendants. **Escalier orange** : l'autorisation et la météo sont liées.
- **Entre 80 et 140 k€.** Les deux courbes s'écartent : le lien ne se voit que pour les gros totaux.
- **Interprétation.** À droite, la courbe devient presque plate. Chaque euro de réserve protège de moins en moins : il vaut mieux agir sur les causes.

## Exercice 7 — Que vaut un signal d'alerte ? (exercice pivot : probabilités conditionnelles)

**Difficulté : 5/5**

Un fournisseur a 10 % de chances de faire défaut pendant le projet. Cela coûterait 90 k€. Un signal existe : il paie ses propres factures en retard. L'historique dit que 80 % des fournisseurs qui font défaut ont montré ce signal avant, mais aussi 15 % de ceux qui ont tenu.

On peut engager un second fournisseur : 10 k€, et un défaut ne coûte plus que 20 k€. On note $D$ « il fait défaut » et $S$ « le signal apparaît ».

1. Sans regarder le signal, comparer le coût moyen de « ne rien faire » et de « engager le second fournisseur ».
2. Calculer $P(S)$, puis $P_S(D)$.
3. Le signal apparaît : que faire ?
4. Calculer $P_{\bar{S}}(D)$. Le signal n'apparaît pas : que faire ?
5. Calculer le coût moyen de la stratégie « attendre le signal pour agir ». Conclure.

**Rappel.** [Probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : on additionne les chemins de l'arbre qui mènent à $S$, puis on remonte à la cause :

$$P_S(D) = \frac{P(D) \times P_D(S)}{P(S)}$$

**Solution**

1. Ne rien faire : $0{,}1 \times 90 = 9$ k€. Engager : $10 + 0{,}1 \times 20 = 12$ k€. Sans information, on ne fait rien.

2. Le signal apparaît par deux chemins :

$$P(S) = 0{,}1 \times 0{,}8 + 0{,}9 \times 0{,}15 = 0{,}215$$

   Donc $P_S(D) = 0{,}08/0{,}215 \approx 0{,}37$.

3. Ne rien faire coûterait $0{,}372 \times 90 \approx 33{,}5$ k€ en moyenne. Engager coûte $10 + 0{,}372 \times 20 \approx 17{,}4$ k€. **On engage.**

4. $P_{\bar{S}}(D) = 0{,}02/0{,}785 \approx 0{,}025$. Ne rien faire coûte 2,3 k€ en moyenne : **on attend.**

5. On additionne les cas qui coûtent :

| Cas | Probabilité | Coût (k€) | Produit (k€) |
|---|---|---|---|
| Signal : on engage | 0,215 | 10 | 2,15 |
| Signal, puis défaut | 0,08 | 20 | 1,60 |
| Pas de signal, mais défaut | 0,02 | 90 | 1,80 |

   Le total vaut 5,55 k€, contre 9 k€ pour « ne rien faire » et 12 k€ pour « agir tout de suite ».

**Décision.** On attend le signal. Il faut donc le regarder chaque mois, et avoir le contrat du second fournisseur déjà prêt. Sinon, on agit trop tard.

Ce programme refait la comparaison. Changez la qualité du signal pour voir quand il cesse d'être utile :

```python run
DEFAULT, SEEN, FALSE_ALARM = 0.10, 0.80, 0.15
LOSS, ACTION, LOSS_AFTER = 90, 10, 20            # k€


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


signal = DEFAULT * SEEN + (1 - DEFAULT) * FALSE_ALARM
after = DEFAULT * SEEN / signal
waiting = (signal * ACTION + DEFAULT * SEEN * LOSS_AFTER
           + DEFAULT * (1 - SEEN) * LOSS)
print(f"P(signal) = {fr(signal, 3)}")
print(f"P(défaut sachant signal) = {fr(after)}")
print(f"ne rien faire : {fr(DEFAULT * LOSS)} k€")
print(f"agir tout de suite : {fr(ACTION + DEFAULT * LOSS_AFTER)} k€")
print(f"attendre le signal : {fr(waiting)} k€")
```

![Exercice 7 : sur 1 000 fournisseurs, 215 montrent le signal dont 80 feront défaut, soit 37 % ; sans le signal, 20 sur 785, soit 2,5 %](img/risques-signal.svg)

**Sur le schéma.**

- **Cases orange.** Les 215 fournisseurs qui montrent le signal. La plupart tiendront.
- **Cases grises.** Sans le signal, presque tous tiendront.
- **Interprétation.** Un signal n'est pas une preuve : il se trompe ici deux fois sur trois. Il est utile quand même, car il fait passer le risque de 10 à 37 %, et cela change la décision.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un risque a une probabilité de 0,2 et coûterait 150 k€. Quelle est son EMV ?
2. Une assurance coûte 15 k€ et couvre tout le risque de la question 1. Est-elle intéressante en moyenne ?
3. La réserve vaut exactement la somme des EMV. Est-on presque sûr qu'elle suffira ? Justifiez par une phrase.
4. Qui décide d'utiliser la réserve pour imprévus ? Et la réserve de gestion ?
5. « Risque : problèmes avec le fournisseur. » Que manque-t-il à cette ligne ? Citez deux éléments.

**Solution**

1. **30 k€.** $0{,}2 \times 150 = 30$. À revoir : [Règle 2](#regle-2-donner-un-prix-moyen-a-chaque-risque).
2. **Oui.** Elle coûte 15 k€ et évite 30 k€ en moyenne. À revoir : [Règle 3](#regle-3-choisir-une-reponse-moins-chere-que-ce-qu-elle-evite).
3. **Non : c'est une moyenne**, elle ne suffit qu'environ une fois sur deux. À revoir : [Règle 5](#regle-5-separer-deux-reserves-et-dire-leurs-chances-de-suffire).
4. **Le chef de projet pour la première, la direction pour la seconde.** À revoir : [Règle 5](#regle-5-separer-deux-reserves-et-dire-leurs-chances-de-suffire).
5. **Par exemple la cause et la conséquence** (« si…, alors… »), la probabilité, l'impact ou le responsable. À revoir : [Règle 1](#regle-1-ecrire-chaque-risque-avec-sa-cause-et-son-responsable).

## L'essentiel

- Un risque s'écrit avec une cause, une conséquence et un responsable. Son coût moyen est :
  - $\boldsymbol{\text{EMV} = P \times I}$
- Quatre réponses : éviter, réduire, transférer, accepter. On compare leurs coûts moyens, puis leurs pires cas :
  - $\boldsymbol{K = C + P' \times I'}$
- Deux risques peuvent arriver ensemble plus souvent qu'on ne le croit :
  - $\boldsymbol{P(A \cap B) = P(A) \times P_A(B)}$
- La réserve pour imprévus appartient au projet, la réserve de gestion à la direction.
- La somme des EMV est une moyenne : on annonce toujours ses chances de suffire.
- Un bon déclencheur est un signal mesurable, avec une action déjà décidée.
- Image mentale : en randonnée, on regarde le ciel (le signal), on porte un imperméable (la réponse) et on garde un billet au fond du sac (la réserve).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Bien écrire un risque | « si [cause], alors [conséquence] », probabilité, impact, responsable | Règle 1 |
| Classer les risques | probabilité × impact, du plus grand au plus petit | Règle 2 |
| Calculer l'impact complet | réparation + jours de retard × coût d'un jour | Exercice 3 |
| Comparer des réponses | prix de la réponse + probabilité × impact qui restent ; puis le pire cas | Règle 3 |
| Savoir si une étude vaut son prix | arbre de décision, coût complet au bout de chaque branche | Exercice 4 |
| Trouver les risques liés | même fournisseur, même saison, même équipe ? | Règle 4 |
| Calculer la réserve pour imprévus | somme des EMV après les réponses | Règle 5 |
| Calculer ses chances de suffire | examiner toutes les combinaisons, additionner celles qui tiennent | Exemple, étape 4 |
| Surveiller un risque accepté | signal mesurable + date + action décidée d'avance | Règle 6 |
| Juger un signal d'alerte | part des vrais défauts parmi tous les signaux | Exercice 7 |

# Ressources et liens

## Sources du cours

- [GAO, *Cost Estimating and Assessment Guide*, GAO-20-195G, 2020 (PDF en anglais)](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf) : réserves, risques liés et niveaux de confiance (chapitre 12). Ce guide donne un autre sens à la « réserve de gestion » : le cours suit celui du PMBOK.
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014 (PDF)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : espérance, probabilités conditionnelles.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : registre des risques et grille probabilité-impact (YouTube)](https://www.youtube.com/results?search_query=gestion+des+risques+projet+registre+grille+probabilite+impact)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
