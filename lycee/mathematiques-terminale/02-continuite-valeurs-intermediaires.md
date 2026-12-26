---
id: Timmy-MAT-TLE-CONT-002
titre: Continuité et valeurs intermédiaires, prouver qu'une solution existe
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, continuité, valeurs intermédiaires, dichotomie, équation, point fixe]
ordre: 2
resume: Pour monter de 200 à 1 000 mètres en marchant, on passe forcément par 600 mètres. Cette évidence est un théorème, et elle prouve qu'une équation a une solution, même quand personne ne sait la calculer. Ce cours apprend à montrer qu'elle existe, qu'elle est seule, puis à l'encadrer aussi finement que voulu.
---

> **Fil rouge 1 (linéarité et suites)** · **Vient de** : [raisonnement par récurrence](01-raisonnement-par-recurrence.md), [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) · **Sert à** : [convexité](03-convexite-point-inflexion.md), [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · section « Continuité des fonctions d'une variable réelle » : « Théorème des valeurs intermédiaires », « Étudier les solutions d'une équation du type f(x) = k : existence, unicité, encadrement », suites définies par une relation de récurrence

**À la fin de ce cours, vous saurez :**

- reconnaître une fonction continue (exercice 1) ;
- prouver qu'une solution existe, et qu'elle est seule (exercices 2 et 3) ;
- encadrer une solution par dichotomie (exercice 4) ;
- éviter les fausses applications du théorème (exercice 5) ;
- trouver la limite d'une suite $u_{n+1} = f(u_n)$ (exercice 6), et graduer une cuve (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Monter sans sauter

Vous partez de 200 m d'altitude, et vous arrivez à 1 000 m, à pied. Êtes-vous passé par 600 m ? Oui, forcément. Personne ne peut dire **quand** sans regarder l'altimètre, mais c'est certain.

En hélicoptère, posé d'un sommet à l'autre dans un film coupé, ce n'est plus sûr : l'image saute. Le mot important est « sans sauter ».

Une fonction **continue** se trace sans lever le crayon.

![Une courbe continue traverse le niveau k ; une courbe avec un saut peut l'éviter](img/cont-saut.svg)

**Sur le schéma.**

- **À gauche.** La courbe monte sans saut : elle coupe le niveau $k$.
- **À droite.** Elle saute par-dessus : aucune solution.
- **Interprétation.** Sans la continuité, le théorème ne dit plus rien.

::: facile
Je monte de 200 à 1 000 mètres.
Je passe par 600 mètres.
C'est sûr, si je marche sans sauter.
:::

## Existe, seule, où ?

Pour une équation $f(x) = k$, on pose trois questions, dans l'ordre.

1. **Existe-t-elle ?** La courbe part sous $k$ et arrive au-dessus.
2. **Est-elle seule ?** Si la fonction monte **tout le temps**, elle ne peut pas repasser par $k$.
3. **Où est-elle ?** On coupe l'intervalle en deux, encore et encore.

::: facile
Question 1 : y a-t-il une solution ?
Question 2 : est-elle seule ?
Question 3 : où se trouve-t-elle ?
:::

## Deviner un nombre entre 1 et 1 000

Un ami pense à un nombre. À chaque essai, il dit « plus » ou « moins ». Vous proposez toujours le milieu. En dix essais, vous trouvez : à chaque réponse, la moitié des possibilités disparaît. C'est la **dichotomie**.

::: facile
Je propose le milieu.
On me dit « plus » ou « moins ».
La moitié des nombres disparaît.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Continue en $a$ | $f(x)$ se rapproche de $f(a)$ quand $x$ se rapproche de $a$ | $x^2$ partout |
| Strictement monotone | toujours croissante, ou toujours décroissante | $x^3$ |
| Valeur intermédiaire | un nombre entre $f(a)$ et $f(b)$ | 600 entre 200 et 1 000 |
| Encadrement | deux nombres qui entourent la solution | $0{,}68 < \alpha < 0{,}69$ |
| Point fixe | un nombre que la fonction laisse à sa place | $f(2) = 2$ |

::: facile
Continue : sans saut.
Monotone : toujours dans le même sens.
Encadrer : placer entre 2 nombres.
:::

# Les formules

## Le théorème, et son corollaire

- **Théorème des valeurs intermédiaires.** Si $f$ est continue sur $[a \,; b]$, alors tout nombre $k$ compris entre $f(a)$ et $f(b)$ est atteint **au moins une fois**.
- **Corollaire.** Si $f$ est en plus **strictement monotone** sur $[a \,; b]$, il est atteint **exactement une fois**.

Les fonctions usuelles sont continues là où elles sont définies : polynômes, racine carrée, exponentielle, logarithme, sinus et cosinus. Une fonction **dérivable** est continue.

## La précision d'une dichotomie

On part d'un intervalle de largeur $b - a$. Après $n$ étapes, la largeur vaut :

$$\ell_n = \frac{b - a}{2^n}$$

::: demonstration La largeur après n étapes

**Données.** $\ell_0 = b - a$. À chaque étape, on garde une moitié : $\ell_{n+1} = \dfrac{\ell_n}{2}$.

**On cherche.** À prouver $P(n)$ : « $\ell_n = \dfrac{b - a}{2^n}$ », pour tout entier $n \geq 0$.

**Raisonnement.** Démonstration par récurrence.

:::: calcul Diviser encore par deux
- [3] **Initialisation.** $2^0 = 1$, et $\ell_0 = b - a$ : $P(0)$ est vraie.
- [3] **Hérédité.** Soit $n \geq 0$ tel que $P(n)$ est vraie. Alors $\ell_{n+1} = \dfrac{1}{2} \times \dfrac{b - a}{2^n}$.
- [4] On utilise $2 \times 2^n = 2^{n+1}$.
- [1] On retrouve $P(n+1)$ :

  $$\ell_{n+1} = \frac{b - a}{2^{n+1}}$$

::::

**Conclusion.** La largeur a la même unité que $x$. Dix étapes la divisent par 1 024 : on gagne environ trois décimales.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

## La limite d'une suite qui se répète

Soit $u_{n+1} = f(u_n)$, avec $f$ continue. Si la suite converge vers $\ell$, dans l'intervalle où $f$ est continue, alors $\ell = f(\ell)$. On cherche donc la limite parmi les **points fixes**. Il faut d'abord prouver que la suite converge.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Récurrence<br/>(Terminale)"] --> C["Continuité et valeurs<br/>intermédiaires (Terminale)"]
    B["Suites et limites<br/>(Première et Terminale)"] --> C
    C --> D["Dichotomie<br/>(Première et Terminale)"]
    C --> E["Convexité<br/>(Terminale)"]
```

# Exemple travaillé

**Une équation que l'on ne sait pas résoudre.** On cherche les solutions de $x^3 + x = 1$ dans l'ensemble des réels.

**Étape 1, une fonction.** On pose $f(x) = x^3 + x$. C'est un polynôme : elle est continue partout.

**Étape 2, son sens.** $f'(x) = 3x^2 + 1 > 0$. Elle est strictement croissante.

**Étape 3, encadrer.** $f(0) = 0$ et $f(1) = 2$. Le nombre 1 est entre les deux.

**Étape 4, conclure.** Il existe **une seule** solution $\alpha$, et elle est entre 0 et 1. Ailleurs, il n'y en a pas : avant 0, $f(x) < 0$ ; après 1, $f(x) > 2$.

**Étape 5, préciser.** $f(0{,}5) = 0{,}625$, trop petit : $\alpha$ est entre 0,5 et 1. $f(0{,}75) \approx 1{,}17$, trop grand : entre 0,5 et 0,75. On continue.

**Étape 6, arrêter.** Après 10 étapes, la largeur est inférieure à 0,001. On trouve $\alpha \approx 0{,}682$.

![Courbe de x³ + x, coupée une seule fois par la droite y = 1](img/cont-exemple.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle monte sans arrêt et sans saut.
- **Droite orange.** Le niveau 1.
- **Interprétation.** Un seul croisement est possible, un peu avant 0,7.

```python run
def f(x):
    return x ** 3 + x


def bisect(function, target, low, high, width):
    """Increasing function; return the last interval."""
    steps = 0
    while high - low > width:
        middle = (low + high) / 2
        if function(middle) < target:
            low = middle
        else:
            high = middle
        steps += 1
    return low, high, steps


for width in (0.1, 0.001, 0.000001):
    low, high, steps = bisect(f, 1, 0, 1, width)
    print(f"{steps} étapes : entre {low:.7f} et {high:.7f}"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : oublier d'écrire « continue ». **Copie fautive :** « $f(0) < 1 < f(1)$, donc il y a une solution. » **Diagnostic :** une fonction qui saute peut éviter 1. **Correction :** « $f$ est continue, car c'est un polynôme. »

> **Piège n°2** : conclure « une seule » sans la monotonie. **Copie fautive :** « Le théorème donne la solution. » **Diagnostic :** il en donne **au moins** une. **Correction :** étudier le signe de la dérivée.

> **Piège n°3** : lire le théorème à l'envers. **Copie fautive :** « $f(a)$ et $f(b)$ sont positifs, donc $f(x) = 0$ n'a pas de solution. » **Diagnostic :** la courbe peut descendre, puis remonter. **Correction :** étudier les variations.

> **Piège n°4** : traverser une valeur interdite. **Copie fautive :** « $1/x$ vaut −1 en −1, et 1 en 1, donc elle s'annule. » **Diagnostic :** elle n'est pas définie en 0. **Correction :** travailler sur un intervalle où tout est défini.

> **Piège n°5** : résoudre $\ell = f(\ell)$ sans prouver la convergence. **Copie fautive :** « $u_{n+1} = 2 u_n$ avec $u_0 = 1$ : $\ell = 2\ell$, donc $\ell = 0$. » **Diagnostic :** cette suite tend vers $+\infty$. **Correction :** montrer d'abord qu'elle est croissante et majorée, par exemple.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Saut ou pas saut ?

**Difficulté : 1/5**

**Énoncé.** Ces grandeurs varient-elles de façon continue ?

1. La température d'un four, au cours du temps.
2. Le prix d'un timbre, selon la masse de la lettre.
3. Le nombre de clients dans un magasin, au cours du temps.

**Solution**

1. **Oui.** Pour passer de 20 à 200 °C, il passe par toutes les températures intermédiaires.
2. **Non.** Le prix saute à chaque palier de masse.
3. **Non.** On passe de 12 à 13 clients, sans 12,5.

## Exercice 2 — Au moins une

**Difficulté : 2/5**

**Énoncé.** On pose $f(x) = x^3 - 3x + 1$.

1. Calculez $f(-2)$, $f(0)$, $f(1)$ et $f(2)$.
2. Montrez que $f(x) = 0$ a au moins trois solutions entre −2 et 2.
3. Peut-elle en avoir quatre ?

**Solution**

1. **−1, 1, −1 et 3.**
2. **La fonction est continue, et change de signe trois fois** : entre −2 et 0, entre 0 et 1, puis entre 1 et 2. Chaque changement de signe donne au moins une solution.
3. **Non.** Une équation de degré 3 a au plus trois solutions réelles. Il y en a donc exactement trois.

## Exercice 3 — Exactement une

**Difficulté : 3/5**

**Énoncé.** On cherche les solutions de $\mathrm{e}^x = 3 - x$.

1. Ramenez-vous à une équation $g(x) = 3$.
2. Montrez qu'elle a une seule solution $\alpha$, entre 0 et 1.
3. Encadrez $\alpha$ à 0,1 près.

**Solution**

1. **$g(x) = \mathrm{e}^x + x$.**
2. **Continue et strictement croissante**, car $g'(x) = \mathrm{e}^x + 1 > 0$. De plus $g(0) = 1$ et $g(1) = \mathrm{e} + 1 \approx 3{,}72$. Le nombre 3 est entre les deux : il est atteint une seule fois. Hors de $[0 \,; 1]$, la croissance interdit une autre solution.
3. **Entre 0,7 et 0,8.** $g(0{,}7) \approx 2{,}71$ et $g(0{,}8) \approx 3{,}03$.

## Exercice 4 — Combien d'étapes ?

**Difficulté : 3/5**

**Énoncé.** On cherche une solution dans un intervalle de largeur 1, par dichotomie.

1. Quelle est la largeur après 5 étapes ?
2. Combien d'étapes pour descendre sous 0,001 ? Sous un millionième ?
3. Une autre méthode essaie 0,001, puis 0,002, et ainsi de suite. Combien d'essais au pire ?

**Solution**

1. **0,031 25.** $1/32$.
2. **10, puis 20 étapes.** $2^{10} = 1\,024$ et $2^{20} = 1\,048\,576$.
3. **1 000 essais**, contre 10. Et un million, contre 20.

## Exercice 5 — Vrai ou faux ?

**Difficulté : 4/5**

**Énoncé.** Répondez par vrai ou faux, avec une preuve ou un contre-exemple.

1. Si $f$ est continue sur $[0 \,; 1]$, avec $f(0) = f(1) = 2$, alors $f$ ne s'annule pas.
2. Si $f$ est continue et strictement croissante sur $\mathbb{R}$, alors $f(x) = 0$ a une solution.
3. Tout polynôme de degré 3 s'annule au moins une fois.

**Solution**

1. **Faux.** $f(x) = 2 - 8x(1 - x)$ vaut 2 aux deux bouts, et 0 en 0,5.
2. **Faux.** $\mathrm{e}^x$ est continue et strictement croissante. Elle reste toujours positive.
3. **Vrai.** Ses limites en $-\infty$ et en $+\infty$ sont infinies, de signes contraires. Il prend donc une valeur négative et une valeur positive. Il est continu : il s'annule entre les deux.

## Exercice 6 — La touche racine carrée

**Difficulté : 4/5**

**Énoncé.** On part de $u_0 = 0$, et l'on pose $u_{n+1} = \sqrt{2 + u_n}$.

1. Calculez $u_1$, $u_2$ et $u_3$, à 0,001 près.
2. Démontrez par récurrence que $0 \leq u_n \leq u_{n+1} \leq 2$.
3. Montrez que la suite converge, puis trouvez sa limite.

**Solution**

1. **1,414, 1,848 et 1,962.**
2. **Initialisation :** $0 \leq 0 \leq 1{,}414 \leq 2$. **Hérédité :** la fonction $x \mapsto \sqrt{2 + x}$ est croissante. Si $0 \leq u_n \leq u_{n+1} \leq 2$, alors $\sqrt{2} \leq u_{n+1} \leq u_{n+2} \leq \sqrt{4} = 2$, et $\sqrt{2} \geq 0$. **Conclusion :** l'encadrement est vrai pour tout $n$.
3. **Elle est croissante et majorée par 2 : elle converge.** La fonction est continue, donc $\ell = \sqrt{2 + \ell}$. On élève au carré : $\ell^2 - \ell - 2 = 0$, soit $\ell = 2$ ou $\ell = -1$. La limite est positive : $\ell = 2$.

## Exercice 7 — Graduer une cuve ronde (exercice pivot : volumes)

**Difficulté : 5/5**

**Énoncé.** Une cuve a la forme d'une boule de 1 m de rayon. Remplie jusqu'à la hauteur $h$, elle contient $V(h) = \dfrac{\pi h^2 (3 - h)}{3}$ mètres cubes. On veut graver sur une règle la hauteur qui correspond à 1 m³.

**Rappel.** Le cours [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md) donne la dérivée de $h^n$ : $n\,h^{n-1}$. Une fonction dont la dérivée est strictement positive sur un intervalle ouvert est strictement croissante sur l'intervalle fermé, si elle y est continue.

1. Vérifiez la formule pour une cuve vide, puis pleine.
2. Démontrez que chaque volume entre 0 et le plein correspond à une seule hauteur.
3. Trouvez la hauteur pour 1 m³, au millimètre.
4. Les graduations tous les 0,5 m³ sont-elles régulièrement espacées ?

**Solution**

1. **0 et $\dfrac{4\pi}{3} \approx 4{,}19$ m³.** $V(2) = \dfrac{\pi \times 4 \times 1}{3}$ : c'est bien le volume d'une boule de rayon 1.

2. **On étudie $V$ sur $[0 \,; 2]$.**

::: demonstration

**Données.** $V(h) = \dfrac{\pi}{3}\,(3h^2 - h^3)$, pour $h$ dans $[0 \,; 2]$. Un volume $k$ tel que $0 \leq k \leq V(2)$.

**On cherche.** À prouver que $V(h) = k$ a une seule solution.

**Raisonnement.** Démonstration directe : on montre que $V$ est continue et strictement croissante.

:::: calcul Le signe de la dérivée
- [3] $V$ est un polynôme : elle est continue et dérivable. $V'(h) = \dfrac{\pi}{3}\,(6h - 3h^2)$.
- [4] On met $3h$ en facteur. Sur $]0 \,; 2[$, $h$ et $2 - h$ sont strictement positifs.
- [1] La dérivée est strictement positive entre 0 et 2 :

  $$V'(h) = \pi\,h\,(2 - h) > 0$$

::::

**Conclusion.** $V$ est continue et strictement croissante de 0 à $V(2)$. D'après le corollaire, il existe une seule hauteur, en mètres, pour chaque volume $k$.

:::

3. **63,6 cm.** Une dichotomie sur $[0 \,; 2]$ donne $h \approx 0{,}636$ m.

4. **Non.** Elles sont serrées au milieu, où la cuve est large, et écartées en bas et en haut. $V'(h)$ est justement l'aire de la surface du liquide.

![Volume selon la hauteur, et lecture de la hauteur pour 1 mètre cube](img/cont-ex-cuve.svg)

**Sur le graphe.**

- **Courbe bleue.** Le volume, qui monte vite au milieu.
- **Trait rouge.** 1 m³ correspond à une seule hauteur.
- **Interprétation.** La courbe est coupée une seule fois par chaque horizontale : la règle est fiable.

```python run
from math import pi


def volume(height):
    return pi * height ** 2 * (3 - height) / 3


def height_for(target):
    low, high = 0.0, 2.0
    while high - low > 0.00001:
        middle = (low + high) / 2
        if volume(middle) < target:
            low = middle
        else:
            high = middle
    return (low + high) / 2


previous = 0.0
for half in range(1, 9):
    height = height_for(half / 2)
    gap = height - previous
    print(f"{half / 2:.1f} m³ : {100 * height:5.1f} cm,"
          f" écart {100 * gap:4.1f} cm".replace(".", ","))
    previous = height
```

**Ce que cela représente.**

- **Données.** Une formule de volume, que l'on ne sait pas inverser à la main.
- **Méthode.** On prouve $V'(h) = \pi\,h\,(2 - h) > 0$, puis on encadre.
- **Résultat.** $h \approx 0{,}636$ m pour 1 m³.
- **Interprétation.** Le théorème garantit que la règle a un sens. La dichotomie la grave.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que garantit le théorème des valeurs intermédiaires ?
2. Que faut-il en plus pour une solution unique ?
3. De combien l'intervalle rétrécit-il à chaque étape ?
4. Où chercher la limite d'une suite $u_{n+1} = f(u_n)$ ?
5. Comment écrire la boucle qui coupe en deux ? Quel cours lire ?

**Solution**

1. **Au moins une solution, si la fonction est continue.** À revoir : [Le théorème, et son corollaire](#le-theoreme-et-son-corollaire).
2. **La stricte monotonie.** À revoir : [Existe, seule, où ?](#existe-seule-ou).
3. **De moitié.** À revoir : [La précision d'une dichotomie](#la-precision-d-une-dichotomie).
4. **Parmi les points fixes, si la suite converge.** À revoir : [La limite d'une suite qui se répète](#la-limite-d-une-suite-qui-se-repete).
5. **La dichotomie.** À revoir : [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md).

## L'essentiel

- Continue : la courbe se trace sans lever le crayon.
- Continue, et de part et d'autre de $k$ : au moins une solution.
- Strictement monotone en plus : une seule solution.
- La dichotomie gagne trois décimales en dix étapes.
- Deux résultats à connaître :
  - $\boldsymbol{\ell_n = \dfrac{b - a}{2^n}}$ pour la largeur
  - $\boldsymbol{\ell = f(\ell)}$ pour la limite d'une suite convergente
- Image mentale : le marcheur qui passe par 600 mètres.

# Récapitulatif / antisèche

| Je veux | J'écris | Mot à ne pas oublier |
|---|---|---|
| Une solution au moins | $f(a) < k < f(b)$ | continue |
| Une seule solution | $f'$ garde le même signe strict | strictement |
| Aucune autre ailleurs | le sens de variation hors de l'intervalle | croissante, décroissante |
| Un encadrement | $f(0{,}68) < k < f(0{,}69)$ | arrondir vers l'extérieur |
| Une limite | convergente, puis $\ell = f(\ell)$ | continue en $\ell$ |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm) : les contenus et les démonstrations attendus.

## Vidéos et liens

- [Vidéos : théorème des valeurs intermédiaires (YouTube)](https://www.youtube.com/results?search_query=theoreme+des+valeurs+intermediaires+terminale+specialite+cours)
- [Raisonnement par récurrence](01-raisonnement-par-recurrence.md) : pour encadrer une suite.
