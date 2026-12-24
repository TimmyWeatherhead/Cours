---
id: Timmy-PHY-MFL-BFLU-001
titre: Écoulement d'un fluide parfait : théorème de Bernoulli
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, mécanique des fluides, Bernoulli, fluide parfait, charge, Torricelli, Venturi, tube de Pitot, pompe]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 2
resume: Pour un fluide parfait et incompressible en écoulement permanent, la quantité p + ρ v² / 2 + ρ g z se conserve le long d'une ligne de courant ; divisée par ρ g, c'est la charge H, en mètres. Une section étroite accélère le fluide et fait baisser sa pression. Le théorème donne la vitesse d'un jet, v = √(2 g h), le débit d'un Venturi, la vitesse mesurée par un tube de Pitot, la hauteur H_m qu'une pompe doit fournir et sa puissance hydraulique, P = ρ g Q H_m.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [forces de pression sur les parois](forces-pression-parois.md) (BUT), [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle), [énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère) · outil mathématique : [racine carrée et fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [les fluides réels et les pertes de charge](pertes-de-charge-fluides-reels.md) (BUT), le choix d'une pompe

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; le théorème de Bernoulli n'y est pas nommé, ce cours le présente en plus

**À la fin de ce cours, vous saurez :**

- calculer la charge et la pression en deux points d'une conduite (exercice 1) ;
- calculer la vitesse et le débit d'un jet (exercices 2 et 7) ;
- mesurer un débit au Venturi et une vitesse au tube de Pitot (exercices 3 et 4) ;
- vérifier qu'un siphon ne se désamorce pas (exercice 5) ;
- choisir le moteur d'une pompe ou une vanne de vidange (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Pincez le bout d'un tuyau d'arrosage : le jet part plus vite et plus loin. D'où vient cette vitesse, alors que le robinet n'a pas bougé ? D'un échange entre la pression et la vitesse.

**Place dans les programmes.** Le programme de spécialité de Terminale donne la relation de Bernoulli et l'effet Venturi. Ce cours démontre la relation, l'écrit en hauteurs, puis s'en sert pour mesurer un débit et choisir une pompe.

**Le fluide de ce cours est parfait.** On suppose qu'il ne frotte pas. Le cours suivant traite le fluide réel, qui frotte et perd de l'énergie.

## Un fluide parfait qui s'écoule

<!-- zone-niveau fluide-parfait : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale, on étudie l'**écoulement en régime permanent** : en chaque point de la conduite, la vitesse et la pression ne changent pas au cours du temps. Le fluide est **incompressible**, donc le débit volumique se conserve : $Q = S_1 \, v_1 = S_2 \, v_2$.

Dans une conduite de Ø 50 mm, l'eau va à 1,5 m/s. Là où le diamètre passe à 25 mm, la section est divisée par 4 et la vitesse est multipliée par 4 : 6 m/s.

Ce cours ajoute une hypothèse : le fluide est **parfait**, il ne frotte ni sur les parois ni sur lui-même. La résistance d'un fluide réel à l'écoulement s'appelle la **viscosité** ; ici, on la néglige.

Chaque petite portion de fluide suit toujours le même chemin, appelé **ligne de courant**. La relation de Bernoulli s'écrit entre deux points d'une même ligne de courant.
:::

::: niveau BAC+1
Le cours sur les [parois](forces-pression-parois.md) étudiait un liquide au repos. Celui sur la [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) utilisait le débit $Q = S \, v$, sans chercher comment la pression change le long d'une conduite.

On répond ici à cette question pour un **fluide parfait** : il ne frotte pas, il n'a pas de **viscosité**. L'écoulement est **permanent** : les vitesses ne changent pas avec le temps.

Chaque particule suit une **ligne de courant**. Un faisceau de lignes forme un **tube de courant**, d'où le fluide ne sort pas : le débit y reste le même, $Q = S_1 \, v_1 = S_2 \, v_2$.
:::

::: niveau BAC+2
Un **fluide parfait** ne frotte ni sur les parois ni sur lui-même : il n'a pas de viscosité. C'est une idéalisation, comme le solide sans frottement. Elle décrit bien l'eau ou l'huile sur de courtes distances, loin des parois, en **écoulement permanent**, quand les vitesses ne changent pas avec le temps.

Dans un tel écoulement, chaque particule suit une **ligne de courant**. Un faisceau de lignes de courant forme un **tube de courant** : le fluide n'en sort pas, le débit y reste le même, $Q = S_1 v_1 = S_2 v_2$ (cours de [débit et continuité](../fil-7-fluides/debit-continuite.md)).
:::

![Un tube de courant dans une conduite qui se rétrécit : les lignes de courant se resserrent ; le débit est le même dans chaque section, Q = S₁ v₁ = S₂ v₂ ; dans la section étroite, la vitesse est plus grande et la pression plus faible ; le long d'une ligne de courant, p + ρ v² / 2 + ρ g z reste constant](img/ber-courant.svg)

::: facile
Un fluide parfait glisse sans frotter.
Dans un tuyau plus étroit, il va plus vite.
Le débit, lui, reste le même partout.
:::

## L'énergie se conserve le long d'une ligne de courant

<!-- zone-niveau bilan-energie : Terminale → BAC+2 -->
::: niveau Terminale
Un objet qui tombe sans frottement conserve son **énergie mécanique** : ce qu'il gagne en vitesse, il le perd en altitude. Un fluide parfait fait de même, avec une troisième forme d'énergie, celle de la pression. On raisonne sur 1 m³ d'eau, de masse 1 000 kg.

- **Énergie cinétique.** Elle vaut $\rho \, v^2 / 2$ : 1 125 J à 1,5 m/s, et 18 000 J à 6 m/s.
- **Énergie potentielle.** Elle vaut $\rho \, g \, z$ : 29 430 J pour 3 m de montée.
- **Énergie de pression.** Pousser 1 m³ d'eau sous la pression $p$ demande un travail égal à $p$ : 200 000 J sous 2 bar.

La **relation de Bernoulli** dit que la somme de ces trois termes garde la même valeur entre deux points d'une même ligne de courant.

Quand la conduite se rétrécit, le fluide accélère : son énergie cinétique augmente, donc sa pression baisse. C'est l'**effet Venturi**.
:::

::: niveau BAC+1
Le cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) a montré qu'une pression est une énergie par mètre cube : 1 Pa = 1 J/m³. Dans un fluide au repos, $p + \rho \, g \, z$ reste constant. On ajoute ici la vitesse.

Pour un mètre cube de fluide, l'énergie a trois formes : la **pression** $p$, l'énergie **cinétique** $\rho \, v^2 / 2$ et l'énergie **potentielle** $\rho \, g \, z$. Sans frottement, leur somme se conserve.

Quand la conduite se rétrécit, le fluide accélère et sa pression baisse : c'est l'**effet Venturi**.
:::

::: niveau BAC+2
Sans frottement, l'énergie mécanique du fluide se conserve, comme celle d'un solide qui tombe (cours d'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md)). Pour un mètre cube de fluide, elle a trois formes : l'énergie de **pression** $p$, l'énergie **cinétique** $\rho v^2 / 2$ et l'énergie **potentielle** $\rho g z$. Ce que le fluide gagne sous une forme, il le perd sous une autre.

Quand la conduite se rétrécit, le fluide accélère : son énergie cinétique augmente, donc sa pression baisse. C'est l'**effet Venturi** : là où le fluide va le plus vite, la pression est la plus faible.
:::

```mermaid
flowchart TB
    P["Pression<br/>p"] <--> C["Vitesse<br/>ρ v² / 2"]
    C <--> Z["Altitude<br/>ρ g z"]
    P <--> Z
    P --> T["Total constant<br/>le long d'une ligne"]
    C --> T
    Z --> T
```

> **À retenir** : le théorème de Bernoulli est un bilan d'énergie. Il s'écrit entre deux points d'une même ligne de courant, pour un fluide parfait, incompressible, en écoulement permanent.

::: facile
Le fluide a 3 sortes d'énergie : la pression, la vitesse et la hauteur.
Le total reste le même tout le long du tuyau.
Si la vitesse augmente, la pression baisse.
:::

## La charge, une hauteur qui se conserve

<!-- zone-niveau charge : Terminale → BAC+2 -->
::: niveau Terminale
Les hydrauliciens comptent l'énergie en mètres de fluide. Sous une colonne d'eau de hauteur $h$, la pression augmente de $\rho \, g \, h$. À l'inverse, 2 bar correspondent à une colonne de $200\,000 / 9\,810 \approx 20{,}39$ m : c'est la **hauteur de pression**.

On divise de même les deux autres termes par $\rho \, g$. L'altitude reste $z$. L'énergie cinétique devient la **hauteur de vitesse** $v^2 / (2 g)$, 0,11 m pour 1,5 m/s.

La somme des trois hauteurs s'appelle la **charge** $H$. Un fluide parfait garde la même charge tout le long de la conduite. Une pompe l'augmente, une turbine la diminue.
:::

::: niveau BAC+1
Le cours sur les [parois](forces-pression-parois.md) exprime une pression par une hauteur de liquide, $p = \rho \, g \, h$. On fait de même pour chaque terme de Bernoulli, en divisant par $\rho \, g$.

Le premier terme est l'altitude $z$. Le deuxième est la **hauteur de pression** $p / (\rho \, g)$, et le troisième la **hauteur de vitesse** $v^2 / (2 g)$. Leur somme est la **charge** $H$, en mètres.

Un fluide parfait garde la même charge ; une pompe l'augmente. La puissance $p \times Q$ s'écrit alors $\rho \, g \, Q \, H_m$.
:::

::: niveau BAC+2
En divisant par $\rho g$, chaque terme devient une hauteur, en mètres : $z$ est l'altitude, $p / (\rho g)$ la **hauteur de pression**, $v^2 / (2 g)$ la **hauteur de vitesse**. Leur somme est la **charge** $H$. Un fluide parfait garde la même charge tout le long de la conduite ; une pompe l'augmente, une turbine la diminue.
:::

::: facile
On peut tout compter en mètres.
La somme des 3 hauteurs s'appelle la charge.
Une pompe ajoute de la charge au fluide.
:::

# Les formules

## Le théorème de Bernoulli

Entre deux points d'une même ligne de courant, pour un fluide parfait et incompressible en écoulement permanent :

$$p_1 + \frac{\rho \, v_1^2}{2} + \rho \, g \, z_1 = p_2 + \frac{\rho \, v_2^2}{2} + \rho \, g \, z_2$$

On divise par $\rho \, g$ : chaque terme devient une hauteur, et leur somme est la charge, qui se conserve.

$$H = z + \frac{p}{\rho \, g} + \frac{v^2}{2 \, g}$$

- $p$ est la pression, en Pa, relative ou absolue, mais la même des deux côtés ;
- $\rho$ est la masse volumique, en kg/m³, et $v$ la vitesse, en m/s ;
- $z$ est l'altitude, en m, comptée vers le haut depuis un niveau choisi.

Par exemple, dans une conduite horizontale où l'eau passe de 1 à 3 m/s, la pression baisse de $1\,000 \times (9 - 1) / 2 = 4\,000$ Pa.

**Ce que cela représente.**

- **Données.** Une conduite d'eau monte de 3 m en passant de Ø 50 mm à Ø 25 mm. Au point bas, $v_1 = 1{,}5$ m/s et $p_1 = 2$ bar.
- **Méthode.** On calcule la charge au point 1, puis $p_2 / (\rho \, g) = H - z_2 - v_2^2 / (2 g)$.
- **Résultat.** $H \approx 20{,}39 + 0{,}11 = 20{,}50$ m. Au point 2, $p_2 / (\rho g) \approx 20{,}50 - 3 - 1{,}83 = 15{,}67$ m, soit 1,54 bar.
- **Interprétation.** La charge est un budget fixe : ce que le fluide gagne en altitude et en vitesse, il le paie en pression.

![Ligne de charge d'un fluide parfait dans une conduite qui monte de 3 m en passant de Ø 50 à Ø 25 mm : la charge totale, ≈ 20,50 m, reste la même aux deux points ; au point 1, z = 0, p / (ρ g) ≈ 20,39 m et v² / (2 g) ≈ 0,11 m ; au point 2, z = 3 m, p / (ρ g) ≈ 15,67 m et v² / (2 g) ≈ 1,83 m ; ce qui est gagné en altitude et en vitesse est perdu en pression](img/ber-charge.svg)

::: demonstration Le théorème de Bernoulli par un bilan d'énergie

**Données.** Un tube de courant a les sections $S_1$ et $S_2$. Le fluide est parfait et incompressible, l'écoulement permanent.

**On cherche.** La relation entre la pression, la vitesse et l'altitude aux deux sections.

**Raisonnement.** Démonstration directe : on applique le théorème de l'énergie cinétique au fluide du tube, entre deux instants proches.

**Étape 1, le volume déplacé.** Pendant ce temps, un volume $V$ entre par la section 1, et le même volume sort par la section 2. Entre les deux, rien ne change : l'écoulement est permanent.

**Étape 2, le travail de la pression.** À l'entrée, la force $p_1 \, S_1$ pousse le fluide sur la longueur $V / S_1$ : son travail vaut $p_1 \, V$. À la sortie, la pression s'oppose au mouvement :

$$W_p = p_1 \, V - p_2 \, V$$

**Étape 3, le travail du poids.** Tout se passe comme si le volume $V$, de masse $\rho \, V$, passait de l'altitude $z_1$ à l'altitude $z_2$ :

$$W_{\text{poids}} = \rho \, V \, g \, (z_1 - z_2)$$

**Étape 4, l'énergie cinétique.** Sans frottement, sa variation est égale à la somme de ces deux travaux :

$$\frac{\rho \, V \, v_2^2}{2} - \frac{\rho \, V \, v_1^2}{2} = p_1 \, V - p_2 \, V + \rho \, V \, g \, (z_1 - z_2)$$

**Étape 5, la relation.** On divise par $V$, puis on regroupe les termes d'indice 1 à gauche et ceux d'indice 2 à droite.

**Conclusion.** On obtient $p_1 + \rho v_1^2 / 2 + \rho g z_1 = p_2 + \rho v_2^2 / 2 + \rho g z_2$, chaque terme étant en pascals, c'est-à-dire en joules par mètre cube.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Énoncé du théorème de Bernoulli » (même résultat, établi avec les équations locales)](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## La vidange d'un réservoir : la formule de Torricelli

Un jet sort d'un orifice placé à la profondeur $h$ sous la surface d'un grand réservoir ouvert. Sa vitesse vaut :

$$v = \sqrt{2 \, g \, h}$$

- $h$ est la hauteur de liquide au-dessus de l'orifice, en m ;
- $v$ est la vitesse du jet, en m/s, quel que soit le liquide.

Par exemple, sous 5 m de liquide, $v = \sqrt{2 \times 9{,}81 \times 5} \approx 9{,}9$ m/s.

**Ce que cela représente.**

- **Données.** Un orifice de Ø 20 mm, 2 m sous la surface d'un réservoir d'eau.
- **Méthode.** On calcule $v = \sqrt{2 \, g \, h}$, puis $Q = S \, v$ avec $S = \pi d^2 / 4$.
- **Résultat.** $v = \sqrt{2 \times 9{,}81 \times 2} \approx 6{,}26$ m/s et $Q \approx 1{,}97 \times 10^{-3}$ m³/s, soit 118 L/min.
- **Interprétation.** Le jet sort à la vitesse d'un objet qui tomberait de 2 m.

Un orifice réel débite moins, car le jet se resserre à la sortie. On multiplie le débit par un **coefficient de débit** $C_d$, voisin de 0,62 pour un orifice à arête vive. C'est une valeur mesurée.

![Vidange d'un réservoir par un orifice placé 2 m sous la surface libre : entre la surface, où p = p_atm et v ≈ 0, et le jet, où p = p_atm, Bernoulli donne v = √(2 g h) ≈ 6,26 m/s ; c'est la vitesse d'une chute libre de 2 m ; par un orifice de Ø 20 mm, le débit idéal vaut ≈ 118 L/min](img/ber-torricelli.svg)

::: demonstration La formule de Torricelli

**Données.** La surface libre et le jet sont à la pression atmosphérique $p_{\text{atm}}$. Le réservoir est large : la surface descend si lentement que sa vitesse est négligée.

**On cherche.** La vitesse $v$ du jet.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli entre la surface et le jet, l'altitude étant comptée depuis l'orifice.

:::: calcul Vitesse du jet
- [3] On écrit les trois termes de chaque côté :

  $$p_{\text{atm}} + 0 + \rho \, g \, h = p_{\text{atm}} + \frac{\rho \, v^2}{2} + 0$$

- [4] On retire $p_{\text{atm}}$ des deux côtés, puis on multiplie par $2 / \rho$ :

  $$2 \, g \, h = v^2$$

- [1] Une vitesse est positive, on garde la racine positive :

  $$v = \sqrt{2 \, g \, h}$$

::::

**Conclusion.** La vitesse, en m/s, ne dépend que de la hauteur de liquide, ni de sa masse volumique, ni du diamètre de l'orifice.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Formule de Torricelli »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## Mesurer un débit et une vitesse : Venturi et Pitot

Un **tube de Venturi** est un rétrécissement calibré. On mesure la différence de pression $\Delta p$ entre l'entrée, de section $S_1$, et le col, de section $S_2$. La vitesse au col vaut :

$$v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}} \qquad Q = S_2 \, v_2$$

Un **tube de Pitot** arrête le fluide devant son orifice. La pression y monte de la **pression dynamique** $\rho \, v^2 / 2$, ce qui donne la vitesse :

$$v = \sqrt{\frac{2 \, \Delta p}{\rho}}$$

- $\Delta p$ est la différence de pression mesurée, en Pa ;
- $S_1$ et $S_2$ sont les sections de l'entrée et du col, en m² ;
- $\rho$ est la masse volumique du fluide qui circule, en kg/m³.

Par exemple, dans l'eau, un Pitot qui mesure 2 000 Pa indique $\sqrt{2 \times 2\,000 / 1\,000} = 2$ m/s.

**Ce que cela représente.**

- **Données.** Un tube de Pitot dans un écoulement d'eau à 1,5 m/s.
- **Méthode.** La différence de pression vaut $\Delta p = \rho \, v^2 / 2$, et la dénivellation $\Delta h = \Delta p / (\rho \, g)$.
- **Résultat.** $\Delta p = 1\,000 \times 1{,}5^2 / 2 = 1\,125$ Pa, et $\Delta h = 1\,125 / 9\,810 \approx 0{,}115$ m, soit 11,5 cm d'eau.
- **Interprétation.** La pression dynamique croît comme le carré de la vitesse : à faible vitesse, la mesure devient délicate.

![Tube de Venturi : la conduite de Ø 50 mm se rétrécit en un col de Ø 25 mm ; au col, la vitesse est 4 fois plus grande et la pression plus faible ; deux tubes piézométriques montrent la différence de niveau Δh = Δp / (ρ g) ; mesurer Δp donne le débit, Q = S₂ √(2 Δp / (ρ (1 − (S₂ / S₁)²)))](img/ber-venturi.svg)

![Tube de Pitot dans un écoulement d'eau à 1,5 m/s : l'orifice de face arrête le fluide et mesure la pression totale p + ρ v² / 2 ; l'orifice latéral mesure la pression statique p ; leur différence vaut la pression dynamique ρ v² / 2 = 1 125 Pa, d'où v = √(2 Δp / ρ)](img/ber-pitot.svg)

::: demonstration Les vitesses du Pitot et du Venturi

**Données.** Le fluide est parfait et incompressible. Dans chaque appareil, les deux points comparés sont à la même altitude.

**On cherche.** La vitesse en fonction de la différence de pression mesurée $\Delta p$.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli, puis on isole la vitesse.

:::: calcul Tube de Pitot
- [3] Loin du tube, la pression est $p$ et la vitesse $v$. Au point d'arrêt, la vitesse est nulle et la pression $p_t$ :

  $$p + \frac{\rho \, v^2}{2} = p_t$$

- [4] L'appareil mesure $\Delta p = p_t - p$ :

  $$\frac{\rho \, v^2}{2} = \Delta p$$

- [1] On isole la vitesse, positive :

  $$v = \sqrt{\frac{2 \, \Delta p}{\rho}}$$

::::

:::: calcul Tube de Venturi
- [3] Entre l'entrée et le col, le théorème donne :

  $$\Delta p = p_1 - p_2 = \frac{\rho}{2} \left(v_2^2 - v_1^2\right)$$

- [4] Le débit se conserve, donc $v_1 = v_2 \, S_2 / S_1$. On remplace, puis on met $v_2^2$ en facteur :

  $$\Delta p = \frac{\rho \, v_2^2}{2} \left(1 - \left(\frac{S_2}{S_1}\right)^2\right)$$

- [1] On isole $v_2$. Le col est plus étroit que l'entrée, donc la parenthèse est positive :

  $$v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}}$$

::::

**Conclusion.** Les deux vitesses sont en m/s, avec $\Delta p$ en pascals et $\rho$ en kg/m³.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne, « Tube de Pitot » et « Énoncé du théorème de Bernoulli »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf)

:::

## La pompe ajoute de la charge

Entre l'entrée et la sortie d'une pompe, le fluide gagne la **hauteur manométrique** $H_m$ :

$$H_2 = H_1 + H_m$$

La puissance que la pompe donne au fluide est la **puissance hydraulique**. La puissance absorbée est plus grande, car la pompe a des pertes :

$$P_h = \rho \, g \, Q \, H_m \qquad P_{\text{absorbée}} = \frac{P_h}{\eta}$$

- $Q$ est le débit, en m³/s, et $H_m$ la hauteur manométrique, en m ;
- $P_h$ et $P_{\text{absorbée}}$ sont en watts ;
- $\eta$ est le rendement de la pompe, sans unité, entre 0 et 1.

Par exemple, pour monter 1 L/s d'eau de 10 m, il faut $1\,000 \times 9{,}81 \times 0{,}001 \times 10 = 98{,}1$ W.

**Ce que cela représente.**

- **Données.** Une pompe donne 5 m de charge à 2 L/s d'eau, avec un rendement de 0,5.
- **Méthode.** On calcule $P_h = \rho \, g \, Q \, H_m$, puis $P_{\text{absorbée}} = P_h / \eta$.
- **Résultat.** $P_h = 9\,810 \times 0{,}002 \times 5 = 98{,}1$ W et $P_{\text{absorbée}} = 98{,}1 / 0{,}5 = 196{,}2$ W.
- **Interprétation.** La moitié de l'énergie fournie est perdue dans la pompe : c'est la puissance absorbée qui fixe le moteur.

::: demonstration La puissance hydraulique d'une pompe

**Données.** Une pompe donne la hauteur $H_m$ à un liquide de masse volumique $\rho$, avec un débit $Q$ constant.

**On cherche.** La puissance $P_h$ reçue par le liquide.

**Raisonnement.** Démonstration directe : on calcule l'énergie gagnée par un volume $V$, puis on divise par la durée $t$.

**Étape 1, énergie.** Un mètre cube gagne l'énergie $\rho \, g \, H_m$, car la charge est cette énergie divisée par $\rho \, g$. Le volume $V$ gagne donc :

$$E = \rho \, g \, H_m \, V$$

**Étape 2, puissance.** La puissance est l'énergie divisée par la durée, et $V / t$ est le débit :

$$P_h = \frac{E}{t} = \rho \, g \, H_m \, \frac{V}{t} = \rho \, g \, Q \, H_m$$

**Conclusion.** $P_h$ est en watts. C'est la puissance $p \times Q$ du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md), car $\rho \, g \, H_m$ est une pression.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne, « Pompe »](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa | 2 bar en pied de colonne |
| $v$ | vitesse moyenne dans la section, en m/s | 1,5 m/s dans une conduite de Ø 50 mm |
| $z$ | altitude, en m | 3 m de montée |
| $H$ | charge, en m de fluide | environ 20,50 m |
| $H_m$ | hauteur manométrique d'une pompe, en m | environ 9,84 m |
| $C_d$ | coefficient de débit d'un orifice, sans unité | 0,62 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Débit et<br/>continuité (Tle)"] --> N["Bernoulli<br/>fluide parfait (BUT)"]
    E["Énergie<br/>mécanique (1ère)"] --> N
    F["Forces sur<br/>les parois (BUT)"] --> N
    H["Puissance<br/>hydraulique (BUT)"] --> N
    N --> R["Fluides réels<br/>pertes de charge"]
    click D href "../fil-7-fluides/debit-continuite.md"
    click E href "../fil-3-energie-puissance/energie-cinetique-potentielle.md"
    click F href "forces-pression-parois.md"
    click H href "../fil-7-fluides/puissance-hydraulique-verins.md"
```

La [continuité](../fil-7-fluides/debit-continuite.md) disait comment la vitesse change avec la section ; Bernoulli dit ce que devient la pression. Le théorème étend à un fluide la conservation de l'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md). Sans vitesse, il redonne la statique du [cours précédent](forces-pression-parois.md) : $p + \rho g z$ est constant.

Le fluide parfait est une limite. Un fluide réel frotte, et sa charge baisse le long de la conduite : c'est la **perte de charge**, objet du cours suivant du fil 8.

# Exemple travaillé

**Une conduite d'eau monte de 3 m en se rétrécissant.** Au point 1, la conduite a un diamètre de 50 mm, l'eau y circule à 1,5 m/s sous 2 bar relatifs. Au point 2, 3 m plus haut, le diamètre n'est plus que de 25 mm.

On cherche le débit, la vitesse et la pression au point 2, en fluide parfait.

**Étape 1, le débit et la vitesse.** Le débit se conserve, $Q = S_1 v_1 = S_2 v_2$, avec $S = \pi D^2 / 4$ :

$$Q = \frac{\pi \, D_1^2}{4} \, v_1 = \frac{\pi \times 0{,}05^2}{4} \times 1{,}5 \approx 2{,}945 \times 10^{-3} \text{ m}^3/\text{s} \qquad v_2 = v_1 \left(\frac{D_1}{D_2}\right)^2 = 1{,}5 \times \left(\frac{50}{25}\right)^2 = 6 \text{ m/s}$$

Soit ≈ 176,7 L/min.

**Étape 2, Bernoulli entre 1 et 2.** On prend $z_1 = 0$ et $z_2 = 3$ m, avec des pressions relatives, et on isole $p_2$ :

$$p_2 = p_1 + \frac{\rho \left(v_1^2 - v_2^2\right)}{2} - \rho \, g \, z_2 = 200\,000 + 1\,125 - 18\,000 - 29\,430 = 153\,695 \text{ Pa}$$

**Étape 3, la lecture.** La pression tombe de 2 bar à 1,54 bar. Monter de 3 m coûte 29,4 kPa ; accélérer l'eau de 1,5 à 6 m/s coûte 16,9 kPa.

**Étape 4, contrôler.** On refait le calcul en hauteurs. La charge au point 1 vaut 20,50 m ; au point 2, $3 + 15{,}67 + 1{,}83 = 20{,}50$ m. C'est bien la même.

![Conduite d'eau qui monte de 3 m en passant de Ø 50 mm à Ø 25 mm, débit ≈ 176,7 L/min : au point 1, v₁ = 1,5 m/s et p₁ = 2 bar ; au point 2, la vitesse vaut 6 m/s ; Bernoulli donne p₂ = 2 bar + 1 125 Pa − 18 000 Pa − 29 430 Pa ≈ 1,54 bar ; la pression perd ≈ 16,9 kPa pour la vitesse et ≈ 29,4 kPa pour l'altitude](img/ber-graphe-ex.svg)

**Sur le schéma.**

- **La conduite.** Le diamètre est divisé par 2 : la section par 4, la vitesse multipliée par 4.
- **Le bilan.** L'énergie cinétique est multipliée par 16 : de 1 125 Pa à 18 000 Pa.
- **Interprétation.** Un rétrécissement coûte de la pression même sans frottement : c'est le carré de la vitesse qui compte.

# Pièges classiques

> **Piège classique** : croire que la vitesse double quand le diamètre est divisé par 2. **Copie fautive :** « Ø 50 vers Ø 25 : $v_2 = 2 \times 1{,}5 = 3$ m/s ». **Diagnostic :** la section varie comme le carré du diamètre. **Correction :** la section est divisée par 4, donc $v_2 = 6$ m/s. L'énergie cinétique est multipliée par 16.

> **Piège n°2** : mélanger pressions relatives et absolues. **Copie fautive :** « à la surface du bac, $p = 1$ bar ; dans le jet, $p = 0$ ». **Diagnostic :** la première est absolue, la seconde relative. **Correction :** les deux valent $p_{\text{atm}}$ et s'annulent. L'erreur ajoute environ 10 m de charge fictive.

> **Piège n°3** : oublier la pompe entre les deux points. **Copie fautive :** « la charge se conserve, donc $H_{\text{jet}} = H_{\text{bac}} = 0$ ». **Diagnostic :** la pompe donne de l'énergie au fluide. **Correction :** on écrit $H_2 = H_1 + H_m$.

> **Piège n°4** : croire que la pression est plus forte dans le rétrécissement. **Copie fautive :** « au col, l'eau est serrée, donc $p_2 > p_1$ ». **Diagnostic :** au col, le fluide va plus vite, et cette énergie vient de la pression. **Correction :** à altitude égale, $p_2 < p_1$.

> **Piège n°5** : appliquer le théorème à une longue conduite réelle. **Copie fautive :** « 200 m de conduite horizontale, même diamètre : la pression ne change pas ». **Diagnostic :** un fluide réel frotte sur toute la longueur. **Correction :** on retire la perte de charge, comme dans le [cours suivant](pertes-de-charge-fluides-reels.md).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La charge dans la conduite d'eau de l'atelier

**Difficulté : 1/5**

Au pied d'un bâtiment, l'eau circule dans une conduite de Ø 40 mm à 2 m/s, sous une pression relative de 2,5 bar. La même conduite monte ensuite de 4 m pour alimenter une machine à laver les pièces. On raisonne en fluide parfait ($\rho = 1\,000$ kg/m³, $g = 9{,}81$ N/kg), et l'altitude se compte depuis le pied.

1. Calculer la hauteur de pression au pied.
2. Calculer la hauteur de vitesse au pied.
3. En déduire la charge $H$.
4. La vitesse change-t-elle en haut ?
5. Calculer la pression en haut, en bar.

**Solution**

1. **Hauteur de pression.** $p / (\rho g) = 250\,000 / 9\,810 \approx 25{,}48$ m.

2. **Hauteur de vitesse.** $v^2 / (2 g) = 4 / 19{,}62 \approx 0{,}204$ m.

3. **Charge.** $H = z + p / (\rho g) + v^2 / (2 g) \approx 0 + 25{,}484 + 0{,}204 \approx 25{,}69$ m.

4. **Vitesse en haut.** Le diamètre et le débit sont les mêmes : la vitesse reste 2 m/s.

5. **Pression en haut.** La charge se conserve et les hauteurs de vitesse sont égales :

   $$p_2 = p_1 - \rho \, g \, z_2 = 250\,000 - 9\,810 \times 4 = 210\,760 \text{ Pa}$$

   La pression en haut vaut 2,11 bar.

![Exercice 1 : ligne de charge de la conduite de Ø 40 mm ; la charge reste ≈ 25,69 m ; au pied, ≈ 25,48 m de pression et ≈ 0,204 m de vitesse ; en haut, 4 m d'altitude, la vitesse reste 2 m/s et la pression tombe à ≈ 2,11 bar](img/ber-charge-conduite.svg)

**Sur le schéma.**

- **Les deux barres.** Chacune empile l'altitude, la hauteur de pression et la hauteur de vitesse : leur total est le même, ≈ 25,69 m.
- **La part grise.** En haut, les 4 m d'altitude prennent la place d'autant de hauteur de pression.
- **Interprétation.** Monter de 10 m coûte environ 1 bar à l'eau : c'est la règle à retenir pour les étages d'un bâtiment.

## Exercice 2 — La vidange du bac d'huile soluble

**Difficulté : 2/5**

Un bac d'huile soluble, assimilée à de l'eau, se vide par un orifice de Ø 10 mm placé 1,5 m sous la surface. Le bac est assez grand pour que la surface descende très lentement.

1. Calculer la vitesse du jet.
2. Calculer le débit idéal.
3. Calculer le débit réel, avec un coefficient de débit de 0,62.
4. De combien faut-il augmenter la hauteur pour doubler la vitesse du jet ?

**Solution**

1. **Vitesse.** $v = \sqrt{2 \, g \, h} = \sqrt{2 \times 9{,}81 \times 1{,}5} \approx 5{,}42$ m/s.

2. **Débit idéal.** $S = \pi \times 0{,}005^2 \approx 7{,}854 \times 10^{-5}$ m² :

   $$Q = S \, v \approx 7{,}854 \times 10^{-5} \times 5{,}425 \approx 4{,}26 \times 10^{-4} \text{ m}^3/\text{s}$$

   On multiplie par 60 000 : 25,6 L/min.

3. **Débit réel.** $0{,}62 \times 25{,}56 \approx 15{,}8$ L/min.

4. **Doubler la vitesse.** La vitesse varie comme $\sqrt{h}$ : il faut une hauteur 4 fois plus grande, $4 \times 1{,}5 = 6$ m. C'est 4,5 m de plus.

![Vitesse de sortie v = √(2 g h) en fonction de la hauteur d'huile soluble au-dessus de l'orifice : ≈ 3,13 m/s à 0,5 m, ≈ 4,43 m/s à 1 m, ≈ 5,42 m/s à 1,5 m, ≈ 6,26 m/s à 2 m ; à 1,5 m, un orifice de Ø 10 mm laisse passer ≈ 25,6 L/min en fluide parfait, et ≈ 15,8 L/min avec le coefficient de débit 0,62](img/ber-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** La vitesse suit une racine carrée : elle monte vite au début, puis de moins en moins.
- **Le point rouge.** À 1,5 m, le jet sort à ≈ 5,42 m/s.
- **Interprétation.** Quand le bac se vide, le débit baisse : la vidange ralentit en fin de course.

## Exercice 3 — Le débitmètre à Venturi

**Difficulté : 3/5**

Sur la conduite d'eau de refroidissement, de Ø 50 mm, un tube de Venturi a un col de Ø 25 mm. Le capteur mesure une différence de pression de 12 kPa entre l'entrée et le col.

1. Calculer le rapport $S_2 / S_1$ des sections.
2. Calculer la vitesse au col.
3. En déduire la vitesse dans la conduite.
4. Calculer le débit, en L/min.
5. Quelle différence de niveau verrait-on entre deux tubes piézométriques, des tubes verticaux ouverts où l'eau monte ?

**Solution**

1. **Sections.** $S_2 / S_1 = (25 / 50)^2 = 0{,}25$.

2. **Vitesse au col.** Le carré du rapport vaut 0,0625 :

   $$v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}} = \sqrt{\frac{24\,000}{1\,000 \times 0{,}9375}} \approx 5{,}06 \text{ m/s}$$

3. **Vitesse dans la conduite.** $v_1 = 0{,}25 \times 5{,}06 \approx 1{,}26$ m/s.

4. **Débit.** $Q = S_2 \, v_2 = \pi \times 0{,}0125^2 \times 5{,}06 \approx 2{,}48 \times 10^{-3}$ m³/s, soit 149 L/min.

5. **Différence de niveau.** Dans les tubes, l'eau est au repos : $\Delta h = \Delta p / (\rho g) = 12\,000 / 9\,810 \approx 1{,}22$ m.

![Débitmètre à Venturi sur la conduite d'eau de refroidissement : Ø 50 mm, col de Ø 25 mm, différence de pression mesurée Δp = 12 kPa, soit ≈ 1,22 m d'eau entre les deux tubes : au col, v₂ ≈ 5,06 m/s ; en amont, v₁ ≈ 1,26 m/s ; débit Q ≈ 2,48 L/s, soit ≈ 149 L/min](img/ber-graphe-ex2.svg)

**Sur le schéma.**

- **Les deux tubes.** Le niveau est plus bas au col : la pression y est plus faible.
- **Les flèches.** L'eau va 4 fois plus vite au col qu'en amont.
- **Interprétation.** Le Venturi n'a aucune pièce mobile : il ne mesure qu'une différence de pression, et le débit en découle.

## Exercice 4 — Le tube de Pitot de la gaine d'aspiration

**Difficulté : 3/5**

La gaine rectangulaire qui aspire les fumées d'un poste de soudage mesure 200 mm × 300 mm. Un tube de Pitot, placé dans l'axe, mesure une différence de 180 Pa entre la pression totale et la pression statique. L'air a une masse volumique de 1,2 kg/m³. On suppose la vitesse uniforme dans la section et l'air incompressible.

1. Montrer, avec le théorème de Bernoulli, que la vitesse vaut $v = \sqrt{2 \, \Delta p / \rho}$.
2. Calculer cette vitesse.
3. Calculer le débit d'air, en m³/s puis en m³/h.
4. Le Pitot est relié à un manomètre en U rempli d'eau. Quelle dénivellation affiche-t-il ?

**Solution**

1. **Relation.** Au nez du tube, l'air s'arrête. À la même altitude, Bernoulli s'écrit $p + \rho v^2 / 2 = p_t$. Avec $\Delta p = p_t - p$, on isole $v^2 = 2 \, \Delta p / \rho$, puis la racine positive.

2. **Vitesse.** $v = \sqrt{2 \times 180 / 1{,}2} = \sqrt{300} \approx 17{,}32$ m/s.

3. **Débit.** $S = 0{,}2 \times 0{,}3 = 0{,}06$ m² et $Q = S \, v = 0{,}06 \times 17{,}32 \approx 1{,}039$ m³/s. On multiplie par 3 600 : 3 741 m³/h.

4. **Manomètre.** C'est la masse volumique de l'eau du U qui compte : $\Delta h = \Delta p / (\rho_{\text{eau}} \, g) = 180 / 9\,810 \approx 0{,}0183$ m, soit 18,3 mm.

![Exercice 4 : vitesse de l'air mesurée par le tube de Pitot, v = √(2 Δp / ρ), en fonction de la différence de pression ; à 180 Pa, ≈ 17,32 m/s, soit ≈ 3 741 m³/h dans la gaine de 200 mm × 300 mm ; le manomètre à eau affiche ≈ 18,3 mm](img/ber-pitot-gaine.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse suit la racine carrée de la différence de pression.
- **Le point rouge.** À 180 Pa, l'air va à ≈ 17,32 m/s.
- **Interprétation.** Quatre fois plus de différence de pression ne donne que deux fois plus de vitesse : aux faibles vitesses, le Pitot devient peu précis.

## Exercice 5 — Le siphon qui vide le bac de rinçage

**Difficulté : 4/5**

On vide un bac de rinçage par un tuyau souple de Ø 20 mm, utilisé en siphon. Le tuyau passe par-dessus le bord du bac. Son point haut est 0,8 m au-dessus de la surface de l'eau, et sa sortie, à l'air libre, 1,2 m en dessous.

On raisonne en fluide parfait. La pression atmosphérique vaut 101 325 Pa, et l'eau à 20 °C bout sous 2 340 Pa.

1. Calculer la vitesse de l'eau dans le tuyau.
2. Calculer le débit, en L/min.
3. Calculer la pression absolue au point haut du siphon.
4. Jusqu'à quelle hauteur au-dessus de la surface peut-on placer le point haut sans que l'eau s'y vaporise ?

**Solution**

1. **Vitesse.** Entre la surface et la sortie, les pressions sont égales. C'est la formule de Torricelli avec 1,2 m de dénivellation :

   $$v = \sqrt{2 \times 9{,}81 \times 1{,}2} \approx 4{,}85 \text{ m/s}$$

2. **Débit.** $Q = \pi \times 0{,}01^2 \times 4{,}852 \approx 1{,}524 \times 10^{-3}$ m³/s, soit 91,5 L/min.

3. **Point haut.** Le tuyau garde le même diamètre, donc l'eau y a la même vitesse partout. Entre le point haut et la sortie, seule l'altitude change, de $0{,}8 + 1{,}2 = 2$ m :

   $$p_{\text{haut}} = p_{\text{atm}} - \rho \, g \times 2 = 101\,325 - 19\,620 = 81\,705 \text{ Pa}$$

4. **Limite.** À la hauteur $h$ au-dessus de la surface, il faut $p_{\text{atm}} - \rho g (h + 1{,}2) \geq 2\,340$ Pa. On isole $h$ :

   $$h \leq \frac{101\,325 - 2\,340}{9\,810} - 1{,}2 \approx 8{,}89 \text{ m}$$

![Exercice 5 : siphon de Ø 20 mm ; point haut 0,8 m au-dessus de la surface, sortie 1,2 m en dessous ; vitesse ≈ 4,85 m/s, débit ≈ 91,5 L/min ; pression absolue au point haut 81 705 Pa ; au-delà de ≈ 8,89 m de hauteur, l'eau s'y vaporiserait](img/ber-siphon.svg)

**Sur le schéma.**

- **Le tuyau.** Il monte de 0,8 m, puis descend jusqu'à 1,2 m sous la surface.
- **Le point haut.** La pression y tombe à 81 705 Pa, sous la pression atmosphérique.
- **Interprétation.** C'est la sortie, plus basse que la surface, qui fixe le débit ; le point haut ne fait que baisser la pression, jusqu'à la limite de vaporisation.

## Exercice 6 — L'arrosage centralisé de l'atelier

**Difficulté : 4/5**

Une pompe aspire l'huile soluble, assimilée à de l'eau, dans un bac. Elle la refoule par une conduite de Ø 25 mm jusqu'à une rampe placée 2,5 m au-dessus de la surface du bac. La rampe alimente 8 buses de Ø 4 mm. Chaque jet doit sortir à 12 m/s pour casser les copeaux.

La sortie de la pompe est à 0,3 m au-dessus de la surface, et son rendement vaut 0,55. On raisonne en fluide parfait.

![Arrosage centralisé de l'atelier : une pompe aspire l'huile soluble dans un bac, la refoule dans une conduite de Ø 25 mm jusqu'à une rampe placée 2,5 m au-dessus de la surface du bac ; la rampe alimente 8 buses de Ø 4 mm, dont chaque jet doit sortir à 12 m/s ; rendement de la pompe 0,55 ; moteurs disponibles : 0,18 kW et 0,25 kW](img/ber-montage.svg)

1. Calculer le débit total.
2. Écrire Bernoulli avec la pompe entre la surface du bac et un jet, puis en déduire la hauteur manométrique.
3. Calculer la vitesse dans la conduite.
4. Calculer la pression à la sortie de la pompe.
5. Calculer la puissance hydraulique, puis la puissance absorbée.
6. Choisir le moteur entre 0,18 kW et 0,25 kW.

**Solution**

1. **Débit.** On additionne les 8 buses : $Q = 8 \times \pi \times 0{,}002^2 \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s, soit 72,4 L/min.

2. **Hauteur manométrique.** À la surface du bac, la charge est nulle. Dans le jet, la pression relative est nulle :

   $$H_m = z_{\text{jet}} + \frac{v_{\text{jet}}^2}{2 g} = 2{,}5 + \frac{144}{19{,}62} \approx 9{,}84 \text{ m}$$

3. **Vitesse dans la conduite.** $v = Q / S = (1{,}206 \times 10^{-3}) / (4{,}909 \times 10^{-4}) \approx 2{,}46$ m/s.

4. **Pression.** À la sortie de la pompe, on retire l'altitude et la hauteur de vitesse, 0,31 m :

   $$\frac{p}{\rho \, g} = H_m - z - \frac{v^2}{2 g} \approx 9{,}84 - 0{,}30 - 0{,}31 = 9{,}23 \text{ m}$$

   On multiplie par 9 810 N/m³ : $p \approx 90\,600$ Pa, soit 0,906 bar.

5. **Puissances.** $P_h = \rho \, g \, Q \, H_m = 9\,810 \times 1{,}206 \times 10^{-3} \times 9{,}84 \approx 116$ W, et $P_{\text{absorbée}} = 116 / 0{,}55 \approx 212$ W.

6. **Moteur.** 0,18 kW ne suffit pas : on prend 0,25 kW. Les pertes de charge du cours suivant augmenteront encore ce besoin.

![Charges le long du circuit d'arrosage : à la surface du bac, H = 0 ; la pompe ajoute H_m ≈ 9,84 m ; à la sortie de la pompe, z = 0,3 m, p / (ρ g) ≈ 9,23 m, soit ≈ 0,906 bar, v² / (2 g) ≈ 0,31 m ; dans la rampe, z = 2,5 m, p / (ρ g) ≈ 7,03 m, soit ≈ 0,69 bar ; au jet, z = 2,5 m, p = 0 et v² / (2 g) ≈ 7,34 m ; débit ≈ 72,4 L/min, puissance hydraulique ≈ 116 W, moteur ≈ 212 W](img/ber-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne rouge.** En fluide parfait, la charge reste à ≈ 9,84 m de la pompe jusqu'aux jets.
- **Les barres.** La hauteur de pression de la rampe, ≈ 7,03 m, et sa hauteur de vitesse, ≈ 0,31 m, deviennent la hauteur de vitesse des jets, ≈ 7,34 m.
- **Interprétation.** Les trois quarts de la charge servent à la vitesse des jets : diminuer cette vitesse est le premier levier pour économiser de l'énergie.

## Exercice 7 — Vider la cuve de trempe pendant l'arrêt (exercice pivot : choisir la vanne de vidange)

**Difficulté : 5/5**

Pour l'entretien annuel, on vide la cuve de trempe par un orifice au fond, équipé d'une vanne. La cuve a une section horizontale constante $A = 2$ m² et contient 1,2 m d'huile, assimilée à un fluide parfait. Le coefficient de débit de l'orifice vaut 0,62.

L'arrêt prévoit 30 min pour la vidange. Le bac de décantation, en aval, n'accepte pas plus de 200 L/min. Le catalogue propose des vannes de Ø 30, 35 et 40 mm.

![Exercice 7 : cuve de trempe de section 2 m², 1,2 m d'huile au départ, vidée par un orifice au fond de coefficient de débit 0,62 ; vannes de Ø 30, 35 ou 40 mm ; vidange en moins de 30 min et débit de pointe sous 200 L/min vers le bac de décantation](img/ber-vidange-cuve.svg)

**Rappel.** [Équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) : une équation qui relie $h$ et sa dérivée $\mathrm{d}h / \mathrm{d}t$ se résout ici en séparant les variables, $h$ d'un côté et $t$ de l'autre.

**Rappel.** [Calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) : une primitive de $h^{-1/2}$ est $2 \sqrt{h}$, donc $\int_0^{h_0} h^{-1/2} \, \mathrm{d}h = 2 \sqrt{h_0}$.

1. Avec la formule de Torricelli et la conservation du volume, montrer que $A \, \dfrac{\mathrm{d}h}{\mathrm{d}t} = -C_d \, s \sqrt{2 \, g \, h}$, où $s$ est la section de l'orifice.
2. En séparant les variables, montrer que la durée de vidange vaut $T = \dfrac{A}{C_d \, s} \sqrt{\dfrac{2 \, h_0}{g}}$.
3. Calculer la durée de vidange pour chaque vanne.
4. Calculer le débit de pointe pour chaque vanne.
5. Choisir la vanne.

**Solution**

1. **Équation.** Le débit sortant vaut $C_d \, s \sqrt{2 g h}$. Il fait baisser le volume $A \, h$ de la cuve, d'où le signe moins.

2. **Durée.** On sépare les variables, puis on intègre de $h_0$ à 0 et de 0 à $T$. La démonstration ci-dessous détaille le calcul.

3. **Durées.** La racine $\sqrt{2 h_0 / g}$ vaut 0,4946 s. Pour Ø 35 mm, $s \approx 9{,}621 \times 10^{-4}$ m² :

   $$T = \frac{2}{0{,}62 \times 9{,}621 \times 10^{-4}} \times 0{,}4946 \approx 1\,658 \text{ s}$$

   C'est 27,6 min. De même, Ø 30 mm demande 37,6 min et Ø 40 mm 21,2 min.

4. **Débits de pointe.** Le débit est maximal au départ, à la vitesse $\sqrt{2 \, g \, h_0} \approx 4{,}852$ m/s. $Q_0 = C_d \, s \sqrt{2 \, g \, h_0}$ vaut 127,6 L/min pour Ø 30 mm, 173,7 L/min pour Ø 35 mm et 226,8 L/min pour Ø 40 mm.

5. **Choix.** Ø 30 mm est trop lent. Ø 40 mm dépasse le débit admis par le bac de décantation.

**Décision : vanne de Ø 35 mm.** La cuve se vide en 27,6 min, avec un débit de pointe de 173,7 L/min.

::: demonstration

**Données.** Une cuve de section $A$ contient une hauteur $h_0$ de liquide. Elle se vide par un orifice de section $s$ et de coefficient de débit $C_d$.

**On cherche.** La durée $T$ de la vidange.

**Raisonnement.** Démonstration directe : on applique la formule de Torricelli à chaque instant, car la surface descend lentement, puis on résout l'équation différentielle obtenue.

:::: calcul Durée de vidange
- [3] Pendant $\mathrm{d}t$, le volume sorti est égal à la baisse du volume de la cuve :

  $$-A \, \mathrm{d}h = C_d \, s \sqrt{2 \, g \, h} \, \mathrm{d}t$$

- [4] On met $h$ d'un côté et $t$ de l'autre :

  $$\frac{\mathrm{d}h}{\sqrt{h}} = -\frac{C_d \, s \sqrt{2 \, g}}{A} \, \mathrm{d}t$$

- [4] On intègre, de $h_0$ à 0 à gauche et de 0 à $T$ à droite :

  $$-2 \sqrt{h_0} = -\frac{C_d \, s \sqrt{2 \, g}}{A} \, T$$

- [1] On isole $T$, puis on simplifie avec $2 / \sqrt{2} = \sqrt{2}$ :

  $$T = \frac{2 \, A \sqrt{h_0}}{C_d \, s \sqrt{2 \, g}} = \frac{A}{C_d \, s} \sqrt{\frac{2 \, h_0}{g}}$$

::::

**Conclusion.** La durée, en secondes, est proportionnelle à la section de la cuve et inversement proportionnelle à celle de l'orifice.

:::

Le programme compare les trois vannes. Changez la hauteur d'huile ou la limite de débit pour refaire le choix.

```python run
from math import pi, sqrt

tank_area = 2.0         # section de la cuve, en m²
oil_height = 1.2        # hauteur d'huile au départ, en m
discharge = 0.62        # coefficient de débit de l'orifice
gravity = 9.81
time_limit = 30         # durée maximale, en min
flow_limit = 200        # débit maximal, en L/min

for diameter in [30, 35, 40]:
    hole_area = pi * (diameter / 1000) ** 2 / 4
    root = sqrt(2 * oil_height / gravity)
    minutes = tank_area / (discharge * hole_area) * root / 60
    speed = sqrt(2 * gravity * oil_height)
    flow = discharge * hole_area * speed * 60000
    fits = minutes <= time_limit and flow <= flow_limit
    verdict = "convient" if fits else "à écarter"
    line = f"Ø {diameter} mm : {minutes:.1f} min, {flow:.1f} L/min"
    print(line.replace(".", ",") + ", " + verdict)
```

![Exercice 7 : hauteur d'huile dans la cuve de trempe pendant la vidange, h(t) = (√h₀ − C_d s √(2 g) t / (2 A))², pour les vannes de Ø 30, 35 et 40 mm ; vidange en ≈ 37,6 min, ≈ 27,6 min et ≈ 21,2 min ; limite de 30 min ; débits de pointe ≈ 127,6, ≈ 173,7 et ≈ 226,8 L/min, pour 200 L/min admis](img/ber-vidange-graphe.svg)

**Sur le graphe.**

- **Les trois courbes.** La hauteur baisse vite au début, puis de plus en plus lentement : le débit suit $\sqrt{h}$.
- **La droite verticale rouge.** C'est la limite de 30 min : la courbe de Ø 30 mm la dépasse.
- **Les pentes au départ.** Elles donnent le débit de pointe : celle de Ø 40 mm correspond à ≈ 226,8 L/min, trop pour le bac de décantation.
- **Interprétation.** La vanne de Ø 35 mm est le compromis : ≈ 27,6 min de vidange et ≈ 173,7 L/min au plus.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. Pour l'eau, le produit de la masse volumique par la pesanteur vaut 9 810 N/m³.

1. De l'eau passe de 2 m/s à 4 m/s dans une conduite horizontale. De combien de pascals sa pression baisse-t-elle ?
2. Un jet sort 0,8 m sous la surface d'un bac. Calculez sa vitesse.
3. Karim affirme : « Au col d'un Venturi, la pression est plus forte, car l'eau est serrée. » Vrai ou faux ? Justifiez par une phrase.
4. Une pompe donne 6 m de charge à 2 L/s d'eau. Calculez la puissance hydraulique.
5. Cette question vient du cours sur le débit et la continuité. Le diamètre d'une conduite est divisé par 3. Par combien la vitesse est-elle multipliée ?

**Solution**

1. **6 000 Pa.** L'énergie cinétique passe de 2 000 à 8 000 J pour 1 m³. À revoir : [Le théorème de Bernoulli](#le-theoreme-de-bernoulli).
2. **3,96 m/s.** On prend la racine carrée de 2 fois 9,81 fois 0,8. À revoir : [La vidange d'un réservoir](#la-vidange-d-un-reservoir-la-formule-de-torricelli).
3. **Faux.** Au col, l'eau va plus vite, et cette énergie est prise à la pression. À revoir : [L'énergie se conserve](#l-energie-se-conserve-le-long-d-une-ligne-de-courant).
4. **118 W.** On multiplie 9 810 par 0,002, puis par 6. À revoir : [La pompe ajoute de la charge](#la-pompe-ajoute-de-la-charge).
5. **Par 9.** La section est divisée par 9, et le débit ne change pas. À revoir : [débit et continuité](../fil-7-fluides/debit-continuite.md).

## L'essentiel

- Le long d'une ligne de courant d'un fluide parfait, l'énergie se conserve.
  - $\boldsymbol{p + \dfrac{\rho \, v^2}{2} + \rho \, g \, z = \text{constante}}$
- En mètres de fluide, c'est la charge.
  - $\boldsymbol{H = z + \dfrac{p}{\rho \, g} + \dfrac{v^2}{2 \, g}}$
- Un jet sort à la vitesse d'une chute libre.
  - $\boldsymbol{v = \sqrt{2 \, g \, h}}$
- Une pompe ajoute de la charge.
  - $\boldsymbol{P_h = \rho \, g \, Q \, H_m}$
- Image mentale : trois vases reliés, pression, vitesse et altitude. Quand l'un se remplit, un autre se vide, et le total ne change pas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer la charge d'un écoulement | $H = p / (\rho g) + v^2 / (2 g) + z$ | Exercice 1 |
| Trouver une pression dans une conduite | Bernoulli entre deux points | Exemple travaillé |
| Vitesse d'un jet de vidange | $v = \sqrt{2 g h}$, puis $C_d$ | Exercice 2 |
| Mesurer un débit | Venturi : $Q = S_2 \sqrt{2 \Delta p / (\rho (1 - (S_2 / S_1)^2))}$ | Exercice 3 |
| Mesurer une vitesse | Pitot : $v = \sqrt{2 \Delta p / \rho}$ | Exercice 4 |
| Vérifier un siphon | pression absolue au point haut, $p_{\text{atm}} - \rho g \, \Delta z$ avec $\Delta z$ du point haut à la sortie ; à garder au-dessus de la pression de vaporisation | Exercice 5 |
| Choisir une pompe | $H_m$, puis $P = \rho g Q H_m / \eta$ | Exercice 6 |
| Durée de vidange d'une cuve | $T = (A / (C_d s)) \sqrt{2 h_0 / g}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 4 « Équations de bilan », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre4.pdf) : preuves « Le théorème de Bernoulli par un bilan d'énergie », « La formule de Torricelli » et « Les vitesses du Pitot et du Venturi ».
- [Christophe Ancey, *Mécanique des fluides*, chapitre 7 « Écoulements en charge », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre7.pdf) : preuve « La puissance hydraulique d'une pompe ».

## Vidéos et liens

- [Vidéos : théorème de Bernoulli, explication et exemples (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+Bernoulli+m%C3%A9canique+des+fluides)
- [Vidéos : tube de Venturi et débitmètre (YouTube)](https://www.youtube.com/results?search_query=tube+de+Venturi+d%C3%A9bitm%C3%A8tre+Bernoulli)
- [Vidéos : hauteur manométrique d'une pompe (YouTube)](https://www.youtube.com/results?search_query=hauteur+manom%C3%A9trique+pompe+Bernoulli+g%C3%A9n%C3%A9ralis%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
