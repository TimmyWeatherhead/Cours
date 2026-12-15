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

## Exercice 1 — Le débit de charges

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

## Exercice 2 — Trouver la valeur manquante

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

## Exercice 3 — La boucle de sécurité d'une presse (exercice pivot : circuit de commande)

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
| Calculer une charge | $Q = I \times t$, avec $t$ en secondes | Exercice 1 |
| Mesurer une intensité | ampèremètre en série | Ce que la notion représente |
| Mesurer une tension | voltmètre en dérivation | Ce que la notion représente |
| Trouver une tension en série | $U_2 = U - U_1$ | Exercice 2 |
| Trouver une intensité en dérivation | $I_2 = I - I_1$ | Exercice 2 |
| Trouver un contact ouvert | la tension de la source est aux bornes de la coupure | Exercice 3 |

# Ressources et liens

- [Vidéos : circuits en série et en dérivation, 3ème (YouTube)](https://www.youtube.com/results?search_query=circuit+s%C3%A9rie+d%C3%A9rivation+3%C3%A8me)
- [Vidéos : lois des tensions et des intensités (YouTube)](https://www.youtube.com/results?search_query=loi+d%27additivit%C3%A9+des+tensions+intensit%C3%A9s+coll%C3%A8ge)
- [Vidéos : brancher un ampèremètre et un voltmètre (YouTube)](https://www.youtube.com/results?search_query=brancher+amp%C3%A8rem%C3%A8tre+voltm%C3%A8tre+coll%C3%A8ge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
