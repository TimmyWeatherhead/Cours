---
titre: Radians et cercle trigonométrique : le point tournant
niveau: intermediaire
tags: [premiere, radians, cercle trigonométrique, vitesse angulaire, formules]
ordre: 2
resume: L'angle devient une longueur (radians), le triangle devient un point qui tourne — cos et sin deviennent des fonctions, et les angles dépassent 90°.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [cos, sin, tan du triangle rectangle](trigonometrie-triangle.md) · **Sert à** : [changement de base par complexes](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (Tle, fil 2+3) → engrenages, vibrations, Bézier (BUT)

# Ce que la notion représente

Au lieu d'un triangle figé, on fait **tourner un point** sur un cercle de rayon 1. Le cosinus et le sinus deviennent les **projections** de ce point : ce sont désormais des **fonctions**, définies pour tout angle — y compris au-delà de 90°.

```mermaid
flowchart LR
    C["Cercle de rayon 1"] --> P["Point M tournant,<br/>angle θ depuis l'axe horizontal"]
    P --> Q["cos θ = projection horizontale<br/>sin θ = projection verticale<br/>toujours : cos² + sin² = 1"]
    R["θ décrit aussi l'arc parcouru :<br/>1 rad = l'arc de longueur 1 sur le cercle unité"]
```

> **À retenir** : en radians, **l'angle est une longueur d'arc** — c'est pourquoi il n'a pas d'unité et pourquoi les formules de la mécanique (v = r·ω) deviennent simples. Le triangle rectangle ne voyait que 0° à 90° ; le point tournant voit tout le tour, et plus.

# La formule

$$\theta = \frac{\ell}{r} \ (\text{rad}) \qquad \pi \text{ rad} = 180° \qquad 2\pi \text{ rad} = 360° \qquad v = r\,\omega \quad (\omega \text{ en rad/s})$$

$$\cos^2\theta + \sin^2\theta = 1 \qquad \cos(-\theta) = \cos\theta \qquad \sin(-\theta) = -\sin\theta \qquad \cos(\theta + \pi) = -\cos\theta$$

**Formules d'addition** (le pont vers les complexes) :

$$\cos(a + b) = \cos a \cos b - \sin a \sin b \qquad \sin(a + b) = \sin a \cos b + \cos a \sin b$$

| Notion | Signification | Exemple GMP |
|---|---|---|
| radian | angle = longueur d'arc / rayon | l'unité officielle de la mécanique |
| $\omega$ (rad/s) | vitesse angulaire | 3000 tr/min = 100π rad/s |
| $v = r\,\omega$ | vitesse de coupe au rayon $r$ | vitesse périphérique d'une fraise |
| $\cos^2 + \sin^2 = 1$ | le point reste sur le cercle | la longueur du bras ne change pas |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["cos, sin, tan du<br/>triangle (3ème)"] --> N["Radians et point<br/>tournant (1ère)"] --> E1["Complexes eⁱᶿ :<br/>tourner en 1 nombre (Tle)"]
    N --> E2["Transmissions et<br/>vibrations (BUT)"]
    N --> E3["Courbes de Bézier :<br/>angles et paramètres"]
```

Le triangle rectangle donnait des **rapports** figés ; le point tournant donne des **fonctions périodiques** — le langage de tout ce qui tourne et vibre. Et la formule d'addition $\cos(a+b)$ prépare la propriété reine du maillon suivant : $e^{i\theta} \cdot e^{i\varphi} = e^{i(\theta + \varphi)}$, qui fera des complexes l'outil des rotations. Les deux fils (2 et 3) convergent ici.

# Exemple travaillé

Une broche tourne à 3000 tr/min, l'outil a un diamètre de 20 mm.

1. **Vitesse angulaire** : $\omega = 3000 \times \dfrac{2\pi}{60} = 100\pi \approx 314$ rad/s.
2. **Vitesse de coupe** au rayon 10 mm : $v = r\,\omega = 0{,}010 \times 314 \approx 3{,}14$ m/s ≈ 188 m/min.
3. **Sens de la lecture** : tr/min → rad/s, il faut passer par $2\pi$ rad par tour et 60 s par minute — la conversion la plus courante (et la plus ratée) de l'usinage.

# Pièges classiques

> **Piège classique** : oublier le mode radian de la calculatrice. $\cos(30)$ en mode radian ne vaut **pas** $\cos 30°$ (0,87), mais ≈ 0,15. Avant tout calcul : vérifier le mode (DEG/RAD) — ou tout convertir en radians par convention mécanique.

> **Piège n°2** : confondre tr/min et rad/s. $\omega = 3000$ rad/s pour une broche à 3000 tr/min est faux d'un facteur $2\pi$ : la conversion est $\omega = \dfrac{N \times 2\pi}{60}$.

> **Piège n°3** : appliquer $\cos^2 + \sin^2 = 1$ à des angles différents. $\cos^2 a + \sin^2 b \ne 1$ en général : l'identité n'est vraie que pour le **même** angle — c'est la projection d'un seul point du cercle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Conversions d'angles

Convertir : 90° en radians ; $\frac{5\pi}{6}$ rad en degrés ; 0,75 tour en radians.

**Solution**

1. $90° = \dfrac{\pi}{2}$ rad ≈ 1,571 rad.
2. $\frac{5\pi}{6} = \frac{5 \times 180°}{6} = 150°$.
3. 1 tour = $2\pi$ rad, donc 0,75 tour = $1{,}5\pi \approx 4{,}71$ rad.

## Exercice 2 — Transmission par poulies (exercice pivot : entraînement)

**Énoncé.** Un moteur tourne à 1450 tr/min. Sa poulie motrice a un diamètre de 80 mm ; la poulie réceptrice de la broche, 200 mm.

1. Vitesse angulaire du moteur en rad/s.
2. Vitesse linéaire de la courroie (elle vaut la vitesse périphérique des poulies : $v = r\,\omega$).
3. Vitesse de rotation de la broche. Comment appelle-t-on le rapport $\frac{N_{\text{broche}}}{N_{\text{moteur}}}$ ?

**Solution**

1. $\omega_m = \dfrac{1450 \times 2\pi}{60} \approx 151{,}8$ rad/s.
2. $v = 0{,}040 \times 151{,}8 \approx 6{,}07$ m/s.
3. La broche a le même $v$ au rayon 0,10 m : $\omega_b = \frac{6{,}07}{0{,}10} = 60{,}7$ rad/s, soit $N_b = \frac{60{,}7 \times 60}{2\pi} \approx 580$ tr/min. Le rapport $\frac{580}{1450} = \frac{80}{200} = \frac{D_m}{D_b} = 0{,}4$ est le **rapport de transmission** $r$ ; son inverse, $1/r = 2{,}5$, est le **rapport de réduction**. La grosse poulie réduit la vitesse (et multiplie le couple) — c'est le maillon qui mène aux engrenages et aux rapports de réduction du BUT.

# Ce qu'il faut retenir

- Radian = angle mesuré par une longueur d'arc : $\pi$ rad = 180°, 1 tour = $2\pi$ rad.
- Le point tournant : $\cos\theta$ et $\sin\theta$ = projections, valables pour tout angle.
- $\cos^2\theta + \sin^2\theta = 1$ ; formules d'addition → complexes.
- $v = r\,\omega$ : la formule de la vitesse de coupe.
- Image mentale : le rayon qui balaie le cercle, cos = ombre horizontale, sin = ombre verticale.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir degrés ↔ radians | ×π/180 ou ×180/π | Exercice 1 |
| Convertir tr/min → rad/s | $\omega = \frac{N \cdot 2\pi}{60}$ | Exemple travaillé |
| Vitesse de coupe | $v = r\,\omega$ | Exemple travaillé |
| Calculer un rapport de transmission | $r = N_{\text{sortie}} / N_{\text{entrée}} = D_{\text{motrice}} / D_{\text{réceptrice}}$ | Exercice 2 |
| Simplifier avec le cercle | $\cos^2\theta + \sin^2\theta = 1$ | La formule |

# Ressources et liens

- [Yvan Monka — Radians et cercle trigonométrique](https://www.youtube.com/results?search_query=yvan+monka+radians+cercle+trigonom%C3%A9trique+premi%C3%A8re)
- [Yvan Monka — Formules d'addition](https://www.youtube.com/results?search_query=yvan+monka+formules+addition+trigonom%C3%A9triques)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
