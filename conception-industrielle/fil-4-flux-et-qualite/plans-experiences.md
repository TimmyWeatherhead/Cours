---
id: Timmy-IND-FLQ-PLEX-003
titre: Plans d'expériences, régler une machine en peu d'essais
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, plan d'expériences, facteur, interaction, effet, plan factoriel, réglage]
metiers: [Méthodes, Qualité, Réglage machine]
ordre: 3
resume: On monte la température, le collage est meilleur. On monte la pression, le collage est meilleur aussi. On monte les deux ensemble, et tout se décolle. Changer un seul réglage à la fois cache ce genre de piège. Ce cours apprend à choisir quelques essais bien placés, à calculer l'effet de chaque réglage, à repérer ceux qui agissent ensemble, et à distinguer un effet réel du hasard.
---

> **Fil rouge 4 (flux et qualité en production)** · **Vient de** : [maîtrise statistique des procédés et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md), [estimation et tests](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) (fil 4 de mathématiques) · **Sert à** : [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md) (management de projet), [qualifier un moyen de production](../fil-3-acquisition-et-integration/qualifier-moyen-production.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, parcours Management de process industriel (MPI), ressource R5.MPI.13 « Management », « Outils pour l'amélioration d'un processus industriel » : « Mettre en œuvre un plan d'expérience »

**À la fin de ce cours, vous saurez :**

- calculer l'effet d'un réglage et une interaction (exercices 1 et 2) ;
- coder un réglage et prévoir un résultat (exercice 3) ;
- protéger les essais d'une dérive (exercice 4) ;
- réduire le nombre d'essais en connaissant le risque (exercices 5 et 6) ;
- expliquer pourquoi un plan est plus précis qu'un essai à la fois (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** L'entreprise et les valeurs des exemples sont inventées.

# Ce que la notion représente

## Deux bonnes idées qui se détruisent

Un atelier colle des plaques. Il mesure la résistance du joint, en mégapascals (MPa). Il part de 60 °C et 2 bar, et obtient 12.

- À 80 °C, la résistance passe à 16. « Il faut chauffer. »
- Retour à 60 °C, puis 4 bar : 15. « Il faut presser. »
- On fait donc les deux : 80 °C et 4 bar. Résultat : **11**, le pire de tous.

À chaud, la colle est très fluide. Une forte pression la chasse du joint. Les réglages agissent **ensemble**, et un essai à la fois ne pouvait pas le dire.

::: facile
Chauffer aide.
Presser aide aussi.
Chauffer et presser ensemble abîme tout.
Il faut essayer les combinaisons.
:::

## Voir une interaction

![Résistance selon la température, pour deux pressions ; les deux droites se croisent](img/doe-interaction.svg)

**Sur le graphe.**

- **Ligne bleue.** À 2 bar, chauffer améliore le collage.
- **Ligne rouge.** À 4 bar, chauffer le dégrade.
- **Interprétation.** Des droites parallèles : chaque réglage agit seul. Des droites qui se croisent : ils agissent ensemble. C'est une **interaction**.

La question « la température est-elle bonne ? » n'a pas de réponse. Il faut demander : « à quelle pression ? »

::: facile
2 lignes parallèles : chacun agit seul.
2 lignes croisées : ils agissent ensemble.
:::

## Peu d'essais, bien placés

Goûter une soupe en changeant le sel, puis le poivre, prend du temps. Un cuisinier malin prépare quatre bols : sans rien, avec sel, avec poivre, avec les deux. Chaque bol renseigne **à la fois** sur le sel et sur le poivre.

Un **plan d'expériences** fait de même. On choisit les réglages à étudier, deux valeurs pour chacun, et l'on essaie toutes les combinaisons.

::: facile
On prépare une liste d'essais.
Chaque essai parle de tous les réglages.
On apprend plus avec moins d'essais.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Facteur | un réglage que l'on fait varier | la température |
| Niveau | une valeur essayée, codée −1 ou +1 | 60 °C et 80 °C |
| Réponse | ce que l'on mesure | la résistance |
| Effet | ce que change le passage de −1 à +1 | −1 MPa |
| Bruit | l'écart entre deux essais identiques | 0,4 MPa |
| Plan $2^k$ | toutes les combinaisons de $k$ facteurs à deux niveaux | 8 essais pour 3 facteurs |

::: facile
Facteur : un bouton que l'on tourne.
Réponse : ce que l'on mesure.
Effet : ce que change le bouton.
:::

# Les règles et les outils

## Calculer un effet

L'effet d'un facteur est la moyenne des réponses au niveau haut, moins la moyenne au niveau bas :

- pour la température : $E_A = \dfrac{16 + 11}{2} - \dfrac{12 + 15}{2} = 0$ ;
- pour la pression : $E_B = \dfrac{15 + 11}{2} - \dfrac{12 + 16}{2} = -1$.

La température a un effet **nul**, alors qu'elle change tout ! Les deux moitiés se compensent. Il faut donc toujours calculer l'interaction.

## Calculer une interaction

On multiplie les signes des deux colonnes, et l'on applique la même règle à la nouvelle colonne.

| Essai | A (température) | B (pression) | A × B | Résistance |
|---|---|---|---|---|
| 1 | −1 | −1 | +1 | 12 |
| 2 | +1 | −1 | −1 | 16 |
| 3 | −1 | +1 | −1 | 15 |
| 4 | +1 | +1 | +1 | 11 |

$E_{AB} = \dfrac{12 + 11}{2} - \dfrac{16 + 15}{2} = -4$. C'est elle, la grande information du plan.

## Écrire un modèle

On prévoit la réponse avec les niveaux codés $x_A$ et $x_B$ :

$$\hat{y} = m + \frac{E_A}{2}\,x_A + \frac{E_B}{2}\,x_B + \frac{E_{AB}}{2}\,x_A\,x_B$$

Ici, $m$ est la moyenne des essais : 13,5. On divise les effets par 2, car passer de −1 à +1 fait **deux** pas.

::: demonstration D'où viennent les coefficients

**Données.** Un plan de $N$ essais, où chaque colonne de signes contient autant de +1 que de −1. Le produit de deux colonnes différentes a aussi une somme nulle. On cherche un modèle $\hat{y} = m + \sum_j b_j\,x_j$.

**On cherche.** Les nombres $m$ et $b_j$ qui rendent la plus petite possible la somme $S$ des carrés des écarts.

**Raisonnement.** Démonstration directe : au minimum, la dérivée de $S$ par rapport à chaque nombre est nulle.

:::: calcul Annuler les dérivées
- [3] La dérivée par rapport à $b_j$ vaut $-2\sum_i x_{ij}\,(y_i - \hat{y}_i)$. Elle est nulle quand $\sum_i x_{ij}\,y_i = \sum_i x_{ij}\,\hat{y}_i$.
- [3] Dans le membre de droite, tous les produits de colonnes différentes disparaissent. Il reste $b_j \sum_i x_{ij}^2 = N\,b_j$.
- [4] Donc $b_j = \dfrac{1}{N}\sum_i x_{ij}\,y_i$. La colonne contient $N/2$ fois +1 et $N/2$ fois −1 : cette somme vaut $\dfrac{N}{2}\,E_j$.
- [1] On trouve :

  $$b_j = \frac{E_j}{2}$$

::::

**Conclusion.** Chaque coefficient est la moitié de l'effet, dans l'unité de la réponse. Il se calcule sans tenir compte des autres facteurs : c'est la force d'un plan équilibré.

**Source.** [Université d'État de Pennsylvanie, plans factoriels à deux niveaux](https://online.stat.psu.edu/stat503/lesson/6)

:::

## Distinguer un effet du hasard

Refaire le même essai ne donne jamais exactement le même nombre. On mesure ce bruit avec quelques essais identiques, souvent **au centre** du domaine, entre les deux niveaux.

Si leur écart type est $s$, celui d'un effet calculé sur $N$ essais vaut $2s/\sqrt{N}$. On multiplie par un coefficient de Student pour obtenir une limite. Un effet plus petit que cette limite peut venir du hasard.

## Les règles d'un essai honnête

- **Tirer l'ordre au sort.** La machine chauffe, l'outil s'use : le hasard répartit cette dérive.
- **Vérifier la mesure avant.** Un instrument trop imprécis cache les effets.
- **Écarter assez les niveaux.** Trop proches, ils se perdent dans le bruit. Trop loin, la machine casse.
- **Confirmer.** On refait quelques essais au réglage retenu, avant de changer la gamme.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Carte de contrôle<br/>et capabilité<br/>(BAC+2)"] --> C["Plans d'expériences<br/>(BAC+3)"]
    B["Estimation et tests<br/>(BAC+2)"] --> C
    C --> D["Lean Six Sigma<br/>phase Améliorer"]
    C --> E["Qualifier un moyen<br/>(BAC+3)"]
```

Le plan trouve le bon réglage. La [carte de contrôle](../../mathematiques/fil-4-statistiques/msp-capabilite.md) vérifie ensuite qu'il tient.

# Exemple travaillé

**Réduire les rayures d'une pièce percée.** On mesure la rugosité, en dixièmes de micromètre : plus elle est basse, mieux c'est. Trois facteurs : l'avance (A), la vitesse de coupe (B) et la marque du lubrifiant (C).

**Étape 1, huit essais, dans un ordre tiré au sort.**

| A | B | C | Rugosité |
|---|---|---|---|
| −1 | −1 | −1 | 23,2 |
| +1 | −1 | −1 | 24,7 |
| −1 | +1 | −1 | 15,3 |
| +1 | +1 | −1 | 25,4 |
| −1 | −1 | +1 | 22,6 |
| +1 | −1 | +1 | 25,3 |
| −1 | +1 | +1 | 14,8 |
| +1 | +1 | +1 | 24,9 |

**Étape 2, le bruit.** Trois essais au centre donnent 22,1, puis 21,6 et 22,3. Leur écart type est de 0,36. Le coefficient de Student pour trois essais vaut 4,30. La limite est donc $4{,}30 \times 2 \times 0{,}36/\sqrt{8} \approx 1{,}1$.

**Étape 3, les effets.** Trois dépassent la limite : A (+6,1), B (−3,85) et l'interaction A × B (+4). Les autres restent sous 0,4.

**Étape 4, décider.** Le meilleur réglage est une avance **basse** et une vitesse **haute**. Le modèle prévoit alors 15,05. Le lubrifiant ne change rien : on achète le moins cher.

**Étape 5, confirmer.** Trois pièces au nouveau réglage donnent 15,4, puis 14,7 et 15,2. La gamme est modifiée.

![Effets calculés, comparés à la limite du hasard : seuls A, B et leur interaction la dépassent](img/doe-effets.svg)

**Sur le graphe.**

- **Barres orange.** Les effets réels, au-delà de la limite.
- **Barres grises.** Des effets que le hasard suffit à expliquer.
- **Interprétation.** Un effet non significatif est aussi une bonne nouvelle : ce réglage est libre.

```python run
from itertools import product
from statistics import stdev

RUNS = [(a, b, c) for c, b, a in product((-1, 1), repeat=3)]
ROUGHNESS = [23.2, 24.7, 15.3, 25.4, 22.6, 25.3, 14.8, 24.9]
CENTRE = [22.1, 21.6, 22.3]
STUDENT = 4.303                     # 3 repeats, 95 % confidence
COLUMNS = {"A": (0,), "B": (1,), "C": (2,), "AB": (0, 1),
           "AC": (0, 2), "BC": (1, 2), "ABC": (0, 1, 2)}


def sign(run, column):
    result = 1
    for index in column:
        result *= run[index]
    return result


def effect(column):
    total = sum(sign(r, column) * y for r, y in zip(RUNS, ROUGHNESS))
    return total / (len(RUNS) / 2)


limit = STUDENT * 2 * stdev(CENTRE) / len(RUNS) ** 0.5
print(f"limite du hasard : {limit:.2f}".replace(".", ","))
for name, column in COLUMNS.items():
    value = effect(column)
    verdict = "réel" if abs(value) > limit else "hasard possible"
    print(f"{name:3} {value:+.2f} {verdict}".replace(".", ","))

mean = sum(ROUGHNESS) / len(ROUGHNESS)
best = min(product((-1, 1), repeat=2), key=lambda s: mean
           + (effect((0,)) * s[0] + effect((1,)) * s[1]
              + effect((0, 1)) * s[0] * s[1]) / 2)
forecast = mean + (effect((0,)) * best[0] + effect((1,)) * best[1]
                   + effect((0, 1)) * best[0] * best[1]) / 2
print("réglage (avance, vitesse) :", best,
      f"prévision {forecast:.2f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : changer un réglage à la fois. **Copie fautive :** « Chacun améliore, donc les deux ensemble aussi. » **Diagnostic :** l'interaction reste invisible. **Correction :** essayer les quatre combinaisons.

> **Piège n°2** : jeter un facteur dont l'effet moyen est nul. **Copie fautive :** « La température n'a aucun effet. » **Diagnostic :** elle aide à 2 bar et nuit à 4 bar. **Correction :** regarder l'interaction avant de conclure.

> **Piège n°3** : faire les essais dans l'ordre du tableau. **Copie fautive :** « D'abord tous les essais à basse pression, c'est plus pratique. » **Diagnostic :** la machine a chauffé entre-temps. On mesure l'heure, et non la pression. **Correction :** tirer l'ordre au sort.

> **Piège n°4** : croire tout effet calculé. **Copie fautive :** « Le lubrifiant fait gagner 0,25. » **Diagnostic :** deux essais identiques diffèrent déjà de 0,5. **Correction :** comparer à la limite du hasard.

> **Piège n°5** : prévoir hors du domaine. **Copie fautive :** « À 120 °C, le modèle annonce 24 MPa. » **Diagnostic :** la colle brûle à 100 °C, et le modèle l'ignore. **Correction :** rester entre les niveaux essayés, ou faire de nouveaux essais.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un seul facteur

**Difficulté : 1/5**

**Énoncé.** Une soudure tient 410 et 430 N à courant faible, 500 et 480 N à courant fort.

1. Quel est l'effet du courant ?
2. Deux soudures identiques diffèrent souvent de 20 N. L'effet paraît-il réel ?

**Solution**

1. **+70 N.** $490 - 420 = 70$.
2. **Oui, probablement.** L'effet dépasse trois fois l'écart habituel. On le confirmerait avec quelques essais de plus.

## Exercice 2 — Quatre essais, trois informations

**Difficulté : 2/5**

**Énoncé.** Un plan $2^2$ mesure un temps de séchage, en minutes. Dans l'ordre (−,−), (+,−), (−,+), (+,+), on trouve 30, 24, 26, 20. A est la ventilation, B la température.

1. Calculez $E_A$, $E_B$ et $E_{AB}$.
2. Que dit l'interaction ?
3. Quel est le réglage le plus rapide ?

**Solution**

1. **−6, −4 et 0.** $E_A = 22 - 28$, $E_B = 23 - 27$, et $E_{AB} = (30 + 20)/2 - (24 + 26)/2 = 0$.
2. **Les deux facteurs agissent chacun de leur côté.** La ventilation fait gagner 6 min, à froid comme à chaud.
3. **Les deux au niveau haut : 20 min.** Sans interaction, on peut additionner les gains.

## Exercice 3 — Prévoir entre deux niveaux

**Difficulté : 3/5**

**Énoncé.** On reprend le collage : $\hat{y} = 13{,}5 - 0{,}5\,x_B - 2\,x_A\,x_B$. La température va de 60 à 80 °C, la pression de 2 à 4 bar.

1. Vérifiez le modèle à 80 °C et 2 bar.
2. Quel est le code de 75 °C ? Celui de 2,5 bar ?
3. Prévoyez la résistance à ce réglage.

**Solution**

1. **16 MPa, comme l'essai.** Avec $x_A = 1$ et $x_B = -1$ : $13{,}5 + 0{,}5 + 2 = 16$.
2. **0,5 et −0,5.** Le centre est 70 °C, et la demi-largeur 10 °C : $(75 - 70)/10 = 0{,}5$. De même, $(2{,}5 - 3)/1 = -0{,}5$.
3. **14,25 MPa.** $13{,}5 + 0{,}25 + 2 \times 0{,}25 = 14{,}25$.

## Exercice 4 — La machine qui chauffe

**Difficulté : 3/5**

**Énoncé.** En réalité, aucun des deux facteurs n'agit : la réponse vaut 50. Mais la machine chauffe, et chaque essai ajoute 1 à la mesure. On fait les essais dans l'ordre du tableau : (−,−), (+,−), (−,+), (+,+). On lit 50, 51, 52, 53.

1. Quels effets trouve-t-on ?
2. Même calcul si l'ordre tiré au sort est (+,−), (−,+), (+,+), (−,−).
3. Le tirage au sort supprime-t-il la dérive ?

**Solution**

1. **$E_A = 1$ et $E_B = 2$.** Deux effets qui n'existent pas ! L'ordre du tableau a rangé toutes les pressions hautes à la fin.
2. **$E_A = -1$ et $E_B = 0$.** Les réponses deviennent 53 pour (−,−), 50 pour (+,−), 51 pour (−,+) et 52 pour (+,+).
3. **Non, il l'empêche de viser toujours le même facteur.** La dérive devient du bruit. Mieux : laisser chauffer la machine avant de commencer.

## Exercice 5 — La moitié des essais

**Difficulté : 4/5**

**Énoncé.** Un essai coûte 150 €. On veut étudier cinq facteurs.

1. Combien coûte le plan complet ? Et la moitié du plan ?
2. Dans l'exemple travaillé, on ne garde que les quatre essais où le signe de C est le produit des signes de A et de B. Calculez l'effet de C.
3. Le plan complet donnait −0,25. Que s'est-il passé ?

**Solution**

1. **4 800 € et 2 400 €.** $2^5 = 32$ essais, puis 16.
2. **+3,75.** Les essais gardés donnent 22,6, 24,7, 15,3 et 24,9. L'effet vaut $(22{,}6 + 24{,}9)/2 - (24{,}7 + 15{,}3)/2 = 23{,}75 - 20$.
3. **On a mesuré C et l'interaction A × B ensemble.** Leurs colonnes de signes sont identiques. La somme des vrais effets, $-0{,}25 + 4$, redonne 3,75. On dit que ces effets sont **confondus**.

Un demi-plan se choisit donc avec soin. On confond ce que l'on cherche avec des interactions peu probables, entre trois ou quatre facteurs.

## Exercice 6 — Le sommet entre deux niveaux

**Difficulté : 4/5**

**Énoncé.** Un four donne un rendement de 70 % à 150 °C, et de 74 % à 190 °C. Trois essais à 170 °C donnent 81, 80 et 82 %.

1. Quel est l'effet de la température ? Que prévoit le modèle à deux niveaux au centre ?
2. Que montre l'écart avec la mesure ?
3. Avec $x = -1, 0, 1$, trouvez la fonction $a\,x^2 + b\,x + c$ qui passe par les trois points. Où est son maximum ?

**Solution**

1. **+4 points, et 72 % au centre.**
2. **La réponse est courbe.** Il manque 9 points au modèle : bien plus que le bruit.
3. **$-9x^2 + 2x + 81$, avec un maximum vers 172 °C.** On lit $c = 81$. La demi-différence donne $b = 2$. Puis $a = 72 - 81 = -9$. Le sommet est en $x = -b/(2a) = 2/18 \approx 0{,}11$, soit $170 + 0{,}11 \times 20 \approx 172$ °C.

![Rendement du four selon la température ; la courbe passe par 70, 81 et 74 et culmine vers 172 degrés](img/doe-ex-courbure.svg)

**Sur le graphe.**

- **Droite grise.** Ce que l'on croit avec deux niveaux.
- **Courbe verte.** Ce que montrent les trois points.
- **Interprétation.** Trois essais au centre servent deux fois : ils mesurent le bruit, et ils révèlent une courbure.

## Exercice 7 — Pourquoi un plan voit mieux (exercice pivot : variance)

**Difficulté : 5/5**

**Énoncé.** Chaque essai porte un bruit d'écart type $\sigma$. Les essais sont indépendants.

**Rappel.** Le cours [écart type et dispersion](../../mathematiques/fil-4-statistiques/ecart-type-dispersion.md) définit la variance, le carré de l'écart type. Pour des mesures indépendantes, la variance d'une somme **ou** d'une différence est la somme des variances. La moyenne de $r$ mesures a pour variance $\sigma^2/r$.

1. Démontrez la variance d'un effet calculé avec un plan complet de $N$ essais.
2. Avec la méthode « un réglage à la fois », on fait $r$ essais au départ, puis $r$ essais par facteur. Quelle est la variance d'un effet ?
3. Combien d'essais faut-il à cette méthode pour être aussi précise, avec $k$ facteurs ?
4. Faites le calcul pour 2, 3 et 4 facteurs.

**Solution**

1. **On applique le rappel aux deux moyennes.**

::: demonstration

**Données.** $N$ essais indépendants, d'écart type $\sigma$. Un effet est la différence de deux moyennes, chacune sur $N/2$ essais.

**On cherche.** La variance $V$ de cet effet.

**Raisonnement.** Démonstration directe : on additionne les variances des deux moyennes.

:::: calcul Additionner deux variances
- [3] La moyenne au niveau haut a pour variance $\dfrac{\sigma^2}{N/2} = \dfrac{2\sigma^2}{N}$.
- [3] La moyenne au niveau bas a la même variance. Les essais sont différents, donc indépendants.
- [4] La variance de la différence est la somme : $\dfrac{2\sigma^2}{N} + \dfrac{2\sigma^2}{N}$.
- [1] On obtient :

  $$V = \frac{4\sigma^2}{N}$$

::::

**Conclusion.** L'écart type d'un effet vaut $2\sigma/\sqrt{N}$, dans l'unité de la réponse. Il est le même pour **tous** les facteurs, car chacun utilise tous les essais.

**Source.** [Université d'État de Pennsylvanie, plans factoriels à deux niveaux](https://online.stat.psu.edu/stat503/lesson/6)

:::

2. **$2\sigma^2/r$.** On compare deux moyennes de $r$ essais seulement. Les autres essais ne servent pas à ce facteur.

3. **$(k + 1)\,N/2$ essais.** On veut $2\sigma^2/r = 4\sigma^2/N$, donc $r = N/2$. Il y a $k + 1$ groupes de $r$ essais.

4. **6 contre 4, puis 16 contre 8, puis 40 contre 16.** Et cette méthode ne voit toujours aucune interaction.

![Nombre d'essais nécessaires pour la même précision : plan complet contre un réglage à la fois](img/doe-ex-precision.svg)

**Sur le graphe.**

- **Barres vertes.** Le plan complet.
- **Barres grises.** Un réglage à la fois, à précision égale.
- **Interprétation.** L'écart grandit avec le nombre de facteurs. La méthode « prudente » est la plus chère.

```python run
import random

random.seed(12)
SIGMA, TRIALS = 1.0, 20000


def noise():
    return random.gauss(0, SIGMA)


def mean(count):
    return sum(noise() for _ in range(count)) / count


def spread(values):
    middle = sum(values) / len(values)
    return sum((v - middle) ** 2 for v in values) / len(values)


# 8 runs, 3 factors: full plan against one factor at a time
plan = spread([mean(4) - mean(4) for _ in range(TRIALS)])
single = spread([mean(2) - mean(2) for _ in range(TRIALS)])
print(f"plan : variance {plan:.2f}, formule {4 / 8:.2f}".replace(
    ".", ","))
print(f"un à la fois : variance {single:.2f}, formule {2 / 2:.2f}"
      .replace(".", ","))
for k in (2, 3, 4):
    n = 2 ** k
    print(f"{k} facteurs : {n} essais, ou {(k + 1) * n // 2}")
```

**Ce que cela représente.**

- **Données.** Un bruit $\sigma$ et $N$ essais.
- **Méthode.** On additionne deux variances : $V = 4\sigma^2/N$.
- **Résultat.** Pour trois facteurs, $8 < 16$ : le plan fait deux fois moins d'essais.
- **Interprétation.** Dans un plan, chaque essai travaille pour tous les facteurs. C'est là que se trouve l'économie.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que ne voit-on jamais en changeant un réglage à la fois ?
2. Comment lit-on une interaction sur un graphe ?
3. Pourquoi tirer l'ordre des essais au sort ?
4. À quoi compare-t-on un effet avant d'y croire ?
5. Le bon réglage est trouvé. Quel outil surveille qu'il tient ?

**Solution**

1. **Une interaction.** À revoir : [Deux bonnes idées qui se détruisent](#deux-bonnes-idees-qui-se-detruisent).
2. **Les droites ne sont pas parallèles.** À revoir : [Voir une interaction](#voir-une-interaction).
3. **Une dérive ne vise plus toujours le même facteur.** À revoir : [Les règles d'un essai honnête](#les-regles-d-un-essai-honnete).
4. **À la limite du hasard, tirée d'essais identiques.** À revoir : [Distinguer un effet du hasard](#distinguer-un-effet-du-hasard).
5. **La carte de contrôle.** À revoir : [maîtrise statistique des procédés et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md).

## L'essentiel

- On fait varier plusieurs réglages dans un même plan.
- Un effet nul en moyenne peut cacher une forte interaction.
- On tire l'ordre au sort, et on répète quelques essais.
- Un effet plus petit que la limite du hasard ne compte pas.
- On confirme avant de changer la gamme.
- Deux formules :
  - $\boldsymbol{E = \overline{y}_{+} - \overline{y}_{-}}$ pour un effet
  - $\boldsymbol{V = \dfrac{4\sigma^2}{N}}$ pour sa précision
- Image mentale : quatre bols de soupe sur la table. Chaque bol renseigne sur le sel et sur le poivre.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Étudier deux ou trois réglages | plan complet, 4 ou 8 essais | Exemple travaillé |
| Trier cinq réglages ou plus | demi-plan, effets confondus | Exercice 5 |
| Savoir si un effet est réel | essais au centre, limite de Student | Distinguer un effet du hasard |
| Repérer une réponse courbe | comparer le centre et la prévision | Exercice 6 |
| Prévoir un réglage intermédiaire | modèle avec niveaux codés | Exercice 3 |
| Se protéger d'une dérive | tirage au sort, machine chaude | Exercice 4 |

# Ressources et liens

## Sources du cours

- [Institut de mesure américain (NIST), améliorer un procédé](https://www.itl.nist.gov/div898/handbook/pri/pri.htm) : choisir un plan, l'analyser, avec des cas industriels. Voir [les plans complets à deux niveaux](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm).
- [Université d'État de Pennsylvanie, plans factoriels à deux niveaux](https://online.stat.psu.edu/stat503/lesson/6) : un cours complet en anglais.
- [Institut de technologie du Massachusetts (MIT), maîtrise des procédés de fabrication](https://ocw.mit.edu/courses/2-830j-control-of-manufacturing-processes-sma-6303-spring-2008/) : bruit, plans et optimisation.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : plans d'expériences et plans factoriels (YouTube)](https://www.youtube.com/results?search_query=plan+d+experiences+plan+factoriel+2+niveaux+interaction+cours)
- [Loi normale et échantillonnage](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md) : d'où vient l'écart type d'une moyenne.
