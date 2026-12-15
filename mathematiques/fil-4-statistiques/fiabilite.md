---
id: Timmy-MAT-STA-FIAB-001
titre: Fiabilité : R(t), MTBF et la courbe en baignoire
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, fiabilité, MTBF, taux de défaillance, Weibull, maintenance]
ordre: 7
resume: La probabilité de survie d'un équipement dans le temps : R(t) = exp(−λt) en vie utile, MTBF, taux de défaillance, loi de Weibull et maintenance préventive ; la logique statistique du fil 4 appliquée au temps.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [MSP et capabilité](msp-capabilite.md), [estimation et tests (F115)](estimation-tests-hypothese.md), [calcul intégral (F211)](../fil-1-linearite/calcul-integral.md) · **Sert à** : maintenance préventive, sûreté de fonctionnement, dimensionnement de parcs machines (BUT)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Exploiter », niveau 2 : « Utiliser les outils permettant d'évaluer les performances » ; repère : fiches F115 « Mathématiques : probabilités / statistiques » (lois binomiale et normale ; la loi exponentielle n'y figure pas) et F334 « Qualité - Maintenance » (module Management : « comprendre les conséquences des défaillances ») du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## De la cote au temps

<!-- zone-niveau cote-au-temps : Terminale → BAC+2 -->
::: niveau Terminale
Dans un atelier, on juge une machine de deux façons : par ses pièces (leur cote est-elle dans la tolérance ?) ou par sa durée de vie (marche-t-elle encore après $t$ heures ?). La **fiabilité** répond à la seconde question.

On met en service 100 machines identiques. On note $R(t)$ la proportion de celles qui marchent encore au bout de $t$ heures : c'est aussi la probabilité qu'une machine prise au hasard marche encore.

À la mise en service, toutes marchent : $R(0) = 1$. Ensuite, $R$ est une fonction décroissante qui tend vers 0. Par exemple, si $R(10\,000) \approx 0{,}37$, il reste environ 37 machines sur 100 en marche après 10 000 h.
:::

::: niveau BAC+1
Deux façons de juger une machine :

- **Conformité.** Elle juge **une cote** : quelle proportion de pièces est dans la tolérance (avec la [loi normale](loi-normale-echantillonnage.md)) ?
- **Fiabilité.** Elle juge **le temps** : quelle proportion d'équipements fonctionne encore après $t$ heures ?

On appelle $T$ la durée de vie, en heures, d'un équipement pris au hasard : c'est une variable aléatoire continue. La **fiabilité** est la fonction $R(t) = P(T > t)$, la probabilité de survie.

Elle vaut $R(0) = 1$, décroît et tend vers 0. Exemple : si $R(10\,000) \approx 0{,}37$, environ 37 machines sur 100 marchent encore après 10 000 h.
:::

::: niveau BAC+2
Deux façons de juger une machine :

- **Capabilité.** Elle juge **une cote** : quelle proportion de pièces est dans la tolérance ?
- **Fiabilité.** Elle juge **le temps** : quelle proportion d'équipements fonctionne encore après $t$ heures ?

La réponse est une fonction $R(t)$, la **fiabilité** ou probabilité de survie. Elle part de $R(0) = 1$ (tout fonctionne à la mise en service) et descend vers 0.
:::

::: facile
La **fiabilité** regarde le temps.
Combien de machines marchent encore après un certain temps ?
Au début, toutes les machines marchent.
Ensuite, ce nombre baisse.
:::

## Le taux de défaillance et la courbe en baignoire

<!-- zone-niveau courbe-baignoire : Terminale → BAC+2 -->
::: niveau Terminale
Le **taux de défaillance** $\lambda(t)$ est la proportion, parmi les machines encore en marche à l'instant $t$, de celles qui tombent en panne pendant l'heure qui suit. Par exemple, $\lambda = 0{,}0001$ par heure : sur 10 000 machines en marche, environ une tombe en panne dans l'heure.

Au cours de la vie d'un parc de machines, la fonction $\lambda$ dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : $\lambda$ est décroissante.
- **Vie utile.** Les pannes arrivent au hasard : $\lambda$ est constante.
- **Usure.** Roulements, courroies, joints se fatiguent : $\lambda$ est croissante.
:::

::: niveau BAC+1
Le **taux de défaillance** $\lambda(t)$ mesure le risque de panne d'un équipement encore en marche : pour une petite durée $\Delta t$, $\lambda(t)\,\Delta t$ est à peu près la probabilité de tomber en panne entre $t$ et $t + \Delta t$, **sachant** qu'il fonctionne à l'instant $t$.

Exemple : avec $\lambda = 0{,}0001$ par heure, une machine en marche a une probabilité d'environ 0,0001 de tomber en panne dans l'heure qui suit. Au cours de la vie d'un parc, $\lambda(t)$ dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : le taux baisse.
- **Vie utile.** Les pannes arrivent au hasard, à rythme constant.
- **Usure.** Roulements, courroies, joints se fatiguent : le taux monte.
:::

::: niveau BAC+2
Le **taux de défaillance** $\lambda(t)$ dit à quel rythme tombent en panne les équipements encore en marche. Au cours de la vie d'un parc de machines, il dessine une **courbe en baignoire** :

- **Jeunesse.** Les défauts de fabrication et de montage se révèlent vite : le taux baisse.
- **Vie utile.** Les pannes arrivent au hasard, à rythme constant.
- **Usure.** Roulements, courroies, joints se fatiguent : le taux monte.
:::

::: facile
Le **taux de défaillance** donne le rythme des pannes.
Au début, les pannes baissent.
Ensuite, les pannes arrivent au hasard.
À la fin, les pièces s'usent et les pannes augmentent.
La courbe a la forme d'une **baignoire**.
:::

## Sans mémoire en vie utile

<!-- zone-niveau sans-memoire : Terminale → BAC+2 -->
::: niveau Terminale
Quand le taux $\lambda$ est constant, la proportion de machines en marche baisse comme une population de noyaux radioactifs : $R' = -\lambda R$ et $R(0) = 1$. Cette équation différentielle donne $R(t) = e^{-\lambda t}$. Le modèle s'appelle la **loi exponentielle** : on la voit en Terminale dans l'option mathématiques complémentaires, pas en spécialité.

Exemple avec $\lambda = 0{,}0001$ : une machine neuve tient 1 000 h avec la probabilité $R(1\,000) = e^{-0{,}1} \approx 0{,}90$. Une machine qui a déjà tourné 1 000 h tient 1 000 h de plus avec la probabilité conditionnelle $R(2\,000)/R(1\,000) = e^{-0{,}2}/e^{-0{,}1} = e^{-0{,}1} \approx 0{,}90$ (on divise par $R(1\,000)$ car tenir 2 000 h, c'est forcément avoir déjà tenu 1 000 h).

C'est la même valeur : la loi est **sans mémoire**, une machine ancienne n'est pas plus fragile qu'une neuve, et la remplacer ne sert à rien. En usure, c'est faux : une pièce neuve est bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

::: niveau BAC+1
Quand le taux est constant, la durée de vie $T$ suit la **loi exponentielle** de paramètre $\lambda$ : $P(T > t) = e^{-\lambda t}$. Elle est **sans mémoire** : $P_{T > s}(T > s + t) = P(T > t)$ pour tous $s \geqslant 0$ et $t \geqslant 0$.

Exemple avec $\lambda = 0{,}0001$ : un composant qui a déjà tourné 1 000 h tient 1 000 h de plus avec la probabilité $e^{-0{,}2}/e^{-0{,}1} = e^{-0{,}1} \approx 0{,}90$, comme un neuf. Il n'est ni plus ni moins fragile, et le remplacer ne sert à rien.

Ce n'est plus vrai en période d'usure : une pièce neuve est alors bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

::: niveau BAC+2
Quand le taux est constant, la loi des durées de vie est la **loi exponentielle**. Elle est **sans mémoire** : un composant qui a déjà tourné 1 000 h n'est ni plus ni moins fragile qu'un neuf, et le remplacer ne sert à rien.

Ce n'est plus vrai en période d'usure : une pièce neuve est alors bien plus sûre qu'une pièce usée, et la maintenance préventive prend tout son sens.
:::

```mermaid
flowchart TB
    J["Jeunesse :<br/>λ décroît"] --> U["Vie utile :<br/>λ constant"]
    U --> V["Usure :<br/>λ croît"]
    U --> E["Loi exponentielle<br/>R = e^(−λt)"]
    V --> W["Loi de Weibull,<br/>β > 1"]
    W --> P["Maintenance<br/>préventive"]
```

> **À retenir** : en vie utile, les pannes arrivent **au hasard** à rythme constant $\lambda$ ; en usure, le risque grandit avec l'âge et le remplacement préventif devient rentable.

![Courbe en baignoire du taux de défaillance : jeunesse (λ décroît), vie utile (λ constant, loi exponentielle), usure (λ croît)](img/fia-baignoire.svg)

::: facile
Au milieu de la vie, les pannes arrivent au hasard.
Une pièce ancienne est aussi solide qu'une pièce neuve.
On dit que la loi est **sans mémoire**.
Quand les pièces s'usent, on les change avant la panne.
:::

# Les formules

## La fiabilité en vie utile

Pour un taux de défaillance constant $\lambda$ (en pannes par heure) :

$$R(t) = e^{-\lambda t}$$

$$F(t) = 1 - R(t) = 1 - e^{-\lambda t}$$

$R(t)$ est la probabilité de fonctionner **encore** à l'instant $t$ ; $F(t)$, la probabilité d'être **déjà** tombé en panne : ce sont deux événements contraires.

**Ce que cela représente.**

- **Données.** $\lambda = 0{,}0001$ par heure ; on lit le dessin à $t = 10\,000$ h.
- **Méthode.** La verticale de hauteur 1 se partage entre la zone verte sous la courbe (en marche, $R$) et la zone rouge au-dessus (en panne, $F$) : $R + F = 1$.
- **Résultat.** On obtient :

  $$R(10\,000) = e^{-0{,}0001 \times 10\,000} = e^{-1} \approx 0{,}37 \qquad F \approx 1 - 0{,}37 = 0{,}63$$

- **Interprétation.** Après 10 000 h, près des deux tiers des équipements sont déjà tombés en panne.

![R(t) = e^(−0,0001 t) de 0 à 30 000 h : zone verte sous la courbe (en marche), zone rouge au-dessus (en panne) ; à 10 000 h, R ≈ 0,37 et F ≈ 0,63](img/fia-R.svg)

## La MTBF, une aire

La **MTBF** (*mean time between failures*) est la durée moyenne de bon fonctionnement. C'est l'aire sous la courbe de fiabilité, une intégrale impropre (fiche F211) :

$$\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t$$

En vie utile :

$$\text{MTBF} = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{e^{-\lambda t}}{\lambda}\right]_0^{+\infty} = 0 - \left(-\frac{1}{\lambda}\right) = \frac{1}{\lambda}$$

et à cet instant, $R(\text{MTBF}) = e^{-1} \approx 0{,}37$.

**Ce que cela représente.**

- **Données.** L'aire bleue sous $R(t) = e^{-0{,}0001\,t}$ et le rectangle orange de hauteur 1 et de largeur $1/\lambda = 10\,000$ h.
- **Méthode.** Le creux au-dessus de la courbe avant 10 000 h et la queue bleue après 10 000 h ont la même aire :

  $$\frac{e^{-1}}{\lambda} \approx 3\,679 \text{ h}$$

- **Résultat.** Ils se compensent, donc l'aire bleue est celle du rectangle :

  $$\int_0^{+\infty} e^{-0{,}0001\,t}\,\mathrm{d}t = 1 \times 10\,000 = 10\,000 \text{ h}$$

- **Interprétation.** La MTBF est une **moyenne** : beaucoup d'équipements tombent avant, d'autres durent bien plus longtemps.

![Aire bleue sous R(t) = e^(−0,0001 t) de 0 à 40 000 h, et rectangle orange pointillé de hauteur 1 et de largeur 10 000 h, de même aire](img/fia-mtbf.svg)

## La loi de Weibull

Quand le taux varie avec le temps, on utilise la loi de Weibull, de paramètre d'échelle $\eta$ (en heures) et de forme $\beta$ :

$$R(t) = e^{-(t/\eta)^{\beta}} \qquad \lambda(t) = \frac{\beta}{\eta}\left(\frac{t}{\eta}\right)^{\beta - 1}$$

Si $\beta < 1$, le taux décroît (jeunesse) ; si $\beta = 1$, il est constant et l'on retrouve la loi exponentielle avec $\lambda = 1/\eta$ ; si $\beta > 1$, il croît (usure).

**Ce que cela représente.**

- **Données.** Trois lois de Weibull de même échelle $\eta = 5\,000$ h et de formes $\beta = 0{,}5$ (orange), $1$ (vert), $3$ (rouge).
- **Méthode.** On remplace $t$ par $\eta$ : $R(\eta) = e^{-(\eta/\eta)^{\beta}} = e^{-1} \approx 0{,}37$ quel que soit $\beta$.
- **Résultat.** Les trois courbes passent par le point $(5\,000 \,;\, e^{-1})$, avec $e^{-1} \approx 0{,}37$ ; à droite, le taux vert est constant, $\lambda = 1/\eta = 0{,}0002$.
- **Interprétation.** Avec $\beta = 3$, presque rien ne casse avant 2 000 h, puis tout casse vite : le taux monte. Avec $\beta = 0{,}5$, beaucoup cassent tout de suite et les survivants durent : le taux descend.

![1. R(t) pour β = 0,5, 1 et 3, η = 5 000 h, toutes égales à e⁻¹ ≈ 0,37 en t = 5 000. 2. Taux λ(t) : décroissant pour β = 0,5, constant 0,0002 pour β = 1, croissant pour β = 3](img/fia-weibull.svg)

## Un système en série

Un système **en série** tombe en panne dès qu'un seul de ses composants tombe. Il fonctionne si tous fonctionnent, donc (composants indépendants) :

$$R_{\text{sys}}(t) = R_1(t) \times R_2(t) \times \dots$$

En vie utile, les exponentielles se multiplient et les taux **s'additionnent** :

$$e^{-\lambda_1 t} \times e^{-\lambda_2 t} = e^{-(\lambda_1 + \lambda_2) t} \qquad \lambda_{\text{sys}} = \lambda_1 + \lambda_2 + \dots$$

**Ce que cela représente.**

- **Données.** Composant 1, $\lambda_1 = 0{,}0001$ (bleu), et composant 2, $\lambda_2 = 0{,}0002$ (orange), en série ; on lit à 5 000 h.
- **Méthode.** On multiplie les fiabilités, ce qui additionne les taux : $\lambda_{\text{sys}} = 0{,}0001 + 0{,}0002 = 0{,}0003$.
- **Résultat.** On obtient :

  $$R_1 \times R_2 \approx 0{,}607 \times 0{,}368 \approx 0{,}223 \approx e^{-0{,}0003 \times 5\,000}$$

- **Interprétation.** La courbe violette passe sous les deux autres : chaque composant ajouté rend la chaîne moins fiable.

![Deux blocs en série, λ₁ = 0,0001 et λ₂ = 0,0002 ; courbes R₁ (bleu), R₂ (orange) et système (violet, λ = 0,0003) ; à 5 000 h, ≈ 0,607, ≈ 0,368 et ≈ 0,223](img/fia-serie.svg)

| Symbole | Signification | Remarque |
|---|---|---|
| $R(t)$ | probabilité de fonctionner encore à $t$ | $R(0) = 1$, $R(+\infty) = 0$ |
| $F(t) = 1 - R(t)$ | probabilité d'être tombé en panne avant $t$ | événement contraire |
| $\lambda$ | taux de défaillance, par heure | constant en vie utile |
| MTBF | durée moyenne de bon fonctionnement | $\int_0^{+\infty} R(t)\,\mathrm{d}t$, soit $1/\lambda$ en vie utile |
| $\eta$, $\beta$ | échelle et forme de Weibull | $\beta$ dit le régime : jeunesse, vie utile, usure |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Loi normale :<br/>une cote"] --> E["Estimation<br/>(F115)"]
    E --> M["MSP : surveiller<br/>la production"]
    M --> F["Fiabilité :<br/>le temps"]
    I["Intégrale impropre<br/>(F211)"] --> F
    F --> P["Maintenance<br/>préventive"]
```

La fiabilité change la **variable** du fil rouge 4 : au lieu de « quelle proportion de pièces est conforme ? », on demande « quelle proportion d'équipements survit à $t$ heures ? ». Les outils restent les mêmes :

- **Probabilités.** Événement contraire : $F = 1 - R$.
- **Estimation.** L'[estimation](estimation-tests-hypothese.md) sur un échantillon donne $\lambda$, $\eta$ et $\beta$ (on relève les durées de vie de quelques composants, jamais de tous).
- **Intégrale.** L'[intégrale](../fil-1-linearite/calcul-integral.md) du fil 1 calcule la MTBF, comme elle calculait les aires sous la cloche de la loi normale.

# Exemple travaillé

**Un composant a un taux de défaillance $\lambda = 0{,}0002$ par heure. Quelle est sa MTBF ? Quelle est la probabilité qu'il fonctionne encore à 1 000 h ? à 5 000 h ?**

**Étape 1, la MTBF.**

$$\text{MTBF} = \frac{1}{\lambda} = \frac{1}{0{,}0002} = 5\,000 \text{ h}$$

**Étape 2, la fiabilité à 1 000 h.**

$$R(1\,000) = e^{-0{,}0002 \times 1\,000} = e^{-0{,}2} \approx 0{,}82$$

Environ 82 composants sur 100 dépassent 1 000 h.

**Étape 3, la fiabilité à 5 000 h.**

$$R(5\,000) = e^{-0{,}0002 \times 5\,000} = e^{-1} \approx 0{,}37$$

**Étape 4, interpréter.** À l'âge de sa MTBF, un composant n'a qu'environ 37 chances sur 100 de fonctionner encore : la MTBF est une **moyenne**, pas une durée garantie.

```python run
from math import exp
lam = 0.0002
print(f"MTBF = {1 / lam:.0f} h")
for t in (1000, 5000):
    print(f"R({t}) = {exp(-lam * t):.3f}")
```

![Courbe R(t) = e^(−0,0002 t) de 0 à 15 000 h ; lecture R(1 000) ≈ 0,82 en vert et R(5 000) = e⁻¹ ≈ 0,37 en rouge](img/fia-graphe-ex.svg)

**Sur le graphe.**

- **Courbe.** Elle part de $R(0) = 1$ et descend sans jamais atteindre 0.
- **Lecture verte.** $R(1\,000) = e^{-0{,}2} \approx 0{,}82$.
- **Lecture rouge.** À la MTBF, $R(5\,000) = e^{-1} \approx 0{,}37$.
- **Interprétation.** À l'âge de la MTBF, près des deux tiers des composants sont déjà tombés en panne.

# Pièges classiques

> **Piège classique** : croire qu'un composant « tiendra sa MTBF ». $R(\text{MTBF}) = e^{-1} \approx 0{,}37$ : à l'âge de la MTBF, environ 63 % des composants sont déjà tombés en panne. La MTBF est une moyenne, pas une garantie.

> **Piège n°2** : additionner les fiabilités d'une chaîne. En série, ce sont les **fiabilités qui se multiplient** et les **taux qui s'additionnent** : $R_{\text{sys}} = R_1 \times R_2$, $\lambda_{\text{sys}} = \lambda_1 + \lambda_2$. Un système en série est toujours moins fiable que son composant le plus faible.

> **Piège n°3** : appliquer $R(t) = e^{-\lambda t}$ en période d'usure. Le taux constant ne vaut qu'en vie utile, le fond plat de la baignoire. Pour l'usure, il faut la loi de Weibull avec $\beta > 1$, dont on estime $\beta$ et $\eta$ sur des durées de vie relevées. Et en vie utile, changer une pièce qui marche ne réduit pas le risque.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fiabilité d'une mission et MTBF

Un capteur a un taux de défaillance $\lambda = 0{,}00005$ par heure.

1. Calculer sa fiabilité sur une mission de 2 000 h.
2. Quelle est la probabilité qu'il tombe en panne pendant la mission ?
3. Retrouver sa MTBF par l'intégrale $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t$.

**Solution**

1. **Fiabilité.**

   $$R(2\,000) = e^{-0{,}00005 \times 2\,000} = e^{-0{,}1} \approx 0{,}905$$

2. **Défaillance.**

   $$F(2\,000) \approx 1 - 0{,}905 = 0{,}095$$

   Environ 9,5 % de risque de panne pendant la mission.

3. **MTBF.**

   $$\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \left[-\frac{e^{-\lambda t}}{\lambda}\right]_0^{+\infty} = \frac{1}{\lambda} = \frac{1}{0{,}00005} = 20\,000 \text{ h}$$

::: demonstration

**Données.** Loi exponentielle de paramètre $\lambda = 5 \times 10^{-5}$ par heure ; mission de 2 000 h.

**On cherche.** $R(2\,000)$, $F(2\,000)$ et la MTBF.

**Raisonnement.** Démonstration directe : la loi exponentielle donne $R$, le complément donne $F$, puis une intégrale et sa limite donnent la MTBF.

**Étape 1.** Pour une loi exponentielle, $R(t) = e^{-\lambda t}$ :

$$R(2\,000) = e^{-0{,}1} \approx 0{,}905$$

**Étape 2.** La probabilité de défaillance est le complément : $F(2\,000) = 1 - R(2\,000) \approx 0{,}095$.

**Étape 3.** La MTBF est l'aire sous la courbe de fiabilité. Pour $A > 0$ :

$$\int_0^A e^{-\lambda t}\,\mathrm{d}t = \frac{1 - e^{-\lambda A}}{\lambda}$$

et $e^{-\lambda A}$ tend vers 0 quand $A$ tend vers $+\infty$, donc la MTBF vaut :

$$\text{MTBF} = \frac{1}{\lambda} = 20\,000 \text{ h}$$

**Conclusion.** $R(2\,000) \approx 0{,}905$, $F(2\,000) \approx 0{,}095$ et MTBF $= 20\,000$ h.

:::

```python run
from math import exp
lam = 5e-5
print("R(2000) =", round(exp(-lam * 2000), 3), " F(2000) =", round(1 - exp(-lam * 2000), 3), " MTBF =", round(1 / lam), "h")
```

![1. Zoom de R(t) entre 0,8 et 1 sur 3 000 h : R(2 000) ≈ 0,905, flèche rouge F ≈ 0,095 jusqu'à 1. 2. R(t) sur 100 000 h : aire bleue égale au rectangle orange de 1 × 20 000 h](img/fia-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Zoom sur l'axe vertical, de 0,8 à 1 : sur la mission, la courbe est presque une droite et descend jusqu'à $R(2\,000) \approx 0{,}905$.
- **Flèche rouge.** Ce qui manque pour atteindre 1 : $F(2\,000) \approx 1 - 0{,}905 = 0{,}095$.
- **Panneau 2.** La courbe entière : l'aire bleue sous elle, 20 000 h, est celle du rectangle orange $1 \times 20\,000$.
- **Interprétation.** Une MTBF de 20 000 h n'empêche pas près d'une panne sur dix pendant une mission de 2 000 h.

## Exercice 2 — Une cellule robotisée en série

Une cellule s'arrête dès qu'un de ses trois éléments tombe en panne : la broche ($\lambda_1 = 0{,}00004$ par heure), le variateur ($\lambda_2 = 0{,}00001$) et le capteur de présence pièce ($\lambda_3 = 0{,}00005$).

1. Calculer le taux de défaillance et la MTBF de la cellule.
2. Quelle est sa fiabilité sur 1 000 h ?
3. Quel élément faut-il fiabiliser en priorité ?

**Solution**

1. **Taux et MTBF.** En série, les taux s'additionnent :

   $$\lambda = 0{,}00004 + 0{,}00001 + 0{,}00005 = 0{,}0001 \text{ par heure}$$

   $$\text{MTBF} = \frac{1}{0{,}0001} = 10\,000 \text{ h}$$

2. **Fiabilité sur 1 000 h.**

   $$R(1\,000) = e^{-0{,}0001 \times 1\,000} = e^{-0{,}1} \approx 0{,}905$$

3. **Priorité.** Le capteur représente

   $$\frac{0{,}00005}{0{,}0001} = 50 \text{ \%}$$

   du taux de la cellule. En le doublant (deux capteurs en parallèle) ou en le remplaçant par un modèle plus fiable, on agit sur la moitié des pannes.

```python run
from math import exp
lams = {"broche": 4e-5, "variateur": 1e-5, "capteur": 5e-5}
lam = sum(lams.values())
print(f"λ = {lam:.5f} /h, MTBF = {1 / lam:.0f} h, R(1000) = {exp(-lam * 1000):.3f}")
for name, rate in lams.items():
    print(f"{name} : {rate / lam:.0%} du taux")
```

::: demonstration

**Données.** Trois éléments en série, de taux constants $\lambda_1 = 4 \times 10^{-5}$, $\lambda_2 = 10^{-5}$, $\lambda_3 = 5 \times 10^{-5}$ par heure, défaillances indépendantes.

**On cherche.** Le taux et la MTBF de la cellule, $R(1\,000)$ et l'élément prioritaire.

**Raisonnement.** Démonstration directe : l'indépendance des éléments en série additionne les taux, d'où la MTBF, la fiabilité et la part de chaque élément.

**Étape 1.** En série, la cellule fonctionne si les trois fonctionnent ; par indépendance, $R(t) = e^{-\lambda_1 t}\,e^{-\lambda_2 t}\,e^{-\lambda_3 t} = e^{-(\lambda_1 + \lambda_2 + \lambda_3)t}$, d'où :

$$\lambda = 10^{-4} \text{ par heure}$$

et :

$$\text{MTBF} = \frac{1}{\lambda} = 10\,000 \text{ h}$$

**Étape 2.** $R(1\,000) = e^{-0{,}1} \approx 0{,}905$.

**Étape 3.** Part du capteur dans le taux de la cellule :

$$\frac{5 \times 10^{-5}}{10^{-4}} = 0{,}5$$

**Conclusion.** $\lambda = 10^{-4}$ par heure, MTBF $= 10\,000$ h, $R(1\,000) \approx 0{,}905$ ; le capteur, qui pèse la moitié du taux, est à fiabiliser en premier.

:::

```python run
from math import exp
lams = [4e-5, 1e-5, 5e-5]
lam = sum(lams)
print("λ =", lam, " MTBF =", round(1 / lam), "h  R(1000) =", round(exp(-lam * 1000), 3), " part du capteur :", lams[2] / lam)
```

![R(t) de 0 à 4 000 h pour le variateur (λ = 0,00001), la broche (0,00004), le capteur (0,00005) et le système (0,0001, violet) ; à 1 000 h, système ≈ 0,905](img/fia-graphe-ex2.svg)

**Sur le graphe.**

- **Courbes fines.** Les composants : la verte (variateur) descend à peine, l'orange (capteur) descend le plus.
- **Courbe violette.** Le système, dont la pente au départ est la somme des trois : $\lambda = 10^{-4}$ ; $R(1\,000) \approx 0{,}905$.
- **Interprétation.** Le système descend plus vite que chacun de ses composants.

## Exercice 3 — Quand changer une courroie (exercice pivot : maintenance préventive)

**Énoncé.** La courroie d'un robot de palettisation s'use : sa durée de vie suit une loi de Weibull de forme $\beta = 3$ et d'échelle $\eta = 5\,000$ h. Un remplacement préventif coûte 500 € ; une casse en production coûte 8 000 € (arrêt, rebut, urgence, courroie comprise). Le robot tourne 4 000 h par an.

1. Sans préventif, quelle est la probabilité de casse avant 4 000 h ?
2. On change la courroie toutes les 2 000 h. Probabilité de casse sur un intervalle ?
3. Si l'on change la courroie tous les $T$ heures (ou à la casse si elle survient avant), le coût moyen par heure est

   $$C(T) = \frac{500\,R(T) + 8\,000\,F(T)}{\int_0^T R(t)\,\mathrm{d}t}$$

   Expliquer cette formule et comparer $C(2\,000)$ au coût sans préventif.
4. Que donnerait le préventif si la courroie suivait une loi exponentielle ($\beta = 1$) ?

![La courroie d'un robot de palettisation passe sur deux poulies. Sa durée de vie suit une loi de Weibull de forme 3 et d'échelle 5 000 h. Un remplacement préventif coûte 500 €, une casse en production 8 000 €. Le robot tourne 4 000 h par an ; on envisage de changer la courroie toutes les 2 000 h](img/fia-pivot.svg)

**Solution**

1. **Sans préventif.**

   $$F(4\,000) = 1 - e^{-(4\,000/5\,000)^3} = 1 - e^{-0{,}512} \approx 0{,}40$$

   Environ 40 % de risque de casse dans l'année.

2. **Changement toutes les 2 000 h.** Chaque intervalle repart d'une courroie neuve :

   $$F(2\,000) = 1 - e^{-(0{,}4)^3} = 1 - e^{-0{,}064} \approx 0{,}062$$

   Le risque tombe à environ 6,2 % par intervalle.

3. **Coût par heure.** Chaque cycle finit soit par un préventif (la courroie a survécu jusqu'à $T$, probabilité $R(T)$, 500 €), soit par une casse (probabilité $F(T)$, 8 000 €) : le numérateur est le coût moyen d'un cycle. Le dénominateur est la durée moyenne d'un cycle, l'aire sous $R$ entre 0 et $T$, comme pour la MTBF.

   $$C(2\,000) \approx \frac{500 \times 0{,}938 + 8\,000 \times 0{,}062}{1\,969} \approx \frac{469 + 496}{1\,969} \approx 0{,}49 \text{ €/h}$$

   Sans préventif, chaque cycle se termine par une casse, après une durée de vie moyenne de $\int_0^{+\infty} R(t)\,\mathrm{d}t \approx 4\,465$ h :

   $$C \approx \frac{8\,000}{4\,465} \approx 1{,}79 \text{ €/h}$$

   Le préventif à 2 000 h coûte environ 3,7 fois moins. Le calcul pour tous les $T$ (graphe) donne un minimum vers 1 600 h, à ≈ 0,47 €/h.

4. **Loi exponentielle.** Avec $\beta = 1$, le taux est constant et la loi sans mémoire : une courroie neuve casse aussi souvent qu'une vieille. Le préventif ajoute 500 € par changement sans réduire les casses : il ne sert à rien. C'est pourquoi on estime $\beta$ sur les durées de vie relevées avant de choisir une politique de maintenance.

```python run
from math import exp
ETA, BETA = 5000, 3
PREVENTIVE_COST, FAILURE_COST = 500, 8000
HORIZON = 50000  # h, R y est nul : aire totale


def R(t):
    return exp(-(t / ETA) ** BETA)


def area(T, n=4000):
    return sum(R(T * (i + 0.5) / n) for i in range(n)) * T / n


def C(T):
    return (PREVENTIVE_COST * R(T) + FAILURE_COST * (1 - R(T))) / area(T)


print(f"F(4000) = {1 - R(4000):.3f}, F(2000) = {1 - R(2000):.3f}")
print(f"C(2000) = {C(2000):.3f} €/h ; sans préventif : {FAILURE_COST / area(HORIZON):.3f} €/h")
T = min(range(500, 6001, 10), key=C)
print(f"optimum : T = {T} h, {C(T):.3f} €/h")
```

::: demonstration

**Données.** Loi de Weibull $R(t) = e^{-(t/\eta)^\beta}$ avec $\beta = 3$, $\eta = 5\,000$ h ; préventif 500 €, casse 8 000 €.

**On cherche.** $F(4\,000)$, $F(2\,000)$, $C(2\,000)$ et le coût sans préventif.

**Raisonnement.** Raisonnement par disjonction de cas : avec un préventif à 2 000 h, puis sans préventif.

**Étape 1.** $F(t) = 1 - R(t)$ :

$$F(4\,000) = 1 - e^{-0{,}8^3} = 1 - e^{-0{,}512} \approx 0{,}40$$

De même à 2 000 h, avec $2\,000 / 5\,000 = 0{,}4$ :

$$F(2\,000) = 1 - e^{-0{,}4^3} = 1 - e^{-0{,}064} \approx 0{,}062$$

**Étape 2.** Un cycle coûte 500 € avec la probabilité $R(T)$ et 8 000 € avec la probabilité $F(T)$ ; sa durée moyenne est $\int_0^T R(t)\,\mathrm{d}t$, calculée numériquement : ≈ 1 969 h pour $T = 2\,000$ h. D'où :

$$C(2\,000) \approx \frac{500 \times 0{,}938 + 8\,000 \times 0{,}062}{1\,969} \approx 0{,}49 \text{ €/h}$$

**Étape 3.** Sans préventif, chaque cycle finit par une casse, après une durée moyenne d'environ 4 465 h :

$$C \approx \frac{8\,000}{4\,465} \approx 1{,}79 \text{ €/h}$$

**Conclusion.** $F(4\,000) \approx 0{,}40$, $F(2\,000) \approx 0{,}062$ ; le préventif à 2 000 h coûte environ 0,49 €/h contre ≈ 1,79 €/h sans préventif, et l'optimum est vers 1 600 h (≈ 0,47 €/h).

:::

```python run
from math import exp
ETA, BETA = 5000, 3
PREVENTIVE_COST, FAILURE_COST = 500, 8000
HORIZON = 50000  # h, R y est nul : aire totale


def R(t):
    return exp(-(t / ETA) ** BETA)


def area(T, n=4000):
    return sum(R(T * (i + 0.5) / n) for i in range(n)) * T / n


cycle_2000 = area(2000)
cycle_none = area(HORIZON)
cost_2000 = (PREVENTIVE_COST * R(2000) + FAILURE_COST * (1 - R(2000))) / cycle_2000
cost_none = FAILURE_COST / cycle_none
print("F(4000) =", round(1 - R(4000), 3), " F(2000) =", round(1 - R(2000), 3))
print("durée moyenne d'un cycle à 2000 h :", round(cycle_2000), "h ; sans préventif :", round(cycle_none), "h")
print("C(2000) =", round(cost_2000, 3), "€/h ; sans préventif :", round(cost_none, 3), "€/h")
```

![1. F(t) de la courroie (Weibull β = 3, η = 5 000 h) : F(2 000) ≈ 0,062, F(4 000) ≈ 0,40. 2. Coût par heure C(T) : minimum ≈ 0,47 €/h vers 1 600 h, ≈ 0,49 €/h à 2 000 h, contre ≈ 1,79 €/h sans préventif (trait rouge)](img/fia-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La probabilité de casse monte lentement, $F(2\,000) \approx 0{,}062$, puis vite, $F(4\,000) \approx 0{,}40$ : c'est la signature de l'usure.
- **Panneau 2.** Le coût par heure $C(T)$ : trop tôt, on paie beaucoup de préventifs ; trop tard, les casses dominent.
- **Fond de la courbe.** Il est plat entre 1 400 et 2 000 h, vers ≈ 0,47 €/h, bien sous le trait rouge du « sans préventif » (≈ 1,79 €/h).
- **Interprétation.** Changer la courroie vers 1 600 à 2 000 h coûte presque quatre fois moins cher que d'attendre la casse.

**Décision : on change la courroie toutes les 1 600 h de fonctionnement (environ deux fois et demie par an), parce que cela ramène le coût d'environ 1,79 € à environ 0,47 € par heure ; un changement toutes les 2 000 h, plus facile à caler sur le planning, ne coûte qu'environ 5 % de plus.**

# Ce qu'il faut retenir

- Fiabilité et défaillance en vie utile :
  - $\boldsymbol{R(t) = e^{-\lambda t}}$
  - $\boldsymbol{F(t) = 1 - R(t)}$
- MTBF, aire sous la fiabilité :
  - $\boldsymbol{\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t = \frac{1}{\lambda}}$
  - $\boldsymbol{R(\text{MTBF}) = e^{-1} \approx 0{,}37}$
- Système en série :
  - $\boldsymbol{\lambda_{\text{sys}} = \lambda_1 + \lambda_2 + \dots}$
- Loi de Weibull :
  - $\boldsymbol{R(t) = e^{-(t/\eta)^{\beta}}}$
- Image mentale : la courbe en baignoire ; le préventif n'a de sens que sur son bord montant.
- En GMP : MTBF d'un parc, fiabilité d'une cellule, période de remplacement préventif.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Probabilité de survivre à $t$ | $R(t) = e^{-\lambda t}$ | Les formules |
| Probabilité de panne avant $t$ | $F(t) = 1 - R(t)$ | Exercice 1 |
| Durée moyenne de bon fonctionnement | $\int_0^{+\infty} R(t)\,\mathrm{d}t = 1/\lambda$ | Les formules |
| Fiabilité d'un système en série | $\lambda_{\text{sys}} = \sum \lambda_i$ | Exercice 2 |
| Modéliser l'usure | Weibull, $\beta > 1$ | Les formules |
| Choisir une période de préventif | minimiser $C(T)$ | Exercice 3 |

# Ressources et liens

- [YouTube — fiabilité MTBF loi exponentielle](https://www.youtube.com/results?search_query=fiabilit%C3%A9+MTBF+loi+exponentielle+cours)
- [YouTube — loi de Weibull maintenance](https://www.youtube.com/results?search_query=loi+de+Weibull+maintenance+fiabilit%C3%A9)
- [YouTube — courbe en baignoire taux de défaillance](https://www.youtube.com/results?search_query=courbe+en+baignoire+taux+de+d%C3%A9faillance)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
