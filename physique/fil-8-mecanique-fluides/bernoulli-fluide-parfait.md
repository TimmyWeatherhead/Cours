---
titre: Écoulement d'un fluide parfait : théorème de Bernoulli
niveau: avance
classe: BAC+2
tags: [but-gmp, mécanique des fluides, Bernoulli, fluide parfait, charge, Torricelli, Venturi, tube de Pitot, pompe]
ordre: 2
resume: Pour un fluide parfait et incompressible en écoulement permanent, la quantité p + ρ v² / 2 + ρ g z se conserve le long d'une ligne de courant ; divisée par ρ g, c'est la charge H, en mètres. Une section étroite accélère le fluide et fait baisser sa pression. Le théorème donne la vitesse d'un jet, v = √(2 g h), le débit d'un Venturi, la vitesse mesurée par un tube de Pitot, et la hauteur qu'une pompe doit fournir, P = ρ g Q H_m.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [forces de pression sur les parois](forces-pression-parois.md) (BUT), [débit et continuité](../fil-7-fluides/debit-continuite.md) (Tle), [énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md) (1ère) · outil maths : [racine carrée et fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [les fluides réels et les pertes de charge](pertes-de-charge-fluides-reels.md) (BUT), le choix d'une pompe

# Ce que la notion représente

## Un fluide parfait qui s'écoule

Un **fluide parfait** ne frotte ni sur les parois ni sur lui-même : il n'a pas de viscosité. C'est une idéalisation, comme le solide sans frottement. Elle décrit bien l'eau ou l'huile sur de courtes distances, loin des parois, quand les vitesses ne changent pas avec le temps : c'est l'**écoulement permanent**.

Dans un tel écoulement, chaque particule suit une **ligne de courant**. Un faisceau de lignes de courant forme un **tube de courant** : le fluide n'en sort pas, le débit y reste le même, $Q = S_1 v_1 = S_2 v_2$ (cours de [débit et continuité](../fil-7-fluides/debit-continuite.md)).

![Un tube de courant dans une conduite qui se rétrécit : les lignes de courant se resserrent ; le débit est le même dans chaque section, Q = S₁ v₁ = S₂ v₂ ; dans la section étroite, la vitesse est plus grande et la pression plus faible ; le long d'une ligne de courant, p + ρ v² / 2 + ρ g z reste constant](img/ber-courant.svg)

::: facile
Un fluide parfait glisse sans frotter.
Dans un tuyau plus étroit, il va plus vite.
Le débit, lui, reste le même partout.
:::

## L'énergie se conserve le long d'une ligne de courant

Sans frottement, l'énergie mécanique du fluide se conserve, comme celle d'un solide qui tombe sans frottement (cours d'[énergie mécanique](../fil-3-energie-puissance/energie-cinetique-potentielle.md)). Pour un mètre cube de fluide, elle a trois formes : l'énergie de **pression** $p$, l'énergie **cinétique** $\rho v^2 / 2$ et l'énergie **potentielle** $\rho g z$. Ce que le fluide gagne sous une forme, il le perd sous une autre.

Quand la conduite se rétrécit, le fluide accélère : son énergie cinétique augmente, donc sa pression baisse. C'est l'**effet Venturi**, qui surprend toujours : là où le fluide va le plus vite, la pression est la plus faible.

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

En divisant par $\rho g$, chaque terme devient une hauteur, en mètres : $z$ est l'altitude, $p / (\rho g)$ la **hauteur de pression**, $v^2 / (2 g)$ la **hauteur de vitesse**. Leur somme est la **charge** $H$. Un fluide parfait garde la même charge tout le long de la conduite ; une pompe l'augmente, une turbine la diminue.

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
- **Résultat.** $H = 0 + 20{,}39 + 0{,}11 = 20{,}50$ m ; au point 2, $v_2 = 6$ m/s, donc $v_2^2 / (2g) = 1{,}83$ m, et $p_2 / (\rho g) = 20{,}50 - 3 - 1{,}83 = 15{,}67$ m, soit 1,54 bar.
- **Interprétation.** La charge est un budget fixe : ce que le fluide gagne en altitude et en vitesse, il le paie en pression.

![Ligne de charge d'un fluide parfait dans une conduite qui monte de 3 m en passant de Ø 50 à Ø 25 mm : la charge totale, 20,50 m, reste la même aux deux points ; au point 1, z = 0, p / (ρ g) = 20,39 m et v² / (2 g) = 0,11 m ; au point 2, z = 3 m, p / (ρ g) = 15,67 m et v² / (2 g) = 1,83 m ; ce qui est gagné en altitude et en vitesse est perdu en pression](img/ber-charge.svg)

## La vidange d'un réservoir : la formule de Torricelli

Entre la surface libre d'un grand réservoir, où $p = p_{\text{atm}}$ et $v \approx 0$, et le jet qui sort d'un orifice situé $h$ plus bas, où $p = p_{\text{atm}}$ aussi, Bernoulli donne :

$$v = \sqrt{2 \, g \, h}$$

**Ce que cela représente.**

- **Données.** Un orifice de Ø 20 mm, 2 m sous la surface d'un réservoir d'eau.
- **Méthode.** Les pressions s'annulent ; l'énergie potentielle devient de l'énergie cinétique.
- **Résultat.** $v = \sqrt{2 \times 9{,}81 \times 2} \approx 6{,}26$ m/s ; $Q = \pi \times 0{,}01^2 \times 6{,}26 \approx 1{,}97 \times 10^{-3}$ m³/s, soit 118 L/min.
- **Interprétation.** Le jet sort à la vitesse d'un objet qui tomberait de 2 m. Un orifice réel débite moins, car le jet se contracte : on multiplie par un **coefficient de débit** $C_d$, voisin de 0,62 pour un orifice à arête vive.

![Vidange d'un réservoir par un orifice placé 2 m sous la surface libre : entre la surface, où p = p_atm et v ≈ 0, et le jet, où p = p_atm, Bernoulli donne v = √(2 g h) = 6,26 m/s ; c'est la vitesse d'une chute libre de 2 m ; par un orifice de Ø 20 mm, le débit idéal vaut 118 L/min](img/ber-torricelli.svg)

## Mesurer un débit et une vitesse : Venturi et Pitot

Un **tube de Venturi** est un rétrécissement calibré. On mesure la différence de pression $\Delta p$ entre l'entrée, de section $S_1$, et le col, de section $S_2$ ; Bernoulli et la continuité donnent la vitesse au col, puis le débit. Un **tube de Pitot** arrête le fluide devant son orifice : la pression y monte de la **pression dynamique** $\rho v^2 / 2$.

$$v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}} \qquad Q = S_2 \, v_2 \qquad v = \sqrt{\frac{2 \, \Delta p}{\rho}} \text{ (Pitot)}$$

**Ce que cela représente.**

- **Données.** Un tube de Pitot dans un écoulement d'eau à 1,5 m/s.
- **Méthode.** On écrit Bernoulli entre un point loin du tube et le point d'arrêt, où la vitesse est nulle.
- **Résultat.** $\Delta p = 1\,000 \times 1{,}5^2 / 2 = 1\,125$ Pa, soit 11,5 cm de colonne d'eau entre les deux tubes.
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
| $H$ | charge, en m de fluide | 20,50 m |
| $H_m$ | hauteur manométrique d'une pompe, en m | 9,84 m |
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

**Étape 1, le débit et la vitesse.**

$$Q = \frac{\pi \times 0{,}05^2}{4} \times 1{,}5 \approx 2{,}945 \times 10^{-3} \text{ m}^3/\text{s} \qquad v_2 = v_1 \left(\frac{50}{25}\right)^2 = 6 \text{ m/s}$$

Soit 176,7 L/min.

**Étape 2, Bernoulli entre 1 et 2.**

$$p_2 = p_1 + \frac{\rho \left(v_1^2 - v_2^2\right)}{2} - \rho \, g \, z_2 = 200\,000 + 1\,125 - 18\,000 - 29\,430 = 153\,695 \text{ Pa}$$

**Étape 3, la lecture.** La pression tombe de 2 bar à 1,54 bar : 29,4 kPa servent à monter de 3 m, et 16,9 kPa à accélérer l'eau de 1,5 à 6 m/s.

![Conduite d'eau qui monte de 3 m en passant de Ø 50 mm à Ø 25 mm, débit 176,7 L/min : au point 1, v₁ = 1,5 m/s et p₁ = 2 bar ; au point 2, la vitesse vaut 6 m/s ; Bernoulli donne p₂ = 2 bar + 1 125 Pa − 18 000 Pa − 29 430 Pa = 1,54 bar ; la pression perd 16,9 kPa pour la vitesse et 29,4 kPa pour l'altitude](img/ber-graphe-ex.svg)

**Sur le schéma.**

- **La conduite.** Le diamètre est divisé par 2 : la section par 4, la vitesse multipliée par 4.
- **Le bilan.** L'énergie cinétique est multipliée par 16 : de 1 125 Pa à 18 000 Pa.
- **Interprétation.** Un rétrécissement coûte de la pression même sans frottement : c'est le carré de la vitesse qui compte.

# Pièges classiques

> **Piège classique** : oublier que la vitesse croît comme le carré du rapport des diamètres. Diviser le diamètre par 2 multiplie la vitesse par 4, pas par 2, et l'énergie cinétique par 16.

> **Piège n°2** : mélanger pressions relatives et absolues. Entre la surface libre d'un bac et un jet à l'air libre, les deux pressions valent $p_{\text{atm}}$ et s'annulent. Écrire 1 bar d'un côté et 0 de l'autre ajoute 10,2 m de charge fictive.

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

2. $S = \pi \times 0{,}005^2 \approx 7{,}854 \times 10^{-5}$ m² ; $Q = 7{,}854 \times 10^{-5} \times 5{,}42 \approx 4{,}26 \times 10^{-4}$ m³/s, soit 25,6 L/min ; avec $C_d = 0{,}62$, 15,8 L/min.

3. La vitesse varie comme $\sqrt{h}$ : pour la doubler, il faut une hauteur 4 fois plus grande, 6 m.

::: demonstration

**Données.** $h = 1{,}5$ m ; $d = 0{,}01$ m ; $C_d = 0{,}62$.

:::: calcul Vitesse du jet
- [3] Entre la surface libre et le jet, les pressions valent $p_{\text{atm}}$ et la vitesse en surface est négligeable :

  $$\rho \, g \, h = \frac{\rho \, v^2}{2} \qquad v = \sqrt{2 \, g \, h}$$

- [4] $v = \sqrt{2 \times 9{,}81 \times 1{,}5} = \sqrt{29{,}43} \approx 5{,}42$ m/s.
- [1] Le jet sort à 5,42 m/s.

::::

:::: calcul Débits
- [3] Le débit idéal est la section fois la vitesse ; le débit réel est corrigé par $C_d$ :

  $$Q_{\text{réel}} = C_d \, \frac{\pi \, d^2}{4} \, \sqrt{2 \, g \, h}$$

- [4] $Q = 7{,}854 \times 10^{-5} \times 5{,}425 \approx 4{,}26 \times 10^{-4}$ m³/s, soit 25,6 L/min ; $0{,}62 \times 25{,}6 \approx 15{,}8$ L/min.
- [1] L'orifice débite 15,8 L/min.

::::

**Conclusion.** Le jet sort à 5,42 m/s ; le débit réel vaut 15,8 L/min ; il faudrait 6 m de hauteur pour doubler la vitesse.

:::

```python run
from math import pi, sqrt

g, hauteur, diametre, cd = 9.81, 1.5, 0.01, 0.62    # N/kg, m, m, sans unité

vitesse = sqrt(2 * g * hauteur)
debit = pi * diametre**2 / 4 * vitesse
print(f"v = {vitesse:.2f} m/s, Q idéal = {60000 * debit:.1f} L/min, Q réel = {60000 * cd * debit:.1f} L/min")
print(f"pour doubler v : h = {4 * hauteur:.1f} m")
```

![Vitesse de sortie v = √(2 g h) en fonction de la hauteur d'huile soluble au-dessus de l'orifice : 3,13 m/s à 0,5 m, 4,43 m/s à 1 m, 5,42 m/s à 1,5 m, 6,26 m/s à 2 m ; à 1,5 m, un orifice de Ø 10 mm laisse passer 25,6 L/min en fluide parfait, et 15,8 L/min avec le coefficient de débit 0,62](img/ber-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** La vitesse suit une racine carrée : elle monte vite au début, puis de moins en moins.
- **Le point rouge.** À 1,5 m, le jet sort à 5,42 m/s.
- **Interprétation.** Quand le bac se vide, le débit baisse : la vidange ralentit en fin de course.

## Exercice 2 — Le débitmètre à Venturi

Sur la conduite d'eau de refroidissement, de Ø 50 mm, un tube de Venturi a un col de Ø 25 mm. Le capteur mesure une différence de pression de 12 kPa entre l'entrée et le col.

1. Calculer la vitesse au col et la vitesse dans la conduite.
2. Calculer le débit, en L/min.
3. Quelle différence de niveau verrait-on entre deux tubes piézométriques ?

**Solution**

1. $(S_2 / S_1)^2 = 0{,}25^2 = 0{,}0625$ ; $v_2 = \sqrt{2 \times 12\,000 / (1\,000 \times 0{,}9375)} \approx 5{,}06$ m/s ; $v_1 = v_2 / 4 \approx 1{,}26$ m/s.

2. $Q = \pi \times 0{,}0125^2 \times 5{,}06 \approx 2{,}48 \times 10^{-3}$ m³/s, soit 149 L/min.

3. $\Delta h = 12\,000 / (1\,000 \times 9{,}81) \approx 1{,}22$ m d'eau.

::: demonstration

**Données.** $D = 0{,}05$ m ; $d = 0{,}025$ m ; $\Delta p = 12\,000$ Pa ; $\rho = 1\,000$ kg/m³.

:::: calcul Vitesse au col
- [3] On écrit Bernoulli entre l'entrée et le col, à la même altitude, puis on remplace $v_1$ par la continuité, $v_1 = v_2 \, S_2 / S_1$ :

  $$\Delta p = \frac{\rho}{2} \left(v_2^2 - v_1^2\right) = \frac{\rho \, v_2^2}{2} \left(1 - \left(\frac{S_2}{S_1}\right)^2\right) \qquad v_2 = \sqrt{\frac{2 \, \Delta p}{\rho \left(1 - (S_2 / S_1)^2\right)}}$$

- [4] $S_2 / S_1 = (25 / 50)^2 = 0{,}25$ ; $v_2 = \sqrt{24\,000 / 937{,}5} = \sqrt{25{,}6} \approx 5{,}06$ m/s ; $v_1 = 0{,}25 \times 5{,}06 \approx 1{,}26$ m/s.
- [1] L'eau va à 5,06 m/s au col et à 1,26 m/s dans la conduite.

::::

:::: calcul Débit
- [3] Le débit est la section du col fois la vitesse au col :

  $$Q = \frac{\pi \, d^2}{4} \, v_2$$

- [4] $Q = 4{,}909 \times 10^{-4} \times 5{,}06 \approx 2{,}48 \times 10^{-3}$ m³/s, soit 149 L/min.
- [2] Avec la conduite : $1{,}963 \times 10^{-3} \times 1{,}265 \approx 2{,}48 \times 10^{-3}$ m³/s, le même débit.
- [1] Le circuit débite 149 L/min.

::::

**Conclusion.** Le Venturi indique 5,06 m/s au col et un débit de 149 L/min ; les tubes piézométriques montreraient 1,22 m d'écart.

:::

```python run
from math import pi, sqrt

rho, g, grand, petit, delta_p = 1000, 9.81, 0.05, 0.025, 12000   # kg/m³, N/kg, m, m, Pa

rapport = (petit / grand) ** 2
v_col = sqrt(2 * delta_p / (rho * (1 - rapport**2)))
debit = pi * petit**2 / 4 * v_col
print(f"v col = {v_col:.2f} m/s, v conduite = {v_col * rapport:.2f} m/s")
print(f"Q = {60000 * debit:.0f} L/min, écart de niveau = {delta_p / (rho * g):.2f} m")
```

![Débitmètre à Venturi sur la conduite d'eau de refroidissement : Ø 50 mm, col de Ø 25 mm, différence de pression mesurée Δp = 12 kPa, soit 1,22 m d'eau entre les deux tubes : au col, v₂ = 5,06 m/s ; en amont, v₁ = 1,26 m/s ; débit Q = 2,48 L/s, soit 149 L/min](img/ber-graphe-ex2.svg)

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

1. $Q = 8 \times \pi \times 0{,}002^2 \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s, soit 72,4 L/min.

2. Surface : $H_1 = 0$ ; jet : $H_2 = 2{,}5 + 12^2 / (2 \times 9{,}81) \approx 2{,}5 + 7{,}34 = 9{,}84$ m. Donc $H_m = 9{,}84$ m.

3. Dans la conduite, $v = 1{,}206 \times 10^{-3} / 4{,}909 \times 10^{-4} \approx 2{,}46$ m/s ; $p / (\rho g) = 9{,}84 - 0{,}3 - 0{,}31 = 9{,}23$ m, soit $p \approx 0{,}906$ bar.

4. $P_h = 1\,000 \times 9{,}81 \times 1{,}206 \times 10^{-3} \times 9{,}84 \approx 116$ W ; $P_{\text{absorbée}} = 116 / 0{,}55 \approx 212$ W : le moteur de 0,18 kW ne suffit pas, on prend 0,25 kW.

::: demonstration

**Données.** 8 buses de Ø 4 mm ; $v_{\text{jet}} = 12$ m/s ; rampe à 2,5 m ; conduite Ø 25 mm ; sortie de pompe à 0,3 m ; $\eta = 0{,}55$.

:::: calcul Débit et hauteur manométrique
- [3] Le débit est la somme des débits des buses ; Bernoulli avec pompe, entre la surface du bac et un jet, s'écrit :

  $$Q = n \, \frac{\pi \, d^2}{4} \, v_{\text{jet}} \qquad H_m = z_{\text{jet}} + \frac{v_{\text{jet}}^2}{2 \, g}$$

- [4] $Q = 8 \times 1{,}257 \times 10^{-5} \times 12 \approx 1{,}206 \times 10^{-3}$ m³/s ; $H_m = 2{,}5 + 144 / 19{,}62 \approx 9{,}84$ m.
- [1] La pompe doit débiter 72,4 L/min sous 9,84 m.

::::

:::: calcul Pression à la sortie de la pompe
- [3] Juste après la pompe, la charge vaut déjà $H_m$ ; on retire l'altitude et la hauteur de vitesse :

  $$\frac{p}{\rho \, g} = H_m - z - \frac{v^2}{2 \, g} \qquad v = \frac{Q}{\pi \, D^2 / 4}$$

- [4] $v = 1{,}206 \times 10^{-3} / 4{,}909 \times 10^{-4} \approx 2{,}458$ m/s ; $p / (\rho g) = 9{,}839 - 0{,}3 - 0{,}308 \approx 9{,}23$ m ; $p = 9\,810 \times 9{,}23 \approx 90\,560$ Pa.
- [1] Le manomètre de sortie indique 0,906 bar.

::::

:::: calcul Puissance et moteur
- [3] La puissance hydraulique est le poids du débit fois la hauteur gagnée ; le moteur fournit cette puissance divisée par le rendement :

  $$P_h = \rho \, g \, Q \, H_m \qquad P_{\text{absorbée}} = \frac{P_h}{\eta}$$

- [4] $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 9{,}84 \approx 116$ W ; $P_{\text{absorbée}} = 116 / 0{,}55 \approx 212$ W.
- [2] Avec la pression : $p \times Q = 0{,}906 \times 10^5 \times 1{,}206 \times 10^{-3} \approx 109$ W, plus la hauteur de vitesse et la hauteur de 0,3 m, soit $9\,810 \times 1{,}206 \times 10^{-3} \times 0{,}608 \approx 7$ W : on retrouve 116 W.
- [1] Le moteur doit fournir 212 W : on choisit 0,25 kW.

::::

**Conclusion.** La pompe débite 72,4 L/min sous 9,84 m de hauteur manométrique ; elle absorbe 212 W, donc on installe le moteur de 0,25 kW. Les pertes de charge du cours suivant augmenteront encore ce besoin.

:::

```python run
from math import pi

rho, g = 1000, 9.81                               # kg/m³, N/kg
buses, d_buse, v_jet = 8, 0.004, 12               # nombre, m, m/s
z_rampe, z_pompe, d_conduite, eta = 2.5, 0.3, 0.025, 0.55

debit = buses * pi * d_buse**2 / 4 * v_jet
h_m = z_rampe + v_jet**2 / (2 * g)
v_conduite = debit / (pi * d_conduite**2 / 4)
pression = rho * g * (h_m - z_pompe - v_conduite**2 / (2 * g))
p_h = rho * g * debit * h_m
print(f"Q = {60000 * debit:.1f} L/min, Hm = {h_m:.2f} m, p sortie = {pression / 1e5:.3f} bar")
print(f"P hydraulique = {p_h:.0f} W, P moteur = {p_h / eta:.0f} W")
```

![Charges le long du circuit d'arrosage : à la surface du bac, H = 0 ; la pompe ajoute H_m = 9,84 m ; à la sortie de la pompe, z = 0,3 m, p / (ρ g) = 9,23 m, soit 0,906 bar, v² / (2 g) = 0,31 m ; dans la rampe, z = 2,5 m, p / (ρ g) = 7,03 m, soit 0,69 bar ; au jet, z = 2,5 m, p = 0 et v² / (2 g) = 7,34 m ; débit 72,4 L/min, puissance hydraulique 116 W, moteur 212 W](img/ber-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne rouge.** En fluide parfait, la charge reste à 9,84 m de la pompe jusqu'aux jets.
- **Les barres.** La pression de la rampe, 7,03 m, devient vitesse dans les buses, 7,34 m.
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
| Mesurer un débit | Venturi : $Q = S_2 \sqrt{2 \Delta p / (\rho (1 - m^2))}$ | Exercice 2 |
| Mesurer une vitesse | Pitot : $v = \sqrt{2 \Delta p / \rho}$ | Les formules |
| Choisir une pompe | $H_m$, puis $P = \rho g Q H_m / \eta$ | Exercice 3 |

# Ressources et liens

- [Vidéos : théorème de Bernoulli, explication et exemples (YouTube)](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+Bernoulli+m%C3%A9canique+des+fluides)
- [Vidéos : tube de Venturi et débitmètre (YouTube)](https://www.youtube.com/results?search_query=tube+de+Venturi+d%C3%A9bitm%C3%A8tre+Bernoulli)
- [Vidéos : hauteur manométrique d'une pompe (YouTube)](https://www.youtube.com/results?search_query=hauteur+manom%C3%A9trique+pompe+Bernoulli+g%C3%A9n%C3%A9ralis%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
