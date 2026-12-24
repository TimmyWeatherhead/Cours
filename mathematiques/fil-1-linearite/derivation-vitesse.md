---
id: Timmy-MAT-LIN-DVIT-001
titre: La dérivation : de la vitesse moyenne à la vitesse instantanée
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, dérivation, tangente, vitesse, accélération, profil de mouvement]
metiers: [Méthodes, Automatisme, Conception mécanique et calcul]
ordre: 4
resume: Le nombre dérivé est la pente de la tangente, limite des pentes des sécantes. Il donne la vitesse instantanée, le sens de variation et les extremums ; appliqué deux fois, il vérifie qu'un axe de machine respecte ses limites de vitesse et d'accélération.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md), [fonctions de référence et second degré](fonctions-reference-second-degre.md), [polynômes du second degré](polynomes-second-degre.md) · **Sert à** : [suites et limites](suites-limites.md), [exponentielle et logarithme](exponentielle-logarithme.md), [intégrales](integrales.md), [dérivées et différentielles (F111)](derivees-differentielles.md), [équations différentielles](equations-differentielles.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · dérivation : taux de variation, sécante, nombre dérivé, tangente, approximation affine, fonction dérivée, dérivées des fonctions usuelles, opérations, sens de variation et extremums · la dérivée seconde est utilisée ici comme en physique ; elle est étudiée en terminale

**À la fin de ce cours, vous saurez :**

- calculer un nombre dérivé avec un taux de variation (exercice 3) ;
- dériver une somme, une puissance et un produit (exercices 1, 4 et 5) ;
- écrire l'équation d'une tangente et s'en servir pour estimer une valeur (exercices 2 et 3) ;
- trouver un maximum ou un minimum avec le signe de la dérivée (exercices 1, 4, 5 et 7) ;
- passer de la position à la vitesse, puis à l'accélération (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La vitesse moyenne est la pente d'une sécante

Vous parcourez 100 km en 1 h : votre vitesse moyenne est de 100 km/h. Pourtant, le compteur a affiché 50 km/h en ville et 130 km/h sur l'autoroute. Le trajet donne une moyenne, le compteur donne la vitesse **à l'instant**. La dérivation calcule ce que lit le compteur.

Prenons un chariot qui avance sur un rail. Sa position, en mètres, est donnée à chaque instant $t$ (en secondes) par $x(t) = 3t^2 - t$. À $t = 2$ s il est à $x(2) = 10$ m ; à $t = 3$ s, à $x(3) = 24$ m. Il a parcouru 14 m en 1 s : sa **vitesse moyenne** entre ces deux instants est de 14 m/s.

<!-- zone-niveau vitesse-moyenne-secante : 3ème → Première -->
::: niveau 3ème
La vitesse moyenne est une distance divisée par une durée :

$$v_{\text{moy}} = \frac{24 - 10}{3 - 2} = \frac{14}{1} = 14 \text{ m/s}$$

Sur le graphique de la position, on trace la droite qui passe par les points $(2 \,; 10)$ et $(3 \,; 24)$.

- **Pente.** Quand le temps avance de 1, cette droite monte de 14 : la vitesse moyenne est sa « pente », comme le coefficient $a$ d'une fonction affine $t \mapsto at + b$.
- **Sécante.** Cette droite coupe la courbe en deux points : on l'appelle une **sécante**.
:::

::: niveau Seconde
Sur la courbe de la position, la vitesse moyenne est le **coefficient directeur** de la droite qui passe par $A(2 \,; 10)$ et $B(3 \,; 24)$ :

$$m = \frac{y_B - y_A}{x_B - x_A} = \frac{24 - 10}{3 - 2} = 14$$

Cette droite, qui coupe la courbe en deux points, s'appelle une **sécante**. Son coefficient directeur dit de combien la position augmente quand le temps augmente de 1 : c'est le $a$ d'une fonction affine, vu au chapitre [proportionnalité et fonctions](proportionnalite-fonctions.md).
:::

::: niveau Première
Sur la courbe de la position, on trace la droite qui joint les points $(2 \,; 10)$ et $(3 \,; 24)$. Le calcul précédent est son **coefficient directeur**, c'est-à-dire sa **pente**.

- **Sécante.** Une telle droite, qui coupe la courbe en deux points, s'appelle une **sécante**.
- **Taux de variation.** Le quotient est le **taux de variation** de $x$ entre 2 et 3.
- **Lien.** C'est le coefficient directeur $a$ d'une fonction affine, vu au chapitre [proportionnalité et fonctions](proportionnalite-fonctions.md) : « de combien monte-t-on quand on avance de 1 ».
:::

::: facile
Un chariot roule sur un rail.
En 1 seconde, il avance de 14 m.
Sa **vitesse moyenne** est donc 14 m/s.
Sur la courbe, on relie 2 points par une droite.
Cette droite s'appelle une **sécante**.
La vitesse moyenne est la **pente** de cette droite.
:::

## Raccourcir la durée : la sécante devient tangente

Mais la vitesse change sans cesse : le chariot accélère. La vitesse moyenne sur une seconde ne dit pas à quelle vitesse il roule **à l'instant** $t = 2$.

Pour s'en approcher, on raccourcit la durée de mesure : entre 2 s et 2,5 s, puis 2,1 s, puis 2,01 s. Les vitesses moyennes valent 12,5 m/s, 11,3 m/s, 11,03 m/s : elles se rapprochent de **11 m/s**.

<!-- zone-niveau tangente-nombre-derive : 3ème → Première -->
::: niveau 3ème
Sur le graphique, la droite qui relie les deux points **tourne** autour du point $(2 \,; 10)$ quand le second point s'en approche. Elle finit par « frôler » la courbe en ce point : c'est la **tangente**.

Sa pente, 11, est la vitesse du chariot **à l'instant** $t = 2$ s : 11 m/s, la **vitesse instantanée**. Au lycée, ce nombre s'appellera le **nombre dérivé** et se notera $x'(2)$.
:::

::: niveau Seconde
Sur le graphe, la sécante **pivote** autour du point $A(2 \,; 10)$ quand le second point se rapproche de $A$. Elle se rapproche d'une droite qui « frôle » la courbe en $A$ : la **tangente**. Son coefficient directeur est la **vitesse instantanée** à $t = 2$ :

$$\text{vitesses moyennes (m/s)} : \quad 12{,}5 \;\to\; 11{,}3 \;\to\; 11{,}03 \;\to\; 11$$

Ce nombre s'appelle le **nombre dérivé** de $x$ en 2, noté $x'(2) = 11$ ; on l'étudie en première.
:::

::: niveau Première
Sur le graphe, la sécante **pivote** autour du point $(2 \,; 10)$ et se rapproche d'une droite qui touche la courbe en ce seul point, en la « frôlant » : la **tangente**. La pente de la tangente est la **vitesse instantanée** à $t = 2$. On l'appelle le **nombre dérivé** de $x$ en 2, noté $x'(2)$.
:::

::: facile
Le chariot accélère.
On veut sa vitesse à 1 instant précis.
On mesure sur des durées de plus en plus courtes.
La sécante tourne et touche la courbe en 1 seul point.
Cette droite s'appelle la **tangente**.
Sa pente est le **nombre dérivé**.
:::

## La dérivée dit si la fonction monte ou descend

<!-- zone-niveau derivee-variations : 3ème → Première -->
::: niveau 3ème
En chaque point de la courbe, on peut tracer la tangente et lire sa pente. Le **signe** de cette pente dit comment évolue la fonction :

- **Pente positive.** La courbe monte : la fonction augmente.
- **Pente négative.** La courbe descend : la fonction diminue.
- **Pente nulle.** La tangente est horizontale : la courbe peut passer par un **sommet** ou un **creux**.
:::

::: niveau Seconde
En chaque point, la tangente a un coefficient directeur : on obtient une nouvelle fonction, la **fonction dérivée** $x'$, étudiée en première. Son **signe** donne le sens de variation vu en seconde :

- **Coefficient positif.** La fonction est croissante.
- **Coefficient négatif.** La fonction est décroissante.
- **Coefficient nul qui change de signe.** La fonction atteint un **maximum** ou un **minimum**.
:::

::: niveau Première
En chaque point, la tangente a une pente : on obtient ainsi une nouvelle fonction, la **fonction dérivée** $x'$. Son **signe** dit tout du sens de variation :

- **Pente positive.** La courbe monte.
- **Pente négative.** La courbe descend.
- **Pente nulle qui change de signe.** La courbe passe par un **sommet** ou un **creux**.
:::

Lire les variations sur un graphique devient un **calcul**.

```mermaid
flowchart TB
    P["Position x(t)"] --> S["Deux instants :<br/>pente de la sécante"]
    S --> M["Vitesse moyenne"]
    M --> L["Durée h → 0"]
    L --> T["Pente de la tangente :<br/>vitesse instantanée x′(t)"]
    T --> V["Signe de x′ :<br/>variations, extremums"]
```

> **À retenir** : le nombre dérivé $f'(a)$ est la **pente de la tangente** à la courbe au point d'abscisse $a$. C'est la limite des pentes des sécantes quand le second point se rapproche du premier, c'est-à-dire un **taux de variation instantané** : une vitesse si $f$ est une position.

::: facile
On calcule la pente en chaque point.
On obtient une nouvelle fonction : la **dérivée**.
Pente positive : la courbe **monte**.
Pente négative : la courbe **descend**.
Pente égale à 0 : la courbe peut avoir un sommet ou un creux.
:::

# Les formules

## Le nombre dérivé

Le taux de variation de $f$ entre $a$ et $a + h$ est la pente de la sécante :

$$\frac{f(a+h) - f(a)}{h}$$

Le nombre dérivé est sa limite quand $h$ tend vers 0 :

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$$

- $a$ : l'abscisse du point étudié ;
- $h$ : l'écart entre les deux points, différent de 0 ;
- $f'(a)$, qui se lit « $f$ prime de $a$ » : le nombre dérivé de $f$ en $a$ ;
- $\lim\limits_{h \to 0}$ : la valeur dont on s'approche autant qu'on veut quand $h$ devient très petit.

Par exemple, pour $f(x) = x^2$ en $a = 3$, le taux de variation vaut $6 + h$, donc $f'(3) = 6$.

::: demonstration Le nombre dérivé d'une fonction du second degré

**Données.** $f(x) = p\,x^2 + q\,x + r$, où $p$, $q$, $r$ sont des réels, et un point d'abscisse $a$.

**On cherche.** Le nombre dérivé $f'(a)$.

**Raisonnement.** Démonstration directe : on simplifie le taux de variation, puis on fait tendre $h$ vers 0.

:::: calcul Du taux de variation à la limite
- [3] On développe $(a + h)^2 = a^2 + 2ah + h^2$. Les termes sans $h$ se compensent :

  $$f(a + h) - f(a) = 2p\,a\,h + p\,h^2 + q\,h$$

- [4] On divise par $h$, qui n'est pas nul :

  $$\frac{f(a+h) - f(a)}{h} = 2p\,a + q + p\,h$$

- [1] Quand $h$ tend vers 0, $p\,h$ tend vers 0 :

  $$f'(a) = 2p\,a + q$$

::::

**Conclusion.** La fonction $f$ est dérivable en $a$ et $f'(a) = 2p\,a + q$. Pour le chariot, $p = 3$, $q = -1$ et $a = 2$ : la vitesse est $x'(2) = 11$ m/s.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Dérivation », même calcul sur une fonction du second degré](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** La courbe $x(t) = 3t^2 - t$ et trois sécantes issues du point $(2 \,; 10)$, pour $h = 1$, $0{,}5$ et $0{,}1$.
- **Méthode.** La pente de chaque sécante est le taux de variation. Par exemple, pour $h = 0{,}5$ :

  $$\frac{x(2{,}5) - x(2)}{0{,}5} = \frac{16{,}25 - 10}{0{,}5} = 12{,}5$$

  Toutes les pentes se calculent d'un coup :

  $$\frac{x(2+h) - x(2)}{h} = \frac{11h + 3h^2}{h} = 11 + 3h$$

- **Résultat.** Les pentes valent 14, 12,5 et 11,3. Quand $h$ tend vers 0, il reste $x'(2) = 11$.
- **Interprétation.** Les sécantes pivotent vers la tangente, en rouge orangé sur le dessin, de pente 11.

![La courbe x(t) = 3t² − t et trois sécantes issues du point (2 ; 10) : h = 1 (pente 14), h = 0,5 (pente 12,5), h = 0,1 (pente 11,3) ; elles pivotent vers la tangente de pente 11](img/deriv-secantes.svg)

## L'équation de la tangente

La tangente au point d'abscisse $a$ a pour équation :

$$y = f'(a)\,(x - a) + f(a)$$

- $f'(a)$ : la pente de la tangente ;
- $(a \,; f(a))$ : le point où elle touche la courbe.

Par exemple, pour $f(x) = x^2$ en $a = 1$ : $f(1) = 1$ et $f'(1) = 2$, donc $y = 2(x - 1) + 1 = 2x - 1$.

::: demonstration D'où vient l'équation de la tangente

**Données.** Une fonction $f$ dérivable en $a$. Sa tangente en $a$ est la droite de pente $f'(a)$ qui passe par $(a \,; f(a))$.

**On cherche.** L'équation de cette droite.

**Raisonnement.** Démonstration directe : une droite de pente $m$ a pour équation $y = m\,x + p$ ; le point donne $p$.

:::: calcul Trouver l'ordonnée à l'origine
- [3] La pente est $m = f'(a)$. Le point $(a \,; f(a))$ est sur la droite :

  $$f(a) = f'(a)\,a + p$$

- [4] On isole $p$ :

  $$p = f(a) - f'(a)\,a$$

- [1] On remplace $p$ dans $y = f'(a)\,x + p$ et on met $f'(a)$ en facteur :

  $$y = f'(a)\,(x - a) + f(a)$$

::::

**Conclusion.** La tangente en $a$ a pour équation $y = f'(a)\,(x - a) + f(a)$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Dérivation »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Le chariot en $t = 2$ : $x(2) = 10$ et $x'(2) = 11$.
- **Méthode.** On remplace dans la formule :

  $$y = 11(t - 2) + 10 = 11t - 12$$

- **Résultat.** En $t = 2{,}1$, la tangente donne 11,1 m. La vraie position est $x(2{,}1) = 13{,}23 - 2{,}1 = 11{,}13$ m.
- **Interprétation.** Près du point, la droite et la courbe sont presque confondues. La tangente est la **meilleure approximation affine** de la fonction. Le BUT reprendra cette idée avec les [différentielles](derivees-differentielles.md).

## Les dérivées à connaître

| Fonction $f(x)$ | Dérivée $f'(x)$ | Remarque |
|---|---|---|
| $k$ (constante) | $0$ | une droite horizontale a une pente nulle |
| $a\,x + b$ | $a$ | la pente d'une droite est la même partout |
| $x^2$ | $2x$ | |
| $x^n$ | $n\,x^{n-1}$ | on abaisse l'exposant, puis on lui retire 1 |
| $\dfrac{1}{x}$ | $-\dfrac{1}{x^2}$ | $x \neq 0$ |
| $\sqrt{x}$ | $\dfrac{1}{2\sqrt{x}}$ | $x > 0$ |

Et les règles de calcul, pour deux fonctions $u$ et $v$ et un nombre $k$ :

$$(k\,u)' = k\,u' \qquad (u + v)' = u' + v' \qquad (u\,v)' = u'\,v + u\,v'$$

Par exemple, $(5x^3 + 2x)' = 15x^2 + 2$.

::: demonstration Les dérivées de l'inverse et de la racine carrée

**Données.** L'inverse en $a \neq 0$, puis la racine carrée en $a > 0$. On prend $h$ non nul et assez petit pour que les expressions existent.

**On cherche.** Les nombres dérivés en $a$.

**Raisonnement.** Démonstration directe : on simplifie par $h$ dans le taux de variation, puis on fait tendre $h$ vers 0.

**Étape 1, l'inverse.** On réduit au même dénominateur :

:::: calcul Le taux de variation de l'inverse
- [3] La différence vaut :

  $$\frac{1}{a+h} - \frac{1}{a} = \frac{a - (a + h)}{a(a+h)} = -\frac{h}{a(a+h)}$$

- [4] On divise par $h$ :

  $$\frac{1}{h}\left(\frac{1}{a+h} - \frac{1}{a}\right) = -\frac{1}{a(a+h)}$$

- [1] Quand $h$ tend vers 0, $a + h$ tend vers $a$. Le nombre dérivé est :

  $$-\frac{1}{a^2}$$

::::

**Étape 2, la racine carrée.** On multiplie en haut et en bas par $\sqrt{a+h} + \sqrt{a}$ :

:::: calcul Le taux de variation de la racine carrée
- [3] On utilise $(A - B)(A + B) = A^2 - B^2$ :

  $$\sqrt{a+h} - \sqrt{a} = \frac{(a + h) - a}{\sqrt{a+h} + \sqrt{a}} = \frac{h}{\sqrt{a+h} + \sqrt{a}}$$

- [4] On divise par $h$ :

  $$\frac{\sqrt{a+h} - \sqrt{a}}{h} = \frac{1}{\sqrt{a+h} + \sqrt{a}}$$

- [1] Quand $h$ tend vers 0, le nombre dérivé est :

  $$\frac{1}{2\sqrt{a}}$$

::::

**Conclusion.** Pour $a \neq 0$, la dérivée de l'inverse est $-\dfrac{1}{a^2}$. Pour $a > 0$, celle de la racine carrée est $\dfrac{1}{2\sqrt{a}}$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Dérivation »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

::: demonstration La dérivée d'un produit, puis celle d'une puissance

**Données.** Deux fonctions $u$ et $v$ dérivables en $a$, et un entier $n \ge 1$.

**On cherche.** La dérivée de $u\,v$, puis celle de $x \mapsto x^n$.

**Raisonnement.** Démonstration directe : on fait apparaître les taux de variation de $u$ et de $v$. On admet que $v(a+h)$ tend vers $v(a)$.

**Étape 1, le produit.** On ajoute et on retire le même terme $u(a)\,v(a+h)$ :

:::: calcul Le taux de variation de u v
- [3] La différence se coupe en deux :

  $$u(a+h)\,v(a+h) - u(a)\,v(a) = \big[u(a+h) - u(a)\big]\,v(a+h) + u(a)\,\big[v(a+h) - v(a)\big]$$

- [4] On divise par $h$ :

  $$\frac{u(a+h) - u(a)}{h}\,v(a+h) + u(a)\,\frac{v(a+h) - v(a)}{h}$$

- [1] Quand $h$ tend vers 0, on obtient :

  $$(u\,v)'(a) = u'(a)\,v(a) + u(a)\,v'(a)$$

::::

**Étape 2, les puissances de proche en proche.** La dérivée de $x$ est 1. On suppose que celle de $x^n$ est $n\,x^{n-1}$, et on écrit $x^{n+1} = x \times x^n$ :

$$(x^{n+1})' = 1 \times x^n + x \times n\,x^{n-1} = (n + 1)\,x^n$$

La formule passe donc de $n$ à $n + 1$. Vraie pour 1, elle est vraie pour 2, puis pour 3, et ainsi de suite.

**Conclusion.** $(u\,v)' = u'\,v + u\,v'$, et $(x^n)' = n\,x^{n-1}$ pour tout entier $n \ge 1$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Dérivation »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Un carré de côté $x$, d'aire $x^2$, dont on allonge le côté de $h$ (dessin : $x = 4$, $h = 0{,}5$).
- **Méthode.** L'aire gagne deux bandes de $x \times h$ et un petit coin de $h \times h$ :

  $$(x + h)^2 - x^2 = 2xh + h^2$$

  On divise par $h$, non nul : le taux de variation vaut $2x + h$.
- **Résultat.** Quand $h \to 0$, il reste $(x^2)' = 2x$. Sur le dessin, les bandes valent $2 \times 4 \times 0{,}5 = 4$ et le coin $0{,}5^2 = 0{,}25$.
- **Interprétation.** Le petit coin $h^2$ devient négligeable devant les deux bandes.

![Un carré de côté x = 4 agrandi de h = 0,5 : l'aire gagne deux bandes de 4 × 0,5 = 2 chacune et un petit coin de 0,5 × 0,5 = 0,25 ; quand h tend vers 0, le coin disparaît et le gain vaut 2x × h](img/deriv-carre.svg)

## Signe de la dérivée et variations

Sur un intervalle, le signe de $f'(x)$ donne le sens de variation de $f$ :

| Signe de $f'(x)$ | Sens de variation de $f$ |
|---|---|
| $f'(x) > 0$ | $f$ est croissante |
| $f'(x) < 0$ | $f$ est décroissante |
| $f'(x) = 0$ sur tout l'intervalle | $f$ est constante |

Si $f'$ s'annule en $c$ **en changeant de signe**, $f$ a un extremum en $c$. C'est un maximum si $f'$ passe de + à −, un minimum si elle passe de − à +.

Par exemple, $f(x) = x^2$ a pour dérivée $2x$, négative avant 0 et positive après : elle a un minimum en 0.

::: demonstration Pourquoi la pente donne le sens de variation

**Données.** Une fonction $f$ dérivable sur un intervalle, et deux nombres $u < v$ de cet intervalle.

**On cherche.** L'ordre de $f(u)$ et $f(v)$ selon le signe de $f'$.

**Raisonnement.** Démonstration directe : on utilise le théorème des accroissements finis, **admis** en Première. Il dit qu'une tangente, entre $u$ et $v$, est parallèle à la sécante.

:::: calcul De la pente à l'ordre des images
- [3] Le théorème donne un nombre $c$ entre $u$ et $v$ avec :

  $$\frac{f(v) - f(u)}{v - u} = f'(c)$$

- [4] On multiplie par $v - u$, qui est positif :

  $$f(v) - f(u) = f'(c)\,(v - u)$$

- [1] La différence $f(v) - f(u)$ a donc le signe de $f'(c)$.

::::

Si $f'$ est positive partout, alors $f(v) > f(u)$. Si $f'$ est négative partout, alors $f(v) < f(u)$.

**Conclusion.** Une dérivée positive donne une fonction croissante, une dérivée négative une fonction décroissante.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Variations et courbes représentatives des fonctions »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Le chariot, de position $x(t) = 3t^2 - t$ et de vitesse $x'(t) = 6t - 1$.
- **Méthode.** On cherche où la vitesse s'annule :

  $$6t - 1 = 0 \qquad \text{donc} \qquad t = \frac{1}{6} \approx 0{,}17 \text{ s}$$

- **Résultat.** Pour $t < \dfrac{1}{6}$, on a $x'(t) < 0$ ; pour $t > \dfrac{1}{6}$, on a $x'(t) > 0$.
- **Interprétation.** Le chariot recule un très court instant, s'arrête, puis avance. Sa position est minimale à $t = \dfrac{1}{6}$ s.

## Position, vitesse, accélération

En mécanique, on dérive deux fois. La dérivée de la dérivée s'appelle la **dérivée seconde**. Elle sera étudiée en terminale, mais la physique l'utilise dès la première.

$$v(t) = x'(t) \qquad a(t) = v'(t) = x''(t)$$

- $x(t)$ : la position, en mètres ;
- $v(t)$ : la vitesse, en mètres par seconde ;
- $a(t)$ : l'accélération, en mètres par seconde au carré.

Par exemple, si $x(t) = 5t^2$, alors $v(t) = 10t$ et $a(t) = 10$ m/s².

::: demonstration De la vitesse moyenne à la vitesse instantanée

**Données.** Un mobile sur un axe, de position $x(t)$, et une durée $h$ non nulle.

**On cherche.** Le lien entre sa vitesse, son accélération et les dérivées.

**Raisonnement.** Démonstration directe : on écrit une moyenne sur la durée $h$, puis on raccourcit cette durée.

:::: calcul Raccourcir la durée de mesure
- [3] La vitesse moyenne entre $t$ et $t + h$ est une distance divisée par une durée :

  $$v_{\text{moy}} = \frac{x(t+h) - x(t)}{h}$$

- [4] C'est le taux de variation de $x$. Quand $h$ tend vers 0, sa limite est le nombre dérivé :

  $$v(t) = \lim_{h \to 0} \frac{x(t+h) - x(t)}{h} = x'(t)$$

- [1] L'accélération est de même la limite de la variation de vitesse par seconde :

  $$a(t) = \lim_{h \to 0} \frac{v(t+h) - v(t)}{h} = v'(t)$$

::::

**Conclusion.** $v(t) = x'(t)$, en m/s, et $a(t) = v'(t) = x''(t)$, en m/s².

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7, partie « Dérivée »](https://exo7.emath.fr/cours/ch_derivee.pdf)

:::

**Ce que cela représente.**

- **Données.** Les trois courbes de l'exercice 6 : position $x$, vitesse $v = x'$, accélération $a = v' = x''$.
- **Méthode.** On les lit l'une sous l'autre, à la même date, avec $v = x'$ et $a = v'$.
- **Résultat.** Là où $v$ est maximale, $a = 0$ et la position a sa pente la plus forte. Là où $v = 0$, la position a une tangente horizontale.
- **Interprétation.** Chaque courbe est la pente de la précédente.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $h$ | petite durée (ou petit écart) de mesure | 0,01 s entre deux lectures de règle |
| $\frac{f(a+h)-f(a)}{h}$ | pente de la sécante, taux moyen | vitesse moyenne sur un trajet |
| $f'(a)$ | pente de la tangente, taux instantané | vitesse lue par le capteur à un instant |
| $x''(t)$ | dérivée de la dérivée | accélération d'un axe, en mm/s² |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonction affine :<br/>une seule pente"] --> D["Dérivation :<br/>pente en chaque point"]
    S["Second degré :<br/>sommet de parabole"] --> D
    D --> I["Intégrales :<br/>l'opération inverse"]
    D --> E["Exponentielle :<br/>f′ = f"]
    D --> F["Différentielles<br/>(BUT, F111)"]
    D --> Q["Équations<br/>différentielles (BUT)"]
```

Pour une fonction affine, la pente est la même partout : c'est $a$. Pour une courbe, la pente change d'un point à l'autre ; la dérivée donne **la pente en chaque point**. Le sommet d'une parabole, qu'on trouvait au chapitre [second degré](polynomes-second-degre.md) avec $-\frac{b}{2a}$, est simplement l'endroit où la dérivée s'annule.

Les chapitres suivants repartent tous de la dérivée :

- **Terminale.** Les [intégrales](integrales.md) font le chemin inverse, de la vitesse à la position. L'[exponentielle](exponentielle-logarithme.md) est égale à sa propre dérivée.
- **BUT.** Les [différentielles](derivees-differentielles.md) étudient plusieurs variables à la fois. Les [équations différentielles](equations-differentielles.md) décrivent les mouvements.

# Exemple travaillé

**La vitesse d'un chariot.** La position d'un chariot est $x(t) = 3t^2 - t$, en mètres, pour $t$ en secondes. On cherche sa vitesse à l'instant $t = 2$ s.

**Étape 1, la vitesse moyenne entre 2 s et 3 s.** On calcule les deux positions, puis la pente de la sécante :

$$x(2) = 12 - 2 = 10 \qquad x(3) = 27 - 3 = 24$$

$$\frac{x(3) - x(2)}{3 - 2} = \frac{14}{1} = 14 \text{ m/s}$$

**Étape 2, raccourcir la durée.** On a vu que la pente de la sécante entre $2$ et $2 + h$ vaut $11 + 3h$. Un petit programme confirme la tendance :

```python run
def x(t):
    return 3 * t**2 - t


for h in [1, 0.5, 0.1, 0.01, 0.001]:
    slope = (x(2 + h) - x(2)) / h
    print(f"h = {h:<6} vitesse moyenne = {slope:.4f} m/s".replace(".", ","))
```

Les vitesses moyennes descendent vers 11 m/s.

**Étape 3, dériver.** Avec les règles : $(3t^2)' = 6t$ et $(t)' = 1$, donc

$$x'(t) = 6t - 1$$

**Étape 4, évaluer.** On remplace $t$ par 2 seulement maintenant :

$$x'(2) = 6 \times 2 - 1 = 11 \text{ m/s}$$

**Étape 5, l'accélération.** On dérive encore la vitesse : la **dérivée seconde** (notion de terminale, d'usage courant en physique) vaut $x''(t) = 6$ m/s². L'accélération est constante, le chariot gagne 6 m/s chaque seconde.

![1. La position x(t) = 3t² − t pour t de 0 à 3,5 avec la sécante entre t = 2 et t = 3 (pente 14) et la tangente en t = 2 (pente 11). 2. La vitesse v(t) = 6t − 1 : v(2) = 11 m/s, v(3) = 17 m/s, et la vitesse moyenne 14 m/s atteinte à t = 2,5 s](img/deriv-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La sécante orange, de pente 14, est plus raide que la tangente violette, de pente 11 : la courbe se redresse entre 2 et 3 s.
- **Panneau 2.** La vitesse $v(t) = 6t - 1$ est une droite de pente 6, l'accélération : $v(2) = 11$ m/s, $v(3) = 17$ m/s, et $v(2{,}5) = 6 \times 2{,}5 - 1 = 14$ m/s, la vitesse moyenne.
- **Aire.** Sous la droite entre 2 et 3, l'aire du trapèze vaut $(11 + 17) / 2 \times 1 = 14$ m : la distance parcourue, idée que reprendra le chapitre [intégrales](integrales.md).
- **Interprétation.** Le chariot accélère : la vitesse moyenne est atteinte au milieu de l'intervalle de temps.

**Étape 6, interpréter.** La vitesse moyenne (14 m/s) dépasse la vitesse à 2 s (11 m/s) parce que le chariot accélère pendant la seconde de mesure. Elles restent égales à tout instant seulement si le mouvement est uniforme : la courbe de la position est alors une droite.

# Pièges classiques

> **Piège classique** : confondre vitesse moyenne et vitesse instantanée.
>
> - **Copie fautive.** « Le chariot fait 14 m entre 2 s et 3 s, donc il roule à 14 m/s à $t = 2$ s. »
> - **Diagnostic.** 14 m/s est une moyenne sur une seconde.
> - **Correction.** La vitesse à l'instant 2 s est $x'(2) = 6 \times 2 - 1 = 11$ m/s.

> **Piège n°2** : remplacer avant de dériver.
>
> - **Copie fautive.** « $x(2) = 10$, donc $x'(2) = 0$. »
> - **Diagnostic.** On a dérivé le nombre 10, pas la fonction.
> - **Correction.** On dérive d'abord : $x'(t) = 6t - 1$. On remplace ensuite : $x'(2) = 11$.

> **Piège n°3** : dériver un produit facteur par facteur.
>
> - **Copie fautive.** « $(x \times x)' = 1 \times 1 = 1$. »
> - **Diagnostic.** $x \times x = x^2$, dont la dérivée est $2x$, pas 1.
> - **Correction.** $(u\,v)' = u'\,v + u\,v'$, donc $1 \times x + x \times 1 = 2x$.

> **Piège n°4** : croire que $f'(c) = 0$ suffit pour un extremum.
>
> - **Copie fautive.** « $f(x) = x^3$ et $f'(0) = 0$, donc $f$ a un extremum en 0. »
> - **Diagnostic.** $f'(x) = 3x^2$ est positive des deux côtés de 0.
> - **Correction.** La dérivée doit changer de signe. Ici, la courbe monte avant et après 0.

> **Piège n°5** : confondre $f(a)$ et $f'(a)$ dans la tangente.
>
> - **Copie fautive.** « $f(1) = 0$ et $f'(1) = -2$, donc $y = 0 \times (x - 1) - 2$. »
> - **Diagnostic.** La pente et la hauteur du point sont échangées.
> - **Correction.** La pente est $f'(1)$ : $y = -2(x - 1) + 0$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dérivées de base et sommet

**Difficulté : 1/5**

1. Dériver $f(x) = 5x^3$, $g(t) = 4t - 7t^2$ et $h(x) = 3 - \dfrac{x^4}{2}$.
2. Pour quelle valeur de $t$ la fonction $g$ est-elle maximale ? Quel est ce maximum ?

**Solution**

1. **Abaisser l'exposant, retirer 1.**

   $$f'(x) = 5 \times 3x^2 = 15x^2$$

   $$g'(t) = 4 - 14t$$

   $$h'(x) = -\frac{4x^3}{2} = -2x^3$$

2. **Chercher où la dérivée s'annule.**

   $$4 - 14t = 0$$

   $$t = \frac{4}{14} = \frac{2}{7} \approx 0{,}286$$

   Avant, $g'(t) > 0$ ($g$ monte) ; après, $g'(t) < 0$ ($g$ descend) : c'est un **maximum**.

   $$g\!\left(\frac{2}{7}\right) = \frac{8}{7} - \frac{4}{7} = \frac{4}{7} \approx 0{,}571$$

::: demonstration

**Données.** $f(x) = 5x^3$, $g(t) = b\,t - c\,t^2$ avec $b = 4$ et $c = 7$, $h(x) = 3 - \dfrac{x^4}{2}$.

**On cherche.** Les fonctions dérivées, puis le maximum de $g$.

**Raisonnement.** Démonstration directe : les règles donnent les dérivées, puis le signe de $g'$ donne le maximum.

**Étape 1, le maximum en lettres.** On travaille avec $b$ et $c$ positifs :

:::: calcul Dériver g, puis trouver son sommet
- [3] On dérive terme à terme :

  $$g'(t) = b - 2c\,t$$

- [4] La dérivée s'annule pour :

  $$t_0 = \frac{b}{2c}$$

- [1] On remplace $t$ par $t_0$ dans $g$ :

  $$g(t_0) = \frac{b^2}{2c} - \frac{b^2}{4c} = \frac{b^2}{4c}$$

::::

Comme $c$ est positif, $g'$ est positive avant $t_0$ et négative après : $g(t_0)$ est un maximum.

**Étape 2, les deux autres dérivées.** On applique $(x^n)' = n\,x^{n-1}$ :

$$f'(x) = 5 \times 3x^2 = 15x^2 \qquad h'(x) = 0 - \frac{4x^3}{2} = -2x^3$$

**Étape 3, les nombres.** On remplace $b$ et $c$ :

$$t_0 = \frac{4}{14} = \frac{2}{7} \qquad g(t_0) = \frac{16}{28} = \frac{4}{7}$$

**Conclusion.** $f'(x) = 15x^2$, $g'(t) = 4 - 14t$ et $h'(x) = -2x^3$. Le maximum de $g$ est $\dfrac{4}{7}$, environ 0,571, atteint pour $t = \dfrac{2}{7}$, environ 0,286.

:::

```python run
from fractions import Fraction


def f(x):
    return 5 * x**3


def g(t):
    return 4 * t - 7 * t**2


def h(x):
    return 3 - x**4 / 2


STEP = 1e-6   # pas du taux de variation
POINT = 1.5

t_max = Fraction(4, 14)
g_max = g(t_max)
print(f"t = {t_max} ≈ {float(t_max):.3f}".replace(".", ","))
print(f"g(t) = {g_max} ≈ {float(g_max):.3f}".replace(".", ","))
checks = [("f", f, 15 * POINT**2), ("h", h, -2 * POINT**3)]
for name, function, formula in checks:
    rate = (function(POINT + STEP) - function(POINT)) / STEP
    text = f"{name}'(1,5) : taux de variation {rate:.3f}, formule {formula}"
    print(text.replace(".", ","))
```

![1. La parabole g(t) = 4t − 7t² avec son sommet (2/7 ; 4/7) ≈ (0,286 ; 0,571) et sa tangente horizontale. 2. La droite g′(t) = 4 − 14t, positive avant 0,286, nulle en 0,286, négative après](img/deriv-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La parabole $g$ monte jusqu'au sommet, où la tangente est horizontale, puis redescend.
- **Panneau 2.** La dérivée $g'(t) = 4 - 14t$ coupe l'axe sous le sommet : $4 - 14t = 0$ pour $t = 2/7 \approx 0{,}286$.
- **Signe.** $g' > 0$ : $g$ monte ; $g' < 0$ : $g$ descend.
- **Interprétation.** On retrouve l'abscisse du sommet $-b/(2a) = -4/(2 \times (-7)) = 2/7$ du chapitre [second degré](polynomes-second-degre.md).

## Exercice 2 — Tangente et variations

**Difficulté : 2/5**

Pour $f(x) = x^2 - 4x + 3$ :

1. Calculer $f'(x)$ et l'équation de la tangente au point d'abscisse 1.
2. Étudier le signe de $f'$ et en déduire les variations de $f$.

**Solution**

1. **Dériver, puis appliquer la formule de la tangente.**

   $$f'(x) = 2x - 4$$

   $f(1) = 1 - 4 + 3 = 0$ et $f'(1) = -2$, donc

   $$y = -2(x - 1) + 0 = -2x + 2$$

2. **Signe de la dérivée.** $2x - 4 > 0$ quand $x > 2$. Donc $f$ est décroissante sur $]-\infty \,; 2]$ et croissante sur $[2 \,; +\infty[$. Son minimum vaut

   $$f(2) = 4 - 8 + 3 = -1$$

| $x$ | $-\infty$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| signe de $f'(x)$ | | − | 0 | + | |
| variations de $f$ | | ↘ | $-1$ | ↗ | |

::: demonstration

**Données.** $f(x) = x^2 + b\,x + c$, avec $b = -4$ et $c = 3$, et le point d'abscisse $a = 1$.

**On cherche.** $f'(x)$, la tangente au point d'abscisse 1, les variations de $f$.

**Raisonnement.** Démonstration directe : la dérivée donne la pente de la tangente, puis son signe donne les variations.

**Étape 1, les formules.** On dérive et on écrit la tangente :

:::: calcul Dérivée, tangente et minimum
- [3] La dérivée est :

  $$f'(x) = 2x + b$$

- [4] La tangente en $a$ est :

  $$y = f'(a)(x - a) + f(a)$$

- [1] La dérivée s'annule pour :

  $$x_0 = -\frac{b}{2}$$

::::

La fonction $f'$ est affine et croissante : elle est négative avant $x_0$ et positive après. Donc $f$ décroît, puis croît, et $f(x_0)$ est son minimum.

**Étape 2, les nombres.** On remplace : $f'(x) = 2x - 4$, $f(1) = 0$ et $f'(1) = -2$.

$$y = -2(x - 1) + 0 = -2x + 2$$

De même, $x_0 = 2$ et $f(2) = 4 - 8 + 3 = -1$.

**Conclusion.** La tangente au point d'abscisse 1 est $y = -2x + 2$. La fonction décroît jusqu'à son minimum $-1$, atteint en 2, puis croît.

:::

```python run
def f(x):
    return x**2 - 4 * x + 3


STEP = 1e-6   # pas du taux de variation
POINT = 1     # abscisse du point de tangence


def derivative(x):
    """Taux de variation de f entre x et x + STEP, arrondi à l'entier."""
    return round((f(x + STEP) - f(x)) / STEP)


def affine(a, b):
    """Écrit ax + b avec le bon signe : « -2x + 2 »."""
    sign = "+" if b >= 0 else "-"
    return f"{a}x {sign} {abs(b)}"


constant = derivative(0)
coefficient = derivative(1) - derivative(0)
print(f"f'(x) = {affine(coefficient, constant)}")
slope = derivative(POINT)
intercept = f(POINT) - slope * POINT
print(f"tangente en {POINT} : y = {affine(slope, intercept)}")
grid = [k / 100 for k in range(-200, 601)]
x_min = min(grid, key=f)
print(f"minimum sur la grille : f({x_min:g}) = {f(x_min):g}")
```

![1. La parabole f(x) = x² − 4x + 3, la tangente y = −2x + 2 au point (1 ; 0) et le minimum (2 ; −1). 2. La droite f′(x) = 2x − 4, négative avant 2, positive après, qui vaut −2 en x = 1](img/deriv-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La tangente en $(1 \,; 0)$, $y = -2x + 2$, descend de 2 quand on avance de 1 ; au minimum $(2 \,; -1)$, la tangente est horizontale.
- **Panneau 2.** La valeur $f'(1) = 2 \times 1 - 4 = -2$ se lit sur la droite dérivée : c'est la pente de la tangente du panneau 1.
- **Interprétation.** $f'$ passe de négative à positive en $x = 2$ : c'est le creux de la parabole.

## Exercice 3 — Sensibilité de la vitesse de broche au diamètre

**Difficulté : 3/5**

La broche est l'axe tournant d'une machine : elle entraîne l'outil. Sa vitesse de rotation vaut $N(D) = \dfrac{30\,000}{D}$, en tours par minute (tr/min), où $D$ est le diamètre de l'outil en mm.

1. Pour $h \neq 0$, montrer que le taux de variation de $N$ entre 50 et $50 + h$ vaut $-\dfrac{600}{50 + h}$.
2. En déduire le nombre dérivé $N'(50)$. Que signifie-t-il pour l'atelier ?
3. Écrire l'équation de la tangente en 50 et s'en servir pour estimer $N(51)$ et $N(48)$. Comparer aux valeurs exactes.

**Solution**

1. **Taux de variation.** On réduit au même dénominateur :

   $$\frac{N(50 + h) - N(50)}{h} = \frac{1}{h}\left(\frac{30\,000}{50 + h} - 600\right) = \frac{30\,000 - 600(50 + h)}{h\,(50 + h)} = \frac{-600\,h}{h\,(50 + h)} = -\frac{600}{50 + h}$$

2. **Limite.** Quand $h$ tend vers 0, $50 + h$ tend vers 50 :

   $$N'(50) = -\frac{600}{50} = -12$$

   Autour d'un outil de 50 mm, chaque millimètre de diamètre en plus fait perdre environ **12 tr/min**.

3. **Tangente.** $y = N'(50)(D - 50) + N(50) = -12(D - 50) + 600$.

   - Pour $D = 51$ : $y = 588$, et la valeur exacte est $N(51) \approx 588{,}2$ tr/min.
   - Pour $D = 48$ : $y = 624$, et la valeur exacte est $N(48) = 625$ tr/min.

   L'approximation affine est excellente à 1 ou 2 mm du point.

::: demonstration

**Données.** $N(D) = \dfrac{c}{D}$ pour $D > 0$, avec $c = 30\,000$, et le diamètre $D_0 = 50$ mm.

**On cherche.** Le taux de variation entre $D_0$ et $D_0 + h$, le nombre dérivé, la tangente et deux estimations.

**Raisonnement.** Démonstration directe : on calcule le taux de variation, puis sa limite quand $h$ tend vers 0.

**Étape 1, les formules.** On prend $h \neq 0$ avec $D_0 + h > 0$ :

:::: calcul Du taux de variation au nombre dérivé
- [3] On réduit au même dénominateur :

  $$N(D_0 + h) - N(D_0) = \frac{c}{D_0 + h} - \frac{c}{D_0} = -\frac{c\,h}{D_0(D_0 + h)}$$

- [4] On divise par $h$ :

  $$\frac{N(D_0 + h) - N(D_0)}{h} = -\frac{c}{D_0(D_0 + h)}$$

- [1] Quand $h$ tend vers 0, $D_0 + h$ tend vers $D_0$ :

  $$N'(D_0) = -\frac{c}{D_0^2}$$

::::

**Étape 2, les nombres.** $c/D_0 = 600$, donc le taux vaut $-\dfrac{600}{50 + h}$ et :

$$N'(50) = -\frac{30\,000}{2\,500} = -12$$

**Étape 3, la tangente.** $y = -12(D - 50) + 600$. Elle donne 588 pour $D = 51$ et 624 pour $D = 48$.

**Conclusion.** $N'(50) = -12$ tr/min par millimètre. La tangente estime $N(51)$ à 588 et $N(48)$ à 624, pour des valeurs exactes de 588,2 et 625 tr/min.

:::

```python run
def speed(d):
    return 30_000 / d


for h in (1, 0.1, 0.01, 0.001):
    rate = (speed(50 + h) - speed(50)) / h
    print(f"h = {h} : taux de variation {rate:.4f}".replace(".", ","))
for d in (51, 48):
    text = (f"D = {d} : tangente {-12 * (d - 50) + 600}, valeur "
            f"exacte {speed(d):.1f}")
    print(text.replace(".", ","))
```

![La courbe N(D) = 30 000 / D pour D de 30 à 70 mm et sa tangente en (50 ; 600), de pente −12 ; le point (48 ; 625) de la courbe est presque sur la tangente](img/deriv-broche.svg)

**Sur le graphe.**

- **Courbe bleue.** La vitesse de rotation baisse quand le diamètre augmente.
- **Tangente orange.** Elle touche la courbe en (50 ; 600) avec une pente de $-12$ : c'est $N'(50)$.
- **Point vert.** $N(48) = 625$ est presque sur la tangente, qui donne 624.
- **Interprétation.** Loin du point, la tangente s'écarte de la courbe : l'approximation affine ne vaut que près de $D = 50$.

## Exercice 4 — La puissance maximale d'un générateur

**Difficulté : 3/5**

Un générateur de chantier fournit une tension $U(I) = 12 - 0{,}5\,I$ (en V) quand il débite un courant $I$ (en A), pour $0 \le I \le 24$. La puissance fournie est $P(I) = U(I) \times I$.

1. Calculer $P'(I)$ avec la formule de dérivation d'un produit.
2. Étudier les variations de $P$ sur $[0 \,; 24]$.
3. Quelle puissance maximale le générateur peut-il fournir ? Sous quelle tension ?

**Solution**

1. **Dérivée d'un produit.** Avec $u(I) = 12 - 0{,}5\,I$ et $v(I) = I$, on a $u' = -0{,}5$ et $v' = 1$ :

   $$P'(I) = u'\,v + u\,v' = -0{,}5\,I + 12 - 0{,}5\,I = 12 - I$$

2. **Signe de la dérivée.** $12 - I > 0$ pour $I < 12$ et $12 - I < 0$ pour $I > 12$ : $P$ est croissante sur $[0 \,; 12]$ et décroissante sur $[12 \,; 24]$.

3. **Maximum.** Il est atteint en $I = 12$ A :

   $$U(12) = 12 - 6 = 6 \text{ V} \qquad P(12) = 6 \times 12 = 72 \text{ W}$$

   Le générateur donne au plus **72 W**, sous 6 V : la moitié de sa tension à vide.

::: demonstration

**Données.** $U(I) = E - r\,I$, avec $E = 12$ V et $r = 0{,}5$ V/A, et $P(I) = U(I) \times I$ pour $0 \le I \le 24$.

**On cherche.** $P'(I)$, les variations de $P$ et son maximum.

**Raisonnement.** Démonstration directe : la dérivée d'un produit donne $P'$ ; son signe donne les variations et le maximum.

**Étape 1, les formules.** On pose $u(I) = E - r\,I$ et $v(I) = I$ :

:::: calcul Dérivée et maximum de la puissance
- [3] On a $u'(I) = -r$ et $v'(I) = 1$. D'après $(u\,v)' = u'\,v + u\,v'$ :

  $$P'(I) = -r\,I + (E - r\,I) = E - 2r\,I$$

- [4] La dérivée s'annule pour :

  $$I_0 = \frac{E}{2r}$$

- [1] On remplace $I$ par $I_0$. La tension vaut alors $\dfrac{E}{2}$ :

  $$P(I_0) = \frac{E}{2} \times \frac{E}{2r} = \frac{E^2}{4r}$$

::::

Avant $I_0$, $P'$ est positive ; après, elle est négative. Donc $P(I_0)$ est un maximum.

**Étape 2, les nombres.** $P'(I) = 12 - I$, $I_0 = 12$ A et $P(12) = 144/2 = 72$ W.

**Conclusion.** $P$ croît sur $[0 \,; 12]$ et décroît sur $[12 \,; 24]$. La puissance maximale est 72 W, pour 12 A sous 6 V.

:::

```python run
def power(i):
    return (12 - 0.5 * i) * i


currents = [k / 10 for k in range(0, 241)]
best = max(currents, key=power)
text = (f"maximum : P({best:.1f}) = {power(best):.1f} "
        f"W, sous {12 - 0.5 * best:.1f} V")
print(text.replace(".", ","))
text = (f"dérivée approchée en 12 : "
        f"{(power(12.001) - power(11.999)) / 0.002:.3f}")
print(text.replace(".", ","))
```

![La parabole P(I) = 12 I − 0,5 I² pour I de 0 à 24 A, de sommet (12 ; 72) où la tangente est horizontale](img/deriv-generateur.svg)

**Sur le graphe.**

- **Courbe.** Une parabole tournée vers le bas : la puissance est nulle à vide ($I = 0$) et en court-circuit ($I = 24$ A).
- **Sommet.** (12 ; 72) : la puissance maximale.
- **Tangente orange.** Elle est horizontale au sommet : $P'(12) = 0$.
- **Interprétation.** Avant 12 A, la dérivée est positive et la courbe monte ; après, elle est négative et la courbe descend.

## Exercice 5 — Le bénéfice d'un atelier de découpe

**Difficulté : 4/5**

Un atelier découpe $q$ centaines de pièces par mois, avec $0 \le q \le 15$. Son bénéfice, en centaines d'euros, est

$$B(q) = -q^3 + 12\,q^2 + 60\,q - 200$$

1. Calculer $B'(q)$ et vérifier que $B'(q) = -3(q - 10)(q + 2)$.
2. Dresser le tableau de variations de $B$ sur $[0 \,; 15]$.
3. Combien de pièces faut-il produire pour un bénéfice maximal ? Quel est ce bénéfice ?

**Solution**

1. **Dériver.**

   $$B'(q) = -3\,q^2 + 24\,q + 60$$

   On développe la forme proposée : $-3(q - 10)(q + 2) = -3(q^2 - 8q - 20) = -3q^2 + 24q + 60$ ✓.

2. **Signe de $B'$.** Sur $[0 \,; 15]$, $q + 2 > 0$, donc $B'(q)$ a le signe de $-3(q - 10)$ : positif pour $q < 10$, négatif pour $q > 10$. $B$ croît sur $[0 \,; 10]$ et décroît sur $[10 \,; 15]$, avec

   $$B(0) = -200 \qquad B(10) = -1\,000 + 1\,200 + 600 - 200 = 600 \qquad B(15) = 25$$

3. **Maximum.** Il faut produire **1 000 pièces** par mois ($q = 10$), pour un bénéfice de 600 centaines d'euros, soit **60 000 €**.

::: demonstration

**Données.** $B(q) = -q^3 + 12\,q^2 + 60\,q - 200$ pour $0 \le q \le 15$.

**On cherche.** $B'(q)$, les variations de $B$ et son maximum.

**Raisonnement.** Démonstration directe : on dérive, on factorise la dérivée, puis on étudie son signe.

**Étape 1, la dérivée et sa factorisation.** On développe la forme proposée pour la vérifier :

:::: calcul Dériver, puis factoriser
- [3] On dérive chaque terme avec $(q^n)' = n\,q^{n-1}$ :

  $$B'(q) = -3\,q^2 + 24\,q + 60$$

- [4] On développe le produit des deux parenthèses :

  $$(q - 10)(q + 2) = q^2 - 8\,q - 20$$

- [1] On multiplie par $-3$ :

  $$-3(q - 10)(q + 2) = -3\,q^2 + 24\,q + 60 = B'(q)$$

::::

**Étape 2, le signe.** Pour $0 \le q \le 15$, $q + 2$ est positif. Donc $B'(q)$ est positive si $q < 10$, nulle en 10 et négative si $q > 10$.

**Étape 3, le maximum.** $B$ est croissante sur $[0 \,; 10]$ et décroissante sur $[10 \,; 15]$ : son maximum est $B(10) = 600$.

**Conclusion.** Le bénéfice maximal est de 600 centaines d'euros, soit 60 000 €, pour 1 000 pièces par mois.

:::

```python run
def profit(q):
    return -q ** 3 + 12 * q ** 2 + 60 * q - 200


quantities = [k / 100 for k in range(0, 1501)]
best = max(quantities, key=profit)
text = (f"maximum en q = {best:.2f} : B = "
        f"{profit(best):.0f} centaines d'euros")
print(text.replace(".", ","))
print(f"B(0) = {profit(0)}, B(15) = {profit(15)}")
```

![La courbe B(q) = −q³ + 12 q² + 60 q − 200 pour q de 0 à 15 : départ (0 ; −200), maximum (10 ; 600), arrivée (15 ; 25)](img/deriv-benefice.svg)

**Sur le graphe.**

- **Départ.** $B(0) = -200$ : sans production, l'atelier paie ses frais fixes.
- **Montée.** De 0 à 10 centaines de pièces, la dérivée est positive : le bénéfice augmente.
- **Sommet.** (10 ; 600) : la tangente y est horizontale, $B'(10) = 0$.
- **Interprétation.** Au-delà de 1 000 pièces, produire plus coûte plus que cela ne rapporte : la courbe redescend.

## Exercice 6 — Profil de mouvement d'un axe

**Difficulté : 4/5**

Une machine de transfert fait passer les pièces d'un poste au suivant. Son axe X doit déplacer une pièce de 100 mm en $T = 2$ s, en partant et en arrivant à l'arrêt. Le programme suit la loi de position (mm, s) :

$$x(t) = 75\,t^2 - 25\,t^3 \qquad t \in [0 \,; 2]$$

Le constructeur limite la vitesse de l'axe à 5 m/min et son accélération à 0,2 m/s².

![Axe X d'une machine de transfert : un chariot porte-pièce sur un rail, entraîné par un moteur et une vis à billes, déplacé de 0 à 100 mm ; plaque du moteur : vitesse maxi 5 m/min, accélération maxi 0,2 m/s²](img/deriv-axe.svg)

1. Vérifier que l'axe arrive bien à 100 mm, et calculer la vitesse $v(t)$ et l'accélération $a(t)$.
2. Vérifier que l'axe part et arrive à vitesse nulle.
3. Calculer la vitesse maximale et l'accélération maximale. Le profil respecte-t-il les limites ?
4. Le technicien méthodes, qui organise la production, veut gagner du temps. Pour une durée $T$ quelconque, la même forme de profil donne une vitesse maximale de $\frac{150}{T}$ mm/s et une accélération maximale de $\frac{600}{T^2}$ mm/s². Peut-on passer à $T = 1{,}5$ s ? Quelle est la durée la plus courte possible ?

**Solution**

1. **Position finale, puis dériver deux fois.**

   $$x(2) = 75 \times 4 - 25 \times 8 = 300 - 200 = 100 \text{ mm}$$

   $$v(t) = x'(t) = 150\,t - 75\,t^2$$

   $$a(t) = v'(t) = 150 - 150\,t$$

2. **Vitesses aux extrémités.**

   $$v(0) = 0 \qquad v(2) = 300 - 300 = 0$$

   L'axe démarre et s'arrête sans à-coup de vitesse.

3. **Vitesse maximale : là où sa dérivée, l'accélération, s'annule.** $a(t) = 0$ pour $t = 1$ s, et $a$ passe de + à − : c'est un maximum.

   $$v(1) = 150 - 75 = 75 \text{ mm/s}$$

   On convertit la limite : 5 m/min = 5000 mm en 60 s.

   $$\frac{5000}{60} \approx 83{,}3 \text{ mm/s}$$

   **Accélération maximale.** $a(t)$ est une droite décroissante : sa plus grande valeur absolue est aux bouts, $a(0) = 150$ mm/s² et $a(2) = -150$ mm/s² (freinage). La limite vaut 0,2 m/s² = 200 mm/s².

   75 ≤ 83,3 mm/s et 150 ≤ 200 mm/s² : **le profil est conforme**.

4. **Pour $T = 1{,}5$ s.**

   $$v_{\max} = \frac{150}{1{,}5} = 100 \text{ mm/s} > 83{,}3$$

   La vitesse dépasse la limite : **refusé** (l'accélération aussi : $\frac{600}{1{,}5^2} \approx 266{,}7 > 200$ mm/s²). **Durée la plus courte** : il faut les deux conditions.

   - **Vitesse.** $\dfrac{150}{T} \le \dfrac{250}{3}$ donne $T \ge 3 \times 150/250 = 1{,}8$ s.
   - **Accélération.** $\dfrac{600}{T^2} \le 200$ donne $T^2 \ge 3$, donc $T \ge \sqrt{3} \approx 1{,}73$ s.

   La plus exigeante est la vitesse : $T_{\min} = 1{,}8$ s. À cette durée, $v_{\max} = 83{,}3$ mm/s (pile la limite) et

   $$a_{\max} = \frac{600}{3{,}24} \approx 185\text{ mm/s²}$$

```python run
SPEED_LIMIT = 5000 / 60      # mm/s (5 m/min)
ACCELERATION_LIMIT = 200     # mm/s² (0,2 m/s²)
TOLERANCE = 1e-9             # 150 / 1,8 = 5000 / 60 aux arrondis près

for duration in [2, 1.8, 1.5]:
    max_speed = 150 / duration              # mm/s, atteinte à t = T/2
    max_acceleration = 600 / duration**2    # mm/s², aux extrémités
    compliant = (max_speed <= SPEED_LIMIT + TOLERANCE
                 and max_acceleration <= ACCELERATION_LIMIT)
    verdict = "conforme" if compliant else "refusé"
    line = (f"T = {duration} s : vmax = {max_speed:.1f} mm/s, "
            f"amax = {max_acceleration:.1f} mm/s² -> {verdict}")
    print(line.replace(".", ","))
```

::: demonstration

**Données.** Une course $L = 100$ mm parcourue en une durée $T$, avec la loi $x(t) = L\left[3\left(\dfrac{t}{T}\right)^2 - 2\left(\dfrac{t}{T}\right)^3\right]$. Limites : $v_{\lim} = 5$ m/min et $a_{\lim} = 0{,}2$ m/s².

**On cherche.** La vitesse et l'accélération maximales, puis la durée $T$ la plus courte.

**Raisonnement.** Démonstration directe : on dérive deux fois, on cherche les maximums, puis on résout les deux inéquations en $T$.

**Étape 1, dériver.** On travaille avec $L$ et $T$ :

:::: calcul Vitesse et accélération
- [3] On dérive la position une première fois :

  $$v(t) = \frac{6L\,t}{T^2} - \frac{6L\,t^2}{T^3} = \frac{6L}{T^3}\,t\,(T - t)$$

- [4] On dérive une seconde fois :

  $$a(t) = \frac{6L}{T^2} - \frac{12L\,t}{T^3} = \frac{6L}{T^3}\,(T - 2t)$$

- [1] L'accélération s'annule au milieu du trajet :

  $$t = \frac{T}{2}$$

::::

La forme factorisée montre que $v(0) = 0$ et $v(T) = 0$ : l'axe part et arrive à l'arrêt.

**Étape 2, les maximums.** L'accélération est positive avant $\dfrac{T}{2}$ et négative après : la vitesse y est maximale. L'accélération est affine et décroissante : sa plus grande valeur absolue est aux extrémités.

$$v_{\max} = v\left(\frac{T}{2}\right) = \frac{3L}{2T} \qquad a_{\max} = a(0) = \frac{6L}{T^2}$$

**Étape 3, les conditions sur $T$.** On veut $v_{\max} \le v_{\lim}$ et $a_{\max} \le a_{\lim}$. Tous les nombres sont positifs, donc :

$$T \ge \frac{3L}{2\,v_{\lim}} \qquad T \ge \sqrt{\frac{6L}{a_{\lim}}}$$

**Étape 4, les nombres.** $v_{\lim} = 5\,000/60 \approx 83{,}3$ mm/s et $a_{\lim} = 200$ mm/s². Pour $T = 2$ s :

$$x(t) = 75\,t^2 - 25\,t^3 \qquad v_{\max} = \frac{300}{4} = 75 \text{ mm/s} \qquad a_{\max} = \frac{600}{4} = 150 \text{ mm/s²}$$

Les deux conditions donnent $T \ge 1{,}8$ s et $T \ge \sqrt{3}$ s, environ 1,73 s. La première est la plus exigeante.

**Conclusion.** Le profil de 2 s est conforme : 75 mm/s et 150 mm/s². Avec $T = 1{,}5$ s, la vitesse atteindrait 100 mm/s : refusé. La durée la plus courte est 1,8 s.

:::

```python run
import math


def position(t):
    return 75 * t**2 - 25 * t**3


def speed(t):
    return 150 * t - 75 * t**2


def acceleration(t):
    return 150 - 150 * t


DURATION = 2                 # s
SPEED_LIMIT = 5000 / 60      # mm/s (5 m/min)
ACCELERATION_LIMIT = 200     # mm/s² (0,2 m/s²)

times = [k / 1000 for k in range(DURATION * 1000 + 1)]   # pas de 1 ms
print(f"x(2) = {position(DURATION)} mm")
print(f"v(0) = {speed(0)}, v(2) = {speed(DURATION)}")
max_speed = max(speed(t) for t in times)
max_acceleration = max(abs(acceleration(t)) for t in times)
print(f"vmax = {max_speed:.0f} mm/s, |a|max = {max_acceleration:.0f} mm/s²")
t_min_speed = 150 / SPEED_LIMIT
t_min_acceleration = math.sqrt(600 / ACCELERATION_LIMIT)
print(f"Tmin vitesse = {t_min_speed:.1f} s".replace(".", ","))
print(f"Tmin accélération = {t_min_acceleration:.3f} s".replace(".", ","))
```

![Trois graphes pour T = 2 s (trait plein) et T = 1,8 s (pointillés) : 1. la position monte de 0 à 100 mm ; 2. la vitesse, maximale à 75 mm/s (T = 2) et 83,3 mm/s (T = 1,8), sous la limite de 83,3 mm/s ; 3. l'accélération, droite de 150 à −150 mm/s² (T = 2) et de 185 à −185 (T = 1,8), entre les limites ±200](img/deriv-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La position démarre à plat, monte le plus vite au milieu et finit à plat : $v(0) = v(T) = 0$, les vitesses nulles de la question 2.
- **Panneau 2.** La vitesse est une parabole de sommet $150/T$ : 75 mm/s pour $T = 2$ s, $150/1{,}8 \approx 83{,}3$ mm/s pour $T = 1{,}8$ s, exactement la limite.
- **Panneau 3.** L'accélération est une droite qui s'annule au milieu : $\pm 150$ mm/s² pour $T = 2$ s, $\pm 600/1{,}8^2 \approx \pm 185$ mm/s² pour $T = 1{,}8$ s.
- **Interprétation.** L'accélération reste entre les limites ±200 mm/s² dans les deux cas : c'est la vitesse qui fixe $T = 1{,}8$ s.

**Décision : on programme $T = 1{,}8$ s, soit 10 % de temps gagné sur chaque transfert ; descendre plus bas ferait dépasser la vitesse maximale de l'axe.**

## Exercice 7 — La boîte en tôle de plus grand volume (exercice pivot : conception d'un bac)

**Difficulté : 5/5**

Pour ranger la visserie, l'atelier plie des bacs ouverts dans des carrés de tôle de 30 cm de côté. On découpe un carré de côté $x$ cm dans chaque coin, puis on relève les quatre rabats.

![1. Le patron : une tôle carrée de 30 cm de côté, un carré de côté x découpé dans chaque coin, rabats repliés selon les pointillés autour d'un fond de côté 30 − 2x. 2. La boîte ouverte obtenue : fond carré de côté 30 − 2x, hauteur x](img/deriv-boite.svg)

1. Montrer que le volume du bac est $V(x) = x(30 - 2x)^2 = 4x^3 - 120x^2 + 900x$ (en cm³). Pour quelles valeurs de $x$ le bac existe-t-il ?
2. Calculer $V'(x)$ et étudier son signe.
3. Quelle découpe donne le bac le plus grand ? Quel est son volume ?
4. Le dessinateur propose $x = 4$ cm, puis $x = 6$ cm. Combien de volume perd-on ?

**Rappel.** Un polynôme du second degré qui a deux racines a le signe de $a$ à l'extérieur des racines, et le signe opposé entre elles. Voir le cours [Polynômes du second degré](polynomes-second-degre.md).

**Solution**

1. **Volume.** Le fond est un carré de côté $30 - 2x$ et la hauteur vaut $x$ :

   $$V(x) = x(30 - 2x)^2 = x(900 - 120x + 4x^2) = 4x^3 - 120x^2 + 900x$$

   Il faut $x > 0$ et $30 - 2x > 0$ : le bac existe pour $0 < x < 15$.

2. **Dérivée.**

   $$V'(x) = 12x^2 - 240x + 900 = 12(x^2 - 20x + 75)$$

   Pour $x^2 - 20x + 75$ :

   $$\Delta = 400 - 300 = 100 \qquad x_1 = \frac{20 - 10}{2} = 5 \qquad x_2 = \frac{20 + 10}{2} = 15$$

   $a = 1 > 0$ : le trinôme est positif à l'extérieur des racines. Sur $]0 \,; 15[$, $V'(x) > 0$ pour $x < 5$ et $V'(x) < 0$ pour $5 < x < 15$.

3. **Maximum.** $V$ croît puis décroît, avec un maximum en $x = 5$ :

   $$V(5) = 5 \times 20^2 = 2\,000 \text{ cm}^3$$

   On découpe des carrés de **5 cm** : le bac mesure 20 cm sur 20 cm sur 5 cm et contient **2 litres**.

4. **Écart.** $V(4) = 4 \times 22^2 = 1\,936$ cm³ et $V(6) = 6 \times 18^2 = 1\,944$ cm³ : on ne perd que 64 et 56 cm³, environ 3 %. Le sommet est plat, la cote de découpe tolère un écart d'un centimètre.

::: demonstration

**Données.** Une tôle carrée de côté $c = 30$ cm. On découpe un carré de côté $x$ dans chaque coin, puis on plie.

**On cherche.** Le volume $V(x)$, le signe de $V'(x)$, le maximum de $V$, puis $V(4)$ et $V(6)$.

**Raisonnement.** Démonstration directe : on dérive le volume, on factorise la dérivée, puis on étudie son signe.

**Étape 1, le volume et sa dérivée.** Le fond a pour côté $c - 2x$ et la hauteur est $x$, avec $0 < x < \dfrac{c}{2}$ :

:::: calcul Du volume à la dérivée factorisée
- [3] On multiplie l'aire du fond par la hauteur, puis on développe :

  $$V(x) = x(c - 2x)^2 = 4x^3 - 4c\,x^2 + c^2\,x$$

- [4] On dérive terme à terme :

  $$V'(x) = 12x^2 - 8c\,x + c^2$$

- [1] On vérifie la factorisation en la développant :

  $$V'(x) = (c - 2x)(c - 6x)$$

::::

**Étape 2, le signe.** Pour $x < \dfrac{c}{2}$, $c - 2x$ est positif. Donc $V'(x)$ a le signe de $c - 6x$ : positif avant $\dfrac{c}{6}$, négatif après.

**Étape 3, le maximum.** Il est atteint pour $x_0 = \dfrac{c}{6}$ :

$$V(x_0) = \frac{c}{6}\left(\frac{2c}{3}\right)^2 = \frac{2c^3}{27}$$

**Étape 4, les nombres.** Avec $c = 30$ : $x_0 = 5$ cm et $V(5) = 5 \times 20^2 = 2\,000$ cm³. De même, $V(4) = 4 \times 22^2 = 1\,936$ cm³ et $V(6) = 6 \times 18^2 = 1\,944$ cm³.

**Conclusion.** Le bac le plus grand s'obtient avec des carrés de 5 cm et contient 2 000 cm³, soit 2 litres. À 4 cm ou 6 cm, il contient encore 1 936 ou 1 944 cm³.

:::

```python run
def volume(x):
    return x * (30 - 2 * x) ** 2


sizes = [k / 100 for k in range(1, 1500)]
best = max(sizes, key=volume)
text = (f"découpe optimale : x = {best:.2f} cm, volume "
        f"{volume(best):.0f} cm³")
print(text.replace(".", ","))
for x in (4, 6):
    loss = volume(5) - volume(x)
    print(f"x = {x} cm : {volume(x):.0f} cm³, perte {loss:.0f} cm³")
```

![La courbe V(x) = x (30 − 2x)² pour x de 0 à 15 cm, de maximum (5 ; 2 000), avec les points (4 ; 1 936) et (6 ; 1 944) presque à la même hauteur](img/deriv-boite-graphe.svg)

**Sur le graphe.**

- **Courbe.** Le volume est nul pour $x = 0$ (pas de rabats) et pour $x = 15$ (plus de fond).
- **Sommet.** (5 ; 2 000) : le bac de 2 litres, là où la tangente est horizontale.
- **Points verts.** $V(4) = 1\,936$ et $V(6) = 1\,944$ sont presque à la hauteur du sommet.
- **Interprétation.** La courbe est plate près de son sommet : une petite erreur de découpe coûte peu de volume.

**Optimiser une pièce, c'est dériver une fonction et étudier le signe de sa dérivée, souvent un trinôme du second degré.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Karim affirme : « Si $\boldsymbol{f'(2) = 0}$, alors $f$ a forcément un maximum ou un minimum en 2. » Vrai ou faux ? Justifiez.
2. Dérivez $\boldsymbol{f(x) = 4x^3 - 5x + 7}$, puis calculez $f'(1)$.
3. Une fonction vérifie $\boldsymbol{f(3) = 2}$ et $\boldsymbol{f'(3) = 4}$. Donnez l'équation de la tangente au point d'abscisse 3, puis une estimation de $f(3{,}1)$.
4. La position d'un drone est $\boldsymbol{x(t) = 2t^2 + 3t}$, en mètres.
   - **Question a.** Quelle est sa vitesse à $\boldsymbol{t = 5}$ s ?
   - **Question b.** Quelle est son accélération ?
5. Cette question vient du cours sur le second degré. Quel est le signe de $x^2 - 4x + 3$ entre ses racines 1 et 3 ?

**Solution**

1. **Faux.** La dérivée doit aussi changer de signe. Par exemple, $\boldsymbol{f(x) = (x - 2)^3}$ a une dérivée nulle en 2, mais elle monte avant et après. À revoir : [Signe de la dérivée et variations](#signe-de-la-derivee-et-variations).
2. **$\boldsymbol{f'(x) = 12x^2 - 5}$ et $\boldsymbol{f'(1) = 7}$.** La constante 7 disparaît. À revoir : [Les dérivées à connaître](#les-derivees-a-connaitre).
3. **$\boldsymbol{y = 4(x - 3) + 2}$, et $\boldsymbol{f(3{,}1) \approx 2{,}4}$.** On avance de 0,1 sur une pente de 4. À revoir : [L'équation de la tangente](#l-equation-de-la-tangente).
4. **On dérive une fois, puis deux.** À revoir : [Position, vitesse, accélération](#position-vitesse-acceleration).
   - **Réponse a.** $\boldsymbol{v(t) = 4t + 3}$, donc $\boldsymbol{v(5) = 23}$ m/s.
   - **Réponse b.** $\boldsymbol{a(t) = 4}$ m/s², la même à chaque instant.
5. **Négatif.** Le coefficient de $x^2$ vaut 1, positif : le signe est contraire entre les racines. À revoir : [polynômes du second degré](polynomes-second-degre.md).

## L'essentiel

- Le nombre dérivé est la pente de la tangente, limite des pentes des sécantes :
  - $\boldsymbol{f'(a) = \lim\limits_{h \to 0} \dfrac{f(a+h) - f(a)}{h}}$
- La tangente est la meilleure approximation affine près du point :
  - $\boldsymbol{y = f'(a)(x - a) + f(a)}$
- Les règles pour dériver :
  - $\boldsymbol{(x^n)' = n\,x^{n-1}}$
  - $\boldsymbol{(u\,v)' = u'\,v + u\,v'}$
- Le signe de $f'$ donne les variations ; $f'$ nulle en changeant de signe donne un extremum
- En mécanique, on dérive deux fois :
  - $\boldsymbol{v(t) = x'(t)}$
  - $\boldsymbol{a(t) = x''(t)}$
- Image mentale : le compteur de la voiture. Il ne donne pas la moyenne du trajet, mais la pente de la courbe à l'instant où vous le regardez.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse moyenne | $\frac{x(b) - x(a)}{b - a}$ | Exemple travaillé |
| Calculer une vitesse instantanée | dériver, puis remplacer : $x'(t)$ | Exemple travaillé |
| Dériver une puissance, un produit | $(x^n)' = n\,x^{n-1}$, $(uv)' = u'v + uv'$ | Les formules |
| Calculer un nombre dérivé par la définition | limite du taux de variation | Exercice 3 |
| Écrire une tangente, approcher une valeur | $y = f'(a)(x - a) + f(a)$ | Exercices 2 et 3 |
| Trouver un maximum, un minimum | résoudre $f'(x) = 0$, vérifier le changement de signe | Exercices 1, 4, 5 et 7 |
| Vérifier un profil d'axe | $v = x'$, $a = x''$, comparer aux limites | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) : preuves des dérivées, de la tangente et du lien entre dérivée et variations.
- [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7](https://exo7.emath.fr/cours/ch_derivee.pdf) : preuve « De la vitesse moyenne à la vitesse instantanée ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Dérivation : tout le cours en vidéo](https://youtu.be/uMSNllPBFhQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer graphiquement le nombre dérivé](https://youtu.be/f7AuwNAagAQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer l'équation d'une tangente](https://youtu.be/fKEGoo50Xmo)
- [YouTube — dérivées des fonctions usuelles](https://www.youtube.com/results?search_query=d%C3%A9riv%C3%A9es+fonctions+usuelles+premi%C3%A8re)
- [YouTube — dérivée et variations d'une fonction](https://www.youtube.com/results?search_query=d%C3%A9riv%C3%A9e+sens+de+variation+premi%C3%A8re)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
