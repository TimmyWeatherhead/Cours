---
id: Timmy-MAT-DIM-ESUR-001
titre: État de surface et rugosité : Ra, Rz et ce qu'ils changent
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, état de surface, rugosité, Ra, Rz, Rq, rugosimètre, procédé]
metiers: [Méthodes, Réglage machine, Qualité, Conception mécanique et calcul]
ordre: 7
resume: Vue de très près, une surface usinée est un relief de creux et de pics. Le rugosimètre en relève le profil, que deux nombres résument : Ra, l'écart moyen, et Rz, la hauteur des pics et des creux. Ce cours apprend à les calculer, à les comparer et à régler une finition.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérancement géométrique ISO 1101](tolerancement-geometrique-iso-1101.md) (Tle) · [intégrales](../fil-1-linearite/integrales.md) (fil 1) · [écart type](../fil-4-statistiques/ecart-type-dispersion.md) (fil 4) · **Sert à** : [contrôle géométrique sur machine à mesurer tridimensionnelle (MMT)](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource de 2e année R3.07 « Métrologie », mots-clés « état de surface » et « rugosité » ; calcul intégral : ressource R2.04 « Mathématiques appliquées et outils scientifiques » · la valeur moyenne d'une fonction est au programme de spécialité de terminale (BO spécial n° 8 du 25 juillet 2019), partie « Calcul intégral »

**À la fin de ce cours, vous saurez :**

- calculer Ra à partir de points relevés ou d'un profil (exercices 1 et 2) ;
- comparer Ra, Rq et Rz pour repérer une pointe ou une rayure (exercices 3 et 4) ;
- calculer la rugosité que laisse une avance en tournage (exercice 5) ;
- choisir une finition et régler une avance avec une marge (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un relief invisible à l'œil

<!-- zone-niveau relief-microscopique : Terminale → BAC+2 -->
::: niveau Terminale
Sur un arbre de transmission, la **portée** est la partie qui reçoit un roulement ; on la finit par **rectification**, à la meule. Elle paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques **micromètres**.

Un micromètre, noté µm, vaut un millième de millimètre : $1 \text{ µm} = 0{,}001 \text{ mm} = 10^{-6} \text{ m}$. C'est l'ordre de grandeur des tolérances de l'arbre. Son diamètre est noté Ø 50 g6 sur le plan : entre la plus petite et la plus grande cote permises, il n'y a que 16 µm, soit 0,016 mm. Le relief n'est donc pas négligeable devant cette tolérance.

L'**état de surface** décrit ce relief. Deux arbres de même diamètre peuvent avoir des reliefs de hauteurs dix fois différentes. L'un tournera des années dans son roulement ; l'autre peut s'user ou **gripper**, c'est-à-dire se bloquer par frottement.
:::

::: niveau BAC+1
Une portée d'arbre rectifiée paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques micromètres ($1 \text{ µm} = 10^{-3} \text{ mm}$). L'intervalle de tolérance de l'arbre Ø 50 g6 est de 16 µm : le relief n'est pas négligeable devant lui.

L'**état de surface** décrit ce relief. Deux arbres de même diamètre peuvent avoir des reliefs de hauteurs dix fois différentes. L'un tournera des années dans son roulement ; l'autre peut s'user ou **gripper**, c'est-à-dire se bloquer par frottement.
:::

::: niveau BAC+2
Une portée d'arbre rectifiée paraît lisse. Au microscope, c'est un paysage de sillons laissés par l'outil, de petits creux et de pics, hauts de quelques micromètres.

L'**état de surface** décrit ce relief. Deux arbres de même diamètre peuvent avoir des reliefs de hauteurs dix fois différentes. L'un tournera des années dans son roulement ; l'autre peut s'user ou **gripper**, c'est-à-dire se bloquer par frottement.
:::

::: facile
Une pièce semble lisse.
Au microscope, on voit des creux et des pics.
Ces creux et ces pics sont très petits.
L'**état de surface** décrit ce relief.
:::

## Du relief au profil, puis à deux nombres

<!-- zone-niveau profil-courbe : Terminale → BAC+2 -->
::: niveau Terminale
Le **rugosimètre** promène une pointe très fine, le **palpeur**, le long d'une ligne de la surface, sur 4 mm. À chaque position $x$, en millimètres, il enregistre la hauteur $y$ du relief, en micromètres. On obtient une fonction $x \mapsto y(x)$ définie sur l'intervalle $[0 ; 4]$ ; sa courbe s'appelle le **profil**.

Attention aux deux unités : l'abscisse est en millimètres, l'ordonnée en micromètres, mille fois plus petits. Le dessin du profil agrandit donc énormément les hauteurs. Sur la portée de l'exemple, la courbe reste entre −2,8 µm et +2,4 µm.
:::

::: niveau BAC+1
Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface, sur la longueur d'évaluation $L = 4$ mm. Il enregistre la hauteur $y$ du relief, en µm, en fonction de la position $x$, en mm : c'est le **profil**, une fonction $y$ définie sur $[0 ; L]$.

Les deux axes n'ont pas la même unité : le µm est mille fois plus petit que le mm. Pour voir le relief, on dessine donc les hauteurs à une échelle bien plus grande que les longueurs.
:::

::: niveau BAC+2
Le **rugosimètre** promène un palpeur à pointe fine le long d'une ligne de la surface. Il enregistre la hauteur $y$ du relief en fonction de la position $x$ : c'est le **profil**.
:::

<!-- zone-niveau resume-ra-rz : Terminale → BAC+2 -->
::: niveau Terminale
On ne garde pas toute la courbe : on la résume par deux nombres. On trace d'abord la **ligne moyenne**, l'horizontale $y = 0$ placée de sorte que le profil ait autant d'aire au-dessus qu'en dessous.

- **Ra.** C'est la **valeur moyenne**, sur $[0 ; 4]$, de la fonction $x \mapsto |y(x)|$, la distance entre le profil et la ligne moyenne :

  $$R_a = \frac{1}{4} \int_0^{4} |y(x)| \, \mathrm{d}x$$

- **Aire.** Comme $|y|$ est positive, l'intégrale est l'aire sous sa courbe. Ra est la hauteur du rectangle de longueur 4 qui a la même aire. Sur la portée de l'exemple, le rugosimètre affiche $R_a = 0{,}74$ µm.
- **Rz.** Il regarde les extrêmes. On coupe les 4 mm en 5 tronçons de 0,8 mm. Dans chacun, on ajoute la hauteur du plus haut pic et la profondeur du plus profond creux. Rz est la moyenne des 5 résultats. Sur l'exemple, les 5 hauteurs, arrondies au dixième, ont pour somme 20,6 µm : $R_z \approx 20{,}6 / 5 = 4{,}12$, soit $R_z \approx 4{,}1$ µm.

Le plan de la pièce impose la valeur à ne pas dépasser. Il porte un symbole en forme de racine carrée : √ Ra 0,8 se lit « Ra au plus 0,8 µm ».

Ce symbole vient du dessin technique. Ce n'est pas une racine carrée à calculer.
:::

::: niveau BAC+1
On ne garde pas toute la courbe : on la résume par des paramètres. **Ra** est la valeur moyenne de $|y|$ sur $[0 ; L]$, calculée par une intégrale.

**Rz** est la moyenne, sur 5 sections de 0,8 mm, de la somme « hauteur du plus haut pic + profondeur du plus profond creux ». Sur la portée de l'exemple, $R_a = 0{,}74$ µm et $R_z \approx 4{,}1$ µm. Le plan impose ces paramètres avec un symbole en forme de racine carrée, par exemple √ Ra 0,8.
:::

::: niveau BAC+2
On ne garde pas toute la courbe : on la résume par des paramètres, surtout **Ra** et **Rz**, que le plan impose avec un symbole en forme de racine carrée.
:::

```mermaid
flowchart TB
    S["Surface usinée :<br/>sillons, creux, pics"] --> P["Profil y(x)<br/>relevé au rugosimètre"]
    P --> A["Ra : hauteur<br/>moyenne des écarts"]
    P --> Z["Rz : hauteur<br/>pic + creux"]
    A --> F["Fonction : frottement,<br/>étanchéité, fatigue"]
    Z --> F
```

::: facile
Un **rugosimètre** passe une pointe fine sur la pièce.
Il dessine la hauteur du relief : c'est le **profil**.
On résume ce profil avec 2 nombres.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| profil | hauteur du relief le long d'une ligne | courbe $y(x)$ en µm |
| ligne moyenne | droite qui partage le profil en aires égales dessus et dessous | $y = 0$ |
| longueur de base | longueur d'une section | 0,8 mm |
| longueur de coupure $\lambda_c$ | réglage du filtre qui efface les ondulations plus longues ; elle est égale à la longueur de base | 0,8 mm |
| longueur d'évaluation | longueur totale exploitée, 5 sections en général | 4 mm |
| Ra | hauteur moyenne des écarts à la ligne moyenne | 0,74 µm |
| Rz | moyenne, sur les 5 sections, de la hauteur pic + creux | ≈ 4,1 µm |
| Rq | racine de la moyenne des carrés des écarts, l'écart type du profil | 0,91 µm |

> **À retenir** : Ra est une moyenne, il lisse les extrêmes ; Rz mesure les pics et les creux. Deux profils de même Ra peuvent avoir des Rz très différents : Ra seul ne suffit pas à décrire une surface.

![Du relief au profil : 1. la portée d'un arbre semble lisse ; à la loupe, le palpeur du rugosimètre suit une ligne de la surface. 2. Le profil relevé y(x), en micromètres, sur les 2 premiers millimètres des 4 mm ; les écarts à la ligne moyenne sont coloriés ; Ra est la hauteur moyenne de ces écarts, ici 0,74 µm](img/rug-profil.svg)

**Quelle norme lire ?** Les plans récents citent la série de normes ISO 21920, parue en 2021. Elle a remplacé ISO 4287 (définitions) et ISO 4288 (règles de mesure), que beaucoup de plans portent encore. Ce cours suit les définitions d'ISO 4287. Sur un plan réel, lisez la norme indiquée : elle fixe aussi la règle d'acceptation.

::: facile
Ra est une moyenne.
Rz regarde les pics et les creux.
On mesure sur 4 mm, coupés en 5 parties égales.
Ra seul peut cacher une rayure.
:::

# Les formules

## Ra, une moyenne d'aire

On place la ligne moyenne en $y = 0$. Sur la longueur d'évaluation $L$, Ra (« rugosité moyenne arithmétique ») est la valeur moyenne de $|y|$, calculée par une [intégrale](../fil-1-linearite/integrales.md) :

$$R_a = \frac{1}{L} \int_0^{L} |y(x)| \, \mathrm{d}x$$

**Ce que cela représente.**

- **Données.** Le profil $y(x)$ sur la longueur $L$, ligne moyenne en $y = 0$.
- **Méthode.** On additionne les aires coloriées, au-dessus comme en dessous : $A = \int_0^L |y(x)| \, \mathrm{d}x$.
- **Résultat.** $R_a = A / L$ : la hauteur du rectangle de longueur $L$ qui a la même aire.
- **Interprétation.** Sans la valeur absolue, les aires au-dessus et en dessous s'annuleraient, et l'on trouverait toujours 0 : c'est la définition même de la ligne moyenne.

::: demonstration Ra est deux fois l'aire au-dessus, divisée par la longueur

**Données.** Un profil $y$ continu sur $[0 \,; L]$, compté depuis sa ligne moyenne, donc $\int_0^L y(x) \, \mathrm{d}x = 0$. On note $A_+$ l'aire située au-dessus de la ligne moyenne et $A_-$ l'aire en dessous, toutes deux positives.

**On cherche.** À exprimer $R_a$ avec la seule aire $A_+$. Ce raccourci sert dans les exercices 3 et 5.

**Raisonnement.** Démonstration directe : on découpe $[0 \,; L]$ là où le profil change de signe, puis on additionne les morceaux.

:::: calcul De l'intégrale aux deux aires
- [3] Par la relation de Chasles, on regroupe les morceaux positifs et les morceaux négatifs :

  $$\int_0^L y(x) \, \mathrm{d}x = A_+ - A_-$$

- [4] Cette intégrale est nulle, car $y$ est compté depuis la ligne moyenne. Les deux aires sont donc égales :

  $$A_- = A_+$$

- [3] Avec la valeur absolue, les deux aires s'ajoutent :

  $$\int_0^L |y(x)| \, \mathrm{d}x = A_+ + A_- = 2A_+$$

- [1] On divise par la longueur $L$ :

  $$R_a = \frac{2A_+}{L}$$

::::

**Conclusion.** Ra vaut deux fois l'aire au-dessus de la ligne moyenne, divisée par $L$. Avec une aire en µm·mm et une longueur en mm, Ra est en micromètres.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, université de Rennes 1, définition 2.2.1 et proposition 2.2.4](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) pour la valeur moyenne et la relation de Chasles. Pour la définition de Ra : [Soraya Catché, *Analyse des défauts de paroi de trou*, thèse, université de Toulouse, 2013, partie I.4.1](https://theses.fr/2013ISAT0002.pdf).

:::

## Rq, l'écart type du profil

Si l'on prend la moyenne des carrés au lieu des valeurs absolues, on obtient Rq, qui est l'[écart type](../fil-4-statistiques/ecart-type-dispersion.md) des hauteurs du profil :

$$R_q = \sqrt{\frac{1}{L} \int_0^{L} y(x)^2 \, \mathrm{d}x}$$

**Ce que cela représente.**

- **Données.** Un pic de 10 µm et un écart de 1 µm.
- **Méthode.** On compare leurs poids : $10 / 1 = 10$ dans Ra, $10^2 / 1^2 = 100$ dans Rq.
- **Résultat.** $R_q \geq R_a$ toujours. Le rapport $R_q / R_a$ vaut environ 1,11 pour une sinusoïde, et 1,25 si les hauteurs suivent une loi normale.
- **Interprétation.** Les carrés donnent plus de poids aux grands écarts : Rq voit les pics que Ra écrase. Sur la portée de l'exemple, $0{,}91 / 0{,}74 \approx 1{,}2$.

::: demonstration Rq n'est jamais plus petit que Ra

**Données.** Un profil $y$ continu sur $[0 \,; L]$, compté depuis sa ligne moyenne.

**On cherche.** À comparer $R_q$ et $R_a$.

**Raisonnement.** Démonstration directe : un carré est positif ou nul, donc la moyenne des carrés $(|y| - R_a)^2$ l'est aussi.

:::: calcul Développer la moyenne d'un carré
- [3] L'intégrale d'une fonction positive est positive :

  $$\frac{1}{L} \int_0^L \big(|y| - R_a\big)^2 \, \mathrm{d}x \geq 0$$

- [4] On développe le carré, avec $|y|^2 = y^2$, puis on sépare les trois intégrales par linéarité :

  $$\frac{1}{L} \int_0^L y^2 \, \mathrm{d}x - 2R_a \times \frac{1}{L} \int_0^L |y| \, \mathrm{d}x + R_a^2 \geq 0$$

- [4] La première moyenne est $R_q^2$ ; la deuxième est $R_a$ :

  $$R_q^2 - 2R_a^2 + R_a^2 \geq 0$$

- [3] On regroupe :

  $$R_q^2 \geq R_a^2$$

- [1] $R_q$ et $R_a$ sont positifs, et la racine carrée est croissante :

  $$R_q \geq R_a$$

::::

**Conclusion.** Rq, en micromètres comme Ra, est toujours au moins égal à Ra. Ils sont égaux si $|y|$ est constant, comme pour un profil en créneaux.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, université de Rennes 1, propositions 2.2.3 et 2.2.5](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) pour la linéarité et la positivité.

:::

## Rz, la hauteur pic + creux

On découpe la longueur d'évaluation en 5 sections. Dans chaque section $i$, on additionne la hauteur $Z_{p,i}$ du plus haut pic et la profondeur $Z_{v,i}$ du plus profond creux, mesurées depuis la ligne moyenne. Rz est la moyenne de ces 5 hauteurs :

$$R_z = \frac{1}{5} \sum_{i=1}^{5} \left( Z_{p,i} + Z_{v,i} \right)$$

**Ce que cela représente.**

- **Données.** Les 5 hauteurs de l'exemple, arrondies au dixième : 3,8 ; 4,8 ; 3,5 ; 4,6 et 3,9 µm.
- **Méthode.** On fait leur moyenne : $R_z = (3{,}8 + 4{,}8 + 3{,}5 + 4{,}6 + 3{,}9) / 5$.
- **Résultat.** $R_z \approx 20{,}6 / 5 = 4{,}12$, soit environ 4,1 µm. Le signe ≈ rappelle que les 5 hauteurs sont arrondies.
- **Interprétation.** Ce Rz vaut 5 à 6 fois Ra : aucune section ne se détache nettement des autres.

**Un repère pour ce cours.** On compare souvent Rz à Ra. Nous retenons un rapport de 4 à 7. Ce n'est pas une règle de norme : le rapport dépend du procédé. S'il est bien plus grand, on cherche un pic ou une rayure sur le profil.

![Rz sur 5 sections de 0,8 mm : dans chaque section, on additionne le plus haut pic et le plus profond creux, mesurés depuis la ligne moyenne ; Rz est la moyenne des 5 hauteurs, ici ≈ 4,1 µm, pour un Ra de 0,74 µm](img/rug-rz.svg)

::: demonstration Rz n'est jamais plus petit que Ra

**Données.** Un profil $y$ compté depuis sa ligne moyenne, sur 5 sections de même longueur $\ell = L / 5$. Il coupe la ligne moyenne dans chaque section, donc $Z_{p,i} \geq 0$ et $Z_{v,i} \geq 0$.

**On cherche.** À comparer $R_z$ et $R_a$.

**Raisonnement.** Démonstration directe : on majore l'écart $|y|$ dans une section, puis on fait la moyenne des 5 sections.

:::: calcul D'une section à tout le profil
- [3] Dans la section $i$, le profil reste entre le creux et le pic, donc $-Z_{v,i} \leq y \leq Z_{p,i}$, d'où :

  $$|y| \leq Z_{p,i} + Z_{v,i}$$

- [4] L'intégrale conserve l'ordre. Le membre de droite est constant sur la section, donc la moyenne $M_i$ de $|y|$ sur cette section vérifie :

  $$M_i \leq Z_{p,i} + Z_{v,i}$$

- [4] Les 5 sections ont la même longueur, donc $R_a$ est la moyenne des 5 nombres $M_i$ :

  $$R_a = \frac{1}{5} \sum_{i=1}^{5} M_i$$

- [1] On remplace chaque $M_i$ par son majorant et on reconnaît $R_z$ :

  $$R_a \leq R_z$$

::::

**Conclusion.** Rz, en micromètres, est toujours au moins égal à Ra. Le rapport exact dépend de la forme du profil : l'exercice 2 trouve 4 pour des triangles, et l'exercice 3 trouve 21 pour des pointes isolées.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, université de Rennes 1, corollaire 2.2.1 et proposition 2.2.4](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) pour l'ordre et la relation de Chasles. Pour la définition de Rz : [Soraya Catché, *Analyse des défauts de paroi de trou*, thèse, université de Toulouse, 2013, partie I.4.1](https://theses.fr/2013ISAT0002.pdf).

:::

## Chaque procédé a sa plage de Ra

**Sur le schéma.**

- **Échelle.** Elle est logarithmique : chaque graduation vaut environ le double de la précédente. Les plans utilisent souvent ces valeurs.
- **Procédés.** Le tournage courant donne de 1,6 à 6,3 µm. La rectification donne de 0,2 à 0,8 µm. Le rodage et le polissage descendent sous 0,2 µm.
- **Prudence.** Ces plages sont des repères d'atelier. Avec une avance très faible, un tour peut faire mieux (exercice 7).
- **Interprétation.** Exiger un Ra, c'est donc orienter le choix du procédé de finition.

![Ordres de grandeur de Ra selon le procédé, sur une échelle logarithmique : rodage et polissage 0,05 à 0,2 µm ; rectification 0,2 à 0,8 µm ; tournage et fraisage fins 0,8 à 1,6 µm ; électroérosion 1,6 à 4 µm ; tournage et fraisage 1,6 à 6,3 µm](img/rug-procedes.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $y(x)$ | hauteur du profil à la position $x$ | en µm, $x$ en mm |
| $L$ | longueur d'évaluation | 4 mm, soit 5 × 0,8 mm |
| $\lambda_c$ | longueur de coupure du filtre, égale à la longueur de base | 0,8 mm |
| $R_a$ | moyenne des $\lvert y \rvert$ | 0,74 µm |
| $R_q$ | racine de la moyenne des $y^2$, écart type du profil | 0,91 µm |
| $Z_{p,i}$, $Z_{v,i}$ | plus haut pic, plus profond creux de la section $i$ | ≈ 2,1 et ≈ 1,7 µm (section 1) |
| $R_z$ | moyenne des 5 hauteurs pic + creux | ≈ 4,1 µm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Tolérancement<br/>ISO 1101 (Tle)"] --> R["État de surface :<br/>Ra, Rz (BUT)"]
    I["Intégrale,<br/>valeur moyenne (fil 1)"] --> R
    E["Moyenne,<br/>écart type (fil 4)"] --> R
    R --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

Après la taille ([cotes](tolerances-cotes-limites.md)) et la géométrie ([ISO 1101](tolerancement-geometrique-iso-1101.md)), l'état de surface descend à la plus petite échelle du plan. Ra est la valeur moyenne d'une fonction, calculée par une [intégrale](../fil-1-linearite/integrales.md) ; Rq est l'[écart type](../fil-4-statistiques/ecart-type-dispersion.md) du profil, comme pour une série de mesures.

La rugosité gêne aussi la mesure : la bille d'un palpeur de MMT, large de quelques millimètres, repose sur les sommets et ne voit pas les creux. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) en tiendra compte dans le choix du palpeur et du nombre de points.

# Exemple travaillé

**La portée de roulement de l'arbre.** Sur l'arbre Ø 50 g6 du fil rouge, la portée qui reçoit la bague intérieure du roulement porte le symbole √ Ra 0,8 sur le plan. On la contrôle au rugosimètre.

**Étape 1, pourquoi 0,8 µm.** La cote mesurée est celle des sommets du relief. Or, à l'outil coupant, la hauteur totale du profil vaut environ 4 fois Ra. Une portée tournée à Ra 3,2 µm a donc des sommets hauts d'environ $4 \times 3{,}2 = 12{,}8$ µm.

C'est presque toute la tolérance de 16 µm. Si une partie de ces sommets s'écrase au montage, le jeu entre l'arbre et le roulement augmente. À l'inverse, une portée polie à Ra 0,1 µm coûterait plus cher sans gain utile ici. Le plan retient Ra 0,8, obtenu par **rectification**.

**Étape 2, les conditions de mesure.** La surface est rectifiée. Pour un Ra attendu entre 0,1 et 2 µm, ISO 4288 donne alors une longueur de base de 0,8 mm. On mesure 5 longueurs de base :

$$L = 5 \times 0{,}8 = 4 \text{ mm}$$

**Étape 3, Ra.** Le rugosimètre calcule l'intégrale sur les 4 mm et affiche $R_a = 0{,}74$ µm. Comme $0{,}74 \leq 0{,}8$, la portée est conforme.

**Étape 4, Rz pour vérifier.** Il affiche aussi $R_z \approx 4{,}1$ µm :

:::: calcul Rapport Rz / Ra de la portée
- [3] On compare les deux paramètres par leur quotient :

  $$\frac{R_z}{R_a}$$

- [4] On garde Rz avec deux décimales, calculé sur les hauteurs arrondies au dixième : $R_z \approx 20{,}6 / 5 = 4{,}12$ µm.
- [2] On remplace par les valeurs :

  $$\frac{R_z}{R_a} \approx \frac{4{,}12}{0{,}74}$$

- [4] La division donne 5,56…, que l'on arrondit au dixième.
- [1] Résultat :

  $$\frac{R_z}{R_a} \approx 5{,}6$$

::::

Le rapport est dans le repère de 4 à 7 : rien ne signale un pic isolé. Avec $R_z = 20$ µm et le même Ra, le rapport serait 27 : il faudrait chercher une rayure ou une bavure que Ra ne montre pas.

![Exemple : profil relevé sur la portée de roulement, 4 mm en 5 sections de 0,8 mm ; Ra = 0,74 µm, sous la limite 0,8 µm ; Rz ≈ 4,1 µm, soit ≈ 5,6 fois Ra : pas de pic isolé](img/rug-graphe-ex.svg)

**Sur le graphe.**

- **Profil bleu.** Il oscille autour de la ligne moyenne, entre −2,8 et +2,4 µm.
- **Tirets gris.** Ils marquent les 5 sections de 0,8 mm.
- **Aires coloriées.** Entre le profil et la ligne moyenne, elles donnent Ra.
- **Interprétation.** Aucune pointe ne sort nettement des autres : le rapport Rz / Ra le confirme.

# Pièges classiques

> **Piège classique** : prendre Ra pour la profondeur des sillons.
>
> - **Copie fautive.** « Ra = 0,74 µm, donc aucun creux ne dépasse 0,74 µm. »
> - **Diagnostic.** Ra est une moyenne. Sur ce profil, le creux le plus profond atteint 2,8 µm.
> - **Correction.** Pour les extrêmes, on regarde Rz ou le profil lui-même.

> **Piège n°2** : oublier la valeur absolue.
>
> - **Copie fautive.** « Hauteurs 2 ; −2 ; 1 ; −1 µm : la moyenne est 0, donc Ra = 0. »
> - **Diagnostic.** Depuis la ligne moyenne, la moyenne des hauteurs est toujours nulle. Elle ne dit rien du relief.
> - **Correction.** On fait la moyenne des valeurs absolues : $R_a = (2 + 2 + 1 + 1) / 4 = 1{,}5$ µm.

> **Piège n°3** : comparer deux Ra mesurés dans des conditions différentes.
>
> - **Copie fautive.** « Le fournisseur trouve 0,6 et nous 0,9 : son appareil est faux. »
> - **Diagnostic.** Le filtre du rugosimètre dépend de la longueur de coupure. La changer change le Ra affiché.
> - **Correction.** On compare d'abord la longueur de coupure, la longueur d'évaluation et l'endroit mesuré.

> **Piège n°4** : exiger une surface très fine « par sécurité ».
>
> - **Copie fautive.** « Ra 0,1 partout, au lieu de Ra 0,8 : on est tranquille. »
> - **Diagnostic.** Il faut ajouter un polissage coûteux. De plus, une surface trop lisse peut mal retenir l'huile.
> - **Correction.** On choisit l'état de surface pour la fonction, zone par zone, comme une tolérance.

> **Piège n°5** : croire que Ra est proportionnel à l'avance.
>
> - **Copie fautive.** « Je double l'avance, donc Ra double. »
> - **Diagnostic.** En tournage, le Ra théorique varie comme $f^2$ (exercice 5).
> - **Correction.** Une avance doublée multiplie le Ra théorique par $2^2 = 4$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ra à partir de dix hauteurs

**Difficulté : 1/5**

**Énoncé.** Le rugosimètre relève dix hauteurs régulièrement espacées sur une portée. Elles sont comptées depuis la ligne moyenne, en µm : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3.

1. Vérifier que la moyenne des hauteurs est nulle.
2. Calculer Ra comme la moyenne des valeurs absolues.
3. La portée respecte-t-elle √ Ra 0,8 ?

**Solution**

1. **Moyenne.** Les hauteurs positives totalisent 4,3 µm, les négatives −4,3 µm : la moyenne vaut 0. C'est bien la ligne moyenne.
2. **Ra.** La somme des valeurs absolues vaut 8,6 µm, donc $R_a = 8{,}6 / 10 = 0{,}86$ µm.
3. **Verdict.** $0{,}86 > 0{,}8$ : la portée n'est pas conforme.

::: demonstration

**Données.** Dix hauteurs, en µm : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3 ; limite Ra 0,8 µm.

**On cherche.** La moyenne des hauteurs, puis Ra.

**Raisonnement.** Démonstration directe : pour des points régulièrement espacés, la valeur moyenne de $|y|$ sur la longueur est approchée par la moyenne des $n$ valeurs $|y_k|$ :

$$R_a \approx \frac{|y_1| + |y_2| + \dots + |y_n|}{n}$$

**Étape 1, la moyenne des hauteurs.** On regroupe les positives puis les négatives :

$$1{,}4 + 0{,}6 + 1{,}1 + 0{,}9 + 0{,}3 = 4{,}3$$

Les négatives donnent la même somme au signe près :

$$-0{,}9 - 1{,}5 - 0{,}4 - 1{,}2 - 0{,}3 = -4{,}3$$

Le total est nul, donc la moyenne aussi.

**Étape 2, Ra.** On ajoute les valeurs absolues, soit $4{,}3 + 4{,}3 = 8{,}6$, puis on divise par le nombre de points :

$$R_a \approx \frac{8{,}6}{10} = 0{,}86 \text{ µm}$$

**Conclusion.** $R_a = 0{,}86$ µm, au-dessus de la limite 0,8 µm : la portée est refusée.

:::

```python run
HEIGHTS_UM = [1.4, -0.9, 0.6, -1.5, 1.1, -0.4, 0.9, -1.2, 0.3, -0.3]
RA_LIMIT_UM = 0.8

mean_height = sum(HEIGHTS_UM) / len(HEIGHTS_UM)
ra = sum(abs(height) for height in HEIGHTS_UM) / len(HEIGHTS_UM)
verdict = "conforme" if ra <= RA_LIMIT_UM else "non conforme"
print(f"moyenne des hauteurs : {abs(mean_height):.2f} µm".replace(".", ","))
print(f"Ra = {ra:.2f} µm".replace(".", ","))
print(f"√ Ra 0,8 : {verdict}")
```

![Exercice 1 : dix hauteurs relevées depuis la ligne moyenne : 1,4 ; −0,9 ; 0,6 ; −1,5 ; 1,1 ; −0,4 ; 0,9 ; −1,2 ; 0,3 ; −0,3 µm ; leurs valeurs absolues ont pour moyenne Ra = 0,86 µm, au-dessus de la limite 0,8 µm](img/rug-dix.svg)

**Sur le graphe.**

- **Barres bleues.** Ce sont les dix hauteurs, au-dessus et en dessous de la ligne moyenne.
- **Tirets violets.** Ils sont à ± 0,86 µm : c'est Ra.
- **Tirets rouges.** Ils marquent la limite ± 0,8 µm, un peu plus serrée.
- **Interprétation.** Ra est la hauteur moyenne des barres, mesurée sans tenir compte de leur sens.

## Exercice 2 — Un profil en dents de scie

**Difficulté : 2/5**

Un profil a la forme de dents triangulaires régulières : crêtes à +6 µm, creux à −6 µm, droites entre les deux. Le motif se répète tous les 0,2 mm. Calculer Ra et Rz.

**Solution**

$R_a = 3$ µm et $R_z = 12$ µm, soit $R_z = 4 R_a$, dans le repère de 4 à 7.

::: demonstration

**Données.** Profil triangulaire de crêtes à $+c$ et de creux à $-c$, avec $c = 6$ µm, et de période $p = 0{,}2$ mm.

**On cherche.** Ra et Rz.

**Raisonnement.** Démonstration directe : on calcule l'intégrale de $|y|$ sur un motif qui se répète, puis on lit Rz.

**Étape 1, Ra.** Par symétrie, la ligne moyenne est $y = 0$. On part d'un point où le profil coupe cette ligne en montant. Pendant un quart de période, $|y|$ monte en ligne droite de 0 à $c$. L'intégrale est l'aire d'un triangle de base $p/4$ et de hauteur $c$ :

$$\int_0^{p/4} |y| \, \mathrm{d}x = \frac{1}{2} \times \frac{p}{4} \times c$$

Le profil répète ce triangle, ou son symétrique, sur chaque quart de période. La moyenne sur tout le profil est donc la moyenne sur un quart :

$$R_a = \frac{4}{p} \times \frac{1}{2} \times \frac{p}{4} \times c = \frac{c}{2}$$

**Étape 2, Rz.** Une section de 0,8 mm contient quatre périodes, donc une crête à $+c$ et un creux à $-c$ :

$$R_z = c + c = 2c$$

**Étape 3, application numérique.** On remplace $c$ par 6 µm :

$$R_a = \frac{6}{2} = 3 \text{ µm} \qquad R_z = 2 \times 6 = 12 \text{ µm}$$

**Conclusion.** $R_a = 3$ µm, la moitié de la crête, et $R_z = 12$ µm.

:::

```python run
SAMPLE_COUNT = 100_000
PROFILE_LENGTH_MM = 1.0
PERIOD_MM = 0.2
CREST_UM = 6.0
MIDDLE_OF_PERIOD = 0.5  # crête au milieu de la période

heights_um = []
for index in range(SAMPLE_COUNT):
    position_mm = index / SAMPLE_COUNT * PROFILE_LENGTH_MM
    # position dans la période, de 0 à 1
    phase = position_mm % PERIOD_MM / PERIOD_MM
    distance_to_middle = abs(phase - MIDDLE_OF_PERIOD)
    # triangle : −6 aux bords de la période, +6 au milieu
    height_um = CREST_UM * (1 - 4 * distance_to_middle)
    heights_um.append(height_um)

# par symétrie, la ligne moyenne est y = 0
ra = sum(abs(height) for height in heights_um) / SAMPLE_COUNT
rz = max(heights_um) - min(heights_um)
print(f"Ra = {ra:.2f} µm".replace(".", ","))
print(f"Rz = {rz:.1f} µm".replace(".", ","))
```

![Exercice 2 : profil triangulaire de crêtes à +6 µm et de creux à −6 µm ; les écarts à la ligne moyenne forment des triangles ; leur hauteur moyenne vaut la moitié de la crête : Ra = 3 µm ; Rz = 6 + 6 = 12 µm](img/rug-graphe-ex1.svg)

**Sur le graphe.**

- **Triangles coloriés.** Entre le profil et la ligne moyenne, leur hauteur moyenne vaut 3 µm, la moitié de la crête.
- **Tirets violets.** Ils sont à ± 3 µm : c'est Ra.
- **Flèche orange.** Elle couvre toute la hauteur, de −6 à +6 µm : c'est Rz.
- **Interprétation.** Pour un profil triangulaire, Ra vaut exactement la moitié de la crête.

## Exercice 3 — Même Ra, surfaces différentes

**Difficulté : 3/5**

Deux profils ont pratiquement le même Ra, ≈ 1 µm. Le profil A est une sinusoïde d'amplitude $\pi/2 \approx 1{,}57$ µm et de période 1 mm. Le profil B est lisse sur 95 % de sa longueur, avec une pointe triangulaire de 21 µm de haut, large de 0,05 mm, chaque millimètre.

Calculer Rq et Rz pour chacun. Les deux profils se répètent chaque millimètre. Pour simplifier, on prend ici pour Rz la hauteur entre le plus haut pic et le plus profond creux sur une période de 1 mm. Quel profil est le plus dangereux pour un joint ?

**Solution**

Pour A, $R_q \approx 1{,}11$ µm et $R_z \approx 3{,}1$ µm ; pour B, $R_q \approx 2{,}66$ µm et $R_z = 21$ µm, près de sept fois plus. Les carrés de Rq donnent tout leur poids aux pointes, comme l'écart type voit les valeurs extrêmes qu'une moyenne écrase.

Le profil B est le plus dangereux : ses pointes peuvent user ou couper la lèvre du joint. Ra seul ne les aurait pas montrées.

::: demonstration Le profil sinusoïdal A

**Données.** $y(x) = a \sin\left(\dfrac{2\pi x}{p}\right)$ avec $a = \pi / 2$ µm et $p = 1$ mm.

**On cherche.** Ra, Rq et Rz.

**Raisonnement.** Démonstration directe par le calcul intégral. La ligne moyenne est $y = 0$, car le sinus a une moyenne nulle sur une période.

**Étape 1, Ra.** La fonction $|y|$ est périodique de période $p/2$. Sa valeur moyenne sur le profil est donc sa valeur moyenne sur $[0 \,; p/2]$, où $|y| = y$.

:::: calcul Ra d'une sinusoïde
- [3] On écrit la valeur moyenne sur $[0 \,; p/2]$ :

  $$R_a = \frac{2}{p} \int_0^{p/2} a \sin\left(\frac{2\pi x}{p}\right) \mathrm{d}x$$

- [4] Une primitive de $\sin\left(\frac{2\pi x}{p}\right)$ est $-\frac{p}{2\pi} \cos\left(\frac{2\pi x}{p}\right)$ :

  $$R_a = \frac{2a}{p} \times \frac{p}{2\pi} \left[ -\cos\left(\frac{2\pi x}{p}\right) \right]_0^{p/2}$$

- [4] Le crochet vaut $-\cos \pi + \cos 0 = 2$, et $p$ se simplifie.
- [1] Résultat :

  $$R_a = \frac{2a}{\pi}$$

::::

**Étape 2, Rq.** Rq est la racine de la moyenne de $y^2$.

:::: calcul Rq d'une sinusoïde
- [4] On linéarise le carré, avec $\theta = 2\pi x / p$ :

  $$\sin^2 \theta = \frac{1 - \cos 2\theta}{2}$$

- [3] Sur une période, $\cos 2\theta$ a une moyenne nulle. La moyenne de $\sin^2 \theta$ vaut donc $\frac{1}{2}$ :

  $$R_q^2 = \frac{a^2}{2}$$

- [1] On prend la racine carrée, avec $a > 0$ :

  $$R_q = \frac{a}{\sqrt{2}}$$

::::

**Étape 3, Rz.** La crête est à $+a$ et le creux à $-a$ :

$$R_z = 2a$$

**Étape 4, application numérique.** On remplace $a$ par $\pi / 2$ :

$$R_a = \frac{2}{\pi} \times \frac{\pi}{2} = 1 \text{ µm} \qquad R_q = \frac{\pi}{2\sqrt{2}} \approx 1{,}11 \text{ µm} \qquad R_z = \pi \approx 3{,}1 \text{ µm}$$

**Conclusion.** Pour le profil A, $R_a = 1$ µm, $R_q \approx 1{,}11$ µm et $R_z = \pi \approx 3{,}1$ µm ; le programme confirme ces valeurs.

:::

::: demonstration Le profil à pointes B

**Données.** Sur une période $p = 1$ mm, une pointe triangulaire de hauteur $h = 21$ µm et de base $w = 0{,}05$ mm, et $y = 0$ ailleurs.

**On cherche.** Ra, Rq et Rz.

**Raisonnement.** Démonstration directe : on place la ligne moyenne, puis on calcule les aires et les moyennes sur une période.

**Étape 1, la ligne moyenne.** Sa hauteur $m$ est la valeur moyenne de $y$, c'est-à-dire l'aire du triangle divisée par $p$ :

$$m = \frac{h w}{2 p}$$

**Étape 2, Ra.** Ra vaut deux fois l'aire au-dessus de la ligne moyenne, divisée par la longueur : c'est démontré dans [Ra, une moyenne d'aire](#ra-une-moyenne-d-aire). Au-dessus de $m$ reste le haut de la pointe. C'est un triangle semblable, de hauteur $h - m$ et de base $w (h - m) / h$ :

$$R_a = \frac{2}{p} \times \frac{1}{2} \times \frac{w (h - m)}{h} \times (h - m) = \frac{w (h - m)^2}{h p}$$

**Étape 3, Rq.** La formule rapide de la variance donne $R_q^2 = \overline{y^2} - m^2$, où $\overline{y^2}$ est la moyenne de $y^2$.

:::: calcul La moyenne de y² sur la pointe
- [3] La pointe est formée de deux moitiés symétriques de largeur $w/2$. Sur chacune, $y$ varie en ligne droite entre 0 et $h$ :

  $$\int y^2 \, \mathrm{d}x = 2 \int_0^{w/2} \left(\frac{2h}{w} \, x\right)^2 \mathrm{d}x$$

- [4] Une primitive de $x^2$ est $x^3 / 3$ :

  $$\int y^2 \, \mathrm{d}x = 2 \times \frac{4h^2}{w^2} \times \frac{(w/2)^3}{3} = \frac{w h^2}{3}$$

- [1] On divise par $p$, on retranche $m^2$ et on prend la racine carrée :

  $$R_q = \sqrt{\frac{w h^2}{3 p} - m^2}$$

::::

**Étape 4, Rz.** Le plus haut pic est à $h - m$ au-dessus de la ligne moyenne. La partie lisse est à $m$ en dessous :

$$R_z = (h - m) + m = h$$

**Étape 5, application numérique.** La ligne moyenne est à $m = 21 \times 0{,}05 / 2 = 0{,}525$ µm, donc $h - m = 20{,}475$ µm :

$$R_a = \frac{0{,}05 \times 20{,}475^2}{21 \times 1} \approx 0{,}998 \text{ µm}$$

De même pour Rq :

$$R_q = \sqrt{\frac{0{,}05 \times 21^2}{3} - 0{,}525^2} = \sqrt{7{,}074\,375} \approx 2{,}66 \text{ µm}$$

**Conclusion.** Pour le profil B, $R_a \approx 0{,}998$ µm, soit ≈ 1 µm comme A, mais $R_q \approx 2{,}66$ µm et $R_z = 21$ µm.

:::

```python run
import math

SAMPLE_COUNT = 200_000
PROFILE_LENGTH_MM = 1.0  # une période de A, une pointe de B
AMPLITUDE_A_UM = math.pi / 2
PEAK_HEIGHT_B_UM = 21.0
PEAK_CENTER_B_MM = 0.5
PEAK_HALF_WIDTH_B_MM = 0.025  # pointe large de 0,05 mm


def roughness_parameters(heights_um):
    count = len(heights_um)
    mean_line = sum(heights_um) / count
    deviations = [height - mean_line for height in heights_um]
    ra = sum(abs(deviation) for deviation in deviations) / count
    mean_square = sum(deviation ** 2 for deviation in deviations) / count
    rq = math.sqrt(mean_square)
    # Rz pris sur une période, comme dans l'énoncé
    rz = max(deviations) - min(deviations)
    return round(ra, 2), round(rq, 2), round(rz, 1)


profile_a = []
profile_b = []
for index in range(SAMPLE_COUNT):
    position_mm = index / SAMPLE_COUNT * PROFILE_LENGTH_MM
    angle = 2 * math.pi * position_mm / PROFILE_LENGTH_MM
    profile_a.append(AMPLITUDE_A_UM * math.sin(angle))
    distance_mm = abs(position_mm - PEAK_CENTER_B_MM)
    if distance_mm < PEAK_HALF_WIDTH_B_MM:
        height_um = PEAK_HEIGHT_B_UM * (1 - distance_mm / PEAK_HALF_WIDTH_B_MM)
    else:
        height_um = 0.0
    profile_b.append(height_um)

for name, profile in (("A", profile_a), ("B", profile_b)):
    ra, rq, rz = roughness_parameters(profile)
    text = f"{name} : Ra = {ra:.2f} ; Rq = {rq:.2f} ; Rz = {rz:.1f} µm"
    print(text.replace(".", ","))
```

![Exercice 3 : deux profils de même Ra ≈ 1 µm ; A, une sinusoïde d'amplitude ≈ 1,57 µm : Rq ≈ 1,11 µm, Rz ≈ 3,1 µm ; B, une surface lisse à 95 % avec une pointe de 21 µm par millimètre : Rq ≈ 2,66 µm, Rz = 21 µm](img/rug-graphe-ex2.svg)

**Sur le graphe.**

- **Échelle.** Les deux profils sont dessinés à la même échelle.
- **Sinusoïde bleue.** Elle reste sous 2 µm.
- **Profil rouge.** Presque plat, il monte à 21 µm à chaque pointe.
- **Interprétation.** Des trois paramètres affichés sous chaque profil, seul Ra est le même, à l'arrondi près.

## Exercice 4 — Une rayure que Ra ne voit pas

**Difficulté : 3/5**

**Énoncé.** La portée d'un joint à lèvre exige Ra ≤ 0,4 µm et Rz ≤ 2,5 µm. Le rugosimètre affiche Ra = 0,35 µm et donne, pour chacune des 5 sections, le plus haut pic $Z_p$ et le plus profond creux $Z_v$, en µm :

| Section | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $Z_p$ | 1,1 | 1,2 | 1,0 | 1,1 | 1,2 |
| $Z_v$ | 1,0 | 0,9 | 1,1 | 1,0 | 4,6 |

1. Calculer Rz. La portée est-elle conforme ?
2. Calculer le rapport Rz / Ra. Que signale-t-il ?
3. Que vaudrait Rz sans la section 5 ? Pour simplifier, on garde le même Ra.

**Solution**

1. **Rz.** Les hauteurs pic + creux valent 2,1 dans les quatre premières sections et 5,8 dans la cinquième ; $R_z = 14{,}2 / 5 = 2{,}84$ µm, au-dessus de 2,5. Ra est bon, mais la portée est refusée.
2. **Le rapport.** $2{,}84 / 0{,}35 \approx 8{,}1$, au-delà du repère de 4 à 7. Le tableau montre pourquoi : la section 5 a un creux isolé de 4,6 µm, qui fait penser à une rayure.
3. **Sans la section 5.** Rz vaudrait 2,1 µm, et le rapport $2{,}1 / 0{,}35 = 6$ : dans le repère, sans défaut isolé.

::: demonstration

**Données.** Ra = 0,35 µm ; limites Ra ≤ 0,4 et Rz ≤ 2,5 µm ; les 5 couples $(Z_{p,i} \,;\, Z_{v,i})$ du tableau.

**On cherche.** Rz, le rapport Rz / Ra et le verdict.

**Raisonnement.** Démonstration directe : on applique la formule de Rz section par section, puis on compare le rapport au repère de 4 à 7.

**Étape 1, les formules.** On note $H_i$ la hauteur pic + creux de la section $i$ :

$$H_i = Z_{p,i} + Z_{v,i}$$

Rz est leur moyenne :

$$R_z = \frac{H_1 + H_2 + H_3 + H_4 + H_5}{5}$$

**Étape 2, les hauteurs par section.** On remplace par les valeurs du tableau :

- **Sections 1 et 4.** $1{,}1 + 1{,}0 = 2{,}1$ µm.
- **Section 2.** $1{,}2 + 0{,}9 = 2{,}1$ µm.
- **Section 3.** $1{,}0 + 1{,}1 = 2{,}1$ µm.
- **Section 5.** $1{,}2 + 4{,}6 = 5{,}8$ µm.

**Étape 3, Rz.** On fait la moyenne des cinq hauteurs :

$$R_z = \frac{4 \times 2{,}1 + 5{,}8}{5} = \frac{14{,}2}{5} = 2{,}84 \text{ µm} > 2{,}5 \text{ µm}$$

**Étape 4, le rapport.** On divise par Ra :

$$\frac{R_z}{R_a} = \frac{2{,}84}{0{,}35} \approx 8{,}1 > 7$$

**Étape 5, sans la section 5.** Les quatre hauteurs restantes valent toutes 2,1 :

$$\frac{2{,}1}{0{,}35} = 6$$

**Conclusion.** Ra seul, 0,35 µm, aurait fait accepter la pièce. Rz, 2,84 µm, la fait refuser. Le rapport 8,1 invite à regarder le profil : le creux de 4,6 µm est dans la section 5.

:::

```python run
PEAKS_UM = [1.1, 1.2, 1.0, 1.1, 1.2]
VALLEYS_UM = [1.0, 0.9, 1.1, 1.0, 4.6]
RA_UM = 0.35
RA_LIMIT_UM = 0.4
RZ_LIMIT_UM = 2.5
USUAL_RATIO_MAX = 7


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


heights = [peak + valley for peak, valley in zip(PEAKS_UM, VALLEYS_UM)]
rz = sum(heights) / len(heights)
ratio = rz / RA_UM
print("hauteurs :", " ; ".join(fr(height, 1) for height in heights))
print(f"Rz = {fr(rz)} µm, Ra = {fr(RA_UM)} µm")
conform = RA_UM <= RA_LIMIT_UM and rz <= RZ_LIMIT_UM
print("portée :", "conforme" if conform else "refusée")
comment = "à examiner" if ratio > USUAL_RATIO_MAX else "dans le repère"
print(f"Rz / Ra = {fr(ratio, 1)} ({comment})")
rz_without_scratch = sum(heights[:-1]) / (len(heights) - 1)
ratio_without_scratch = rz_without_scratch / RA_UM
print(f"sans la section 5 : Rz / Ra = {fr(ratio_without_scratch, 1)}")
```

![Exercice 4 : hauteurs pic + creux des 5 sections : 2,1 ; 2,1 ; 2,1 ; 2,1 ; 5,8 µm ; Rz = 2,84 µm dépasse la limite 2,5 µm alors que Ra = 0,35 µm respecte 0,4 µm ; la section 5 porte une rayure de 4,6 µm de profondeur](img/rug-rayure.svg)

**Sur le graphe.**

- **Barres bleues.** Ce sont les hauteurs pic + creux des sections 1 à 4, toutes à 2,1 µm.
- **Barre rouge.** La section 5 monte à 5,8 µm, à cause d'un creux de 4,6 µm.
- **Tirets.** Rz = 2,84 µm, en violet, dépasse la limite 2,5 µm, en rouge.
- **Interprétation.** Une seule rayure peut faire fuir un joint. Ra fait la moyenne de tout le profil : la rayure s'y voit à peine.

## Exercice 5 — L'avance qui fixe la rugosité en tournage

**Difficulté : 4/5**

**Énoncé.** En tournage, l'outil a un bec arrondi de rayon $r = 0{,}8$ mm et avance de $f$ mm à chaque tour. Il laisse une suite d'arcs de cercle de largeur $f$. L'avance est petite devant le rayon : on peut remplacer chaque arc par la parabole $y = x^2 / (2r)$, pour $x$ entre $-f/2$ et $f/2$.

1. On note $R_t$ la hauteur totale du profil, du creux à la crête. Montrer que $R_t = f^2 / (8r)$.
2. Montrer que la ligne moyenne est à la hauteur $R_t / 3$, puis que $R_a = 4 R_t / (9\sqrt{3})$.
3. En déduire l'avance maximale théorique pour un tournage fin à Ra ≤ 1,6 µm, puis le réglage à choisir par pas de 0,01 mm/tr.

**Solution**

1. **Hauteur totale.** Au bord de l'arc, $y = (f/2)^2 / (2r) = f^2 / (8r)$.
2. **Ligne moyenne et Ra.** La valeur moyenne de la parabole sur l'arc vaut $R_t / 3$ ; l'aire des écarts donne $R_a = 4 R_t / (9\sqrt{3}) \approx 0{,}257 \, R_t$, soit $R_a = f^2 / (18\sqrt{3} \, r) \approx f^2 / (31{,}2 \, r)$.
3. **Avance maximale.** $f \leq \sqrt{18\sqrt{3} \times 0{,}8 \times 0{,}0016} \approx 0{,}1998$ mm/tr. À 0,20 mm/tr, Ra vaudrait 1,604 µm, un peu trop : on règle 0,19 mm/tr. À l'avance limite, $R_t \approx 6{,}2$ µm, environ 3,9 fois Ra.

::: demonstration

**Données.** Rayon de bec $r = 0{,}8$ mm ; avance $f$ ; profil $y = x^2 / (2r)$ sur $[-f/2 \,;\, f/2]$ ; Ra visé 1,6 µm, soit 0,0016 mm ; réglage par pas de 0,01 mm/tr.

**On cherche.** $R_t$, la ligne moyenne, Ra en fonction de $f$, puis l'avance maximale.

**Raisonnement.** Démonstration directe : on calcule des [intégrales](../fil-1-linearite/integrales.md) sur un seul arc, car le profil le répète à chaque tour.

**Étape 1, la hauteur totale.** On note $b = f/2$ la demi-avance. Le creux est en $x = 0$, les crêtes en $x = \pm b$ :

$$R_t = \frac{b^2}{2r} = \frac{f^2}{8r}$$

**Étape 2, la ligne moyenne.** Sa hauteur $\bar{y}$ est la valeur moyenne de $y$ sur l'arc.

:::: calcul La hauteur de la ligne moyenne
- [3] On écrit la valeur moyenne sur $[-b \,;\, b]$ :

  $$\bar{y} = \frac{1}{2b} \int_{-b}^{b} \frac{x^2}{2r} \, \mathrm{d}x$$

- [4] Une primitive de $x^2$ est $x^3 / 3$, donc l'intégrale vaut $2b^3 / (6r)$ :

  $$\bar{y} = \frac{1}{2b} \times \frac{2b^3}{6r} = \frac{b^2}{6r}$$

- [1] On reconnaît $R_t = b^2 / (2r)$ :

  $$\bar{y} = \frac{R_t}{3}$$

::::

**Étape 3, Ra.** On pose $u = x / b$. L'écart à la ligne moyenne s'écrit alors $R_t \, (u^2 - 1/3)$, pour $u$ dans $[-1 \,;\, 1]$. Par symétrie, on fait la moyenne sur $[0 \,;\, 1]$. L'écart change de signe en $u_0 = 1/\sqrt{3}$, où $u_0^2 = 1/3$.

:::: calcul Les deux aires, puis Ra
- [3] Entre 0 et $u_0$, le profil est sous la ligne moyenne :

  $$\int_0^{u_0} \left(\frac{1}{3} - u^2\right) \mathrm{d}u = \frac{u_0}{3} - \frac{u_0^3}{3}$$

- [4] Comme $u_0^3 = u_0 / 3$, on réduit :

  $$\frac{u_0}{3} - \frac{u_0}{9} = \frac{2 u_0}{9}$$

- [4] L'aire au-dessus de la ligne moyenne est égale à l'aire en dessous. Entre $u_0$ et 1, on trouve donc aussi $2 u_0 / 9$.
- [3] On ajoute les deux aires, avec $u_0 = 1/\sqrt{3}$ :

  $$R_a = R_t \times \frac{4 u_0}{9} = \frac{4}{9\sqrt{3}} \, R_t$$

- [1] On remplace $R_t$ par $f^2 / (8r)$ :

  $$R_a = \frac{f^2}{18\sqrt{3} \, r}$$

::::

**Étape 4, l'avance maximale.** Les longueurs sont positives, donc la condition $R_a \leq R_{a,\text{max}}$ s'écrit :

$$f \leq \sqrt{18\sqrt{3} \, r \, R_{a,\text{max}}}$$

**Étape 5, application numérique.** On prend $18\sqrt{3} \approx 31{,}18$ et des longueurs en mm :

$$f \leq \sqrt{31{,}18 \times 0{,}8 \times 0{,}0016} \approx 0{,}1998 \text{ mm/tr}$$

Au pas de 0,01, le plus grand réglage sous cette limite est 0,19 mm/tr. À l'avance limite, $R_t = R_a \times 9\sqrt{3} / 4 \approx 3{,}9 \times 1{,}6 \approx 6{,}2$ µm.

**Conclusion.** Ra croît comme le carré de l'avance. Avec un bec de 0,8 mm, la limite théorique est 0,1998 mm/tr : on règle au plus 0,19 mm/tr. La surface réelle est souvent plus rugueuse que cette théorie (exercice 7).

**Source.** [Jun Qu, Albert J. Shih et Ronald O. Scattergood, *Development of the Cylindrical Wire EDM Process, Part 2*, *J. Manuf. Sci. Eng.*, vol. 124, 2002, équations (1) à (8), site de l'université du Michigan](https://career.engin.umich.edu/wp-content/uploads/sites/51/2013/08/02_ASME_cylindrical_WEDM_2.pdf). L'article décrit la même suite d'arcs de cercle : hauteur totale, ligne moyenne, puis Ra. Il cite l'approximation par une parabole, utilisée ici.

:::

```python run
from math import sqrt

NOSE_RADIUS_MM = 0.8
TARGET_RA_MM = 0.0016          # 1,6 µm
FEED_STEP_MM = 0.01            # pas de réglage de l'avance
UM_PER_MM = 1000
SAMPLE_COUNT = 100_000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


max_feed = sqrt(18 * sqrt(3) * NOSE_RADIUS_MM * TARGET_RA_MM)
total_height = max_feed**2 / (8 * NOSE_RADIUS_MM)

# contrôle numérique : Ra du profil parabolique à cette avance
half = max_feed / 2
step = max_feed / SAMPLE_COUNT
xs = [-half + (index + 0.5) * step for index in range(SAMPLE_COUNT)]
ys = [x**2 / (2 * NOSE_RADIUS_MM) for x in xs]
mean_line = sum(ys) / SAMPLE_COUNT
ra = sum(abs(y - mean_line) for y in ys) / SAMPLE_COUNT

setting = int(max_feed / FEED_STEP_MM) * FEED_STEP_MM
print(f"avance maximale : {fr(max_feed, 4)} mm/tr")
print(f"réglage retenu : {fr(setting)} mm/tr")
print(f"Rt = {fr(total_height * UM_PER_MM)} µm")
print(f"Ra recalculé sur le profil : {fr(ra * UM_PER_MM)} µm")
print(f"Rt / Ra = {fr(total_height / ra)}")
```

![Exercice 5 : profil laissé par un bec de rayon 0,8 mm à l'avance limite, environ 0,20 mm/tr, très agrandi en hauteur ; arcs de largeur f ; hauteur totale Rt = f² / (8 r) ≈ 6,2 µm ; ligne moyenne à Rt / 3 au-dessus des creux ; Ra = 1,6 µm](img/rug-tournage.svg)

**Sur le graphe.**

- **Courbe bleue.** Ce sont trois arcs laissés par l'outil, un par tour ; les hauteurs sont très agrandies.
- **Ligne violette.** C'est la ligne moyenne, au tiers de la hauteur totale à partir des creux.
- **Zones coloriées.** Les écarts à la ligne moyenne ; leur hauteur moyenne vaut Ra = 1,6 µm.
- **Interprétation.** Doubler l'avance multiplie le Ra théorique par quatre. Doubler le rayon de bec le divise seulement par deux.

## Exercice 6 — Choisir la finition

**Difficulté : 4/5**

L'arbre du carter porte trois zones : la portée de roulement, Ra 0,8 exigé ; la portée du joint à lèvre, Ra 0,4 exigé ; le corps, sans exigence particulière. Sans exigence, l'atelier vise Ra 3,2. Toutes les valeurs sont en µm.

L'atelier dispose du tournage (Ra 2,5), du tournage fin (Ra 1,2), de la rectification (Ra 0,6) et de la superfinition (Ra 0,15). Plus le procédé est fin, plus il coûte cher.

1. Affecter le procédé le moins coûteux à chaque zone.
2. Le tournage fin peut-il suffire pour la portée du joint ?

![Exercice 6 : l'arbre du carter et ses trois zones ; la portée de roulement exige Ra 0,8 µm, la portée du joint à lèvre Ra 0,4 µm, le corps de l'arbre n'a pas d'exigence particulière (Ra 3,2 µm par défaut)](img/rug-arbre.svg)

**Solution**

1. On rectifie la portée de roulement ; on rectifie puis on superfinit la portée du joint ; le tournage suffit pour le corps.
2. Non : le tournage fin donne un Ra trois fois trop grand. Mesurer n'améliore pas la surface : c'est la **gamme d'usinage**, la liste ordonnée des opérations, qui doit prévoir le bon procédé.

La portée du joint demande deux opérations de finition. Dans la réalité, vérifiez aussi la notice du joint : elle peut donner un Ra minimal, car la lèvre a besoin d'un film d'huile.

::: demonstration

**Données.** Limites : 0,8 µm (roulement), 0,4 µm (joint), 3,2 µm par défaut (corps). Procédés, du moins fin au plus fin : 2,5 ; 1,2 ; 0,6 ; 0,15 µm.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque zone, on cherche le procédé le moins fin dont le Ra respecte la limite :

$$R_{a,\text{procédé}} \leq R_{a,\text{max}}$$

Cas de la portée de roulement. Le tournage fin ne passe pas, la rectification passe :

$$1{,}2 > 0{,}8 \qquad 0{,}6 \leq 0{,}8$$

Cas de la portée du joint. La rectification ne passe pas, seule la superfinition passe :

$$0{,}6 > 0{,}4 \qquad 0{,}15 \leq 0{,}4$$

Cas du corps. Le tournage passe déjà :

$$2{,}5 \leq 3{,}2$$

Pour la question 2, on compare le tournage fin à la limite du joint : $1{,}2 / 0{,}4 = 3$.

**Conclusion.** Rectification pour le roulement, superfinition pour le joint, tournage pour le corps ; le tournage fin donne un Ra trois fois trop grand pour le joint.

:::

```python run
# Ra obtenu par chaque procédé, en µm, du moins fin au plus fin
PROCESS_RA_UM = {"tournage": 2.5, "tournage fin": 1.2,
                 "rectification": 0.6, "superfinition": 0.15}
# Ra maximal exigé pour chaque zone, en µm
ZONE_LIMIT_UM = {"portée de roulement": 0.8, "portée du joint": 0.4,
                 "corps": 3.2}

for zone, limit in ZONE_LIMIT_UM.items():
    passing = [name for name, ra in PROCESS_RA_UM.items() if ra <= limit]
    choice = passing[0] if passing else "aucun procédé"
    print(f"{zone} (Ra ≤ {limit}) : {choice}".replace(".", ","))

fine_turning_ra = PROCESS_RA_UM["tournage fin"]
seal_limit = ZONE_LIMIT_UM["portée du joint"]
ratio = fine_turning_ra / seal_limit
print(f"tournage fin / limite du joint = {ratio:.0f}")
```

![Exercice 6 : Ra obtenu par chaque procédé de l'atelier (tournage 2,5 ; tournage fin 1,2 ; rectification 0,6 ; superfinition 0,15 µm) face aux exigences : la portée de roulement (Ra ≤ 0,8) accepte la rectification et la superfinition ; la portée de joint (Ra ≤ 0,4) n'accepte que la superfinition](img/rug-graphe-ex3.svg)

**Sur le graphe.**

- **Tirets verticaux.** Ce sont les limites des deux portées, 0,4 et 0,8 µm.
- **Point vert.** La superfinition est à gauche des deux limites.
- **Point orange.** La rectification passe sous 0,8 mais pas sous 0,4.
- **Points rouges.** Les deux tournages restent à droite des deux limites.
- **Interprétation.** Chaque limite élimine des procédés : la plus sévère impose le plus coûteux.

## Exercice 7 — Régler l'avance de finition de la portée (exercice pivot : réglage de la finition)

**Difficulté : 5/5**

**Énoncé.** La portée de roulement de l'arbre, longue de 30 mm, exige Ra ≤ 0,8 µm. Pour cette série, on la finit au tour, sans rectification, avec une avance deux fois plus faible que dans l'exercice 5. Le bec a un rayon $r = 0{,}8$ mm et l'arbre tourne à 1 200 tr/min. D'après l'exercice 5, le Ra théorique vaut $f^2 / (18\sqrt{3} \, r)$.

L'atelier tourne aujourd'hui à $f = 0{,}10$ mm/tr. Sur 8 pièces, le rugosimètre a donné, en µm : 0,52 ; 0,58 ; 0,49 ; 0,61 ; 0,55 ; 0,57 ; 0,50 ; 0,58.

L'atelier a choisi cette règle : le réglage est sûr si la moyenne des Ra plus trois écarts types ne dépasse pas 0,8 µm. La machine se règle par pas de 0,01 mm/tr.

![Exercice 7 : la portée de roulement de 30 mm, finie au tour par un outil de bec 0,8 mm qui avance de f à chaque tour ; Ra exigé 0,8 µm ; à 1 200 tr/min, une passe dure 30 / (f × 1 200) minutes](img/rug-reglage.svg)

**Rappel.** [La moyenne et l'écart type](../fil-4-statistiques/ecart-type-dispersion.md) d'une série. La moyenne $\bar{x}$ est la somme des valeurs divisée par leur nombre. L'écart type $\sigma$ est la racine de la moyenne des carrés des écarts à $\bar{x}$.

**Rappel.** [La fonction carré](../fil-1-linearite/fonctions-reference-second-degre.md) est croissante sur $[0 \,;\, +\infty[$ : pour $f \geq 0$, $f^2 \leq k$ équivaut à $f \leq \sqrt{k}$.

1. Calculer la moyenne et l'écart type des 8 Ra. Le réglage actuel est-il sûr ?
2. Calculer le Ra théorique à 0,10 mm/tr. On admet que la différence $d$ entre la moyenne mesurée et la théorie reste la même quand l'avance change, et l'écart type aussi. Combien vaut $d$ ?
3. Quelle est la plus grande avance réglable qui reste sûre ?
4. Quel temps de passe gagne-t-on par pièce ? Faut-il changer le réglage ?

**Solution**

1. **La série.** $\bar{x} = 4{,}40 / 8 = 0{,}55$ µm et $\sigma = 0{,}04$ µm. $0{,}55 + 3 \times 0{,}04 = 0{,}67 \leq 0{,}8$ : le réglage est sûr, avec de la marge.
2. **La différence avec la théorie.** À 0,10 mm/tr, le Ra théorique vaut environ 0,40 µm. La surface réelle est plus rugueuse de $d = 0{,}55 - 0{,}40 = 0{,}15$ µm. Les vibrations et l'usure de l'outil peuvent l'expliquer.
3. **L'avance maximale.** Il faut un Ra théorique d'au plus $0{,}8 - 0{,}12 - 0{,}15 = 0{,}53$ µm, d'où une avance limite d'environ 0,115 mm/tr : on règle 0,11 mm/tr. À 0,12 mm/tr, on prévoirait $0{,}58 + 0{,}15 + 0{,}12 = 0{,}85 > 0{,}8$.
4. **Le gain.** Une passe dure 15 s à 0,10 mm/tr et environ 13,6 s à 0,11 mm/tr : on gagne 1,4 s par pièce.

**Décision : régler la finition à 0,11 mm/tr.** Le Ra moyen prévu est 0,64 µm, et 0,76 µm avec trois écarts types. Le gain est petit et la marge diminue : on contrôle Ra sur les premières pièces avant de lancer la série.

::: demonstration

**Données.** Huit Ra mesurés à $f = 0{,}10$ mm/tr ; limite $R_{a,\text{max}} = 0{,}8$ µm ; rayon $r = 0{,}8$ mm. La portée mesure $s = 30$ mm, l'arbre tourne à $N = 1\,200$ tr/min, et l'avance se règle par pas de 0,01 mm/tr.

**On cherche.** La moyenne et l'écart type, la différence $d$ avec la théorie, l'avance maximale sûre et le gain de temps.

**Raisonnement.** Démonstration directe : la série donne la dispersion, la formule de l'exercice 5 donne l'effet de l'avance, et l'on combine les deux sous la limite.

**Étape 1, la condition en symboles.** On note $R_{a,\text{th}}$ le Ra théorique et $d = \bar{x} - R_{a,\text{th}}$ la différence mesurée au réglage actuel. La règle de l'atelier s'écrit :

$$\frac{f^2}{18\sqrt{3} \, r} + d + 3\sigma \leq R_{a,\text{max}}$$

:::: calcul Isoler l'avance
- [3] On retranche $d + 3\sigma$ aux deux membres :

  $$\frac{f^2}{18\sqrt{3} \, r} \leq R_{a,\text{max}} - d - 3\sigma$$

- [4] On multiplie par $18\sqrt{3} \, r$, qui est positif : le sens de l'inégalité ne change pas.
- [4] Comme $f \geq 0$ et que la fonction carré est croissante sur $[0 \,;\, +\infty[$, on prend la racine carrée.
- [1] Résultat :

  $$f \leq \sqrt{18\sqrt{3} \, r \, \big(R_{a,\text{max}} - d - 3\sigma\big)}$$

::::

**Étape 2, la durée d'une passe.** L'outil parcourt la longueur $s$ à raison de $f \times N$ millimètres par minute :

$$t = \frac{s}{f \, N}$$

**Étape 3, la moyenne et l'écart type.** Les huit valeurs ont pour somme 4,40 :

$$\bar{x} = \frac{4{,}40}{8} = 0{,}55 \text{ µm}$$

Les écarts à 0,55 valent −0,03 ; 0,03 ; −0,06 ; 0,06 ; 0 ; 0,02 ; −0,05 ; 0,03. La somme de leurs carrés vaut 0,0128 :

$$\sigma = \sqrt{\frac{0{,}0128}{8}} = \sqrt{0{,}0016} = 0{,}04 \text{ µm}$$

Le réglage actuel respecte la règle :

$$0{,}55 + 3 \times 0{,}04 = 0{,}67 \leq 0{,}8$$

**Étape 4, la différence avec la théorie.** Avec $18\sqrt{3} \approx 31{,}18$ et des longueurs en mm :

$$R_{a,\text{th}} = \frac{0{,}10^2}{31{,}18 \times 0{,}8} \approx 0{,}00040 \text{ mm} = 0{,}40 \text{ µm}$$

La différence vaut donc $d = 0{,}55 - 0{,}40 = 0{,}15$ µm.

**Étape 5, l'avance maximale.** Il reste $0{,}8 - 0{,}15 - 0{,}12 = 0{,}53$ µm pour le Ra théorique :

$$f \leq \sqrt{31{,}18 \times 0{,}8 \times 0{,}00053} \approx 0{,}115 \text{ mm/tr}$$

Au pas de 0,01, on retient 0,11. On contrôle 0,11 puis 0,12, en ajoutant $d$ et $3\sigma$ au Ra théorique :

$$0{,}49 + 0{,}15 + 0{,}12 = 0{,}76 \leq 0{,}8 \qquad 0{,}58 + 0{,}15 + 0{,}12 = 0{,}85 > 0{,}8$$

**Étape 6, le temps de passe.** On compare les deux réglages :

$$t_{0,10} = \frac{30}{0{,}10 \times 1\,200} = 0{,}25 \text{ min} = 15 \text{ s} \qquad t_{0,11} = \frac{30}{0{,}11 \times 1\,200} \approx 0{,}227 \text{ min} \approx 13{,}6 \text{ s}$$

**Étape 7, une vérification.** Huit pièces, c'est peu. Si l'on estime l'écart type de toute la production en divisant par $8 - 1 = 7$, on trouve 0,043 µm au lieu de 0,04. La prévision à 0,11 mm/tr reste sous 0,8 µm : la décision ne change pas.

**Conclusion.** L'avance 0,11 mm/tr respecte la règle : 0,76 µm avec trois écarts types, pour 0,8 µm exigé. Elle fait gagner 1,4 s par pièce. À 0,12 mm/tr, la limite serait dépassée.

:::

```python run
from math import sqrt
from statistics import mean, pstdev

MEASURED_RA_UM = [0.52, 0.58, 0.49, 0.61, 0.55, 0.57, 0.50, 0.58]
CURRENT_FEED = 0.10        # mm/tr
NOSE_RADIUS_MM = 0.8
RA_LIMIT_UM = 0.8
SIGMA_COUNT = 3
FEED_STEP = 0.01           # mm/tr
LENGTH_MM = 30.0
SPEED_RPM = 1200
UM_PER_MM = 1000
SECONDS_PER_MINUTE = 60


def theoretical_ra_um(feed):
    return feed**2 / (18 * sqrt(3) * NOSE_RADIUS_MM) * UM_PER_MM


def pass_time_s(feed):
    return LENGTH_MM / (feed * SPEED_RPM) * SECONDS_PER_MINUTE


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


average = mean(MEASURED_RA_UM)
sigma = pstdev(MEASURED_RA_UM)
margin = SIGMA_COUNT * sigma
offset = round(average - theoretical_ra_um(CURRENT_FEED), 2)
print(f"moyenne {fr(average)} µm, écart type {fr(sigma)} µm")
print(f"moyenne + 3 écarts types : {fr(average + margin)} µm")
current_theory = theoretical_ra_um(CURRENT_FEED)
print(f"Ra théorique à 0,10 : {fr(current_theory)} µm, d = {fr(offset)} µm")



def predicted_ra_um(feed):
    return theoretical_ra_um(feed) + offset + margin


steps = 1
while predicted_ra_um((steps + 1) * FEED_STEP) <= RA_LIMIT_UM:
    steps += 1
best_feed = steps * FEED_STEP
for feed in (best_feed, best_feed + FEED_STEP):
    print(f"f = {fr(feed)} mm/tr : prévu {fr(predicted_ra_um(feed))} µm")
gain = pass_time_s(CURRENT_FEED) - pass_time_s(best_feed)
print(f"avance retenue {fr(best_feed)} mm/tr, gain {fr(gain, 1)} s/pièce")
```

![Exercice 7 : Ra en fonction de l'avance ; courbe théorique f² / (31,18 × 0,8) ; courbe prévue en ajoutant la différence 0,15 et trois écarts types 0,12 ; à 0,10 mm/tr, 0,67 µm ; à 0,11 mm/tr, 0,76 µm sous la limite 0,8 ; à 0,12 mm/tr, 0,85 µm au-dessus ; avance limite ≈ 0,115 mm/tr](img/rug-reglage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est le Ra théorique, une parabole en fonction de l'avance.
- **Courbe violette.** C'est la valeur prévue avec trois écarts types : la courbe bleue relevée de 0,15 + 0,12 = 0,27 µm.
- **Tirets rouges.** La limite 0,8 µm coupe la courbe violette vers 0,115 mm/tr.
- **Points.** 0,10 et 0,11 sont sous la limite, en vert ; 0,12 la dépasse, en rouge.
- **Interprétation.** La théorie seule aurait autorisé 0,14 mm/tr. Avec la différence mesurée de 0,15 µm, le Ra moyen serait alors 0,94 µm : la plupart des pièces seraient refusées.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Karim affirme : « Ra vaut 0,8 µm, donc aucun creux n'est plus profond que 0,8 µm. » Vrai ou faux ? Justifiez par une phrase.
2. Quatre hauteurs régulièrement espacées valent 0,6 ; −0,2 ; 0,4 et −0,8 µm depuis la ligne moyenne. Calculez Ra.
3. Les 5 hauteurs pic + creux d'un profil valent 3,0 ; 3,4 ; 2,8 ; 3,2 et 7,6 µm. Son Ra vaut 0,5 µm.
   - **Question a.** Combien vaut Rz ?
   - **Question b.** Que faut-il vérifier sur ce profil, et pourquoi ?
4. En tournage, on divise l'avance par 2 sans changer d'outil. Que devient le Ra théorique ?
5. Cette question vient du cours sur l'écart type. Quatre pièces donnent un Ra de 0,4 ; 0,6 ; 0,4 et 0,6 µm. Calculez la moyenne et l'écart type.

**Solution**

1. **Faux.** Ra est une moyenne : certains creux sont plus profonds, d'autres moins. À revoir : [Pièges classiques](#pieges-classiques).
2. **0,5 µm.** $\boldsymbol{(0{,}6 + 0{,}2 + 0{,}4 + 0{,}8)/4 = 0{,}5}$. À revoir : [Ra, une moyenne d'aire](#ra-une-moyenne-d-aire) et l'exercice 1.
3. **On fait la moyenne, puis on compare à Ra.** À revoir : [Rz, la hauteur pic + creux](#rz-la-hauteur-pic-creux).
   - **Réponse a.** Rz vaut 4 µm : la somme des hauteurs est 20 µm, que l'on divise par 5.
   - **Réponse b.** Rz vaut 8 fois Ra, au-dessus du repère de 4 à 7. On cherche une rayure ou un pic dans la section 5.
4. **Il est divisé par 4,** car il varie comme le carré de l'avance. À revoir : l'exercice 5.
5. **Moyenne 0,5 µm, écart type 0,1 µm.** Les quatre écarts à la moyenne valent 0,1 en valeur absolue. À revoir : [écart type](../fil-4-statistiques/ecart-type-dispersion.md).

## L'essentiel

- Ra est la hauteur moyenne des écarts à la ligne moyenne :
  - $\boldsymbol{R_a = \dfrac{1}{L} \displaystyle\int_0^{L} |y(x)| \, \mathrm{d}x}$
- Rq est l'écart type du profil, toujours au moins égal à Ra :
  - $\boldsymbol{R_q = \sqrt{\dfrac{1}{L} \displaystyle\int_0^{L} y(x)^2 \, \mathrm{d}x}}$
- Rz est la moyenne des hauteurs pic + creux de 5 sections :
  - $\boldsymbol{R_z = \dfrac{1}{5} \displaystyle\sum_{i=1}^{5} (Z_{p,i} + Z_{v,i})}$
- En tournage, le Ra théorique varie comme le carré de l'avance :
  - $\boldsymbol{R_a = \dfrac{f^2}{18\sqrt{3} \, r}}$
- Un même Ra peut cacher des pointes ou une rayure : on regarde aussi Rz et le profil.
- Le Ra se choisit pour la fonction de la surface. Il se mesure avec des conditions fixées.
- Image mentale : une chaîne de montagnes. Ra dit l'écart moyen à l'altitude moyenne ; Rz dit la hauteur entre les sommets et les vallées.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un symbole d'état de surface | √ Ra 0,8 : Ra maximal en µm | Exemple travaillé |
| Calculer Ra | $R_a = \frac{1}{L} \int_0^L \lvert y \rvert \, \mathrm{d}x$, ou deux fois l'aire au-dessus divisée par $L$ | Les formules |
| Calculer Ra à partir de points relevés | moyenne des $\lvert y_k \rvert$ | Exercice 1 |
| Calculer Ra d'un profil périodique | aire sur un motif ; pour des triangles de crête $c$, $R_a = c/2$ | Exercice 2 |
| Calculer Rz | moyenne des 5 hauteurs pic + creux | Les formules |
| Détecter des pics isolés | comparer Rz (ou Rq) à Ra | Exercice 3 |
| Repérer une rayure | Rz section par section ; regarder le profil si Rz / Ra > 7 | Exercice 4 |
| Régler l'avance en tournage | $R_a \approx f^2 / (31{,}2 \, r)$ | Exercice 5 |
| Fixer les conditions de mesure | $L = 5\lambda_c$ ; pour Ra de 0,1 à 2 µm, $\lambda_c = 0{,}8$ mm | Exemple travaillé |
| Choisir la finition | plage de Ra de chaque procédé | Exercice 6 |
| Régler un procédé avec une marge statistique | Ra théorique + différence mesurée + $3\sigma \leq$ limite | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Soraya Catché, *Analyse des défauts de paroi de trou*, thèse, université de Toulouse, 2013](https://theses.fr/2013ISAT0002.pdf). Partie I.4.1 : rugosimètre, filtre, longueurs de base, Ra et Rz.
- [J.-C. Breton, *Intégrale de Riemann*, cours de L3, site de l'université de Rennes 1](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) : valeur moyenne, linéarité, relation de Chasles, positivité.
- [Jun Qu, Albert J. Shih et Ronald O. Scattergood, *Development of the Cylindrical Wire EDM Process, Part 2*, *J. Manuf. Sci. Eng.*, vol. 124, 2002, équations (1) à (8), site de l'université du Michigan](https://career.engin.umich.edu/wp-content/uploads/sites/51/2013/08/02_ASME_cylindrical_WEDM_2.pdf) : Ra d'une suite d'arcs de cercle (en anglais).
- [J.-F. Debongnie, *Compléments de fabrication mécanique et F.A.O.*, université de Liège, 2010](https://orbi.uliege.be/handle/2268/26025) : rugosité totale et Ra à l'outil coupant (chapitre 1), Ra théorique en tournage (chapitre 6).
- [Guide de fabricant sur les paramètres d'état de surface, en anglais, 2011, mis en ligne par l'université du Wisconsin-Madison](https://metrology.me.wisc.edu/wp-content/uploads/sites/225/2023/12/SFG.pdf) : tableau des longueurs de coupure d'ISO 4288.
- [ISO 21920-2:2021](https://www.iso.org/fr/standard/72226.html) et [ISO 21920-3:2021](https://www.iso.org/fr/standard/72228.html) : fiches des normes qui remplacent ISO 4287 et ISO 4288.
- [Programme national du BUT Génie mécanique et productique, annexe 10](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf) : ressources R2.04 et R3.07.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer la valeur moyenne d'une fonction, terminale](https://youtu.be/oVFHojz5y50)
- [Vidéo — MrMecamera : Rugosimètre par Yvan et Valentin](https://youtu.be/7q7AD9lr_ds)
- [Vidéos : rugosité, paramètres Ra et Rz (YouTube)](https://www.youtube.com/results?search_query=rugosit%C3%A9+Ra+Rz+%C3%A9tat+de+surface)
- [Vidéos : mesure au rugosimètre (YouTube)](https://www.youtube.com/results?search_query=rugosim%C3%A8tre+mesure+%C3%A9tat+de+surface)
- [Wikipédia, rugosité](https://fr.wikipedia.org/wiki/Rugosit%C3%A9)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
