---
id: Timmy-PHY-MFL-BFLU-001
titre: Écoulement d'un fluide parfait : théorème de Bernoulli
niveau: avance
classe: BAC+2
tags: [but-gmp, mécanique des fluides, Bernoulli, fluide parfait, charge, Torricelli, Venturi, tube de Pitot, pompe]
ordre: 2
resume: Pour un fluide parfait et incompressible en écoulement permanent, la quantité p + ρ v² / 2 + ρ g z se conserve le long d'une ligne de courant ; divisée par ρ g, c'est la charge H, en mètres. Une section étroite accélère le fluide et fait baisser sa pression. Le théorème donne la vitesse d'un jet, v = √(2 g h), le débit d'un Venturi, la vitesse mesurée par un tube de Pitot, et la hauteur qu'une pompe doit fournir, P = ρ g Q H_m.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [forces de pression sur les parois](forces-pression-parois.md) (BUT), [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle), [énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère) · outil maths : [racine carrée et fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [les fluides réels et les pertes de charge](pertes-de-charge-fluides-reels.md) (BUT), le choix d'une pompe

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Terminale (spécialité, 2019), partie « Modéliser l'écoulement d'un fluide », étudie l'écoulement d'un fluide en régime permanent, le débit volumique d'un fluide incompressible et sa conservation, la relation de Bernoulli, fournie, et l'effet Venturi. Il ne nomme ni le fluide parfait, ni la ligne de courant, ni la viscosité, ni la charge, ni le tube de Pitot, ni la formule de Torricelli ; une ressource d'Éduscol pour la Terminale (« Enseignement de la relation de Bernoulli : aspects didactiques », juin 2020) étudie toutefois la vidange de Torricelli, l'effet Venturi et le tube de Prandtl, une variante du tube de Pitot. En série STI2D, le programme de physique-chimie et mathématiques de Terminale étudie la pression dans un fluide au repos et renvoie la dynamique des fluides à l'enseignement supérieur. Ce cours de BAC+2 reprend la relation de Bernoulli, l'écrit en hauteurs, la charge, et l'applique à la mesure des débits et au choix d'une pompe.

## Un fluide parfait qui s'écoule

<!-- zone-niveau fluide-parfait : Terminale → BAC+2 -->
::: niveau Terminale
En Terminale, on étudie l'**écoulement d'un fluide en régime permanent** : en chaque point de la conduite, la vitesse et la pression du fluide ne changent pas au cours du temps. On suppose le fluide **incompressible** : son volume ne varie pas, si bien que le **débit volumique** se conserve d'une section à l'autre, $Q = S_1 \times v_1 = S_2 \times v_2$ (cours de [débit et continuité](../fil-7-fluides/debit-continuite.md)). Exemple du cours : dans une conduite de Ø 50 mm, l'eau circule à 1,5 m/s ; le débit vaut $\pi \times 0{,}05^2 / 4 \times 1{,}5 \approx 2{,}945 \times 10^{-3}$ m³/s, soit ≈ 176,7 L/min. Là où le diamètre passe à 25 mm, il est divisé par 2, la section est divisée par 4, et la vitesse est multipliée par 4 : $1{,}5 \times 4 = 6$ m/s.

Ce cours ajoute une hypothèse : le fluide est **parfait**, c'est-à-dire qu'il ne frotte ni sur les parois ni sur lui-même. Un fluide réel frotte toujours un peu : une huile épaisse coule plus difficilement que l'eau, et cette résistance du fluide à l'écoulement s'appelle la **viscosité**. Elle n'est pas au programme de physique-chimie de Terminale ; la relation de Bernoulli, fournie en Terminale, ne s'applique que si l'on peut la négliger. Le fluide parfait est une idéalisation, comme le solide qui glisse sans frottement : il décrit bien l'eau ou l'huile sur de courtes distances, loin des parois. Sur ce site, l'énergie que la viscosité fait perdre, la perte de charge, est l'objet du cours de BAC+2 qui suit celui-ci.

En régime permanent, chaque petite portion de fluide suit toujours le même chemin dans la conduite : ce chemin s'appelle une **ligne de courant**. Un faisceau de lignes de courant forme un **tube de courant** : le fluide n'en sort pas, et le débit y reste le même dans chaque section. Ces deux mots ne sont pas au programme de Terminale ; ils sont employés dans ce cours de BAC+2, parce que la relation de Bernoulli s'écrit entre deux points d'une même ligne de courant.
:::

::: niveau BAC+1
Les cours de BAC+1 de ce site ont étudié l'eau au repos, dans les [forces de pression sur les parois](forces-pression-parois.md), puis l'huile qui circule dans une centrale, dans la [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md), où l'on se servait du débit, $Q = S \times v$, sans chercher comment la pression change le long d'une conduite. Ce cours de BAC+2 répond à cette question, d'abord pour un **fluide parfait** : il ne frotte ni sur les parois ni sur lui-même, il n'a pas de **viscosité**. C'est une idéalisation, comme le solide sans frottement de la statique ; elle décrit bien l'eau ou l'huile sur de courtes distances, loin des parois, en **écoulement permanent**, quand les vitesses ne changent pas avec le temps.

Dans un tel écoulement, chaque particule suit une **ligne de courant** ; un faisceau de lignes de courant forme un **tube de courant**, d'où le fluide ne sort pas. Le débit y reste le même, $Q = S_1 v_1 = S_2 v_2$ (cours de [débit et continuité](../fil-7-fluides/debit-continuite.md)) : dans la conduite de l'exemple, de Ø 50 mm puis de Ø 25 mm, l'eau passe de 1,5 m/s à 6 m/s, pour un débit de ≈ 176,7 L/min. La viscosité, qui fait perdre de l'énergie au fluide réel, est traitée dans le cours suivant, sur les pertes de charge.
:::

::: niveau BAC+2
Un **fluide parfait** ne frotte ni sur les parois ni sur lui-même : il n'a pas de viscosité. C'est une idéalisation, comme le solide sans frottement. Elle décrit bien l'eau ou l'huile sur de courtes distances, loin des parois, quand les vitesses ne changent pas avec le temps : c'est l'**écoulement permanent**.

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
En Première, on a vu qu'un objet qui tombe sans frottement conserve son **énergie mécanique**, somme de son énergie cinétique $\frac{1}{2} m v^2$ et de son énergie potentielle de pesanteur $m g z$ : ce qu'il gagne en vitesse, il le perd en altitude (cours d'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md)). Un fluide parfait se comporte de la même façon, mais il faut compter une troisième forme d'énergie : celle que lui apporte la pression. On raisonne sur 1 m³ d'eau, de masse 1 000 kg.

- **Énergie cinétique.** À 1,5 m/s, 1 m³ d'eau a $1\,000 \times 1{,}5^2 / 2 = 1\,125$ J ; à 6 m/s, $1\,000 \times 6^2 / 2 = 18\,000$ J. Pour 1 m³, la masse vaut la masse volumique $\rho$, et cette énergie s'écrit $\rho v^2 / 2$.
- **Énergie potentielle.** Monter 1 m³ d'eau de 3 m lui donne $1\,000 \times 9{,}81 \times 3 = 29\,430$ J, c'est-à-dire $\rho g z$.
- **Énergie de pression.** Une force pressante vaut $F = p \times S$ (Première). Quand elle pousse le fluide d'une longueur $d$, elle fournit le travail $W = F \times d = p \times S \times d = p \times V$. Sous 2 bar, soit 200 000 Pa, faire entrer 1 m³ d'eau dans la conduite fournit 200 000 J : pour 1 m³, l'énergie de pression vaut $p$, et un pascal est un joule par mètre cube.

La **relation de Bernoulli**, fournie en Terminale, dit que la somme de ces trois termes, $p + \rho v^2 / 2 + \rho g z$, garde la même valeur entre deux points d'un fluide en écoulement permanent. Exemple du cours : au point bas, $200\,000 + 1\,125 + 0 = 201\,125$ J pour 1 m³ ; au point haut, il reste $201\,125 - 18\,000 - 29\,430 = 153\,695$ J pour la pression, soit $p_2 = 153\,695$ Pa ≈ 1,54 bar.

Quand la conduite se rétrécit, le fluide accélère : son énergie cinétique augmente, donc sa pression baisse. C'est l'**effet Venturi**, étudié en Terminale, qui surprend toujours : là où le fluide va le plus vite, la pression est la plus faible.
:::

::: niveau BAC+1
Le cours de BAC+1 de ce site sur la [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) a montré que l'huile sous la pression $p$ fournit le travail $W = p \times V$ en poussant un piston : une pression est une énergie par mètre cube, 1 Pa = 1 J/m³. Le cours de BAC+1 sur les [forces de pression sur les parois](forces-pression-parois.md) a montré que, dans un fluide au repos, $p + \rho g z$ reste constant. Ce cours de BAC+2 ajoute la vitesse : sans frottement, l'énergie mécanique du fluide se conserve, comme celle d'un solide qui tombe sans frottement (cours d'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md)).

Pour un mètre cube de fluide, elle a trois formes : l'énergie de **pression** $p$, l'énergie **cinétique** $\rho v^2 / 2$ et l'énergie **potentielle** $\rho g z$. Exemple du cours : au point bas, 200 000 J de pression et 1 125 J de vitesse ; au point haut, 3 m plus haut et à 6 m/s, l'eau a 29 430 J d'énergie potentielle et 18 000 J d'énergie cinétique, et il ne reste que 153 695 J, soit ≈ 1,54 bar, pour la pression. Quand la conduite se rétrécit, le fluide accélère et sa pression baisse : c'est l'**effet Venturi**.
:::

::: niveau BAC+2
Sans frottement, l'énergie mécanique du fluide se conserve, comme celle d'un solide qui tombe sans frottement (cours d'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md)). Pour un mètre cube de fluide, elle a trois formes : l'énergie de **pression** $p$, l'énergie **cinétique** $\rho v^2 / 2$ et l'énergie **potentielle** $\rho g z$. Ce que le fluide gagne sous une forme, il le perd sous une autre.

Quand la conduite se rétrécit, le fluide accélère : son énergie cinétique augmente, donc sa pression baisse. C'est l'**effet Venturi**, qui surprend toujours : là où le fluide va le plus vite, la pression est la plus faible.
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
Les hydrauliciens comptent l'énergie en mètres de fluide. Cette façon de compter n'est pas au programme de physique-chimie de Terminale ; elle est employée dans ce cours de BAC+2. L'idée vient de la loi fondamentale de la statique des fluides, vue en Première : sous une colonne d'eau de hauteur $h$, la pression augmente de $\rho g h$. À l'inverse, une pression $p$ correspond à une colonne d'eau de hauteur $p / (\rho g)$, avec $\rho g = 1\,000 \times 9{,}81 = 9\,810$ N/m³ : 2 bar, soit 200 000 Pa, correspondent à $200\,000 / 9\,810 \approx 20{,}39$ m d'eau. C'est la **hauteur de pression**.

On divise de même les deux autres termes de la relation de Bernoulli par $\rho g$. L'altitude $z$ reste $z$. L'énergie cinétique devient la **hauteur de vitesse** $v^2 / (2 g)$ : c'est la hauteur d'où un objet devrait tomber sans frottement pour atteindre la vitesse $v$, puisque $\frac{1}{2} m v^2 = m g h$ ; pour 1,5 m/s, $1{,}5^2 / (2 \times 9{,}81) \approx 0{,}11$ m. La somme des trois hauteurs s'appelle la **charge** $H$ : au point bas de l'exemple, $H \approx 0 + 20{,}39 + 0{,}11 \approx 20{,}50$ m.

Un fluide parfait garde la même charge tout le long de la conduite : au point haut, l'altitude prend 3 m, la vitesse de 6 m/s prend ≈ 1,83 m, et il reste ≈ 15,67 m pour la pression, soit ≈ 1,54 bar. Une pompe augmente la charge : dans l'exercice 3, elle donne ≈ 9,84 m à l'huile soluble. Une turbine la diminue.
:::

::: niveau BAC+1
Le cours de BAC+1 de ce site sur les [forces de pression sur les parois](forces-pression-parois.md) exprime la pression d'un liquide au repos par une hauteur, $p = \rho g h$ : à l'inverse, 2 bar correspondent à $200\,000 / 9\,810 \approx 20{,}39$ m d'eau. Ce cours de BAC+2 fait de même pour chaque terme de Bernoulli : en divisant par $\rho g$, chaque terme devient une hauteur, en mètres. $z$ est l'altitude, $p / (\rho g)$ la **hauteur de pression**, $v^2 / (2 g)$ la **hauteur de vitesse**, ≈ 0,11 m à 1,5 m/s. Leur somme est la **charge** $H$, ≈ 20,50 m au point bas de l'exemple.

Un fluide parfait garde la même charge tout le long de la conduite ; une pompe l'augmente, une turbine la diminue. La puissance qu'une pompe donne au fluide, $p \times Q$ dans le cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md), s'écrit alors $\rho g Q H_m$ : dans l'exercice 3, ≈ 9,84 m sous ≈ 72,4 L/min donnent ≈ 116 W.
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

$$p_1 + \frac{\rho \, v_1^2}{2} + \rho \, g \, z_1 = p_2 + \frac{\rho \, v_2^2}{2} + \rho \, g \, z_2 \qquad H = z + \frac{p}{\rho \, g} + \frac{v^2}{2 \, g}$$

**Ce que cela représente.**

- **Données.** Une conduite d'eau monte de 3 m en passant de Ø 50 mm à Ø 25 mm ; au point bas, $v_1 = 1{,}5$ m/s et $p_1 = 2$ bar.
- **Méthode.** On calcule chaque hauteur au point 1, puis on garde la même charge au point 2.
- **Résultat.** $H \approx 0 + 20{,}39 + 0{,}11 \approx 20{,}50$ m ; au point 2, $v_2 = 6$ m/s, donc $v_2^2 / (2g) \approx 1{,}83$ m, et $p_2 / (\rho g) \approx 20{,}50 - 3 - 1{,}83 \approx 15{,}67$ m, soit ≈ 1,54 bar.
- **Interprétation.** La charge est un budget fixe : ce que le fluide gagne en altitude et en vitesse, il le paie en pression.

![Ligne de charge d'un fluide parfait dans une conduite qui monte de 3 m en passant de Ø 50 à Ø 25 mm : la charge totale, ≈ 20,50 m, reste la même aux deux points ; au point 1, z = 0, p / (ρ g) ≈ 20,39 m et v² / (2 g) ≈ 0,11 m ; au point 2, z = 3 m, p / (ρ g) ≈ 15,67 m et v² / (2 g) ≈ 1,83 m ; ce qui est gagné en altitude et en vitesse est perdu en pression](img/ber-charge.svg)

## La vidange d'un réservoir : la formule de Torricelli

Entre la surface libre d'un grand réservoir, où $p = p_{\text{atm}}$ et $v \approx 0$, et le jet qui sort d'un orifice situé $h$ plus bas, où $p = p_{\text{atm}}$ aussi, Bernoulli donne :

$$v = \sqrt{2 \, g \, h}$$

**Ce que cela représente.**

- **Données.** Un orifice de Ø 20 mm, 2 m sous la surface d'un réservoir d'eau.
- **Méthode.** Les pressions s'annulent ; l'énergie potentielle devient de l'énergie cinétique.
- **Résultat.** $v = \sqrt{2 \times 9{,}81 \times 2} \approx 6{,}26$ m/s ; $Q = \pi \times 0{,}01^2 \times 6{,}26 \approx 1{,}97 \times 10^{-3}$ m³/s, soit ≈ 118 L/min.
- **Interprétation.** Le jet sort à la vitesse d'un objet qui tomberait de 2 m. Un orifice réel débite moins, car le jet se contracte : on multiplie par un **coefficient de débit** $C_d$, voisin de 0,62 pour un orifice à arête vive.

![Vidange d'un réservoir par un orifice placé 2 m sous la surface libre : entre la surface, où p = p_atm et v ≈ 0, et le jet, où p = p_atm, Bernoulli donne v = √(2 g h) ≈ 6,26 m/s ; c'est la vitesse d'une chute libre de 2 m ; par un orifice de Ø 20 mm, le débit idéal vaut ≈ 118 L/min](img/ber-torricelli.svg)

## Mesurer un débit et une vitesse : Venturi et Pitot

Un **tube de Venturi** est un rétrécissement calibré. On mesure la différence de pression $\Delta p$ entre l'entrée, de section $S_1$, et le col, de section $S_2$ ; Bernoulli et la continuité donnent la vitesse au col, puis le débit. Un **tube de Pitot** arrête le fluide devant son orifice : la pression y monte de la **pression dynamique** $\rho v^2 / 2$.

$$v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}} \qquad Q = S_2 \, v_2 \qquad v = \sqrt{\frac{2 \, \Delta p}{\rho}} \text{ (Pitot)}$$

**Ce que cela représente.**

- **Données.** Un tube de Pitot dans un écoulement d'eau à 1,5 m/s.
- **Méthode.** On écrit Bernoulli entre un point loin du tube et le point d'arrêt, où la vitesse est nulle.
- **Résultat.** $\Delta p = 1\,000 \times 1{,}5^2 / 2 = 1\,125$ Pa, soit ≈ 11,5 cm de colonne d'eau entre les deux tubes.
- **Interprétation.** La pression dynamique croît comme le carré de la vitesse : à faible vitesse, la mesure devient délicate.

![Tube de Venturi : la conduite de Ø 50 mm se rétrécit en un col de Ø 25 mm ; au col, la vitesse est 4 fois plus grande et la pression plus faible ; deux tubes piézométriques montrent la différence de niveau Δh = Δp / (ρ g) ; mesurer Δp donne le débit, Q = S₂ √(2 Δp / (ρ (1 − (S₂ / S₁)²)))](img/ber-venturi.svg)

![Tube de Pitot dans un écoulement d'eau à 1,5 m/s : l'orifice de face arrête le fluide et mesure la pression totale p + ρ v² / 2 ; l'orifice latéral mesure la pression statique p ; leur différence vaut la pression dynamique ρ v² / 2 = 1 125 Pa, d'où v = √(2 Δp / ρ)](img/ber-pitot.svg)

## La pompe ajoute de la charge

Entre l'entrée et la sortie d'une pompe, le fluide gagne la **hauteur manométrique** $H_m$. La puissance qu'elle lui donne, la **puissance hydraulique**, vaut :

$$H_2 = H_1 + H_m \qquad P_h = \rho \, g \, Q \, H_m \qquad P_{\text{absorbée}} = \frac{P_h}{\eta}$$

C'est la même puissance que $p \times Q$ du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md), car $\rho g H_m$ est une pression.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa | 2 bar en pied de colonne |
| $v$ | vitesse moyenne dans la section, en m/s | 1,5 m/s dans une conduite de Ø 50 |
| $z$ | altitude, en m | 3 m de montée |
| $H$ | charge, en m de fluide | ≈ 20,50 m |
| $H_m$ | hauteur manométrique d'une pompe, en m | ≈ 9,84 m |
| $C_d$ | coefficient de débit d'un orifice | 0,62 |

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

La [continuité](../fil-7-fluides/debit-continuite.md) disait comment la vitesse change avec la section ; Bernoulli dit ce que devient la pression. Le théorème prolonge la conservation de l'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) à un fluide, et, sans vitesse, il redonne la statique du cours précédent, $p + \rho g z$ constant (cours [forces sur les parois](forces-pression-parois.md)).

Le fluide parfait est une limite. Un fluide réel frotte, et sa charge baisse le long de la conduite : c'est la **perte de charge**, objet du cours suivant du fil 8.

# Exemple travaillé

**Une conduite d'eau monte de 3 m en se rétrécissant.** Au point 1, la conduite a un diamètre de 50 mm, l'eau y circule à 1,5 m/s sous 2 bar relatifs. Au point 2, 3 m plus haut, le diamètre n'est plus que de 25 mm. On cherche le débit, la vitesse et la pression au point 2, en fluide parfait.

**Étape 1, le débit et la vitesse.** Le débit se conserve, $Q = S_1 v_1 = S_2 v_2$, avec $S = \pi D^2 / 4$ :

$$Q = \frac{\pi \, D_1^2}{4} \, v_1 = \frac{\pi \times 0{,}05^2}{4} \times 1{,}5 \approx 2{,}945 \times 10^{-3} \text{ m}^3/\text{s} \qquad v_2 = v_1 \left(\frac{D_1}{D_2}\right)^2 = 1{,}5 \times \left(\frac{50}{25}\right)^2 = 6 \text{ m/s}$$

Soit ≈ 176,7 L/min.

**Étape 2, Bernoulli entre 1 et 2.** On prend $z_1 = 0$ et $z_2 = 3$ m, avec des pressions relatives, et on isole $p_2$ :

$$p_2 = p_1 + \frac{\rho \left(v_1^2 - v_2^2\right)}{2} - \rho \, g \, z_2 = 200\,000 + 1\,125 - 18\,000 - 29\,430 = 153\,695 \text{ Pa}$$

**Étape 3, la lecture.** La pression tombe de 2 bar à ≈ 1,54 bar : ≈ 29,4 kPa servent à monter de 3 m, et ≈ 16,9 kPa à accélérer l'eau de 1,5 à 6 m/s.

![Conduite d'eau qui monte de 3 m en passant de Ø 50 mm à Ø 25 mm, débit ≈ 176,7 L/min : au point 1, v₁ = 1,5 m/s et p₁ = 2 bar ; au point 2, la vitesse vaut 6 m/s ; Bernoulli donne p₂ = 2 bar + 1 125 Pa − 18 000 Pa − 29 430 Pa ≈ 1,54 bar ; la pression perd ≈ 16,9 kPa pour la vitesse et ≈ 29,4 kPa pour l'altitude](img/ber-graphe-ex.svg)

**Sur le schéma.**

- **La conduite.** Le diamètre est divisé par 2 : la section par 4, la vitesse multipliée par 4.
- **Le bilan.** L'énergie cinétique est multipliée par 16 : de 1 125 Pa à 18 000 Pa.
- **Interprétation.** Un rétrécissement coûte de la pression même sans frottement : c'est le carré de la vitesse qui compte.

# Pièges classiques

> **Piège classique** : oublier que la vitesse croît comme le carré du rapport des diamètres. Diviser le diamètre par 2 multiplie la vitesse par 4, pas par 2, et l'énergie cinétique par 16.

> **Piège n°2** : mélanger pressions relatives et absolues. Entre la surface libre d'un bac et un jet à l'air libre, les deux pressions valent $p_{\text{atm}}$ et s'annulent. Écrire 1 bar d'un côté et 0 de l'autre ajoute ≈ 10,2 m de charge fictive.

> **Piège n°3** : appliquer Bernoulli à travers une pompe, une vanne ou une longue conduite sans rien ajouter. La pompe ajoute $H_m$ ; une vanne ou une longue conduite réelle font perdre de la charge. Bernoulli seul n'est valable que pour un fluide parfait, sans machine entre les deux points.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La vidange du bac d'huile soluble

Un bac d'huile soluble, assimilée à de l'eau, se vide par un orifice de Ø 10 mm placé 1,5 m sous la surface. Le bac est assez grand pour que la surface descende très lentement.

1. Calculer la vitesse du jet.
2. Calculer le débit idéal, puis le débit réel avec un coefficient de débit de 0,62.
3. De combien faut-il augmenter la hauteur pour doubler la vitesse du jet ?

**Solution**

1. $v = \sqrt{2 \times 9{,}81 \times 1{,}5} \approx 5{,}42$ m/s.

2. $S = \pi \times 0{,}005^2 \approx 7{,}854 \times 10^{-5}$ m² ; $Q = 7{,}854 \times 10^{-5} \times 5{,}42 \approx 4{,}26 \times 10^{-4}$ m³/s, soit ≈ 25,6 L/min ; avec $C_d = 0{,}62$, ≈ 15,8 L/min.

3. La vitesse varie comme $\sqrt{h}$ : pour la doubler, il faut une hauteur 4 fois plus grande, $4 \times 1{,}5 = 6$ m, soit 4,5 m de plus.

::: demonstration

**Données.** $h = 1{,}5$ m ; $d = 0{,}01$ m ; $C_d = 0{,}62$ ; huile soluble assimilée à de l'eau, en fluide parfait.

**On cherche.** La vitesse du jet $v$, les débits idéal et réel, et la hauteur $h'$ qui double la vitesse.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli entre la surface libre et le jet, puis la définition du débit.

:::: calcul Vitesse du jet
- [3] Entre la surface libre et le jet, les pressions valent $p_{\text{atm}}$ et la vitesse en surface est négligeable :

  $$\rho \, g \, h = \frac{\rho \, v^2}{2} \qquad v = \sqrt{2 \, g \, h}$$

- [4] $v = \sqrt{2 \times 9{,}81 \times 1{,}5} = \sqrt{29{,}43} \approx 5{,}42$ m/s.
- [1] Le jet sort à ≈ 5,42 m/s.

::::

:::: calcul Débits
- [3] Le débit idéal est la section fois la vitesse ; le débit réel est corrigé par $C_d$ :

  $$Q_{\text{réel}} = C_d \, \frac{\pi \, d^2}{4} \, \sqrt{2 \, g \, h}$$

- [4] $Q = 7{,}854 \times 10^{-5} \times 5{,}425 \approx 4{,}26 \times 10^{-4}$ m³/s, soit ≈ 25,56 L/min ; $0{,}62 \times 25{,}56 \approx 15{,}8$ L/min.
- [1] L'orifice débite ≈ 15,8 L/min.

::::

:::: calcul Hauteur qui double la vitesse
- [3] On veut $v' = 2 v$, avec $v' = \sqrt{2 \, g \, h'}$ et $v = \sqrt{2 \, g \, h}$ :

  $$\sqrt{2 \, g \, h'} = 2 \sqrt{2 \, g \, h}$$

- [4] Les deux membres sont positifs : on les élève au carré, $2 \, g \, h' = 4 \times 2 \, g \, h$, puis on divise par $2 \, g$ :

  $$h' = 4 \, h = 4 \times 1{,}5 = 6 \text{ m}$$

- [1] Il faut 6 m de hauteur, soit 4,5 m de plus.

::::

**Conclusion.** Le jet sort à ≈ 5,42 m/s ; le débit réel vaut ≈ 15,8 L/min ; il faudrait 6 m de hauteur, soit 4,5 m de plus, pour doubler la vitesse.

:::

```python run
from math import pi, sqrt

GRAVITY = 9.81  # N/kg
HEAD = 1.5  # m, height of oil above the orifice
ORIFICE_DIAMETER = 0.01  # m
DISCHARGE_COEFFICIENT = 0.62
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min

jet_speed = sqrt(2 * GRAVITY * HEAD)
orifice_area = pi * ORIFICE_DIAMETER**2 / 4
ideal_flow = orifice_area * jet_speed
real_flow = DISCHARGE_COEFFICIENT * ideal_flow
doubling_head = 4 * HEAD
ideal_litres = LITRES_PER_MINUTE * ideal_flow
real_litres = LITRES_PER_MINUTE * real_flow
print(f"v = {jet_speed:.2f} m/s, Q idéal = {ideal_litres:.1f} L/min, "
      f"Q réel = {real_litres:.1f} L/min")
print(f"pour doubler v : h = {doubling_head:.1f} m")
```

![Vitesse de sortie v = √(2 g h) en fonction de la hauteur d'huile soluble au-dessus de l'orifice : ≈ 3,13 m/s à 0,5 m, ≈ 4,43 m/s à 1 m, ≈ 5,42 m/s à 1,5 m, ≈ 6,26 m/s à 2 m ; à 1,5 m, un orifice de Ø 10 mm laisse passer ≈ 25,6 L/min en fluide parfait, et ≈ 15,8 L/min avec le coefficient de débit 0,62](img/ber-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** La vitesse suit une racine carrée : elle monte vite au début, puis de moins en moins.
- **Le point rouge.** À 1,5 m, le jet sort à ≈ 5,42 m/s.
- **Interprétation.** Quand le bac se vide, le débit baisse : la vidange ralentit en fin de course.

## Exercice 2 — Le débitmètre à Venturi

Sur la conduite d'eau de refroidissement, de Ø 50 mm, un tube de Venturi a un col de Ø 25 mm. Le capteur mesure une différence de pression de 12 kPa entre l'entrée et le col.

1. Calculer la vitesse au col et la vitesse dans la conduite.
2. Calculer le débit, en L/min.
3. Quelle différence de niveau verrait-on entre deux tubes piézométriques ?

**Solution**

1. $(S_2 / S_1)^2 = 0{,}25^2 = 0{,}0625$ ; $v_2 = \sqrt{2 \times 12\,000 / (1\,000 \times 0{,}9375)} \approx 5{,}06$ m/s ; $v_1 = v_2 / 4 \approx 1{,}26$ m/s.

2. $Q = \pi \times 0{,}0125^2 \times 5{,}06 \approx 2{,}48 \times 10^{-3}$ m³/s, soit ≈ 149 L/min.

3. $\Delta h = 12\,000 / (1\,000 \times 9{,}81) \approx 1{,}22$ m d'eau.

::: demonstration

**Données.** $D = 0{,}05$ m ; $d = 0{,}025$ m ; $\Delta p = 12\,000$ Pa ; $\rho = 1\,000$ kg/m³ ; fluide parfait, entrée et col à la même altitude.

**On cherche.** Les vitesses $v_2$ au col et $v_1$ dans la conduite, le débit $Q$ et l'écart de niveau $\Delta h$.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli et la conservation du débit entre l'entrée et le col.

:::: calcul Vitesse au col
- [3] On écrit Bernoulli entre l'entrée et le col, à la même altitude, puis on remplace $v_1$ par la continuité, $v_1 = v_2 \, S_2 / S_1$ :

  $$\Delta p = \frac{\rho}{2} \left(v_2^2 - v_1^2\right) = \frac{\rho \, v_2^2}{2} \left(1 - \left(\frac{S_2}{S_1}\right)^2\right) \qquad v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}}$$

- [4] $S_2 / S_1 = (25 / 50)^2 = 0{,}25$ ; $v_2 = \sqrt{24\,000 / 937{,}5} = \sqrt{25{,}6} \approx 5{,}06$ m/s ; $v_1 = 0{,}25 \times 5{,}06 \approx 1{,}26$ m/s.
- [1] L'eau va à ≈ 5,06 m/s au col et à ≈ 1,26 m/s dans la conduite.

::::

:::: calcul Débit
- [3] Le débit est la section du col fois la vitesse au col :

  $$Q = \frac{\pi \, d^2}{4} \, v_2$$

- [4] $Q = 4{,}909 \times 10^{-4} \times 5{,}06 \approx 2{,}48 \times 10^{-3}$ m³/s, soit ≈ 149 L/min.
- [2] Avec la conduite : $1{,}963 \times 10^{-3} \times 1{,}265 \approx 2{,}48 \times 10^{-3}$ m³/s, le même débit.
- [1] Le circuit débite ≈ 149 L/min.

::::

:::: calcul Écart de niveau
- [3] Dans chaque tube piézométrique, le liquide est au repos : la loi de la statique des fluides donne $\Delta p = \rho \, g \, \Delta h$, donc :

  $$\Delta h = \frac{\Delta p}{\rho \, g}$$

- [4] $\Delta h = 12\,000 / (1\,000 \times 9{,}81) = 12\,000 / 9\,810 \approx 1{,}22$ m.
- [1] Les niveaux diffèrent de ≈ 1,22 m d'eau.

::::

**Conclusion.** Le Venturi indique ≈ 5,06 m/s au col et un débit de ≈ 149 L/min ; les tubes piézométriques montreraient ≈ 1,22 m d'écart.

:::

```python run
from math import pi, sqrt

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
PIPE_DIAMETER = 0.05  # m
THROAT_DIAMETER = 0.025  # m
PRESSURE_DROP = 12_000  # Pa
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min

area_ratio = (THROAT_DIAMETER / PIPE_DIAMETER) ** 2
throat_speed = sqrt(2 * PRESSURE_DROP / (WATER_DENSITY * (1 - area_ratio**2)))
pipe_speed = area_ratio * throat_speed
flow = pi * THROAT_DIAMETER**2 / 4 * throat_speed
level_difference = PRESSURE_DROP / (WATER_DENSITY * GRAVITY)
flow_litres = LITRES_PER_MINUTE * flow
print(f"v col = {throat_speed:.2f} m/s, v conduite = {pipe_speed:.2f} m/s")
print(f"Q = {flow_litres:.0f} L/min, "
      f"écart de niveau = {level_difference:.2f} m")
```

![Débitmètre à Venturi sur la conduite d'eau de refroidissement : Ø 50 mm, col de Ø 25 mm, différence de pression mesurée Δp = 12 kPa, soit ≈ 1,22 m d'eau entre les deux tubes : au col, v₂ ≈ 5,06 m/s ; en amont, v₁ ≈ 1,26 m/s ; débit Q ≈ 2,48 L/s, soit ≈ 149 L/min](img/ber-graphe-ex2.svg)

**Sur le schéma.**

- **Les deux tubes.** Le niveau est plus bas au col : la pression y est plus faible.
- **Les flèches.** L'eau va 4 fois plus vite au col qu'en amont.
- **Interprétation.** Le Venturi n'a aucune pièce mobile : il ne mesure qu'une différence de pression, et le débit en découle.

## Exercice 3 — L'arrosage centralisé de l'atelier (exercice pivot : choisir le moteur de la pompe)

Une pompe aspire l'huile soluble, assimilée à de l'eau, dans un bac, et la refoule par une conduite de Ø 25 mm jusqu'à une rampe placée 2,5 m au-dessus de la surface du bac. La rampe alimente 8 buses de Ø 4 mm ; chaque jet doit sortir à 12 m/s pour casser les copeaux. La sortie de la pompe est à 0,3 m au-dessus de la surface. Le rendement de la pompe vaut 0,55. On raisonne en fluide parfait.

![Arrosage centralisé de l'atelier : une pompe aspire l'huile soluble dans un bac, la refoule dans une conduite de Ø 25 mm jusqu'à une rampe placée 2,5 m au-dessus de la surface du bac ; la rampe alimente 8 buses de Ø 4 mm, dont chaque jet doit sortir à 12 m/s ; rendement de la pompe 0,55 ; moteurs disponibles : 0,18 kW et 0,25 kW](img/ber-montage.svg)

1. Calculer le débit total.
2. Écrire Bernoulli avec la pompe entre la surface du bac et un jet, et en déduire la hauteur manométrique.
3. Calculer la pression à la sortie de la pompe.
4. Calculer la puissance hydraulique et choisir le moteur entre 0,18 kW et 0,25 kW.

**Solution**

1. $Q = 8 \times \pi \times 0{,}002^2 \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s, soit ≈ 72,4 L/min.

2. Surface : $H_1 = 0$ ; jet : $H_2 = 2{,}5 + 12^2 / (2 \times 9{,}81) \approx 2{,}5 + 7{,}34 \approx 9{,}84$ m. Donc $H_m \approx 9{,}84$ m.

3. Dans la conduite, $v = (1{,}206 \times 10^{-3}) / (4{,}909 \times 10^{-4}) \approx 2{,}46$ m/s ; $p / (\rho g) \approx 9{,}84 - 0{,}3 - 0{,}31 \approx 9{,}23$ m, soit $p \approx 0{,}906$ bar.

4. $P_h = 1\,000 \times 9{,}81 \times 1{,}206 \times 10^{-3} \times 9{,}84 \approx 116$ W ; $P_{\text{absorbée}} = 116 / 0{,}55 \approx 212$ W : le moteur de 0,18 kW ne suffit pas, on prend 0,25 kW.

::: demonstration

**Données.** 8 buses de Ø 4 mm ; $v_{\text{jet}} = 12$ m/s ; rampe à 2,5 m ; conduite Ø 25 mm ; sortie de pompe à 0,3 m ; $\eta = 0{,}55$ ; altitudes comptées depuis la surface du bac, pressions relatives, fluide parfait.

**On cherche.** Le débit $Q$, la hauteur manométrique $H_m$, la pression $p$ à la sortie de la pompe et la puissance absorbée.

**Raisonnement.** Démonstration directe : on applique le théorème de Bernoulli avec pompe entre la surface du bac ($H_1 = 0$) et un jet ($H_2 = H_1 + H_m$), puis la définition de la puissance hydraulique.

:::: calcul Débit et hauteur manométrique
- [3] Le débit est la somme des débits des buses ; Bernoulli avec pompe, entre la surface du bac et un jet, s'écrit :

  $$Q = n \, \frac{\pi \, d^2}{4} \, v_{\text{jet}} \qquad H_m = z_{\text{jet}} + \frac{v_{\text{jet}}^2}{2 \, g}$$

- [4] $Q = 8 \times 1{,}257 \times 10^{-5} \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s ; $H_m = 2{,}5 + 144 / 19{,}62 \approx 9{,}84$ m.
- [1] La pompe doit débiter ≈ 72,4 L/min sous ≈ 9,84 m.

::::

:::: calcul Pression à la sortie de la pompe
- [3] Juste après la pompe, la charge vaut déjà $H_m$ ; on retire l'altitude et la hauteur de vitesse :

  $$\frac{p}{\rho \, g} = H_m - z - \frac{v^2}{2 \, g} \qquad v = \frac{Q}{\pi \, D^2 / 4}$$

- [4] $v = (1{,}206 \times 10^{-3}) / (4{,}909 \times 10^{-4}) \approx 2{,}458$ m/s ; $p / (\rho g) \approx 9{,}8394 - 0{,}3 - 0{,}3078 \approx 9{,}2316$ m ; $p \approx 9\,810 \times 9{,}2316 \approx 90\,560$ Pa.
- [1] Le manomètre de sortie indique ≈ 0,906 bar.

::::

:::: calcul Puissance et moteur
- [3] La puissance hydraulique est le poids du débit fois la hauteur gagnée ; le moteur fournit cette puissance divisée par le rendement :

  $$P_h = \rho \, g \, Q \, H_m \qquad P_{\text{absorbée}} = \frac{P_h}{\eta}$$

- [4] $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 9{,}84 \approx 116$ W ; $P_{\text{absorbée}} = 116 / 0{,}55 \approx 212$ W.
- [2] Avec la pression : $p \times Q = 0{,}906 \times 10^5 \times 1{,}206 \times 10^{-3} \approx 109$ W, plus la hauteur de vitesse et la hauteur de 0,3 m, soit $9\,810 \times 1{,}206 \times 10^{-3} \times 0{,}608 \approx 7$ W : on retrouve ≈ 116 W.
- [1] Le moteur doit fournir ≈ 212 W : on choisit 0,25 kW.

::::

**Conclusion.** La pompe débite ≈ 72,4 L/min sous ≈ 9,84 m de hauteur manométrique ; elle absorbe ≈ 212 W, donc on installe le moteur de 0,25 kW. Les pertes de charge du cours suivant augmenteront encore ce besoin.

:::

```python run
from math import pi

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
NOZZLE_COUNT = 8
NOZZLE_DIAMETER = 0.004  # m
JET_SPEED = 12  # m/s
RAMP_HEIGHT = 2.5  # m, above the tank surface
PUMP_OUTLET_HEIGHT = 0.3  # m, above the tank surface
PIPE_DIAMETER = 0.025  # m
PUMP_EFFICIENCY = 0.55
LITRES_PER_MINUTE = 60_000  # 1 m³/s = 60 000 L/min
PASCALS_PER_BAR = 100_000

flow = NOZZLE_COUNT * pi * NOZZLE_DIAMETER**2 / 4 * JET_SPEED
pump_head = RAMP_HEIGHT + JET_SPEED**2 / (2 * GRAVITY)
pipe_speed = flow / (pi * PIPE_DIAMETER**2 / 4)
pressure_head = pump_head - PUMP_OUTLET_HEIGHT - pipe_speed**2 / (2 * GRAVITY)
outlet_pressure = WATER_DENSITY * GRAVITY * pressure_head
hydraulic_power = WATER_DENSITY * GRAVITY * flow * pump_head
motor_power = hydraulic_power / PUMP_EFFICIENCY
flow_litres = LITRES_PER_MINUTE * flow
outlet_bar = outlet_pressure / PASCALS_PER_BAR
print(f"Q = {flow_litres:.1f} L/min, Hm = {pump_head:.2f} m, "
      f"p sortie = {outlet_bar:.3f} bar")
print(f"P hydraulique = {hydraulic_power:.0f} W, "
      f"P moteur = {motor_power:.0f} W")
```

![Charges le long du circuit d'arrosage : à la surface du bac, H = 0 ; la pompe ajoute H_m ≈ 9,84 m ; à la sortie de la pompe, z = 0,3 m, p / (ρ g) ≈ 9,23 m, soit ≈ 0,906 bar, v² / (2 g) ≈ 0,31 m ; dans la rampe, z = 2,5 m, p / (ρ g) ≈ 7,03 m, soit ≈ 0,69 bar ; au jet, z = 2,5 m, p = 0 et v² / (2 g) ≈ 7,34 m ; débit ≈ 72,4 L/min, puissance hydraulique ≈ 116 W, moteur ≈ 212 W](img/ber-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne rouge.** En fluide parfait, la charge reste à ≈ 9,84 m de la pompe jusqu'aux jets.
- **Les barres.** La hauteur de pression de la rampe, ≈ 7,03 m, et sa hauteur de vitesse, ≈ 0,31 m, deviennent la hauteur de vitesse des jets, ≈ 7,34 m.
- **Interprétation.** Les trois quarts de la charge servent à la vitesse des jets : diminuer cette vitesse est le premier levier pour économiser de l'énergie.

# Ce qu'il faut retenir

- Le long d'une ligne de courant d'un fluide parfait, l'énergie se conserve.
  - $\boldsymbol{p + \dfrac{\rho \, v^2}{2} + \rho \, g \, z = \text{constante}}$
- En mètres de fluide, c'est la charge.
  - $\boldsymbol{H = z + \dfrac{p}{\rho \, g} + \dfrac{v^2}{2 \, g}}$
- Un jet sort à la vitesse d'une chute libre.
  - $\boldsymbol{v = \sqrt{2 \, g \, h}}$
- Une pompe ajoute de la charge.
  - $\boldsymbol{P_h = \rho \, g \, Q \, H_m}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver une pression dans une conduite | Bernoulli entre deux points | Exemple travaillé |
| Vitesse d'un jet de vidange | $v = \sqrt{2 g h}$, puis $C_d$ | Exercice 1 |
| Mesurer un débit | Venturi : $Q = S_2 \sqrt{2 \Delta p / (\rho (1 - (S_2 / S_1)^2))}$ | Exercice 2 |
| Mesurer une vitesse | Pitot : $v = \sqrt{2 \Delta p / \rho}$ | Les formules |
| Choisir une pompe | $H_m$, puis $P = \rho g Q H_m / \eta$ | Exercice 3 |

# Ressources et liens

- [Vidéos : théorème de Bernoulli, explication et exemples (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+Bernoulli+m%C3%A9canique+des+fluides)
- [Vidéos : tube de Venturi et débitmètre (YouTube)](https://www.youtube.com/results?search_query=tube+de+Venturi+d%C3%A9bitm%C3%A8tre+Bernoulli)
- [Vidéos : hauteur manométrique d'une pompe (YouTube)](https://www.youtube.com/results?search_query=hauteur+manom%C3%A9trique+pompe+Bernoulli+g%C3%A9n%C3%A9ralis%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
