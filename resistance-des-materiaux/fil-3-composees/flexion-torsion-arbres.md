---
titre: Flexion et torsion des arbres
niveau: avance
classe: BAC+2
tags: [but-gmp, R4.02, flexion, torsion, arbre, sollicitation composée, moment idéal, Tresca, von Mises, dimensionnement]
ordre: 2
resume: Un arbre de transmission est à la fois fléchi et tordu. Au point le plus sollicité de la surface, la contrainte normale σ = 32 Mf/(π d³) et la contrainte tangentielle τ = 16 Mt/(π d³) se combinent en une contrainte équivalente 32 Mi/(π d³), avec le moment idéal Mi = √(Mf² + Mt²) (Tresca) ou √(Mf² + 0,75 Mt²) (von Mises). La condition 32 Mi/(π d³) ≤ Rpe donne le diamètre.
---

> **Fil rouge 3 (sollicitations composées et critères)** · **Vient de** : [torsion des arbres](../fil-1-bases/torsion.md), [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md), [efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) · **Sert à** : [état de contrainte et cercle de Mohr](etat-contrainte-cercle-mohr.md), [critères de Tresca et de von Mises](criteres-tresca-von-mises.md), fatigue des arbres (fil 5)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.02 « Dimensionnement des Structures » (sollicitations composées : flexion et torsion des arbres, contrainte équivalente, dimensionnement d'un arbre) ; repère : fiche F213 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Un arbre fléchi et tordu à la fois

Dans le cours de [torsion](../fil-1-bases/torsion.md), l'arbre du tambour du treuil ne subissait que le moment de torsion $M_t$. C'était une simplification : le câble tire aussi l'arbre vers le bas, et les deux paliers le retiennent. Entre les paliers, l'arbre plie comme une poutre sur deux appuis.

L'arbre est donc soumis à une **sollicitation composée** : une **flexion** et une **torsion** en même temps. Son [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) contient un moment de torsion $M_t$ et des moments fléchissants $M_{fy}$, $M_{fz}$.

![Arbre du tambour du treuil, dessiné à l'échelle : le réducteur, à gauche, applique le couple M_t ; l'arbre repose sur deux paliers O et B distants de ℓ = 300 mm ; le tambour, de rayon r = 100 mm, est au milieu C ; le câble, vertical, tire vers le bas avec F = 4 905 N ; le point A, le plus sollicité, est en bas de l'arbre, juste à gauche du tambour ; vue de bout : F agit au rayon r](img/fto-arbre.svg)

::: facile
Le câble tire le tambour vers le bas.
Les 2 paliers retiennent l'arbre : l'arbre plie.
Le réducteur fait tourner l'arbre : l'arbre se tord.
L'arbre plie et se tord en même temps.
On parle de **sollicitation composée**.
:::

## Le point le plus sollicité

La flexion crée une contrainte normale $\sigma$, nulle sur l'axe neutre et maximale sur les fibres les plus éloignées. La torsion crée une contrainte tangentielle $\tau$, nulle au centre et maximale sur toute la surface.

Les deux maxima se rencontrent en deux points de la surface : les bouts du diamètre perpendiculaire à l'axe neutre. Ce sont les **points les plus sollicités** de la section. C'est là que l'on vérifie l'arbre.

```mermaid
flowchart TB
    A["Câble et réducteur"] --> B["Torseur de cohésion :<br/>Mt, Mfy, Mfz"]
    B --> C["Moment résultant<br/>Mf = √(Mfy² + Mfz²)"]
    C --> D["σ = 32 Mf / (π d³)"]
    B --> E["τ = 16 Mt / (π d³)"]
    D --> F["Point le plus sollicité :<br/>σ et τ ensemble"]
    E --> F
    F --> G["Moment idéal Mi :<br/>32 Mi / (π d³) ≤ Rpe"]
```

::: facile
La flexion charge le haut et le bas de l'arbre.
La torsion charge tout le tour de l'arbre.
Au point du haut et au point du bas, les 2 s'ajoutent.
Ce sont les points les plus chargés.
On vérifie l'arbre en ces points.
:::

## Une seule contrainte pour comparer

En ce point, la matière porte à la fois $\sigma$ et $\tau$. On ne peut pas comparer $\sigma$ seule à $R_{pe}$, ni $\tau$ seule à $R_{pg}$ : les deux contraintes agissent ensemble. Un **critère de limite élastique** les combine en une **contrainte équivalente** $\sigma_{\text{éq}}$, que l'on compare à $R_{pe}$.

Pour un arbre circulaire plein, la contrainte équivalente s'écrit comme une contrainte de flexion, avec un moment fictif : le **moment idéal de flexion** $M_i$. Les critères de Tresca et de von Mises donnent deux expressions de $M_i$.

> **À retenir** : on vérifie un arbre fléchi et tordu au **point le plus sollicité de la surface**, avec la condition **32 Mi/(π d³) ≤ Rpe**, où le moment idéal Mi combine Mf et Mt selon le critère choisi.

::: facile
En ce point, il y a σ et τ.
On ne les compare pas chacune de son côté.
Un critère les réunit en une seule contrainte.
On compare cette contrainte à $R_{pe}$.
:::

# Les formules

## Le moment fléchissant résultant

Un arbre peut être chargé dans deux plans : un engrenage pousse vers le haut, une poulie tire sur le côté. On obtient deux moments fléchissants, $M_{fy}$ et $M_{fz}$, portés par $\vec{y}$ et $\vec{z}$.

Une section circulaire est la même dans toutes les directions : tous ses diamètres sont des axes principaux, avec $I_{Gy} = I_{Gz} = \pi d^4/64$. On additionne donc les deux moments comme des vecteurs, et l'arbre fléchit autour de leur somme, le **moment fléchissant résultant** :

$$M_f = \sqrt{M_{fy}^2 + M_{fz}^2}$$

**Ce que cela représente.**

- **Données.** Une section où $M_{fy} = 210$ N·m et $M_{fz} = 54$ N·m (exercice 2).
- **Méthode.** On applique le théorème de Pythagore aux deux composantes : $M_f = \sqrt{210^2 + 54^2}$.
- **Résultat.** $M_f \approx 216{,}8$ N·m.
- **Interprétation.** $M_f$ ne dépend pas de la direction de la flexion : un arbre rond résiste pareil dans toutes les directions. Ce n'est pas vrai pour un profilé.

L'axe neutre de la section porte le vecteur $\vec{M}_f$. Les points les plus sollicités sont aux bouts du diamètre perpendiculaire : on appelle $A$ celui qui est tendu, $A'$ celui qui est comprimé. Les cours sur le [cercle de Mohr](etat-contrainte-cercle-mohr.md) et les [critères](criteres-tresca-von-mises.md) gardent ce nom $A$.

![Section droite d'un arbre circulaire, vue le long de l'axe x (x s'éloigne du lecteur, y vers le haut, z vers la droite) : les composantes M_fy et M_fz s'ajoutent en un moment résultant M_f ; l'axe neutre porte M_f ; les points A (traction) et A' (compression), aux bouts du diamètre perpendiculaire, ont la plus grande contrainte normale ; à droite, l'élément de matière en A porte σ suivant x et τ dans le plan de la section](img/fto-section.svg)

## La contrainte normale maximale

Le cours des [contraintes en flexion](../fil-2-flexion/contraintes-flexion.md) donne la contrainte normale maximale $\sigma_{\max} = M_f\,v / I_{Gz}$, où $v$ est la distance de la fibre la plus éloignée à l'axe neutre. Pour un arbre plein de diamètre $d$ :

$$\sigma = \frac{32\,M_f}{\pi d^3}$$

:::: calcul Contrainte normale maximale d'un arbre plein
- [3] On part de la contrainte maximale en flexion, avec le module de flexion $W_{el} = I_{Gz}/v$ :

  $$\sigma_{\max} = \frac{M_f \, v}{I_{Gz}}$$

- [4] Pour un disque, la fibre la plus éloignée est sur la surface : $v = d/2$.
- [4] Le moment quadratique d'un disque vaut la moitié de son moment polaire, vu en [torsion](../fil-1-bases/torsion.md) : $I_{Gz} = I_0/2 = \pi d^4/64$.
- [3] On remplace $v$ et $I_{Gz}$ ; diviser par une fraction, c'est multiplier par son inverse :

  $$\sigma_{\max} = M_f \times \frac{d}{2} \times \frac{64}{\pi d^4}$$

- [4] On simplifie $64/2 = 32$ et $d/d^4 = 1/d^3$.
- [1] Résultat :

  $$\sigma = \frac{32\,M_f}{\pi d^3}$$

::::

**Ce que cela représente.**

- **Données.** Arbre du tambour, $M_f = 367\,875$ N·mm, $d = 40$ mm.
- **Méthode.** $\sigma = 32\,M_f / (\pi d^3) = 32 \times 367\,875 / (\pi \times 40^3)$.
- **Résultat.** $\sigma \approx 58{,}5$ MPa en $A$ (traction) et en $A'$ (compression).
- **Interprétation.** C'est la formule de la torsion avec 32 au lieu de 16 : à moment égal, la flexion charge l'arbre 2 fois plus que la torsion.

## La contrainte tangentielle maximale

La torsion donne, sur toute la surface de l'arbre plein, la contrainte tangentielle maximale vue dans le cours de [torsion](../fil-1-bases/torsion.md) :

$$\tau = \frac{16\,M_t}{\pi d^3}$$

**Ce que cela représente.**

- **Données.** Arbre du tambour, $M_t = 490\,500$ N·mm, $d = 40$ mm.
- **Méthode.** $\tau = 16\,M_t / (\pi d^3) = 16 \times 490\,500 / (\pi \times 40^3)$.
- **Résultat.** $\tau \approx 39{,}0$ MPa, en $A$ comme en tout point de la surface.
- **Interprétation.** L'effort tranchant $T_y$ crée aussi une contrainte tangentielle, mais elle est nulle en $A$ et petite ailleurs (2,6 MPa au centre ici) : on la néglige.

## La contrainte équivalente et le moment idéal

En $A$, la matière porte $\sigma$ suivant l'axe de l'arbre et $\tau$ dans le plan de la section. Le cours des [critères de Tresca et de von Mises](criteres-tresca-von-mises.md), en BAC+3, démontre que cet état de contrainte équivaut à une traction simple ; on admet ici sa valeur :

$$\sigma_{\text{éq}} = \sqrt{\sigma^2 + 4\,\tau^2} \qquad \sigma_{\text{éq}} = \sqrt{\sigma^2 + 3\,\tau^2}$$

La première expression est celle de **Tresca**, la seconde celle de **von Mises**. On remplace $\sigma$ et $\tau$ par leurs expressions : la contrainte équivalente prend la forme d'une contrainte de flexion, avec le **moment idéal** $M_i$ :

$$\sigma_{\text{éq}} = \frac{32\,M_i}{\pi d^3}$$

Le moment idéal dépend du critère, Tresca à gauche, von Mises à droite :

$$M_i = \sqrt{M_f^2 + M_t^2} \qquad M_i = \sqrt{M_f^2 + 0{,}75\,M_t^2}$$

:::: calcul Du couple (σ, τ) au moment idéal
- [3] On écrit $\tau$ avec le même dénominateur que $\sigma$ : $16 = 32/2$, donc :

  $$\tau = \frac{32}{\pi d^3} \times \frac{M_t}{2}$$

- [4] On pose $c = 32/(\pi d^3)$, positif : $\sigma = c\,M_f$ et $\tau = c\,M_t/2$. (La lettre $k$ est gardée pour l'arbre creux.)
- [3] Tresca : on remplace dans $\sigma^2 + 4\,\tau^2$ :

  $$\sigma^2 + 4\,\tau^2 = c^2 M_f^2 + 4 \times \frac{c^2 M_t^2}{4}$$

- [4] Le facteur 4 se simplifie, puis on met $c^2$ en facteur : $\sigma^2 + 4\,\tau^2 = c^2 (M_f^2 + M_t^2)$.
- [3] Von Mises : de même, $3\,\tau^2 = 3\,c^2 M_t^2/4 = 0{,}75\,c^2 M_t^2$, donc :

  $$\sigma^2 + 3\,\tau^2 = c^2 \left(M_f^2 + 0{,}75\,M_t^2\right)$$

- [4] La racine carrée d'un produit de nombres positifs est le produit des racines, et $\sqrt{c^2} = c$ car $c > 0$ ; on garde la racine de la parenthèse, qui est $M_i$.
- [1] Résultat, avec $M_i$ de Tresca ou de von Mises :

  $$\sigma_{\text{éq}} = \frac{32\,M_i}{\pi d^3}$$

::::

**Ce que cela représente.**

- **Données.** Arbre du tambour : $M_f = 367{,}9$ N·m et $M_t = 490{,}5$ N·m.
- **Méthode.** Tresca : $M_i = \sqrt{367{,}9^2 + 490{,}5^2}$. Von Mises : $M_i = \sqrt{367{,}9^2 + 0{,}75 \times 490{,}5^2}$.
- **Résultat.** $M_i \approx 613{,}1$ N·m (Tresca) et $M_i \approx 561{,}9$ N·m (von Mises).
- **Interprétation.** Tresca donne toujours le plus grand moment idéal : c'est le critère le plus prudent. Les deux coïncident en flexion seule ($M_t = 0$).

## La condition de résistance et le diamètre

La contrainte équivalente ne doit pas dépasser la résistance pratique $R_{pe} = R_e / s$. Pour l'acier S235 avec $s = 3$, choix pédagogique pour un appareil de levage, $R_{pe} = 235/3 \approx 78{,}3$ MPa :

$$\frac{32\,M_i}{\pi d^3} \leq R_{pe}$$

On isole $d$ dans cette inégalité :

$$d \geq \sqrt[3]{\frac{32\,M_i}{\pi R_{pe}}}$$

:::: calcul Isoler le diamètre dans la condition de résistance
- [3] On multiplie les deux membres par $d^3$, positif : le sens de l'inégalité ne change pas.

  $$32\,M_i \leq \pi\,R_{pe}\,d^3$$

- [3] On divise les deux membres par $\pi R_{pe}$, positif : le sens ne change pas.

  $$d^3 \geq \frac{32\,M_i}{\pi R_{pe}}$$

- [4] La fonction racine cubique $x \mapsto \sqrt[3]{x}$ est croissante sur $\mathbb{R}$ : appliquée aux deux membres, elle garde le sens de l'inégalité, et $\sqrt[3]{d^3} = d$.
- [1] Résultat :

  $$d \geq \sqrt[3]{\frac{32\,M_i}{\pi R_{pe}}}$$

::::

**Ce que cela représente.**

- **Données.** $M_i = 613\,125$ N·mm (Tresca) et $R_{pe} \approx 78{,}33$ MPa.
- **Méthode.** $d \geq \sqrt[3]{32 \times 613\,125 / (\pi \times 78{,}33)}$.
- **Résultat.** $d \geq 43{,}0$ mm ; on choisit le diamètre usuel $d = 45$ mm.
- **Interprétation.** La torsion seule demandait 40 mm en résistance : la flexion ajoute ici 5 mm au diamètre.

## Approfondissement : l'arbre creux

Pour un arbre creux de diamètre extérieur $D$ et de diamètre intérieur $d = k\,D$, les points les plus sollicités sont sur la surface extérieure. On remplace $\pi d^4$ par $\pi D^4 (1 - k^4)$ dans les moments quadratiques ; la même démarche donne :

$$\sigma_{\text{éq}} = \frac{32\,M_i}{\pi D^3 \left(1 - k^4\right)}$$

:::: calcul Contrainte équivalente d'un arbre creux
- [3] Le moment quadratique de la couronne est celui du disque plein moins celui du trou :

  $$I_{Gz} = \frac{\pi D^4}{64} - \frac{\pi d^4}{64}$$

- [4] Avec $d = k\,D$, on a $d^4 = k^4 D^4$ ; on met $\pi D^4/64$ en facteur : $I_{Gz} = \pi D^4 (1 - k^4)/64$, et de même $I_0 = 2\,I_{Gz}$.
- [3] La fibre la plus éloignée est sur la surface extérieure, $v = D/2$ ; la contrainte de flexion devient :

  $$\sigma = \frac{M_f \, D/2}{I_{Gz}} = \frac{32\,M_f}{\pi D^3 (1 - k^4)}$$

- [4] De même pour la torsion, $\tau = M_t\,(D/2)/I_0 = 16\,M_t/(\pi D^3 (1 - k^4))$ : le facteur $c$ du moment idéal devient $32/(\pi D^3 (1 - k^4))$, et le reste du calcul ne change pas.
- [1] Résultat :

  $$\sigma_{\text{éq}} = \frac{32\,M_i}{\pi D^3 \left(1 - k^4\right)}$$

::::

**Ce que cela représente.**

- **Données.** Arbre du tambour, $M_i = 613\,125$ N·mm (Tresca), $k = 0{,}5$, $R_{pe} \approx 78{,}33$ MPa.
- **Méthode.** $D \geq \sqrt[3]{32\,M_i / (\pi R_{pe} (1 - k^4))}$, avec $1 - k^4 = 0{,}9375$.
- **Résultat.** $D \geq 44{,}0$ mm : un tube de 45 mm percé à 22,5 mm, avec $\sigma_{\text{éq}} \approx 73{,}1$ MPa.
- **Interprétation.** Même diamètre extérieur que l'arbre plein, et $1 - k^2 = 0{,}75$ : le tube pèse 25 % de moins.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $M_t$ | moment de torsion (N·m ou N·mm) | 490,5 N·m sur l'arbre du tambour |
| $M_{fy}$, $M_{fz}$ | moments fléchissants portés par $\vec{y}$ et $\vec{z}$ (N·m) | 0 et 367,9 N·m sous le tambour |
| $M_f$ | moment fléchissant résultant, $\sqrt{M_{fy}^2 + M_{fz}^2}$ (N·m) | 216,8 N·m en D, exercice 2 |
| $\sigma$ | contrainte normale maximale, $32\,M_f/(\pi d^3)$ (MPa) | 58,5 MPa pour $d = 40$ mm |
| $\tau$ | contrainte tangentielle maximale, $16\,M_t/(\pi d^3)$ (MPa) | 39,0 MPa pour $d = 40$ mm |
| $M_i$ | moment idéal de flexion (N·m) | 613,1 N·m (Tresca), 561,9 N·m (von Mises) |
| $\sigma_{\text{éq}}$ | contrainte équivalente, $32\,M_i/(\pi d^3)$ (MPa) | 68,5 MPa (Tresca) pour $d = 45$ mm |
| $R_{pe}$ | résistance pratique, $R_e/s$ (MPa) | 78,3 MPa, S235 avec $s = 3$ |
| $k$ | rapport des diamètres d'un arbre creux, $d/D$ | 0,5 pour un tube de 45 mm percé à 22,5 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Torsion :<br/>τ = 16 Mt / (π d³)"] --> T["Flexion et torsion<br/>des arbres"]
    B["Contraintes en flexion :<br/>σ = Mf v / IGz"] --> T
    C["Diagrammes :<br/>Mfz(x), section critique"] --> T
    T --> D["État de contrainte,<br/>cercle de Mohr"]
    T --> E["Critères de Tresca<br/>et de von Mises"]
    T --> F["Fatigue des arbres<br/>(fil 5)"]
```

Ce cours réunit trois cours déjà vus :

- la [torsion des arbres](../fil-1-bases/torsion.md) donne $\tau = 16\,M_t/(\pi d^3)$ et le moment de torsion du tambour ;
- les [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md) donnent $\sigma = M_f\,v/I_{Gz}$ ;
- les [efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) donnent le diagramme de $M_{fz}(x)$ et la section la plus sollicitée.

Ce cours sert ensuite à trois cours :

- l'état de contrainte au point $A$ de l'arbre de 45 mm ($\sigma = 41{,}1$ MPa, $\tau = 27{,}4$ MPa) est le point de départ du cours sur l'[état de contrainte et le cercle de Mohr](etat-contrainte-cercle-mohr.md) ;
- le cours sur les [critères de Tresca et de von Mises](criteres-tresca-von-mises.md) justifie les deux contraintes équivalentes ;
- dans le fil 5, la fatigue reprend cet arbre : il tourne, et chaque point de sa surface passe de la traction à la compression à chaque tour.

# Exemple travaillé

**Dans le cours de torsion, l'arbre plein du tambour a reçu un diamètre de 40 mm, calculé en résistance avec la torsion seule. On tient compte maintenant de la flexion. Les paliers O et B sont à $\ell = 300$ mm l'un de l'autre, le tambour au milieu C. Acier S235, $s = 3$. L'arbre de 40 mm convient-il ?**

La lettre A est réservée au point le plus sollicité : les paliers s'appellent donc O, à l'origine des abscisses $x$, et B.

On modélise le tambour, étroit devant la portée, par le point C. Le câble porte $F = 4\,905$ N au rayon $r = 100$ mm. Ramenée en C sur l'axe, son action est une force $F$ vers le bas et un couple $F\,r$ autour de $\vec{x}$.

**Étape 1, les réactions des paliers.** Le tambour est au milieu : par symétrie, le PFS donne deux réactions égales, vers le haut :

$$Y_O = Y_B = \frac{F}{2} = 2\,452{,}5 \text{ N}$$

**Étape 2, le torseur de cohésion entre O et C.** Pour $0 < x < 150$ mm, la partie I ne porte que $Y_O$ en O, et le réducteur transmet le couple. On garde le sens d'enroulement du cours du [torseur de cohésion](../fil-1-bases/torseur-cohesion.md), qui rend $M_t$ positif :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & F\,r \\ -F/2 & 0 \\ 0 & F\,x/2 \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

Entre C et B, $M_t = 0$ : le couple du réducteur s'arrête au tambour.

**Étape 3, la section la plus sollicitée.** $M_{fz}(x) = F\,x/2$ croît jusqu'en C, où il est maximal, et $M_t$ vaut $F\,r$ jusqu'en C. La section juste à gauche de C porte donc les deux maxima :

$$M_f = \frac{F\,\ell}{4} = \frac{4\,905 \times 300}{4} = 367\,875 \text{ N·mm}$$

Le moment de torsion y vaut :

$$M_t = F\,r = 4\,905 \times 100 = 490\,500 \text{ N·mm}$$

**Étape 4, les contraintes au point le plus sollicité.** $M_{fy} = 0$ : l'axe neutre est $\vec{z}$, le point $A$ est en bas de la section (fibre tendue), $A'$ en haut. Avec $d = 40$ mm :

$$\sigma = \frac{32 \times 367\,875}{\pi \times 40^3} \approx 58{,}5 \text{ MPa} \qquad \tau = \frac{16 \times 490\,500}{\pi \times 40^3} \approx 39{,}0 \text{ MPa}$$

**Étape 5, le moment idéal de Tresca.** Le rapport $M_f / M_t$ vaut exactement 0,75 :

$$M_i = \sqrt{M_f^2 + M_t^2} = \sqrt{367\,875^2 + 490\,500^2} = 613\,125 \text{ N·mm}$$

**Étape 6, la vérification.** La contrainte équivalente vaut :

$$\sigma_{\text{éq}} = \frac{32 \times 613\,125}{\pi \times 40^3} \approx 97{,}6 \text{ MPa}$$

Elle dépasse $R_{pe} \approx 78{,}3$ MPa : **l'arbre de 40 mm ne convient pas**. La torsion seule lui laissait pourtant une marge : $\tau = 39{,}0$ MPa sous $R_{pg} \approx 39{,}2$ MPa.

![Arbre du tambour : modèle de poutre et diagrammes exacts en fonction de x de 0 à 300 mm ; paliers O (x = 0) et B (x = 300 mm), F = 4 905 N vers le bas en C (x = 150 mm), réactions F/2 = 2 452,5 N vers le haut ; M_fz(x) est un triangle de 0 en O à 367,9 N·m en C puis 0 en B ; M_t vaut 490,5 N·m de O à C (côté réducteur) et 0 de C à B ; section la plus sollicitée : juste à gauche de C](img/fto-diagrammes.svg)

**Sur le graphe.**

- **Modèle.** Les flèches montrent le sens réel des forces : $F$ vers le bas en C, $F/2$ vers le haut à chaque palier.
- **Courbe bleue.** $M_{fz}(x)$ est un triangle : il monte de 0 en O à 367,9 N·m en C, puis redescend à 0 en B.
- **Courbe violette.** $M_t$ vaut 490,5 N·m de O à C, puis 0 de C à B.
- **Interprétation.** Les deux maxima coexistent juste à gauche de C : c'est la section à vérifier.

# Pièges classiques

> **Piège classique** : vérifier séparément $\sigma \leq R_{pe}$ et $\tau \leq R_{pg}$. Dans l'exemple, $58{,}5 < 78{,}3$ MPa et $39{,}0 < 39{,}2$ MPa : on croirait l'arbre de 40 mm bon. Les deux contraintes agissent au même point : seule la contrainte équivalente, 97,6 MPa, dit la vérité.

> **Piège n°2** : additionner $M_{fy}$ et $M_{fz}$ comme des nombres. Ce sont les composantes d'un vecteur : $M_f = \sqrt{M_{fy}^2 + M_{fz}^2}$. Pour 210 et 54 N·m, la somme donne 264 N·m au lieu de 216,8 N·m. Et l'on prend les deux composantes dans la même section.

> **Piège n°3** : prendre $M_f$ et $M_t$ maximaux dans deux sections différentes. On cherche la section où leur combinaison $M_i$ est la plus grande ; si $M_t$ s'arrête avant le maximum de $M_f$, on calcule $M_i$ dans chaque section candidate et l'on garde le plus grand.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tour de la section

On reprend l'arbre de 40 mm de l'exemple, dans la section juste à gauche de C : $\sigma_{\max} \approx 58{,}5$ MPa et $\tau \approx 39{,}0$ MPa. On repère un point $M$ de la surface par l'angle $\beta$ mesuré depuis le haut de la section.

1. Exprimer la contrainte normale en $M$ en fonction de $\beta$.
2. En déduire la contrainte équivalente de Tresca $\sigma_{\text{éq}}(\beta)$ ; où est-elle maximale ?
3. Calculer ses valeurs en $\beta = 0$ et en $\beta = 90°$, et les comparer à $R_{pe} \approx 78{,}3$ MPa.

**Solution**

1. **Contrainte normale.** $M$ est à la hauteur $y = (d/2)\cos\beta$ : $\sigma(\beta) = -\sigma_{\max}\cos\beta$, compression en haut, traction en bas.
2. **Contrainte équivalente.** $\sigma_{\text{éq}}(\beta) = \sqrt{\sigma_{\max}^2\cos^2\beta + 4\,\tau^2}$, maximale quand $\cos^2\beta = 1$ : en haut ($A'$, $\beta = 0$) et en bas ($A$, $\beta = 180°$).
3. **Valeurs.** 97,6 MPa en $\beta = 0$, au-dessus de $R_{pe}$ ; 78,1 MPa en $\beta = 90°$, juste en dessous.

::: demonstration

**Données.** $d = 40$ mm ; $M_{fz} = 367\,875$ N·mm, $M_{fy} = 0$ ; $\sigma_{\max} \approx 58{,}55$ MPa ; $\tau \approx 39{,}03$ MPa en tout point de la surface ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** La fonction $\sigma_{\text{éq}}(\beta)$, son maximum, et ses valeurs en $\beta = 0$ et $\beta = 90°$.

**Raisonnement.** Démonstration directe : on écrit $\sigma$ au point $M$ par la formule de la flexion, puis on étudie la fonction $\sigma_{\text{éq}}(\beta)$.

:::: calcul Contrainte équivalente autour de la surface
- [3] Le point $M$ est sur le cercle de rayon $d/2$, à l'angle $\beta$ de la verticale : sa hauteur au-dessus de l'axe neutre $\vec{z}$ est :

  $$y = \frac{d}{2}\cos\beta$$

- [3] La formule de la flexion, $\sigma = -M_{fz}\,y/I_{Gz}$, donne avec $\sigma_{\max} = M_{fz}\,(d/2)/I_{Gz}$ :

  $$\sigma(\beta) = -\sigma_{\max}\cos\beta$$

- [4] Pour $\beta = 0$, $\cos\beta = 1$ : compression maximale en haut ; pour $\beta = 180°$, traction maximale en bas.
- [3] Le critère de Tresca s'applique en $M$ avec $\sigma(\beta)$ et $\tau$ ; le carré efface le signe :

  $$\sigma_{\text{éq}}(\beta) = \sqrt{\sigma_{\max}^2\cos^2\beta + 4\,\tau^2}$$

- [4] La fonction racine carrée est croissante, et $4\,\tau^2$ ne dépend pas de $\beta$ : $\sigma_{\text{éq}}$ est maximale quand $\cos^2\beta$ l'est, soit $\cos^2\beta = 1$, pour $\beta = 0$ ou $180°$.
- [2] Application numérique en $\beta = 0$ :

  $$\sigma_{\text{éq}}(0) = \sqrt{58{,}55^2 + 4 \times 39{,}03^2} \approx 97{,}6 \text{ MPa}$$

- [4] En $\beta = 90°$, $\cos\beta = 0$ : il ne reste que la torsion, $\sigma_{\text{éq}} = \sqrt{4\,\tau^2} = 2\,\tau$.
- [1] Résultat :

  $$\sigma_{\text{éq}}(0) \approx 97{,}6 \text{ MPa} \qquad \sigma_{\text{éq}}(90°) = 2 \times 39{,}03 \approx 78{,}1 \text{ MPa}$$

::::

**Conclusion.** $\sigma_{\text{éq}}(\beta) = \sqrt{\sigma_{\max}^2\cos^2\beta + 4\,\tau^2}$ est maximale en haut et en bas de la section, aux points $A'$ et $A$ : 97,6 MPa, au-dessus de $R_{pe} \approx 78{,}3$ MPa. Sur les côtés, elle vaut 78,1 MPa, juste en dessous.

:::

```python run
import math

FORCE = 4905.0           # N, poids de la charge
SPAN = 300.0             # mm, entre les paliers
RADIUS = 100.0           # mm, rayon du tambour
DIAMETER = 40.0          # mm
RPE = 235 / 3            # MPa, S235 avec s = 3
ANGLES = (0, 45, 90, 135, 180)   # degrés, depuis le haut de la section

bending = FORCE * SPAN / 4               # N.mm, juste à gauche de C
torque = FORCE * RADIUS                  # N.mm
sigma_max = 32 * bending / (math.pi * DIAMETER ** 3)
tau = 16 * torque / (math.pi * DIAMETER ** 3)
for beta in ANGLES:
    sigma_beta = -sigma_max * math.cos(math.radians(beta))
    sigma_tresca = math.sqrt(sigma_beta ** 2 + 4 * tau ** 2)
    print(f"beta = {beta} ° : sigma éq = {sigma_tresca:.1f} MPa")
print(f"Rpe = {RPE:.1f} MPa")
```

![Arbre du tambour de diamètre 40 mm, section juste à gauche de C : contrainte équivalente en un point de la surface repéré par l'angle β depuis le haut de la section (β = 180° : point A, en bas), graphes exacts pour β de 0 à 180° ; Tresca √(σ² + 4τ²) : 97,6 MPa en β = 0 et 78,1 MPa en β = 90° ; von Mises √(σ² + 3τ²) : 89,4 MPa en β = 0 et 67,6 MPa en β = 90° ; Rpe = 78,3 MPa](img/fto-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Tresca : 97,6 MPa en haut ($\beta = 0$) et en bas ($\beta = 180°$), 78,1 MPa sur le côté.
- **Courbe verte.** Von Mises a la même forme, plus basse : 89,4 MPa en haut, 67,6 MPa sur le côté.
- **Tirets rouges.** $R_{pe} = 78{,}3$ MPa : les deux courbes le dépassent autour de $\beta = 0$ et $\beta = 180°$.
- **Interprétation.** Le point le plus sollicité est bien en bas ($A$, $\beta = 180°$) ou en haut ($A'$) ; même von Mises refuse l'arbre de 40 mm.

## Exercice 2 — Un arbre fléchi dans deux plans

L'arbre intermédiaire d'un réducteur repose sur deux paliers O ($x = 0$) et B ($x = 200$ mm). En C ($x = 60$ mm), une roue reçoit $F_1 = 3\,000$ N suivant $-\vec{y}$ ; en D ($x = 140$ mm), un pignon reçoit $F_2 = 5\,000$ N suivant $+\vec{z}$. L'arbre transmet $M_t = 150$ N·m entre C et D. Acier S235, $s = 3$.

![Arbre intermédiaire de réducteur, vue de face (z vers le lecteur) : paliers O (x = 0) et B (x = 200 mm) ; en C (x = 60 mm), la roue reçoit F1 = 3 000 N vers le bas (suivant −y) ; en D (x = 140 mm), le pignon reçoit F2 = 5 000 N vers le lecteur (suivant +z) ; le couple M_t = 150 N·m passe de C à D](img/fto-ex2-arbre.svg)

1. Calculer $M_{fz}$ et $M_{fy}$ en C et en D.
2. En déduire le moment fléchissant résultant en C et en D ; quelle section est la plus sollicitée ?
3. Calculer le diamètre minimal avec le critère de von Mises, puis choisir un diamètre usuel (de 5 en 5 mm).

**Solution**

1. **Composantes.** En C : $M_{fz} = 126$ N·m, $M_{fy} = 90$ N·m. En D : $M_{fz} = 54$ N·m, $M_{fy} = 210$ N·m.
2. **Résultant.** $M_f \approx 154{,}8$ N·m en C et $216{,}8$ N·m en D. $M_t$ est le même dans les deux : **D est la section la plus sollicitée**.
3. **Diamètre.** $M_i = \sqrt{216{,}8^2 + 0{,}75 \times 150^2} \approx 252{,}8$ N·m, d'où $d \geq 32{,}0$ mm : on choisit $d = 35$ mm.

::: demonstration

**Données.** $\ell = 200$ mm ; $F_1 = 3\,000$ N en $x = 60$ mm suivant $-\vec{y}$ ; $F_2 = 5\,000$ N en $x = 140$ mm suivant $+\vec{z}$ ; $M_t = 150\,000$ N·mm entre C et D ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** Les fonctions $M_{fz}(x)$ et $M_{fy}(x)$, le moment résultant maximal et le diamètre minimal.

**Raisonnement.** Démonstration directe : on traite chaque plan comme une poutre sur deux appuis, on compose les deux moments dans chaque section, puis on applique la condition de von Mises.

:::: calcul Moments dans les deux plans et diamètre
- [3] Plan $(\vec{x}, \vec{y})$ : le PFS en moment en B, puis en O, donne les réactions dues à $F_1$, vers le haut :

  $$Y_O = \frac{F_1 \times 140}{200} = 2\,100 \text{ N} \qquad Y_B = \frac{F_1 \times 60}{200} = 900 \text{ N}$$

- [4] Par la gauche, $M_{fz}(x) = Y_O\,x$ sur $[0\,;\,60]$ ; par la droite, $M_{fz}(x) = Y_B\,(200 - x)$ sur $[60\,;\,200]$. Deux fonctions affines : le maximum est en C.
- [2] $M_{fz}(C) = 2\,100 \times 60 = 126\,000$ N·mm et $M_{fz}(D) = 900 \times 60 = 54\,000$ N·mm.
- [3] Plan $(\vec{x}, \vec{z})$ : de même pour $F_2$, les paliers donnent $1\,500$ N en O et $3\,500$ N en B, opposés à $F_2$.
- [4] $M_{fy}(x)$ vaut $1\,500\,x$ sur $[0\,;\,140]$ et $3\,500\,(200 - x)$ sur $[140\,;\,200]$, maximal en D.
- [2] $M_{fy}(C) = 1\,500 \times 60 = 90\,000$ N·mm et $M_{fy}(D) = 3\,500 \times 60 = 210\,000$ N·mm.
- [3] On compose les deux moments dans chaque section :

  $$M_f(C) = \sqrt{90\,000^2 + 126\,000^2} \approx 154\,842 \text{ N·mm}$$

- [3] Et en D :

  $$M_f(D) = \sqrt{210\,000^2 + 54\,000^2} \approx 216\,832 \text{ N·mm}$$

- [4] Entre deux points de charge, $M_{fy}$ et $M_{fz}$ sont des fonctions affines de $x$ : $M_f(x)^2 = M_{fy}(x)^2 + M_{fz}(x)^2$ est un polynôme du second degré de coefficient de $x^2$ positif (ou nul).
- [4] Sa parabole est tournée vers le haut : sur un intervalle, son maximum est à un bout. Le maximum de $M_f$ est donc en C ou en D : c'est D.
- [3] Moment idéal de von Mises en D, où $M_t = 150\,000$ N·mm :

  $$M_i = \sqrt{216\,832^2 + 0{,}75 \times 150\,000^2} \approx 252\,767 \text{ N·mm}$$

- [4] Condition de résistance, isolée comme dans « Les formules » : $d \geq \sqrt[3]{32\,M_i/(\pi R_{pe})}$.
- [1] Résultat :

  $$d \geq \sqrt[3]{\frac{32 \times 252\,767}{\pi \times 78{,}33}} \approx 32{,}0 \text{ mm}$$

::::

**Conclusion.** La section D est la plus sollicitée, avec $M_f \approx 216{,}8$ N·m et $M_t = 150$ N·m ; von Mises demande $d \geq 32{,}0$ mm ; on choisit $d = 35$ mm.

:::

```python run
import math

SPAN = 200.0             # mm, de O à B
X_C, X_D = 60.0, 140.0   # mm, roue et pignon
F1, F2 = 3000.0, 5000.0  # N
TORQUE = 150_000.0       # N.mm, entre C et D
RPE = 235 / 3            # MPa, S235 avec s = 3
VON_MISES_FACTOR = 0.75  # Mi = √(Mf² + 0,75 Mt²)

reaction_o_y = F1 * (SPAN - X_C) / SPAN  # N, plan (x, y)
reaction_b_y = F1 * X_C / SPAN
reaction_o_z = F2 * (SPAN - X_D) / SPAN  # N, plan (x, z)
reaction_b_z = F2 * X_D / SPAN
mfz_c = reaction_o_y * X_C               # N.mm
mfz_d = reaction_b_y * (SPAN - X_D)
mfy_c = reaction_o_z * X_C
mfy_d = reaction_b_z * (SPAN - X_D)
mf_c = math.hypot(mfy_c, mfz_c)
mf_d = math.hypot(mfy_d, mfz_d)
print(f"C : Mfz = {mfz_c / 1000:.0f}, Mfy = {mfy_c / 1000:.0f} N·m")
print(f"D : Mfz = {mfz_d / 1000:.0f}, Mfy = {mfy_d / 1000:.0f} N·m")
print(f"Mf : C = {mf_c / 1000:.1f} N·m, D = {mf_d / 1000:.1f} N·m")
ideal_moment = math.sqrt(mf_d ** 2 + VON_MISES_FACTOR * TORQUE ** 2)
d_min = (32 * ideal_moment / (math.pi * RPE)) ** (1 / 3)
print(f"Mi = {ideal_moment / 1000:.1f} N·m, d mini = {d_min:.1f} mm")
```

![Arbre intermédiaire, graphes exacts en fonction de x de 0 à 200 mm : M_fz(x) (plan vertical) vaut 126 N·m en C et 54 N·m en D ; M_fy(x) (plan horizontal) vaut 90 N·m en C et 210 N·m en D ; le moment résultant M_f = √(M_fy² + M_fz²) vaut 154,8 N·m en C et 216,8 N·m en D, son maximum](img/fto-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** $M_{fz}(x)$, plan vertical : triangle de sommet 126 N·m en C, sous la roue.
- **Courbe verte.** $M_{fy}(x)$, plan horizontal : triangle de sommet 210 N·m en D, sous le pignon.
- **Courbe rouge.** $M_f(x)$ est toujours au-dessus des deux ; il vaut 154,8 N·m en C et 216,8 N·m en D.
- **Interprétation.** Le maximum de $M_f$ est sous une charge, ici D ; la somme 126 + 210 n'existe dans aucune section.

## Exercice 3 — L'arbre du tambour (exercice pivot : choisir et vérifier le diamètre d'un arbre fléchi et tordu)

On dimensionne l'arbre plein du tambour du treuil : $F = 4\,905$ N, $r = 100$ mm, paliers à $\ell = 300$ mm, tambour au milieu, acier S235, $s = 3$.

![Montage de l'exercice pivot, à l'échelle : arbre plein du tambour du treuil, de diamètre d à choisir, en acier S235, sur deux paliers O et B distants de ℓ = 300 mm ; tambour de rayon r = 100 mm au milieu C ; câble vertical, F = 4 905 N ; le réducteur, à gauche, applique le couple M_t ; le point A, le plus sollicité, est en bas de l'arbre, juste à gauche du tambour](img/fto-montage-ex3.svg)

1. Calculer les moments idéaux de Tresca et de von Mises dans la section la plus sollicitée.
2. En déduire le diamètre minimal avec chaque critère.
3. Choisir un diamètre usuel (de 5 en 5 mm) qui convient aux deux critères, et le vérifier.

**Solution**

1. **Moments idéaux.** $M_f = 367{,}9$ N·m et $M_t = 490{,}5$ N·m juste à gauche de C : $M_i = 613{,}1$ N·m (Tresca), $561{,}9$ N·m (von Mises).
2. **Diamètres minimaux.** $d \geq 43{,}0$ mm (Tresca) ; $d \geq 41{,}8$ mm (von Mises).
3. **Choix.** $d = 45$ mm : au point $A$, $\sigma \approx 41{,}1$ MPa et $\tau \approx 27{,}4$ MPa ; $\sigma_{\text{éq}} \approx 68{,}5$ MPa (Tresca) et $62{,}8$ MPa (von Mises), sous $R_{pe} \approx 78{,}3$ MPa.

::: demonstration

**Données.** $F = 4\,905$ N ; $r = 100$ mm ; $\ell = 300$ mm ; $R_e = 235$ MPa ; $s = 3$.

**On cherche.** Les moments idéaux, les diamètres minimaux et le diamètre choisi.

**Raisonnement.** Démonstration directe : on lit la section la plus sollicitée sur les diagrammes de l'exemple, on calcule $M_i$ par chaque critère, puis on isole $d$ dans la condition de résistance.

:::: calcul Diamètre de l'arbre du tambour
- [3] Section juste à gauche de C, d'après l'exemple travaillé :

  $$M_f = \frac{F\,\ell}{4} = 367\,875 \text{ N·mm} \qquad M_t = F\,r = 490\,500 \text{ N·mm}$$

- [3] Moment idéal de Tresca :

  $$M_i = \sqrt{367\,875^2 + 490\,500^2} = 613\,125 \text{ N·mm}$$

- [4] Contre-calcul : $M_f = 0{,}75\,M_t$, donc $M_i = M_t\sqrt{0{,}75^2 + 1} = 1{,}25\,M_t = 1{,}25 \times 490\,500 = 613\,125$ N·mm.
- [3] Moment idéal de von Mises :

  $$M_i = \sqrt{367\,875^2 + 0{,}75 \times 490\,500^2} \approx 561\,938 \text{ N·mm}$$

- [4] Résistance pratique : $R_{pe} = 235/3 \approx 78{,}33$ MPa ; on garde la valeur non arrondie dans les calculs.
- [4] On isole $d$ dans $32\,M_i/(\pi d^3) \leq R_{pe}$ : on multiplie par $d^3$, on divise par $\pi R_{pe}$, positifs, puis on prend la racine cubique, croissante.
- [2] Tresca, puis von Mises :

  $$d \geq \sqrt[3]{\frac{32 \times 613\,125}{\pi \times 78{,}33}} \approx 43{,}0 \text{ mm} \qquad d \geq \sqrt[3]{\frac{32 \times 561\,938}{\pi \times 78{,}33}} \approx 41{,}8 \text{ mm}$$

- [4] Le diamètre usuel juste au-dessus de 43,0 mm est 45 mm, qui convient aux deux critères.
- [3] Contraintes au point $A$ pour $d = 45$ mm, avec les formules de la flexion et de la torsion :

  $$\sigma = \frac{32 \times 367\,875}{\pi \times 45^3} \approx 41{,}1 \text{ MPa} \qquad \tau = \frac{16 \times 490\,500}{\pi \times 45^3} \approx 27{,}4 \text{ MPa}$$

- [4] Contrôle par la contrainte équivalente de Tresca : $\sqrt{41{,}12^2 + 4 \times 27{,}41^2} \approx 68{,}5$ MPa, la même valeur que par le moment idéal.
- [3] Vérification avec Tresca, puis von Mises :

  $$\sigma_{\text{éq}} = \frac{32 \times 613\,125}{\pi \times 45^3} \approx 68{,}5 \text{ MPa} \qquad \sigma_{\text{éq}} = \frac{32 \times 561\,938}{\pi \times 45^3} \approx 62{,}8 \text{ MPa}$$

- [1] Résultat :

  $$d = 45 \text{ mm} \qquad \sigma_{\text{éq}} \approx 68{,}5 \text{ MPa} \leq R_{pe} \approx 78{,}3 \text{ MPa}$$

::::

**Conclusion.** Il faut au moins 43,0 mm avec Tresca et 41,8 mm avec von Mises ; on choisit $d = 45$ mm. Au point $A$, $\sigma \approx 41{,}1$ MPa et $\tau \approx 27{,}4$ MPa, et la contrainte équivalente vaut 68,5 MPa (Tresca), sous $R_{pe} \approx 78{,}3$ MPa.

:::

```python run
import math

FORCE = 4905.0           # N, poids de la charge
RADIUS = 100.0           # mm, rayon du tambour
SPAN = 300.0             # mm, entre les paliers
RPE = 235 / 3            # MPa, S235 avec s = 3
CHOSEN_DIAMETER = 45     # mm, diamètre usuel retenu
VON_MISES_FACTOR = 0.75  # Mi = √(Mf² + 0,75 Mt²)

bending = FORCE * SPAN / 4               # N.mm, juste à gauche de C
torque = FORCE * RADIUS                  # N.mm
ideal_moments = {
    "Tresca": math.sqrt(bending ** 2 + torque ** 2),
    "von Mises": math.sqrt(bending ** 2 + VON_MISES_FACTOR * torque ** 2),
}
sigma_a = 32 * bending / (math.pi * CHOSEN_DIAMETER ** 3)
tau_a = 16 * torque / (math.pi * CHOSEN_DIAMETER ** 3)
print(f"Point A ({CHOSEN_DIAMETER} mm) : sigma = {sigma_a:.1f} MPa,"
      f" tau = {tau_a:.1f} MPa")
for name, ideal_moment in ideal_moments.items():
    d_min = (32 * ideal_moment / (math.pi * RPE)) ** (1 / 3)
    sigma_eq = 32 * ideal_moment / (math.pi * CHOSEN_DIAMETER ** 3)
    print(f"{name} : Mi = {ideal_moment / 1000:.1f} N·m,"
          f" d mini = {d_min:.1f} mm,")
    print(f"  sigma éq ({CHOSEN_DIAMETER} mm) = {sigma_eq:.1f} MPa")
print(f"Rpe = {RPE:.1f} MPa")
```

![Arbre du tambour, graphes exacts de la contrainte équivalente 32 Mi/(π d³) en fonction du diamètre d de 35 à 60 mm : Tresca (Mi = 613,1 N·m) coupe Rpe = 78,3 MPa en d = 43,0 mm ; von Mises (Mi = 561,9 N·m) la coupe en d = 41,8 mm ; pour d = 45 mm, 68,5 MPa (Tresca) et 62,8 MPa (von Mises)](img/fto-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** Tresca décroît comme $1/d^3$ et passe sous $R_{pe}$ à 43,0 mm.
- **Courbe verte.** Von Mises, plus basse, passe sous $R_{pe}$ dès 41,8 mm.
- **Points orange.** À 45 mm, 68,5 MPa et 62,8 MPa : les deux critères acceptent l'arbre.
- **Interprétation.** Les deux critères ne diffèrent que de 1,2 mm ; le diamètre usuel absorbe l'écart.

**Décision : on retient un arbre plein de 45 mm ($\sigma \approx 41{,}1$ MPa et $\tau \approx 27{,}4$ MPa au point A), vérifié avec le critère de Tresca, le plus prudent ($\sigma_{\text{éq}} \approx 68{,}5$ MPa pour $R_{pe} \approx 78{,}3$ MPa). Si le cahier des charges impose aussi la rigidité de torsion du cours de torsion, c'est elle qui fixe le diamètre (65 mm).**

# Ce qu'il faut retenir

- Un arbre de transmission est fléchi et tordu : on le vérifie dans la section où la combinaison de $M_f$ et $M_t$ est la plus grande.
- Moment fléchissant résultant d'une section circulaire :
  - $\boldsymbol{M_f = \sqrt{M_{fy}^2 + M_{fz}^2}}$
- Contraintes maximales, au même point de la surface :
  - $\boldsymbol{\sigma = 32\,M_f / (\pi d^3)}$
  - $\boldsymbol{\tau = 16\,M_t / (\pi d^3)}$
- Moment idéal, Tresca puis von Mises :
  - $\boldsymbol{M_i = \sqrt{M_f^2 + M_t^2}}$
  - $\boldsymbol{M_i = \sqrt{M_f^2 + 0{,}75\,M_t^2}}$
- Condition de résistance et diamètre minimal :
  - $\boldsymbol{32\,M_i / (\pi d^3) \leq R_{pe}}$
  - $\boldsymbol{d \geq \sqrt[3]{32\,M_i / (\pi R_{pe})}}$
- Ne jamais vérifier $\sigma$ et $\tau$ séparément : seule la contrainte équivalente compte.
- Tresca est plus prudent que von Mises ; les deux coïncident en flexion seule.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Composer deux moments fléchissants | $M_f = \sqrt{M_{fy}^2 + M_{fz}^2}$ | Exercice 2 |
| Trouver la section la plus sollicitée | diagrammes de $M_f(x)$ et $M_t(x)$ | Exemple travaillé |
| Calculer les contraintes en surface | $\sigma = 32\,M_f/(\pi d^3)$, $\tau = 16\,M_t/(\pi d^3)$ | Les formules |
| Combiner σ et τ | $\sigma_{\text{éq}} = \sqrt{\sigma^2 + 4\,\tau^2}$ ou $\sqrt{\sigma^2 + 3\,\tau^2}$ | Les formules |
| Vérifier un arbre | $32\,M_i/(\pi d^3) \leq R_{pe}$ | Exemple travaillé |
| Dimensionner un arbre plein | $d \geq \sqrt[3]{32\,M_i/(\pi R_{pe})}$ | Exercice 3 |
| Dimensionner un arbre creux | $D \geq \sqrt[3]{32\,M_i/(\pi R_{pe}(1 - k^4))}$ | Les formules |

# Ressources et liens

- [YouTube — flexion et torsion combinées d'un arbre, cours de RDM](https://www.youtube.com/results?search_query=flexion+torsion+arbre+moment+id%C3%A9al+rdm)
- [YouTube — dimensionnement d'un arbre de transmission, Tresca et von Mises](https://www.youtube.com/results?search_query=dimensionnement+arbre+flexion+torsion+tresca+von+mises)
- [Bibm@th — racines et puissances](https://web.archive.org/web/20260809003037/https://www.bibmath.net/index.php)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
