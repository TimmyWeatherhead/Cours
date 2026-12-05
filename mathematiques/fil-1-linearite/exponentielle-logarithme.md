---
titre: Exponentielle et logarithme
niveau: intermediaire
tags: [terminale, exponentielle, logarithme, refroidissement, népérien, croissance]
ordre: 4
resume: Quand le temps devient continu — la suite géométrique devient eᵏᵗ — et l'outil inverse, le logarithme, pour retrouver le temps.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [suites et limites](suites-limites.md) · [dérivation](derivation-vitesse.md) · **Sert à** : [intégrales](integrales.md) → forme exponentielle des complexes (Tle) → EDO et fiabilité $R(t) = e^{-\lambda t}$ (BUT)

# Ce que la notion représente

La suite géométrique avance **par bonds** (heure par heure, an par an). Quand le phénomène évolue **en continu** (refroidissement, décharge, usure), les bonds deviennent infiniment petits et l'escalier lisse devient la courbe exponentielle.

```mermaid
flowchart LR
    S["Suite géométrique :<br/>× 0,88 à chaque anniversaire<br/>(escalier)"] -- "le temps devient continu" --> E["Exponentielle :<br/>e⁻ᵏᵗ à chaque instant<br/>(courbe lisse)"]
    E --> L["Logarithme : la machine<br/>inverse — retrouver le temps"]
```

```mermaid
flowchart LR
    E1["Courbe exp :<br/>croissance (ou décroissance) rapide"] <--"symétriques par y = x"--> L1["Courbe ln :<br/>croissance lente"]
    P["Point (1 ; e) sur exp"] --- E1
    P2["Point (e ; 1) sur ln"] --- L1
```

> **À retenir** : $e^{a+b} = e^a \cdot e^b$ — l'exponentielle **transforme les additions en multiplications** ; le logarithme fait l'inverse, il transforme les multiplications en additions. C'est la machine à remonter le temps : "à quelle date… ?"

# La formule

$$e^0 = 1 \qquad e^{a+b} = e^a \cdot e^b \qquad (e^{kt})' = k\,e^{kt} \qquad \ln(ab) = \ln a + \ln b \qquad \ln(e^x) = x \quad ; \quad e^{\ln x} = x$$

**Modèle continu** : une grandeur qui évolue en continu au taux $k$ (par unité de temps) est multipliée par $e^{kt}$ au bout du temps $t$ :

$$y(t) = y_0\,e^{kt} \qquad \begin{cases} k > 0 & \text{croissance} \\ k < 0 & \text{décroissance} \end{cases} \qquad \text{demi-vie / temps de demi-décroissance : } t_{1/2} = \frac{\ln 2}{|k|}$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $y_0$ | valeur initiale | température de sortie de four |
| $k$ | constante de temps (1/unité de temps) | vitesse du refroidissement |
| $e \approx 2{,}718$ | base de la croissance naturelle | la seule dont la dérivée est elle-même |
| $\ln$ | logarithme népérien | "quel temps pour atteindre… ?" |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Suites géométriques :<br/>× q par bonds"] --> N["Exponentielle : × eᵏᵗ<br/>en continu"] --> E1["Intégrales : aires sous<br/>la courbe (Tle)"]
    N --> E2["Complexes : eⁱᶿ tourne<br/>(Tle)"]
    N --> E3["EDO : la dérivée de eᵏᵗ<br/>est k·eᵏᵗ — et fiabilité<br/>R(t) = exp(−λt) (BUT)"]
```

Au chapitre précédent, la production croissait de 8 % **par heure**. Si elle croît de 8 % **en continu**, la formule devient $e^{0{,}08t}$. L'exponentielle est le passage du "par bonds" au "en continu" — et c'est la fonction dont la dérivée est proportionnelle à elle-même, propriété qui fera tourner toutes les équations différentielles du BUT.

# Exemple travaillé

Une pièce sort du four à 800 °C ; l'atelier est à 20 °C ; l'écart suit $T(t) = 20 + 780\,e^{-0{,}02t}$ (°C, $t$ en min).

1. **Température après 1 h** : $T(60) = 20 + 780\,e^{-1{,}2} \approx 20 + 780 \times 0{,}301 \approx 255$ °C.
2. **Quand atteint-elle 100 °C ?** On résout $20 + 780\,e^{-0{,}02t} = 100$ :

$$e^{-0{,}02t} = \frac{80}{780} \;\Rightarrow\; -0{,}02t = \ln\frac{80}{780} \;\Rightarrow\; t = \frac{\ln(9{,}75)}{0{,}02} \approx 114 \text{ min}$$

Le logarithme a **retrouvé le temps** : c'est son rôle dans le fil rouge.

# Pièges classiques

> **Piège classique** : mal lire l'exposant. Dans $e^{-0{,}02t}$, l'exposant est **tout** le produit $-0{,}02t$ : à la calculatrice, on tape `e^(-0.02*t)` avec les parenthèses, sinon on calcule $e^{-0{,}02} \times t$.

> **Piège n°2** : oublier la constante d'ambiance. Dans le refroidissement, ce n'est pas la température qui est exponentielle, c'est **l'écart** à la température ambiante : $T(t) = T_{\text{amb}} + (T_0 - T_{\text{amb}})\,e^{-kt}$.

> **Piège n°3** : additionner des logarithmes qui se multiplient. $\ln(a) + \ln(b) = \ln(ab)$, mais $\ln(a+b)$ ne se simplifie **pas**. Et $\ln$ d'un nombre $> 1$ est positif, d'un nombre entre 0 et 1 est **négatif** (utile pour retrouver un temps).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Pourcentages continus

Une production croît de 8 % par heure, en continu : $P(t) = P_0\,e^{0{,}08t}$. Temps nécessaire pour doubler la cadence ?

**Solution**

$e^{0{,}08t} = 2 \Rightarrow t = \dfrac{\ln 2}{0{,}08} \approx 8{,}7$ h. (Comparez avec la suite par bonds du chapitre précédent : $\times 1{,}08$ par heure donne un doublement en 9 h — très proche, d'où l'utilité des deux modèles.)

## Exercice 2 — Refroidissement et lancement en contrôle (exercice pivot : traitement thermique)

**Énoncé.** Après un traitement thermique, la mesure d'une pièce n'est fiable que si elle est à 70 °C au plus (limite du capteur). Four à 620 °C, atelier à 20 °C, refroidissement $T(t) = 20 + 600\,e^{-0{,}03t}$ (°C, min).

1. Température après 30 min ? après 2 h ?
2. À quel instant peut-on mesurer (T ≤ 70 °C) ?
3. Le responsable propose de mesurer "après 1 h 30, comme toujours". Est-ce sûr ? Que conseillez-vous ?

**Solution**

1. $T(30) = 20 + 600\,e^{-0{,}9} \approx 20 + 244 = 264$ °C ; $T(120) = 20 + 600\,e^{-3{,}6} \approx 20 + 16 = 36$ °C.
2. $20 + 600\,e^{-0{,}03t} \le 70 \iff e^{-0{,}03t} \le \frac{1}{12} \iff t \ge \frac{\ln 12}{0{,}03} \approx 83$ min.
3. À 90 min : $T = 20 + 600\,e^{-2{,}7} \approx 60$ °C ≤ 70 °C : c'est sûr **cette fois**, mais il n'y a que 7 min de marge au-dessus des 83 min requises — une dérive du four ou un lot plus massif casse la règle. **Conseil : fixer la consigne à 2 h (T ≈ 36 °C), marge confortable, calculée par le logarithme plutôt que par l'habitude.**

# Ce qu'il faut retenir

- Continu = $e^{kt}$ ; bonds = $q^n$ : les deux se raccordent ($e^{k} \approx 1 + k$ pour petit $k$).
- $e^{a+b} = e^a e^b$ ; $\ln$ est l'inverse de l'exp : il **retrouve le temps**.
- Image mentale : l'escalier lissé en courbe ; exp et ln symétriques par la première bissectrice.
- En GMP : refroidissement, montée/descente en régime, décharge — et $R(t) = e^{-\lambda t}$ de la fiabilité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser une évolution continue | $y(t) = y_0 e^{kt}$ | La formule |
| Trouver le temps pour atteindre une valeur | $t = \frac{1}{k}\ln\frac{y}{y_0}$ | Exemple travaillé |
| Temps de demi-décroissance | $t_{1/2} = \ln 2 / |k|$ | La formule |
| Simplifier des produits | $\ln(ab) = \ln a + \ln b$ | La formule |
| Passer de "% par an" au continu | $1{,}08^n \approx e^{0{,}0770\,n}$ | Le lien dans le fil rouge |

# Ressources et liens

- [Yvan Monka — Fonction exponentielle](https://www.youtube.com/results?search_query=yvan+monka+fonction+exponentielle+terminale)
- [Yvan Monka — Fonction logarithme népérien](https://www.youtube.com/results?search_query=yvan+monka+logarithme+n%C3%A9p%C3%A9rien+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
