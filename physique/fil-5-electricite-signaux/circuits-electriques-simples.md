---
id: Timmy-PHY-ELE-CELE-001
titre: Circuits électriques simples, série et dérivation
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, circuit électrique, série, dérivation, intensité, tension, ampèremètre, voltmètre]
metiers: [Électricité, Maintenance, Automatisme]
ordre: 1
resume: Un courant ne circule que dans une boucle fermée. En série, l'intensité est la même partout et les tensions s'additionnent. En dérivation, la tension est la même pour chaque branche et les intensités s'additionnent. Ces deux lois servent à vérifier un fusible, à choisir une batterie et à trouver un contact ouvert.
---

> **Fil rouge 5 (électricité et signaux)** · **Point de départ du fil** · outil mathématique : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) · **Sert à** : [tension, courant et loi d'Ohm](tension-courant-ohm.md) (2nde), puis les [capteurs](capteurs-mesure.md) (1ère)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « L'énergie, ses transferts et ses conversions » : réaliser des circuits électriques simples et exploiter les lois de l'électricité (additivité des tensions et des intensités) ; la relation I = Q / t n'est pas au programme de 3e, ce cours la présente en avance

**À la fin de ce cours, vous saurez :**

- reconnaître un montage en série ou en dérivation et dire ce qui s'y partage (exercices 1, 3 et 5) ;
- calculer une tension ou une intensité inconnue (exercices 1, 3 et 5) ;
- relier une charge, une intensité et une durée (exercices 2, 4 et 7) ;
- vérifier qu'un fusible supporte tous ses récepteurs (exercice 4) ;
- trouver où un circuit est coupé et choisir une batterie (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une boucle fermée

Une lampe ne s'allume que si elle fait partie d'une **boucle fermée** : la pile, les fils, l'interrupteur et la lampe forment un circuit sans coupure. Le **courant électrique** fait alors le tour de la boucle, en sortant par la borne + de la pile et en revenant par la borne −.

Si on ouvre l'interrupteur, la boucle est coupée : le courant s'arrête **partout** dans la boucle, et la lampe s'éteint.

La pile est la **source** : elle fournit l'énergie. La lampe est un **récepteur** : elle reçoit cette énergie.

![Deux circuits pile, interrupteur et lampe : interrupteur ouvert, la boucle est coupée et la lampe éteinte ; interrupteur fermé, le courant fait le tour de la boucle et la lampe brille](img/cir-boucle.svg)

::: facile
Un circuit est une boucle : la pile, les fils et la lampe.
La boucle doit être fermée.
Le courant sort par le + de la pile.
Il fait le tour et revient par le −.
On ouvre l'interrupteur : le courant s'arrête partout.
:::

## Intensité et tension

Deux grandeurs décrivent un circuit.

- L'**intensité** du courant, notée $I$, dit combien de charges électriques traversent le fil chaque seconde. Elle s'exprime en **ampères** (A). On la mesure avec un **ampèremètre**, branché **en série**, dans la boucle.
- La **tension**, notée $U$, se mesure entre deux points du circuit. Entre les bornes de la pile, c'est elle qui fait circuler le courant. Elle s'exprime en **volts** (V). On la mesure avec un **voltmètre**, branché **en dérivation**, aux bornes de l'appareil.

![Circuit avec un ampèremètre branché en série dans la boucle et un voltmètre branché en dérivation aux bornes de la lampe](img/cir-mesure.svg)

::: facile
L'**intensité** se mesure en ampères, avec le symbole A.
On la mesure avec un ampèremètre, placé dans la boucle.
La **tension** se mesure en volts, avec le symbole V.
On la mesure avec un voltmètre, placé aux bornes de l'appareil.
:::

## Série ou dérivation

On peut brancher deux lampes de deux façons.

- **En série** : les lampes sont l'une après l'autre, sur un seul chemin. Le même courant les traverse, et la tension de la pile **se partage** entre elles. Si une lampe grille, la boucle est coupée et l'autre s'éteint aussi.
- **En dérivation** : chaque lampe a sa propre branche, reliée directement aux bornes de la pile. Chaque lampe reçoit **toute** la tension, et le courant de la pile **se partage** entre les branches. Si une lampe grille, l'autre continue de briller.

Un **nœud** est un point où au moins trois fils se rejoignent : le courant s'y partage. La **branche principale** est celle qui contient la source.

![Montage en série : un seul chemin, même courant, la tension de 12 V se partage en 6 V et 6 V ; montage en dérivation : deux chemins, chaque lampe reçoit 12 V et le courant se partage](img/cir-montages.svg)

Le schéma suivant résume ce qui est commun et ce qui se partage.

```mermaid
flowchart TB
    S["Source 12 V"] --> A["Série :<br/>un seul chemin"]
    S --> B["Dérivation :<br/>plusieurs branches"]
    A --> C["Même intensité partout<br/>les tensions s'additionnent"]
    B --> D["Même tension partout<br/>les intensités s'additionnent"]
```

> **À retenir** : en série, l'intensité est la même partout et la tension se partage. En dérivation, la tension est la même pour chaque branche et l'intensité se partage.

::: facile
En série, les lampes sont sur un seul chemin.
Le même courant passe dans les 2 lampes.
Les 2 lampes se partagent la tension.
En dérivation, chaque lampe a son chemin.
Chaque lampe reçoit toute la tension.
Les 2 branches se partagent le courant.
:::

# Les formules

## L'intensité, un débit de charges

Le courant est un déplacement de charges électriques. Compter les charges qui passent chaque seconde, c'est diviser la charge $Q$ par la durée $t$ de son passage :

$$I = \frac{Q}{t}$$

- $Q$ est la charge qui traverse une section du fil, en **coulombs** (C) ;
- $t$ est la durée, en secondes (s) ;
- $I$ est l'intensité, en ampères (A) : 1 A, c'est 1 C chaque seconde.

Dans un fil de métal, les charges qui bougent sont des électrons. Leur charge est négative, et ils vont du − vers le +. Par convention, on dessine quand même le courant du + vers le − à l'extérieur de la pile.

**Ce que cela représente.**

- **Données.** Une charge $Q = 6$ C traverse le fil pendant $t = 2$ s.
- **Méthode.** On divise la charge par la durée : $I = Q / t = 6 / 2$.
- **Résultat.** $I = 3$ A : 3 coulombs traversent le fil chaque seconde.
- **Interprétation.** L'intensité joue le rôle d'un débit, comme les litres d'eau qui passent dans un tuyau chaque seconde.

![Charges qui traversent la section d'un fil : 6 C en 2 s, soit une intensité de 3 A](img/cir-debit.svg)

::: demonstration De I = Q / t à la charge et à la durée

**Données.** L'intensité vaut $I = Q / t$ : c'est sa définition, pour un courant constant. La durée $t$ et l'intensité $I$ ne sont pas nulles.

**On cherche.** L'expression de $Q$, puis celle de $t$.

**Raisonnement.** Démonstration directe : on fait la même opération sur les deux membres de l'égalité.

**Étape 1, isoler la charge.** On multiplie les deux membres par $t$ :

$$I \times t = Q$$

**Étape 2, isoler la durée.** On divise les deux membres de cette égalité par $I$ :

$$t = \frac{Q}{I}$$

**Conclusion.** La charge vaut $Q = I \times t$, en coulombs, et la durée vaut $t = Q / I$, en secondes.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition, 2019, annexe 1, page 49, définition du coulomb](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf)

:::

## En série, les tensions s'additionnent

En série, il n'y a qu'un chemin : l'intensité $I$ est la même dans tous les récepteurs. La tension $U$ de la source est la somme des tensions des récepteurs :

$$U = U_1 + U_2$$

- $U$ est la tension aux bornes de la source, en volts (V) ;
- $U_1$ et $U_2$ sont les tensions aux bornes des deux récepteurs, en volts (V).

Avec trois récepteurs ou plus, on additionne de même toutes les tensions. Si les récepteurs sont **identiques**, ils ont tous la même tension, car le même courant les traverse.

**Ce que cela représente.**

- **Données.** Deux lampes identiques en série sur une source $U = 12$ V.
- **Méthode.** Les lampes sont identiques : $U_1 = U_2 = U / 2$.
- **Résultat.** $U_1 = U_2 = 6$ V, et l'on vérifie $6 + 6 = 12$ V.
- **Interprétation.** Pour trouver une tension inconnue, on isole l'inconnue, comme dans une équation : $U_2 = U - U_1$.

::: demonstration La loi des tensions en série

**Données.** Une source de tension $U$ alimente deux récepteurs en série, de tensions $U_1$ et $U_2$. L'intensité $I$ du courant est constante et n'est pas nulle. On observe le circuit pendant une durée $t$.

**On cherche.** La relation entre $U$, $U_1$ et $U_2$.

**Raisonnement.** Démonstration directe : on écrit que l'énergie fournie par la source est égale à l'énergie reçue par les récepteurs.

**Étape 1, l'intensité est la même partout.** Il n'y a qu'un chemin, et les charges ne s'accumulent nulle part. Toutes celles qui traversent la source traversent aussi chaque récepteur.

**Étape 2, écrire les énergies.** Au programme de 3e, la puissance vaut $P = U \times I$ et l'énergie $E = P \times t$. La source fournit donc :

$$E = U \times I \times t$$

Les deux récepteurs reçoivent :

$$E_1 = U_1 \times I \times t \qquad E_2 = U_2 \times I \times t$$

**Étape 3, conserver l'énergie.** On néglige l'énergie perdue dans les fils. Toute l'énergie fournie est reçue par les récepteurs, $E = E_1 + E_2$ :

$$U \times I \times t = U_1 \times I \times t + U_2 \times I \times t$$

**Étape 4, simplifier.** On divise les deux membres par $I \times t$, qui n'est pas nul :

$$U = U_1 + U_2$$

**Conclusion.** En série, la tension de la source, en volts, est la somme des tensions des récepteurs. Avec un récepteur de plus, on ajoute son énergie au bilan : sa tension s'ajoute à la somme.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, Université catholique de Louvain, 2023-2024, pages 21 (même courant dans une branche) et 26 (loi des mailles)](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)

:::

## En dérivation, les intensités s'additionnent

En dérivation, toutes les branches sont reliées aux deux mêmes points : la tension $U$ est la même pour chacune. L'intensité $I$ de la branche principale est la somme des intensités des branches :

$$I = I_1 + I_2$$

- $I$ est l'intensité dans la branche principale, celle de la source, en ampères (A) ;
- $I_1$ et $I_2$ sont les intensités dans les deux branches, en ampères (A).

Avec trois branches ou plus, on additionne de même toutes les intensités.

**Ce que cela représente.**

- **Données.** Deux lampes en dérivation ; $I = 0{,}5$ A dans la branche principale et $I_1 = 0{,}3$ A dans la première branche.
- **Méthode.** On isole l'inconnue : $I_2 = I - I_1 = 0{,}5 - 0{,}3$.
- **Résultat.** $I_2 = 0{,}2$ A dans la seconde branche.
- **Interprétation.** Le courant se partage au nœud comme l'eau d'un tuyau qui se divise en deux : rien ne se perd.

::: demonstration La loi des intensités en dérivation

**Données.** Au nœud, le courant d'intensité $I$ se partage entre deux branches, d'intensités $I_1$ et $I_2$. Ces intensités sont constantes. On observe le nœud pendant une durée $t$ non nulle.

**On cherche.** La relation entre $I$, $I_1$ et $I_2$.

**Raisonnement.** Démonstration directe : on compte les charges qui arrivent au nœud et celles qui en repartent.

**Étape 1, compter les charges.** Les charges ne disparaissent pas et ne s'accumulent pas au nœud. La charge $Q$ qui arrive est égale à celle qui repart :

$$Q = Q_1 + Q_2$$

**Étape 2, remplacer les charges.** Chaque charge est le produit d'une intensité par la durée, $Q = I \times t$ :

$$I \times t = I_1 \times t + I_2 \times t$$

**Étape 3, simplifier.** On divise les deux membres par $t$ :

$$I = I_1 + I_2$$

**Conclusion.** En dérivation, l'intensité dans la branche principale, en ampères, est la somme des intensités des branches.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, Université catholique de Louvain, 2023-2024, page 22 (loi des nœuds)](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $I$ | intensité du courant, en ampères (A) | 0,5 A pour l'alimentation des capteurs d'une machine |
| $U$ | tension, en volts (V) | 24 V dans une armoire de commande |
| $Q$ | charge électrique, en coulombs (C) | 30 C en une minute à 0,5 A |
| $t$ | durée, en secondes (s) | 60 s |
| série | un seul chemin : même $I$, tensions additionnées | contacts de sécurité d'une presse |
| dérivation | plusieurs branches : même $U$, intensités additionnées | voyants et capteurs alimentés en 24 V |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Calcul littéral<br/>(mathématiques)"] --> N["Circuits série et<br/>dérivation (3ème)"]
    N --> O["Loi d'Ohm et<br/>puissance (2nde)"]
    O --> C["Capteurs et<br/>mesure (1ère)"]
    C --> S["Signaux<br/>sinusoïdaux (Tle)"]
    click M href "../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md"
    click O href "tension-courant-ohm.md"
    click C href "capteurs-mesure.md"
    click S href "signaux-sinusoidaux.md"
```

Ce cours est le premier maillon du fil 5. Les lois des montages sont des additions : chercher la tension d'une lampe, c'est [isoler une inconnue](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) dans $U = U_1 + U_2$.

La suite du fil garde ces deux lois :

- **En Seconde**, la [loi d'Ohm](tension-courant-ohm.md) relie la tension et l'intensité d'un même récepteur, et la puissance dit à quel rythme il consomme de l'énergie.
- **En Première**, les [capteurs](capteurs-mesure.md) transforment une grandeur physique en tension mesurable.
- **En Terminale**, les [signaux sinusoïdaux](signaux-sinusoidaux.md) décrivent le courant alternatif du réseau.

# Exemple travaillé

**Une armoire de commande dispose d'une alimentation de 24 V et de deux voyants identiques prévus pour 12 V.** Un voyant est une petite lampe qui renseigne l'opérateur. On étudie trois façons de brancher les voyants.

**Étape 1, en série sous 24 V.** La loi des tensions donne $U = U_1 + U_2$. Les voyants sont identiques, donc ils se partagent la tension à parts égales :

$$U_1 = U_2 = \frac{U}{2} = \frac{24}{2} = 12 \text{ V}$$

Chaque voyant reçoit sa tension prévue : les deux s'allument. Mais si l'un grille, la boucle est coupée et l'autre s'éteint.

**Étape 2, en dérivation sous 24 V.** Chaque branche est reliée directement aux bornes de l'alimentation : chaque voyant reçoit 24 V, le double de sa tension prévue. Les deux voyants grillent.

**Étape 3, en dérivation sous 12 V.** On remplace l'alimentation par une autre, de 12 V. Chaque voyant reçoit 12 V et fonctionne seul : si l'un grille, l'autre reste allumé.

**Étape 4, contrôler.** En série, la somme des tensions doit redonner la source : $12 + 12 = 24$ V. En dérivation, il n'y a pas de tension à partager : chaque branche reçoit celle de la source.

![Trois montages des deux voyants de 12 V : en série sous 24 V, 12 V chacun, ils fonctionnent ; en dérivation sous 24 V, 24 V chacun, ils grillent ; en dérivation sous 12 V, 12 V chacun, ils fonctionnent](img/cir-graphe-ex.svg)

**Sur le schéma.**

- **Le premier circuit.** Un seul chemin : les deux voyants se partagent les 24 V.
- **Le deuxième circuit.** Deux branches sous 24 V : chaque voyant reçoit les 24 V, il grille (lampes rouges).
- **Le troisième circuit.** Deux branches sous 12 V : chaque voyant fonctionne seul.
- **Interprétation.** Le même voyant peut fonctionner ou griller selon le montage : il faut toujours savoir quelle tension reçoit chaque récepteur.

# Pièges classiques

> **Piège classique** : croire que l'ordre des lampes compte. **Copie fautive :** « en série sous 12 V, la lampe la plus proche du + reçoit plus de tension ». **Diagnostic :** les deux lampes sont identiques et le même courant les traverse. **Correction :** chacune reçoit 6 V, quel que soit leur ordre.

> **Piège n°2** : mélanger les deux lois. **Copie fautive :** « deux lampes en série, 0,2 A dans chacune, donc la pile fournit 0,4 A ». **Diagnostic :** il n'y a qu'un chemin, donc qu'un courant. **Correction :** la pile fournit 0,2 A. En série, ce sont les tensions qu'on additionne ; en dérivation, les intensités.

> **Piège n°3** : croire que le courant s'use. **Copie fautive :** « la première lampe consomme du courant, donc la deuxième en reçoit moins ». **Diagnostic :** les charges ne disparaissent pas en chemin. **Correction :** la lampe reçoit de l'énergie, pas des charges ; un ampèremètre indique la même valeur avant et après elle.

> **Piège n°4** : brancher l'ampèremètre comme un voltmètre. **Copie fautive :** « je place l'ampèremètre aux bornes de la pile ». **Diagnostic :** il se comporte presque comme un simple fil, c'est un **court-circuit** : le courant devient très grand et peut tout abîmer. **Correction :** l'ampèremètre se place dans la boucle, en série.

> **Piège n°5** : oublier de convertir la durée. **Copie fautive :** « 0,5 A pendant 1 min, donc $Q = 0{,}5 \times 1 = 0{,}5$ C ». **Diagnostic :** un ampère, c'est un coulomb par seconde, pas par minute. **Correction :** 1 min = 60 s, donc $Q = 0{,}5 \times 60 = 30$ C.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

**Les mots de l'atelier.**

- Une **alimentation** est une source de tension branchée sur le réseau : elle remplace la pile.
- Un **fusible** est un fil fin qui fond et coupe le circuit quand le courant est trop grand. Son **calibre** est l'intensité qu'il supporte sans fondre.
- Une **électrovanne** est un robinet commandé par un courant.
- Un **automate** est le petit ordinateur qui commande la machine.

## Exercice 1 — Trois lampes en série

**Difficulté : 1/5**

Trois lampes identiques sont branchées en série sur une alimentation de 12 V. Un ampèremètre placé juste après l'alimentation mesure 0,2 A.

1. Quelle intensité traverse chaque lampe ?
2. Quelle tension reçoit chaque lampe ?
3. Une lampe grille. Que se passe-t-il pour les deux autres ?

**Solution**

1. **Intensité.** Il n'y a qu'un seul chemin : les charges qui traversent l'ampèremètre traversent aussi chaque lampe. L'intensité vaut 0,2 A dans chacune.

2. **Tension.** Les tensions s'additionnent, et elles sont égales puisque les lampes sont identiques :

   $$U_1 = \frac{U}{3} = \frac{12}{3} = 4 \text{ V}$$

   **Contrôle.** $4 + 4 + 4 = 12$ V : on retrouve la tension de l'alimentation.

3. **Lampe grillée.** Son filament est coupé, donc la boucle aussi : le courant s'arrête et les trois lampes sont éteintes.

![Exercice 1 : trois lampes identiques en série sur une alimentation de 12 V ; la même intensité de 0,2 A traverse tout le circuit ; chaque lampe reçoit 4 V](img/cir-trois-lampes.svg)

**Sur le schéma.**

- **Le seul chemin.** Le courant de 0,2 A traverse l'ampèremètre puis les trois lampes, l'une après l'autre.
- **Les trois tensions.** 4 V + 4 V + 4 V font les 12 V de l'alimentation.
- **Interprétation.** En série, les lampes se partagent la tension et dépendent toutes les unes des autres.

## Exercice 2 — Le débit de charges

**Difficulté : 2/5**

1. Une charge de 6 C traverse un fil en 2 s. Calculer l'intensité du courant.
2. Les capteurs d'une machine consomment un courant constant de 0,5 A. Quelle charge traverse leur câble d'alimentation en une minute ?

**Solution**

1. **Intensité.** La charge est en coulombs et la durée en secondes, donc le résultat est en ampères :

   $$I = \frac{Q}{t} = \frac{6}{2} = 3 \text{ A}$$

2. **Charge.** On convertit d'abord la durée : 1 min = 60 s. On multiplie ensuite les deux membres de $I = Q / t$ par $t$ :

   $$Q = I \times t = 0{,}5 \times 60 = 30 \text{ C}$$

   **Contrôle.** Un demi-coulomb passe chaque seconde : en 60 s, il passe bien 30 C.

![Charge transportée en fonction du temps : droite de pente 3 A passant par 6 C à 2 s, droite de pente 0,5 A passant par 30 C à 60 s](img/cir-graphe-ex1.svg)

**Sur le graphe.**

- **La droite orange.** Elle correspond à 3 A : la charge augmente de 3 C chaque seconde, 6 C au bout de 2 s.
- **La droite bleue.** Elle correspond aux capteurs, 0,5 A : 30 C au bout de 60 s.
- **Interprétation.** La charge est proportionnelle à la durée. La pente de la droite, c'est-à-dire son coefficient directeur, est l'intensité.

## Exercice 3 — Trouver la valeur manquante

**Difficulté : 3/5**

1. Deux lampes différentes sont branchées en série sur une pile de 12 V. Un voltmètre mesure 7,5 V aux bornes de la lampe 1. Calculer la tension aux bornes de la lampe 2.
2. Deux lampes sont maintenant branchées en dérivation. Un ampèremètre mesure 0,5 A dans la branche principale et 0,3 A dans la branche de la lampe 1. Calculer l'intensité dans la branche de la lampe 2.

**Solution**

1. **Tension.** En série, les tensions s'additionnent : $U = U_1 + U_2$. On retranche $U_1$ aux deux membres :

   $$U_2 = U - U_1 = 12 - 7{,}5 = 4{,}5 \text{ V}$$

   **Contrôle.** $7{,}5 + 4{,}5 = 12$ V. Les lampes sont différentes : le partage n'est pas égal.

2. **Intensité.** En dérivation, les intensités s'additionnent : $I = I_1 + I_2$. On retranche $I_1$ aux deux membres :

   $$I_2 = I - I_1 = 0{,}5 - 0{,}3 = 0{,}2 \text{ A}$$

   **Contrôle.** $0{,}3 + 0{,}2 = 0{,}5$ A.

![Montage en série sous 12 V avec 7,5 V mesurés sur la lampe 1, d'où 4,5 V sur la lampe 2 ; montage en dérivation avec 0,5 A dans la branche principale et 0,3 A dans la branche 1, d'où 0,2 A dans la branche 2](img/cir-graphe-ex2.svg)

**Sur le schéma.**

- **Le circuit de gauche.** Un seul chemin : la tension de la pile se partage, 7,5 V d'un côté, 4,5 V de l'autre.
- **Le circuit de droite.** Deux branches : le courant de 0,5 A se partage en 0,3 A et 0,2 A au nœud.
- **Interprétation.** Chaque fois, on connaît le total et une partie : l'autre partie est la différence.

## Exercice 4 — Le fusible d'une armoire

**Difficulté : 3/5**

Dans une armoire de commande, une alimentation de 24 V est protégée par un fusible de 1 A, placé dans la branche principale. Trois récepteurs sont branchés en dérivation : un voyant (0,05 A), un capteur (0,2 A) et une électrovanne (0,5 A).

On admet que le fusible fond dès que l'intensité dépasse 1 A. C'est un modèle simplifié : un vrai fusible met d'autant plus de temps à fondre que le dépassement est petit.

1. Quelle tension reçoit chaque récepteur ?
2. Calculer l'intensité dans le fusible. Fond-il ?
3. Quelle charge traverse le fusible en une heure ?
4. On ajoute une deuxième électrovanne identique en dérivation. Le fusible tient-il ?

**Solution**

1. **Tension.** En dérivation, chaque branche est reliée directement aux bornes de l'alimentation : chaque récepteur reçoit 24 V.

2. **Fusible.** Il est dans la branche principale, donc il est traversé par la somme des intensités :

   $$I = I_1 + I_2 + I_3 = 0{,}05 + 0{,}2 + 0{,}5 = 0{,}75 \text{ A}$$

   C'est moins que 1 A : il ne fond pas.

3. **Charge.** Une heure vaut 3 600 s :

   $$Q = I \times t = 0{,}75 \times 3\,600 = 2\,700 \text{ C}$$

4. **Deuxième électrovanne.** La nouvelle branche ajoute son intensité : $0{,}75 + 0{,}5 = 1{,}25$ A. C'est plus que 1 A : le fusible fond et coupe toute l'armoire.

Le programme ajoute les récepteurs un par un. Changez le calibre ou la liste pour étudier une autre armoire.

```python run
fuse_rating = 1.0  # calibre du fusible, en A
receivers = [
    ("voyant", 0.05),
    ("capteur", 0.2),
    ("électrovanne", 0.5),
    ("deuxième électrovanne", 0.5),
]

total = 0
for name, current in receivers:
    total = total + current
    shown = f"{total:.2f}".replace(".", ",")
    if total <= fuse_rating:
        print(f"+ {name} : {shown} A, le fusible tient")
    else:
        print(f"+ {name} : {shown} A, le fusible fond")
```

![Exercice 4 : alimentation de 24 V, fusible de 1 A dans la branche principale ; trois branches en dérivation sous 24 V : voyant 0,05 A, capteur 0,2 A, électrovanne 0,5 A ; 0,75 A dans le fusible](img/cir-fusible.svg)

**Sur le schéma.**

- **Les trois branches.** Chacune reçoit les 24 V de l'alimentation et prend sa propre intensité.
- **La branche principale.** Elle porte la somme, 0,75 A, et c'est là qu'on place le fusible.
- **Interprétation.** Chaque récepteur ajouté en dérivation augmente l'intensité dans le fusible : au-delà de 1 A, il coupe tout.

## Exercice 5 — Un circuit mixte

**Difficulté : 4/5**

Une alimentation de 24 V alimente une lampe L1 placée dans la branche principale. Après L1, le circuit se partage en deux branches en dérivation : la lampe L2 dans l'une, la lampe L3 dans l'autre. On mesure :

- $U_1 = 9$ V aux bornes de L1 ;
- $I = 0{,}6$ A dans la branche principale ;
- $I_2 = 0{,}25$ A dans la branche de L2.

1. Quelle intensité traverse L1 ?
2. Calculer la tension aux bornes de L2 et celle aux bornes de L3.
3. Calculer l'intensité dans la branche de L3.
4. Quelle charge traverse L3 en 10 minutes ?

**Solution**

On lit le circuit en deux temps : d'abord la boucle formée de L1 et du bloc des deux branches, puis l'intérieur du bloc.

1. **Intensité dans L1.** Elle est dans la branche principale : 0,6 A.

2. **Tensions.** Le bloc des deux branches est en série avec L1 : $U = U_1 + U_{\text{bloc}}$. On retranche $U_1$ aux deux membres :

   $$U_{\text{bloc}} = U - U_1 = 24 - 9 = 15 \text{ V}$$

   L2 et L3 sont en dérivation dans ce bloc : elles reçoivent chacune 15 V.

3. **Intensité dans L3.** Le courant de la branche principale se partage au nœud, $I = I_2 + I_3$ :

   $$I_3 = I - I_2 = 0{,}6 - 0{,}25 = 0{,}35 \text{ A}$$

4. **Charge.** 10 min = 600 s :

   $$Q_3 = I_3 \times t = 0{,}35 \times 600 = 210 \text{ C}$$

::: demonstration

**Données.** Au nœud, le courant d'intensité $I$ se partage entre L2, d'intensité $I_2$, et L3. On observe le circuit pendant une durée $t$.

**On cherche.** La charge $Q_3$ qui traverse L3, sans calculer l'intensité dans L3.

**Raisonnement.** Démonstration directe : la charge qui arrive au nœud est égale à la somme de celles qui en repartent.

**Étape 1, conserver la charge.** La charge $Q$ de la branche principale se partage entre L2 et L3 :

$$Q = Q_2 + Q_3$$

**Étape 2, isoler la charge de L3.** On retranche $Q_2$ aux deux membres, puis on écrit chaque charge avec son intensité :

$$Q_3 = Q - Q_2 = I \times t - I_2 \times t$$

**Étape 3, remplacer par les valeurs.** La durée vaut 600 s :

$$Q_3 = 0{,}6 \times 600 - 0{,}25 \times 600 = 360 - 150 = 210 \text{ C}$$

**Conclusion.** Sur 360 C fournis par l'alimentation, 150 C passent par L2 et 210 C par L3 : c'est bien le résultat de la question 4.

:::

![Exercice 5 : circuit mixte sous 24 V ; L1 dans la branche principale, 9 V et 0,6 A ; L2 et L3 en dérivation, 15 V chacune ; 0,25 A dans L2 et 0,35 A dans L3](img/cir-mixte.svg)

**Sur le schéma.**

- **La lampe L1.** Elle porte tout le courant, 0,6 A, et prend 9 V.
- **Le bloc L2, L3.** Il reçoit les 15 V restants ; le courant s'y partage en 0,25 A et 0,35 A.
- **Interprétation.** Un circuit mixte se lit par étapes : d'abord la boucle série, puis les branches en dérivation.

## Exercice 6 — La boucle de sécurité d'une presse

**Difficulté : 4/5**

Voici le circuit de commande simplifié d'une presse, alimenté en 24 V. Il contient trois **contacts**, c'est-à-dire trois interrupteurs : le contact de la porte de protection, l'arrêt d'urgence et le bouton de marche.

Les trois contacts sont **en série** avec une bobine, repérée KA sur le schéma. Quand un courant traverse la bobine, la presse a le droit de démarrer son cycle. Un voyant « sous tension » est branché **en dérivation**, directement sur l'alimentation.

On donne deux règles : un contact fermé a une tension nulle à ses bornes, et une bobine sans courant aussi.

![Circuit de commande d'une presse sous 24 V : contact de porte, arrêt d'urgence et bouton marche en série avec la bobine KA ; voyant « sous tension » en dérivation sur l'alimentation](img/cir-montage.svg)

1. Les trois contacts sont fermés. Calculer la tension aux bornes de la bobine.
2. L'opérateur ouvre la porte, ce qui ouvre son contact. Que devient le courant dans la boucle de sécurité ? Et la tension aux bornes de la bobine ?
3. On branche un voltmètre aux bornes du contact de porte ouvert. Que mesure-t-il ?
4. Le voyant « sous tension » reste-t-il allumé ? Pourquoi câble-t-on les contacts de sécurité en série ?

**Solution**

On note $U_{\text{p}}$, $U_{\text{a}}$ et $U_{\text{m}}$ les tensions aux bornes des contacts de porte, d'arrêt d'urgence et de marche, et $U_{\text{KA}}$ celle de la bobine. La boucle est en série :

$$U = U_{\text{p}} + U_{\text{a}} + U_{\text{m}} + U_{\text{KA}}$$

1. **Porte fermée.** Les trois contacts sont fermés, leurs tensions sont nulles :

   $$U_{\text{KA}} = U - U_{\text{p}} - U_{\text{a}} - U_{\text{m}} = 24 - 0 - 0 - 0 = 24 \text{ V}$$

   La bobine reçoit toute la tension : la presse peut faire son cycle.

2. **Porte ouverte.** La boucle est coupée : l'intensité devient nulle dans **toute** la boucle de sécurité. La bobine n'est plus traversée par aucun courant, donc sa tension est nulle. La presse ne peut plus démarrer de cycle.

3. **Contact ouvert.** La loi des tensions reste vraie. Les deux autres contacts sont fermés et la bobine a une tension nulle :

   $$U_{\text{p}} = U - U_{\text{a}} - U_{\text{m}} - U_{\text{KA}} = 24 - 0 - 0 - 0 = 24 \text{ V}$$

   Le voltmètre mesure 24 V : toute la tension se retrouve à l'endroit de la coupure.

4. **Voyant et sécurité.** Le voyant est dans une autre branche, reliée directement à l'alimentation : il reçoit toujours 24 V et reste allumé. En série, **un seul** contact ouvert suffit à couper le courant de la bobine. En dérivation, il faudrait les ouvrir tous.

Le programme ouvre un contact à la fois et donne la tension de chaque élément.

```python run
supply = 24  # tension de l'alimentation, en V
contacts = ["porte", "arrêt d'urgence", "marche"]

for opened in ["aucun", "porte", "arrêt d'urgence", "marche"]:
    print(f"contact ouvert : {opened}")
    contact_sum = 0
    for contact in contacts:
        voltage = supply if contact == opened else 0
        contact_sum = contact_sum + voltage
        print(f"  {contact} : {voltage} V")
    print(f"  bobine : {supply - contact_sum} V")
```

![Tensions dans le circuit de la presse : porte fermée, 0 V sur les contacts et 24 V sur la bobine ; porte ouverte, 24 V sur le contact de porte et 0 V sur la bobine ; le voyant garde 24 V](img/cir-graphe-ex3.svg)

**Sur le graphe.**

- **Les barres de gauche.** Porte fermée : les 24 V sont sur la bobine KA. L'arrêt d'urgence est noté AU.
- **Les barres de droite.** Porte ouverte : les 24 V passent sur le contact de porte, la bobine tombe à 0 V.
- **Les barres orange.** Le voyant, en dérivation, garde 24 V dans les deux cas.
- **Interprétation.** Quand un seul contact est ouvert, toute la tension est à ses bornes. Un électricien le trouve donc avec un voltmètre.

**Attention.** Au travail, mesurer dans une armoire sous tension est réservé aux personnes formées et habilitées par leur employeur ([Institut national de recherche et de sécurité (INRS), habilitation électrique](https://www.inrs.fr/risques/electriques/habilitation-electrique.html)).

## Exercice 7 — La batterie de secours d'une armoire (exercice pivot : tenir 4 heures)

**Difficulté : 5/5**

En cas de coupure du réseau, une batterie de 24 V alimente l'armoire d'une ligne de production. Sa **capacité** est de 7 A·h (ampères-heures) : elle peut fournir 7 A pendant 1 h, soit une charge de 7 × 3 600 C. Les récepteurs sont en dérivation :

- un automate (0,8 A) ;
- 6 capteurs (0,05 A chacun) ;
- 2 voyants (0,1 A chacun).

L'armoire doit fonctionner **4 heures** sur la batterie. Le service de maintenance voudrait ajouter un écran de supervision (0,6 A). Une batterie de 12 A·h existe aussi.

On suppose que les intensités restent constantes et que la batterie fournit toute sa charge. Une batterie réelle, froide ou usée, en fournit moins.

![Exercice 7 : batterie de secours de 24 V et 7 A·h ; automate 0,8 A, 6 capteurs de 0,05 A, 2 voyants de 0,1 A et, peut-être, un écran de 0,6 A, tous en dérivation](img/cir-secours.svg)

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ont un quotient constant : à intensité constante, la charge consommée est proportionnelle à la durée, $Q = I \times t$.

**Rappel.** [Isoler une inconnue](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : dans $Q = I \times t$, on divise les deux membres par $I$ pour obtenir $t = Q / I$.

1. Calculer la charge que peut fournir la batterie de 7 A·h.
2. Calculer l'intensité fournie par la batterie sans l'écran, puis l'**autonomie**, c'est-à-dire la durée de fonctionnement, en heures. Les 4 heures sont-elles tenues ?
3. Même question avec l'écran.
4. Avec l'écran, la batterie de 12 A·h suffit-elle ? Conclure.

**Solution**

1. **Charge.** Une heure vaut 3 600 s :

   $$Q = 7 \times 3\,600 = 25\,200 \text{ C}$$

2. **Sans écran.** Les intensités des branches s'additionnent :

   $$I = 0{,}8 + 6 \times 0{,}05 + 2 \times 0{,}1 = 0{,}8 + 0{,}3 + 0{,}2 = 1{,}3 \text{ A}$$

   On isole la durée dans $Q = I \times t$ :

   $$t = \frac{Q}{I} = \frac{25\,200}{1{,}3} \approx 19\,385 \text{ s}$$

   On divise par 3 600 : environ 5,4 h. C'est plus que 4 h, l'exigence est tenue.

3. **Avec écran.** L'écran ajoute sa branche : $I = 1{,}3 + 0{,}6 = 1{,}9$ A.

   $$t = \frac{Q}{I} = \frac{25\,200}{1{,}9} \approx 13\,263 \text{ s}$$

   Cela fait environ 3,7 h : la batterie est vide avant 4 h.

4. **Grande batterie.** Sa charge vaut $12 \times 3\,600 = 43\,200$ C :

   $$t = \frac{Q}{I} = \frac{43\,200}{1{,}9} \approx 22\,737 \text{ s}$$

   Cela fait environ 6,3 h : elle suffit.

**Contrôle.** On peut rester en ampères-heures. Avec l'écran, tenir 4 h demande $1{,}9 \times 4 = 7{,}6$ A·h : c'est plus que 7 A·h et moins que 12 A·h.

**Décision : sans écran, garder la batterie de 7 A·h, qui tient environ 5,4 h. Avec l'écran, passer à la batterie de 12 A·h, car la petite ne tiendrait que 3,7 h.**

Le programme compare les quatre cas. Changez les intensités ou la durée exigée pour étudier une autre armoire.

```python run
required_hours = 4
base_current = 0.8 + 6 * 0.05 + 2 * 0.1  # sans écran, en A
screen_current = 0.6                     # écran, en A


def french(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


for label, current in [
    ("sans écran", base_current),
    ("avec écran", base_current + screen_current),
]:
    for capacity in [7, 12]:
        seconds = capacity * 3600 / current
        hours = seconds / 3600
        verdict = "tient" if hours >= required_hours else "trop court"
        print(f"{label}, {french(current, 1)} A, batterie {capacity} A·h :")
        print(f"  {seconds:.0f} s, soit {french(hours, 1)} h, {verdict}")
```

![Exercice 7 : charge restante dans la batterie en fonction du temps ; batterie de 7 A·h (25 200 C) vide après ≈ 5,4 h à 1,3 A et ≈ 3,7 h à 1,9 A ; batterie de 12 A·h (43 200 C) vide après ≈ 6,3 h à 1,9 A ; exigence : 4 h](img/cir-secours-graphe.svg)

**Sur le graphe.**

- **Les trois droites.** Chaque batterie se vide à vitesse constante : plus l'intensité est grande, plus la droite descend vite.
- **La ligne verticale à 4 h.** La droite orange, petite batterie avec écran, touche zéro avant elle.
- **Interprétation.** Un récepteur ajouté en dérivation augmente l'intensité et raccourcit l'autonomie. Il faut alors une batterie de plus grande capacité.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Aucune calculatrice n'est nécessaire.

1. Deux lampes différentes sont en série sur une pile de 9 V. La première reçoit 5 V. Quelle tension reçoit la seconde ?
2. Léa affirme : « En série, la deuxième lampe reçoit moins de courant, car la première en a consommé. » Vrai ou faux ? Justifiez par une phrase.
3. Une alimentation porte trois branches en dérivation, traversées par 0,2 A, 0,3 A et 0,1 A. Quelle intensité fournit-elle ?
4. Un courant constant de 2 A traverse un câble pendant 30 s. Quelle charge est passée ?
5. Cette question vient du cours sur les équations. Trois voyants identiques et un appareil de 3 V sont en série sous 24 V. On note $x$ la tension d'un voyant. Écrivez une équation, puis résolvez-la.

**Solution**

1. **4 V.** Les tensions s'additionnent : 9 moins 5. À revoir : [En série, les tensions s'additionnent](#en-serie-les-tensions-s-additionnent).
2. **Faux : l'intensité est la même dans les deux lampes.** Les charges ne disparaissent pas en chemin. À revoir : [Série ou dérivation](#serie-ou-derivation).
3. **0,6 A.** On additionne les intensités des trois branches. À revoir : [En dérivation, les intensités s'additionnent](#en-derivation-les-intensites-s-additionnent).
4. **60 C.** On multiplie l'intensité par la durée en secondes : 2 fois 30. À revoir : [L'intensité, un débit de charges](#l-intensite-un-debit-de-charges).
5. **7 V.** Trois fois $x$, plus 3, font 24. On retranche 3 aux deux membres, il reste 21, puis on divise par 3. À revoir : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md).

## L'essentiel

- Un circuit doit être une boucle fermée : une seule coupure arrête le courant partout dans la boucle.
- L'intensité se mesure en ampères avec un ampèremètre en série ; la tension en volts avec un voltmètre en dérivation.
- L'intensité est un débit de charges, avec la durée en secondes :
  - $\boldsymbol{I = \dfrac{Q}{t}}$
  - $\boldsymbol{Q = I \times t}$
- En série, l'intensité est la même partout et les tensions s'additionnent :
  - $\boldsymbol{U = U_1 + U_2}$
- En dérivation, la tension est la même pour chaque branche et les intensités s'additionnent :
  - $\boldsymbol{I = I_1 + I_2}$
- Image mentale : l'eau dans des tuyaux. Un seul tuyau, même débit partout ; deux tuyaux, le débit se partage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une intensité | $I = Q / t$, avec $t$ en secondes | Les formules |
| Calculer une charge | $Q = I \times t$, avec $t$ en secondes | Exercices 2 et 4 |
| Mesurer une intensité | ampèremètre en série, dans la boucle | Intensité et tension |
| Mesurer une tension | voltmètre en dérivation, aux bornes de l'appareil | Intensité et tension |
| Partager une tension en série | $n$ récepteurs identiques : $U / n$ chacun | Exercice 1 |
| Trouver une tension en série | $U_2 = U - U_1$ | Exercices 3 et 5 |
| Trouver une intensité en dérivation | $I_2 = I - I_1$ | Exercices 3 et 5 |
| Lire un circuit mixte | d'abord la boucle série, puis l'intérieur du bloc en dérivation | Exercice 5 |
| Vérifier un fusible | somme des intensités des branches, comparée au calibre | Exercice 4 |
| Calculer l'autonomie d'une batterie | $Q$ = capacité en A·h × 3 600, puis $t = Q / I$ | Exercice 7 |
| Trouver un contact ouvert | la tension de la source est aux bornes de la coupure | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition, 2019](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : preuve « De I = Q / t à la charge et à la durée ».
- [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, Université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf) : preuves « La loi des tensions en série » et « La loi des intensités en dérivation ».

## Vidéos et liens

- [Vidéo — Nicolas Braneyre : unicité de l'intensité dans un circuit en série](https://www.youtube.com/watch?v=wHl-SvJHM1Q)
- [Vidéo — Nicolas Braneyre : unicité de la tension dans un circuit en dérivation](https://www.youtube.com/watch?v=s4f60XHeGls)
- [Vidéo — PCCL (Physique Chimie Collège Lycée) : lois des intensités, série et dérivation](https://www.youtube.com/watch?v=PeewdnDf6SM)
- [Vidéos : circuits en série et en dérivation, 3ème (YouTube)](https://www.youtube.com/results?search_query=circuit+s%C3%A9rie+d%C3%A9rivation+3%C3%A8me)
- [Vidéos : lois des tensions et des intensités (YouTube)](https://www.youtube.com/results?search_query=loi+d%27additivit%C3%A9+des+tensions+intensit%C3%A9s+coll%C3%A8ge)
- [Vidéos : brancher un ampèremètre et un voltmètre (YouTube)](https://www.youtube.com/results?search_query=brancher+amp%C3%A8rem%C3%A8tre+voltm%C3%A8tre+coll%C3%A8ge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
