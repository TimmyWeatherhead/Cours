---
id: Timmy-MAT-2DE-INTE-001
titre: Intervalles et valeur absolue, dire « entre » et « à peu près »
niveau: intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, intervalle, valeur absolue, distance, encadrement, inégalité]
ordre: 1
resume: « Entre 2 et 8 degrés », « 20 centimètres à 1 millimètre près », ces phrases désignent une infinité de nombres. Un intervalle les écrit en quelques signes, et la valeur absolue mesure la distance entre deux nombres. Ce cours apprend à passer de l'un à l'autre, et à placer un arrêt de bus au bon endroit.
---

> **Fil rouge 1 (linéarité et suites)** · **Vient de** : [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) · **Sert à** : [inéquations et tableaux de signes](02-inequations-tableaux-de-signes.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · domaine « Nombres et calculs » : intervalles de nombres réels, réunion et intersection, valeur absolue et distance entre deux nombres

**À la fin de ce cours, vous saurez :**

- passer d'une phrase à un intervalle (exercices 1 et 2) ;
- lire une valeur absolue comme une distance (exercices 3 et 4) ;
- comparer deux approximations (exercice 5) ;
- encadrer un résultat à partir de mesures (exercice 6) ;
- rendre une distance totale la plus petite possible (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un morceau de la droite

Tous les nombres peuvent se ranger sur une droite, sans trou. Entre 2 et 3, il y a 2,5, mais aussi 2,51, et 2,514. On n'en finit jamais.

Un **intervalle** est un morceau de cette droite. « De 2 à 8 degrés » s'écrit $[2 \,; 8]$. On nomme les deux bouts, et tout ce qui est entre les deux est dedans.

![Trois intervalles sur une droite : bornes comprises, bornes exclues, et demi-droite](img/inte-droite.svg)

**Sur le schéma.**

- **Rond plein.** La borne est dans l'intervalle : crochet tourné vers l'intérieur.
- **Rond vide.** La borne est exclue : crochet tourné vers l'extérieur.
- **Interprétation.** Le crochet montre s'il garde la borne, ou s'il lui tourne le dos.

::: facile
De 2 à 8 : j'écris les 2 bouts entre crochets.
Le crochet vers l'intérieur garde le nombre.
Le crochet vers l'extérieur le laisse dehors.
:::

## Une distance n'est jamais négative

Vous habitez au numéro 12. Un ami habite au 20, un autre au 4. Tous les deux sont à 8 numéros de chez vous. La **distance** oublie le sens.

La **valeur absolue** fait la même chose avec les nombres. $|20 - 12| = 8$ et $|4 - 12| = 8$.

::: facile
Ami 1 : 8 numéros plus loin.
Ami 2 : 8 numéros plus près.
La distance est 8 dans les 2 cas.
:::

## « À peu près » devient précis

Une planche de 200 mm, coupée « à 1 mm près », mesure entre 199 et 201 mm. Trois façons de le dire :

- une phrase : sa longueur est à moins de 1 mm de 200 ;
- un intervalle : $L \in [199 \,; 201]$ ;
- une distance : $|L - 200| \leq 1$.

::: facile
200, à 1 près.
Donc entre 199 et 201.
C'est la même chose, dite 2 fois.
:::

## Le vocabulaire

| Signe | Il se lit | Exemple |
|---|---|---|
| $x \in I$ | $x$ appartient à $I$ | $5 \in [2 \,; 8]$ |
| $+\infty$ | plus l'infini : il n'y a pas de fin | $[3 \,; +\infty[$ |
| $I \cap J$ | intersection : dans $I$ **et** dans $J$ | $[0 \,; 5] \cap [3 \,; 9] = [3 \,; 5]$ |
| $I \cup J$ | réunion : dans $I$ **ou** dans $J$ | $[0 \,; 5] \cup [3 \,; 9] = [0 \,; 9]$ |
| $\lvert x \rvert$ | valeur absolue de $x$ : distance à 0 | $\lvert -3 \rvert = 3$ |

::: facile
Intersection : dans les 2 à la fois.
Réunion : dans l'un ou dans l'autre.
:::

# Les formules

## Des inégalités aux intervalles

| Inégalité | Intervalle |
|---|---|
| $a \leq x \leq b$ | $[a \,; b]$ |
| $a < x < b$ | $]a \,; b[$ |
| $a \leq x < b$ | $[a \,; b[$ |
| $x \geq a$ | $[a \,; +\infty[$ |
| $x < b$ | $]-\infty \,; b[$ |

Du côté de l'infini, le crochet est toujours tourné vers l'extérieur : l'infini est un sens, et aucun nombre ne l'atteint.

## La valeur absolue

- $|x| = x$ si $x \geq 0$, et $|x| = -x$ si $x < 0$.
- La distance entre $a$ et $b$ vaut $|a - b|$. Elle est la même que $|b - a|$.

Attention à « $-x$ » : si $x = -3$, alors $-x = 3$. Le résultat est bien positif.

## À moins de r du centre a

Pour un rayon $r \geq 0$ :

$$|x - a| \leq r \quad \text{équivaut à} \quad a - r \leq x \leq a + r$$

::: demonstration De la distance à l'intervalle

**Données.** Trois nombres réels $x$, $a$ et $r$, avec $r \geq 0$.

**On cherche.** Les nombres $x$ placés à une distance de $a$ inférieure ou égale à $r$.

**Raisonnement.** Raisonnement par disjonction de cas : $x$ est à droite de $a$, ou à gauche.

:::: calcul À droite, puis à gauche
- [3] Si $x \geq a$ : la distance vaut $x - a$. Elle est au plus $r$ exactement quand $x \leq a + r$.
- [3] Si $x < a$ : la distance vaut $a - x$. Elle est au plus $r$ exactement quand $x \geq a - r$.
- [4] On réunit les deux morceaux, de part et d'autre de $a$.
- [1] On trouve tous les nombres tels que :

  $$a - r \leq x \leq a + r$$

::::

**Conclusion.** C'est l'intervalle $[a - r \,; a + r]$, dans la même unité que $x$. Son centre est $a$, et son rayon est $r$.

**Source.** [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A)

:::

## Trouver le centre et le rayon

Pour $[b \,; c]$, le centre est la moyenne des bornes, $\dfrac{b + c}{2}$. Le rayon est la moitié de la largeur, $\dfrac{c - b}{2}$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Nombres et équations<br/>(3e)"] --> B["Intervalles et<br/>valeur absolue (Seconde)"]
    B --> C["Inéquations et<br/>signes (Seconde)"]
    B --> D["Étudier une fonction<br/>(Première)"]
```

# Exemple travaillé

**Conserver un vaccin.** Il doit rester entre 2 et 8 °C. L'appareil de mesure affiche la température à 0,5 °C près.

**Étape 1, l'intervalle.** $T \in [2 \,; 8]$.

**Étape 2, le centre et le rayon.** Centre : $\dfrac{2 + 8}{2} = 5$. Rayon : $\dfrac{8 - 2}{2} = 3$.

**Étape 3, la distance.** $|T - 5| \leq 3$ : la température est à moins de 3 degrés de 5.

**Étape 4, l'appareil se trompe un peu.** Il affiche 7,8. La vraie température est dans $[7{,}3 \,; 8{,}3]$. Elle dépasse peut-être 8.

**Étape 5, prendre une marge.** Pour être sûr, on exige que l'affichage soit dans $[2{,}5 \,; 7{,}5]$, soit $|A - 5| \leq 2{,}5$.

**Étape 6, conclure.** On règle l'alarme sur 2,5 et 7,5 °C. On perd un peu de place, et l'on gagne une certitude.

```python run
def is_safe(display, center=5, radius=3, error=0.5):
    """The true value stays inside, whatever the error."""
    return abs(display - center) <= radius - error


for display in (2.2, 2.5, 5.0, 7.5, 7.8, 8.9):
    if is_safe(display):
        verdict = "sûr"
    elif abs(display - 5) <= 3 + 0.5:
        verdict = "douteux : on vérifie"
    else:
        verdict = "hors limites"
    print(f"affichage {display:.1f} °C : {verdict}"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : croire que $[2 \,; 8]$ contient sept nombres. **Copie fautive :** « 2, 3, 4, 5, 6, 7, 8. » **Diagnostic :** 2,5 et 7,99 en font partie aussi. **Correction :** dire « tous les nombres entre 2 et 8 ».

> **Piège n°2** : retirer le signe sans réfléchir. **Copie fautive :** « $|x - 3| = 5$, donc $x = 8$. » **Diagnostic :** il y a un nombre de chaque côté de 3. **Correction :** $x = 8$ ou $x = -2$.

> **Piège n°3** : lire $|x + 4|$ comme la distance à 4. **Copie fautive :** « $|x + 4| \leq 1$ : entre 3 et 5. » **Diagnostic :** $x + 4 = x - (-4)$. **Correction :** distance à −4, donc entre −5 et −3.

> **Piège n°4** : confondre « et » avec « ou ». **Copie fautive :** « $[0 \,; 5] \cap [3 \,; 9] = [0 \,; 9]$. » **Diagnostic :** 1 n'est pas dans le second. **Correction :** colorier les deux intervalles, et garder la partie coloriée deux fois.

> **Piège n°5** : fermer le crochet sur l'infini. **Copie fautive :** « $[3 \,; +\infty]$. » **Diagnostic :** aucun nombre n'est égal à l'infini. **Correction :** $[3 \,; +\infty[$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Traduire

**Difficulté : 1/5**

**Énoncé.** Écrivez un intervalle.

1. Les nombres entre −1 et 4, bornes comprises.
2. Les tailles d'au moins 1,20 m, pour un manège.
3. Les âges de moins de 26 ans, pour une réduction.

**Solution**

1. **$[-1 \,; 4]$.**
2. **$[1{,}20 \,; +\infty[$.** « Au moins » garde la borne.
3. **$[0 \,; 26[$.** « Moins de » la laisse dehors. Un âge n'est pas négatif.

## Exercice 2 — Se retrouver

**Difficulté : 2/5**

**Énoncé.** Léa est libre de 14 h à 17 h, Noé de 15 h 30 à 19 h.

1. Écrivez les deux intervalles, en heures.
2. Quand peuvent-ils se voir ? Quelle opération faites-vous ?
3. Quand peut-on joindre au moins l'un des deux ?

**Solution**

1. **$[14 \,; 17]$ et $[15{,}5 \,; 19]$.**
2. **De 15 h 30 à 17 h.** C'est l'intersection, $[15{,}5 \,; 17]$.
3. **De 14 h à 19 h.** C'est la réunion, $[14 \,; 19]$.

## Exercice 3 — Deux réponses

**Difficulté : 3/5**

**Énoncé.** Résolvez en pensant « distance ».

1. $|x - 3| = 5$.
2. $|x + 2| = 4$.
3. $|x - 7| = -1$.
4. $|x - 1| = |x - 9|$.

**Solution**

1. **8 et −2.** Ils sont à 5 de 3.
2. **2 et −6.** Ils sont à 4 de −2.
3. **Aucune solution.** Une distance n'est pas négative.
4. **5.** Il est à égale distance de 1 et de 9 : c'est le milieu.

## Exercice 4 — Centre et rayon

**Difficulté : 3/5**

**Énoncé.** Passez d'une écriture à l'autre.

1. $|x - 20| \leq 0{,}1$.
2. $|x + 1| < 3$.
3. $x \in [10 \,; 16]$.
4. $|x - 4| > 2$.

**Solution**

1. **$[19{,}9 \,; 20{,}1]$.**
2. **$]-4 \,; 2[$.** Centre −1, rayon 3, bornes exclues.
3. **$|x - 13| \leq 3$.** Centre 13, rayon 3.
4. **$]-\infty \,; 2[ \,\cup\, ]6 \,; +\infty[$.** Loin de 4, il y a deux morceaux.

## Exercice 5 — Quelle approximation de π ?

**Difficulté : 4/5**

**Énoncé.** On remplace parfois $\pi$ par $3{,}14$, ou par $\dfrac{22}{7}$. On donne $\pi \approx 3{,}141\,59$.

1. Calculez les deux distances à $\pi$.
2. Laquelle est la meilleure ?
3. Pour une roue de 700 mm de diamètre, quelle erreur fait-on sur un tour avec chacune ?

**Solution**

1. **0,001 59 et 0,001 26 environ.** $\dfrac{22}{7} \approx 3{,}142\,86$.
2. **$\dfrac{22}{7}$, de peu.** Elle est un peu au-dessus de $\pi$, et 3,14 un peu en dessous. La valeur absolue permet de les comparer.
3. **1,1 mm et 0,9 mm.** On multiplie la distance par 700.

## Exercice 6 — Mesurer un tapis

**Difficulté : 4/5**

**Énoncé.** Vous mesurez une pièce à 10 cm près : 5 m sur 3 m.

1. Écrivez un intervalle pour la longueur, puis pour la largeur.
2. Encadrez l'aire.
3. L'aire est-elle connue « à 0,1 près » ?
4. Vous achetez une moquette au mètre carré. Quelle surface prévoir ?

**Solution**

1. **$[4{,}9 \,; 5{,}1]$ et $[2{,}9 \,; 3{,}1]$**, en mètres.
2. **Entre 14,21 et 15,81 m².** Tous les nombres sont positifs : on multiplie les plus petits, puis les plus grands.
3. **Non, à 0,8 m² près environ.** Une multiplication agrandit l'incertitude.
4. **15,81 m² au moins**, soit 16 m². Mieux vaut mesurer une seconde fois.

## Exercice 7 — Où placer l'arrêt de bus ? (exercice pivot : médiane)

**Difficulté : 5/5**

**Énoncé.** Trois maisons sont sur une route, aux kilomètres 1, 4 et 9. On place un arrêt de bus au kilomètre $x$. On veut que la distance totale marchée soit la plus petite possible.

**Rappel.** Le cours [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) définit deux nombres. La **moyenne** partage le total en parts égales. La **médiane** coupe la série rangée en deux moitiés de même effectif.

1. Écrivez la distance totale $D(x)$ avec des valeurs absolues.
2. Calculez $D$ à la moyenne, puis à la médiane des trois positions.
3. Démontrez que la médiane est le meilleur choix.
4. La maison du kilomètre 9 déménage au kilomètre 30. Faut-il déplacer l'arrêt ?

![Trois maisons sur une route, et la distance totale selon la place de l'arrêt](img/inte-ex-bus.svg)

**Sur le graphe.**

- **Ligne bleue.** La distance totale, faite de morceaux de droite.
- **Point rouge.** Le plus bas, au kilomètre 4.
- **Interprétation.** Le meilleur arrêt est devant la maison du milieu.

**Solution**

1. **$D(x) = |x - 1| + |x - 4| + |x - 9|$.**

2. **8,67 km et 8 km.** La moyenne vaut $\dfrac{14}{3} \approx 4{,}67$. La médiane vaut 4.

3. **On regroupe les deux maisons extrêmes.**

::: demonstration

**Données.** $D(x) = |x - 1| + |x - 4| + |x - 9|$. Une valeur absolue est positive ou nulle.

**On cherche.** La plus petite valeur de $D(x)$.

**Raisonnement.** Démonstration directe : on minore la somme, puis on montre que le minimum est atteint.

:::: calcul Les deux extrêmes, puis le milieu
- [3] Entre 1 et 9, on a toujours $|x - 1| + |x - 9| = 8$ : les deux distances se complètent.
- [3] Hors de cet intervalle, la somme des deux dépasse 8. Donc $|x - 1| + |x - 9| \geq 8$ partout.
- [4] On ajoute $|x - 4| \geq 0$ : $D(x) \geq 8$ partout.
- [1] En $x = 4$, on a exactement :

  $$D(4) = 3 + 0 + 5 = 8$$

::::

**Conclusion.** La plus petite distance totale est 8 km. Elle est obtenue au kilomètre 4, et seulement là, car ailleurs $|x - 4| > 0$.

:::

4. **Non.** La médiane reste 4. La moyenne, elle, passe à 11,67 : une seule maison lointaine l'attire. La distance totale devient $3 + 0 + 26 = 29$ km.

```python run
from statistics import mean, median


def total(stop, houses):
    return sum(abs(stop - house) for house in houses)


for houses in ([1, 4, 9], [1, 4, 30], [1, 2, 4, 8, 20]):
    places = [k / 10 for k in range(0, 301)]
    best = min(places, key=lambda x: total(x, houses))
    average = mean(houses)
    print(f"{houses} : meilleur {best:.0f},"
          f" médiane {median(houses)},")
    print(f"   total {total(best, houses):.0f} km,"
          f" et {total(average, houses):.2f} km"
          " à la moyenne".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Trois positions sur une route.
- **Méthode.** On minore : $D(x) \geq 8$.
- **Résultat.** $D(4) = 8$ km.
- **Interprétation.** La médiane résiste aux valeurs extrêmes. C'est pourquoi on l'utilise pour parler des salaires.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que veut dire un crochet tourné vers l'extérieur ?
2. Que mesure $|a - b|$ ?
3. Quel intervalle décrit $|x - a| \leq r$ ?
4. Comment trouver le centre d'un intervalle ?
5. Comment résoudre $2x - 3 \leq 7$ ? Quel cours lire ?

**Solution**

1. **La borne est exclue.** À revoir : [Un morceau de la droite](#un-morceau-de-la-droite).
2. **La distance entre $a$ et $b$.** À revoir : [La valeur absolue](#la-valeur-absolue).
3. **$[a - r \,; a + r]$.** À revoir : [À moins de r du centre a](#a-moins-de-r-du-centre-a).
4. **On fait la moyenne des bornes.** À revoir : [Trouver le centre et le rayon](#trouver-le-centre-et-le-rayon).
5. **C'est une inéquation.** À revoir : [inéquations et tableaux de signes](02-inequations-tableaux-de-signes.md).

## L'essentiel

- Un intervalle contient tous les nombres entre ses bornes.
- Le crochet garde la borne, ou lui tourne le dos.
- Une valeur absolue est une distance.
- « À $r$ près » : centre et rayon.
- Deux résultats à connaître :
  - $\boldsymbol{|x - a| \leq r}$ équivaut à $\boldsymbol{x \in [a - r \,; a + r]}$
  - $\boldsymbol{|a - b| = |b - a|}$
- Image mentale : les deux amis à 8 numéros de chez vous.

# Récapitulatif / antisèche

| Phrase | Inégalité | Intervalle |
|---|---|---|
| au moins 5 | $x \geq 5$ | $[5 \,; +\infty[$ |
| plus de 5 | $x > 5$ | $]5 \,; +\infty[$ |
| au plus 5 | $x \leq 5$ | $]-\infty \,; 5]$ |
| 20, à 0,1 près | $\lvert x - 20 \rvert \leq 0{,}1$ | $[19{,}9 \,; 20{,}1]$ |
| loin de 4, de plus de 2 | $\lvert x - 4 \rvert > 2$ | deux morceaux |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : les contenus attendus.

## Vidéos et liens

- [Vidéos : intervalles et valeur absolue (YouTube)](https://www.youtube.com/results?search_query=intervalles+valeur+absolue+seconde+cours)
- [Incertitude d'une mesure](../../mathematiques/fil-7-dimensionnel/mmt-incertitude-mesure.md) : « à peu près », vu par un métrologue.
