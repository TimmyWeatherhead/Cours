---
id: Timmy-PHY-ELE-CELE-001
titre: Circuits électriques simples, série et dérivation
niveau: debutant
classe: 3ème
tags: [3eme, circuit électrique, série, dérivation, intensité, tension, ampèremètre, voltmètre]
ordre: 1
resume: Un circuit électrique est une boucle fermée. L'intensité du courant se mesure en ampères avec un ampèremètre branché en série, la tension en volts avec un voltmètre branché en dérivation. En série, l'intensité est la même partout et les tensions s'additionnent ; en dérivation, la tension est la même et les intensités s'additionnent.
---

> **Fil rouge 5 (électricité et signaux)** · **Point de départ du fil** · outil maths : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) · **Sert à** : [tension, courant et loi d'Ohm](tension-courant-ohm.md) (2nde), puis les [capteurs](capteurs-mesure.md) (1ère)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « L'énergie, ses transferts et ses conversions » : réaliser des circuits électriques simples et exploiter les lois de l'électricité (additivité des tensions et des intensités, loi d'Ohm, puissance P = UI)

# Ce que la notion représente

## Une boucle fermée

Une lampe ne s'allume que si elle fait partie d'une **boucle fermée** : la pile, les fils, l'interrupteur et la lampe forment un circuit sans coupure. Le **courant électrique** fait alors le tour de la boucle, en sortant par la borne + de la pile et en revenant par la borne −.

Si on ouvre l'interrupteur, la boucle est coupée : le courant s'arrête **partout** dans le circuit, et la lampe s'éteint.

![Deux circuits pile, interrupteur et lampe : interrupteur ouvert, la boucle est coupée et la lampe éteinte ; interrupteur fermé, le courant fait le tour de la boucle et la lampe brille](img/cir-boucle.svg)

::: facile
Un circuit est une boucle : la pile, les fils et la lampe.
La boucle doit être fermée.
Le courant sort par le + de la pile.
Il fait le tour et revient par le −.
On ouvre l'interrupteur : le courant s'arrête partout.
:::

## Intensité et tension

Deux grandeurs décrivent un circuit :

- l'**intensité** du courant, notée $I$, mesure la quantité d'électricité qui traverse le fil chaque seconde. Elle s'exprime en **ampères** (A) et se mesure avec un **ampèremètre**, branché **en série**, dans la boucle ;
- la **tension**, notée $U$, mesure ce que la pile « fournit » pour faire circuler le courant, ou ce qu'un récepteur reçoit. Elle s'exprime en **volts** (V) et se mesure avec un **voltmètre**, branché **en dérivation**, aux bornes de l'appareil.

![Circuit avec un ampèremètre branché en série dans la boucle et un voltmètre branché en dérivation aux bornes de la lampe](img/cir-mesure.svg)

::: facile
L'**intensité** se mesure en ampères, avec le symbole A.
On la mesure avec un ampèremètre, placé dans la boucle.
La **tension** se mesure en volts, avec le symbole V.
On la mesure avec un voltmètre, placé aux bornes de l'appareil.
:::

## Série ou dérivation

On peut brancher deux lampes de deux façons :

- **en série** : les lampes sont l'une après l'autre, sur un seul chemin. Le même courant les traverse, et la tension de la pile **se partage** entre elles. Si une lampe grille, la boucle est coupée et l'autre s'éteint aussi ;
- **en dérivation** : chaque lampe a sa propre branche, reliée directement aux bornes de la pile. Chaque lampe reçoit **toute** la tension, et le courant de la pile **se partage** entre les branches. Si une lampe grille, l'autre continue de briller.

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

Le courant est un déplacement de charges électriques. Si une charge $Q$ traverse une section du fil pendant une durée $t$, l'intensité vaut :

$$I = \frac{Q}{t}$$

$I$ est en ampères (A), $Q$ en coulombs (C) et $t$ en secondes (s).

**Ce que cela représente.**

- **Données.** Une charge de 6 C traverse le fil en 2 s.
- **Méthode.** On divise la charge par la durée.
- **Résultat.** L'intensité vaut 3 A : 3 coulombs traversent le fil chaque seconde.
- **Interprétation.** L'intensité joue le rôle d'un débit, comme les litres d'eau qui passent dans un tuyau chaque seconde.

![Charges qui traversent la section d'un fil : 6 C en 2 s, soit une intensité de 3 A](img/cir-debit.svg)

## Les lois des deux montages

En série, la tension de la source est la somme des tensions des récepteurs, et l'intensité est la même partout :

$$U = U_1 + U_2$$

En dérivation, l'intensité de la branche principale est la somme des intensités des branches, et la tension est la même pour chaque branche :

$$I = I_1 + I_2$$

**Ce que cela représente.**

- **Données.** Deux lampes identiques sur une source de 12 V.
- **Méthode.** En série, on partage la tension ; en dérivation, chaque lampe reçoit la tension de la source.
- **Résultat.** En série, chaque lampe reçoit 6 V ; en dérivation, chaque lampe reçoit 12 V.
- **Interprétation.** Ces deux lois sont des additions : pour trouver une valeur inconnue, on isole l'inconnue, comme dans une équation.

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
    M["Calcul littéral<br/>(maths)"] --> N["Circuits série et<br/>dérivation (3ème)"]
    N --> O["Loi d'Ohm et<br/>puissance (2nde)"]
    O --> C["Capteurs et<br/>mesure (1ère)"]
    C --> S["Signaux<br/>sinusoïdaux (Tle)"]
    click M href "../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md"
    click O href "tension-courant-ohm.md"
    click C href "capteurs-mesure.md"
    click S href "signaux-sinusoidaux.md"
```

Ce cours est le premier maillon du fil 5. Les lois des montages sont des additions : chercher la tension d'une lampe, c'est [isoler une inconnue](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) dans $U = U_1 + U_2$.

En Seconde, la [loi d'Ohm](tension-courant-ohm.md) relie la tension et l'intensité d'un même récepteur, et la puissance chiffre l'énergie consommée. En Première, les [capteurs](capteurs-mesure.md) transforment une grandeur physique en tension mesurable. En Terminale, les [signaux sinusoïdaux](signaux-sinusoidaux.md) décrivent le courant alternatif du réseau.

# Exemple travaillé

**Une armoire de commande dispose d'une alimentation de 24 V et de deux voyants identiques prévus pour 12 V.** On étudie trois façons de les brancher.

**Étape 1, en série sous 24 V.** La loi des tensions donne $U = U_1 + U_2$. Les voyants sont identiques, donc ils se partagent la tension à parts égales :

$$U_1 = U_2 = 24 \div 2 = 12 \text{ V}$$

Chaque voyant reçoit sa tension prévue : les deux s'allument. Mais si l'un grille, la boucle est coupée et l'autre s'éteint.

**Étape 2, en dérivation sous 24 V.** Chaque branche est reliée directement aux bornes de l'alimentation : chaque voyant reçoit 24 V, le double de sa tension prévue. Les deux voyants grillent.

**Étape 3, en dérivation sous 12 V.** Chaque voyant reçoit 12 V et fonctionne seul : si l'un grille, l'autre reste allumé. C'est le montage qu'on utilise dans les armoires, avec une alimentation de 12 V pour ces voyants.

**Étape 4, vérifier.** En série : $12 + 12 = 24$ V ✓. En dérivation, il n'y a rien à partager : chaque branche reçoit la tension de la source.

![Trois montages des deux voyants de 12 V : en série sous 24 V, 12 V chacun, ils fonctionnent ; en dérivation sous 24 V, 24 V chacun, ils grillent ; en dérivation sous 12 V, 12 V chacun, ils fonctionnent](img/cir-graphe-ex.svg)

**Sur le schéma.**

- **Le premier circuit.** Un seul chemin : les deux voyants se partagent les 24 V.
- **Le deuxième circuit.** Deux branches sous 24 V : chaque voyant reçoit les 24 V, il grille (lampes rouges).
- **Le troisième circuit.** Deux branches sous 12 V : chaque voyant fonctionne seul.
- **Interprétation.** Le même voyant peut fonctionner ou griller selon le montage : il faut toujours savoir quelle tension reçoit chaque récepteur.

# Pièges classiques

> **Piège classique** : croire qu'en série la lampe la plus proche de la borne + reçoit plus de tension. L'ordre dans la boucle ne compte pas : deux lampes identiques en série sous 12 V reçoivent 6 V chacune, quel que soit leur ordre.

> **Piège n°2** : mélanger les deux lois. En série, ce sont les **tensions** qui s'additionnent ; en dérivation, ce sont les **intensités**. Avant de calculer, on repère le montage : un seul chemin ou plusieurs branches.

> **Piège n°3** : brancher l'ampèremètre comme un voltmètre. L'ampèremètre se place **dans** la boucle, en série ; le voltmètre se place **aux bornes** de l'appareil, en dérivation. Un ampèremètre branché en dérivation sur une pile crée un court-circuit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois lampes en série

**Difficulté : 1/5**

**Énoncé.** Trois lampes identiques sont branchées en série sur une alimentation de 12 V. Un ampèremètre placé juste après l'alimentation mesure 0,2 A.

1. Quelle intensité traverse chaque lampe ?
2. Quelle tension reçoit chaque lampe ?
3. Une lampe grille. Que se passe-t-il pour les deux autres ?

**Solution**

1. **Intensité.** En série, l'intensité est la même partout : 0,2 A dans chaque lampe.
2. **Tension.** Les trois tensions s'additionnent et sont égales : $12 \div 3 = 4$ V par lampe.
3. **Lampe grillée.** La boucle est coupée : le courant s'arrête et les trois lampes s'éteignent.

::: demonstration

**Données.** Alimentation : 12 V ; 3 lampes identiques en série ; intensité mesurée : 0,2 A.

**On cherche.** L'intensité et la tension de chaque lampe.

**Raisonnement.** Démonstration directe : on applique les deux lois du circuit en série, l'unicité de l'intensité et l'additivité des tensions.

**Étape 1, intensité.** Il n'y a qu'un seul chemin : les charges qui traversent l'ampèremètre traversent aussi chaque lampe. $I_1 = I_2 = I_3 = 0{,}2$ A.

**Étape 2, tension.** La loi d'additivité donne :

$$U = U_1 + U_2 + U_3 = 12 \text{ V}$$

Les lampes sont identiques : elles reçoivent la même tension, $U_1 = 12 \div 3 = 4$ V.

**Étape 3, vérification.** $4 + 4 + 4 = 12$ V ✓.

**Conclusion.** Chaque lampe est traversée par 0,2 A et reçoit 4 V ; une seule lampe grillée éteint tout le circuit.

:::

```python run
SUPPLY_V = 12
LAMPS = 3
CURRENT_A = 0.2


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


lamp_voltage = SUPPLY_V / LAMPS
print(f"intensité dans chaque lampe : {fr(CURRENT_A)} A")
print(f"tension de chaque lampe : {fr(lamp_voltage)} V")
print(f"contrôle : {LAMPS} × {fr(lamp_voltage)} = {fr(LAMPS * lamp_voltage)} V")
```

![Exercice 1 : trois lampes identiques en série sur une alimentation de 12 V ; la même intensité de 0,2 A traverse tout le circuit ; chaque lampe reçoit 4 V](img/cir-trois-lampes.svg)

**Sur le schéma.**

- **Le seul chemin.** Le courant de 0,2 A traverse l'ampèremètre puis les trois lampes, l'une après l'autre.
- **Les trois tensions.** 4 V + 4 V + 4 V font les 12 V de l'alimentation.
- **Interprétation.** En série, les lampes se partagent la tension et dépendent toutes les unes des autres.

## Exercice 2 — Le débit de charges

**Difficulté : 2/5**

1. Un fil transporte une charge de 6 C en 2 s. Calculer l'intensité du courant.
2. Les capteurs d'une machine consomment un courant de 0,5 A. Quelle charge traverse leur câble d'alimentation en une minute ?

**Solution**

1. On applique la relation de l'intensité :

   $$I = \frac{6}{2} = 3 \text{ A}$$

2. Une minute vaut 60 s. On isole la charge dans la relation $I = Q / t$ :

   $$Q = I \times t = 0{,}5 \times 60 = 30 \text{ C}$$

::: demonstration

**Données.** Question 1 : $Q = 6$ C, $t = 2$ s. Question 2 : $I = 0{,}5$ A, $t = 1$ min.

**Intensité.**

:::: calcul Intensité du courant dans le fil
- [3] On écrit la relation de l'intensité :

  $$I = \frac{Q}{t}$$

- [4] La charge est en coulombs et la durée en secondes : le résultat sera en ampères.
- [1] Application numérique :

  $$I = \frac{6}{2} = 3 \text{ A}$$

::::

**Charge transportée.**

:::: calcul Charge en une minute
- [3] On part de la même relation :

  $$I = \frac{Q}{t}$$

- [4] On multiplie les deux membres par $t$ : $Q = I \times t$.
- [4] On convertit la durée : 1 min = 60 s.
- [1] Application numérique :

  $$Q = 0{,}5 \times 60 = 30 \text{ C}$$

::::

**Conclusion.** Le courant du fil vaut 3 A ; en une minute, 30 C traversent le câble des capteurs.

:::

```python run
Q = 6          # charge qui traverse le fil, en C
t = 2          # durée, en s
print(f"intensité : I = {Q / t:.1f} A")
I_capteurs = 0.5     # intensité consommée par les capteurs, en A
duree = 60           # une minute, en s
print(f"charge en une minute : Q = {I_capteurs * duree:.0f} C")
```

![Charge transportée en fonction du temps : droite de pente 3 A passant par 6 C à 2 s, droite de pente 0,5 A passant par 30 C à 60 s](img/cir-graphe-ex1.svg)

**Sur le graphe.**

- **La droite orange.** Elle correspond à 3 A : la charge augmente de 3 C chaque seconde, 6 C au bout de 2 s.
- **La droite bleue.** Elle correspond aux capteurs, 0,5 A : 30 C au bout de 60 s.
- **Interprétation.** La charge est proportionnelle à la durée ; la pente de la droite est l'intensité.

## Exercice 3 — Trouver la valeur manquante

**Difficulté : 3/5**

1. Deux lampes différentes sont branchées en série sur une pile de 12 V. Un voltmètre mesure 7,5 V aux bornes de la lampe 1. Calculer la tension aux bornes de la lampe 2.
2. Deux lampes sont maintenant branchées en dérivation. Un ampèremètre mesure 0,5 A dans la branche principale et 0,3 A dans la branche de la lampe 1. Calculer l'intensité dans la branche de la lampe 2.

**Solution**

1. En série, les tensions s'additionnent : $12 = 7{,}5 + U_2$, donc :

   $$U_2 = 12 - 7{,}5 = 4{,}5 \text{ V}$$

2. En dérivation, les intensités s'additionnent : $0{,}5 = 0{,}3 + I_2$, donc :

   $$I_2 = 0{,}5 - 0{,}3 = 0{,}2 \text{ A}$$

::: demonstration

**Données.** Série : $U = 12$ V, $U_1 = 7{,}5$ V. Dérivation : $I = 0{,}5$ A, $I_1 = 0{,}3$ A.

**Tension de la lampe 2.**

:::: calcul Loi des tensions en série
- [3] On écrit la loi d'additivité des tensions :

  $$U = U_1 + U_2$$

- [4] On retranche $U_1$ aux deux membres : $U_2 = U - U_1$.
- [1] Application numérique :

  $$U_2 = 12 - 7{,}5 = 4{,}5 \text{ V}$$

::::

**Intensité dans la branche 2.**

:::: calcul Loi des intensités en dérivation
- [3] On écrit la loi d'additivité des intensités :

  $$I = I_1 + I_2$$

- [4] On retranche $I_1$ aux deux membres : $I_2 = I - I_1$.
- [1] Application numérique :

  $$I_2 = 0{,}5 - 0{,}3 = 0{,}2 \text{ A}$$

::::

**Vérification.** $7{,}5 + 4{,}5 = 12$ V ✓ et $0{,}3 + 0{,}2 = 0{,}5$ A ✓

**Conclusion.** La lampe 2 reçoit 4,5 V en série ; sa branche est traversée par 0,2 A en dérivation.

:::

```python run
U = 12        # tension de la pile, en V
U1 = 7.5      # tension mesurée sur la lampe 1, en V
print(f"série : U2 = {U - U1:.1f} V")
I = 0.5       # intensité dans la branche principale, en A
I1 = 0.3      # intensité dans la branche de la lampe 1, en A
print(f"dérivation : I2 = {I - I1:.1f} A")
```

![Montage en série sous 12 V avec 7,5 V mesurés sur la lampe 1, d'où 4,5 V sur la lampe 2 ; montage en dérivation avec 0,5 A dans la branche principale et 0,3 A dans la branche 1, d'où 0,2 A dans la branche 2](img/cir-graphe-ex2.svg)

**Sur le schéma.**

- **Le circuit de gauche.** Un seul chemin : la tension de la pile se partage, 7,5 V d'un côté, 4,5 V de l'autre.
- **Le circuit de droite.** Deux branches : le courant de 0,5 A se partage en 0,3 A et 0,2 A au nœud.
- **Interprétation.** Chaque fois, on connaît le total et une partie : l'autre partie est la différence.

## Exercice 4 — Le fusible d'une armoire

**Difficulté : 3/5**

**Énoncé.** Dans une armoire de commande, une alimentation de 24 V est protégée par un fusible de 1 A, placé dans la branche principale. Trois récepteurs sont branchés en dérivation : un voyant (0,05 A), un capteur (0,2 A) et une électrovanne (0,5 A).

1. Quelle tension reçoit chaque récepteur ?
2. Calculer l'intensité dans le fusible. Fond-il ?
3. Quelle charge traverse le fusible en une heure ?
4. On ajoute une deuxième électrovanne identique en dérivation. Le fusible tient-il ?

**Solution**

1. **Tension.** En dérivation, chaque branche reçoit la tension de l'alimentation : 24 V.
2. **Fusible.** $I = 0{,}05 + 0{,}2 + 0{,}5 = 0{,}75$ A, moins que 1 A : il ne fond pas.
3. **Charge.** $Q = 0{,}75 \times 3\,600 = 2\,700$ C.
4. **Deuxième électrovanne.** $I = 0{,}75 + 0{,}5 = 1{,}25$ A, plus que 1 A : le fusible fond.

::: demonstration

**Données.** Alimentation : 24 V ; fusible : 1 A dans la branche principale ; branches : 0,05 A, 0,2 A et 0,5 A ; durée : 1 h = 3 600 s.

**On cherche.** La tension de chaque récepteur, l'intensité dans le fusible et la charge transportée en une heure.

**Raisonnement.** Démonstration directe : on applique les lois de la dérivation, puis la relation $Q = I \times t$.

**Étape 1, tension.** Chaque branche est reliée directement aux bornes de l'alimentation : les trois récepteurs reçoivent 24 V.

**Étape 2, loi des nœuds.** L'intensité de la branche principale est la somme des intensités des branches :

$$I = 0{,}05 + 0{,}2 + 0{,}5 = 0{,}75 \text{ A}$$

Le fusible laisse passer jusqu'à 1 A : il tient.

**Étape 3, charge.** Une heure vaut 3 600 s :

$$Q = I \times t = 0{,}75 \times 3\,600 = 2\,700 \text{ C}$$

**Étape 4, nouvelle branche.** Une branche de plus ajoute son intensité : $I = 0{,}75 + 0{,}5 = 1{,}25$ A, au-dessus de 1 A.

**Conclusion.** Avec trois récepteurs, le fusible voit 0,75 A ; avec la deuxième électrovanne, 1,25 A, et il fond.

:::

```python run
FUSE_A = 1.0
BRANCH_CURRENTS_A = {"voyant": 0.05, "capteur": 0.2, "électrovanne": 0.5}
SECONDS_PER_HOUR = 3600
EXTRA_VALVE_A = 0.5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


total = sum(BRANCH_CURRENTS_A.values())
print(f"intensité dans le fusible : {fr(total)} A → {'fond' if total > FUSE_A else 'tient'}")
print(f"charge en une heure : {fr(total * SECONDS_PER_HOUR, 0)} C")
with_extra = total + EXTRA_VALVE_A
print(f"avec une deuxième électrovanne : {fr(with_extra)} A → {'fond' if with_extra > FUSE_A else 'tient'}")
```

![Exercice 4 : alimentation de 24 V, fusible de 1 A dans la branche principale ; trois branches en dérivation sous 24 V : voyant 0,05 A, capteur 0,2 A, électrovanne 0,5 A ; 0,75 A dans le fusible](img/cir-fusible.svg)

**Sur le schéma.**

- **Les trois branches.** Chacune reçoit les 24 V de l'alimentation et prend sa propre intensité.
- **La branche principale.** Elle porte la somme, 0,75 A, et c'est là qu'on place le fusible.
- **Interprétation.** Chaque récepteur ajouté en dérivation augmente l'intensité du fusible : au-delà de 1 A, il coupe tout.

## Exercice 5 — Un circuit mixte

**Difficulté : 4/5**

**Énoncé.** Une alimentation de 24 V alimente une lampe L1 placée dans la branche principale. Après L1, le circuit se partage en deux branches en dérivation : la lampe L2 dans l'une, la lampe L3 dans l'autre. On mesure : $U_1 = 9$ V aux bornes de L1, $I = 0{,}6$ A dans la branche principale et $I_2 = 0{,}25$ A dans la branche de L2.

1. Quelle intensité traverse L1 ?
2. Calculer la tension aux bornes de L2 et celle aux bornes de L3.
3. Calculer l'intensité dans la branche de L3.
4. Quelle charge traverse L3 en 10 minutes ?

**Solution**

1. **L1.** Elle est dans la branche principale : 0,6 A.
2. **Tensions.** Le bloc des deux branches est en série avec L1 : $24 - 9 = 15$ V ; L2 et L3, en dérivation, reçoivent chacune 15 V.
3. **L3.** $I_3 = 0{,}6 - 0{,}25 = 0{,}35$ A.
4. **Charge.** $Q = 0{,}35 \times 600 = 210$ C.

::: demonstration

**Données.** $U = 24$ V ; $U_1 = 9$ V ; $I = 0{,}6$ A ; $I_2 = 0{,}25$ A ; L2 et L3 en dérivation, ce bloc en série avec L1 ; durée 10 min.

**On cherche.** $I_1$, $U_2$, $U_3$, $I_3$ et la charge traversant L3.

**Raisonnement.** Démonstration directe : on traite le circuit en deux temps, d'abord la boucle série formée de L1 et du bloc en dérivation, puis l'intérieur du bloc.

**Étape 1, branche principale.** L1 est sur le seul chemin qui part de l'alimentation : $I_1 = I = 0{,}6$ A.

**Étape 2, loi des tensions.** Dans la boucle série, $U = U_1 + U_{\text{bloc}}$ :

$$U_{\text{bloc}} = 24 - 9 = 15 \text{ V}$$

Deux récepteurs en dérivation ont la même tension : $U_2 = U_3 = 15$ V.

**Étape 3, loi des nœuds.** Le courant de 0,6 A se partage entre les deux branches :

$$I_3 = I - I_2 = 0{,}6 - 0{,}25 = 0{,}35 \text{ A}$$

**Étape 4, charge.** 10 min = 600 s, donc $Q = 0{,}35 \times 600 = 210$ C.

**Conclusion.** L1 reçoit 9 V sous 0,6 A ; L2 et L3 reçoivent 15 V, sous 0,25 A et 0,35 A.

:::

```python run
SUPPLY_V = 24
LAMP_1_V = 9
MAIN_CURRENT_A = 0.6
LAMP_2_A = 0.25
DURATION_S = 10 * 60


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


block_voltage = SUPPLY_V - LAMP_1_V
lamp_3_current = MAIN_CURRENT_A - LAMP_2_A
print(f"I1 = {fr(MAIN_CURRENT_A)} A")
print(f"U2 = U3 = {fr(block_voltage, 0)} V")
print(f"I3 = {fr(lamp_3_current)} A ; charge en 10 min : {fr(lamp_3_current * DURATION_S, 0)} C")
```

![Exercice 5 : circuit mixte sous 24 V ; L1 dans la branche principale, 9 V et 0,6 A ; L2 et L3 en dérivation, 15 V chacune ; 0,25 A dans L2 et 0,35 A dans L3](img/cir-mixte.svg)

**Sur le schéma.**

- **La lampe L1.** Elle porte tout le courant, 0,6 A, et prend 9 V.
- **Le bloc L2, L3.** Il reçoit les 15 V restants ; le courant s'y partage en 0,25 A et 0,35 A.
- **Interprétation.** Un circuit mixte se lit par étapes : d'abord la boucle série, puis les branches en dérivation.

## Exercice 6 — La boucle de sécurité d'une presse

**Difficulté : 4/5**

Le circuit de commande d'une presse est alimenté en 24 V. Le contact de la porte de protection, le bouton d'arrêt d'urgence et le bouton de marche sont branchés **en série** avec la bobine KA, qui autorise le cycle de la presse. Un voyant « sous tension » est branché **en dérivation**, directement sur l'alimentation. Un contact fermé a une tension nulle à ses bornes.

![Circuit de commande d'une presse sous 24 V : contact de porte, arrêt d'urgence et bouton marche en série avec la bobine KA ; voyant « sous tension » en dérivation sur l'alimentation](img/cir-montage.svg)

1. La porte est fermée et les deux boutons sont fermés. Calculer la tension aux bornes de la bobine.
2. L'opérateur ouvre la porte. Que devient le courant dans la boucle de sécurité ? Et la tension aux bornes de la bobine ?
3. On branche un voltmètre aux bornes du contact de porte ouvert. Que mesure-t-il ?
4. Le voyant « sous tension » reste-t-il allumé ? Pourquoi câble-t-on les contacts de sécurité en série ?

**Solution**

1. La loi des tensions en série donne $24 = 0 + 0 + 0 + U_{KA}$, donc la bobine reçoit **24 V** : la presse peut faire son cycle.

2. Ouvrir le contact de porte coupe la boucle : l'intensité devient nulle dans **toute** la boucle de sécurité. La bobine n'est plus traversée par aucun courant : sa tension devient nulle, et la presse ne peut plus faire de cycle.

3. La loi des tensions reste vraie : $24 = U_{\text{porte}} + 0 + 0 + 0$. Le voltmètre mesure **24 V** aux bornes du contact ouvert : toute la tension se retrouve à l'endroit de la coupure.

4. Le voyant est dans une autre branche, reliée directement à l'alimentation : il reçoit toujours 24 V et reste allumé. Les contacts de sécurité sont en série parce qu'**un seul** contact ouvert suffit à couper la bobine : la porte, ou l'arrêt d'urgence, ou le bouton.

::: demonstration

**Données.** Source : 24 V ; contacts fermés : 0 V à leurs bornes ; bobine KA en série avec les trois contacts ; voyant en dérivation sur la source.

**Porte fermée.**

:::: calcul Tension de la bobine, porte fermée
- [3] On écrit la loi d'additivité des tensions dans la boucle de sécurité :

  $$U = U_{\text{porte}} + U_{\text{AU}} + U_{\text{marche}} + U_{KA}$$

- [4] Les trois contacts sont fermés : $U_{\text{porte}} = U_{\text{AU}} = U_{\text{marche}} = 0$ V.
- [1] La bobine reçoit toute la tension :

  $$U_{KA} = 24 - 0 - 0 - 0 = 24 \text{ V}$$

::::

**Porte ouverte.** La boucle est coupée : $I = 0$ A dans toute la boucle, et la bobine, que ne traverse plus aucun courant, a une tension nulle : $U_{KA} = 0$ V.

:::: calcul Tension du contact de porte ouvert
- [3] La loi d'additivité des tensions reste vraie :

  $$U = U_{\text{porte}} + U_{\text{AU}} + U_{\text{marche}} + U_{KA}$$

- [4] Les deux boutons sont fermés et la bobine a une tension nulle : $U_{\text{AU}} = U_{\text{marche}} = U_{KA} = 0$ V.
- [1] Le contact de porte ouvert reçoit toute la tension :

  $$U_{\text{porte}} = 24 - 0 - 0 - 0 = 24 \text{ V}$$

::::

**Voyant.** Il est en dérivation sur la source : sa tension vaut 24 V dans les deux cas.

**Conclusion.** Porte fermée, la bobine reçoit 24 V ; porte ouverte, le courant s'arrête dans toute la boucle, la bobine a 0 V et le contact ouvert a les 24 V, tandis que le voyant reste allumé.

:::

```python run
U_SOURCE = 24          # tension d'alimentation, en V
for porte_fermee in (True, False):
    boucle_fermee = porte_fermee          # l'arrêt d'urgence et la marche sont fermés
    U_KA = U_SOURCE if boucle_fermee else 0
    U_porte = U_SOURCE - U_KA             # loi des tensions : 24 = U_porte + 0 + 0 + U_KA
    etat = "fermée" if porte_fermee else "ouverte"
    print(f"porte {etat} : bobine {U_KA} V, contact de porte {U_porte} V, voyant {U_SOURCE} V")
```

![Tensions dans le circuit de la presse : porte fermée, 0 V sur les contacts et 24 V sur la bobine ; porte ouverte, 24 V sur le contact de porte et 0 V sur la bobine ; le voyant garde 24 V](img/cir-graphe-ex3.svg)

**Sur le schéma.**

- **Les barres de gauche.** Porte fermée : les 24 V sont sur la bobine KA.
- **Les barres de droite.** Porte ouverte : les 24 V passent sur le contact de porte, la bobine tombe à 0 V.
- **La barre orange.** Le voyant, en dérivation, garde 24 V dans les deux cas.
- **Interprétation.** Dans une boucle en série, la tension se retrouve toujours à l'endroit où la boucle est coupée : c'est ainsi qu'un électricien trouve le contact ouvert avec un voltmètre.

## Exercice 7 — La batterie de secours d'une armoire (exercice pivot : tenir 4 heures)

**Difficulté : 5/5**

**Énoncé.** En cas de coupure du réseau, une batterie de 24 V alimente l'armoire d'une ligne de production. Sa capacité est de 7 A·h : elle peut débiter 7 A pendant 1 h, c'est-à-dire fournir une charge de 7 × 3 600 C. Les récepteurs sont en dérivation : un automate (0,8 A), 6 capteurs (0,05 A chacun) et 2 voyants (0,1 A chacun). Le cahier des charges impose de tenir **4 heures**. Le service maintenance voudrait ajouter un écran de supervision (0,6 A). Une batterie de 12 A·h existe aussi.

![Exercice 7 : batterie de secours de 24 V et 7 A·h ; automate 0,8 A, 6 capteurs de 0,05 A, 2 voyants de 0,1 A et, peut-être, un écran de 0,6 A, tous en dérivation](img/cir-secours.svg)

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) ont un quotient constant : à intensité constante, la charge consommée est proportionnelle à la durée, $Q = I \times t$.

**Rappel.** [Isoler une inconnue](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : dans $Q = I \times t$, on divise les deux membres par $I$ pour obtenir $t = Q / I$.

1. Calculer la charge que peut fournir la batterie de 7 A·h.
2. Calculer l'intensité débitée sans l'écran, puis l'autonomie, en heures. Le cahier des charges est-il respecté ?
3. Même question avec l'écran.
4. Avec l'écran, la batterie de 12 A·h suffit-elle ? Conclure.

**Solution**

1. **Charge.** $Q = 7 \times 3\,600 = 25\,200$ C.
2. **Sans écran.** $I = 0{,}8 + 6 \times 0{,}05 + 2 \times 0{,}1 = 1{,}3$ A ; $t = 25\,200 / 1{,}3 \approx 19\,385$ s, soit environ 5,4 h : plus de 4 h, c'est respecté.
3. **Avec écran.** $I = 1{,}9$ A ; $t = 25\,200 / 1{,}9 \approx 13\,263$ s, soit environ 3,7 h : moins de 4 h.
4. **Grande batterie.** $Q = 12 \times 3\,600 = 43\,200$ C ; $t = 43\,200 / 1{,}9 \approx 22\,737$ s, soit environ 6,3 h : elle suffit.

**Décision : sans écran, garder la batterie de 7 A·h (environ 5,4 h) ; si l'on ajoute l'écran, passer à la batterie de 12 A·h (environ 6,3 h), car la petite ne tiendrait que 3,7 h.**

::: demonstration

**Données.** Batterie de 7 A·h ou de 12 A·h ; récepteurs en dérivation : 0,8 A, 6 × 0,05 A, 2 × 0,1 A, écran éventuel 0,6 A ; autonomie exigée : 4 h = 14 400 s.

**On cherche.** L'autonomie de chaque configuration et la batterie à choisir.

**Raisonnement.** Démonstration directe : la loi des nœuds donne l'intensité débitée ; la capacité donne la charge disponible ; la relation $Q = I \times t$ donne la durée.

**Étape 1, charge disponible.** 1 h = 3 600 s :

$$Q_7 = 7 \times 3\,600 = 25\,200 \text{ C}$$

**Étape 2, intensité sans écran.** Les intensités des branches s'additionnent :

$$I = 0{,}8 + 6 \times 0{,}05 + 2 \times 0{,}1 = 0{,}8 + 0{,}3 + 0{,}2 = 1{,}3 \text{ A}$$

On isole la durée dans $Q = I \times t$ :

$$t = \frac{Q}{I} = \frac{25\,200}{1{,}3} \approx 19\,385 \text{ s}$$

On divise par 3 600 : environ 5,4 h, plus que les 4 h exigées.

**Étape 3, avec l'écran.** $I = 1{,}3 + 0{,}6 = 1{,}9$ A :

$$t = \frac{25\,200}{1{,}9} \approx 13\,263 \text{ s}$$

soit environ 3,7 h : la batterie s'épuise avant 4 h.

**Étape 4, batterie de 12 A·h.** $Q_{12} = 43\,200$ C :

$$t = \frac{43\,200}{1{,}9} \approx 22\,737 \text{ s}$$

soit environ 6,3 h.

**Conclusion.** L'écran fait passer l'autonomie de 5,4 h à 3,7 h avec la petite batterie ; avec lui, il faut la batterie de 12 A·h.

:::

```python run
SECONDS_PER_HOUR = 3600
REQUIRED_HOURS = 4
PLC_A = 0.8
SENSORS = 6
SENSOR_A = 0.05
LAMPS = 2
LAMP_A = 0.1
SCREEN_A = 0.6
BATTERIES_AH = (7, 12)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


base = PLC_A + SENSORS * SENSOR_A + LAMPS * LAMP_A
for label, current in (("sans écran", base), ("avec écran", base + SCREEN_A)):
    for capacity in BATTERIES_AH:
        charge = capacity * SECONDS_PER_HOUR
        seconds = charge / current
        hours = seconds / SECONDS_PER_HOUR
        verdict = "tient" if hours >= REQUIRED_HOURS else "ne tient pas"
        print(f"{label}, {fr(current)} A, batterie {capacity} A·h ({charge} C) : "
              f"{fr(seconds, 0)} s ≈ {fr(hours)} h → {verdict} 4 h")
```

![Exercice 7 : charge restante dans la batterie en fonction du temps ; batterie de 7 A·h (25 200 C) vide après ≈ 5,4 h à 1,3 A et ≈ 3,7 h à 1,9 A ; batterie de 12 A·h (43 200 C) vide après ≈ 6,3 h à 1,9 A ; exigence : 4 h](img/cir-secours-graphe.svg)

**Sur le graphe.**

- **Les trois droites.** Chaque batterie se vide à vitesse constante : la pente est l'intensité débitée.
- **La ligne verticale à 4 h.** La droite orange, petite batterie avec écran, touche zéro avant elle.
- **Interprétation.** Ajouter un récepteur en dérivation, c'est augmenter l'intensité et donc raccourcir l'autonomie : il faut alors une batterie de plus grande capacité.

# Ce qu'il faut retenir

- Un circuit doit être une boucle fermée : une seule coupure arrête le courant partout dans la boucle.
- L'intensité se mesure en ampères avec un ampèremètre en série ; la tension en volts avec un voltmètre en dérivation.
- L'intensité est un débit de charges.
  - $\boldsymbol{I = \dfrac{Q}{t}}$
- En série : même intensité partout, les tensions s'additionnent.
  - $\boldsymbol{U = U_1 + U_2}$
- En dérivation : même tension pour chaque branche, les intensités s'additionnent.
  - $\boldsymbol{I = I_1 + I_2}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une intensité | $I = Q / t$ | Les formules |
| Calculer une charge | $Q = I \times t$, avec $t$ en secondes | Exercices 2 et 4 |
| Mesurer une intensité | ampèremètre en série | Ce que la notion représente |
| Mesurer une tension | voltmètre en dérivation | Ce que la notion représente |
| Partager une tension en série | récepteurs identiques : $U \div n$ chacun | Exercice 1 |
| Trouver une tension en série | $U_2 = U - U_1$ | Exercices 3 et 5 |
| Trouver une intensité en dérivation | $I_2 = I - I_1$ | Exercices 3 et 5 |
| Vérifier un fusible | somme des intensités des branches, comparée au calibre | Exercice 4 |
| Calculer l'autonomie d'une batterie | $Q$ = capacité × 3 600, puis $t = Q / I$ | Exercice 7 |
| Trouver un contact ouvert | la tension de la source est aux bornes de la coupure | Exercice 6 |

# Ressources et liens

- [Vidéos : circuits en série et en dérivation, 3ème (YouTube)](https://www.youtube.com/results?search_query=circuit+s%C3%A9rie+d%C3%A9rivation+3%C3%A8me)
- [Vidéos : lois des tensions et des intensités (YouTube)](https://www.youtube.com/results?search_query=loi+d%27additivit%C3%A9+des+tensions+intensit%C3%A9s+coll%C3%A8ge)
- [Vidéos : brancher un ampèremètre et un voltmètre (YouTube)](https://www.youtube.com/results?search_query=brancher+amp%C3%A8rem%C3%A8tre+voltm%C3%A8tre+coll%C3%A8ge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
