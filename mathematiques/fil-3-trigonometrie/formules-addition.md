---
titre: Formules d'addition : enchaîner deux rotations, additionner deux vibrations
niveau: intermediaire
tags: [terminale, formules d'addition, duplication, trigonométrie, vibrations, déphasage]
ordre: 3
resume: cos(a + b) et sin(a + b) vus comme deux rotations enchaînées, les formules de duplication, puis la somme de deux vibrations déphasées en une seule sinusoïde.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [radians et cercle trigonométrique](radians-cercle-trigo.md) · **Sert à** : [nombres complexes](nombres-complexes.md) (Tle), où ces formules deviennent $e^{ia} \cdot e^{ib} = e^{i(a+b)}$ → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

# Ce que la notion représente

Sur le cercle trigonométrique, un point tourne d'un angle $a$, puis encore d'un angle $b$. Il arrive au même endroit qu'après une seule rotation de $a + b$. Les formules d'addition disent comment calculer ses nouvelles projections ($\cos$ et $\sin$ de $a + b$) à partir des anciennes.

```mermaid
flowchart TB
    A["Départ<br/>(1 ; 0)"] -- "tourner de a" --> B["(cos a ; sin a)"]
    B -- "tourner de b" --> C["Arrivée<br/>cos(a+b)<br/>sin(a+b)"]
    A -. "une rotation de a + b" .-> C
```

> **À retenir** : $\cos(a + b)$ n'est **pas** $\cos a + \cos b$. Les angles s'additionnent, les cosinus non : il faut la formule, qui mélange les cos et les sin des deux angles.

# Les formules

**Addition et soustraction** :

$$\cos(a + b) = \cos a \cos b - \sin a \sin b \qquad \cos(a - b) = \cos a \cos b + \sin a \sin b$$

$$\sin(a + b) = \sin a \cos b + \cos a \sin b \qquad \sin(a - b) = \sin a \cos b - \cos a \sin b$$

**Duplication** (le cas $b = a$) :

$$\sin 2a = 2 \sin a \cos a \qquad \cos 2a = \cos^2 a - \sin^2 a = 2\cos^2 a - 1 = 1 - 2\sin^2 a$$

**Somme de deux sinusoïdes de même pulsation** (avec $R = \sqrt{A^2 + B^2}$, $\cos\varphi = \frac{A}{R}$, $\sin\varphi = \frac{B}{R}$) :

$$A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)$$

| Formule | Ce qu'elle fait | Exemple GMP |
|---|---|---|
| addition | valeurs exactes d'angles composés (15°, 75°…) | angles de cotation, pentes |
| duplication | passer de l'angle $a$ à $2a$ | bielle-manivelle, efforts sur une came |
| linéarisation $\cos^2 a = \frac{1 + \cos 2a}{2}$ | supprimer un carré | puissance moyenne d'un signal |
| somme de sinusoïdes | deux vibrations → une seule | amplitude réelle d'une machine |

Ces formules se voient en Terminale selon les options suivies, et reviennent au BUT avec les fonctions trigonométriques (F111) et les vibrations.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Cercle trigo<br/>(1ère)"] --> N["Formules<br/>d'addition (Tle)"]
    N --> E1["Complexes (Tle)<br/>eⁱᵃ · eⁱᵇ = eⁱ⁽ᵃ⁺ᵇ⁾"]
    N --> E2["Vibrations (BUT)<br/>sinusoïdes"]
    E1 --> E3["Rotations (fil 2)<br/>matrices R(a)"]
```

Le cercle trigonométrique donnait la position d'**un** point tournant. Les formules d'addition enchaînent **deux** rotations : c'est exactement ce que fera, en une seule multiplication, l'exponentielle complexe du maillon suivant. Et le produit de deux matrices de rotation $R(a)\,R(b) = R(a + b)$ ([matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md), fil 2) contient ces mêmes formules, case par case.

# Exemple travaillé

**Valeur exacte de $\cos 15°$**, sans calculatrice.

1. **Décomposer** l'angle en angles connus : $15° = 45° - 30°$.

2. **Appliquer** $\cos(a - b) = \cos a \cos b + \sin a \sin b$ :

   $$\cos 15° = \cos 45° \cos 30° + \sin 45° \sin 30° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}$$

3. **Vérifier** à la calculatrice (en degrés) : $\frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}9659$ et $\cos 15° \approx 0{,}9659$ ✓.

# Pièges classiques

> **Piège classique** : écrire $\cos(a + b) = \cos a + \cos b$. Test immédiat avec $a = b = 0$ : $\cos 0 = 1$, mais $\cos 0 + \cos 0 = 2$. Une formule qui échoue sur un cas simple est fausse.

> **Piège n°2** : se tromper de signe. Dans $\cos(a + b)$ le signe du milieu est **moins** ; dans $\sin(a + b)$ il est **plus**. Moyen de contrôle : avec $a = b = 45°$, $\cos 90° = 0 = \frac{1}{2} - \frac{1}{2}$ ✓.

> **Piège n°3** : croire que $\sin 2a = 2 \sin a$. Le sinus double seulement pour de tout petits angles : $\sin 60° \approx 0{,}87$, alors que $2 \sin 30° = 1$. La vraie formule est $\sin 2a = 2 \sin a \cos a$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Valeurs exactes

Calculer les valeurs exactes de $\sin 75°$ et $\cos 75°$.

**Solution**

On décompose : $75° = 45° + 30°$.

1. **Sinus** :

   $$\sin 75° = \sin 45° \cos 30° + \cos 45° \sin 30° = \frac{\sqrt{2}}{2} \cdot \frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2} \cdot \frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4} \approx 0{,}966$$

2. **Cosinus** :

   $$\cos 75° = \cos 45° \cos 30° - \sin 45° \sin 30° = \frac{\sqrt{6} - \sqrt{2}}{4} \approx 0{,}259$$

On retrouve $\sin 75° = \cos 15°$ : deux angles complémentaires échangent sinus et cosinus.

## Exercice 2 — Duplication

Un angle aigu $a$ vérifie $\cos a = 0{,}8$. Calculer $\sin a$, $\sin 2a$ et $\cos 2a$.

**Solution**

1. **Sinus** : $\sin^2 a = 1 - 0{,}64 = 0{,}36$ et $a$ est aigu, donc $\sin a = 0{,}6$.
2. **Sinus double** : $\sin 2a = 2 \times 0{,}6 \times 0{,}8 = 0{,}96$.
3. **Cosinus double** : $\cos 2a = 0{,}8^2 - 0{,}6^2 = 0{,}64 - 0{,}36 = 0{,}28$.
4. **Contrôle** : $\sin^2 2a + \cos^2 2a = 0{,}9216 + 0{,}0784 = 1$ ✓.

## Exercice 3 — Deux vibrations sur une machine (exercice pivot : maintenance)

**Énoncé.** Sur le bâti d'une machine, deux sources vibrent à la même fréquence : un balourd donne $x_1(t) = 3\cos(\omega t)$ et un moteur voisin $x_2(t) = 4\sin(\omega t)$ (en µm).

1. Écrire la vibration totale $x(t) = x_1(t) + x_2(t)$ sous la forme $R\cos(\omega t - \varphi)$.
2. Quelle est l'amplitude réelle mesurée par le capteur ? Pourquoi n'est-ce pas $3 + 4 = 7$ µm ?
3. Que mesurerait-on si les deux vibrations étaient en phase ($x_2 = 4\cos(\omega t)$) ?

**Solution**

1. **Forme unique** : $A = 3$ et $B = 4$, donc $R = \sqrt{9 + 16} = 5$, $\cos\varphi = 0{,}6$ et $\sin\varphi = 0{,}8$, soit $\varphi \approx 53{,}1°$.

   $$x(t) = 5\cos(\omega t - 53{,}1°)$$

   Vérification par la formule de $\cos(a - b)$ :

   $$5\cos(\omega t - \varphi) = 5\cos\varphi\cos(\omega t) + 5\sin\varphi\sin(\omega t) = 3\cos(\omega t) + 4\sin(\omega t) \ ✓$$

2. **Amplitude** : **5 µm**. Les deux vibrations sont **déphasées** d'un quart de période : quand l'une est à son maximum, l'autre passe par zéro. Les amplitudes s'ajoutent comme les côtés d'un triangle rectangle (Pythagore), pas comme des nombres.

3. **En phase** : les maximums tombent en même temps, $x(t) = 7\cos(\omega t)$, amplitude **7 µm**. **Le déphasage décide si deux défauts s'ajoutent ou se compensent en partie** : c'est pourquoi l'analyse vibratoire mesure les phases, pas seulement les amplitudes.

# Ce qu'il faut retenir

- Deux rotations enchaînées :
  - $\boldsymbol{\cos(a + b) = \cos a \cos b - \sin a \sin b}$
  - $\boldsymbol{\sin(a + b) = \sin a \cos b + \cos a \sin b}$
- Duplication :
  - $\boldsymbol{\sin 2a = 2\sin a\cos a}$
  - $\boldsymbol{\cos 2a = \cos^2 a - \sin^2 a}$
- Deux sinusoïdes de même fréquence font une seule sinusoïde :
  - $\boldsymbol{A\cos(\omega t) + B\sin(\omega t) = R\cos(\omega t - \varphi)}$
  - $\boldsymbol{R = \sqrt{A^2 + B^2}}$
- Image mentale : le point qui tourne de $a$, puis de $b$.
- En GMP : valeurs exactes d'angles, bielle-manivelle, amplitude et phase des vibrations.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Valeur exacte d'un angle composé | décomposer (15° = 45° − 30°), formule d'addition | Exemple travaillé |
| Passer de $a$ à $2a$ | duplication | Exercice 2 |
| Additionner deux vibrations | $R = \sqrt{A^2 + B^2}$, $\varphi$ par $\cos\varphi = A/R$ | Exercice 3 |
| Contrôler une formule | tester $a = b = 0$ ou $a = b = 45°$ | Pièges classiques |

# Ressources et liens

- [Yvan Monka — Formules d'addition et de duplication](https://www.youtube.com/results?search_query=yvan+monka+formules+addition+duplication+trigonom%C3%A9trie)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
