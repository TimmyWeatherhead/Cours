---
id: Timmy-RDM-BAS-CDEF-001
titre: Contrainte, déformation et essai de traction
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, contrainte, déformation, loi de Hooke, module d'Young, essai de traction, coefficient de sécurité]
ordre: 3
resume: Le torseur de cohésion donne l'effort global dans une section ; la contrainte dit comment la matière se le partage, en MPa. La déformation mesure l'allongement relatif, la loi de Hooke σ = E ε relie les deux dans le domaine élastique, et l'essai de traction donne E, Re, Rm et A. On dimensionne en gardant σ sous Rpe = Re / s.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [torseur de cohésion](torseur-cohesion.md) · outil maths : [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (droite de Hooke) · **Sert à** : [traction et compression](traction-compression.md), [cisaillement](cisaillement.md), [torsion](torsion.md), tout dimensionnement

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (contrainte et déformation, loi de Hooke, caractéristiques mécaniques des matériaux, coefficient de sécurité ; l'essai de traction est aussi vu en R1.02 « Science des matériaux ») ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## De l'effort global à la contrainte

Le [torseur de cohésion](torseur-cohesion.md) donne, dans une section, l'effort total que la partie II exerce sur la partie I : par exemple un effort normal $N$ dans une barre tendue. C'est une **résultante** : il ne dit pas comment cet effort se répartit sur la section.

Or la matière ne casse pas « en bloc » : elle cède là où chaque petit morceau de surface est le plus chargé. On découpe donc la section, par la pensée, en petites **facettes** de surface $dS$.

Sur chaque facette, la partie II exerce une petite force. Divisée par la surface de la facette, elle donne le **vecteur contrainte** $\vec{C}$ : une force par unité de surface.

- Sa composante perpendiculaire à la facette est la **contrainte normale** $\sigma$ : elle tire ou elle pousse.
- Sa composante dans le plan de la facette est la **contrainte tangentielle** $\tau$ : elle fait glisser.

L'unité de calcul est le **mégapascal** : 1 MPa = 1 N/mm². Ordre de grandeur : une section de 1 mm² d'acier S235 porte 235 N, le poids de 24 kg environ, avant de se déformer pour de bon.

::: facile
Le torseur donne l'effort total dans la coupure.
La matière se partage cet effort.
La **contrainte** est l'effort sur 1 mm².
On la mesure en MPa.
1 MPa = 1 N sur 1 mm².
σ tire ou pousse.
τ fait glisser.
:::

## La déformation : s'allonger et s'affiner

Une barre tendue s'allonge. Un allongement de 0,05 mm ne dit rien seul : sur une barre de 50 mm, c'est 20 fois plus sévère que sur une barre de 1 m.

On mesure donc l'**allongement relatif**, appelé **déformation** $\varepsilon$ : l'allongement $\Delta L$ divisé par la longueur initiale $L_0$. C'est un nombre sans unité, souvent donné en %.

En s'allongeant, la barre devient plus fine : c'est la **déformation transversale** $\varepsilon_t$, négative en traction. Le rapport des deux, changé de signe, est une constante du matériau : le **coefficient de Poisson** $\nu$, 0,3 pour les aciers.

::: facile
Une barre tirée s'allonge.
ε = allongement divisé par la longueur de départ.
ε est un nombre sans unité.
La barre devient aussi plus fine.
ν dit de combien elle s'affine : 0,3 pour l'acier.
:::

## La loi de Hooke : le matériau fait ressort

Tant qu'on tire peu, un métal se comporte comme un ressort : la contrainte est proportionnelle à la déformation, et la barre reprend sa longueur quand on relâche. C'est le **domaine élastique**.

La **loi de Hooke** écrit cette proportionnalité, $\sigma = E\,\varepsilon$. Le coefficient $E$, le **module d'Young**, se mesure en MPa et dit si le matériau est raide. Valeurs usuelles : acier 210 000 MPa, fonte grise 100 000 MPa environ, aluminium 70 000 MPa environ.

::: facile
On tire un peu : le métal fait ressort.
On relâche : il revient à sa longueur.
σ = E × ε.
E dit si le métal est raide.
L'acier est 3 fois plus raide que l'aluminium.
:::

## L'essai de traction : la carte d'identité du matériau

Pour connaître $E$ et les limites d'un matériau, on tire jusqu'à la rupture une **éprouvette** normalisée (norme NF EN ISO 6892-1). La courbe contrainte-déformation donne :

- la **limite d'élasticité** $R_e$ : la fin du domaine élastique ;
- la **résistance à la rupture** $R_m$ (la norme dit « résistance à la traction ») : la contrainte maximale ;
- l'**allongement après rupture** $A$, en % : la capacité à se déformer avant de casser.

Au-delà de $R_e$, une partie de la déformation devient **permanente** : la pièce reste allongée ou tordue. On dimensionne donc sous $R_e$, avec une marge fixée par le **coefficient de sécurité** $s$.

```mermaid
flowchart TB
    T["Torseur de cohésion :<br/>effort global N"] --> C["Contrainte σ<br/>en MPa"]
    D["Déformation<br/>ε = ΔL / L₀"] --> H["Loi de Hooke<br/>σ = E ε"]
    C --> H
    E["Essai de traction :<br/>E, Re, Rm, A"] --> H
    E --> R["Résistance pratique<br/>Rpe = Re / s"]
    C --> V["Condition :<br/>σ ≤ Rpe"]
    R --> V
```

> **À retenir** : la contrainte $\sigma$ est un effort par millimètre carré, en MPa ; la déformation $\varepsilon$ est un allongement relatif, sans unité. Sous $R_e$, ils sont proportionnels : $\sigma = E\,\varepsilon$. On dimensionne avec $\sigma \leq R_e / s$.

::: facile
On tire une éprouvette jusqu'à ce qu'elle casse.
On obtient la courbe du matériau.
Re : la fin du ressort.
Rm : la contrainte la plus forte.
A : l'allongement à la rupture.
On reste loin sous Re : on divise Re par s.
:::

# Les formules

## La contrainte normale dans l'éprouvette

Dans une barre tendue, loin des têtes de fixation (principe de Saint-Venant, vu dans [hypothèses et modèle poutre](hypotheses-modele-poutre.md)), l'effort se répartit également sur toute la section : chaque facette porte la même contrainte normale. Pour une force $F$ sur la section initiale $S_0$ :

$$\sigma = \frac{F}{S_0}$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235 de diamètre $d_0 = 10$ mm, tirée par $F = 18\,460$ N.
- **Méthode.** On calcule la section du rond, puis on divise la force par la section :

  $$S_0 = \frac{\pi d_0^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

- **Résultat.** $\sigma = F / S_0 = 18\,460 / 78{,}54 \approx 235$ MPa.
- **Interprétation.** Chaque millimètre carré porte 235 N : l'éprouvette est juste à sa limite d'élasticité.

![Une barre tendue par deux forces N est coupée ; sur une facette dS de la coupure, le vecteur contrainte C se projette en une contrainte normale σ selon la normale x et une contrainte tangentielle τ dans le plan de la coupure](img/ess-facette.svg)

## La déformation

L'allongement $\Delta L$ se rapporte à la longueur initiale $L_0$ mesurée entre deux repères :

$$\varepsilon = \frac{\Delta L}{L_0}$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235, $L_0 = 50$ mm ; à la limite d'élasticité, elle s'est allongée de $\Delta L = 0{,}056$ mm.
- **Méthode.** On divise l'allongement par la longueur initiale, les deux en mm : $\varepsilon = \Delta L / L_0 = 0{,}056 / 50$.
- **Résultat.** $\varepsilon \approx 0{,}00112 = 0{,}112$ %.
- **Interprétation.** À sa limite élastique, l'acier ne s'allonge que d'environ 1 mm par mètre : la déformation élastique est minuscule.

![Une barre de longueur L₀ et de diamètre d₀ ; sous la force F, elle s'allonge de ΔL et son diamètre devient d₀ − |Δd| (déformations très exagérées)](img/ess-allongement.svg)

## Le coefficient de Poisson

La déformation transversale se mesure sur le diamètre ; le coefficient de Poisson compare les deux déformations :

$$\nu = -\frac{\varepsilon_t}{\varepsilon} \qquad \text{avec} \qquad \varepsilon_t = \frac{\Delta d}{d_0}$$

**Ce que cela représente.**

- **Données.** Même éprouvette, $d_0 = 10$ mm, $\varepsilon = 0{,}00112$, acier $\nu = 0{,}3$.
- **Méthode.** On isole $\varepsilon_t$, puis $\Delta d$ : $\varepsilon_t = -\nu\,\varepsilon = -0{,}3 \times 0{,}00112$.
- **Résultat.** $\varepsilon_t = -0{,}000336$ et $\Delta d = \varepsilon_t\,d_0 \approx -0{,}0034$ mm.
- **Interprétation.** Le diamètre perd 3 µm : invisible au pied à coulisse, il faut un extensomètre diamétral. Le signe moins traduit l'amincissement.

## La loi de Hooke

Dans le domaine élastique, la contrainte est proportionnelle à la déformation ; le coefficient de proportionnalité est le module d'Young $E$ :

$$\sigma = E\,\varepsilon$$

**Ce que cela représente.**

- **Données.** Trois barres déformées de $\varepsilon = 0{,}2$ % $= 0{,}002$ : acier, fonte grise, aluminium.
- **Méthode.** On multiplie le module par la déformation : pour l'acier, $\sigma = E\,\varepsilon = 210\,000 \times 0{,}002$.
- **Résultat.** Acier $\sigma = 420$ MPa ; fonte $\sigma = 100\,000 \times 0{,}002 = 200$ MPa ; aluminium $\sigma = 70\,000 \times 0{,}002 = 140$ MPa.
- **Interprétation.** L'acier, 3 fois plus raide, porte 3 fois plus de contrainte que l'aluminium. La loi ne vaut que sous $R_e$ : un S235 serait déjà plastique, il faut un acier de $R_e > 420$ MPa.

![Droites de Hooke σ = E ε pour ε de 0 à 0,2 % : acier E = 210 000 MPa, 420 MPa à 0,2 % ; fonte grise E ≈ 100 000 MPa, 200 MPa ; aluminium E ≈ 70 000 MPa, 140 MPa](img/ess-hooke.svg)

## Les caractéristiques de l'essai de traction

L'essai suit la norme NF EN ISO 6892-1. L'éprouvette, ronde ou plate, a deux têtes serrées dans les **mors** de la machine. La **traverse** monte à vitesse lente, un **capteur** mesure la force $F$, un **extensomètre** pincé sur deux repères distants de $L_0$ mesure l'allongement.

![Essai de traction NF EN ISO 6892-1 : la traverse mobile tire l'éprouvette par ses mors, un capteur mesure la force F, un extensomètre mesure l'allongement entre deux repères distants de L₀ = 50 mm ; éprouvette ronde de diamètre d₀ = 10 mm, S₀ = 78,54 mm²](img/ess-eprouvette.svg)

Les trois caractéristiques se calculent avec la section initiale $S_0$ et la longueur entre repères après rupture $L_u$ :

$$R_e = \frac{F_e}{S_0} \qquad R_m = \frac{F_m}{S_0} \qquad A = \frac{L_u - L_0}{L_0} \times 100$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235, $S_0 = 78{,}54$ mm², $L_0 = 50$ mm ; la machine relève $F_e = 18\,460$ N, $F_m = 28\,270$ N ; après rupture, $L_u = 63$ mm.
- **Méthode.** On divise chaque force par $S_0$ : $R_e = F_e / S_0 = 18\,460 / 78{,}54$ ; $R_m = F_m / S_0 = 28\,270 / 78{,}54$.
- **Résultat.** $R_e \approx 235$ MPa, $R_m \approx 360$ MPa et $A = (L_u - L_0) / L_0 \times 100 = (63 - 50) / 50 \times 100 = 26$ %.
- **Interprétation.** Ce sont les minimums de la norme NF EN 10025-2 pour le S235 : la pièce essayée est conforme, tout juste.

Trois compléments servent dans les exercices :

- **Sans palier.** Pour un aluminium ou un acier trempé, la courbe s'arrondit sans palier. On prend la **limite conventionnelle d'élasticité** $R_{p0,2}$ : la contrainte qui laisse une déformation permanente de 0,2 %.
- **Striction.** Après $R_m$, la déformation se concentre dans une zone qui s'amincit : la **striction**. On la chiffre par $Z = (S_0 - S_u) / S_0 \times 100$, en %, avec $S_u$ la plus petite section après rupture.
- **Ductile ou fragile.** Un matériau **ductile** (acier doux, aluminium) s'allonge beaucoup avant de casser : il prévient. Un matériau **fragile** (fonte grise, verre) casse presque sans se déformer, à $A < 1$ %.

![Comparaison ductile / fragile : l'acier S235 s'allonge de 26 % avant de rompre, après un palier à Re = 235 MPa et un maximum Rm = 360 MPa ; la fonte grise casse vers 200 MPa après 0,4 % de déformation, sans palier ni striction](img/ess-ductile-fragile.svg)

## Le coefficient de sécurité et la condition de résistance

On ne charge jamais une pièce jusqu'à $R_e$ : charges mal connues, chocs, défauts de matière. On divise $R_e$ par un **coefficient de sécurité** $s > 1$ pour obtenir la **résistance pratique** $R_{pe}$, puis on impose la **condition de résistance** :

$$R_{pe} = \frac{R_e}{s} \qquad \sigma \leq R_{pe}$$

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa ; appareil de levage, $s = 3$ (choix pédagogique de ce cours ; la valeur réelle est fixée par les normes de l'appareil).
- **Méthode.** On divise : $R_{pe} = R_e / s = 235 / 3$.
- **Résultat.** $R_{pe} \approx 78{,}3$ MPa ; la pièce est acceptée si $\sigma \leq 78{,}3$ MPa.
- **Interprétation.** On n'utilise qu'un tiers de la limite élastique : la pièce reste dans le domaine élastique tant que la charge réelle ne dépasse pas 3 fois la charge prévue.

![Début de la courbe de l'acier S235 : droite de Hooke jusqu'à Re = 235 MPa ; avec s = 3, Rpe = 78,3 MPa, atteinte à ε = 0,037 % ; la zone σ ≤ Rpe est la zone d'utilisation](img/ess-securite.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma$ | contrainte normale (MPa) | 62 MPa dans la tige du palan |
| $\tau$ | contrainte tangentielle (MPa) | glissement dans un axe de chape |
| $\varepsilon$ | déformation, allongement relatif (sans unité) | 0,112 % pour le S235 à $R_e$ |
| $\nu$ | coefficient de Poisson | 0,3 pour l'acier |
| $E$ | module d'Young (MPa) | 210 000 MPa pour l'acier |
| $R_e$ | limite d'élasticité (MPa) | 235 MPa pour le S235 |
| $R_m$ | résistance à la rupture (MPa) | 360 MPa pour le S235 |
| $A$ | allongement après rupture (%) | 26 % pour le S235 |
| $s$ | coefficient de sécurité | 3 pour la potence de levage |
| $R_{pe}$ | résistance pratique, $R_e / s$ (MPa) | 78,3 MPa pour le S235 avec $s = 3$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    H["Hypothèses<br/>et modèle poutre"] --> T["Torseur de cohésion :<br/>N, T, M"]
    T --> C["Contrainte, déformation,<br/>essai de traction"]
    P["Proportionnalité :<br/>droite de Hooke"] --> C
    C --> TC["Traction et<br/>compression"]
    C --> CI["Cisaillement"]
    C --> TO["Torsion"]
    C --> D["Tout<br/>dimensionnement"]
```

Ce cours fait le pont entre la statique et le dimensionnement :

- le [torseur de cohésion](torseur-cohesion.md) donne l'effort global $N$ dans une section ; la contrainte dit comment la matière se le partage ;
- la loi de Hooke est une situation de [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : la courbe est une droite qui passe par l'origine, de coefficient directeur $E$.

La suite applique ces outils à chaque sollicitation : [traction et compression](traction-compression.md) ($\sigma = N / S$), [cisaillement](cisaillement.md) ($\tau$), [torsion](torsion.md) ($\tau$ qui croît avec le rayon). Chaque fois, on finit par la même condition : contrainte $\leq$ résistance pratique.

# Exemple travaillé

**Un laboratoire essaie une éprouvette ronde en S235 : $d_0 = 10$ mm, $L_0 = 50$ mm. Le matériau a $E = 210\,000$ MPa, $R_e = 235$ MPa, $R_m = 360$ MPa et $A = 26$ %. Calculer la force à la limite d'élasticité, la force maximale, l'allongement élastique à $R_e$ et la longueur entre repères après rupture, puis tracer la courbe.**

**Étape 1, la section initiale.** L'éprouvette est un rond de diamètre 10 mm :

$$S_0 = \frac{\pi d_0^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

**Étape 2, la force à la limite d'élasticité.** On part de $R_e = F_e / S_0$ et on multiplie par $S_0$ :

$$F_e = R_e \times S_0 = 235 \times 78{,}54 \approx 18\,457 \text{ N} \approx 18{,}46 \text{ kN}$$

**Étape 3, la force maximale.** De même avec $R_m$ :

$$F_m = R_m \times S_0 = 360 \times 78{,}54 \approx 28\,274 \text{ N} \approx 28{,}27 \text{ kN}$$

**Étape 4, l'allongement élastique à $R_e$.** La loi de Hooke donne la déformation, valable jusqu'à $R_e$ :

$$\varepsilon_e = \frac{R_e}{E} = \frac{235}{210\,000} \approx 0{,}00112$$

On multiplie par la longueur entre repères :

$$\Delta L_e = \varepsilon_e \times L_0 = 0{,}00112 \times 50 \approx 0{,}056 \text{ mm}$$

**Étape 5, la longueur après rupture.** On part de la définition de $A$ et on isole $L_u$.

:::: calcul Longueur entre repères après rupture
- [3] Définition de l'allongement après rupture, en % :

  $$A = \frac{L_u - L_0}{L_0} \times 100$$

- [4] On divise les deux membres par 100 :

  $$\frac{A}{100} = \frac{L_u - L_0}{L_0}$$

- [4] On multiplie les deux membres par $L_0 > 0$, puis on ajoute $L_0$ aux deux membres :

  $$L_u = L_0 + L_0 \times \frac{A}{100}$$

- [2] On factorise par $L_0$ :

  $$L_u = L_0 \left(1 + \frac{A}{100}\right)$$

- [1] Application numérique :

  $$L_u = 50 \times 1{,}26 = 63 \text{ mm}$$

::::

**Étape 6, la courbe.** On trace une courbe modèle avec ces valeurs :

- **Domaine élastique.** Droite de Hooke jusqu'à 0,112 %.
- **Palier.** À 235 MPa, jusqu'à 1,5 %.
- **Écrouissage.** Le métal se durcit en se déformant : la contrainte remonte jusqu'à $R_m$, à 18 %.
- **Striction et rupture.** La section s'amincit, la force baisse, l'éprouvette casse.
- **Retour élastique.** À la rupture, la partie élastique se relâche, parallèlement à la droite de Hooke : on lit $A$ sur l'axe.

![Courbe de traction modèle de l'éprouvette en S235. À gauche, toute la courbe : palier à Re = 235 MPa (18,46 kN), écrouissage jusqu'à Rm = 360 MPa (28,27 kN) à 18 %, striction, rupture, retour élastique à A = 26 %. À droite, zoom : droite de Hooke jusqu'à ε = 0,112 % (ΔL = 0,056 mm), puis palier](img/ess-courbe.svg)

**Sur le graphe.**

- **Panneau de gauche.** La droite de Hooke se confond avec l'axe vertical : 0,112 % est invisible à l'échelle de 30 %.
- **Palier rouge.** À 235 MPa, l'éprouvette s'allonge sans que la force monte : 18,46 kN.
- **Point orange.** Le sommet, $R_m = 360$ MPa, soit 28,27 kN, à 18 % ; ensuite la striction fait baisser la force.
- **Tirets gris.** Le retour élastique, parallèle à la droite de Hooke, arrive à $A = 26$ %.
- **Zoom.** Le début est une droite de pente $E$ jusqu'à 0,112 %, soit $\Delta L = 0{,}056$ mm.
- **Interprétation.** Le domaine élastique est minuscule mais c'est le seul où l'on dimensionne ; la grande réserve plastique protège contre la rupture brutale.

# Pièges classiques

> **Piège classique** : dimensionner avec $R_m$ au lieu de $R_e$. Entre $R_e$ et $R_m$, la pièce ne casse pas, mais elle reste **déformée** : une potence dont la tige s'est allongée pour de bon est hors service. La résistance pratique part de $R_e$ : $R_{pe} = R_e / s$.

> **Piège n°2** : mélanger les unités. 1 MPa = 1 N/mm² : avec des forces en N et des sections en mm², la contrainte sort directement en MPa. Avec une section en m², on obtient des pascals : le nombre est un million de fois plus grand. Et $\varepsilon$ en % se divise par 100 avant d'entrer dans $\sigma = E\,\varepsilon$.

> **Piège n°3** : appliquer la loi de Hooke au-delà de $R_e$. $\sigma = E\,\varepsilon$ ne vaut que sur la droite élastique : à $\varepsilon = 26$ %, elle donnerait 54 600 MPa, absurde. De même, $A$ n'est pas un allongement élastique : c'est la déformation permanente après rupture.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le procès-verbal d'essai d'une éprouvette plate

**Difficulté : 1/5**

**Énoncé.** Un fournisseur livre des tôles de 5 mm d'épaisseur. Le laboratoire découpe une éprouvette plate de largeur 20 mm et trace deux repères distants de $L_0 = 80$ mm. La machine relève $F_e = 27\,500$ N et $F_m = 43\,000$ N ; après rupture, les repères sont distants de $L_u = 99{,}2$ mm.

La commande exige $R_e \geq 275$ MPa, $R_m$ entre 410 et 560 MPa et $A \geq 21$ %.

1. Calculer la section initiale $S_0$.
2. Calculer $R_e$, $R_m$ et $A$.
3. La tôle est-elle conforme à la commande ?

**Solution**

1. **Section.** L'éprouvette est un rectangle : $S_0 = 20 \times 5 = 100$ mm².
2. **Caractéristiques.** $R_e = 27\,500 / 100 = 275$ MPa ; $R_m = 43\,000 / 100 = 430$ MPa ; $A = (99{,}2 - 80) / 80 \times 100 = 24$ %.
3. **Conformité.** $275 \geq 275$, $410 \leq 430 \leq 560$ et $24 \geq 21$ : la tôle est **conforme**, tout juste pour $R_e$.

::: demonstration

**Données.** Section 20 mm × 5 mm ; $L_0 = 80$ mm ; $F_e = 27\,500$ N ; $F_m = 43\,000$ N ; $L_u = 99{,}2$ mm.

**On cherche.** $S_0$, $R_e$, $R_m$, $A$, puis la conformité à la commande.

**Raisonnement.** Démonstration directe : on applique les définitions de l'essai de traction, puis on compare chaque valeur à son exigence.

**Étape 1, la section.** Pour un rectangle de largeur $b$ et d'épaisseur $e$ :

$$S_0 = b\,e = 20 \times 5 = 100 \text{ mm}^2$$

**Étape 2, les limites.** On divise chaque force par $S_0$ ; des N divisés par des mm² donnent des MPa :

$$R_e = \frac{F_e}{S_0} = \frac{27\,500}{100} = 275 \text{ MPa} \qquad R_m = \frac{F_m}{S_0} = \frac{43\,000}{100} = 430 \text{ MPa}$$

**Étape 3, l'allongement après rupture.** L'éprouvette a gagné $99{,}2 - 80 = 19{,}2$ mm ; rapporté à $L_0$ :

$$A = \frac{L_u - L_0}{L_0} \times 100 = \frac{19{,}2}{80} \times 100 = 24 \text{ \%}$$

**Conclusion.** $R_e = 275$ MPa, $R_m = 430$ MPa et $A = 24$ % respectent les trois exigences : la tôle est conforme.

:::

```python run
WIDTH = 20  # mm
THICKNESS = 5  # mm
GAUGE_LENGTH = 80  # mm
YIELD_FORCE = 27500  # N
MAX_FORCE = 43000  # N
FINAL_LENGTH = 99.2  # mm
MIN_YIELD = 275  # MPa, required by the order
TENSILE_RANGE = (410, 560)  # MPa, required
MIN_ELONGATION = 21  # %, required


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


area = WIDTH * THICKNESS
yield_strength = YIELD_FORCE / area
tensile_strength = MAX_FORCE / area
elongation = (FINAL_LENGTH - GAUGE_LENGTH) / GAUGE_LENGTH * 100
print(f"S0 = {fr(area)} mm²")
print(f"Re = {fr(yield_strength)} MPa ; Rm = {fr(tensile_strength)} MPa ; A = {fr(elongation)} %")
compliant = (yield_strength >= MIN_YIELD
             and TENSILE_RANGE[0] <= tensile_strength <= TENSILE_RANGE[1]
             and elongation >= MIN_ELONGATION)
print("conforme" if compliant else "non conforme")
```

![Exercice 1 : éprouvette plate de 20 mm × 5 mm, S₀ = 100 mm², repères à L₀ = 80 mm ; résultats Re = 275 MPa (exigé ≥ 275), Rm = 430 MPa (exigé de 410 à 560), A = 24 % (exigé ≥ 21)](img/ess-pv-plate.svg)

**Sur le schéma.**

- **En haut.** L'éprouvette plate, sa section de 20 mm × 5 mm et ses deux repères à 80 mm.
- **Les trois jauges.** Chaque point mesuré tombe dans la zone verte exigée par la commande.
- **Interprétation.** $R_e$ est pile sur la limite basse : la tôle est conforme, sans aucune marge sur la limite d'élasticité.

## Exercice 2 — Lire E et Re sur un essai d'aluminium

**Difficulté : 2/5**

Une éprouvette ronde en aluminium 6060 T6 ($d_0 = 10$ mm, donc $S_0 = 78{,}54$ mm² ; $L_0 = 50$ mm) est essayée en traction. L'extensomètre donne :

| $F$ (kN) | 2 | 4 | 6 | 8 | 10 | 11 | 11,8 | 12,2 |
|---|---|---|---|---|---|---|---|---|
| $\Delta L$ (mm) | 0,018 | 0,037 | 0,054 | 0,073 | 0,095 | 0,125 | 0,211 | 0,312 |

1. Calculer $\sigma$ et $\varepsilon$ pour chaque ligne.
2. Estimer $E$ par la pente de la droite des moindres carrés passant par l'origine, sur les 4 premiers points.
3. La courbe n'a pas de palier : estimer la limite conventionnelle $R_{p0,2}$.

**Solution**

1. **Contraintes et déformations.** $\sigma = F / S_0$ avec $F$ en N, $\varepsilon = \Delta L / L_0$. Par exemple pour 8 kN : $\sigma = 8\,000 / 78{,}54 \approx 101{,}86$ MPa et $\varepsilon = 0{,}073 / 50 = 0{,}00146$.

   | $F$ (kN) | 2 | 4 | 6 | 8 | 10 | 11 | 11,8 | 12,2 |
   |---|---|---|---|---|---|---|---|---|
   | $\sigma$ (MPa) | 25,46 | 50,93 | 76,39 | 101,86 | 127,32 | 140,06 | 150,24 | 155,34 |
   | $\varepsilon$ (%) | 0,036 | 0,074 | 0,108 | 0,146 | 0,190 | 0,250 | 0,422 | 0,624 |

2. **Module d'Young.** Sur les 4 premiers points, $\sigma / \varepsilon$ reste voisin de 70 000 MPa. La pente des moindres carrés par l'origine donne $E \approx 69\,950$ MPa, soit 70 000 MPa environ : la valeur usuelle de l'aluminium.

3. **Limite conventionnelle.** La déformation permanente est $\varepsilon_p = \varepsilon - \sigma / E$. Elle vaut 0,050 % à 11 kN et 0,207 % à 11,8 kN : 0,2 % est atteint entre les deux. L'interpolation donne $R_{p0,2} \approx 150$ MPa.

::: demonstration

**Données.** $S_0 = 78{,}54$ mm², $L_0 = 50$ mm ; les 8 mesures $(F_i, \Delta L_i)$ du tableau.

**On cherche.** $E$ et $R_{p0,2}$.

**Raisonnement.** Démonstration directe : on passe des mesures à $(\sigma_i, \varepsilon_i)$, la droite des moindres carrés par l'origine donne $E$, puis la déformation permanente donne $R_{p0,2}$.

**Étape 1, les points $(\sigma_i, \varepsilon_i)$.** On divise chaque force par $S_0$ et chaque allongement par $L_0$ ; pour le 4e point :

$$\sigma_4 = \frac{F_4}{S_0} = \frac{8\,000}{78{,}54} \approx 101{,}86 \text{ MPa}$$

Et sa déformation :

$$\varepsilon_4 = \frac{\Delta L_4}{L_0} = \frac{0{,}073}{50} = 0{,}00146$$

**Étape 2, la pente des moindres carrés.** La droite $\sigma = E\,\varepsilon$ qui passe au plus près des 4 premiers points a pour pente :

$$E = \frac{\sum \sigma_i \varepsilon_i}{\sum \varepsilon_i^2}$$

:::: calcul Pente de la droite des moindres carrés par l'origine
- [3] On veut la valeur de $E$ qui rend la somme des écarts au carré $\sum (\sigma_i - E\,\varepsilon_i)^2$ la plus petite possible.
- [4] Cette somme est un polynôme du second degré en $E$, de coefficient $\sum \varepsilon_i^2 > 0$ : son minimum est au sommet, là où sa dérivée par rapport à $E$ s'annule.
- [4] La dérivée vaut $-2 \sum \varepsilon_i (\sigma_i - E\,\varepsilon_i)$ ; elle s'annule pour $\sum \sigma_i \varepsilon_i = E \sum \varepsilon_i^2$.
- [3] On calcule les deux sommes sur les 4 premiers points :

  $$\sum \sigma_i \varepsilon_i = 25{,}46 \times 0{,}00036 + 50{,}93 \times 0{,}00074 + 76{,}39 \times 0{,}00108 + 101{,}86 \times 0{,}00146 \approx 0{,}27808$$

- [3] Et la somme des carrés des déformations :

  $$\sum \varepsilon_i^2 = 0{,}00036^2 + 0{,}00074^2 + 0{,}00108^2 + 0{,}00146^2 \approx 3{,}9752 \times 10^{-6}$$

- [2] On divise :

  $$E = \frac{0{,}27808}{3{,}9752 \times 10^{-6}}$$

- [1] Résultat :

  $$E \approx 69\,950 \text{ MPa}$$

::::

**Étape 3, la déformation permanente.** Sous charge, la déformation est la somme d'une partie élastique $\sigma / E$ et d'une partie permanente $\varepsilon_p$. Pour 11 kN :

$$\varepsilon_p = \varepsilon - \frac{\sigma}{E} = 0{,}00250 - \frac{140{,}06}{69\,950} \approx 0{,}00050$$

Pour 11,8 kN, on fait de même :

$$\varepsilon_p = 0{,}00422 - \frac{150{,}24}{69\,950} \approx 0{,}00207$$

**Étape 4, l'interpolation.** On a $0{,}00050 < 0{,}002 < 0{,}00207$ : on interpole linéairement entre les deux lignes, notées 6 (11 kN) et 7 (11,8 kN) :

$$R_{p0,2} = \sigma_6 + (\sigma_7 - \sigma_6) \times \frac{0{,}002 - \varepsilon_{p6}}{\varepsilon_{p7} - \varepsilon_{p6}}$$

On remplace par les valeurs des étapes 1 et 3 :

$$R_{p0,2} = 140{,}06 + (150{,}24 - 140{,}06) \times \frac{0{,}00200 - 0{,}00050}{0{,}00207 - 0{,}00050}$$

Application numérique :

$$R_{p0,2} \approx 140{,}06 + 10{,}18 \times 0{,}955 \approx 149{,}8 \text{ MPa}$$

**Conclusion.** $E \approx 69\,950$ MPa, soit 70 000 MPa environ, et $R_{p0,2} \approx 150$ MPa.

:::

```python run
import math

s0 = math.pi * 10 ** 2 / 4
l0 = 50
forces = [2000, 4000, 6000, 8000, 10000, 11000, 11800, 12200]
elongations = [0.018, 0.037, 0.054, 0.073, 0.095, 0.125, 0.211, 0.312]
sigma = [f / s0 for f in forces]
eps = [d / l0 for d in elongations]
young = sum(s * e for s, e in zip(sigma[:4], eps[:4])) / sum(e * e for e in eps[:4])
print("E =", int(round(young, -1)), "MPa")
plastic = [e - s / young for s, e in zip(sigma, eps)]
i = next(k for k, p in enumerate(plastic) if p >= 0.002) - 1
rp = sigma[i] + (sigma[i + 1] - sigma[i]) * (0.002 - plastic[i]) / (plastic[i + 1] - plastic[i])
print("Rp0,2 =", round(rp, 1), "MPa")
```

![Essai sur l'éprouvette en aluminium : les 8 points mesurés (σ, ε) ; la droite de Hooke ajustée sur les 4 premiers points, de pente E ≈ 69 950 MPa ; la parallèle décalée de 0,2 % coupe la courbe à Rp0,2 ≈ 150 MPa](img/ess-graphe-ex1.svg)

**Sur le graphe.**

- **Points orange.** Les 4 premiers sont alignés avec l'origine ; ensuite la courbe s'incline sans palier.
- **Droite bleue.** La droite de Hooke ajustée, de pente $E \approx 69\,950$ MPa.
- **Tirets verts.** La même droite décalée de 0,2 % ; elle coupe la courbe des mesures à $R_{p0,2} \approx 150$ MPa.
- **Interprétation.** Sans palier, on lit la limite d'élasticité avec cette construction de la norme NF EN ISO 6892-1.

## Exercice 3 — Mesurer le coefficient de Poisson

**Difficulté : 3/5**

Une barre en S235 de diamètre $d_0 = 20$ mm porte deux extensomètres : un longitudinal, sur $L_0 = 100$ mm, et un diamétral. On relève :

| $F$ (kN) | 15 | 30 | 45 | 60 |
|---|---|---|---|---|
| $\Delta L$ (mm) | 0,023 | 0,045 | 0,068 | 0,091 |
| $\Delta d$ (mm) | −0,0014 | −0,0027 | −0,0041 | −0,0055 |

1. À 60 kN, calculer $\sigma$ et $\varepsilon$, puis vérifier le module d'Young.
2. Calculer $\varepsilon_t$ et $\nu$ à 60 kN.
3. Les quatre mesures donnent-elles le même $\nu$ ?

**Solution**

1. **Contrainte et déformation.** $S_0 = \pi \times 20^2 / 4 \approx 314{,}16$ mm², $\sigma = 60\,000 / 314{,}16 \approx 190{,}99$ MPa, sous $R_e = 235$ MPa : on est dans le domaine élastique. $\varepsilon = 0{,}091 / 100 = 0{,}00091$ et $E = \sigma / \varepsilon \approx 209\,900$ MPa.
2. **Coefficient de Poisson.** $\varepsilon_t = -0{,}0055 / 20 = -0{,}000275$ et $\nu = 0{,}000275 / 0{,}00091 \approx 0{,}302$, soit 0,3.
3. **Toutes les mesures.** Les rapports valent 0,304 ; 0,300 ; 0,301 ; 0,302 : les points sont alignés sur la droite $\varepsilon_t = -0{,}3\,\varepsilon$.

::: demonstration

**Données.** $d_0 = 20$ mm, $L_0 = 100$ mm ; à 60 kN, $\Delta L = 0{,}091$ mm et $\Delta d = -0{,}0055$ mm.

**On cherche.** $\sigma$, $\varepsilon$, $E$, $\varepsilon_t$ et $\nu$.

**Raisonnement.** Démonstration directe : les définitions de $\sigma$, $\varepsilon$ et $\varepsilon_t$, puis la loi de Hooke et la définition de $\nu$.

**Étape 1, la contrainte.** La section du rond :

$$S_0 = \frac{\pi d_0^2}{4} = \frac{\pi \times 20^2}{4} \approx 314{,}16 \text{ mm}^2$$

On divise la force par la section :

$$\sigma = \frac{F}{S_0} = \frac{60\,000}{314{,}16} \approx 190{,}99 \text{ MPa}$$

Or $190{,}99 < 235$ : la barre est dans le domaine élastique, la loi de Hooke s'applique.

**Étape 2, les deux déformations.** On divise chaque variation par sa longueur de départ :

$$\varepsilon = \frac{\Delta L}{L_0} = \frac{0{,}091}{100} = 0{,}00091$$

Et en travers :

$$\varepsilon_t = \frac{\Delta d}{d_0} = \frac{-0{,}0055}{20} = -0{,}000275$$

**Étape 3, le module d'Young et le coefficient de Poisson.**

:::: calcul Module d'Young et coefficient de Poisson à 60 kN
- [3] La loi de Hooke $\sigma = E\,\varepsilon$ donne $E$ en divisant par $\varepsilon$, qui est non nul.
- [4] On divise les deux membres de $\sigma = E\,\varepsilon$ par $\varepsilon = 0{,}00091 \neq 0$ :

  $$E = \frac{\sigma}{\varepsilon} = \frac{190{,}99}{0{,}00091} \approx 209\,900 \text{ MPa}$$

- [3] La définition de $\nu$ est $\nu = -\varepsilon_t / \varepsilon$.
- [4] Le signe moins rend $\nu$ positif, car $\varepsilon_t < 0$ en traction :

  $$\nu = -\frac{-0{,}000275}{0{,}00091}$$

- [1] Résultat :

  $$\nu \approx 0{,}302$$

::::

**Étape 4, les autres mesures.** Pour 15 kN, $\varepsilon = 0{,}00023$ et $\varepsilon_t = -0{,}00007$ :

$$\nu = -\frac{\varepsilon_t}{\varepsilon} = \frac{0{,}00007}{0{,}00023} \approx 0{,}304$$

Pour 30 et 45 kN, le même calcul donne 0,300 et 0,301.

**Conclusion.** $\sigma \approx 191$ MPa, $\varepsilon = 0{,}091$ %, $E \approx 210\,000$ MPa et $\nu \approx 0{,}3$, la même valeur pour les quatre mesures.

:::

```python run
import math

s0 = math.pi * 20 ** 2 / 4
forces = [15000, 30000, 45000, 60000]
d_length = [0.023, 0.045, 0.068, 0.091]
d_diam = [-0.0014, -0.0027, -0.0041, -0.0055]
for f, dl, dd in zip(forces, d_length, d_diam):
    eps = dl / 100
    eps_t = dd / 20
    print(f"F = {f // 1000} kN : sigma = {f / s0:.2f} MPa, E = {f / s0 / eps:.0f} MPa, nu = {-eps_t / eps:.3f}")
```

![Barre en S235 de diamètre 20 mm : déformation transversale εt en fonction de la déformation ε pour F = 15, 30, 45 et 60 kN ; les 4 points sont sur la droite εt = −0,3 ε ; à 60 kN, ε = 0,091 % et εt = −0,0275 %](img/ess-graphe-ex2.svg)

**Sur le graphe.**

- **Points orange.** Les quatre mesures, de 15 à 60 kN.
- **Droite bleue.** $\varepsilon_t = -0{,}3\,\varepsilon$ : une droite par l'origine, de pente $-\nu$.
- **Lecture.** À 60 kN, $\varepsilon = 0{,}091$ % et $\varepsilon_t = -0{,}0275$ %.
- **Interprétation.** Les points sont sur la droite : $\nu$ est bien une constante du matériau, 0,3 pour l'acier.

## Exercice 4 — Le tirant d'une passerelle : contrainte, allongement et marge

**Difficulté : 3/5**

**Énoncé.** Une passerelle d'atelier est suspendue par des tirants ronds en S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa, $\nu = 0{,}3$). Chaque tirant mesure $L = 3{,}2$ m, a un diamètre $d = 16$ mm et porte $F = 25$ kN en traction.

1. Calculer la contrainte $\sigma$ dans le tirant.
2. Calculer sa déformation, son allongement $\Delta L$ et la variation de son diamètre.
3. Quel coefficient de sécurité le tirant a-t-il réellement par rapport à $R_e$ ?

**Solution**

1. **Contrainte.** $S = \pi \times 16^2 / 4 \approx 201{,}06$ mm², donc $\sigma = 25\,000 / 201{,}06 \approx 124{,}3$ MPa.
2. **Déformations.** $\varepsilon = \sigma / E \approx 0{,}000592$ ; $\Delta L = \varepsilon\,L \approx 1{,}89$ mm ; $\varepsilon_t = -\nu\,\varepsilon \approx -0{,}000178$, donc $\Delta d \approx -0{,}0028$ mm.
3. **Marge.** $s = R_e / \sigma = 235 / 124{,}3 \approx 1{,}89$ : le tirant pourrait porter environ 1,9 fois sa charge avant de quitter le domaine élastique.

::: demonstration

**Données.** $d = 16$ mm ; $L = 3\,200$ mm ; $F = 25\,000$ N ; $R_e = 235$ MPa ; $E = 210\,000$ MPa ; $\nu = 0{,}3$.

**On cherche.** $\sigma$, $\varepsilon$, $\Delta L$, $\Delta d$ et le coefficient de sécurité réel $s$.

**Raisonnement.** Démonstration directe : la définition de la contrainte, la loi de Hooke (valable car $\sigma < R_e$), le coefficient de Poisson, puis le rapport de $R_e$ à $\sigma$.

**Étape 1, la contrainte.** Section du rond, puis division :

$$S = \frac{\pi d^2}{4} \approx 201{,}06 \text{ mm}^2$$

Ainsi $\sigma = F / S \approx 124{,}3$ MPa, sous $R_e$ : la loi de Hooke s'applique.

**Étape 2, les déformations.**

:::: calcul Allongement et amincissement du tirant
- [3] Loi de Hooke, isolée pour la déformation :

  $$\varepsilon = \frac{\sigma}{E}$$

- [4] $124{,}34 / 210\,000 \approx 0{,}000592$, sans unité, soit 0,0592 %.
- [3] Allongement : $\Delta L = \varepsilon\,L = 0{,}000592 \times 3\,200 \approx 1{,}89$ mm.
- [4] Déformation transversale : $\varepsilon_t = -0{,}3 \times 0{,}000592 \approx -0{,}000178$, puis $\Delta d = \varepsilon_t \times 16 \approx -0{,}0028$ mm.
- [1] Résultat :

  $$\Delta L \approx 1{,}89 \text{ mm} \quad \text{et} \quad \Delta d \approx -0{,}0028 \text{ mm}$$

::::

**Étape 3, la marge.** Le coefficient de sécurité réel compare la limite à la contrainte de service :

$$s = \frac{R_e}{\sigma} = \frac{235}{124{,}3} \approx 1{,}89$$

**Conclusion.** $\sigma \approx 124{,}3$ MPa ; le tirant s'allonge d'environ 1,89 mm et perd 2,8 µm de diamètre ; son coefficient de sécurité réel vaut environ 1,89.

:::

```python run
from math import pi

DIAMETER = 16  # mm
LENGTH = 3200  # mm
FORCE = 25000  # N
YIELD_STRENGTH = 235  # MPa
YOUNG_MODULUS = 210000  # MPa
POISSON_RATIO = 0.3


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


area = pi * DIAMETER**2 / 4
stress = FORCE / area
strain = stress / YOUNG_MODULUS
elongation = strain * LENGTH
diameter_change = -POISSON_RATIO * strain * DIAMETER
print(f"S = {fr(area)} mm² ; σ = {fr(stress, 1)} MPa")
print(f"ε = {fr(strain, 6)} ; ΔL = {fr(elongation)} mm ; Δd = {fr(diameter_change, 4)} mm")
print(f"s = Re / σ = {fr(YIELD_STRENGTH / stress)}")
```

![Exercice 4 : allongement ΔL = F L / (E S) du tirant de Ø 16 mm et 3,2 m en fonction de la force, droite jusqu'à Fe ≈ 47 250 N ; à 25 kN, ΔL ≈ 1,89 mm ; coefficient de sécurité réel ≈ 1,89](img/ess-tirant-passerelle.svg)

**Sur le graphe.**

- **Droite bleue.** L'allongement est proportionnel à la force tant que $\sigma \leq R_e$, soit jusqu'à $F_e = R_e\,S \approx 47\,250$ N.
- **Point rouge.** En service, 25 kN donnent 1,89 mm : à peine plus de la moitié du chemin vers $F_e$.
- **Interprétation.** Le rapport $47\,250 / 25\,000 \approx 1{,}89$ se lit sur l'axe des forces : c'est le coefficient de sécurité réel.

## Exercice 5 — La tringle acier et aluminium : allongement limité

**Difficulté : 4/5**

**Énoncé.** Une tringle de commande est faite de deux tronçons vissés bout à bout : 300 mm d'acier de Ø 12 mm ($E = 210\,000$ MPa), puis 500 mm d'aluminium de Ø 16 mm ($E = 70\,000$ MPa). Elle transmet $F = 8\,000$ N en traction. Pour la précision du réglage, son allongement total ne doit pas dépasser 0,3 mm.

1. Calculer la contrainte dans chaque tronçon.
2. Calculer l'allongement de chaque tronçon, puis l'allongement total. Le cahier des charges est-il tenu ?
3. On ne change que le diamètre de l'aluminium, choisi parmi Ø 16, 18, 20 et 22 mm. Lequel retenir ?

**Solution**

1. **Contraintes.** Même force dans les deux tronçons : $\sigma_1 = 8\,000 / 113{,}10 \approx 70{,}7$ MPa (acier), $\sigma_2 = 8\,000 / 201{,}06 \approx 39{,}8$ MPa (aluminium).
2. **Allongements.** $\Delta L_1 = \sigma_1 L_1 / E_1 \approx 0{,}101$ mm ; $\Delta L_2 = \sigma_2 L_2 / E_2 \approx 0{,}284$ mm ; total $\approx 0{,}385$ mm, plus que 0,3 mm : **non tenu**.
3. **Diamètre.** L'aluminium ne doit pas dépasser $0{,}3 - 0{,}101 \approx 0{,}199$ mm, d'où $S_2 \geq 287{,}2$ mm² et $d_2 \geq 19{,}12$ mm : on retient **Ø 20 mm**, qui donne un total $\approx 0{,}283$ mm.

::: demonstration

**Données.** Acier : $L_1 = 300$ mm, $d_1 = 12$ mm, $E_1 = 210\,000$ MPa. Aluminium : $L_2 = 500$ mm, $d_2 = 16$ mm, $E_2 = 70\,000$ MPa. $F = 8\,000$ N ; allongement admis 0,3 mm.

**On cherche.** $\sigma_1$, $\sigma_2$, l'allongement total, puis le plus petit diamètre d'aluminium qui tient les 0,3 mm.

**Raisonnement.** Démonstration directe : la coupure dans chaque tronçon donne $N = F$ ; on applique la loi de Hooke tronçon par tronçon, on additionne, puis on isole la section inconnue.

**Étape 1, les contraintes.** $S_1 = \pi \times 12^2 / 4 \approx 113{,}10$ mm² et $S_2 \approx 201{,}06$ mm², d'où $\sigma_1 \approx 70{,}7$ MPa et $\sigma_2 \approx 39{,}8$ MPa.

**Étape 2, les allongements.** Pour un tronçon, $\Delta L = \varepsilon\,L$ et $\varepsilon = \sigma / E$ ; les deux tronçons s'allongent l'un après l'autre :

$$\Delta L = \frac{\sigma_1 L_1}{E_1} + \frac{\sigma_2 L_2}{E_2}$$

:::: calcul Allongement total puis diamètre minimal
- [3] Acier : $70{,}74 \times 300 / 210\,000 \approx 0{,}101$ mm ; aluminium : $39{,}79 \times 500 / 70\,000 \approx 0{,}284$ mm.
- [4] Somme : $0{,}101 + 0{,}284 \approx 0{,}385$ mm, au-dessus de 0,3 mm.
- [3] Part laissée à l'aluminium : $0{,}3 - 0{,}101 \approx 0{,}199$ mm. On isole sa contrainte :

  $$\sigma_2 \leq \frac{0{,}199 \times E_2}{L_2} \approx 27{,}85 \text{ MPa}$$

- [4] Section : $S_2 \geq 8\,000 / 27{,}85 \approx 287{,}2$ mm² ; diamètre : $d_2 \geq \sqrt{4 \times 287{,}2 / \pi} \approx 19{,}12$ mm.
- [4] Avec Ø 20 : $S_2 \approx 314{,}16$ mm², $\sigma_2 \approx 25{,}5$ MPa, $\Delta L_2 \approx 0{,}182$ mm.
- [1] Résultat, avec l'aluminium de Ø 20 mm :

  $$\Delta L \approx 0{,}101 + 0{,}182 \approx 0{,}283 \text{ mm} \leq 0{,}3 \text{ mm}$$

::::

**Conclusion.** Avec Ø 16, la tringle s'allonge d'environ 0,385 mm, trop ; avec un aluminium de Ø 20 mm, d'environ 0,283 mm, sous la limite de 0,3 mm.

:::

```python run
from math import pi, sqrt

FORCE = 8000  # N
STEEL_LENGTH, STEEL_DIAMETER, STEEL_MODULUS = 300, 12, 210000  # mm, mm, MPa
ALU_LENGTH, ALU_MODULUS = 500, 70000  # mm, MPa
ALLOWED_ELONGATION = 0.3  # mm
ALU_DIAMETERS = (16, 18, 20, 22)  # mm


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def elongation(length, diameter, modulus):
    return FORCE / (pi * diameter**2 / 4) * length / modulus


steel = elongation(STEEL_LENGTH, STEEL_DIAMETER, STEEL_MODULUS)
print(f"acier : ΔL1 = {fr(steel)} mm")
for diameter in ALU_DIAMETERS:
    total = steel + elongation(ALU_LENGTH, diameter, ALU_MODULUS)
    verdict = "tenu" if total <= ALLOWED_ELONGATION else "trop"
    print(f"aluminium Ø {diameter} : total = {fr(total)} mm, {verdict}")
max_alu_stress = (ALLOWED_ELONGATION - steel) * ALU_MODULUS / ALU_LENGTH
min_diameter = sqrt(4 * FORCE / max_alu_stress / pi)
print(f"diamètre minimal de l'aluminium : {fr(min_diameter, 2)} mm")
```

![Exercice 5 : allongement total de la tringle selon le diamètre de l'aluminium ; part de l'acier ≈ 0,101 mm ; total ≈ 0,385 mm pour Ø 16, ≈ 0,326 mm pour Ø 18, ≈ 0,283 mm pour Ø 20, ≈ 0,251 mm pour Ø 22 ; limite 0,3 mm](img/ess-tringle.svg)

**Sur le graphe.**

- **Barres.** La part grise de l'acier, 0,101 mm, ne change pas ; la part bleue de l'aluminium baisse comme $1/d_2^2$.
- **Trait rouge.** La limite de 0,3 mm : Ø 16 et Ø 18 la dépassent, Ø 20 et Ø 22 restent dessous.
- **Interprétation.** Ø 20 est le plus petit diamètre qui tient la limite : l'aluminium, trois fois plus souple que l'acier, impose sa section.

## Exercice 6 — Choisir le matériau de la tige de suspension

**Difficulté : 4/5**

**Énoncé.** Au bout de la flèche de la potence d'atelier, le palan est accroché par une tige verticale de longueur $L = 400$ mm. Elle porte la charge maximale, 500 kg : elle est tendue par $F = 500 \times 9{,}81 = 4\,905$ N. On prend $s = 3$.

On compare trois matériaux :

- acier S235 : $R_e = 235$ MPa, $E = 210\,000$ MPa ;
- acier C45 à l'état normalisé : $R_e \approx 340$ MPa, $E = 210\,000$ MPa ;
- aluminium 6060 T6 : $R_{p0,2} \approx 150$ MPa, valeur typique des barres filées, $E \approx 70\,000$ MPa.

Ces limites sont des valeurs typiques, à vérifier sur le certificat de la matière livrée. Pour le C45, 340 MPa est le minimum de l'ancienne norme EN 10083-2 pour un rond de diamètre au plus 16 mm, relevé sur la fiche d'un aciériste (voir Ressources et liens). La norme en vigueur est la NF EN ISO 683-1.

![La potence d'atelier : au bout de la flèche, une tige de suspension verticale de 400 mm porte le palan et la charge de 500 kg ; zoom : tige de section S inconnue, tendue par F = 4 905 N](img/ess-montage.svg)

1. Calculer la résistance pratique et la section minimale de la tige pour chaque matériau.
2. Calculer l'allongement de la tige à cette section minimale.
3. Quel matériau choisir ?

**Solution**

1. **Sections minimales.** $R_{pe} = R_e / 3$ et $S_{\min} = F / R_{pe}$ :
   - S235 : $R_{pe} \approx 78{,}33$ MPa, $S_{\min} \approx 62{,}62$ mm², diamètre 8,93 mm ;
   - C45 : $R_{pe} \approx 113{,}33$ MPa, $S_{\min} \approx 43{,}28$ mm², diamètre 7,42 mm ;
   - 6060 T6 : $R_{pe} = 50$ MPa, $S_{\min} \approx 98{,}10$ mm², diamètre 11,18 mm.
2. **Allongements.** À la section minimale, $\sigma = R_{pe}$, donc $\Delta L = R_{pe} L / E$ : 0,149 mm pour le S235, 0,216 mm pour le C45, 0,286 mm pour l'aluminium.
3. **Choix.** Le C45 donne la tige la plus fine, mais il coûte plus cher et n'est pas plus raide (même $E$). L'aluminium demande la plus grosse section et s'allonge le plus. On retient un **rond de S235 de 10 mm**, le même acier que la potence.

::: demonstration

**Données.** $F = 4\,905$ N, $L = 400$ mm, $s = 3$ ; S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), C45 ($R_e = 340$ MPa, $E = 210\,000$ MPa), 6060 T6 ($R_{p0,2} = 150$ MPa, qui tient lieu de $R_e$ ; $E = 70\,000$ MPa).

**On cherche.** $S_{\min}$ et $\Delta L$ pour chaque matériau, puis le choix.

**Raisonnement.** Démonstration directe : la condition de résistance $\sigma \leq R_{pe}$ donne la section minimale, puis la loi de Hooke donne l'allongement.

**Étape 1, la résistance pratique.** Pour le S235 :

$$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}33 \text{ MPa}$$

**Étape 2, la section minimale.** La tige est tendue par $F$, donc $\sigma = F / S$ et la condition de résistance s'écrit :

$$\frac{F}{S} \leq R_{pe}$$

:::: calcul Section minimale et allongement de la tige en S235
- [3] On isole $S$ dans l'inégalité $F / S \leq R_{pe}$.
- [4] On multiplie les deux membres par $S > 0$ : le sens de l'inégalité ne change pas, $F \leq R_{pe}\,S$.
- [4] On divise par $R_{pe} > 0$ : le sens ne change pas, $S \geq F / R_{pe}$.
- [2] Application numérique pour le S235 :

  $$S_{\min} = \frac{F}{R_{pe}} = \frac{4\,905}{78{,}33} \approx 62{,}62 \text{ mm}^2$$

- [3] À cette section, $\sigma = R_{pe}$ ; la loi de Hooke donne $\varepsilon = \sigma / E$, et $\Delta L = \varepsilon\,L$.
- [4] On regroupe : $\Delta L = R_{pe}\,L / E$, avec $R_{pe}$ en MPa, $L$ en mm et $E$ en MPa, donc $\Delta L$ en mm.
- [1] Résultat :

  $$\Delta L = \frac{R_{pe}\,L}{E} = \frac{78{,}33 \times 400}{210\,000} \approx 0{,}149 \text{ mm}$$

::::

**Étape 3, les deux autres matériaux.** Même calcul pour le C45, avec $R_{pe} = 340 / 3 \approx 113{,}33$ MPa :

$$S_{\min} = \frac{F}{R_{pe}} = \frac{4\,905}{113{,}33} \approx 43{,}28 \text{ mm}^2$$

Son allongement, avec le même $E$ :

$$\Delta L = \frac{R_{pe}\,L}{E} = \frac{113{,}33 \times 400}{210\,000} \approx 0{,}216 \text{ mm}$$

Pour l'aluminium, on prend $R_{p0,2}$ à la place de $R_e$, donc $R_{pe} = 150 / 3 = 50$ MPa :

$$S_{\min} = \frac{F}{R_{pe}} = \frac{4\,905}{50} \approx 98{,}10 \text{ mm}^2$$

Et, avec $E = 70\,000$ MPa :

$$\Delta L = \frac{R_{pe}\,L}{E} = \frac{50 \times 400}{70\,000} \approx 0{,}286 \text{ mm}$$

**Étape 4, la vérification du rond choisi.** Un rond de S235 de 10 mm a $S = 78{,}54$ mm², plus que 62,62 mm² :

$$\sigma = \frac{F}{S} = \frac{4\,905}{78{,}54} \approx 62{,}45 \text{ MPa} \leq 78{,}33 \text{ MPa}$$

**Conclusion.** Sections minimales : 62,62 mm² (S235), 43,28 mm² (C45), 98,10 mm² (6060 T6) ; allongements : 0,149 mm, 0,216 mm, 0,286 mm. On retient un rond de S235 de 10 mm, à 62,45 MPa.

:::

```python run
import math

force, safety, length = 4905, 3, 400
materials = {"S235": (235, 210000), "C45": (340, 210000), "6060 T6": (150, 70000)}
for name, (re, young) in materials.items():
    rpe = re / safety
    s_min = force / rpe
    d_min = math.sqrt(4 * s_min / math.pi)
    print(f"{name} : Rpe = {rpe:.2f} MPa, Smin = {s_min:.2f} mm², dmin = {d_min:.2f} mm, dL = {rpe * length / young:.3f} mm")
print(f"rond S235 de 10 mm : sigma = {force / (math.pi * 25):.2f} MPa")
```

![Tige de suspension de 400 mm, F = 4 905 N, s = 3 : section minimale 62,62 mm² (S235), 43,28 mm² (C45), 98,1 mm² (aluminium 6060 T6) ; allongement de la tige à cette section 0,149 mm, 0,216 mm, 0,286 mm](img/ess-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau de gauche.** Plus $R_e$ est grand, plus la section minimale est petite : le C45 l'emporte, l'aluminium demande 98,1 mm².
- **Panneau de droite.** L'allongement vaut $R_{pe} L / E$ : le C45, plus chargé, s'allonge plus que le S235 ; l'aluminium, 3 fois moins raide, s'allonge le plus.
- **Interprétation.** Une tige plus résistante n'est pas plus raide : $E$ est le même pour tous les aciers.

**Décision : on retient un rond de S235 de 10 mm (62,45 MPa sous 78,33 MPa admissibles, 0,12 mm d'allongement), le même acier que la potence ; le C45 ne ferait gagner que 1,5 mm de diamètre.**

## Exercice 7 — Réceptionner un lot de S355 et choisir le tirant (exercice pivot : valeur caractéristique, puis section)

**Difficulté : 5/5**

**Énoncé.** Une mezzanine est suspendue par des tirants ronds de $L = 2{,}5$ m, articulés à leurs deux bouts ; chacun porte $N = 60$ kN en traction. Les ronds viennent d'un lot d'acier S355, dont la limite nominale vaut 355 MPa. Avant de les monter, le laboratoire essaie six éprouvettes du lot.

| Éprouvette | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $R_e$ (MPa) | 362 | 351 | 368 | 347 | 359 | 365 |

Le bureau d'études calcule avec la **valeur caractéristique** du lot, $R_{e,k} = \bar{x} - 1{,}645\,s$, si elle est plus faible que la valeur nominale. Il prend un coefficient de sécurité de 1,5 et limite l'allongement du tirant à 3 mm. Le magasin a des ronds de Ø 16, 18, 20 et 22 mm ; $E = 210\,000$ MPa.

![Exercice 7 : limites d'élasticité Re des six éprouvettes du lot (362, 351, 368, 347, 359 et 365 MPa) ; deux sont sous la valeur nominale du S355, 355 MPa](img/ess-lot-s355.svg)

**Rappel.** [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : l'écart type estimé d'un échantillon de $n$ valeurs se calcule en divisant la somme des carrés des écarts à la moyenne par $n - 1$.

**Rappel.** [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : si $R_e$ suit une loi normale, 5 % des valeurs seulement tombent sous la moyenne moins 1,645 écart type.

1. Calculer la moyenne $\bar{x}$ et l'écart type estimé $s$ du lot, puis $R_{e,k}$. Quelle limite retenir ?
2. En déduire la résistance pratique et la section minimale du tirant.
3. Choisir le diamètre, puis vérifier l'allongement.
4. Quel diamètre aurait-on pris avec la seule valeur nominale ? Conclure.

**Solution**

1. **Lot.** $\bar{x} = 2\,152 / 6 \approx 358{,}67$ MPa et $s \approx 8{,}165$ MPa, d'où $R_{e,k} \approx 345{,}2$ MPa. C'est moins que 355 MPa : on retient **345,2 MPa**.
2. **Section.** $R_{pe} = 345{,}2 / 1{,}5 \approx 230{,}2$ MPa ; $S_{\min} = 60\,000 / 230{,}2 \approx 260{,}7$ mm², soit $d \geq 18{,}22$ mm.
3. **Diamètre.** Ø 18 est trop juste ; **Ø 20** : $\sigma \approx 191{,}0$ MPa, et $\Delta L = \sigma L / E \approx 2{,}27$ mm, sous les 3 mm.
4. **Valeur nominale.** Avec 355 MPa, $R_{pe} \approx 236{,}7$ MPa et $d \geq 17{,}97$ mm : on aurait pris Ø 18, à $\sigma \approx 235{,}8$ MPa, au-dessus des 230,2 MPa que ce lot permet.

**Décision : tirants en rond de Ø 20 mm ; avec ce lot, ils travaillent à ≈ 191,0 MPa pour 230,2 MPa admis et s'allongent d'environ 2,27 mm. Le Ø 18, suffisant sur le papier avec la valeur nominale, ne l'est pas avec la valeur caractéristique mesurée.**

::: demonstration

**Données.** Six valeurs de $R_e$ : 362, 351, 368, 347, 359, 365 MPa ; $R_{e,\text{nom}} = 355$ MPa ; $N = 60\,000$ N ; $L = 2\,500$ mm ; coefficient de sécurité 1,5 ; $E = 210\,000$ MPa ; allongement admis 3 mm.

**On cherche.** $\bar{x}$, $s$, $R_{e,k}$, la section minimale, le diamètre et l'allongement.

**Raisonnement.** Démonstration directe : on estime la valeur caractéristique du lot par la statistique, on applique la condition de résistance $\sigma \leq R_{pe}$, puis la loi de Hooke pour l'allongement.

**Étape 1, la moyenne et l'écart type.**

:::: calcul Valeur caractéristique du lot
- [3] Moyenne des six valeurs :

  $$\bar{x} = \frac{362 + 351 + 368 + 347 + 359 + 365}{6} = \frac{2\,152}{6} \approx 358{,}67 \text{ MPa}$$

- [4] Écarts à la moyenne : 3,33 ; −7,67 ; 9,33 ; −11,67 ; 0,33 ; 6,33. Somme de leurs carrés : $\approx 333{,}33$.
- [3] Écart type estimé, en divisant par $n - 1 = 5$ :

  $$s = \sqrt{\frac{333{,}33}{5}} \approx 8{,}165 \text{ MPa}$$

- [4] $1{,}645 \times 8{,}165 \approx 13{,}43$, puis $358{,}67 - 13{,}43 \approx 345{,}24$.
- [1] Résultat, plus faible que 355 MPa :

  $$R_{e,k} \approx 345{,}2 \text{ MPa}$$

::::

**Étape 2, la section minimale.** La condition $N / S \leq R_{pe}$ donne $S \geq N / R_{pe}$ :

$$R_{pe} = \frac{R_{e,k}}{1{,}5} \approx 230{,}2 \text{ MPa}$$

Ainsi $S \geq 60\,000 / 230{,}16 \approx 260{,}7$ mm², et $d \geq \sqrt{4 S / \pi} \approx 18{,}22$ mm.

**Étape 3, le diamètre et l'allongement.** Ø 18 : $S \approx 254{,}5$ mm², $\sigma \approx 235{,}8$ MPa, trop. Ø 20 : $S \approx 314{,}16$ mm², $\sigma \approx 191{,}0$ MPa, et la loi de Hooke donne $\Delta L = \sigma L / E \approx 191{,}0 \times 2\,500 / 210\,000 \approx 2{,}27$ mm.

**Conclusion.** Le lot a une valeur caractéristique de ≈ 345,2 MPa, sous la valeur nominale ; il impose des tirants de Ø 20 mm, à ≈ 191,0 MPa et ≈ 2,27 mm d'allongement.

:::

```python run
from math import pi, sqrt
from statistics import mean, stdev

YIELD_TESTS = (362, 351, 368, 347, 359, 365)  # MPa
NOMINAL_YIELD = 355  # MPa, S355
FRACTILE_FACTOR = 1.645  # 5 % fractile of the normal law
SAFETY_FACTOR = 1.5
TIE_FORCE = 60000  # N
TIE_LENGTH = 2500  # mm
YOUNG_MODULUS = 210000  # MPa
ALLOWED_ELONGATION = 3  # mm
STOCK_DIAMETERS = (16, 18, 20, 22)  # mm


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


average = mean(YIELD_TESTS)
deviation = stdev(YIELD_TESTS)  # divides by n - 1
characteristic = average - FRACTILE_FACTOR * deviation
design_yield = min(characteristic, NOMINAL_YIELD)
allowed_stress = design_yield / SAFETY_FACTOR
print(f"moyenne = {fr(average, 2)} MPa ; s = {fr(deviation, 3)} MPa ; Re,k = {fr(characteristic)} MPa")
print(f"Rpe = {fr(allowed_stress)} MPa ; d min = {fr(sqrt(4 * TIE_FORCE / allowed_stress / pi), 2)} mm")
for diameter in STOCK_DIAMETERS:
    stress = TIE_FORCE / (pi * diameter**2 / 4)
    elongation = stress * TIE_LENGTH / YOUNG_MODULUS
    ok = stress <= allowed_stress and elongation <= ALLOWED_ELONGATION
    print(f"Ø {diameter} : σ = {fr(stress)} MPa, ΔL = {fr(elongation, 2)} mm, {'retenu' if ok else 'refusé'}")
```

![Exercice 7 : contrainte dans le tirant (N = 60 kN) pour les ronds de Ø 16, 18, 20 et 22 mm : ≈ 298,4, ≈ 235,8, ≈ 191,0 et ≈ 157,8 MPa ; résistance pratique du lot ≈ 230,2 MPa ; avec la valeur nominale, ≈ 236,7 MPa](img/ess-choix-tirant.svg)

**Sur le graphe.**

- **Barres.** La contrainte baisse comme $1/d^2$ : de 298,4 MPa pour Ø 16 à 157,8 MPa pour Ø 22.
- **Trait pointillé gris.** Avec la valeur nominale, $R_{pe} \approx 236{,}7$ MPa : Ø 18 passerait de justesse.
- **Trait rouge.** Avec la valeur caractéristique du lot, $R_{pe} \approx 230{,}2$ MPa : Ø 18 est refusé, Ø 20 est le premier diamètre accepté.
- **Interprétation.** Une valeur nominale n'est pas une garantie : les essais du lot ont fait passer le tirant de Ø 18 à Ø 20.

# Ce qu'il faut retenir

- La contrainte est un effort par unité de surface, en MPa (1 MPa = 1 N/mm²) :
  - $\boldsymbol{\sigma = \dfrac{F}{S_0}}$
- La déformation est un allongement relatif, sans unité :
  - $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$
- La barre s'affine en s'allongeant :
  - $\boldsymbol{\nu = -\dfrac{\varepsilon_t}{\varepsilon}}$
- Dans le domaine élastique, loi de Hooke (module d'Young de l'acier : 210 000 MPa) :
  - $\boldsymbol{\sigma = E\,\varepsilon}$
- L'essai de traction (NF EN ISO 6892-1) donne $E$, $R_e$, $R_m$ et $A$ ; sans palier, on prend $R_{p0,2}$.
- On dimensionne sous $R_e$, avec un coefficient de sécurité :
  - $\boldsymbol{R_{pe} = \dfrac{R_e}{s}}$
  - $\boldsymbol{\sigma \leq R_{pe}}$
- Image mentale : la tige du palan, un ressort très raide qu'on n'utilise qu'au tiers de sa limite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer d'une force à une contrainte | $\sigma = F / S_0$, N et mm² donnent des MPa | Les formules |
| Mesurer une déformation | $\varepsilon = \Delta L / L_0$, sans unité | Les formules |
| Calculer un allongement élastique | $\Delta L = \sigma L_0 / E$ | Exemple travaillé |
| Trouver $E$ sur des mesures | pente de la droite $\sigma(\varepsilon)$ | Exercice 2 |
| Trouver la limite sans palier | $R_{p0,2}$ : parallèle décalée de 0,2 % | Exercice 2 |
| Mesurer le coefficient de Poisson | $\nu = -\varepsilon_t / \varepsilon$ | Exercice 3 |
| Lire $R_e$, $R_m$, $A$ sur un essai | $F_e / S_0$, $F_m / S_0$, $(L_u - L_0) / L_0 \times 100$ | Exercice 1 |
| Chiffrer la marge d'une pièce | $s = R_e / \sigma$ | Exercice 4 |
| Additionner des allongements en série | $\Delta L = \sum \sigma_i L_i / E_i$ | Exercice 5 |
| Dimensionner une pièce tendue | $S \geq F / R_{pe}$, $R_{pe} = R_e / s$ | Exercice 6 |
| Tenir compte des essais d'un lot | $R_{e,k} = \bar{x} - 1{,}645\,s$ si plus faible que la valeur nominale | Exercice 7 |

# Ressources et liens

- [YouTube — essai de traction et courbe contrainte-déformation](https://www.youtube.com/results?search_query=essai+de+traction+courbe+contrainte+d%C3%A9formation)
- [YouTube — loi de Hooke et module d'Young, RDM](https://www.youtube.com/results?search_query=loi+de+Hooke+module+d%27Young+RDM)
- [YouTube — coefficient de sécurité et résistance pratique](https://www.youtube.com/results?search_query=coefficient+de+s%C3%A9curit%C3%A9+r%C3%A9sistance+pratique+RDM)
- [Proportionnalité et fonctions (cours de maths du dépôt)](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- [Fiche technique de l'acier C45 (Saarstahl) : caractéristiques à l'état normalisé selon EN 10083-2](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
