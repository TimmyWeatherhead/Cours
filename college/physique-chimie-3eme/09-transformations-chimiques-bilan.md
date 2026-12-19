---
id: Timmy-PHY-3EM-REA-009
titre: Transformations chimiques et équations bilan
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, réaction chimique, réactifs, produits, conservation, équation bilan, combustion]
ordre: 9
resume: Une transformation chimique réarrange les atomes : les réactifs disparaissent, des produits apparaissent, mais les atomes se conservent (et donc la masse). L'équation bilan s'écrit avec des coefficients pour égaliser le nombre d'atomes de chaque espèce de chaque côté. Exemple : CH₄ + 2 O₂ → CO₂ + 2 H₂O. À l'atelier, la combustion du gaz chauffe les fours de fonderie.
---

> **Fil rouge 2 (grandeurs SI) et 5 (logique)** · **Vient de** : [matière, atomes et molécules](01-constitution-matiere-masse-volumique.md) · **Sert à** : [mesures et incertitudes](10-mesures-incertitudes-ordres-grandeur.md) → transformations chimiques avancées (2de : avancement, réactif limitant) · [matériaux](../technologie-3eme/05-materiaux-essais.md) (corrosion, combustion)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · transformations de la matière : réaction chimique, conservation de la masse et des atomes, équation bilan (équilibrage)

# Ce que la notion représente

## Réactifs et produits

Mélange du vinaigre (acide) et du bicarbonate : des bulles apparaissent — un **gaz** (dioxyde de carbone) se dégage. Ce n'est plus le même mélange : une **transformation chimique** a eu lieu. Les constituants de départ sont les **réactifs** ; ceux qui apparaissent sont les **produits** :

$$\text{r\'eactifs} \rightarrow \text{produits}$$

## Conservation des atomes et de la masse

Pendant une transformation chimique, les **atomes se réarrangent** mais ne disparaissent pas et n'apparaissent pas : chaque atome d'un réactif se retrouve dans un produit. Conséquence : la **masse se conserve** — la masse totale des réactifs égale la masse totale des produits (loi de Lavoisier). C'est une balance : rien ne se perd.

::: facile
Une **transformation chimique** : réactifs → produits.
Les **atomes se conservent** : ils se réarrangent.
Donc la **masse totale se conserve** (loi de Lavoisier).
:::

![Une balance en équilibre avant et après la réaction : les mêmes atomes, réarrangés en nouvelles molécules ; la masse totale est identique](img/reaction-conservation.svg)

## L'équation bilan

Pour écrire la réaction, on utilise les **formules** des espèces chimiques (H₂O, CO₂, CH₄…) et on équilibre avec des **coefficients** devant chaque formule, pour avoir le même nombre d'atomes de chaque élément des deux côtés :

$$\text{CH}_4 + 2\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$$

Vérification : à gauche 1 C, 4 H, 4 O ; à droite 1 C, 4 H, 4 O ✓.

**Méthode d'équilibrage.** 1. Compter les atomes de chaque élément de chaque côté. 2. Ajuster les coefficients un par un (souvent commencer par l'élément présent une seule fois). 3. Vérifier que chaque élément est équilibré. 4. Ne jamais toucher aux indices des formules (H₂O reste H₂O).

> **À retenir** : dans une équation bilan, le nombre d'atomes de chaque élément est le même à gauche et à droite — c'est la conservation des atomes, et donc de la masse.

# Les formules

## Équation de la combustion du méthane

$$\text{CH}_4 + 2\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$$

**Ce que cela représente.** Le méthane (gaz de ville) brûle dans le dioxygène de l'air : il se forme du dioxygène de carbone et de l'eau. C'est la réaction du four de la fonderie (Alucast, parcours acquisition) et de la gazinière.

**Conservation de la masse, exemple chiffré.** Molaire (introduite ici, approfondie en 2de) : $M(\text{CH}_4) = 16\,g/mol$, $M(\text{O}_2) = 32\,g/mol$, $M(\text{CO}_2) = 44\,g/mol$, $M(\text{H}_2\text{O}) = 18\,g/mol$. Avec 1 « unité » de chaque réactif selon les coefficients :

- masse des réactifs : $16 + 2 \times 32 = 16 + 64 = 80\,g$
- masse des produits : $44 + 2 \times 18 = 44 + 36 = 80\,g$ ✓

| Espèce | Rôle | Formule |
|---|---|---|
| méthane | réactif (combustible) | CH₄ |
| dioxygène | réactif (comburant) | O₂ |
| dioxyde de carbone | produit | CO₂ |
| eau | produit | H₂O |

## Le regard du Système international

- La masse se mesure en **kg** (SI) ; en chimie on utilise souvent le **gramme (g)** et la **mole (mol)**, unité de base du SI pour la **quantité de matière** (symbole $n$, en mol). La masse molaire $M$ (g/mol) relie les deux : $m = n \times M$.
- BIPM : https://www.bipm.org/fr/measurement-units/si-base-units (unités de base : m, kg, s, A, K, **mol**, cd).

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $m = n \times M$ | $mol \times g/mol = g$ ✓ |
| bilan de masse | $m_{r\acute{e}actifs} = m_{produits}$ (mêmes unités des deux côtés) ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Atomes, molécules<br/>(ch. 1)"] --> R["Réaction chimique :<br/>réarrangement des atomes"]
    R --> B["Équation bilan<br/>(atomes conservés)"]
    B --> M["Conservation de la masse<br/>(loi de Lavoisier)"]
    B --> A2["Avancement, réactif limitant<br/>(2de)"]
    M --> ME["Mesures précises (ch. 10)"]
```

Les atomes du [chapitre 1](01-constitution-matiere-masse-volumique.md) sont les « briques » qui se réarrangent ici sans disparaître. L'équation bilan est la « recette » de la réaction ; elle sert à calculer les masses (chapitre 10) et, en 2de, les quantités de matière (avancement).

# Exemple travaillé

**Combustion du méthane : quelles masses ?** On brûle $16\,g$ de méthane (1 mol) dans un excès de dioxygène. Quelles masses de CO₂ et d'eau se forment-elles ?

**Étape 1, lire l'équation bilan.** CH₄ + 2 O₂ → CO₂ + 2 H₂O : 1 mol de CH₄ donne 1 mol de CO₂ et 2 mol de H₂O.

**Étape 2, calculer les masses molaires.** $M(\text{CO}_2) = 12 + 2\times 16 = 44\,g/mol$ ; $M(\text{H}_2\text{O}) = 2 + 16 = 18\,g/mol$.

**Étape 3, calculer les masses produites.**

$$m_{CO_2} = 1 \times 44 = 44\,g \qquad m_{H_2O} = 2 \times 18 = 36\,g$$

**Étape 4, vérifier la conservation de la masse.** Réactifs : $16 + 64 = 80\,g$ (2 mol de O₂ = 64 g). Produits : $44 + 36 = 80\,g$ ✓.

```python run
M = {"CH4": 16, "O2": 32, "CO2": 44, "H2O": 18}
m_CH4 = 16
m_O2 = 2 * M["O2"] * (m_CH4 / M["CH4"])
m_CO2 = 1 * M["CO2"] * (m_CH4 / M["CH4"])
m_H2O = 2 * M["H2O"] * (m_CH4 / M["CH4"])
print(f"réactifs : {m_CH4} + {m_O2} = {m_CH4 + m_O2} g")
print(f"produits : {m_CO2} + {m_H2O} = {m_CO2 + m_H2O} g -> masse conservée : {m_CH4 + m_O2 == m_CO2 + m_H2O}")
```

![La balance de Lavoisier : à gauche 16 g de CH₄ + 64 g de O₂ = 80 g ; à droite 44 g de CO₂ + 36 g de H₂O = 80 g](img/reaction-exemple-combustion.svg)

**Sur le graphe.** Les deux plateaux portent 80 g : la balance reste horizontale, image de la conservation de la masse.

**Étape 5, interpréter.** Brûler 16 g de méthane produit 44 g de CO₂ — plus lourd que le combustible ! (l'oxygène de l'air s'est ajouté). C'est pourquoi la combustion consomme beaucoup d'air.

# Pièges classiques

> **Piège 1** : modifier les indices des formules pour équilibrer. Dans H₂O, le 2 dit « 2 atomes H dans chaque molécule » : changer H₂O en H₂O₂ change la substance (c'est du peroxyde d'hydrogène !). On équilibre avec des **coefficients devant** **Détection :** les indices ne bougent jamais.

> **Piège 2** : croire que la masse disparaît dans une réaction avec gaz. Le CO₂ s'échappe, la cendre reste : peser seulement ce qui reste au fond donne l'impression d'une perte. Peser dans un récipient fermé : la balance ne bouge pas **Détection :** toujours préciser « système fermé ».

> **Piège 3** : oublier un élément dans le comptage. Dans CH₄ + 2 O₂ → CO₂ + 2 H₂O, compter C et H mais oublier O (4 de chaque côté) laisse croire la réaction fausse **Détection :** lister tous les éléments présents, un par un.

> **Piège 4** : confondre transformation chimique et mélange. Dissoudre du sucre (chapitre 8) est un mélange : le sucre est toujours là, on peut le récupérer. Une réaction le transforme en autre chose **Détection :** y a-t-il apparition d'une espèce nouvelle (bulles, couleur, précipité) ?

> **Piège 5** : écrire « + » entre réactifs et « → » avant les produits à l'envers. La flèche va toujours des réactifs vers les produits **Détection :** la flèche pointe vers ce qui se forme.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Vérifier des équations (×1)

Pour chaque équation, dire si elle est équilibrée (même nombre d'atomes de chaque élément des deux côtés) :

1. $\text{H}_2 + \text{O}_2 \rightarrow \text{H}_2\text{O}$
2. $2\,\text{H}_2 + \text{O}_2 \rightarrow 2\,\text{H}_2\text{O}$
3. $\text{C} + \text{O}_2 \rightarrow \text{CO}_2$

**Solution**

1. Non : à gauche 2 H et 2 O ; à droite 2 H et 1 O. L'oxygène n'est pas équilibré.
2. Oui : 4 H et 2 O des deux côtés ✓.
3. Oui : 1 C et 2 O des deux côtés ✓.

::: demonstration

**Données.** Une équation avec des coefficients $a$, $b$, $c$ : $a\,\text{H}_2 + b\,\text{O}_2 \rightarrow c\,\text{H}_2\text{O}$.

**On cherche.** La condition d'équilibre.

**Raisonnement.** Hydrogène : $2a = 2c$, donc $a = c$. Oxygène : $2b = c$. La plus petite solution entière : $a = 2$, $c = 2$, $b = 1$.

**Conclusion.** $2\,\text{H}_2 + \text{O}_2 \rightarrow 2\,\text{H}_2\text{O}$ est l'équation équilibrée ✓.

:::

```python run
def compte(formule):
    import re
    return {e: int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formule) if e}
print("H2 + O2 -> H2O :", compte("H2"), "+", compte("O2"), "->", compte("H2O"))
print("2 H2 + O2 -> 2 H2O :", {k: 2*v for k, v in compte("H2").items()}, "+", compte("O2"), "->", {k: 2*v for k, v in compte("H2O").items()})
```

## Exercice 2 — Équilibrer (×2)

Équilibrer :

1. $\text{Al} + \text{O}_2 \rightarrow \text{Al}_2\text{O}_3$
2. $\text{C}_3\text{H}_8 + \text{O}_2 \rightarrow \text{CO}_2 + \text{H}_2\text{O}$ (combustion du propane)

**Solution**

1. $4\,\text{Al} + 3\,\text{O}_2 \rightarrow 2\,\text{Al}_2\text{O}_3$ (8 Al et 6 O des deux côtés ✓).
2. $\text{C}_3\text{H}_8 + 5\,\text{O}_2 \rightarrow 3\,\text{CO}_2 + 4\,\text{H}_2\text{O}$ (3 C, 8 H, 10 O des deux côtés ✓).

::: demonstration

**Données.** Réaction $a\,\text{C}_3\text{H}_8 + b\,\text{O}_2 \rightarrow c\,\text{CO}_2 + d\,\text{H}_2\text{O}$.

**On cherche.** Les plus petits coefficients entiers.

**Raisonnement.** Carbone : $3a = c$. Hydrogène : $8a = 2d$, donc $d = 4a$. Oxygène : $2b = 2c + d = 6a + 4a = 10a$, donc $b = 5a$. Avec $a = 1$ : $b = 5$, $c = 3$, $d = 4$.

**Conclusion.** $\text{C}_3\text{H}_8 + 5\,\text{O}_2 \rightarrow 3\,\text{CO}_2 + 4\,\text{H}_2\text{O}$ ✓.

:::

```python run
# vérification de l'équilibre C3H8 + 5 O2 -> 3 CO2 + 4 H2O
import re
def atomes(coef, formule):
    return {e: coef * int(n or 1) for e, n in re.findall(r"([A-Z][a-z]?)(\d*)", formule) if e}
gauche = {k: v for d in (atomes(1, "C3H8"), atomes(5, "O2")) for k, v in d.items()}
droite = {k: v for d in (atomes(3, "CO2"), atomes(4, "H2O")) for k, v in d.items()}
print("gauche :", gauche, " droite :", droite, " équilibré :", gauche == droite)
```

## Exercice 3 — Conservation de la masse (×3)

On fait réagir $4\,g$ de dihydrogène avec $32\,g$ de dioxygène (équation : $2\,\text{H}_2 + \text{O}_2 \rightarrow 2\,\text{H}_2\text{O}$).

1. Quelle masse d'eau se forme ?
2. Reste-t-il un réactif en excès ? Lequel, et quelle masse ?

**Solution.**

1. Par conservation de la masse (système fermé) : $m_{eau} = 4 + 32 = 36\,g$.
2. D'après l'équation, 2 mol de H₂ (4 g) réagissent avec 1 mol de O₂ (32 g) : les proportions sont exactes, **aucun réactif en excès**.

::: demonstration

**Données.** $m_{H_2} = 4\,g$, $m_{O_2} = 32\,g$, équation $2\,\text{H}_2 + \text{O}_2 \rightarrow 2\,\text{H}_2\text{O}$.

**On cherche.** $m_{produits}$ et l'excès éventuel.

**Raisonnement.** Loi de Lavoisier : $m_{r\acute{e}actifs} = m_{produits}$ dans un système fermé. Pour vérifier les proportions : $\dfrac{m_{H_2}}{M_{H_2}} = \dfrac{4}{2} = 2\,mol$ et $\dfrac{m_{O_2}}{M_{O_2}} = \dfrac{32}{32} = 1\,mol$ : rapport 2:1 conforme à l'équation, donc pas d'excès.

**Conclusion.** $m_{eau} = 36\,g$ et aucun réactif en excès ✓.

:::

```python run
m_H2, m_O2 = 4, 32
print("masse d'eau formée =", m_H2 + m_O2, "g")
print("rapport mol H2/O2 =", (m_H2/2)/(m_O2/32), "(attendu 2)")
```

## Exercice 4 — Four de fonderie : combustion du méthane (×4, exercice pivot : industrie)

Le four de la fonderie (parcours acquisition) brûle du méthane : $\text{CH}_4 + 2\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}$.

1. Équilibrer (déjà fait) et vérifier le nombre d'atomes de chaque élément.
2. On brûle $32\,g$ de méthane (2 mol). Calculer la masse de dioxygène consommée et la masse de CO₂ produite.
3. Quelle masse d'air (à 21 % de O₂ en masse) faut-il au minimum ?

**Solution.**

1. C : 1 = 1 ; H : 4 = 4 ; O : 4 = 4 ✓.
2. 2 mol de CH₄ (32 g) réagissent avec 4 mol de O₂ : $m_{O_2} = 4 \times 32 = 128\,g$. Produits : 2 mol de CO₂, soit $2 \times 44 = 88\,g$, et 4 mol d'eau, $4 \times 18 = 72\,g$. Vérification : $32 + 128 = 160\,g = 88 + 72$ ✓.
3. Masse d'air minimale : $\dfrac{128}{0{,}21} \approx 610\,g$ d'air.

::: demonstration

**Données.** Équation bilan, $n_{CH_4} = 2\,mol$, $M$ des espèces, 21 % de O₂ dans l'air.

**On cherche.** $m_{O_2}$, $m_{CO_2}$, masse d'air.

**Raisonnement.** Les coefficients de l'équation donnent les rapports de quantités de matière : $n_{O_2} = 2\,n_{CH_4}$ et $n_{CO_2} = n_{CH_4}$. Donc $m_{O_2} = 2\,n_{CH_4}\,M_{O_2}$, $m_{CO_2} = n_{CH_4}\,M_{CO_2}$. L'air fournit 21 % de sa masse en O₂ : $m_{air} = \dfrac{m_{O_2}}{0{,}21}$.

**Conclusion.** $m_{O_2} = 2\,n_{CH_4} M_{O_2}$, $m_{air} = \dfrac{m_{O_2}}{0{,}21}$ ✓ (homogène en g).

:::

```python run
n = 2
M = {"CH4": 16, "O2": 32, "CO2": 44, "H2O": 18}
m_O2 = 2 * n * M["O2"]
m_CO2 = n * M["CO2"]
m_air = m_O2 / 0.21
print(f"pour {n} mol CH4 ({n*M['CH4']} g) : O2 = {m_O2} g, CO2 = {m_CO2} g, air min = {m_air:.0f} g")
print("bilan :", n*M["CH4"] + m_O2, "=", m_CO2 + 2*n*M["H2O"])
```

![Schéma du four : CH₄ + O₂ entrent, CO₂ + H₂O sortent ; bilan 32 + 128 = 88 + 72 = 160 g](img/reaction-ex4-four.svg)

**Sur le graphe.** Les flèches d'entrée totalisent 160 g, les flèches de sortie aussi : la masse se conserve à travers le four.

## Exercice 5 — Équilibrage général en lettres (×5, synthèse)

Équilibrer en lettres : $a\,\text{N}_2 + b\,\text{H}_2 \rightarrow c\,\text{NH}_3$ (synthèse de l'ammoniac).

1. Écrire les trois équations de conservation (N, H).
2. Trouver les plus petits coefficients entiers $(a, b, c)$.
3. Application : quelle masse de NH₃ produit-on à partir de 28 g de N₂ ? ($M(\text{N}_2) = 28\,g/mol$, $M(\text{H}_2) = 2\,g/mol$, $M(\text{NH}_3) = 17\,g/mol$.)

**Solution.**

1. Azote : $2a = c$ ; hydrogène : $2b = 3c$.
2. Avec $a = 1$ : $c = 2$ et $b = 3$. Équation : $\text{N}_2 + 3\,\text{H}_2 \rightarrow 2\,\text{NH}_3$ ✓ (2 N, 6 H des deux côtés).
3. 28 g de N₂ = 1 mol, donc 2 mol de NH₃ : $m = 2 \times 17 = 34\,g$.

::: demonstration

**Théorème.** L'équation $a\,\text{N}_2 + b\,\text{H}_2 \rightarrow c\,\text{NH}_3$ est équilibrée pour $(a, b, c) = (1, 3, 2)$.

**Démonstration.** Conservation de N : $2a = c$. Conservation de H : $2b = 3c$. En posant $a = 1$, on obtient $c = 2$ puis $b = 3$. C'est la plus petite solution entière (a, b, c premiers entre eux). La masse produite découle des rapports de l'équation : $n_{NH_3} = 2\,n_{N_2}$, donc $m_{NH_3} = 2\,n_{N_2}\,M_{NH_3}$.

**Conclusion.** $\text{N}_2 + 3\,\text{H}_2 \rightarrow 2\,\text{NH}_3$ ; $m_{NH_3} = 2\,\dfrac{m_{N_2}}{M_{N_2}}\,M_{NH_3}$ ✓.

:::

```python run
m_N2 = 28
M = {"N2": 28, "H2": 2, "NH3": 17}
n_N2 = m_N2 / M["N2"]
m_NH3 = 2 * n_N2 * M["NH3"]
print(f"{m_N2} g N2 = {n_N2} mol -> NH3 = 2 × {n_N2} × {M['NH3']} = {m_NH3} g")
```

# Ce qu'il faut retenir

- Transformation chimique : **réactifs → produits**, les atomes se réarrangent.
- **Conservation des atomes** → **conservation de la masse** (loi de Lavoisier, système fermé) :
  - $\boldsymbol{m_{r\acute{e}actifs\ total} = m_{produits\ total}}$
- **Équation bilan** : coefficients devant les formules pour équilibrer chaque élément ; les indices ne changent jamais.
- Exemple : $\boldsymbol{\text{CH}_4 + 2\,\text{O}_2 \rightarrow \text{CO}_2 + 2\,\text{H}_2\text{O}}$.
- Quantité de matière : $n$ en mol (unité SI), masse molaire $M$ (g/mol), $\boldsymbol{m = n \times M}$.
- Image mentale : une balance qui reste horizontale, avec des molécules qui changent de partenaires.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Vérifier qu'une équation est équilibrée | compter les atomes de chaque élément | Exercice 1 |
| Équilibrer une équation | coefficients devant, jamais dans les formules | Exercice 2 |
| Masse produite dans une réaction | conservation de la masse (système fermé) | Exercice 3 |
| Quantités de matière | $m = n \times M$ + coefficients de l'équation | Exercices 4-5 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI (dont la mole)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — réaction chimique, conservation de la masse, 3e](https://www.youtube.com/results?search_query=r%C3%A9action+chimique+conservation+masse+3%C3%A8me+cours)
- [YouTube — équilibrer une équation bilan](https://www.youtube.com/results?search_query=%C3%A9quilibrer+%C3%A9quation+bilan+chimie+3%C3%A8me)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
