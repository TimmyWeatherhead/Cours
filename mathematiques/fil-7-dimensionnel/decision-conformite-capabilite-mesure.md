---
titre: Décider de la conformité et qualifier le moyen de mesure
niveau: avance
classe: BAC+2
tags: [but-gmp, métrologie, ISO 14253-1, décision de conformité, zone d'incertitude, capabilité de mesure, Cg, Cgk]
ordre: 5
resume: Une mesure n'est jamais seule, elle vient avec son incertitude U. La norme ISO 14253-1 impose de prouver la conformité en tenant compte de U, ce qui crée une zone d'incertitude autour de chaque limite. Le moyen de mesure se choisit avec la règle du 4:1 et se qualifie avec les indices Cg et Cgk.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [incertitude sur MMT](mmt-incertitude-mesure.md) (BUT) · [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) (fil 4) · **Sert à** : la réception des pièces, le litige avec un fournisseur, le choix du moyen de mesure ; [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

# Ce que la notion représente

## Une mesure près d'une limite

Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm pour une tolérance de 49,975 à 49,991 mm. Sans incertitude, la réponse est simple : il est dedans. Mais la [MMT](mmt-incertitude-mesure.md) annonce $U = 3{,}2$ µm. La vraie valeur peut donc aller de 49,9858 à 49,9922 mm, et 49,9922 dépasse la limite. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.

::: facile
Une pièce mesure presque la limite permise.
La mesure a un petit flou.
La pièce est peut-être bonne, peut-être mauvaise.
Il faut une **règle** pour décider.
:::

## La règle de la norme ISO 14253-1

La norme ISO 14253-1 tranche : une conformité doit être **prouvée**, en tenant compte de l'incertitude. La preuve revient à celui qui affirme. Le fournisseur qui livre doit prouver que ses pièces sont conformes ; le client qui refuse doit prouver qu'elles ne le sont pas. Autour de chaque limite apparaît une **zone d'incertitude** où personne ne peut rien prouver.

```mermaid
flowchart TB
    M["Résultat x<br/>avec son incertitude U"] --> Q{"Où tombe<br/>l'intervalle x ± U ?"}
    Q --> C["Tout entier dans<br/>la tolérance :<br/>conformité prouvée"]
    Q --> N["Tout entier hors<br/>de la tolérance :<br/>non-conformité prouvée"]
    Q --> I["À cheval sur<br/>une limite :<br/>zone d'incertitude"]
    I --> R["Mesurer mieux,<br/>ou appliquer<br/>une règle du contrat"]
```

::: facile
Une norme donne la règle.
Il faut **prouver** que la pièce est bonne.
On tient compte du flou de la mesure.
Celui qui affirme doit apporter la preuve.
:::

## Qualifier le moyen de mesure

Avant de décider, il faut un moyen de mesure assez fin. Trois outils répondent à cette question :

- la **règle du 4:1** compare la tolérance $T$ à l'incertitude $U$ ;
- l'indice $C_g$ vérifie que le moyen **répète** bien ses mesures ;
- l'indice $C_{gk}$ vérifie en plus que son **biais** reste petit.

::: facile
On vérifie d'abord l'appareil de mesure.
Son flou doit être petit à côté de la tolérance.
Il doit donner presque la même mesure à chaque fois.
Il doit aussi être juste.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| ISO 14253-1 | norme qui fixe la règle de décision | conformité prouvée avec $U$ |
| zone d'incertitude | bande de largeur $2U$ autour d'une limite | de 49,9718 à 49,9782 mm |
| conformité prouvée | $x \pm U$ tient dans la tolérance | 49,9840 ± 3,2 µm |
| non-conformité prouvée | $x \pm U$ reste hors de la tolérance | 49,9700 ± 3,2 µm |
| rapport $T/U$ | tolérance divisée par l'incertitude | 16 / 3,2 = 5 |
| $s_g$ | écart-type de mesures répétées sur un étalon | 0,4 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen de mesure, sans et avec le biais | 1,33 et 1,08 |
| étude R&R | part de la tolérance prise par la répétabilité et la reproductibilité | moins de 10 % : bon |

> **À retenir** : autour de chaque limite de tolérance, une bande de largeur $2U$ empêche toute décision prouvée. Dans cette bande, on ne tranche pas au jugé : on mesure mieux, ou l'on applique une règle écrite d'avance dans le contrat.

# Les formules

## La règle de décision

Soit $x$ le résultat, $U$ l'incertitude élargie et $[L_{\min} \,; L_{\max}]$ la tolérance. La conformité est prouvée si l'intervalle $[x - U \,; x + U]$ tient dans la tolérance :

$$L_{\min} + U \leq x \leq L_{\max} - U$$

La non-conformité est prouvée si l'intervalle reste tout entier dehors :

$$x + U < L_{\min} \quad \text{ou} \quad x - U > L_{\max}$$

Dans tous les autres cas, $x$ est dans la zone d'incertitude.

**Ce que cela représente.** Pour l'arbre Ø 50 g6 mesuré sur la MMT, $U = 3{,}2$ µm. La tolérance de 16 µm se réduit à une zone verte de 9,6 µm, de 49,9782 à 49,9878 mm, où la conformité est prouvée. Autour de chaque limite, une bande orange de 6,4 µm ne permet aucune décision. Au-delà, en rouge, la non-conformité est prouvée.

![Règle de décision ISO 14253-1 pour l'arbre Ø 50 g6 (49,975 à 49,991 mm) mesuré avec U = 3,2 µm : conformité prouvée entre 49,9782 et 49,9878 ; zones d'incertitude de 6,4 µm autour de chaque limite, où l'on ne peut rien prouver ; non-conformité prouvée sous 49,9718 et au-dessus de 49,9942](img/dec-zones.svg)

## La règle du 4:1

On n'engage un moyen de mesure que si la tolérance vaut au moins quatre fois son incertitude élargie :

$$\frac{T}{U} \geq 4$$

**Ce que cela représente.** Les deux bandes d'incertitude mangent chacune $U$ à l'intérieur de la tolérance. Il reste donc $T - 2U$ pour prouver la conformité, soit une part $1 - 2U/T$ de la tolérance. Avec $T/U = 10$, il reste 80 % ; avec $T/U = 4$, la moitié ; avec $T/U = 2$, plus rien : aucune pièce ne peut être prouvée conforme.

![Règle du 4:1 : plus le rapport T/U est grand, plus la part de la tolérance où l'on peut prouver la conformité est large ; T/U = 10 laisse 80 % de T, T/U = 5 (l'arbre g6 sur MMT) laisse 60 %, T/U = 4 laisse 50 %, T/U = 2 ne laisse plus rien](img/dec-tur.svg)

## Les indices $C_g$ et $C_{gk}$

On mesure 25 fois un étalon de valeur connue $x_{\text{réf}}$. On obtient la moyenne $\bar{x}$ et l'écart-type $s_g$. La méthode courante en entreprise réserve au moyen de mesure 20 % de la tolérance, et compare cette bande à la largeur $6 s_g$ des mesures :

$$C_g = \frac{0{,}2\,T}{6\,s_g}$$

L'indice $C_{gk}$ tient compte du biais $\bar{x} - x_{\text{réf}}$ : il compare la distance de la moyenne au bord le plus proche de la bande, $0{,}1\,T - |\bar{x} - x_{\text{réf}}|$, à la demi-largeur $3 s_g$ :

$$C_{gk} = \frac{0{,}1\,T - |\bar{x} - x_{\text{réf}}|}{3\,s_g}$$

Le seuil usuel est 1,33 pour les deux indices.

**Ce que cela représente.** La cloche violette des mesures doit tenir dans la bande verte de $0{,}2\,T$. Avec $s_g = 0{,}4$ µm, la cloche a une largeur de 2,4 µm pour une bande de 3,2 µm : $C_g = 1{,}33$. Mais la cloche est décalée de 0,3 µm vers la droite, et il ne reste que 1,3 µm jusqu'au bord, pour une demi-largeur de 1,2 µm : $C_{gk} = 1{,}08$.

![Capabilité du moyen de mesure : 25 mesures d'un étalon forment une cloche d'écart-type s_g = 0,4 µm, décalée du biais 0,3 µm ; la bande permise vaut 20 % de la tolérance, soit ± 1,6 µm ; Cg = 3,2 / 2,4 = 1,33 compare la bande à 6 s_g, Cgk = 1,3 / 1,2 = 1,08 compare la distance de la moyenne au bord le plus proche à 3 s_g](img/dec-cg.svg)

| Symbole | Signification | Exemple sur l'arbre Ø 50 g6 |
|---|---|---|
| $L_{\min}$, $L_{\max}$ | cotes limites | 49,975 et 49,991 mm |
| $T$ | tolérance, $L_{\max} - L_{\min}$ | 16 µm |
| $U$ | incertitude élargie du moyen de mesure | 3,2 µm |
| $T/U$ | rapport de la règle du 4:1 | 5 |
| $s_g$ | écart-type des mesures répétées sur un étalon | 0,4 µm |
| $\bar{x} - x_{\text{réf}}$ | biais du moyen de mesure | 0,3 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen, seuil 1,33 | 1,33 et 1,08 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Incertitude<br/>sur MMT (BUT)"] --> D["Décision de conformité,<br/>capabilité du moyen (BUT)"]
    T["Tolérances,<br/>cotes limites (2nde)"] --> D
    P["Capabilité<br/>du procédé (fil 4)"] --> D
    D --> G["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Ce cours referme la boucle commencée avec les [cotes limites](tolerances-cotes-limites.md) : le plan fixe une tolérance, la [MMT](mmt-incertitude-mesure.md) donne une mesure et son incertitude, et la règle de décision dit ce que l'on peut prouver. L'indice $C_g$ est le frère de l'indice $C_p$ de la [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) : même construction, même seuil 1,33, mais il juge la mesure au lieu de la fabrication.

Le biais de $C_{gk}$ se corrige par un étalonnage, souvent calculé par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) quand on étalonne sur plusieurs valeurs. Le dernier maillon, le [contrôle géométrique sur MMT](controle-geometrique-mmt.md), appliquera la même règle de décision à une tolérance de forme ou de position.

# Exemple travaillé

**Réception d'une série d'arbres Ø 50 g6.** La tolérance va de 49,975 à 49,991 mm, soit $T = 16$ µm. On mesure sur la MMT du cours précédent, avec $U = 3{,}2$ µm pour une mesure. Trois arbres donnent 49,9840 ; 49,9890 et 49,9700 mm. Le moyen convient-il, et que décider pour chaque arbre ?

**Étape 1, la règle du 4:1.**

$$\frac{T}{U} = \frac{16}{3{,}2} = 5 \geq 4$$

Le moyen convient.

**Étape 2, la zone de conformité prouvée.**

$$L_{\min} + U = 49{,}975 + 0{,}0032 = 49{,}9782 \text{ mm}$$

$$L_{\max} - U = 49{,}991 - 0{,}0032 = 49{,}9878 \text{ mm}$$

Un arbre est prouvé conforme si sa mesure est entre 49,9782 et 49,9878 mm.

**Étape 3, le premier arbre.** 49,9840 est entre 49,9782 et 49,9878 : conformité prouvée.

**Étape 4, le deuxième arbre.** 49,9890 est dans la tolérance, mais au-dessus de 49,9878 : il est dans la zone d'incertitude. On le mesure 4 fois et l'on garde la moyenne, 49,9890 mm. Le cours sur la MMT a montré qu'alors $U \approx 1{,}8$ µm :

$$L_{\max} - U = 49{,}991 - 0{,}0018 = 49{,}9892 \text{ mm}$$

49,9890 est sous 49,9892 : la conformité est maintenant prouvée.

**Étape 5, le troisième arbre.**

$$x + U = 49{,}9700 + 0{,}0032 = 49{,}9732 < 49{,}975$$

Même la valeur la plus haute possible reste sous la limite : non-conformité prouvée.

**Étape 6, la qualification du moyen.** Chaque trimestre, on mesure 25 fois un étalon : $s_g = 0{,}4$ µm et biais 0,3 µm.

$$C_g = \frac{0{,}2 \times 16}{6 \times 0{,}4} = \frac{3{,}2}{2{,}4} \approx 1{,}33$$

$$C_{gk} = \frac{0{,}1 \times 16 - 0{,}3}{3 \times 0{,}4} = \frac{1{,}3}{1{,}2} \approx 1{,}08$$

$C_g$ atteint juste le seuil, mais $C_{gk}$ est en dessous : le biais mange trop de marge. On fait réétalonner la machine, puis on refait l'étude. Cet étalon est une bague lisse mesurée par un programme simple : $s_g$ juge la machine seule, alors que le $U$ de 3,2 µm compte aussi le programme de série et la forme de l'arbre.

![Exemple : trois arbres Ø 50 g6 mesurés sur la MMT, U = 3,2 µm ; 49,9840 ± 3,2 µm tient dans la tolérance : conformité prouvée ; 49,9890 ± 3,2 µm déborde 49,991 : zone d'incertitude ; moyenne de 4 mesures, 49,9890 ± 1,8 µm, tient dedans : conformité prouvée ; 49,9700 ± 3,2 µm reste sous 49,975 : non-conformité prouvée](img/dec-graphe-ex.svg)

**Sur le graphe.** Chaque mesure est un point avec une barre de ± U. La barre verte du haut tient dans la zone verte. La barre orange déborde la limite 49,991 ; la même pièce mesurée 4 fois a une barre plus courte qui reste à gauche de la limite. La barre rouge du bas reste tout entière à gauche de 49,975.

# Pièges classiques

> **Piège classique** : décider avec la valeur mesurée seule. L'arbre mesuré 49,9890 mm est sous 49,991, mais avec $U = 3{,}2$ µm sa vraie valeur peut dépasser la limite. Une mesure « juste dans la tolérance » ne prouve rien sans son $U$.

> **Piège n°2** : confondre la règle du 4:1 et la capabilité du procédé. Le rapport $T/U$ juge la **mesure** ; l'indice $C_p$ juge la **fabrication**. Une machine-outil très capable ne rend pas une mesure plus juste, et un excellent instrument ne rend pas les pièces meilleures.

> **Piège n°3** : qualifier le moyen une seule fois, à sa mise en service. Le palpeur s'use, la température de la salle dérive, le logiciel change de version. On refait $C_g$ et $C_{gk}$ à intervalles fixes avec un étalon ; sinon, le $U$ annoncé ne veut plus rien dire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Classer une série

Un alésage Ø 50 H7 va de 50,000 à 50,025 mm. On le contrôle avec $U = 2$ µm. Quatre pièces mesurent 50,001 ; 50,012 ; 50,024 et 50,028 mm. Décider chaque pièce selon ISO 14253-1.

**Solution**

La zone de conformité prouvée va de :

$$L_{\min} + U = 50{,}000 + 0{,}002 = 50{,}002 \text{ mm}$$

à :

$$L_{\max} - U = 50{,}025 - 0{,}002 = 50{,}023 \text{ mm}$$

- 50,001 est sous 50,002, mais $50{,}001 + 0{,}002 = 50{,}003$ n'est pas sous 50,000 : zone d'incertitude.
- 50,012 est entre 50,002 et 50,023 : conformité prouvée.
- 50,024 est au-dessus de 50,023, mais $50{,}024 - 0{,}002 = 50{,}022$ n'est pas au-dessus de 50,025 : zone d'incertitude.
- $50{,}028 - 0{,}002 = 50{,}026$ est au-dessus de 50,025 : non-conformité prouvée.

Le programme suivant applique la règle aux quatre pièces :

```python run
L_MIN, L_MAX, U = 50.000, 50.025, 0.002

for x in (50.001, 50.012, 50.024, 50.028):
    if L_MIN + U <= x <= L_MAX - U:
        verdict = "conformité prouvée"
    elif x + U < L_MIN or x - U > L_MAX:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    print(f"{x:.3f} : {verdict}")
```

Il affiche les mêmes verdicts. Pour les deux pièces de la zone d'incertitude, on mesure plusieurs fois pour réduire $U$, ou l'on applique la règle prévue au contrat.

![Exercice 1 : alésage Ø 50 H7 (50,000 à 50,025 mm) contrôlé avec U = 2 µm ; zone de conformité prouvée de 50,002 à 50,023 ; 50,012 ± 2 : conforme prouvé ; 50,001 ± 2 et 50,024 ± 2 : zone d'incertitude ; 50,028 ± 2 reste au-dessus de 50,025 : non-conformité prouvée](img/dec-graphe-ex1.svg)

**Sur le graphe.** Les barres orange de 50,001 et 50,024 traversent chacune une limite. La barre verte de 50,012 est au milieu de la zone verte. La barre rouge de 50,028 commence à droite de la limite 50,025.

## Exercice 2 — Qualifier un pied à coulisse

On contrôle un épaulement de $80 \pm 0{,}1$ mm au pied à coulisse. Le [budget d'incertitude](incertitude-gum-budget.md) de ce pied à coulisse donne $U = 20$ µm.

1. Selon la règle du 4:1, le moyen convient-il ?
2. Une étude sur étalon donne $s_g = 6$ µm. Calculer $C_g$.

**Solution**

1. La tolérance vaut $T = 0{,}2$ mm, soit 200 µm :

$$\frac{T}{U} = \frac{200}{20} = 10 \geq 4$$

Le moyen convient pour cette cote large.

2. On calcule l'indice :

$$C_g = \frac{0{,}2 \times 200}{6 \times 6} = \frac{40}{36} \approx 1{,}11$$

$C_g$ est sous 1,33 : la répétabilité est insuffisante pour une qualification formelle. Pour atteindre 1,33, il faudrait $s_g \leq 40 / (6 \times 1{,}33) \approx 5$ µm. On peut former les opérateurs, fixer un protocole (trois mesures et leur moyenne) ou réserver le pied à coulisse aux cotes plus larges. Un même instrument peut convenir pour une cote et pas pour une autre : on le qualifie cote par cote.

![Exercice 2 : épaulement 80 ± 0,1 contrôlé au pied à coulisse ; 1. T = 200 µm et U = 20 µm : T/U = 10, 80 % de la tolérance reste utile ; 2. la bande de 20 % de T vaut 40 µm, la cloche des mesures 6 s_g = 36 µm : Cg = 1,11, sous 1,33](img/dec-graphe-ex2.svg)

**Sur le graphe.** À gauche, les bandes orange de ± U sont fines : 80 % de la tolérance reste utile. À droite, la cloche violette, large de 36 µm, remplit presque toute la bande verte de 40 µm : il ne reste pas assez de marge.

## Exercice 3 — Le litige avec le fournisseur (exercice pivot : réception des pièces)

Votre MMT, avec $U = 3{,}2$ µm, mesure un arbre Ø 50 g6 à 49,9710 mm, et vous le refusez. Le fournisseur le mesure avec son instrument, $U = 4$ µm, et trouve 49,9742 mm. Il conteste le refus.

1. Votre refus est-il prouvé ? Le fournisseur prouve-t-il la conformité ?
2. Les deux mesures se contredisent-elles ?
3. Comment sortir d'un litige où les deux mesures tombent dans la zone d'incertitude ?

![Exercice 3 : le même arbre Ø 50 g6 mesuré deux fois ; 1. chez vous, sur la MMT : 49,9710 mm, U = 3,2 µm ; 2. chez le fournisseur, au palmer d'atelier : 49,9742 mm, U = 4 µm](img/dec-litige.svg)

**Solution**

1. Votre mesure :

$$x + U = 49{,}9710 + 0{,}0032 = 49{,}9742 < 49{,}975$$

La non-conformité est prouvée. Le fournisseur doit, lui, prouver la conformité, donc avoir $x - U \geq 49{,}975$ :

$$x - U = 49{,}9742 - 0{,}004 = 49{,}9702 < 49{,}975$$

Il ne la prouve pas. Sa propre valeur, 49,9742, est même sous la limite. Avec $x + U = 49{,}9782$, son intervalle est à cheval sur la limite : sa mesure tombe dans la zone d'incertitude, et son incertitude plus grande joue contre lui.

2. Les deux mesures diffèrent de 3,2 µm. Deux mesures sont compatibles si leur écart ne dépasse pas l'incertitude de leur différence :

$$\sqrt{3{,}2^2 + 4^2} = \sqrt{26{,}24} \approx 5{,}1 \text{ µm}$$

3,2 µm est sous 5,1 µm : les deux mesures sont compatibles, elles ne se contredisent pas. Votre refus tient.

3. Si les deux mesures avaient été dans la zone d'incertitude, on aurait fait une mesure d'arbitrage avec un moyen plus précis, étalonné et raccordé, ou l'on aurait appliqué une règle écrite d'avance dans le contrat (ISO 14253-2 et ISO 14253-6). Leçon : connaître son incertitude, c'est savoir ce que l'on peut prouver.

![Exercice 3 : limite basse 49,975 ; votre MMT mesure 49,9710 avec U = 3,2 µm : l'intervalle s'arrête à 49,9742, sous la limite : non-conformité prouvée ; le fournisseur mesure 49,9742 avec U = 4 µm : son intervalle va de 49,9702 à 49,9782 et traverse la limite : il ne prouve rien](img/dec-graphe-ex3.svg)

**Sur le graphe.** Votre barre rouge reste tout entière dans la zone hors tolérance. La barre orange du fournisseur traverse la limite 49,975 : la moitié de son intervalle est hors tolérance, et il ne peut rien prouver.

# Ce qu'il faut retenir

- ISO 14253-1 : une conformité se prouve avec l'incertitude ; la preuve revient à celui qui affirme.
  - $\boldsymbol{L_{\min} + U \leq x \leq L_{\max} - U}$
- Autour de chaque limite, une zone d'incertitude de largeur $2U$ empêche toute décision prouvée : on mesure mieux, on ne discute pas.
- On n'engage un moyen de mesure que si la tolérance vaut au moins quatre fois son incertitude.
  - $\boldsymbol{T / U \geq 4}$
- Les indices de capabilité du moyen se calculent cote par cote et se refont à intervalles fixes ; seuil usuel 1,33.
  - $\boldsymbol{C_g = \dfrac{0{,}2\,T}{6\,s_g}}$
  - $\boldsymbol{C_{gk} = \dfrac{0{,}1\,T - |\bar{x} - x_{\text{réf}}|}{3\,s_g}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prouver une conformité | $L_{\min} + U \leq x \leq L_{\max} - U$ | Les formules |
| Prouver une non-conformité | $x + U < L_{\min}$ ou $x - U > L_{\max}$ | Les formules |
| Choisir un moyen de mesure | règle du 4:1 : $T/U \geq 4$ | Les formules |
| Qualifier un instrument | $C_g$ et $C_{gk} \geq 1{,}33$ | Les formules |
| Trancher près d'une limite | moyenne de plusieurs mesures, $U$ baisse | Exemple travaillé |
| Comparer deux mesures | écart $\leq \sqrt{U_1^2 + U_2^2}$ | Exercice 3 |
| Gérer un litige | mesure d'arbitrage ou règle du contrat | Exercice 3 |

# Ressources et liens

- [Vidéos : décision de conformité et incertitude de mesure (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9claration+de+conformit%C3%A9+incertitude+de+mesure+ISO+14253)
- [Vidéos : capabilité des moyens de mesure Cg Cgk (YouTube)](https://www.youtube.com/results?search_query=capabilit%C3%A9+moyen+de+mesure+Cg+Cgk)
- [ISO 14253-1, règles de décision pour prouver la conformité](https://www.iso.org/fr/standard/70137.html)
- [Wikipédia, analyse des systèmes de mesure (en anglais)](https://en.wikipedia.org/wiki/Measurement_system_analysis)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
