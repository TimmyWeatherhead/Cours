---
titre: Trigonométrie du triangle rectangle : cos, sin, tan
niveau: debutant
tags: [3eme, cosinus, sinus, tangente, angle, projection]
ordre: 1
resume: Décomposer un effort incliné ou un mouvement oblique — cos, sin et tan sur le triangle rectangle, première machine à projeter.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) (fil 2) · **Sert à** : radians et cercle trigonométrique (1ère) → complexes (Tle) → transmissions et vibrations (BUT) · sert aussi au [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2)

# Ce que la notion représente

Un effort incliné se **décompose** : une partie le long du déplacement, une partie perpendiculaire. Cos, sin et tan sont les rapports qui font ce découpage.

```mermaid
flowchart TB
    T["Triangle rectangle en B"] --> L["hypoténuse = côté opposé à l'angle droit (le plus long)"]
    T --> M["adjacent à l'angle A = côté qui touche A sans être l'hypoténuse"]
    T --> N["opposé à l'angle A = le côté qui ne touche pas A"]
    D["cos A = adjacent / hypoténuse<br/>sin A = opposé / hypoténuse<br/>tan A = opposé / adjacent"]
    L --- D
    M --- D
    N --- D
```

> **À retenir** : le **cosinus** mesure "ce qui va dans la bonne direction", le **sinus** "ce qui va de côté". Un effort incliné de 30° ne pousse qu'à 87 % dans sa direction (cos 30° ≈ 0,87).

# La formule

$$\cos\hat{A} = \frac{\text{adjacent}}{\text{hypoténuse}} \qquad \sin\hat{A} = \frac{\text{opposé}}{\text{hypoténuse}} \qquad \tan\hat{A} = \frac{\text{opposé}}{\text{adjacent}} \qquad (\tan = \frac{\sin}{\cos})$$

| Rapport | Ce qu'il donne | Exemple GMP |
|---|---|---|
| $\cos\hat{A}$ | composante **le long** de la direction visée | effort utile d'un vérin incliné |
| $\sin\hat{A}$ | composante **perpendiculaire** | effort d'écartement à reprendre par le guidage |
| $\tan\hat{A}$ | pente : rapport hauteur/avancée | pentes de chanfrein, angles de filet |

Valeurs à connaître : $\cos 30° = \frac{\sqrt{3}}{2} \approx 0{,}87$ ; $\cos 45° \approx 0{,}71$ ; $\cos 60° = 0{,}5$ ; et $\sin$ des mêmes angles en ordre inverse.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Pythagore : longueurs et<br/>angle droit (fil 2)"] --> N["cos, sin, tan sur le<br/>triangle rectangle"] --> E1["Radians et cercle<br/>trigonométrique (1ère)"]
    N --> E2["Produit scalaire :<br/>cos θ factorisé (1ère, fil 2)"]
    E1 --> E3["Complexes, transmissions,<br/>vibrations (BUT)"]
```

Pythagore comparait des **longueurs** ; la trigonométrie introduit **l'angle** comme donnée de première classe. C'est la première machine à projeter — celle que le produit scalaire (fil 2) généralisera en $\cos\theta$ entre deux vecteurs quelconques, et que le cercle trigonométrique étendra aux angles de plus de 90°.

# Exemple travaillé

Un effort de 500 N est exercé sur une poignée inclinée de 30° par rapport à l'horizontale.

1. **Composante horizontale** (le long du sol) : $500 \cos 30° \approx 433$ N.
2. **Composante verticale** (qui soulève) : $500 \sin 30° = 250$ N.
3. **Vérification par Pythagore** : $\sqrt{433^2 + 250^2} \approx \sqrt{187\,489 + 62\,500} \approx \sqrt{249\,989} \approx 500$ ✓.

# Pièges classiques

> **Piège classique** : confondre adjacent et opposé. Tout dépend de **quel angle** on regarde : le côté adjacent à $\hat{A}$ est l'opposé de $\hat{C}$. Écrire d'abord les trois côtés nommés **pour l'angle choisi** avant d'appliquer un rapport.

> **Piège n°2** : donner le résultat de cos en "valeur d'angle". $\cos 30° \approx 0{,}87$ est un **rapport sans unité** — pas un angle. Inversement, pour retrouver l'angle, utiliser $\arccos$ : $\arccos(0{,}87) \approx 30°$.

> **Piège n°3** : inverser sin et cos aux bornes. À $0°$ : $\cos = 1$ (tout est dans la direction), $\sin = 0$ (rien de côté). Se tester sur les bornes évite 90 % des inversions.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Pente d'une fraisure

Une fraisure (logement conique d'une vis à tête fraisée) a un demi-angle de 45° et une profondeur de 3 mm. De combien s'élargit-il en surface ? Et si le demi-angle était de 30° ?

**Solution**

1. À 45° : $\tan 45° = 1$, l'élargissement = la profondeur : **3 mm** de chaque côté.
2. À 30° : élargissement = $3 \times \tan 30° \approx 3 \times 0{,}577 \approx 1{,}73$ mm de chaque côté. (La tangente est exactement le rapport "écart pris / profondeur descendue" d'une pente.)

## Exercice 2 — Effort sur un banc d'essai incliné (exercice pivot : instrumentation)

**Énoncé.** Un banc d'essai incliné à 20° reçoit un poids de 200 N (vertical) sur un chariot qui doit être retenu par un vérin **parallèle au plan incliné**.

1. Composante du poids **le long du plan** (à retenir par le vérin) ?
2. Composante **perpendiculaire au plan** (pressant sur les roulements) ?
3. Le vérin peut développer 100 N : suffisant ? Et si l'inclinaison passait à 30° ?

**Solution**

1. La composante le long du plan d'un poids vertical est $P \sin\alpha = 200 \sin 20° \approx 68{,}4$ N.
2. La composante perpendiculaire est $P \cos\alpha = 200 \cos 20° \approx 187{,}9$ N.
3. À 20° : 68,4 N < 100 N ✓. À 30° : $200 \sin 30° = 100$ N — **exactement la limite, aucune marge** : le vérin est sous-dimensionné pour 30° (il faut viser 1,5 à 2× la charge utile). **Le choix d'un actionneur se fait sur la composante sin, le choix des roulements sur la composante cos** : la décomposition trigonométrique pilote les deux spécifications.

# Ce qu'il faut retenir

- $\cos = \frac{\text{adjacent}}{\text{hypoténuse}}$, $\sin = \frac{\text{opposé}}{\text{hypoténuse}}$, $\tan = \frac{\text{opposé}}{\text{adjacent}}$.
- Décomposer un effort : le long du déplacement (cos) et perpendiculairement (sin).
- Bornes de contrôle : à 0°, cos = 1 et sin = 0.
- Image mentale : le triangle rectangle posé sur l'effort, côtés nommés pour l'angle choisi.
- En GMP : efforts inclinés, pentes et chanfreins, angles d'outils.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décomposer un effort incliné | $F\cos\theta$ (le long) et $F\sin\theta$ (perpendiculaire) | Exemple travaillé |
| Calculer une pente | $\tan\alpha = \frac{\text{écart}}{\text{profondeur}}$ | Exercice 1 |
| Retrouver un angle | $\arccos$, $\arcsin$ ou $\arctan$ | Pièges classiques |
| Dimensionner un actionneur | composante le long du mouvement × marge | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Cosinus, sinus, tangente (3ème)](https://www.youtube.com/results?search_query=yvan+monka+cosinus+sinus+tangente+3%C3%A8me)
- [Ilemaths — exercices de trigonométrie](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
