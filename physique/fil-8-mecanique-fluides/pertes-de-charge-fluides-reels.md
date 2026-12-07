---
titre: Écoulement d'un fluide réel : nombre de Reynolds et pertes de charge
niveau: avance
classe: BAC+2
tags: [but-gmp, mécanique des fluides, fluide réel, viscosité, nombre de Reynolds, pertes de charge, diagramme de Moody, pompe]
ordre: 3
resume: Un fluide réel frotte sur les parois et sur lui-même ; le nombre de Reynolds, Re = v D / ν, dit si l'écoulement est laminaire, Re < 2 000, ou turbulent, Re > 4 000. Le long d'une conduite, la charge baisse : pertes régulières Δh = λ (L / D) v² / (2 g), avec λ = 64 / Re en laminaire et λ lu sur le diagramme de Moody en turbulent ; pertes singulières Δh = K v² / (2 g) aux coudes, vannes et entrées. La pompe doit fournir la hauteur géométrique, la vitesse et toutes les pertes.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [Bernoulli pour un fluide parfait](bernoulli-fluide-parfait.md) (BUT), [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md) (BUT) · outil maths : [logarithme décimal](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : le choix d'une pompe sur un réseau réel, [les efforts sur les coudes et les jets](quantite-mouvement-pompes-reseau.md) (BAC+3)

# Ce que la notion représente

## Un fluide réel frotte

Un fluide réel a une **viscosité** : ses couches glissent les unes sur les autres en frottant, et la couche au contact de la paroi y reste collée. Sa vitesse y est nulle. On mesure ce frottement interne par la **viscosité cinématique** $\nu$, en m²/s : $1{,}0 \times 10^{-6}$ m²/s pour l'eau à 20 °C, $46 \times 10^{-6}$ m²/s pour une huile hydraulique ISO VG 46 à 40 °C. Une huile froide est bien plus visqueuse : environ $400 \times 10^{-6}$ m²/s à 10 °C.

Dans une conduite, la vitesse varie donc d'un point à l'autre de la section : nulle à la paroi, maximale au centre. Les formules utilisent la **vitesse moyenne** $v = Q / S$, la même que dans le cours de [débit et continuité](../fil-7-fluides/debit-continuite.md).

![Profils de vitesse dans une conduite : un fluide parfait glisse en bloc, avec la même vitesse partout ; un fluide réel colle à la paroi, où sa vitesse est nulle ; en régime laminaire, le profil est une parabole dont le maximum vaut deux fois la vitesse moyenne ; en régime turbulent, il est aplati au centre et très raide près des parois](img/rel-profils.svg)

::: facile
Un vrai liquide frotte sur le tuyau.
Contre la paroi, il reste immobile.
Au centre du tuyau, il va le plus vite.
:::

## Deux façons de s'écouler

En 1883, Osborne Reynolds injecte un filet de colorant dans une conduite d'eau. À faible vitesse, le filet reste rectiligne : les couches glissent sans se mélanger, c'est le régime **laminaire**. À grande vitesse, le filet se brise en tourbillons et colore toute la conduite : c'est le régime **turbulent**. Entre les deux, le filet ondule : c'est la **transition**.

Le régime dépend d'un seul nombre sans unité, le **nombre de Reynolds**. Il compare l'inertie du fluide, qui pousse au désordre, à sa viscosité, qui calme l'écoulement.

![Expérience de Reynolds : un filet de colorant injecté dans une conduite reste rectiligne en régime laminaire, Re < 2 000 ; il se met à onduler en régime de transition, entre 2 000 et 4 000 ; il se mélange à tout l'écoulement en régime turbulent, Re > 4 000 ; Re = v D / ν compare l'inertie du fluide à sa viscosité](img/rel-regimes.svg)

```mermaid
flowchart TB
    R["Nombre de Reynolds<br/>Re = v D / ν"] --> L["Re < 2 000<br/>laminaire"]
    R --> T["2 000 à 4 000<br/>transition"]
    R --> U["Re > 4 000<br/>turbulent"]
    L --> L2["λ = 64 / Re"]
    U --> U2["λ lu sur<br/>le diagramme de Moody"]
```

::: facile
Un liquide lent coule en couches bien rangées.
Un liquide rapide fait des tourbillons.
Un nombre, le nombre de Reynolds, dit lequel des 2 arrive.
:::

## La charge baisse le long de la conduite

Pour un fluide parfait, la charge $H$ reste la même d'un bout à l'autre (cours de [Bernoulli](bernoulli-fluide-parfait.md)). Un fluide réel en perd une partie en chaleur à cause des frottements : c'est la **perte de charge**, notée $\Delta h$ et comptée en mètres de fluide. Elle a deux origines :

- les **pertes régulières**, le long des tronçons droits, proportionnelles à la longueur ;
- les **pertes singulières**, concentrées en un point : entrée, coude, vanne, rétrécissement, sortie.

> **À retenir** : une perte de charge est une énergie transformée en chaleur. La pompe doit la fournir en plus de la hauteur et de la vitesse.

::: facile
Le frottement fait perdre de l'énergie au liquide.
Cette perte grandit avec la longueur du tuyau.
Chaque coude et chaque vanne en ajoute un peu.
:::

# Les formules

## Le nombre de Reynolds

$$Re = \frac{v \, D}{\nu} \qquad \text{laminaire si } Re < 2\,000 \qquad \text{turbulent si } Re > 4\,000$$

**Ce que cela représente.**

- **Données.** De l'eau à 20 °C, $\nu = 1{,}0 \times 10^{-6}$ m²/s, circule à 0,5 m/s dans un tube de Ø 20 mm.
- **Méthode.** On multiplie la vitesse moyenne par le diamètre intérieur, puis on divise par la viscosité cinématique, toutes les grandeurs en unités SI.
- **Résultat.** $Re = 0{,}5 \times 0{,}02 / 10^{-6} = 10\,000$ : l'écoulement est turbulent.
- **Interprétation.** L'eau, peu visqueuse, est presque toujours turbulente dans les conduites d'atelier ; l'huile hydraulique, 46 fois plus visqueuse à 40 °C, est souvent laminaire.

## Les pertes de charge régulières

La formule de **Darcy-Weisbach** donne la perte le long d'un tronçon droit de longueur $L$ et de diamètre $D$ :

$$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g} \qquad \Delta p_r = \rho \, g \, \Delta h_r$$

Le **coefficient de perte de charge** $\lambda$, sans unité, dépend du régime :

$$\lambda = \frac{64}{Re} \text{ (laminaire)} \qquad \frac{1}{\sqrt{\lambda}} = -2 \log_{10}\left(\frac{\varepsilon / D}{3{,}7} + \frac{2{,}51}{Re \, \sqrt{\lambda}}\right) \text{ (turbulent, Colebrook)}$$

En régime turbulent, $\lambda$ dépend aussi de la **rugosité relative** $\varepsilon / D$, où $\varepsilon$ est la hauteur moyenne des aspérités de la paroi : environ 0,0015 mm pour un tube étiré, 0,05 mm pour un tube d'acier neuf. La formule de Colebrook se résout par essais successifs ; à la main, on lit $\lambda$ sur le **diagramme de Moody**.

**Ce que cela représente.**

- **Données.** L'eau de l'exemple précédent, $Re = 10\,000$, parcourt 10 m de tube lisse de Ø 20 mm à 0,5 m/s.
- **Méthode.** On lit $\lambda$ sur la courbe « lisse » du diagramme de Moody, puis on applique Darcy-Weisbach.
- **Résultat.** $\lambda = 0{,}0309$ ; $\Delta h_r = 0{,}0309 \times (10 / 0{,}02) \times 0{,}5^2 / 19{,}62 \approx 0{,}197$ m, soit 1,93 kPa.
- **Interprétation.** La perte croît comme la longueur, et presque comme le carré de la vitesse en turbulent : doubler le débit multiplie la perte par 4 environ.

![Diagramme de Moody : coefficient de perte de charge λ en fonction du nombre de Reynolds, en échelles logarithmiques ; en laminaire, λ = 64 / Re ; en turbulent, λ dépend de Re et de la rugosité relative ε / D : pour un tube lisse, 0,0309 à Re = 10⁴ et 0,0116 à 10⁶ ; pour ε / D = 0,001, 0,0233 à Re = 63 200 ; pour ε / D = 0,01, λ tend vers 0,038](img/rel-moody.svg)

## Les pertes de charge singulières

Chaque accident de la conduite fait perdre une fraction de la hauteur de vitesse :

$$\Delta h_s = K \, \frac{v^2}{2 \, g}$$

Le coefficient $K$, sans unité, vient des tables des fabricants : 0,5 pour une entrée à arête vive, 0,9 pour un coude à 90°, 2 pour une vanne ouverte, 1 pour une sortie dans un réservoir, où toute l'énergie cinétique est perdue.

**Ce que cela représente.**

- **Données.** Un coude à 90°, $K = 0{,}9$, sur une conduite où l'eau circule à 2 m/s.
- **Méthode.** On calcule la hauteur de vitesse, puis on la multiplie par $K$.
- **Résultat.** $\Delta h_s = 0{,}9 \times 2^2 / 19{,}62 \approx 0{,}183$ m.
- **Interprétation.** Un coude coûte autant qu'environ 30 diamètres de tube droit : sur un circuit court et tortueux, les pertes singulières dominent.

![Pertes de charge singulières : chacune vaut K v² / (2 g), avec un coefficient K tiré des tables ; entrée de conduite à arête vive K = 0,5 ; coude à 90° K = 0,9 ; vanne ouverte K = 2 ; sortie dans un réservoir K = 1, car toute l'énergie cinétique est perdue](img/rel-singulieres.svg)

## Bernoulli généralisé

Entre deux points 1 et 2, avec une pompe de hauteur manométrique $H_m$ entre les deux, le bilan de charge devient :

$$H_1 + H_m = H_2 + \Delta h_r + \Delta h_s \qquad P_h = \rho \, g \, Q \, H_m$$

La **ligne de charge** descend en pente douce le long des tronçons droits et chute d'un coup à chaque singularité ; la **ligne piézométrique**, $z + p / (\rho g)$, la suit à $v^2 / (2 g)$ en dessous.

![Ligne de charge d'un fluide réel dans une conduite horizontale de diamètre constant : la charge baisse régulièrement le long des tronçons droits, ce sont les pertes de charge régulières, proportionnelles à la longueur ; elle chute d'un coup à chaque coude, vanne ou rétrécissement, ce sont les pertes singulières ; la ligne piézométrique reste parallèle, à v² / (2 g) en dessous](img/rel-ligne.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\nu$ | viscosité cinématique, en m²/s | $1{,}0 \times 10^{-6}$ pour l'eau à 20 °C |
| $Re$ | nombre de Reynolds, sans unité | 10 000 dans un tube de Ø 20 à 0,5 m/s |
| $\lambda$ | coefficient de perte de charge régulière | 0,0309 en tube lisse à $Re = 10^4$ |
| $\varepsilon$ | rugosité de la paroi, en m | 0,05 mm pour un tube d'acier neuf |
| $K$ | coefficient de perte singulière | 0,9 pour un coude à 90° |
| $\Delta h$ | perte de charge, en m de fluide | 0,197 m sur 10 m de tube |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Bernoulli<br/>fluide parfait (BUT)"] --> R["Fluides réels<br/>pertes de charge (BUT)"]
    P["Puissance<br/>hydraulique (BUT)"] --> R
    L["Logarithme<br/>décimal (Tle)"] --> R
    R --> Q["Quantité de mouvement<br/>pompes et réseau"]
    click B href "bernoulli-fluide-parfait.md"
    click P href "../fil-7-fluides/puissance-hydraulique-verins.md"
    click L href "../../mathematiques/fil-1-linearite/exponentielle-logarithme.md"
```

Le cours de [Bernoulli](bernoulli-fluide-parfait.md) gardait la charge constante ; ce cours retire, tronçon par tronçon, ce que les frottements consomment. Le diagramme de Moody se lit en échelles logarithmiques : chaque graduation multiplie la valeur par 10 (cours de [logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md)). En hydraulique de puissance, la perte de charge se lit directement en bar : c'est la chute de pression entre la pompe et le vérin du cours de [puissance hydraulique](../fil-7-fluides/puissance-hydraulique-verins.md).

Le cours suivant du fil 8 complète le bilan : les efforts que le fluide exerce sur un coude ou une paroi frappée par un jet, et le point de fonctionnement d'une pompe sur son réseau.

# Exemple travaillé

**La conduite d'huile qui démarre à froid.** Une conduite hydraulique de Ø 16 mm et de 5 m de long transporte de l'huile ISO VG 46, de masse volumique 870 kg/m³, à 4 m/s. À 40 °C, sa viscosité vaut $46 \times 10^{-6}$ m²/s ; le matin, à 10 °C, elle monte à $400 \times 10^{-6}$ m²/s. On compare la perte de pression dans les deux cas.

**Étape 1, le régime.**

$$Re_{40} = \frac{4 \times 0{,}016}{46 \times 10^{-6}} \approx 1\,391 \qquad Re_{10} = \frac{4 \times 0{,}016}{400 \times 10^{-6}} = 160$$

Les deux écoulements sont laminaires.

**Étape 2, le coefficient de perte de charge.** En laminaire, $\lambda = 64 / Re$ : $\lambda_{40} = 0{,}046$ et $\lambda_{10} = 0{,}40$.

**Étape 3, la perte de pression.**

$$\Delta p = \lambda \, \frac{L}{D} \, \frac{\rho \, v^2}{2} \qquad \Delta p_{40} = 0{,}046 \times 312{,}5 \times 6\,960 \approx 1{,}00 \times 10^5 \text{ Pa}$$

Soit 1,00 bar à 40 °C, et $\Delta p_{10} = 0{,}40 \times 312{,}5 \times 6\,960 = 8{,}7 \times 10^5$ Pa, soit 8,7 bar à 10 °C.

**Étape 4, la lecture.** En laminaire, $\lambda v^2 = 64 \nu v / D$ : la perte est proportionnelle à la viscosité. L'huile froide, 8,7 fois plus visqueuse, perd 8,7 fois plus de pression.

![Perte de charge dans la conduite d'huile ISO VG 46 de Ø 16 mm et 5 m de long, à 4 m/s : à 40 °C, ν = 46 mm²/s, Re = 1 391, régime laminaire, λ = 0,046 et Δp = 1,00 bar ; à 10 °C, l'huile froide a ν = 400 mm²/s, Re = 160, λ = 0,40 et Δp = 8,7 bar, presque 9 fois plus](img/rel-graphe-ex.svg)

**Sur le graphe.**

- **Les deux barres.** La même conduite perd 1 bar à chaud et 8,7 bar à froid.
- **Le cadre.** Les deux écoulements restent laminaires : $\lambda = 64 / Re$ s'applique dans les deux cas.
- **Interprétation.** C'est pourquoi on laisse chauffer une centrale hydraulique avant de lui demander toute sa puissance : à froid, une partie de la pression se perd en chaleur dans les tuyaux.

# Pièges classiques

> **Piège classique** : prendre la viscosité dynamique $\mu$, en Pa·s, à la place de la viscosité cinématique $\nu$, en m²/s. On passe de l'une à l'autre par $\nu = \mu / \rho$ ; pour l'huile VG 46, $\mu \approx 0{,}040$ Pa·s et $\nu = 46 \times 10^{-6}$ m²/s. Un catalogue donne souvent $\nu$ en mm²/s, l'ancien centistokes : $46$ mm²/s $= 46 \times 10^{-6}$ m²/s.

> **Piège n°2** : appliquer $\lambda = 64 / Re$ en régime turbulent. Pour l'eau à $Re = 63\,200$, cette formule donne $\lambda = 0{,}001$, alors que le diagramme de Moody donne 0,0233 : la perte de charge serait sous-estimée 23 fois.

> **Piège n°3** : oublier les pertes singulières sur un circuit court. Sur les 6 m de la conduite d'arrosage, 5 accessoires coûtent 1,75 m, presque autant que les 1,92 m de tube droit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quel régime dans les circuits de l'atelier ?

Calculer le nombre de Reynolds et donner le régime de chaque écoulement :

1. huile hydraulique à 40 °C, $\nu = 46 \times 10^{-6}$ m²/s, dans un tube de Ø 10 mm à 6 m/s ;
2. la même huile dans un tube de Ø 16 mm à 4 m/s ;
3. air d'aspiration des copeaux, $\nu = 15 \times 10^{-6}$ m²/s, dans une gaine de Ø 100 mm à 5 m/s ;
4. huile soluble de l'arrosage, assimilée à de l'eau, $\nu = 1{,}0 \times 10^{-6}$ m²/s, dans un tube de Ø 25 mm à 2,46 m/s.

**Solution**

1. $Re = 6 \times 0{,}010 / 46 \times 10^{-6} \approx 1\,304$ : laminaire.

2. $Re = 4 \times 0{,}016 / 46 \times 10^{-6} \approx 1\,391$ : laminaire.

3. $Re = 5 \times 0{,}1 / 15 \times 10^{-6} \approx 33\,300$ : turbulent.

4. $Re = 2{,}46 \times 0{,}025 / 10^{-6} \approx 61\,400$ : turbulent.

::: demonstration

**Données.** Pour chaque écoulement, la vitesse moyenne $v$, le diamètre intérieur $D$ et la viscosité cinématique $\nu$.

:::: calcul Nombre de Reynolds
- [3] Le nombre de Reynolds compare l'inertie à la viscosité ; on le compare ensuite aux seuils 2 000 et 4 000 :

  $$Re = \frac{v \, D}{\nu}$$

- [4] $6 \times 0{,}010 / (46 \times 10^{-6}) \approx 1\,304$ ; $4 \times 0{,}016 / (46 \times 10^{-6}) \approx 1\,391$ ; $5 \times 0{,}1 / (15 \times 10^{-6}) \approx 33\,333$ ; $2{,}4576 \times 0{,}025 / 10^{-6} \approx 61\,440$.
- [1] Les deux écoulements d'huile sont laminaires ; l'air et l'huile soluble sont turbulents.

::::

**Conclusion.** Les deux écoulements d'huile hydraulique sont laminaires, $Re$ = 1 304 et 1 391 ; l'air, 33 300, et l'arrosage, 61 400, sont turbulents.

:::

```python run
ecoulements = [                                   # nom, v (m/s), D (m), nu (m²/s)
    ("huile Ø 10", 6.0, 0.010, 46e-6),
    ("huile Ø 16", 4.0, 0.016, 46e-6),
    ("air Ø 100", 5.0, 0.100, 15e-6),
    ("eau Ø 25", 2.4576, 0.025, 1.0e-6),
]
LAMINAIRE, TURBULENT = 2000, 4000

for nom, vitesse, diametre, nu in ecoulements:
    reynolds = vitesse * diametre / nu
    regime = "laminaire" if reynolds < LAMINAIRE else "turbulent" if reynolds > TURBULENT else "transition"
    print(f"{nom} : Re = {reynolds:.0f}, {regime}")
```

![Nombres de Reynolds de quatre écoulements de l'atelier, sur une échelle logarithmique : huile hydraulique dans un tube de Ø 10 mm à 6 m/s, Re = 1 304, et dans un tube de Ø 16 mm à 4 m/s, Re = 1 391 : laminaires ; air dans une gaine de Ø 100 mm à 5 m/s, Re = 33 300, et eau d'arrosage dans un tube de Ø 25 mm à 2,46 m/s, Re = 61 400 : turbulents](img/rel-graphe-ex1.svg)

**Sur le graphe.**

- **La bande verte.** Les deux circuits d'huile restent sous 2 000 : leur écoulement est laminaire.
- **La bande rouge.** L'air et l'eau dépassent largement 4 000.
- **Interprétation.** À vitesse comparable, c'est la viscosité qui décide : l'huile, 46 fois plus visqueuse que l'eau, reste laminaire.

## Exercice 2 — Les pertes de la conduite de refroidissement

La conduite d'eau de refroidissement de l'exercice du Venturi, en acier neuf, $\varepsilon = 0{,}05$ mm, de Ø 50 mm, mesure 30 m. Elle débite 149 L/min. Elle comporte une entrée à arête vive, $K = 0{,}5$, 3 coudes à 90°, $K = 0{,}9$ chacun, et une vanne ouverte, $K = 2$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

1. Calculer la vitesse moyenne et le nombre de Reynolds.
2. Lire $\lambda$ sur le diagramme de Moody, puis calculer les pertes régulières.
3. Calculer les pertes singulières, la perte totale en kPa et la puissance perdue.

**Solution**

1. $v = 2{,}483 \times 10^{-3} / 1{,}963 \times 10^{-3} \approx 1{,}26$ m/s ; $Re = 1{,}265 \times 0{,}05 / 10^{-6} \approx 63\,200$ : turbulent.

2. $\varepsilon / D = 0{,}05 / 50 = 0{,}001$ ; le diagramme donne $\lambda = 0{,}0233$ ; $\Delta h_r = 0{,}0233 \times 600 \times 0{,}0815 \approx 1{,}14$ m.

3. $K = 0{,}5 + 3 \times 0{,}9 + 2 = 5{,}2$ ; $\Delta h_s = 5{,}2 \times 0{,}0815 \approx 0{,}42$ m ; $\Delta h = 1{,}56$ m, soit $\Delta p = 9\,810 \times 1{,}56 \approx 15{,}3$ kPa ; $P = \Delta p \times Q \approx 38$ W.

::: demonstration

**Données.** $Q = 149$ L/min ; $D = 0{,}05$ m ; $L = 30$ m ; $\varepsilon = 0{,}05$ mm ; $K = 0{,}5 + 3 \times 0{,}9 + 2$ ; $\nu = 1{,}0 \times 10^{-6}$ m²/s.

:::: calcul Vitesse et régime
- [3] La vitesse moyenne est le débit divisé par la section ; le nombre de Reynolds en découle :

  $$v = \frac{4 \, Q}{\pi \, D^2} \qquad Re = \frac{v \, D}{\nu}$$

- [4] $Q = 149 / 60\,000 \approx 2{,}483 \times 10^{-3}$ m³/s ; $v = 2{,}483 \times 10^{-3} / 1{,}963 \times 10^{-3} \approx 1{,}265$ m/s ; $Re = 1{,}265 \times 0{,}05 / 10^{-6} \approx 63\,200$.
- [1] L'écoulement est turbulent.

::::

:::: calcul Pertes régulières
- [3] En turbulent, $\lambda$ se lit sur le diagramme de Moody avec $Re$ et $\varepsilon / D$ ; Darcy-Weisbach donne la perte :

  $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g}$$

- [4] $\varepsilon / D = 0{,}001$, $\lambda = 0{,}0233$ ; $v^2 / (2 g) = 1{,}265^2 / 19{,}62 \approx 0{,}0815$ m ; $\Delta h_r = 0{,}0233 \times 600 \times 0{,}0815 \approx 1{,}14$ m.
- [1] Les 30 m de tube droit coûtent 1,14 m de charge.

::::

:::: calcul Pertes singulières et puissance perdue
- [3] Les coefficients des accessoires s'additionnent ; la perte totale, convertie en pression, multipliée par le débit, donne la puissance perdue :

  $$\Delta h_s = \left(\sum K\right) \frac{v^2}{2 \, g} \qquad \Delta p = \rho \, g \left(\Delta h_r + \Delta h_s\right) \qquad P = \Delta p \, Q$$

- [4] $\sum K = 5{,}2$ ; $\Delta h_s = 5{,}2 \times 0{,}0815 \approx 0{,}42$ m ; $\Delta p = 9\,810 \times 1{,}56 \approx 15\,300$ Pa ; $P = 15\,300 \times 2{,}483 \times 10^{-3} \approx 38$ W.
- [1] La conduite perd 15,3 kPa et 38 W.

::::

**Conclusion.** L'eau circule à 1,26 m/s en régime turbulent ; la conduite perd 1,14 m en régulier et 0,42 m en singulier, soit 1,56 m, 15,3 kPa et 38 W transformés en chaleur.

:::

```python run
from math import pi, sqrt, log10

rho, g, nu = 1000, 9.81, 1.0e-6                   # kg/m³, N/kg, m²/s
debit, diametre, longueur, rugosite = 149 / 60000, 0.05, 30, 0.05e-3   # m³/s, m, m, m
somme_k = 0.5 + 3 * 0.9 + 2.0                     # entrée, 3 coudes, vanne

vitesse = debit / (pi * diametre**2 / 4)
reynolds = vitesse * diametre / nu
lam = 0.02                                        # Colebrook par essais successifs
for _ in range(30):
    lam = (-2 * log10(rugosite / diametre / 3.7 + 2.51 / (reynolds * sqrt(lam)))) ** -2
hauteur_v = vitesse**2 / (2 * g)
pertes_r = lam * longueur / diametre * hauteur_v
pertes_s = somme_k * hauteur_v
delta_p = rho * g * (pertes_r + pertes_s)
print(f"v = {vitesse:.2f} m/s, Re = {reynolds:.0f}, lambda = {lam:.4f}")
print(f"régulières = {pertes_r:.2f} m, singulières = {pertes_s:.2f} m")
print(f"delta p = {delta_p / 1000:.1f} kPa, puissance perdue = {delta_p * debit:.0f} W")
```

![Ligne de charge de la conduite d'eau de refroidissement, acier, Ø 50 mm, 30 m, débit 149 L/min : v = 1,26 m/s, Re = 63 200, λ = 0,0233 ; pertes régulières 1,14 m ; pertes singulières, avec K = 5,2 pour l'entrée, 3 coudes et une vanne, 0,42 m ; perte totale 1,56 m, soit 15,3 kPa et 38 W](img/rel-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** Les pertes régulières montent avec la distance : 1,14 m au bout des 30 m.
- **Les marches rouges.** Chaque accessoire ajoute une marche ; la plus haute est celle de la vanne, $K = 2$.
- **Interprétation.** Sur ce long circuit, les pertes régulières dominent : 73 % du total.

## Exercice 3 — L'arrosage centralisé, en fluide réel (exercice pivot : revoir le moteur de la pompe)

On reprend l'arrosage centralisé du cours de [Bernoulli](bernoulli-fluide-parfait.md) : 8 buses de Ø 4 mm, jets à 12 m/s, rampe à 2,5 m au-dessus de la surface du bac, pompe de rendement 0,55. En fluide parfait, on avait trouvé $H_m = 9{,}84$ m, 212 W, et choisi le moteur de 0,25 kW. La conduite réelle, en acier, $\varepsilon = 0{,}05$ mm, de Ø 25 mm, mesure 6 m. Elle comporte une crépine d'aspiration, $K = 0{,}5$, 3 coudes, $K = 0{,}9$ chacun, une vanne, $K = 2$, et l'entrée dans la rampe, $K = 0{,}5$. On prend $\nu = 1{,}0 \times 10^{-6}$ m²/s.

![Le circuit d'arrosage réel : conduite de Ø 25 mm en acier, ε = 0,05 mm, longue de 6 m ; une crépine d'aspiration (K = 0,5), trois coudes (K = 0,9 chacun), une vanne (K = 2) et l'entrée dans la rampe (K = 0,5), soit K = 5,7 ; débit 72,4 L/min, 8 jets à 12 m/s, rampe à 2,5 m ; pompe de rendement 0,55 ; moteurs 0,25 kW et 0,37 kW](img/rel-montage.svg)

1. Calculer la vitesse dans la conduite et le nombre de Reynolds.
2. Calculer $\lambda$, puis les pertes régulières et singulières.
3. Calculer la nouvelle hauteur manométrique.
4. Calculer la puissance absorbée et choisir le moteur entre 0,25 kW et 0,37 kW.

**Solution**

1. $Q = 1{,}206 \times 10^{-3}$ m³/s ; $v = 1{,}206 \times 10^{-3} / 4{,}909 \times 10^{-4} \approx 2{,}46$ m/s ; $Re \approx 61\,400$ : turbulent.

2. $\varepsilon / D = 0{,}002$ ; $\lambda \approx 0{,}0260$ ; $v^2 / (2 g) \approx 0{,}308$ m ; $\Delta h_r = 0{,}0260 \times 240 \times 0{,}308 \approx 1{,}92$ m ; $\Delta h_s = 5{,}7 \times 0{,}308 \approx 1{,}75$ m.

3. $H_m = 2{,}5 + 7{,}34 + 1{,}92 + 1{,}75 \approx 13{,}52$ m, avec les valeurs non arrondies.

4. $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 13{,}52 \approx 160$ W ; $P_{\text{absorbée}} = 160 / 0{,}55 \approx 291$ W : le moteur de 0,25 kW ne suffit plus, on prend 0,37 kW.

::: demonstration

**Données.** $Q = 1{,}206 \times 10^{-3}$ m³/s ; $D = 0{,}025$ m ; $L = 6$ m ; $\varepsilon = 0{,}05$ mm ; $\sum K = 0{,}5 + 3 \times 0{,}9 + 2 + 0{,}5 = 5{,}7$ ; $z = 2{,}5$ m ; $v_{\text{jet}} = 12$ m/s ; $\eta = 0{,}55$.

:::: calcul Vitesse et régime
- [3] Même débit qu'en fluide parfait ; la vitesse moyenne et le nombre de Reynolds dans la conduite valent :

  $$v = \frac{4 \, Q}{\pi \, D^2} \qquad Re = \frac{v \, D}{\nu}$$

- [4] $v = 1{,}206 \times 10^{-3} / 4{,}909 \times 10^{-4} \approx 2{,}458$ m/s ; $Re = 2{,}4576 \times 0{,}025 / 10^{-6} \approx 61\,400$.
- [1] L'écoulement est turbulent.

::::

:::: calcul Pertes de charge
- [3] On résout Colebrook pour $\varepsilon / D = 0{,}002$, puis on applique Darcy-Weisbach et la somme des pertes singulières :

  $$\Delta h_r = \lambda \, \frac{L}{D} \, \frac{v^2}{2 \, g} \qquad \Delta h_s = \left(\sum K\right) \frac{v^2}{2 \, g}$$

- [4] $\lambda \approx 0{,}0260$ ; $v^2 / (2 g) = 2{,}458^2 / 19{,}62 \approx 0{,}308$ m ; $\Delta h_r = 0{,}0260 \times (6 / 0{,}025) \times 0{,}308 \approx 1{,}92$ m ; $\Delta h_s = 5{,}7 \times 0{,}308 \approx 1{,}75$ m.
- [1] Les frottements coûtent 3,68 m de charge.

::::

:::: calcul Hauteur manométrique et moteur
- [3] Bernoulli généralisé entre la surface du bac, $H_1 = 0$, et un jet ; puis la puissance absorbée :

  $$H_m = z + \frac{v_{\text{jet}}^2}{2 \, g} + \Delta h_r + \Delta h_s \qquad P_{\text{absorbée}} = \frac{\rho \, g \, Q \, H_m}{\eta}$$

- [4] $H_m = 2{,}5 + 7{,}339 + 1{,}922 + 1{,}755 \approx 13{,}52$ m ; $P_h = 9\,810 \times 1{,}206 \times 10^{-3} \times 13{,}52 \approx 160$ W ; $P_{\text{absorbée}} = 160 / 0{,}55 \approx 291$ W.
- [2] En fluide parfait, $H_m = 9{,}84$ m et $P_{\text{absorbée}} = 212$ W : les pertes ajoutent 37 % de puissance.
- [1] Le moteur doit fournir 291 W : on choisit 0,37 kW.

::::

**Conclusion.** Les pertes de charge portent la hauteur manométrique de 9,84 m à 13,52 m ; la pompe absorbe 291 W, plus que les 0,25 kW choisis en fluide parfait : on installe le moteur de 0,37 kW.

:::

```python run
from math import pi, sqrt, log10

rho, g, nu = 1000, 9.81, 1.0e-6                   # kg/m³, N/kg, m²/s
buses, d_buse, v_jet, z_rampe = 8, 0.004, 12, 2.5  # nombre, m, m/s, m
diametre, longueur, rugosite, eta = 0.025, 6, 0.05e-3, 0.55
somme_k = 0.5 + 3 * 0.9 + 2.0 + 0.5               # crépine, 3 coudes, vanne, entrée rampe
MOTEURS = [250, 370]                              # W

debit = buses * pi * d_buse**2 / 4 * v_jet
vitesse = debit / (pi * diametre**2 / 4)
reynolds = vitesse * diametre / nu
lam = 0.02                                        # Colebrook par essais successifs
for _ in range(30):
    lam = (-2 * log10(rugosite / diametre / 3.7 + 2.51 / (reynolds * sqrt(lam)))) ** -2
hauteur_v = vitesse**2 / (2 * g)
pertes_r = lam * longueur / diametre * hauteur_v
pertes_s = somme_k * hauteur_v
h_m = z_rampe + v_jet**2 / (2 * g) + pertes_r + pertes_s
p_abs = rho * g * debit * h_m / eta
print(f"v = {vitesse:.2f} m/s, Re = {reynolds:.0f}, lambda = {lam:.4f}")
print(f"régulières = {pertes_r:.2f} m, singulières = {pertes_s:.2f} m, Hm = {h_m:.2f} m")
print(f"P absorbée = {p_abs:.0f} W, moteur = {min(m for m in MOTEURS if m >= p_abs)} W")
```

![Hauteur manométrique de la pompe d'arrosage, en fluide parfait puis en fluide réel : altitude 2,5 m et vitesse des jets 7,34 m dans les deux cas ; le fluide réel ajoute 1,92 m de pertes régulières et 1,75 m de pertes singulières ; H_m passe de 9,84 m à 13,52 m ; la puissance absorbée passe de 212 W à 291 W : le moteur de 0,25 kW ne suffit plus, il faut 0,37 kW](img/rel-graphe-ex3.svg)

**Sur le graphe.**

- **La barre de gauche.** En fluide parfait, la pompe fournit l'altitude et la vitesse des jets : 9,84 m.
- **La barre de droite.** Le fluide réel ajoute 1,92 m de pertes régulières et 1,75 m de pertes singulières : 13,52 m.
- **Interprétation.** Les pertes ajoutent 37 % au besoin : un calcul en fluide parfait aurait fait choisir un moteur trop petit.

# Ce qu'il faut retenir

- Le nombre de Reynolds donne le régime d'écoulement.
  - $\boldsymbol{Re = \dfrac{v \, D}{\nu}}$
- Le long d'un tronçon droit, la charge baisse.
  - $\boldsymbol{\Delta h_r = \lambda \, \dfrac{L}{D} \, \dfrac{v^2}{2 \, g}}$
- En laminaire, λ se calcule ; en turbulent, il se lit sur le diagramme de Moody.
  - $\boldsymbol{\lambda = \dfrac{64}{Re}}$
- Chaque accessoire coûte une fraction de la hauteur de vitesse.
  - $\boldsymbol{\Delta h_s = K \, \dfrac{v^2}{2 \, g}}$
- La pompe fournit la hauteur, la vitesse et toutes les pertes.
  - $\boldsymbol{H_1 + H_m = H_2 + \Delta h_r + \Delta h_s}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Connaître le régime | $Re = v D / \nu$, seuils 2 000 et 4 000 | Exercice 1 |
| Perte le long d'un tube | Darcy-Weisbach, $\lambda$ par $64 / Re$ ou Moody | Exercice 2 |
| Perte d'un accessoire | $\Delta h_s = K v^2 / (2 g)$ | Les formules |
| Effet de la température | en laminaire, $\Delta p$ proportionnelle à $\nu$ | Exemple travaillé |
| Choisir une pompe réelle | $H_m$ avec pertes, puis $P = \rho g Q H_m / \eta$ | Exercice 3 |

# Ressources et liens

- [Vidéos : nombre de Reynolds, laminaire et turbulent (YouTube)](https://www.youtube.com/results?search_query=nombre+de+Reynolds+%C3%A9coulement+laminaire+turbulent)
- [Vidéos : pertes de charge régulières et singulières (YouTube)](https://www.youtube.com/results?search_query=pertes+de+charge+r%C3%A9guli%C3%A8res+singuli%C3%A8res+Darcy)
- [Vidéos : lire le diagramme de Moody (YouTube)](https://www.youtube.com/results?search_query=diagramme+de+Moody+lecture+coefficient+perte+de+charge)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
