---
id: Timmy-RDM-ELF-DLIN-001
titre: Au-delà du linéaire, plasticité, effet P-Δ et méthode de Newton-Raphson
niveau: expert
classe: BAC+5
tags: [ingenieur, MEC242, plasticité, moment plastique, facteur de forme, rotule plastique, analyse limite, effet P-Δ, non-linéarité géométrique, Newton-Raphson]
ordre: 6
resume: Tous les cours précédents supposaient un matériau élastique et de petits déplacements. On lève ces deux hypothèses sur la potence. Plasticité de la flexion, moment élastique et moment plastique du bras en IPE 180 (Wpl = 166,4 cm³), facteur de forme 1,137, rotule plastique et charge limite 19,55 kN. Effet P-Δ sur le poteau, lien avec le flambement. Méthode de Newton-Raphson sur un modèle à un degré de liberté.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [éléments finis plans](elements-finis-plans.md), [flambement](../fil-4-stabilite-energie/flambement.md) (charge critique du poteau, 857,8 kN), [contraintes en flexion](../fil-2-flexion/contraintes-flexion.md) (67,1 MPa dans le bras) · **Sert à** : dernier cours de la matière ; pour continuer, l'[annuaire des sites de résistance des matériaux](../parcours/ressources.md)

> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · unité MEC242 « Mécanique non linéaire des structures » (3e année) ; bloc BC02 « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes » (plasticité des poutres, moment plastique, analyse limite, non-linéarité géométrique, méthode de Newton-Raphson)

# Ce que la notion représente

## Les deux hypothèses du calcul linéaire

Depuis le premier cours de la matière, chaque calcul repose sur deux hypothèses, posées au cours sur les [hypothèses de la poutre](../fil-1-bases/hypotheses-modele-poutre.md) :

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

Le bras ne casse pas pour autant. L'acier S235 est **ductile** : au-delà de $R_e$, il s'allonge à contrainte presque constante (le palier de l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md)). Les fibres plastifiées passent le relais aux fibres voisines, jusqu'à ce que toute la section soit plastifiée : elle forme alors une **rotule plastique**.

::: facile
Au-delà de 235 MPa, l'acier s'allonge sans porter plus.
Il tient encore.
Les fibres voisines prennent le relais.
Quand toute la section a cédé, elle tourne comme une charnière.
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
On recommence jusqu'à ce que l'erreur soit nulle.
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

> **À retenir** : au-delà du linéaire, une section d'acier porte jusqu'au moment plastique $M_{pl} = W_{pl}\,R_e$, 1,137 fois le moment élastique pour l'IPE 180 ; une compression amplifie les déplacements de $1/(1 - P/P_{cr})$ ; on résout ces problèmes par la méthode de Newton-Raphson.

# Les formules

## La loi élastique parfaitement plastique

Pour l'acier de construction, on idéalise la courbe de l'essai de traction par deux droites : la droite de Hooke jusqu'à $R_e$, puis un **palier** horizontal. C'est la loi **élastique parfaitement plastique**. Elle néglige l'écrouissage, ce qui va dans le sens de la sécurité.

$$\sigma = E\,\varepsilon \ \text{ si } |\varepsilon| \leq \varepsilon_e \qquad \sigma = \pm R_e \ \text{ si } |\varepsilon| > \varepsilon_e \qquad \varepsilon_e = \frac{R_e}{E}$$

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa, $R_e = 235$ MPa.
- **Méthode.** Déformation à la limite élastique : $\varepsilon_e = R_e/E = 235/210\,000$.
- **Résultat.** $\varepsilon_e \approx 1{,}12 \times 10^{-3} = 1{,}12$ ‰.
- **Interprétation.** Le palier du S235 dure bien au-delà : l'allongement à la rupture vaut $A = 26$ %, plus de 200 fois $\varepsilon_e$.

![Loi élastique parfaitement plastique du S235, graphe exact de σ en MPa en fonction de ε en ‰ : droite de pente E jusqu'à ε_e ≈ 1,12 ‰ et R_e = 235 MPa, puis palier à 235 MPa jusqu'à 10 ‰ ; une décharge depuis 6 ‰ suit une droite parallèle à la droite élastique (tirets violets) et laisse une déformation permanente de 4,88 ‰](img/nl-loi-elastoplastique.svg)

Une décharge suit une droite de pente $E$ : la déformation plastique reste, c'est la **déformation permanente**. Depuis $\varepsilon = 6$ ‰, il reste $6 - 1{,}12 = 4{,}88$ ‰.

## Moment élastique et moment plastique

On garde l'hypothèse de Navier-Bernoulli : la section reste plane, donc la déformation varie linéairement avec $y$, $\varepsilon = -\kappa\,y$, où $\kappa$ est la **courbure** de la ligne moyenne. Seule la contrainte cesse d'être linéaire quand $|\varepsilon|$ dépasse $\varepsilon_e$.

Deux moments marquent les étapes, avec le **module plastique** $W_{pl}$ :

$$M_{el} = W_{el}\,R_e \qquad M_{pl} = W_{pl}\,R_e$$

::: demonstration

**Données.** Section symétrique par rapport à l'axe $(G, \vec{z})$, d'aire $S$, fléchie par un moment $M_{fz} < 0$ (le haut tendu, comme le bras à l'encastrement) ; loi élastique parfaitement plastique ; $N = 0$.

**On cherche.** Le moment quand la section est entièrement plastifiée.

**Raisonnement.** Démonstration directe : on écrit la contrainte $\sigma(y)$ dans la section plastifiée, puis l'effort normal et le moment fléchissant comme intégrales de $\sigma$ sur la section.

:::: calcul Moment plastique d'une section symétrique
- [3] Section entièrement plastifiée : la fonction $\sigma(y)$ vaut $+R_e$ au-dessus d'une droite $y = y_p$ (fibres tendues) et $-R_e$ en dessous. On note $S_t$ et $S_c$ les aires tendue et comprimée.
- [4] L'effort normal est l'intégrale de la contrainte sur la section ; il doit être nul :

  $$N = \int_S \sigma\,dS = R_e\,S_t - R_e\,S_c = 0$$

- [4] On divise par $R_e > 0$ : $S_t = S_c$. Or $S_t + S_c = S$, donc $S_t = S_c = S/2$. L'**axe neutre plastique** partage l'aire en deux moitiés égales ; pour une section symétrique, c'est l'axe $(G, \vec{z})$, donc $y_p = 0$.
- [3] Par définition du torseur de cohésion, le moment fléchissant est $M_{fz} = -\int_S y\,\sigma\,dS$ ; c'est cette définition qui donne $\sigma = -M_{fz}\,y/I_{Gz}$ en élasticité. On coupe l'intégrale en deux :

  $$M_{fz} = -R_e\int_{y > 0} y\,dS + R_e\int_{y < 0} y\,dS$$

- [4] Sur la moitié basse, $y < 0$, donc $\int_{y<0} y\,dS = -\int_{y<0} |y|\,dS$ ; les deux termes ont le même signe.
- [3] On pose $W_{pl} = \int_S |y|\,dS$, somme des moments statiques des deux demi-sections par rapport à l'axe neutre :

  $$M_{fz} = -R_e\,W_{pl}$$

- [1] Résultat, en valeur absolue :

  $$M_{pl} = W_{pl}\,R_e \qquad W_{pl} = \int_S |y|\,dS$$

::::

**Conclusion.** Une section symétrique entièrement plastifiée porte le moment $M_{pl} = W_{pl}\,R_e$, en N·mm avec $W_{pl}$ en mm³ et $R_e$ en MPa ; $W_{pl}$ est la somme des moments statiques des deux demi-sections.

:::

**Ce que cela représente.**

- **Données.** IPE 180 : $W_{el} = 146{,}3$ cm³ et $W_{pl} = 166{,}4$ cm³ (catalogue Stad ; ArcelorMittal donne 146 et 166 cm³, arrondis) ; $R_e = 235$ MPa.
- **Méthode.** $M_{el} = 146\,300 \times 235$ et $M_{pl} = 166\,400 \times 235$, en N·mm.
- **Résultat.** $M_{el} = 34\,380\,500$ N·mm $\approx 34{,}38$ kN·m ; $M_{pl} = 39\,104\,000$ N·mm $\approx 39{,}10$ kN·m.
- **Interprétation.** Entre les deux, la section est **partiellement plastifiée** : les semelles cèdent d'abord, l'âme ensuite.

![Section du bras en IPE 180 dessinée à l'échelle sans ses congés et contrainte normale σ sur la hauteur, même échelle verticale ; moments calculés avec les modules du catalogue, congés compris : 1. au moment élastique M_el = 34,38 kN·m, σ linéaire, ±235 MPa sur les fibres extrêmes ; 2. section partiellement plastifiée, semelles plastifiées, cœur élastique jusqu'à ±82 mm ; 3. au moment plastique M_pl = 39,10 kN·m, +235 MPa sur toute la moitié haute (traction), −235 MPa sur la moitié basse](img/nl-section-ipe.svg)

Les contraintes sont dessinées dans le **sens réel** du bras à l'encastrement : traction en haut, compression en bas, car $M_{fz} < 0$.

## Le facteur de forme

Le rapport des deux moments ne dépend que de la forme de la section : c'est le **facteur de forme**.

$$f = \frac{M_{pl}}{M_{el}} = \frac{W_{pl}}{W_{el}}$$

**Ce que cela représente.**

- **Données.** IPE 180 : $W_{pl} = 166{,}4$ cm³, $W_{el} = 146{,}3$ cm³ ; rectangle : $W_{pl} = b\,h^2/4$, $W_{el} = b\,h^2/6$ (exercice 1).
- **Méthode.** IPE : $f = 166{,}4/146{,}3$ ; rectangle : $f = (b h^2/4)/(b h^2/6) = 6/4$.
- **Résultat.** $f \approx 1{,}137$ pour l'IPE 180 ; $f = 1{,}5$ pour le rectangle.
- **Interprétation.** L'IPE met sa matière loin de l'axe : elle travaille déjà beaucoup en élastique, et il reste peu de réserve plastique.

Entre $M_{el}$ et $M_{pl}$, le moment dépend de la courbure. Pour un rectangle, avec $\kappa_{el}$ la courbure au début de la plastification :

$$M = M_{pl}\left(1 - \frac{1}{3}\left(\frac{\kappa_{el}}{\kappa}\right)^2\right) \quad \text{pour } \kappa \geq \kappa_{el}$$

:::: calcul Relation moment-courbure du rectangle
- [3] Le cœur élastique s'arrête à la demi-hauteur $y_e$ où $|\varepsilon| = \kappa\,y_e$ atteint $\varepsilon_e$. Au début de la plastification, $\kappa_{el}\,h/2 = \varepsilon_e$. On égale les deux expressions de $\varepsilon_e$ :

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

**Ce que cela représente.**

- **Données.** Section rectangulaire, courbure $\kappa$ supérieure à $\kappa_{el}$, la courbure de début de plastification.
- **Méthode.** Pour $\kappa = 4\,\kappa_{el}$ : $M/M_{el} = 1{,}5\,(1 - 1/48)$.
- **Résultat.** $M/M_{el} \approx 1{,}469$, déjà 98 % de $M_{pl}$.
- **Interprétation.** $M$ tend vers $M_{pl}$ sans l'atteindre : on prend $M_{pl}$ comme valeur limite, que la section approche à des courbures modérées.

![Relation moment-courbure, graphe exact de M / M_el en fonction de κ / κ_el de 0 à 8 : droite élastique jusqu'à 1 ; rectangle en violet, qui tend vers 1,5 ; IPE 180 sans congés en bleu, qui tend vers 1,138 ; à κ = 4 κ_el, 1,469 pour le rectangle et 1,131 pour l'IPE](img/nl-moment-courbure.svg)

## La rotule plastique et la charge limite

Quand une section atteint $M_{pl}$, sa courbure peut croître sans que le moment augmente : elle se comporte comme une **rotule plastique**, une articulation qui transmet le moment constant $M_{pl}$. Une structure qui a assez de rotules pour devenir un **mécanisme** s'effondre : la charge correspondante est la **charge limite**.

On la trouve par la **méthode cinématique** : on imagine le mécanisme, on lui donne une petite rotation $\theta$, et l'on égale le travail de la charge au travail dissipé dans les rotules.

$$F_{pl}\,L\,\theta = M_{pl}\,\theta \qquad F_{pl} = \frac{M_{pl}}{L}$$

**Ce que cela représente.**

- **Données.** Bras console de $L = 2\,000$ mm, $M_{pl} = 39\,104\,000$ N·mm ; une seule rotule, à l'encastrement.
- **Méthode.** Le bout descend de $L\,\theta$ ; on divise les deux membres par $L\,\theta > 0$ : $F_{pl} = 39\,104\,000/2\,000$.
- **Résultat.** $F_{pl} = 19\,552$ N $\approx 19{,}55$ kN.
- **Interprétation.** Le bras est isostatique : une rotule suffit à le rendre mécanisme. Une poutre hyperstatique de degré $n$ en demande en général $n + 1$.

![Analyse limite du bras de la potence, à l'échelle : bras AB de L = 2 m encastré en A ; rotule plastique en A, où le moment atteint M_pl = 39,10 kN·m ; le bras tourne en bloc d'un petit angle θ (agrandi), le bout B descend de L θ sous la charge limite F_pl = 19,55 kN](img/nl-mecanisme.svg)

Deux théorèmes encadrent la charge limite. La méthode cinématique donne une **borne supérieure** : un mécanisme mal choisi surestime la charge. La méthode **statique** donne une **borne inférieure** : toute répartition de moments en équilibre, avec $|M_{fz}| \leq M_{pl}$ partout, est sûre. Pour les [poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md), on cherche le mécanisme qui donne la plus petite charge.

## L'effet P-Δ

Le poteau de hauteur $H$ porte en tête une compression $P$ et un moment $M_0$. Sous $M_0$ seul, sa tête se déplace de $\delta_0$ (premier ordre). La compression, agissant sur la forme déplacée, ajoute un moment $P\,(\delta - y)$ dans chaque section : le déplacement grandit. Une bonne approximation du déplacement final est :

$$\delta \approx \frac{\delta_0}{1 - P/P_{cr}} \qquad M_A = P\,(a + \delta) \ \text{ au pied du poteau de la potence}$$

**Ce que cela représente.**

- **Données.** Poteau : $\delta_0 = F\,a\,H^2/(2\,E\,I) \approx 14{,}11$ mm ; $P = F = 4\,905$ N ; $P_{cr} \approx 857\,833$ N ([flambement](../fil-4-stabilite-energie/flambement.md)).
- **Méthode.** $P/P_{cr} = 4\,905/857\,833 \approx 0{,}0057$, puis $\delta \approx 14{,}11/(1 - 0{,}0057)$.
- **Résultat.** $\delta \approx 14{,}19$ mm, soit 0,6 % de plus qu'au premier ordre ; la formule exacte (exercice 2) donne aussi 14,19 mm.
- **Interprétation.** Le facteur $1/(1 - P/P_{cr})$ explose quand $P$ approche $P_{cr}$ : le flambement est la limite de l'effet P-Δ.

![Effet P-Δ sur le poteau de la potence, géométrie à l'échelle, déplacements multipliés par 20 : poteau AB de H = 3 m encastré en A, bras de a = 2 m, F = 4 905 N au bout ; position initiale en tirets ; la tête B se déplace de δ ≈ 14,19 mm vers le bras ; le bras de levier de F au pied passe de a à a + δ, d'où M_A = F (a + δ)](img/nl-pdelta.svg)

![Facteur d'amplification δ / δ₀, graphe exact en fonction de P / P_cr de 0 à 0,9 : formule exacte du poteau encastré-libre en bleu, approximation 1 / (1 − P / P_cr) en tirets orange ; à P / P_cr = 0,5, 2,03 et 2 ; poteau de la potence : P / P_cr ≈ 0,0057, δ / δ₀ ≈ 1,006 (point vert)](img/nl-amplification.svg)

Le poteau de la potence est très loin de sa charge critique : l'effet P-Δ y est négligeable. Il ne l'est plus pour un poteau élancé, comme la jambe de force du treillis du [flambement](../fil-4-stabilite-energie/flambement.md), dont la charge critique vaut 3,09 fois l'effort, soit $P/P_{cr} = 1/3{,}09 \approx 0{,}32$ : le facteur d'amplification y vaut $3{,}09/2{,}09 \approx 1{,}48$.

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

:::: calcul Itération de Newton-Raphson
- [3] Développement de Taylor de la fonction $R$ à l'ordre 1 autour de $u_i$, valable si $R$ est dérivable :

  $$R(u_i + \Delta u) \approx R(u_i) + K_t(u_i)\,\Delta u$$

- [4] On veut $R(u_i + \Delta u) = 0$ : on annule le second membre, $K_t(u_i)\,\Delta u = -R(u_i)$.
- [4] On divise par $K_t(u_i)$, supposé non nul : la tangente n'est pas horizontale, la structure n'est pas à sa charge critique.
- [3] On pose $u_{i+1} = u_i + \Delta u$ ; avec $n$ inconnues, on résout le système linéaire $[K_t]\{\Delta u\} = -\{R\}$ par la méthode de Gauss des cours d'éléments finis.
- [1] Résultat :

  $$u_{i+1} = u_i - \frac{R(u_i)}{K_t(u_i)}$$

::::

**Ce que cela représente.**

- **Données.** Exemple sans unité : $r(\theta) = \theta - 0{,}8\sin\theta - 0{,}1$, départ $\theta_0 = 0$, avec $r'(\theta) = 1 - 0{,}8\cos\theta$.
- **Méthode.** $\theta_1 = 0 - r(0)/r'(0) = 0{,}1/0{,}2$, puis on recommence en $\theta_1$.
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
| $R(u)$, $K_t$ | résidu et raideur tangente | $k_\theta\,\theta - F(a\cos\theta + H\sin\theta)$, exercice 3 |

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

C'est le dernier cours de la matière. Pour aller plus loin (plasticité en 3D, grands déplacements, contact), l'[annuaire des sites de résistance des matériaux](../parcours/ressources.md) recense cours et logiciels.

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

**Étape 6, interpréter.** La charge limite vaut $19\,552/4\,905 \approx 3{,}99$ fois la charge du palan. Le dimensionnement élastique avec $s = 3$ (choix pédagogique pour un appareil de levage) cache donc une marge réelle de près de 4 vis-à-vis de l'effondrement, tant que le bras ne déverse pas.

# Pièges classiques

> **Piège classique** : prendre le facteur de forme du rectangle pour un profilé. Avec $f = 1{,}5$, le bras supporterait $1{,}5 \times 17{,}19 \approx 25{,}8$ kN ; il ne supporte que 19,55 kN. On lit toujours $W_{pl}$ dans le catalogue : pour un IPE, $f$ est voisin de 1,14.

> **Piège n°2** : additionner les rotules sans chercher le mécanisme. La méthode cinématique donne une borne supérieure : un mécanisme mal choisi surestime la charge limite. Pour une poutre hyperstatique, on essaie tous les mécanismes possibles et l'on garde la plus petite charge, puis on vérifie que $|M_{fz}| \leq M_{pl}$ partout.

> **Piège n°3** : appliquer la superposition à un calcul non linéaire. Avec l'effet P-Δ ou la plasticité, deux cas de charge calculés séparément ne s'additionnent pas. On applique toutes les charges ensemble, de préférence par incréments, et l'on résout chaque incrément par Newton-Raphson.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le facteur de forme calculé à la main

On modélise l'IPE 180 sans ses congés de raccordement : hauteur $h = 180$ mm, largeur $b = 91$ mm, âme $t_w = 5{,}3$ mm, semelles $t_f = 8$ mm.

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

**Raisonnement.** Démonstration directe : on calcule $W_{pl} = \int_S |y|\,dS$ par la somme des moments statiques des demi-sections, et $W_{el} = I_{Gz}/v$ par la formule du rectangle et la soustraction des vides.

:::: calcul Modules du rectangle et de l'IPE
- [3] Rectangle : sur la moitié haute, la bande d'épaisseur $dy$ a l'aire $b\,dy$. L'intégrale de la fonction $y \mapsto b\,y$ de 0 à $h/2$ donne le moment statique de la demi-section :

  $$\int_0^{h/2} b\,y\,dy = \frac{b}{2}\left(\frac{h}{2}\right)^2 = \frac{b\,h^2}{8}$$

- [4] Les deux moitiés donnent la même valeur : $W_{pl} = 2 \times b\,h^2/8 = b\,h^2/4$ ; et $W_{el} = I_{Gz}/v = (b\,h^3/12)/(h/2) = b\,h^2/6$.
- [4] On divise : $f = (b h^2/4) \times (6/(b h^2)) = 6/4 = 1{,}5$.
- [3] IPE : $I_{Gz}$ est celui du rectangle $b \times h$ moins les deux vides de largeur $(b - t_w)/2$ et de hauteur $h - 2\,t_f$ :

  $$I_{Gz} = \frac{b\,h^3 - (b - t_w)(h - 2\,t_f)^3}{12} = \frac{91 \times 180^3 - 85{,}7 \times 164^3}{12}$$

- [4] Application numérique : $91 \times 5\,832\,000 = 530\,712\,000$ et $85{,}7 \times 4\,410\,944 \approx 378\,017\,901$, donc $I_{Gz} \approx 12\,724\,508$ mm⁴, puis $W_{el} = I_{Gz}/90 \approx 141\,383$ mm³.
- [3] $W_{pl}$ de l'IPE : chaque semelle a son centre à $(h - t_f)/2$ de l'axe ; chaque demi-âme a l'aire $t_w (h - 2 t_f)/2$ et son centre à $(h - 2 t_f)/4$ :

  $$W_{pl} = b\,t_f\,(h - t_f) + \frac{t_w\,(h - 2\,t_f)^2}{4}$$

- [4] Application numérique : $91 \times 8 \times 172 = 125\,216$ et $5{,}3 \times 164^2/4 = 35\,637{,}2$, donc $W_{pl} \approx 160\,853$ mm³.
- [4] Écarts au catalogue : $(146{,}3 - 141{,}4)/146{,}3 \approx 3{,}4$ % et $(166{,}4 - 160{,}9)/166{,}4 \approx 3{,}3$ %.
- [1] Résultat :

  $$f_{\text{rect}} = 1{,}5 \qquad f_{\text{IPE}} = \frac{160\,853}{141\,383} \approx 1{,}138$$

::::

**Conclusion.** Le facteur de forme vaut 1,5 pour un rectangle et 1,138 pour l'IPE 180 sans congés ($W_{el} \approx 141{,}4$ cm³, $W_{pl} \approx 160{,}9$ cm³). Le catalogue, congés compris, donne 1,137 : le calcul à la main suffit pour le facteur de forme, pas pour les modules (3,3 à 3,4 % trop faibles).

:::

```python run
import math

HEIGHT = 180.0       # mm
WIDTH = 91.0         # mm
WEB = 5.3            # mm
FLANGE = 8.0         # mm
W_EL_CATALOGUE = 146.3e3   # mm3, Stad
W_PL_CATALOGUE = 166.4e3   # mm3, Stad

inertia = (WIDTH * HEIGHT ** 3
           - (WIDTH - WEB) * (HEIGHT - 2 * FLANGE) ** 3) / 12
w_el = inertia / (HEIGHT / 2)
w_pl = (WIDTH * FLANGE * (HEIGHT - FLANGE)
        + WEB * (HEIGHT - 2 * FLANGE) ** 2 / 4)
rectangle_factor = (1 / 4) / (1 / 6)      # (b h^2 / 4) / (b h^2 / 6)
round_factor = 16 / (3 * math.pi)          # rond plein, même calcul
print(f"rectangle : f = {rectangle_factor:.2f}")
print(f"rond plein : f = {round_factor:.3f}")
print(f"IPE sans congés : I = {inertia / 1e4:.1f} cm4, "
      f"Wel = {w_el / 1e3:.1f} cm3, Wpl = {w_pl / 1e3:.1f} cm3")
print(f"f sans congés = {w_pl / w_el:.3f}, "
      f"catalogue = {W_PL_CATALOGUE / W_EL_CATALOGUE:.3f}")
print(f"écarts : Wel {100 * (1 - w_el / W_EL_CATALOGUE):.1f} %, "
      f"Wpl {100 * (1 - w_pl / W_PL_CATALOGUE):.1f} %")
```

![Exercice 1, diagramme exact du facteur de forme f = W_pl / W_el : rond plein 16 / (3 π) ≈ 1,698 ; rectangle 1,5 ; IPE 180 sans congés 160,9 / 141,4 ≈ 1,138 ; IPE 180 du catalogue 166,4 / 146,3 ≈ 1,137 ; tirets rouges f = 1, aucune réserve plastique](img/nl-graphe-ex1.svg)

**Sur le graphe.**

- **Barres violette et verte.** Le rond plein (1,698) et le rectangle (1,5) gardent beaucoup de matière près de l'axe : grande réserve plastique.
- **Barres bleue et orange.** Les deux IPE sont à 1,138 et 1,137 : les congés changent les modules, presque pas leur rapport.
- **Interprétation.** Plus une section est efficace en élastique, plus sa réserve plastique est faible.

## Exercice 2 — L'effet P-Δ sur le poteau de la potence

Le poteau de la potence est un tube 150 × 150 × 8 ($S = 4\,480$ mm², $I = 1\,490$ cm⁴, $v = 75$ mm) de $H = 3$ m, encastré en pied A. En tête B, le bras de $a = 2$ m porte $F = 4\,905$ N au bout C. On néglige le raccourcissement du poteau et la flexion du bras.

1. Écrire l'équation de la déformée du poteau sur la forme déplacée et en déduire le déplacement de tête $\delta$.
2. Comparer au premier ordre $\delta_0 = F\,a\,H^2/(2\,E\,I)$ et à l'approximation $\delta_0/(1 - P/P_{cr})$.
3. Calculer le moment au pied et la contrainte maximale ; comparer aux 50,5 MPa du fil 3.

**Solution**

1. **Déformée.** $y(x) = (a + \delta)(1 - \cos k x)$ avec $k^2 = F/(E\,I)$, d'où $\delta = a\,(1/\cos kH - 1) \approx 14{,}19$ mm.
2. **Comparaison.** $\delta_0 \approx 14{,}11$ mm : amplification 1,0059 ; l'approximation donne 1,0058.
3. **Pied.** $M_A = F\,(a + \delta) \approx 9{,}880$ kN·m (+0,71 %) et $\sigma_{\max} \approx 50{,}8$ MPa au lieu de 50,5 MPa.

::: demonstration

**Données.** $E\,I = 210\,000 \times 1\,490 \times 10^4 = 3{,}129 \times 10^{12}$ N·mm² ; $H = 3\,000$ mm ; $a = 2\,000$ mm ; $F = 4\,905$ N ; $S = 4\,480$ mm² ; $v = 75$ mm ; $P_{cr} \approx 857\,833$ N.

**On cherche.** La déformée $y(x)$ du poteau, le déplacement de tête $\delta$, le moment au pied et la contrainte maximale.

**Raisonnement.** Démonstration directe : on couche le poteau, $\vec{x}$ du pied vers la tête et $\vec{y}$ vers le bras ; on écrit le torseur de cohésion sur la forme déplacée, puis la loi de la déformée, et l'on résout l'équation différentielle comme au cours sur le flambement.

:::: calcul Déplacement de tête avec l'effet P-Δ
- [3] On isole la partie II, de la coupure en $G(x\,;\,y)$ jusqu'au bout C du bras. Le bras reste presque horizontal, donc C est en $(H\,;\,a + \delta)$ ; la seule action extérieure est $-F\,\vec{x}$ en C.
- [4] Moment en $G$, avec $\overrightarrow{GC} = (H - x)\,\vec{x} + (a + \delta - y)\,\vec{y}$ et $\vec{y} \wedge \vec{x} = -\vec{z}$ :

  $$\overrightarrow{GC} \wedge (-F\,\vec{x}) = F\,(a + \delta - y)\,\vec{z}$$

- [3] Le torseur de cohésion est égal aux actions sur II : $M_{fz}(x) = F\,(a + \delta - y(x))$. La loi de la déformée $E\,I\,y'' = M_{fz}$, divisée par $E\,I > 0$, avec $k^2 = F/(E\,I)$ :

  $$y''(x) + k^2\,y(x) = k^2\,(a + \delta)$$

- [4] La fonction constante $a + \delta$ est une solution particulière ; on lui ajoute $A\cos(k x) + B\sin(k x)$, solutions sans second membre.
- [4] Encastrement en A : $y(0) = 0$ donne $A = -(a + \delta)$ ; $y'(0) = B\,k = 0$ donne $B = 0$, car $k > 0$. Il reste $y(x) = (a + \delta)(1 - \cos k x)$.
- [3] En tête, $y(H) = \delta$ : $(a + \delta)(1 - \cos k H) = \delta$. On développe et l'on retranche $\delta$ : $a\,(1 - \cos kH) = \delta\cos kH$ ; on divise par $\cos kH > 0$ :

  $$\delta = a\left(\frac{1}{\cos kH} - 1\right)$$

- [4] Application numérique : $(kH)^2 = 4\,905 \times 3\,000^2/(3{,}129 \times 10^{12}) \approx 0{,}014\,11$, $kH \approx 0{,}1188$ rad, $1/\cos kH - 1 \approx 0{,}007\,096$, donc $\delta \approx 14{,}19$ mm.
- [4] Premier ordre : $\delta_0 = 4\,905 \times 2\,000 \times 3\,000^2/(2 \times 3{,}129 \times 10^{12}) \approx 14{,}11$ mm ; rapport $14{,}19/14{,}11 \approx 1{,}0059$, et $1/(1 - 4\,905/857\,833) \approx 1{,}0058$.
- [3] Moment au pied, $x = 0$ : $M_{fz}(0) = F\,(a + \delta) = 4\,905 \times 2\,014{,}19 \approx 9\,879\,611$ N·mm.
- [4] Contrainte maximale de compression : $F/S + M_A\,v/I = 1{,}09 + 9\,879\,611 \times 75/(1\,490 \times 10^4) \approx 1{,}09 + 49{,}73$.
- [1] Résultat :

  $$\delta \approx 14{,}19 \text{ mm} \qquad M_A \approx 9{,}880 \text{ kN·m} \qquad \sigma_{\max} \approx 50{,}8 \text{ MPa}$$

::::

**Conclusion.** Avec l'effet P-Δ, la tête du poteau se déplace de 14,19 mm au lieu de 14,11 mm (+0,59 %), le moment au pied vaut 9,880 kN·m au lieu de 9,81 kN·m (+0,71 %), et la contrainte maximale 50,8 MPa au lieu de 50,5 MPa : l'effet est négligeable pour ce poteau trapu.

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

stiffness = YOUNG * INERTIA
p_cr = math.pi ** 2 * stiffness / (2 * HEIGHT) ** 2
kh = math.sqrt(FORCE / stiffness) * HEIGHT
delta = ARM * (1 / math.cos(kh) - 1)
delta_0 = FORCE * ARM * HEIGHT ** 2 / (2 * stiffness)
moment_foot = FORCE * (ARM + delta)
print(f"kH = {kh:.4f} rad, P/Pcr = {FORCE / p_cr:.4f}")
print(f"delta = {delta:.2f} mm, delta0 = {delta_0:.2f} mm")
print(f"amplification exacte = {delta / delta_0:.4f}, "
      f"approchée = {1 / (1 - FORCE / p_cr):.4f}")
print(f"M pied = {moment_foot / 1e6:.3f} kN.m "
      f"(+{100 * (moment_foot / (FORCE * ARM) - 1):.2f} %)")
for name, moment in (("premier ordre", FORCE * ARM),
                     ("avec P-Delta", moment_foot)):
    sigma = FORCE / AREA + moment * FIBRE / INERTIA
    print(f"{name} : sigma max = {sigma:.1f} MPa")
```

![Exercice 2, graphe exact du déplacement de tête δ du poteau en mm en fonction de la compression P en kN de 0 à 800 kN, moment en tête fixé à M₀ = 9,81 kN·m : premier ordre 14,11 mm (tirets gris) ; pour P = F = 4,9 kN, δ ≈ 14,19 mm (point orange) ; pour P = 428,9 kN, la moitié de P_cr, δ ≈ 28,6 mm ; asymptote en P_cr = 857,8 kN (tirets rouges)](img/nl-graphe-ex2.svg)

**Sur le graphe.**

- **Point orange.** La charge du palan, 4,9 kN, est collée à l'axe : 14,19 mm, à peine au-dessus des 14,11 mm du premier ordre.
- **Point bleu.** Si la compression valait la moitié de $P_{cr}$, le déplacement doublerait : 28,6 mm.
- **Tirets rouges.** À $P_{cr} = 857{,}8$ kN, le déplacement tend vers l'infini : c'est le flambement.
- **Interprétation.** L'effet P-Δ et le flambement sont le même phénomène, vu loin et près de la charge critique.

## Exercice 3 — Newton-Raphson sur un modèle à un degré de liberté (exercice pivot : résoudre un équilibre non linéaire)

On remplace le poteau souple par un modèle à **un degré de liberté** : poteau AB et bras BC rigides, soudés en B, articulés au pied A sur un ressort de rotation de raideur $k_\theta$. L'inconnue est la rotation $\theta$ de l'ensemble, en sens horaire.

![Exercice pivot, montage du modèle à un degré de liberté, à l'échelle : poteau rigide de H = 3 m et bras rigide de a = 2 m soudés en B, articulés en A sur un ressort de rotation k_θ = 2 E I / H ≈ 2,086 × 10⁹ N·mm/rad ; F = 4 905 N au bout C ; l'ensemble tourne de θ en sens horaire (agrandi ici à 6°)](img/nl-montage-ex3.svg)

On choisit $k_\theta = 2\,E\,I/H$, avec $E\,I = 3{,}129 \times 10^{12}$ N·mm², pour que le modèle ait le même déplacement de tête au premier ordre que le vrai poteau, 14,11 mm.

1. Écrire l'équilibre en grande rotation, le résidu $R(\theta)$ et la raideur tangente $K_t(\theta)$.
2. Donner la solution linéaire (petits déplacements, sans effet P-Δ).
3. Faire deux itérations de Newton-Raphson depuis $\theta_0 = 0$ ; donner les résidus et le déplacement de tête $H\sin\theta$.
4. Comparer à l'exercice 2 et à la charge critique du flambement.

**Solution**

1. **Équilibre.** $k_\theta\,\theta = F\,(a\cos\theta + H\sin\theta)$ ; $R(\theta) = k_\theta\,\theta - F\,(a\cos\theta + H\sin\theta)$ ; $K_t(\theta) = k_\theta - F\,(H\cos\theta - a\sin\theta)$.
2. **Linéaire.** $\theta = F\,a/k_\theta \approx 4{,}7028$ mrad, tête à 14,11 mm.
3. **Newton-Raphson.** $\theta_1 \approx 4{,}7362$ mrad, $R(\theta_1) \approx 110{,}3$ N·mm ; $\theta_2 \approx 4{,}7361$ mrad, résidu nul à l'arrondi près ; tête à 14,21 mm.
4. **Comparaison.** 14,21 mm contre 14,19 mm pour la poutre (+0,12 %) ; charge critique du modèle $k_\theta/H \approx 695{,}3$ kN, 19 % sous Euler.

::: demonstration

**Données.** $k_\theta = 2 \times 3{,}129 \times 10^{12}/3\,000 = 2{,}086 \times 10^9$ N·mm/rad ; $H = 3\,000$ mm ; $a = 2\,000$ mm ; $F = 4\,905$ N.

**On cherche.** La rotation $\theta$ qui annule le résidu, et le déplacement de tête.

**Raisonnement.** Démonstration directe : le PFS en moment autour de A sur la structure tournée donne le résidu, sa dérivée donne la raideur tangente, puis on applique la formule de Newton-Raphson.

:::: calcul Newton-Raphson sur le modèle du poteau
- [3] Structure tournée de $\theta$ : B est en $(H\sin\theta\,;\,H\cos\theta)$ et C à la distance horizontale $a\cos\theta + H\sin\theta$ de A. Le PFS en moment autour de A égale le moment du ressort à celui de $F$ :

  $$k_\theta\,\theta = F\,(a\cos\theta + H\sin\theta)$$

- [3] Résidu, fonction de $\theta$ : $R(\theta) = k_\theta\,\theta - F\,(a\cos\theta + H\sin\theta)$. On le dérive, avec $(\cos\theta)' = -\sin\theta$ et $(\sin\theta)' = \cos\theta$ :

  $$K_t(\theta) = k_\theta - F\,(H\cos\theta - a\sin\theta)$$

- [4] En $\theta = 0$ : $K_t(0) = k_\theta - F\,H = 2{,}086 \times 10^9 - 14\,715\,000 = 2{,}071\,285 \times 10^9$ N·mm/rad. Le terme $-F\,H$ est la **raideur géométrique** : la compression assouplit le poteau de 0,71 %.
- [4] Solution linéaire : petits déplacements, $\cos\theta \approx 1$ et on néglige $H\sin\theta$ : $\theta = F\,a/k_\theta = 9\,810\,000/(2{,}086 \times 10^9) \approx 4{,}7028 \times 10^{-3}$ rad, d'où $H\,\theta \approx 14{,}11$ mm.
- [3] Itération 1 : $R(0) = -F\,a = -9\,810\,000$ N·mm, donc :

  $$\theta_1 = 0 - \frac{-9\,810\,000}{2{,}071\,285 \times 10^9} \approx 4{,}736\,19 \times 10^{-3} \text{ rad}$$

- [4] Résidu en $\theta_1$ : par construction, $(k_\theta - F\,H)\,\theta_1 = F\,a$. Il reste les écarts des développements limités $\cos\theta \approx 1 - \theta^2/2$ et $\sin\theta \approx \theta - \theta^3/6$ :

  $$R(\theta_1) \approx \frac{F\,a\,\theta_1^2}{2} + \frac{F\,H\,\theta_1^3}{6} \approx 110{,}0 + 0{,}3 = 110{,}3 \text{ N·mm}$$

- [4] C'est $9{,}81 \times 10^6/110{,}3 \approx 89\,000$ fois moins qu'au départ.
- [4] Itération 2 : $K_t(\theta_1) \approx 2{,}071\,33 \times 10^9$ N·mm/rad, donc $\theta_2 = \theta_1 - 110{,}3/(2{,}071\,33 \times 10^9) \approx 4{,}736\,14 \times 10^{-3}$ rad ; le résidu tombe sous $10^{-6}$ N·mm.
- [4] Déplacement de tête : $H\sin\theta_2 \approx 3\,000 \times 4{,}736\,14 \times 10^{-3} \approx 14{,}21$ mm ; écart à la poutre exacte : $(14{,}21 - 14{,}19)/14{,}19 \approx +0{,}12$ %.
- [4] Charge critique du modèle : $K_t(0) = 0$ pour $F\,H = k_\theta$, soit $k_\theta/H \approx 695\,333$ N, à comparer à $P_{cr} \approx 857\,833$ N : $-18{,}9$ %.
- [1] Résultat :

  $$\theta \approx 4{,}7361 \times 10^{-3} \text{ rad} \qquad H\sin\theta \approx 14{,}21 \text{ mm}$$

::::

**Conclusion.** Newton-Raphson converge en deux itérations : le résidu passe de $9{,}81 \times 10^6$ N·mm à 110,3 N·mm puis à l'arrondi de la machine. La tête se déplace de 14,21 mm, à 0,12 % de la poutre exacte (14,19 mm) ; le modèle rigide sous-estime la charge critique de 19 %, ce qui va dans le sens de la sécurité.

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


def gauss_solve(matrix, rhs):
    """Solve [A]{x} = {b} by Gauss elimination with partial pivoting."""
    size = len(rhs)
    a = [row[:] + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda r: abs(a[r][col]))
        a[col], a[pivot] = a[pivot], a[col]
        for row in range(col + 1, size):
            factor = a[row][col] / a[col][col]
            for j in range(col, size + 1):
                a[row][j] -= factor * a[col][j]
    x = [0.0] * size
    for row in range(size - 1, -1, -1):
        known = sum(a[row][j] * x[j] for j in range(row + 1, size))
        x[row] = (a[row][size] - known) / a[row][row]
    return x


def residual(u):
    """Spring moment minus load moment about the foot (N.mm)."""
    theta = u[0]
    load = FORCE * (ARM * math.cos(theta) + HEIGHT * math.sin(theta))
    return [SPRING * theta - load]


def tangent(u):
    """Tangent stiffness dR/dtheta (N.mm/rad), elastic + geometric."""
    theta = u[0]
    geometric = FORCE * (HEIGHT * math.cos(theta) - ARM * math.sin(theta))
    return [[SPRING - geometric]]


def newton_raphson(u):
    """Newton-Raphson iterations from u until |R| < TOLERANCE."""
    for i in range(MAX_ITERATIONS):
        r = residual(u)
        converged = abs(r[0]) < TOLERANCE
        if converged:              # arrondi de la machine : pas de chiffre
            shown = f"< {TOLERANCE:.0e}"
        else:
            shown = f"= {abs(r[0]):.4g}"
        print(f"itération {i} : theta = {1000 * u[0]:.5f} mrad, "
              f"|R| {shown} N.mm")
        if converged:
            return u
        du = gauss_solve(tangent(u), [-v for v in r])
        u = [ui + dui for ui, dui in zip(u, du)]
    raise RuntimeError("Newton-Raphson n'a pas convergé")


print(f"linéaire : theta = {1000 * FORCE * ARM / SPRING:.4f} mrad")
theta = newton_raphson([0.0])[0]
print(f"tête : {HEIGHT * math.sin(theta):.2f} mm")
print(f"charge critique du modèle = {SPRING / HEIGHT / 1000:.1f} kN")
```

![Exercice pivot, convergence de Newton-Raphson, diagramme exact en échelle logarithmique de |R| en N·mm : itération 0, 9,81 × 10⁶ N·mm ; itération 1, 110,3 N·mm ; itération 2, moins de 10⁻⁶ N·mm (arrondi de la machine) ; points violets : l'exemple des formules, de 0,1 à 7,1 × 10⁻⁷ en trois itérations](img/nl-graphe-ex3.svg)

**Sur le graphe.**

- **Barre 0.** Au départ, le résidu est tout le moment de la charge, $F\,a = 9{,}81 \times 10^6$ N·mm.
- **Barre 1.** Après une itération, il ne reste que 110,3 N·mm : la tangente en 0 contient déjà l'effet P-Δ ; seul le terme en $\cos\theta$ manque.
- **Barre 2.** Le résidu tombe à l'arrondi de la machine.
- **Points violets.** L'exemple fortement non linéaire des formules demande trois itérations : les exposants passent de −2 à −4 puis −7.
- **Interprétation.** La convergence quadratique fait de Newton-Raphson la méthode des logiciels d'éléments finis non linéaires.

**Décision : pour la potence, l'effet P-Δ et la non-linéarité géométrique sont négligeables (moins de 1 %), et le bras garde une réserve de 3,99 avant l'effondrement plastique. Les méthodes de ce cours servent pour les structures élancées et pour les états limites ultimes, où l'on accepte la plasticité.**

# Ce qu'il faut retenir

- Un calcul linéaire suppose un matériau élastique et de petits déplacements ; quand l'une des deux hypothèses tombe, le problème devient non linéaire.
- Loi élastique parfaitement plastique de l'acier :
  - $\boldsymbol{\sigma = E\,\varepsilon \text{ jusqu'à } \varepsilon_e = R_e/E, \text{ puis } \sigma = \pm R_e}$
- Moments élastique et plastique d'une section fléchie :
  - $\boldsymbol{M_{el} = W_{el}\,R_e}$
  - $\boldsymbol{M_{pl} = W_{pl}\,R_e \quad W_{pl} = \int_S |y|\,dS}$
- Facteur de forme, 1,5 pour un rectangle, environ 1,14 pour un IPE :
  - $\boldsymbol{f = W_{pl}/W_{el}}$
- Une section à $M_{pl}$ devient une rotule plastique ; assez de rotules forment un mécanisme. Pour le bras console :
  - $\boldsymbol{F_{pl} = M_{pl}/L}$
- Effet P-Δ, amplification des déplacements par la compression :
  - $\boldsymbol{\delta \approx \delta_0/(1 - P/P_{cr})}$
- Méthode de Newton-Raphson, sur le résidu $R(u)$ et la raideur tangente $K_t$ :
  - $\boldsymbol{u_{i+1} = u_i - R(u_i)/K_t(u_i)}$
- En GMP : réserve plastique des poutres et des bâtis, vérification des poteaux élancés, calcul non linéaire par éléments finis.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver la charge de première plastification | $M_{el} = W_{el}\,R_e$, puis $F_{el} = M_{el}/L$ | Exemple travaillé |
| Trouver la charge limite d'une console | $M_{pl} = W_{pl}\,R_e$, puis $F_{pl} = M_{pl}/L$ | Exemple travaillé |
| Calculer le module plastique d'un I | $W_{pl} = b\,t_f\,(h - t_f) + t_w\,(h - 2 t_f)^2/4$ | Exercice 1 |
| Estimer l'effet P-Δ | $\delta \approx \delta_0/(1 - P/P_{cr})$ | Les formules, exercice 2 |
| Calculer exactement la tête d'un poteau | $\delta = a\,(1/\cos kH - 1)$, $k^2 = P/(E\,I)$ | Exercice 2 |
| Résoudre $R(u) = 0$ | $u_{i+1} = u_i - R(u_i)/K_t(u_i)$ | Exercice 3 |

# Ressources et liens

- [YouTube — moment plastique, rotule plastique et facteur de forme](https://www.youtube.com/results?search_query=moment+plastique+rotule+plastique+facteur+de+forme)
- [YouTube — effet P-Delta, analyse du second ordre](https://www.youtube.com/results?search_query=effet+P-Delta+analyse+second+ordre)
- [YouTube — méthode de Newton-Raphson, éléments finis non linéaires](https://www.youtube.com/results?search_query=newton+raphson+elements+finis+non+lineaire)
- [Stad — profilés IPE, caractéristiques (W_el, W_pl)](https://www.stad.fr/types-profils-ipe)
- [ArcelorMittal — Orange Book, profilés IPE](https://orangebook.arcelormittal.com/fr/node/6)
- [Cnam — diplôme d'ingénieur, spécialité mécanique, parcours structure](https://www.cnam.fr/formation/sciences/mecanique-theorique/diplome-dingenieur-specialite-mecanique-parcours-structure)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
