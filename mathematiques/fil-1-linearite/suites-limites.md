---
titre: Suites arithmétiques, géométriques et limites
niveau: intermediaire
tags: [terminale, suites, arithmétique, géométrique, limites, convergence, production]
ordre: 4
resume: Compter ce qui se répète — ajout constant ou multiplication constante — et savoir si un processus s'envole ou se stabilise (convergence).
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md) · [dérivation](derivation-vitesse.md) · **Sert à** : [exponentielle et logarithme](exponentielle-logarithme.md) → [intégrales](integrales.md) → EDO, ajustement (BUT)

# Ce que la notion représente

Une suite, c'est une fonction qui n'existe que sur les **entiers** : le mois $n$, le cycle $n$, la pièce $n$. Deux familles décrivent presque tout ce qui se répète en production :

```mermaid
flowchart LR
    A["Arithmétique :<br/>u(n+1) = u(n) + r<br/>escalier régulier<br/>(+8 pièces/h chaque mois)"] --> L{"À long terme ?"}
    G["Géométrique :<br/>u(n+1) = q × u(n)<br/>escalier qui s'élargisit ou s'écrase<br/>(× 1,08 chaque heure)"] --> L
    L -- "q > 1 ou r croissant" --> E["diverge : ça s'envole"]
    L -- "0 < q < 1" --> C["converge : ça se stabilise<br/>vers une limite"]
```

> **À retenir** : ajouter une constante = escalier régulier ; multiplier par une constante = escalier qui change de marche de plus en plus (ou de moins en moins) large.

# La formule

$$u_{n+1} = u_n + r \;\Rightarrow\; u_n = u_0 + nr \qquad u_{n+1} = q \cdot u_n \;\Rightarrow\; u_n = u_0 \cdot q^n$$

$$1 + q + \dots + q^{n-1} = \frac{1 - q^n}{1 - q} \qquad u_0 + u_1 + \dots + u_{n-1} \text{ (arithm.)} = \frac{n\,(u_0 + u_{n-1})}{2}$$

**Limites** (Terminale) : si $-1 < q < 1$, alors $q^n \to 0$ et la suite géométrique **converge** vers 0 ; si $q > 1$, $q^n \to +\infty$ (divergence).

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $r$ | raison arithmétique (ajout constant) | +8 pièces/h de cadence par palier |
| $q$ | raison géométrique (multiplication constante) | rendement ×1,08 par heure de formation |
| $u_0$ | premier terme | production de la première heure |
| limite | valeur vers laquelle la suite se stabilise | cadence plafond d'une ligne |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Pourcentages composés<br/>(× 1,08 puis × 1,08…)"] --> N["Suites géométriques"] --> E1["Exponentielle : la suite<br/>qⁿ devient eᵏᵗ en continu"]
    N --> E2["Limites : converger ou<br/>diverger (Tle)"]
    E1 --> E3["EDO et fiabilité<br/>(BUT)"]
```

Le chapitre [proportionnalité et fonctions](proportionnalite-fonctions.md) a mis en garde : +8 % deux fois, c'est $\times 1{,}08^2$. Une suite géométrique, c'est **n** fois : $\times 1{,}08^n$. Et quand le temps devient continu au lieu d'heure par heure, $q^n$ se transforme en $e^{kt}$ — voilà pourquoi l'exponentielle est le maillon suivant.

# Exemple travaillé

Une machine produit 120 pièces/h la première heure, puis sa cadence augmente de 8 % par heure (montée en compétence des opérateurs).

1. Cadence : $u_0 = 120$, $q = 1{,}08$ → $u_n = 120 \times 1{,}08^n$.
2. **Production totale sur 5 h** (somme géométrique) :

$$S = 120 \times \frac{1 - 1{,}08^5}{1 - 1{,}08} = 120 \times \frac{1 - 1{,}4693}{-0{,}08} \approx 704 \text{ pièces}$$

3. Sans montée en cadence (arithmétique à 120 pièces/h) : $5 \times 120 = 600$ pièces. Les 8 % par heure ont rapporté **104 pièces** — c'est la valeur chiffrée de la formation des opérateurs.

# Pièges classiques

> **Piège classique** : confondre raison ajoutée et raison multipliée. "+8 pièces par heure" et "+8 % par heure" sont deux suites **différentes** : la première est arithmétique ($r = 8$), la seconde géométrique ($q = 1{,}08$). Vérifier le verbe : "ajoute" → arithmétique, "multiplie/augmente de x %" → géométrique.

> **Piège n°2** : indexer faux. $u_5$ est le **6ème** terme ($u_0$ compte) : $u_5 = u_0 \cdot q^5$, pas $q^4$ ni $q^6$. Toujours écrire $u_0$ et compter les multiplications.

> **Piège n°3** : sommer une géométrique avec la formule arithmétique. $\frac{n(u_0 + u_{n-1})}{2}$ ne s'applique que si la raison est ajoutée. Pour la géométrique : $u_0 \frac{1 - q^n}{1 - q}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Suite arithmétique : cadence en montée en régime

Une ligne démarre à 300 pièces/h et gagne 15 pièces/h chaque heure pendant 6 h.

1. Cadence à la 6ème heure ?
2. Production totale sur ces 6 heures ?

**Solution**

1. $u_5 = 300 + 5 \times 15 = 375$ pièces/h (attention : la 6ème heure est le terme $u_5$).
2. $S = \frac{6\,(300 + 375)}{2} = 2\,025$ pièces.

## Exercice 2 — Amortissement et convergence (exercice pivot : investissement)

**Énoncé.** Un équipement de 100 000 € se déprécie de 12 % par an (valeur de revente multipliée par 0,88 chaque année).

1. Valeur de revente après 5 ans ? Après 10 ans ?
2. Que devient cette valeur si on attend "très longtemps" (limite de $100\,000 \times 0{,}88^n$) ?
3. La comptabilité arrondit la valeur résiduelle à 0 € après 12 ans. L'approximation est-elle cohérente avec la limite ?

**Solution**

1. $100\,000 \times 0{,}88^5 \approx 52\,770$ € ; $100\,000 \times 0{,}88^{10} \approx 27\,850$ €.
2. $0{,}88^n \to 0$ car $-1 < 0{,}88 < 1$ : la valeur converge vers **0**. L'équipement ne vaut rien à l'infini.
3. Oui : à 12 ans, la valeur théorique est $100\,000 \times 0{,}88^{12} \approx 21\,510$ ? Non — calculons : $0{,}88^{12} \approx 0{,}215$, soit ≈ 21 500 €. **L'approximation à 0 € n'est PAS cohérente** : l'équipement garde ~21 % de sa valeur après 12 ans. La convergence vers 0 est lente (il faut $n \approx 35$ ans pour descendre sous 1 %) : la limite donne le bon ordre de grandeur pour trancher le débat comptable.

# Ce qu'il faut retenir

- Arithmétique : $u_n = u_0 + nr$ ; géométrique : $u_n = u_0 q^n$.
- Sommes : $\frac{n(u_0+u_{n-1})}{2}$ (arithm.) ; $u_0\frac{1-q^n}{1-q}$ (géom.).
- Limite : $|q| < 1$ → converge vers 0 ; $q > 1$ → diverge.
- Image mentale : l'escalier régulier et l'escalier qui change de largeur.
- En GMP : production cumulée, montée en cadence, amortissement — et le pont vers $e^{kt}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser "+x à chaque étape" | $u_n = u_0 + nr$ | La formule |
| Modéliser "+x %" à chaque étape | $u_n = u_0 \, q^n$ | La formule |
| Totaliser une production | somme arithmétique ou géométrique | La formule |
| Savoir si ça s'envole ou se stabilise | comparer $q$ à 1 (limite) | La formule |
| Chiffrer un amortissement | $V_n = V_0\,(1 - t)^n$ et sa limite | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Suites arithmétiques et géométriques](https://www.youtube.com/results?search_query=yvan+monka+suites+arithm%C3%A9tiques+g%C3%A9om%C3%A9triques)
- [Yvan Monka — Limites de suites](https://www.youtube.com/results?search_query=yvan+monka+limites+de+suites+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
