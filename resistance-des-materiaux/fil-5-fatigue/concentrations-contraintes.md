---
id: Timmy-RDM-FAT-CCON-001
titre: Concentrations de contraintes
niveau: avance
classe: BAC+3
tags: [but-gmp, R2.02, R6.01, concentration de contraintes, coefficient Kt, entaille, épaulement, congé, gorge, solution de Kirsch, sensibilité à l'entaille, Kf, arbre]
metiers: [Conception mécanique et calcul]
ordre: 1
resume: Près d'un trou, d'une gorge ou d'un épaulement, la contrainte dépasse celle que donne la théorie des poutres. Ce cours apprend à chiffrer ce pic avec un coefficient de forme, à décider quand il faut en tenir compte selon le matériau et le chargement, puis à choisir un congé. Il traite un plat percé, une tige en fonte, l'arbre d'un treuil et la patte d'un vérin.
---

> **Fil rouge 5 (concentrations de contraintes et fatigue)** · **Vient de** : [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) (l'arbre du treuil, d = 45 mm, point A), [traction et compression](../fil-1-bases/traction-compression.md), [contraintes normales en flexion](../fil-2-flexion/contraintes-flexion.md), [torsion des arbres](../fil-1-bases/torsion.md) · **Sert à** : [fatigue et courbe de Wöhler](fatigue-wohler.md) (coefficient Kf), [diagramme de Haigh, Goodman et Miner](haigh-goodman-miner.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », mots clés : « lignes de forces – concentration de contraintes » · ressource R6.01 « Dimensionnement des Structures » : « Utiliser des critères de dimensionnement fourni par le code de calcul »

**À la fin de ce cours, vous saurez :**

- calculer la contrainte maximale au fond d'une entaille (exercices 1, 2 et 4) ;
- décider, selon le matériau et le chargement, s'il faut tenir compte du pic (exercices 1, 3 et 7) ;
- passer du coefficient théorique au coefficient de fatigue (exercice 5) ;
- choisir le rayon d'un congé ou l'épaisseur d'une pièce percée (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La contrainte nominale ne voit pas l'entaille

Les formules de la résistance des matériaux (RDM) des poutres, $\sigma = N/S$ en [traction](../fil-1-bases/traction-compression.md) ou $\sigma = 32\,M_f/(\pi d^3)$ en [flexion d'un arbre](../fil-3-composees/flexion-torsion-arbres.md), supposent une section qui varie lentement. On les appelle **contraintes nominales** : ce sont les contraintes « moyennes » que la théorie des poutres donne dans la section.

Une vraie pièce a des **accidents de forme** : un trou de goupille, une gorge de circlips, une rainure de clavette, un épaulement qui arrête un roulement. Près de ces **entailles**, la contrainte réelle dépasse nettement la contrainte nominale.

::: facile
La résistance des matériaux (RDM) des poutres donne une contrainte **nominale**.
Elle suppose une section qui change lentement.
Une vraie pièce a des trous, des gorges, des épaulements.
On les appelle des **entailles**.
Près d'une entaille, la vraie contrainte est plus grande.
:::

## Les lignes de force se resserrent

Imaginez l'effort qui traverse la pièce comme un écoulement d'eau dans un canal. Les **lignes de force** suivent la matière : loin de l'entaille, elles sont parallèles et régulièrement espacées.

Un trou est un obstacle : elles le contournent et se serrent sur ses bords. Un épaulement est un rétrécissement : elles plongent vers le petit diamètre et se serrent au pied du congé.

Là où les lignes se serrent, la contrainte augmente. Le point le plus chargé est toujours **au fond de l'entaille**, à la surface de la pièce.

![Lignes de force (allure) dans deux pièces tendues : 1. une large plaque percée d'un trou circulaire, les lignes contournent le trou et se resserrent sur ses bords haut et bas, où la contrainte est maximale ; 2. une barre à épaulement de diamètres D et d, les lignes se resserrent au pied du congé de rayon r](img/kt-lignes-force.svg)

::: facile
L'effort passe dans la pièce comme de l'eau dans un canal.
Un trou est un obstacle : les lignes le contournent.
Un épaulement est un rétrécissement : les lignes se serrent.
Lignes serrées : contrainte plus grande.
Le maximum est au fond de l'entaille, en surface.
:::

## Un pic très local, qui compte selon le matériau

Le surcroît de contrainte reste **très local**. Au bord d'un petit trou, la contrainte vaut 3 fois la contrainte nominale. À un rayon du bord, elle ne la dépasse plus que de 22 %. Ce pic n'a donc pas les mêmes conséquences partout :

- un acier **ductile** chargé une seule fois plastifie un tout petit volume au fond de l'entaille, et la matière voisine reprend l'effort ;
- un matériau **fragile** (fonte grise, céramique, verre) ne plastifie pas : la fissure part du pic ;
- une pièce chargée en **cycles** (un arbre qui tourne) se fissure par fatigue au fond de l'entaille, même sous la limite élastique.

```mermaid
flowchart TB
    A["Entaille :<br/>trou, gorge,<br/>épaulement"] --> B["Lignes de force<br/>resserrées"]
    B --> C["σ max = Kt σ nom"]
    C --> D["Acier ductile,<br/>statique :<br/>Kt souvent ignoré"]
    C --> E["Matériau fragile :<br/>Kt obligatoire"]
    C --> F["Fatigue :<br/>Kf = 1 + q (Kt − 1)"]
```

> **À retenir** : près d'une entaille, la contrainte maximale vaut $K_t$ fois la contrainte nominale. Un acier ductile chargé une seule fois supporte ce pic très local. Dans un matériau fragile ou une pièce qui tourne, une fissure peut en partir.

::: facile
Le pic de contrainte est tout petit en volume.
Acier ductile, charge une seule fois : il plastifie un peu, sans danger.
Matériau fragile : la fissure part du pic.
Pièce qui tourne : une fissure de fatigue part du pic.
:::

# Les formules

## Le coefficient théorique de concentration de contrainte

Le **coefficient théorique de concentration de contrainte** $K_t$ compare la contrainte maximale réelle, au fond de l'entaille, à la contrainte nominale. On écrit $K_{ts}$ pour une contrainte tangentielle (torsion) :

$$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}}} \qquad K_{ts} = \frac{\tau_{\max}}{\tau_{\text{nom}}}$$

Ce coefficient ne dépend que de la **forme** de l'entaille et du **type de sollicitation**, tant que le matériau reste élastique. Il ne dépend ni du matériau ni de la taille de la pièce. On l'appelle « théorique » pour cette raison.

::: demonstration Kt ne dépend pas de la charge

**Données.** Une pièce entaillée, élastique linéaire, en petites déformations, sous un chargement de forme fixe et d'intensité $F$.

**On cherche.** Comment varie le rapport $\sigma_{\max}/\sigma_{\text{nom}}$ quand $F$ change.

**Raisonnement.** Démonstration directe : la pièce est linéaire, donc toutes ses contraintes sont proportionnelles à $F$.

:::: calcul Rapport de deux contraintes proportionnelles à la charge
- [3] Au fond de l'entaille, la contrainte vaut $\sigma_{\max} = A\,F$, où $A$ ne dépend que de la forme de la pièce.
- [3] La contrainte nominale des poutres est aussi proportionnelle à la charge : $\sigma_{\text{nom}} = B\,F$, avec $B \neq 0$.
- [4] On fait le rapport ; $F$, non nul, se simplifie.
- [1] Résultat :

  $$K_t = \frac{\sigma_{\max}}{\sigma_{\text{nom}}} = \frac{A}{B}$$

::::

**Conclusion.** $K_t$ n'a pas d'unité et ne dépend pas de la charge. Si la matière plastifie, la proportionnalité disparaît et ce résultat ne s'applique plus.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Notion de concentrations de contraintes », p. 49](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : même définition, mêmes hypothèses.

:::

La contrainte nominale se calcule sur la **section nette**, celle qui reste au droit de l'entaille : pour un épaulement, le petit diamètre $d$.

**Ce que cela représente.**

- **Données.** Épaulement de l'arbre du treuil, $d = 45$ mm, $M_f = 367\,875$ N·mm ; abaque : $K_t = 2{,}05$ en flexion pour un congé de 2 mm.
- **Méthode.** Contrainte nominale sur le petit diamètre, puis multiplication par $K_t$ : $\sigma_{\text{nom}} = 32\,M_f/(\pi d^3) \approx 41{,}1$ MPa et $\sigma_{\max} = K_t\,\sigma_{\text{nom}} = 2{,}054 \times 41{,}12$.
- **Résultat.** $\sigma_{\max} \approx 84{,}5$ MPa au pied du congé.
- **Interprétation.** Le congé double presque la contrainte de flexion : c'est là que l'arbre risque de se fissurer, et non au milieu du petit diamètre.

![Trois accidents de forme d'un arbre et le point de contrainte maximale (rouge) : 1. épaulement, diamètres D et d, congé de rayon r ; 2. gorge, diamètre d au fond, rayon r au fond de gorge ; 3. trou transversal de diamètre dt dans un arbre de diamètre D ; la contrainte nominale se calcule sur la section nette](img/kt-geometries.svg)

## Le cas de référence : le trou circulaire dans une plaque infinie

Une plaque très large, tendue par la contrainte $\sigma$ loin du trou, est percée d'un trou circulaire de rayon $a$. L'ingénieur allemand Kirsch a résolu ce problème en 1898. Sur l'axe $y$ perpendiculaire à l'effort, à la distance $y \geq a$ du centre :

$$\sigma_x(y) = \frac{\sigma}{2}\left(2 + \frac{a^2}{y^2} + \frac{3\,a^4}{y^4}\right)$$

**Ce que cela représente.**

- **Données.** La contrainte $\sigma$ loin du trou, le rayon $a$, un point de l'axe $y$ à la distance $y$ du centre.
- **Méthode.** Au bord du trou, $y = a$, chaque rapport vaut 1 : $\sigma_x(a) = (\sigma/2) \times (2 + 1 + 3)$.
- **Résultat.** $\sigma_x(a) = 3\,\sigma$, donc $K_t = 3$ ; à $y = 2\,a$, $\sigma_x = 1{,}22\,\sigma$ seulement.
- **Interprétation.** Le pic vaut 3 fois la contrainte nominale, quelle que soit la taille du trou, mais il s'éteint à environ un rayon du bord.

La démonstration donne les contraintes dans toute la plaque. On repère un point par sa distance $r$ au centre du trou et par son angle $\theta$, mesuré depuis la direction de l'effort.

::: demonstration La formule de Kirsch

**Données.** Une plaque infinie, élastique, tendue par $\sigma$ dans la direction $\theta = 0$ ; un trou libre de rayon $a$.

**On cherche.** Les contraintes radiale $\sigma_r$, tangentielle $\sigma_\theta$ et de cisaillement $\tau_{r\theta}$, puis $\sigma_x$ sur l'axe $y$.

**Raisonnement.** Démonstration directe : on propose une fonction d'Airy $\varphi$. Les contraintes qu'on en tire respectent toujours l'équilibre. On vérifie ensuite la compatibilité des déformations, le bord du trou et l'infini.

:::: calcul Vérifier la fonction d'Airy du trou circulaire
- [3] Fonction proposée, avec $\ln$ le logarithme népérien :

  $$\varphi = \frac{\sigma}{2}\left[\frac{r^2}{2} - a^2 \ln r + \left(a^2 - \frac{r^2}{2} - \frac{a^4}{2\,r^2}\right)\cos 2\theta\right]$$

- [4] Compatibilité : il faut que le laplacien, appliqué deux fois à $\varphi$, donne 0. Le laplacien de $r^2$ vaut 4. Celui de $\ln r$, de $r^2\cos 2\theta$ et de $r^{-2}\cos 2\theta$ est nul. Celui de $\cos 2\theta$ vaut $-4\,r^{-2}\cos 2\theta$, dont le laplacien est nul. La condition est respectée.
- [3] Contrainte radiale, tirée de $\varphi$ :

  $$\sigma_r = \frac{1}{r}\frac{\partial \varphi}{\partial r} + \frac{1}{r^2}\frac{\partial^2 \varphi}{\partial \theta^2} = \frac{\sigma}{2}\left[1 - \frac{a^2}{r^2} + \left(1 - \frac{4a^2}{r^2} + \frac{3a^4}{r^4}\right)\cos 2\theta\right]$$

- [3] Contrainte tangentielle :

  $$\sigma_\theta = \frac{\partial^2 \varphi}{\partial r^2} = \frac{\sigma}{2}\left[1 + \frac{a^2}{r^2} - \left(1 + \frac{3a^4}{r^4}\right)\cos 2\theta\right]$$

- [3] Cisaillement :

  $$\tau_{r\theta} = -\frac{\partial}{\partial r}\left(\frac{1}{r}\frac{\partial \varphi}{\partial \theta}\right) = -\frac{\sigma}{2}\left(1 + \frac{2a^2}{r^2} - \frac{3a^4}{r^4}\right)\sin 2\theta$$

- [4] Bord du trou, $r = a$ : $\sigma_r$ contient $1 - 1$ et $1 - 4 + 3$, et $\tau_{r\theta}$ contient $1 + 2 - 3$. Tout est nul : aucune force n'agit sur ce bord libre.
- [4] Loin du trou, les termes en $a/r$ disparaissent. Il reste $\sigma_r = \sigma\,(1 + \cos 2\theta)/2$, $\sigma_\theta = \sigma\,(1 - \cos 2\theta)/2$ et $\tau_{r\theta} = -\sigma\sin(2\theta)/2$ : la traction simple, lue dans des axes tournés.
- [4] Sur l'axe $y$, $\theta = \pi/2$ et $\cos 2\theta = -1$. La contrainte tangentielle y est parallèle à l'effort : c'est $\sigma_x$, avec $r = y$.
- [1] Résultat :

  $$\sigma_x(y) = \frac{\sigma}{2}\left(2 + \frac{a^2}{y^2} + \frac{3\,a^4}{y^4}\right)$$

::::

**Conclusion.** $\sigma_x$ est en MPa si $\sigma$ l'est. La solution qui respecte toutes ces conditions est unique (propriété admise) : c'est donc celle du problème.

**Source.** [David Roylance, *Closed-Form Solutions*, MIT (Massachusetts Institute of Technology), 2001, « Stresses around a circular hole », p. 4 à 6](https://web.mit.edu/course/3/3.11/www/modules/airy.pdf) : fonction d'Airy, unicité et contraintes de Kirsch.

:::

Le même calcul donne la contrainte tout autour du trou.

::: demonstration La contrainte maximale au bord du trou

**Données.** Les contraintes de Kirsch, au bord du trou.

**On cherche.** La plus grande contrainte du bord et sa position.

**Raisonnement.** Démonstration directe : on écrit la contrainte tangentielle en $r = a$, puis on encadre le cosinus.

:::: calcul Contrainte tangentielle le long du bord
- [3] En $r = a$, la formule de $\sigma_\theta$ devient :

  $$\sigma_\theta(a) = \frac{\sigma}{2}\,(2 - 4\cos 2\theta) = \sigma\,(1 - 2\cos 2\theta)$$

- [4] $\cos 2\theta$ est compris entre $-1$ et $1$ : la contrainte est comprise entre $-\sigma$ et $3\,\sigma$.
- [4] Le maximum est atteint pour $\cos 2\theta = -1$, soit $\theta = \pm\pi/2$ : les deux points du bord situés sur l'axe $y$.
- [1] Résultat :

  $$\sigma_{\max} = 3\,\sigma \qquad K_t = 3$$

::::

**Conclusion.** $K_t$ vaut 3, sans unité, quel que soit le rayon. En $\theta = 0$, face à l'effort, le bord est comprimé par $\sigma$.

**Source.** [David Roylance, *Closed-Form Solutions*, MIT, 2001, p. 5 et 6](https://web.mit.edu/course/3/3.11/www/modules/airy.pdf) : facteur 3, indépendant de la taille du trou.

:::

![Plaque infinie percée d'un trou de rayon a, tendue par σ : 1. le trou, l'axe y perpendiculaire à l'effort et les flèches de σx, plus longues au bord ; 2. graphe exact σx/σ = (2 + (a/y)² + 3 (a/y)⁴)/2 pour y/a de 1 à 5 : 3 au bord, 1,52 à y = 1,5 a, 1,22 à y = 2 a, 1,07 à y = 3 a, puis la courbe tend vers 1](img/kt-kirsch.svg)

## L'épaulement d'arbre : abaques et formules d'approximation

Pour un arbre à épaulement, $K_t$ dépend de deux rapports sans dimension : $r/d$ (le rayon du congé rapporté au petit diamètre) et $D/d$ (la hauteur de la marche).

Les valeurs de référence sont les **abaques** de Peterson, obtenus par photoélasticité (mesure optique des contraintes sur un modèle transparent), puis complétés par le calcul. L'ouvrage de référence est *Peterson's Stress Concentration Factors*, de W. D. Pilkey et D. F. Pilkey (Wiley, 2008).

Pour calculer sans lire une courbe, Pilkey publie des formules d'approximation de ces abaques. Elles sont **empiriques** : on les ajuste sur les courbes, on ne les démontre pas. Avec la hauteur de marche $h$ :

$$K_t = C_1 + C_2 \left(\frac{2h}{D}\right) + C_3 \left(\frac{2h}{D}\right)^2 + C_4 \left(\frac{2h}{D}\right)^3 \qquad h = \frac{D - d}{2}$$

Les coefficients dépendent de $h/r$. Ils viennent d'un autre ouvrage de W. D. Pilkey (Wiley, 2005) et sont relevés sur la calculatrice [AMESWeb](https://amesweb.info/StressConcentrationFactor/SteppedShaftWithShoulderFillet.aspx). La contrainte nominale est prise sur $d$ :

| Sollicitation | Domaine | $C_1$ | $C_2$ | $C_3$ | $C_4$ |
|---|---|---|---|---|---|
| flexion | $0{,}1 \leq h/r \leq 2$ | $0{,}947 + 1{,}206\sqrt{h/r} - 0{,}131\,h/r$ | $0{,}022 - 3{,}405\sqrt{h/r} + 0{,}915\,h/r$ | $0{,}869 + 1{,}777\sqrt{h/r} - 0{,}555\,h/r$ | $-0{,}810 + 0{,}422\sqrt{h/r} - 0{,}260\,h/r$ |
| flexion | $2 \leq h/r \leq 20$ | $1{,}232 + 0{,}832\sqrt{h/r} - 0{,}008\,h/r$ | $-3{,}813 + 0{,}968\sqrt{h/r} - 0{,}260\,h/r$ | $7{,}423 - 4{,}868\sqrt{h/r} + 0{,}869\,h/r$ | $-3{,}839 + 3{,}070\sqrt{h/r} - 0{,}600\,h/r$ |
| torsion | $0{,}25 \leq h/r \leq 4$ | $0{,}905 + 0{,}783\sqrt{h/r} - 0{,}075\,h/r$ | $-0{,}437 - 1{,}969\sqrt{h/r} + 0{,}553\,h/r$ | $1{,}557 + 1{,}073\sqrt{h/r} - 0{,}578\,h/r$ | $-1{,}061 + 0{,}171\sqrt{h/r} + 0{,}086\,h/r$ |
| traction | $0{,}1 \leq h/r \leq 2$ | $0{,}926 + 1{,}157\sqrt{h/r} - 0{,}099\,h/r$ | $0{,}012 - 3{,}036\sqrt{h/r} + 0{,}961\,h/r$ | $-0{,}302 + 3{,}977\sqrt{h/r} - 1{,}744\,h/r$ | $0{,}365 - 2{,}098\sqrt{h/r} + 0{,}878\,h/r$ |
| traction | $2 \leq h/r \leq 20$ | $1{,}200 + 0{,}860\sqrt{h/r} - 0{,}022\,h/r$ | $-1{,}805 - 0{,}346\sqrt{h/r} - 0{,}038\,h/r$ | $2{,}198 - 0{,}486\sqrt{h/r} + 0{,}165\,h/r$ | $-0{,}593 - 0{,}028\sqrt{h/r} - 0{,}106\,h/r$ |

**Ce que cela représente.**

- **Données.** Arbre du treuil : $D = 55$ mm, $d = 45$ mm, congé $r = 2$ mm.
- **Méthode.** $h = (55 - 45)/2 = 5$ mm, $h/r = 2{,}5$ et $2h/D \approx 0{,}182$ ; on calcule $C_1$ à $C_4$ sur la ligne de chaque sollicitation, puis le polynôme.
- **Résultat.** $K_t \approx 2{,}05$ en flexion, $K_{ts} \approx 1{,}62$ en torsion.
- **Interprétation.** Ces valeurs concordent avec les abaques de Peterson à la précision de lecture d'une courbe ; hors du domaine de $h/r$, la formule n'a plus de sens.

![Coefficient Kt d'un épaulement, formules de Pilkey (2005), contrainte nominale sur d : 1. Kt en fonction de r/d pour D/d = 1,22 (arbre du treuil), flexion, traction et torsion, jusqu'à r/d = 0,2 ; pour r/d = 0,044 (r = 2 mm), 2,05 en flexion et 1,62 en torsion ; 2. Kt en flexion en fonction de D/d pour r/d = 0,05 : 1,43 pour D/d = 1,02, 1,96 pour D/d = 1,2, 2,27 pour D/d = 2](img/kt-abaque.svg)

**Sur le graphe.**

- **Panneau 1.** $K_t$ décroît quand $r/d$ grandit : passer de $r/d = 0{,}05$ à $0{,}2$ fait tomber $K_t$ de 2,0 à 1,5 en flexion.
- **Courbes.** À géométrie égale, la traction et la flexion donnent des valeurs voisines, la torsion une valeur nettement plus faible.
- **Panneau 2.** $K_t$ croît vite avec $D/d$, de 1,43 à 1,96 entre 1,02 et 1,2, puis plafonne : 2,27 seulement pour $D/d = 2$.
- **Interprétation.** Le levier efficace est le **rayon du congé**, bien plus que la hauteur de la marche.

## La gorge et le trou transversal

Une **gorge** (logement de circlips, gorge de dégagement) se décrit par le diamètre $D$ de l'arbre, le diamètre $d$ au fond de la gorge et le rayon $r$ du fond. Un **trou transversal** (goupille, graissage) se décrit par son diamètre $d_t$ rapporté au diamètre $D$ de l'arbre.

Leurs abaques sont dans le même ouvrage de Peterson. Les tendances sont les mêmes que pour l'épaulement :

- $K_t$ augmente quand le rayon du fond de gorge diminue : une gorge de circlips, à fond presque vif, concentre fortement les contraintes ;
- pour un petit trou, $K_t$ en traction tend vers 3, la valeur de Kirsch ([Rebora et Vernassa, *Materials*, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7143624/), pour des tubes percés) ;
- chaque abaque précise sa contrainte nominale : section brute ou section nette. On calcule $\sigma_{\text{nom}}$ comme le dit l'abaque utilisé.

Ces valeurs concernent un trou **libre**. Quand un axe appuie sur le bord du trou, le chargement change et il faut un autre abaque. Un [rapport de la NASA](https://ntrs.nasa.gov/api/citations/19920016754/downloads/19920016754.pdf) (agence spatiale des États-Unis) traite les deux cas séparément.

## Matériau ductile ou fragile, en statique

Le coefficient $K_t$ suppose un matériau élastique. Ce qu'on en fait dépend du matériau et du chargement.

On note $s$ le coefficient de sécurité et $R_{pe} = R_e/s$ la résistance pratique à l'extension. La règle courante des bureaux d'études est une règle de conception, pas un théorème ([tutoriel 3-13 du manuel de Shigley](https://highered.mheducation.com/sites/dl/free/0071311130/365764/Ch03_Section13_Stress_Concentration.pdf), p. 5 et 6) :

$$\sigma_{\text{nom}} \leq R_{pe} \quad \text{(acier ductile, statique)} \qquad K_t\,\sigma_{\text{nom}} \leq \frac{R_m}{s} \quad \text{(matériau fragile)}$$

**Ce que cela représente.**

- **Données.** Une entaille de $K_t = 3$ et $\sigma_{\text{nom}} = 120$ MPa, dans un acier S235 ($R_e = 235$ MPa) ou dans une fonte grise.
- **Méthode.** En élasticité, le pic vaudrait $\sigma_{\max} = K_t\,\sigma_{\text{nom}} = 3 \times 120 = 360$ MPa.
- **Résultat.** L'acier plafonne à $R_e = 235$ MPa au fond de l'entaille ; la fonte, elle, reste élastique jusqu'à la rupture : $\sigma_{\max} = 360$ MPa.
- **Interprétation.** Pour l'acier ductile chargé une fois, on vérifie la contrainte nominale ; pour la fonte, la contrainte maximale.

![Allure de la contrainte σ dans la section nette en fonction de y/a (distance au centre du trou rapportée à son rayon), pour Kt = 3 et σnom = 120 MPa : en élastique (rouge), pic de 3 × 120 = 360 MPa ; acier ductile S235 (bleu, allure) plafonné à Re = 235 MPa avec une zone plastifiée (orange) au fond de l'entaille](img/kt-plastification.svg)

**Sur le graphe.**

- **Courbe rouge.** La contrainte élastique, calculée avec la formule de Kirsch : 360 MPa au bord, puis elle tend vers 120 MPa.
- **Courbe bleue.** L'allure en acier ductile : un plateau à $R_e$ sur une petite zone, puis la matière voisine porte un peu plus.
- **Interprétation.** La plastification **écrête** le pic : c'est pourquoi on ignore souvent $K_t$ pour un acier ductile chargé une seule fois.

Cette tolérance ne vaut **pas** en fatigue : à chaque tour d'un arbre, le pic se répète, et une fissure peut s'amorcer au fond de l'entaille.

## La sensibilité à l'entaille et le coefficient Kf

En fatigue, l'essai montre qu'une entaille réduit moins la tenue que ne le prévoit $K_t$, surtout pour un petit rayon. Le pic est alors si étroit qu'il ne touche que quelques grains de métal. On définit le **coefficient effectif** $K_f$ (de l'anglais *fatigue*) et la **sensibilité à l'entaille** $q$, comprise entre 0 (aucun effet) et 1 (effet complet) :

$$K_f = 1 + q\,(K_t - 1)$$

Peterson propose, pour les aciers, une sensibilité qui dépend du rayon $r$ de l'entaille et d'une longueur $a$ propre au matériau. Cette longueur diminue quand $R_m$ augmente ($R_m$ en MPa, $a$ en mm). Cette loi est **empirique**, tirée d'essais :

$$q = \frac{1}{1 + a/r} \qquad a = 0{,}025 \left(\frac{2\,070}{R_m}\right)^{1{,}8}$$

On l'applique au congé **retenu** pour l'arbre du treuil à l'exercice 6, $r = 3$ mm ($K_t \approx 1{,}84$ en flexion, $K_{ts} \approx 1{,}48$ en torsion), pour les deux aciers que comparent les cours suivants.

**Ce que cela représente.**

- **Données.** Congé $r = 3$ mm ; C45 trempé et revenu, $R_m = 630$ MPa ; 42CrMo4 trempé et revenu, $R_m = 900$ MPa.
- **Méthode.** On calcule $a$, $q = 1/(1 + a/r)$ et $K_f = 1 + q\,(K_t - 1)$ ; en torsion, avec $0{,}015$ mm au lieu de $0{,}025$ mm, $q_s$ et $K_{fs} = 1 + q_s\,(K_{ts} - 1)$ ([Haigh, Goodman et Miner](haigh-goodman-miner.md)).
- **Résultat.** C45 : $q \approx 0{,}934$ et $K_f \approx 1{,}78$. 42CrMo4 : $q \approx 0{,}964$, $K_f \approx 1{,}81$, $q_s \approx 0{,}978$ et $K_{fs} \approx 1{,}47$.
- **Interprétation.** Pour un congé de quelques millimètres dans un acier, $q$ est proche de 1 : on prend souvent $K_f \approx K_t$, ce qui est prudent.

Le détail des valeurs, pour le congé de 3 mm :

| Acier | $a$ | $q$ | $K_f$ | $a_s$ (torsion) | $q_s$ | $K_{fs}$ |
|---|---|---|---|---|---|---|
| C45, $R_m = 630$ MPa | 0,213 mm | 0,934 | 1,78 | 0,128 mm | 0,959 | 1,46 |
| 42CrMo4, $R_m = 900$ MPa | 0,112 mm | 0,964 | 1,81 | 0,067 mm | 0,978 | 1,47 |

La torsion utilise une constante 0,6 fois plus petite (McKelvey, Lee et Barkey, 2012). Cette forme de $q$ garantit un encadrement utile.

::: demonstration Kf est compris entre 1 et Kt

**Données.** $K_t \geq 1$ ; $a > 0$ ; $r > 0$ ; $q = 1/(1 + a/r)$ et $K_f = 1 + q\,(K_t - 1)$.

**On cherche.** Un encadrement de $K_f$, puis ses limites pour un très petit et un très grand rayon.

**Raisonnement.** Démonstration directe : on encadre $q$, puis on reporte dans $K_f$.

:::: calcul Encadrer q puis Kf
- [3] $a/r$ est positif, donc $1 + a/r$ dépasse 1 et son inverse est compris entre 0 et 1 :

  $$0 < q < 1$$

- [4] On multiplie par $K_t - 1$, positif ou nul, puis on ajoute 1 : le sens des inégalités ne change pas.
- [4] Quand $r$ tend vers 0, $a/r$ grandit sans limite et $q$ tend vers 0. Quand $r$ devient grand, $a/r$ tend vers 0 et $q$ tend vers 1.
- [1] Résultat :

  $$1 \leq K_f \leq K_t$$

::::

**Conclusion.** Ces coefficients n'ont pas d'unité. Prendre $K_f = K_t$ est donc toujours prudent. À $K_t$ égal, un petit rayon rend $K_f$ plus faible ; mais il augmente beaucoup $K_t$.

**Source.** [Darrell Socie, *Fatigue of Notches*, université de l'Illinois, p. 16 à 21](https://fcp.mechse.illinois.edu/files/2014/07/1-Notches.pdf) : formule de $K_f$, effet nul pour un petit rayon et complet pour un grand rayon.

:::

```python run
FILLET = 3.0                   # mm, chosen fillet (exercise 6)
KT = 1.837                     # Pilkey, bending, 55/45 shoulder, r = 3 mm
KTS = 1.478                    # Pilkey, torsion, same shoulder
PETERSON_BENDING = 0.025       # mm, Peterson constant in bending
PETERSON_TORSION = 0.015       # mm, in torsion (0.6 times the former)
PETERSON_RM = 2070.0           # MPa, reference strength of the law
PETERSON_EXPONENT = 1.8
STEELS = {"C45": 630.0, "42CrMo4": 900.0}   # Rm in MPa


def fr(value, digits=3):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


for name, rm in STEELS.items():
    strength_factor = (PETERSON_RM / rm) ** PETERSON_EXPONENT
    length = PETERSON_BENDING * strength_factor
    q = 1 / (1 + length / FILLET)
    kf = 1 + q * (KT - 1)
    length_torsion = PETERSON_TORSION * strength_factor
    q_s = 1 / (1 + length_torsion / FILLET)
    kfs = 1 + q_s * (KTS - 1)
    print(f"{name} : a = {fr(length)} mm, q = {fr(q)}, Kf = {fr(kf, 2)}, "
          f"as = {fr(length_torsion)} mm, qs = {fr(q_s)}, Kfs = {fr(kfs, 2)}")
```

La forme de $q$ et la loi de $a$ sont celles de Peterson (1959). Elles sont relevées sur le [support de Darrell Socie, université de l'Illinois](https://fcp.mechse.illinois.edu/files/2014/07/1-Notches.pdf), pour $R_m$ de 500 à 2 000 MPa.

Neuber propose une forme voisine, $q = 1/(1 + \sqrt{\rho'/r})$, où $\rho'$ est une autre longueur propre au matériau.

Les valeurs de $R_m$ sont les minimums des fiches à l'état trempé et revenu, pour le diamètre de l'arbre :

- **C45**, de 40 à 63 mm : $R_m$ de 630 à 780 MPa et $R_e \geq 370$ MPa ([fiche C45E +QT de Swiss Steel Group](https://swisssteel-group.com/content-media/documents/Data-Sheets/Engineering-Steel/C45E-C45R_en.pdf)) ;
- **42CrMo4**, de 40 à 100 mm : $R_m$ de 900 à 1 100 MPa et $R_e \geq 650$ MPa ([fiche 42CrMo4 de Saarstahl](https://www.saarstahl.com/app/uploads/2024/03/20160318093454-42CrMo4-42CrMoS4-.pdf)).

![Sensibilité à l'entaille q = 1/(1 + a/r) de Peterson, graphes exacts en fonction du rayon r jusqu'à 5 mm : Rm = 500 MPa (a = 0,323 mm), C45 Rm = 630 MPa (a = 0,213 mm), 42CrMo4 Rm = 900 MPa (a = 0,112 mm) ; pour le congé de 3 mm, q = 0,934 (C45) et q = 0,964 (42CrMo4)](img/kt-sensibilite.svg)

**Sur le graphe.**

- **Trois courbes.** $q$ croît avec le rayon et tend vers 1 ; plus l'acier est résistant, plus la courbe monte vite.
- **Points orange.** Pour le congé de 3 mm, $q = 0{,}934$ pour le C45 et $q = 0{,}964$ pour le 42CrMo4.
- **Interprétation.** Un acier à haute résistance est plus **sensible** à l'entaille : il gagne en résistance, mais perd une partie du gain si son congé est petit.

Le cours [fatigue et courbe de Wöhler](fatigue-wohler.md) reprend $K_f \approx 1{,}78$ (C45) pour réduire la limite d'endurance de l'éprouvette lisse, puis retient le 42CrMo4 ($K_f \approx 1{,}81$). Le cours [Haigh, Goodman et Miner](haigh-goodman-miner.md) y ajoute $K_{fs} \approx 1{,}47$ pour la torsion.

## Les règles de conception

Le meilleur $K_t$ est celui qu'on évite à la conception. Les règles suivantes viennent toutes du même principe : **laisser les lignes de force tourner doucement**.

- **Grand congé.** Prendre le plus grand rayon que le montage accepte. Pour l'épaulement du treuil ($D/d = 1{,}22$), passer de $r/d = 0{,}03$ à $0{,}1$ fait passer $K_t$ de 2,32 à 1,68 en flexion, soit environ 28 % de moins.
- **Gorge de décharge.** Si un roulement impose un petit rayon, creuser une gorge à grand rayon dans l'épaulement, ou monter une bague entretoise chanfreinée qui permet un grand congé.
- **Trous de décharge.** Près d'un trou ou d'une rainure inévitable, de petites entailles de part et d'autre guident les lignes de force et réduisent le pic.
- **Bon emplacement.** Éloigner les entailles des sections les plus chargées : une gorge de circlips loin du moment maximal.
- **État de surface.** Un congé usiné lisse, éventuellement galeté ou grenaillé, retarde l'amorçage des fissures de fatigue.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma_{\text{nom}}$, $\tau_{\text{nom}}$ | contraintes nominales de la RDM, sur la section nette (MPa) | 41,1 MPa et 27,4 MPa sur $d = 45$ mm |
| $\sigma_{\max}$, $\tau_{\max}$ | contraintes maximales au fond de l'entaille (MPa) | 84,5 MPa en flexion pour $r = 2$ mm |
| $K_t$, $K_{ts}$ | coefficients théoriques, en traction ou flexion, en torsion | 2,05 et 1,62 pour l'épaulement du treuil |
| $D$, $d$, $h$ | grand diamètre, petit diamètre, hauteur de marche (mm) | 55 mm, 45 mm, 5 mm |
| $r$ | rayon du congé ou du fond d'entaille (mm) | 2 mm à l'exemple, 3 mm retenu à l'exercice 6 |
| $a$ (Kirsch) | rayon du trou (mm) | 5 mm pour un trou de 10 mm |
| $q$ | sensibilité à l'entaille, de 0 à 1 | 0,934 (C45) et 0,964 (42CrMo4) pour $r = 3$ mm |
| $a$ (Peterson) | longueur caractéristique du matériau (mm) | 0,213 mm (C45) et 0,112 mm (42CrMo4) |
| $K_f$, $K_{fs}$ | coefficients effectifs en fatigue, $1 \leq K_f \leq K_t$ | 1,78 (C45) ; 1,81 et 1,47 (42CrMo4), pour $r = 3$ mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Traction, flexion,<br/>torsion :<br/>σ nom, τ nom"] --> K["Concentrations<br/>de contraintes"]
    B["Flexion et torsion<br/>des arbres :<br/>arbre du treuil"] --> K
    K --> C["Fatigue et<br/>courbe de Wöhler :<br/>Kf"]
    C --> D["Haigh, Goodman<br/>et Miner"]
```

Ce cours reprend les contraintes nominales des cours précédents :

- la [traction](../fil-1-bases/traction-compression.md), la [flexion](../fil-2-flexion/contraintes-flexion.md) et la [torsion](../fil-1-bases/torsion.md) donnent $\sigma_{\text{nom}}$ et $\tau_{\text{nom}}$ ;
- la [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) a dimensionné l'arbre du treuil à $d = 45$ mm, avec 41,1 MPa et 27,4 MPa au point A. On y ajoute ici un épaulement.

Il ouvre la fatigue. L'arbre du treuil **tourne** : sa flexion est alternée à chaque tour. Le [cours sur la fatigue et la courbe de Wöhler](fatigue-wohler.md) utilise $K_f$ pour corriger sa limite d'endurance. Le cours [Haigh, Goodman et Miner](haigh-goodman-miner.md) ajoute la torsion moyenne et le spectre de charges du palan.

# Exemple travaillé

**On ajoute à l'arbre du treuil, près du point A, un épaulement de $D = 55$ mm à $d = 45$ mm, avec un congé de rayon $r = 2$ mm. Au point A : $M_f = 367{,}9$ N·m et $M_t = 490{,}5$ N·m. Calculer les contraintes maximales au pied du congé et conclure pour un arbre en S235, puis en C45 qui travaille en fatigue.**

![Arbre du tambour du treuil, à l'échelle : épaulement de D = 55 mm (côté tambour) à d = 45 mm (côté réducteur), congé de rayon r = 2 mm près du point A, en bas de l'arbre ; zoom sur le congé : la contrainte maximale est au pied du congé, côté petit diamètre](img/kt-treuil.svg)

**Étape 1, les contraintes nominales.** On les calcule sur la section nette, le petit diamètre $d = 45$ mm, avec les formules du cours [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md), $M_f = 367\,875$ N·mm et $M_t = 490\,500$ N·mm :

$$\sigma_{\text{nom}} = \frac{32\,M_f}{\pi d^3} = \frac{32 \times 367\,875}{\pi \times 45^3} \approx 41{,}1 \text{ MPa}$$

Puis la contrainte tangentielle nominale :

$$\tau_{\text{nom}} = \frac{16\,M_t}{\pi d^3} = \frac{16 \times 490\,500}{\pi \times 45^3} \approx 27{,}4 \text{ MPa}$$

**Étape 2, les rapports géométriques.** $h = (D - d)/2 = 5$ mm, puis :

$$\frac{h}{r} = \frac{5}{2} = 2{,}5 \qquad \frac{2h}{D} = \frac{10}{55} \approx 0{,}182$$

En flexion, $h/r = 2{,}5$ est dans le domaine $2 \leq h/r \leq 20$ ; en torsion, dans $0{,}25 \leq h/r \leq 4$. Les formules s'appliquent, avec $\sqrt{h/r} \approx 1{,}581$.

**Étape 3, le coefficient en flexion.** La deuxième ligne de flexion du tableau donne $C_1 \approx 2{,}528$, $C_2 \approx -2{,}932$, $C_3 \approx 1{,}899$ et $C_4 \approx -0{,}485$. On remplace dans le polynôme :

$$K_t = 2{,}528 - 2{,}932 \times 0{,}182 + 1{,}899 \times 0{,}182^2 - 0{,}485 \times 0{,}182^3 \approx 2{,}05$$

**Étape 4, le coefficient en torsion.** La ligne de torsion donne $C_1 \approx 1{,}956$, $C_2 \approx -2{,}168$, $C_3 \approx 1{,}809$ et $C_4 \approx -0{,}576$ :

$$K_{ts} = 1{,}956 - 2{,}168 \times 0{,}182 + 1{,}809 \times 0{,}182^2 - 0{,}576 \times 0{,}182^3 \approx 1{,}62$$

**Étape 5, les contraintes maximales.** On multiplie chaque contrainte nominale par son coefficient :

$$\sigma_{\max} = K_t\,\sigma_{\text{nom}} = 2{,}054 \times 41{,}12 \approx 84{,}5 \text{ MPa}$$

Puis en torsion :

$$\tau_{\max} = K_{ts}\,\tau_{\text{nom}} = 1{,}618 \times 27{,}41 \approx 44{,}3 \text{ MPa}$$

**Étape 6, l'arbre en S235, chargé une fois.** L'acier S235 est ductile. En statique, on vérifie les contraintes nominales. La contrainte équivalente de [Tresca](../fil-3-composees/criteres-tresca-von-mises.md), $\sqrt{\sigma_{\text{nom}}^2 + 4\,\tau_{\text{nom}}^2} \approx 68{,}5$ MPa, reste sous $R_{pe} \approx 78{,}3$ MPa. Le pic de 84,5 MPa reste loin de $R_e = 235$ MPa : la matière ne plastifie même pas.

**Étape 7, l'arbre qui tourne, en C45.** Le moment de flexion est fixe dans l'espace, mais l'arbre tourne : chaque fibre passe de la traction à la compression à chaque tour. C'est de la **fatigue**, et le pic compte.

Pour un arbre en C45 ($R_m = 630$ MPa, $a \approx 0{,}213$ mm) et le congé de 2 mm de cet exemple, la sensibilité vaut $q = 1/(1 + 0{,}213/2) \approx 0{,}904$, d'où :

$$K_f = 1 + q\,(K_t - 1) = 1 + 0{,}904 \times (2{,}054 - 1) \approx 1{,}95$$

L'amplitude effective de la flexion au pied du congé vaut donc $K_f\,\sigma_{\text{nom}} \approx 1{,}953 \times 41{,}12 \approx 80{,}3$ MPa avec ce congé de 2 mm.

**Étape 8, le congé retenu.** L'exercice 6 agrandit le congé à $r = 3$ mm. Le même calcul donne alors $K_t \approx 1{,}837$, $q \approx 0{,}934$, $K_f \approx 1{,}782$ et une amplitude de $1{,}782 \times 41{,}12 \approx 73{,}3$ MPa (73,4 MPa dans le cours suivant, qui arrondit d'abord $K_t$ à 1,84). Ce sont ces valeurs que le [cours sur la fatigue](fatigue-wohler.md) compare à la limite d'endurance.

![Arbre du treuil, épaulement D = 55 mm, d = 45 mm, graphes exacts de la contrainte maximale au pied du congé en fonction du rayon r jusqu'à 8 mm : flexion σmax = Kt σnom avec σnom = 41,1 MPa, torsion τmax = Kts τnom avec τnom = 27,4 MPa ; pour r = 2 mm, σmax = 84,5 MPa (Kt = 2,05) et τmax = 44,3 MPa (Kts = 1,62)](img/kt-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\sigma_{\max}(r) = K_t(r) \times 41{,}1$ MPa ; elle vaut 84,5 MPa pour $r = 2$ mm et descend vers la droite pointillée $\sigma_{\text{nom}}$ quand le rayon grandit.
- **Courbe violette.** $\tau_{\max}(r) = K_{ts}(r) \times 27{,}4$ MPa ; 44,3 MPa pour $r = 2$ mm.
- **Écart aux pointillés.** La distance entre une courbe et sa droite pointillée, c'est $(K_t - 1)$ fois la contrainte nominale : le surcroît dû au congé.
- **Interprétation.** Un congé de 2 mm double presque la flexion ; l'exercice 6 cherche le rayon qui ramène le pic sous $R_{pe}$.

# Pièges classiques

> **Piège classique** : calculer la contrainte nominale sur le grand diamètre. **Copie fautive :** « exemple travaillé : $32\,M_f/(\pi \times 55^3) \approx 22{,}5$ MPa, donc $\sigma_{\max} \approx 46$ MPa ». **Diagnostic :** l'abaque d'épaulement prend le petit diamètre $d$. **Correction :** 41,1 MPa, puis 84,5 MPa au pied du congé.

> **Piège n°2** : appliquer $K_t$ à un acier ductile chargé une fois. **Copie fautive :** « exercice 1 : $115{,}2 > 78{,}3$ MPa, le plat en S235 est refusé ». **Diagnostic :** l'acier ductile plastifie très localement et répartit l'effort. **Correction :** on compare la contrainte nominale, 50 MPa, à 78,3 MPa : le plat est admis.

> **Piège n°3** : oublier $K_t$ pour une fonte. **Copie fautive :** « exercice 3 : $63{,}7 \leq 83{,}3$ MPa, la tige en fonte est admise ». **Diagnostic :** la fonte est fragile, la fissure part du pic. **Correction :** on compare $K_t\,\sigma_{\text{nom}} \approx 128{,}5$ MPa à 83,3 MPa : la tige est refusée.

> **Piège n°4** : sortir du domaine de la formule. **Copie fautive :** « exercice 4 avec $r = 0{,}2$ mm : $h/r = 20$, je prends la ligne de torsion ». **Diagnostic :** cette ligne s'arrête à $h/r = 4$. **Correction :** on lit l'abaque de Peterson, ou l'on fait un calcul par éléments finis. Un angle vif n'a pas de $K_t$ fini.

> **Piège n°5** : confondre $K_f$ et $q\,K_t$. **Copie fautive :** « exercice 5 : $K_f = 0{,}61 \times 2{,}59 \approx 1{,}58$ ». **Diagnostic :** la sensibilité réduit le surcroît $K_t - 1$, pas $K_t$ entier. **Correction :** $K_f = 1 + 0{,}61 \times 1{,}59 \approx 1{,}96$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le plat percé d'un passage de câble

**Difficulté : 1/5**

**Énoncé.** Un plat d'acier a une largeur $W = 60$ mm et une épaisseur $t = 8$ mm. Un câble électrique passe librement dans un trou de $d = 20$ mm, percé au milieu. Le plat est tendu par $F = 16$ kN, une seule fois. Pour un trou dans une plaque de largeur finie, une [formule empirique](https://www.fracturemechanics.org/hole.html) donne, avec la contrainte nominale sur la section nette :

$$K_t = 3 - 3{,}14\,\frac{d}{W} + 3{,}667\left(\frac{d}{W}\right)^2 - 1{,}527\left(\frac{d}{W}\right)^3$$

1. Calculer la section nette et la contrainte nominale.
2. Calculer $K_t$, puis la contrainte maximale au bord du trou.
3. Le plat est en acier S235 ($R_{pe} \approx 78{,}3$ MPa). Convient-il ? Et s'il était en fonte grise ($R_m/s \approx 83{,}3$ MPa) ?

**Solution**

1. **Nominal.** $S_{\text{net}} = (60 - 20) \times 8 = 320$ mm² et $\sigma_{\text{nom}} = 16\,000/320 = 50$ MPa.
2. **Pic.** $d/W = 1/3$ donne $K_t \approx 2{,}30$, d'où $\sigma_{\max} \approx 115{,}2$ MPa.
3. **Verdict.** Acier ductile en statique : on vérifie le nominal, $50 \leq 78{,}3$ MPa, il convient. En fonte, il faudrait $115{,}2 \leq 83{,}3$ MPa : refusé.

::: demonstration

**Données.** $W = 60$ mm ; $t = 8$ mm ; $d = 20$ mm ; $F = 16\,000$ N ; $R_{pe} \approx 78{,}3$ MPa (S235) ; $R_m/s \approx 83{,}3$ MPa (fonte).

**On cherche.** $\sigma_{\text{nom}}$, $K_t$, $\sigma_{\max}$ et le verdict pour chaque matériau.

**Raisonnement.** Démonstration directe : on calcule la contrainte nominale sur la section nette, puis on la multiplie par $K_t$. On applique enfin la règle du matériau, ductile ou fragile.

:::: calcul Plat percé en traction
- [3] Section nette au droit du trou, puis contrainte nominale :

  $$S_{\text{net}} = (W - d)\,t \qquad \sigma_{\text{nom}} = \frac{F}{S_{\text{net}}}$$

- [3] Contrainte maximale, avec $K_t$ fonction du seul rapport $d/W$ :

  $$\sigma_{\max} = K_t\,\sigma_{\text{nom}}$$

- [4] L'acier S235 est ductile et chargé une fois : on compare $\sigma_{\text{nom}}$ à $R_{pe}$. La fonte est fragile : on compare $\sigma_{\max}$ à $R_m/s$.
- [2] $S_{\text{net}} = (60 - 20) \times 8 = 320$ mm² et $\sigma_{\text{nom}} = 16\,000/320 = 50$ MPa.
- [2] $d/W \approx 0{,}333$, donc $K_t \approx 3 - 1{,}047 + 0{,}407 - 0{,}057 \approx 2{,}304$.
- [2] $\sigma_{\max} = 2{,}304 \times 50 \approx 115{,}2$ MPa. Acier : $50 \leq 78{,}3$ MPa. Fonte : $115{,}2 > 83{,}3$ MPa.
- [1] Résultat :

  $$\sigma_{\text{nom}} = 50 \text{ MPa} \qquad K_t \approx 2{,}30 \qquad \sigma_{\max} \approx 115{,}2 \text{ MPa}$$

::::

**Conclusion.** Au bord du trou, la contrainte monte à 115,2 MPa, 2,3 fois la contrainte nominale de 50 MPa. Le plat en S235 convient. En fonte, le même plat est refusé.

:::

```python run
WIDTH = 60          # mm
THICKNESS = 8       # mm
HOLE = 20           # mm
FORCE = 16000       # N
STEEL_ALLOWED = 235 / 3     # MPa, S235
CAST_ALLOWED = 250 / 3      # MPa, grey cast iron
COEFFS = [3.0, -3.14, 3.667, -1.527]    # Kt in powers of d/W


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


ratio = HOLE / WIDTH
kt = sum(c * ratio ** k for k, c in enumerate(COEFFS))
nominal = FORCE / ((WIDTH - HOLE) * THICKNESS)
peak = kt * nominal
print(f"σnom = {fr(nominal)} MPa, Kt = {fr(kt, 3)}, σmax = {fr(peak)} MPa")
verdict = {True: "admis", False: "refusé"}
print(f"acier : {fr(nominal)} MPa pour {fr(STEEL_ALLOWED)} MPa,"
      f" {verdict[nominal <= STEEL_ALLOWED]}")
print(f"fonte : {fr(peak)} MPa pour {fr(CAST_ALLOWED)} MPa,"
      f" {verdict[peak <= CAST_ALLOWED]}")
```

![Exercice 1 : plat de 60 × 8 mm percé d'un trou de 20 mm, tendu par F = 16 kN, à l'échelle ; à droite, barres : contrainte nominale 50 MPa sur la section nette de 320 mm², contrainte maximale au bord du trou Kt σnom ≈ 115,2 MPa (Kt ≈ 2,30) ; limites Rpe = 78,3 MPa (S235) et Rm/s = 83,3 MPa (fonte)](img/kt-plat-perce.svg)

**Sur le schéma.**

- **Plat.** Les deux points rouges au bord du trou, sur la section nette, portent le pic de contrainte.
- **Barre bleue.** La contrainte nominale, 50 MPa, sous la limite de l'acier.
- **Barre rouge.** Le pic de 115,2 MPa, au-dessus des deux limites.
- **Interprétation.** Le même trou est admis pour l'acier chargé une fois, et refusé pour la fonte : c'est le matériau qui décide si $K_t$ compte.

## Exercice 2 — Le trou de la platine

**Difficulté : 2/5**

**Énoncé.** Une platine de fixation de la potence est une tôle large de 200 mm, percée d'un trou de 10 mm de diamètre ($a = 5$ mm). Loin du trou, elle est tendue à $\sigma = 50$ MPa. Le trou est petit devant la largeur (rapport 0,05) : on la traite comme une plaque infinie.

1. Calculer la contrainte maximale au bord du trou.
2. Calculer $\sigma_x$ sur l'axe perpendiculaire à l'effort à $y = 10$ mm et $y = 15$ mm du centre.
3. À quelle distance $y$ du centre le surcroît de contrainte tombe-t-il à 10 % ?

**Solution**

1. **Bord du trou.** $K_t = 3$, donc $\sigma_{\max} = 3 \times 50 = 150$ MPa.
2. **Sur l'axe.** $\sigma_x(10) \approx 60{,}9$ MPa et $\sigma_x(15) \approx 53{,}7$ MPa.
3. **Surcroît de 10 %.** $\sigma_x = 55$ MPa pour $y \approx 13{,}3$ mm, soit 8,3 mm du bord du trou : un peu moins d'un diamètre.

::: demonstration

**Données.** $\sigma = 50$ MPa ; $a = 5$ mm ; plaque infinie ; formule de Kirsch sur l'axe perpendiculaire à l'effort.

**On cherche.** $\sigma_x(a)$, $\sigma_x(10)$, $\sigma_x(15)$ et la distance $y$ telle que $\sigma_x(y) = 1{,}1\,\sigma$.

**Raisonnement.** Démonstration directe : on évalue la fonction $\sigma_x(y)$ de Kirsch aux points demandés, puis on résout l'équation $\sigma_x(y) = 1{,}1\,\sigma$ par un changement d'inconnue.

:::: calcul Valeurs et équation de la fonction σx(y)
- [3] La fonction de Kirsch sur l'axe $y$ s'écrit, pour $y \geq a$ :

  $$\sigma_x(y) = \frac{\sigma}{2}\left(2 + \frac{a^2}{y^2} + \frac{3\,a^4}{y^4}\right)$$

- [4] Au bord, $y = a$ : la parenthèse vaut $2 + 1 + 3 = 6$, donc $\sigma_x(a) = 3\,\sigma$.
- [3] On note $\varepsilon$ le surcroît cherché : $\sigma_x(y) = (1 + \varepsilon)\,\sigma$. On divise par $\sigma/2$, non nul, et on retranche 2 :

  $$\frac{a^2}{y^2} + \frac{3\,a^4}{y^4} = 2\,\varepsilon$$

- [4] On pose $w = a^2/y^2 > 0$ : l'équation devient $3\,w^2 + w - 2\,\varepsilon = 0$, du second degré. Le produit des racines est négatif : une seule est positive.

  $$w = \frac{-1 + \sqrt{1 + 24\,\varepsilon}}{6} \qquad y = \frac{a}{\sqrt{w}}$$

- [2] À 10 mm : $a^2/y^2 = 0{,}25$, donc $\sigma_x = 25 \times (2 + 0{,}25 + 0{,}1875) \approx 60{,}9$ MPa.
- [2] À 15 mm : $a^2/y^2 \approx 0{,}111$, donc $\sigma_x = 25 \times 2{,}1481 \approx 53{,}7$ MPa.
- [2] Avec $\varepsilon = 0{,}1$ : $w = (-1 + \sqrt{3{,}4})/6 \approx 0{,}1407$.
- [1] Résultat :

  $$\sigma_x(a) = 150 \text{ MPa} \qquad y = \frac{5}{\sqrt{0{,}1407}} \approx 13{,}3 \text{ mm}$$

::::

**Conclusion.** Le bord du trou porte 150 MPa, trois fois la contrainte nominale. La contrainte tombe à 60,9 MPa à 10 mm du centre et à 53,7 MPa à 15 mm. Le surcroît n'est plus que de 10 % à $y \approx 13{,}3$ mm, soit 8,3 mm du bord.

:::

```python run
import math

SIGMA = 50.0      # MPa, stress far from the hole
RADIUS = 5.0      # mm, hole radius
EXCESS = 0.10     # wanted excess: sigma_x = 1.1 sigma


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def kirsch(y):
    """Stress sigma_x on the axis perpendicular to the load."""
    ratio = RADIUS ** 2 / y ** 2
    return SIGMA / 2 * (2 + ratio + 3 * ratio ** 2)


# 3 w² + w - 2 EXCESS = 0, with w = a²/y² > 0
constant_term = -2 * EXCESS
discriminant = 1 - 4 * 3 * constant_term
w = (-1 + math.sqrt(discriminant)) / (2 * 3)
y_excess = RADIUS / math.sqrt(w)
print(f"σmax (bord) = {fr(kirsch(RADIUS))} MPa")
print(f"σx à 10 mm = {fr(kirsch(10))} MPa")
print(f"σx à 15 mm = {fr(kirsch(15))} MPa")
print(f"discriminant = {fr(discriminant)}, w = {fr(w, 4)}")
print(f"surcroît de 10 % à y = {fr(y_excess)} mm")
print(f"soit {fr(y_excess - RADIUS)} mm du bord")
```

![Tôle large percée d'un trou de 10 mm (a = 5 mm), tendue à σ = 50 MPa : graphe exact de σx = σ (2 + (a/y)² + 3 (a/y)⁴)/2 pour y de 5 à 25 mm : 150 MPa au bord du trou (y = 5 mm), 60,9 MPa à y = 10 mm, 53,7 MPa à y = 15 mm, puis la courbe tend vers 50 MPa](img/kt-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe rouge.** Elle part de 150 MPa au bord du trou et chute très vite.
- **Points orange.** 60,9 MPa à 10 mm, 53,7 MPa à 15 mm : déjà presque la contrainte nominale.
- **Droite grise.** La contrainte nominale, 50 MPa, vers laquelle la courbe tend.
- **Interprétation.** Le pic de Kirsch est intense mais très local : il concerne une bande de l'ordre du rayon du trou.

## Exercice 3 — Acier ou fonte : la même tige

**Difficulté : 3/5**

**Énoncé.** Une tige à épaulement, en traction, passe de $D = 24$ mm à $d = 20$ mm avec un congé de rayon $r = 1$ mm. Elle porte $F = 20$ kN, une seule fois (chargement statique). On compare deux matériaux, avec $s = 3$ :

- acier S235, ductile : $R_{pe} = 235/3 \approx 78{,}3$ MPa ;
- fonte grise EN-GJL-250, fragile : $R_m = 250$ MPa, d'où $R_p = 250/3 \approx 83{,}3$ MPa (fiche [Kipp, EN-GJL-250](https://www.kippwerk.de/en/en-gjl-250) : $R_m$ de 250 à 350 MPa, allongement inférieur à 1 %).

1. Calculer la contrainte nominale et le coefficient $K_t$ en traction (formules de Pilkey).
2. Vérifier la tige en acier, puis en fonte.
3. Calculer l'effort maximal admissible pour la fonte, avec $r = 1$ mm puis $r = 4$ mm.

**Solution**

1. **Nominal et Kt.** $\sigma_{\text{nom}} = 20\,000/(\pi \times 10^2) \approx 63{,}7$ MPa ; $h/r = 2$ et $2h/D \approx 0{,}167$ donnent $K_t \approx 2{,}02$.
2. **Vérifications.** Acier : $63{,}7 \leq 78{,}3$ MPa, la tige convient. Fonte : $\sigma_{\max} \approx 128{,}5$ MPa dépasse 83,3 MPa, la tige est refusée.
3. **Effort maximal en fonte.** $F \leq R_p\,S/K_t \approx 12{,}97$ kN avec $r = 1$ mm ; 17,9 kN avec $r = 4$ mm ($K_t \approx 1{,}46$), encore trop peu pour 20 kN.

::: demonstration

**Données.** $D = 24$ mm ; $d = 20$ mm ; $r = 1$ mm ; $F = 20\,000$ N ; $R_{pe} \approx 78{,}3$ MPa ; $R_p \approx 83{,}3$ MPa.

**On cherche.** $\sigma_{\text{nom}}$, $K_t$, les deux vérifications et l'effort maximal admissible en fonte.

**Raisonnement.** Démonstration directe : on calcule la contrainte nominale sur la section nette, $K_t$ par la formule de Pilkey, puis on applique la règle de chaque matériau.

:::: calcul Tige à épaulement, en acier puis en fonte
- [3] La section nette est le disque de diamètre $d$ :

  $$S = \frac{\pi d^2}{4} \qquad \sigma_{\text{nom}} = \frac{F}{S}$$

- [3] Avec $h = (D - d)/2$ et $x = 2h/D$, les coefficients $C_1$ à $C_4$ se lisent sur la ligne de traction qui contient $h/r$ :

  $$K_t = C_1 + C_2\,x + C_3\,x^2 + C_4\,x^3$$

- [4] Acier ductile, chargé une fois : on vérifie $\sigma_{\text{nom}} \leq R_{pe}$. Fonte fragile : on vérifie $K_t\,\sigma_{\text{nom}} \leq R_p$.
- [3] Pour la fonte, on isole $F$ dans $K_t\,F/S \leq R_p$ ; $S$ et $K_t$ sont positifs :

  $$F \leq \frac{R_p\,S}{K_t}$$

- [2] $S \approx 314{,}2$ mm² et $\sigma_{\text{nom}} = 20\,000/314{,}2 \approx 63{,}7$ MPa, sous $78{,}3$ MPa.
- [2] $h = 2$ mm, $h/r = 2$ et $x \approx 0{,}167$. La première ligne donne $C_1 \approx 2{,}364$ ; $C_2 \approx -2{,}360$ ; $C_3 \approx 1{,}834$ ; $C_4 \approx -0{,}846$.
- [2] $K_t \approx 2{,}364 - 0{,}393 + 0{,}051 - 0{,}004 \approx 2{,}018$, donc $\sigma_{\max} = 2{,}018 \times 63{,}66 \approx 128{,}5$ MPa, au-dessus de $83{,}3$ MPa.
- [2] Congé de 1 mm : $F \leq 83{,}33 \times 314{,}2/2{,}018 \approx 12\,970$ N. Congé de 4 mm : $h/r = 0{,}5$ et $K_t \approx 1{,}461$, donc $F \leq 17\,920$ N.
- [1] Résultat :

  $$K_t \approx 2{,}02 \qquad \sigma_{\max} \approx 128{,}5 \text{ MPa} \qquad F_{\max} \approx 12{,}97 \text{ kN ou } 17{,}92 \text{ kN}$$

::::

**Conclusion.** La tige en S235 porte les 20 kN ($\sigma_{\text{nom}} \approx 63{,}7$ MPa). En fonte EN-GJL-250, le pic de 128,5 MPa la fait refuser. Elle n'admet que 12,97 kN avec un congé de 1 mm. Un congé de 4 mm donne 17,9 kN, ce qui reste insuffisant.

:::

```python run
import math

FORCE = 20000.0          # N
SMALL_D = 20.0           # mm
BIG_D = 24.0             # mm
SAFETY = 3.0             # safety factor s
RE_STEEL = 235.0         # MPa, S235
RM_CAST = 250.0          # MPa, EN-GJL-250
RPE_STEEL = RE_STEEL / SAFETY
RP_CAST = RM_CAST / SAFETY
N_PER_KN = 1000.0


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def kt_tension(r):
    """Kt of a shoulder in tension (Pilkey, 2005)."""
    step = (BIG_D - SMALL_D) / 2
    step_ratio = step / r                  # h/r
    root = math.sqrt(step_ratio)
    height_ratio = 2 * step / BIG_D        # 2h/D
    if step_ratio <= 2:                    # first row, 0.1 <= h/r <= 2
        c1 = 0.926 + 1.157 * root - 0.099 * step_ratio
        c2 = 0.012 - 3.036 * root + 0.961 * step_ratio
        c3 = -0.302 + 3.977 * root - 1.744 * step_ratio
        c4 = 0.365 - 2.098 * root + 0.878 * step_ratio
    else:                                  # second row, 2 < h/r <= 20
        c1 = 1.200 + 0.860 * root - 0.022 * step_ratio
        c2 = -1.805 - 0.346 * root - 0.038 * step_ratio
        c3 = 2.198 - 0.486 * root + 0.165 * step_ratio
        c4 = -0.593 - 0.028 * root - 0.106 * step_ratio
    return (c1 + c2 * height_ratio + c3 * height_ratio ** 2
            + c4 * height_ratio ** 3)


area = math.pi * SMALL_D ** 2 / 4
sigma_nom = FORCE / area
kt_1 = kt_tension(1.0)
sigma_max = kt_1 * sigma_nom
print(f"S = {fr(area)} mm², σnom = {fr(sigma_nom)} MPa "
      f"(Rpe acier = {fr(RPE_STEEL)} MPa)")
print(f"Kt (r = 1 mm) = {fr(kt_1, 2)}")
print(f"σmax = {fr(sigma_max)} MPa (Rp fonte = {fr(RP_CAST)} MPa)")
for radius in (1.0, 4.0):
    kt = kt_tension(radius)
    force_max = RP_CAST * area / kt / N_PER_KN
    print(f"fonte, r = {radius:.0f} mm : Kt = {fr(kt, 2)}, "
          f"Fmax = {fr(force_max, 2)} kN")
```

![Tige à épaulement en traction (D = 24 mm, d = 20 mm), effort maximal admissible en fonction du rayon r du congé de 0,5 à 5 mm : acier S235 ductile, Kt ignoré, F = Rpe S = 24,6 kN (droite verte) ; fonte EN-GJL-250 fragile, F = Rp S / Kt (courbe rouge) : 12,97 kN pour r = 1 mm (Kt = 2,02) et 17,92 kN pour r = 4 mm (Kt = 1,46) ; effort de service 20 kN](img/kt-graphe-ex2.svg)

**Sur le graphe.**

- **Droite verte.** L'acier ductile admet $R_{pe}\,S \approx 24{,}6$ kN, quel que soit le congé : en statique, $K_t$ ne compte pas.
- **Courbe rouge.** La fonte admet $R_p\,S/K_t(r)$ : 12,97 kN pour $r = 1$ mm, 17,92 kN pour $r = 4$ mm ; elle monte avec le rayon.
- **Droite grise.** L'effort de service, 20 kN, reste au-dessus de la courbe rouge sur tout le graphe.
- **Interprétation.** Pour la fonte, agrandir le congé ne suffit pas : il faut aussi augmenter le diamètre $d$.

## Exercice 4 — L'épaulement d'un arbre de transmission en torsion

**Difficulté : 3/5**

**Énoncé.** Un arbre de transmission passe de $D = 40$ mm à $d = 32$ mm par un épaulement. Il transmet un couple $M_t = 150$ N·m, sans flexion. Le bureau d'études impose au pied du congé $\tau_{\max} = K_{ts}\,\tau_{\text{nom}} \leq 40$ MPa. On hésite entre trois rayons de congé : 1, 2 et 4 mm.

On utilise la ligne « torsion » du tableau de Pilkey (domaine $0{,}25 \leq h/r \leq 4$), avec la contrainte nominale sur $d$.

1. Calculer la contrainte nominale de torsion.
2. Calculer $h$, $2h/D$, puis $K_{ts}$ et $\tau_{\max}$ pour chaque rayon.
3. Quels rayons respectent la règle ? Lequel retenir ?

**Solution**

1. **Nominal.** $\tau_{\text{nom}} = 16\,M_t/(\pi d^3) \approx 23{,}3$ MPa.
2. **Trois rayons.** $h = 4$ mm, $2h/D = 0{,}2$. Pour $r = 1$ ; 2 ; 4 mm : $h/r = 4$ ; 2 ; 1, $K_{ts} \approx 1{,}79$ ; 1,51 ; 1,32, soit $\tau_{\max} \approx 41{,}8$ ; 35,2 ; 30,7 MPa.
3. **Choix.** Le rayon de 1 mm dépasse 40 MPa. Ceux de 2 et 4 mm conviennent ; on retient 2 mm si le roulement l'impose, 4 mm sinon, pour la marge.

::: demonstration

**Données.** $D = 40$ mm ; $d = 32$ mm ; $M_t = 150\,000$ N·mm ; $\tau_{\max} \leq 40$ MPa ; $r \in \{1\,;\,2\,;\,4\}$ mm ; coefficients de Pilkey en torsion : $C_1 = 0{,}905 + 0{,}783\sqrt{h/r} - 0{,}075\,h/r$, $C_2 = -0{,}437 - 1{,}969\sqrt{h/r} + 0{,}553\,h/r$, $C_3 = 1{,}557 + 1{,}073\sqrt{h/r} - 0{,}578\,h/r$, $C_4 = -1{,}061 + 0{,}171\sqrt{h/r} + 0{,}086\,h/r$.

**On cherche.** $\tau_{\text{nom}}$, puis $K_{ts}$ et $\tau_{\max}$ pour chaque rayon.

**Raisonnement.** Démonstration directe : contrainte nominale de torsion d'un arbre plein, puis polynôme de Pilkey dans son domaine, puis comparaison à la limite.

:::: calcul Épaulement en torsion
- [3] Contrainte nominale de torsion, sur le petit diamètre :

  $$\tau_{\text{nom}} = \frac{16\,M_t}{\pi\,d^3}$$

- [3] Avec $h = (D - d)/2$ et $x = 2h/D$, le polynôme de Pilkey en torsion donne :

  $$K_{ts} = C_1 + C_2\,x + C_3\,x^2 + C_4\,x^3 \qquad \tau_{\max} = K_{ts}\,\tau_{\text{nom}}$$

- [4] $h$ et $x$ sont les mêmes pour les trois rayons. Seul $h/r$ change, et il reste dans le domaine de 0,25 à 4.
- [2] $\tau_{\text{nom}} = 16 \times 150\,000/(\pi \times 32^3) \approx 23{,}31$ MPa ; $h = 4$ mm et $x = 0{,}2$.
- [2] Pour $r = 2$ mm, $h/r = 2$ : $C_1 \approx 1{,}862$ ; $C_2 \approx -2{,}116$ ; $C_3 \approx 1{,}918$ ; $C_4 \approx -0{,}647$, d'où $K_{ts} \approx 1{,}862 - 0{,}423 + 0{,}077 - 0{,}005 \approx 1{,}511$.
- [2] De même, $K_{ts} \approx 1{,}791$ pour $r = 1$ mm ($h/r = 4$, borne du domaine) et $1{,}318$ pour $r = 4$ mm ($h/r = 1$).
- [1] Résultat :

  $$\tau_{\max} \approx 41{,}8 \;;\; 35{,}2 \;;\; 30{,}7 \text{ MPa pour } r = 1 \;;\; 2 \;;\; 4 \text{ mm}$$

::::

**Conclusion.** Avec un congé de 1 mm, le pied du congé monte à 41,8 MPa, au-delà des 40 MPa admis. Un congé de 2 mm donne 35,2 MPa, un congé de 4 mm 30,7 MPa. Doubler le rayon fait baisser la contrainte de 13 à 16 % à chaque fois.

:::

```python run
import math

TORQUE = 150000         # N·mm
BIG = 40                # mm
SMALL = 32              # mm
LIMIT = 40              # MPa
RADII = [1, 2, 4]       # mm
# Pilkey, torsion, 0.25 <= h/r <= 4:
# (constant, factor of sqrt(h/r), factor of h/r)
TORSION = [(0.905, 0.783, -0.075), (-0.437, -1.969, 0.553),
           (1.557, 1.073, -0.578), (-1.061, 0.171, 0.086)]


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


nominal = 16 * TORQUE / (math.pi * SMALL ** 3)
step = (BIG - SMALL) / 2
x = 2 * step / BIG
print(f"τnom = {fr(nominal)} MPa, h = {fr(step)} mm, 2h/D = {fr(x, 2)}")
for radius in RADII:
    ratio = step / radius
    coeffs = [a + b * math.sqrt(ratio) + c * ratio for a, b, c in TORSION]
    kts = sum(coeff * x ** k for k, coeff in enumerate(coeffs))
    peak = kts * nominal
    verdict = "admis" if peak <= LIMIT else "refusé"
    print(f"r = {radius} mm : h/r = {fr(ratio)}, Kts = {fr(kts, 3)},"
          f" τmax = {fr(peak)} MPa ({verdict})")
```

![Exercice 4 : graphe exact du coefficient Kts de l'épaulement 40/32 mm en torsion (formule de Pilkey) et de τmax = Kts × 23,3 MPa en fonction du rayon r du congé, de 1 à 4 mm ; τmax ≈ 41,8 MPa pour r = 1 mm, 35,2 MPa pour r = 2 mm, 30,7 MPa pour r = 4 mm ; tirets rouges : limite 40 MPa, franchie vers r ≈ 1,2 mm](img/kt-torsion-epaulement.svg)

**Sur le graphe.**

- **Courbe bleue.** $\tau_{\max}$ baisse quand le congé grandit, vite au début puis plus lentement.
- **Tirets rouges.** La limite de 40 MPa : seul le congé de 1 mm la dépasse.
- **Points.** Les trois rayons étudiés : 41,8, 35,2 et 30,7 MPa.
- **Interprétation.** En torsion aussi, le rayon du congé est le premier levier : quelques dixièmes de millimètre suffisent à passer sous la limite.

## Exercice 5 — Acier doux ou acier à haute résistance devant l'entaille

**Difficulté : 4/5**

**Énoncé.** Un axe de 30 mm tourne en flexion alternée. Il présente un épaulement de $D = 30$ mm à $d = 25$ mm. On compare deux rayons de congé, $r = 0{,}5$ mm (presque vif) et $r = 2{,}5$ mm, et deux aciers :

- un acier de construction, $R_m = 500$ MPa ;
- un acier allié trempé et revenu, 34CrNiMo6, $R_m = 1\,100$ MPa.

On calcule $K_t$ en flexion par les formules de Pilkey, puis $K_f$ avec la sensibilité de Peterson.

1. Calculer $K_t$ pour les deux rayons.
2. Calculer la longueur $a$ de chaque acier, puis $q$ et $K_f$ dans les quatre cas.
3. Quel acier est le plus sensible à l'entaille ? Que gagne-t-on à passer de $r = 0{,}5$ à 2,5 mm avec l'acier allié ?

**Solution**

1. **Kt.** $h = 2{,}5$ mm et $2h/D \approx 0{,}167$. Pour $r = 0{,}5$ mm, $h/r = 5$ : $K_t \approx 2{,}59$. Pour $r = 2{,}5$ mm, $h/r = 1$ : $K_t \approx 1{,}67$.
2. **Sensibilité.** $a \approx 0{,}323$ mm (500 MPa) et $0{,}078$ mm (1 100 MPa). Avec $r = 0{,}5$ mm : $q \approx 0{,}61$ et $K_f \approx 1{,}96$, contre $q \approx 0{,}87$ et $K_f \approx 2{,}37$. Avec $r = 2{,}5$ mm : $K_f \approx 1{,}59$ et $1{,}65$.
3. **Bilan.** L'acier allié est plus sensible : sa petite longueur $a$ laisse $q$ près de 1. Avec lui, le grand congé fait tomber $K_f$ de 2,37 à 1,65, soit 30 % de moins.

::: demonstration

**Données.** $D = 30$ mm ; $d = 25$ mm ; $r \in \{0{,}5\,;\,2{,}5\}$ mm ; $R_m \in \{500\,;\,1\,100\}$ MPa ; Pilkey en flexion (lignes $2 \leq h/r \leq 20$ et $0{,}1 \leq h/r \leq 2$) ; $a = 0{,}025\,(2\,070/R_m)^{1{,}8}$ ; $q = 1/(1 + a/r)$ ; $K_f = 1 + q\,(K_t - 1)$.

**On cherche.** $K_t$ pour chaque rayon, puis $a$, $q$ et $K_f$ pour chaque couple acier-rayon.

**Raisonnement.** Démonstration directe : le polynôme de Pilkey donne $K_t$, qui ne dépend que de la forme ; la formule de Peterson donne $q$, qui dépend du rayon et de l'acier ; on combine.

:::: calcul Coefficients effectifs de deux aciers
- [3] Géométrie commune aux deux congés, puis coefficient théorique :

  $$h = \frac{D - d}{2} \qquad x = \frac{2h}{D} \qquad K_t = C_1 + C_2\,x + C_3\,x^2 + C_4\,x^3$$

- [3] Pour chaque acier, longueur de Peterson, sensibilité et coefficient effectif :

  $$a = 0{,}025\left(\frac{2\,070}{R_m}\right)^{1{,}8} \qquad q = \frac{1}{1 + a/r} \qquad K_f = 1 + q\,(K_t - 1)$$

- [4] $K_t$ ne dépend que de la forme. $a$ ne dépend que de l'acier. $q$ dépend des deux.
- [2] $h = 2{,}5$ mm et $x \approx 0{,}167$. Pour $h/r = 5$ (deuxième ligne), $K_t \approx 2{,}586$ ; pour $h/r = 1$ (première ligne), $K_t \approx 1{,}666$.
- [2] $a \approx 0{,}323$ mm pour 500 MPa et $a \approx 0{,}078$ mm pour 1 100 MPa.
- [2] Congé de 0,5 mm : $q \approx 0{,}608$ et $0{,}865$, donc $K_f \approx 1{,}96$ et $2{,}37$.
- [2] Congé de 2,5 mm : $q \approx 0{,}886$ et $0{,}970$, donc $K_f \approx 1{,}59$ et $1{,}65$.
- [2] Gain de l'acier allié : $(2{,}372 - 1{,}646)/2{,}372 \approx 0{,}31$, soit environ 30 %.
- [1] Résultat :

  $$K_f \approx 1{,}96 \text{ et } 2{,}37 \;(r = 0{,}5 \text{ mm}) \qquad K_f \approx 1{,}59 \text{ et } 1{,}65 \;(r = 2{,}5 \text{ mm})$$

::::

**Conclusion.** Plus l'acier est résistant, plus il est sensible à l'entaille : à 0,5 mm, $K_f$ vaut 2,37 pour l'acier allié contre 1,96 pour l'acier doux. Avec un acier à haute résistance, soigner le congé est donc indispensable : 2,5 mm au lieu de 0,5 mm enlève 30 % de $K_f$.

:::

```python run
import math

BIG = 30                # mm
SMALL = 25              # mm
RADII = [0.5, 2.5]      # mm
STRENGTHS = [500, 1100]  # MPa
PETERSON = 0.025        # mm
REFERENCE = 2070        # MPa
EXPONENT = 1.8
SPLIT = 2               # h/r where Pilkey's table changes row
BENDING_LOW = [(0.947, 1.206, -0.131), (0.022, -3.405, 0.915),
               (0.869, 1.777, -0.555), (-0.810, 0.422, -0.260)]
BENDING_HIGH = [(1.232, 0.832, -0.008), (-3.813, 0.968, -0.260),
                (7.423, -4.868, 0.869), (-3.839, 3.070, -0.600)]


def fr(value, digits=3):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


step = (BIG - SMALL) / 2
x = 2 * step / BIG
for radius in RADII:
    ratio = step / radius
    rows = BENDING_HIGH if ratio > SPLIT else BENDING_LOW
    coeffs = [a + b * math.sqrt(ratio) + c * ratio for a, b, c in rows]
    kt = sum(coeff * x ** k for k, coeff in enumerate(coeffs))
    print(f"r = {fr(radius, 1)} mm : h/r = {fr(ratio, 1)}, Kt = {fr(kt)}")
    for strength in STRENGTHS:
        length = PETERSON * (REFERENCE / strength) ** EXPONENT
        q = 1 / (1 + length / radius)
        kf = 1 + q * (kt - 1)
        print(f"   Rm = {strength} MPa : a = {fr(length)} mm,"
              f" q = {fr(q)}, Kf = {fr(kf, 2)}")
```

![Exercice 5 : graphe exact du coefficient effectif Kf = 1 + q (Kt − 1) de l'épaulement 30/25 mm en flexion en fonction du rayon r du congé, de 0,3 à 3 mm, pour Rm = 500 MPa (bleu) et Rm = 1 100 MPa (rouge), avec Kt de Pilkey (tirets gris) ; à r = 0,5 mm : Kt ≈ 2,59, Kf ≈ 1,96 et 2,37 ; à r = 2,5 mm : Kt ≈ 1,67, Kf ≈ 1,59 et 1,65](img/kt-kf-aciers.svg)

**Sur le graphe.**

- **Tirets gris.** $K_t$ ne dépend que de la forme : la même courbe pour les deux aciers.
- **Courbe rouge.** L'acier allié colle à $K_t$ : $q$ est proche de 1, l'entaille agit presque entièrement.
- **Courbe bleue.** L'acier doux s'en écarte nettement pour les petits rayons : la pointe de contrainte est trop étroite pour l'endommager pleinement.
- **Interprétation.** Choisir un acier plus résistant sans soigner les congés fait perdre une partie du gain en fatigue.

## Exercice 6 — Le congé de l'épaulement du treuil

**Difficulté : 4/5**

**Énoncé.** L'[arbre du treuil](../fil-3-composees/flexion-torsion-arbres.md) reçoit un épaulement de $D = 55$ mm à $d = 45$ mm juste à gauche du tambour, au point A. L'arbre est en S235 avec $s = 3$, soit $R_{pe} \approx 78{,}3$ MPa. Au point A, $M_f = 367{,}9$ N·m et $M_t = 490{,}5$ N·m.

![Exercice 6, montage à l'échelle : arbre du tambour sur deux paliers O et B distants de 300 mm, tambour de rayon 100 mm au milieu C, câble vertical F = 4 905 N, couple Mt appliqué par le réducteur ; épaulement de D = 55 mm à d = 45 mm avec un congé de rayon r à choisir, juste à gauche du tambour, au point A](img/kt-montage.svg)

L'arbre tourne : la flexion est alternée. En attendant le calcul en fatigue, le bureau d'études impose une règle prudente : la contrainte maximale de flexion au pied du congé, $K_t\,\sigma_{\text{nom}}$, ne doit pas dépasser $R_{pe}$.

1. Calculer la contrainte nominale de flexion sur le petit diamètre.
2. Calculer $K_t$ et $\sigma_{\max}$ pour $r = 1{,}25$ ; 2 ; 3 et 5 mm.
3. Trouver le plus petit rayon qui respecte la règle, puis choisir un rayon rond.
4. Pour ce rayon, calculer la contrainte maximale de torsion.

**Solution**

1. **Nominal.** $\sigma_{\text{nom}} \approx 41{,}1$ MPa.
2. **Quatre rayons.** $K_t \approx 2{,}37$ ; 2,05 ; 1,84 ; 1,64, soit $\sigma_{\max} \approx 97{,}5$ ; 84,5 ; 75,6 ; 67,4 MPa.
3. **Rayon minimal.** La règle demande $K_t \leq 1{,}905$, atteint pour $r \approx 2{,}59$ mm ; on choisit $r = 3$ mm.
4. **Torsion.** $K_{ts} \approx 1{,}48$ et $\tau_{\max} \approx 40{,}5$ MPa.

::: demonstration

**Données.** $d = 45$ mm ; $D = 55$ mm ; $M_f = 367\,875$ N·mm ; $M_t = 490\,500$ N·mm ; $R_{pe} \approx 78{,}33$ MPa ; formules de Pilkey.

**On cherche.** Le plus petit rayon $r$ tel que $K_t(r)\,\sigma_{\text{nom}} \leq R_{pe}$, le rayon choisi et $\tau_{\max}$.

**Raisonnement.** Démonstration directe : on transforme la règle en une condition sur $K_t$, puis on utilise la décroissance de la fonction $K_t(r)$ pour trouver le rayon limite.

:::: calcul Rayon minimal du congé
- [3] Contraintes nominales sur le petit diamètre :

  $$\sigma_{\text{nom}} = \frac{32\,M_f}{\pi\,d^3} \qquad \tau_{\text{nom}} = \frac{16\,M_t}{\pi\,d^3}$$

- [3] La règle s'écrit $K_t(r)\,\sigma_{\text{nom}} \leq R_{pe}$. On divise par $\sigma_{\text{nom}}$, positif, sans changer le sens :

  $$K_t(r) \leq \frac{R_{pe}}{\sigma_{\text{nom}}}$$

- [4] La fonction $K_t(r)$ décroît quand $r$ augmente (constat sur les valeurs et sur le graphe). La condition équivaut donc à $r \geq r_{\min}$, où $r_{\min}$ donne l'égalité.
- [2] $\sigma_{\text{nom}} \approx 41{,}12$ MPa et $\tau_{\text{nom}} \approx 27{,}41$ MPa. Il faut $K_t \leq 78{,}33/41{,}12 \approx 1{,}905$.
- [2] $r = 1{,}25$ mm : $h/r = 4$, $K_t \approx 2{,}371$ et $\sigma_{\max} \approx 97{,}5$ MPa. $r = 2$ mm : $h/r = 2{,}5$, $K_t \approx 2{,}054$ et $84{,}5$ MPa.
- [2] $r = 3$ mm : $h/r \approx 1{,}667$, $K_t \approx 1{,}837$ et $75{,}6$ MPa. $r = 5$ mm : $h/r = 1$, $K_t \approx 1{,}639$ et $67{,}4$ MPa.
- [2] $K_t$ vaut 1,922 en $r = 2{,}5$ mm et 1,837 en $r = 3$ mm. Il passe par 1,905 entre les deux ; la dichotomie du programme donne $r \approx 2{,}59$ mm.
- [2] En torsion, pour $r = 3$ mm : $K_{ts} \approx 1{,}478$ et $\tau_{\max} = 1{,}478 \times 27{,}41 \approx 40{,}5$ MPa.
- [1] Résultat :

  $$r_{\min} \approx 2{,}59 \text{ mm} \qquad r = 3 \text{ mm} \qquad \sigma_{\max} \approx 75{,}6 \text{ MPa} \leq 78{,}3 \text{ MPa}$$

::::

**Conclusion.** La règle impose $K_t \leq 1{,}905$, soit un congé d'au moins 2,59 mm. Avec $r = 3$ mm, $K_t \approx 1{,}84$ et la contrainte maximale de flexion vaut 75,6 MPa, sous $R_{pe} \approx 78{,}3$ MPa. En torsion, $\tau_{\max} \approx 40{,}5$ MPa.

:::

```python run
import math

MF = 367875.0            # N·mm, bending moment at A
MT = 490500.0            # N·mm, torque
SMALL_D = 45.0           # mm
BIG_D = 55.0             # mm
RE = 235.0               # MPa, S235
SAFETY = 3.0             # safety factor s
RPE = RE / SAFETY        # MPa
CHOSEN_RADIUS = 3.0      # mm, chosen round radius
BISECTION_STEPS = 50


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def shoulder_ratios(r):
    """Return h/r, its square root and 2h/D for the shoulder."""
    step = (BIG_D - SMALL_D) / 2
    step_ratio = step / r
    return step_ratio, math.sqrt(step_ratio), 2 * step / BIG_D


def polynomial(coefficients, height_ratio):
    """C1 + C2 (2h/D) + C3 (2h/D)² + C4 (2h/D)³."""
    c1, c2, c3, c4 = coefficients
    return (c1 + c2 * height_ratio + c3 * height_ratio ** 2
            + c4 * height_ratio ** 3)


def kt_bending(r):
    """Kt of a shoulder in bending (Pilkey, 2005)."""
    step_ratio, root, height_ratio = shoulder_ratios(r)
    if step_ratio <= 2:                    # first row, 0.1 <= h/r <= 2
        coefficients = (0.947 + 1.206 * root - 0.131 * step_ratio,
                        0.022 - 3.405 * root + 0.915 * step_ratio,
                        0.869 + 1.777 * root - 0.555 * step_ratio,
                        -0.810 + 0.422 * root - 0.260 * step_ratio)
    else:                                  # second row, 2 < h/r <= 20
        coefficients = (1.232 + 0.832 * root - 0.008 * step_ratio,
                        -3.813 + 0.968 * root - 0.260 * step_ratio,
                        7.423 - 4.868 * root + 0.869 * step_ratio,
                        -3.839 + 3.070 * root - 0.600 * step_ratio)
    return polynomial(coefficients, height_ratio)


def kt_torsion(r):
    """Kts of a shoulder in torsion (Pilkey), 0.25 <= h/r <= 4."""
    step_ratio, root, height_ratio = shoulder_ratios(r)
    coefficients = (0.905 + 0.783 * root - 0.075 * step_ratio,
                    -0.437 - 1.969 * root + 0.553 * step_ratio,
                    1.557 + 1.073 * root - 0.578 * step_ratio,
                    -1.061 + 0.171 * root + 0.086 * step_ratio)
    return polynomial(coefficients, height_ratio)


sigma_nom = 32 * MF / (math.pi * SMALL_D ** 3)
tau_nom = 16 * MT / (math.pi * SMALL_D ** 3)
kt_limit = RPE / sigma_nom
print(f"σnom = {fr(sigma_nom, 2)} MPa, Kt limite = {fr(kt_limit, 3)}")
for radius in (1.25, 2.0, 3.0, 5.0):
    kt = kt_bending(radius)
    print(f"r = {fr(radius, 2)} mm : Kt = {fr(kt, 3)}, σmax = "
          f"{fr(kt * sigma_nom)} MPa")
low, high = 2.5, 3.0                       # Kt(2.5) > Kt limit > Kt(3)
for _ in range(BISECTION_STEPS):
    middle = (low + high) / 2
    if kt_bending(middle) > kt_limit:
        low = middle
    else:
        high = middle
print(f"rayon minimal = {fr(high, 2)} mm")
kts = kt_torsion(CHOSEN_RADIUS)
print(f"r = {CHOSEN_RADIUS:.0f} mm : τnom = {fr(tau_nom, 2)} MPa, "
      f"Kts = {fr(kts, 3)}, τmax = {fr(kts * tau_nom)} MPa")
```

![Exercice 6, graphe exact de σmax = Kt(r) × 41,1 MPa au pied du congé de l'épaulement 55/45 mm en flexion, pour r de 1,25 à 8 mm : la courbe coupe Rpe = 78,3 MPa en r = 2,59 mm ; 97,5 MPa pour r = 1,25 mm, 84,5 MPa pour r = 2 mm, 75,6 MPa pour r = 3 mm (choix), 67,4 MPa pour r = 5 mm](img/kt-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe bleue.** La contrainte maximale de flexion décroît quand le congé grandit.
- **Droite rouge.** $R_{pe} = 78{,}3$ MPa ; la courbe la croise en $r = 2{,}59$ mm.
- **Point vert.** Le choix $r = 3$ mm donne 75,6 MPa, avec une petite marge.
- **Interprétation.** Gagner 1 mm de rayon (de 2 à 3 mm) fait baisser le pic de 9 MPa ; au-delà de 5 mm, le gain devient faible.

**Décision : on retient un congé de rayon $r = 3$ mm à l'épaulement 55/45 mm de l'arbre du treuil. $K_t \approx 1{,}84$ et la contrainte maximale de flexion vaut 75,6 MPa, sous $R_{pe} \approx 78{,}3$ MPa. Si un roulement impose un rayon plus petit, on monte une bague entretoise ou l'on creuse une gorge de décharge.**

En fatigue, ce congé donne $K_f \approx 1{,}78$ en C45 et $1{,}81$ en 42CrMo4, l'acier que retiennent les cours suivants.

## Exercice 7 — La patte de fixation d'un vérin en fonte (exercice pivot : hydraulique et choix du matériau)

**Difficulté : 5/5**

**Énoncé.** Un vérin hydraulique de presse, d'alésage $D = 63$ mm, travaille à $p = 100$ bar. Il est fixé au bâti par une patte en fonte grise EN-GJL-250 ($R_m = 250$ MPa). La patte a une largeur $W = 90$ mm. Elle est percée au milieu d'un trou libre de $d = 30$ mm, où passe un flexible hydraulique.

Quand le vérin tire, son effort tend la patte. Il monte lentement et l'on étudie la tenue statique, avec $s = 3$.

Pour un trou dans une plaque de largeur finie, la contrainte nominale sur la section nette est $F/((W - d)\,t)$ et l'on utilise la formule de l'exercice 1, $K_t = 3 - 3{,}14\,(d/W) + 3{,}667\,(d/W)^2 - 1{,}527\,(d/W)^3$.

1. Calculer l'effort $F$ du vérin.
2. Calculer $K_t$ et l'épaisseur minimale $t$ de la patte en fonte ; choisir une épaisseur ronde.
3. Avec un trou de 20 mm, quelle épaisseur suffirait ?
4. Quelle épaisseur faudrait-il pour une patte en acier S235 ($R_{pe} \approx 78{,}3$ MPa), chargée de même ?

![Exercice 7 : vérin d'alésage 63 mm à 100 bar, F ≈ 31,2 kN, relié au bâti par une patte en fonte de largeur W = 90 mm, percée d'un trou libre de 30 mm, d'épaisseur t à choisir ; section nette de 2 × 30 mm de part et d'autre du trou ; points rouges : pic de contrainte au bord du trou, Kt ≈ 2,30](img/kt-patte-montage.svg)

**Rappel.** [Puissance hydraulique et vérins](../../physique/fil-7-fluides/puissance-hydraulique-verins.md) : l'huile à la pression $p$ pousse le piston de surface $S$ avec la force $F = p \times S$ ; 1 bar vaut 0,1 MPa.

**Rappel.** [Traction et compression](../fil-1-bases/traction-compression.md) : une pièce tendue par $N$ a une contrainte normale $\sigma = N/S$ dans une section d'aire $S$ ; on la compare à la résistance pratique.

**Solution**

1. **Effort.** $p = 10$ MPa et $S = \pi \times 63^2/4 \approx 3\,117$ mm² : $F \approx 31\,172$ N.
2. **Fonte.** $d/W = 1/3$ : $K_t \approx 2{,}30$. Il faut $K_t\,F/((W - d)\,t) \leq R_m/s \approx 83{,}3$ MPa, soit $t \geq 14{,}4$ mm ; on choisit $t = 16$ mm, avec $\sigma_{\max} \approx 74{,}8$ MPa.
3. **Trou de 20 mm.** $K_t \approx 2{,}47$, mais la section nette passe à 70 mm : $t \geq 13{,}2$ mm, soit 14 mm ($\sigma_{\max} \approx 78{,}5$ MPa).
4. **Acier S235.** Ductile, en statique, on vérifie le nominal : $t \geq 31\,172/(60 \times 78{,}3) \approx 6{,}6$ mm, soit 8 mm.

**Décision : on retient une patte en fonte de 16 mm d'épaisseur avec le trou de 30 mm. Le pic au bord du trou vaut 74,8 MPa, sous les 83,3 MPa admis. Une patte en acier S235 de 8 mm suffirait, deux fois plus mince.**

Si le vérin travaille en cycles répétés, cette vérification statique ne suffit plus : il faut un calcul en [fatigue](fatigue-wohler.md), y compris pour l'acier.

::: demonstration

**Données.** $D = 63$ mm ; $p = 100$ bar $= 10$ MPa ; $W = 90$ mm ; $d = 30$ ou 20 mm ; fonte $R_m = 250$ MPa ; acier S235 $R_e = 235$ MPa ; $s = 3$.

**On cherche.** $F$, $K_t$, l'épaisseur minimale pour la fonte avec chaque trou, puis pour l'acier.

**Raisonnement.** Démonstration directe : la pression donne l'effort. Pour la fonte, fragile, on limite $K_t\,\sigma_{\text{nom}}$. Pour l'acier, ductile en statique, on limite $\sigma_{\text{nom}}$. Chaque condition donne une épaisseur minimale.

:::: calcul Épaisseur de la patte du vérin
- [3] Effort du vérin, avec $p$ en N/mm², puis contrainte nominale :

  $$F = p\,\frac{\pi\,D^2}{4} \qquad \sigma_{\text{nom}} = \frac{F}{(W - d)\,t}$$

- [3] Fonte : la condition $K_t\,\sigma_{\text{nom}} \leq R_m/s$ se résout en $t$, positif :

  $$t \geq \frac{K_t\,F}{(W - d)\,R_m/s}$$

- [3] Acier ductile, en statique : la condition porte sur la contrainte nominale :

  $$t \geq \frac{F}{(W - d)\,R_{pe}}$$

- [4] Un trou plus petit augmente un peu $K_t$, mais agrandit la section nette : les deux effets s'opposent, il faut calculer.
- [2] $F = 10 \times \pi \times 63^2/4 \approx 31\,172$ N. Pour $d/W = 1/3$, $K_t \approx 2{,}304$.
- [2] Fonte, trou de 30 mm : $t \geq 2{,}304 \times 31\,172/(60 \times 83{,}33) \approx 14{,}4$ mm. Avec 16 mm, $\sigma_{\max} \approx 74{,}8$ MPa.
- [2] Fonte, trou de 20 mm : $K_t \approx 2{,}467$ et $t \geq 13{,}2$ mm. Avec 14 mm, $\sigma_{\max} \approx 78{,}5$ MPa.
- [2] Acier S235 : $t \geq 31\,172/(60 \times 78{,}33) \approx 6{,}6$ mm. Avec 8 mm, $\sigma_{\text{nom}} \approx 64{,}9$ MPa.
- [1] Résultat :

  $$F \approx 31{,}2 \text{ kN} \qquad t_{\text{fonte}} = 16 \text{ mm} \qquad t_{\text{acier}} = 8 \text{ mm}$$

::::

**Conclusion.** Le vérin tire avec 31,2 kN. En fonte, le pic au bord du trou impose 16 mm d'épaisseur ($\sigma_{\max} \approx 74{,}8$ MPa). Un trou de 20 mm ferait gagner 2 mm, car la section nette grandit plus vite que $K_t$. L'acier ductile, en statique, se contente de 8 mm.

:::

```python run
import math

PRESSURE = 10           # MPa (100 bar)
BORE = 63               # mm
WIDTH = 90              # mm
HOLES = [30, 20]        # mm
SAFETY = 3
CAST_STRENGTH = 250     # MPa, EN-GJL-250
STEEL_YIELD = 235       # MPa, S235
CHOSEN = {30: 16, 20: 14}   # mm, chosen round thicknesses
STEEL_PLATE = 8         # mm
COEFFS = [3.0, -3.14, 3.667, -1.527]


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force = PRESSURE * math.pi * BORE ** 2 / 4
cast_allowed = CAST_STRENGTH / SAFETY
steel_allowed = STEEL_YIELD / SAFETY
print(f"F = {fr(force, 0)} N")
for hole in HOLES:
    kt = sum(c * (hole / WIDTH) ** k for k, c in enumerate(COEFFS))
    net = WIDTH - hole
    t_min = kt * force / (net * cast_allowed)
    peak = kt * force / (net * CHOSEN[hole])
    print(f"trou de {hole} mm : Kt = {fr(kt, 3)},"
          f" t mini fonte = {fr(t_min)} mm,"
          f" avec {CHOSEN[hole]} mm σmax = {fr(peak)} MPa")
net = WIDTH - HOLES[0]
steel_min = force / (net * steel_allowed)
print(f"acier S235 : t mini = {fr(steel_min)} mm,"
      f" avec {STEEL_PLATE} mm σnom = {fr(force / (net * STEEL_PLATE))} MPa")
```

![Exercice 7 : graphe exact de l'épaisseur minimale de la patte en fonction du diamètre d du trou, de 10 à 50 mm, pour W = 90 mm et F ≈ 31,2 kN : fonte EN-GJL-250 avec Kt (rouge), 14,4 mm pour d = 30 mm et 13,2 mm pour d = 20 mm ; acier S235 sur la contrainte nominale (bleu), 6,6 mm pour d = 30 mm ; points verts : choix de 16 mm (fonte) et 8 mm (acier)](img/kt-patte-graphe.svg)

**Sur le graphe.**

- **Courbe rouge.** En fonte, l'épaisseur minimale croît avec le trou : la section nette rétrécit, alors que $K_t$ baisse un peu.
- **Courbe bleue.** En acier, seule la section nette compte : la courbe reste plus de deux fois plus basse.
- **Points verts.** Les choix ronds : 16 mm en fonte, 8 mm en acier, pour le trou de 30 mm.
- **Interprétation.** Pour un matériau fragile, le trou pèse deux fois : par la matière enlevée et par le pic de contrainte qu'il crée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. La contrainte nominale vaut 50 MPa et le coefficient théorique 2,4. Combien vaut la contrainte maximale ?
2. Dans une plaque très large, on double le diamètre d'un petit trou. Que devient $K_t$ ?
3. Une pièce en acier ductile est chargée une seule fois. Quelle contrainte compare-t-on à $R_{pe}$ ?
4. Un congé a un coefficient théorique de 2 et une sensibilité de 0,9. Combien vaut son coefficient de fatigue ?
5. Cette question vient du cours sur la flexion et la torsion des arbres. On double le diamètre d'un arbre, à moment égal. Par combien la contrainte de flexion est-elle divisée ?

**Solution**

1. **120 MPa.** Le produit 2,4 × 50. À revoir : [Le coefficient théorique](#le-coefficient-theorique-de-concentration-de-contrainte).
2. **Il reste égal à 3.** Seule la forme compte. À revoir : [Le trou circulaire](#le-cas-de-reference-le-trou-circulaire-dans-une-plaque-infinie).
3. **La contrainte nominale.** Le pic plastifie un tout petit volume. À revoir : [Matériau ductile ou fragile](#materiau-ductile-ou-fragile-en-statique).
4. **1,9.** Un, plus 0,9 fois un. À revoir : [La sensibilité à l'entaille](#la-sensibilite-a-l-entaille-et-le-coefficient-kf).
5. **Par 8.** Le module de flexion varie comme le cube du diamètre. À revoir : [Flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md#les-formules).

## L'essentiel

- Près d'une entaille, les lignes de force se resserrent et la contrainte dépasse la contrainte nominale, calculée sur la section nette :
  - $\boldsymbol{K_t = \sigma_{\max} / \sigma_{\text{nom}}}$
  - $\boldsymbol{K_{ts} = \tau_{\max} / \tau_{\text{nom}}}$
- Un petit trou dans une plaque tendue triple la contrainte (solution de Kirsch) :
  - $\boldsymbol{K_t = 3}$
- Pour un épaulement, $K_t$ dépend de $r/d$ et de $D/d$. Il diminue vite quand le congé grandit. On le lit sur un abaque ou on le calcule par une formule, dans son domaine.
- Acier ductile en statique : on vérifie la contrainte nominale :
  - $\boldsymbol{\sigma_{\text{nom}} \leq R_{pe}}$
- Matériau fragile : on vérifie la contrainte maximale :
  - $\boldsymbol{K_t\,\sigma_{\text{nom}} \leq R_m / s}$
- En fatigue, l'entaille agit par le coefficient effectif, avec la sensibilité de Peterson :
  - $\boldsymbol{K_f = 1 + q\,(K_t - 1)}$
  - $\boldsymbol{q = 1 / (1 + a/r)}$
- On conçoit pour éviter le pic : grands congés, gorges de décharge, entailles loin des sections les plus chargées.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer la contrainte maximale au fond d'une entaille | $\sigma_{\max} = K_t\,\sigma_{\text{nom}}$, nominal sur la section nette | Les formules |
| Chiffrer le pic autour d'un petit trou | Kirsch : $K_t = 3$, $\sigma_x(2a) \approx 1{,}22\,\sigma$ | Exercice 2 |
| Trouver $K_t$ d'un épaulement | abaque de Peterson ou polynôme de Pilkey en $2h/D$ | Exemple travaillé |
| Vérifier une pièce en acier ductile, en statique | $\sigma_{\text{nom}} \leq R_{pe}$ | Exercice 3 |
| Vérifier une pièce en fonte | $K_t\,\sigma_{\text{nom}} \leq R_m/s$ | Exercice 3 |
| Choisir le rayon d'un congé | résoudre $K_t(r)\,\sigma_{\text{nom}} \leq \sigma_{\text{adm}}$ | Exercice 6 |
| Passer à la fatigue | $q = 1/(1 + a/r)$, $K_f = 1 + q\,(K_t - 1)$ | Les formules |

# Ressources et liens

## Sources du cours

- [David Roylance, *Closed-Form Solutions*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/airy.pdf) : fonction d'Airy, contraintes autour d'un trou circulaire (p. 3 à 6).
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : notion de concentrations de contraintes (p. 49 et 50).
- [Darrell Socie, *Fatigue of Notches*, université de l'Illinois (PDF, en anglais)](https://fcp.mechse.illinois.edu/files/2014/07/1-Notches.pdf) : coefficient de fatigue et loi de Peterson.
- [Tutoriel 3-13 du manuel de Shigley, McGraw-Hill (PDF, en anglais)](https://highered.mheducation.com/sites/dl/free/0071311130/365764/Ch03_Section13_Stress_Concentration.pdf) : règle pour un matériau ductile ou fragile.
- [Fracturemechanics.org, plaque percée (en anglais)](https://www.fracturemechanics.org/hole.html) : solution de Kirsch, formule pour une largeur finie.
- [AMESWeb, épaulement d'arbre (en anglais)](https://amesweb.info/StressConcentrationFactor/SteppedShaftWithShoulderFillet.aspx) : coefficients de Pilkey.

## Vidéos et liens

- [Vidéo — Fabrice Detrez : concentration des contraintes](https://www.youtube.com/watch?v=wohbdF5phv0)
- [Vidéo — Samuel Rey-Mermet : concentration de contraintes](https://www.youtube.com/watch?v=Xu37vJVXUYs)
- [Vidéo — lelaidier david : abaque de concentration de contraintes](https://www.youtube.com/watch?v=iGf8qjeU_FY)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
