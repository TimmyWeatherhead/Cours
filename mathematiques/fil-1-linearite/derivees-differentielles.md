---
titre: Dérivées et différentielles (F111)
niveau: avance
tags: [but-gmp, F111, différentielle, développement limité, hyperbolique, arcsin, incertitude]
ordre: 6
resume: La dérivation du lycée élargie au programme du PPN — différentielle, développement au voisinage d'un point, fonctions trigonométriques inverses et hyperboliques — l'outil de la propagation d'incertitudes.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F111 (S1)** · **Vient de** : [dérivation](derivation-vitesse.md) · [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [calcul intégral (F211)](calcul-integral.md) → fonctions de plusieurs variables (F311), EDO, métrologie (BUT)

# Ce que la notion représente

La dérivation mesure "à quel rythme ça change". La fiche F111 ajoute deux outils pratiques au nombre dérivé du lycée :

1. **La différentielle** : quand deux incertitudes de mesure se propagent dans un calcul.
2. **Le développement au voisinage d'un point** : remplacer une courbe par sa tangente près du point de contact — quand $h$ est petit, le calcul sur la tangente suffit.

```mermaid
flowchart LR
    C["Courbe f près de a"] --> T["Tangente en a :<br/>f(a) + f′(a)·h ≈ f(a + h)"]
    T --> U["Usage : quand h est petit,<br/>calculer sur la tangente au lieu de la courbe"]
    I["Mesure x, incertitude dx"] --> D["df = f′(x)·dx<br/>l'incertitude se propage<br/>au rythme de la dérivée"]
```

> **À retenir** : près d'un point, **toute fonction dérivable se comporte comme une fonction affine** (sa tangente) — c'est le principe de linéarisation, utilisé partout en métrologie et en automatisme.

# La formule

**Différentielle et propagation d'incertitude :**

$$\mathrm{d}y = f'(x)\,\mathrm{d}x \qquad \frac{\Delta y}{y} \approx f'(x)\,\frac{\Delta x}{f(x)} \quad \text{(incertitude relative)}$$

**Développement au voisinage d'un point** (premier ordre) :

$$f(a + h) \approx f(a) + f'(a)\,h \qquad h \to 0$$

**Dérivées à connaître (trigo inverse et hyperboliques) :**

$$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \qquad (\arctan x)' = \frac{1}{1 + x^2} \qquad (\cosh x)' = \sinh x \qquad (\sinh x)' = \cosh x \qquad \cosh^2 x - \sinh^2 x = 1$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\mathrm{d}y$ | variation petite de $y$ | incertitude sur la grandeur calculée |
| $\mathrm{d}x$ | incertitude de mesure | tolérance du micromètre |
| $h$ | petit écart au point $a$ | petit écart de réglage |
| $\cosh$, $\sinh$ | cosinus/sinus hyperboliques | câble ou chaîne suspendus (chaînette) |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Dérivation : la vitesse<br/>instantanée (1ère)"] --> N["Différentielle et<br/>linéarisation (F111)"] --> E1["Calcul intégral<br/>(F211)"]
    N --> E2["Fonctions de plusieurs<br/>variables, incertitudes (F311)"]
    N --> E3["Linéarisation en automatisme<br/>et métrologie (BUT)"]
```

Au lycée, on dérivait pour étudier des variations. Ici, la dérivée devient un **outil de mesure** : elle dit combien d'incertitude sur $x$ atterrit sur $y$. C'est la fiche F111 du PPN, fournisseur pour la mécanique, le dimensionnement des structures et l'électricité.

# Exemple travaillé

Un rayon usiné vaut $R = 25{,}0$ mm à $\pm 0{,}1$ mm près. On calcule l'aire du disque $A = \pi R^2$.

1. **Différentielle** : $\mathrm{d}A = 2\pi R\,\mathrm{d}R$.
2. **Application** : $\Delta A \approx 2\pi \times 25{,}0 \times 0{,}1 \approx 15{,}7$ mm².
3. **En relatif** : $\dfrac{\Delta A}{A} = 2\,\dfrac{\Delta R}{R} = 2 \times \dfrac{0{,}1}{25{,}0} = 0{,}8\ \%$. Les incertitudes relatives **se multiplient par l'exposant** : un carré double l'incertitude relative du rayon.

# Pièges classiques

> **Piège classique** : appliquer le développement au voisinage **loin** du point. $f(a+h) \approx f(a) + f'(a)h$ n'est valable que pour $h$ **petit** devant l'échelle de variation de $f$. Pour $h$ grand, il faut les termes d'ordre supérieur — ou calculer exactement.

> **Piège n°2** : confondre $\mathrm{d}y = f'\,\mathrm{d}x$ avec une égalité exacte. C'est une **approximation du premier ordre** : elle néglige les termes en $(\mathrm{d}x)^2$. Elle est excellente pour les tolérances de mesure, fausse pour les grands écarts.

> **Piège n°3** : dériver $\cosh$ comme $\cos$. $\cosh' = \sinh$ (pas de signe moins !) et $\sinh' = \cosh$ — c'est justement ce qui rend la chaînette (courbe du câble suspendu) si simple à décrire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dérivées de la fiche

Dériver : $f(x) = \arcsin(2x)$ ; $g(x) = \cosh(3x)$ ; $h(x) = \ln(\cosh x)$.

**Solution**

- $f'(x) = \dfrac{2}{\sqrt{1 - 4x^2}}$ (dérivée externe $\frac{1}{\sqrt{1-u^2}}$, interne $u = 2x$).
- $g'(x) = 3\sinh(3x)$.
- $h'(x) = \dfrac{\sinh x}{\cosh x} = \tanh x$ — au passage, la dérivée de $\tanh$ : $1 - \tanh^2 x$.

## Exercice 2 — Incertitude sur le volume d'un arbre (exercice pivot : métrologie)

**Énoncé.** Un arbre cylindrique a pour cotes $D = 40{,}0 \pm 0{,}05$ mm et $L = 120{,}0 \pm 0{,}2$ mm. Volume $V = \pi \frac{D^2}{4} L$.

1. Écrire $\mathrm{d}V$ en fonction de $\mathrm{d}D$ et $\mathrm{d}L$.
2. Calculer l'incertitude maximale sur $V$.
3. En relatif, quelle cote "coûte" le plus cher en incertitude ? Que conclure pour le plan de contrôle ?

**Solution**

1. $\mathrm{d}V = \pi \frac{D}{2} L\,\mathrm{d}D + \pi \frac{D^2}{4}\,\mathrm{d}L$ (on dérive par rapport à chaque cote, l'autre étant fixée : ce sont les dérivées partielles de la fiche F311).
2. $\pi \frac{40}{2} \times 120 \times 0{,}05 + \pi \frac{1600}{4} \times 0{,}2 \approx 377 + 251 = 628$ mm³. Numériquement $V = \pi \times 400 \times 120 \approx 150\,800$ mm³, soit $\Delta V/V \approx 0{,}42\ \%$.
3. Le diamètre : en relatif $\frac{\mathrm{d}V}{V} = 2\frac{\mathrm{d}D}{D} + \frac{\mathrm{d}L}{L} = 2 \times 0{,}125\ \% + 0{,}17\ \%$ — le diamètre pèse double à cause du carré. **Conclusion de contrôle : c'est sur le diamètre qu'il faut investir en précision de mesure** (micromètre plutôt que pied à coulisse) — décision type de plan de contrôle, obtenue par la différentielle.

# Ce qu'il faut retenir

- $\mathrm{d}y = f'(x)\,\mathrm{d}x$ : l'incertitude se propage au rythme de la dérivée.
- $f(a+h) \approx f(a) + f'(a)h$ : près d'un point, tout est linéaire.
- $(\arcsin x)' = \frac{1}{\sqrt{1-x^2}}$ ; $\cosh' = \sinh$ (pas de signe −).
- Image mentale : la tangente remplace la courbe autour du point de contact.
- En GMP : propagation d'incertitudes, tolérances, linéarisation — la fiche F111 au service de la métrologie.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Propager une incertitude | $\mathrm{d}y = f'(x)\,\mathrm{d}x$ | La formule |
| En incertitude relative | $\Delta y / y \approx f'\,\Delta x / f$ | Exemple travaillé |
| Approximer près d'un point | $f(a+h) \approx f(a) + f'(a)h$ | La formule |
| Dériver arcsin / arctan | $\frac{1}{\sqrt{1-x^2}}$ ; $\frac{1}{1+x^2}$ | La formule |
| Dériver cosh / sinh | $\sinh$ ; $\cosh$ (pas de signe −) | Pièges classiques |

# Ressources et liens

- [YouTube — différentielle et propagation d'incertitude](https://www.youtube.com/results?search_query=diff%C3%A9rentielle+propagation+incertitudes+m%C3%A9trologie)
- [YouTube — fonctions hyperboliques](https://www.youtube.com/results?search_query=fonctions+hyperboliques+cosh+sinh+cours)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
