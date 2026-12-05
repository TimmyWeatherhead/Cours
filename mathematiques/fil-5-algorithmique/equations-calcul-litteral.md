---
titre: Équations et calcul littéral : inverser les formules
niveau: debutant
tags: [3eme, équations, calcul littéral, inverse de formule, vitesse]
ordre: 1
resume: Une formule est une machine à double sens : on apprend à la remonter à l'envers, c'est le geste fondateur de l'algorithmique.
---

> **Fil rouge 5 (algorithmique & résolution)** · **Point de départ du fil** · **Sert à** : [boucles et organigrammes](algorithmique-boucles.md) (2nde), [dichotomie](dichotomie.md) (Tle), [moindres carrés](moindres-carres.md) (BUT)

# Ce que la notion représente

Une formule se lit dans les deux sens. Dans un sens, elle **calcule** ; dans l'autre, elle **se résout**. Résoudre, c'est remonter le film du calcul à l'envers, en défaisant une opération à la fois.

```mermaid
flowchart LR
    D["Données (D, N)"] -->|"Vc = π·D·N / 1000<br/>calcule en avant"| R["Résultat Vc"]
    R -->|"je connais Vc : je remonte<br/>en défaisant les opérations"| D
    K["Méthode : défaire les opérations<br/>dans l'ordre inverse"]
```

> **À retenir** : la résolution n'est pas une recette magique, c'est le **parcours inverse** du calcul. Ce geste — "je connais le résultat, je cherche l'entrée" — est exactement ce qu'un algorithme fera à grande échelle avec la dichotomie au lycée.

# La formule

Pour une équation du type $ax + b = c$ :

$$ax + b = c \;\Longleftrightarrow\; ax = c - b \;\Longleftrightarrow\; x = \frac{c-b}{a}$$

**Règle d'or** : chaque opération faite sur un côté doit être faite sur l'autre. On défait dans l'**ordre inverse** des opérations (d'abord − b, puis ÷ a).

| Je connais | Je cherche | Je fais |
|---|---|---|
| N et D | Vc | calcul direct |
| Vc et D | N | $N = \dfrac{V_c \times 1000}{\pi D}$ |
| Vc et N | D | $D = \dfrac{V_c \times 1000}{\pi N}$ |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Proportionnalité et<br/>produit en croix (fil 1, 3ème)"] --> N["Inverser les formules<br/>(3ème)"] --> B["Boucles : tester<br/>des valeurs (2nde)"]
    B --> D["Dichotomie : inverser<br/>par essais (Tle)"]
    D --> M["Moindres carrés : inverser<br/>par ajustement (BUT)"]
```

Le fil 1 donnait la proportionnalité — la formule la plus simple. Ici on l'inverse. Puis quand l'inversion exacte devient impossible (équation non inversible à la main), l'algorithme prend le relais : au lieu de défaire, **essayer** des valeurs et se rapprocher. C'est le même besoin, résolu par des moyens de plus en plus puissants.

# Exemple travaillé

**Vitesse de coupe en tournage.** La formule usine est $V_c = \dfrac{\pi \times D \times N}{1000}$ (Vc en m/min, D en mm, N en tr/min).

Un acier exige $V_c = 180$ m/min ; le mandrin tourne à $N = 1200$ tr/min. Quel diamètre faut-il dresser ?

1. Je remonte : $180 = \dfrac{\pi D \times 1200}{1000}$.
2. $180 \times 1000 = \pi D \times 1200$ → $180\,000 = 3770\,D$.
3. $D = \dfrac{180\,000}{3770} \approx 47{,}7$ mm.
4. **Vérification** : $\dfrac{\pi \times 47{,}7 \times 1200}{1000} \approx 179{,}9$ ✓. Le parcours inverse est exact.

# Pièges classiques

> **Piège classique** : inverser dans le mauvais ordre. Dans $2x + 5 = 13$, diviser par 2 **avant** de soustraire 5 donne $x + 5 = 6{,}5$ — faux. On défait **d'abord la somme** (−5), **ensuite** le produit (÷2) : ordre inverse des opérations.

> **Piège n°2** : oublier de faire l'opération des deux côtés. Écrire $ax = c - b$ en ne retirant b qu'à gauche : l'égalité est détruite. L'équation est une balance.

> **Piège n°3** : erreurs d'unités en remontant. $V_c$ en m/min et D en mm : le facteur 1000 de la formule fait le pont. En inversant, le facteur 1000 change de côté et de rôle — le vérifier par un calcul direct (étape 4 de l'exemple).

# Exercices corrigés

## Exercice 1 — Équations simples

Résoudre : a) $3x - 7 = 14$ ; b) $\dfrac{x}{4} + 2 = 9$ ; c) $5(x + 3) = 40$.

**Solution**

a) $3x = 21$, $x = 7$. b) $\dfrac{x}{4} = 7$, $x = 28$. c) $x + 3 = 8$, $x = 5$ (on divise d'abord les deux côtés par 5 : défait la parenthèse sans la développer).

## Exercice 2 — Fréquence de broche (exercice pivot)

**Énoncé.** On fraise de l'aluminium avec une fraise de 12 mm ; le fabricant impose $V_c = 250$ m/min.

1. Calculer N pour D = 12 mm.
2. La fraise, réaffûtée, ne mesure plus que D = 11 mm. Recalculer N. Que remarque-t-on ?

**Solution**

1. $N = \dfrac{250 \times 1000}{\pi \times 12} \approx 6631$ tr/min.
2. $N = \dfrac{250\,000}{\pi \times 11} \approx 7234$ tr/min. Le diamètre a baissé de 8 %, mais la vitesse a dû monter de 9 % : la relation est **inverse** (N et D) pour une Vc imposée. En tournage, où le diamètre change à chaque passe, la commande numérique peut recalculer N en continu pour garder la même Vc (mode « vitesse de coupe constante »).

## Exercice 3 — Remonter une chaîne de formules

**Énoncé.** Un ressort suit $F = k \cdot x$ avec k = 25 N/mm. On mesure F = 180 N.

1. Quel allongement x ?
2. Si x est lui-même relié au débattement total par $x = \dfrac{d}{4}$, quel débattement d ?

**Solution**

1. $x = F/k = 180/25 = 7{,}2$ mm. 2. $d = 4x = 28{,}8$ mm. On a inversé deux formules en chaîne — le schéma du parcours inverse s'applique à chaque étage.

# Ce qu'il faut retenir

- Résoudre = défaire le calcul, opération par opération, **ordre inverse**.
- Règle d'or : toute opération des deux côtés (la balance).
- Vérifier en recalculant en avant : c'est gratuit et il ne ment pas.
- Image mentale : le film du calcul rembobiné.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Résoudre $ax + b = c$ | $x = \frac{c-b}{a}$ | La formule |
| Trouver N à Vc imposée | $N = \frac{V_c \cdot 1000}{\pi D}$ | Exercice 2 |
| Enchaîner des inversions | inverser étage par étage | Exercice 3 |
| Vérifier une résolution | recalculer en avant | Exemple travaillé |

# Ressources et liens

- [Yvan Monka — Équations 3ème](https://www.youtube.com/results?search_query=yvan+monka+%C3%A9quations+3%C3%A8me)
- [Mathovore — Équations](https://www.mathovore.fr/equations-3eme.php)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
