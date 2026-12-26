---
id: Timmy-MAT-TLE-CONV-003
titre: Convexité et point d'inflexion, lire la courbure d'une courbe
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, convexité, dérivée seconde, tangente, inflexion, inégalité]
ordre: 3
resume: Deux courbes montent, l'une accélère et l'autre s'essouffle. La dérivée dit qu'elles montent, la dérivée seconde dit comment. Ce cours apprend à reconnaître un bol et une cloche, à trouver l'instant où une tendance se retourne, et à prouver des inégalités avec une simple tangente.
---

> **Fil rouge 1 (linéarité et suites)** · **Vient de** : [dérivation et vitesse](../../mathematiques/fil-1-linearite/derivation-vitesse.md), [continuité](02-continuite-valeurs-intermediaires.md) · **Sert à** : [formule de Taylor](../../mathematiques/fil-1-linearite/formule-taylor.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · section « Compléments sur la dérivation » : « Dérivée seconde d'une fonction », « Fonction convexe sur un intervalle », « Point d'inflexion », « Démontrer des inégalités en utilisant la convexité d'une fonction »

**À la fin de ce cours, vous saurez :**

- reconnaître une courbe convexe ou concave (exercice 1) ;
- étudier le signe de la dérivée seconde (exercice 2) ;
- prouver une inégalité avec une tangente ou une corde (exercices 3 et 5) ;
- interpréter un point d'inflexion (exercices 4 et 6) ;
- démontrer l'inégalité des deux moyennes (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le bol et la cloche

Regardez une courbe de profil. Si elle peut retenir de l'eau, comme un **bol**, elle est **convexe**. Si l'eau glisse, comme sur une **cloche**, elle est **concave**.

![Un bol, courbe convexe au-dessus de sa tangente, et une cloche, courbe concave en dessous](img/conv-bol.svg)

**Sur le schéma.**

- **Bol.** La courbe reste au-dessus de sa tangente, et sous la corde.
- **Cloche.** C'est l'inverse : sous la tangente, au-dessus de la corde.
- **Interprétation.** Une tangente et une corde encadrent la courbe. Cette idée sert à prouver des inégalités.

::: facile
Un bol retient l'eau : convexe.
Une cloche la laisse glisser : concave.
:::

## Accélérer ou s'essouffler

Une voiture avance toujours, mais de plus en plus vite, puis de moins en moins vite. La **dérivée** donne la vitesse. La **dérivée seconde** dit si la vitesse augmente ou diminue.

- $f'' > 0$ : la pente augmente. La courbe se redresse.
- $f'' < 0$ : la pente diminue. La courbe se couche.

::: facile
La dérivée : est-ce que ça monte ?
La dérivée seconde : est-ce que ça monte de plus en plus vite ?
:::

## L'instant où le volant passe au milieu

Sur une route en S, vous tournez à gauche, puis à droite. Entre les deux, le volant passe un instant au **milieu**. Sur une courbe, ce point s'appelle le **point d'inflexion** : elle traverse sa tangente.

Quand on dit d'une épidémie que « le pic des nouveaux cas est passé », on parle de ce point : le total monte encore, et il ralentit.

::: facile
Route en S : un virage, puis l'autre.
Au milieu, le volant est droit.
C'est le point d'inflexion.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Convexe | sous ses cordes, au-dessus de ses tangentes | $x^2$, $\mathrm{e}^x$ |
| Concave | au-dessus de ses cordes, sous ses tangentes | $\sqrt{x}$, $\ln x$ |
| Corde | segment entre deux points de la courbe | de $A$ à $B$ |
| Dérivée seconde $f''$ | la dérivée de la dérivée | $f = x^3$, $f'' = 6x$ |
| Point d'inflexion | la courbure change de sens | $x^3$ en 0 |

::: facile
Corde : un trait entre 2 points.
Tangente : un trait qui frôle la courbe.
Inflexion : le virage change de côté.
:::

# Les formules

## Quatre façons de dire la même chose

Pour une fonction $f$ deux fois dérivable sur un intervalle, ces phrases sont équivalentes :

- $f$ est convexe ;
- la courbe est au-dessus de toutes ses tangentes ;
- $f'$ est croissante ;
- $f'' \geq 0$.

Pour « concave », on retourne chaque phrase. Dans la pratique, on calcule $f''$ et l'on étudie son signe.

## Au-dessus de la tangente

Si $f'' \geq 0$ sur un intervalle, alors pour tous nombres $a$ et $x$ de cet intervalle :

$$f(x) \geq f'(a)\,(x - a) + f(a)$$

::: demonstration La courbe est au-dessus de ses tangentes

**Données.** $f$ est deux fois dérivable, avec $f'' \geq 0$. On pose $g(x) = f(x) - f'(a)\,(x - a) - f(a)$, l'écart entre la courbe et sa tangente en $a$.

**On cherche.** À prouver que $g(x) \geq 0$.

**Raisonnement.** Démonstration directe : on étudie les variations de l'écart.

:::: calcul Le minimum de l'écart
- [3] $g'(x) = f'(x) - f'(a)$, et $f'$ est croissante, car $f'' \geq 0$.
- [3] Si $x < a$, alors $g'(x) \leq 0$ : $g$ décroît. Si $x > a$, alors $g'(x) \geq 0$ : $g$ croît.
- [4] $g$ atteint donc son minimum en $a$, et $g(a) = 0$.
- [1] Ainsi $g(x) \geq 0$, c'est-à-dire :

  $$f(x) \geq f'(a)\,(x - a) + f(a)$$

::::

**Conclusion.** La courbe est au-dessus de chaque tangente. L'écart a la même unité que $f$.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

## Sous la corde

Pour une fonction convexe, l'image du milieu est plus petite que le milieu des images :

- $f\left(\dfrac{a + b}{2}\right) \leq \dfrac{f(a) + f(b)}{2}$.

## Trouver un point d'inflexion

1. Calculer $f''(x)$.
2. Résoudre $f''(x) = 0$.
3. Vérifier que $f''$ **change de signe**. Sans changement, il n'y a pas d'inflexion.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Dérivation<br/>(Première)"] --> C["Convexité<br/>(Terminale)"]
    B["Continuité<br/>(Terminale)"] --> C
    C --> D["Formule de Taylor<br/>(BAC+1)"]
```

# Exemple travaillé

**Un nouveau jeu se vend.** Le total des ventes, en milliers, après $x$ semaines, suit $f(x) = -x^3 + 9x^2$, pour $x$ entre 0 et 6.

**Étape 1, dériver.** $f'(x) = -3x^2 + 18x = 3x(6 - x)$. Entre 0 et 6, la dérivée est positive : le total monte.

**Étape 2, dériver encore.** $f''(x) = -6x + 18 = 6(3 - x)$.

**Étape 3, étudier le signe.** $f''$ est positive avant 3, nulle en 3, négative après.

**Étape 4, lire.** Avant la semaine 3, les ventes accélèrent. Après, elles ralentissent. Le point d'inflexion est $(3 \,; 54)$.

**Étape 5, comprendre.** La semaine 3 est la **meilleure** : $f'(3) = 27$ milliers par semaine. Un magasin qui commande encore plus à ce moment aura trop de stock.

**Étape 6, vérifier à la limite.** En semaine 6, $f'(6) = 0$ : les ventes s'arrêtent, à 108 milliers. Le modèle ne vaut plus rien après.

![Total des ventes : la courbe se redresse, puis se couche après la semaine 3](img/conv-ventes.svg)

**Sur le graphe.**

- **Partie bleue.** Convexe : la hausse accélère.
- **Partie orange.** Concave : la hausse ralentit.
- **Interprétation.** Au point rouge, la courbe traverse sa tangente. La pente y est la plus forte.

```python run
def total(week):
    return -week ** 3 + 9 * week ** 2


previous_gain = 0
for week in range(1, 7):
    gain = total(week) - total(week - 1)
    if gain > previous_gain:
        trend = "accélère"
    else:
        trend = "ralentit"
    print(f"semaine {week} : total {total(week):3},"
          f" gain {gain:2}, {trend}")
    previous_gain = gain
print("dérivée seconde :",
      [18 - 6 * week for week in range(7)])
```

# Pièges classiques

> **Piège classique** : confondre croissante et convexe. **Copie fautive :** « Elle monte, donc elle est convexe. » **Diagnostic :** $\sqrt{x}$ monte et elle est concave. **Correction :** regarder si la **pente** augmente.

> **Piège n°2** : oublier le changement de signe. **Copie fautive :** « $f = x^4$, $f''(0) = 0$, donc inflexion en 0. » **Diagnostic :** $12x^2$ reste positive. **Correction :** dresser le tableau de signes de $f''$.

> **Piège n°3** : confondre inflexion et maximum. **Copie fautive :** « Au point d'inflexion, les ventes s'arrêtent. » **Diagnostic :** c'est la vitesse qui est maximale. **Correction :** le maximum se cherche avec $f'$.

> **Piège n°4** : dire « convexe » sans intervalle. **Copie fautive :** « $x^3$ est convexe. » **Diagnostic :** elle est concave avant 0. **Correction :** « convexe sur $[0 \,; +\infty[$. »

> **Piège n°5** : oublier que $f'(a)$ est un nombre. **Copie fautive :** « $y = f'(x)(x - a) + f(a)$ » pour une tangente. **Diagnostic :** ce n'est plus une droite. **Correction :** calculer $f'(a)$ d'abord.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Bol ou cloche ?

**Difficulté : 1/5**

**Énoncé.** Convexe ou concave ?

1. La courbe de $x^2$.
2. La distance d'une voiture qui freine, selon le temps.
3. La température d'un café qui refroidit : elle baisse vite, puis lentement.

**Solution**

1. **Convexe.** C'est un bol.
2. **Concave.** Elle monte encore, et la pente diminue.
3. **Convexe.** Elle descend, et la pente remonte vers zéro : de −3 à −1, par exemple, la pente **augmente**.

## Exercice 2 — Le signe de la dérivée seconde

**Difficulté : 2/5**

**Énoncé.** Étudiez la convexité de ces fonctions.

1. $f(x) = x^3 - 6x^2 + 5$.
2. $g(x) = \mathrm{e}^x$.
3. $h(x) = \ln x$, pour $x > 0$.

**Solution**

1. **Concave avant 2, convexe après.** $f''(x) = 6x - 12$. Point d'inflexion : $(2 \,; -11)$.
2. **Convexe partout.** $g''(x) = \mathrm{e}^x > 0$.
3. **Concave partout.** $h''(x) = -\dfrac{1}{x^2} < 0$.

## Exercice 3 — Deux inégalités avec une règle

**Difficulté : 3/5**

**Énoncé.** On utilise les tangentes.

1. Donnez la tangente à $\mathrm{e}^x$ en 0. Déduisez-en une inégalité.
2. Donnez la tangente à $\ln x$ en 1. Déduisez-en une inégalité.
3. Sans calculatrice, montrez que $\mathrm{e}^{0{,}1} \geq 1{,}1$. Est-ce une bonne approximation ?

**Solution**

1. **$y = x + 1$, donc $\mathrm{e}^x \geq x + 1$ pour tout réel $x$.** La fonction est convexe.
2. **$y = x - 1$, donc $\ln x \leq x - 1$ pour tout $x > 0$.** La fonction est concave.
3. **On prend $x = 0{,}1$.** La vraie valeur est 1,105. L'erreur est de 0,5 %. Près du point de contact, la tangente suffit.

## Exercice 4 — Apprendre à taper au clavier

**Difficulté : 3/5**

**Énoncé.** Après $x$ semaines d'entraînement, une élève tape $v(x) = 20 + 1{,}5x^2 - \dfrac{x^3}{8}$ mots par minute, pour $x$ entre 0 et 8.

1. Calculez $v'(x)$ et $v''(x)$.
2. À quel moment progresse-t-elle le plus vite ?
3. Elle se plaint en semaine 6 : « Je ne progresse plus. » A-t-elle raison ?

**Solution**

1. **$v'(x) = 3x - \dfrac{3x^2}{8}$ et $v''(x) = 3 - 0{,}75x$.**
2. **En semaine 4.** $v''$ change de signe. La progression atteint 6 mots par minute et par semaine.
3. **Non.** $v'(6) = 4{,}5 > 0$ : elle progresse encore, moins vite qu'avant. Elle sent le ralentissement, pas un arrêt.

## Exercice 5 — Rouler régulièrement

**Difficulté : 4/5**

**Énoncé.** Contre l'air, la puissance d'un cycliste suit $P(v) = 0{,}2\,v^3$, avec $v$ en mètres par seconde.

1. Montrez que $P$ est convexe sur $[0 \,; +\infty[$.
2. Il roule la moitié du **temps** à 6 m/s, l'autre moitié à 10 m/s. Calculez sa puissance moyenne.
3. Comparez avec un trajet à 8 m/s, tout le temps. Quel conseil donner ?

**Solution**

1. **$P''(v) = 1{,}2\,v \geq 0$.**
2. **121,6 W.** $\dfrac{0{,}2 \times 216 + 0{,}2 \times 1\,000}{2} = \dfrac{43{,}2 + 200}{2}$.
3. **102,4 W.** La distance est la même, et l'effort est 16 % plus faible. L'image du milieu est sous le milieu des images : rouler **régulièrement** coûte moins.

## Exercice 6 — Dessiner sans formule

**Difficulté : 4/5**

**Énoncé.** On sait seulement ceci. $f(0) = 1$. $f'$ est positive partout. $f''$ est négative sur $[0 \,; 2[$, nulle en 2, positive sur $]2 \,; 5]$.

1. Décrivez la courbe avec des mots.
2. Où la pente est-elle la plus faible ?
3. Proposez une situation réelle qui aurait cette allure.
4. Peut-on connaître $f(5)$ ?

**Solution**

1. **Elle part de 1 et monte toujours.** Elle se couche jusqu'à 2, puis se redresse.
2. **En 2.** $f'$ décroît avant, et croît après.
3. **Le nombre total d'abonnés d'un club** qui ralentit avant l'été, puis repart à la rentrée.
4. **Non.** On sait seulement que $f(5) > 1$. Les dérivées donnent une forme, et il faut des valeurs pour donner une taille.

## Exercice 7 — Deux moyennes (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** Un placement gagne 60 % une année, puis perd 40 % l'année suivante. Un vendeur annonce : « En moyenne, +10 % par an ! »

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) donne $\ln(ab) = \ln a + \ln b$ et $\ln \sqrt{x} = \dfrac{1}{2} \ln x$. La fonction $\ln$ est strictement croissante.

1. Que deviennent 1 000 € ? Le vendeur a-t-il raison ?
2. Démontrez que, pour tous $a$ et $b$ strictement positifs, $\sqrt{ab} \leq \dfrac{a + b}{2}$.
3. Appliquez avec $a = 1{,}6$ et $b = 0{,}6$. Quel est le vrai taux moyen ?
4. Dans quel cas les deux moyennes sont-elles égales ?

**Solution**

1. **960 €.** $1\,000 \times 1{,}6 \times 0{,}6$. Le placement a **perdu** de l'argent.

2. **On utilise la concavité du logarithme.**

::: demonstration

**Données.** $a > 0$ et $b > 0$. La fonction $\ln$ est concave sur $]0 \,; +\infty[$, car $\ln''(x) = -\dfrac{1}{x^2} < 0$.

**On cherche.** À comparer $\sqrt{ab}$ et $\dfrac{a + b}{2}$.

**Raisonnement.** Démonstration directe : on compare les logarithmes, puis on revient aux nombres.

:::: calcul Passer par le logarithme
- [3] Pour une fonction concave, l'image du milieu est au-dessus du milieu des images : $\ln\left(\dfrac{a + b}{2}\right) \geq \dfrac{\ln a + \ln b}{2}$.
- [4] Le membre de droite vaut $\dfrac{1}{2} \ln(ab) = \ln \sqrt{ab}$.
- [1] La fonction $\ln$ est strictement croissante : elle conserve l'ordre.

  $$\sqrt{ab} \leq \frac{a + b}{2}$$

::::

**Conclusion.** La moyenne **géométrique** est toujours inférieure ou égale à la moyenne **arithmétique**. Les deux ont l'unité de $a$ et $b$.

:::

3. **−2 % par an.** $\sqrt{1{,}6 \times 0{,}6} = \sqrt{0{,}96} \approx 0{,}980$. La moyenne simple donne 1,1. Des hausses et des baisses se **multiplient** : la bonne moyenne est la racine du produit.

4. **Quand $a = b$.** Plus les années se ressemblent, plus les deux moyennes sont proches. Un placement agité rapporte moins que sa moyenne annoncée.

![Logarithme : l'image du milieu est au-dessus du milieu de la corde](img/conv-ex-log.svg)

**Sur le graphe.**

- **Courbe bleue.** Le logarithme, concave.
- **Corde orange.** Entre 0,6 et 1,6.
- **Interprétation.** Au milieu, la courbe passe au-dessus de la corde. Ce petit écart est la perte cachée.

```python run
from math import sqrt


def show(value):
    return f"{value:.3f}".replace(".", ",")


PLANS = {
    "calme": (1.10, 1.10),
    "nerveux": (1.30, 0.90),
    "très nerveux": (1.60, 0.60),
    "extrême": (2.00, 0.20),
}
for name, (first, second) in PLANS.items():
    simple = (first + second) / 2
    real = sqrt(first * second)
    final = 1000 * first * second
    print(f"{name} : moyenne simple {show(simple)},"
          f" vraie {show(real)}, 1 000 € → {final:.0f} €")
```

**Ce que cela représente.**

- **Données.** Deux coefficients, 1,6 et 0,6.
- **Méthode.** On compare $\sqrt{ab}$ et $\dfrac{a + b}{2}$ : $0{,}980 < 1{,}1$.
- **Résultat.** $\sqrt{0{,}96} \approx 0{,}980$, soit −2 % par an.
- **Interprétation.** Quatre placements ont la même moyenne simple. Un seul fait gagner vraiment 10 %.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Comment reconnaître une courbe convexe ?
2. Que dit le signe de la dérivée seconde ?
3. Que se passe-t-il au point d'inflexion ?
4. Comment prouver $\mathrm{e}^x \geq x + 1$ ?
5. Comment faire mieux qu'une tangente ? Quel cours lire ?

**Solution**

1. **C'est un bol : au-dessus de ses tangentes.** À revoir : [Le bol et la cloche](#le-bol-et-la-cloche).
2. **Si la pente augmente ou diminue.** À revoir : [Accélérer ou s'essouffler](#accelerer-ou-s-essouffler).
3. **La courbure change de sens.** À revoir : [Trouver un point d'inflexion](#trouver-un-point-d-inflexion).
4. **Avec la tangente en 0 d'une fonction convexe.** À revoir : [Au-dessus de la tangente](#au-dessus-de-la-tangente).
5. **La formule de Taylor.** À revoir : [formule de Taylor](../../mathematiques/fil-1-linearite/formule-taylor.md).

## L'essentiel

- Convexe : un bol. Concave : une cloche.
- $f''$ dit comment la pente change.
- Une inflexion demande un changement de signe de $f''$.
- Une tangente bien choisie prouve une inégalité.
- Trois résultats à connaître :
  - $\boldsymbol{f(x) \geq f'(a)(x - a) + f(a)}$ si $f$ est convexe
  - $\boldsymbol{\mathrm{e}^x \geq x + 1}$ pour tout $x$
  - $\boldsymbol{\ln x \leq x - 1}$ pour $x > 0$
- Image mentale : le volant qui passe au milieu.

# Récapitulatif / antisèche

| $f'$ | $f''$ | La courbe |
|---|---|---|
| positive | positive | monte de plus en plus vite |
| positive | négative | monte de moins en moins vite |
| négative | positive | descend de moins en moins vite |
| négative | négative | descend de plus en plus vite |

| Je veux prouver | J'utilise |
|---|---|
| $f$ au-dessus d'une droite | convexe, et la tangente |
| $f$ au-dessous d'une droite, entre deux points | convexe, et la corde |
| un ralentissement | le signe de $f''$ |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm) : les contenus et les démonstrations attendus.

## Vidéos et liens

- [Vidéos : convexité et point d'inflexion (YouTube)](https://www.youtube.com/results?search_query=convexite+point+d+inflexion+terminale+specialite+cours)
- [Dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) : les règles de calcul.
