---
titre: Calcul intégral (F211)
niveau: avance
tags: [but-gmp, F211, par parties, changement de variable, intégrale impropre, convergence]
ordre: 7
resume: Les techniques d'intégration du PPN — par parties, changement de variable, convergence des intégrales impropres — le moteur des calculs d'énergie et de la fiabilité.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F211 (S2)** · **Vient de** : [intégrales (Tle)](integrales.md) · [dérivées et différentielles (F111)](derivees-differentielles.md) · **Sert à** : fonctions de plusieurs variables (F311), courbes (F411), RDM, fiabilité (BUT)

# Ce que la notion représente

Au lycée, on intégrait les fonctions usuelles. En pratique industrielle, la courbe à intégrer est un **produit** (puissance × temps de vie, force × déplacement) ou **s'étend jusqu'à l'infini** (fiabilité). La fiche F211 apporte les trois outils correspondants :

```mermaid
flowchart LR
    P["Produit de deux fonctions<br/>(ex. : t·e⁻ᵗ)"] --> M1["Par parties :<br/>dériver un facteur,<br/>intégrer l'autre"]
    C["Composition<br/>(ex. : x·exp(x²))"] --> M2["Changement de<br/>variable : u = x²"]
    I["Borne infinie<br/>∫ de 0 à +∞"] --> M3["Intégrale impropre :<br/>converge ou diverge ?"]
```

```mermaid
flowchart LR
    A["∫₀ᴺ exp(−λt) dt :<br/>aires finies qui s'accumulent"] --> B["N → +∞"]
    B -- "λ > 0 : la somme reste finie" --> C["CONVERGE : aire = 1/λ<br/>→ MTBF en fiabilité"]
    B -- "si la queue ne décroît pas assez" --> D["DIVERGE : aire infinie"]
```

> **À retenir** : intégrer un produit → **par parties** ; intégrer une composition → **changement de variable** ; borne infinie → **question de convergence**. Ces trois réflexes couvrent la fiche F211.

# La formule

**Intégration par parties** :

$$\int_a^b u\,\mathrm{d}v = [uv]_a^b - \int_a^b v\,\mathrm{d}u$$

**Changement de variable** (avec $u = g(x)$, $\mathrm{d}u = g'(x)\,\mathrm{d}x$) :

$$\int f(g(x))\,g'(x)\,\mathrm{d}x = \int f(u)\,\mathrm{d}u$$

**Intégrales impropres et convergence** :

$$\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \lim_{N \to +\infty} \left[\frac{-e^{-\lambda t}}{\lambda}\right]_0^N = \frac{1}{\lambda} \quad \text{(converge si } \lambda > 0\text{)} \qquad \int_1^{+\infty} \frac{\mathrm{d}t}{t^p} \text{ converge} \iff p > 1$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $u\,\mathrm{d}v$ | le produit à intégrer, vu comme "une partie à dériver × une partie à intégrer" | $t\,e^{-t/2}$ (temps × puissance) |
| $[uv]_a^b$ | le terme "tout intégré" évalué aux bornes | |
| $\lim_{N \to +\infty}$ | on intègre jusqu'à $N$ puis on fait tendre $N$ vers l'infini | durée de vie illimitée |
| convergence | l'aire infinie reste **finie** | MTBF $= 1/\lambda$ |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Intégrales : ∫ xⁿ, ∫ eᵏᵗ<br/>(Tle)"] --> N["Techniques : par parties,<br/>changement de variable (F211)"] --> E1["Intégrales doubles et triples<br/>(F311, BUT)"]
    N --> E2["Fiabilité : MTBF = ∫ R(t) dt de 0 à +∞<br/>(BUT)"]
    N --> E3["RDM : moments quadratiques,<br/>déformées"]
```

Le chapitre [intégrales](integrales.md) donnait le sens (limite de sommes) et les primitives usuelles. F211 rend l'outil **opérable sur les vraies courbes industrielles** — et l'intégrale impropre est le pont direct vers le maillon fiabilité du fil rouge 4, où $\text{MTBF} = \int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t$.

# Exemple travaillé

Énergie d'un démarrage moteur : $P(t) = 400\,t\,e^{-t/10}$ (W) sur les 30 premières secondes. Un **produit** → par parties, avec $u = t$ (à dériver) et $\mathrm{d}v = e^{-t/10}\,\mathrm{d}t$ (à intégrer, $v = -10\,e^{-t/10}$) :

$$\int_0^{30} 400\,t\,e^{-t/10}\,\mathrm{d}t = 400\left(\left[-10\,t\,e^{-t/10}\right]_0^{30} + 10\int_0^{30} e^{-t/10}\,\mathrm{d}t\right)$$

$$= 400\left(-300\,e^{-3} + 100\,(1 - e^{-3})\right) = 400\,(100 - 400\,e^{-3}) \approx 400 \times (100 - 19{,}9) \approx 32\,040 \text{ J}$$

Environ **32 kJ** — le pic de puissance est transitoire, l'énergie reste modérée.

# Pièges classiques

> **Piège classique** : choisir les mauvais rôles dans les parties. On dérive le facteur qui **se simplifie** en dérivant ($\ln x$, polynômes) et on intègre celui qui **résiste** ($e^{kt}$, $\cos$). Dériver $e^{kt}$ et intégrer $t$ complique le calcul au lieu de le simplifier.

> **Piège n°2** : oublier de changer les bornes au changement de variable. Avec $u = x^2$ de 0 à 3, la variable $u$ va de 0 à **9** : intégrer ensuite de 0 à 3 en $u$ est l'erreur la plus fréquente du chapitre.

> **Piège n°3** : croire que $\int_1^{+\infty} \frac{\mathrm{d}t}{t}$ converge "car ça décroît". Décroître ne suffit pas : il faut décroître **assez vite** ($p > 1$). Cette distinction décidera si un modèle de durée de vie a une MTBF finie ou infinie — et donc si le calcul de maintenance a un sens.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Par parties et changement de variable

Calculer : $\int_0^1 x\,e^{2x}\,\mathrm{d}x$ et $\int_0^2 x\,e^{x^2}\,\mathrm{d}x$.

**Solution**

1. Par parties : $u = x$, $\mathrm{d}v = e^{2x}\mathrm{d}x$, $v = \frac{e^{2x}}{2}$ :
   $\int_0^1 x\,e^{2x}\mathrm{d}x = \left[\frac{x\,e^{2x}}{2}\right]_0^1 - \int_0^1 \frac{e^{2x}}{2}\mathrm{d}x = \frac{e^2}{2} - \frac{e^2 - 1}{4} = \frac{e^2 + 1}{4} \approx 2{,}10$.
2. Changement de variable : $u = x^2$, $\mathrm{d}u = 2x\,\mathrm{d}x$ ; bornes : $x = 0 \to u = 0$, $x = 2 \to u = 4$ :
   $\int_0^2 x\,e^{x^2}\mathrm{d}x = \frac{1}{2}\int_0^4 e^{u}\,\mathrm{d}u = \frac{e^4 - 1}{2} \approx 26{,}8$.

## Exercice 2 — MTBF d'un capteur et plan de maintenance (exercice pivot : fiabilité)

**Énoncé.** Un capteur a une fiabilité $R(t) = e^{-t/8000}$ (t en heures).

1. Quelle est son intégrale de durée de vie $\int_0^{+\infty} R(t)\,\mathrm{d}t$ ? Que représente-t-elle ?
2. Vérifier la convergence : pourquoi l'intégrale est-elle finie alors que la borne est infinie ?
3. Un autre fournisseur propose un modèle de fiabilité $R_2(t) = \dfrac{1}{1 + t/1000}$, et un troisième $R_3(t) = \dfrac{1}{(1 + t/1000)^2}$. Leurs durées de vie moyennes $\int_0^{+\infty} R(t)\,\mathrm{d}t$ sont-elles finies ? Conclusion ?

**Solution**

1. $\int_0^{+\infty} e^{-t/8000}\,\mathrm{d}t = \left[-8000\,e^{-t/8000}\right]_0^{+\infty} = 8000$ h : c'est la **MTBF** — la durée moyenne de bon fonctionnement.
2. $e^{-t/8000}$ décroît **exponentiellement** : sa queue est intégrable ($\int_1^{+\infty} e^{-t/k}\,\mathrm{d}t = k\,e^{-1/k}$, finie). L'aire accumulée de 0 à l'infini tend vers 8000, pas vers l'infini.
3. Pour $R_2$ : $\int_0^{+\infty} \frac{\mathrm{d}t}{1 + t/1000} = 1000\,[\ln(1 + t/1000)]_0^{+\infty} = +\infty$ : **divergence**, car la queue décroît en $1/t$ ($p = 1$, cas limite). Pour $R_3$ : $\int_0^{+\infty} \frac{\mathrm{d}t}{(1 + t/1000)^2} = 1000\left[-\frac{1}{1 + t/1000}\right]_0^{+\infty} = 1000$ h : **convergence** ($p = 2 > 1$). Le modèle $R_2$ n'a pas de MTBF : il prédit trop de capteurs qui ne tombent « jamais » en panne, ce qui est irréaliste. **Conclusion : avant d'utiliser un modèle de durée de vie, on vérifie que sa queue décroît assez vite pour que la MTBF existe ; la convergence est un critère de validation, pas un détail.**

# Ce qu'il faut retenir

- Produit → par parties : $\int u\,\mathrm{d}v = [uv] - \int v\,\mathrm{d}u$ ; on dérive ce qui se simplifie.
- Composition → changement de variable, **bornes comprises**.
- $\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = 1/\lambda$ : converge, et c'est la MTBF de la fiabilité.
- $\int_1^{+\infty} \frac{\mathrm{d}t}{t^p}$ converge ssi $p > 1$ : décroître ne suffit pas, il faut décroître assez vite.
- Au BUT : F311 (intégrales multiples), RDM, fiabilité — le calcul intégral devient un outil de décision.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Intégrer un produit | par parties : $\int u\,\mathrm{d}v = [uv] - \int v\,\mathrm{d}u$ | La formule |
| Intégrer une composition | $u = g(x)$, changer les bornes | La formule |
| Intégrer jusqu'à l'infini | limite de $\int_0^N$, question de convergence | La formule |
| Calculer une MTBF | $\int_0^{+\infty} R(t)\,\mathrm{d}t = 1/\lambda$ | Exercice 2 |
| Valider un modèle de durée de vie | tester la convergence de sa queue | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Intégration par parties](https://www.youtube.com/results?search_query=yvan+monka+int%C3%A9gration+par+parties)
- [YouTube — intégrales impropres et convergence](https://www.youtube.com/results?search_query=int%C3%A9grale+impropre+convergence+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
