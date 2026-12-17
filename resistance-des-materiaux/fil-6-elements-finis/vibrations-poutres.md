---
id: Timmy-RDM-ELF-VPOU-001
titre: Vibrations des poutres, masse équivalente et matrice de masse
niveau: expert
classe: BAC+4
tags: [master, BC05, vibrations, fréquence propre, masse équivalente, quotient de Rayleigh, matrice de masse, valeurs propres, potence]
ordre: 5
resume: Une poutre chargée est un ressort qui porte une masse : écartée de son équilibre, elle oscille à sa fréquence propre. À un degré de liberté, f₀ = (1/2π)√(k/m), avec la raideur k = 3EI/L³ d'une console et une masse équivalente qui compte 33/140 de la masse de la poutre. Par éléments finis, la matrice de masse (consistante ou concentrée) s'ajoute à la matrice de rigidité, et les fréquences sont les valeurs propres de ([K] − ω²[M]){U} = {0}. Application : le bras de la potence chargé de 500 kg vibre à 7,19 Hz.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [éléments finis de poutre](elements-finis-poutres.md), [déformée et flèche](../fil-2-flexion/deformee-fleche.md) (fil 2), [énergie de déformation](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) (fil 4) · outils : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (maths), [dynamique du solide](../../physique/fil-2-mouvement/dynamique-solide.md) (physique) · **Sert à** : [au-delà du linéaire](au-dela-lineaire.md), calcul dynamique des structures en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : vibrations libres des poutres, système à un degré de liberté, masse équivalente, quotient de Rayleigh, matrice de masse, problème aux valeurs propres) ; repère : unité MEC125 « Vibrations des structures » du diplôme d'ingénieur du Cnam, spécialité mécanique

# Ce que la notion représente

## Le bras de la potence est un ressort qui porte une masse

Dans le cours sur la [déformée et la flèche](../fil-2-flexion/deformee-fleche.md), le bras de la potence, une console en IPE 180 de 2 m, descend de 4,73 mm sous la charge de 500 kg. Ce calcul est **statique** : la charge est posée doucement et ne bouge plus.

Donnez maintenant un coup de maillet sur le bras chargé. Il ne revient pas tout de suite au repos : il **oscille** autour de sa position d'équilibre, plusieurs fois par seconde, puis s'arrête lentement. Le bras se comporte comme un ressort, et la charge comme la masse accrochée au ressort.

![1. Le bras de la potence à l'échelle : console en IPE 180 de 2 m, encastrée en A en haut du poteau, charge de 500 kg pendue au palan en B, masse linéique 18,8 kg/m. 2. Le modèle à un degré de liberté : un ressort de raideur k = 1 037 N/mm porte la masse équivalente de 508,9 kg ; v est le déplacement vertical de B, positif vers le haut, mesuré depuis le bras sans charge](img/vib-modele.svg)

**Sur le schéma.**

- **Panneau 1.** Le bras réel : une poutre qui a une masse, 18,8 kg par mètre, et une charge de 500 kg au bout.
- **Panneau 2.** Le modèle : toute la souplesse du bras dans un ressort, toute la masse qui bouge dans un bloc.
- **Interprétation.** Un seul nombre, le déplacement $v$ du bout $B$, décrit le mouvement : c'est un modèle à **un degré de liberté**.

Le nombre d'oscillations par seconde s'appelle la **fréquence propre** $f_0$, en hertz (Hz). Elle ne dépend que de la structure : sa raideur et sa masse. Ce cours la calcule pour le bras de la potence.

::: facile
On tape sur le bras chargé.
Il monte et descend tout seul, puis s'arrête.
Le bras est un ressort, la charge est une masse.
Le nombre d'allers-retours par seconde est la fréquence propre.
Elle ne dépend que du bras et de la charge.
:::

## Plusieurs degrés de liberté : les modes propres

Une poutre a une infinité de points qui peuvent bouger : elle a une infinité de fréquences propres. À chacune correspond une forme de vibration, le **mode propre** : le premier mode plie la console d'un seul côté, le deuxième la plie en S, et ainsi de suite.

La méthode des éléments finis remplace la poutre par quelques nœuds. Au [cours précédent](elements-finis-poutres.md), on a écrit sa **matrice de rigidité** $[K]$. On lui ajoute ici une **matrice de masse** $[M]$, qui dit comment la masse de chaque élément se répartit sur les degrés de liberté. Les fréquences propres sont alors les solutions d'un **problème aux valeurs propres**.

```mermaid
flowchart TB
    A["Flèche statique<br/>k = 3EI/L³"] --> C["Un degré de liberté<br/>f₀ = √(k/m) / 2π"]
    B["Masse du bras<br/>33/140 au bout"] --> C
    C --> D["Quotient<br/>de Rayleigh"]
    E["Matrice [K]<br/>élément de poutre"] --> F["Matrice [M]<br/>consistante ou concentrée"]
    F --> G["det([K] − ω²[M]) = 0"]
    D --> H["Comparer à la<br/>solution analytique"]
    G --> H
```

> **À retenir** : une structure élastique qui porte une masse a des **fréquences propres** ; la première se calcule avec une raideur, une masse équivalente et $\omega_0 = \sqrt{k/m}$, puis se vérifie par éléments finis avec $\det([K] - \omega^2 [M]) = 0$.

::: facile
Une poutre a beaucoup de façons de vibrer.
Chaque façon a sa fréquence : ce sont les modes propres.
Le premier mode est le plus lent, souvent le plus gênant.
Les éléments finis ajoutent une matrice de masse à la matrice de rigidité.
On cherche les fréquences avec un déterminant nul.
:::

# Les formules

## L'oscillateur à un degré de liberté

On isole la masse $m$, accrochée à un ressort de raideur $k$. Son déplacement vertical $u(t)$ est compté depuis la position d'équilibre, positif vers le haut. Le poids et la tension d'équilibre du ressort s'annulent : il ne reste que le rappel $-k\,u$. Le principe fondamental de la dynamique, vu en [dynamique du solide](../../physique/fil-2-mouvement/dynamique-solide.md), donne, sans amortissement :

$$m\,u''(t) + k\,u(t) = 0$$

C'est une équation différentielle du second ordre, traitée dans le cours de maths sur les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), ici avec un amortissement nul.

:::: calcul Solution de m u'' + k u = 0
- [3] On divise par $m > 0$ et on pose $\omega_0 = \sqrt{k/m}$, réel car $k > 0$ et $m > 0$ :

  $$u''(t) + \omega_0^2\,u(t) = 0$$

- [4] L'équation caractéristique est $r^2 + \omega_0^2 = 0$ ; son discriminant $-4\omega_0^2$ est négatif, donc ses racines sont complexes conjuguées, $r = \pm i\,\omega_0$.
- [3] Pour des racines $\alpha \pm i\beta$ avec $\alpha = 0$ et $\beta = \omega_0$, les solutions réelles sont :

  $$u(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t)$$

- [4] Conditions initiales : $u(0) = A$ donne $A = u_0$ ; la dérivée $u'(t) = -A\,\omega_0 \sin(\omega_0 t) + B\,\omega_0 \cos(\omega_0 t)$ donne $u'(0) = B\,\omega_0$, donc $B = u'_0/\omega_0$.
- [4] La fonction $t \mapsto \cos(\omega_0 t)$ reprend la même valeur quand $\omega_0 t$ augmente de $2\pi$ : la période est $T = 2\pi/\omega_0$.
- [1] Résultat, la pulsation propre, la fréquence propre et la période :

  $$\omega_0 = \sqrt{\frac{k}{m}} \qquad f_0 = \frac{\omega_0}{2\pi} \qquad T = \frac{1}{f_0}$$

::::

**Ce que cela représente.**

- **Données.** Une raideur $k$ en N/m et une masse $m$ en kg : unités du système international, pour que $\omega_0$ sorte en rad/s.
- **Méthode.** La pulsation est la racine du rapport raideur sur masse : $\omega_0 = \sqrt{k/m}$, puis $f_0 = \omega_0/(2\pi)$.
- **Résultat.** Le mouvement libre est une sinusoïde $u(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t)$, de période $T = 2\pi/\omega_0$.
- **Interprétation.** Plus raide, la structure vibre plus vite ; plus lourde, plus lentement. Doubler la masse divise $f_0$ par $\sqrt{2} \approx 1{,}41$.

## La raideur du bras et la flèche statique

La **raideur** du bras en $B$ est la force qu'il faut au bout pour le faire descendre d'une unité. Le cours sur la [déformée](../fil-2-flexion/deformee-fleche.md) donne la flèche d'une console chargée au bout, notée ici $\delta$ car la lettre $f$ désigne la fréquence, $\delta = F L^3/(3EI)$ ; on en tire :

$$k = \frac{F}{\delta} = \frac{3\,E\,I}{L^3}$$

Si l'on néglige la masse de la poutre devant la charge $M_0$, on a $m = M_0$ et $k = M_0\,g/\delta_{\text{st}}$, où $\delta_{\text{st}}$ est la flèche statique sous le poids de la charge. La fréquence se lit alors sur la seule flèche :

$$f_0 = \frac{1}{2\pi}\sqrt{\frac{g}{\delta_{\text{st}}}}$$

**Ce que cela représente.**

- **Données.** IPE 180 : $I = 1\,317$ cm⁴, soit $1{,}317 \cdot 10^{-5}$ m⁴ (catalogue STAD) ; $E = 210$ GPa ; $L = 2$ m ; $\delta_{\text{st}} = 4{,}73$ mm.
- **Méthode.** $k = 3 \times 2{,}766 \cdot 10^{6}/2^3$, avec $E\,I = 2{,}766 \cdot 10^{6}$ N·m² ; puis $f_0 = \sqrt{9{,}81/0{,}00473}/(2\pi)$.
- **Résultat.** $k \approx 1{,}037 \cdot 10^{6}$ N/m, soit 1 037 N/mm, et $f_0 \approx 7{,}25$ Hz sans la masse du bras.
- **Interprétation.** Contrôle : $F/k = 4\,905/1\,037 \approx 4{,}73$ mm, la flèche du fil 2. Une flèche statique plus grande donne une fréquence plus basse.

## La masse équivalente : 33/140 de la poutre

La poutre a une masse, mais tous ses points ne bougent pas autant : près de l'encastrement, presque rien ; au bout, autant que la charge. On suppose qu'elle vibre avec la forme de sa **déformée statique** sous une force au bout. Avec l'abscisse réduite $\xi = x/L$ et le déplacement $v_B(t)$ du bout, cette forme s'écrit :

$$v(x, t) = \varphi(\xi)\,v_B(t) \qquad \varphi(\xi) = \frac{\xi^2\,(3 - \xi)}{2}$$

La **masse équivalente** est la masse placée au bout qui aurait la même énergie cinétique que la poutre, notée $\mu$ sa masse linéique (kg/m).

Attention aux lettres : dans ce cours, $\mu$ est une masse linéique et $\lambda$ une valeur propre, et non les coefficients de Lamé du cours d'[élasticité](elasticite-3d.md).

:::: calcul Masse équivalente d'une console
- [3] Énergie cinétique d'une tranche $dx$ de masse $\mu\,dx$ et de vitesse $\partial v/\partial t = \varphi(\xi)\,v_B'(t)$, sommée sur la poutre :

  $$E_c = \frac{1}{2}\int_0^L \mu\,\varphi(x/L)^2\,v_B'(t)^2\,dx$$

- [4] On change de variable, $x = L\,\xi$ et $dx = L\,d\xi$ ; $\xi$ va de 0 à 1 ; $v_B'(t)$ ne dépend pas de $x$ et sort de l'intégrale.
- [3] On compare à l'énergie d'une masse au bout, $m_p\,v_B'^2/2$ : la part de la poutre est $m_p = \mu L \int_0^1 \varphi(\xi)^2\,d\xi$.
- [4] On développe le carré : $\varphi^2 = \xi^4 (3 - \xi)^2/4 = (9\xi^4 - 6\xi^5 + \xi^6)/4$.
- [4] Primitive terme à terme, la primitive de $\xi^n$ étant $\xi^{n+1}/(n+1)$ :

  $$\int_0^1 \varphi^2\,d\xi = \frac{1}{4}\left(\frac{9}{5} - \frac{6}{6} + \frac{1}{7}\right)$$

- [4] Au dénominateur commun 35 : $63/35 - 35/35 + 5/35 = 33/35$, puis $33/35 \times 1/4 = 33/140$.
- [1] Résultat, avec la charge $M_0$ au bout :

  $$m_{\text{eq}} = M_0 + \frac{33}{140}\,\mu L$$

::::

![Graphe exact sur la console, abscisse réduite ξ = x/L de 0 à 1 : forme statique φ(ξ) = ξ²(3 − ξ)/2 (bleu), qui vaut 1 au bout, et son carré φ² (orange) ; l'aire grisée sous φ² vaut 33/140 ≈ 0,236 ; φ(0,5) = 0,3125](img/vib-forme-masse.svg)

**Ce que cela représente.**

- **Données.** Bras en IPE 180, $\mu = 18{,}8$ kg/m (catalogue STAD), $L = 2$ m, donc $\mu L = 37{,}6$ kg ; charge $M_0 = 500$ kg.
- **Méthode.** $m_{\text{eq}} = 500 + 33/140 \times 37{,}6 = 500 + 8{,}86$.
- **Résultat.** $m_{\text{eq}} \approx 508{,}9$ kg : la poutre compte pour 8,86 kg, moins du quart de sa masse.
- **Interprétation.** Sur le graphe, la moitié intérieure de la poutre bouge peu, $\varphi(0{,}5) = 0{,}3125$, et son carré encore moins : elle pèse presque rien dans l'énergie cinétique.

## Le quotient de Rayleigh

Lord Rayleigh a généralisé cette idée. Pour toute forme $\varphi(x)$ qui respecte l'encastrement, on calcule le **quotient de Rayleigh**, rapport de l'énergie de déformation à l'énergie cinétique, au facteur $\omega^2$ près :

$$R(\varphi) = \frac{\displaystyle\int_0^L E I\,\varphi''(x)^2\,dx}{\displaystyle\int_0^L \mu\,\varphi(x)^2\,dx + M_0\,\varphi(L)^2}$$

On admet ici le principe de Rayleigh, démontré en cours de vibrations des systèmes continus : le vrai premier mode rend $R$ minimal parmi toutes les formes admissibles, donc $\omega_1^2 \leq R(\varphi)$, avec égalité pour ce mode. Ainsi, Rayleigh donne toujours une fréquence **par excès**, et une bonne forme donne une valeur très proche.

Le numérateur est deux fois l'énergie de déformation de [flexion](../fil-4-stabilite-energie/energie-castigliano-menabrea.md), $\int M_{fz}^2/(EI)\,dx$ avec $M_{fz} = EI\,\varphi''$.

:::: calcul Raideur de Rayleigh pour la forme statique
- [3] On écrit $\varphi$ en fonction de $x$ : $\varphi(x) = \xi^2(3 - \xi)/2$ avec $\xi = x/L$, et l'on dérive deux fois par la règle de la composée, $d\xi/dx = 1/L$.
- [4] $d\varphi/d\xi = (6\xi - 3\xi^2)/2$, puis $d^2\varphi/d\xi^2 = (6 - 6\xi)/2 = 3(1 - \xi)$.
- [3] Chaque dérivation par $x$ ajoute un facteur $1/L$ :

  $$\varphi''(x) = \frac{3\,(1 - \xi)}{L^2}$$

- [4] Au numérateur, $dx = L\,d\xi$ et $\int_0^1 9(1 - \xi)^2\,d\xi = 9 \times 1/3 = 3$, la primitive de $(1 - \xi)^2$ étant $-(1 - \xi)^3/3$.
- [3] Le numérateur vaut donc $E I \times 3/L^4 \times L = 3EI/L^3$ ; le dénominateur vaut $M_0 + 33\,\mu L/140$, car $\varphi(L) = 1$.
- [1] Résultat, le modèle à un degré de liberté :

  $$R(\varphi) = \frac{3\,E\,I/L^3}{M_0 + \frac{33}{140}\,\mu L} = \frac{k}{m_{\text{eq}}}$$

::::

**Ce que cela représente.**

- **Données.** La forme statique $\varphi(\xi) = \xi^2(3 - \xi)/2$ du bras, et la charge $M_0$ au bout.
- **Méthode.** Le quotient se calcule terme à terme : $R(\varphi) = k/m_{\text{eq}}$.
- **Résultat.** Le modèle à un degré de liberté est exactement le quotient de Rayleigh de la forme statique : $\omega_0^2 = 3EI/(L^3\,m_{\text{eq}})$.
- **Interprétation.** La fréquence de ce modèle est un majorant de la vraie première fréquence ; l'exercice 2 mesure l'écart.

## La matrice de masse d'un élément de poutre

L'élément de poutre d'Euler-Bernoulli du [cours précédent](elements-finis-poutres.md) a quatre degrés de liberté, $\{U_e\} = \{v_1, \theta_1, v_2, \theta_2\}$, avec $\theta = dv/dx$. Le déplacement s'interpole par les fonctions de forme d'Hermite $[N]$. On écrit l'énergie cinétique avec **les mêmes** fonctions de forme que la rigidité : c'est la **matrice de masse consistante** (ou cohérente) :

$$[M_e] = \int_0^{\ell} \mu\,[N]^{T}[N]\,dx = \frac{\mu\,\ell}{420}\begin{bmatrix} 156 & 22\ell & 54 & -13\ell \\ 22\ell & 4\ell^2 & 13\ell & -3\ell^2 \\ 54 & 13\ell & 156 & -22\ell \\ -13\ell & -3\ell^2 & -22\ell & 4\ell^2 \end{bmatrix}$$

La **matrice de masse concentrée** (en anglais *lumped*), plus simple, pose la moitié de la masse sur chaque nœud et rien sur les rotations :

$$[M_e]_{\text{conc}} = \frac{\mu\,\ell}{2}\,\text{diag}(1, 0, 1, 0)$$

![Élément de poutre d'Euler-Bernoulli de longueur ℓ entre les nœuds 1 et 2 : déplacements v₁, v₂ (sens positif vers le haut) et rotations θ₁, θ₂ (sens positif trigonométrique, θ = dv/dx). En bas à gauche, masse concentrée μℓ/2 sur chaque nœud ; à droite, masse consistante, μ répartie sur ℓ](img/vib-element.svg)

:::: calcul Terme v₂-v₂ de la matrice consistante
- [3] Le déplacement $v_2$ est porté par la fonction de forme $N_3(\xi) = 3\xi^2 - 2\xi^3$, avec $\xi = x/\ell$ ; le terme correspondant de $[M_e]$ est $\int_0^{\ell} \mu\,N_3^2\,dx$.
- [4] On développe : $N_3^2 = 9\xi^4 - 12\xi^5 + 4\xi^6$, puis $dx = \ell\,d\xi$.
- [4] Primitives terme à terme sur $[0\,;\,1]$ : $9/5 - 12/6 + 4/7 = (63 - 70 + 20)/35 = 13/35$.
- [1] Résultat, qui est bien $156/420$ :

  $$M_{33} = \frac{13}{35}\,\mu\,\ell = \frac{156}{420}\,\mu\,\ell$$

::::

**Ce que cela représente.**

- **Données.** Le bras entier en un élément : $\ell = L = 2$ m, $\mu\,\ell = 37{,}6$ kg.
- **Méthode.** Terme $v_2$-$v_2$ consistant : $M_{33} = 156/420 \times 37{,}6$ ; concentré : $\mu\ell/2 = 37{,}6/2$.
- **Résultat.** $M_{33} \approx 13{,}97$ kg en consistant, 18,8 kg en concentré.
- **Interprétation.** La matrice consistante couple $v_2$ et $\theta_2$ (terme $-22\ell$) : elle sait que la poutre tourne en bougeant. La concentrée l'ignore, mais elle est diagonale, donc moins chère à calculer.

## Le problème aux valeurs propres

On assemble $[K]$ et $[M]$ comme au cours précédent, on supprime les degrés de liberté bloqués, et l'on ajoute les masses ponctuelles sur leur degré de liberté. Sans force extérieure ni amortissement, le principe fondamental de la dynamique s'écrit :

$$[M]\{\ddot{U}\} + [K]\{U\} = \{0\}$$

On cherche un mouvement où tous les nœuds vibrent ensemble, $\{U(t)\} = \{\Phi\}\cos(\omega t)$. Alors $\{\ddot U\} = -\omega^2 \{U\}$, et il reste un système homogène, qui n'a de solution non nulle que si sa matrice n'est pas inversible :

$$\left([K] - \omega^2 [M]\right)\{\Phi\} = \{0\} \qquad \det\left([K] - \omega^2 [M]\right) = 0$$

**Ce que cela représente.**

- **Données.** Les matrices réduites $[K]$ et $[M]$, de taille $n$, symétriques ; $[K]$ est inversible une fois les appuis imposés.
- **Méthode.** Le déterminant est un polynôme de degré $n$ en $\lambda = \omega^2$ : avec $n = 2$, une équation du second degré $a\lambda^2 + b\lambda + c = 0$.
- **Résultat.** $n$ valeurs propres $\lambda_i = \omega_i^2$ et, pour chacune, un **vecteur propre** $\{\Phi_i\}$, la forme du mode.
- **Interprétation.** Un modèle à $n$ degrés de liberté donne $n$ fréquences ; seules les premières sont précises.

## La solution analytique de la console avec une masse au bout

Pour comparer, on résout la poutre continue. Une tranche vibre selon $EI\,\partial^4 v/\partial x^4 + \mu\,\partial^2 v/\partial t^2 = 0$. Avec $v = X(x)\cos(\omega t)$, il vient $X'''' = \beta^4 X$, où l'on pose :

$$\beta^4 = \frac{\mu\,\omega^2}{E\,I}$$

Au bout, la masse $M_0$ ne porte pas de moment, $X''(L) = 0$, et l'effort tranchant l'accélère : $E I\,X'''(L) = -M_0\,\omega^2 X(L)$.

:::: calcul Équation aux fréquences de la console avec masse en bout
- [3] Les solutions de $X'''' = \beta^4 X$ combinent $\cos$, $\sin$, $\cosh$ et $\sinh$ de $\beta x$. L'encastrement $X(0) = X'(0) = 0$ ne laisse que :

  $$X(x) = A\,(\cosh \beta x - \cos \beta x) + B\,(\sinh \beta x - \sin \beta x)$$

- [4] On dérive : $(\cosh)' = \beta\sinh$, $(\sinh)' = \beta\cosh$, $(\cos)' = -\beta\sin$, $(\sin)' = \beta\cos$. Avec $c = \cos\beta L$, $s = \sin\beta L$, $C = \cosh\beta L$, $S = \sinh\beta L$ :

  $$X''(L) = \beta^2 \left[A\,(C + c) + B\,(S + s)\right]$$

- [4] De même, $X'''(L) = \beta^3 [A\,(S - s) + B\,(C + c)]$ ; on remplace $\omega^2 = EI\beta^4/\mu$ et l'on pose $r = M_0/(\mu L)$ dans la condition sur l'effort tranchant.
- [3] Les deux conditions au bout forment un système homogène en $(A\,;\,B)$ :

  $$A\,(C + c) + B\,(S + s) = 0$$

- [3] Et la seconde condition, divisée par $E I \beta^3$ :

  $$A\left[S - s + r\beta L\,(C - c)\right] + B\left[C + c + r\beta L\,(S - s)\right] = 0$$

- [4] Solution non nulle si le déterminant est nul. On utilise $C^2 - S^2 = 1$ et $c^2 + s^2 = 1$ : $(C + c)^2 - (S + s)(S - s) = 2 + 2Cc$, et le terme en $r\beta L$ se réduit à $2r\beta L\,(cS - sC)$.
- [1] Résultat, après division par 2 :

  $$1 + \cos\beta L\,\cosh\beta L + r\,\beta L\left(\cos\beta L\,\sinh\beta L - \sin\beta L\,\cosh\beta L\right) = 0$$

::::

**Ce que cela représente.**

- **Données.** Le rapport de masses $r = M_0/(\mu L)$ ; pour le bras chargé, $r = 500/37{,}6 \approx 13{,}3$.
- **Méthode.** On cherche la plus petite racine $\beta_1 L$ (par dichotomie), puis $\omega_1 = (\beta_1 L)^2 \sqrt{EI/(\mu L^4)}$.
- **Résultat.** Sans masse, $r = 0$ : $1 + \cos\beta L\cosh\beta L = 0$ et $\beta_1 L = 1{,}8751$, valeur classique de la console (B. Bergeot). Avec la charge : $\beta_1 L \approx 0{,}6862$.
- **Interprétation.** C'est la référence exacte, dans les hypothèses d'Euler-Bernoulli, à laquelle on compare les modèles approchés.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $k$ | raideur au bout, $3EI/L^3$ (N/m) | $1{,}037 \cdot 10^{6}$ N/m, soit 1 037 N/mm, bras IPE 180 |
| $\mu$ | masse linéique de la poutre (kg/m) | 18,8 kg/m, IPE 180 |
| $M_0$ | masse ponctuelle au bout (kg) | 500 kg, charge du palan |
| $m_{\text{eq}}$ | masse équivalente, $M_0 + \frac{33}{140}\mu L$ (kg) | 508,9 kg |
| $\omega_0$, $f_0$, $T$ | pulsation (rad/s), fréquence (Hz), période (s) | 45,15 rad/s ; 7,19 Hz ; 0,139 s |
| $\delta_{\text{st}}$ | flèche statique sous le poids de la charge | 4,73 mm |
| $R(\varphi)$ | quotient de Rayleigh d'une forme $\varphi$ | $k/m_{\text{eq}} \approx 2\,038$ rad²/s² |
| $[M]$, $[K]$ | matrices de masse et de rigidité | 2 × 2 pour le bras en un élément |
| $\lambda = \omega^2$, $\{\Phi\}$ | valeur propre, vecteur propre (mode) | $\lambda_1 \approx 2\,038$ rad²/s² |
| $\beta L$ | racine de l'équation aux fréquences | 1,8751 (bras seul), 0,6862 (bras chargé) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Déformée et flèche<br/>k = 3EI/L³"] --> V["Vibrations<br/>des poutres"]
    B["Énergie de<br/>déformation"] --> V
    C["Éléments finis<br/>de poutre : [K]"] --> V
    D["Équations<br/>différentielles"] --> V
    E["Dynamique<br/>du solide : PFD"] --> V
    V --> F["Au-delà<br/>du linéaire"]
    V --> G["Calcul dynamique<br/>en bureau d'études"]
```

Ce cours s'appuie sur cinq acquis :

- la [déformée et la flèche](../fil-2-flexion/deformee-fleche.md) donnent la flèche 4,73 mm du bras, donc sa raideur $k = 3EI/L^3$ ;
- l'[énergie de déformation](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) donne le numérateur du quotient de Rayleigh ;
- les [éléments finis de poutre](elements-finis-poutres.md) donnent les fonctions de forme d'Hermite et la matrice $[K]$ de l'élément ;
- le cours de maths sur les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) résout $m\,u'' + k\,u = 0$ ;
- la [dynamique du solide](../../physique/fil-2-mouvement/dynamique-solide.md) donne le principe fondamental de la dynamique.

Ce cours sert ensuite au cours [au-delà du linéaire](au-dela-lineaire.md) :

- l'arrêt brusque du palan (exercice 3) augmente la contrainte de 62 % : c'est le genre de surcharge qui peut faire sortir du domaine élastique ;
- la méthode de Newton-Raphson y résout, comme ici l'itération inverse, un problème matriciel pas à pas.

# Exemple travaillé

**Le bras de la potence (IPE 180, $L = 2$ m) porte la charge de 500 kg au bout. On le frappe : à quelle fréquence vibre-t-il ? On le modélise à un degré de liberté.**

**Étape 1, les hypothèses.** Petits déplacements, acier élastique linéaire, poutre d'Euler-Bernoulli. Le poteau est supposé rigide : le bras est encastré en $A$. La charge suit le bout $B$ verticalement (chaîne tendue et inextensible). Pas d'amortissement. Unités : N, m, kg.

**Étape 2, la raideur.** La rigidité de flexion de l'IPE 180 vaut $E I = 210 \cdot 10^{9} \times 1{,}317 \cdot 10^{-5} = 2{,}766 \cdot 10^{6}$ N·m². La raideur au bout s'écrit d'abord en symboles :

$$k = \frac{3\,E\,I}{L^3}$$

Application numérique :

$$k = \frac{3 \times 2{,}766 \cdot 10^{6}}{2^3} \approx 1{,}037 \cdot 10^{6} \text{ N/m}$$

**Étape 3, la masse équivalente.** Le catalogue STAD donne pour l'IPE 180 une masse linéique de 18,8 kg/m, d'où $\mu L = 37{,}6$ kg :

$$m_{\text{eq}} = M_0 + \frac{33}{140}\,\mu L = 500 + \frac{33}{140} \times 37{,}6 \approx 508{,}9 \text{ kg}$$

**Étape 4, la pulsation, la fréquence et la période.** On applique la formule de l'oscillateur :

$$\omega_0 = \sqrt{\frac{k}{m_{\text{eq}}}} = \sqrt{\frac{1{,}037 \cdot 10^{6}}{508{,}9}} \approx 45{,}15 \text{ rad/s}$$

On divise par $2\pi$ pour la fréquence :

$$f_0 = \frac{\omega_0}{2\pi} = \frac{45{,}15}{2\pi} \approx 7{,}19 \text{ Hz}$$

La période est l'inverse : $T = 1/f_0 \approx 0{,}139$ s.

**Étape 5, le contrôle par la flèche statique.** Sans la masse du bras, $f_0 = \sqrt{g/\delta_{\text{st}}}/(2\pi)$ :

$$f_0 = \frac{1}{2\pi}\sqrt{\frac{9{,}81}{4{,}73 \cdot 10^{-3}}} \approx 7{,}25 \text{ Hz}$$

L'écart est de 0,9 % : la masse du bras compte peu devant la charge.

**Étape 6, le mouvement.** On tire le bout 1 mm sous l'équilibre, puis on lâche. Avec $u(0) = -1$ mm et $u'(0) = 0$, le déplacement depuis le bras sans charge est $v(t) = -4{,}73 - \cos(\omega_0 t)$ en mm.

![Exemple travaillé, graphe exact du déplacement du bout B en vibration libre sans amortissement : v(t) = −4,73 − 1 cos(ω₀t) en mm, ω₀ = 45,15 rad/s ; équilibre −4,73 mm en tirets ; oscillation entre −5,73 et −3,73 mm ; période T = 0,139 s, fréquence f₀ = 7,19 Hz](img/vib-graphe-ex.svg)

**Sur le graphe.**

- **Tirets gris.** La position d'équilibre sous la charge, $-4{,}73$ mm : la flèche statique du fil 2.
- **Courbe bleue.** Le bout part de $-5{,}73$ mm, remonte à $-3{,}73$ mm en une demi-période, et recommence.
- **Flèche violette.** Une période, $T = 0{,}139$ s, entre deux sommets : un peu plus de 7 oscillations par seconde.
- **Interprétation.** Sans amortissement, l'oscillation ne s'arrête pas ; en réalité, les frottements dans les assemblages l'éteignent en quelques secondes.

# Pièges classiques

> **Piège classique** : mélanger les unités. Avec $k = 1\,037$ N/mm et $m$ en kg, on trouve $\omega_0 = \sqrt{1\,037/508{,}9} \approx 1{,}43$ rad/s, 32 fois trop peu. La formule $\omega_0 = \sqrt{k/m}$ demande $k$ en N/m et $m$ en kg : 1 037 N/mm $= 1{,}037 \cdot 10^{6}$ N/m.

> **Piège n°2** : mettre la moitié de la masse de la poutre au bout. Pour le bras seul, cela donne 37,38 Hz au lieu de 53,66 Hz, soit 30 % d'erreur. La part qui compte au bout d'une console est 33/140, moins d'un quart, car le pied de la poutre bouge très peu.

> **Piège n°3** : faire confiance à toutes les fréquences d'un maillage grossier. Avec un seul élément, la première fréquence du bras chargé est juste à 0,001 % près, mais la deuxième vaut 314,5 Hz contre 236,4 Hz pour la solution exacte : 33 % de trop. Un modèle à $n$ degrés de liberté ne donne bien que ses premières fréquences.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le capteur qui vibre au bout de sa patte

**Difficulté : 1/5**

Le capteur de 100 N de l'exercice 1 du cours sur les [éléments finis de poutre](elements-finis-poutres.md) est vissé au bout de sa patte en plat 60 × 10, encastrée, de 500 mm. Sous son poids, la patte fléchit de $\delta_{\text{st}} = 3{,}97$ mm ; sa raideur au bout vaut $k = 3 E I/\ell^3 = 25\,200$ N/m. On néglige la masse de la patte.

1. Calculer la masse du capteur, puis la pulsation propre $\omega_0$, la fréquence $f_0$ et la période $T$.
2. Retrouver $f_0$ par la flèche statique.

**Solution**

1. **Oscillateur.** $m = 100/9{,}81 \approx 10{,}19$ kg ; $\omega_0 = \sqrt{k/m} \approx 49{,}72$ rad/s ; $f_0 \approx 7{,}91$ Hz ; $T \approx 0{,}126$ s.
2. **Contrôle.** $\sqrt{g/\delta_{\text{st}}}/(2\pi) = \sqrt{9{,}81/0{,}00397}/(2\pi) \approx 7{,}91$ Hz, la même valeur.

::: demonstration

**Données.** $k = 25\,200$ N/m ; poids $P = 100$ N ; $g = 9{,}81$ m/s² ; $\delta_{\text{st}} = 3{,}97 \times 10^{-3}$ m ; masse de la patte négligée.

**On cherche.** La pulsation $\omega_0$, la fréquence $f_0$ et la période $T$ du capteur sur sa patte.

**Raisonnement.** Démonstration directe : le capteur sur la patte est un oscillateur à un degré de liberté, $m\,u'' + k\,u = 0$.

:::: calcul Le capteur sur sa patte
- [4] Masse du capteur : $m = P/g = 100/9{,}81 \approx 10{,}19$ kg.
- [3] Pulsation propre de l'oscillateur :

  $$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{25\,200}{10{,}19}} \approx 49{,}72 \text{ rad/s}$$

- [4] Fréquence et période : $f_0 = \omega_0/(2\pi) \approx 7{,}91$ Hz et $T = 1/f_0 \approx 0{,}126$ s.
- [4] Le poids tend la patte jusqu'à l'équilibre, $k\,\delta_{\text{st}} = m\,g$, donc $k/m = g/\delta_{\text{st}}$.
- [1] Résultat :

  $$f_0 = \frac{1}{2\pi}\sqrt{\frac{g}{\delta_{\text{st}}}} = \frac{1}{2\pi}\sqrt{\frac{9{,}81}{3{,}97 \times 10^{-3}}} \approx 7{,}91 \text{ Hz}$$

::::

**Conclusion.** Le capteur vibre à 7,91 Hz, soit une oscillation toutes les 0,126 s. La flèche statique de 3,97 mm suffit à le prévoir, sans connaître ni $E$ ni $I$.

:::

```python run
import math

STIFFNESS = 25200.0     # N/m, 3 E I / l³ de la patte
WEIGHT = 100.0          # N, poids du capteur
GRAVITY = 9.81          # m/s²
STATIC = 3.97e-3        # m, flèche statique


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


mass = WEIGHT / GRAVITY
omega = math.sqrt(STIFFNESS / mass)
frequency = omega / (2 * math.pi)
check = math.sqrt(GRAVITY / STATIC) / (2 * math.pi)
print(f"m = {fr(mass)} kg, omega0 = {fr(omega)} rad/s")
print(f"f0 = {fr(frequency)} Hz, T = {fr(1 / frequency, 3)} s")
print(f"par la flèche statique : f0 = {fr(check)} Hz")
```

![Exercice 1 : graphe exact de l'oscillation libre u(t) (mm) du capteur lâché à 1 mm de son équilibre, u = cos(ω0 t) avec ω0 = 49,72 rad/s, de 0 à 0,4 s : sinusoïde de période T = 0,126 s (trois périodes et un peu plus), fréquence f0 = 7,91 Hz ; repères aux instants T, 2T et 3T](img/vib-capteur.svg)

**Sur le graphe.**

- **Sinusoïde.** Sans amortissement, l'amplitude reste de 1 mm.
- **Repères.** Une oscillation dure $T = 0{,}126$ s.
- **Fréquence.** Un peu moins de 8 oscillations par seconde : $f_0 = 7{,}91$ Hz.
- **Interprétation.** Une machine qui tourne près de 475 tr/min (7,91 Hz) ferait entrer la patte en résonance.

## Exercice 2 — Le bras seul, pendant le montage

**Difficulté : 2/5**

Pendant le montage de la potence, le bras en IPE 180 ($L = 2$ m, $\mu = 18{,}8$ kg/m, $E I = 2{,}766 \cdot 10^{6}$ N·m²) est fixé sur le poteau, sans palan ni charge.

1. Calculez sa première fréquence propre avec le modèle à un degré de liberté de Rayleigh (masse équivalente 33/140 de la poutre).
2. Comparez-la à la solution exacte de la console, $\beta_1 L = 1{,}8751$.
3. Quelle fréquence obtient-on en mettant la moitié de la masse au bout ? Concluez.

**Solution**

1. **Rayleigh.** $k = 1{,}037 \cdot 10^{6}$ N/m, $m_{\text{eq}} = 8{,}863$ kg : $f = 54{,}44$ Hz.
2. **Exacte.** $f_1 = 53{,}66$ Hz : Rayleigh est au-dessus, de 1,5 %.
3. **Moitié au bout.** $m = 18{,}8$ kg : $f = 37{,}38$ Hz, 30 % trop bas. La forme statique est bien meilleure.

::: demonstration

**Données.** $E I = 2{,}766 \cdot 10^{6}$ N·m² ; $L = 2$ m ; $\mu = 18{,}8$ kg/m, $\mu L = 37{,}6$ kg ; $M_0 = 0$.

**On cherche.** La première fréquence par trois modèles, et l'écart à la solution exacte.

**Raisonnement.** Démonstration directe : quotient de Rayleigh de la forme statique, puis racine de l'équation aux fréquences avec $r = 0$.

:::: calcul Trois fréquences du bras seul
- [3] Rayleigh avec la forme statique : $\omega^2 = k/m_{\text{eq}}$, avec $m_{\text{eq}} = 33\,\mu L/140$ puisque $M_0 = 0$ :

  $$m_{\text{eq}} = \frac{33}{140} \times 37{,}6 \approx 8{,}863 \text{ kg}$$

- [4] $\omega = \sqrt{1{,}037 \cdot 10^{6}/8{,}863} \approx 342{,}1$ rad/s, puis $f = 342{,}1/(2\pi) \approx 54{,}44$ Hz.
- [3] Solution exacte : avec $r = 0$, l'équation aux fréquences devient $1 + \cos\beta L\,\cosh\beta L = 0$, de plus petite racine $\beta_1 L = 1{,}8751$.
- [4] La fonction $x \mapsto 1 + \cos x \cosh x$ vaut environ $1{,}83$ en $x = 1$ et $-3{,}91$ en $x = 2{,}5$ : elle change de signe, la dichotomie converge vers 1,8751.
- [3] On en tire la pulsation :

  $$\omega_1 = (\beta_1 L)^2 \sqrt{\frac{E I}{\mu L^4}} = 1{,}8751^2 \times \sqrt{\frac{2{,}766 \cdot 10^{6}}{18{,}8 \times 2^4}}$$

- [4] La racine vaut $\sqrt{9\,195} \approx 95{,}89$ s⁻¹, et $1{,}8751^2 \approx 3{,}516$ : $\omega_1 \approx 337{,}1$ rad/s, $f_1 \approx 53{,}66$ Hz.
- [3] Moitié au bout : $\omega = \sqrt{k/(\mu L/2)} = \sqrt{1{,}037 \cdot 10^{6}/18{,}8} \approx 234{,}9$ rad/s, d'où $f \approx 37{,}38$ Hz.
- [4] Écarts : $(54{,}44 - 53{,}66)/53{,}66 \approx +1{,}5$ % ; $(37{,}38 - 53{,}66)/53{,}66 \approx -30{,}3$ %.
- [1] Résultat :

  $$f_{\text{Rayleigh}} \approx 54{,}44 \text{ Hz} \qquad f_1 \approx 53{,}66 \text{ Hz} \qquad f_{\text{moitié}} \approx 37{,}38 \text{ Hz}$$

::::

**Conclusion.** Le bras seul vibre à $f_1 \approx 53{,}66$ Hz. Rayleigh donne 54,44 Hz, par excès de 1,5 %, comme le prévoit le théorème ; la moitié de la masse au bout donne 37,38 Hz, 30 % trop bas.

:::

```python run
import math

YOUNG = 210e9                # Pa, acier S235
INERTIA = 1317e-8            # m^4, IPE 180
LENGTH = 2.0                 # m, bras de la potence
LINEAR_MASS = 18.8           # kg/m, IPE 180
EQUIV_RATIO = 33 / 140       # masse équivalente de la console


def bisection(func, low, high, steps=60):
    """Racine de func entre low et high (changement de signe)."""
    for _ in range(steps):
        mid = (low + high) / 2
        if func(low) * func(mid) <= 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


rigidity = YOUNG * INERTIA                    # N.m^2
stiffness = 3 * rigidity / LENGTH ** 3        # N/m
beam_mass = LINEAR_MASS * LENGTH              # kg
root = bisection(lambda x: 1 + math.cos(x) * math.cosh(x), 1.0, 2.5)
omega_exact = root ** 2 * math.sqrt(rigidity / (LINEAR_MASS * LENGTH ** 4))
omega_rayleigh = math.sqrt(stiffness / (EQUIV_RATIO * beam_mass))
omega_half = math.sqrt(stiffness / (beam_mass / 2))
f_exact = omega_exact / (2 * math.pi)
print(f"beta L = {root:.4f}, f exacte = {f_exact:.2f} Hz")
for name, omega in (("Rayleigh 33/140", omega_rayleigh),
                    ("moitié au bout", omega_half)):
    freq = omega / (2 * math.pi)
    gap = (freq - f_exact) / f_exact * 100
    print(f"{name} : f = {freq:.2f} Hz, écart = {gap:+.1f} %")
```

![Exercice 2, bras seul sans charge (IPE 180, L = 2 m, μ = 18,8 kg/m) : première fréquence propre selon le modèle, barres depuis 0 Hz ; solution exacte de la console 53,66 Hz (tirets rouges) ; un degré de liberté avec 33/140 de la masse, Rayleigh, 54,44 Hz ; moitié de la masse au bout 37,38 Hz](img/vib-graphe-ex1.svg)

**Sur le graphe.**

- **Barre verte.** La solution exacte, 53,66 Hz, reportée en tirets rouges sur les autres barres.
- **Barre bleue.** Rayleigh, 54,44 Hz : elle dépasse à peine les tirets, toujours du côté du trop.
- **Barre orange.** La moitié de la masse au bout, 37,38 Hz : bien trop courte.
- **Interprétation.** La forme choisie compte plus que le calcul : une forme proche du vrai mode donne une fréquence juste à quelques pourcents.

## Exercice 3 — Balancement de la charge et vitesse du palan

**Difficulté : 3/5**

Le palan électrique à chaîne de la potence lève à deux vitesses, 8 m/min et 2 m/min (valeurs d'un palan de 500 kg du commerce, GIS LP 500, à 50 Hz). La charge de 500 kg pend 1,5 m sous le crochet (hypothèse).

Le bras chargé a $\omega_0 = 45{,}15$ rad/s et $\delta_{\text{st}} = 4{,}73$ mm (exemple travaillé) ; la contrainte statique en haut du bras, à l'encastrement, vaut 67,1 MPa ([contraintes de flexion](../fil-2-flexion/contraintes-flexion.md)).

1. La charge peut se balancer comme un pendule simple. Comparez cette fréquence à celle du bras.
2. En descente à 8 m/min, le frein du palan bloque la chaîne d'un coup. On suppose la chaîne rigide : la charge garde sa vitesse et entraîne le bout du bras. Calculez la flèche maximale et comparez-la à $L/250 = 8$ mm.
3. Déduisez-en la contrainte maximale, puis refaites le calcul en petite vitesse.

**Solution**

1. **Balancement.** $f_p = 0{,}407$ Hz, 17,7 fois moins que les 7,19 Hz du bras : les deux mouvements ne se couplent pas.
2. **Arrêt brusque à 8 m/min.** Amplitude $V/\omega_0 = 2{,}95$ mm, flèche maximale 7,68 mm $\leq 8$ mm.
3. **Contrainte.** Coefficient dynamique 1,62 : $\sigma_{\max} \approx 109{,}0$ MPa, $R_e/\sigma = 2{,}16$. En petite vitesse : 5,47 mm, 77,6 MPa, $R_e/\sigma = 3{,}03$.

::: demonstration

**Données.** $g = 9{,}81$ m/s² ; longueur du pendule $\ell_p = 1{,}5$ m ; $V = 8$ m/min $= 0{,}1333$ m/s ou 2 m/min $= 0{,}0333$ m/s ; $\omega_0 = 45{,}15$ rad/s ; $\delta_{\text{st}} = 4{,}73$ mm ; $\sigma_{\text{st}} = 67{,}1$ MPa ; $R_e = 235$ MPa.

**On cherche.** La fréquence du pendule, la flèche maximale et la contrainte maximale après l'arrêt.

**Raisonnement.** Démonstration directe : pendule simple, puis oscillateur à un degré de liberté lancé avec une vitesse initiale.

:::: calcul Arrêt brusque de la descente
- [3] Pendule simple de longueur $\ell_p$, petits angles : $f_p = \sqrt{g/\ell_p}/(2\pi) = \sqrt{9{,}81/1{,}5}/(2\pi) \approx 0{,}407$ Hz.
- [4] Le rapport des fréquences vaut $7{,}19/0{,}407 \approx 17{,}7$ : très loin de 1, donc pas de résonance entre le balancement et la flexion du bras.
- [3] Après l'arrêt, l'écart $u(t)$ à l'équilibre obéit à $u'' + \omega_0^2 u = 0$, avec $u(0) = 0$ (le bras était à l'équilibre statique) et $u'(0) = -V$ (la charge descend).
- [4] La solution générale est $u(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t)$ ; $u(0) = A = 0$ et $u'(0) = B\,\omega_0 = -V$ donnent $B = -V/\omega_0$.
- [3] Le mouvement du bout, depuis le bras sans charge :

  $$v(t) = -\delta_{\text{st}} - \frac{V}{\omega_0}\sin(\omega_0 t)$$

- [4] La fonction $\sin$ atteint 1 pour $\omega_0 t = \pi/2$, soit $t = T/4 \approx 0{,}035$ s : le bout descend alors au plus bas.
- [3] Au plus bas, la flèche est la flèche statique augmentée de l'amplitude :

  $$\delta_{\max} = \delta_{\text{st}} + \frac{V}{\omega_0}$$

- [2] À 8 m/min : $V/\omega_0 = 0{,}1333/45{,}15 \approx 2{,}95 \cdot 10^{-3}$ m, et la flèche maximale vaut $4{,}73 + 2{,}95 = 7{,}68$ mm.
- [3] La contrainte est proportionnelle à la flèche, en élasticité linéaire ; le coefficient dynamique est le rapport $\delta_{\max}/\delta_{\text{st}}$ :

  $$\varphi_{\text{dyn}} = \frac{\delta_{\max}}{\delta_{\text{st}}} = 1 + \frac{V}{\omega_0\,\delta_{\text{st}}} = 1 + \frac{2{,}95}{4{,}73} \approx 1{,}624$$

- [4] $\sigma_{\max} = 1{,}624 \times 67{,}1 \approx 109{,}0$ MPa, et $R_e/\sigma_{\max} = 235/109{,}0 \approx 2{,}16$.
- [4] À 2 m/min : $V/\omega_0 \approx 0{,}74$ mm, flèche 5,47 mm, $\varphi_{\text{dyn}} \approx 1{,}156$, $\sigma_{\max} \approx 77{,}6$ MPa, $R_e/\sigma_{\max} \approx 3{,}03$.
- [1] Résultat :

  $$\delta_{\max,8} \approx 7{,}68 \text{ mm} \qquad \sigma_{\max,8} \approx 109{,}0 \text{ MPa} \qquad \sigma_{\max,2} \approx 77{,}6 \text{ MPa}$$

::::

**Conclusion.** Le balancement, à 0,407 Hz, ne gêne pas la flexion du bras, à 7,19 Hz. Un arrêt brusque à 8 m/min fait descendre le bout à 7,68 mm (sous les 8 mm) mais porte la contrainte à 109,0 MPa : la marge sur $R_e$ tombe à 2,16. En petite vitesse, 77,6 MPa et une marge de 3,03.

:::

```python run
import math

GRAVITY = 9.81               # m/s^2
STATIC_DEFLECTION = 4.73     # mm, flèche du bras sous 500 kg (fil 2)
STATIC_STRESS = 67.1         # MPa, en haut du bras à l'encastrement
OMEGA = 45.15                # rad/s, exemple travaillé
CHAIN_LENGTH = 1.5           # m, crochet - centre de gravité de la charge
SPEEDS = {"grande vitesse": 8.0, "petite vitesse": 2.0}   # m/min
LIMIT = 8.0                  # mm, L/250
YIELD = 235.0                # MPa, S235
MM_PER_M = 1000.0
SECONDS_PER_MINUTE = 60.0

f_pendulum = math.sqrt(GRAVITY / CHAIN_LENGTH) / (2 * math.pi)
f_arm = OMEGA / (2 * math.pi)
print(f"balancement : {f_pendulum:.3f} Hz, bras : {f_arm:.2f} Hz,"
      f" rapport {f_arm / f_pendulum:.1f}")
for name, speed in SPEEDS.items():
    velocity = speed / SECONDS_PER_MINUTE          # m/s
    amplitude = velocity / OMEGA * MM_PER_M        # mm, V / omega
    total = STATIC_DEFLECTION + amplitude          # mm
    factor = total / STATIC_DEFLECTION
    stress = factor * STATIC_STRESS
    print(f"{name} : A = {amplitude:.2f} mm, flèche max = {total:.2f} mm"
          f" (limite {LIMIT:.0f} mm), facteur = {factor:.3f},")
    print(f"  sigma max = {stress:.1f} MPa, Re/sigma = {YIELD / stress:.2f}")
```

![Exercice 3, graphe exact du déplacement du bout B après un arrêt brusque de la descente, chaîne supposée rigide, sans amortissement : v(t) = −4,73 − (V/ω₀) sin(ω₀t) en mm ; à 8 m/min (orange), minimum −7,68 mm à t = T/4 = 0,035 s ; en petite vitesse 2 m/min (vert), minimum −5,47 mm ; limite de flèche L/250 = 8 mm en tirets rouges](img/vib-graphe-ex2.svg)

**Sur le graphe.**

- **Tirets gris.** L'équilibre statique, $-4{,}73$ mm, d'où part le bout à l'instant de l'arrêt.
- **Courbe orange.** À 8 m/min, le bout plonge à $-7{,}68$ mm en un quart de période, 0,035 s, tout près de la limite.
- **Courbe verte.** En petite vitesse, l'oscillation est quatre fois plus petite : $-5{,}47$ mm au plus bas.
- **Interprétation.** L'amplitude $V/\omega_0$ est proportionnelle à la vitesse : on approche en petite vitesse avant de freiner.

Ce modèle majore l'effet : la chaîne s'allonge un peu et amortit le choc. La norme des appareils de levage, NF EN 13001-2, en tient compte par un coefficient dynamique de levage $\varphi_2$, qui croît avec la vitesse de levage.

## Exercice 4 — Le ventilateur au bout d'une console

**Difficulté : 3/5**

Un ventilateur de 60 kg est posé au bout d'une console en IPE 120 de $L = 1{,}2$ m, encastrée dans un mur ($E I = 210 \cdot 10^{9} \times 3{,}178 \cdot 10^{-6} \approx 6{,}674 \cdot 10^{5}$ N·m², $\mu = 10{,}4$ kg/m, catalogue STAD). Son rotor, un peu balourdé, tourne à 1 450 tr/min.

1. Calculer la raideur au bout, la masse équivalente et la fréquence propre $f_0$ de la console.
2. Calculer le rapport $r = f_{\text{exc}}/f_0$ et le facteur d'amplification sans amortissement $1/|1 - r^2|$.
3. On veut $f_0 \geq 1{,}25\,f_{\text{exc}}$. Un IPE 160 ($I = 869{,}3$ cm⁴, $\mu = 15{,}8$ kg/m) convient-il ?

**Solution**

1. **Fréquence.** $k \approx 1{,}159 \cdot 10^{6}$ N/m, $m_{\text{eq}} \approx 62{,}94$ kg, $f_0 \approx 21{,}59$ Hz.
2. **Résonance.** $f_{\text{exc}} = 24{,}17$ Hz, $r \approx 1{,}12$, amplification $\approx 3{,}96$ : la console vibre près de la résonance.
3. **IPE 160.** $f_0 \approx 35{,}29$ Hz $\geq 30{,}21$ Hz : il convient, avec $r \approx 0{,}68$ et une amplification de 1,88.

::: demonstration

**Données.** $L = 1{,}2$ m ; $M_0 = 60$ kg ; IPE 120 : $E I \approx 6{,}674 \cdot 10^{5}$ N·m², $\mu = 10{,}4$ kg/m ; IPE 160 : $E I \approx 1{,}826 \cdot 10^{6}$ N·m², $\mu = 15{,}8$ kg/m ; $N = 1\,450$ tr/min.

**On cherche.** La fréquence propre de la console, le rapport à la fréquence du rotor et l'amplification, puis le profilé qui éloigne la résonance.

**Raisonnement.** Démonstration directe : console à un degré de liberté avec masse équivalente, puis comparaison des fréquences.

:::: calcul Le ventilateur sur sa console
- [4] Raideur au bout : $k = 3 E I/L^3 = 3 \times 6{,}674 \cdot 10^{5}/1{,}728 \approx 1{,}159 \cdot 10^{6}$ N/m.
- [4] Masse équivalente, avec $\mu L = 12{,}48$ kg : $m_{\text{eq}} = M_0 + 0{,}2357\,\mu L = 60 + 0{,}2357 \times 12{,}48 \approx 62{,}94$ kg, où $0{,}2357 = 33/140$.
- [3] Fréquence propre :

  $$f_0 = \frac{1}{2\pi}\sqrt{\frac{k}{m_{\text{eq}}}} = \frac{1}{2\pi}\sqrt{\frac{1{,}159 \cdot 10^{6}}{62{,}94}} \approx 21{,}59 \text{ Hz}$$

- [4] Excitation : $f_{\text{exc}} = 1\,450/60 \approx 24{,}17$ Hz, donc $r = 24{,}17/21{,}59 \approx 1{,}119$.
- [3] Amplification d'un oscillateur non amorti forcé à la pulsation $r\,\omega_0$ :

  $$A = \frac{1}{|1 - r^2|} = \frac{1}{|1 - 1{,}119^2|} \approx 3{,}96$$

- [4] IPE 160 : $k \approx 3{,}169 \cdot 10^{6}$ N/m, $m_{\text{eq}} \approx 64{,}47$ kg.
- [1] Résultat :

  $$f_0 \approx 35{,}29 \text{ Hz} \geq 1{,}25 \times 24{,}17 \approx 30{,}21 \text{ Hz}$$

::::

**Conclusion.** Avec l'IPE 120, la console vibre à 21,59 Hz, juste sous les 24,17 Hz du rotor : le balourd est amplifié près de 4 fois. L'IPE 160 monte la fréquence à 35,29 Hz et ramène l'amplification à 1,88.

:::

```python run
import math

YOUNG = 210e9             # Pa
LENGTH = 1.2              # m
FAN_MASS = 60.0           # kg
SPEED = 1450.0            # tr/min
MARGIN = 1.25             # f0 >= 1,25 f_exc
EQUIVALENT_SHARE = 33 / 140
PROFILES = {"IPE 120": (3.178e-6, 10.4), "IPE 160": (8.693e-6, 15.8)}   # I (m4), mu (kg/m)


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


excitation = SPEED / 60
print(f"f_exc = {fr(excitation)} Hz, objectif f0 >= {fr(MARGIN * excitation)} Hz")
for name, (inertia, mu) in PROFILES.items():
    stiffness = 3 * YOUNG * inertia / LENGTH ** 3
    mass = FAN_MASS + EQUIVALENT_SHARE * mu * LENGTH
    f0 = math.sqrt(stiffness / mass) / (2 * math.pi)
    ratio = excitation / f0
    gain = 1 / abs(1 - ratio ** 2)
    print(f"{name} : k = {fr(stiffness, 0)} N/m, m_eq = {fr(mass)} kg, f0 = {fr(f0)} Hz,"
          f" r = {fr(ratio, 3)}, amplification = {fr(gain)}")
```

![Exercice 4 : graphe exact du facteur d'amplification 1/|1 − r²| d'un oscillateur non amorti en fonction de r = f_exc/f0, de 0 à 2 : 1 en r = 0, infini en r = 1 (résonance), puis décroissant ; IPE 120 : r = 1,119, amplification 3,96 (point rouge) ; IPE 160 : r = 0,685, amplification 1,88 (point vert) ; zone à éviter 0,8 ≤ r ≤ 1,25 en rouge clair](img/vib-ventilateur.svg)

**Sur le graphe.**

- **Pic.** L'amplification devient infinie en $r = 1$, sans amortissement.
- **Point rouge.** L'IPE 120, à $r = 1{,}119$, est dans la zone à éviter : amplification 3,96.
- **Point vert.** L'IPE 160, à $r = 0{,}685$, en sort : amplification 1,88.
- **Interprétation.** On ne combat pas une résonance en renforçant au hasard : on déplace la fréquence propre loin de celle de la machine.

## Exercice 5 — La lisse posée sur deux appuis : Rayleigh avec une parabole

**Difficulté : 4/5**

Une lisse en IPE 120 de $L = 3$ m, simplement posée à ses deux bouts, ne porte que son poids ($E I \approx 6{,}674 \cdot 10^{5}$ N·m², $\mu = 10{,}4$ kg/m). On cherche sa première fréquence propre avec le quotient de Rayleigh et la forme approchée $\varphi(x) = x\,(L - x)$, nulle sur les deux appuis.

1. Calculer $\int_0^L E I\,\varphi''^2\,dx$ et $\int_0^L \mu\,\varphi^2\,dx$, puis le majorant de $\omega_1$.
2. Comparer à la solution exacte de la poutre sur deux appuis, $\omega_1 = (\pi^2/L^2)\sqrt{E I/\mu}$.
3. Pourquoi la parabole donne-t-elle une fréquence trop haute ?

**Solution**

1. **Rayleigh.** $\varphi'' = -2$ : numérateur $4 E I L$, dénominateur $\mu L^5/30$ ; $\omega_1^2 \leq 120\,E I/(\mu L^4)$, soit $\omega_1 \leq 308{,}3$ rad/s, $f_1 \leq 49{,}07$ Hz.
2. **Exacte.** $\omega_1 \approx 277{,}8$ rad/s, $f_1 \approx 44{,}21$ Hz : la parabole surestime de 11,0 %.
3. **Raison.** La parabole a une courbure constante, même sur les appuis, où la vraie déformée n'est pas courbée : elle force une énergie de flexion en trop.

::: demonstration

**Données.** $L = 3$ m ; $E I \approx 6{,}674 \cdot 10^{5}$ N·m² ; $\mu = 10{,}4$ kg/m ; $\varphi(x) = x\,(L - x)$.

**On cherche.** Le majorant de Rayleigh de $\omega_1$ et son écart à la valeur exacte.

**Raisonnement.** Démonstration directe : on calcule les deux intégrales du quotient de Rayleigh, puis on compare à la solution exacte.

:::: calcul Rayleigh pour la lisse
- [4] Dérivées : $\varphi' = L - 2x$, $\varphi'' = -2$, constante.
- [3] Numérateur, l'intégrale d'une constante :

  $$\int_0^L E I\,\varphi''^2\,dx = 4 E I L$$

- [3] Dénominateur, on développe $x^2 (L - x)^2 = L^2 x^2 - 2 L x^3 + x^4$ et on intègre terme à terme :

  $$\int_0^L \mu\,x^2 (L - x)^2\,dx = \mu\left(\frac{L^5}{3} - \frac{L^5}{2} + \frac{L^5}{5}\right) = \frac{\mu L^5}{30}$$

- [4] Quotient : $\omega_1^2 \leq 4 E I L \times 30/(\mu L^5) = 120\,E I/(\mu L^4)$.
- [4] Application : $\sqrt{E I/\mu} = \sqrt{6{,}674 \cdot 10^{5}/10{,}4} \approx 253{,}3$ m²/s, d'où $\omega_1 \leq \sqrt{120} \times 253{,}3/9 \approx 308{,}3$ rad/s.
- [4] Exacte : $\omega_1 = \pi^2 \times 253{,}3/9 \approx 277{,}8$ rad/s ; le rapport vaut $\sqrt{120}/\pi^2 \approx 1{,}110$.
- [1] Résultat :

  $$f_1 \leq \frac{308{,}3}{2\pi} \approx 49{,}07 \text{ Hz} \qquad f_1 = \frac{277{,}8}{2\pi} \approx 44{,}21 \text{ Hz}$$

::::

**Conclusion.** La parabole donne 49,07 Hz, 11,0 % au-dessus des 44,21 Hz exacts. Rayleigh majore toujours : une forme plus proche de la vraie, comme la déformée statique sous le poids, réduirait l'écart.

:::

```python run
import math

FLEXURAL = 210e9 * 3.178e-6   # N·m², IPE 120
MU = 10.4                     # kg/m
LENGTH = 3.0                  # m
STEPS = 3000                  # pas de l'intégration numérique (méthode du point milieu)


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def shape(x):
    return x * (LENGTH - x)


SECOND_DERIVATIVE = -2.0
dx = LENGTH / STEPS
middles = [(i + 0.5) * dx for i in range(STEPS)]
numerator = sum(FLEXURAL * SECOND_DERIVATIVE ** 2 * dx for _ in middles)
denominator = sum(MU * shape(x) ** 2 * dx for x in middles)
rayleigh = math.sqrt(numerator / denominator)
exact = math.pi ** 2 / LENGTH ** 2 * math.sqrt(FLEXURAL / MU)
print(f"numérateur = {fr(numerator, 0)}, dénominateur = {fr(denominator, 2)}")
print(f"Rayleigh : omega <= {fr(rayleigh, 1)} rad/s, f <= {fr(rayleigh / (2 * math.pi))} Hz")
print(f"exacte : omega = {fr(exact, 1)} rad/s, f = {fr(exact / (2 * math.pi))} Hz,"
      f" écart = {fr(100 * (rayleigh / exact - 1), 1)} %")
```

![Exercice 5 : graphes exacts des formes normées à 1 au milieu de la lisse de 3 m posée sur deux appuis : vraie forme du premier mode sin(πx/L) (orange) et parabole 4x(L − x)/L² (bleu), presque confondues ; en dessous, leurs courbures normées : constante pour la parabole (8/L² ≈ 0,889 m⁻²), sinusoïdale et nulle aux appuis pour le mode (π²/L² ≈ 1,097 m⁻² au milieu) ; f1 = 44,21 Hz exacte, 49,07 Hz par Rayleigh](img/vib-rayleigh-parabole.svg)

**Sur le graphe.**

- **Formes.** La parabole et la sinusoïde se superposent presque.
- **Courbures.** Celle de la parabole reste à 0,889 m⁻² jusqu'aux appuis, celle du mode y tombe à zéro.
- **Fréquences.** 49,07 Hz par Rayleigh, 44,21 Hz exacte.
- **Interprétation.** Deux formes proches à l'œil peuvent avoir des courbures très différentes : Rayleigh, qui pèse la courbure au carré, sent cette différence.

## Exercice 6 — La fréquence propre du bras chargé

**Difficulté : 4/5**

On reprend le bras de la potence chargé, cette fois par éléments finis. Le bras en IPE 180 est **un seul élément** de poutre entre le nœud 1, en $A$, encastré, et le nœud 2, en $B$. La charge $M_0 = 500$ kg est une masse ponctuelle sur $v_2$ ; on néglige son inertie de rotation, car elle pend à une chaîne.

![Exercice 6, potence dessinée à l'échelle (même échelle sur x et y) : poteau de 3 m encastré au sol, bras IPE 180 de L = 2 m modélisé par un seul élément (carré 1) entre le nœud 1, en A, encastré en haut du poteau supposé rigide, et le nœud 2, en B ; degrés de liberté libres v₂ (vers le haut) et θ₂ (sens trigonométrique) ; charge de 500 kg pendue en B, μ = 18,8 kg/m](img/vib-montage-ex3.svg)

1. Écrivez les matrices réduites $[K]$ et $[M]$ (masse consistante), en N, m, kg.
2. Résolvez $\det([K] - \lambda[M]) = 0$ et déduisez-en la première fréquence propre.
3. Comparez à la solution analytique, au modèle à un degré de liberté et à la masse concentrée. Que vaut la deuxième fréquence ?

**Solution**

1. **Matrices.** $[K] = 345\,712{,}5 \times [12, -12\,;\, -12, 16]$, en N/m, N/rad et N·m/rad ; $[M]$ a $513{,}97$ kg sur $v_2$.
2. **Fréquence.** $\lambda_1 \approx 2\,038$ rad²/s², $\omega_1 \approx 45{,}15$ rad/s, $f_1 \approx 7{,}185$ Hz.
3. **Comparaison.** Analytique 7,185 Hz, un degré de liberté 7,185 Hz, masse concentrée 7,116 Hz ($-0{,}96$ %). Deuxième fréquence : 314,5 Hz contre 236,4 Hz exacts.

::: demonstration

**Données.** $E I = 2{,}766 \cdot 10^{6}$ N·m² ; $\ell = L = 2$ m ; $\mu \ell = 37{,}6$ kg ; $M_0 = 500$ kg sur $v_2$ ; $v_1 = \theta_1 = 0$.

**On cherche.** Les matrices réduites, les valeurs propres et l'écart à la solution analytique.

**Raisonnement.** Démonstration directe : on supprime les lignes et colonnes de $v_1$ et $\theta_1$, on ajoute $M_0$, puis on résout l'équation du second degré en $\lambda = \omega^2$.

:::: calcul Valeurs propres du bras en un élément
- [3] Rigidité : on garde les lignes et colonnes 3 et 4 de $[K_e]$, avec $E I/\ell^3 = 2{,}766 \cdot 10^{6}/8 = 345\,712{,}5$ N/m :

  $$[K] = \frac{E I}{\ell^3}\begin{bmatrix} 12 & -6\ell \\ -6\ell & 4\ell^2 \end{bmatrix} = \begin{bmatrix} 4{,}149 \cdot 10^{6} & -4{,}149 \cdot 10^{6} \\ -4{,}149 \cdot 10^{6} & 5{,}531 \cdot 10^{6} \end{bmatrix}$$

- [4] Unités : N/m sur $v_2$-$v_2$, N/rad hors diagonale, N·m/rad sur $\theta_2$-$\theta_2$ ; avec $\ell = 2$ m, $-6\ell = -12$ et $4\ell^2 = 16$.
- [3] Masse : lignes et colonnes 3 et 4 de $[M_e]$, avec $\mu\ell/420 = 0{,}08952$ kg, puis $M_0$ ajoutée sur $v_2$ :

  $$[M] = \begin{bmatrix} 156 \times 0{,}08952 + 500 & -44 \times 0{,}08952 \\ -44 \times 0{,}08952 & 16 \times 0{,}08952 \end{bmatrix} = \begin{bmatrix} 513{,}97 & -3{,}939 \\ -3{,}939 & 1{,}432 \end{bmatrix}$$

- [3] Le déterminant de $[K] - \lambda[M]$ est un polynôme $a\lambda^2 + b\lambda + c$, avec $a = \det[M]$, $c = \det[K]$ et $b = -(K_{11}M_{22} + K_{22}M_{11} - 2K_{12}M_{12})$.
- [4] $a = 513{,}97 \times 1{,}432 - 3{,}939^2 \approx 720{,}7$ ; $c = 4{,}149 \cdot 10^{6} \times 5{,}531 \cdot 10^{6} - (4{,}149 \cdot 10^{6})^2 \approx 5{,}737 \cdot 10^{12}$ ; $b \approx -2{,}816 \cdot 10^{9}$.
- [3] Discriminant positif, deux racines réelles positives ; la plus petite est :

  $$\lambda_1 = \frac{-b - \sqrt{b^2 - 4ac}}{2a} \approx 2\,038 \text{ rad}^2/\text{s}^2$$

- [4] $\omega_1 = \sqrt{2\,038} \approx 45{,}15$ rad/s et $f_1 = 45{,}15/(2\pi) \approx 7{,}185$ Hz ; l'autre racine, $\lambda_2 \approx 3{,}906 \cdot 10^{6}$, donne $f_2 \approx 314{,}5$ Hz.
- [4] Vecteur propre du mode 1 : $\theta_2/v_2 \approx 0{,}749$ rad/m, contre $3/(2L) = 0{,}75$ pour la forme statique : le mode ressemble à la déformée sous la charge.
- [3] Masse concentrée : $[M] = \text{diag}(18{,}8 + 500\,;\,0)$. On élimine $\theta_2$ par la deuxième ligne, $\theta_2 = 6 v_2/(4\ell)$ : la raideur condensée vaut $12 - 36/4 = 3$ fois $E I/\ell^3$, soit $k$.
- [4] $\omega = \sqrt{1{,}037 \cdot 10^{6}/518{,}8} \approx 44{,}71$ rad/s, $f \approx 7{,}116$ Hz.
- [3] Analytique : $r = 500/37{,}6 \approx 13{,}30$ ; la dichotomie sur l'équation aux fréquences donne $\beta_1 L \approx 0{,}6862$, puis $\omega_1 = 0{,}6862^2 \times 95{,}89 \approx 45{,}15$ rad/s.
- [1] Résultat :

  $$f_{1,\text{EF}} \approx 7{,}185 \text{ Hz} \qquad f_{1,\text{analytique}} \approx 7{,}185 \text{ Hz} \qquad f_{\text{concentrée}} \approx 7{,}116 \text{ Hz}$$

::::

**Conclusion.** Avec un seul élément et la masse consistante, $f_1 \approx 7{,}185$ Hz, égal à la solution analytique à moins de 0,001 % près ; le modèle à un degré de liberté donne aussi 7,185 Hz, la masse concentrée 7,116 Hz ($-0{,}96$ %). La deuxième fréquence, 314,5 Hz, dépasse la valeur exacte de 33 %.

:::

Le programme refait le calcul avec 1, 2 puis 4 éléments. Il cherche la première valeur propre par **itération inverse** : on résout plusieurs fois $[K]\{x_{k+1}\} = [M]\{x_k\}$. Le vecteur $\{x_k\}$ tend vers le premier mode, et son quotient de Rayleigh $\{x\}^T[K]\{x\} / \{x\}^T[M]\{x\}$ tend vers $\omega_1^2$.

```python run
import math

YOUNG = 210e9                # Pa, acier S235
INERTIA = 1317e-8            # m^4, IPE 180
LENGTH = 2.0                 # m, bras de la potence
LINEAR_MASS = 18.8           # kg/m, IPE 180
LOAD_MASS = 500.0            # kg, au nœud du bout
ITERATIONS = 200             # itération inverse
BISECTION_STEPS = 60


def solve(matrix, rhs):
    """Élimination de Gauss avec pivot partiel."""
    n = len(rhs)
    a = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        a[col], a[pivot] = a[pivot], a[col]
        for row in range(col + 1, n):
            ratio = a[row][col] / a[col][col]
            for j in range(col, n + 1):
                a[row][j] -= ratio * a[col][j]
    x = [0.0] * n
    for row in range(n - 1, -1, -1):
        known = sum(a[row][j] * x[j] for j in range(row + 1, n))
        x[row] = (a[row][n] - known) / a[row][row]
    return x


def element_matrices(size, lumped):
    """Rigidité et masse d'un élément (v1, theta1, v2, theta2)."""
    c = YOUNG * INERTIA / size ** 3
    k = [[12, 6 * size, -12, 6 * size],
         [6 * size, 4 * size ** 2, -6 * size, 2 * size ** 2],
         [-12, -6 * size, 12, -6 * size],
         [6 * size, 2 * size ** 2, -6 * size, 4 * size ** 2]]
    k = [[c * v for v in row] for row in k]
    mass = LINEAR_MASS * size
    if lumped:
        m = [[0.0] * 4 for _ in range(4)]
        m[0][0] = m[2][2] = mass / 2
        return k, m
    m = [[156, 22 * size, 54, -13 * size],
         [22 * size, 4 * size ** 2, 13 * size, -3 * size ** 2],
         [54, 13 * size, 156, -22 * size],
         [-13 * size, -3 * size ** 2, -22 * size, 4 * size ** 2]]
    return k, [[mass / 420 * v for v in row] for row in m]


def first_frequency(count, lumped):
    """Première fréquence (Hz) par itération inverse, console encastrée."""
    size = LENGTH / count
    n = 2 * (count + 1)
    big_k = [[0.0] * n for _ in range(n)]
    big_m = [[0.0] * n for _ in range(n)]
    for e in range(count):
        k, m = element_matrices(size, lumped)
        dofs = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        for i in range(4):
            for j in range(4):
                big_k[dofs[i]][dofs[j]] += k[i][j]
                big_m[dofs[i]][dofs[j]] += m[i][j]
    big_m[n - 2][n - 2] += LOAD_MASS
    free = range(2, n)                     # v1 = theta1 = 0
    k_free = [[big_k[i][j] for j in free] for i in free]
    m_free = [[big_m[i][j] for j in free] for i in free]
    size = len(k_free)
    x = [1.0] * size
    for _ in range(ITERATIONS):            # [K]{x_k+1} = [M]{x_k}
        mass_x = [sum(row[j] * x[j] for j in range(size)) for row in m_free]
        x = solve(k_free, mass_x)
        largest = max(abs(v) for v in x)
        x = [v / largest for v in x]
    x_k_x = sum(x[i] * sum(k_free[i][j] * x[j] for j in range(size))
                for i in range(size))
    x_m_x = sum(x[i] * sum(m_free[i][j] * x[j] for j in range(size))
                for i in range(size))
    omega = math.sqrt(x_k_x / x_m_x)       # quotient de Rayleigh
    return omega / (2 * math.pi)


def tip_mass_equation(x):
    """Équation aux fréquences de la console avec masse en bout."""
    ratio = LOAD_MASS / (LINEAR_MASS * LENGTH)
    return (1 + math.cos(x) * math.cosh(x)
            + ratio * x * (math.cos(x) * math.sinh(x)
                           - math.sin(x) * math.cosh(x)))


def bisection(func, low, high):
    """Racine de func entre low et high (changement de signe)."""
    for _ in range(BISECTION_STEPS):
        mid = (low + high) / 2
        if func(low) * func(mid) <= 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


root = bisection(tip_mass_equation, 0.1, 1.8)
f_exact = root ** 2 * math.sqrt(
    YOUNG * INERTIA / (LINEAR_MASS * LENGTH ** 4)) / (2 * math.pi)
print(f"analytique : beta L = {root:.4f}, f = {f_exact:.3f} Hz")
for count in (1, 2, 4):
    for lumped, name in ((False, "consistante"), (True, "concentrée")):
        freq = first_frequency(count, lumped)
        gap = (freq - f_exact) / f_exact * 100
        print(f"{count} élément(s), masse {name} : f = {freq:.3f} Hz,"
              f" écart = {gap:+.3f} %")
```

![Exercice 6, première fréquence propre du bras chargé de 500 kg selon le modèle, sur une échelle de 7 à 7,3 Hz (zoom) : solution analytique de la console avec masse en bout 7,185 Hz (tirets verts) ; un degré de liberté 7,185 Hz ; un élément, masse consistante 7,185 Hz ; un élément, masse concentrée 7,116 Hz ; sans la masse du bras 7,249 Hz](img/vib-graphe-ex3.svg)

**Sur le graphe.**

- **Tirets verts.** La solution analytique, 7,185 Hz : l'échelle ne va que de 7 à 7,3 Hz, c'est un zoom.
- **Points bleu et violet.** Le modèle à un degré de liberté et l'élément à masse consistante tombent sur les tirets.
- **Point orange.** La masse concentrée, 7,116 Hz, sous-estime de 1 % ; avec 4 éléments, l'écart tombe à 0,06 %.
- **Point rouge.** Sans la masse du bras, 7,249 Hz : la formule $\sqrt{g/\delta_{\text{st}}}/(2\pi)$ surestime de 0,9 %.
- **Interprétation.** Quand une grosse masse est au bout, le premier mode ressemble à la déformée statique : tous les modèles bien construits s'accordent.

**Décision : le bras chargé vibre à 7,19 Hz, loin du balancement de la charge (0,41 Hz) ; aucun moteur ni aucune machine de l'atelier tournant près de 431 tr/min ($7{,}19 \times 60$) ne doit être fixé sur la potence. L'arrêt brusque du palan reste le cas dimensionnant : on freine en petite vitesse, 2 m/min.**

## Exercice 7 — Le bras haubané freiné en pleine descente (exercice pivot : fréquence, choc et contraintes)

**Difficulté : 5/5**

Le bras de la potence a reçu le hauban Ø 12 de l'exercice 7 du cours sur les éléments finis de poutre : sous la charge de 500 kg ($F = 4\,905$ N), son bout descend de $\delta_{\text{st}} = 1{,}586$ mm, le hauban porte $T = 7\,289$ N ($S = 113{,}1$ mm²) et le moment d'encastrement du bras vaut $3{,}29 \cdot 10^{6}$ N·mm ($W_{el} = 146{,}3$ cm³).

En descente à 8 m/min, le frein du palan bloque la chaîne d'un coup, comme à l'exercice 3 ; on garde la masse équivalente $m_{\text{eq}} = 508{,}9$ kg de l'exemple travaillé.

1. Calculer la raideur du bras haubané au bout, puis sa fréquence propre.
2. Calculer l'amplitude $V/\omega_0$, la flèche maximale et le coefficient dynamique, et les comparer au bras sans hauban (7,68 mm, coefficient 1,624).
3. Calculer les contraintes maximales dans le hauban et dans le bras, et conclure avec $R_e = 235$ MPa.

![Exercice 7 : le bras haubané au moment du freinage : bras IPE 180 de 2 m encastré sur le poteau, hauban Ø 12 du poteau (1 m au-dessus du bras) au bout ; charge de 500 kg pendue à la chaîne du palan au bout, qui descendait à V = 8 m/min quand le frein bloque la chaîne ; le bout du bras oscille autour de sa position d'équilibre, flèche statique 1,586 mm](img/vib-hauban-montage.svg)

**Rappel.** [Éléments finis de poutre](elements-finis-poutres.md) : avec le hauban, le système à trois inconnues donne $v_2 = -1{,}586$ mm sous $F = 4\,905$ N, $T = 7\,289$ N et un moment d'encastrement de $3{,}29 \cdot 10^{6}$ N·mm ; tous ces efforts sont proportionnels à la charge.

**Rappel.** [Énergie cinétique et énergie potentielle](../../physique/fil-3-energie-puissance/energie-cinetique-potentielle.md) : sans frottement, l'énergie mécanique se conserve ; une masse $m$ lancée à la vitesse $V$ sur un ressort de raideur $k$ le comprime de $a$ tel que $\frac{1}{2} m V^2 = \frac{1}{2} k a^2$.

**Solution**

1. **Fréquence.** $k = F/\delta_{\text{st}} \approx 3{,}093 \cdot 10^{6}$ N/m, trois fois la raideur sans hauban ; $\omega_0 \approx 77{,}96$ rad/s, $f_0 \approx 12{,}41$ Hz.
2. **Choc.** $V/\omega_0 \approx 1{,}71$ mm ; flèche maximale $1{,}586 + 1{,}71 \approx 3{,}30$ mm, contre 7,68 mm ; coefficient $\varphi_{\text{dyn}} \approx 2{,}078$, plus grand que 1,624.
3. **Contraintes.** Hauban : $\approx 133{,}9$ MPa, $R_e/\sigma \approx 1{,}75$ ; bras : $\approx 46{,}7$ MPa, contre 109,0 MPa sans hauban.

**Décision : le hauban est validé, même au freinage brutal : la flèche maximale tombe de 7,68 à 3,30 mm et la contrainte du bras de 109 à 46,7 MPa. Le hauban devient la pièce la plus chargée (133,9 MPa, marge 1,75) : on impose l'approche en petite vitesse, qui le ramène à 81,8 MPa.**

::: demonstration

**Données.** $F = 4\,905$ N ; $\delta_{\text{st}} = 1{,}586 \times 10^{-3}$ m ; $m_{\text{eq}} = 508{,}9$ kg ; $V = 8$ m/min $= 0{,}1333$ m/s ; $T = 7\,289$ N ; $S = 113{,}1$ mm² ; $M = 3{,}29 \cdot 10^{6}$ N·mm ; $W_{el} = 146{,}3 \cdot 10^{3}$ mm³ ; $R_e = 235$ MPa.

**On cherche.** La fréquence propre du bras haubané, la flèche maximale après l'arrêt, le coefficient dynamique et les contraintes maximales.

**Raisonnement.** Démonstration directe : la raideur vient du calcul statique par éléments finis, l'amplitude de la conservation de l'énergie, puis tous les efforts sont multipliés par le coefficient dynamique.

:::: calcul Le freinage du bras haubané
- [4] Raideur au bout, tirée du calcul statique : $k = F/\delta_{\text{st}} = 4\,905/1{,}586 \cdot 10^{-3} \approx 3{,}093 \cdot 10^{6}$ N/m.
- [3] Pulsation et fréquence propres :

  $$\omega_0 = \sqrt{\frac{k}{m_{\text{eq}}}} = \sqrt{\frac{3{,}093 \cdot 10^{6}}{508{,}9}} \approx 77{,}96 \text{ rad/s} \qquad f_0 = \frac{\omega_0}{2\pi} \approx 12{,}41 \text{ Hz}$$

- [4] À l'arrêt de la chaîne, la masse part de l'équilibre avec la vitesse $V$ ; l'énergie se conserve : $\frac{1}{2} m_{\text{eq}} V^2 = \frac{1}{2} k a^2$, d'où $a = V/\omega_0$.
- [3] Amplitude et flèche maximale :

  $$a = \frac{V}{\omega_0} = \frac{0{,}1333}{77{,}96} \approx 1{,}71 \cdot 10^{-3} \text{ m} \qquad \delta_{\max} = 1{,}586 + 1{,}71 \approx 3{,}30 \text{ mm}$$

- [4] Coefficient dynamique : $\varphi_{\text{dyn}} = \delta_{\max}/\delta_{\text{st}} = 1 + a/\delta_{\text{st}} \approx 2{,}078$ ; plus grand qu'au bras seul, car la flèche statique est plus petite.
- [4] Hauban : $T_{\max} = 2{,}078 \times 7\,289 \approx 15\,148$ N, $\sigma = 15\,148/113{,}1 \approx 133{,}9$ MPa.
- [4] Bras : $\sigma = 2{,}078 \times 3{,}29 \cdot 10^{6}/146{,}3 \cdot 10^{3} \approx 46{,}7$ MPa ; sans hauban, $1{,}624 \times 67{,}1 \approx 109{,}0$ MPa.
- [4] Petite vitesse, 2 m/min : $a \approx 0{,}43$ mm, $\varphi_{\text{dyn}} \approx 1{,}270$, hauban à $81{,}8$ MPa.
- [1] Résultat :

  $$\delta_{\max} \approx 3{,}30 \text{ mm} \qquad \sigma_{\text{hauban}} \approx 133{,}9 \text{ MPa} \qquad \frac{R_e}{\sigma_{\text{hauban}}} \approx 1{,}75$$

::::

**Conclusion.** Le hauban triple la raideur et porte la fréquence de 7,19 à 12,41 Hz. Au freinage, le coefficient dynamique monte à 2,078, mais la flèche et la contrainte du bras restent bien plus faibles qu'avant. Seul le hauban s'approche de la limite, avec une marge de 1,75.

:::

```python run
import math

LOAD = 4905.0                  # N
STATIC = 1.586e-3              # m, flèche du bras haubané (éléments finis)
MASS = 508.9                   # kg, masse équivalente
SPEEDS = {"grande vitesse": 8 / 60, "petite vitesse": 2 / 60}   # m/s
TIE_FORCE = 7289.0             # N
TIE_AREA = 113.1               # mm²
ARM_MOMENT = 3.29e6            # N.mm
ARM_MODULUS = 146.3e3          # mm3
YIELD = 235.0                  # MPa


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


stiffness = LOAD / STATIC
omega = math.sqrt(stiffness / MASS)
print(f"k = {fr(stiffness, 0)} N/m, omega0 = {fr(omega)} rad/s, f0 = {fr(omega / (2 * math.pi))} Hz")
for name, speed in SPEEDS.items():
    amplitude = speed / omega
    factor = 1 + amplitude / STATIC
    tie_stress = factor * TIE_FORCE / TIE_AREA
    arm_stress = factor * ARM_MOMENT / ARM_MODULUS
    print(f"{name} : a = {fr(amplitude * 1000)} mm, flèche max = {fr((STATIC + amplitude) * 1000)} mm,"
          f" coefficient = {fr(factor, 3)}")
    print(f"  hauban {fr(tie_stress, 1)} MPa (Re/sigma = {fr(YIELD / tie_stress)}), bras {fr(arm_stress, 1)} MPa")
```

![Exercice 7 : graphes exacts de la flèche du bout du bras v(t) (mm) après le blocage du frein en grande vitesse, de 0 à 0,4 s, vers le bas compté positif : sans hauban (orange), oscillation de 4,73 ± 2,95 mm, jusqu'à 7,68 mm, période 0,139 s ; avec hauban (bleu), oscillation de 1,586 ± 1,71 mm, jusqu'à 3,30 mm, période 0,081 s ; tirets : flèches statiques 4,73 et 1,586 mm](img/vib-hauban-choc.svg)

**Sur le graphe.**

- **Courbe orange.** Sans hauban, le bout oscille autour de 4,73 mm et descend jusqu'à 7,68 mm.
- **Courbe bleue.** Avec hauban, il oscille plus vite, autour de 1,586 mm, et ne dépasse pas 3,30 mm.
- **Tirets.** Les flèches statiques de chaque montage.
- **Interprétation.** Le coefficient dynamique grandit avec la raideur, mais la flèche et les efforts du bras baissent : il faut juger sur les valeurs maximales, pas sur le coefficient seul.

# Ce qu'il faut retenir

- Une structure élastique qui porte une masse vibre à ses fréquences propres, qui ne dépendent que de sa raideur et de sa masse.
- Oscillateur à un degré de liberté, sans amortissement :
  - $\boldsymbol{m\,u'' + k\,u = 0}$
  - $\boldsymbol{\omega_0 = \sqrt{k/m}, \quad f_0 = \omega_0/(2\pi)}$
- Console chargée au bout :
  - $\boldsymbol{k = 3\,E\,I/L^3}$
  - $\boldsymbol{m_{\text{eq}} = M_0 + \tfrac{33}{140}\,\mu L}$
- Contrôle rapide, si la poutre est légère devant la charge :
  - $\boldsymbol{f_0 \approx \sqrt{g/\delta_{\text{st}}}/(2\pi)}$
- Le quotient de Rayleigh d'une forme approchée majore toujours $\omega_1^2$ :
  - $\boldsymbol{\omega_1^2 \leq \int EI\varphi''^2\,dx \,/\, (\int \mu\varphi^2\,dx + M_0\varphi(L)^2)}$
- Éléments finis : matrice de masse consistante $\mu\ell/420\,[156\ \ldots]$ ou concentrée $\mu\ell/2$ sur les translations, puis :
  - $\boldsymbol{\det([K] - \omega^2[M]) = 0}$
- Seules les premières fréquences d'un maillage sont justes ; chaque résultat se compare à une solution analytique.
- Image mentale : le bras de la potence chargé, frappé au maillet, qui monte et descend sept fois par seconde.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Fréquence d'une masse sur un ressort | $\omega_0 = \sqrt{k/m}$, $f_0 = \omega_0/(2\pi)$ | Les formules |
| Raideur d'une console au bout | $k = 3EI/L^3$, ou $F/\delta$ du fil 2 | Exemple travaillé |
| Tenir compte de la masse de la poutre | $m_{\text{eq}} = M_0 + \frac{33}{140}\mu L$ | Exemple travaillé |
| Contrôler vite une fréquence | $f_0 \approx \sqrt{g/\delta_{\text{st}}}/(2\pi)$ | Exemple travaillé |
| Majorer la première fréquence | quotient de Rayleigh $R(\varphi)$ | Exercice 2 |
| Calculer l'effet d'un arrêt brusque | amplitude $V/\omega_0$, coefficient $1 + V/(\omega_0\,\delta_{\text{st}})$ | Exercice 3 |
| Fréquences par éléments finis | $[M_e]$ consistante, $\det([K] - \lambda[M]) = 0$ | Exercice 6 |
| Référence exacte d'une console avec masse | équation aux fréquences en $\beta L$, dichotomie | Exercice 6 |
| Trouver la fréquence d'une masse sur une console | $f_0 = \sqrt{g/\delta_{\text{st}}}/(2\pi)$ | Exercice 1 |
| Éviter une résonance | $r = f_{\text{exc}}/f_0$ hors de 0,8 à 1,25, amplification $1/\lvert 1 - r^2 \rvert$ | Exercice 4 |
| Estimer une fréquence avec une forme simple | Rayleigh, $\varphi = x(L - x)$ : $\omega_1^2 \leq 120 E I/(\mu L^4)$ | Exercice 5 |
| Juger un choc sur une structure raidie | $\varphi_{\text{dyn}} = 1 + V/(\omega_0\,\delta_{\text{st}})$, comparer les maxima | Exercice 7 |

# Ressources et liens

- [YouTube — vibrations libres d'un système masse-ressort, pulsation propre](https://www.youtube.com/results?search_query=vibrations+libres+masse+ressort+pulsation+propre+cours)
- [YouTube — vibrations des poutres en flexion, poutre console, modes propres](https://www.youtube.com/results?search_query=vibrations+poutre+console+modes+propres+flexion)
- [YouTube — consistent and lumped mass matrix, beam element, finite element](https://www.youtube.com/results?search_query=consistent+lumped+mass+matrix+beam+element+finite+element)
- [B. Bergeot — vibrations des systèmes continus, poutre encastrée-libre (diaporama)](https://baptistebergeotacademic.github.io/AcademicWebsite/documents/Diaporama_Vibrations_SytemesContinus_v1.pdf)
- [T. Haukaas (UBC) — matrices de masse des éléments de barre et de poutre](https://civil-terje.sites.olt.ubc.ca/files/2024/02/Mass-Matrix-for-Truss-and-Frame-Elements.pdf)
- [Catalogue STAD des poutrelles IPE (moments quadratiques, masses linéiques)](https://www.stad.fr/types-profils-ipe)
- [Palan électrique à chaîne GIS LP 500 — caractéristiques techniques (vitesses de levage)](https://manualslib.fr/manual/507830/Gis-Lp-500.html?page=24)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
