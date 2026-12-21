---
id: Timmy-RDM-CMP-FTOR-001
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

- **Données.** Une section où $M_{fy} = 210$ N·m et $M_{fz} = 54$ N·m (exercice 3).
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
| $M_f$ | moment fléchissant résultant, $\sqrt{M_{fy}^2 + M_{fz}^2}$ (N·m) | 216,8 N·m en D, exercice 3 |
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

## Exercice 1 — L'arbre d'une pompe

**Difficulté : 1/5**

**Énoncé.** L'arbre plein d'une pompe, de diamètre $d = 30$ mm, porte dans sa section la plus chargée un moment fléchissant $M_f = 120$ N·m et un moment de torsion $M_t = 150$ N·m. Acier S235 avec $s = 3$, soit $R_{pe} \approx 78{,}3$ MPa.

1. Calculer $\sigma$ et $\tau$ au point le plus sollicité.
2. Calculer le moment idéal de Tresca et la contrainte équivalente. L'arbre résiste-t-il ?
3. Même question avec le critère de von Mises.

**Solution**

1. **Contraintes.** $\sigma = 32\,M_f/(\pi d^3) \approx 45{,}3$ MPa et $\tau = 16\,M_t/(\pi d^3) \approx 28{,}3$ MPa.
2. **Tresca.** $M_i = \sqrt{120^2 + 150^2} \approx 192{,}1$ N·m et $\sigma_{\text{éq}} \approx 72{,}5$ MPa $\leq R_{pe}$ : l'arbre résiste.
3. **Von Mises.** $M_i = \sqrt{120^2 + 0{,}75 \times 150^2} \approx 176{,}8$ N·m et $\sigma_{\text{éq}} \approx 66{,}7$ MPa.

::: demonstration

**Données.** $d = 30$ mm ; $M_f = 120\,000$ N·mm ; $M_t = 150\,000$ N·mm ; $R_{pe} = 235/3 \approx 78{,}33$ MPa.

**On cherche.** $\sigma$, $\tau$, puis $M_i$ et $\sigma_{\text{éq}}$ pour les deux critères.

**Raisonnement.** Démonstration directe : on applique les formules du cours au point le plus sollicité, puis la condition $32\,M_i/(\pi d^3) \leq R_{pe}$.

:::: calcul Arbre de pompe fléchi et tordu
- [3] Contrainte normale de flexion :

  $$\sigma = \frac{32\,M_f}{\pi d^3} = \frac{32 \times 120\,000}{\pi \times 30^3} \approx 45{,}27 \text{ MPa}$$

- [4] Contrainte tangentielle de torsion : $\tau = 16 \times 150\,000/(\pi \times 27\,000) \approx 28{,}29$ MPa.
- [4] Tresca : $M_i = \sqrt{120\,000^2 + 150\,000^2} \approx 192\,094$ N·mm, d'où $\sigma_{\text{éq}} = 32 \times 192\,094/(\pi \times 27\,000) \approx 72{,}47$ MPa.
- [4] Von Mises : $M_i = \sqrt{120\,000^2 + 0{,}75 \times 150\,000^2} \approx 176\,847$ N·mm, d'où $\sigma_{\text{éq}} \approx 66{,}72$ MPa.
- [1] Résultat :

  $$\sigma_{\text{éq}} \approx 72{,}5 \text{ MPa (Tresca)} \qquad \sigma_{\text{éq}} \approx 66{,}7 \text{ MPa (von Mises)}$$

::::

**Conclusion.** $\sigma \approx 45{,}3$ MPa et $\tau \approx 28{,}3$ MPa ; avec Tresca, $\sigma_{\text{éq}} \approx 72{,}5$ MPa, sous $R_{pe} \approx 78{,}3$ MPa : l'arbre résiste. Von Mises donne 66,7 MPa, un peu moins.

:::

```python run
import math

DIAMETER = 30.0          # mm
BENDING = 120_000.0      # N·mm
TORSION = 150_000.0      # N·mm
ALLOWED = 235 / 3        # MPa, S235 avec s = 3
VON_MISES_FACTOR = 0.75


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


factor = 32 / (math.pi * DIAMETER ** 3)
sigma = factor * BENDING
tau = factor * TORSION / 2
tresca = math.hypot(BENDING, TORSION)
von_mises = math.sqrt(BENDING ** 2 + VON_MISES_FACTOR * TORSION ** 2)
print(f"σ = {fr(sigma, 1)} MPa, τ = {fr(tau, 1)} MPa")
print(f"Tresca : Mi = {fr(tresca / 1000, 1)} N·m, σéq = {fr(factor * tresca, 1)} MPa")
print(f"von Mises : Mi = {fr(von_mises / 1000, 1)} N·m, σéq = {fr(factor * von_mises, 1)} MPa")
print(f"Rpe = {fr(ALLOWED, 1)} MPa")
```

![Exercice 1 : graphe en barres exact des contraintes de l'arbre de pompe de 30 mm (M_f = 120 N·m, M_t = 150 N·m) : σ = 45,3 MPa, τ = 28,3 MPa, σéq de Tresca 72,5 MPa, σéq de von Mises 66,7 MPa ; R_pe = 78,3 MPa en tirets](img/fto-pompe.svg)

**Sur le graphe.**

- **Barres bleue et orange.** Prises une à une, $\sigma$ et $\tau$ paraissent loin de $R_{pe}$.
- **Barres violettes.** Combinées par un critère, elles donnent 72,5 MPa (Tresca) et 66,7 MPa (von Mises).
- **Interprétation.** On compare à $R_{pe}$ la contrainte équivalente, jamais $\sigma$ seule : ici, la marge n'est que de 7 %.

## Exercice 2 — Le tour de la section

**Difficulté : 2/5**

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

## Exercice 3 — Un arbre fléchi dans deux plans

**Difficulté : 3/5**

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

## Exercice 4 — La poulie en bout d'arbre moteur

**Difficulté : 3/5**

**Énoncé.** Un moteur entraîne une courroie par une poulie de rayon $r = 80$ mm, montée en porte-à-faux au bout de son arbre, à $a = 60$ mm du roulement. Le brin tendu tire avec $T_1 = 1\,500$ N, le brin mou avec $T_2 = 500$ N ; les deux brins sont parallèles et horizontaux. Acier S235 avec $s = 3$, critère de Tresca.

1. Calculer le moment de torsion transmis et le moment fléchissant dans la section du roulement.
2. Quel diamètre minimal faut-il ? Le bout d'arbre du catalogue fait 28 mm : convient-il ?
3. Avec $d = 28$ mm, jusqu'à quel porte-à-faux $a$ peut-on monter la poulie ?

**Solution**

1. **Moments.** $M_t = (T_1 - T_2)\,r = 80$ N·m ; les deux brins tirent dans le même sens, $F = T_1 + T_2 = 2\,000$ N, d'où $M_f = F\,a = 120$ N·m.
2. **Diamètre.** $M_i = \sqrt{120^2 + 80^2} \approx 144{,}2$ N·m, d'où $d \geq 26{,}6$ mm. Avec 28 mm, $\sigma_{\text{éq}} \approx 66{,}9$ MPa : il convient.
3. **Porte-à-faux.** $M_i$ admissible $\approx 168{,}8$ N·m, d'où $M_f \leq 148{,}7$ N·m et $a \leq 74{,}3$ mm.

::: demonstration

**Données.** $r = 80$ mm ; $a = 60$ mm ; $T_1 = 1\,500$ N ; $T_2 = 500$ N ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** $M_t$, $M_f$ au roulement, $d_{\min}$, puis $a_{\max}$ pour $d = 28$ mm.

**Raisonnement.** Démonstration directe : on réduit les tensions des brins sur l'axe, on calcule le moment idéal de Tresca, puis on isole $d$, et enfin $a$, dans la condition de résistance.

:::: calcul Arbre moteur avec poulie en porte-à-faux
- [3] Ramenées sur l'axe, les deux tensions donnent une force et un couple :

  $$F = T_1 + T_2 = 2\,000 \text{ N} \qquad M_t = (T_1 - T_2)\,r = 1\,000 \times 80 = 80\,000 \text{ N·mm}$$

- [4] Au roulement, à la distance $a$ de la poulie : $M_f = F\,a = 2\,000 \times 60 = 120\,000$ N·mm, et le couple passe jusqu'au moteur.
- [4] Tresca : $M_i = \sqrt{120\,000^2 + 80\,000^2} \approx 144\,222$ N·mm.
- [3] Diamètre minimal :

  $$d \geq \sqrt[3]{\frac{32\,M_i}{\pi R_{pe}}} = \sqrt[3]{\frac{32 \times 144\,222}{\pi \times 78{,}33}} \approx 26{,}6 \text{ mm}$$

- [4] Pour $d = 28$ mm : $\sigma_{\text{éq}} = 32 \times 144\,222/(\pi \times 28^3) \approx 66{,}9$ MPa, sous $R_{pe}$.
- [4] Moment idéal admissible : $R_{pe}\,\pi d^3/32 \approx 168\,819$ N·mm, donc $M_f \leq \sqrt{168\,819^2 - 80\,000^2} \approx 148\,655$ N·mm et $a \leq 148\,655/2\,000 \approx 74{,}3$ mm.
- [1] Résultat :

  $$d_{\min} \approx 26{,}6 \text{ mm} \qquad a_{\max} \approx 74{,}3 \text{ mm pour } d = 28 \text{ mm}$$

::::

**Conclusion.** $M_t = 80$ N·m et $M_f = 120$ N·m au roulement ; il faut $d \geq 26{,}6$ mm, et le bout d'arbre de 28 mm travaille à 66,9 MPa. La poulie peut être montée jusqu'à 74,3 mm du roulement.

:::

```python run
import math

RADIUS = 80.0            # mm, rayon de la poulie
OVERHANG = 60.0          # mm, de la poulie au roulement
TIGHT = 1500.0           # N, brin tendu
SLACK = 500.0            # N, brin mou
SHAFT = 28.0             # mm, bout d'arbre du catalogue
ALLOWED = 235 / 3        # MPa


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


force = TIGHT + SLACK
torsion = (TIGHT - SLACK) * RADIUS
bending = force * OVERHANG
ideal = math.hypot(bending, torsion)
d_min = (32 * ideal / (math.pi * ALLOWED)) ** (1 / 3)
stress = 32 * ideal / (math.pi * SHAFT ** 3)
ideal_max = ALLOWED * math.pi * SHAFT ** 3 / 32
overhang_max = math.sqrt(ideal_max ** 2 - torsion ** 2) / force
print(f"Mt = {fr(torsion / 1000)} N·m, Mf = {fr(bending / 1000)} N·m, Mi = {fr(ideal / 1000, 1)} N·m")
print(f"d min = {fr(d_min, 1)} mm ; avec 28 mm, σéq = {fr(stress, 1)} MPa")
print(f"porte-à-faux maximal : {fr(overhang_max, 1)} mm")
```

![Exercice 4 : graphe exact du diamètre minimal de l'arbre moteur (Tresca, R_pe = 78,3 MPa) en fonction du porte-à-faux a de la poulie, de 0 à 100 mm, avec F = 2 000 N et M_t = 80 N·m ; 21,8 mm à a = 0 (torsion seule), 26,6 mm à a = 60 mm ; le bout d'arbre de 28 mm (tirets) suffit jusqu'à a = 74,3 mm](img/fto-poulie.svg)

**Sur le graphe.**

- **Courbe bleue.** À $a = 0$, la torsion seule demande 21,8 mm ; la flexion fait monter le diamètre dès que la poulie s'éloigne du roulement.
- **Point violet.** À $a = 60$ mm, 26,6 mm.
- **Tirets verts.** Le bout d'arbre de 28 mm convient tant que $a \leq 74{,}3$ mm.
- **Interprétation.** On monte une poulie au plus près de son roulement : chaque millimètre de porte-à-faux ajoute du moment fléchissant.

## Exercice 5 — L'arbre d'un pignon à denture droite

**Difficulté : 4/5**

**Énoncé.** Un arbre plein reçoit $M_t = 200$ N·m d'un accouplement, à gauche du palier $O$, et le transmet à une roue dentée de diamètre primitif $d_p = 100$ mm, montée au milieu $C$ des paliers $O$ et $B$, distants de $\ell = 240$ mm.

Sur la roue, l'engrènement donne une force tangentielle $F_t$, vers le bas (suivant $-\vec{y}$), et une force radiale $F_r = F_t \tan 20°$, horizontale (suivant $\vec{z}$), car l'angle de pression vaut 20°. Acier S235 avec $s = 3$.

1. Calculer $F_t$ et $F_r$.
2. Calculer $M_{fz}$, $M_{fy}$ et le moment résultant $M_f$ juste à gauche de $C$.
3. Calculer le moment idéal et le diamètre minimal avec Tresca, puis avec von Mises.
4. On choisit $d = 35$ mm : vérifier l'arbre avec les deux critères.
5. De combien se tromperait-on sur $M_i$ (Tresca) en oubliant la force radiale ?

**Solution**

1. **Forces.** $F_t = 2\,M_t/d_p = 4\,000$ N et $F_r \approx 1\,455{,}9$ N.
2. **Moments.** $M_{fz} = F_t\,\ell/4 = 240$ N·m, $M_{fy} = F_r\,\ell/4 \approx 87{,}35$ N·m, $M_f \approx 255{,}4$ N·m.
3. **Diamètres.** Tresca : $M_i \approx 324{,}4$ N·m et $d \geq 34{,}8$ mm. Von Mises : $M_i \approx 308{,}6$ N·m et $d \geq 34{,}2$ mm.
4. **Vérification.** Avec 35 mm : $\sigma_{\text{éq}} \approx 77{,}1$ MPa (Tresca) et $73{,}3$ MPa (von Mises), sous $R_{pe} \approx 78{,}3$ MPa.
5. **Force radiale oubliée.** $M_i \approx 312{,}4$ N·m au lieu de 324,4 : 3,7 % de moins, et un diamètre de 34,4 mm.

::: demonstration

**Données.** $M_t = 200\,000$ N·mm ; $d_p = 100$ mm ; $\ell = 240$ mm ; angle de pression 20° ; $R_{pe} \approx 78{,}33$ MPa.

**On cherche.** $F_t$, $F_r$, $M_f$, $M_i$ et $d_{\min}$ pour les deux critères, puis $\sigma_{\text{éq}}$ pour $d = 35$ mm.

**Raisonnement.** Démonstration directe : le couple donne les forces de denture ; chaque force donne un moment fléchissant dans son plan ; on compose les deux moments, puis on applique le moment idéal.

:::: calcul Arbre de pignon fléchi dans deux plans et tordu
- [3] Le couple est transmis par $F_t$ au rayon primitif $d_p/2$ :

  $$F_t = \frac{2\,M_t}{d_p} = \frac{2 \times 200\,000}{100} = 4\,000 \text{ N} \qquad F_r = F_t \tan 20° \approx 1\,455{,}9 \text{ N}$$

- [4] Charge au milieu d'une poutre sur deux appuis : le moment maximal vaut $F\,\ell/4$. Donc $M_{fz} = 4\,000 \times 60 = 240\,000$ N·mm et $M_{fy} = 1\,455{,}9 \times 60 \approx 87\,353$ N·mm.
- [3] Les deux moments sont portés par des axes perpendiculaires :

  $$M_f = \sqrt{M_{fy}^2 + M_{fz}^2} = \sqrt{87\,353^2 + 240\,000^2} \approx 255\,403 \text{ N·mm}$$

- [4] Tresca : $M_i = \sqrt{255\,403^2 + 200\,000^2} \approx 324\,393$ N·mm, d'où $d \geq (32 \times 324\,393/(\pi \times 78{,}33))^{1/3} \approx 34{,}8$ mm.
- [4] Von Mises : $M_i = \sqrt{255\,403^2 + 0{,}75 \times 200\,000^2} \approx 308\,594$ N·mm, d'où $d \geq 34{,}2$ mm.
- [4] Pour $d = 35$ mm : $32 \times 324\,393/(\pi \times 35^3) \approx 77{,}1$ MPa et $32 \times 308\,594/(\pi \times 35^3) \approx 73{,}3$ MPa.
- [4] Sans $F_r$ : $M_i = \sqrt{240\,000^2 + 200\,000^2} \approx 312\,410$ N·mm, soit 3,7 % de moins.
- [1] Résultat :

  $$d_{\min} \approx 34{,}8 \text{ mm (Tresca)} \qquad \sigma_{\text{éq}} \approx 77{,}1 \text{ MPa pour } d = 35 \text{ mm}$$

::::

**Conclusion.** $F_t = 4\,000$ N, $F_r \approx 1\,455{,}9$ N ; $M_f \approx 255{,}4$ N·m et $M_t = 200$ N·m juste à gauche de la roue. Tresca demande 34,8 mm, von Mises 34,2 mm.

L'arbre de 35 mm travaille à 77,1 MPa avec Tresca, sous $R_{pe} \approx 78{,}3$ MPa. Oublier la force radiale sous-estime le moment idéal de 3,7 %.

:::

```python run
import math

TORQUE = 200_000.0       # N·mm
PITCH_DIAMETER = 100.0   # mm
PRESSURE_ANGLE = 20.0    # degrés
SPAN = 240.0             # mm, entre les paliers
SHAFT = 35.0             # mm, diamètre choisi
ALLOWED = 235 / 3        # MPa
VON_MISES_FACTOR = 0.75


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def d_min(ideal):
    return (32 * ideal / (math.pi * ALLOWED)) ** (1 / 3)


tangential = 2 * TORQUE / PITCH_DIAMETER
radial = tangential * math.tan(math.radians(PRESSURE_ANGLE))
m_z = tangential * SPAN / 4
m_y = radial * SPAN / 4
m_f = math.hypot(m_y, m_z)
tresca = math.hypot(m_f, TORQUE)
von_mises = math.sqrt(m_f ** 2 + VON_MISES_FACTOR * TORQUE ** 2)
print(f"Ft = {fr(tangential)} N, Fr = {fr(radial, 1)} N")
print(f"Mfz = {fr(m_z / 1000)} N·m, Mfy = {fr(m_y / 1000, 2)} N·m, Mf = {fr(m_f / 1000, 1)} N·m")
for name, ideal in (("Tresca", tresca), ("von Mises", von_mises)):
    stress = 32 * ideal / (math.pi * SHAFT ** 3)
    print(f"{name} : Mi = {fr(ideal / 1000, 1)} N·m, d min = {fr(d_min(ideal), 1)} mm, "
          f"σéq (35 mm) = {fr(stress, 1)} MPa")
without_radial = math.hypot(m_z, TORQUE)
print(f"sans Fr : Mi = {fr(without_radial / 1000, 1)} N·m, "
      f"{fr(100 * (1 - without_radial / tresca), 1)} % de moins")
```

![Exercice 5 : graphes exacts en fonction de x de 0 à 240 mm pour l'arbre du pignon (paliers O en x = 0 et B en x = 240 mm, roue en C, x = 120 mm) : M_fz (bleu) triangle de sommet 240 N·m, M_fy (orange) triangle de sommet 87,35 N·m, moment résultant M_f (violet) de sommet 255,4 N·m, M_t (vert) 200 N·m de O à C puis 0](img/fto-pignon.svg)

**Sur le graphe.**

- **Triangles bleu et orange.** Chaque force de denture fléchit l'arbre dans son plan ; les deux moments culminent en $C$.
- **Courbe violette.** Le moment résultant, 255,4 N·m en $C$, dépasse le seul $M_{fz}$ de 6 %.
- **Palier vert.** $M_t = 200$ N·m de l'accouplement jusqu'à la roue, puis 0.
- **Interprétation.** La section juste à gauche de $C$ porte $M_f$ et $M_t$ maximaux : c'est elle qui fixe le diamètre.

## Exercice 6 — L'arbre du tambour

**Difficulté : 4/5**

On dimensionne l'arbre plein du tambour du treuil : $F = 4\,905$ N, $r = 100$ mm, paliers à $\ell = 300$ mm, tambour au milieu, acier S235, $s = 3$.

![Exercice 6, montage à l'échelle : arbre plein du tambour du treuil, de diamètre d à choisir, en acier S235, sur deux paliers O et B distants de ℓ = 300 mm ; tambour de rayon r = 100 mm au milieu C ; câble vertical, F = 4 905 N ; le réducteur, à gauche, applique le couple M_t ; le point A, le plus sollicité, est en bas de l'arbre, juste à gauche du tambour](img/fto-montage-ex3.svg)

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

## Exercice 7 — L'arbre du convoyeur (exercice pivot : dimensionner en résistance et en rigidité à partir de la puissance)

**Difficulté : 5/5**

**Énoncé.** Un moteur de 5,5 kW entraîne un convoyeur à travers un réducteur de rendement $\eta = 0{,}9$. L'arbre de sortie tourne à $N = 120$ tr/min.

Il est plein, en acier S235 ($G = 80\,800$ MPa), sur deux paliers $O$ et $B$ distants de $\ell = 400$ mm. Le couple arrive par un accouplement, à gauche de $O$.

Au milieu $C$, un pignon de chaîne de rayon primitif $r = 100$ mm tire la chaîne du convoyeur ; on néglige la tension du brin mou, si bien que le brin tendu tire avec $F = M_t/r$, vers le bas.

Le bureau d'études impose $s = 3$ (critère de Tresca) et un angle de torsion unitaire limité à $\theta_{\lim} = 0{,}25$ °/m.

1. Calculer la puissance reçue par l'arbre, sa vitesse angulaire et le moment de torsion.
2. Calculer $F$, le moment fléchissant maximal et le moment idéal de Tresca.
3. Quel diamètre faut-il en résistance ? en rigidité ? Quel diamètre usuel retenir parmi 45, 50, 55 et 60 mm ?

![Exercice 7 : arbre de sortie du réducteur du convoyeur, à l'échelle, vue de face (y vers le haut) : accouplement à gauche, paliers O et B distants de ℓ = 400 mm, pignon de chaîne de rayon r = 100 mm au milieu C ; la chaîne tire F = 3 939 N vers le bas ; M_t = 393,9 N·m de l'accouplement au pignon ; P = 5,5 kW au moteur, η = 0,9, N = 120 tr/min](img/fto-convoyeur.svg)

**Rappel.** [Puissance, couple et rendement](../../physique/fil-3-energie-puissance/puissance-rendement.md) : la puissance transmise par un arbre vaut $P = C\,\omega$, avec $\omega = 2\pi N/60$ en rad/s ; un bloc de rendement $\eta$ fournit $\eta$ fois la puissance qu'il reçoit.

**Rappel.** [Torsion des arbres circulaires](../fil-1-bases/torsion.md) : l'angle de torsion unitaire vaut $\theta = M_t/(G\,I_0)$, avec $I_0 = \pi d^4/32$ ; la condition de rigidité $\theta \leq \theta_{\lim}$ s'ajoute à la condition de résistance, et la plus exigeante l'emporte.

**Solution**

1. **Puissance et couple.** $P = 0{,}9 \times 5\,500 = 4\,950$ W ; $\omega = 2\pi \times 120/60 \approx 12{,}57$ rad/s ; $M_t = P/\omega \approx 393{,}9$ N·m.
2. **Flexion.** $F = M_t/r \approx 3\,939$ N ; $M_f = F\,\ell/4 \approx 393{,}9$ N·m en $C$, égal à $M_t$ car $\ell/4 = r$ ; Tresca : $M_i = \sqrt{2}\,M_t \approx 557{,}1$ N·m.
3. **Diamètres.** Résistance : $d \geq 41{,}7$ mm. Rigidité : $d \geq 58{,}1$ mm. La rigidité l'emporte : on retient $d = 60$ mm, avec $\sigma_{\text{éq}} \approx 26{,}3$ MPa et $\theta \approx 0{,}220$ °/m.

**Décision : on retient l'arbre plein de 60 mm ; la rigidité en torsion, et non la résistance, fixe le diamètre : un arbre de 45 mm résisterait (62,3 MPa) mais se tordrait de 0,694 °/m, presque trois fois la limite.**

::: demonstration

**Données.** $P_{\text{moteur}} = 5\,500$ W ; $\eta = 0{,}9$ ; $N = 120$ tr/min ; $\ell = 400$ mm ; $r = 100$ mm ; $G = 80\,800$ MPa ; $R_{pe} \approx 78{,}33$ MPa ; $\theta_{\lim} = 0{,}25$ °/m $\approx 4{,}363 \times 10^{-6}$ rad/mm.

**On cherche.** $M_t$, $M_f$, $M_i$, puis les diamètres minimaux en résistance et en rigidité.

**Raisonnement.** Démonstration directe : la puissance et la vitesse donnent le couple ; le couple donne la force de la chaîne et le moment fléchissant ; on écrit les deux conditions, on isole $d$ dans chacune, puis on garde la plus grande valeur.

:::: calcul Arbre de convoyeur en résistance et en rigidité
- [3] La puissance reçue par l'arbre et le couple :

  $$P = \eta\,P_{\text{moteur}} = 4\,950 \text{ W} \qquad M_t = \frac{P}{\omega} = \frac{4\,950}{2\pi \times 120/60} \approx 393{,}9 \text{ N·m}$$

- [4] La chaîne : $F = M_t/r = 393\,908/100 \approx 3\,939$ N ; au milieu de $OB$, $M_f = F\,\ell/4 = 3\,939 \times 100 \approx 393\,908$ N·mm.
- [4] Tresca, avec $M_f = M_t$ : $M_i = \sqrt{M_t^2 + M_t^2} = \sqrt{2}\,M_t \approx 557\,071$ N·mm.
- [3] Résistance :

  $$d \geq \sqrt[3]{\frac{32\,M_i}{\pi R_{pe}}} = \sqrt[3]{\frac{32 \times 557\,071}{\pi \times 78{,}33}} \approx 41{,}7 \text{ mm}$$

- [3] Rigidité : $M_t/(G\,\pi d^4/32) \leq \theta_{\lim}$ ; on multiplie par $d^4 > 0$, on divise par $G\,\pi\,\theta_{\lim}/32 > 0$, puis la racine quatrième, croissante, garde le sens :

  $$d \geq \sqrt[4]{\frac{32\,M_t}{\pi\,G\,\theta_{\lim}}} = \sqrt[4]{\frac{32 \times 393\,908}{\pi \times 80\,800 \times 4{,}363 \times 10^{-6}}} \approx 58{,}1 \text{ mm}$$

- [4] Parmi 45, 50, 55 et 60 mm, seul 60 mm dépasse 58,1 mm : $\sigma_{\text{éq}} = 32 \times 557\,071/(\pi \times 60^3) \approx 26{,}3$ MPa et $\theta \approx 0{,}220$ °/m.
- [1] Résultat :

  $$d_{\text{résistance}} \approx 41{,}7 \text{ mm} \qquad d_{\text{rigidité}} \approx 58{,}1 \text{ mm} \qquad d = 60 \text{ mm}$$

::::

**Conclusion.** L'arbre reçoit 4 950 W et transmet $M_t \approx 393{,}9$ N·m ; la chaîne tire 3 939 N, d'où $M_f \approx 393{,}9$ N·m et $M_i \approx 557{,}1$ N·m.

La résistance demande 41,7 mm, la rigidité 58,1 mm : on retient 60 mm, qui travaille à 26,3 MPa et se tord de 0,220 °/m.

:::

```python run
import math

MOTOR_POWER = 5500.0     # W
EFFICIENCY = 0.9         # rendement du réducteur
SPEED_RPM = 120.0        # tr/min
SPAN = 400.0             # mm, entre les paliers
SPROCKET_RADIUS = 100.0  # mm
SHEAR_MODULUS = 80_800.0  # MPa
ALLOWED = 235 / 3        # MPa, S235 avec s = 3
TWIST_LIMIT_DEG_PER_M = 0.25
CANDIDATES = (45.0, 50.0, 55.0, 60.0)   # mm


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


power = EFFICIENCY * MOTOR_POWER
omega = 2 * math.pi * SPEED_RPM / 60
torque = power / omega * 1000                  # N·mm
force = torque / SPROCKET_RADIUS
bending = force * SPAN / 4
ideal = math.hypot(bending, torque)
twist_limit = math.radians(TWIST_LIMIT_DEG_PER_M) / 1000   # rad/mm
d_strength = (32 * ideal / (math.pi * ALLOWED)) ** (1 / 3)
d_stiffness = (32 * torque / (math.pi * SHEAR_MODULUS * twist_limit)) ** 0.25
print(f"P = {fr(power)} W, ω = {fr(omega, 2)} rad/s, Mt = {fr(torque / 1000, 1)} N·m")
print(f"F = {fr(force)} N, Mf = {fr(bending / 1000, 1)} N·m, Mi = {fr(ideal / 1000, 1)} N·m")
print(f"résistance : d ≥ {fr(d_strength, 1)} mm ; rigidité : d ≥ {fr(d_stiffness, 1)} mm")
for d in CANDIDATES:
    stress = 32 * ideal / (math.pi * d ** 3)
    twist = math.degrees(torque / (SHEAR_MODULUS * math.pi * d ** 4 / 32)) * 1000
    print(f"d = {fr(d)} mm : σéq = {fr(stress, 1)} MPa, θ = {fr(twist, 3)} °/m")
```

![Exercice 7 : graphe exact, en fonction du diamètre d de 40 à 65 mm, des deux taux d'utilisation de l'arbre du convoyeur : résistance σéq / R_pe (bleu) et rigidité θ / θ_lim (rouge) ; la droite 1 en tirets est la limite ; la résistance passe sous 1 en d = 41,7 mm, la rigidité en d = 58,1 mm ; points à d = 60 mm : 0,335 et 0,878](img/fto-convoyeur-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La résistance est assurée dès 41,7 mm ; à 60 mm, l'arbre n'utilise que 34 % de $R_{pe}$.
- **Courbe rouge.** La rigidité, qui varie en $1/d^4$, n'est assurée qu'à partir de 58,1 mm ; à 60 mm, 88 % de $\theta_{\lim}$.
- **Interprétation.** Pour un arbre lent qui transmet un gros couple, on vérifie toujours la rigidité : c'est elle qui fixe le diamètre.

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
| Composer deux moments fléchissants | $M_f = \sqrt{M_{fy}^2 + M_{fz}^2}$ | Exercice 3 |
| Trouver la section la plus sollicitée | diagrammes de $M_f(x)$ et $M_t(x)$ | Exemple travaillé |
| Calculer les contraintes en surface | $\sigma = 32\,M_f/(\pi d^3)$, $\tau = 16\,M_t/(\pi d^3)$ | Les formules |
| Combiner σ et τ | $\sigma_{\text{éq}} = \sqrt{\sigma^2 + 4\,\tau^2}$ ou $\sqrt{\sigma^2 + 3\,\tau^2}$ | Les formules |
| Vérifier un arbre | $32\,M_i/(\pi d^3) \leq R_{pe}$ | Exemple travaillé |
| Dimensionner un arbre plein | $d \geq \sqrt[3]{32\,M_i/(\pi R_{pe})}$ | Exercice 6 |
| Vérifier une section fléchie et tordue | $\sigma$, $\tau$, puis $\sigma_{\text{éq}} = 32\,M_i/(\pi d^3) \leq R_{pe}$ | Exercice 1 |
| Réduire les tensions d'une courroie sur l'arbre | $F = T_1 + T_2$, $M_t = (T_1 - T_2)\,r$ | Exercice 4 |
| Passer des forces de denture aux moments | $F_t = 2\,M_t/d_p$, $F_r = F_t \tan 20°$ | Exercice 5 |
| Dimensionner en résistance et en rigidité | $M_t = P/\omega$, garder le plus grand des deux diamètres | Exercice 7 |
| Dimensionner un arbre creux | $D \geq \sqrt[3]{32\,M_i/(\pi R_{pe}(1 - k^4))}$ | Les formules |

# Ressources et liens

- [YouTube — flexion et torsion combinées d'un arbre, cours de RDM](https://www.youtube.com/results?search_query=flexion+torsion+arbre+moment+id%C3%A9al+rdm)
- [YouTube — dimensionnement d'un arbre de transmission, Tresca et von Mises](https://www.youtube.com/results?search_query=dimensionnement+arbre+flexion+torsion+tresca+von+mises)
- [Bibm@th — racines et puissances](https://web.archive.org/web/20260809003037/https://www.bibmath.net/index.php)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
