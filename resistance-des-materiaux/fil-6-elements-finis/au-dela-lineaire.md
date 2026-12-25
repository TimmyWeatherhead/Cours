---
id: Timmy-RDM-ELF-DLIN-001
titre: Au-delà du linéaire, plasticité, effet P-Δ et méthode de Newton-Raphson
niveau: expert
classe: BAC+5
tags: [ingenieur, MEC242, plasticité, moment plastique, facteur de forme, rotule plastique, analyse limite, effet P-Δ, non-linéarité géométrique, Newton-Raphson]
metiers: [Conception mécanique et calcul]
ordre: 6
resume: Un calcul classique suppose que l'acier revient toujours à sa forme et que la structure bouge peu. Ce cours regarde ce qui se passe quand ces deux hypothèses tombent. On y calcule la charge qui fait vraiment s'effondrer un bras de levage, l'effet d'une charge sur un poteau qui penche, et ce qui reste dans une pièce après une surcharge. On y apprend aussi la méthode par étapes qu'utilisent les logiciels de calcul.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [éléments finis plans](elements-finis-plans.md), [flambement](../fil-4-stabilite-energie/flambement.md), [contraintes en flexion](../fil-2-flexion/contraintes-flexion.md) · **Sert à** : dernier cours de la matière ; pour continuer, l'[annuaire des sites de résistance des matériaux](../parcours/ressources.md)

> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · unité MEC242 « Mécanique non linéaire des structures » (3e année) ; bloc BC02 « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes » (plasticité des poutres, moment plastique, analyse limite, non-linéarité géométrique, méthode de Newton-Raphson)

**À la fin de ce cours, vous saurez :**

- calculer ce qui reste d'un allongement ou d'un cintrage après relâchement (exercices 1 et 5) ;
- calculer un moment plastique et un facteur de forme (exercice 2) ;
- dire si l'effet P-Δ compte pour un poteau (exercice 3) ;
- trouver la charge limite d'une poutre avec ses rotules plastiques (exercice 4) ;
- résoudre un problème non linéaire par la méthode de Newton-Raphson (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les deux hypothèses du calcul linéaire

Depuis le premier cours de la matière, chaque calcul repose sur deux hypothèses. Le cours sur les [hypothèses de la poutre](../fil-1-bases/hypotheses-modele-poutre.md) les a posées :

- le matériau est **élastique linéaire** : $\sigma = E\,\varepsilon$, loi de Hooke ;
- les déplacements sont **petits** : on écrit l'équilibre sur la forme initiale de la structure.

Avec ces deux hypothèses, tout est proportionnel : deux fois plus de charge donne deux fois plus de contrainte et de flèche. C'est ce qui permet la superposition et le système $[K]\{U\} = \{F\}$ des cours d'éléments finis.

Ce cours regarde ce qui se passe quand l'une ou l'autre tombe. On parle alors de calcul **non linéaire**.

::: facile
Jusqu'ici, tout était proportionnel.
2 fois plus de charge, 2 fois plus de contrainte.
Cela suppose 2 choses.
Le matériau reste élastique.
La structure bouge peu.
Ce cours lève ces 2 hypothèses.
:::

## Au-delà de la limite élastique : la plasticité

Le bras de la potence, un IPE 180, travaille à 67,1 MPa sous la charge du palan ([contraintes en flexion](../fil-2-flexion/contraintes-flexion.md)). Si l'on chargeait 3,5 fois plus, ses fibres extrêmes atteindraient $R_e = 235$ MPa.

Le bras ne rompt pas pour autant. L'acier S235 est **ductile** : au-delà de $R_e$, il s'allonge à contrainte presque constante (le palier de l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md)). Les fibres plastifiées passent le relais aux fibres voisines. Quand toute la section est plastifiée, elle forme une **rotule plastique**.

::: facile
Au-delà de 235 MPa, l'acier s'allonge sans porter plus.
La pièce porte encore sa charge.
Les fibres voisines prennent le relais.
Quand toute la section est plastifiée, elle tourne comme une charnière.
C'est la **rotule plastique**.
:::

## Quand la déformée change l'équilibre : l'effet P-Δ

Le poteau de la potence porte le bras en tête. Sous le moment du bras, sa tête se déplace d'environ 14,1 mm vers le bras ([énergie et Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md)). Le bras de levier de la charge au pied passe alors de $a$ à $a + \delta$ : le moment au pied grandit.

On appelle **effet P-Δ** ce supplément de moment créé par une charge verticale $P$ sur une structure déplacée de $\Delta$. C'est une **non-linéarité géométrique** : l'équilibre s'écrit sur la forme déformée, comme au cours sur le [flambement](../fil-4-stabilite-energie/flambement.md).

::: facile
La tête du poteau se déplace un peu.
La charge s'éloigne donc un peu du pied.
Le moment au pied grandit un peu.
C'est l'**effet P-Δ**.
Près de la charge critique, il devient énorme.
:::

## Résoudre un problème non linéaire

Sans proportionnalité, on ne résout plus $[K]\{U\} = \{F\}$ en une fois. On cherche les déplacements $u$ qui annulent un **résidu** $R(u)$, l'écart entre efforts intérieurs et efforts extérieurs.

La **méthode de Newton-Raphson** le fait par étapes : à chaque itération, on remplace la courbe $R(u)$ par sa tangente, on résout ce problème linéaire, et l'on recommence. Les logiciels d'éléments finis non linéaires, comme code_aster, fonctionnent ainsi.

::: facile
Il faut résoudre par étapes.
On devine une solution.
On la corrige avec la tangente.
On recommence jusqu'à une erreur presque nulle.
C'est la méthode de **Newton-Raphson**.
:::

```mermaid
flowchart TB
    A["Calcul linéaire<br/>[K]{U} = {F}"] --> B["Matériau :<br/>σ atteint Re"]
    A --> C["Géométrie :<br/>grands déplacements"]
    B --> D["Moment plastique<br/>Mpl = Wpl Re"]
    D --> E["Rotule plastique,<br/>charge limite"]
    C --> F["Effet P-Δ<br/>δ ≈ δ₀ / (1 − P/Pcr)"]
    E --> G["Résidu R(u) = 0"]
    F --> G
    G --> H["Newton-Raphson"]
```

> **À retenir** : une section d'acier porte jusqu'au moment plastique $M_{pl} = W_{pl}\,R_e$, soit 1,137 fois le moment élastique pour l'IPE 180. Une compression amplifie les déplacements d'environ $1/(1 - P/P_{cr})$. On résout ces problèmes par la méthode de Newton-Raphson.

# Les formules

## La loi élastique parfaitement plastique

Pour l'acier de construction, on idéalise la courbe de l'essai de traction par deux droites : la droite de Hooke jusqu'à $R_e$, puis un **palier** horizontal. C'est la loi **élastique parfaitement plastique** ([David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), p. 10](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf)). Elle néglige l'écrouissage, ce qui va dans le sens de la sécurité.

$$\sigma = E\,\varepsilon \ \text{ si } |\varepsilon| \leq \varepsilon_e \qquad \sigma = \pm R_e \ \text{ si } |\varepsilon| > \varepsilon_e \qquad \varepsilon_e = \frac{R_e}{E}$$

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa, $R_e = 235$ MPa.
- **Méthode.** Déformation à la limite élastique : $\varepsilon_e = R_e/E = 235/210\,000$.
- **Résultat.** $\varepsilon_e \approx 1{,}12 \times 10^{-3} = 1{,}12$ ‰.
- **Interprétation.** Le palier du S235 dure bien au-delà : l'allongement à la rupture vaut $A = 26$ %, plus de 200 fois $\varepsilon_e$.

![Loi élastique parfaitement plastique du S235, graphe exact de σ en MPa en fonction de ε en ‰ : droite de pente E jusqu'à ε_e ≈ 1,12 ‰ et R_e = 235 MPa, puis palier à 235 MPa jusqu'à 10 ‰ ; une décharge depuis 6 ‰ suit une droite parallèle à la droite élastique (tirets violets) et laisse une déformation permanente de 4,88 ‰](img/nl-loi-elastoplastique.svg)

Une décharge suit une droite de pente $E$. La déformation plastique reste : c'est la **déformation permanente**. Depuis $\varepsilon = 6$ ‰, il reste $6 - 1{,}12 = 4{,}88$ ‰.

::: demonstration La déformation permanente après décharge

**Données.** La loi élastique parfaitement plastique ; une déformation maximale $\varepsilon_{\max} > \varepsilon_e$, puis un relâchement complet.

**On cherche.** La déformation $\varepsilon_p$ qui reste quand la contrainte est revenue à 0.

**Raisonnement.** Démonstration directe : on écrit la droite de décharge, de pente $E$, qui part du palier.

:::: calcul Droite de décharge
- [3] La décharge part du point $(\varepsilon_{\max}, R_e)$, avec la pente $E$ :

  $$\sigma = R_e - E\,(\varepsilon_{\max} - \varepsilon)$$

- [4] On cherche $\varepsilon$ quand $\sigma = 0$ : $E\,(\varepsilon_{\max} - \varepsilon_p) = R_e$.
- [4] On divise par $E > 0$ : la déformation rendue vaut $R_e/E = \varepsilon_e$.
- [1] Résultat :

  $$\varepsilon_p = \varepsilon_{\max} - \frac{R_e}{E}$$

::::

**Conclusion.** La déformation permanente, sans unité, est la déformation maximale moins la déformation élastique.

**Source.** [David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), p. 10](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf).

:::

## Moment élastique et moment plastique

On garde l'hypothèse de Navier-Bernoulli : la section reste plane, donc la déformation varie linéairement avec $y$, $\varepsilon = -\kappa\,y$, où $\kappa$ est la **courbure** de la ligne moyenne. Seule la contrainte cesse d'être linéaire quand $|\varepsilon|$ dépasse $\varepsilon_e$.

Deux moments marquent les étapes, avec le **module plastique** $W_{pl}$ :

$$M_{el} = W_{el}\,R_e \qquad M_{pl} = W_{pl}\,R_e$$

::: demonstration Le moment plastique d'une section symétrique

**Données.** Section symétrique par rapport à l'axe $(G, \vec{z})$, d'aire $S$, fléchie par un moment $M_{fz} < 0$ (le haut tendu, comme le bras à l'encastrement) ; loi élastique parfaitement plastique ; $N = 0$.

**On cherche.** Le moment quand la section est entièrement plastifiée.

**Raisonnement.** Démonstration directe : on écrit la contrainte $\sigma(y)$ dans la section plastifiée. L'effort normal et le moment fléchissant sont des intégrales de cette contrainte.

:::: calcul Moment plastique d'une section symétrique
- [3] Section entièrement plastifiée : la fonction $\sigma(y)$ vaut $+R_e$ au-dessus d'une droite $y = y_p$ (fibres tendues) et $-R_e$ en dessous. On note $S_t$ et $S_c$ les aires tendue et comprimée.
- [3] L'effort normal est l'intégrale de la contrainte sur la section ; il doit être nul :

  $$N = \int_S \sigma\,dS = R_e\,S_t - R_e\,S_c = 0$$

- [4] On divise par $R_e > 0$ : $S_t = S_c$. Or $S_t + S_c = S$, donc $S_t = S_c = S/2$.
- [4] L'**axe neutre plastique** partage l'aire en deux moitiés égales. Pour une section symétrique, c'est l'axe $(G, \vec{z})$, donc $y_p = 0$.
- [3] Par définition du torseur de cohésion, le moment fléchissant est $M_{fz} = -\int_S y\,\sigma\,dS$ ; c'est cette définition qui donne $\sigma = -M_{fz}\,y/I_{Gz}$ en élasticité. On coupe l'intégrale en deux :

  $$M_{fz} = -R_e\int_{y > 0} y\,dS + R_e\int_{y < 0} y\,dS$$

- [4] Sur la moitié basse, $y < 0$, donc $\int_{y<0} y\,dS = -\int_{y<0} |y|\,dS$ ; les deux termes ont le même signe.
- [3] On pose $W_{pl} = \int_S |y|\,dS$, somme des moments statiques des deux demi-sections par rapport à l'axe neutre :

  $$M_{fz} = -R_e\,W_{pl}$$

- [1] Résultat, en valeur absolue :

  $$M_{pl} = W_{pl}\,R_e \qquad W_{pl} = \int_S |y|\,dS$$

::::

**Conclusion.** Une section symétrique entièrement plastifiée porte le moment $M_{pl} = W_{pl}\,R_e$, en N·mm avec $W_{pl}$ en mm³ et $R_e$ en MPa. $W_{pl}$ est la somme des moments statiques des deux demi-sections.

**Source.** [Philippe Bouillard, *Flexion plastique*, ULB (université libre de Bruxelles), diapositives 5, 6 et 11](https://homepages.ulb.ac.be/~pbouilla/cours/II-13-flexionplastique.pdf).

:::

**Ce que cela représente.**

- **Données.** IPE 180 : $W_{el} = 146{,}3$ cm³ et $W_{pl} = 166{,}4$ cm³ (catalogue Stad ; ArcelorMittal donne 146 et 166 cm³, arrondis) ; $R_e = 235$ MPa.
- **Méthode.** $M_{el} = 146\,300 \times 235$ et $M_{pl} = 166\,400 \times 235$, en N·mm.
- **Résultat.** $M_{el} = 34\,380\,500$ N·mm $\approx 34{,}38$ kN·m ; $M_{pl} = 39\,104\,000$ N·mm $\approx 39{,}10$ kN·m.
- **Interprétation.** Entre les deux, la section est **partiellement plastifiée** : les semelles plastifient d'abord, l'âme ensuite.

![Section du bras en IPE 180 dessinée à l'échelle sans ses congés et contrainte normale σ sur la hauteur, même échelle verticale ; moments calculés avec les modules du catalogue, congés compris : 1. au moment élastique M_el = 34,38 kN·m, σ linéaire, ±235 MPa sur les fibres extrêmes ; 2. section partiellement plastifiée, semelles plastifiées, cœur élastique jusqu'à ±82 mm ; 3. au moment plastique M_pl = 39,10 kN·m, +235 MPa sur toute la moitié haute (traction), −235 MPa sur la moitié basse](img/nl-section-ipe.svg)

Les contraintes sont dessinées dans le **sens réel** du bras à l'encastrement : traction en haut, compression en bas, car $M_{fz} < 0$.

## Le facteur de forme

Le rapport des deux moments ne dépend que de la forme de la section : c'est le **facteur de forme**.

$$f = \frac{M_{pl}}{M_{el}} = \frac{W_{pl}}{W_{el}}$$

**Ce que cela représente.**

- **Données.** IPE 180 : $W_{pl} = 166{,}4$ cm³, $W_{el} = 146{,}3$ cm³ ; rectangle : $W_{pl} = b\,h^2/4$, $W_{el} = b\,h^2/6$ (exercice 2).
- **Méthode.** IPE : $f = 166{,}4/146{,}3$ ; rectangle : $f = (b h^2/4)/(b h^2/6) = 6/4$.
- **Résultat.** $f \approx 1{,}137$ pour l'IPE 180 ; $f = 1{,}5$ pour le rectangle.
- **Interprétation.** L'IPE met sa matière loin de l'axe. Elle travaille déjà beaucoup en élastique : il reste peu de réserve plastique ([Philippe Bouillard, *Flexion plastique*, ULB (université libre de Bruxelles), diapositives 7 à 9](https://homepages.ulb.ac.be/~pbouilla/cours/II-13-flexionplastique.pdf)).

Entre $M_{el}$ et $M_{pl}$, le moment dépend de la courbure. Pour un rectangle, avec $\kappa_{el}$ la courbure au début de la plastification :

$$M = M_{pl}\left(1 - \frac{1}{3}\left(\frac{\kappa_{el}}{\kappa}\right)^2\right) \quad \text{pour } \kappa \geq \kappa_{el}$$

::: demonstration La relation moment-courbure du rectangle

**Données.** Un rectangle $b \times h$ en acier élastique parfaitement plastique ; une courbure $\kappa \geq \kappa_{el}$ ; des déformations linéaires dans la hauteur.

**On cherche.** Le moment $M$ en fonction de $\kappa$.

**Raisonnement.** Démonstration directe : on trouve la hauteur du cœur élastique, puis on intègre la contrainte en deux morceaux.

:::: calcul Relation moment-courbure du rectangle
- [4] Le cœur élastique s'arrête à la demi-hauteur $y_e$ où $\kappa\,y_e$ atteint $\varepsilon_e$. Au début de la plastification, $\kappa_{el}\,h/2 = \varepsilon_e$.
- [3] On égale les deux expressions de $\varepsilon_e$ :

  $$y_e = \frac{h}{2}\,\frac{\kappa_{el}}{\kappa}$$

- [4] La fonction $|\sigma(y)|$ vaut $R_e\,y/y_e$ pour $0 \leq y \leq y_e$ (loi de Hooke) et $R_e$ pour $y_e \leq y \leq h/2$ (palier) ; la section est symétrique, on double la moitié haute.
- [3] Le moment est l'intégrale de $y\,|\sigma|$ sur la section, avec $dS = b\,dy$ :

  $$|M| = 2\,b\left(\int_0^{y_e} \frac{R_e\,y^2}{y_e}\,dy + \int_{y_e}^{h/2} R_e\,y\,dy\right)$$

- [4] Primitives de $y^2$ et de $y$ : $y^3/3$ et $y^2/2$. On les évalue aux bornes :

  $$|M| = 2\,b\,R_e\left(\frac{y_e^2}{3} + \frac{h^2}{8} - \frac{y_e^2}{2}\right)$$

- [4] On réduit : $2\,(y_e^2/3 - y_e^2/2) = -y_e^2/3$, d'où $|M| = b\,R_e\,(h^2/4 - y_e^2/3)$.
- [4] On met $M_{pl} = b\,h^2\,R_e/4$ en facteur, puis on remplace $y_e^2 = (h^2/4)(\kappa_{el}/\kappa)^2$ :

  $$|M| = M_{pl}\left(1 - \frac{4\,y_e^2}{3\,h^2}\right)$$

- [1] Résultat, pour $\kappa \geq \kappa_{el}$ :

  $$M = M_{pl}\left(1 - \frac{1}{3}\left(\frac{\kappa_{el}}{\kappa}\right)^2\right)$$

::::

**Conclusion.** Le moment, en N·mm, tend vers $M_{pl}$ quand la courbure grandit.

**Source.** [Philippe Bouillard, *Flexion plastique*, ULB (université libre de Bruxelles), diapositives 17 et 18](https://homepages.ulb.ac.be/~pbouilla/cours/II-13-flexionplastique.pdf).

:::

**Ce que cela représente.**

- **Données.** Section rectangulaire, courbure $\kappa$ supérieure à $\kappa_{el}$, la courbure de début de plastification.
- **Méthode.** Pour $\kappa = 4\,\kappa_{el}$ : $M/M_{el} = 1{,}5 \times (1 - 1/(3 \times 16))$.
- **Résultat.** $M/M_{el} \approx 1{,}469$, déjà 98 % de $M_{pl}$.
- **Interprétation.** $M$ tend vers $M_{pl}$ sans l'atteindre : on prend $M_{pl}$ comme valeur limite, que la section approche à des courbures modérées.

![Relation moment-courbure, graphe exact de M / M_el en fonction de κ / κ_el de 0 à 8 : droite élastique jusqu'à 1 ; rectangle en violet, qui tend vers 1,5 ; IPE 180 sans congés en bleu, qui tend vers 1,138 ; à κ = 4 κ_el, 1,469 pour le rectangle et 1,131 pour l'IPE](img/nl-moment-courbure.svg)

## La rotule plastique et la charge limite

Quand une section atteint $M_{pl}$, sa courbure peut croître sans que le moment augmente. Elle se comporte comme une **rotule plastique** : une articulation qui transmet le moment constant $M_{pl}$. Une structure qui a assez de rotules devient un **mécanisme** et s'effondre : la charge correspondante est la **charge limite**.

On la trouve par la **méthode cinématique**. On imagine le mécanisme et on lui donne une petite rotation $\theta$. Puis on égale le travail de la charge au travail dissipé dans les rotules. Pour une console de longueur $L$ chargée au bout :

$$F_{pl}\,L\,\theta = M_{pl}\,\theta \qquad F_{pl} = \frac{M_{pl}}{L}$$

**Ce que cela représente.**

- **Données.** Bras console de $L = 2\,000$ mm, $M_{pl} = 39\,104\,000$ N·mm ; une seule rotule, à l'encastrement.
- **Méthode.** On remplace dans la formule : $F_{pl} = 39\,104\,000/2\,000$.
- **Résultat.** $F_{pl} = 19\,552$ N $\approx 19{,}55$ kN.
- **Interprétation.** Le bras est isostatique : une rotule suffit à le rendre mécanisme. Une poutre hyperstatique de degré $n$ en demande en général $n + 1$.

::: demonstration La charge limite d'une console

**Données.** Une console de longueur $L$, encastrée en A, chargée par $F$ en B ; une rotule plastique en A, qui transmet $M_{pl}$.

**On cherche.** La charge $F_{pl}$ pour laquelle le mécanisme se met en route.

**Raisonnement.** Démonstration directe : on égale les deux travaux, puis on vérifie que le moment reste admissible partout.

:::: calcul Travaux dans le mécanisme de la console
- [4] La console tourne en bloc d'un petit angle $\theta$ autour de A : B descend de $L\,\theta$.
- [3] Le travail de la charge est égal au travail dissipé dans la rotule :

  $$F_{pl}\,L\,\theta = M_{pl}\,\theta$$

- [4] On divise les deux membres par $L\,\theta > 0$ : $F_{pl} = M_{pl}/L$. C'est une borne supérieure.
- [3] Sous cette charge, l'équilibre donne le moment à la distance $x$ de A :

  $$|M_{fz}(x)| = F_{pl}\,(L - x) \leq F_{pl}\,L = M_{pl}$$

- [4] Le moment ne dépasse $M_{pl}$ nulle part : c'est aussi une borne inférieure. La valeur est donc exacte.
- [1] Résultat :

  $$F_{pl} = \frac{M_{pl}}{L}$$

::::

**Conclusion.** La charge limite de la console est $M_{pl}/L$, en newtons si $M_{pl}$ est en N·mm et $L$ en mm.

**Source.** [Tomasz Wierzbicki, *Plastic Analysis of Plates and Shells*, MIT, p. 9 et 14](https://ocw.mit.edu/courses/2-081j-plates-and-shells-spring-2007/e39f5571cf7d939a84d9d284e128fc2a_analysis.pdf) pour les deux théorèmes et le travail d'une rotule. Le cas de la console est détaillé ici.

:::

![Analyse limite du bras de la potence, à l'échelle : bras AB de L = 2 m encastré en A ; rotule plastique en A, où le moment atteint M_pl = 39,10 kN·m ; le bras tourne en bloc d'un petit angle θ (agrandi), le bout B descend de L θ sous la charge limite F_pl = 19,55 kN](img/nl-mecanisme.svg)

Deux théorèmes encadrent la charge limite ([Tomasz Wierzbicki, *Plastic Analysis of Plates and Shells*, MIT, p. 9](https://ocw.mit.edu/courses/2-081j-plates-and-shells-spring-2007/e39f5571cf7d939a84d9d284e128fc2a_analysis.pdf)).

- **Méthode cinématique.** Elle donne une **borne supérieure** : un mécanisme mal choisi surestime la charge.
- **Méthode statique.** Elle donne une **borne inférieure** : toute répartition de moments en équilibre, avec $|M_{fz}| \leq M_{pl}$ partout, est sûre.

Pour les [poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md), on cherche le mécanisme qui donne la plus petite charge.

## L'effet P-Δ

Le poteau de hauteur $H$ porte en tête une compression $P$ et un moment $M_0$. Sous $M_0$ seul, sa tête se déplace de $\delta_0$ (premier ordre). La compression agit sur la forme déplacée. Elle ajoute un moment $P\,(\delta - y)$ dans chaque section : le déplacement grandit. Une bonne approximation du déplacement final est :

$$\delta \approx \frac{\delta_0}{1 - P/P_{cr}} \qquad M_A = P\,(a + \delta) \ \text{ au pied du poteau de la potence}$$

**Ce que cela représente.**

- **Données.** Poteau : $\delta_0 = F\,a\,H^2/(2\,E\,I) \approx 14{,}11$ mm ; $P = F = 4\,905$ N ; $P_{cr} \approx 857\,833$ N ([flambement](../fil-4-stabilite-energie/flambement.md)).
- **Méthode.** $P/P_{cr} = 4\,905/857\,833 \approx 0{,}0057$, puis $\delta \approx 14{,}11/(1 - 0{,}0057)$.
- **Résultat.** $\delta \approx 14{,}19$ mm, soit 0,6 % de plus qu'au premier ordre ; la formule exacte (exercice 3) donne aussi 14,19 mm.
- **Interprétation.** Le facteur $1/(1 - P/P_{cr})$ tend vers l'infini quand $P$ approche $P_{cr}$ : le flambement est la limite de l'effet P-Δ.

::: demonstration Le facteur d'amplification de l'effet P-Δ

**Données.** Un poteau de hauteur $H$, encastré en pied, libre en tête, de rigidité $E\,I$ ; un déplacement de tête $\delta_0$ sans compression ; $P_{cr} = \pi^2 E I/(4 H^2)$.

**On cherche.** Le déplacement de tête $\delta$ avec la compression $P < P_{cr}$.

**Raisonnement.** Démonstration directe : on calcule le déplacement ajouté par le moment $P\,(\delta - y)$. On suppose que la déformée a la forme du flambement : c'est la seule approximation.

:::: calcul Déplacement ajouté par la compression
- [3] Forme supposée de la déformée, nulle au pied avec sa pente, égale à $\delta$ en tête :

  $$y(x) = \delta\left(1 - \cos\frac{\pi x}{2H}\right)$$

- [3] Le moment ajouté dans la section $x$ vaut donc :

  $$P\,(\delta - y) = P\,\delta\cos\frac{\pi x}{2H}$$

- [3] Ce moment crée une déformée supplémentaire $y_P$, avec $E\,I\,y_P'' = P\,(\delta - y)$. On intègre deux fois, avec $y_P(0) = 0$ et $y_P'(0) = 0$ :

  $$y_P(x) = \frac{P\,\delta}{E\,I} \times \frac{4H^2}{\pi^2}\left(1 - \cos\frac{\pi x}{2H}\right)$$

- [4] En tête, $x = H$ et le cosinus est nul. On reconnaît $1/P_{cr}$ : $y_P(H) = \delta\,P/P_{cr}$.
- [3] Le déplacement total est la somme des deux :

  $$\delta = \delta_0 + \delta\,\frac{P}{P_{cr}}$$

- [4] On regroupe les termes en $\delta$ : $\delta\,(1 - P/P_{cr}) = \delta_0$. Comme $P < P_{cr}$, on peut diviser.
- [1] Résultat :

  $$\delta \approx \frac{\delta_0}{1 - P/P_{cr}}$$

::::

**Conclusion.** Le déplacement de tête, en mm, est multiplié par $1/(1 - P/P_{cr})$, un facteur sans unité.

**Source.** [*Stability of Elastic Structures*, leçon 9, MIT, p. 9 et 10](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/MIT2_080JF13_Lecture9.pdf) et [*Beam-Columns and Frame Behavior*, université d'État de l'Oregon, p. 17 et 18](https://web.engr.oregonstate.edu/~liujud/UDSS_3ed_Chp8draft.pdf), pour ce facteur sur deux modèles voisins. Le calcul pour ce poteau est détaillé ici.

:::

![Effet P-Δ sur le poteau de la potence, géométrie à l'échelle, déplacements multipliés par 20 : poteau AB de H = 3 m encastré en A, bras de a = 2 m, F = 4 905 N au bout ; position initiale en tirets ; la tête B se déplace de δ ≈ 14,19 mm vers le bras ; le bras de levier de F au pied passe de a à a + δ, d'où M_A = F (a + δ)](img/nl-pdelta.svg)

![Facteur d'amplification δ / δ₀, graphe exact en fonction de P / P_cr de 0 à 0,9 : formule exacte du poteau encastré-libre en bleu, approximation 1 / (1 − P / P_cr) en tirets orange ; à P / P_cr = 0,5, 2,03 et 2 ; poteau de la potence : P / P_cr ≈ 0,0057, δ / δ₀ ≈ 1,006 (point vert)](img/nl-amplification.svg)

Le poteau de la potence est très loin de sa charge critique : l'effet P-Δ y est négligeable. Il compte pour une barre élancée, comme la jambe de force du treillis du [flambement](../fil-4-stabilite-energie/flambement.md). Sa charge critique vaut 3,09 fois l'effort, soit $P/P_{cr} = 1/3{,}09 \approx 0{,}32$. Le facteur d'amplification y vaut $3{,}09/2{,}09 \approx 1{,}48$.

## Le résidu et la raideur tangente

Un problème non linéaire à une inconnue $u$ (déplacement, rotation) s'écrit comme l'annulation d'un **résidu** : efforts intérieurs moins efforts extérieurs.

$$R(u) = F_{int}(u) - F_{ext} = 0 \qquad K_t(u) = \frac{dR}{du}$$

**Ce que cela représente.**

- **Données.** Un ressort linéaire de raideur $k$ sous une force $F$ : $F_{int}(u) = k\,u$.
- **Méthode.** $R(u) = k\,u - F$ et $K_t = dR/du = k$.
- **Résultat.** $R(u) = 0$ donne $u = F/k$ en une fois : le problème est linéaire.
- **Interprétation.** La **raideur tangente** $K_t$ est la pente locale de $R$ ; elle change avec $u$ quand le problème est non linéaire. Avec $n$ inconnues, $\{R\}$ est un vecteur et $[K_t]$ une matrice.

## La méthode de Newton-Raphson

On part d'une estimation $u_i$, on remplace $R$ par sa tangente en $u_i$, et l'on prend pour $u_{i+1}$ le point où cette tangente s'annule :

$$u_{i+1} = u_i - \frac{R(u_i)}{K_t(u_i)}$$

::: demonstration L'itération de Newton-Raphson

**Données.** Un résidu $R$ dérivable ; une estimation $u_i$ ; une raideur tangente $K_t(u_i)$ non nulle.

**On cherche.** L'estimation suivante $u_{i+1}$.

**Raisonnement.** Démonstration directe : on remplace $R$ par sa tangente en $u_i$, puis on cherche où elle s'annule.

:::: calcul Itération de Newton-Raphson
- [3] Développement de Taylor de la fonction $R$ à l'ordre 1 autour de $u_i$, valable si $R$ est dérivable :

  $$R(u_i + \Delta u) \approx R(u_i) + K_t(u_i)\,\Delta u$$

- [4] On veut $R(u_i + \Delta u) = 0$ : on annule le second membre, $K_t(u_i)\,\Delta u = -R(u_i)$.
- [4] On divise par $K_t(u_i)$, supposé non nul : la tangente n'est pas horizontale.
- [4] On pose $u_{i+1} = u_i + \Delta u$. Avec $n$ inconnues, on résout de même $[K_t]\{\Delta u\} = -\{R\}$ par la méthode de Gauss.
- [1] Résultat :

  $$u_{i+1} = u_i - \frac{R(u_i)}{K_t(u_i)}$$

::::

**Conclusion.** L'itération donne $u_{i+1}$ dans l'unité de $u$ : mm pour un déplacement, radian pour une rotation.

**Source.** [Nam-Ho Kim, cours d'éléments finis non linéaires, chapitre 2, université de Floride, p. 10](https://mae.ufl.edu/nkim/egm6352/Chap2.pdf).

:::

**Ce que cela représente.**

- **Données.** Exemple sans unité : $r(\theta) = \theta - 0{,}8\sin\theta - 0{,}1$, départ $\theta_0 = 0$, avec $r'(\theta) = 1 - 0{,}8\cos\theta$.
- **Méthode.** $r(0) = -0{,}1$ et $r'(0) = 0{,}2$, donc $\theta_1 = 0 + 0{,}1/0{,}2$. Puis on recommence en $\theta_1$.
- **Résultat.** $\theta_1 = 0{,}5$ ; $\theta_2 \approx 0{,}4448$ ; $\theta_3 \approx 0{,}4427$ ; les résidus valent 0,1, puis $1{,}6 \times 10^{-2}$, $5{,}7 \times 10^{-4}$ et $7{,}1 \times 10^{-7}$.
- **Interprétation.** Près de la solution, le nombre de décimales justes double à chaque itération : la convergence est **quadratique**.

![Méthode de Newton-Raphson sur r(θ) = θ − 0,8 sin θ − 0,1, graphe exact de r en fonction de θ en rad de 0 à 0,6 : départ θ₀ = 0, la tangente (tirets orange) coupe l'axe en θ₁ = 0,5 ; la tangente en θ₁ donne θ₂ ≈ 0,4448 ; la solution θ* ≈ 0,4427 (point vert)](img/nl-newton.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\varepsilon_e$ | déformation à la limite élastique, $R_e/E$ | 1,12 ‰ pour le S235 |
| $W_{el}$, $W_{pl}$ | modules élastique et plastique de flexion (mm³ ou cm³) | 146,3 et 166,4 cm³ pour l'IPE 180 |
| $M_{el}$, $M_{pl}$ | moments élastique et plastique (N·mm ou kN·m) | 34,38 et 39,10 kN·m pour l'IPE 180 en S235 |
| $f$ | facteur de forme, $W_{pl}/W_{el}$ | 1,137 pour l'IPE 180, 1,5 pour un rectangle |
| $F_{pl}$ | charge limite (N) | 19,55 kN au bout du bras |
| $\delta_0$, $\delta$ | déplacement de tête au premier ordre et avec l'effet P-Δ (mm) | 14,11 et 14,19 mm pour le poteau |
| $P_{cr}$ | charge critique d'Euler (N) | 857,8 kN pour le poteau |
| $R(u)$, $K_t$ | résidu et raideur tangente | $k_\theta\,\theta - F(a\cos\theta + H\sin\theta)$, exercice 6 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Essai de traction :<br/>palier plastique"] --> N["Au-delà<br/>du linéaire"]
    B["Contraintes en flexion :<br/>67,1 MPa, Wel"] --> N
    C["Flambement :<br/>Pcr du poteau"] --> N
    D["Éléments finis :<br/>[K]{U} = {F}"] --> N
    N --> E["Calcul non linéaire<br/>en bureau d'études"]
```

Ce dernier cours réunit plusieurs fils :

- l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) a montré le palier plastique, idéalisé ici par la loi élastique parfaitement plastique ;
- les [contraintes en flexion](../fil-2-flexion/contraintes-flexion.md) ont donné $W_{el} = 146{,}3$ cm³ et 67,1 MPa dans le bras, et les [moments quadratiques](../fil-2-flexion/moments-quadratiques.md) les dimensions de l'IPE 180 ;
- les [critères de Tresca et von Mises](../fil-3-composees/criteres-tresca-von-mises.md) disent quand un état de contrainte quelconque plastifie ;
- le [flambement](../fil-4-stabilite-energie/flambement.md) a donné la charge critique du poteau, et l'[énergie de déformation](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) son déplacement de tête de 14,1 mm ;
- les [éléments finis de poutre](elements-finis-poutres.md) et les [éléments finis plans](elements-finis-plans.md) donnent le système linéaire que Newton-Raphson résout à chaque itération.

C'est le dernier cours de la matière. Pour aller plus loin, vers la plasticité en trois dimensions, les grands déplacements ou le contact, l'[annuaire des sites de résistance des matériaux](../parcours/ressources.md) recense cours et logiciels.

# Exemple travaillé

**Le bras de la potence est un IPE 180 en S235, de $L = 2$ m, encastré sur le poteau, chargé au bout. Sous la charge du palan, $F = 4\,905$ N, il travaille à 67,1 MPa. Quelle charge provoque la première plastification, puis l'effondrement ?**

Les modules viennent du catalogue Stad des profilés IPE, recoupé avec l'Orange Book d'ArcelorMittal : $W_{el} = 146{,}3$ cm³, $W_{pl} = 166{,}4$ cm³. On suppose le poteau rigide et le bras tenu latéralement (pas de déversement).

**Étape 1, la classe de la section.** La méthode plastique demande une section de **classe 1** : ses parois ne voilent pas avant la rotule (NF EN 1993-1-1, tableau `5.2`).

Dans ce tableau, $c$ est la largeur comprimée de la paroi, hors congé de rayon $r = 9$ mm, et $\varepsilon = \sqrt{235/R_e}$ (sans rapport avec la déformation) vaut 1 pour le S235. Pour la semelle en console, $c = (91 - 5{,}3 - 2 \times 9)/2 \approx 33{,}9$ mm :

$$\frac{c}{t_f} = \frac{33{,}9}{8} \approx 4{,}2 \leq 9\,\varepsilon = 9$$

Pour l'âme fléchie, $c = 180 - 2 \times 8 - 2 \times 9 = 146$ mm et $c/t_w = 146/5{,}3 \approx 27{,}5 \leq 72$ : l'IPE 180 en S235 est de classe 1.

**Étape 2, la première plastification.** Le moment est maximal à l'encastrement, $|M_{fz}| = F\,L$. Les fibres extrêmes atteignent $R_e$ quand $F\,L = M_{el}$ :

$$F_{el} = \frac{M_{el}}{L} = \frac{W_{el}\,R_e}{L} = \frac{146\,300 \times 235}{2\,000} \approx 17\,190 \text{ N}$$

C'est $17\,190/4\,905 \approx 3{,}50$ fois la charge du palan, c'est-à-dire $235/67{,}1$ : en élasticité, tout est proportionnel.

**Étape 3, la charge limite.** La rotule se forme à l'encastrement quand $F\,L = M_{pl}$ :

$$F_{pl} = \frac{M_{pl}}{L} = \frac{W_{pl}\,R_e}{L} = \frac{166\,400 \times 235}{2\,000} = 19\,552 \text{ N}$$

**Étape 4, la réserve plastique.** On divise la charge limite par la charge élastique :

$$\frac{F_{pl}}{F_{el}} = \frac{W_{pl}}{W_{el}} = \frac{166{,}4}{146{,}3} \approx 1{,}137$$

Le bras isostatique n'a qu'une section critique : sa réserve plastique est le seul facteur de forme, 13,7 %.

**Étape 5, la zone plastifiée.** Sous $F_{pl}$, $|M_{fz}(x)| = F_{pl}\,(L - x)$ dépasse $M_{el}$ près de l'encastrement. On résout $F_{pl}(L - x) \geq M_{el}$ ; on divise par $F_{pl} > 0$, puis on isole $x$ :

$$x \leq L\left(1 - \frac{M_{el}}{M_{pl}}\right)$$

Le rapport des moments est celui des modules, $M_{el}/M_{pl} = W_{el}/W_{pl}$, car $R_e$ se simplifie. Application numérique :

$$x \leq 2\,000 \times \left(1 - \frac{146{,}3}{166{,}4}\right) \approx 241{,}6 \text{ mm}$$

![Exemple travaillé, bras IPE 180 de 2 m chargé à F_pl = 19,55 kN : 1. le bras à l'échelle, encastré en A, rotule plastique en A, zone plastifiée sur 0,24 m (rouge) ; 2. graphe exact de |M_fz| = F (L − x) en kN·m : sous F = 4 905 N, 9,81 kN·m en A (tirets gris) ; sous F_pl, 39,10 kN·m en A (bleu) ; tirets orange M_el = 34,38 kN·m, tirets rouges M_pl = 39,10 kN·m ; le moment dépasse M_el pour x ≤ 0,24 m](img/nl-rotule-bras.svg)

**Sur le graphe.**

- **Droite grise.** Sous la charge du palan, le moment vaut 9,81 kN·m en A, loin de $M_{el}$.
- **Droite bleue.** À la charge limite, elle touche $M_{pl} = 39{,}10$ kN·m en A : la rotule s'y forme.
- **Zone rouge.** Sur 0,24 m, le moment dépasse $M_{el} = 34{,}38$ kN·m : les semelles y sont plastifiées.
- **Interprétation.** La plasticité reste localisée près de l'encastrement : le reste du bras est élastique.

**Étape 6, interpréter.** La charge limite vaut $19\,552/4\,905 \approx 3{,}99$ fois la charge du palan. Le dimensionnement élastique prenait $s = 3$, un choix pédagogique pour un appareil de levage. La marge réelle vis-à-vis de l'effondrement est donc de près de 4, tant que le bras ne déverse pas.

# Pièges classiques

> **Piège classique** : prendre le facteur de forme du rectangle pour un profilé. **Copie fautive :** « $F_{pl} = 1{,}5 \times 17{,}19 \approx 25{,}8$ kN pour le bras ». **Diagnostic :** 1,5 vaut pour un rectangle, pas pour un IPE. **Correction :** on lit $W_{pl}$ dans le catalogue. Le facteur vaut 1,137 et le bras porte 19,55 kN.

> **Piège n°2** : mal placer une rotule. **Copie fautive :** « exercice 4, rotules en A et à 1,5 m de A : $F_{pl} = 84{,}7$ kN ». **Diagnostic :** la méthode cinématique donne une borne supérieure ; ce mécanisme surestime la charge. **Correction :** on place la rotule sous la charge et l'on trouve 58,66 kN. On vérifie que $|M_{fz}| \leq M_{pl}$ partout.

> **Piège n°3** : appliquer la proportionnalité à l'effet P-Δ. **Copie fautive :** « 28,6 mm sous $P_{cr}/2$, donc 57,2 mm sous $P_{cr}$ ». **Diagnostic :** le problème n'est plus linéaire. **Correction :** on reprend la formule avec la nouvelle charge. À $P_{cr}$, le déplacement tend vers l'infini : le poteau flambe.

> **Piège n°4** : oublier le retour élastique. **Copie fautive :** « la tige a été tirée de 3 mm au-delà de $R_e$, elle garde 3 mm ». **Diagnostic :** la partie élastique est toujours rendue. **Correction :** on retire $R_e\,\ell/E \approx 1{,}12$ mm. Il reste 1,88 mm.

> **Piège n°5** : se tromper de signe dans Newton-Raphson. **Copie fautive :** « $r(0) = -0{,}1$ et $r'(0) = 0{,}2$, donc $\theta_1 = -0{,}5$ ». **Diagnostic :** on retranche $r/r'$, et $r(0)$ est négatif. **Correction :** $\theta_1 = 0 + 0{,}5 = 0{,}5$. On contrôle que le résidu diminue à chaque étape.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tirer une tige au-delà de la limite élastique, puis la relâcher

**Difficulté : 1/5**

**Énoncé.** Une tige d'essai en acier S235 ($E = 210\,000$ MPa, $R_e = 235$ MPa), longue de $\ell = 1\,000$ mm, suit la loi élastique parfaitement plastique. On la tire jusqu'à un allongement de 3 mm, puis on la relâche complètement.

1. Calculer la déformation à la limite élastique $\varepsilon_e$.
2. Donner la contrainte pour $\varepsilon = 0{,}5$ ‰, puis pour $\varepsilon = 3$ ‰.
3. Calculer l'allongement permanent après le relâchement.

**Solution**

1. **Limite élastique.** $\varepsilon_e = R_e/E \approx 1{,}119$ ‰, soit un allongement de 1,119 mm.
2. **Contraintes.** À 0,5 ‰, on est sur la droite de Hooke : $\sigma = 105$ MPa. À 3 ‰, on est sur le palier : $\sigma = 235$ MPa.
3. **Relâchement.** La décharge suit une droite de pente $E$ : la tige rend 1,119 ‰ et garde $\varepsilon_p \approx 1{,}881$ ‰, soit 1,88 mm d'allongement permanent.

::: demonstration

**Données.** $E = 210\,000$ MPa ; $R_e = 235$ MPa ; $\ell = 1\,000$ mm ; allongement maximal 3 mm, donc $\varepsilon_{\max} = 3$ ‰.

**On cherche.** $\varepsilon_e$, la contrainte en deux points de la courbe et la déformation permanente.

**Raisonnement.** Démonstration directe : on lit la loi élastique parfaitement plastique sur chacune de ses deux droites, puis on décharge par une droite parallèle à la droite de Hooke.

:::: calcul La tige tirée puis relâchée
- [4] Limite élastique : $\varepsilon_e = R_e/E$. Sous cette limite, $\sigma = E\,\varepsilon$ ; au-delà, $\sigma = R_e$.
- [3] Après le relâchement, il reste la déformation maximale moins la partie élastique :

  $$\varepsilon_p = \varepsilon_{\max} - \frac{R_e}{E} \qquad \Delta\ell_p = \varepsilon_p\,\ell$$

- [2] Limite élastique : $\varepsilon_e = 235/210\,000 \approx 1{,}119 \times 10^{-3}$. Sur 1 000 mm, la tige s'allonge de 1,119 mm avant de plastifier.
- [2] À $\varepsilon = 0{,}5$ ‰ $< \varepsilon_e$ : $\sigma = 210\,000 \times 0{,}5 \times 10^{-3} = 105$ MPa.
- [2] À $\varepsilon = 3$ ‰ $> \varepsilon_e$, on est sur le palier : $\sigma = 235$ MPa.
- [2] Allongement permanent : $\Delta\ell_p \approx 1{,}881 \times 10^{-3} \times 1\,000 \approx 1{,}88$ mm.
- [1] Résultat :

  $$\varepsilon_p \approx 3 - 1{,}119 = 1{,}881 \text{ ‰}$$

::::

**Conclusion.** La tige plastifie dès 1,119 ‰ ; tirée à 3 ‰, elle porte 235 MPa et garde 1,88 mm d'allongement permanent une fois relâchée.

:::

```python run
YOUNG = 210000.0       # MPa
YIELD = 235.0          # MPa
LENGTH = 1000.0        # mm
MAX_ELONGATION = 3.0   # mm
SMALL_STRAIN = 0.5e-3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def stress(strain):
    """Elastic perfectly plastic law (MPa)."""
    return max(-YIELD, min(YIELD, YOUNG * strain))


yield_strain = YIELD / YOUNG
max_strain = MAX_ELONGATION / LENGTH
permanent = max_strain - stress(max_strain) / YOUNG
print(f"epsilon_e = {fr(1000 * yield_strain, 3)} pour mille")
print(f"sigma(0,5 pour mille) = {fr(stress(SMALL_STRAIN))} MPa")
print(f"sigma(3 pour mille) = {fr(stress(max_strain))} MPa")
print(f"déformation permanente = {fr(1000 * permanent, 3)} pour mille")
print(f"allongement permanent = {fr(permanent * LENGTH, 2)} mm")
```

![Exercice 1, graphe exact de σ en MPa en fonction de ε en ‰ pour le S235 : droite de Hooke jusqu'à ε_e ≈ 1,119 ‰ et 235 MPa ; point à 0,5 ‰ et 105 MPa ; palier jusqu'à 3 ‰ ; décharge en tirets violets parallèle à la droite de Hooke, qui coupe l'axe en ε_p ≈ 1,881 ‰](img/nl-tige-decharge.svg)

**Sur le graphe.**

- **Droite bleue.** La tige suit Hooke jusqu'à 1,119 ‰ ; le point à 0,5 ‰ porte 105 MPa.
- **Palier.** De 1,119 à 3 ‰, la contrainte reste à 235 MPa : la tige s'allonge sans effort supplémentaire.
- **Tirets violets.** La décharge est parallèle à la droite de Hooke et laisse 1,881 ‰.
- **Interprétation.** Ce qui dépasse $\varepsilon_e$ ne revient pas : c'est l'allongement permanent mesuré après un essai de surcharge.

## Exercice 2 — Le facteur de forme calculé à la main

**Difficulté : 2/5**

**Énoncé.** On modélise l'IPE 180 sans ses congés de raccordement : hauteur $h = 180$ mm, largeur $b = 91$ mm, âme $t_w = 5{,}3$ mm, semelles $t_f = 8$ mm.

1. Démontrer que le facteur de forme d'un rectangle $b \times h$ vaut 1,5.
2. Calculer $W_{el}$ et $W_{pl}$ de l'IPE 180 sans congés, puis son facteur de forme.
3. Comparer au catalogue ($W_{el} = 146{,}3$ cm³, $W_{pl} = 166{,}4$ cm³).

**Solution**

1. **Rectangle.** $W_{el} = b\,h^2/6$, $W_{pl} = b\,h^2/4$, donc $f = 1{,}5$.
2. **IPE sans congés.** $W_{el} \approx 141{,}4$ cm³, $W_{pl} \approx 160{,}9$ cm³, $f \approx 1{,}138$.
3. **Catalogue.** Sans congés, $W_{el}$ et $W_{pl}$ sont 3,4 % et 3,3 % sous le catalogue : le facteur de forme, 1,137, ne change presque pas.

::: demonstration

**Données.** Rectangle $b \times h$ ; IPE 180 sans congés : $h = 180$ mm, $b = 91$ mm, $t_w = 5{,}3$ mm, $t_f = 8$ mm.

**On cherche.** $W_{el}$, $W_{pl}$ et $f = W_{pl}/W_{el}$ pour les deux sections.

**Raisonnement.** Démonstration directe : on calcule $W_{pl} = \int_S |y|\,dS$ avec les moments statiques des demi-sections. On calcule $W_{el} = I_{Gz}/v$ en soustrayant les vides du rectangle.

:::: calcul Modules du rectangle et de l'IPE
- [3] Rectangle : sur la moitié haute, une bande d'épaisseur $dy$ a l'aire $b\,dy$. Le moment statique de la demi-section vaut :

  $$\int_0^{h/2} b\,y\,dy = \frac{b}{2}\left(\frac{h}{2}\right)^2 = \frac{b\,h^2}{8}$$

- [4] Les deux moitiés donnent la même valeur : $W_{pl} = b\,h^2/4$. De plus, $W_{el} = (b\,h^3/12)/(h/2) = b\,h^2/6$.
- [4] On divise : $f = (b h^2/4) \times (6/(b h^2)) = 6/4 = 1{,}5$.
- [3] IPE : on retire au rectangle $b \times h$ les deux vides de largeur $(b - t_w)/2$ et de hauteur $h - 2\,t_f$ :

  $$I_{Gz} = \frac{b\,h^3 - (b - t_w)(h - 2\,t_f)^3}{12} \qquad W_{el} = \frac{I_{Gz}}{h/2}$$

- [3] Chaque semelle a son centre à $(h - t_f)/2$ de l'axe. Chaque demi-âme a l'aire $t_w (h - 2 t_f)/2$ et son centre à $(h - 2 t_f)/4$ :

  $$W_{pl} = b\,t_f\,(h - t_f) + \frac{t_w\,(h - 2\,t_f)^2}{4}$$

- [2] Moment quadratique :

  $$I_{Gz} = \frac{91 \times 180^3 - 85{,}7 \times 164^3}{12} \approx 12\,724\,508 \text{ mm}^4$$

- [2] Module élastique : $W_{el} \approx 12\,724\,508/90 \approx 141\,383$ mm³.
- [2] Module plastique : $91 \times 8 \times 172 = 125\,216$ et $5{,}3 \times 164^2/4 = 35\,637{,}2$, donc $W_{pl} \approx 160\,853$ mm³.
- [2] Écarts au catalogue : $(146{,}3 - 141{,}4)/146{,}3 \approx 3{,}4$ % et $(166{,}4 - 160{,}9)/166{,}4 \approx 3{,}3$ %.
- [1] Résultat :

  $$f_{\text{rect}} = 1{,}5 \qquad f_{\text{IPE}} = \frac{160\,853}{141\,383} \approx 1{,}138$$

::::

**Conclusion.** Le facteur de forme vaut 1,5 pour un rectangle et 1,138 pour l'IPE 180 sans congés ($W_{el} \approx 141{,}4$ cm³, $W_{pl} \approx 160{,}9$ cm³). Le catalogue, congés compris, donne 1,137. Le calcul à la main suffit donc pour le facteur de forme. Il donne des modules trop faibles de 3,3 à 3,4 %.

:::

```python run
import math

HEIGHT = 180.0             # mm
WIDTH = 91.0               # mm
WEB = 5.3                  # mm
FLANGE = 8.0               # mm
W_EL_CATALOGUE = 146.3e3   # mm3
W_PL_CATALOGUE = 166.4e3   # mm3


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


inner = HEIGHT - 2 * FLANGE
inertia = (WIDTH * HEIGHT ** 3 - (WIDTH - WEB) * inner ** 3) / 12
w_el = inertia / (HEIGHT / 2)
w_pl = WIDTH * FLANGE * (HEIGHT - FLANGE) + WEB * inner ** 2 / 4
rectangle_factor = (1 / 4) / (1 / 6)    # (b h^2 / 4) / (b h^2 / 6)
round_factor = 16 / (3 * math.pi)       # solid round bar
print(f"rectangle : f = {fr(rectangle_factor, 2)}")
print(f"rond plein : f = {fr(round_factor, 3)}")
print(f"IPE sans congés : I = {fr(inertia / 1e4, 1)} cm4")
print(f"Wel = {fr(w_el / 1e3, 1)} cm3, Wpl = {fr(w_pl / 1e3, 1)} cm3")
print(f"f sans congés = {fr(w_pl / w_el, 3)}, "
      f"catalogue = {fr(W_PL_CATALOGUE / W_EL_CATALOGUE, 3)}")
print(f"écarts : Wel {fr(100 * (1 - w_el / W_EL_CATALOGUE), 1)} %, "
      f"Wpl {fr(100 * (1 - w_pl / W_PL_CATALOGUE), 1)} %")
```

![Exercice 2, diagramme exact du facteur de forme f = W_pl / W_el : rond plein 16 / (3 π) ≈ 1,698 ; rectangle 1,5 ; IPE 180 sans congés 160,9 / 141,4 ≈ 1,138 ; IPE 180 du catalogue 166,4 / 146,3 ≈ 1,137 ; tirets rouges f = 1, aucune réserve plastique](img/nl-graphe-ex1.svg)

**Sur le graphe.**

- **Barres violette et verte.** Le rond plein (1,698) et le rectangle (1,5) gardent beaucoup de matière près de l'axe : grande réserve plastique.
- **Barres bleue et orange.** Les deux IPE sont à 1,138 et 1,137 : les congés changent les modules, presque pas leur rapport.
- **Interprétation.** Plus une section est efficace en élastique, plus sa réserve plastique est faible.

## Exercice 3 — L'effet P-Δ sur le poteau de la potence

**Difficulté : 3/5**

**Énoncé.** Le poteau de la potence est un tube 150 × 150 × 8 ($S = 4\,480$ mm², $I = 1\,490$ cm⁴, $v = 75$ mm) de $H = 3$ m, encastré en pied A. En tête B, le bras de $a = 2$ m porte $F = 4\,905$ N au bout C. On néglige le raccourcissement du poteau et la flexion du bras.

1. Écrire l'équation de la déformée du poteau sur la forme déplacée et en déduire le déplacement de tête $\delta$.
2. Comparer au premier ordre $\delta_0 = F\,a\,H^2/(2\,E\,I)$ et à l'approximation $\delta_0/(1 - P/P_{cr})$.
3. Calculer le moment au pied et la contrainte maximale ; comparer aux 50,5 MPa du cours sur la [flexion composée](../fil-3-composees/flexion-traction-deviee.md).

**Solution**

1. **Déformée.** $y(x) = (a + \delta)(1 - \cos k x)$ avec $k^2 = F/(E\,I)$, d'où $\delta = a\,(1/\cos kH - 1) \approx 14{,}19$ mm.
2. **Comparaison.** $\delta_0 \approx 14{,}11$ mm : amplification 1,0059 ; l'approximation donne 1,0058.
3. **Pied.** $M_A = F\,(a + \delta) \approx 9{,}880$ kN·m (+0,71 %) et $\sigma_{\max} \approx 50{,}8$ MPa au lieu de 50,5 MPa.

::: demonstration

**Données.** $E\,I = 210\,000 \times 1\,490 \times 10^4 = 3{,}129 \times 10^{12}$ N·mm² ; $H = 3\,000$ mm ; $a = 2\,000$ mm ; $F = 4\,905$ N ; $S = 4\,480$ mm² ; $v = 75$ mm ; $P_{cr} \approx 857\,833$ N.

**On cherche.** La déformée $y(x)$ du poteau, le déplacement de tête $\delta$, le moment au pied et la contrainte maximale.

**Raisonnement.** Démonstration directe : on couche le poteau, $\vec{x}$ du pied vers la tête et $\vec{y}$ vers le bras. On écrit le moment fléchissant sur la forme déplacée, puis on résout l'équation de la déformée comme au cours sur le [flambement](../fil-4-stabilite-energie/flambement.md).

:::: calcul Déplacement de tête avec l'effet P-Δ
- [4] On isole la partie II, de la coupure en $G(x\,;\,y)$ jusqu'au bout C du bras. Le bras reste presque horizontal : C est en $(H\,;\,a + \delta)$. La seule action extérieure est $-F\,\vec{x}$ en C.
- [3] Moment en $G$, avec $\overrightarrow{GC} = (H - x)\,\vec{x} + (a + \delta - y)\,\vec{y}$ et $\vec{y} \wedge \vec{x} = -\vec{z}$ :

  $$\overrightarrow{GC} \wedge (-F\,\vec{x}) = F\,(a + \delta - y)\,\vec{z}$$

- [3] C'est le moment fléchissant. La loi $E\,I\,y'' = M_{fz}$, divisée par $E\,I > 0$, s'écrit avec $k^2 = F/(E\,I)$ :

  $$y''(x) + k^2\,y(x) = k^2\,(a + \delta)$$

- [4] La constante $a + \delta$ est une solution. On lui ajoute $A\cos(k x) + B\sin(k x)$, solutions sans second membre.
- [4] Encastrement en A : $y(0) = 0$ donne $A = -(a + \delta)$ ; $y'(0) = B\,k = 0$ donne $B = 0$. Il reste $y(x) = (a + \delta)(1 - \cos k x)$.
- [4] En tête, $y(H) = \delta$ : $(a + \delta)(1 - \cos k H) = \delta$. On développe et l'on simplifie : $a\,(1 - \cos kH) = \delta\cos kH$.
- [3] On divise par $\cos kH > 0$ :

  $$\delta = a\left(\frac{1}{\cos kH} - 1\right)$$

- [3] Moment au pied et contrainte maximale de compression :

  $$M_A = F\,(a + \delta) \qquad \sigma_{\max} = \frac{F}{S} + \frac{M_A\,v}{I}$$

- [2] $(kH)^2 = 4\,905 \times 3\,000^2/(3{,}129 \times 10^{12}) \approx 0{,}014\,11$, donc $kH \approx 0{,}1188$ rad et $1/\cos kH - 1 \approx 0{,}007\,096$. D'où $\delta \approx 14{,}19$ mm.
- [2] Premier ordre : $\delta_0 = 4\,905 \times 2\,000 \times 3\,000^2/(2 \times 3{,}129 \times 10^{12}) \approx 14{,}11$ mm.
- [2] Rapport des valeurs non arrondies : $\delta/\delta_0 \approx 1{,}0059$. L'approximation donne $1/(1 - 4\,905/857\,833) \approx 1{,}0058$.
- [2] Pied : $M_A = 4\,905 \times 2\,014{,}19 \approx 9\,879\,600$ N·mm.
- [2] Contrainte : $4\,905/4\,480 + 9\,879\,600 \times 75/(1\,490 \times 10^4) \approx 1{,}09 + 49{,}73$ MPa.
- [1] Résultat :

  $$\delta \approx 14{,}19 \text{ mm} \qquad M_A \approx 9{,}880 \text{ kN·m} \qquad \sigma_{\max} \approx 50{,}8 \text{ MPa}$$

::::

**Conclusion.** Avec l'effet P-Δ, la tête du poteau se déplace de 14,19 mm au lieu de 14,11 mm (+0,59 %). Le moment au pied vaut 9,880 kN·m au lieu de 9,81 kN·m (+0,71 %). La contrainte maximale passe de 50,5 à 50,8 MPa. L'effet est négligeable pour ce poteau trapu.

:::

```python run
import math

YOUNG = 210000.0        # MPa
INERTIA = 1490e4        # mm4
AREA = 4480.0           # mm2
FIBRE = 75.0            # mm
HEIGHT = 3000.0         # mm
ARM = 2000.0            # mm
FORCE = 4905.0          # N


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


stiffness = YOUNG * INERTIA
p_cr = math.pi ** 2 * stiffness / (2 * HEIGHT) ** 2
kh = math.sqrt(FORCE / stiffness) * HEIGHT
delta = ARM * (1 / math.cos(kh) - 1)
delta_0 = FORCE * ARM * HEIGHT ** 2 / (2 * stiffness)
moment_foot = FORCE * (ARM + delta)
increase = 100 * (moment_foot / (FORCE * ARM) - 1)
print(f"kH = {fr(kh, 4)} rad, P/Pcr = {fr(FORCE / p_cr, 4)}")
print(f"delta = {fr(delta, 2)} mm, delta0 = {fr(delta_0, 2)} mm")
print(f"amplification exacte = {fr(delta / delta_0, 4)}, "
      f"approchée = {fr(1 / (1 - FORCE / p_cr), 4)}")
print(f"M pied = {fr(moment_foot / 1e6, 3)} kN.m (+{fr(increase, 2)} %)")
for name, moment in (("premier ordre", FORCE * ARM),
                     ("avec P-Delta", moment_foot)):
    sigma = FORCE / AREA + moment * FIBRE / INERTIA
    print(f"{name} : sigma max = {fr(sigma, 1)} MPa")
```

![Exercice 3, graphe exact du déplacement de tête δ du poteau en mm en fonction de la compression P en kN de 0 à 800 kN, moment en tête fixé à M₀ = 9,81 kN·m : premier ordre 14,11 mm (tirets gris) ; pour P = F = 4,9 kN, δ ≈ 14,19 mm (point orange) ; pour P = 428,9 kN, la moitié de P_cr, δ ≈ 28,6 mm ; asymptote en P_cr = 857,8 kN (tirets rouges)](img/nl-graphe-ex2.svg)

**Sur le graphe.**

- **Point orange.** La charge du palan, 4,9 kN, est tout près de l'axe : 14,19 mm, à peine plus que les 14,11 mm du premier ordre.
- **Point bleu.** Si la compression valait la moitié de $P_{cr}$, le déplacement doublerait : 28,6 mm.
- **Tirets rouges.** À $P_{cr} = 857{,}8$ kN, le déplacement tend vers l'infini : c'est le flambement.
- **Interprétation.** L'effet P-Δ et le flambement sont le même phénomène, vu loin et près de la charge critique.

## Exercice 4 — La charge limite d'une lisse encastrée et appuyée

**Difficulté : 3/5**

**Énoncé.** Une lisse d'atelier en IPE 180 de classe 1, en S235, de portée $L = 4$ m, est encastrée en A sur un poteau et simplement appuyée en B. Une charge $F$ est suspendue au milieu C. On prend les modules du catalogue : $M_{el} = 34{,}38$ kN·m et $M_{pl} = 39{,}10$ kN·m.

En élasticité, le calcul hyperstatique donne $|M_A| = 3\,F\,L/16$ à l'encastrement et $M_C = 5\,F\,L/32$ sous la charge.

1. Calculer la charge $F_{el}$ de première plastification.
2. Choisir le mécanisme d'effondrement et calculer la charge limite $F_{pl}$ par la méthode cinématique.
3. Vérifier par l'équilibre que le moment ne dépasse $M_{pl}$ nulle part, puis comparer $F_{pl}/F_{el}$ au facteur de forme.

**Solution**

1. **Première plastification.** Le moment est maximal en A ; $3\,F\,L/16 = M_{el}$ donne $F_{el} = 16\,M_{el}/(3\,L) \approx 45{,}84$ kN.
2. **Mécanisme.** Il faut deux rotules, en A et en C, car la poutre est hyperstatique de degré 1 : $F_{pl} = 6\,M_{pl}/L \approx 58{,}66$ kN.
3. **Vérification.** Sous $F_{pl}$, $M_A = -M_{pl}$ et $M_C = +M_{pl}$, et le moment varie linéairement entre les appuis : il ne dépasse $M_{pl}$ nulle part. $F_{pl}/F_{el} \approx 1{,}280$, contre 1,137 pour le facteur de forme : la redistribution des moments ajoute 12,5 %.

::: demonstration

**Données.** $L = 4\,000$ mm ; $M_{el} = 34\,380\,500$ N·mm ; $M_{pl} = 39\,104\,000$ N·mm ; A encastré, B sur appui simple, $F$ au milieu.

**On cherche.** $F_{el}$, $F_{pl}$ et le rapport des deux.

**Raisonnement.** Démonstration directe : on égale le plus grand moment élastique à $M_{el}$. Puis on écrit l'égalité des travaux sur le mécanisme à deux rotules, et on la contrôle par l'équilibre.

:::: calcul Charge limite de la lisse
- [4] Première plastification en A : $3\,F_{el}\,L/16 = M_{el}$, donc $F_{el} = 16\,M_{el}/(3\,L)$. Le moment en C vaut alors $5\,F_{el}\,L/32 = 5\,M_{el}/6$ : A plastifie seul.
- [4] Une rotule en A rend la poutre isostatique : ce n'est pas encore un mécanisme. Il en faut une seconde, là où le moment est ensuite maximal, sous la charge en C.
- [4] Mécanisme : A tourne de $\theta$, C descend de $L\,\theta/2$, la rotule C s'ouvre de $2\,\theta$. B, articulé, ne dissipe rien.
- [3] Le travail de la charge est égal au travail des rotules :

  $$F_{pl}\,\frac{L\,\theta}{2} = M_{pl}\,\theta + M_{pl}\,2\,\theta = 3\,M_{pl}\,\theta$$

- [4] On divise par $L\,\theta/2 > 0$ : $F_{pl} = 6\,M_{pl}/L$.
- [3] Contrôle par l'équilibre : le moment en C vaut $F\,L/4$, diminué de la moitié du moment d'encastrement :

  $$M_C = \frac{F_{pl}\,L}{4} - \frac{M_{pl}}{2} = \frac{3}{2}\,M_{pl} - \frac{1}{2}\,M_{pl} = M_{pl}$$

- [4] Entre A ($-M_{pl}$), C ($+M_{pl}$) et B (0), le moment est affine par morceaux : $|M| \leq M_{pl}$ partout. Le mécanisme est le bon.
- [2] $F_{el} = 16 \times 34\,380\,500/(3 \times 4\,000) \approx 45\,841$ N, et $M_C = 5 \times 34{,}38/6 \approx 28{,}65$ kN·m.
- [2] $F_{pl} = 6 \times 39\,104\,000/4\,000 = 58\,656$ N.
- [1] Résultat :

  $$F_{pl} \approx 58{,}66 \text{ kN} \qquad \frac{F_{pl}}{F_{el}} \approx 1{,}280$$

::::

**Conclusion.** La lisse plastifie en A sous 45,84 kN et s'effondre sous 58,66 kN, avec deux rotules en A et en C. La réserve de 28 % vient du facteur de forme (1,137) et de la redistribution du moment de A vers C (1,125).

:::

```python run
MOMENT_ELASTIC = 34.3805e6   # N.mm
MOMENT_PLASTIC = 39.104e6    # N.mm
SPAN = 4000.0                # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force_elastic = 16 * MOMENT_ELASTIC / (3 * SPAN)
force_plastic = 6 * MOMENT_PLASTIC / SPAN
mid_elastic = 5 * force_elastic * SPAN / 32
mid_plastic = force_plastic * SPAN / 4 - MOMENT_PLASTIC / 2
print(f"F_el = {fr(force_elastic / 1000, 2)} kN")
print(f"M_C sous F_el = {fr(mid_elastic / 1e6, 2)} kN.m")
print(f"F_pl = {fr(force_plastic / 1000, 2)} kN")
print(f"M_C sous F_pl = {fr(mid_plastic / 1e6, 2)} kN.m, "
      f"M_pl = {fr(MOMENT_PLASTIC / 1e6, 2)} kN.m")
print(f"réserve F_pl / F_el = {fr(force_plastic / force_elastic, 3)}")
print(f"facteur de forme = {fr(MOMENT_PLASTIC / MOMENT_ELASTIC, 3)}")
```

![Exercice 4 : 1. la lisse à l'échelle, encastrée en A, appuyée en B, F au milieu C ; mécanisme agrandi, rotules plastiques en A (θ) et en C (2θ), C descend de Lθ/2 ; 2. graphe exact du moment fléchissant en kN·m le long de la lisse : sous F_el = 45,84 kN (tirets orange), −34,38 en A et 28,65 en C ; sous F_pl = 58,66 kN (bleu), −39,10 en A et +39,10 en C ; tirets rouges ±M_pl](img/nl-lisse-mecanisme.svg)

**Sur le graphe.**

- **Tirets orange.** Sous $F_{el}$, A atteint $M_{el}$ alors que C n'est qu'à 28,65 kN·m : il reste de la réserve en travée.
- **Ligne bleue.** Sous $F_{pl}$, le moment touche $-M_{pl}$ en A et $+M_{pl}$ en C : les deux rotules sont formées.
- **Mécanisme.** La rotule C tourne deux fois plus que la rotule A, d'où le terme $2\,\theta$.
- **Interprétation.** Une poutre hyperstatique garde de la réserve après sa première rotule : le calcul élastique ne la voit pas.

## Exercice 5 — Le retour élastique d'un plat cintré

**Difficulté : 4/5**

**Énoncé.** On cintre un plat en S235 ($E = 210\,000$ MPa, $R_e = 235$ MPa) de section rectangulaire : hauteur $h = 60$ mm dans le plan de flexion, largeur $b = 10$ mm. On le fléchit sous un moment constant $M = 1{,}4\,M_{el}$, puis on relâche.

1. Calculer $M_{el}$, $M_{pl}$ et la courbure $\kappa_{el}$ de début de plastification.
2. Sous $M$, calculer la demi-hauteur $y_e$ du cœur élastique et la courbure $\kappa$, puis le rayon de cintrage.
3. Au relâchement, la section décharge élastiquement. Calculer la courbure résiduelle, le rayon final et la contrainte résiduelle sur la fibre extrême et en $y = y_e$.

**Solution**

1. **Seuils.** $M_{el} = b\,h^2\,R_e/6 = 1{,}410$ kN·m, $M_{pl} = 2{,}115$ kN·m ; $\kappa_{el} = 2\,\varepsilon_e/h \approx 3{,}730 \times 10^{-5}$ mm⁻¹, soit un rayon de 26,81 m.
2. **Sous charge.** $(\kappa_{el}/\kappa)^2 = 3\,(1 - M/M_{pl}) = 0{,}2$, d'où $y_e \approx 13{,}42$ mm et $\kappa \approx 8{,}341 \times 10^{-5}$ mm⁻¹, rayon 11,99 m.
3. **Après relâchement.** Le plat rend $M/(E\,I) = 1{,}4\,\kappa_{el}$ : il garde $\kappa_r \approx 0{,}836\,\kappa_{el} \approx 3{,}119 \times 10^{-5}$ mm⁻¹, rayon 32,06 m. Contraintes résiduelles : $-94$ MPa sur la fibre extrême tendue, $+87{,}9$ MPa en $y = y_e$.

::: demonstration

**Données.** $b = 10$ mm ; $h = 60$ mm ; $E = 210\,000$ MPa ; $R_e = 235$ MPa ; $M = 1{,}4\,M_{el}$ .

**On cherche.** Les rayons sous charge et après relâchement, et les contraintes résiduelles.

**Raisonnement.** Démonstration directe : on inverse la [relation moment-courbure](#la-relation-moment-courbure-du-rectangle) pour trouver $\kappa$. Puis on superpose une décharge élastique de moment $-M$.

:::: calcul Cintrage et retour élastique
- [4] Seuils : $M_{el} = b\,h^2\,R_e/6$, $M_{pl} = 1{,}5\,M_{el}$ et $\kappa_{el} = 2\,\varepsilon_e/h$, avec $\varepsilon_e = R_e/E$.
- [3] On isole la courbure dans la relation moment-courbure :

  $$\left(\frac{\kappa_{el}}{\kappa}\right)^2 = 3\left(1 - \frac{M}{M_{pl}}\right) \qquad y_e = \frac{h}{2}\,\frac{\kappa_{el}}{\kappa}$$

- [3] Au relâchement, le moment $-M$ s'ajoute en élastique. Il rend la courbure $M/(E\,I)$, d'où :

  $$\kappa_r = \kappa - \frac{M}{E\,I} \qquad \sigma_r(y) = \sigma(y) - \frac{M\,y}{I}$$

- [4] En élastique, $M_{el} = E\,I\,\kappa_{el}$. Avec $M = 1{,}4\,M_{el}$, la courbure rendue vaut $1{,}4\,\kappa_{el}$.
- [2] $M_{el} = 10 \times 60^2 \times 235/6 = 1\,410\,000$ N·mm et $M_{pl} = 2\,115\,000$ N·mm.
- [2] $\kappa_{el} = 2 \times 1{,}119 \times 10^{-3}/60 \approx 3{,}730 \times 10^{-5}$ mm⁻¹, soit un rayon de 26 809 mm.
- [2] Sous charge :

  $$\left(\frac{\kappa_{el}}{\kappa}\right)^2 = 3 \times \left(1 - \frac{1{,}4}{1{,}5}\right) = 0{,}2$$

- [2] $\kappa_{el}/\kappa = \sqrt{0{,}2} \approx 0{,}4472$, donc $y_e \approx 13{,}42$ mm et $\kappa \approx 8{,}341 \times 10^{-5}$ mm⁻¹ : rayon 11 989 mm.
- [2] Courbure rendue : $1{,}4 \times 3{,}730 \times 10^{-5} \approx 5{,}222 \times 10^{-5}$ mm⁻¹. Il reste $\kappa_r \approx 3{,}119 \times 10^{-5}$ mm⁻¹, soit $0{,}836\,\kappa_{el}$ : rayon 32 065 mm.
- [2] Fibre extrême tendue : $M\,v/I = 1{,}4\,R_e$, donc $\sigma_r = 235 - 329 = -94$ MPa.
- [2] En $y = y_e$ : $\sigma_r = 235 - 329 \times 13{,}42/30 \approx 87{,}9$ MPa. Au centre, $\sigma_r = 0$.
- [1] Résultat :

  $$\rho \approx 11{,}99 \text{ m sous charge} \qquad \rho_r \approx 32{,}06 \text{ m après relâchement}$$

::::

**Conclusion.** Cintré à 11,99 m sous $1{,}4\,M_{el}$, le plat revient à 32,06 m : il rend 63 % de sa courbure. Il garde des contraintes résiduelles de $-94$ MPa en peau et $+87{,}9$ MPa au bord du cœur élastique, qui s'équilibrent sans moment.

:::

```python run
import math

YOUNG = 210000.0     # MPa
YIELD = 235.0        # MPa
WIDTH = 10.0         # mm
HEIGHT = 60.0        # mm
LOAD_RATIO = 1.4     # M / M_el


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


inertia = WIDTH * HEIGHT ** 3 / 12
moment_elastic = WIDTH * HEIGHT ** 2 * YIELD / 6
moment_plastic = 1.5 * moment_elastic
moment = LOAD_RATIO * moment_elastic
curvature_elastic = 2 * (YIELD / YOUNG) / HEIGHT
ratio = math.sqrt(3 * (1 - moment / moment_plastic))   # kappa_el / kappa
core = HEIGHT / 2 * ratio
curvature = curvature_elastic / ratio
residual = curvature - moment / (YOUNG * inertia)
print(f"M_el = {fr(moment_elastic / 1e6, 3)} kN.m, "
      f"M_pl = {fr(moment_plastic / 1e6, 3)} kN.m")
print(f"y_e = {fr(core, 2)} mm")
print(f"rayon sous charge = {fr(1 / curvature / 1000, 2)} m")
print(f"courbure résiduelle = {fr(residual / curvature_elastic, 3)} "
      f"kappa_el")
print(f"rayon final = {fr(1 / residual / 1000, 2)} m")
print("contraintes résiduelles :")
for label, y in (("fibre extrême", HEIGHT / 2), ("y = y_e", core)):
    print(f"  {label} : {fr(YIELD - moment * y / inertia, 1)} MPa")
```

![Exercice 5, contraintes exactes dans la hauteur du plat de 60 mm, en MPa, même échelle verticale : 1. sous M = 1,4 M_el, cœur élastique jusqu'à y_e = ±13,42 mm, palier à ±235 MPa au-delà ; 2. décharge élastique, droite de ±329 MPa en peau ; 3. contraintes résiduelles, somme des deux : −94 MPa en peau tendue, +87,9 MPa en y = y_e, 0 au centre, rayon passé de 11,99 m à 32,06 m](img/nl-plat-cintre.svg)

**Sur le graphe.**

- **Diagramme 1.** Sous charge, la contrainte est linéaire dans le cœur de ±13,42 mm, puis plafonne à 235 MPa.
- **Diagramme 2.** Le relâchement retire une droite qui atteint $1{,}4 \times 235 = 329$ MPa en peau.
- **Diagramme 3.** La différence laisse $-94$ MPa en peau et $+87{,}9$ MPa au bord du cœur : la peau tendue finit comprimée.
- **Interprétation.** Pour obtenir un rayon donné, la plieuse doit cintrer plus fort que la cote visée, puis compter sur le retour élastique.

## Exercice 6 — Newton-Raphson sur un modèle à un degré de liberté

**Difficulté : 4/5**

**Énoncé.** On remplace le poteau souple par un modèle à **un degré de liberté**. Le poteau AB et le bras BC sont rigides et soudés en B. L'ensemble est articulé au pied A sur un ressort de rotation de raideur $k_\theta$. L'inconnue est la rotation $\theta$ de l'ensemble, en sens horaire.

![Exercice 6, montage du modèle à un degré de liberté, à l'échelle : poteau rigide de H = 3 m et bras rigide de a = 2 m soudés en B, articulés en A sur un ressort de rotation k_θ = 2 E I / H ≈ 2,086 × 10⁹ N·mm/rad ; F = 4 905 N au bout C ; l'ensemble tourne de θ en sens horaire (agrandi ici à 6°)](img/nl-montage-ex3.svg)

On choisit $k_\theta = 2\,E\,I/H$, avec $E\,I = 3{,}129 \times 10^{12}$ N·mm². Le modèle a ainsi le même déplacement de tête au premier ordre que le vrai poteau, 14,11 mm.

1. Écrire l'équilibre en grande rotation, le résidu $R(\theta)$ et la raideur tangente $K_t(\theta)$.
2. Donner la solution linéaire (petits déplacements, sans effet P-Δ).
3. Faire deux itérations de Newton-Raphson depuis $\theta_0 = 0$ ; donner les résidus et le déplacement de tête $H\sin\theta$.
4. Comparer à l'exercice 3 et à la charge critique du flambement.

**Solution**

1. **Équilibre.** $k_\theta\,\theta = F\,(a\cos\theta + H\sin\theta)$ ; $R(\theta) = k_\theta\,\theta - F\,(a\cos\theta + H\sin\theta)$ ; $K_t(\theta) = k_\theta - F\,(H\cos\theta - a\sin\theta)$.
2. **Linéaire.** $\theta = F\,a/k_\theta \approx 4{,}7028$ mrad, tête à 14,11 mm.
3. **Newton-Raphson.** $\theta_1 \approx 4{,}7362$ mrad, $R(\theta_1) \approx 110{,}3$ N·mm ; $\theta_2 \approx 4{,}7361$ mrad, résidu nul à l'arrondi près ; tête à 14,21 mm.
4. **Comparaison.** 14,21 mm contre 14,19 mm pour la poutre (+0,12 %) ; charge critique du modèle $k_\theta/H \approx 695{,}3$ kN, 19 % sous Euler.

::: demonstration

**Données.** $k_\theta = 2 \times 3{,}129 \times 10^{12}/3\,000 = 2{,}086 \times 10^9$ N·mm/rad ; $H = 3\,000$ mm ; $a = 2\,000$ mm ; $F = 4\,905$ N.

**On cherche.** La rotation $\theta$ qui annule le résidu, et le déplacement de tête.

**Raisonnement.** Démonstration directe : le principe fondamental de la statique (PFS), en moment autour de A sur la structure tournée, donne le résidu. Sa dérivée donne la raideur tangente. Puis on applique la formule de Newton-Raphson.

:::: calcul Newton-Raphson sur le modèle du poteau
- [4] Structure tournée de $\theta$ : B est en $(H\sin\theta\,;\,H\cos\theta)$, et C à la distance horizontale $a\cos\theta + H\sin\theta$ de A.
- [3] Le moment du ressort est égal à celui de $F$ autour de A :

  $$k_\theta\,\theta = F\,(a\cos\theta + H\sin\theta)$$

- [4] Résidu : $R(\theta) = k_\theta\,\theta - F\,(a\cos\theta + H\sin\theta)$.
- [3] On le dérive, avec $(\cos\theta)' = -\sin\theta$ et $(\sin\theta)' = \cos\theta$ :

  $$K_t(\theta) = k_\theta - F\,(H\cos\theta - a\sin\theta)$$

- [4] En $\theta = 0$ : $K_t(0) = k_\theta - F\,H$. Le terme $-F\,H$ est la **raideur géométrique** : la compression assouplit le poteau.
- [4] Solution linéaire : $\cos\theta \approx 1$ et l'on néglige $H\sin\theta$. Il reste $\theta = F\,a/k_\theta$.
- [3] Première itération depuis 0, où $R(0) = -F\,a$ :

  $$\theta_1 = \frac{F\,a}{k_\theta - F\,H}$$

- [3] Résidu en $\theta_1$ : on utilise $\cos\theta \approx 1 - \theta^2/2$ et $\sin\theta \approx \theta - \theta^3/6$. Les termes du premier degré s'annulent :

  $$R(\theta_1) \approx \frac{F\,a\,\theta_1^2}{2} + \frac{F\,H\,\theta_1^3}{6}$$

- [4] Charge critique du modèle : $K_t(0) = 0$ pour $F = k_\theta/H$ ([*Stability of Elastic Structures*, leçon 9, MIT, p. 9](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/MIT2_080JF13_Lecture9.pdf)).
- [2] $K_t(0) = 2{,}086 \times 10^9 - 14\,715\,000 = 2{,}071\,285 \times 10^9$ N·mm/rad, soit 0,71 % de moins que $k_\theta$.
- [2] Linéaire : $\theta = 9\,810\,000/(2{,}086 \times 10^9) \approx 4{,}7028 \times 10^{-3}$ rad, d'où $H\,\theta \approx 14{,}11$ mm.
- [2] Itération 1 : $\theta_1 = 9\,810\,000/(2{,}071\,285 \times 10^9) \approx 4{,}736\,19 \times 10^{-3}$ rad.
- [2] Résidu : $R(\theta_1) \approx 110{,}0 + 0{,}3 = 110{,}3$ N·mm, environ 89 000 fois moins qu'au départ.
- [2] Itération 2 : $\theta_2 = \theta_1 - 110{,}3/(2{,}071\,33 \times 10^9) \approx 4{,}736\,14 \times 10^{-3}$ rad. Le résidu tombe sous $10^{-6}$ N·mm.
- [2] Tête : $H\sin\theta_2 \approx 14{,}21$ mm. L'écart à la poutre, calculé sans arrondir, est de +0,12 %.
- [2] Charge critique : $k_\theta/H \approx 695\,333$ N, contre $P_{cr} \approx 857\,833$ N : $-18{,}9$ %.
- [1] Résultat :

  $$\theta \approx 4{,}7361 \times 10^{-3} \text{ rad} \qquad H\sin\theta \approx 14{,}21 \text{ mm}$$

::::

**Conclusion.** Newton-Raphson converge en deux itérations. Le résidu passe de $9{,}81 \times 10^6$ N·mm à 110,3 N·mm, puis à l'arrondi de la machine. La tête se déplace de 14,21 mm, à 0,12 % de la poutre exacte (14,19 mm). Le modèle rigide sous-estime la charge critique de 19 %, ce qui va dans le sens de la sécurité.

:::

```python run
import math

YOUNG_INERTIA = 3.129e12    # N.mm2
HEIGHT = 3000.0             # mm
ARM = 2000.0                # mm
FORCE = 4905.0              # N
SPRING = 2 * YOUNG_INERTIA / HEIGHT   # N.mm/rad
TOLERANCE = 1e-6            # N.mm
MAX_ITERATIONS = 10


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def residual(theta):
    """Spring moment minus load moment about the foot (N.mm)."""
    lever = ARM * math.cos(theta) + HEIGHT * math.sin(theta)
    return SPRING * theta - FORCE * lever


def tangent(theta):
    """Tangent stiffness dR/dtheta (N.mm/rad)."""
    slope = HEIGHT * math.cos(theta) - ARM * math.sin(theta)
    return SPRING - FORCE * slope


def newton_raphson(theta):
    """Iterate from theta until |R| < TOLERANCE."""
    for i in range(MAX_ITERATIONS):
        r = residual(theta)
        done = abs(r) < TOLERANCE
        shown = "< 0,000001" if done else f"= {fr(abs(r), 1)}"
        print(f"itération {i} : theta = {fr(1000 * theta, 5)} mrad, "
              f"|R| {shown} N.mm")
        if done:
            return theta
        theta -= r / tangent(theta)
    raise RuntimeError("Newton-Raphson n'a pas convergé")


print(f"linéaire : theta = {fr(1000 * FORCE * ARM / SPRING, 4)} mrad")
theta = newton_raphson(0.0)
print(f"tête : {fr(HEIGHT * math.sin(theta), 2)} mm")
print(f"charge critique du modèle = {fr(SPRING / HEIGHT / 1000, 1)} kN")
```

![Exercice 6, convergence de Newton-Raphson, diagramme exact en échelle logarithmique de |R| en N·mm : itération 0, 9,81 × 10⁶ N·mm ; itération 1, 110,3 N·mm ; itération 2, moins de 10⁻⁶ N·mm (arrondi de la machine) ; points violets : l'exemple des formules, de 0,1 à 7,1 × 10⁻⁷ en trois itérations](img/nl-graphe-ex3.svg)

**Sur le graphe.**

- **Barre 0.** Au départ, le résidu est tout le moment de la charge, $F\,a = 9{,}81 \times 10^6$ N·mm.
- **Barre 1.** Après une itération, il ne reste que 110,3 N·mm. La tangente en 0 contient déjà l'essentiel de l'effet P-Δ.
- **Barre 2.** Le résidu tombe à l'arrondi de la machine.
- **Points violets.** L'exemple fortement non linéaire des formules demande trois itérations : les exposants passent de −2 à −4 puis −7.
- **Interprétation.** La convergence quadratique fait de Newton-Raphson la méthode des logiciels d'éléments finis non linéaires.

**Décision : pour la potence, l'effet P-Δ est négligeable (moins de 1 %), et le bras garde une réserve de 3,99 avant l'effondrement plastique. Les méthodes de ce cours servent pour les structures élancées et pour les états limites ultimes, où l'on accepte la plasticité.**

## Exercice 7 — Le nœud aux trois tiges après une surcharge d'essai (exercice pivot : plastifier, relâcher, flamber)

**Difficulté : 5/5**

**Énoncé.** On reprend le nœud aux trois tiges du cours sur les éléments finis de barres. Les nœuds 1 (0 ; 0), 2 (1 000 ; 0) et 3 (2 000 ; 0) sont articulés au plafond. Le nœud 4 est en (1 000 ; −1 000), en mm.

Les trois tiges sont des ronds de 16 mm en S235 ($E = 210\,000$ MPa, $R_e = 235$ MPa), à loi élastique parfaitement plastique. Les tiges 1 et 3 sont inclinées à 45°, la tige 2 est verticale.

Lors d'un essai, un vérin mal réglé tire le nœud 4 vers le bas jusqu'à $F = 100$ kN, puis relâche complètement.

1. Calculer la charge $F_{el}$ de première plastification et la charge limite $F_{pl}$ du nœud.
2. Écrire le résidu $R(v)$ et la raideur tangente $K_t(v)$, puis résoudre $R(v) = 100$ kN par Newton-Raphson depuis $v_0 = 0$.
3. Calculer le déplacement résiduel et les efforts résiduels après le relâchement. La tige du milieu flambe-t-elle ?

![Exercice 7 : le nœud aux trois tiges à l'échelle : nœuds 1, 2, 3 articulés au plafond, à 1 000 mm l'un de l'autre ; nœud 4 à 1 000 mm sous le nœud 2, tiré vers le bas par un vérin jusqu'à F = 100 kN ; tiges Ø 16 mm en S235, tiges 1 et 3 inclinées à 45° (longueur 1 414,2 mm), tige 2 verticale (1 000 mm) ; v, déplacement vertical du nœud 4](img/nl-noeud-montage.svg)

**Rappel.** [Éléments finis, barres](elements-finis-barres.md) : une barre a la raideur $k = E S/\ell$. Inclinée d'un angle $\alpha$ sur la verticale, elle s'allonge de $v\cos\alpha$ et porte $N = k\,v\cos\alpha$. Elle apporte $k\cos^2\alpha$ à la raideur verticale du nœud.

**Rappel.** [Flambement](../fil-4-stabilite-energie/flambement.md) : une barre articulée à ses deux bouts, comprimée, flambe sous la charge critique d'Euler $P_{cr} = \pi^2 E I/\ell^2$ ; pour le rond de 16 mm de 1 000 mm, $P_{cr} \approx 6\,668$ N.

**Solution**

1. **Seuils.** La tige 2, celle qui se déforme le plus, plastifie la première : $F_{el} \approx 80{,}66$ kN pour $v = 1{,}119$ mm. Les tiges 1 et 3 plastifient à $v = 2{,}238$ mm : $F_{pl} = R_e S\,(1 + 2\cos 45°) \approx 114{,}07$ kN.
2. **Newton-Raphson.** $K_t(0) \approx 72\,079$ N/mm donne $v_1 \approx 1{,}3874$ mm, mais la tige 2 y est plastifiée : $R(v_1) \approx -11\,329$ N. Avec $K_t(v_1) \approx 29\,856$ N/mm, $v_2 \approx 1{,}7668$ mm et le résidu est nul. Efforts : $N_2 = 47\,250$ N (palier), $N_1 = N_3 \approx 37\,300$ N.
3. **Relâchement.** La décharge est élastique, de raideur 72 079 N/mm : le nœud remonte de 1,3874 mm et reste à $v_r \approx 0{,}379$ mm. Efforts résiduels : $N_2 \approx -11\,329$ N, $N_1 = N_3 \approx +8\,011$ N. La tige 2, allongée de 0,648 mm pour de bon, est comprimée par les deux autres à 1,70 fois sa charge d'Euler : elle flambe.

**Décision : après cette surcharge, on remplace la tige du milieu, qui a flambé au relâchement, et l'on contrôle les tiges 1 et 3, restées élastiques. Pour les essais suivants, on règle le vérin sous $F_{el} = 80{,}66$ kN : en dessous, tout revient à zéro.**

::: demonstration

**Données.** $S = \pi \times 16^2/4 \approx 201{,}1$ mm² ; $\ell_2 = 1\,000$ mm ; $\ell_1 = \ell_3 \approx 1\,414{,}2$ mm ; $\alpha = 45°$ ; $E = 210\,000$ MPa ; $R_e = 235$ MPa ; $F = 100\,000$ N ; $u_4 = 0$ par symétrie.

**On cherche.** $F_{el}$, $F_{pl}$, le déplacement $v$ sous 100 kN, puis l'état résiduel après relâchement.

**Raisonnement.** Démonstration directe : on écrit l'équilibre vertical du nœud, avec la loi élastique parfaitement plastique dans chaque tige. On le résout par Newton-Raphson, puis on superpose une décharge élastique de $-F$.

:::: calcul Le nœud plastifié puis relâché
- [4] Raideurs : $k_2 = E S/\ell_2$ et $k_1 = k_3 = E S/\ell_1$. Effort de plastification : $N_y = R_e S$.
- [4] Déformations : $\varepsilon_2 = v/\ell_2$ et $\varepsilon_1 = v\cos\alpha/\ell_1 = v\cos^2\alpha/\ell_2 = \varepsilon_2/2$. La tige 2 plastifie donc la première, à $v = \varepsilon_e\,\ell_2$.
- [3] Raideur élastique du nœud, charge de première plastification et charge limite :

  $$K = k_2 + 2\,k_1\cos^2\alpha \qquad F_{el} = K\,\varepsilon_e\,\ell_2 \qquad F_{pl} = N_y\,(1 + 2\cos\alpha)$$

- [3] Résidu, avec les efforts $N_i$ bornés à $\pm N_y$, et raideur tangente :

  $$R(v) = N_2(v) + 2\,N_1(v)\cos\alpha - F \qquad K_t = \frac{dR}{dv}$$

- [4] $K_t = K$ tant que tout est élastique. Quand la tige 2 est au palier, elle n'apporte plus de raideur : $K_t = 2\,k_1\cos^2\alpha$.
- [3] Décharge élastique : le nœud remonte de $F/K$, et chaque tige perd l'effort correspondant :

  $$v_r = v - \frac{F}{K} \qquad N_{2,r} = N_y - k_2\,\frac{F}{K} \qquad N_{1,r} = N_1 - k_1\cos\alpha\,\frac{F}{K}$$

- [2] $k_2 \approx 42\,223$ N/mm, $k_1 \approx 29\,856$ N/mm, $N_y \approx 47\,250$ N et $K \approx 72\,079$ N/mm.
- [2] $F_{el} \approx 72\,079 \times 1{,}119 \approx 80\,660$ N ; $F_{pl} \approx 47\,250 \times 2{,}414 \approx 114\,070$ N, atteinte à $v = 2{,}238$ mm.
- [2] Itération 1 : $v_1 = 100\,000/72\,079 \approx 1{,}3874$ mm. La tige 2 est au palier : $R(v_1) = 47\,250 + 29\,856 \times 1{,}3874 - 100\,000 \approx -11\,329$ N.
- [2] Itération 2 : $v_2 = 1{,}3874 + 11\,329/29\,856 \approx 1{,}7668$ mm. $R$ est affine sur cette branche, donc $R(v_2) = 0$.
- [2] Sous charge : $N_2 = 47\,250$ N et $N_1 = 29\,856 \times 0{,}7071 \times 1{,}7668 \approx 37\,300$ N, soit 185,5 MPa, encore élastique.
- [2] Après décharge : $v_r = 1{,}7668 - 1{,}3874 \approx 0{,}379$ mm ; $N_{2,r} \approx -11\,329$ N et $N_{1,r} \approx +8\,011$ N.
- [2] Contrôle de l'équilibre : $-11\,329 + 2 \times 8\,011 \times 0{,}7071 \approx 0$.
- [2] Comparaison à Euler : $11\,329/6\,668 \approx 1{,}70 > 1$. La tige 2 flambe au relâchement.
- [1] Résultat :

  $$v \approx 1{,}7668 \text{ mm sous 100 kN} \qquad N_{2,r} \approx -11\,329 \text{ N} \qquad P_{cr} \approx 6\,668 \text{ N}$$

::::

**Conclusion.** Newton-Raphson converge en deux itérations, car le résidu est affine par morceaux. Sous 100 kN, soit 88 % de la charge limite, le nœud porte la charge. Mais la tige du milieu garde 0,648 mm d'allongement permanent. Au relâchement, les tiges inclinées la compriment à 11,3 kN, 1,70 fois sa charge d'Euler : elle flambe.

:::

```python run
import math

YOUNG = 210000.0        # MPa
YIELD = 235.0           # MPa
DIAMETER = 16.0         # mm
LENGTH_MIDDLE = 1000.0  # mm
ANGLE = math.radians(45)
LOAD = 100000.0         # N
TOLERANCE = 1e-6        # N
MAX_ITERATIONS = 10


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = math.pi * DIAMETER ** 2 / 4
cos = math.cos(ANGLE)
stiff_middle = YOUNG * area / LENGTH_MIDDLE
stiff_side = YOUNG * area * cos / LENGTH_MIDDLE
yield_force = YIELD * area


def forces(v):
    """Axial forces (side, middle) in N, elastic perfectly plastic."""
    side = max(-yield_force, min(yield_force, stiff_side * v * cos))
    middle = max(-yield_force, min(yield_force, stiff_middle * v))
    return side, middle


def residual(v):
    """Internal forces minus load at the node (N)."""
    side, middle = forces(v)
    return middle + 2 * side * cos - LOAD


def tangent(v):
    """Tangent stiffness: a yielded rod brings nothing (N/mm)."""
    stiffness = 0.0
    if abs(stiff_middle * v) < yield_force:
        stiffness += stiff_middle
    if abs(stiff_side * v * cos) < yield_force:
        stiffness += 2 * stiff_side * cos ** 2
    return stiffness


elastic = stiff_middle + 2 * stiff_side * cos ** 2
first_yield = elastic * yield_force / stiff_middle
limit_load = yield_force * (1 + 2 * cos)
print(f"F_el = {fr(first_yield / 1000, 2)} kN, "
      f"F_pl = {fr(limit_load / 1000, 2)} kN")
v = 0.0
for i in range(MAX_ITERATIONS):
    r = residual(v)
    done = abs(r) < TOLERANCE
    print(f"itération {i} : v = {fr(v, 4)} mm, "
          f"R = {fr(0.0 if done else r)} N")
    if done:
        break
    v -= r / tangent(v)
side, middle = forces(v)
print(f"sous charge : N2 = {fr(middle)} N, N1 = N3 = {fr(side)} N")
drop = LOAD / elastic
middle_res = middle - stiff_middle * drop
side_res = side - stiff_side * cos * drop
inertia = math.pi * DIAMETER ** 4 / 64
critical = math.pi ** 2 * YOUNG * inertia / LENGTH_MIDDLE ** 2
print(f"résiduel : v = {fr(v - drop, 3)} mm")
print(f"N2 = {fr(middle_res)} N, N1 = N3 = {fr(side_res)} N")
print(f"P_cr = {fr(critical)} N, "
      f"rapport = {fr(-middle_res / critical, 2)}")
```

![Exercice 7, graphe exact de la force F en kN en fonction du déplacement v du nœud 4 en mm : droite élastique de pente 72 079 N/mm jusqu'à F_el = 80,66 kN (v = 1,119 mm), puis pente 29 856 N/mm jusqu'à F_pl = 114,07 kN (v = 2,238 mm), palier au-delà ; itérations de Newton-Raphson en orange, v₁ = 1,3874 mm puis v₂ = 1,7668 mm sous 100 kN ; décharge en tirets violets parallèle à la droite élastique, jusqu'à v_r = 0,379 mm ; tiges en encart : N₂ résiduel −11 329 N, P_cr = 6 668 N](img/nl-noeud-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Sa pente change deux fois : à 80,66 kN quand la tige 2 plastifie, à 114,07 kN quand les tiges 1 et 3 suivent.
- **Tirets orange.** La première tangente vise trop court, à 1,3874 mm ; la seconde, sur la bonne branche, tombe juste à 1,7668 mm.
- **Tirets violets.** La décharge garde la pente élastique et laisse 0,379 mm.
- **Interprétation.** Une surcharge entre $F_{el}$ et $F_{pl}$ ne provoque pas d'effondrement. Mais elle laisse des efforts résiduels ([David Roylance, *Yield and Plastic Flow*, MIT (Massachusetts Institute of Technology), p. 10 et 11](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf)), qu'il faut vérifier, ici au flambement.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une barre de section rectangulaire a un moment élastique de 10 kN·m. Quel est son moment plastique ?
2. Un acier plastifie à 1 ‰. On tire une tige à 4 ‰, puis on la relâche. Quelle déformation garde-t-elle ?
3. La compression d'un poteau vaut un quart de sa charge critique. Par combien l'effet P-Δ multiplie-t-il environ son déplacement ?
4. Une poutre encastrée aux deux bouts est chargée en son milieu. Combien de rotules plastiques faut-il pour qu'elle s'effondre ?
5. Cette question vient du cours sur le flambement. On double la longueur d'une barre articulée aux deux bouts. Que devient sa charge critique ?

**Solution**

1. **15 kN·m.** Le facteur de forme d'un rectangle vaut 1,5. À revoir : [Le facteur de forme](#le-facteur-de-forme).
2. **3 ‰.** La tige rend toujours sa partie élastique, 1 ‰. À revoir : [La loi élastique parfaitement plastique](#la-loi-elastique-parfaitement-plastique).
3. **Par 1,33 environ.** On divise 1 par trois quarts. À revoir : [L'effet P-Δ](#l-effet-p).
4. **Trois.** Une à chaque encastrement et une sous la charge. À revoir : [La rotule plastique et la charge limite](#la-rotule-plastique-et-la-charge-limite).
5. **Elle est divisée par 4.** Elle varie comme l'inverse du carré de la longueur. À revoir : [Flambement](../fil-4-stabilite-energie/flambement.md).

## L'essentiel

- Un calcul linéaire suppose un matériau élastique et de petits déplacements ; quand l'une des deux hypothèses tombe, le problème devient non linéaire.
- Après une surcharge, la pièce rend sa partie élastique et garde le reste :
  - $\boldsymbol{\varepsilon_p = \varepsilon_{\max} - R_e/E}$
- Loi élastique parfaitement plastique de l'acier :
  - $\boldsymbol{\sigma = E\,\varepsilon \text{ jusqu'à } \varepsilon_e = R_e/E, \text{ puis } \sigma = \pm R_e}$
- Moments élastique et plastique d'une section fléchie :
  - $\boldsymbol{M_{el} = W_{el}\,R_e}$
  - $\boldsymbol{M_{pl} = W_{pl}\,R_e \quad W_{pl} = \int_S |y|\,dS}$
- Facteur de forme, 1,5 pour un rectangle, environ 1,14 pour un IPE :
  - $\boldsymbol{f = W_{pl}/W_{el}}$
- Une section au moment plastique devient une rotule plastique. Assez de rotules forment un mécanisme. Pour une console chargée au bout :
  - $\boldsymbol{F_{pl} = M_{pl}/L}$
- Effet P-Δ, amplification des déplacements par la compression :
  - $\boldsymbol{\delta \approx \delta_0/(1 - P/P_{cr})}$
- Méthode de Newton-Raphson, avec le résidu et la raideur tangente :
  - $\boldsymbol{u_{i+1} = u_i - R(u_i)/K_t(u_i)}$
- En conception mécanique : réserve plastique des bâtis, vérification des poteaux élancés, calcul non linéaire par éléments finis.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la charge de première plastification | $M_{el} = W_{el}\,R_e$, puis $F_{el} = M_{el}/L$ | Exemple travaillé |
| Trouver la charge limite d'une console | $M_{pl} = W_{pl}\,R_e$, puis $F_{pl} = M_{pl}/L$ | Exemple travaillé |
| Calculer le module plastique d'un I | $W_{pl} = b\,t_f\,(h - t_f) + t_w\,(h - 2 t_f)^2/4$ | Exercice 2 |
| Estimer l'effet P-Δ | $\delta \approx \delta_0/(1 - P/P_{cr})$ | Les formules, exercice 3 |
| Calculer exactement la tête d'un poteau | $\delta = a\,(1/\cos kH - 1)$, $k^2 = P/(E\,I)$ | Exercice 3 |
| Résoudre $R(u) = 0$ | $u_{i+1} = u_i - R(u_i)/K_t(u_i)$ | Exercice 6 |
| Calculer une déformation permanente | $\varepsilon_p = \varepsilon_{\max} - R_e/E$ | Exercice 1 |
| Trouver la charge limite d'une poutre hyperstatique | travaux virtuels sur le mécanisme, $F_{pl} = 6\,M_{pl}/L$ pour la lisse | Exercice 4 |
| Calculer le retour élastique d'un cintrage | $\kappa_r = \kappa - M/(E\,I)$, $\sigma_r = \sigma - M\,y/I$ | Exercice 5 |
| Vérifier une structure après une surcharge | Newton-Raphson, puis décharge élastique et efforts résiduels | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Philippe Bouillard, *Flexion plastique*, université libre de Bruxelles (PDF)](https://homepages.ulb.ac.be/~pbouilla/cours/II-13-flexionplastique.pdf) : moment plastique, facteur de forme, moment-courbure, charge limite des poutres hyperstatiques.
- [David Roylance, *Yield and Plastic Flow*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/yield.pdf) : loi élastique parfaitement plastique, contraintes résiduelles.
- [Tomasz Wierzbicki, *Plastic Analysis of Plates and Shells*, MIT (PDF, en anglais)](https://ocw.mit.edu/courses/2-081j-plates-and-shells-spring-2007/e39f5571cf7d939a84d9d284e128fc2a_analysis.pdf) : les deux théorèmes de l'analyse limite.
- [*Stability of Elastic Structures*, leçon 9, MIT (PDF, en anglais)](https://ocw.mit.edu/courses/2-080j-structural-mechanics-fall-2013/MIT2_080JF13_Lecture9.pdf) : barre rigide sur ressort, facteur d'amplification.
- [*Beam-Columns and Frame Behavior*, université d'État de l'Oregon (PDF, en anglais, version de travail)](https://web.engr.oregonstate.edu/~liujud/UDSS_3ed_Chp8draft.pdf) : effets du second ordre dans les poteaux.
- [Nam-Ho Kim, éléments finis non linéaires, chapitre 2, université de Floride (PDF, en anglais)](https://mae.ufl.edu/nkim/egm6352/Chap2.pdf) : résidu, raideur tangente, Newton-Raphson.

## Vidéos et liens

- [Vidéo — Vincent Denoël : analyse plastique, partie 3](https://www.youtube.com/watch?v=mCtVUlHkyXg)
- [Vidéo — Stan Academy : facteur de forme du rectangle et du cercle (en anglais)](https://www.youtube.com/watch?v=hoW7hT29PIY)
- [Vidéo — Ronald Wagner : Newton-Raphson quand la raideur change (en anglais)](https://www.youtube.com/watch?v=_ftlNCGmFIc)
- [Vidéo — Enginyr2025 : l'effet P-Δ dans les poteaux (en anglais)](https://www.youtube.com/watch?v=r2Vw0b9WG68)
- [Stad — profilés IPE, caractéristiques](https://www.stad.fr/types-profils-ipe)
- [ArcelorMittal — Orange Book, profilés IPE](https://orangebook.arcelormittal.com/fr/node/6)
- [Cnam — diplôme d'ingénieur, spécialité mécanique, parcours structure](https://www.cnam.fr/formation/sciences/mecanique-theorique/diplome-dingenieur-specialite-mecanique-parcours-structure)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
