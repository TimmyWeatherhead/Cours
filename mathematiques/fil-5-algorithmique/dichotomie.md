---
titre: Dichotomie : la boucle qui divise par deux
niveau: intermediaire
tags: [terminale, dichotomie, théorème des valeurs intermédiaires, racine, algorithme]
ordre: 3
resume: Quand l'équation refuse de s'inverser, la dichotomie coupe l'intervalle en deux à chaque tour : précision garantie, effort divisé à chaque étape.
---

> **Fil rouge 5 (algorithmique & résolution)** · **Vient de** : [boucles et organigrammes](algorithmique-boucles.md) · **Sert à** : [moindres carrés](moindres-carres.md) (BUT) ; cousine de [la continuité et limites](../fil-1-linearite/suites-limites.md) (fil 1)

# Ce que la notion représente

L'exercice 3 du chapitre précédent cherchait $\sqrt{10}$ par petits pas : il fallait beaucoup de tours pour être précis. La dichotomie fait mieux : **couper l'intervalle en deux**, regarder de quel côté est la solution, jeter l'autre moitié. Précision doublée à chaque tour.

```mermaid
flowchart TD
    I["Intervalle [a, b] connu<br/>f(a) et f(b) de signes opposés"] --> M["Milieu m = (a+b)/2"]
    M --> S{"f(a) et f(m)<br/>de signes opposés ?"}
    S -->|"oui"| L["La racine est dans [a, m]<br/>→ b ← m"]
    S -->|"non"| R["La racine est dans [m, b]<br/>→ a ← m"]
    L --> W["Intervalle divisé par 2<br/>recommencer jusqu'à la précision voulue"]
    R --> W
    W --> M
```

> **À retenir** : la dichotomie transforme la question "résoudre $f(x) = 0$" en une boucle de **tests de signe**. Elle garantit une précision de $\frac{b-a}{2^n}$ après n tours — c'est la récompense du théorème des valeurs intermédiaires rendue calculable.

# La formule

**Théorème des valeurs intermédiaires (TVI)** : si $f$ est continue sur $[a, b]$ et $f(a) \cdot f(b) < 0$, alors l'équation $f(x) = 0$ a **au moins une** solution dans $[a, b]$.

**Garantie de la dichotomie** après n tours :

$$b_n - a_n = \frac{b-a}{2^n} \qquad \text{précision visée } \varepsilon : \quad n \geq \log_2\!\left(\frac{b-a}{\varepsilon}\right)$$

| Tour | Largeur de l'intervalle (départ : 1) |
|---|---|
| 0 | 1 |
| 3 | 1/8 = 0,125 |
| 10 | 1/1024 ≈ 0,001 |
| 20 | 1/1 048 576 ≈ 10⁻⁶ |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Boucles : essais à<br/>pas fixe (2nde)"] --> N["Dichotomie : essais<br/>qui divisent par 2 (Tle)"] --> M["Moindres carrés : ajuster<br/>quand on ne peut pas résoudre (BUT)"]
    S["Limites et continuité<br/>(fil 1, Tle)"] --> N
```

La boucle à pas fixe (2nde) approchait en avançant toujours ; la dichotomie approche en **éliminant la moitié** de ce qui reste. Le fil 1 fournit le fondement théorique (continuité = pas de saut, donc la fonction ne peut pas passer de − à + sans couvrir 0). Au BUT, quand il n'y a **aucune** formule à inverser — juste des données bruitées — la méthode des moindres carrés prend le relais : on ne résout plus, on **ajuste**.

# Exemple travaillé

**Résoudre $x^3 - 20 = 0$** (quelle arête donne un cube de 20 cm³ ? On sait calculer $\sqrt[3]{20}$, ce qui permet de vérifier la méthode), précision 0,01.

$f(x) = x^3 - 20$ est continue, $f(2) = -12 < 0$, $f(3) = 7 > 0$ : racine dans [2, 3].

| Tour | a | b | m | f(m) | Action |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 2,5 | −4,375 | a ← 2,5 |
| 2 | 2,5 | 3 | 2,75 | +0,797 | b ← 2,75 |
| 3 | 2,5 | 2,75 | 2,625 | −1,912 | a ← 2,625 |
| 4 | 2,625 | 2,75 | 2,6875 | −0,589 | a ← 2,6875 |
| 5 | 2,6875 | 2,75 | 2,71875 | +0,096 | b ← 2,71875 |

Après 5 tours, l'intervalle [2,6875 ; 2,71875] a une largeur $\frac{1}{2^5} \approx 0{,}031$ ; après 7 tours, l'intervalle [2,7109 ; 2,7188] a une largeur de 0,0078 < 0,01 : **x ≈ 2,71** (la valeur exacte est $\sqrt[3]{20} \approx 2{,}7144$). En Python :

```python
def f(x):
    return x**3 - 20

a, b = 2.0, 3.0
while b - a > 0.01:
    m = (a + b) / 2
    if f(a) * f(m) <= 0:
        b = m
    else:
        a = m
print(a, b)    # 2.7109375 2.71875
```

# Pièges classiques

> **Piège classique** : appliquer le TVI sans vérifier la continuité. Une fonction qui saute peut passer de −12 à +7 sans jamais valoir 0. Sur une courbe discontinue (défaut de capteur, seuil de programmation), le test de signe peut tomber dans le vide.

> **Piège n°2** : croire que $f(a) \cdot f(b) < 0$ garantit **une** solution unique. Le TVI garantit au moins une solution ; il peut y en avoir trois (comme pour certaines cubiques). La dichotomie en trouvera une — pour toutes les avoir, couper d'abord l'intervalle en zones de signe.

> **Piège n°3** : comparer des nombres flottants avec `==`. Tester `f(m) == 0` échoue presque toujours en machine (arrondis). On teste le **signe** du produit `f(a)*f(m)` ou la **largeur** de l'intervalle — jamais l'égalité exacte.

# Exercices corrigés

## Exercice 1 — Combien de tours ?

**Énoncé.** Pour une précision de 0,001 sur un intervalle de longueur 1, combien de tours de dichotomie ? Et pour une précision de 0,000001 ?

**Solution**

$n \geq \log_2(1/0{,}001) = \log_2 1000 \approx 9{,}97$ → **10 tours**. Pour 10⁻⁶ : $\log_2 10^6 \approx 19{,}9$ → **20 tours**. Multiplier la précision par 1000 ne coûte que 10 tours : c'est la puissance du facteur 2.

## Exercice 2 — Débit de copeaux (exercice pivot)

**Énoncé.** Dans un modèle simplifié, le débit de copeaux en fraisage vaut $4x^3$ cm³/min, où $x$ est l'épaisseur de passe en mm. On cherche la passe qui donne un débit de 40 cm³/min, c'est-à-dire la solution de $V(x) = 4x^3 - 40 = 0$.

1. Montrer qu'une solution existe dans [2 ; 3].
2. Faire deux tours de dichotomie.
3. Interpréter pour le programmeur CN.

**Solution**

1. $V$ est continue (polynôme) ; $V(2) = -8 < 0$, $V(3) = 68 > 0$ → TVI : solution dans [2, 3].
2. m = 2,5 : $V(2,5) = 22{,}5 > 0$ → b ← 2,5, intervalle [2 ; 2,5]. m = 2,25 : $V(2{,}25) \approx 5{,}56 > 0$ → b ← 2,25, intervalle [2 ; 2,25].
3. La CN peut **itérer** pour trouver la passe qui donne le volume cible, sans formule inversée dans le programme : c'est le principe des calculs itératifs des logiciels de conditions de coupe.

## Exercice 3 — Comparer avec la boucle à pas fixe

**Énoncé.** Pour la même racine de $x^3 - 20$ sur [2 ; 3] avec précision 0,01, combien de tests faudrait-il à la boucle à pas fixe du chapitre précédent, avec un pas de 0,01 ? Combien à la dichotomie ?

**Solution**

Pas fixe : jusqu'à $(3-2)/0{,}01 = $ **100 tests** dans le pire cas (ici 72, puisque la racine est vers 2,71). Dichotomie : $n \geq \log_2(1/0{,}01) \approx 6{,}6$ → **7 tours**. Rapport 14 à 1 : chaque tour de dichotomie "vaut" environ 14 tests à pas fixe. La stratégie de recherche compte autant que la vitesse de la machine.

# Ce qu'il faut retenir

- TVI : signes opposés + continuité ⇒ solution existe.
- Dichotomie : couper en deux, tester le signe, jeter la mauvaise moitié.
- Précision garantie : $\frac{b-a}{2^n}$ ; n ≈ log₂((b−a)/ε).
- Ne jamais tester `f(m) == 0` : tester les signes.
- Image mentale : chercher un mot dans le dictionnaire — on ouvre au milieu, pas à la première page.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prouver qu'une solution existe | TVI : $f(a)f(b) < 0$ + continuité | La formule |
| Prévoir le nombre de tours | $n = \log_2\frac{b-a}{\varepsilon}$ | Exercice 1 |
| Programmer la recherche | boucle `while b-a > ε` | Exemple travaillé |
| Choisir une passe de coupe | itération dans la CN | Exercice 2 |
| Comparer les stratégies | dichotomie ÷ pas fixe = log₂ | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Théorème des valeurs intermédiaires](https://www.youtube.com/results?search_query=yvan+monka+th%C3%A9or%C3%A8me+des+valeurs+interm%C3%A9diaires)
- [Yvan Monka — Algorithme de dichotomie](https://www.youtube.com/results?search_query=yvan+monka+algorithme+dichotomie)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
