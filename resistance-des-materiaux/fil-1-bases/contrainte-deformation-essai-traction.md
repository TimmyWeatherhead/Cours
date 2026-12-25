---
id: Timmy-RDM-BAS-CDEF-001
titre: Contrainte, déformation et essai de traction
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, contrainte, déformation, loi de Hooke, module d'Young, essai de traction, coefficient de sécurité]
metiers: [Conception mécanique et calcul, Qualité fournisseurs, Outillage]
ordre: 3
resume: La contrainte dit quel effort porte chaque millimètre carré d'une pièce, en MPa ; la déformation mesure son allongement relatif. Dans le domaine élastique, la loi de Hooke les relie, σ = E ε. L'essai de traction donne le module d'Young E, la limite d'élasticité Re, la résistance à la traction Rm et l'allongement après rupture A. On choisit une section pour que σ reste sous Rpe = Re / s, avec s le coefficient de sécurité.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [torseur de cohésion](torseur-cohesion.md) · outil mathématique : [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) (droite de Hooke) · **Sert à** : [traction et compression](traction-compression.md), [cisaillement](cisaillement.md), [torsion](torsion.md), tout dimensionnement

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », points « Découvrir la notion de contrainte et les critères de résistance » et « Dimensionner à l'effort normal (traction/compression) » ; l'essai de traction relève aussi de R1.02 « Science des matériaux » ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- passer d'une force à une contrainte, et d'un allongement à une déformation (exercices 1, 3 et 4) ;
- tirer d'un essai de traction $E$, $R_e$, $R_m$, $A$ et $R_{p0,2}$ (exercices 1 et 2) ;
- calculer un allongement et un amincissement élastiques (exercices 3, 4 et 5) ;
- choisir une section qui respecte un coefficient de sécurité (exercices 6 et 7) ;
- tenir compte des essais d'un lot de matière (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## De l'effort global à la contrainte

Le [torseur de cohésion](torseur-cohesion.md) donne l'effort total que la partie II exerce sur la partie I à travers une section. Dans une barre tendue, c'est un effort normal $N$. C'est une **résultante** : il ne dit pas comment cet effort se répartit sur la section.

Or la matière ne cède pas « en bloc » : elle cède d'abord aux endroits les plus chargés. On découpe donc la section, par la pensée, en petites **facettes** de surface $dS$.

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

Une barre tendue s'allonge. Un allongement de 0,05 mm ne dit rien seul. Sur une barre de 50 mm, la matière est 20 fois plus étirée que sur une barre de 1 m.

On mesure donc l'**allongement relatif**, appelé **déformation** $\varepsilon$ : l'allongement $\Delta L$ divisé par la longueur initiale $L_0$. C'est un nombre sans unité, souvent donné en %.

En s'allongeant, la barre devient plus fine : c'est la **déformation transversale** $\varepsilon_t$, négative en traction. Dans le domaine élastique, le rapport des deux, changé de signe, est une constante du matériau : le **coefficient de Poisson** $\nu$, 0,3 pour les aciers.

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

Raide ne veut pas dire résistant. Tous les aciers ont à peu près le même $E$, alors que leur limite d'élasticité peut aller du simple au triple.

::: facile
On tire un peu : le métal fait ressort.
On relâche : il revient à sa longueur.
σ = E × ε.
E dit si le métal est raide.
L'acier est 3 fois plus raide que l'aluminium.
:::

## L'essai de traction : la carte d'identité du matériau

Pour connaître $E$ et les limites d'un matériau, on tire jusqu'à la rupture une **éprouvette**, une barre de forme normalisée. La norme de l'essai est internationale (ISO), reprise en Europe (EN) et en France (NF) : NF EN ISO 6892-1. La courbe contrainte-déformation donne :

- la **limite d'élasticité** $R_e$ : la fin du domaine élastique ;
- la **résistance à la traction** $R_m$, souvent appelée « résistance à la rupture » : la contrainte maximale, atteinte avant la rupture ;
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

Dans une barre tendue dans son axe, l'effort se répartit également sur toute la section : chaque facette porte la même contrainte normale. C'est vrai loin des têtes de fixation (principe de Saint-Venant, vu dans [hypothèses et modèle poutre](hypotheses-modele-poutre.md)). Pour une force $F$ sur la section initiale $S_0$ :

$$\sigma = \frac{F}{S_0}$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235 de diamètre $d_0 = 10$ mm, tirée par $F = 18\,460$ N.
- **Méthode.** On calcule la section du rond, puis on divise la force par la section :

  $$S_0 = \frac{\pi d_0^2}{4} = \frac{\pi \times 10^2}{4} \approx 78{,}54 \text{ mm}^2$$

- **Résultat.** $\sigma = F / S_0 = 18\,460 / 78{,}54 \approx 235$ MPa.
- **Interprétation.** Chaque millimètre carré porte 235 N : l'éprouvette est juste à sa limite d'élasticité.

![Une barre tendue par deux forces N est coupée ; sur une facette dS de la coupure, le vecteur contrainte C se projette en une contrainte normale σ selon la normale x et une contrainte tangentielle τ dans le plan de la coupure](img/ess-facette.svg)

::: demonstration De l'effort global à la contrainte uniforme

**Données.** Une barre droite, de section $S_0$, est tirée dans son axe par une force $F$. Loin des têtes, la contrainte normale $\sigma$ est la même sur toute la section et la contrainte tangentielle est nulle.

**On cherche.** La contrainte $\sigma$.

**Raisonnement.** Démonstration directe : on coupe la barre, on additionne les petites forces de la coupure, puis on écrit l'équilibre d'une partie.

:::: calcul Contrainte uniforme
- [3] Chaque facette porte la force $\sigma \, \mathrm{d}S$. Leur somme est l'effort normal :

  $$N = \int_{S_0} \sigma \, \mathrm{d}S$$

- [4] La contrainte est la même partout : elle sort de l'intégrale.

  $$N = \sigma \int_{S_0} \mathrm{d}S$$

- [3] La somme des aires des facettes est l'aire de la section :

  $$N = \sigma \, S_0$$

- [4] La partie I est en équilibre sous $F$ et $N$ : ces deux forces ont la même intensité, donc $N = F$.
- [1] On divise par $S_0$, qui n'est pas nul :

  $$\sigma = \frac{F}{S_0}$$

::::

**Conclusion.** Avec $F$ en N et $S_0$ en mm², la contrainte est en N/mm², c'est-à-dire en MPa.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relations contraintes – effort normal », p. 23](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## La déformation

L'allongement $\Delta L$ se rapporte à la longueur initiale $L_0$ mesurée entre deux repères :

$$\varepsilon = \frac{\Delta L}{L_0}$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235, $L_0 = 50$ mm ; à la limite d'élasticité, elle s'est allongée de $\Delta L = 0{,}056$ mm.
- **Méthode.** On divise l'allongement par la longueur initiale, les deux en mm : $\varepsilon = \Delta L / L_0 = 0{,}056 / 50$.
- **Résultat.** $\varepsilon \approx 0{,}00112 = 0{,}112$ %.
- **Interprétation.** À sa limite élastique, l'acier ne s'allonge que d'environ 1 mm par mètre : la déformation élastique est minuscule.

![Une barre de longueur L₀ et de diamètre d₀ ; sous la force F, elle s'allonge de ΔL et son diamètre devient d₀ − |Δd| (déformations très exagérées)](img/ess-allongement.svg)

::: demonstration La déformation ne dépend pas de la longueur mesurée

**Données.** Une barre homogène, de section constante, est tirée par la même force d'un bout à l'autre. On la découpe par la pensée en $n$ tranches identiques, de longueur $\ell$. Chaque tranche s'allonge de $e$.

**On cherche.** La déformation de la barre entière.

**Raisonnement.** Démonstration directe : on additionne les longueurs, puis les allongements, et l'on forme le quotient.

**Étape 1, les sommes.** Les tranches sont bout à bout : leurs longueurs s'ajoutent, et leurs allongements aussi.

$$L_0 = n \, \ell \qquad \Delta L = n \, e$$

**Étape 2, le quotient.** On divise l'allongement par la longueur, puis on simplifie par $n$ :

$$\varepsilon = \frac{\Delta L}{L_0} = \frac{n \, e}{n \, \ell} = \frac{e}{\ell}$$

**Conclusion.** Le nombre $n$ a disparu. La déformation, sans unité, décrit l'étirement de la matière, pas la taille de la barre.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « L'essai de référence », pour la définition, p. 8](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## Le coefficient de Poisson

La déformation transversale se mesure sur le diamètre ; le coefficient de Poisson compare les deux déformations :

$$\nu = -\frac{\varepsilon_t}{\varepsilon} \qquad \text{avec} \qquad \varepsilon_t = \frac{\Delta d}{d_0}$$

**Ce que cela représente.**

- **Données.** Même éprouvette, $d_0 = 10$ mm, $\varepsilon = 0{,}00112$, acier $\nu = 0{,}3$.
- **Méthode.** On isole $\varepsilon_t$, puis $\Delta d$ : $\varepsilon_t = -\nu\,\varepsilon = -0{,}3 \times 0{,}00112$.
- **Résultat.** $\varepsilon_t = -0{,}000336$ et $\Delta d = \varepsilon_t\,d_0 \approx -0{,}0034$ mm.
- **Interprétation.** Le diamètre perd 3 µm : invisible au pied à coulisse, il faut un **extensomètre** diamétral, un capteur de très petits déplacements. Le signe moins traduit l'amincissement.

::: demonstration La variation du diamètre

**Données.** Une barre de diamètre $d_0$ et de longueur $L_0$ s'allonge de $\Delta L$ dans le domaine élastique. Son coefficient de Poisson est $\nu$.

**On cherche.** La variation $\Delta d$ de son diamètre.

**Raisonnement.** Démonstration directe : on part de la définition de $\nu$, puis on remplace chaque déformation par son quotient.

**Étape 1, la déformation transversale.** On multiplie la définition de $\nu$ par $-\varepsilon$ :

$$\varepsilon_t = -\nu \, \varepsilon$$

**Étape 2, les deux quotients.** On remplace $\varepsilon_t$ et $\varepsilon$ par leurs définitions :

$$\frac{\Delta d}{d_0} = -\nu \, \frac{\Delta L}{L_0}$$

**Étape 3, isoler.** On multiplie les deux membres par $d_0$ :

$$\Delta d = -\nu \, d_0 \, \frac{\Delta L}{L_0}$$

**Conclusion.** $\Delta d$ est en mm, comme $d_0$. Il est négatif en traction, où $\Delta L$ est positif, et positif en compression : la barre gonfle.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, coefficient de Poisson, p. 9](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) ; [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, relation (3), p. 36](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) donne la même relation

:::

## La loi de Hooke

Dans le domaine élastique, la contrainte est proportionnelle à la déformation ; le coefficient de proportionnalité est le module d'Young $E$ :

$$\sigma = E\,\varepsilon$$

**Ce que cela représente.**

- **Données.** Trois barres déformées de $\varepsilon = 0{,}1$ % $= 0{,}001$ : acier S235, fonte grise, aluminium.
- **Méthode.** On multiplie le module par la déformation : pour l'acier, $\sigma = E\,\varepsilon = 210\,000 \times 0{,}001$.
- **Résultat.** Acier $\sigma = 210$ MPa ; fonte $\sigma = 100\,000 \times 0{,}001 = 100$ MPa ; aluminium $\sigma = 70\,000 \times 0{,}001 = 70$ MPa.
- **Interprétation.** L'acier, 3 fois plus raide, porte 3 fois plus de contrainte que l'aluminium. La loi ne vaut que sous $R_e$ : à 0,1 %, le S235 est encore élastique, car $210 < 235$.

La fonte grise n'est qu'à peu près linéaire : pour elle, la droite est une approximation, bonne aux faibles contraintes.

![Droites de Hooke σ = E ε pour ε de 0 à 0,1 % : acier S235, E = 210 000 MPa, 210 MPa à 0,1 % ; fonte grise E ≈ 100 000 MPa, 100 MPa ; aluminium E ≈ 70 000 MPa, 70 MPa](img/ess-hooke.svg)

La loi de Hooke est un résultat d'expérience : on l'**admet**. Réunie aux deux définitions précédentes, elle donne l'allongement d'une barre, démontré ici.

::: demonstration L'allongement élastique d'une barre

**Données.** Une barre de section constante $S_0$ et de longueur $L_0$ est tirée par une force $F$. Elle reste dans le domaine élastique : $\sigma = E \, \varepsilon$.

**On cherche.** Son allongement $\Delta L$.

**Raisonnement.** Démonstration directe : on remplace la contrainte et la déformation par leurs définitions, puis on isole l'allongement.

**Étape 1, remplacer.** On sait que $\sigma = F / S_0$ et $\varepsilon = \Delta L / L_0$ :

$$\frac{F}{S_0} = E \, \frac{\Delta L}{L_0}$$

**Étape 2, isoler.** On multiplie les deux membres par $L_0$, puis on les divise par $E$ :

$$\Delta L = \frac{F \, L_0}{E \, S_0}$$

**Étape 3, avec la contrainte.** On reconnaît $\sigma = F / S_0$ :

$$\Delta L = \frac{\sigma \, L_0}{E}$$

**Conclusion.** Avec $F$ en N, $L_0$ en mm, $S_0$ en mm² et $E$ en MPa, l'allongement est en mm. Deux aciers de même section s'allongent autant : la limite $R_e$ n'apparaît pas.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Allongement de la poutre », relation (7), p. 37](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

## Les caractéristiques de l'essai de traction

L'éprouvette, ronde ou plate, a deux têtes serrées dans les **mors** de la machine. La **traverse** monte à vitesse lente, un **capteur** mesure la force $F$, un **extensomètre** pincé sur deux repères distants de $L_0$ mesure l'allongement. On l'enlève en général avant la rupture, et l'on mesure $L_u$ sur les deux morceaux remis bout à bout.

![Essai de traction NF EN ISO 6892-1 : la traverse mobile tire l'éprouvette par ses mors, un capteur mesure la force F, un extensomètre mesure l'allongement entre deux repères distants de L₀ = 50 mm ; éprouvette ronde de diamètre d₀ = 10 mm, S₀ = 78,54 mm²](img/ess-eprouvette.svg)

On relève la force $F_e$ à la fin du domaine élastique et la force maximale $F_m$. Les trois caractéristiques se calculent avec la section initiale $S_0$ et la longueur entre repères après rupture $L_u$ :

$$R_e = \frac{F_e}{S_0} \qquad R_m = \frac{F_m}{S_0} \qquad A = \frac{L_u - L_0}{L_0} \times 100$$

**Ce que cela représente.**

- **Données.** Éprouvette en S235, $S_0 = 78{,}54$ mm², $L_0 = 50$ mm ; la machine relève $F_e = 18\,460$ N, $F_m = 28\,280$ N ; après rupture, $L_u = 63$ mm.
- **Méthode.** On divise chaque force par $S_0$ : $R_e = F_e / S_0 = 18\,460 / 78{,}54$ ; $R_m = F_m / S_0 = 28\,280 / 78{,}54$.
- **Résultat.** $R_e \approx 235$ MPa, $R_m \approx 360$ MPa et $A = (L_u - L_0) / L_0 \times 100 = (63 - 50) / 50 \times 100 = 26$ %.
- **Interprétation.** La norme NF EN 10025-2 demande au moins 235 MPa, 360 MPa et 26 % pour un S235 d'épaisseur 16 mm au plus : l'acier essayé est conforme, tout juste.

**La limite baisse quand l'épaisseur monte.** Le nombre du nom, 235 ou 355, vaut jusqu'à 16 mm. De 16 à 40 mm, la norme ne demande plus que 225 MPa pour le S235 et 345 MPa pour le S355. Ces valeurs se lisent dans le [tableau des nuances européennes diffusé par le laboratoire CERN](https://indico.cern.ch/event/391180/attachments/782899/1073276/Steel_Grades_2.pdf).

Trois compléments servent dans les exercices :

- **Sans palier.** Pour un aluminium ou un acier trempé, la courbe s'arrondit sans palier. On prend la **limite conventionnelle d'élasticité** $R_{p0,2}$ : la contrainte qui laisse une déformation permanente de 0,2 %.
- **Striction.** Après $R_m$, la déformation se concentre dans une zone qui s'amincit : la **striction**. On la chiffre par $Z = (S_0 - S_u) / S_0 \times 100$, en %, avec $S_u$ la plus petite section après rupture.
- **Ductile ou fragile.** Un matériau **ductile** (acier doux, aluminium) s'allonge beaucoup avant de casser : il prévient. Un matériau **fragile** (fonte grise, verre) casse presque sans se déformer, à $A < 1$ %.

![Comparaison ductile / fragile : l'acier S235 s'allonge de 26 % avant de rompre, après un palier à Re = 235 MPa et un maximum Rm = 360 MPa ; la fonte grise casse vers 200 MPa après 0,4 % de déformation, sans palier ni striction](img/ess-ductile-fragile.svg)

::: demonstration La déformation qui reste après décharge

**Données.** On charge une éprouvette jusqu'au point $(\varepsilon_1 \,; \sigma_1)$ de la courbe, puis on relâche. L'expérience montre que la décharge suit une droite parallèle à la droite de Hooke, de pente $E$ : on l'admet.

**On cherche.** La déformation permanente $\varepsilon_p$, celle qui reste quand la contrainte est redevenue nulle.

**Raisonnement.** Démonstration directe : on écrit l'équation de la droite de décharge, puis on cherche son point de contrainte nulle.

:::: calcul Déformation permanente
- [3] La droite de pente $E$ qui passe par $(\varepsilon_1 \,; \sigma_1)$ a pour équation :

  $$\sigma - \sigma_1 = E \, (\varepsilon - \varepsilon_1)$$

- [4] Au point cherché, $\sigma = 0$ et $\varepsilon = \varepsilon_p$ :

  $$-\sigma_1 = E \, (\varepsilon_p - \varepsilon_1)$$

- [4] On divise les deux membres par $E$, qui n'est pas nul :

  $$-\frac{\sigma_1}{E} = \varepsilon_p - \varepsilon_1$$

- [1] On ajoute $\varepsilon_1$ aux deux membres :

  $$\varepsilon_p = \varepsilon_1 - \frac{\sigma_1}{E}$$

::::

**Conclusion.** La déformation permanente, sans unité, est la déformation totale moins la partie élastique. Pour $R_{p0,2}$, on cherche le point où elle vaut 0,2 % : c'est là que la courbe coupe la droite de Hooke décalée de 0,2 %.

**Source.** [R. Charvet, *Comportement à la traction de barres d'armature*, travaux pratiques, École polytechnique fédérale de Lausanne, 2009, « Caractéristiques mécaniques », p. 3-4, pour $R_e$, $R_{p0,2}$, $R_m$ et $A$](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf) ; [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Approche expérimentale : essai de traction », p. 21](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la déformation permanente

:::

## Le coefficient de sécurité et la condition de résistance

On ne prévoit pas de charger une pièce jusqu'à $R_e$ : les charges sont mal connues, il y a des chocs et des défauts de matière. On divise $R_e$ par un **coefficient de sécurité** $s > 1$ pour obtenir la **résistance pratique** $R_{pe}$. On impose ensuite la **condition de résistance** :

$$R_{pe} = \frac{R_e}{s} \qquad \sigma \leq R_{pe}$$

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa ; appareil de levage, $s = 3$ (choix de ce cours ; la valeur réelle vient des règles de l'appareil).
- **Méthode.** On divise : $R_{pe} = R_e / s = 235 / 3$.
- **Résultat.** $R_{pe} \approx 78{,}3$ MPa ; la pièce est acceptée si $\sigma \leq 78{,}3$ MPa.
- **Interprétation.** On n'utilise qu'un tiers de la limite d'élasticité. La pièce reste élastique tant que la charge réelle ne dépasse pas 3 fois la charge prévue.

![Début de la courbe de l'acier S235 : droite de Hooke jusqu'à Re = 235 MPa ; avec s = 3, Rpe = 78,3 MPa, atteinte à ε = 0,037 % ; la zone σ ≤ Rpe est la zone d'utilisation](img/ess-securite.svg)

**Quelle valeur de $s$ ?** Elle dépend de ce que l'on connaît mal et des conséquences d'une rupture. Un [cours d'INSA, p. 40](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) donne pour repères 1,5 à 2 en aéronautique, 2 à 5 en construction mécanique classique, 8 à 10 en cas de chocs ou de matière non homogène.

::: demonstration Ce que garantit le coefficient de sécurité

**Données.** Une barre de section $S$, de limite d'élasticité $R_e$, est prévue pour une force $F$. On a choisi un coefficient de sécurité $s$, supérieur à 1.

**On cherche.** La plus petite section permise, puis la force réelle que la barre supporte sans sortir du domaine élastique.

**Raisonnement.** Démonstration directe : on isole $S$ dans la condition de résistance, puis on compare la force de fin d'élasticité à la force prévue.

:::: calcul Section minimale et force limite
- [3] On écrit la condition de résistance avec $\sigma = F / S$ :

  $$\frac{F}{S} \leq \frac{R_e}{s}$$

- [4] On multiplie les deux membres par $s \, S$, qui est positif : le sens de l'inégalité ne change pas.

  $$s \, F \leq R_e \, S$$

- [2] On divise par $R_e$, positif lui aussi :

  $$S \geq \frac{s \, F}{R_e}$$

- [3] La barre quitte le domaine élastique sous la force $F_e = R_e \, S$. L'inégalité de l'étape précédente se lit donc :

  $$F_e \geq s \, F$$

- [1] La section minimale est :

  $$S_{\min} = \frac{s \, F}{R_e} = \frac{F}{R_{pe}}$$

::::

**Conclusion.** Avec $F$ en N et $R_e$ en MPa, $S_{\min}$ est en mm². La force réelle peut atteindre au moins $s$ fois la force prévue avant toute déformation permanente.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement », p. 24](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma$ | contrainte normale (MPa) | 62 MPa dans la tige du palan |
| $\tau$ | contrainte tangentielle (MPa) | celle d'un axe de chape, voir [cisaillement](cisaillement.md) |
| $\varepsilon$ | déformation, allongement relatif (sans unité) | 0,112 % pour le S235 à $R_e$ |
| $\nu$ | coefficient de Poisson | 0,3 pour l'acier |
| $E$ | module d'Young (MPa) | 210 000 MPa pour l'acier |
| $S_0$, $L_0$ | section et longueur entre repères, avant l'essai (mm², mm) | 78,54 mm² et 50 mm |
| $L_u$ | longueur entre repères après rupture (mm) | 63 mm |
| $F_e$, $F_m$ | force en fin d'élasticité, force maximale (N) | 18 460 N et 28 280 N |
| $R_e$ | limite d'élasticité (MPa) | 235 MPa pour le S235 |
| $R_m$ | résistance à la traction (MPa) | 360 MPa pour le S235 |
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
    click H href "hypotheses-modele-poutre.md"
    click T href "torseur-cohesion.md"
    click P href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click TC href "traction-compression.md"
    click CI href "cisaillement.md"
    click TO href "torsion.md"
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
- **Écrouissage.** Le métal durcit en se déformant : la contrainte remonte jusqu'à $R_m$, à 18 %.
- **Striction et rupture.** La section s'amincit, la force baisse, l'éprouvette casse.
- **Retour élastique.** À la rupture, la partie élastique se relâche, parallèlement à la droite de Hooke : on lit $A$ sur l'axe.

![Courbe de traction modèle de l'éprouvette en S235. À gauche, toute la courbe : palier à Re = 235 MPa (18,46 kN), écrouissage jusqu'à Rm = 360 MPa (28,27 kN) à 18 %, striction, rupture, retour élastique à A = 26 %. À droite, zoom : droite de Hooke jusqu'à ε = 0,112 % (ΔL = 0,056 mm), puis palier](img/ess-courbe.svg)

**Sur le graphe.**

- **Panneau de gauche.** La droite de Hooke se confond avec l'axe vertical : 0,112 % est invisible à l'échelle de 30 %.
- **Palier rouge.** À 235 MPa, l'éprouvette s'allonge sans que la force monte : 18,46 kN.
- **Point orange.** Le sommet, $R_m = 360$ MPa, soit 28,27 kN, à 18 % ; ensuite la striction fait baisser la force.
- **Tirets gris.** Le retour élastique, parallèle à la droite de Hooke, arrive à $A = 26$ %.
- **Zoom.** Le début est une droite de pente $E$ jusqu'à 0,112 %, soit $\Delta L = 0{,}056$ mm.
- **Interprétation.** Le domaine élastique est minuscule mais c'est le seul où l'on dimensionne ; la grande réserve plastique évite la rupture brutale.

# Pièges classiques

> **Piège classique** : dimensionner avec $R_m$ au lieu de $R_e$. **Copie fautive :** « S235, $R_{pe} = 360 / 3 = 120$ MPa ». **Diagnostic :** entre $R_e$ et $R_m$, la pièce ne casse pas, mais elle reste **déformée**. **Correction :** $R_{pe} = R_e / s = 235 / 3 \approx 78{,}3$ MPa.

> **Piège n°2** : mélanger les unités. **Copie fautive :** « $\varepsilon = 0{,}1$ %, donc $\sigma = 210\,000 \times 0{,}1 = 21\,000$ MPa ». **Diagnostic :** un pourcentage se divise par 100 avant le calcul. **Correction :** $\sigma = 210\,000 \times 0{,}001 = 210$ MPa. De même, des N divisés par des mm² donnent des MPa ; divisés par des m², des pascals.

> **Piège n°3** : appliquer la loi de Hooke au-delà de $R_e$. **Copie fautive :** « à la rupture, $\sigma = 210\,000 \times 0{,}26 = 54\,600$ MPa ». **Diagnostic :** $A$ est une déformation permanente, pas élastique. **Correction :** $\sigma = E\,\varepsilon$ ne vaut que sur la droite du début ; au-delà, on lit la courbe.

> **Piège n°4** : confondre raide et résistant. **Copie fautive :** « la tige s'allonge trop, je la prends en C45, plus résistant ». **Diagnostic :** l'allongement élastique dépend de $E$, le même pour tous les aciers, pas de $R_e$. **Correction :** on augmente la section ou l'on raccourcit la tige.

> **Piège n°5** : calculer $E$ avec le déplacement de la traverse. **Copie fautive :** « la traverse a monté de 0,3 mm, donc $\Delta L = 0{,}3$ mm ». **Diagnostic :** les mors glissent un peu et la machine se déforme : l'allongement est surestimé, $E$ trop petit. **Correction :** on lit l'extensomètre, posé sur l'éprouvette.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le procès-verbal d'essai d'une éprouvette plate

**Difficulté : 1/5**

**Énoncé.** Un fournisseur livre des tôles de 5 mm d'épaisseur. Le laboratoire découpe une éprouvette plate de largeur 20 mm et trace deux repères distants de $L_0 = 80$ mm. La machine relève $F_e = 27\,500$ N et $F_m = 43\,000$ N ; après rupture, les repères sont distants de $L_u = 99{,}2$ mm.

La commande exige $R_e \geq 275$ MPa, $R_m$ entre 410 et 560 MPa et $A \geq 21$ %, l'allongement étant mesuré sur cette même longueur de 80 mm.

1. Calculer la section initiale $S_0$.
2. Calculer $R_e$, $R_m$ et $A$.
3. La tôle est-elle conforme à la commande ?

**Solution**

1. **Section.** L'éprouvette est un rectangle : $S_0 = 20 \times 5 = 100$ mm².

2. **Caractéristiques.** On divise chaque force par la section ; des N divisés par des mm² donnent des MPa :

   $$R_e = \frac{F_e}{S_0} = \frac{27\,500}{100} = 275 \text{ MPa} \qquad R_m = \frac{F_m}{S_0} = \frac{43\,000}{100} = 430 \text{ MPa}$$

   L'éprouvette a gagné $99{,}2 - 80 = 19{,}2$ mm, que l'on rapporte à $L_0$ :

   $$A = \frac{L_u - L_0}{L_0} \times 100 = \frac{19{,}2}{80} \times 100 = 24 \text{ \%}$$

3. **Conformité.** $275 \geq 275$, $410 \leq 430 \leq 560$ et $24 \geq 21$ : la tôle est **conforme**, tout juste pour $R_e$.

Le programme refait ce tri. Changez les mesures en haut pour juger une autre tôle.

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
print(f"Re = {fr(yield_strength)} MPa ; Rm = {fr(tensile_strength)} MPa")
print(f"A = {fr(elongation)} %")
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

Une éprouvette ronde en aluminium 6060 T6 ($d_0 = 10$ mm, donc $S_0 = 78{,}54$ mm² ; $L_0 = 50$ mm) est essayée en traction. On relève l'allongement avec un extensomètre :

| $F$ (kN) | 2 | 4 | 6 | 8 | 10 | 11 | 11,8 | 12,2 |
|---|---|---|---|---|---|---|---|---|
| $\Delta L$ (mm) | 0,018 | 0,037 | 0,054 | 0,073 | 0,095 | 0,125 | 0,211 | 0,312 |

1. Calculer $\sigma$ et $\varepsilon$ pour chaque ligne.
2. Estimer $E$ sur les 4 premiers points, par la pente de la droite des [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) passant par l'origine.
3. La courbe n'a pas de palier : estimer la limite conventionnelle $R_{p0,2}$.

**Solution**

1. **Contraintes et déformations.** $\sigma = F / S_0$ avec $F$ en N, $\varepsilon = \Delta L / L_0$. Par exemple pour 8 kN : $\sigma = 8\,000 / 78{,}54 \approx 101{,}86$ MPa et $\varepsilon = 0{,}073 / 50 = 0{,}00146$.

   | $F$ (kN) | 2 | 4 | 6 | 8 | 10 | 11 | 11,8 | 12,2 |
   |---|---|---|---|---|---|---|---|---|
   | $\sigma$ (MPa) | 25,46 | 50,93 | 76,39 | 101,86 | 127,32 | 140,06 | 150,24 | 155,34 |
   | $\varepsilon$ (%) | 0,036 | 0,074 | 0,108 | 0,146 | 0,190 | 0,250 | 0,422 | 0,624 |

2. **Module d'Young.** Sur les 4 premiers points, $\sigma / \varepsilon$ reste voisin de 70 000 MPa. La pente des moindres carrés par l'origine donne $E \approx 69\,950$ MPa. L'extensomètre lit au millième de millimètre : on retient 70 000 MPa environ, la valeur usuelle de l'aluminium.

3. **Limite conventionnelle.** La déformation permanente est $\varepsilon_p = \varepsilon - \sigma / E$. Elle vaut 0,050 % à 11 kN et 0,207 % à 11,8 kN : 0,2 % est atteint entre les deux. L'interpolation donne $R_{p0,2} \approx 150$ MPa.

::: demonstration

**Données.** $S_0 = 78{,}54$ mm², $L_0 = 50$ mm ; les 8 mesures $(F_i, \Delta L_i)$ du tableau.

**On cherche.** $E$ et $R_{p0,2}$.

**Raisonnement.** Démonstration directe : la droite des moindres carrés par l'origine donne $E$, puis la déformation permanente donne $R_{p0,2}$. On finit par les nombres.

**Étape 1, la pente des moindres carrés.** Pour chaque mesure, $\sigma_i = F_i / S_0$ et $\varepsilon_i = \Delta L_i / L_0$. On cherche la droite $\sigma = E\,\varepsilon$ la plus proche des 4 premiers points.

:::: calcul Pente de la droite des moindres carrés par l'origine
- [3] On veut la valeur de $E$ qui rend la plus petite possible la somme des écarts au carré :

  $$g(E) = \sum (\sigma_i - E\,\varepsilon_i)^2$$

- [4] C'est un polynôme du second degré en $E$. Son coefficient dominant $\sum \varepsilon_i^2$ est positif : le minimum est là où la dérivée s'annule.
- [3] On dérive chaque carré par rapport à $E$ :

  $$g'(E) = -2 \sum \varepsilon_i \, (\sigma_i - E\,\varepsilon_i)$$

- [4] La dérivée s'annule quand les deux sommes sont égales :

  $$\sum \sigma_i \, \varepsilon_i = E \sum \varepsilon_i^2$$

- [1] On divise par $\sum \varepsilon_i^2$, qui n'est pas nul :

  $$E = \frac{\sum \sigma_i \, \varepsilon_i}{\sum \varepsilon_i^2}$$

::::

**Étape 2, la déformation permanente.** Sous charge, la déformation est la somme d'une partie élastique et d'une partie permanente, d'où :

$$\varepsilon_p = \varepsilon - \frac{\sigma}{E}$$

**Étape 3, l'interpolation.** On note 6 et 7 les deux mesures qui encadrent $\varepsilon_p = 0{,}002$. Entre elles, on remplace la courbe par un segment :

$$R_{p0,2} = \sigma_6 + (\sigma_7 - \sigma_6) \times \frac{0{,}002 - \varepsilon_{p6}}{\varepsilon_{p7} - \varepsilon_{p6}}$$

**Étape 4, application numérique pour $E$.** Les deux sommes, sur les 4 premiers points, donnent :

$$\sum \sigma_i \varepsilon_i = 25{,}46 \times 0{,}00036 + 50{,}93 \times 0{,}00074 + 76{,}39 \times 0{,}00108 + 101{,}86 \times 0{,}00146 \approx 0{,}27807$$

Puis la somme des carrés des déformations :

$$\sum \varepsilon_i^2 = 0{,}00036^2 + 0{,}00074^2 + 0{,}00108^2 + 0{,}00146^2 = 3{,}9752 \times 10^{-6}$$

On divise :

$$E = \frac{0{,}27807}{3{,}9752 \times 10^{-6}} \approx 69\,950 \text{ MPa}$$

**Étape 5, application numérique pour $R_{p0,2}$.** On calcule d'abord la déformation permanente à 11 kN :

$$\varepsilon_{p6} = 0{,}00250 - \frac{140{,}06}{69\,950} \approx 0{,}00050$$

Puis à 11,8 kN :

$$\varepsilon_{p7} = 0{,}00422 - \frac{150{,}24}{69\,950} \approx 0{,}00207$$

La valeur 0,002 est bien entre les deux. On interpole :

$$R_{p0,2} \approx 140{,}06 + 10{,}18 \times \frac{0{,}00200 - 0{,}00050}{0{,}00207 - 0{,}00050} \approx 149{,}8 \text{ MPa}$$

**Conclusion.** $E \approx 69\,950$ MPa, soit 70 000 MPa environ, et $R_{p0,2} \approx 150$ MPa.

:::

```python run
from math import pi

SECTION = pi * 10 ** 2 / 4  # mm²
GAUGE_LENGTH = 50  # mm
FORCES = [2000, 4000, 6000, 8000, 10000, 11000, 11800, 12200]  # N
ELONGATIONS = [0.018, 0.037, 0.054, 0.073,
               0.095, 0.125, 0.211, 0.312]  # mm
OFFSET = 0.002  # permanent strain for Rp0.2

stresses = [force / SECTION for force in FORCES]
strains = [elongation / GAUGE_LENGTH for elongation in ELONGATIONS]
pairs = list(zip(stresses, strains))
young = (sum(stress * strain for stress, strain in pairs[:4])
         / sum(strain ** 2 for strain in strains[:4]))
print(f"E = {round(young, -1):,.0f} MPa".replace(",", " "))

permanent = [strain - stress / young for stress, strain in pairs]
after = next(k for k, value in enumerate(permanent) if value >= OFFSET)
before = after - 1
ratio = ((OFFSET - permanent[before])
         / (permanent[after] - permanent[before]))
proof = stresses[before] + ratio * (stresses[after] - stresses[before])
print(f"Rp0,2 = {proof:.1f}".replace(".", ",") + " MPa")
```

![Essai sur l'éprouvette en aluminium : les 8 points mesurés (σ, ε) ; la droite de Hooke ajustée sur les 4 premiers points, de pente E ≈ 69 950 MPa ; la parallèle décalée de 0,2 % coupe la courbe à Rp0,2 ≈ 150 MPa](img/ess-graphe-ex1.svg)

**Sur le graphe.**

- **Points orange.** Les 4 premiers sont alignés avec l'origine ; ensuite la courbe s'incline sans palier.
- **Droite bleue.** La droite de Hooke ajustée, de pente $E \approx 69\,950$ MPa.
- **Tirets verts.** La même droite décalée de 0,2 % ; elle coupe la courbe des mesures à $R_{p0,2} \approx 150$ MPa.
- **Interprétation.** Sans palier, on lit la limite d'élasticité avec cette construction, la parallèle décalée de 0,2 %.

## Exercice 3 — Mesurer le coefficient de Poisson

**Difficulté : 3/5**

Une barre en S235 de diamètre $d_0 = 20$ mm porte deux extensomètres : un longitudinal, sur $L_0 = 100$ mm, et un diamétral. On relève :

| $F$ (kN) | 15 | 30 | 45 | 60 |
|---|---|---|---|---|
| $\Delta L$ (mm) | 0,023 | 0,045 | 0,068 | 0,091 |
| $\Delta d$ (mm) | −0,0014 | −0,0027 | −0,0041 | −0,0055 |

Pour ce diamètre, la norme demande $R_e \geq 225$ MPa.

1. À 60 kN, calculer $\sigma$ et $\varepsilon$, puis vérifier le module d'Young.
2. Calculer $\varepsilon_t$ et $\nu$ à 60 kN.
3. Les quatre mesures donnent-elles le même $\nu$ ?

**Solution**

1. **Contrainte et déformation.** La section vaut $S_0 = \pi \times 20^2 / 4 \approx 314{,}16$ mm², d'où :

   $$\sigma = \frac{F}{S_0} = \frac{60\,000}{314{,}16} \approx 190{,}99 \text{ MPa}$$

   C'est moins que 225 MPa : la barre est élastique et la loi de Hooke s'applique. Avec $\varepsilon = \Delta L / L_0 = 0{,}091 / 100 = 0{,}00091$ :

   $$E = \frac{\sigma}{\varepsilon} = \frac{190{,}99}{0{,}00091} \approx 209\,900 \text{ MPa}$$

   On retrouve les 210 000 MPa de l'acier.

2. **Coefficient de Poisson.** $\varepsilon_t = \Delta d / d_0 = -0{,}0055 / 20 = -0{,}000275$. Le signe moins de la définition rend $\nu$ positif :

   $$\nu = -\frac{\varepsilon_t}{\varepsilon} = \frac{0{,}000275}{0{,}00091} \approx 0{,}302$$

3. **Toutes les mesures.** À 15 kN, $\nu = 0{,}00007 / 0{,}00023 \approx 0{,}304$ ; à 30 et 45 kN, on trouve 0,300 et 0,301. Ces petits écarts viennent de l'arrondi des lectures : une erreur de 0,00005 mm sur 0,0014 mm fait déjà 4 %. On retient $\nu \approx 0{,}3$ pour les quatre mesures.

Le programme refait le calcul pour les quatre forces.

```python run
from math import pi

DIAMETER = 20  # mm
GAUGE_LENGTH = 100  # mm
FORCES = [15, 30, 45, 60]  # kN
ELONGATIONS = [0.023, 0.045, 0.068, 0.091]  # mm
DIAMETER_CHANGES = [-0.0014, -0.0027, -0.0041, -0.0055]  # mm

section = pi * DIAMETER ** 2 / 4
for force, elongation, change in zip(FORCES, ELONGATIONS, DIAMETER_CHANGES):
    stress = force * 1000 / section
    strain = elongation / GAUGE_LENGTH
    poisson = -(change / DIAMETER) / strain
    line = f"F = {force} kN : σ = {stress:.2f} MPa, "
    line += f"E = {stress / strain / 1000:.1f} GPa, ν = {poisson:.3f}"
    print(line.replace(".", ","))
```

![Barre en S235 de diamètre 20 mm : déformation transversale εt en fonction de la déformation ε pour F = 15, 30, 45 et 60 kN ; les 4 points sont sur la droite εt = −0,3 ε ; à 60 kN, ε = 0,091 % et εt = −0,0275 %](img/ess-graphe-ex2.svg)

**Sur le graphe.**

- **Points orange.** Les quatre mesures, de 15 à 60 kN.
- **Droite bleue.** $\varepsilon_t = -0{,}3\,\varepsilon$ : une droite par l'origine, de pente $-\nu$.
- **Lecture.** À 60 kN, $\varepsilon = 0{,}091$ % et $\varepsilon_t = -0{,}0275$ %.
- **Interprétation.** Les points sont sur la droite : $\nu$ est bien une constante du matériau, 0,3 pour l'acier.

## Exercice 4 — Le tirant d'une passerelle : contrainte, allongement et marge

**Difficulté : 3/5**

**Énoncé.** Une passerelle d'atelier est suspendue par des tirants ronds en S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa, $\nu = 0{,}3$). Chaque tirant mesure $L = 3{,}2$ m, a un diamètre $d = 16$ mm et porte $F = 25$ kN en traction. On étudie la partie courante, loin des attaches, et l'on néglige le poids du tirant.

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

**Étape 1, l'allongement et l'amincissement en symboles.**

:::: calcul Allongement et amincissement du tirant
- [3] On isole la déformation dans la loi de Hooke :

  $$\varepsilon = \frac{\sigma}{E}$$

- [3] On multiplie par la longueur pour avoir l'allongement :

  $$\Delta L = \varepsilon\,L$$

- [4] La définition de $\nu$ donne $\varepsilon_t = -\nu\,\varepsilon$. On multiplie par le diamètre :

  $$\Delta d = -\nu\,\varepsilon\,d$$

- [1] On remplace $\varepsilon$ :

  $$\Delta L = \frac{\sigma L}{E} \qquad \Delta d = -\frac{\nu\,\sigma\,d}{E}$$

::::

**Étape 2, la marge en symboles.** Le coefficient de sécurité réel compare la limite à la contrainte de service :

$$s = \frac{R_e}{\sigma}$$

**Étape 3, les nombres.** La section du rond vaut $S \approx 201{,}06$ mm², donc :

$$\sigma = \frac{25\,000}{201{,}06} \approx 124{,}34 \text{ MPa}$$

C'est moins que 235 MPa : la loi de Hooke s'applique. La déformation vaut $124{,}34 / 210\,000 \approx 0{,}000592$, d'où :

$$\Delta L \approx 0{,}000592 \times 3\,200 \approx 1{,}89 \text{ mm} \qquad \Delta d \approx -0{,}3 \times 0{,}000592 \times 16 \approx -0{,}0028 \text{ mm}$$

La marge vaut $235 / 124{,}34 \approx 1{,}89$.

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
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = pi * DIAMETER**2 / 4
stress = FORCE / area
strain = stress / YOUNG_MODULUS
elongation = strain * LENGTH
diameter_change = -POISSON_RATIO * strain * DIAMETER
print(f"S = {fr(area)} mm² ; σ = {fr(stress, 1)} MPa")
print(f"ε = {fr(strain, 6)} ; ΔL = {fr(elongation)} mm")
print(f"Δd = {fr(diameter_change, 4)} mm")
print(f"s = Re / σ = {fr(YIELD_STRENGTH / stress)}")
```

![Exercice 4 : allongement ΔL = F L / (E S) du tirant de Ø 16 mm et 3,2 m en fonction de la force, droite jusqu'à Fe ≈ 47 250 N ; à 25 kN, ΔL ≈ 1,89 mm ; coefficient de sécurité réel ≈ 1,89](img/ess-tirant-passerelle.svg)

**Sur le graphe.**

- **Droite bleue.** L'allongement est proportionnel à la force tant que $\sigma \leq R_e$, soit jusqu'à $F_e = R_e\,S \approx 47\,250$ N.
- **Point rouge.** En service, 25 kN donnent un allongement de 1,89 mm : à peine plus de la moitié du chemin vers $F_e$.
- **Interprétation.** Le rapport $47\,250 / 25\,000 \approx 1{,}89$ se lit sur l'axe des forces : c'est le coefficient de sécurité réel.

## Exercice 5 — La tringle acier et aluminium : allongement limité

**Difficulté : 4/5**

**Énoncé.** Une tringle de commande a deux tronçons vissés bout à bout. Le premier est en acier : 300 mm de long, Ø 12 mm, $E = 210\,000$ MPa. Le second est en aluminium : 500 mm de long, Ø 16 mm, $E = 70\,000$ MPa.

La tringle transmet $F = 8\,000$ N en traction. Pour la précision du réglage, son allongement total ne doit pas dépasser 0,3 mm. On néglige la déformation des filetages.

1. Calculer la contrainte dans chaque tronçon.
2. Calculer l'allongement de chaque tronçon, puis l'allongement total. Le cahier des charges est-il tenu ?
3. On ne change que le diamètre de l'aluminium, choisi parmi Ø 16, 18, 20 et 22 mm. Lequel retenir ?

**Solution**

1. **Contraintes.** Même force dans les deux tronçons : $\sigma_1 = 8\,000 / 113{,}10 \approx 70{,}7$ MPa (acier), $\sigma_2 = 8\,000 / 201{,}06 \approx 39{,}8$ MPa (aluminium). Elles sont très loin des limites d'élasticité : la loi de Hooke s'applique.
2. **Allongements.** $\Delta L_1 = \sigma_1 L_1 / E_1 \approx 0{,}101$ mm ; $\Delta L_2 = \sigma_2 L_2 / E_2 \approx 0{,}284$ mm ; total $\approx 0{,}385$ mm, plus que 0,3 mm : **non tenu**.
3. **Diamètre.** L'aluminium ne doit pas dépasser $0{,}3 - 0{,}1011 = 0{,}1989$ mm, d'où $S_2 \geq 287{,}3$ mm² et $d_2 \geq 19{,}13$ mm (arrondis par excès) : on retient **Ø 20 mm**, qui donne un total $\approx 0{,}283$ mm.

::: demonstration

**Données.** Acier : $L_1 = 300$ mm, $d_1 = 12$ mm, $E_1 = 210\,000$ MPa. Aluminium : $L_2 = 500$ mm, $d_2 = 16$ mm, $E_2 = 70\,000$ MPa. $F = 8\,000$ N ; allongement admis 0,3 mm.

**On cherche.** $\sigma_1$, $\sigma_2$, l'allongement total, puis le plus petit diamètre d'aluminium qui tient les 0,3 mm.

**Raisonnement.** Démonstration directe : la coupure dans chaque tronçon donne $N = F$. On applique la loi de Hooke à chaque tronçon, on additionne, puis on isole la section inconnue.

**Étape 1, l'allongement total.** Les deux tronçons s'allongent l'un après l'autre, et chacun suit $\Delta L = \sigma L / E$ :

$$\Delta L = \frac{\sigma_1 L_1}{E_1} + \frac{\sigma_2 L_2}{E_2}$$

**Étape 2, la section minimale de l'aluminium.** On note $\delta$ l'allongement admis et $\Delta L_1$ la part de l'acier. Celle de l'aluminium s'écrit $F L_2 / (E_2 S_2)$.

:::: calcul Section minimale du second tronçon
- [3] L'aluminium doit tenir dans ce qui reste :

  $$\frac{F L_2}{E_2 S_2} \leq \delta - \Delta L_1$$

- [4] On multiplie les deux membres par $S_2 > 0$ : le sens de l'inégalité ne change pas.

  $$\frac{F L_2}{E_2} \leq (\delta - \Delta L_1) \, S_2$$

- [1] On divise par $\delta - \Delta L_1$, positif car l'acier seul s'allonge de moins de 0,3 mm :

  $$S_2 \geq \frac{F L_2}{E_2 \, (\delta - \Delta L_1)}$$

::::

**Étape 3, les nombres pour Ø 16.** $S_1 \approx 113{,}10$ mm² et $S_2 \approx 201{,}06$ mm², d'où $\sigma_1 \approx 70{,}74$ MPa et $\sigma_2 \approx 39{,}79$ MPa :

$$\Delta L \approx \frac{70{,}74 \times 300}{210\,000} + \frac{39{,}79 \times 500}{70\,000} \approx 0{,}1011 + 0{,}2842 \approx 0{,}385 \text{ mm}$$

**Étape 4, le diamètre minimal.** Il reste 0,1989 mm pour l'aluminium :

$$S_2 \geq \frac{8\,000 \times 500}{70\,000 \times 0{,}1989} \approx 287{,}3 \text{ mm}^2$$

Un rond de cette aire a un diamètre $d_2 = \sqrt{4 \times 287{,}3 / \pi} \approx 19{,}13$ mm : on monte à Ø 20.

**Étape 5, la vérification.** Avec Ø 20, $S_2 \approx 314{,}16$ mm² et $\sigma_2 \approx 25{,}46$ MPa :

$$\frac{70{,}74 \times 300}{210\,000} + \frac{25{,}46 \times 500}{70\,000} \approx 0{,}1011 + 0{,}1819 = 0{,}283 \text{ mm}$$

C'est moins que les 0,3 mm admis.

**Conclusion.** Avec Ø 16, la tringle s'allonge d'environ 0,385 mm : c'est trop. Avec un aluminium de Ø 20 mm, elle s'allonge d'environ 0,283 mm, sous la limite de 0,3 mm.

:::

```python run
from math import ceil, pi, sqrt

FORCE = 8000  # N
STEEL_LENGTH, STEEL_DIAMETER = 300, 12  # mm
STEEL_MODULUS = 210000  # MPa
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
rounded_up = ceil(min_diameter * 100) / 100
print(f"diamètre minimal de l'aluminium : {fr(rounded_up, 2)} mm")
```

![Exercice 5 : allongement total de la tringle selon le diamètre de l'aluminium ; part de l'acier ≈ 0,101 mm ; total ≈ 0,385 mm pour Ø 16, ≈ 0,326 mm pour Ø 18, ≈ 0,283 mm pour Ø 20, ≈ 0,251 mm pour Ø 22 ; limite 0,3 mm](img/ess-tringle.svg)

**Sur le graphe.**

- **Barres.** La part grise de l'acier, 0,101 mm, ne change pas ; la part bleue de l'aluminium baisse comme $1/d_2^2$.
- **Trait rouge.** La limite de 0,3 mm : Ø 16 et Ø 18 la dépassent, Ø 20 et Ø 22 restent dessous.
- **Interprétation.** Ø 20 est le plus petit diamètre qui tient la limite : l'aluminium, trois fois plus souple que l'acier, impose sa section.

## Exercice 6 — Choisir le matériau de la tige de suspension

**Difficulté : 4/5**

**Énoncé.** Au bout de la flèche de la potence d'atelier, le palan est accroché par une tige verticale de longueur $L = 400$ mm. Elle porte la charge maximale, 500 kg : elle est tendue par $F = 500 \times 9{,}81 = 4\,905$ N. On néglige le poids du palan et de la tige, et l'on prend $s = 3$.

On compare trois matériaux :

- acier S235 : $R_e = 235$ MPa, $E = 210\,000$ MPa ;
- acier C45 à l'état normalisé : $R_e \approx 340$ MPa, $E = 210\,000$ MPa ;
- aluminium 6060 T6 : $R_{p0,2} \approx 150$ MPa, valeur typique des barres filées, $E \approx 70\,000$ MPa.

Ces limites sont à vérifier sur le certificat de la matière livrée. Pour le C45, 340 MPa est le minimum d'un rond de diamètre 16 mm au plus, relevé sur la fiche d'un aciériste (voir Vidéos et liens).

Cette fiche suit l'ancienne norme EN 10083, remplacée pour cet acier par la NF EN ISO 683-1.

![La potence d'atelier : au bout de la flèche, une tige de suspension verticale de 400 mm porte le palan et la charge de 500 kg ; zoom : tige de section S inconnue, tendue par F = 4 905 N](img/ess-montage.svg)

1. Calculer la résistance pratique et la section minimale de la tige pour chaque matériau.
2. Calculer l'allongement de la tige à cette section minimale.
3. Quel matériau choisir ?

**Solution**

1. **Sections minimales.** $R_{pe} = R_e / 3$ et $S_{\min} = F / R_{pe}$, puis $d = \sqrt{4 S_{\min} / \pi}$. On arrondit $R_{pe}$ par défaut, la section et le diamètre par excès :
   - S235 : $R_{pe} \approx 78{,}33$ MPa, $S_{\min} \approx 62{,}62$ mm², diamètre 8,93 mm ;
   - C45 : $R_{pe} \approx 113{,}33$ MPa, $S_{\min} \approx 43{,}28$ mm², diamètre 7,43 mm ;
   - 6060 T6 : $R_{pe} = 50$ MPa, $S_{\min} \approx 98{,}10$ mm², diamètre 11,18 mm.
2. **Allongements.** À la section minimale, $\sigma = R_{pe}$, donc $\Delta L = R_{pe} L / E$ : 0,149 mm pour le S235, 0,216 mm pour le C45, 0,286 mm pour l'aluminium.
3. **Choix.** Le C45 donne la tige la plus fine, mais il n'est pas plus raide (même $E$) et s'allonge donc plus. L'aluminium demande la plus grosse section et s'allonge le plus. On retient un **rond de S235 de 10 mm**, le même acier que la potence.

::: demonstration

**Données.** $F = 4\,905$ N, $L = 400$ mm, $s = 3$ ; S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), C45 ($R_e = 340$ MPa, $E = 210\,000$ MPa), 6060 T6 ($R_{p0,2} = 150$ MPa, qui tient lieu de $R_e$ ; $E = 70\,000$ MPa).

**On cherche.** $S_{\min}$ et $\Delta L$ pour chaque matériau, puis le choix.

**Raisonnement.** Démonstration directe : la condition de résistance donne la section minimale, puis la loi de Hooke donne l'allongement. On finit par les nombres.

**Étape 1, la section minimale.** La tige est tendue par $F$, donc $\sigma = F / S$ et la condition de résistance s'écrit :

$$\frac{F}{S} \leq R_{pe} \qquad \text{avec} \qquad R_{pe} = \frac{R_e}{s}$$

:::: calcul Section minimale et allongement de la tige
- [4] On multiplie les deux membres par $S > 0$ : le sens de l'inégalité ne change pas, $F \leq R_{pe}\,S$.
- [3] On divise par $R_{pe} > 0$ ; la plus petite section permise est :

  $$S_{\min} = \frac{F}{R_{pe}}$$

- [3] À cette section, $\sigma = R_{pe}$. La loi de Hooke donne la déformation :

  $$\varepsilon = \frac{R_{pe}}{E}$$

- [1] On multiplie par la longueur :

  $$\Delta L = \frac{R_{pe}\,L}{E}$$

::::

**Étape 2, le S235.** $R_{pe} = 235 / 3 \approx 78{,}33$ MPa :

$$S_{\min} = \frac{4\,905}{78{,}33} \approx 62{,}62 \text{ mm}^2 \qquad \Delta L = \frac{78{,}33 \times 400}{210\,000} \approx 0{,}149 \text{ mm}$$

**Étape 3, le C45.** $R_{pe} = 340 / 3 \approx 113{,}33$ MPa, avec le même $E$ :

$$S_{\min} = \frac{4\,905}{113{,}33} \approx 43{,}28 \text{ mm}^2 \qquad \Delta L = \frac{113{,}33 \times 400}{210\,000} \approx 0{,}216 \text{ mm}$$

**Étape 4, l'aluminium.** $R_{p0,2}$ tient lieu de $R_e$, donc $R_{pe} = 150 / 3 = 50$ MPa :

$$S_{\min} = \frac{4\,905}{50} = 98{,}10 \text{ mm}^2 \qquad \Delta L = \frac{50 \times 400}{70\,000} \approx 0{,}286 \text{ mm}$$

**Étape 5, la vérification du rond choisi.** Un rond de S235 de 10 mm a une section de 78,54 mm², plus que 62,62 mm² :

$$\sigma = \frac{4\,905}{78{,}54} \approx 62{,}45 \text{ MPa} \leq 78{,}33 \text{ MPa}$$

**Conclusion.** Sections minimales : 62,62 mm² (S235), 43,28 mm² (C45), 98,10 mm² (6060 T6) ; allongements : 0,149 mm, 0,216 mm, 0,286 mm. On retient un rond de S235 de 10 mm, à 62,45 MPa.

:::

```python run
from math import ceil, pi, sqrt

FORCE = 4905  # N
SAFETY_FACTOR = 3
LENGTH = 400  # mm
MATERIALS = {  # yield strength and Young's modulus, in MPa
    "S235": (235, 210000),
    "C45": (340, 210000),
    "6060 T6": (150, 70000),
}


def round_up(value):
    return ceil(round(value * 100, 6)) / 100


for name, (yield_strength, young) in MATERIALS.items():
    allowed = yield_strength / SAFETY_FACTOR
    min_section = FORCE / allowed
    min_diameter = sqrt(4 * min_section / pi)
    line = f"{name} : Rpe = {allowed:.2f} MPa, "
    line += f"Smin = {round_up(min_section):.2f} mm², "
    line += f"dmin = {round_up(min_diameter):.2f} mm, "
    line += f"ΔL = {allowed * LENGTH / young:.3f} mm"
    print(line.replace(".", ","))
stress = FORCE / (pi * 10 ** 2 / 4)
print(f"rond S235 de 10 mm : σ = {stress:.2f} MPa".replace(".", ","))
```

![Tige de suspension de 400 mm, F = 4 905 N, s = 3 : section minimale 62,62 mm² (S235), 43,28 mm² (C45), 98,1 mm² (aluminium 6060 T6) ; allongement de la tige à cette section 0,149 mm, 0,216 mm, 0,286 mm](img/ess-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau de gauche.** Plus $R_e$ est grand, plus la section minimale est petite : le C45 l'emporte, l'aluminium demande 98,1 mm².
- **Panneau de droite.** L'allongement vaut $R_{pe} L / E$ : le C45, plus chargé, s'allonge plus que le S235 ; l'aluminium, 3 fois moins raide, s'allonge le plus.
- **Interprétation.** Une tige plus résistante n'est pas plus raide : $E$ est le même pour tous les aciers.

**Décision : on retient un rond de S235 de 10 mm, le même acier que la potence.** Il travaille à 62,45 MPa pour 78,33 MPa admis et s'allonge de 0,12 mm. Le C45 ne ferait gagner que 1,5 mm de diamètre.

## Exercice 7 — Réceptionner un lot de S355 et choisir le tirant (exercice pivot : valeur caractéristique, puis section)

**Difficulté : 5/5**

**Énoncé.** Une mezzanine est suspendue par des tirants ronds de $L = 2{,}5$ m, articulés à leurs deux bouts ; chacun porte $N = 60$ kN en traction. Les ronds viennent d'un lot d'acier S355, dont la **valeur nominale**, celle du nom, est 355 MPa. Avant de les monter, le laboratoire essaie six éprouvettes du lot.

| Éprouvette | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $R_e$ (MPa) | 362 | 351 | 368 | 347 | 359 | 365 |

Le bureau d'études calcule la **valeur caractéristique** du lot, $R_{e,k} = \bar{x} - 1{,}645\,s_x$, où $\bar{x}$ est la moyenne des essais et $s_x$ leur écart type estimé. Il retient la plus faible des deux valeurs, nominale ou caractéristique.

Il prend un coefficient de sécurité $s = 1{,}5$ et limite l'allongement du tirant à 3 mm. Le magasin a des ronds de Ø 16, 18, 20 et 22 mm ; $E = 210\,000$ MPa.

![Exercice 7 : limites d'élasticité Re des six éprouvettes du lot (362, 351, 368, 347, 359 et 365 MPa) ; deux sont sous la valeur nominale du S355, 355 MPa](img/ess-lot-s355.svg)

**Rappel.** [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : pour estimer un écart type sur $n$ valeurs, on additionne les carrés des écarts à la moyenne. On divise cette somme par $n - 1$, puis on prend la racine carrée.

**Rappel.** [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : si $R_e$ suit une loi normale, 5 % des valeurs seulement tombent sous la moyenne moins 1,645 écart type.

1. Calculer la moyenne $\bar{x}$ et l'écart type estimé $s_x$ du lot, puis $R_{e,k}$. Quelle limite retenir ?
2. En déduire la résistance pratique et la section minimale du tirant.
3. Choisir le diamètre, puis vérifier l'allongement.
4. Quel diamètre aurait-on pris avec la seule valeur nominale ? Conclure.

**Solution**

1. **Lot.** $\bar{x} = 2\,152 / 6 \approx 358{,}67$ MPa et $s_x \approx 8{,}165$ MPa, d'où $R_{e,k} \approx 345{,}2$ MPa. C'est moins que 355 MPa : on retient **345,2 MPa**.

2. **Section.** $R_{pe} = R_{e,k} / 1{,}5 \approx 230{,}15$ MPa, et $S_{\min} = 60\,000 / 230{,}15 \approx 260{,}7$ mm², soit $d \geq 18{,}22$ mm.

3. **Diamètre.** Ø 18 est trop juste. Avec **Ø 20**, $\sigma \approx 191{,}0$ MPa et $\Delta L = \sigma L / E \approx 2{,}27$ mm, sous les 3 mm.

4. **Valeur nominale.** Avec 355 MPa, $R_{pe} \approx 236{,}6$ MPa et $d \geq 17{,}97$ mm. On aurait pris Ø 18, à $\sigma \approx 235{,}8$ MPa : c'est plus que les 230,1 MPa permis par ce lot.

**Ce que ce calcul suppose.** Le facteur 1,645 vaut quand on connaît la vraie moyenne et le vrai écart type. Ici, on les estime sur six essais seulement : la loi de Student demande un facteur plus grand, environ 2,18. La limite descend alors à 340,8 MPa et le diamètre minimal monte à 18,34 mm. Ø 20 convient toujours.

**Décision : tirants en rond de Ø 20 mm.** Avec ce lot, ils travaillent à ≈ 191,0 MPa pour 230,1 MPa admis et s'allongent d'environ 2,27 mm. Le Ø 18, suffisant sur le papier avec la valeur nominale, ne l'est pas avec la valeur caractéristique mesurée.

::: demonstration

**Données.** Six valeurs de $R_e$ : 362, 351, 368, 347, 359, 365 MPa ; $R_{e,\text{nom}} = 355$ MPa ; $N = 60\,000$ N ; $L = 2\,500$ mm ; $s = 1{,}5$ ; $E = 210\,000$ MPa ; allongement admis 3 mm.

**On cherche.** $\bar{x}$, $s_x$, $R_{e,k}$, la section minimale, le diamètre et l'allongement.

**Raisonnement.** Démonstration directe : on estime la valeur caractéristique du lot par la statistique, on applique la condition de résistance $\sigma \leq R_{pe}$, puis la loi de Hooke pour l'allongement.

**Étape 1, les formules.** La limite du lot, puis la résistance pratique et la section minimale s'écrivent :

$$R_{e,k} = \bar{x} - 1{,}645\,s_x \qquad R_{pe} = \frac{R_{e,k}}{s} \qquad S_{\min} = \frac{N}{R_{pe}}$$

**Étape 2, la moyenne et l'écart type.**

:::: calcul Valeur caractéristique du lot
- [3] Moyenne des six valeurs :

  $$\bar{x} = \frac{362 + 351 + 368 + 347 + 359 + 365}{6} = \frac{2\,152}{6} \approx 358{,}67 \text{ MPa}$$

- [4] Écarts à la moyenne : 3,33 ; −7,67 ; 9,33 ; −11,67 ; 0,33 ; 6,33. Somme de leurs carrés : $\approx 333{,}33$.
- [3] Écart type estimé, en divisant par $n - 1 = 5$ :

  $$s_x = \sqrt{\frac{333{,}33}{5}} \approx 8{,}165 \text{ MPa}$$

- [4] $1{,}645 \times 8{,}165 \approx 13{,}44$, arrondi par excès car on va le retrancher.
- [1] Résultat, plus faible que 355 MPa :

  $$R_{e,k} \approx 358{,}67 - 13{,}44 = 345{,}23 \text{ MPa}$$

::::

**Étape 3, la section minimale.** On divise la limite retenue par le coefficient de sécurité :

$$\frac{345{,}23}{1{,}5} \approx 230{,}15 \text{ MPa}$$

Ainsi $S \geq 60\,000 / 230{,}15 \approx 260{,}7$ mm², et $d \geq \sqrt{4 \times 260{,}7 / \pi} \approx 18{,}22$ mm.

**Étape 4, le diamètre.** Pour Ø 18, $S \approx 254{,}5$ mm² et $\sigma \approx 235{,}8$ MPa : c'est trop. Pour Ø 20, $S \approx 314{,}16$ mm² et $\sigma \approx 191{,}0$ MPa : c'est admis.

**Étape 5, l'allongement.** La loi de Hooke, pour Ø 20, donne $\Delta L = \sigma L / E \approx 191{,}0 \times 2\,500 / 210\,000 \approx 2{,}27$ mm, sous les 3 mm.

**Conclusion.** Le lot a une valeur caractéristique de ≈ 345,2 MPa, sous la valeur nominale. Il impose des tirants de Ø 20 mm, à ≈ 191,0 MPa et ≈ 2,27 mm d'allongement.

:::

```python run
from math import ceil, floor, pi, sqrt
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
min_diameter = sqrt(4 * TIE_FORCE / allowed_stress / pi)
print(f"moyenne = {fr(average, 2)} MPa ; écart type = {fr(deviation, 3)} MPa")
# a limit is rounded on the safe side: strength down, diameter up
print(f"Re,k = {fr(floor(characteristic * 10) / 10)} MPa")
print(f"Rpe = {fr(floor(allowed_stress * 10) / 10)} MPa")
print(f"d min = {fr(ceil(min_diameter * 100) / 100, 2)} mm")
for diameter in STOCK_DIAMETERS:
    stress = TIE_FORCE / (pi * diameter**2 / 4)
    elongation = stress * TIE_LENGTH / YOUNG_MODULUS
    fits = stress <= allowed_stress and elongation <= ALLOWED_ELONGATION
    print(f"Ø {diameter} : σ = {fr(stress)} MPa, ΔL = {fr(elongation, 2)} mm,",
          "accepté" if fits else "refusé")
```

![Exercice 7 : contrainte dans le tirant (N = 60 kN) pour les ronds de Ø 16, 18, 20 et 22 mm : ≈ 298,4, ≈ 235,8, ≈ 191,0 et ≈ 157,8 MPa ; résistance pratique du lot ≈ 230,1 MPa ; avec la valeur nominale, ≈ 236,6 MPa](img/ess-choix-tirant.svg)

**Sur le graphe.**

- **Barres.** La contrainte baisse comme $1/d^2$ : de 298,4 MPa pour Ø 16 à 157,8 MPa pour Ø 22.
- **Trait pointillé gris.** Avec la valeur nominale, $R_{pe} \approx 236{,}6$ MPa : Ø 18 passerait de justesse.
- **Trait rouge.** Avec la valeur caractéristique du lot, $R_{pe} \approx 230{,}1$ MPa : Ø 18 est refusé, Ø 20 est le premier diamètre accepté.
- **Interprétation.** Les essais font passer le tirant de Ø 18 à Ø 20. Le lot n'est pas défectueux pour autant : au-delà de 16 mm, la norme demande 345 MPa au S355, pas 355 ([Les caractéristiques de l'essai](#les-caracteristiques-de-l-essai-de-traction)).

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Pour l'acier, on prend un module d'Young de 210 000 MPa.

1. Une tige de 50 mm² est tirée par une force de 6 000 N. Calculez la contrainte, en MPa.
2. Une barre d'acier de 2 m travaille à 105 MPa, dans son domaine élastique. Calculez son allongement, en mm.
3. Karim affirme : « Je remplace le S235 par du S355, à section égale : la barre s'allongera moins sous la même charge. » Vrai ou faux ? Justifiez par une phrase.
4. Deux repères distants de 50 mm sont à 61 mm l'un de l'autre après rupture. Calculez l'allongement après rupture, en %.
5. Un acier a une limite d'élasticité de 240 MPa. Avec un coefficient de sécurité de 2, quelle section minimale faut-il pour porter 12 000 N ?

**Solution**

1. **120 MPa.** On divise 6 000 par 50. À revoir : [La contrainte normale dans l'éprouvette](#la-contrainte-normale-dans-l-eprouvette).
2. **1 mm.** La déformation vaut 105 ÷ 210 000 = 0,0005, et 0,0005 × 2 000 mm = 1 mm. À revoir : [La loi de Hooke](#la-loi-de-hooke).
3. **Faux.** L'allongement élastique dépend du module d'Young, le même pour tous les aciers. À revoir : [La loi de Hooke](#la-loi-de-hooke).
4. **22 %.** L'allongement de 11 mm se rapporte aux 50 mm de départ. À revoir : [Les caractéristiques de l'essai de traction](#les-caracteristiques-de-l-essai-de-traction).
5. **100 mm².** La résistance pratique vaut 240 ÷ 2 = 120 MPa, et 12 000 ÷ 120 = 100. À revoir : [Le coefficient de sécurité](#le-coefficient-de-securite-et-la-condition-de-resistance).

## L'essentiel

- La contrainte est un effort par unité de surface, en MPa (1 MPa = 1 N/mm²) :
  - $\boldsymbol{\sigma = \dfrac{F}{S_0}}$
- La déformation est un allongement relatif, sans unité :
  - $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$
- La barre s'affine en s'allongeant :
  - $\boldsymbol{\nu = -\dfrac{\varepsilon_t}{\varepsilon}}$
- Dans le domaine élastique, on applique la loi de Hooke (module d'Young de l'acier : 210 000 MPa) :
  - $\boldsymbol{\sigma = E\,\varepsilon}$
- Une barre s'allonge donc de :
  - $\boldsymbol{\Delta L = \dfrac{\sigma\,L_0}{E}}$
- L'essai de traction donne $E$, $R_e$, $R_m$ et $A$ ; sans palier, on prend $R_{p0,2}$ à la place de $R_e$.
- $E$ dit si le matériau est raide, $R_e$ s'il est résistant : ce sont deux qualités différentes.
- On dimensionne sous $R_e$, avec un coefficient de sécurité :
  - $\boldsymbol{R_{pe} = \dfrac{R_e}{s}}$
  - $\boldsymbol{\sigma \leq R_{pe}}$
- Image mentale : la tige du palan, un ressort très raide qu'on n'utilise qu'au tiers de sa limite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer d'une force à une contrainte | $\sigma = F / S_0$, N et mm² donnent des MPa | Les formules |
| Mesurer une déformation | $\varepsilon = \Delta L / L_0$, sans unité | Les formules |
| Calculer un allongement élastique | $\Delta L = \sigma L_0 / E$ | La loi de Hooke |
| Trouver $E$ sur des mesures | pente de la droite qui donne $\sigma$ en fonction de $\varepsilon$ | Exercice 2 |
| Trouver la limite sans palier | $R_{p0,2}$ : parallèle à la droite de Hooke, décalée de 0,2 % | Exercice 2 |
| Séparer l'élastique du permanent | $\varepsilon_p = \varepsilon - \sigma / E$ | Exercice 2 |
| Mesurer le coefficient de Poisson | $\nu = -\varepsilon_t / \varepsilon$ | Exercice 3 |
| Lire $R_e$, $R_m$, $A$ sur un essai | $F_e / S_0$, $F_m / S_0$, $(L_u - L_0) / L_0 \times 100$ | Exercice 1 |
| Chiffrer la marge d'une pièce | $s = R_e / \sigma$ | Exercice 4 |
| Additionner des allongements en série | $\Delta L = \sum \sigma_i L_i / E_i$ | Exercice 5 |
| Dimensionner une pièce tendue | $S \geq F / R_{pe}$, $R_{pe} = R_e / s$ | Exercice 6 |
| Tenir compte des essais d'un lot | moyenne − 1,645 × écart type estimé, si c'est moins que la valeur nominale | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : preuves « De l'effort global à la contrainte uniforme », « La déformation ne dépend pas de la longueur mesurée », « La variation du diamètre » et « Ce que garantit le coefficient de sécurité ».
- [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : preuves « L'allongement élastique d'une barre » et « La variation du diamètre » ; déformation permanente de l'essai de traction.
- [R. Charvet, *Comportement à la traction de barres d'armature*, travaux pratiques, École polytechnique fédérale de Lausanne, 2009](https://www.epfl.ch/labs/lmc/wp-content/uploads/2018/06/Metaux.pdf) : définitions de $R_e$, $R_{p0,2}$, $R_m$ et $A$, preuve « La déformation qui reste après décharge ».

## Vidéos et liens

- [Vidéo — Jean-Rene Rodrigue : faire un essai de traction, au Cégep Limoilou (24 min)](https://www.youtube.com/watch?v=hN5QKpt6VOY)
- [Vidéo — EEIGM, école d'ingénieurs en matériaux : essai de traction sur deux polymères (1 min)](https://www.youtube.com/watch?v=XMMLOVBzoaA)
- [YouTube — essai de traction et courbe contrainte-déformation](https://www.youtube.com/results?search_query=essai+de+traction+courbe+contrainte+d%C3%A9formation)
- [YouTube — loi de Hooke et module d'Young, RDM](https://www.youtube.com/results?search_query=loi+de+Hooke+module+d%27Young+RDM)
- [YouTube — coefficient de sécurité et résistance pratique](https://www.youtube.com/results?search_query=coefficient+de+s%C3%A9curit%C3%A9+r%C3%A9sistance+pratique+RDM)
- [Proportionnalité et fonctions (cours de mathématiques)](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md)
- [Tableau des nuances d'acier selon la norme EN 10025-2 (CERN) : limites selon l'épaisseur](https://indico.cern.ch/event/391180/attachments/782899/1073276/Steel_Grades_2.pdf)
- [Fiche technique de l'acier C45 (Saarstahl) : caractéristiques à l'état normalisé, selon l'ancienne norme EN 10083](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
