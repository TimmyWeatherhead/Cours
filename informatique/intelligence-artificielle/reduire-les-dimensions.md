---
id: Timmy-INF-IAR-ACPR-004
titre: Réduire les dimensions, résumer cinquante mesures en deux
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, analyse en composantes principales, covariance, valeur propre, détection d'anomalie, compression]
metiers: [Développement avec l'IA, Qualité, Bases de données]
ordre: 4
resume: Une machine donne cinquante mesures par pièce, et personne ne sait lire un tableau de cinquante colonnes. L'analyse en composantes principales cherche le meilleur angle de vue, comme on tourne un objet pour reconnaître son ombre. Elle résume, elle compresse, et elle repère une pièce anormale que chaque mesure, seule, trouve correcte.
---

> **Fil rouge Intelligence artificielle** · **Vient de** : [apprendre par l'exemple](apprendre-par-l-exemple.md), [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) et [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) (mathématiques) · **Sert à** : [suivre un modèle en service](suivre-un-modele-en-service.md), [recherche par le sens](../bases-de-donnees/recherche-par-le-sens.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Admin.08 « Techniques d'intelligence artificielle » : « Analyse de données, réduction de dimensions » ; apprentissage critique AC34.03

**À la fin de ce cours, vous saurez :**

- préparer des mesures d'unités différentes (exercice 1) ;
- calculer une covariance et choisir le nombre d'axes (exercices 2 et 3) ;
- expliquer un axe à quelqu'un du métier (exercice 4) ;
- repérer une anomalie et compresser une image (exercices 5 et 6) ;
- démontrer quelle direction garde le plus d'information (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Reconnaître une ombre

Tenez une cafetière devant une lampe. De face, son ombre est un rond : on ne reconnaît rien. De profil, on voit le bec et l'anse. L'objet n'a pas changé. Vous avez choisi le **bon angle**.

Un tableau de données est un objet à cinquante dimensions. On cherche l'angle qui donne l'ombre la plus parlante, celle où les points s'étalent le plus.

::: facile
De face, l'ombre est un rond.
De profil, on reconnaît la cafetière.
On cherche le meilleur angle.
:::

## Deux mesures qui se répètent

La taille et la pointure d'une personne vont ensemble. Connaître l'une renseigne sur l'autre. Une seule information, « grand ou petit », résume presque les deux.

![Cinq points alignés en biais, avec un grand axe et un petit axe](img/acpr-axes.svg)

**Sur le schéma.**

- **Flèche bleue.** Le premier axe : les points s'y étalent beaucoup.
- **Flèche orange.** Le second axe : ils bougent à peine.
- **Interprétation.** Garder la position le long de la flèche bleue suffit presque.

::: facile
Taille et pointure vont ensemble.
1 seul nombre résume les 2.
On garde l'axe où les points s'étalent.
:::

## La pièce bizarre

Une personne de 1,60 m n'a rien d'étonnant. Une pointure 47 non plus. Les deux **ensemble** surprennent.

Un contrôle mesure par mesure laisse passer ce genre de cas. En regardant l'écart à l'axe principal, on le voit tout de suite.

::: facile
1,60 m : normal.
Pointure 47 : normal.
Les 2 ensemble : on vérifie.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Variance | l'étalement d'une mesure | 2 mm² |
| Covariance | deux mesures varient-elles ensemble ? | positive : elles montent ensemble |
| ACP (analyse en composantes principales) | la recherche des meilleurs axes | 50 mesures, 3 axes |
| Axe principal | une direction d'étalement maximal | « taille générale » |
| Valeur propre | la variance le long d'un axe | 3,6 |
| Part expliquée | ce qu'un axe garde du total | 90 % |

::: facile
Variance : combien ça s'étale.
Covariance : est-ce que ça bouge ensemble ?
Axe principal : le meilleur angle.
:::

# Les règles et les outils

## La recette

1. **Centrer.** On retire la moyenne de chaque colonne.
2. **Réduire**, si les unités diffèrent : on divise par l'écart type.
3. **Calculer la matrice de covariance** $C$. Pour deux mesures $x$ et $y$ centrées, sur $n$ pièces :

$$C = \begin{pmatrix} \text{var}(x) & \text{cov}(x, y) \\ \text{cov}(x, y) & \text{var}(y) \end{pmatrix} \qquad \text{cov}(x, y) = \frac{1}{n}\sum x_i\,y_i$$

4. **Chercher ses axes** : les vecteurs $u$ tels que $C\,u = \lambda\,u$. La matrice les allonge sans les tourner.
5. **Ranger** les axes, de la plus grande valeur $\lambda$ à la plus petite.
6. **Projeter** : le résumé d'une pièce est sa position sur les premiers axes.

## Combien d'axes garder ?

La somme des valeurs propres est la variance totale. La part de l'axe $i$ vaut :

$$\frac{\lambda_i}{\lambda_1 + \lambda_2 + \dots + \lambda_p}$$

- Pour un **dessin**, on garde deux axes.
- Pour un **résumé**, on s'arrête à 90 % environ, ou quand le gain devient minuscule.
- Pour une **prédiction**, on essaie, et l'on regarde la note de validation.

## Trouver le premier axe sans formule

On part d'une flèche au hasard. On la multiplie par $C$, on la ramène à la longueur 1, et l'on recommence. Elle tourne vers le premier axe, car c'est lui que la matrice allonge le plus.

Avec des millions de lignes, les bibliothèques font un calcul voisin, directement sur le tableau. On l'appelle la **décomposition en valeurs singulières**.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Apprendre par l'exemple<br/>(BAC+3)"] --> C["Réduire<br/>les dimensions (BAC+3)"]
    B["Algèbre linéaire<br/>(BAC+1)"] --> C
    C --> D["Suivre un modèle<br/>en service (BAC+3)"]
    C --> E["Recherche par le sens<br/>(BAC+3)"]
```

# Exemple travaillé

**Cinq pièces, deux cotes.** On mesure l'écart au plan, en centièmes de millimètre : (1 ; 1), (2 ; 3), (3 ; 2), (4 ; 5) et (5 ; 4).

**Étape 1, centrer.** Les deux moyennes valent 3. Les points deviennent (−2 ; −2), (−1 ; 0), (0 ; −1), (1 ; 2) et (2 ; 1).

**Étape 2, la matrice.** Chaque variance vaut $10/5 = 2$. La covariance vaut $(4 + 0 + 0 + 2 + 2)/5 = 1{,}6$.

**Étape 3, les axes.** Par symétrie, on essaie la flèche $(1 ; 1)$ : la matrice donne $(3{,}6 ; 3{,}6)$, donc $\lambda_1 = 3{,}6$. Avec $(1 ; -1)$, elle donne $(0{,}4 ; -0{,}4)$, donc $\lambda_2 = 0{,}4$.

**Étape 4, la part.** $3{,}6/4 = 90$ %. Un seul nombre par pièce garde 90 % de l'étalement.

**Étape 5, le sens.** Le premier axe est la moyenne des deux cotes, à un facteur près : « la pièce est globalement trop grande ». Le second est leur différence : « la pièce est de travers ». Le premier se corrige avec le réglage de l'outil, le second avec le montage.

```python run
from math import hypot

POINTS = [(1, 1), (2, 3), (3, 2), (4, 5), (5, 4)]
n = len(POINTS)
mx = sum(x for x, _ in POINTS) / n
my = sum(y for _, y in POINTS) / n
centred = [(x - mx, y - my) for x, y in POINTS]
var_x = sum(x * x for x, _ in centred) / n
var_y = sum(y * y for _, y in centred) / n
cov = sum(x * y for x, y in centred) / n


def show(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


print("variances", show(var_x), show(var_y),
      "covariance", show(cov))
u, v = 1.0, 0.0
for step in range(1, 9):
    a, b = var_x * u + cov * v, cov * u + var_y * v
    length = hypot(a, b)
    u, v = a / length, b / length
    if step in (1, 2, 4, 8):
        print(f"tour {step} : axe ({show(u, 3)} ; {show(v, 3)}),"
              f" valeur {show(length, 3)}")
print("part expliquée :",
      show(100 * length / (var_x + var_y), 0), "%")
print("résumés :", " ; ".join(show(x * u + y * v)
                              for x, y in centred))
```

# Pièges classiques

> **Piège classique** : mélanger les unités sans réduire. **Copie fautive :** « Température 800, épaisseur 0,002 : premier axe, la température. » **Diagnostic :** elle gagne parce que ses nombres sont grands. **Correction :** diviser chaque colonne par son écart type.

> **Piège n°2** : oublier de centrer. **Copie fautive :** « Le premier axe pointe vers le nuage. » **Diagnostic :** il montre où est la moyenne, et non comment les points varient. **Correction :** retirer la moyenne d'abord.

> **Piège n°3** : jeter un petit axe sans réfléchir. **Copie fautive :** « 2 % de variance, donc inutile. » **Diagnostic :** le défaut recherché se cache parfois là. **Correction :** pour une prédiction, vérifier avec la note de validation.

> **Piège n°4** : donner un nom trop vite à un axe. **Copie fautive :** « L'axe 2, c'est l'usure. » **Diagnostic :** le calcul ignore votre métier. **Correction :** regarder les pièces aux deux bouts de l'axe, puis en parler à l'atelier.

> **Piège n°5** : calculer les axes sur toutes les données. **Copie fautive :** « Je réduis, puis je coupe en entraînement et test. » **Diagnostic :** le test a influencé les axes. **Correction :** couper d'abord, puis calculer sur l'entraînement seul.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Réduire, ou pas ?

**Difficulté : 1/5**

**Énoncé.** Faut-il diviser par l'écart type ?

1. Dix diamètres, tous en micromètres, sur la même pièce.
2. Une température, une pression et un courant.
3. Les notes sur 20 d'une classe, dans six matières.

**Solution**

1. **Plutôt non.** Même unité : une cote qui bouge plus que les autres est une vraie information.
2. **Oui.** Comparer des degrés et des ampères n'a pas de sens.
3. **On peut choisir.** Sans réduire, la matière aux notes les plus étalées pèse davantage. En réduisant, toutes comptent autant.

## Exercice 2 — Une covariance à la main

**Difficulté : 2/5**

**Énoncé.** Quatre jours de mesures, déjà centrées. Température : −3, −1, 1, 3. Consommation : −2, 0, 0, 2.

1. Calculez les deux variances et la covariance.
2. Calculez le coefficient de corrélation, égal à la covariance divisée par le produit des écarts types.
3. Que dirait une covariance négative ?

**Solution**

1. **5, 2 et 3.** $20/4$, $8/4$ et $(6 + 0 + 0 + 6)/4$.
2. **0,95.** $3/\sqrt{5 \times 2} \approx 0{,}949$. Les deux montent presque ensemble.
3. **L'une monte quand l'autre descend**, comme la température dehors et le chauffage.

## Exercice 3 — Où s'arrêter ?

**Difficulté : 3/5**

**Énoncé.** Cinq mesures réduites donnent les valeurs propres 2,9 ; 1,2 ; 0,5 ; 0,3 et 0,1.

1. Pourquoi leur somme vaut-elle 5 ?
2. Calculez les parts cumulées.
3. Combien d'axes pour garder 80 % ? Et 90 % ?

**Solution**

1. **Chaque mesure réduite a une variance de 1.** Tourner les axes ne change pas le total.
2. **58, 82, 92, 98 et 100 %.**
3. **2, puis 3.** Le troisième axe apporte 10 points, et ajoute une colonne à lire.

![Parts de variance de chaque axe et part cumulée](img/acpr-ex-parts.svg)

**Sur le graphe.**

- **Barres bleues.** La part de chaque axe.
- **Ligne orange.** Le total cumulé.
- **Interprétation.** La ligne monte vite, puis s'aplatit. On s'arrête près du coude.

## Exercice 4 — Traduire un axe

**Difficulté : 3/5**

**Énoncé.** Sur une presse, le premier axe vaut : 0,6 × température + 0,6 × temps de chauffe + 0,5 × énergie − 0,1 × vitesse. Le second vaut : 0,9 × vitesse + 0,3 × énergie − 0,2 × température.

1. Donnez un nom simple à chaque axe.
2. Une pièce a un premier résumé très élevé. Que dire à l'opérateur ?
3. Pourquoi montrer les pièces en plus des nombres ?

**Solution**

1. **« Chauffe » et « cadence ».** Les plus grands coefficients donnent le nom.
2. **« Cette pièce a beaucoup chauffé : longtemps, fort, avec beaucoup d'énergie. »** On évite de parler de composante principale.
3. **Un nom peut tromper.** Voir les pièces extrêmes confirme l'idée, ou la corrige.

## Exercice 5 — Normale partout, bizarre ensemble

**Difficulté : 4/5**

**Énoncé.** On reprend l'exemple : moyennes 3 et 3, variances 2, valeurs propres 3,6 et 0,4. Une nouvelle pièce mesure (5 ; 1).

1. Chaque cote est-elle inhabituelle ?
2. Calculez sa position sur les deux axes.
3. Comparez avec l'écart type de chaque axe. Conclusion ?

**Solution**

1. **Non.** Chaque écart vaut 2, pour un écart type de 1,41. On a déjà vu 5 et 1.
2. **0 et 2,83.** Centrée, elle vaut $(2 ; -2)$. Sur le premier axe : $(2 - 2)/\sqrt{2} = 0$. Sur le second : $(2 + 2)/\sqrt{2} \approx 2{,}83$.
3. **À 4,5 écarts types sur le second axe.** $2{,}83/\sqrt{0{,}4} \approx 4{,}5$. La pièce est de travers. Un contrôle cote par cote l'aurait acceptée.

## Exercice 6 — Une photo plus légère

**Difficulté : 4/5**

**Énoncé.** Une image grise de 1 000 × 800 points est un tableau de nombres. On la remplace par $k$ couples de colonnes et de lignes, chacun avec un coefficient.

1. Combien de nombres faut-il garder pour $k = 50$ ?
2. Quel est le taux de réduction ?
3. À partir de quel $k$ ne gagne-t-on plus rien ?
4. Quelle image se compresse mal ainsi ?

**Solution**

1. **90 050.** $50 \times (1\,000 + 800 + 1)$.
2. **On garde 11 % des nombres.** $90\,050/800\,000$.
3. **À partir de 445.** $800\,000/1\,801 \approx 444{,}2$.
4. **Du bruit, ou une diagonale nette.** Chaque ligne diffère des autres. Un mur de briques bien droit se compresse très bien : ses lignes se répètent.

## Exercice 7 — Le meilleur angle (exercice pivot : trigonométrie)

**Difficulté : 5/5**

**Énoncé.** Deux mesures centrées ont pour variances $a$ et $b$, et pour covariance $c$. On projette les points sur une direction qui fait un angle $\theta$ avec l'axe horizontal.

**Rappel.** Le cours [formules d'addition](../../mathematiques/fil-3-trigonometrie/formules-addition.md) donne $\cos^2\theta = \dfrac{1 + \cos 2\theta}{2}$, $\sin^2\theta = \dfrac{1 - \cos 2\theta}{2}$ et $2 \sin\theta \cos\theta = \sin 2\theta$. Il montre aussi que $A \cos x + B \sin x$ a pour maximum $\sqrt{A^2 + B^2}$.

1. Écrivez la variance $V(\theta)$ des points projetés.
2. Démontrez la valeur de son maximum.
3. Retrouvez 3,6 et 0,4 avec $a = b = 2$ et $c = 1{,}6$. Quel est l'angle ?
4. Que se passe-t-il si $a = b$ et $c = 0$ ?

**Solution**

1. **$V(\theta) = a \cos^2\theta + 2c \sin\theta \cos\theta + b \sin^2\theta$.** La position projetée est $x \cos\theta + y \sin\theta$. On élève au carré, puis on prend la moyenne.

2. **On passe à l'angle double.**

::: demonstration

**Données.** Les nombres $a$, $b$ et $c$, et la formule de $V(\theta)$.

**On cherche.** La plus grande valeur de $V(\theta)$ quand $\theta$ varie.

**Raisonnement.** Démonstration directe : on remplace les carrés, puis on reconnaît une somme de cosinus et de sinus.

:::: calcul Faire apparaître l'angle double
- [3] On remplace : $V = a\,\dfrac{1 + \cos 2\theta}{2} + c \sin 2\theta + b\,\dfrac{1 - \cos 2\theta}{2}$.
- [3] On regroupe : $V = \dfrac{a + b}{2} + \dfrac{a - b}{2} \cos 2\theta + c \sin 2\theta$.
- [4] Le premier terme est fixe. Le reste est de la forme $A \cos x + B \sin x$, avec $x = 2\theta$.
- [1] Le maximum vaut :

  $$V_{\max} = \frac{a + b}{2} + \sqrt{\left(\frac{a - b}{2}\right)^2 + c^2}$$

::::

**Conclusion.** La variance maximale a la même unité que $a$ : le carré de l'unité de mesure. Le minimum s'obtient avec un signe moins, dans la direction perpendiculaire.

:::

3. **$2 + 1{,}6 = 3{,}6$ et $2 - 1{,}6 = 0{,}4$.** Avec $a = b$, on a $V = 2 + 1{,}6 \sin 2\theta$, maximal pour $\theta = 45°$.

4. **$V$ est constante.** Le nuage est rond : aucun angle ne vaut mieux qu'un autre, et réduire ferait tout perdre.

![Variance des points projetés selon l'angle, maximale à 45 degrés et minimale à 135 degrés](img/acpr-ex-angle.svg)

**Sur le graphe.**

- **Point rouge.** Le maximum, à 45°.
- **Point vert.** Le minimum, à 135°.
- **Interprétation.** Les deux axes sont perpendiculaires. Tourner la lampe d'un quart de tour fait passer de la meilleure ombre à la pire.

```python run
from math import atan2, cos, degrees, radians, sin, sqrt


def variance(a, b, c, angle):
    t = radians(angle)
    return (a * cos(t) ** 2 + b * sin(t) ** 2
            + 2 * c * sin(t) * cos(t))


def show(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for a, b, c in ((2, 2, 1.6), (5, 2, 3), (3, 3, 0)):
    best = max(range(180), key=lambda t: variance(a, b, c, t))
    root = sqrt(((a - b) / 2) ** 2 + c ** 2)
    top, low = (a + b) / 2 + root, (a + b) / 2 - root
    print(f"a={a} b={b} c={show(c, 1)} :"
          f" formule {show(top)} et {show(low)},"
          f" essai {show(variance(a, b, c, best))}")
    if root:
        exact = degrees(atan2(2 * c, a - b)) / 2
        print(f"   angle {show(exact, 1)}°,"
              f" part {show(100 * top / (a + b), 0)} %")
    else:
        print("   nuage rond : tous les angles se valent")
```

**Ce que cela représente.**

- **Données.** Deux variances et une covariance.
- **Méthode.** On maximise $V(\theta) = 2 + 1{,}6 \sin 2\theta$.
- **Résultat.** $V_{\max} = 3{,}6$ à 45°, soit 90 % du total.
- **Interprétation.** Un calcul de trigonométrie remplace des heures passées à tourner le nuage à la souris.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que cherche l'analyse en composantes principales ?
2. Pourquoi réduire les mesures ?
3. Que mesure une valeur propre ?
4. Comment repérer une pièce normale partout, et bizarre quand même ?
5. On veut prédire un défaut après avoir réduit. Quel cours explique comment vérifier le résultat ?

**Solution**

1. **Les directions où les points s'étalent le plus.** À revoir : [Reconnaître une ombre](#reconnaitre-une-ombre).
2. **Pour que l'unité ne décide pas à notre place.** À revoir : [La recette](#la-recette).
3. **La variance le long d'un axe.** À revoir : [Combien d'axes garder ?](#combien-d-axes-garder).
4. **En regardant son écart sur les petits axes.** À revoir : [Exercice 5](#exercice-5-normale-partout-bizarre-ensemble).
5. **Apprendre par l'exemple.** À revoir : [apprendre par l'exemple](apprendre-par-l-exemple.md).

## L'essentiel

- On cherche le meilleur angle pour regarder un nuage.
- On centre toujours, on réduit si les unités diffèrent.
- Les premiers axes résument, les derniers révèlent les anomalies.
- Un axe se traduit en mots du métier.
- Trois formules :
  - $\boldsymbol{C\,u = \lambda\,u}$ pour trouver un axe
  - $\boldsymbol{\lambda_i / \sum \lambda}$ pour sa part
  - $\boldsymbol{k\,(m + n + 1)}$ nombres pour résumer un tableau $m \times n$
- Image mentale : l'ombre de la cafetière.

# Récapitulatif / antisèche

| Je veux | Je fais | Je vérifie |
|---|---|---|
| Voir un tableau large | deux axes, un point par pièce | la part des deux axes |
| Résumer avant un modèle | assez d'axes pour 90 % | la note de validation |
| Repérer une anomalie | l'écart sur les petits axes | une dizaine de cas à la main |
| Compresser | $k$ couples | l'image obtenue, à l'œil |
| Expliquer | les plus grands coefficients | les pièces extrêmes |
| Suivre une courbe, un cercle | une autre méthode | cette analyse ne voit que des axes droits |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Admin.08.
- [scikit-learn, décomposer un signal en composantes](https://scikit-learn.org/stable/modules/decomposition.html) : la documentation officielle, en anglais.
- [Massachusetts Institute of Technology, cours de G. Strang](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) : matrices et données, avec les vidéos du cours, en anglais.
- [Université Stanford, cours CS229, *Machine Learning*](https://cs229.stanford.edu/) : la démonstration générale, en anglais.

## Vidéos et liens

- [Vidéos : comprendre l'analyse en composantes principales (YouTube)](https://www.youtube.com/results?search_query=analyse+en+composantes+principales+ACP+explication+intuitive+francais)
- [Moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) : une autre droite dans un nuage, avec un autre but.
