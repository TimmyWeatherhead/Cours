---
id: Timmy-MAT-DIM-DCON-001
titre: Décider de la conformité et qualifier le moyen de mesure
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, ISO 14253-1, décision de conformité, zone d'incertitude, capabilité de mesure, Cg, Cgk]
ordre: 5
resume: Une mesure n'est jamais seule, elle vient avec son incertitude U. La norme ISO 14253-1 impose de prouver la conformité en tenant compte de U, ce qui crée une zone d'incertitude autour de chaque limite. Le moyen de mesure se choisit avec la règle du 4:1 et se qualifie avec les indices Cg et Cgk.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [incertitude sur MMT](mmt-incertitude-mesure.md) (BUT) · [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) (fil 4) · **Sert à** : la réception des pièces, le litige avec un fournisseur, le choix du moyen de mesure ; [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 (semestre 1) et R2.08 (semestre 2) « Métrologie » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place de la décision de conformité et de la capabilité du moyen de mesure, n'a pas pu être relu) et compétence « Exploiter », niveau 2 (2e année) : « Utiliser les outils permettant d'évaluer les performances » ; repère : fiche F334 « Qualité - Maintenance » (semestre 3, intitulé seul relu) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Une mesure près d'une limite

<!-- zone-niveau mesure-pres-limite : Terminale → BAC+2 -->
::: niveau Terminale
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm. Le dessin permet toute cote comprise entre les cotes limites 49,975 mm et 49,991 mm. Si l'on oublie que la mesure n'est pas exacte, la réponse est simple : $49{,}975 \leq 49{,}989 \leq 49{,}991$, l'arbre est dans la tolérance.

- **Incertitude-type.** En physique-chimie, on a vu qu'une mesure refaite plusieurs fois varie, et qu'on accompagne le résultat d'une incertitude-type $u$. Pour la [MMT](mmt-incertitude-mesure.md), $u \approx 1{,}59$ µm.
- **Incertitude élargie.** En métrologie industrielle, on annonce plutôt $U = 2u = 2 \times 1{,}59 = 3{,}18$ µm, arrondi à $U = 3{,}2$ µm, soit 0,0032 mm, valeur gardée dans tout le cours : l'intervalle $[x - U \,; x + U]$ contient alors la vraie valeur avec une très forte probabilité (≈ 95 %).
- **Hors programme.** L'incertitude élargie n'est pas au programme du lycée : elle est vue en BUT, au cours sur le [budget d'incertitude](incertitude-gum-budget.md).

La vraie valeur de l'arbre est donc dans l'intervalle $[49{,}989 - 0{,}0032 \,; 49{,}989 + 0{,}0032]$, c'est-à-dire $[49{,}9858 \,; 49{,}9922]$.

Cet intervalle n'est pas inclus dans $[49{,}975 \,; 49{,}991]$, car $49{,}9922 > 49{,}991$ ; il n'est pas non plus entièrement en dehors. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
:::

::: niveau BAC+1
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm pour une tolérance de 49,975 à 49,991 mm. Sans incertitude, la réponse est simple : il est dedans.

Mais la [MMT](mmt-incertitude-mesure.md) annonce une incertitude élargie $U = k\,u_c$, avec l'incertitude-type composée $u_c \approx 1{,}59$ µm et le facteur d'élargissement $k = 2$, soit $U \approx 3{,}2$ µm.

Si l'erreur de mesure suit une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md), l'intervalle $[x - U \,; x + U]$ contient la vraie valeur avec une probabilité d'environ 95 %. Ici, il va de 49,9858 à 49,9922 mm, et 49,9922 dépasse la limite 49,991. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
:::

::: niveau BAC+2
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm pour une tolérance de 49,975 à 49,991 mm. Sans incertitude, la réponse est simple : il est dedans.

Mais la [MMT](mmt-incertitude-mesure.md) annonce $U = 3{,}2$ µm. La vraie valeur peut donc aller de 49,9858 à 49,9922 mm, et 49,9922 dépasse la limite. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
:::

::: facile
Une pièce mesure presque la limite permise.
La mesure a un petit flou.
La pièce est peut-être bonne, peut-être mauvaise.
Il faut une **règle** pour décider.
:::

## La règle de la norme ISO 14253-1

<!-- zone-niveau regle-iso-14253 : Terminale → BAC+2 -->
::: niveau Terminale
Pour trancher, l'industrie suit une norme, l'ISO 14253-1 : c'est une règle de métier, pas une notion du programme de mathématiques ou de physique-chimie. Elle dit qu'une conformité doit être **prouvée**, en tenant compte de l'incertitude.

On compare l'intervalle $[x - U \,; x + U]$ de la mesure à la tolérance $[49{,}975 \,; 49{,}991]$, avec $U = 0{,}0032$ mm :

- **Intervalle inclus dans la tolérance.** La conformité est prouvée. Un arbre mesuré 49,9840 mm donne $[49{,}9808 \,; 49{,}9872]$, tout entier entre 49,975 et 49,991.
- **Intervalle entièrement en dehors.** La non-conformité est prouvée. Un arbre mesuré 49,9700 mm donne $[49{,}9668 \,; 49{,}9732]$, tout entier sous 49,975.
- **Intervalle à cheval sur une limite.** Personne ne peut rien prouver. Ces mesures forment, autour de chaque limite, une bande de largeur $2U = 6{,}4$ µm, la **zone d'incertitude** : de 49,9718 à 49,9782 mm autour de 49,975.

La preuve revient à celui qui affirme. Le fournisseur qui livre doit prouver que ses pièces sont conformes ; le client qui refuse doit prouver qu'elles ne le sont pas.
:::

::: niveau BAC+1
La norme ISO 14253-1 tranche : une conformité doit être **prouvée**, en tenant compte de l'incertitude. On compare deux intervalles, $[x - U \,; x + U]$ et la tolérance $[L_{\min} \,; L_{\max}]$. Si le premier est inclus dans le second, la conformité est prouvée ; s'il est tout entier en dehors, la non-conformité est prouvée.

La preuve revient à celui qui affirme : le fournisseur qui livre doit prouver que ses pièces sont conformes ; le client qui refuse doit prouver qu'elles ne le sont pas.

Autour de chaque limite apparaît une **zone d'incertitude** de largeur $2U$ où personne ne peut rien prouver : pour l'arbre, de 49,9718 à 49,9782 mm autour de $L_{\min} = 49{,}975$ mm.
:::

::: niveau BAC+2
La norme ISO 14253-1 tranche : une conformité doit être **prouvée**, en tenant compte de l'incertitude. La preuve revient à celui qui affirme. Le fournisseur qui livre doit prouver que ses pièces sont conformes ; le client qui refuse doit prouver qu'elles ne le sont pas. Autour de chaque limite apparaît une **zone d'incertitude** où personne ne peut rien prouver.
:::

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

<!-- zone-niveau qualifier-moyen : Terminale → BAC+2 -->
::: niveau Terminale
Avant de décider, il faut un moyen de mesure assez fin. Trois outils de l'industrie répondent à cette question. Ils ne sont pas au programme du lycée et sont vus en BUT GMP, mais ils n'utilisent que des quotients, une moyenne et un écart type.

- **La règle du 4:1.** La tolérance $T = L_{\max} - L_{\min}$ doit valoir au moins 4 fois l'incertitude élargie $U$. Pour l'arbre, $T = 49{,}991 - 49{,}975 = 0{,}016$ mm, soit 16 µm, et $T/U = 16/3{,}2 = 5 \geq 4$ : la MMT convient.
- **L'étalon.** Pour juger le moyen, on mesure 25 fois un étalon, une pièce dont la cote est connue. Comme pour une série de mesures en physique-chimie, on calcule la moyenne et l'écart type des 25 valeurs : $s_g = 0{,}4$ µm.
- **La mesure, variable aléatoire.** On voit une mesure comme une variable aléatoire $X$ d'espérance $\mu$ et d'écart type $s_g$. En spécialité mathématiques, une variable aléatoire ne prend qu'un nombre fini de valeurs : c'est le cas ici, car l'appareil affiche la mesure arrondie à sa résolution (par exemple au dixième de micromètre), sur une plage limitée.
- **Bienaymé-Tchebychev.** L'inégalité de Bienaymé-Tchebychev, vue en terminale, donne $P(|X - \mu| \geq 3 s_g) \leq 1/9$ : $X$ tombe avec une probabilité d'au moins $8/9$ (≈ 0,89) dans $[\mu - 3 s_g \,; \mu + 3 s_g]$, de largeur $6 s_g = 2{,}4$ µm.
- **Presque toutes les mesures.** En pratique, presque toutes les mesures tombent dans cette bande. On le justifie avec la loi normale, qui n'est pas au programme de la spécialité de terminale : elle est vue après le bac, au cours sur la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md).
- **L'indice $C_g$ : le moyen répète-t-il bien ses mesures ?** On réserve au moyen 20 % de la tolérance, $0{,}2 \times 16 = 3{,}2$ µm, et l'on divise par la largeur de la bande : $C_g = 3{,}2/2{,}4 \approx 1{,}33$. Le seuil usuel 1,33 est atteint.
- **Le biais.** C'est l'écart entre la moyenne des 25 mesures et la cote connue de l'étalon, ici 0,3 µm : c'est la comparaison à une valeur de référence faite en physique-chimie.
- **L'indice $C_{gk}$ : le moyen est-il juste ?** Le biais rapproche la bande du bord de la zone réservée : la zone réservée s'étend de $3{,}2/2 = 1{,}6$ µm de part et d'autre de la cote de l'étalon, et il reste $1{,}6 - 0{,}3 = 1{,}3$ µm de marge d'un côté, pour une demi-bande de $3 s_g = 1{,}2$ µm. D'où $C_{gk} = 1{,}3/1{,}2 \approx 1{,}08$, sous 1,33.
:::

::: niveau BAC+1
Avant de décider, il faut un moyen de mesure assez fin. Trois outils répondent à cette question :

- la **règle du 4:1** compare la tolérance $T$ à l'incertitude élargie $U$ : pour l'arbre, $T/U = 16/3{,}2 = 5 \geq 4$ ;
- l'indice $C_g$ vérifie que le moyen **répète** bien ses mesures. On mesure 25 fois un étalon ; si les mesures suivent une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) d'écart type $s_g$, la largeur $6 s_g$ en contient ≈ 99,73 %. On la compare aux 20 % de la tolérance réservés au moyen ;
- l'indice $C_{gk}$ vérifie en plus que son **biais**, l'écart $\bar{x} - x_{\text{réf}}$ entre la moyenne des mesures et la valeur de l'étalon, reste petit.
:::

::: niveau BAC+2
Avant de décider, il faut un moyen de mesure assez fin. Trois outils répondent à cette question :

- la **règle du 4:1** compare la tolérance $T$ à l'incertitude $U$ ;
- l'indice $C_g$ vérifie que le moyen **répète** bien ses mesures ;
- l'indice $C_{gk}$ vérifie en plus que son **biais** reste petit.
:::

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
| $s_g$ | écart type de mesures répétées sur un étalon | 0,4 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen de mesure, sans et avec le biais | ≈ 1,33 et ≈ 1,08 |
| étude R&R | part de la tolérance prise par la répétabilité et la reproductibilité | moins de 10 % : bon |

> **À retenir** : autour de chaque limite de tolérance, une bande de largeur $2U$ empêche toute décision prouvée. Dans cette bande, on ne tranche pas au jugé : on mesure mieux, ou l'on applique une règle écrite d'avance dans le contrat.

# Les formules

## La règle de décision

Soit $x$ le résultat, $U$ l'incertitude élargie et $[L_{\min} \,; L_{\max}]$ la tolérance. La conformité est prouvée si l'intervalle $[x - U \,; x + U]$ tient dans la tolérance :

$$L_{\min} + U \leq x \leq L_{\max} - U$$

La non-conformité est prouvée si l'intervalle reste tout entier dehors :

$$x + U < L_{\min} \quad \text{ou} \quad x - U > L_{\max}$$

Dans tous les autres cas, $x$ est dans la zone d'incertitude.

**Ce que cela représente.**

- **Données.** Arbre Ø 50 g6, tolérance $[49{,}975\,;\,49{,}991]$, mesuré avec $U = 3{,}2$ µm.
- **Méthode.** On retire $U$ de chaque côté : $L_{\min} + U \leq x \leq L_{\max} - U$.
- **Résultat.** Conformité prouvée de 49,9782 à 49,9878 mm, soit $T - 2U = 16 - 2 \times 3{,}2 = 9{,}6$ µm.
- **Interprétation.** Autour de chaque limite, une bande orange de $2U = 6{,}4$ µm ne permet aucune décision. Au-delà, en rouge, la non-conformité est prouvée.

![Règle de décision ISO 14253-1 pour l'arbre Ø 50 g6 (49,975 à 49,991 mm) mesuré avec U = 3,2 µm : conformité prouvée entre 49,9782 et 49,9878 ; zones d'incertitude de 6,4 µm autour de chaque limite, où l'on ne peut rien prouver ; non-conformité prouvée sous 49,9718 et au-dessus de 49,9942](img/dec-zones.svg)

## La règle du 4:1

On n'engage un moyen de mesure que si la tolérance vaut au moins quatre fois son incertitude élargie :

$$\frac{T}{U} \geq 4$$

**Ce que cela représente.**

- **Données.** Une tolérance $T$ et une incertitude $U$.
- **Méthode.** Les deux bandes mangent chacune $U$ à l'intérieur : la part utile vaut $\dfrac{T - 2U}{T} = 1 - \dfrac{2U}{T}$.
- **Résultat.** $T/U = 10$ laisse 80 % ; $T/U = 4$, 50 % ; $T/U = 2$, 0 %.
- **Interprétation.** À 4:1, la moitié de la tolérance est déjà perdue dans les deux zones d'incertitude ; sous le 4:1, on en perd plus de la moitié ; à 2:1, aucune pièce ne peut être prouvée conforme.

![Règle du 4:1 : plus le rapport T/U est grand, plus la part de la tolérance où l'on peut prouver la conformité est large ; T/U = 10 laisse 80 % de T, T/U = 5 (l'arbre g6 sur MMT) laisse 60 %, T/U = 4 laisse 50 %, T/U = 2 ne laisse plus rien](img/dec-tur.svg)

## Les indices $C_g$ et $C_{gk}$

On mesure 25 fois un étalon de valeur connue $x_{\text{réf}}$. On obtient la moyenne $\bar{x}$ et l'écart type $s_g$. La méthode courante en entreprise réserve au moyen de mesure 20 % de la tolérance, et compare cette bande à la largeur $6 s_g$ des mesures :

$$C_g = \frac{0{,}2\,T}{6\,s_g}$$

L'indice $C_{gk}$ tient compte du biais $\bar{x} - x_{\text{réf}}$ : il compare la distance de la moyenne au bord le plus proche de la bande, $0{,}1\,T - |\bar{x} - x_{\text{réf}}|$, à la demi-largeur $3 s_g$ :

$$C_{gk} = \frac{0{,}1\,T - |\bar{x} - x_{\text{réf}}|}{3\,s_g}$$

Le seuil usuel est 1,33 pour les deux indices.

**Ce que cela représente.**

- **Données.** $T = 16$ µm, $s_g = 0{,}4$ µm, biais 0,3 µm.
- **Méthode.** On compare la bande à la cloche, puis la marge restante à la demi-cloche : $C_g = 0{,}2\,T / (6\,s_g) = 3{,}2 / 2{,}4$ et $C_{gk} = 1{,}3 / 1{,}2$.
- **Résultat.** $C_g \approx 1{,}33$ et $C_{gk} \approx 1{,}08$.
- **Interprétation.** La cloche tient dans la bande verte, mais, décalée de 0,3 µm, elle s'approche trop du bord droit.

![Capabilité du moyen de mesure : 25 mesures d'un étalon forment une cloche d'écart type s_g = 0,4 µm, décalée du biais 0,3 µm ; la bande permise vaut 20 % de la tolérance, soit ± 1,6 µm ; Cg = 3,2 / 2,4 ≈ 1,33 compare la bande à 6 s_g, Cgk = 1,3 / 1,2 ≈ 1,08 compare la distance de la moyenne au bord le plus proche à 3 s_g](img/dec-cg.svg)

| Symbole | Signification | Exemple sur l'arbre Ø 50 g6 |
|---|---|---|
| $L_{\min}$, $L_{\max}$ | cotes limites | 49,975 et 49,991 mm |
| $T$ | tolérance, $L_{\max} - L_{\min}$ | 16 µm |
| $U$ | incertitude élargie du moyen de mesure | 3,2 µm |
| $T/U$ | rapport de la règle du 4:1 | 5 |
| $s_g$ | écart type des mesures répétées sur un étalon | 0,4 µm |
| $\bar{x} - x_{\text{réf}}$ | biais du moyen de mesure | 0,3 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen, seuil 1,33 | ≈ 1,33 et ≈ 1,08 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Incertitude<br/>sur MMT (BUT)"] --> D["Décision de conformité,<br/>capabilité du moyen (BUT)"]
    T["Tolérances,<br/>cotes limites (2nde)"] --> D
    P["Capabilité<br/>du procédé (fil 4)"] --> D
    D --> G["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Ce cours referme la boucle commencée avec les [cotes limites](tolerances-cotes-limites.md) : le plan fixe une tolérance, la [MMT](mmt-incertitude-mesure.md) donne une mesure et son incertitude, et la règle de décision dit ce que l'on peut prouver.

L'indice $C_g$ est le frère de l'indice $C_p$ de la [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) : même construction, même seuil 1,33, mais il juge la mesure au lieu de la fabrication.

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

$$L_{\max} - U \approx 49{,}991 - 0{,}0018 = 49{,}9892 \text{ mm}$$

49,9890 est sous 49,9892 : la conformité est maintenant prouvée.

**Étape 5, le troisième arbre.**

$$x + U = 49{,}9700 + 0{,}0032 = 49{,}9732 < 49{,}975$$

Même la valeur la plus haute possible reste sous la limite : non-conformité prouvée.

**Étape 6, la qualification du moyen.** Chaque trimestre, on mesure 25 fois un étalon : $s_g = 0{,}4$ µm et biais 0,3 µm.

:::: calcul Indices du moyen de mesure
- [3] On écrit $C_g$ avec $T = 16$ µm et $s_g = 0{,}4$ µm :

  $$C_g = \frac{0{,}2 \times 16}{6 \times 0{,}4}$$

- [4] Le numérateur vaut 3,2 µm et le dénominateur 2,4 µm.
- [2] On divise :

  $$C_g = \frac{3{,}2}{2{,}4} \approx 1{,}33$$

- [3] On écrit $C_{gk}$ avec le biais 0,3 µm :

  $$C_{gk} = \frac{0{,}1 \times 16 - 0{,}3}{3 \times 0{,}4}$$

- [4] Le numérateur vaut $1{,}6 - 0{,}3 = 1{,}3$ µm et le dénominateur 1,2 µm.
- [1] Résultat :

  $$C_g \approx 1{,}33 \qquad C_{gk} = \frac{1{,}3}{1{,}2} \approx 1{,}08$$

::::

$C_g$ atteint juste le seuil, mais $C_{gk}$ est en dessous : le biais mange trop de marge. On fait réétalonner la machine, puis on refait l'étude.

Cet étalon est une bague lisse mesurée par un programme simple : $s_g$ juge la machine seule, alors que le $U$ de 3,2 µm compte aussi le programme de série et la forme de l'arbre.

![Exemple : trois arbres Ø 50 g6 mesurés sur la MMT, U = 3,2 µm ; 49,9840 ± 3,2 µm tient dans la tolérance : conformité prouvée ; 49,9890 ± 3,2 µm déborde 49,991 : zone d'incertitude ; moyenne de 4 mesures, 49,9890 ± U avec U ≈ 1,8 µm, tient dedans : conformité prouvée ; 49,9700 ± 3,2 µm reste sous 49,975 : non-conformité prouvée](img/dec-graphe-ex.svg)

**Sur le graphe.**

- **Barres.** Chaque mesure est un point avec une barre de $\pm U$.
- **Barre verte du haut.** Elle tient dans la zone verte.
- **Barre orange.** Elle déborde la limite 49,991 ; la même pièce mesurée 4 fois a une barre plus courte, qui reste à gauche de la limite.
- **Barre rouge du bas.** Elle reste tout entière à gauche de 49,975.
- **Interprétation.** Réduire $U$ suffit parfois à sortir une pièce de la zone d'incertitude.

# Pièges classiques

> **Piège classique** : décider avec la valeur mesurée seule. L'arbre mesuré 49,9890 mm est sous 49,991, mais avec $U = 3{,}2$ µm sa vraie valeur peut dépasser la limite. Une mesure « juste dans la tolérance » ne prouve rien sans son $U$.

> **Piège n°2** : confondre la règle du 4:1 et la capabilité du procédé. Le rapport $T/U$ juge la **mesure** ; l'indice $C_p$ juge la **fabrication**. Une machine-outil très capable ne rend pas une mesure plus juste, et un excellent instrument ne rend pas les pièces meilleures.

> **Piège n°3** : qualifier le moyen une seule fois, à sa mise en service. Le palpeur s'use, la température de la salle dérive, le logiciel change de version. On refait $C_g$ et $C_{gk}$ à intervalles fixes avec un étalon ; sinon, le $U$ annoncé ne veut plus rien dire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois instruments pour une cote

**Difficulté : 1/5**

**Énoncé.** On doit contrôler une longueur de $40 \pm 0{,}05$ mm. L'atelier dispose de trois instruments :

- **Pied à coulisse.** $U = 20$ µm ;
- **Micromètre.** $U = 4$ µm ;
- **Comparateur sur support.** $U = 30$ µm.

1. Calculer la tolérance $T$ en µm, puis le rapport $T/U$ de chaque instrument.
2. Quels instruments respectent la règle du 4:1 ?
3. Quelle part de la tolérance reste utile avec chacun ?

**Solution**

1. **Rapports.** $T = 100$ µm ; $T/U$ vaut 5 pour le pied à coulisse, 25 pour le micromètre et environ 3,3 pour le comparateur.
2. **Règle du 4:1.** Le pied à coulisse et le micromètre conviennent ; le comparateur est refusé.
3. **Part utile.** $1 - 2U/T$ vaut 60 % pour le pied à coulisse, 92 % pour le micromètre et 40 % pour le comparateur.

::: demonstration

**Données.** Cote $40 \pm 0{,}05$ mm ; $U$ = 20, 4 et 30 µm.

**On cherche.** $T/U$ et la part utile $1 - 2U/T$ pour chaque instrument.

**Raisonnement.** Démonstration directe : on applique la règle du 4:1, puis la formule de la part utile.

**Étape 1, la tolérance.** C'est l'écart entre les deux cotes limites :

$$T = 40{,}05 - 39{,}95 = 0{,}1 \text{ mm} = 100 \text{ µm}$$

**Étape 2, les rapports.** On divise la tolérance par chaque incertitude :

$$\frac{100}{20} = 5 \geq 4 \qquad \frac{100}{4} = 25 \geq 4 \qquad \frac{100}{30} \approx 3{,}3 < 4$$

**Étape 3, la part utile.** Les deux zones d'incertitude mangent $2U$ :

$$1 - \frac{40}{100} = 0{,}60 \qquad 1 - \frac{8}{100} = 0{,}92 \qquad 1 - \frac{60}{100} = 0{,}40$$

**Conclusion.** Le pied à coulisse et le micromètre sont acceptés ; le comparateur, avec 3,3:1, perdrait 60 % de la tolérance dans les zones d'incertitude.

:::

```python run
TOLERANCE_UM = 100
MIN_RATIO = 4
INSTRUMENTS_UM = {"pied à coulisse": 20, "micromètre": 4, "comparateur": 30}


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


for name, expanded in INSTRUMENTS_UM.items():
    ratio = TOLERANCE_UM / expanded
    useful = 1 - 2 * expanded / TOLERANCE_UM
    verdict = "accepté" if ratio >= MIN_RATIO else "refusé"
    print(f"{name} : T/U = {fr(ratio)}, part utile {useful:.0%}, {verdict}".replace("%", " %"))
```

![Exercice 1 : tolérance 40 ± 0,05 mm, T = 100 µm ; pied à coulisse U = 20 µm, T/U = 5, part utile 60 % ; micromètre U = 4 µm, T/U = 25, part utile 92 % ; comparateur U = 30 µm, T/U ≈ 3,3, part utile 40 %, refusé](img/dec-instruments.svg)

**Sur le graphe.**

- **Barres.** Chacune représente la tolérance de 100 µm pour un instrument.
- **Parties orange.** Ce sont les deux zones d'incertitude, de largeur $U$ de chaque côté à l'intérieur.
- **Parties vertes.** C'est la part où la conformité peut être prouvée.
- **Interprétation.** Plus $U$ est grand, plus la zone verte rétrécit : sous le 4:1, elle ne fait plus que la moitié de la tolérance.

## Exercice 2 — Classer une série

**Difficulté : 2/5**

Un alésage Ø 50 H7 va de 50,000 à 50,025 mm. On le contrôle avec $U = 2$ µm. Quatre pièces mesurent 50,001 ; 50,012 ; 50,024 et 50,028 mm. Décider chaque pièce selon ISO 14253-1.

**Solution**

La pièce à 50,012 mm est prouvée conforme ; celle à 50,028 mm est prouvée non conforme ; celles à 50,001 et 50,024 mm sont dans la zone d'incertitude. Pour ces deux-là, on mesure plusieurs fois pour réduire $U$, ou l'on applique la règle prévue au contrat.

::: demonstration

**Données.** $L_{\min} = 50{,}000$, $L_{\max} = 50{,}025$, $U = 0{,}002$ mm ; mesures 50,001 ; 50,012 ; 50,024 ; 50,028 mm.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule les bornes de la zone prouvée, puis on place chaque mesure.

La zone de conformité prouvée commence à :

$$L_{\min} + U = 50{,}000 + 0{,}002 = 50{,}002 \text{ mm}$$

Elle finit à :

$$L_{\max} - U = 50{,}025 - 0{,}002 = 50{,}023 \text{ mm}$$

Cas de 50,001 : sous 50,002, mais l'intervalle remonte au-dessus de la limite basse.

$$50{,}001 + 0{,}002 = 50{,}003 > 50{,}000$$

Cas de 50,012 : il est entre les deux bornes.

$$50{,}002 \leq 50{,}012 \leq 50{,}023$$

Cas de 50,024 : au-dessus de 50,023, mais l'intervalle redescend sous la limite haute.

$$50{,}024 - 0{,}002 = 50{,}022 < 50{,}025$$

Cas de 50,028 : même le bas de l'intervalle dépasse la limite haute.

$$50{,}028 - 0{,}002 = 50{,}026 > 50{,}025$$

**Conclusion.** 50,012 : conformité prouvée ; 50,028 : non-conformité prouvée ; 50,001 et 50,024 : zone d'incertitude.

:::

```python run
L_MIN, L_MAX = 50.000, 50.025  # mm
U = 0.002  # mm
MEASUREMENTS = (50.001, 50.012, 50.024, 50.028)  # mm

for value in MEASUREMENTS:
    if L_MIN + U <= value <= L_MAX - U:
        verdict = "conformité prouvée"
    elif value + U < L_MIN or value - U > L_MAX:
        verdict = "non-conformité prouvée"
    else:
        verdict = "zone d'incertitude"
    print(f"{value:.3f} : {verdict}")
```

![Exercice 2 : alésage Ø 50 H7 (50,000 à 50,025 mm) contrôlé avec U = 2 µm ; zone de conformité prouvée de 50,002 à 50,023 ; 50,012 ± 2 : conforme prouvé ; 50,001 ± 2 et 50,024 ± 2 : zone d'incertitude ; 50,028 ± 2 reste au-dessus de 50,025 : non-conformité prouvée](img/dec-graphe-ex1.svg)

**Sur le graphe.**

- **Barres orange.** Celles de 50,001 et 50,024 traversent chacune une limite.
- **Barre verte.** Celle de 50,012 est au milieu de la zone verte.
- **Barre rouge.** Celle de 50,028 commence à droite de la limite 50,025.
- **Interprétation.** Le verdict dépend de la barre entière, pas du point seul.

## Exercice 3 — Qualifier un pied à coulisse

**Difficulté : 3/5**

On contrôle un épaulement de $80 \pm 0{,}1$ mm au pied à coulisse. Le [budget d'incertitude](incertitude-gum-budget.md) de ce pied à coulisse donne $U = 20$ µm.

1. Selon la règle du 4:1, le moyen convient-il ?
2. Une étude sur étalon donne $s_g = 6$ µm. Calculer $C_g$.

**Solution**

1. $T/U = 10$ : le moyen convient pour cette cote large.
2. $C_g \approx 1{,}11$, sous 1,33 : la répétabilité est insuffisante pour une qualification formelle. Pour atteindre 1,33, il faudrait $s_g \leq 40/(6 \times 1{,}33) \approx 5{,}0$ µm.

On peut former les opérateurs, fixer un protocole (trois mesures et leur moyenne) ou réserver le pied à coulisse aux cotes plus larges. Un même instrument peut convenir pour une cote et pas pour une autre : on le qualifie cote par cote.

::: demonstration

**Données.** Cote $80 \pm 0{,}1$ mm ; $U = 20$ µm ; $s_g = 6$ µm.

**Raisonnement.** Démonstration directe : on applique la règle du 4:1, puis la définition de $C_g$, puis on résout une inéquation.

La tolérance vaut le double de 0,1 mm :

$$T = 0{,}2 \text{ mm} = 200 \text{ µm}$$

On calcule le rapport de la règle du 4:1 :

$$\frac{T}{U} = \frac{200}{20} = 10 \geq 4$$

On calcule l'indice de répétabilité :

$$C_g = \frac{0{,}2\,T}{6\,s_g} = \frac{0{,}2 \times 200}{6 \times 6} = \frac{40}{36} \approx 1{,}11$$

Pour atteindre le seuil, on résout $C_g \geq 1{,}33$ en isolant $s_g$ :

$$\frac{0{,}2\,T}{6\,s_g} \geq 1{,}33$$

Comme $s_g > 0$, on multiplie les deux membres par $s_g$, puis on les divise par $6 \times 1{,}33 > 0$ : le sens de l'inégalité ne change pas.

$$s_g \leq \frac{0{,}2\,T}{6 \times 1{,}33}$$

On remplace $0{,}2\,T$ par 40 µm :

$$s_g \leq \frac{40}{6 \times 1{,}33} \approx 5{,}0 \text{ µm}$$

**Conclusion.** $T/U = 10$ : le moyen convient ; mais $C_g \approx 1{,}11 < 1{,}33$, et il faudrait $s_g \leq 40/(6 \times 1{,}33) \approx 5{,}0$ µm.

:::

```python run
TOLERANCE = 200  # µm
EXPANDED_UNCERTAINTY = 20  # µm
GAUGE_STD_DEV = 6  # µm, s_g
GAUGE_SHARE = 0.2  # part de la tolérance réservée au moyen
SPREAD_WIDTH = 6  # largeur 6 s_g
CG_THRESHOLD = 1.33

ratio = TOLERANCE / EXPANDED_UNCERTAINTY
print(f"T/U = {ratio:.0f}")
gauge_band = GAUGE_SHARE * TOLERANCE
c_g = gauge_band / (SPREAD_WIDTH * GAUGE_STD_DEV)
print(f"Cg = {c_g:.2f}")
max_std_dev = gauge_band / (SPREAD_WIDTH * CG_THRESHOLD)
print(f"s_g maximal pour Cg = 1,33 : {max_std_dev:.1f} µm")
```

![Exercice 3 : épaulement 80 ± 0,1 contrôlé au pied à coulisse ; 1. T = 200 µm et U = 20 µm : T/U = 10, 80 % de la tolérance reste utile ; 2. la bande de 20 % de T vaut 40 µm, la cloche des mesures 6 s_g = 36 µm : Cg ≈ 1,11, sous 1,33](img/dec-graphe-ex2.svg)

**Sur le graphe.**

- **À gauche.** Les bandes orange de $\pm U$ sont fines : 80 % de la tolérance reste utile.
- **À droite.** La cloche violette, large de 36 µm, remplit presque toute la bande verte de 40 µm.
- **Interprétation.** Le moyen convient pour l'incertitude, mais il ne laisse pas assez de marge de répétabilité.

## Exercice 4 — Un comparateur capable mais décalé

**Difficulté : 3/5**

**Énoncé.** Une cote de $20 \pm 0{,}02$ mm, soit $T = 40$ µm, est contrôlée au comparateur. On mesure 10 fois une cale étalon de 20,000 mm ; les écarts lus, en µm, valent : 1 ; 2 ; 0 ; 1 ; 3 ; 2 ; 1 ; 2 ; 1 ; 2.

1. Calculer le biais moyen et l'écart type $s_g$.
2. Calculer $C_g$ et $C_{gk}$. Le moyen est-il capable ?
3. Que devient $C_{gk}$ si l'on corrige le biais en réglant le zéro du comparateur ?

**Solution**

1. **Biais et dispersion.** Le biais moyen vaut $15 / 10 = 1{,}5$ µm, et $s_g = \sqrt{6{,}5 / 9} \approx 0{,}85$ µm.
2. **Indices.** $C_g = 8 / (6 \times 0{,}85) \approx 1{,}57$ et $C_{gk} = (4 - 1{,}5) / (3 \times 0{,}85) \approx 0{,}98$. La dispersion est bonne, mais le biais fait tomber $C_{gk}$ sous 1,33 : le moyen n'est pas capable en l'état.
3. **Après réglage.** Sans biais, $C_{gk} = 4 / (3 \times 0{,}85) \approx 1{,}57$, égal à $C_g$ : le moyen devient capable.

::: demonstration

**Données.** $T = 40$ µm ; 10 écarts à l'étalon : 1 ; 2 ; 0 ; 1 ; 3 ; 2 ; 1 ; 2 ; 1 ; 2 µm.

**On cherche.** Le biais, $s_g$, $C_g$ et $C_{gk}$, avant et après réglage.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de la série, puis on applique les formules des indices.

**Étape 1, le biais.** La somme des écarts vaut 15 µm :

$$\bar{x} - x_{\text{réf}} = \frac{15}{10} = 1{,}5 \text{ µm}$$

**Étape 2, l'écart type.** Les écarts à 1,5 valent ± 0,5 huit fois et ± 1,5 deux fois. La somme des carrés vaut $8 \times 0{,}25 + 2 \times 2{,}25 = 6{,}5$ :

$$s_g = \sqrt{\frac{6{,}5}{9}} \approx 0{,}85 \text{ µm}$$

**Étape 3, les indices.** La bande vaut $0{,}2\,T = 8$ µm, sa demi-largeur $0{,}1\,T = 4$ µm :

$$C_g = \frac{8}{6 \times 0{,}85} \approx 1{,}57 \qquad C_{gk} = \frac{4 - 1{,}5}{3 \times 0{,}85} \approx 0{,}98$$

**Étape 4, après réglage.** Le biais devient nul :

$$C_{gk} = \frac{4 - 0}{3 \times 0{,}85} \approx 1{,}57 \geq 1{,}33$$

**Conclusion.** Le comparateur disperse peu, $C_g \approx 1{,}57$, mais son biais de 1,5 µm le rend non capable, $C_{gk} \approx 0{,}98$ ; un réglage du zéro suffit à le rendre capable.

:::

```python run
from statistics import mean, stdev

TOLERANCE_UM = 40
BAND_SHARE = 0.2
THRESHOLD = 1.33
OFFSETS_UM = [1, 2, 0, 1, 3, 2, 1, 2, 1, 2]


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


bias = mean(OFFSETS_UM)
deviation = stdev(OFFSETS_UM)
cg = BAND_SHARE * TOLERANCE_UM / (6 * deviation)


def cgk(current_bias):
    return (BAND_SHARE / 2 * TOLERANCE_UM - abs(current_bias)) / (3 * deviation)


print(f"biais {fr(bias, 1)} µm, s_g ≈ {fr(deviation)} µm")
print(f"Cg ≈ {fr(cg)}, Cgk ≈ {fr(cgk(bias))}")
capable = cg >= THRESHOLD and cgk(bias) >= THRESHOLD
print("moyen capable" if capable else "moyen non capable en l'état")
print(f"après réglage du zéro : Cgk ≈ {fr(cgk(0))}")
```

![Exercice 4 : 10 mesures d'une cale étalon ; écarts 0 à 3 µm, biais moyen 1,5 µm, écart type s_g ≈ 0,85 µm ; bande permise ± 4 µm (20 % de T = 40 µm) ; Cg ≈ 1,57 ; Cgk ≈ 0,98 car la cloche décalée de 1,5 µm s'approche du bord ; après réglage, Cgk ≈ 1,57](img/dec-comparateur.svg)

**Sur le graphe.**

- **Bande verte.** C'est la bande permise au moyen de mesure, ± 4 µm autour de la valeur de l'étalon.
- **Points bleus.** Ce sont les dix écarts lus ; la cloche bleue a pour écart type 0,85 µm.
- **Flèche orange.** Elle montre le biais de 1,5 µm qui rapproche la cloche du bord droit.
- **Cloche violette.** Après réglage du zéro, la cloche est centrée : elle a deux fois plus de marge de chaque côté.
- **Interprétation.** $C_g$ juge la largeur de la cloche, $C_{gk}$ sa place : un biais se corrige souvent par un simple réglage.

## Exercice 5 — Le risque d'accepter près de la limite

**Difficulté : 4/5**

**Énoncé.** L'arbre Ø 50 g6 a pour limite haute 49,991 mm. La MMT a une incertitude élargie $U = 3{,}2$ µm, soit une incertitude-type $u = U/2 = 1{,}6$ µm. On admet que la valeur vraie suit une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) centrée sur le résultat $x$, d'écart type $u$.

1. Un arbre mesure 49,990 mm, 1 µm sous la limite. Quelle est la probabilité que sa valeur vraie dépasse la limite ?
2. Même question pour un arbre mesuré à 49,9878 mm, à $U$ de la limite.
3. Quelle valeur maximale faut-il accepter pour que ce risque reste sous 0,1 % ?

**Solution**

1. **À 1 µm.** $z = 1 / 1{,}6 = 0{,}625$ et $P(Z > 0{,}625) \approx 27$ % : accepter cet arbre, c'est parier à une chance sur quatre qu'il est mauvais.
2. **À $U$.** $z = 3{,}2 / 1{,}6 = 2$ et $P(Z > 2) \approx 2{,}3$ % : c'est le risque maximal que laisse la règle de la norme ISO 14253-1.
3. **Risque 0,1 %.** Il faut $z \geq 3{,}09$, soit $x \leq 49{,}991 - 3{,}09 \times 0{,}0016 \approx 49{,}9861$ mm.

::: demonstration

**Données.** $L_{\max} = 49{,}991$ mm ; $u = 1{,}6$ µm ; résultats 49,990 et 49,9878 mm ; risque visé 0,1 %.

**On cherche.** $P(\text{valeur vraie} > L_{\max})$ pour chaque résultat, puis la limite d'acceptation pour 0,1 %.

**Raisonnement.** Démonstration directe : on centre et on réduit la distance à la limite, puis on lit la loi normale centrée réduite.

**Étape 1, l'arbre à 49,990.** La distance à la limite vaut 1 µm :

$$z = \frac{49{,}991 - 49{,}990}{0{,}0016} = 0{,}625 \qquad P(Z > 0{,}625) \approx 0{,}266$$

**Étape 2, l'arbre à 49,9878.** La distance vaut 3,2 µm, soit $U = 2u$ :

$$z = \frac{3{,}2}{1{,}6} = 2 \qquad P(Z > 2) \approx 0{,}023$$

**Étape 3, la limite pour 0,1 %.** On cherche $z$ tel que $P(Z > z) = 0{,}001$, soit $\Phi(z) = 0{,}999$ ; la table donne $z \approx 3{,}09$ :

$$x \leq 49{,}991 - 3{,}09 \times 0{,}0016 \approx 49{,}9861 \text{ mm}$$

**Conclusion.** Accepter jusqu'à la cote limite laisse jusqu'à 27 % de risque près de la limite ; la règle de la norme le ramène à 2,3 % au plus ; un client qui exige 0,1 % impose une bande de garde de $3{,}09\,u \approx 4{,}9$ µm.

:::

```python run
from statistics import NormalDist

UPPER_LIMIT_MM = 49.991
STANDARD_UNCERTAINTY_MM = 0.0016
RESULTS_MM = [49.990, 49.9878]
TARGET_RISK = 0.001
UM_PER_MM = 1000

standard = NormalDist()


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


for result in RESULTS_MM:
    z = (UPPER_LIMIT_MM - result) / STANDARD_UNCERTAINTY_MM
    risk = 1 - standard.cdf(z)
    print(f"x = {fr(result, 4)} : z = {fr(z, 3)}, risque ≈ {fr(100 * risk)} %")
z_target = standard.inv_cdf(1 - TARGET_RISK)
acceptance = UPPER_LIMIT_MM - z_target * STANDARD_UNCERTAINTY_MM
print(f"pour 0,1 % : z ≈ {fr(z_target, 2)}, accepter jusqu'à {fr(acceptance, 4)} mm")
print(f"bande de garde ≈ {fr(z_target * STANDARD_UNCERTAINTY_MM * UM_PER_MM)} µm")
```

![Exercice 5 : limite haute 49,991 ; cloches d'écart type u = 1,6 µm centrées sur trois résultats ; à 49,990, 1 µm sous la limite, ≈ 27 % de la cloche dépasse ; à 49,9878, à U de la limite, ≈ 2,3 % ; à 49,9861, ≈ 0,1 %](img/dec-risque.svg)

**Sur le graphe.**

- **Ligne rouge.** C'est la limite haute, 49,991 mm.
- **Trois cloches.** Chacune est la loi de la valeur vraie pour un résultat ; l'aire coloriée au-delà de la limite est le risque.
- **Aires.** 27 % à 1 µm de la limite, 2,3 % à $U$, 0,1 % à 4,9 µm.
- **Interprétation.** Le risque baisse très vite quand on s'éloigne de la limite : la bande de garde achète la sécurité du client au prix de quelques micromètres de tolérance.

## Exercice 6 — Le litige avec le fournisseur

**Difficulté : 4/5**

Votre MMT, avec $U = 3{,}2$ µm, mesure un arbre Ø 50 g6 à 49,9710 mm, et vous le refusez. Le fournisseur le mesure avec son instrument, $U = 4$ µm, et trouve 49,9742 mm. Il conteste le refus.

1. Votre refus est-il prouvé ? Le fournisseur prouve-t-il la conformité ?
2. Les deux mesures se contredisent-elles ?
3. Comment sortir d'un litige où les deux mesures tombent dans la zone d'incertitude ?

![Exercice 6 : le même arbre Ø 50 g6 mesuré deux fois ; 1. chez vous, sur la MMT : 49,9710 mm, U = 3,2 µm ; 2. chez le fournisseur, au palmer d'atelier : 49,9742 mm, U = 4 µm](img/dec-litige.svg)

**Solution**

1. Votre non-conformité est prouvée. Le fournisseur ne prouve pas la conformité : sa propre valeur, 49,9742, est même sous la limite, et son intervalle est à cheval sur elle. Son incertitude plus grande joue contre lui.
2. Les deux mesures diffèrent de 3,2 µm, moins que les ≈ 5,1 µm de l'incertitude de leur différence : elles sont compatibles et ne se contredisent pas. Votre refus tient.
3. Si les deux mesures avaient été dans la zone d'incertitude, on aurait fait une mesure d'arbitrage avec un moyen plus précis, étalonné et raccordé, ou l'on aurait appliqué une règle écrite d'avance dans le contrat (ISO 14253-3 et ISO/TR 14253-6). Connaître son incertitude, c'est savoir ce que l'on peut prouver.

::: demonstration

**Données.** Limite basse $L_{\min} = 49{,}975$ mm ; votre mesure 49,9710 mm, $U_1 = 3{,}2$ µm ; celle du fournisseur 49,9742 mm, $U_2 = 4$ µm.

**Raisonnement.** Démonstration directe : on applique la règle de décision à chaque mesure, puis on compare l'écart des mesures à l'incertitude de leur différence.

Le haut de votre intervalle reste sous la limite :

$$49{,}9710 + 0{,}0032 = 49{,}9742 < 49{,}975$$

Pour prouver la conformité, le bas de l'intervalle du fournisseur devrait atteindre la limite. Il en est loin :

$$49{,}9742 - 0{,}004 = 49{,}9702 < 49{,}975$$

Le haut de son intervalle dépasse la limite, donc son intervalle est à cheval :

$$49{,}9742 + 0{,}004 = 49{,}9782 > 49{,}975$$

Les incertitudes de deux mesures indépendantes se combinent par la somme des carrés :

$$\sqrt{U_1^2 + U_2^2} = \sqrt{3{,}2^2 + 4^2} = \sqrt{26{,}24} \approx 5{,}1 \text{ µm}$$

L'écart entre les deux mesures est plus petit :

$$49{,}9742 - 49{,}9710 = 0{,}0032 \text{ mm} = 3{,}2 \text{ µm} < \sqrt{26{,}24} \text{ µm} \approx 5{,}1 \text{ µm}$$

**Conclusion.** Votre non-conformité est prouvée, le fournisseur ne prouve rien, et les deux mesures, à 3,2 µm l'une de l'autre pour ≈ 5,1 µm d'incertitude, sont compatibles.

:::

```python run
from math import sqrt

L_MIN = 49.975  # mm
MM_TO_UM = 1000
our_value, our_uncertainty = 49.9710, 0.0032  # mm
supplier_value, supplier_uncertainty = 49.9742, 0.004  # mm

if our_value + our_uncertainty < L_MIN:
    print("vous : non-conformité prouvée")
else:
    print("vous : rien de prouvé")

if supplier_value - supplier_uncertainty >= L_MIN:
    print("fournisseur : conformité prouvée")
else:
    print("fournisseur : rien de prouvé")

gap = abs(supplier_value - our_value) * MM_TO_UM
combined_uncertainty = sqrt(our_uncertainty ** 2 + supplier_uncertainty ** 2)
combined_uncertainty_um = combined_uncertainty * MM_TO_UM
if gap <= combined_uncertainty_um:
    verdict = "compatibles"
else:
    verdict = "incompatibles"
print(f"écart {gap:.1f} µm pour {combined_uncertainty_um:.1f} µm -> {verdict}")
```

![Exercice 6 : limite basse 49,975 ; votre MMT mesure 49,9710 avec U = 3,2 µm : l'intervalle s'arrête à 49,9742, sous la limite : non-conformité prouvée ; le fournisseur mesure 49,9742 avec U = 4 µm : son intervalle va de 49,9702 à 49,9782 et traverse la limite : il ne prouve rien](img/dec-graphe-ex3.svg)

**Sur le graphe.**

- **Votre barre rouge.** Elle reste tout entière dans la zone hors tolérance.
- **Barre orange du fournisseur.** Elle traverse la limite 49,975 : une grande partie de son intervalle est hors tolérance.
- **Interprétation.** Celui qui affirme doit prouver : le fournisseur, avec un instrument plus flou, ne le peut pas.

## Exercice 7 — Le procédé ou la mesure ? (exercice pivot : diagnostic d'une capabilité)

**Difficulté : 5/5**

**Énoncé.** Sur l'arbre Ø 50 g6, $T = 16$ µm, l'audit qualité relève 50 arbres mesurés au palmer d'atelier : la moyenne est centrée et l'écart type observé vaut $\sigma_{\text{obs}} = 2{,}2$ µm. Le responsable de production veut changer de tour, car le procédé « n'est pas capable ». Une étude du palmer sur étalon donne $s_g = 1{,}2$ µm, sans biais notable.

**Rappel.** [La capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) : $C_p = T / (6\,\sigma)$ compare la tolérance à la largeur $6\,\sigma$ de la production ; on exige en général $C_p \geq 1{,}33$.

**Rappel.** [Des sources indépendantes](incertitude-gum-budget.md) s'ajoutent par leurs carrés : la variance observée est la somme de la variance du procédé et de celle de la mesure, $\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + s_g^2$.

1. Calculer le $C_p$ observé. Que conclurait-on sans regarder la mesure ?
2. Calculer l'écart type du procédé seul, puis son $C_p$.
3. Calculer le $C_g$ du palmer.
4. Quel $s_g$ maximal faut-il pour que le $C_p$ observé atteigne 1,33 ?

![Exercice 7 : la dispersion observée sur les arbres, 2,2 µm, mélange la dispersion du tour et celle du palmer ; comme pour un triangle rectangle, les écarts types se composent par leurs carrés : 2,2² = σ_proc² + 1,2², σ_proc ≈ 1,84 µm](img/dec-procede.svg)

**Solution**

1. **Vu de loin.** $C_p = 16 / (6 \times 2{,}2) \approx 1{,}21 < 1{,}33$ : on croirait le tour insuffisant.
2. **Le procédé seul.** $\sigma_{\text{proc}} = \sqrt{2{,}2^2 - 1{,}2^2} = \sqrt{3{,}4} \approx 1{,}84$ µm, donc $C_p \approx 1{,}45 \geq 1{,}33$ : le tour est capable.
3. **Le palmer.** $C_g = 0{,}2 \times 16 / (6 \times 1{,}2) \approx 0{,}44$ : très loin de 1,33. C'est la mesure qui gonfle la dispersion.
4. **Moyen à viser.** Il faut $\sigma_{\text{obs}} \leq 16 / (6 \times 1{,}33) \approx 2{,}005$ µm, donc $s_g \leq \sqrt{2{,}005^2 - 3{,}4} \approx 0{,}79$ µm.

**Décision : garder le tour, qui est capable avec $C_p \approx 1{,}45$ ; remplacer le palmer par un moyen de $s_g \leq 0{,}79$ µm, comme la MMT, puis refaire l'étude de capabilité.**

::: demonstration

**Données.** $T = 16$ µm ; $\sigma_{\text{obs}} = 2{,}2$ µm ; $s_g = 1{,}2$ µm ; seuil 1,33.

**On cherche.** Les $C_p$ observé et réel, le $C_g$ du palmer et le $s_g$ maximal.

**Raisonnement.** Démonstration directe : on sépare les deux sources de dispersion par leurs variances, puis on applique les formules des indices.

**Étape 1, le $C_p$ observé.** On divise la tolérance par six écarts types observés :

$$C_{p,\text{obs}} = \frac{16}{6 \times 2{,}2} = \frac{16}{13{,}2} \approx 1{,}21$$

**Étape 2, le procédé seul.** On retire la variance de la mesure :

$$\sigma_{\text{proc}}^2 = 2{,}2^2 - 1{,}2^2 = 4{,}84 - 1{,}44 = 3{,}4 \qquad \sigma_{\text{proc}} \approx 1{,}84$$

Le $C_p$ du tour vaut alors :

$$C_p = \frac{16}{6 \times 1{,}84} \approx 1{,}45$$

**Étape 3, le palmer.** La bande permise vaut 20 % de 16 µm, soit 3,2 µm :

$$C_g = \frac{3{,}2}{6 \times 1{,}2} = \frac{3{,}2}{7{,}2} \approx 0{,}44$$

**Étape 4, le moyen à viser.** On veut $C_{p,\text{obs}} \geq 1{,}33$, soit :

$$\sigma_{\text{obs}} \leq \frac{16}{6 \times 1{,}33} \approx 2{,}005$$

On remplace $\sigma_{\text{obs}}^2$ par $3{,}4 + s_g^2$, puis on isole $s_g$, qui est positif :

$$s_g^2 \leq 2{,}005^2 - 3{,}4 \approx 0{,}62 \qquad s_g \leq 0{,}79 \text{ µm}$$

**Conclusion.** Le tour est capable, $C_p \approx 1{,}45$ ; le palmer, $C_g \approx 0{,}44$, fausse le diagnostic. Un moyen de $s_g \leq 0{,}79$ µm rend la capabilité observée acceptable.

:::

```python run
from math import sqrt

TOLERANCE_UM = 16
OBSERVED_SIGMA_UM = 2.2
GAUGE_SIGMA_UM = 1.2
THRESHOLD = 1.33
BAND_SHARE = 0.2


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def capability(sigma):
    return TOLERANCE_UM / (6 * sigma)


process_sigma = sqrt(OBSERVED_SIGMA_UM**2 - GAUGE_SIGMA_UM**2)
gauge_capability = BAND_SHARE * TOLERANCE_UM / (6 * GAUGE_SIGMA_UM)
max_observed = TOLERANCE_UM / (6 * THRESHOLD)
max_gauge = sqrt(max_observed**2 - process_sigma**2)
print(f"Cp observé ≈ {fr(capability(OBSERVED_SIGMA_UM))}")
print(f"σ du procédé ≈ {fr(process_sigma)} µm, Cp du tour ≈ {fr(capability(process_sigma))}")
print(f"Cg du palmer ≈ {fr(gauge_capability)}")
print(f"s_g maximal ≈ {fr(max_gauge)} µm")
```

![Exercice 7 : Cp selon l'écart type s_g du moyen de mesure, pour un tour d'écart type 1,84 µm ; avec le palmer, s_g = 1,2 µm, Cp observé ≈ 1,21 ; le seuil 1,33 est atteint pour s_g ≈ 0,79 µm ; sans erreur de mesure, Cp ≈ 1,45](img/dec-procede-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est le $C_p$ observé selon l'écart type $s_g$ du moyen de mesure, le tour restant le même.
- **Point rouge.** Avec le palmer, $s_g = 1{,}2$ µm, la courbe tombe à 1,21.
- **Tirets rouges.** Le seuil 1,33 est franchi pour $s_g \approx 0{,}79$ µm.
- **Tirets violets.** En $s_g = 0$, on retrouve le $C_p$ du tour seul, 1,45.
- **Interprétation.** Avant d'accuser une machine, on qualifie le moyen de mesure : une mauvaise mesure fait paraître mauvais un bon procédé.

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
| Comparer plusieurs instruments | $T/U$ et part utile $1 - 2U/T$ | Exercice 1 |
| Classer une série | conformité, non-conformité, zone d'incertitude | Exercice 2 |
| Qualifier un pied à coulisse | $T/U$ puis $C_g$ | Exercice 3 |
| Qualifier un instrument | $C_g$ et $C_{gk} \geq 1{,}33$ | Les formules |
| Séparer dispersion et biais | $C_g$ bon, $C_{gk}$ faible : régler le zéro | Exercice 4 |
| Chiffrer le risque près d'une limite | $P(Z > (L_{\max} - x)/u)$, bande de garde | Exercice 5 |
| Trancher près d'une limite | moyenne de plusieurs mesures, $U$ baisse | Exemple travaillé |
| Comparer deux mesures | écart $\leq \sqrt{U_1^2 + U_2^2}$ | Exercice 6 |
| Gérer un litige | mesure d'arbitrage ou règle du contrat | Exercice 6 |
| Diagnostiquer une capabilité | $\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + s_g^2$ | Exercice 7 |

# Ressources et liens

- [Vidéos : décision de conformité et incertitude de mesure (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9claration+de+conformit%C3%A9+incertitude+de+mesure+ISO+14253)
- [Vidéos : capabilité des moyens de mesure Cg Cgk (YouTube)](https://www.youtube.com/results?search_query=capabilit%C3%A9+moyen+de+mesure+Cg+Cgk)
- [ISO 14253-1, règles de décision pour prouver la conformité](https://www.iso.org/fr/standard/70137.html)
- [Wikipédia, analyse des systèmes de mesure (en anglais)](https://en.wikipedia.org/wiki/Measurement_system_analysis)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
