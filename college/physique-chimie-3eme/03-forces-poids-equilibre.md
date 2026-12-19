---
id: Timmy-PHY-3EM-FOR-003
titre: Forces, poids et équilibre : P = m·g
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, force, poids, newton, équilibre, actions mécaniques, P = m g]
ordre: 3
resume: Une force modélise une action mécanique capable de modifier le mouvement d'un objet ou de le déformer. Elle se représente par une flèche et se mesure en newton (N). Le poids P = m·g est la force d'attraction de la Terre (g ≈ 9,8 N/kg). Un objet soumis à des forces qui se compensent est en équilibre.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [mouvement et vitesse](02-mouvement-vitesse-referentiel.md) · **Sert à** : [pression p = F/S](07-changements-etat-pression.md), [énergie et travail](04-energie-formes-transferts.md) → lois de Newton (2de) · [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · mouvement et interactions : actions mécaniques, modélisation par une force (direction, sens, valeur, point d'application), poids, équilibre d'un objet soumis à deux forces opposées

# Ce que la notion représente

## Une action mécanique peut modifier un mouvement

Pousser un carton sur le tapis, le soulever avec le robot à ventouses, le freiner : ce sont des **actions mécaniques**. Une action peut mettre un objet en mouvement, l'arrêter, le dévier, ou le déformer (écraser un ressort). On la modélise par une **force**.

::: facile
Une **force** modélise une action mécanique.
Elle peut : mettre en mouvement, arrêter, dévier, déformer.
Elle se mesure en **newton (N)**.
:::

## Une force est une flèche

Une force se représente par une **flèche** (un segment fléché) qui dit :

- le **point d'application** (où l'action s'exerce : la base de la flèche) ;
- la **direction** (la droite qui porte la flèche, souvent horizontale ou verticale) ;
- le **sens** (vers où pointe la flèche) ;
- la **valeur** (l'intensité, en newtons), souvent écrite à côté : on choisit une échelle, par exemple $1\,cm \hat{=} 50\,N$.

![1. Un carton poussé vers la droite : flèche horizontale de valeur 100 N, échelle 1 cm = 50 N. 2. Le même carton suspendu : flèche verticale vers le bas, son poids P = 118 N](img/forces-representation.svg)

## Le poids est la force d'attraction de la Terre

Tout objet possédant une masse est attiré par la Terre : c'est le **poids** $\vec{P}$, une force verticale, dirigée vers le bas, appliquée au centre de gravité de l'objet. Près du sol terrestre, sa valeur est :

$$P = m \times g$$

avec $m$ la masse en kg et $g \approx 9{,}8\,N/kg$ (intensité de la pesanteur, parfois arrondie à $10\,N/kg$ dans les exercices simples — l'énoncé précise la valeur à utiliser).

**Ce que cela représente.** Le poids, pas la masse : la masse d'un carton de $12\,kg$ reste $12\,kg$ partout ; son poids sur Terre vaut $P = 12 \times 9{,}8 = 117{,}6\,N \approx 118\,N$, et sur la Lune environ 6 fois moins.

::: facile
Le **poids** P = m × g se mesure en **newton (N)**.
C'est la force d'attraction de la Terre, verticale vers le bas.
g ≈ 9,8 N/kg près du sol terrestre.
Exemple : m = 12 kg donne P ≈ 118 N.
:::

```mermaid
flowchart TB
    A["Action mécanique<br/>(pousser, tirer, attirer)"] --> F["Force : flèche<br/>direction, sens, valeur (N)"]
    T["Terre"] -->|"attire"| P["Poids P = m·g<br/>vertical vers le bas"]
    F --> E["Effets : modifier le mouvement,<br/>déformer, ou équilibrer"]
```

> **À retenir** : une force se représente par une flèche et se mesure en newtons ; le poids vaut $P = m\,g$ avec $g \approx 9{,}8\,N/kg$.

## L'équilibre : des forces qui se compensent

Un objet soumis à **deux forces opposées et de même valeur** (même direction, sens contraires, mêmes newtons) est en **équilibre** : il reste immobile ou garde un mouvement rectiligne uniforme. Exemple : un carton posé sur le tapis est soumis à son poids $\vec{P}$ (vers le bas) et à la réaction du tapis $\vec{R}$ (vers le haut) ; si $P = R$, le carton est en équilibre.

![Le carton en équilibre : flèche P vers le bas (118 N) et flèche R vers le haut (118 N), de même longueur, même direction, sens contraires](img/forces-equilibre.svg)

# Les formules

## Poids et masse

$$P = m \times g \qquad m = \frac{P}{g} \qquad g = \frac{P}{m}$$

**Ce que cela représente.**

- **Données.** Un carton de masse $m = 12\,kg$ ; $g = 9{,}8\,N/kg$.
- **Méthode.** $P = m \times g$.
- **Résultat.**

  $$P = 12 \times 9{,}8 = 117{,}6\,N \approx 118\,N$$

- **Interprétation.** Le robot à ventouses doit exercer une force d'au moins 118 N pour soulever le carton (en pratique davantage, pour vaincre les frottements et accélérer).

| Symbole | Signification | Unité SI | Exemple atelier |
|---|---|---|---|
| $P$ | poids (valeur) | N | carton de 12 kg : ≈ 118 N |
| $m$ | masse | kg | carton : 12 kg |
| $g$ | intensité de la pesanteur | N/kg | 9,8 N/kg près du sol |
| $F$ | valeur d'une force quelconque | N | poussée du vérin |

## Condition d'équilibre (deux forces)

$$\vec{F_1} + \vec{F_2} = \vec{0} \iff F_1 = F_2 \text{ et même direction, sens contraires}$$

## Le regard du Système international

- Unité de force : le **newton (N)**, unité dérivée du SI : $1\,\text{N} = 1\,\text{kg·m·s}^{-2}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units). Le poids de 1 kg vaut $9{,}8\,N$ : $1\,kg \times 9{,}8\,m/s^2 = 9{,}8\,kg·m/s^2 = 9{,}8\,N$ ✓.
- $g$ s'exprime en **N/kg**, qui est équivalent à m/s² : $1\,\text{N/kg} = 1\,\text{m/s}^2$.

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $P = m \times g$ | $kg \times N/kg = N$ ✓ |
| $g = P/m$ | $N / kg = m·s^{-2}$ ✓ |

**Règle.** La masse se convertit en kg **avant** le calcul : $m = 500\,g = 0{,}5\,kg$, donc $P = 0{,}5 \times 9{,}8 = 4{,}9\,N$. Ne jamais calculer $P = 500 \times 9{,}8$ en gardant des grammes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Mouvement (ch. 2)"] -->|"une force le modifie"| F["Force : flèche en N"]
    F --> P["Poids P = m·g"]
    F --> E["Équilibre : deux forces opposées"]
    P --> PR["Pression p = F/S (ch. 7)"]
    P --> EN["Travail d'une force, énergie (ch. 4)"]
    E --> NE["Lois de Newton (2de)"]
```

Le [chapitre 2](02-mouvement-vitesse-referentiel.md) a décrit le mouvement ; ce chapitre explique **ce qui le modifie** : les forces. Le poids $P = m\,g$ sert au chapitre 7 (pression) et au chapitre 4 (énergie potentielle de position, en 2de). La [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md) de la technologie décrit les mêmes actions (vérin, ventouse) avec des grandeurs mécaniques.

# Exemple travaillé

**Le robot à ventouses peut-il soulever le carton ?** Le carton a une masse $m = 12\,kg$. La ventouse exerce une force verticale vers le haut de valeur $F = 150\,N$. ($g = 9{,}8\,N/kg$.)

**Étape 1, calculer le poids.**

$$P = m \times g = 12 \times 9{,}8 = 117{,}6\,N$$

**Étape 2, comparer.** $F = 150\,N > P = 117{,}6\,N$ : la force de la ventouse dépasse le poids.

**Étape 3, conclure.** Les deux forces ne se compensent pas : il reste une force résultante vers le haut de $150 - 117{,}6 = 32{,}4\,N$ : **le carton est soulevé** (et accéléré vers le haut).

```python run
m, g, F = 12, 9.8, 150
P = m * g
print(f"P = {m} × {g} = {P} N")
print(f"F - P = {F - P:.1f} N > 0 -> le carton est soulevé")
```

![Deux flèches verticales sur le carton : P = 117,6 N vers le bas, F = 150 N vers le haut ; la résultante 32,4 N vers le haut](img/forces-exemple-ventouse.svg)

**Sur le graphe.** La flèche vers le haut est plus longue que celle vers le bas : la différence, 32,4 N, est la force qui met le carton en mouvement vers le haut.

**Étape 4, interpréter.** Pour un équilibre exact (soulever sans accélérer), il faudrait $F = P = 117{,}6\,N$. En pratique on garde une marge : 150 N est un bon réglage.

# Pièges classiques

> **Piège 1** : confondre masse et poids encore. « Le carton pèse 12 kg » est un abus de langage courant : la masse est 12 kg, le **poids** est 117,6 N **Détection :** le poids s'exprime en newtons, jamais en kg.

> **Piège 2** : calculer P = m × g avec des grammes. $m = 500\,g$ donne $P = 500 \times 9{,}8 = 4900$ « N » faux : il faut $m = 0{,}5\,kg$, donc $P = 4{,}9\,N$ **Détection :** convertir la masse en kg avant.

> **Piège 3** : oublier la direction et le sens. Deux forces de même valeur mais de directions différentes ne s'équilibrent pas : par exemple 100 N vers la droite et 100 N vers le haut laissent l'objet en mouvement en diagonale **Détection :** même direction ET sens contraires ET même valeur pour l'équilibre.

> **Piège 4** : confondre valeur de la force et longueur de la flèche sans échelle. Sur un schéma, 2 cm peuvent représenter 100 N si l'échelle est 1 cm = 50 N : la valeur se lit avec l'échelle, pas « au jugé » **Détection :** écrire l'échelle sur le dessin.

> **Piège 5** : penser qu'un objet en mouvement n'est soumis à aucune force. Un carton qui glisse à vitesse constante sur le tapis est soumis à des forces qui se compensent (poids, réaction, frottements) **Détection :** l'équilibre ne signifie pas « aucune force », mais « somme des forces nulle ».

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Poids de trois objets (×1)

Calculer le poids (en N, valeur approchée à l'unité) de : 1. une pièce de $m = 2\,kg$ ; 2. un carton de $m = 12\,kg$ ; 3. une vis de $m = 50\,g$. ($g = 9{,}8\,N/kg$.)

**Solution**

1. $P = 2 \times 9{,}8 = 19{,}6\,N \approx 20\,N$.
2. $P = 12 \times 9{,}8 = 117{,}6\,N \approx 118\,N$.
3. $m = 50\,g = 0{,}05\,kg$, donc $P = 0{,}05 \times 9{,}8 = 0{,}49\,N$.

Vérification : la vis de 50 g pèse environ le poids d'une pièce de 5 g × 10 : $0{,}49\,N$ est cohérent avec $g \approx 10\,N/kg$ (0,5 N).

::: demonstration

**Données.** $m$ en kg, $g = 9{,}8\,N/kg$.

**On cherche.** $P$.

**Raisonnement.** Par définition du poids :

$$P = m \times g$$

**Conclusion.** $P = m\,g$, homogène en newtons. Toute masse exprimée en g doit être convertie en kg avant : $1\,g = 10^{-3}\,kg$. **Analyse d'unités** : $kg \times N/kg = N$ ✓.

:::

```python run
g = 9.8
for m_kg, nom in [(2, "pièce 2 kg"), (12, "carton 12 kg"), (0.05, "vis 50 g")]:
    print(f"{nom} : P = {m_kg} × {g} = {m_kg*g:.2f} N")
```

## Exercice 2 — Masse à partir du poids (×2)

Une presse exerce sur une pièce une force de $F = 392\,N$ verticale vers le bas. Quelle masse cela représente-t-il (c'est-à-dire quel objet de cette masse aurait ce poids) ? ($g = 9{,}8\,N/kg$.)

**Solution.** On inverse $P = m \times g$ :

$$m = \frac{P}{g} = \frac{392}{9{,}8} = 40\,kg$$

Vérification : $40 \times 9{,}8 = 392\,N$ ✓.

::: demonstration

**Données.** $P$ en N, $g$ en N/kg.

**On cherche.** $m$.

**Raisonnement.** De $P = m\,g$, on divise les deux membres par $g \neq 0$ :

$$m = \frac{P}{g}$$

**Conclusion.** $m = \dfrac{P}{g}$, homogène : $N / (N/kg) = kg$ ✓.

:::

```python run
g, P = 9.8, 392
m = P / g
print(f"m = {P}/{g} = {m} kg ; vérification : {m} × {g} = {m*g} N")
```

## Exercice 3 — Lecture de schéma avec échelle (×3)

Sur un schéma, l'échelle est $1\,cm \hat{=} 40\,N$. Une flèche horizontale vers la droite mesure 3 cm ; une autre, verticale vers le bas, mesure 2,5 cm.

1. Quelles sont les valeurs des deux forces ?
2. Le sens et la direction de chaque force.

**Solution.**

1. $F_1 = 3 \times 40 = 120\,N$ (horizontale, vers la droite) ; $P = 2{,}5 \times 40 = 100\,N$ (verticale, vers le bas).
2. Voir le schéma : la première pousse, la seconde est un poids.

::: demonstration

**Données.** Échelle $e$ (N/cm), longueur $L$ (cm) d'une flèche.

**On cherche.** La valeur $F$.

**Raisonnement.** L'échelle signifie que chaque centimètre représente $e$ newtons :

$$F = L \times e$$

**Conclusion.** $F = L\,e$ ; $e$ a pour unité N/cm, donc $L \times e$ est en N ✓.

:::

```python run
e = 40
print("flèche de 3 cm :", 3 * e, "N (horizontale, droite)")
print("flèche de 2,5 cm :", 2.5 * e, "N (verticale, bas)")
```

![Deux flèches : 3 cm vers la droite (120 N), 2,5 cm vers le bas (100 N), échelle 1 cm = 40 N](img/forces-ex3-echelle.svg)

**Sur le graphe.** Plus la flèche est longue, plus la force est grande : 3 cm > 2,5 cm donc 120 N > 100 N.

## Exercice 4 — Équilibre du carton sur le tapis (×4, exercice pivot : cellule de palettisation)

Un carton de $12\,kg$ est posé sur le tapis de la cellule de palettisation. Le tapis exerce sur lui une réaction verticale $\vec{R}$ vers le haut.

1. Calculer le poids $\vec{P}$ du carton. Représenter les deux forces sur un schéma (échelle $1\,cm \hat{=} 40\,N$).
2. Quelle doit être la valeur de $\vec{R}$ pour que le carton soit en équilibre ?
3. Quelle longueur mesurerait alors la flèche de $\vec{R}$ sur le schéma ?

**Solution.**

1. $P = 12 \times 9{,}8 = 117{,}6\,N$ (vertical, vers le bas).
2. Pour l'équilibre, il faut $\vec{R}$ verticale vers le haut avec $R = P = 117{,}6\,N$.
3. Longueur de la flèche : $L = \dfrac{R}{e} = \dfrac{117{,}6}{40} \approx 2{,}94\,cm \approx 3\,cm$. Les deux flèches ont alors la même longueur.

::: demonstration

**Données.** Poids $\vec{P}$, réaction $\vec{R}$, échelle $e$.

**On cherche.** La condition d'équilibre et la longueur de flèche.

**Raisonnement.** L'équilibre de deux forces impose : même direction, sens contraires, même valeur : $R = P$. La longueur sur le schéma vaut $L = \dfrac{F}{e}$ pour une force de valeur $F$. Donc :

$$L_R = \frac{P}{e}$$

**Conclusion.** À l'équilibre, $R = P$ et les deux flèches ont la même longueur $L = P/e$ ✓.

:::

```python run
m, g, e = 12, 9.8, 40
P = m * g
print(f"P = {P} N ; R = {P} N ; longueur de flèche = {P/e:.2f} cm")
```

![Le carton en équilibre : deux flèches verticales de même longueur (≈ 3 cm), P = 117,6 N vers le bas, R = 117,6 N vers le haut](img/forces-ex4-equilibre.svg)

**Sur le graphe.** Les deux flèches ont la même longueur : c'est le dessin de l'équilibre.

## Exercice 5 — Poids en lettres et comparaison Terre/Lune (×5, synthèse)

Un objet de masse $m$ a un poids $P_T$ sur Terre ($g_T = 9{,}8\,N/kg$) et $P_L$ sur la Lune ($g_L \approx 1{,}6\,N/kg$).

1. Exprimer $P_T$ et $P_L$ en fonction de $m$, $g_T$, $g_L$.
2. Montrer que $\dfrac{P_T}{P_L} = \dfrac{g_T}{g_L}$.
3. Application : calculer ce rapport et le poids sur la Lune d'un carton de 12 kg. La masse change-t-elle ?

**Solution.**

1. $P_T = m\,g_T$ et $P_L = m\,g_L$.
2. $\dfrac{P_T}{P_L} = \dfrac{m\,g_T}{m\,g_L} = \dfrac{g_T}{g_L}$ (la masse se simplifie).
3. $\dfrac{9{,}8}{1{,}6} \approx 6{,}1$ ; $P_L = 12 \times 1{,}6 = 19{,}2\,N$. La **masse** reste 12 kg : seule la force d'attraction change.

::: demonstration

**Théorème.** Le rapport des poids d'un même objet sur deux astres vaut le rapport des intensités de pesanteur :

$$\frac{P_1}{P_2} = \frac{g_1}{g_2}$$

**Démonstration.** $P_1 = m\,g_1$ et $P_2 = m\,g_2$. En divisant membre à membre (les deux poids sont non nuls) :

$$\frac{P_1}{P_2} = \frac{m\,g_1}{m\,g_2} = \frac{g_1}{g_2}$$

car la masse $m$, identique, se simplifie. **Interprétation** : la masse est une propriété **intrinsèque** de l'objet ; le poids dépend de l'astre. **Analyse d'unités** : $\dfrac{N/kg}{N/kg}$ est sans unité ✓.

:::

```python run
m, gT, gL = 12, 9.8, 1.6
print(f"P_T = {m*gT:.1f} N ; P_L = {m*gL:.1f} N ; rapport = {gT/gL:.2f}")
print(f"masse sur la Lune : toujours {m} kg")
```

# Ce qu'il faut retenir

- Une **force** modélise une action mécanique : flèche (point d'application, direction, sens) + valeur en **newtons (N)**.
- Le **poids** est l'attraction terrestre :
  - $\boldsymbol{P = m \times g}$ avec $g \approx 9{,}8\,N/kg$ (vertical, vers le bas)
  - $\boldsymbol{m = \dfrac{P}{g}}$
- Deux forces **opposées et de même valeur** s'équilibrent : l'objet est en équilibre.
- $1\,\text{N} = 1\,\text{kg·m·s}^{-2}$ (unité dérivée du SI).
- Masse (kg, ne change pas) ≠ poids (N, dépend de l'astre).
- Image mentale : la flèche du poids, toujours verticale vers le bas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un poids | $P = m \times g$ (m en kg !) | Exemple travaillé |
| Trouver la masse depuis un poids | $m = \frac{P}{g}$ | Exercice 2 |
| Lire une force sur un schéma | valeur = longueur × échelle | Exercice 3 |
| Savoir si deux forces s'équilibrent | même direction, sens contraires, même valeur | Exercice 4 |
| Comparer poids sur deux astres | $\frac{P_1}{P_2} = \frac{g_1}{g_2}$ | Exercice 5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — forces et poids, 3e : P = m g](https://www.youtube.com/results?search_query=force+poids+P%3Dmg+3%C3%A8me+cours)
- [YouTube — représenter une force, échelle](https://www.youtube.com/results?search_query=repr%C3%A9senter+une+force+fl%C3%A8che+%C3%A9chelle+3%C3%A8me)
- [Chaîne d'énergie (technologie 3e)](../technologie-3eme/02-chaine-energie.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
