---
titre: Le théorème de Pythagore : vérifier un angle droit
niveau: debutant
tags: [3eme, pythagore, géométrie, contrôle, équerrage]
ordre: 1
resume: Le théorème direct et sa réciproque, visualisés par les trois carrés, appliqués au contrôle d'équerrage par la méthode 3-4-5.
---

> **Fil rouge** : 2 (géométrie & vecteurs) · **Vient de** : carrés et racines carrées · **Sert à** : repères et coordonnées → produit scalaire → torseurs (BUT GMP)

# Ce que le théorème représente

Un triangle rectangle, et les trois **carrés construits sur ses côtés** : le grand carré a exactement la même aire que les deux petits réunis.

```mermaid
flowchart LR
    T["Triangle ABC<br/>rectangle en A"] --- C1["carré sur AB<br/>aire = AB²"]
    T --- C2["carré sur AC<br/>aire = AC²"]
    T --- C3["carré sur BC (hypoténuse)<br/>aire = BC²"]
    E["Égalité des aires :<br/>BC² = AB² + AC²"]
    C1 --- E
    C2 --- E
    C3 --- E
```

> **À retenir** : le carré du grand côté compte autant que les deux autres carrés ensemble — mais ce n'est vrai **que si l'angle est droit**.

# La formule

**Théorème direct** (le triangle est rectangle en $A$) :

$$BC^2 = AB^2 + AC^2$$

**Réciproque** (si l'égalité est vérifiée, alors le triangle est rectangle en $A$) :

$$\text{Si } BC^2 = AB^2 + AC^2, \text{ alors } \hat{A} = 90°$$

| Symbole | Signification | Remarque |
|---|---|---|
| $BC$ | l'hypoténuse | côté opposé à l'angle droit, le plus long |
| $AB$, $AC$ | les deux côtés de l'angle droit | |
| $BC^2$ | l'aire du grand carré | à comparer à $AB^2 + AC^2$ |

Le théorème et sa réciproque font la même chose dans un sens et dans l'autre : le théorème *utilise* un angle droit pour calculer une longueur ; la réciproque *détecte* un angle droit à partir des seules longueurs.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Carrés et<br/>racines carrées"] --> N["Pythagore"] --> E1["Repères :<br/>distance AB = √((xB−xA)² + (yB−yA)²)"]
    N --> E2["Produit scalaire<br/>(1ère)"]
    E1 --> E3["Torseurs et statique<br/>(BUT GMP)"]
```

En 3ème, Pythagore sert à **contrôler des dimensions et des angles** — c'est déjà un outil de métrologie. Au lycée, il devient la formule de la distance dans un repère. En BUT GMP, il est caché partout : norme d'un vecteur effort, contrôle d'équerrage, diagonales de contrôle.

# Exemple travaillé

Un triangle a pour côtés $AB = 5$ cm, $AC = 12$ cm, $BC = 13$ cm. Est-il rectangle ?

$$AB^2 + AC^2 = 5^2 + 12^2 = 25 + 144 = 169 \qquad BC^2 = 13^2 = 169$$

Les deux membres sont égaux : d'après la **réciproque**, le triangle est rectangle en $A$.

# Pièges classiques

> **Piège classique** : écrire le théorème avec le mauvais côté au carré. Le théorème ne s'écrit que **côté² + côté² = hypoténuse²** : l'hypoténuse est le côté **opposé à l'angle droit** (le plus long). Si $BC$ est l'hypoténuse, écrire $AB^2 + BC^2 = AC^2$ est faux.

> **Piège n°2** : confondre théorème et réciproque. Calculer $BC^2$ avec le théorème suppose que le triangle **est** rectangle ; prouver qu'il l'est exige la **réciproque**. Dans un exercice, écrire la phrase : « D'après la réciproque du théorème de Pythagore… ».

> **Piège n°3** : comparer $BC^2$ à $AB + AC$ au lieu de $AB^2 + AC^2$. Tout se passe **au carré** : on compare des aires, jamais des longueurs.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Triangle rectangle ? (théorème et réciproque)

Un triangle a pour côtés 8 cm, 15 cm et 17 cm. Est-il rectangle ? Et pour 6 cm, 7 cm, 10 cm ?

**Solution**

- $8^2 + 15^2 = 64 + 225 = 289 = 17^2$ ✓ : d'après la réciproque, le triangle est rectangle (en le sommet opposé au côté de 17 cm).
- $6^2 + 7^2 = 36 + 49 = 85 \ne 10^2 = 100$ : le triangle n'est pas rectangle.

## Exercice 2 — La méthode 3-4-5 (exercice pivot : contrôle d'équerrage)

**Énoncé.** Un monteur doit vérifier qu'un plateau est d'équerre par rapport à un montant. Il marque un point A sur le coin, un point B à 30 cm sur le montant, un point C à 40 cm sur le plateau, et mesure BC.

1. Quelle valeur de BC doit-il lire si l'angle est droit ?
2. Il mesure $BC = 51$ cm. L'angle est-il droit ? S'il mesure $BC = 50$ cm ?
3. Pourquoi cette méthode est-elle utilisée sur les chantiers et en atelier ?

**Solution**

1. Triangle rectangle en A avec $AB = 30$, $AC = 40$ : $BC = \sqrt{30^2 + 40^2} = \sqrt{900 + 1600} = \sqrt{2500} = 50$ cm.
2. À 51 cm : $51^2 = 2601 \ne 2500$, l'angle n'est **pas** droit : $BC^2 > AB^2 + AC^2$, l'angle en A est un peu plus ouvert qu'un angle droit (obtus). À 50 cm : l'égalité est vérifiée, l'angle est droit.
3. Parce qu'un mètre ruban mesure des longueurs avec beaucoup plus de précision qu'un angle : on remplace le contrôle d'un angle par le contrôle d'une distance. C'est la base du contrôle géométrique en atelier.

## Exercice 3 — Diagonale de contrôle

Une plaque rectangulaire de 600 mm × 250 mm doit être contrôlée. Quelle diagonale doit-on mesurer pour valider la rectangularité ? La plaque mesure 640 mm en diagonale : qu'en conclure ?

**Solution**

1. $d = \sqrt{600^2 + 250^2} = \sqrt{360000 + 62500} = \sqrt{422500} = 650$ mm.
2. 640 mm ≠ 650 mm : les angles ne sont pas droits, la plaque n'est pas rectangulaire. En atelier, on mesure aussi la seconde diagonale : dans un rectangle, les deux diagonales sont égales.

# Ce qu'il faut retenir

- $BC^2 = AB^2 + AC^2$ uniquement dans un triangle **rectangle**, avec $BC$ l'hypoténuse.
- La **réciproque** permet de *prouver* un angle droit à partir des seules longueurs.
- Schéma mental : trois carrés, le grand = la somme des deux petits.
- En GMP : contrôle d'équerrage (méthode 3-4-5), distances dans les repères machines.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer l'hypoténuse | $BC = \sqrt{AB^2 + AC^2}$ | La formule |
| Calculer un côté de l'angle droit | $AB = \sqrt{BC^2 - AC^2}$ | La formule |
| Prouver un angle droit | réciproque : vérifier $BC^2 = AB^2 + AC^2$ | La formule |
| Contrôler un équerrage en atelier | méthode 3-4-5 : mesurer la diagonale | Exercice 2 |
| Contrôler la rectangularité d'une plaque | mesurer les deux diagonales | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Théorème de Pythagore (3ème)](https://www.youtube.com/results?search_query=yvan+monka+th%C3%A9or%C3%A8me+de+pythagore+3%C3%A8me)
- [Yvan Monka — Réciproque du théorème de Pythagore](https://www.youtube.com/results?search_query=yvan+monka+r%C3%A9ciproque+pythagore)
- [Khan Academy FR — Le théorème de Pythagore](https://fr.khanacademy.org/math/4eme#theoreme-de-pythagore)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
