---
id: Timmy-MAT-TLE-TRIG-005
titre: Fonctions sinus et cosinus, résoudre cos x = a
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, sinus, cosinus, équation trigonométrique, inéquation, optimum]
ordre: 5
resume: Marées, grande roue, durée du jour, tout ce qui revient régulièrement se décrit avec un sinus ou un cosinus. Ce cours apprend à lire les solutions de cos x = a sur un cercle, à trouver quand une hauteur dépasse un seuil, et à plier une gouttière qui transporte le plus d'eau.
---

> **Fil rouge 3 (trigonométrie)** · **Vient de** : [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md), [nombres complexes](../../mathematiques/fil-3-trigonometrie/nombres-complexes.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · section « Fonctions sinus et cosinus » : « dérivées, variations, courbes représentatives », « Résoudre une équation du type cos(x) = a, une inéquation de la forme cos(x) ⩽ a sur [−π, π] »

**À la fin de ce cours, vous saurez :**

- lire un cosinus et un sinus sur le cercle (exercice 1) ;
- résoudre $\cos x = a$ et $\sin x = a$ (exercice 2) ;
- résoudre une inéquation (exercices 3 et 4) ;
- étudier une fonction avec un sinus (exercices 5 et 6) ;
- trouver un optimum (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une grande roue vue de loin

Vous êtes dans une cabine de grande roue. De loin, un ami voit seulement votre **hauteur** : elle monte, ralentit, s'arrête un instant en haut, puis redescend. Sa courbe est une vague régulière.

Cette vague, c'est un **sinus** ou un **cosinus**. Les deux ont la même forme, décalée d'un quart de tour.

- Le **cosinus** lit la position horizontale d'un point qui tourne.
- Le **sinus** lit sa position verticale.

::: facile
Un point tourne sur un cercle.
Le sinus donne sa hauteur.
Le cosinus donne sa position de gauche à droite.
:::

## Deux points à la même hauteur

Votre cabine passe **deux fois** par tour à 20 m : une fois en montant, une fois en descendant. C'est pourquoi une équation comme $\cos x = 0{,}5$ a deux solutions par tour. Et au tour suivant, tout recommence.

![Cercle : la droite verticale d'abscisse a coupe le cercle en deux points](img/trig-cercle.svg)

**Sur le schéma.**

- **Droite orange.** Tous les points d'abscisse 0,5.
- **Points rouges.** Les deux angles qui conviennent : $\dfrac{\pi}{3}$ et $-\dfrac{\pi}{3}$.
- **Interprétation.** Le dessin donne les deux solutions d'un coup. La calculatrice n'en donne qu'une.

::: facile
La droite coupe le cercle en 2 points.
Il y a donc 2 solutions par tour.
La calculatrice en donne 1 seule.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Radian | angle dont l'arc vaut le rayon | un tour : $2\pi$ |
| Période | durée avant de recommencer | $2\pi$ pour $\cos$ |
| Fonction paire | courbe symétrique par rapport à l'axe vertical | $\cos(-x) = \cos x$ |
| Fonction impaire | courbe symétrique par rapport à l'origine | $\sin(-x) = -\sin x$ |
| $\arccos a$ | l'angle entre 0 et $\pi$ dont le cosinus vaut $a$ | $\arccos 0{,}5 = \dfrac{\pi}{3}$ |

::: facile
Un tour complet : 2 pi radians.
Période : le temps d'un tour.
:::

# Les formules

## Les deux fonctions

| Fonction | Dérivée | Sur $[0 \,; \pi]$ |
|---|---|---|
| $\cos x$ | $-\sin x$ | décroît de 1 à −1 |
| $\sin x$ | $\cos x$ | monte à 1 en $\dfrac{\pi}{2}$, puis redescend à 0 |

Si l'angle est $\omega x + \varphi$, la dérivée est multipliée par $\omega$ : celle de $\cos(\omega x + \varphi)$ est $-\omega \sin(\omega x + \varphi)$. Ces formules ne valent qu'en **radians**.

Valeurs à connaître :

| $x$ | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ |
|---|---|---|---|---|---|
| $\cos x$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\sin x$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ |

## Résoudre cos x = a

- Si $a > 1$ ou $a < -1$ : **aucune** solution.
- Sinon, on trouve un angle $\alpha$ tel que $\cos \alpha = a$. Les solutions sont alors, pour tout entier $k$ :

$$x = \alpha + 2k\pi \quad \text{ou} \quad x = -\alpha + 2k\pi$$

::: demonstration Les solutions de cos x = cos α

**Données.** Deux angles $x$ et $\alpha$, en radians, avec $\cos x = \cos \alpha$. Pour tout angle, $\cos^2 + \sin^2 = 1$.

**On cherche.** Le lien entre $x$ et $\alpha$.

**Raisonnement.** Raisonnement par disjonction de cas : on regarde le signe des sinus.

:::: calcul Même abscisse sur le cercle
- [3] $\sin^2 x = 1 - \cos^2 x = 1 - \cos^2 \alpha = \sin^2 \alpha$.
- [4] Donc $\sin x = \sin \alpha$, ou $\sin x = -\sin \alpha = \sin(-\alpha)$.
- [3] Premier cas : $x$ et $\alpha$ donnent le même point du cercle. Second cas : $x$ et $-\alpha$ donnent le même point, car $\cos(-\alpha) = \cos \alpha$.
- [1] Deux angles d'un même point diffèrent d'un nombre entier de tours :

  $$x = \alpha + 2k\pi \quad \text{ou} \quad x = -\alpha + 2k\pi$$

::::

**Conclusion.** Réciproquement, ces angles conviennent tous. Ils sont en radians, et $k$ est un entier quelconque.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

## Résoudre sin x = a

Les deux points sont maintenant à la même **hauteur**. Les solutions sont $x = \alpha + 2k\pi$, ou $x = \pi - \alpha + 2k\pi$, avec $\sin \alpha = a$.

## Résoudre une inéquation

1. Tracer le cercle et la droite $x = a$.
2. Marquer les deux points limites.
3. Repasser l'arc qui convient : à **gauche** de la droite pour $\cos x \leq a$.
4. Lire les angles, en restant dans l'intervalle demandé.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cercle et radians<br/>(Première)"] --> C["Sinus et cosinus<br/>(Terminale)"]
    C --> D["Formules d'addition"]
    C --> E["Nombres complexes"]
```

# Exemple travaillé

**La grande roue.** Elle fait 60 m de diamètre, et un tour en 20 minutes. Le point le plus bas est à 2 m du sol. Votre hauteur, $t$ minutes après l'embarquement en bas, est $h(t) = 32 - 30 \cos\left(\dfrac{\pi t}{10}\right)$. Pendant combien de temps êtes-vous au-dessus de 47 m, où l'on voit la mer ?

**Étape 1, contrôler la formule.** $h(0) = 32 - 30 = 2$ m. $h(10) = 32 + 30 = 62$ m. Le tour dure $\dfrac{2\pi}{\pi/10} = 20$ minutes. Tout va bien.

**Étape 2, écrire l'inéquation.** $32 - 30 \cos X > 47$, avec $X = \dfrac{\pi t}{10}$.

**Étape 3, isoler le cosinus.** $-30 \cos X > 15$. On divise par −30, un nombre négatif : le sens change. $\cos X < -\dfrac{1}{2}$.

**Étape 4, lire sur le cercle.** Pour un tour, $\dfrac{2\pi}{3} < X < \dfrac{4\pi}{3}$.

**Étape 5, revenir au temps.** On multiplie par $\dfrac{10}{\pi}$ : $\dfrac{20}{3} < t < \dfrac{40}{3}$. De 6 min 40 s à 13 min 20 s.

**Étape 6, conclure.** Vous voyez la mer pendant 6 min 40 s, un tiers du tour.

![Hauteur dans la grande roue, au-dessus de 47 mètres pendant un tiers du tour](img/trig-roue.svg)

**Sur le graphe.**

- **Courbe bleue.** Votre hauteur pendant un tour.
- **Droite orange.** Le seuil de 47 m.
- **Interprétation.** La courbe est au-dessus du seuil entre les deux points rouges.

```python run
from math import acos, cos, pi


def height(minute):
    return 32 - 30 * cos(pi * minute / 10)


for minute in (0, 5, 10, 15, 20):
    print(f"t = {minute:2} min : {height(minute):.0f} m")

limit = acos(-1 / 2)
start = 10 / pi * limit
end = 20 - start
print(f"vue sur la mer de {start:.2f} à {end:.2f} min"
      .replace(".", ","))

steps = 20000
seen = sum(height(20 * i / steps) > 47 for i in range(steps))
print(f"part du tour : {seen / steps:.3f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : donner une seule solution. **Copie fautive :** « $\cos x = 0{,}5$, donc $x = \dfrac{\pi}{3}$. » **Diagnostic :** il manque $-\dfrac{\pi}{3}$, et tous les tours. **Correction :** dessiner le cercle à chaque fois.

> **Piège n°2** : laisser la calculatrice en degrés. **Copie fautive :** « $\cos(3{,}14) \approx 0{,}998$. » **Diagnostic :** en radians, on trouve −1. **Correction :** tester $\cos(\pi)$ avant de commencer.

> **Piège n°3** : prendre la règle du cosinus pour le sinus. **Copie fautive :** « $\sin x = \dfrac{1}{2}$ : $x = \dfrac{\pi}{6}$ ou $-\dfrac{\pi}{6}$. » **Diagnostic :** $\sin\left(-\dfrac{\pi}{6}\right) = -\dfrac{1}{2}$. **Correction :** $\pi - \dfrac{\pi}{6} = \dfrac{5\pi}{6}$.

> **Piège n°4** : oublier de changer le sens. **Copie fautive :** « $-30 \cos X > 15$, donc $\cos X > -\dfrac{1}{2}$. » **Diagnostic :** on a divisé par un nombre négatif. **Correction :** $\cos X < -\dfrac{1}{2}$.

> **Piège n°5** : oublier de dériver l'intérieur. **Copie fautive :** « La dérivée de $\cos(3x)$ est $-\sin(3x)$. » **Diagnostic :** la courbe varie trois fois plus vite. **Correction :** $-3 \sin(3x)$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire le cercle

**Difficulté : 1/5**

**Énoncé.** Sans calculatrice, donnez $\cos \pi$, $\sin\left(-\dfrac{\pi}{2}\right)$, $\cos\left(\dfrac{2\pi}{3}\right)$ et $\sin(7\pi)$.

**Solution**

**−1, −1, $-\dfrac{1}{2}$ et 0.** Pour le dernier, $7\pi$ fait trois tours et demi : on arrive au point de $\pi$.

## Exercice 2 — Deux solutions, une seule, aucune

**Difficulté : 2/5**

**Énoncé.** Résolvez dans $]-\pi \,; \pi]$.

1. $\cos x = \dfrac{1}{2}$.
2. $\sin x = \dfrac{\sqrt{2}}{2}$.
3. $\cos x = -1$.
4. $\cos x = 2$.

**Solution**

1. **$\dfrac{\pi}{3}$ et $-\dfrac{\pi}{3}$.**
2. **$\dfrac{\pi}{4}$ et $\dfrac{3\pi}{4}$.** Deux points à la même hauteur.
3. **$\pi$ seulement.** La droite touche le cercle en un seul point.
4. **Aucune.** Un cosinus reste entre −1 et 1.

## Exercice 3 — À gauche de la droite

**Difficulté : 3/5**

**Énoncé.** Résolvez dans $[-\pi \,; \pi]$.

1. $\cos x \leq \dfrac{1}{2}$.
2. $\cos x > 0$.
3. $\sin x \geq \dfrac{1}{2}$.

**Solution**

1. **De $-\pi$ à $-\dfrac{\pi}{3}$, ou de $\dfrac{\pi}{3}$ à $\pi$.** Deux morceaux, bornes comprises.
2. **De $-\dfrac{\pi}{2}$ à $\dfrac{\pi}{2}$, bornes exclues.** La moitié droite du cercle.
3. **De $\dfrac{\pi}{6}$ à $\dfrac{5\pi}{6}$, bornes comprises.** Le haut du cercle.

## Exercice 4 — Entrer au port

**Difficulté : 3/5**

**Énoncé.** La profondeur d'un port suit $p(t) = 5 + 3 \cos\left(\dfrac{\pi t}{6}\right)$, en mètres. $t$ est le nombre d'heures après la marée haute. Un bateau a besoin de 3,5 m.

1. Donnez la profondeur maximale, la minimale et la période.
2. Jusqu'à quelle heure le bateau peut-il entrer après la marée haute ?
3. Combien de temps doit-il ensuite attendre ?

**Solution**

1. **8 m, 2 m et 12 heures.** Dans la réalité, une marée dure environ 12 h 25.
2. **4 heures.** $\cos X \geq -\dfrac{1}{2}$, donc $X \leq \dfrac{2\pi}{3}$, soit $t \leq 4$.
3. **4 heures.** La profondeur redevient suffisante quand $X = \dfrac{4\pi}{3}$, soit $t = 8$.

## Exercice 5 — Un sinus plus petit que son angle

**Difficulté : 4/5**

**Énoncé.** On pose $f(x) = x - \sin x$ sur $[0 \,; +\infty[$.

1. Calculez $f'(x)$, puis son signe.
2. Déduisez-en que $\sin x \leq x$ pour tout $x \geq 0$.
3. Pour $x = 0{,}1$, quelle erreur fait-on en remplaçant $\sin x$ par $x$ ?

**Solution**

1. **$f'(x) = 1 - \cos x \geq 0$**, car un cosinus ne dépasse pas 1.
2. **$f$ est croissante et $f(0) = 0$.** Donc $f(x) \geq 0$, c'est-à-dire $\sin x \leq x$.
3. **0,000 17, soit 0,17 %.** $\sin 0{,}1 \approx 0{,}099\,83$. Pour un petit angle, en radians, on peut les confondre. Les physiciens le font pour le pendule.

## Exercice 6 — La durée du jour

**Difficulté : 4/5**

**Énoncé.** À Paris, la durée du jour suit à peu près $d(n) = 12{,}2 + 4 \cos\left(\dfrac{2\pi(n - 172)}{365}\right)$, en heures. $n$ est le numéro du jour dans l'année. Le jour 172 est le 21 juin.

1. Donnez la plus longue et la plus courte durée.
2. Combien de jours durent plus de 14 heures ?
3. À quel moment la durée change-t-elle le plus vite ? De combien par jour ?

**Solution**

1. **16,2 h et 8,2 h.**
2. **Environ 128 jours.** $\cos X > 0{,}45$, donc $X$ est entre −1,104 et 1,104 radian. On multiplie par $\dfrac{365}{2\pi}$ : 64 jours avant le 21 juin, et 64 jours après.
3. **Aux équinoxes, vers mars et septembre.** La dérivée est la plus grande quand le cosinus est nul : $4 \times \dfrac{2\pi}{365} \approx 0{,}069$ h, soit environ 4 minutes par jour. Autour du 21 juin, la durée ne change presque pas.

## Exercice 7 — La meilleure gouttière (exercice pivot : dérivation)

**Difficulté : 5/5**

**Énoncé.** On plie une tôle de 30 cm de large pour faire une gouttière. Le fond mesure 10 cm. Les deux bords, de 10 cm, s'ouvrent d'un angle $\theta$, mesuré depuis l'horizontale. On cherche l'angle qui laisse passer le plus d'eau.

**Rappel.** Le cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) donne la dérivée d'un produit : $(uv)' = u'v + uv'$. Un maximum se trouve là où la dérivée s'annule en passant du positif au négatif.

1. Montrez que l'aire de la section vaut $S(\theta) = 100 \sin\theta\,(1 + \cos\theta)$, en cm².
2. Que vaut-elle pour un pliage à angle droit ?
3. Trouvez l'angle qui rend $S$ maximale, entre 0 et $\dfrac{\pi}{2}$.
4. Combien gagne-t-on par rapport à l'angle droit ? L'angle doit-il être très précis ?

![Section de la gouttière : un fond de 10 centimètres et deux bords inclinés](img/trig-ex-gouttiere.svg)

**Sur le schéma.**

- **Trait noir.** La tôle : trois parties de 10 cm.
- **Zone bleue.** L'eau. Sa hauteur vaut $10 \sin\theta$.
- **Interprétation.** Trop ouverte, la gouttière est plate. Trop fermée, elle est étroite. Le meilleur angle est entre les deux.

**Solution**

1. **C'est un trapèze.** Hauteur : $10 \sin\theta$. Petite base : 10. Grande base : $10 + 20 \cos\theta$. L'aire vaut $\dfrac{10 + 10 + 20 \cos\theta}{2} \times 10 \sin\theta = 100 \sin\theta\,(1 + \cos\theta)$.

2. **100 cm².** $\sin\dfrac{\pi}{2} = 1$ et $\cos\dfrac{\pi}{2} = 0$.

3. **On dérive.**

::: demonstration

**Données.** $S(\theta) = 100 \sin\theta\,(1 + \cos\theta)$, avec $\theta$ dans $\left[0 \,; \dfrac{\pi}{2}\right]$, en radians.

**On cherche.** L'angle où $S$ est maximale.

**Raisonnement.** Démonstration directe : on étudie le signe de la dérivée.

:::: calcul Dériver, puis factoriser
- [3] Dérivée d'un produit : $\dfrac{S'(\theta)}{100} = \cos\theta\,(1 + \cos\theta) - \sin^2\theta$.
- [4] On remplace $\sin^2\theta$ par $1 - \cos^2\theta$ : $\dfrac{S'(\theta)}{100} = 2\cos^2\theta + \cos\theta - 1$.
- [4] On factorise : $\dfrac{S'(\theta)}{100} = (2\cos\theta - 1)(\cos\theta + 1)$. Le second facteur est positif.
- [1] La dérivée s'annule quand $\cos\theta = \dfrac{1}{2}$ :

  $$\theta = \frac{\pi}{3}$$

::::

**Conclusion.** Avant $\dfrac{\pi}{3}$, $\cos\theta > \dfrac{1}{2}$ et $S$ augmente. Après, elle diminue. Le maximum est atteint pour $\dfrac{\pi}{3}$ radian, soit 60°.

:::

4. **30 % de plus.** $S\left(\dfrac{\pi}{3}\right) = 100 \times \dfrac{\sqrt{3}}{2} \times \dfrac{3}{2} \approx 129{,}9$ cm². L'angle peut varier un peu : à 55° ou à 65°, on perd environ 1 %. Près d'un maximum, une petite erreur coûte peu.

```python run
from math import cos, pi, radians, sin


def section(degrees):
    angle = radians(degrees)
    return 100 * sin(angle) * (1 + cos(angle))


best = max(range(0, 91), key=section)
print("meilleur angle entier :", best, "degrés")
for degrees in (30, 45, 55, 60, 65, 90):
    area = section(degrees)
    loss = 100 * (1 - area / section(60))
    print(f"{degrees} degrés : {area:.1f} cm²,"
          f" perte {loss:.1f} %".replace(".", ","))
print(f"pi/3 radian = {180 / pi * (pi / 3):.0f} degrés")
```

**Ce que cela représente.**

- **Données.** Trois parties de 10 cm.
- **Méthode.** On résout $\cos\theta = \dfrac{1}{2}$ entre 0 et $\dfrac{\pi}{2}$.
- **Résultat.** $S\left(\dfrac{\pi}{3}\right) \approx 129{,}9$ cm².
- **Interprétation.** La même tôle, pliée autrement, laisse passer 30 % d'eau en plus. On retrouve un demi-hexagone régulier, comme chez les abeilles.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de solutions $\cos x = 0{,}5$ a-t-elle par tour ?
2. Quelle est la seconde solution de $\sin x = a$ ?
3. Quelle est la dérivée de $\cos(\omega x)$ ?
4. Que vérifier sur la calculatrice ?
5. Comment calculer $\cos(a + b)$ ? Quel cours lire ?

**Solution**

1. **Deux.** À revoir : [Deux points à la même hauteur](#deux-points-a-la-meme-hauteur).
2. **$\pi - \alpha$.** À revoir : [Résoudre sin x = a](#resoudre-sin-x-a).
3. **$-\omega \sin(\omega x)$.** À revoir : [Les deux fonctions](#les-deux-fonctions).
4. **Qu'elle est en radians.** À revoir : [Pièges classiques](#pieges-classiques).
5. **Avec une formule d'addition.** À revoir : [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md).

## L'essentiel

- Le cercle donne toutes les solutions, la calculatrice une seule.
- Cosinus : même abscisse. Sinus : même hauteur.
- Une inéquation se lit comme un arc de cercle.
- Trois résultats à connaître :
  - $\boldsymbol{\cos x = \cos \alpha}$ : $x = \pm \alpha + 2k\pi$
  - $\boldsymbol{\sin x = \sin \alpha}$ : $x = \alpha + 2k\pi$ ou $\pi - \alpha + 2k\pi$
  - $\boldsymbol{(\cos x)' = -\sin x}$ et $\boldsymbol{(\sin x)' = \cos x}$
- Image mentale : la grande roue qui passe deux fois à 20 mètres.

# Récapitulatif / antisèche

| Je veux | Je fais |
|---|---|
| $\cos x = a$ | $\alpha = \arccos a$, puis $\alpha$ et $-\alpha$ |
| $\sin x = a$ | $\alpha = \arcsin a$, puis $\alpha$ et $\pi - \alpha$ |
| $\cos x \leq a$ | l'arc à gauche de la droite |
| $\sin x \geq a$ | l'arc au-dessus de la droite |
| Un optimum | dérivée nulle, avec changement de signe |
| Une période | $\dfrac{2\pi}{\omega}$ |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm) : les contenus et les démonstrations attendus.

## Vidéos et liens

- [Vidéos : équations trigonométriques (YouTube)](https://www.youtube.com/results?search_query=equation+trigonometrique+cos+x+terminale+specialite+cours)
- [Radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) : les bases à revoir.
