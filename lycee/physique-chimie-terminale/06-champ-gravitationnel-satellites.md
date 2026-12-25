---
id: Timmy-PHY-TLE-CGRA-001
titre: Champ gravitationnel, lois de Kepler et satellites
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, gravitation, champ gravitationnel, lois de Kepler, satellite, vitesse orbitale, énergie mécanique, géostationnaire]
ordre: 6
resume: Deux masses s'attirent par la force de gravitation F = G·M·m/r², qui dérive du champ gravitationnel g = G·M/r². Appliqué au PFD, il prévoit les trajectoires circulaires des satellites : vitesse v = √(G·M/r), période T = 2π·√(r³/G·M) (troisième loi de Kepler T²/r³ = constante). L'énergie mécanique E_m = −G·M·m/(2r) caractérise l'orbite ; le satellite géostationnaire tourne à T = 24 h au-dessus de l'équateur.
---

> **Fil rouge 3 (mouvement et interactions)** · **Vient de** : [lois de Newton, énergie, oscillateurs](05-mouvement-newton-oscillateurs.md) · [forces et gravitation (2de)](../physique-chimie-seconde/08-forces-inertie-gravitation.md) · **Sert à** : [ondes, interférences, Doppler](07-ondes-interferences-doppler.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Mouvement et interactions » : mouvement dans un champ de gravitation, satellites et planètes en orbite circulaire, lois de Kepler, période de révolution, satellite géostationnaire

> **Au-delà du programme** · l'expression de l'énergie potentielle $E_p = -G M_T m/r$ s'étudie après le bac. Elle est admise ici, pour calculer l'énergie d'un changement d'orbite (exercice 5).

**À la fin de ce cours, vous saurez :**

- calculer un poids et une force de gravitation (exercice 1) ;
- calculer la vitesse d'un satellite (exercice 2) ;
- utiliser la troisième loi de Kepler (exercices 3, 4 et 6) ;
- comparer l'énergie de deux orbites (exercice 5) ;
- dimensionner une liaison par satellite (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une force universelle : la gravitation

Deux corps de masses $M$ et $m$, séparés d'une distance $r$, s'attirent avec une force de **gravitation universelle** :

$$\vec{F}_{A/B} = -\frac{G\, M\, m}{r^2}\,\vec{u}_{AB}$$

où $G = 6{,}674 \times 10^{-11}\ \text{N·m}^2\text{·kg}^{-2}$ et $\vec{u}_{AB}$ est le vecteur unitaire de A vers B. Au voisinage de la Terre, cette force devient le poids $m\vec{g}$ où $\vec{g}$ est le **champ gravitationnel** terrestre.

![1. Deux masses M et m à distance r s'attirent : F = G·M·m/r². 2. Près de la Terre, le champ g = G·M_T/r² vaut environ 9,8 N/kg au sol : le poids P = m·g. 3. Un satellite en orbite circulaire de rayon r subit F centripète = m·v²/r, d'où v = √(G·M_T/r)](img/06-gravitation-orbite.svg)

À l'atelier GMP, la gravitation explique pourquoi une pièce lâchée tombe (chapitre 5). À plus grande échelle, elle gouverne les trajectoires des satellites, par exemple ceux qui relaient des données vers un poste de supervision éloigné.

::: facile
2 masses s'attirent toujours.
La force de gravitation diminue avec le carré de la distance.
Près de la Terre, cette force est le poids.
Un satellite tourne parce que la gravitation le tire vers le centre.
Sa vitesse orbitale vaut v = racine de G·M/r.
:::

## Les lois de Kepler et le satellite circulaire

Appliqué au PFD ($\sum \vec{F} = m\vec{a}$, [chapitre 5](05-mouvement-newton-oscillateurs.md)), le mouvement d'un satellite autour de la Terre (masse $M_T$) est circulaire uniforme si la seule force est la gravitation, centripète. Les **lois de Kepler** en résultent.

Première loi : la trajectoire est une ellipse dont la Terre occupe un foyer (un cercle ici). Deuxième loi : la ligne Terre-satellite balaie des aires égales en des durées égales. Troisième loi :

$$\frac{T^2}{r^3} = \frac{4\pi^2}{G\, M_T} = \text{constante}$$

**Troisième loi de Kepler** : le carré de la période est proportionnel au cube du demi-grand axe de l'ellipse. Pour une orbite circulaire de rayon $r$, la période vaut $T = 2\pi\sqrt{r^3/(G M_T)}$.

::: facile
Un satellite proche tourne vite.
Un satellite lointain tourne lentement.
La troisième loi de Kepler relie la période au rayon.
La masse du satellite est sans effet.
À 36 000 km d'altitude, un tour dure un jour.
:::

> **À retenir** : la gravitation fournit la force centripète du satellite : $\dfrac{G M_T m}{r^2} = \dfrac{m v^2}{r}$, d'où $v = \sqrt{G M_T/r}$ et $T^2/r^3 = 4\pi^2/(G M_T)$ ; l'énergie mécanique du satellite vaut $E_m = -\dfrac{G M_T m}{2r}$.

# Les formules

## Force et champ de gravitation : F = G·M·m/r², g = G·M/r²

$$\vec{F}_{A/B} = -\frac{G\,M\,m}{r^2}\,\vec{u}_{AB} \qquad \vec{g}(P) = -\frac{G\,M}{r^2}\,\vec{u} \qquad \vec{F} = m\,\vec{g}$$

**Ce que cela représente.**

- **Données.** Les masses $M$ (corps attracteur) et $m$ (corps attiré), la distance $r$ entre leurs centres, $G = 6{,}674 \times 10^{-11}\ \text{N·m}^2\text{·kg}^{-2}$.
- **Résultat.** La force $F$ en N, le champ $\vec{g}$ en N/kg (= m/s²).
- **Interprétation.** Le champ $\vec{g}$ décrit l'« action à distance » de la masse $M$ au point P ; la force sur $m$ vaut $m\vec{g}$. Au sol terrestre, $g = G M_T/R_T^2 = 9{,}82\ \text{N/kg}$.
- **Unités.** (N·m²·kg⁻²)(kg)(kg)/m² = N ✓ ; N/kg = m/s² ✓.

::: demonstration Le champ terrestre au sol vaut g = 9,82 N/kg
**Données.** $M_T = 5{,}97 \times 10^{24}\ \text{kg}$ ; $R_T = 6{,}371 \times 10^{6}\ \text{m}$ ; $G = 6{,}674 \times 10^{-11}\ \text{N·m}^2\text{·kg}^{-2}$.

**On cherche.** $g = G M_T/R_T^2$.

**Raisonnement.** Démonstration directe : définition du champ, application numérique.
**Étape 1, définition.** $g = \dfrac{G M_T}{R_T^2}$.

:::: calcul Valeur de g au sol
- [4] $g = \dfrac{6{,}674 \times 10^{-11} \times 5{,}97 \times 10^{24}}{(6{,}371 \times 10^{6})^2}$.
- [3] Numérateur : $6{,}674 \times 5{,}97 \times 10^{13} = 3{,}984 \times 10^{14}$. Dénominateur : $4{,}059 \times 10^{13}$.
- [2] $g = \dfrac{3{,}984 \times 10^{14}}{4{,}059 \times 10^{13}} = 9{,}82$.
- [1] $g = 9{,}82\ \text{N/kg} = 9{,}82\ \text{m/s}^2$.
::::

**Conclusion.** Au sol, $\vec{g}$ vaut $9{,}82\ \text{N/kg}$ vers le centre de la Terre (unité : N/kg ✓). On mesure 9,81 N/kg en France : la Terre tourne et n'est pas une sphère parfaite.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Earth Orbits » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/orbv.html)
:::

## Vitesse et période d'un satellite circulaire : v = √(G·M/r), T = 2π·√(r³/G·M)

Pour un satellite de masse $m$ en orbite circulaire de rayon $r$ autour de la Terre (masse $M_T$), la gravitation est la seule force, centripète. Le PFD donne :

$$\frac{G\,M_T\,m}{r^2} = \frac{m v^2}{r} \qquad \text{donc} \qquad v = \sqrt{\frac{G\,M_T}{r}} \qquad \text{et} \qquad T = \frac{2\pi r}{v} = 2\pi\sqrt{\frac{r^3}{G\,M_T}}$$

**Ce que cela représente.**

- **Données.** La masse $M_T$ de la Terre, le rayon $r$ de l'orbite (du centre de la Terre au satellite).
- **Résultat.** La vitesse orbitale $v$ (m/s) et la période $T$ (s). Plus l'orbite est haute, plus $v$ est petite et $T$ grande.
- **Interprétation.** Troisième loi de Kepler : $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G M_T} = 9{,}9 \times 10^{-14}\ \text{s}^2\text{/m}^3$ autour de la Terre.
- **Unités.** √(N·m²·kg⁻²·kg/m) = √(m²/s²) = m/s ✓ ; s ✓.

::: demonstration La troisième loi de Kepler
**Données.** Satellite circulaire de rayon $r$, période $T$, autour de la Terre $M_T$.

**On cherche.** La relation $T^2/r^3$.

**Raisonnement.** Démonstration directe : PFD avec la force de gravitation centripète, $v = 2\pi r/T$.
**Étape 1, PFD.** $\dfrac{G M_T m}{r^2} = \dfrac{m v^2}{r}$.

:::: calcul De la gravitation à T²/r³
- [4] $v^2 = \dfrac{G M_T}{r}$ et $v = \dfrac{2\pi r}{T}$, donc $\dfrac{4\pi^2 r^2}{T^2} = \dfrac{G M_T}{r}$.
- [3] En multipliant par $T^2 r$ : $4\pi^2 r^3 = G M_T T^2$.
- [2] $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G M_T}$.
- [1] $T^2/r^3 = \text{constante}$ (3e loi de Kepler).
::::

**Conclusion.** $\dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G M_T}$ : le carré de la période est proportionnel au cube du rayon. Unités : s²/m³ des deux côtés ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Earth Orbits » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/orbv.html)
:::

## Énergie mécanique d'un satellite : E_m = −G·M·m/(2r)

$$E_m = E_c + E_p = \frac{1}{2}m v^2 - \frac{G\,M_T\,m}{r} = -\frac{G\,M_T\,m}{2r}$$

**Ce que cela représente.**

- **Données.** La vitesse orbitale $v = \sqrt{G M_T/r}$ ; l'énergie potentielle de gravitation $E_p = -G M_T m/r$ (nulle à l'infini).
- **Résultat.** $E_m < 0$ : l'orbite est **liée** (le satellite ne peut s'échapper sans apport d'énergie). $E_m = E_c + E_p$ avec $E_c = -E_p/2$.
- **Interprétation.** Pour passer sur une orbite plus haute (r plus grand), $E_m$ augmente (moins négative) : il faut fournir de l'énergie (moteurs).
- **Unités.** N·m = J ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $G$ | constante de gravitation, $6{,}674 \times 10^{-11}\ \text{N·m}^2\text{·kg}^{-2}$ | constante du SI (CODATA) |
| $\vec{g}$ | champ gravitationnel (N/kg = m/s²) | $9{,}81\ \text{N/kg}$ au sol |
| $F$ | force de gravitation (N) | poids d'une caisse de 12 kg : 118 N |
| $r$ | rayon de l'orbite (m) | satellite à $r = 7{,}0 \times 10^{6}$ m |
| $v$ | vitesse orbitale (m/s) | $v = 7{,}6 \times 10^{3}$ m/s à basse orbite |
| $T$ | période (s) | géostationnaire : $T = 86\,164$ s |
| $E_m$ | énergie mécanique du satellite (J) | $E_m = -G M_T m/(2r) < 0$ (orbite liée) |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont le newton (N = kg·m·s⁻²), le joule (J = N·m) et le watt (W = J/s). La constante $G$ s'exprime en $\text{N·m}^2\text{·kg}^{-2} = \text{m}^3\text{·kg}^{-1}\text{·s}^{-2}$. L'altitude d'un satellite se mesure en mètre (et non en km) dans les calculs SI : $1\ \text{km} = 10^{3}\ \text{m}$.

**Exemple — le convoyeur de la cellule de palettisation vu du ciel.** La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) est à la surface de la Terre, à $r = R_T + z$ du centre. Pour un drone de contrôle volant à l'altitude $z = 120\ \text{m}$ au-dessus de l'atelier : on convertit **avant** de calculer, $r = 6{,}371 \times 10^{6} + 120 = 6{,}37112 \times 10^{6}\ \text{m}$. Champ gravitationnel à cette altitude :

$$g(z) = \frac{G M_T}{r^2} = \frac{6{,}674 \times 10^{-11} \times 5{,}97 \times 10^{24}}{(6{,}37112 \times 10^{6})^2} = 9{,}816\ \text{N/kg}$$

**Vérification** : au sol, le même calcul donne $g = 9{,}816\ \text{N/kg}$ ; à 120 m, $g$ a diminué de $2 g z/R_T \approx 3{,}7 \times 10^{-4}\ \text{N/kg}$, négligeable : $g(z) \approx g(0)\left(1 - \dfrac{2z}{R_T}\right)$ ✓. Poids d'une caisse de 12 kg à bord du drone : $P = m g(z) = 12 \times 9{,}816 = 117{,}8\ \text{N}$ (même valeur qu'au sol, à 0,1 N près).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $F = G M m/r^2$ | $G$ en m³·kg⁻¹·s⁻², $M$, $m$ en kg, $r$ en m | m³·kg⁻¹·s⁻² × kg × kg / m² = kg·m·s⁻² = N ✓ |
| $g = G M/r^2$ | idem | N/kg = m·s⁻² ✓ |
| $v = \sqrt{G M/r}$ | $G M/r$ en m²/s² | √(m²·s⁻²) = m/s ✓ |
| $T^2/r^3 = 4\pi^2/(G M)$ | $T$ en s, $r$ en m | s²/m³ = 1/(m³·kg⁻¹·s⁻²·kg) = s²/m³ ✓ |
| $E_m = -G M m/(2r)$ | idem | N·m = J ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $r = R_T + z$, l'altitude $z$ doit être convertie en mètres (120 m et non 0,120 km) **avant** l'addition. La constante $G$ exige des mètres, des kilogrammes et des secondes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["PFD : ΣF = m·a<br/>(chap. 5)"] --> B["Gravitation :<br/>F = G·M·m/r²"]
    B --> C["Satellite circulaire<br/>v = √(G·M/r)"]
    C --> D["Kepler :<br/>T²/r³ = constante"]
    C --> E["Énergie E_m = −GMm/2r<br/>orbite liée"]
    D --> F["Ondes et signaux<br/>(chap. 7)"]
```

Le [chapitre 5](05-mouvement-newton-oscillateurs.md) donnait le PFD et la force centripète $m v^2/r$ ; ce chapitre branche une vraie force sur ce cadre : la gravitation. Le poids n'est que la gravitation terrestre au sol.

Ce cours sert au [chapitre 7](07-ondes-interferences-doppler.md) : les satellites émettent des ondes électromagnétiques (signaux de géolocalisation) soumises à l'effet Doppler.

# Exemple travaillé

**Mettre un satellite en orbite basse.** Un satellite de masse $m = 800\ \text{kg}$ est placé en orbite circulaire à l'altitude $z = 400\ \text{km}$ au-dessus de la Terre ($M_T = 5{,}97 \times 10^{24}\ \text{kg}$, $R_T = 6{,}371 \times 10^{6}\ \text{m}$, $G = 6{,}674 \times 10^{-11}\ \text{N·m}^2\text{·kg}^{-2}$). Calculer le rayon $r$, la vitesse orbitale $v$, la période $T$, et l'énergie mécanique $E_m$. Le satellite est-il géostationnaire ?

![1. Orbite circulaire de rayon r = R_T + 400 km = 6,771×10⁶ m autour de la Terre ; vitesse v = 7,67×10³ m/s ; période T = 5 546 s ≈ 92,4 min. 2. Énergie : E_c = ½mv² = 2,35×10¹⁰ J et E_p = −GM_Tm/r = −4,71×10¹⁰ J, donc E_m = −2,35×10¹⁰ J (orbite liée, E_m < 0)](img/06-exemple-satellite.svg)

**Étape 1, le rayon de l'orbite.** On convertit l'altitude : $z = 400\ \text{km} = 4{,}00 \times 10^{5}\ \text{m}$, donc :

$$r = R_T + z = 6{,}371 \times 10^{6} + 4{,}00 \times 10^{5} = 6{,}771 \times 10^{6}\ \text{m}$$

**Étape 2, la vitesse orbitale.**

$$v = \sqrt{\frac{G M_T}{r}} = \sqrt{\frac{6{,}674 \times 10^{-11} \times 5{,}97 \times 10^{24}}{6{,}771 \times 10^{6}}} = \sqrt{\frac{3{,}984 \times 10^{14}}{6{,}771 \times 10^{6}}} = \sqrt{5{,}884 \times 10^{7}} = 7{,}67 \times 10^{3}\ \text{m/s}$$

**Étape 3, la période (3e loi de Kepler).**

$$T = 2\pi\sqrt{\frac{r^3}{G M_T}} = 2\pi\sqrt{\frac{(6{,}771 \times 10^{6})^3}{3{,}984 \times 10^{14}}} = 2\pi\sqrt{\frac{3{,}104 \times 10^{20}}{3{,}984 \times 10^{14}}} = 2\pi\sqrt{7{,}791 \times 10^{5}} = 5{,}55 \times 10^{3}\ \text{s} \approx 92\ \text{min}$$

**Étape 4, l'énergie mécanique.**

$$E_m = -\frac{G M_T m}{2r} = -\frac{3{,}984 \times 10^{14} \times 800}{2 \times 6{,}771 \times 10^{6}} = -\frac{3{,}187 \times 10^{17}}{1{,}354 \times 10^{7}} = -2{,}35 \times 10^{10}\ \text{J}$$

Vérification : $E_c = \frac{1}{2} m v^2 = \frac{1}{2} \times 800 \times (7{,}67 \times 10^{3})^2 = 2{,}35 \times 10^{10}$ J et $E_p = -2 E_c = -4{,}71 \times 10^{10}$ J, donc $E_m = E_c + E_p = -2{,}35 \times 10^{10}$ J ✓.

**Étape 5, géostationnaire ?** Non : un satellite géostationnaire a $T = 86\,164$ s (1 jour sidéral) ; ici $T = 5{,}55 \times 10^{3}$ s ≈ 92 min. Le géostationnaire est à $r \approx 4{,}22 \times 10^{7}$ m (altitude ≈ 36 000 km).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

G = 6.674e-11
M_T = 5.97e24
R_T = 6.371e6
z = 400e3                                 # 400 km convertis en m
m = 800.0
r = R_T + z
v = math.sqrt(G * M_T / r)
T = 2 * math.pi * math.sqrt(r ** 3 / (G * M_T))
Em = -G * M_T * m / (2 * r)
print("r =", format(r, ".3e").replace(".", ","), "m ;  v =",
      format(v, ".2e").replace(".", ","), "m/s")
print("T =", fr(T, 0), "s =", fr(T / 60, 1), "min")
print("E_m =", format(Em, ".2e").replace(".", ","), "J  (E_c =",
      format(0.5 * m * v ** 2, ".2e").replace(".", ","), "J = -E_p/2)")
print("geostationnaire ? T = 86164 s ->", abs(T - 86164) < 1)
```

**Sur le schéma.**

- **Interprétation.** Le cercle de rayon $r = 6{,}771 \times 10^{6}$ m (panneau 1) porte le satellite à la vitesse $v = 7{,}67 \times 10^{3}$ m/s. Le panneau 2 montre que $E_c$ et $|E_p|$ se lisent en proportion 1:2, d'où $E_m = E_c + E_p = -2{,}35 \times 10^{10}$ J < 0 : orbite liée ✓.

# Pièges classiques

> **Piège classique** : confondre altitude $z$ et rayon $r$ de l'orbite. Le rayon se mesure depuis le **centre** de la Terre : $r = R_T + z$. Avec $z = 400\ \text{km}$ pris pour $r$, on trouverait $v = \sqrt{G M_T/(4 \times 10^5)} = 3{,}16 \times 10^{4}$ m/s, soit quatre fois trop. **Détection** : toujours écrire $r = R_T + z$ avec $z$ converti en mètres avant l'addition.

> **Piège n°2** : oublier que la masse du satellite s'élimine. Dans $G M_T m/r^2 = m v^2/r$, le $m$ se simplifie : $v$ ne dépend pas de la masse du satellite. **Détection** : écrire le PFD avec les deux $m$ avant de simplifier.

> **Piège n°3** : croire qu'un satellite « tombe » ou que la gravitation disparaît en orbite. Le satellite est en **chute libre permanente** : la gravitation fournit la force centripète. **Détection** : l'apesanteur ressentie à bord ne signifie pas l'absence de gravité ($g \approx 8{,}7\ \text{N/kg}$ à 400 km), mais l'absence de réaction du support.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Poids d'une caisse

**Difficulté : 1/5**

Calculer le poids d'une caisse de $m = 12\ \text{kg}$ au sol terrestre ($g = 9{,}81\ \text{N/kg}$). Quelle est la force de gravitation exercée par la Terre sur elle ($M_T = 5{,}97 \times 10^{24}\ \text{kg}$, $R_T = 6{,}371 \times 10^{6}\ \text{m}$) ?

**Solution**

$$P = m g = 12 \times 9{,}81 = 117{,}72\ \text{N} \approx 118\ \text{N}$$

Par la loi universelle : $F = G M_T m/R_T^2 = 6{,}674 \times 10^{-11} \times 5{,}97 \times 10^{24} \times 12/(6{,}371 \times 10^{6})^2 = 118\ \text{N}$ ✓ (même valeur : $P = mg$ avec $g = GM_T/R_T^2$).

::: demonstration
**Données.** $m = 12$ kg ; $g = 9{,}81$ N/kg ; $M_T$, $R_T$, $G$.

**On cherche.** $P$ et $F$.

**Raisonnement.** Démonstration directe : $P = mg$, puis $F = GM_Tm/R_T^2 = m \times (GM_T/R_T^2) = mg$.

**Conclusion.** $P = F = 118$ N. Unités : N ✓.
:::

```python run
G, M_T, R_T, m = 6.674e-11, 5.97e24, 6.371e6, 12.0
g = G * M_T / R_T ** 2
print("g =", format(g, ".2f").replace(".", ","), "N/kg ;  P = m.g =",
      format(m * g, ".2f").replace(".", ","), "N")
```

## Exercice 2 — Vitesse orbitale à 400 km

**Difficulté : 2/5**

Un satellite orbite à l'altitude $z = 400\ \text{km}$. Calculer son rayon d'orbite $r$ et sa vitesse $v$. ($M_T = 5{,}97 \times 10^{24}\ \text{kg}$, $R_T = 6{,}371 \times 10^{6}\ \text{m}$, $G = 6{,}674 \times 10^{-11}$.)

**Solution**

$r = R_T + z = 6{,}371 \times 10^{6} + 4{,}00 \times 10^{5} = 6{,}771 \times 10^{6}\ \text{m}$.

$$v = \sqrt{\frac{G M_T}{r}} = 7{,}67 \times 10^{3}\ \text{m/s} \approx 27\,600\ \text{km/h}$$

::: demonstration
**Données.** $z = 400$ km = 4,00×10⁵ m ; $R_T$, $M_T$, $G$.

**On cherche.** $r$ et $v$.

**Raisonnement.** Démonstration directe : $r = R_T + z$ (conversion km → m avant), puis $v = \sqrt{GM_T/r}$.

**Conclusion.** $r = 6{,}771 \times 10^{6}$ m ; $v = 7{,}67 \times 10^{3}$ m/s. Unités : m, m/s ✓.
:::

```python run
import math
G, M_T, R_T = 6.674e-11, 5.97e24, 6.371e6
r = R_T + 400e3
v = math.sqrt(G * M_T / r)
print("r =", format(r, ".4e").replace(".", ","), "m ;  v =",
      format(v, ".3e").replace(".", ","), "m/s =",
      format(v * 3.6 / 1000, ".0f").replace(".", ","), "km/h")
```

## Exercice 3 — Troisième loi de Kepler : période à 400 km

**Difficulté : 3/5**

Calculer la période $T$ du satellite de l'exercice 2, d'abord par $T = 2\pi r/v$, puis par la troisième loi de Kepler $T^2 = 4\pi^2 r^3/(G M_T)$. Comparer.

**Solution**

- Par $T = 2\pi r/v$ : $T = 2\pi \times 6{,}771 \times 10^{6}/7{,}67 \times 10^{3} = 5{,}55 \times 10^{3}\ \text{s}$.
- Par Kepler : $T^2 = 4\pi^2 \times (6{,}771 \times 10^{6})^3/(3{,}984 \times 10^{14}) = 3{,}08 \times 10^{7}\ \text{s}^2$, donc $T = 5{,}55 \times 10^{3}\ \text{s}$ ✓.

Les deux méthodes coïncident (la deuxième est la 3e loi de Kepler).

::: demonstration
**Données.** $r = 6{,}771 \times 10^{6}$ m ; $v = 7{,}67 \times 10^{3}$ m/s ; $G M_T = 3{,}984 \times 10^{14}$.

**On cherche.** $T$ par deux chemins.

**Raisonnement.** Démonstration directe : $T = 2\pi r/v$ ; puis Kepler $T^2/r^3 = 4\pi^2/(G M_T)$.

**Conclusion.** $T = 5{,}55 \times 10^{3}\ \text{s} \approx 92{,}4$ min. Unités : s ✓.
:::

```python run
import math
G, M_T, R_T = 6.674e-11, 5.97e24, 6.371e6
r = R_T + 400e3
v = math.sqrt(G * M_T / r)
T1 = 2 * math.pi * r / v
T2 = math.sqrt(4 * math.pi ** 2 * r ** 3 / (G * M_T))
print("T = 2.pi.r/v =", format(T1, ".1f").replace(".", ","),
      "s ;  par Kepler =", format(T2, ".1f").replace(".", ","), "s")
print("soit", format(T1 / 60, ".1f").replace(".", ","), "min")
```

## Exercice 4 — Altitude du satellite géostationnaire

**Difficulté : 3/5**

Un satellite géostationnaire a une période $T = 86\,164$ s (jour sidéral) et reste au-dessus du même point de l'équateur. Calculer son rayon d'orbite $r$ et son altitude $z = r - R_T$. (Même données que l'exercice 2.)

**Solution**

Par Kepler : $r^3 = \dfrac{G M_T T^2}{4\pi^2} = \dfrac{3{,}984 \times 10^{14} \times (86\,164)^2}{39{,}478} = \dfrac{3{,}984 \times 10^{14} \times 7{,}424 \times 10^{9}}{39{,}478} = 7{,}493 \times 10^{22}\ \text{m}^3$

$$r = (7{,}493 \times 10^{22})^{1/3} = 4{,}216 \times 10^{7}\ \text{m} \qquad z = r - R_T = 4{,}216 \times 10^{7} - 6{,}371 \times 10^{6} = 3{,}579 \times 10^{7}\ \text{m} \approx 35\,800\ \text{km}$$

Vérification : $v = 2\pi r/T = 2\pi \times 4{,}216 \times 10^{7}/86\,164 = 3{,}07 \times 10^{3}\ \text{m/s}$ ✓ (vitesse du géostationnaire).

::: demonstration
**Données.** $T = 86\,164$ s ; $G M_T = 3{,}984 \times 10^{14}$ ; $R_T = 6{,}371 \times 10^{6}$ m.

**On cherche.** $r$ puis $z$.

**Raisonnement.** Démonstration directe : Kepler $T^2 = 4\pi^2 r^3/(G M_T)$, on isole $r$, puis $z = r - R_T$ (conversion m → km après).

**Conclusion.** $r = 4{,}216 \times 10^{7}$ m ; $z \approx 3{,}58 \times 10^{7}$ m ≈ 35 800 km. Unités : m ✓.
:::

```python run
import math
G, M_T, R_T = 6.674e-11, 5.97e24, 6.371e6
T = 86164.0
r = (G * M_T * T ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
print("r =", format(r, ".3e").replace(".", ","), "m ;  z =",
      format((r - R_T) / 1000, ".0f").replace(".", ","), "km")
print("v = 2.pi.r/T =", format(2 * math.pi * r / T, ".2e").replace(".", ","),
      "m/s")
```

## Exercice 5 — Énergie mécanique d'un satellite et changement d'orbite

**Difficulté : 4/5**

Le satellite de 800 kg de l'exemple travaillé est à $r_1 = 6{,}771 \times 10^{6}$ m ($E_{m,1} = -2{,}35 \times 10^{10}$ J). On le transfère sur l'orbite géostationnaire $r_2 = 4{,}216 \times 10^{7}$ m.

1. Calculer $E_{m,2}$.
2. Quelle énergie minimale faut-il fournir ? (On néglige l'énergie cinétique des moteurs.)
3. La vitesse à l'orbite géostationnaire vaut $v_2 = 3{,}07 \times 10^{3}$ m/s ; vérifier que $E_c = -E_p/2$ sur les deux orbites.

**Solution**

1. $E_{m,2} = -\dfrac{G M_T m}{2 r_2} = -\dfrac{3{,}984 \times 10^{14} \times 800}{2 \times 4{,}216 \times 10^{7}} = -3{,}78 \times 10^{9}\ \text{J}$.

2. Énergie à fournir : $\Delta E = E_{m,2} - E_{m,1} = -3{,}78 \times 10^{9} - (-2{,}354 \times 10^{10}) = 1{,}98 \times 10^{10}\ \text{J}$.

3. Orbite 1 : $E_c = \frac{1}{2}mv_1^2 = 2{,}35 \times 10^{10}$ J et $E_p = -2 E_c = -4{,}71 \times 10^{10}$ J ✓. Orbite 2 : $E_{c,2} = \frac{1}{2} \times 800 \times (3{,}07 \times 10^{3})^2 = 3{,}78 \times 10^{9}$ J et $E_{p,2} = -2 E_{c,2} = -7{,}56 \times 10^{9}$ J ; $E_{m,2} = -3{,}78 \times 10^{9}$ J ✓.

::: demonstration
**Données.** $m = 800$ kg ; $r_1 = 6{,}771 \times 10^{6}$ m ; $r_2 = 4{,}216 \times 10^{7}$ m ; $G M_T = 3{,}984 \times 10^{14}$.

**On cherche.** $E_{m,2}$, $\Delta E$, vérification $E_c = -E_p/2$.

**Raisonnement.** Démonstration directe : $E_m = -GM_Tm/(2r)$, différence, et $v^2 = GM_T/r$ donne $E_c = GM_Tm/(2r) = -E_p/2$.

**Conclusion.** $E_{m,2} = -3{,}78 \times 10^{9}$ J ; il faut fournir $\Delta E = 1{,}98 \times 10^{10}$ J. Unités : J ✓.
:::

```python run
G, M_T = 6.674e-11, 5.97e24
m = 800.0
r1, r2 = 6.771e6, 4.216e7
Em1 = -G * M_T * m / (2 * r1)
Em2 = -G * M_T * m / (2 * r2)
print("E_m1 =", format(Em1, ".2e").replace(".", ","), "J ;  E_m2 =",
      format(Em2, ".2e").replace(".", ","), "J")
print("Delta E a fournir =", format(Em2 - Em1, ".2e").replace(".", ","), "J")
```

## Exercice 6 — Deux satellites : Kepler et comparaison

**Difficulté : 4/5**

Deux satellites A et B tournent autour de la Terre sur des orbites circulaires de rayons $r_A = 7{,}0 \times 10^{6}$ m et $r_B = 2 r_A$. En utilisant la troisième loi de Kepler, calculer $T_B/T_A$ et $v_B/v_A$ sans calculer les valeurs absolues.

**Solution**

- Kepler : $T^2/r^3 =$ constante, donc $\dfrac{T_B^2}{T_A^2} = \dfrac{r_B^3}{r_A^3} = 2^3 = 8$, d'où $T_B/T_A = \sqrt{8} = 2\sqrt{2} \approx 2{,}83$.
- Vitesse : $v^2 = G M_T/r$, donc $\dfrac{v_B^2}{v_A^2} = \dfrac{r_A}{r_B} = \dfrac{1}{2}$, d'où $v_B/v_A = 1/\sqrt{2} \approx 0{,}707$.

Vérification numérique : $T_A = 2\pi\sqrt{r_A^3/(GM_T)} = 5{,}83 \times 10^{3}$ s et $T_B = 1{,}65 \times 10^{4}$ s ; rapport 2,83 ✓.

::: demonstration
**Données.** $r_B = 2 r_A$ ; orbites circulaires autour de la Terre.

**On cherche.** $T_B/T_A$ et $v_B/v_A$.

**Raisonnement.** Démonstration directe : rapports de la 3e loi de Kepler et de $v^2 = GM_T/r$, sans passer par les valeurs absolues.

**Conclusion.** $T_B/T_A = 2\sqrt{2} \approx 2{,}83$ ; $v_B/v_A = 1/\sqrt{2} \approx 0{,}707$.
:::

```python run
import math
ratio_T = math.sqrt(8)
ratio_v = 1 / math.sqrt(2)
print("T_B/T_A = sqrt(8) =", format(ratio_T, ".3f").replace(".", ","))
print("v_B/v_A = 1/sqrt(2) =", format(ratio_v, ".3f").replace(".", ","))
```

## Exercice 7 — Liaison de la cellule de palettisation par satellite (exercice pivot : orbite et communication)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) transmet ses données de production à un poste de supervision éloigné. Elle passe par un satellite relais en orbite circulaire basse à $z = 400\ \text{km}$. La liaison descend à la fréquence $f_e = 2{,}4\ \text{GHz}$.

![1. La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) communique avec un satellite à z = 400 km (r = 6,771×10⁶ m, v = 7,67×10³ m/s, T = 5 546 s ≈ 92 min). 2. Le bilan : durée de visibilité ≈ 2·r·θ/v avec θ = arccos(R_T/r) ≈ 0,345 rad, soit environ 10 min par passage ; E_m = −2,35×10¹⁰ J pour m = 800 kg ; décision : 10 satellites au moins pour une couverture continue](img/06-pivot-satellite.svg)

**Rappel.** Le PFD et la force centripète ont été vus au [chapitre 5](05-mouvement-newton-oscillateurs.md). La troisième loi de Kepler dans ce chapitre ; l'effet Doppler sur le signal émis sera vu au [chapitre 7](07-ondes-interferences-doppler.md).

1. Calculer $r$, $v$, $T$ du satellite.
2. Calculer l'angle $\theta = \arccos(R_T/r)$ entre la verticale de la cellule et le satellite quand il passe à l'horizon (angle mesuré au centre de la Terre). Puis la durée de visibilité d'un passage $t_{vis} \approx 2 r \theta / v$.
3. Combien de satellites (espacés régulièrement sur la même orbite) faut-il pour que la cellule ait **toujours** un satellite en vue ?
4. Calculer $E_m$ pour $m = 800\ \text{kg}$. Décision : le cahier des charges exige une liaison permanente ; que retenir pour le nombre de satellites ?

**Solution**

1. $r = R_T + z = 6{,}371 \times 10^{6} + 4{,}00 \times 10^{5} = 6{,}771 \times 10^{6}\ \text{m}$ ; $v = \sqrt{G M_T/r} = 7{,}67 \times 10^{3}\ \text{m/s}$ ; $T = 2\pi r/v = 5{,}55 \times 10^{3}\ \text{s} \approx 92$ min.

2. $\cos\theta = R_T/r = 6{,}371/6{,}771 = 0{,}9409$, donc $\theta = \arccos(0{,}9409) = 0{,}345\ \text{rad}$ (19,8°). Durée de visibilité :

$$t_{vis} = \frac{2 r \theta}{v} = \frac{2 \times 6{,}771 \times 10^{6} \times 0{,}345}{7{,}67 \times 10^{3}} = 609\ \text{s} \approx 10{,}2\ \text{min}$$

3. Un satellite couvre une fraction $2\theta/(2\pi) = \theta/\pi = 0{,}345/3{,}1416 = 0{,}110$ de l'orbite, soit environ 11 % du temps. Pour une couverture continue : $N = \lceil \pi/\theta \rceil = \lceil 9{,}1 \rceil = 10$ satellites espacés régulièrement (en pratique, avec marge : 10 à 12).

4. $E_m = -G M_T m/(2r) = -2{,}35 \times 10^{10}\ \text{J}$ (orbite liée, $E_m < 0$) ✓.

**Décision** : pour une liaison permanente de la cellule, il faut **au moins 10 satellites** sur cette orbite basse (constellation). L'autre choix est un satellite géostationnaire (z ≈ 35 800 km, T = 86 164 s), toujours visible mais avec un délai de transmission plus long.

::: demonstration
**Données.** $z = 400$ km ; $R_T = 6{,}371 \times 10^{6}$ m ; $M_T = 5{,}97 \times 10^{24}$ kg ; $m = 800$ kg.

**On cherche.** $r$, $v$, $T$, $\theta$, $t_{vis}$, $N$, $E_m$.

**Raisonnement.** Démonstration directe : $r = R_T + z$, $v = \sqrt{GM_T/r}$, $T = 2\pi r/v$, géométrie de visibilité $\cos\theta = R_T/r$, $t_{vis} = 2r\theta/v$, $N = \lceil \pi/\theta \rceil$, $E_m = -GM_Tm/(2r)$.
**Étape 1, orbite.** $r = 6{,}771 \times 10^{6}$ m ; $v = 7{,}67 \times 10^{3}$ m/s ; $T = 5{,}55 \times 10^{3}$ s.
**Étape 2, visibilité.** $\theta = 0{,}345$ rad ; $t_{vis} = 609$ s ≈ 10 min ; $N = 10$.
**Étape 3, énergie.** $E_m = -2{,}35 \times 10^{10}$ J.

**Conclusion.** 10 satellites pour une couverture continue ; alternative : 1 satellite géostationnaire. Unités : m, m/s, s, rad, J ✓.

**Source.** [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Earth Orbits » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/orbv.html)
:::

```python run
import math
G, M_T, R_T = 6.674e-11, 5.97e24, 6.371e6
z, m = 400e3, 800.0
r = R_T + z
v = math.sqrt(G * M_T / r)
T = 2 * math.pi * r / v
theta = math.acos(R_T / r)
t_vis = 2 * r * theta / v
N = math.ceil(math.pi / theta)
Em = -G * M_T * m / (2 * r)
print("r =", format(r, ".3e").replace(".", ","), "m ; v =",
      format(v, ".2e").replace(".", ","), "m/s ; T =",
      format(T, ".0f").replace(".", ","), "s")
print("theta =", format(theta, ".3f").replace(".", ","), "rad ; t_vis =",
      format(t_vis, ".0f").replace(".", ","), "s =",
      format(t_vis / 60, ".1f").replace(".", ","), "min")
print("N = ceil(pi/theta) =", N, "satellites ;  E_m =",
      format(Em, ".2e").replace(".", ","), "J")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 montre la cellule et le satellite à $r = 6{,}771 \times 10^{6}$ m avec $v = 7{,}67 \times 10^{3}$ m/s et $T = 92$ min. Le panneau 2 résume la visibilité : $\theta = 0{,}345$ rad, $t_{vis} \approx 10$ min par passage, d'où $N = 10$ satellites pour une liaison permanente, et $E_m = -2{,}35 \times 10^{10}$ J (orbite liée).

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle force maintient un satellite sur son orbite ?
2. La distance entre deux corps double. Que devient la force ?
3. D'où mesure-t-on le rayon de l'orbite ?
4. Un satellite plus lourd tourne-t-il plus vite sur la même orbite ?
5. Pourquoi un satellite géostationnaire paraît-il immobile ?

**Solution**

1. La gravitation exercée par la Terre. Elle est dirigée vers le centre de la Terre. À revoir : [Une force universelle : la gravitation](#une-force-universelle-la-gravitation).
2. Elle est divisée par 4. À revoir : [Une force universelle : la gravitation](#une-force-universelle-la-gravitation).
3. Du centre de la Terre : $r = R_T + z$. À revoir : [Pièges classiques](#pieges-classiques).
4. Non : sa masse disparaît du calcul. À revoir : [Pièges classiques](#pieges-classiques).
5. Il tourne au-dessus de l'équateur, dans le même sens que la Terre et avec la même période. À revoir : [Exercice 4 — Altitude du satellite géostationnaire](#exercice-4-altitude-du-satellite-geostationnaire).

## L'essentiel

- La gravitation universelle et le champ :
  - $\boldsymbol{\vec{F} = -\dfrac{G\,M\,m}{r^2}\,\vec{u} \qquad \vec{g} = -\dfrac{G\,M}{r^2}\,\vec{u} \qquad \vec{F} = m\vec{g}}$
- Satellite circulaire (PFD + gravitation centripète) :
  - $\boldsymbol{v = \sqrt{\dfrac{G M_T}{r}} \qquad T = 2\pi\sqrt{\dfrac{r^3}{G M_T}} \qquad \dfrac{T^2}{r^3} = \dfrac{4\pi^2}{G M_T}}$ (3e loi de Kepler)
- Énergie mécanique du satellite (orbite liée) :
  - $\boldsymbol{E_m = -\dfrac{G M_T m}{2r} = E_c + E_p \quad \text{avec} \quad E_c = -\dfrac{E_p}{2}}$
- Le rayon $r$ se mesure depuis le centre de la Terre : $r = R_T + z$, avec $z$ en mètres.
- Image mentale : le satellite tombe en permanence vers la Terre, mais sa vitesse tangentielle le fait « rater » la Terre : il tourne.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Force ou poids | $F = G M m/r^2 = m g$ | Les formules, exercice 1 |
| Vitesse orbitale | $v = \sqrt{G M_T/r}$ | Exemple travaillé, exercice 2 |
| Période (Kepler) | $T = 2\pi\sqrt{r^3/(G M_T)}$ | Exercice 3 |
| Altitude du géostationnaire | $T = 86\,164$ s → $z \approx 35\,800$ km | Exercice 4 |
| Énergie d'un satellite | $E_m = -G M_T m/(2r)$ | Exercice 5, 7 |
| Comparer deux orbites | rapports : $T_B/T_A = (r_B/r_A)^{3/2}$, $v_B/v_A = \sqrt{r_A/r_B}$ | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : satellites, planètes et lois de Kepler.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Kepler's Laws » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/kepler.html) : énoncé des trois lois de Kepler.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Earth Orbits » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/orbv.html) : vitesse et période d'un satellite de la Terre.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Gravitational Potential Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/gpot.html) : énergie potentielle de gravitation.
- [NASA, fiche de la Terre (en anglais)](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) : masse et rayon de la Terre.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — NASA : orbites et troisième loi de Kepler](https://www.youtube.com/results?search_query=NASA+orbite+troisieme+loi+Kepler+satellite)
- [YouTube — gravitation, vitesse orbitale, lois de Kepler, terminale](https://www.youtube.com/results?search_query=gravitation+vitesse+orbitale+lois+de+Kepler+terminale)
- [YouTube — satellite géostationnaire, altitude 36 000 km, terminale](https://www.youtube.com/results?search_query=satellite+geostationnaire+altitude+36000+km+terminale)
