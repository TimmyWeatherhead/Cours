---
titre: La dérivation : de la vitesse moyenne à la vitesse instantanée
niveau: intermediaire
tags: [premiere, dérivation, tangente, vitesse, modélisation]
ordre: 2
resume: Le nombre dérivé comme pente de la tangente, la sécante qui devient tangente, vitesse et accélération, avec l'exemple de la vitesse d'avance d'une table d'usinage.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md) · **Sert à** : [suites et limites](suites-limites.md) · [exponentielle et logarithme](exponentielle-logarithme.md) → [intégrales](integrales.md) → [dérivées et différentielles (F111)](derivees-differentielles.md), EDO (BUT)

# Ce que la dérivation représente

Un chariot se déplace. On connaît sa position à chaque instant. La question : **à quelle vitesse va-t-il *maintenant*, exactement à cet instant ?**

```mermaid
flowchart LR
    P1["position à t<br/>f(t)"] -- "Δt = 1 s : vitesse moyenne<br/>(f(t+Δt) − f(t)) / Δt" --> P2["position à t + Δt"]
    P2 -- "Δt → 0 : la moyenne devient instantanée" --> V["vitesse instantanée f′(t)"]
```

Sur la courbe de la position, la vitesse moyenne entre deux instants est **la pente de la droite qui passe par les deux points** (sécante). Quand $\Delta t$ tend vers 0, cette droite pivote jusqu'à **la tangente** en un point unique : le nombre dérivé est la pente de cette tangente.

```mermaid
flowchart LR
    A["Δt grand :<br/>sécante, pente = vitesse moyenne"] --> B["Δt plus petit :<br/>la sécante pivote"] --> C["Δt → 0 :<br/>tangente, pente = f′(t)"]
```

> **À retenir** : $f'(a)$ = pente de la tangente en $a$ = taux de variation **instantané**.

# La formule

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$$

| Symbole | Signification | Remarque |
|---|---|---|
| $h = \Delta t$ | la petite durée de mesure | |
| $\dfrac{f(a+h)-f(a)}{h}$ | vitesse (ou pente) **moyenne** sur la durée $h$ | |
| $\lim\limits_{h \to 0}$ | on raccourcit la durée indéfiniment | moyenne → instantanée |
| $f'(a)$ | pente de la tangente à la courbe au point d'abscisse $a$ | |

Formules de dérivation à connaître :

$$(x^n)' = n\,x^{n-1} \qquad (k)' = 0 \qquad (u + v)' = u' + v' \qquad (uv)' = u'v + uv'$$

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Variations et<br/>extremums (2nde)"] --> N["Dérivation (1ère)"] --> E1["Intégrales (Tle)<br/>l'opération inverse"]
    N --> E2["EDO : m x″ + c x′ + k x = 0<br/>(BUT GMP)"]
    N --> E3["Vitesse = x′(t)<br/>Accélération = x″(t)"]
```

En 2nde, on lisait les variations **sur le graphique**. La dérivation remplace la lecture visuelle par un **calcul automatique** : $f' > 0$ ⟺ $f$ croissante. En mécanique, cette même opération enchaîne position → vitesse → accélération, et c'est la brique de base de toutes les équations de mouvement.

# Exemple travaillé

La position d'un chariot est $x(t) = 3t^2 - t$ (en m, $t$ en s).

**Vitesse moyenne entre $t = 2$ et $t = 3$ :**

$$\frac{x(3) - x(2)}{3 - 2} = \frac{24 - 10}{1} = 14 \ \text{m/s}$$

**Vitesse instantanée à $t = 2$ :** on dérive $x'(t) = 6t - 1$, donc

$$x'(2) = 6 \times 2 - 1 = 11 \ \text{m/s}$$

La vitesse moyenne (14 m/s) n'est pas la vitesse instantanée (11 m/s) : le chariot **accélère**, sa vitesse de 2 s à 3 s est supérieure à sa vitesse à 2 s. Plus $\Delta t$ est petit, plus la moyenne se rapproche de l'instantanée — c'est exactement la limite de la définition.

# Pièges classiques

> **Piège classique** : confondre vitesse moyenne et vitesse instantanée. $\dfrac{x(b) - x(a)}{b - a}$ est une moyenne sur $[a \,; b]$ ; la vitesse à l'instant $t$ exige la dérivée $x'(t)$. Les deux ne coïncident que si le mouvement est uniforme.

> **Piège n°2** : oublier de dériver avant d'évaluer. Écrire $x'(2)$ à partir de $x(2)$ n'a pas de sens : on calcule d'abord $x'(t)$ (la fonction dérivée), puis on remplace $t$ par 2.

> **Piège n°3** : dériver $k \cdot x^n$ sans abaisser l'exposant. $(3t^2)' = 6t$, pas $3t$ ni $6t^2$. La règle : multiplier par l'exposant, puis diminuer l'exposant de 1.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dérivées de base

Dériver : $f(x) = 5x^3$, $g(t) = 4t - 7t^2$, $h(x) = 3 - \dfrac{x^4}{2}$.

**Solution**

- $f'(x) = 15x^2$
- $g'(t) = 4 - 14t$
- $h'(x) = -2x^3$

## Exercice 2 — Vitesse d'avance d'une table (exercice pivot)

**Énoncé.** La table d'un centre d'usinage suit, pendant une phase d'approche, la loi $x(t) = 2t^2 - 0{,}2t^3$ (mm, s) pour $t \in [0 \,; 5]$.

1. Donner la fonction vitesse $v(t)$.
2. À quel instant la table est-elle la plus rapide ? Vitesse maximale ?
3. La consigne d'avance maximale est de 40 mm/s. La phase respecte-t-elle la consigne ?

**Solution**

1. $v(t) = x'(t) = 4t - 0{,}6t^2$.
2. $v'(t) = 4 - 1{,}2t = 0 \Rightarrow t = 10/3 \approx 3{,}33$ s. $v(10/3) = 40/3 - 60/9 \approx 6{,}67$ mm/s. La vitesse maximale est atteinte à $t \approx 3{,}33$ s et vaut ≈ 6,67 mm/s.
3. Oui : 6,67 mm/s ≪ 40 mm/s. La phase d'approche est bien plus lente que la consigne — c'est volontaire (précision d'arrêt).

## Exercice 3 — Tangente et signe de la dérivée

Pour $f(x) = x^2 - 4x + 3$ : donner $f'(x)$, l'équation de la tangente en $x = 1$, et les intervalles de croissance et décroissance.

**Solution**

1. $f'(x) = 2x - 4$.
2. $f'(1) = -2$ et $f(1) = 0$ : tangente d'équation $y = -2(x - 1) = -2x + 2$.
3. $f'(x) > 0 \iff x > 2$ : $f$ est décroissante sur $]-\infty \,; 2[$, croissante sur $]2 \,; +\infty[$, minimum $f(2) = -1$. La dérivée a bien remplacé la lecture graphique des variations.

# Ce qu'il faut retenir

- $f'(a)$ = pente de la tangente = **taux de variation instantané**.
- Dérivation = automatisation de l'étude des variations.
- En mécanique : $\text{position} \xrightarrow{\text{dérive}} \text{vitesse} \xrightarrow{\text{dérive}} \text{accélération}$, et l'intégrale refait le chemin inverse.
- C'est la notion qui ouvre les équations différentielles du BUT.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse moyenne | $\frac{f(b) - f(a)}{b - a}$ | Ce que la dérivation représente |
| Calculer une vitesse instantanée | $f'(t)$, pente de la tangente | La formule |
| Dériver une puissance | $(x^n)' = n\,x^{n-1}$ | La formule |
| Dériver un produit | $(uv)' = u'v + uv'$ | La formule |
| Trouver un extremum | résoudre $f'(x) = 0$ | Exercice 2 |
| Enchaîner position → vitesse → accélération | dériver deux fois : $x''(t)$ | Le lien dans le fil rouge |

# Ressources et liens

- [Yvan Monka — Nombre dérivé et tangente (1ère)](https://www.youtube.com/results?search_query=yvan+monka+nombre+d%C3%A9riv%C3%A9+tangente)
- [Yvan Monka — Dérivées des fonctions usuelles](https://www.youtube.com/results?search_query=yvan+monka+d%C3%A9riv%C3%A9es+fonctions+usuelles)
- [Khan Academy FR — Dérivation](https://fr.khanacademy.org/math/donnees-et-analyse)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
