---
id: Timmy-MAT-DIM-DCON-001
titre: Décider de la conformité et qualifier le moyen de mesure
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, métrologie, ISO 14253-1, décision de conformité, zone d'incertitude, capabilité de mesure, Cg, Cgk]
metiers: [Qualité, Qualité fournisseurs, Acquisition de moyens industriels]
ordre: 5
resume: Une pièce mesure presque la limite permise : est-elle bonne ? Ce cours apprend à décider en tenant compte de l'incertitude de la mesure. Il montre aussi comment choisir un instrument assez fin pour la cote, puis comment vérifier qu'il répète bien et qu'il mesure juste.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [incertitude sur machine à mesurer tridimensionnelle (MMT)](mmt-incertitude-mesure.md) (BUT) · [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) (fil 4) · **Sert à** : la réception des pièces, le litige avec un fournisseur, le choix du moyen de mesure ; [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.07 (semestre 1) et R2.08 (semestre 2) « Métrologie » (codes et intitulés relus dans la table des matières de l'annexe 10 ; le contenu des fiches, dont la place de la décision de conformité et de la capabilité du moyen de mesure, n'a pas pu être relu) et compétence « Exploiter », niveau 2 (2e année) : « Utiliser les outils permettant d'évaluer les performances » ; repère : fiche F334 « Qualité - Maintenance » (semestre 3, intitulé seul relu) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

**À la fin de ce cours, vous saurez :**

- comparer des instruments et choisir celui qui convient à une cote (exercices 1 et 3) ;
- décider si une pièce est conforme, non conforme, ou si l'on ne peut rien prouver (exercices 2 et 6) ;
- calculer les indices $C_g$ et $C_{gk}$ d'un moyen de mesure (exercices 3 et 4) ;
- calculer le risque d'accepter une mauvaise pièce (exercice 5) ;
- séparer la dispersion de la machine et celle de la mesure (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une mesure près d'une limite

<!-- zone-niveau mesure-pres-limite : Terminale → BAC+2 -->
::: niveau Terminale
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm. Le dessin permet toute cote comprise entre les cotes limites 49,975 mm et 49,991 mm. Si l'on oublie que la mesure n'est pas exacte, la réponse est simple : $49{,}975 \leq 49{,}989 \leq 49{,}991$, l'arbre est dans la tolérance.

- **Incertitude-type.** En physique-chimie, on a vu qu'une mesure refaite plusieurs fois varie, et qu'on accompagne le résultat d'une incertitude-type $u$. Pour la [MMT](mmt-incertitude-mesure.md), $u \approx 1{,}59$ µm.
- **Incertitude élargie.** En métrologie industrielle, on annonce plutôt $U = 2u = 2 \times 1{,}59 = 3{,}18$ µm. On l'arrondit à $U = 3{,}2$ µm, soit 0,0032 mm. L'intervalle $[x - U \,; x + U]$ contient alors la vraie valeur avec une forte probabilité (≈ 95 %).
- **Hors programme.** L'incertitude élargie n'est pas au programme du lycée : elle est vue en BUT, au cours sur le [budget d'incertitude](incertitude-gum-budget.md).

La vraie valeur de l'arbre est donc très probablement dans l'intervalle $[49{,}989 - 0{,}0032 \,; 49{,}989 + 0{,}0032]$, c'est-à-dire $[49{,}9858 \,; 49{,}9922]$.

Cet intervalle n'est pas inclus dans $[49{,}975 \,; 49{,}991]$, car $49{,}9922 > 49{,}991$ ; il n'est pas non plus entièrement en dehors. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
:::

::: niveau BAC+1
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm pour une tolérance de 49,975 à 49,991 mm. Sans incertitude, la réponse est simple : il est dedans.

Mais la [MMT](mmt-incertitude-mesure.md) annonce une incertitude élargie $U = k\,u_c$, avec l'incertitude-type composée $u_c \approx 1{,}59$ µm et le facteur d'élargissement $k = 2$, soit $U \approx 3{,}2$ µm.

Si l'erreur de mesure suit une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md), l'intervalle $[x - U \,; x + U]$ contient la vraie valeur avec une probabilité d'environ 95 %. Ici, il va de 49,9858 à 49,9922 mm, et 49,9922 dépasse la limite 49,991. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
:::

::: niveau BAC+2
Dans le cours sur les [tolérances](tolerances-cotes-limites.md), l'arbre A mesurait 49,989 mm pour une tolérance de 49,975 à 49,991 mm. Sans incertitude, la réponse est simple : il est dedans.

Mais la [MMT](mmt-incertitude-mesure.md) annonce $U = 3{,}2$ µm. La vraie valeur est donc, à ≈ 95 %, entre 49,9858 et 49,9922 mm, et 49,9922 dépasse la limite. On ne peut plus dire que l'arbre est bon, ni qu'il est mauvais.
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

La preuve revient à celui qui affirme. Le fournisseur qui livre doit prouver que ses pièces sont conformes ; le client qui refuse doit prouver qu'elles ne le sont pas.

Autour de chaque limite apparaît une **zone d'incertitude** de largeur $2U$ où personne ne peut rien prouver. Pour l'arbre, elle va de 49,9718 à 49,9782 mm autour de $L_{\min} = 49{,}975$ mm.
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

- **La règle du 4:1.** Beaucoup d'ateliers demandent que la tolérance $T = L_{\max} - L_{\min}$ vaille au moins 4 fois l'incertitude élargie $U$. Pour l'arbre, $T = 49{,}991 - 49{,}975 = 0{,}016$ mm, soit 16 µm, et $T/U = 16/3{,}2 = 5 \geq 4$ : la MMT convient.
- **L'étalon.** Pour juger le moyen, on mesure 25 fois un étalon, une pièce dont la cote est connue. Comme pour une série de mesures en physique-chimie, on calcule la moyenne et l'écart type des 25 valeurs : $s_g = 0{,}4$ µm.
- **La mesure, variable aléatoire.** On voit une mesure comme une variable aléatoire $X$ d'espérance $\mu$ et d'écart type $s_g$. En spécialité mathématiques, une variable aléatoire ne prend qu'un nombre fini de valeurs. C'est le cas ici : l'appareil affiche une mesure arrondie, par exemple au dixième de micromètre, sur une plage limitée.
- **Bienaymé-Tchebychev.** L'inégalité de Bienaymé-Tchebychev, vue en terminale, donne $P(|X - \mu| \geq 3 s_g) \leq 1/9$ : $X$ tombe avec une probabilité d'au moins $8/9$ (≈ 0,89) dans $[\mu - 3 s_g \,; \mu + 3 s_g]$, de largeur $6 s_g = 2{,}4$ µm.
- **Presque toutes les mesures.** En pratique, presque toutes les mesures tombent dans cette bande. On le justifie avec la loi normale, hors programme de la spécialité de terminale. Elle est vue après le bac, au cours sur la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md).
- **L'indice $C_g$ : le moyen répète-t-il bien ses mesures ?** On réserve au moyen 20 % de la tolérance, $0{,}2 \times 16 = 3{,}2$ µm. On divise par la largeur de la bande : $C_g = 3{,}2/2{,}4 \approx 1{,}33$. Le seuil usuel 1,33 est atteint.
- **Le biais.** C'est l'écart entre la moyenne des 25 mesures et la cote connue de l'étalon, ici 0,3 µm. En physique-chimie, on compare de même un résultat à une valeur de référence.
- **L'indice $C_{gk}$ : le moyen est-il juste ?** La zone réservée s'étend à $3{,}2/2 = 1{,}6$ µm de part et d'autre de l'étalon. Le biais n'en laisse que $1{,}6 - 0{,}3 = 1{,}3$ µm d'un côté, pour une demi-bande de $3 s_g = 1{,}2$ µm. D'où $C_{gk} = 1{,}3/1{,}2 \approx 1{,}08$, sous 1,33.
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
| ISO 14253-1 | norme qui donne la règle de décision | conformité prouvée avec $U$ |
| zone d'incertitude | bande de largeur $2U$ autour d'une limite | de 49,9718 à 49,9782 mm |
| conformité prouvée | $x \pm U$ tient dans la tolérance | 49,9840 ± 3,2 µm |
| non-conformité prouvée | $x \pm U$ reste hors de la tolérance | 49,9700 ± 3,2 µm |
| rapport $T/U$ | tolérance divisée par l'incertitude | 16 / 3,2 = 5 |
| $s_g$ | écart type de mesures répétées sur un étalon | 0,4 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen de mesure, sans et avec le biais | ≈ 1,33 et ≈ 1,08 |
| étude R&R | mesure la répétabilité (même opérateur) et la reproductibilité (opérateurs différents) | 3 opérateurs mesurent 10 pièces, 2 fois chacune |

> **À retenir** :
>
> - **Zone d'incertitude.** Autour de chaque limite, une bande de largeur $2U$ empêche toute décision prouvée.
> - **Que faire.** On ne tranche pas au jugé : on mesure mieux, ou l'on applique une règle écrite d'avance dans le contrat.

# Les formules

## La règle de décision

La conformité est prouvée si l'intervalle $[x - U \,; x + U]$ tient dans la tolérance :

$$L_{\min} + U \leq x \leq L_{\max} - U$$

- $x$ : le résultat de la mesure, corrigé de son biais connu ;
- $U$ : l'incertitude élargie, $U = 2u$, où $u$ est l'incertitude-type ;
- $L_{\min}$ et $L_{\max}$ : les cotes limites du dessin.

La non-conformité est prouvée si l'intervalle reste tout entier dehors :

$$x + U < L_{\min} \quad \text{ou} \quad x - U > L_{\max}$$

Dans tous les autres cas, $x$ est dans la zone d'incertitude.

**Ce que cela représente.**

- **Données.** Arbre Ø 50 g6, tolérance $[49{,}975\,;\,49{,}991]$, mesuré avec $U = 3{,}2$ µm.
- **Méthode.** On retire $U$ de chaque côté : $L_{\min} + U \leq x \leq L_{\max} - U$.
- **Résultat.** Conformité prouvée de 49,9782 à 49,9878 mm, soit $T - 2U = 16 - 2 \times 3{,}2 = 9{,}6$ µm.
- **Interprétation.** Autour de chaque limite, une bande orange de $2U = 6{,}4$ µm ne permet aucune décision. Au-delà, en rouge, la non-conformité est prouvée.

![Règle de décision ISO 14253-1 pour l'arbre Ø 50 g6 (49,975 à 49,991 mm) mesuré avec U = 3,2 µm : conformité prouvée entre 49,9782 et 49,9878 ; zones d'incertitude de 6,4 µm autour de chaque limite, où l'on ne peut rien prouver ; non-conformité prouvée sous 49,9718 et au-dessus de 49,9942](img/dec-zones.svg)

::: demonstration Les limites d'acceptation et le risque restant

**Données.** Un résultat $x$, son incertitude élargie $U = 2u$ et une tolérance de $L_{\min}$ à $L_{\max}$, avec $L_{\max} - L_{\min} \geq 2U$. On admet que la vraie valeur suit une loi normale de moyenne $x$ et d'écart type $u$.

**On cherche.** Les résultats $x$ acceptés, puis le risque qu'une pièce acceptée soit mauvaise.

**Raisonnement.** Démonstration directe : on traduit l'inclusion d'un intervalle par deux inégalités, puis on compte les écarts types jusqu'à la limite.

**Étape 1, l'inclusion.** L'intervalle $[x - U \,; x + U]$ tient dans la tolérance quand ses deux bouts y sont :

$$x - U \geq L_{\min} \qquad x + U \leq L_{\max}$$

**Étape 2, isoler $x$.** On ajoute $U$ dans la première inégalité et on le retranche dans la seconde :

$$L_{\min} + U \leq x \leq L_{\max} - U$$

**Étape 3, le risque.** Le cas le plus défavorable est un résultat placé juste sur une limite d'acceptation, $x = L_{\max} - U$.

:::: calcul Le risque sur la limite d'acceptation
- [3] On compte la distance à la limite en écarts types :

  $$z = \frac{L_{\max} - x}{u}$$

- [4] On remplace $x$ par $L_{\max} - U$, puis $U$ par $2u$ :

  $$z = \frac{U}{u} = \frac{2u}{u} = 2$$

- [1] Le risque est l'aire de la cloche au-delà de 2 écarts types :

  $$P(Z > 2) = 1 - \Phi(2)$$

::::

Ici, $Z$ suit la loi normale centrée réduite et $\Phi$ est sa fonction de répartition. L'autre limite est bien plus loin : son aire est négligeable quand $T$ est grand devant $U$.

**Conclusion.** Une pièce acceptée a au plus environ 2,3 % de risque d'être mauvaise. « Prouvé » veut donc dire « avec un risque faible et connu ». Les limites d'acceptation ont l'unité de la cote.

**Source.** [Comité commun pour les guides en métrologie (JCGM), *The role of measurement uncertainty in conformity assessment*, guide 106, 2012, en anglais, partie « Guarded acceptance »](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf)

:::

**Quelle largeur retirer ?** La largeur retirée de chaque côté s'appelle la **bande de garde**. Deux règles existent :

- **Retirer $U = 2u$.** C'est la règle de l'édition de 1998 de la norme, décrite dans le guide 106 du Comité commun pour les guides en métrologie (JCGM). Ce cours l'utilise.
- **Retirer $1{,}65\,u$.** L'édition de 2017 demande par défaut une probabilité de conformité d'au moins 95 %. Si la loi est normale et $u$ petit devant $T$, il suffit de retirer $1{,}65\,u$ ([article de l'université de technologie de Brno](https://www.mdpi.com/2075-1702/12/12/841)).

Pour l'arbre, la seconde règle retire $1{,}65 \times 1{,}6 = 2{,}64$ µm au lieu de 3,2 µm. La première est donc plus prudente. Dans ce cours, les verdicts sont les mêmes avec les deux ; au travail, le contrat dit laquelle appliquer.

## La règle du 4:1

Beaucoup d'ateliers n'engagent un moyen de mesure que si la tolérance vaut au moins quatre fois son incertitude élargie :

$$\frac{T}{U} \geq 4$$

- $T = L_{\max} - L_{\min}$ : la largeur de la tolérance, notée $\text{IT}$ dans le cours sur la [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) ;
- $U$ : l'incertitude élargie, avec $k = 2$.

C'est un usage, pas une loi. Le guide JCGM 106 prévient que ces règles « 4 pour 1 » ou « 10 pour 1 » sont parfois mal définies. Vérifiez toujours ce que l'on divise : $T$ ou $T/2$, par $U$ ou par $u$.

**Ce que cela représente.**

- **Données.** Une tolérance $T$ et une incertitude $U$.
- **Méthode.** Les deux bandes prennent chacune $U$ à l'intérieur. La part utile de la tolérance vaut :

  $$\frac{T - 2U}{T} = 1 - \frac{2U}{T}$$

- **Résultat.** $T/U = 10$ laisse 80 % ; $T/U = 4$, 50 % ; $T/U = 2$, 0 %.
- **Interprétation.** À 4:1, la moitié de la tolérance est déjà perdue. Sous 4:1, on en perd plus de la moitié. À 2:1, la zone de conformité prouvée se réduit à un seul point.

![Règle du 4:1 : plus le rapport T/U est grand, plus la part de la tolérance où l'on peut prouver la conformité est large ; T/U = 10 laisse 80 % de T, T/U = 5 (l'arbre g6 sur MMT) laisse 60 %, T/U = 4 laisse 50 %, T/U = 2 ne laisse plus rien](img/dec-tur.svg)

::: demonstration Ce que la règle du 4:1 garantit

**Données.** Une tolérance de largeur $T$ et une incertitude élargie $U$, avec $T \geq 2U$.

**On cherche.** La part de la tolérance où la conformité peut être prouvée, puis sa valeur quand $T/U \geq 4$.

**Raisonnement.** Démonstration directe : on calcule la largeur de la zone d'acceptation, puis on la rapporte à $T$.

**Étape 1, la largeur utile.** La zone va de $L_{\min} + U$ à $L_{\max} - U$ :

$$(L_{\max} - U) - (L_{\min} + U) = T - 2U$$

**Étape 2, la part utile.** On divise par $T$, qui est positif :

$$\frac{T - 2U}{T} = 1 - \frac{2U}{T}$$

**Étape 3, le seuil.** Si $T/U \geq 4$, alors $U/T \leq 1/4$. La part perdue est donc au plus la moitié :

$$\frac{2U}{T} \leq \frac{1}{2}$$

**Conclusion.** La règle du 4:1 garantit qu'au moins 50 % de la tolérance reste utile. La part utile est un nombre sans unité.

**Source.** [Comité commun pour les guides en métrologie, guide JCGM 106, 2012, en anglais, parties « Measurement capability index » et « Guarded acceptance »](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf). Il définit le rapport de $T$ à $U$ et la zone d'acceptation.

:::

## Les indices Cg et Cgk

On mesure un étalon de valeur connue, au moins 25 fois et si possible 50 fois, avec le même opérateur et la même méthode. L'usage est de réserver au moyen de mesure 20 % de la tolérance. Le premier indice compare cette bande à la largeur $6 s_g$ des mesures :

$$C_g = \frac{0{,}2\,T}{6\,s_g}$$

Le second tient compte du biais. Il compare la distance de la moyenne au bord le plus proche de la bande à la demi-largeur $3 s_g$ :

$$C_{gk} = \frac{0{,}1\,T - |\bar{x} - x_{\text{réf}}|}{3\,s_g}$$

- $s_g$ : l'écart type des mesures répétées, calculé en divisant par $n - 1$ ;
- $\bar{x}$ : la moyenne des mesures ; $x_{\text{réf}}$ : la valeur connue de l'étalon ;
- $\bar{x} - x_{\text{réf}}$ : le **biais**.

Le seuil usuel est 1,33 pour les deux indices. Ces formules, le nombre de mesures et le seuil viennent d'un [article de l'université technique de Košice](https://annals.fih.upt.ro/pdf-full/2014/ANNALS-2014-4-17.pdf). Il signale que certaines entreprises réservent 15 % au lieu de 20 % : suivez la règle de votre client.

**Ce que cela représente.**

- **Données.** $T = 16$ µm, $s_g = 0{,}4$ µm, biais 0,3 µm.
- **Méthode.** On compare la bande à la cloche, puis la marge restante à la demi-cloche : $C_g = 0{,}2\,T / (6\,s_g) = 3{,}2 / 2{,}4$ et $C_{gk} = 1{,}3 / 1{,}2$.
- **Résultat.** $C_g \approx 1{,}33$ et $C_{gk} \approx 1{,}08$.
- **Interprétation.** La cloche tient dans la bande verte. Mais elle est décalée de 0,3 µm et s'approche trop du bord droit.

![Capabilité du moyen de mesure : 25 mesures d'un étalon forment une cloche d'écart type s_g = 0,4 µm, décalée du biais 0,3 µm ; la bande permise vaut 20 % de la tolérance, soit ± 1,6 µm ; Cg = 3,2 / 2,4 ≈ 1,33 compare la bande à 6 s_g, Cgk = 1,3 / 1,2 ≈ 1,08 compare la distance de la moyenne au bord le plus proche à 3 s_g](img/dec-cg.svg)

::: demonstration Ce que comparent Cg et Cgk

**Données.** Des mesures répétées d'un étalon, de loi normale, de moyenne $\bar{x}$ et d'écart type $s_g$. La bande réservée au moyen de mesure va de $x_{\text{réf}} - 0{,}1\,T$ à $x_{\text{réf}} + 0{,}1\,T$.

**On cherche.** Le sens des deux indices, leur lien, puis l'écart type permis.

**Raisonnement.** Démonstration directe : on compare des largeurs, puis des distances au bord.

**Étape 1, les largeurs.** Pour une loi normale, l'intervalle $\bar{x} \pm 3 s_g$, large de $6 s_g$, contient ≈ 99,73 % des mesures. $C_g$ compte combien de fois cette largeur tient dans la bande :

$$C_g = \frac{0{,}2\,T}{6\,s_g}$$

**Étape 2, le bord le plus proche.** On note $b = \bar{x} - x_{\text{réf}}$ le biais. La moyenne est à $0{,}1\,T - b$ d'un bord et à $0{,}1\,T + b$ de l'autre. La plus petite distance retranche la valeur absolue du biais. On la divise par $3 s_g$ :

$$C_{gk} = \frac{0{,}1\,T - |b|}{3\,s_g}$$

**Étape 3, le lien.** On sépare la fraction en deux :

:::: calcul Le lien entre les deux indices
- [3] On écrit la différence de deux fractions :

  $$C_{gk} = \frac{0{,}1\,T}{3\,s_g} - \frac{|b|}{3\,s_g}$$

- [4] On multiplie par 2 le haut et le bas de la première. On reconnaît $C_g$ :

  $$\frac{0{,}1\,T}{3\,s_g} = \frac{0{,}2\,T}{6\,s_g} = C_g$$

- [1] On remplace :

  $$C_{gk} = C_g - \frac{|b|}{3\,s_g}$$

::::

**Étape 4, l'écart type permis.** Le seuil 1,33 est l'arrondi de $4/3$. On écrit $C_g \geq 4/3$, puis on isole $s_g$, qui est positif :

$$s_g \leq \frac{3}{4} \times \frac{0{,}2\,T}{6} = \frac{T}{40}$$

**Conclusion.** On retranche un nombre positif ou nul : $C_{gk} \leq C_g$, avec égalité quand le biais est nul. Atteindre le seuil demande $s_g \leq T/40$. Les deux indices sont sans unité.

**Source.** [Comité commun pour les guides en métrologie, guide JCGM 106, 2012, en anglais, partie « Measurement capability index »](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf). Il donne le principe d'un tel indice : une tolérance divisée par un multiple de l'écart type. L'article de Košice cité plus haut donne les deux formules et l'inégalité $C_g \geq C_{gk}$.

:::

| Symbole | Signification | Exemple sur l'arbre Ø 50 g6 |
|---|---|---|
| $L_{\min}$, $L_{\max}$ | cotes limites | 49,975 et 49,991 mm |
| $T$ | tolérance, $L_{\max} - L_{\min}$ | 16 µm |
| $u$, $U$ | incertitude-type et incertitude élargie du moyen, $U = 2u$ | 1,6 µm et 3,2 µm |
| $T/U$ | rapport de la règle du 4:1 | 5 |
| $s_g$ | écart type des mesures répétées sur un étalon | 0,4 µm |
| $\bar{x} - x_{\text{réf}}$ | biais du moyen de mesure | 0,3 µm |
| $C_g$, $C_{gk}$ | capabilité du moyen, seuil usuel 1,33 | ≈ 1,33 et ≈ 1,08 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Incertitude<br/>sur MMT (BUT)"] --> D["Décision de conformité,<br/>capabilité du moyen (BUT)"]
    T["Tolérances,<br/>cotes limites (Seconde)"] --> D
    P["Capabilité<br/>du procédé (fil 4)"] --> D
    D --> G["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Ce cours referme la boucle commencée avec les [cotes limites](tolerances-cotes-limites.md). Le plan fixe une tolérance. La [MMT](mmt-incertitude-mesure.md) donne une mesure et son incertitude. La règle de décision dit ce que l'on peut prouver.

L'indice $C_g$ est le frère de l'indice $C_p$ de la [capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) : même construction, même seuil 1,33. Mais il juge la mesure, pas la fabrication.

Le biais de $C_{gk}$ se corrige par un étalonnage, souvent calculé par [moindres carrés](../fil-5-algorithmique/moindres-carres.md) quand on étalonne sur plusieurs valeurs. Le dernier maillon, le [contrôle géométrique sur MMT](controle-geometrique-mmt.md), appliquera la même règle de décision à une tolérance de forme ou de position.

# Exemple travaillé

**Réception d'une série d'arbres Ø 50 g6.** La tolérance va de 49,975 à 49,991 mm, soit $T = 16$ µm. On mesure sur la MMT du cours précédent, avec $U = 3{,}2$ µm pour une mesure. Trois arbres donnent 49,9840 ; 49,9890 et 49,9700 mm. Le moyen convient-il, et que décider pour chaque arbre ?

**Étape 1, la règle du 4:1.**

$$\frac{T}{U} = \frac{16}{3{,}2} = 5 \geq 4$$

Le moyen convient. La part utile de la tolérance vaut $1 - 2 \times 3{,}2/16 = 0{,}60$, soit 60 %.

**Étape 2, la zone de conformité prouvée.**

$$L_{\min} + U = 49{,}975 + 0{,}0032 = 49{,}9782 \text{ mm}$$

$$L_{\max} - U = 49{,}991 - 0{,}0032 = 49{,}9878 \text{ mm}$$

Un arbre est prouvé conforme si sa mesure est entre 49,9782 et 49,9878 mm.

**Étape 3, le premier arbre.** 49,9840 est entre 49,9782 et 49,9878 : conformité prouvée.

**Étape 4, le deuxième arbre.** 49,9890 est dans la tolérance, mais au-dessus de 49,9878 : il est dans la zone d'incertitude. On le mesure 4 fois et l'on garde la moyenne, 49,9890 mm. Le cours sur la [MMT](mmt-incertitude-mesure.md) a montré qu'alors $U \approx 1{,}8$ µm. Avec un chiffre de plus, $U \approx 1{,}83$ µm :

$$L_{\max} - U \approx 49{,}991 - 0{,}00183 = 49{,}98917 \text{ mm}$$

49,9890 est sous 49,98917 : la conformité est maintenant prouvée, de peu.

**Étape 5, le troisième arbre.**

$$x + U = 49{,}9700 + 0{,}0032 = 49{,}9732 < 49{,}975$$

Même le haut de l'intervalle reste sous la limite : non-conformité prouvée.

**Étape 6, la qualification du moyen.** L'atelier refait cette étude chaque trimestre. On mesure 25 fois un étalon : $s_g = 0{,}4$ µm et biais 0,3 µm.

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

$C_g$ atteint juste le seuil, mais $C_{gk}$ est en dessous : le biais prend trop de marge. On corrige ce biais par un réétalonnage de la machine, puis on refait l'étude.

L'étalon de cette étude est un cylindre lisse, mesuré par un programme simple : $s_g$ juge la machine seule. L'incertitude $U = 3{,}2$ µm compte aussi le programme de série et la forme de l'arbre.

```python run
LOW, HIGH = 49.975, 49.991  # mm
EXPANDED = 0.0032           # mm
SHAFTS = (49.9840, 49.9890, 49.9700)


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")


def verdict(value, expanded):
    if LOW + expanded <= value <= HIGH - expanded:
        return "conformité prouvée"
    if value + expanded < LOW or value - expanded > HIGH:
        return "non-conformité prouvée"
    return "zone d'incertitude"


for shaft in SHAFTS:
    print(f"{fr(shaft)} mm : {verdict(shaft, EXPANDED)}")
print(f"moyenne de 4 : {verdict(49.9890, 0.00183)}")
tolerance, spread, bias = 16, 0.4, 0.3  # µm
print(f"Cg ≈ {fr(0.2 * tolerance / (6 * spread), 2)}")
print(f"Cgk ≈ {fr((0.1 * tolerance - bias) / (3 * spread), 2)}")
```

![Exemple : trois arbres Ø 50 g6 mesurés sur la MMT, U = 3,2 µm ; 49,9840 ± 3,2 µm tient dans la tolérance : conformité prouvée ; 49,9890 ± 3,2 µm déborde 49,991 : zone d'incertitude ; moyenne de 4 mesures, 49,9890 ± U avec U ≈ 1,8 µm, tient dedans : conformité prouvée ; 49,9700 ± 3,2 µm reste sous 49,975 : non-conformité prouvée](img/dec-graphe-ex.svg)

**Sur le graphe.**

- **Barres.** Chaque mesure est un point avec une barre de $\pm U$. « NC » veut dire non-conformité prouvée.
- **Barre verte du haut.** Elle tient dans la zone verte.
- **Barre orange.** Elle déborde la limite 49,991 ; la même pièce mesurée 4 fois a une barre plus courte, qui reste à gauche de la limite.
- **Barre rouge du bas.** Elle reste tout entière à gauche de 49,975.
- **Interprétation.** Réduire $U$ suffit parfois à sortir une pièce de la zone d'incertitude.

# Pièges classiques

> **Piège classique** : décider avec la valeur mesurée seule.
>
> - **Copie fautive.** « L'arbre mesure 49,9890 mm, moins que 49,991 : il est bon. »
> - **Diagnostic.** Avec $U = 3{,}2$ µm, l'intervalle monte à 49,9922 mm. Le risque que l'arbre dépasse la limite est de ≈ 11 %.
> - **Correction.** On compare $x$ à $L_{\max} - U = 49{,}9878$ mm : l'arbre est dans la zone d'incertitude, on le mesure mieux.

> **Piège n°2** : confondre la règle du 4:1 et la capabilité du procédé.
>
> - **Copie fautive.** « Le tour a $C_p = 2$, donc nos mesures sont bonnes. »
> - **Diagnostic.** $C_p$ juge la **fabrication** ; $T/U$ juge la **mesure**. Une machine-outil très capable ne rend pas une mesure plus juste.
> - **Correction.** On qualifie le moyen de mesure d'abord, puis le procédé (exercice 7).

> **Piège n°3** : qualifier le moyen une seule fois, à sa mise en service.
>
> - **Copie fautive.** « $C_g$ et $C_{gk}$ étaient bons à la livraison : pas besoin de recommencer. »
> - **Diagnostic.** Le palpeur s'use, la température de la salle change, le logiciel change de version : le $U$ annoncé n'est plus sûr.
> - **Correction.** On refait l'étude sur étalon à intervalles fixes, et après chaque choc ou réparation.

> **Piège n°4** : s'arrêter à $C_g$.
>
> - **Copie fautive.** « $C_g \approx 1{,}57$, plus que 1,33 : le comparateur est bon. »
> - **Diagnostic.** $C_g$ ne voit que la dispersion. Un appareil peut répéter toujours la même mesure fausse.
> - **Correction.** On calcule aussi $C_{gk}$. Dans l'exercice 4, il vaut ≈ 0,98 : il faut d'abord corriger le biais.

> **Piège n°5** : calculer $C_g$ sur trop peu de mesures.
>
> - **Copie fautive.** « Dix mesures suffisent : $C_g \approx 1{,}57$, c'est sûr. »
> - **Diagnostic.** Avec 10 mesures, l'intervalle de confiance à 95 % de ce $C_g$ va de 0,86 à 2,28.
> - **Correction.** On fait au moins 25 mesures, si possible 50. Même à 25, un $C_g$ calculé de 1,33 laisse un intervalle de 0,96 à 1,70.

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

**Étape 1, les formules.** On note $q$ la part utile de la tolérance :

$$T = L_{\max} - L_{\min} \qquad q = 1 - \frac{2U}{T}$$

**Étape 2, la tolérance.** C'est l'écart entre les deux cotes limites :

$$T = 40{,}05 - 39{,}95 = 0{,}1 \text{ mm} = 100 \text{ µm}$$

**Étape 3, les rapports.** On divise la tolérance par chaque incertitude :

$$\frac{100}{20} = 5 \geq 4 \qquad \frac{100}{4} = 25 \geq 4 \qquad \frac{100}{30} \approx 3{,}3 < 4$$

**Étape 4, la part utile.** Les deux zones d'incertitude prennent $2U$ :

$$1 - \frac{40}{100} = 0{,}60 \qquad 1 - \frac{8}{100} = 0{,}92 \qquad 1 - \frac{60}{100} = 0{,}40$$

**Conclusion.** Le pied à coulisse et le micromètre sont acceptés ; le comparateur, avec 3,3:1, perdrait 60 % de la tolérance.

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
    share = f"{100 * useful:.0f} %"
    print(f"{name} : T/U ≈ {fr(ratio)}, part utile {share}, {verdict}")
```

![Exercice 1 : tolérance 40 ± 0,05 mm, T = 100 µm ; pied à coulisse U = 20 µm, T/U = 5, part utile 60 % ; micromètre U = 4 µm, T/U = 25, part utile 92 % ; comparateur U = 30 µm, T/U ≈ 3,3, part utile 40 %, refusé](img/dec-instruments.svg)

**Sur le graphe.**

- **Barres.** Chacune représente la tolérance de 100 µm pour un instrument.
- **Parties orange.** Ce sont les deux zones d'incertitude, de largeur $U$ de chaque côté à l'intérieur.
- **Parties vertes.** C'est la part où la conformité peut être prouvée.
- **Interprétation.** Plus $U$ est grand, plus la zone verte rétrécit : sous le 4:1, elle fait moins de la moitié de la tolérance.

## Exercice 2 — Classer une série

**Difficulté : 2/5**

Un alésage Ø 50 H7 va de 50,000 à 50,025 mm. On le contrôle avec $U = 2$ µm. Quatre pièces mesurent 50,001 ; 50,012 ; 50,024 et 50,028 mm. Donner le verdict pour chaque pièce, en retirant $U$ de chaque côté comme dans le cours.

**Solution**

- **50,012 mm.** Conformité prouvée.
- **50,028 mm.** Non-conformité prouvée.
- **50,001 et 50,024 mm.** Zone d'incertitude.

Pour ces deux dernières pièces, on mesure plusieurs fois pour réduire $U$, ou l'on applique la règle prévue au contrat.

::: demonstration

**Données.** $L_{\min} = 50{,}000$, $L_{\max} = 50{,}025$, $U = 0{,}002$ mm ; mesures 50,001 ; 50,012 ; 50,024 ; 50,028 mm.

**On cherche.** Le verdict pour chaque pièce.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule les bornes de la zone prouvée, puis on place chaque mesure.

La conformité est prouvée quand :

$$L_{\min} + U \leq x \leq L_{\max} - U$$

La non-conformité est prouvée quand $x + U < L_{\min}$ ou $x - U > L_{\max}$.

La zone de conformité prouvée commence à :

$$L_{\min} + U = 50{,}000 + 0{,}002 = 50{,}002 \text{ mm}$$

Elle finit à :

$$L_{\max} - U = 50{,}025 - 0{,}002 = 50{,}023 \text{ mm}$$

Cas de 50,001 : sous 50,002, mais le haut de l'intervalle dépasse la limite basse.

$$50{,}001 + 0{,}002 = 50{,}003 > 50{,}000$$

Cas de 50,012 : il est entre les deux bornes.

$$50{,}002 \leq 50{,}012 \leq 50{,}023$$

Cas de 50,024 : au-dessus de 50,023, mais le bas de l'intervalle est sous la limite haute.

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
    print(f"{value:.3f} : {verdict}".replace(".", ","))
```

![Exercice 2 : alésage Ø 50 H7 (50,000 à 50,025 mm) contrôlé avec U = 2 µm ; zone de conformité prouvée de 50,002 à 50,023 ; 50,012 ± 2 : conforme prouvé ; 50,001 ± 2 et 50,024 ± 2 : zone d'incertitude ; 50,028 ± 2 reste au-dessus de 50,025 : non-conformité prouvée](img/dec-graphe-ex1.svg)

**Sur le graphe.**

- **Barres orange.** Celles de 50,001 et 50,024 traversent chacune une limite ; « ? » marque la zone d'incertitude.
- **Barre verte.** Celle de 50,012 est au milieu de la zone verte.
- **Barre rouge.** Celle de 50,028 commence à droite de la limite 50,025 ; « NC » veut dire non-conformité prouvée.
- **Interprétation.** Le verdict dépend de la barre entière, pas du point seul.

## Exercice 3 — Qualifier un pied à coulisse

**Difficulté : 3/5**

On contrôle un épaulement de $80 \pm 0{,}1$ mm au pied à coulisse. Le [budget d'incertitude](incertitude-gum-budget.md) de ce pied à coulisse donne $U = 20$ µm.

1. Selon la règle du 4:1, le moyen convient-il ?
2. Une étude sur étalon donne $s_g = 6$ µm. Calculer $C_g$.
3. Quel écart type $s_g$ faudrait-il pour atteindre $C_g = 1{,}33$ ?

**Solution**

1. $T/U = 10$ : le moyen convient pour cette tolérance large.
2. $C_g \approx 1{,}11$, sous 1,33 : la répétabilité est insuffisante pour une qualification.
3. Il faudrait $s_g \leq 40/(6 \times 1{,}33) \approx 5{,}0$ µm.

**Pourquoi deux verdicts différents ?** La règle du 4:1 demande $U \leq T/4$. L'indice $C_g$ demande $s_g \leq T/40$ environ : il est bien plus sévère. L'entreprise ou le client dit lequel est exigé.

On peut former les opérateurs, garder la moyenne de trois mesures, ou réserver le pied à coulisse aux tolérances plus larges. Un même instrument peut convenir pour une cote et pas pour une autre : on le qualifie cote par cote.

::: demonstration

**Données.** Cote $80 \pm 0{,}1$ mm ; $U = 20$ µm ; $s_g = 6$ µm ; seuil 1,33.

**On cherche.** $T/U$, $C_g$, puis le plus grand $s_g$ qui atteint le seuil.

**Raisonnement.** Démonstration directe : on applique la règle du 4:1, puis la définition de $C_g$, puis on résout une inéquation.

La tolérance est l'écart entre les cotes limites :

$$T = L_{\max} - L_{\min}$$

On note $c$ le seuil. On isole $s_g$, qui est positif :

$$\frac{0{,}2\,T}{6\,s_g} \geq c$$

On multiplie les deux membres par $s_g$, puis on les divise par $6\,c$, positif : le sens de l'inégalité ne change pas.

$$s_g \leq \frac{0{,}2\,T}{6\,c}$$

La tolérance vaut le double de 0,1 mm :

$$T = 0{,}2 \text{ mm} = 200 \text{ µm}$$

On calcule le rapport de la règle du 4:1 :

$$\frac{T}{U} = \frac{200}{20} = 10 \geq 4$$

On calcule l'indice de répétabilité :

$$C_g = \frac{0{,}2\,T}{6\,s_g} = \frac{0{,}2 \times 200}{6 \times 6} = \frac{40}{36} \approx 1{,}11$$

Pour l'écart type permis, on remplace $0{,}2\,T$ par 40 µm et $c$ par 1,33 :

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


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


ratio = TOLERANCE / EXPANDED_UNCERTAINTY
print(f"T/U = {ratio:.0f}")
gauge_band = GAUGE_SHARE * TOLERANCE
c_g = gauge_band / (SPREAD_WIDTH * GAUGE_STD_DEV)
print(f"Cg ≈ {fr(c_g, 2)}")
max_std_dev = gauge_band / (SPREAD_WIDTH * CG_THRESHOLD)
print(f"s_g maximal pour Cg = 1,33 : ≈ {fr(max_std_dev, 1)} µm")
```

![Exercice 3 : épaulement 80 ± 0,1 contrôlé au pied à coulisse ; 1. T = 200 µm et U = 20 µm : T/U = 10, 80 % de la tolérance reste utile ; 2. la bande de 20 % de T vaut 40 µm, la cloche des mesures 6 s_g = 36 µm : Cg ≈ 1,11, sous 1,33](img/dec-graphe-ex2.svg)

**Sur le graphe.**

- **À gauche.** Les bandes orange de $\pm U$ sont fines : 80 % de la tolérance reste utile.
- **À droite.** La cloche violette, large de 36 µm, remplit presque toute la bande verte de 40 µm.
- **Interprétation.** Le moyen convient pour l'incertitude, mais il ne laisse pas assez de marge de répétabilité.

## Exercice 4 — Un comparateur capable mais décalé

**Difficulté : 3/5**

**Énoncé.** Une cote de $20 \pm 0{,}02$ mm, soit $T = 40$ µm, est contrôlée au comparateur. Pour un premier essai, on mesure 10 fois une cale étalon de 20,000 mm. Les écarts lus, en µm, valent : 1 ; 2 ; 0 ; 1 ; 3 ; 2 ; 1 ; 2 ; 1 ; 2. On demande des indices d'au moins 1,33.

1. Calculer le biais moyen et l'écart type $s_g$.
2. Calculer $C_g$ et $C_{gk}$. Le moyen est-il capable ?
3. Que devient $C_{gk}$ si l'on corrige le biais en réglant le zéro du comparateur ?

**Solution**

1. **Biais et dispersion.** Le biais moyen vaut $15 / 10 = 1{,}5$ µm, et $s_g = \sqrt{6{,}5 / 9} \approx 0{,}85$ µm.
2. **Indices.** $C_g = 8 / (6 \times 0{,}85) \approx 1{,}57$ et $C_{gk} = (4 - 1{,}5) / (3 \times 0{,}85) \approx 0{,}98$. La dispersion est bonne, mais le biais fait tomber $C_{gk}$ sous 1,33 : le moyen n'est pas capable en l'état.
3. **Après réglage.** Sans biais, $C_{gk} = 4 / (3 \times 0{,}85) \approx 1{,}57$, égal à $C_g$ : le moyen devient capable.

**Limite de l'essai.** Dix mesures ne suffisent pas pour une qualification : l'intervalle de confiance à 95 % de $C_g$ va de 0,86 à 2,28. Après le réglage, on refait l'étude avec au moins 25 mesures.

::: demonstration

**Données.** $T = 40$ µm ; 10 écarts à l'étalon : 1 ; 2 ; 0 ; 1 ; 3 ; 2 ; 1 ; 2 ; 1 ; 2 µm.

**On cherche.** Le biais, $s_g$, $C_g$ et $C_{gk}$, avant et après réglage.

**Raisonnement.** Démonstration directe : on calcule la moyenne et l'écart type de la série, puis on applique les formules des indices.

**Étape 1, les formules.** On note $e_i$ les $n$ écarts lus et $b$ le biais, leur moyenne :

$$b = \frac{1}{n}\sum_{i=1}^{n} e_i \qquad s_g = \sqrt{\frac{1}{n - 1}\sum_{i=1}^{n} (e_i - b)^2}$$

On en tire les deux indices :

$$C_g = \frac{0{,}2\,T}{6\,s_g} \qquad C_{gk} = \frac{0{,}1\,T - |b|}{3\,s_g}$$

**Étape 2, le biais.** La somme des écarts vaut 15 µm :

$$b = \frac{15}{10} = 1{,}5 \text{ µm}$$

**Étape 3, l'écart type.** Les écarts à 1,5 valent ± 0,5 huit fois et ± 1,5 deux fois. La somme des carrés vaut $8 \times 0{,}25 + 2 \times 2{,}25 = 6{,}5$ :

$$s_g = \sqrt{\frac{6{,}5}{9}} \approx 0{,}85 \text{ µm}$$

**Étape 4, les indices.** La bande vaut $0{,}2\,T = 8$ µm, sa demi-largeur $0{,}1\,T = 4$ µm :

$$C_g = \frac{8}{6 \times 0{,}85} \approx 1{,}57 \qquad C_{gk} = \frac{4 - 1{,}5}{3 \times 0{,}85} \approx 0{,}98$$

**Étape 5, après réglage.** Le biais devient nul, la dispersion ne change pas :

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
- **Cloche violette.** Après réglage du zéro, la cloche est centrée : elle est à 4 µm de chaque bord, au lieu de 2,5 µm du bord droit.
- **Interprétation.** $C_g$ juge la largeur de la cloche, $C_{gk}$ sa place : un biais se corrige souvent par un simple réglage.

## Exercice 5 — Le risque d'accepter près de la limite

**Difficulté : 4/5**

**Énoncé.** L'arbre Ø 50 g6 a pour limite haute 49,991 mm. La MMT a une incertitude élargie $U = 3{,}2$ µm, soit une incertitude-type $u = U/2 = 1{,}6$ µm. On admet que la valeur vraie suit une [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) centrée sur le résultat $x$, d'écart type $u$.

1. Un arbre mesure 49,990 mm, 1 µm sous la limite. Quelle est la probabilité que sa valeur vraie dépasse la limite ?
2. Même question pour un arbre mesuré à 49,9878 mm, à $U$ de la limite.
3. Jusqu'à quelle mesure peut-on accepter un arbre pour que ce risque reste sous 0,1 % ? Arrondir au dixième de micromètre.

**Solution**

1. **À 1 µm.** $z = 1 / 1{,}6 = 0{,}625$ et $P(Z > 0{,}625) \approx 27$ % : l'arbre a un peu plus d'une chance sur quatre d'être mauvais.
2. **À $U$.** $z = 3{,}2 / 1{,}6 = 2$ et $P(Z > 2) \approx 2{,}3$ % : c'est le risque maximal quand on retire $U$ de chaque côté.
3. **Risque 0,1 %.** Il faut $z \geq 3{,}09$, soit $x \leq 49{,}991 - 3{,}09 \times 0{,}0016 \approx 49{,}98606$ mm. On arrondit **vers le bas** pour rester sous 0,1 % : on accepte jusqu'à 49,9860 mm.

::: demonstration

**Données.** $L_{\max} = 49{,}991$ mm ; $u = 1{,}6$ µm ; résultats 49,990 et 49,9878 mm ; risque visé 0,1 %.

**On cherche.** $P(\text{valeur vraie} > L_{\max})$ pour chaque résultat, puis la limite d'acceptation pour 0,1 %.

**Raisonnement.** Démonstration directe : on centre et on réduit la distance à la limite, puis on lit la loi normale centrée réduite.

**Étape 1, la formule.** On note $z$ la distance à la limite, en écarts types :

$$z = \frac{L_{\max} - x}{u} \qquad \text{risque} = P(Z > z) = 1 - \Phi(z)$$

:::: calcul La limite d'acceptation pour un risque donné
- [3] On note $z_r$ le nombre tel que $P(Z > z_r) = r$. Le risque est au plus $r$ quand $z \geq z_r$ :

  $$\frac{L_{\max} - x}{u} \geq z_r$$

- [4] On multiplie par $u$, positif :

  $$L_{\max} - x \geq z_r\,u$$

- [1] On isole $x$ :

  $$x \leq L_{\max} - z_r\,u$$

::::

La limite basse, 49,975 mm, est au moins à 6 écarts types de ces résultats : son risque est négligeable.

**Étape 2, l'arbre à 49,990.** La distance à la limite vaut 1 µm :

$$z = \frac{49{,}991 - 49{,}990}{0{,}0016} = 0{,}625 \qquad P(Z > 0{,}625) \approx 0{,}266$$

**Étape 3, l'arbre à 49,9878.** La distance vaut 3,2 µm, soit $U = 2u$ :

$$z = \frac{3{,}2}{1{,}6} = 2 \qquad P(Z > 2) \approx 0{,}023$$

**Étape 4, la limite pour 0,1 %.** On cherche $z$ tel que $P(Z > z) = 0{,}001$, soit $\Phi(z) = 0{,}999$ ; la table donne $z \approx 3{,}09$ :

$$x \leq 49{,}991 - 3{,}09 \times 0{,}0016 \approx 49{,}98606 \text{ mm}$$

À 49,9861 mm, le risque dépasserait déjà 0,1 %. On retient 49,9860 mm, où il vaut ≈ 0,09 %.

**Conclusion.** À 1 µm de la limite, le risque est de ≈ 27 % ; il monterait à 50 % sur la limite même. Retirer $U$ le ramène à 2,3 % au plus. Un client qui exige 0,1 % impose une bande de garde de $3{,}09\,u \approx 4{,}94$ µm, arrondie à 5 µm.

:::

```python run
from math import floor
from statistics import NormalDist

UPPER_LIMIT_MM = 49.991
STANDARD_UNCERTAINTY_MM = 0.0016
RESULTS_MM = [49.990, 49.9878, 49.9860]
TARGET_RISK = 0.001
UM_PER_MM = 1000

standard = NormalDist()


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


for result in RESULTS_MM:
    z = (UPPER_LIMIT_MM - result) / STANDARD_UNCERTAINTY_MM
    risk = 1 - standard.cdf(z)
    print(f"x = {fr(result, 4)} : z = {fr(z, 3)}, risque ≈ {fr(100 * risk, 2)} %")
z_target = standard.inv_cdf(1 - TARGET_RISK)
acceptance = UPPER_LIMIT_MM - z_target * STANDARD_UNCERTAINTY_MM
rounded_down = floor(acceptance * 10_000) / 10_000
print(f"pour 0,1 % : z ≈ {fr(z_target, 2)}, limite ≈ {fr(acceptance, 5)} mm")
print(f"accepter jusqu'à {fr(rounded_down, 4)} mm")
guard_band = z_target * STANDARD_UNCERTAINTY_MM * UM_PER_MM
print(f"bande de garde ≈ {fr(guard_band, 2)} µm")
```

![Exercice 5 : limite haute 49,991 ; cloches d'écart type u = 1,6 µm centrées sur trois résultats ; à 49,990, 1 µm sous la limite, ≈ 27 % de la cloche dépasse ; à 49,9878, à U de la limite, ≈ 2,3 % ; à 49,9860, ≈ 0,1 %](img/dec-risque.svg)

**Sur le graphe.**

- **Ligne rouge.** C'est la limite haute, 49,991 mm.
- **Trois cloches.** Chacune est la loi de la valeur vraie pour un résultat ; l'aire coloriée au-delà de la limite est le risque.
- **Aires.** ≈ 27 % à 1 µm de la limite, ≈ 2,3 % à $U$, ≈ 0,1 % à 5 µm.
- **Interprétation.** Le risque baisse très vite quand on s'éloigne de la limite. La bande de garde protège le client ; elle coûte quelques micromètres de tolérance.

## Exercice 6 — Le litige avec le fournisseur

**Difficulté : 4/5**

Votre MMT, avec $U = 3{,}2$ µm, mesure un arbre Ø 50 g6 à 49,9710 mm, et vous le refusez. Le fournisseur le mesure avec son palmer (un micromètre), $U = 4$ µm, et trouve 49,9742 mm. Il conteste le refus.

1. Votre refus est-il prouvé ? Le fournisseur prouve-t-il la conformité ?
2. Les deux mesures se contredisent-elles ?
3. Comment sortir d'un litige où les deux mesures tombent dans la zone d'incertitude ?

![Exercice 6 : le même arbre Ø 50 g6 mesuré deux fois ; 1. chez vous, sur la MMT : 49,9710 mm, U = 3,2 µm ; 2. chez le fournisseur, au palmer d'atelier : 49,9742 mm, U = 4 µm](img/dec-litige.svg)

**Solution**

1. Votre non-conformité est prouvée. Le fournisseur ne prouve pas la conformité : sa propre valeur, 49,9742, est même sous la limite, et son intervalle est à cheval sur elle. Son incertitude plus grande joue contre lui.
2. Les deux mesures diffèrent de 3,2 µm. L'incertitude élargie de leur différence vaut ≈ 5,1 µm, davantage : elles sont compatibles et ne se contredisent pas. Votre refus tient.
3. On fait une mesure d'arbitrage avec un moyen plus précis, dont l'étalonnage est relié aux étalons nationaux. Ou bien on applique une règle écrite d'avance dans le contrat, par exemple partager le risque.

::: demonstration

**Données.** Limite basse $L_{\min} = 49{,}975$ mm ; votre mesure 49,9710 mm, $U_1 = 3{,}2$ µm ; celle du fournisseur 49,9742 mm, $U_2 = 4$ µm.

**On cherche.** Ce que prouve chaque mesure, puis si elles se contredisent.

**Raisonnement.** Démonstration directe : on applique la règle de décision à chaque mesure, puis on compare l'écart des mesures à l'incertitude de leur différence.

On note $x_1$ et $x_2$ les deux mesures. Votre refus est prouvé si $x_1 + U_1 < L_{\min}$ ; la conformité, côté limite basse, si $x_2 - U_2 \geq L_{\min}$. Les incertitudes de deux mesures indépendantes, au même facteur $k = 2$, [se combinent par leurs carrés](incertitude-gum-budget.md). Les mesures sont compatibles si :

$$|x_2 - x_1| \leq \sqrt{U_1^2 + U_2^2}$$

Le haut de votre intervalle reste sous la limite :

$$49{,}9710 + 0{,}0032 = 49{,}9742 < 49{,}975$$

Pour prouver la conformité, le bas de l'intervalle du fournisseur devrait atteindre la limite. Il en est loin :

$$49{,}9742 - 0{,}004 = 49{,}9702 < 49{,}975$$

Le haut de son intervalle dépasse la limite, donc son intervalle est à cheval :

$$49{,}9742 + 0{,}004 = 49{,}9782 > 49{,}975$$

L'incertitude élargie de la différence vaut :

$$\sqrt{U_1^2 + U_2^2} = \sqrt{3{,}2^2 + 4^2} = \sqrt{26{,}24} \approx 5{,}1 \text{ µm}$$

L'écart entre les deux mesures est plus petit :

$$49{,}9742 - 49{,}9710 = 0{,}0032 \text{ mm} = 3{,}2 \text{ µm} < 5{,}1 \text{ µm}$$

**Conclusion.** Votre non-conformité est prouvée et le fournisseur ne prouve rien. Les deux mesures sont à 3,2 µm l'une de l'autre, pour ≈ 5,1 µm d'incertitude : elles sont compatibles.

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
text = f"écart {gap:.1f} µm pour ≈ {combined_uncertainty_um:.1f} µm"
print(f"{text} : mesures {verdict}".replace(".", ","))
```

![Exercice 6 : limite basse 49,975 ; votre MMT mesure 49,9710 avec U = 3,2 µm : l'intervalle s'arrête à 49,9742, sous la limite : non-conformité prouvée ; le fournisseur mesure 49,9742 avec U = 4 µm : son intervalle va de 49,9702 à 49,9782 et traverse la limite : il ne prouve rien](img/dec-graphe-ex3.svg)

**Sur le graphe.**

- **Votre barre rouge.** Elle reste tout entière dans la zone hors tolérance.
- **Barre orange du fournisseur.** Elle traverse la limite 49,975 : une grande partie de son intervalle est hors tolérance.
- **Interprétation.** Celui qui affirme doit prouver : le fournisseur, avec un instrument plus flou, ne le peut pas.

## Exercice 7 — Le procédé ou la mesure ? (exercice pivot : diagnostic d'une capabilité)

**Difficulté : 5/5**

**Énoncé.** Sur l'arbre Ø 50 g6, $T = 16$ µm, l'audit qualité relève 50 arbres mesurés au palmer d'atelier. La production est stable, sa moyenne est centrée et l'écart type observé vaut $\sigma_{\text{obs}} = 2{,}2$ µm. Le responsable de production veut changer de tour, car le procédé « n'est pas capable ». Une étude du palmer sur étalon donne $s_g = 1{,}2$ µm, sans biais notable.

**Rappel.** [La capabilité du procédé](../fil-4-statistiques/msp-capabilite.md) : $C_p = T / (6\,\sigma)$ compare la tolérance à la largeur $6\,\sigma$ de la production ; on exige en général $C_p \geq 1{,}33$.

**Rappel.** [Des sources indépendantes](incertitude-gum-budget.md) s'ajoutent par leurs carrés : la variance observée est la somme de la variance du procédé et de celle de la mesure, $\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + s_g^2$.

1. Calculer le $C_p$ observé. Que conclurait-on sans regarder la mesure ?
2. Calculer l'écart type du procédé seul, puis son $C_p$.
3. Calculer le $C_g$ du palmer.
4. Quel $s_g$ maximal faut-il pour que le $C_p$ observé atteigne 1,33 ? Et pour que $C_g$ atteigne aussi 1,33 ?

![Exercice 7 : la dispersion observée sur les arbres, 2,2 µm, mélange la dispersion du tour et celle du palmer ; comme pour un triangle rectangle, les écarts types se composent par leurs carrés : 2,2² = σ_proc² + 1,2², σ_proc ≈ 1,84 µm](img/dec-procede.svg)

**Solution**

1. **Vu de loin.** $C_p = 16 / (6 \times 2{,}2) \approx 1{,}21 < 1{,}33$ : on croirait le tour insuffisant.
2. **Le procédé seul.** $\sigma_{\text{proc}} = \sqrt{2{,}2^2 - 1{,}2^2} = \sqrt{3{,}4} \approx 1{,}84$ µm, donc $C_p \approx 1{,}45 \geq 1{,}33$ : le tour est capable.
3. **Le palmer.** $C_g = 0{,}2 \times 16 / (6 \times 1{,}2) \approx 0{,}44$ : très loin de 1,33. C'est la mesure qui gonfle la dispersion.
4. **Moyen à viser.** Il faut $\sigma_{\text{obs}} \leq 16 / (6 \times 1{,}33) \approx 2{,}005$ µm, donc $s_g \leq \sqrt{2{,}005^2 - 3{,}4} \approx 0{,}787$ µm. Pour $C_g \geq 1{,}33$, il faut plus fin : $s_g \leq 3{,}2 / (6 \times 1{,}33) \approx 0{,}40$ µm.

**Décision : garder le tour, qui est capable avec $C_p \approx 1{,}45$ ; remplacer le palmer par un moyen de $s_g \leq 0{,}40$ µm, comme la MMT du cours, puis refaire l'étude de capabilité.**

**Limite du diagnostic.** Avec 50 arbres, l'intervalle de confiance à 95 % du $C_p$ observé va de 0,97 à 1,45. Le nouveau relevé dira si le tour dépasse bien 1,33.

::: demonstration

**Données.** $T = 16$ µm ; $\sigma_{\text{obs}} = 2{,}2$ µm ; $s_g = 1{,}2$ µm ; seuil 1,33.

**On cherche.** Les $C_p$ observé et réel, le $C_g$ du palmer et les deux $s_g$ maximaux.

**Raisonnement.** Démonstration directe : on sépare les deux sources de dispersion par leurs variances, puis on applique les formules des indices.

**Étape 1, les formules.** Le procédé et la mesure sont indépendants, donc leurs variances s'ajoutent :

$$\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + s_g^2 \qquad C_{p,\text{obs}} = \frac{T}{6\,\sigma_{\text{obs}}}$$

On note $c$ le seuil. $C_{p,\text{obs}} \geq c$ équivaut à $\sigma_{\text{obs}} \leq T/(6c)$, d'où :

$$s_g \leq \sqrt{\left(\frac{T}{6\,c}\right)^2 - \sigma_{\text{proc}}^2}$$

**Étape 2, le $C_p$ observé.** On divise la tolérance par six écarts types observés :

$$C_{p,\text{obs}} = \frac{16}{6 \times 2{,}2} = \frac{16}{13{,}2} \approx 1{,}21$$

**Étape 3, le procédé seul.** On retire la variance de la mesure :

$$\sigma_{\text{proc}}^2 = 2{,}2^2 - 1{,}2^2 = 4{,}84 - 1{,}44 = 3{,}4 \qquad \sigma_{\text{proc}} \approx 1{,}84 \text{ µm}$$

Le $C_p$ du tour vaut alors :

$$C_p = \frac{16}{6 \times 1{,}84} \approx 1{,}45$$

**Étape 4, le palmer.** La bande permise vaut 20 % de 16 µm, soit 3,2 µm :

$$C_g = \frac{3{,}2}{6 \times 1{,}2} = \frac{3{,}2}{7{,}2} \approx 0{,}44$$

**Étape 5, le moyen à viser.** On veut $C_{p,\text{obs}} \geq 1{,}33$, soit :

$$\sigma_{\text{obs}} \leq \frac{16}{6 \times 1{,}33} \approx 2{,}005 \text{ µm}$$

On remplace $\sigma_{\text{obs}}^2$ par $3{,}4 + s_g^2$, puis on isole $s_g$, qui est positif :

$$s_g^2 \leq 2{,}005^2 - 3{,}4 \approx 0{,}620 \qquad s_g \leq 0{,}787 \text{ µm}$$

Pour $C_g \geq 1{,}33$, on isole $s_g$ comme à l'exercice 3 :

$$s_g \leq \frac{3{,}2}{6 \times 1{,}33} \approx 0{,}40 \text{ µm}$$

**Conclusion.** Le tour est capable, $C_p \approx 1{,}45$ ; le palmer, $C_g \approx 0{,}44$, fausse le diagnostic. Un moyen de $s_g \leq 0{,}787$ µm suffit pour que le $C_p$ observé atteigne 1,33. Il faut $s_g \leq 0{,}40$ µm pour que le moyen soit lui-même qualifié.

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
print(f"σ du procédé ≈ {fr(process_sigma)} µm")
print(f"Cp du tour ≈ {fr(capability(process_sigma))}")
print(f"Cg du palmer ≈ {fr(gauge_capability)}")
print(f"s_g maximal pour Cp : ≈ {fr(max_gauge, 3)} µm")
qualified = BAND_SHARE * TOLERANCE_UM / (6 * THRESHOLD)
print(f"s_g maximal pour Cg : ≈ {fr(qualified)} µm")
```

![Exercice 7 : Cp selon l'écart type s_g du moyen de mesure, pour un tour d'écart type 1,84 µm ; avec le palmer, s_g = 1,2 µm, Cp observé ≈ 1,21 ; le seuil 1,33 est atteint pour s_g ≈ 0,787 µm ; sans erreur de mesure, Cp ≈ 1,45](img/dec-procede-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est le $C_p$ observé selon l'écart type $s_g$ du moyen de mesure, le tour restant le même.
- **Point rouge.** Avec le palmer, $s_g = 1{,}2$ µm, la courbe tombe à 1,21.
- **Tirets rouges.** Le seuil 1,33 est franchi pour $s_g \approx 0{,}787$ µm.
- **Tirets violets.** En $s_g = 0$, on retrouve le $C_p$ du tour seul, 1,45.
- **Interprétation.** Avant d'accuser une machine, on qualifie le moyen de mesure : une mauvaise mesure fait paraître mauvais un bon procédé.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une cote est tolérancée 20 ± 0,01 mm, et on la mesure avec une incertitude élargie de 2 µm. Entre quelles mesures la conformité est-elle prouvée ?
2. Une tolérance vaut 60 µm et l'incertitude élargie 12 µm. La règle du 4:1 est-elle respectée ? Quelle part de la tolérance reste utile ?
3. Pour cette tolérance de 60 µm, 25 mesures d'un étalon ont un écart type de 1 µm. Combien vaut $C_g$ ?
4. Le même appareil a un biais de 3 µm. Combien vaut $C_{gk}$, et que faut-il faire ?
5. Cette question vient du cours sur la loi normale. Quel pourcentage des valeurs dépasse la moyenne de plus de deux écarts types ?

**Solution**

1. **De 19,992 à 20,008 mm.** On retire 0,002 mm de chaque côté. À revoir : [La règle de décision](#la-regle-de-decision).
2. **Oui, et 60 % restent utiles.** Le rapport vaut 5, et l'on perd 24 µm sur 60. À revoir : [La règle du 4:1](#la-regle-du-4-1).
3. **2.** La bande réservée mesure 12 µm et six écarts types mesurent 6 µm. À revoir : [Les indices Cg et Cgk](#les-indices-cg-et-cgk).
4. **1, sous 1,33.** Il reste 3 µm de marge pour trois écarts types de 1 µm. On corrige le biais, puis on refait l'étude. À revoir : l'[exercice 4](#exercice-4-un-comparateur-capable-mais-decale).
5. **Environ 2,3 %.** C'est le risque d'une pièce mesurée juste sur la limite d'acceptation. À revoir : [Loi normale et échantillonnage](../fil-4-statistiques/loi-normale-echantillonnage.md).

## L'essentiel

- Une conformité se prouve en tenant compte de l'incertitude ; la preuve revient à celui qui affirme :
  - $\boldsymbol{L_{\min} + U \leq x \leq L_{\max} - U}$
- Une non-conformité se prouve aussi :
  - $\boldsymbol{x + U < L_{\min} \quad \text{ou} \quad x - U > L_{\max}}$
- Autour de chaque limite, une zone d'incertitude de largeur $2U$ empêche toute décision prouvée : on mesure mieux, ou l'on applique le contrat.
- L'usage demande une tolérance d'au moins quatre fois l'incertitude élargie :
  - $\boldsymbol{T / U \geq 4}$
- Les indices du moyen de mesure se calculent cote par cote et se refont à intervalles fixes ; seuil usuel 1,33 :
  - $\boldsymbol{C_g = \frac{0{,}2\,T}{6\,s_g}}$
  - $\boldsymbol{C_{gk} = \frac{0{,}1\,T - |\bar{x} - x_{\text{réf}}|}{3\,s_g}}$
- Une limite d'acceptation s'arrondit vers l'intérieur de la tolérance.
- À quoi cela sert : accepter ou refuser une pièce, choisir un instrument, régler un litige.
- Image mentale : une mesure est une barre, pas un point ; on juge la barre entière.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prouver une conformité | $L_{\min} + U \leq x \leq L_{\max} - U$ | Les formules |
| Prouver une non-conformité | $x + U < L_{\min}$ ou $x - U > L_{\max}$ | Les formules |
| Retirer moins que $U$ (édition 2017) | bande de garde $1{,}65\,u$ pour 95 % de probabilité de conformité | Les formules |
| Choisir un moyen de mesure | règle du 4:1 : $T/U \geq 4$ | Les formules |
| Comparer plusieurs instruments | $T/U$ et part utile $1 - 2U/T$ | Exercice 1 |
| Classer une série | conformité, non-conformité, zone d'incertitude | Exercice 2 |
| Trouver l'écart type permis pour $C_g \geq 4/3$ | $s_g \leq T/40$ | Les formules, exercice 3 |
| Qualifier un instrument | 25 mesures d'un étalon au moins, puis $C_g$ et $C_{gk} \geq 1{,}33$ | Les formules |
| Séparer dispersion et biais | $C_g$ bon, $C_{gk}$ faible : régler le zéro | Exercice 4 |
| Chiffrer le risque près d'une limite | $P(Z > (L_{\max} - x)/u)$ | Exercice 5 |
| Viser un risque $r$ | accepter jusqu'à $L_{\max} - z_r\,u$, où $P(Z > z_r) = r$ | Exercice 5 |
| Trancher près d'une limite | moyenne de plusieurs mesures, $U$ baisse | Exemple travaillé |
| Comparer deux mesures | écart $\leq \sqrt{U_1^2 + U_2^2}$ | Exercice 6 |
| Gérer un litige | mesure d'arbitrage ou règle du contrat | Exercice 6 |
| Séparer procédé et mesure | $\sigma_{\text{obs}}^2 = \sigma_{\text{proc}}^2 + s_g^2$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Comité commun pour les guides en métrologie, *The role of measurement uncertainty in conformity assessment*, guide JCGM 106, Bureau international des poids et mesures, 2012 (en anglais)](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf) : « Les limites d'acceptation et le risque restant », « Ce que la règle du 4:1 garantit ». Principe de « Ce que comparent Cg et Cgk ».
- [Miriam Andrejiová et Zuzana Kimáková, *Indices Cg and Cgk in the assessment of the measuring device capability*, université technique de Košice, 2014, en anglais](https://annals.fih.upt.ro/pdf-full/2014/ANNALS-2014-4-17.pdf) : « Ce que comparent Cg et Cgk ».
- [Vendula Samelova et ses coauteurs, article de la revue *Machines*, université de technologie de Brno, 2024 (en anglais)](https://www.mdpi.com/2075-1702/12/12/841) : bande de garde $1{,}65\,u$ de l'édition 2017 de la norme.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser la loi normale](https://youtu.be/obbgLyTmgsY)
- [Vidéo — Fouad Hatim : Règle de décision et déclaration de la conformité](https://youtu.be/81TLa36nwYM)
- [Vidéo — Arnaud Brugère, lycée Branly (Lyon) : Mesurage et incertitude-type](https://youtu.be/S2KFnJZOi7Q)
- [YouTube — décision de conformité et incertitude de mesure](https://www.youtube.com/results?search_query=d%C3%A9claration+de+conformit%C3%A9+incertitude+de+mesure+ISO+14253)
- [YouTube — capabilité des moyens de mesure Cg Cgk](https://www.youtube.com/results?search_query=capabilit%C3%A9+moyen+de+mesure+Cg+Cgk)
- [ISO 14253-1, règles de décision pour prouver la conformité](https://www.iso.org/fr/standard/70137.html)
- [Teodor Tiplica, *Métrologie*, livre en ligne, chapitre « Capabilité des systèmes de mesure »](https://bookdown.org/teodor_tiplica/book_metrology/CapaSM.html)
- [Wikipédia, analyse des systèmes de mesure (en anglais)](https://en.wikipedia.org/wiki/Measurement_system_analysis)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
