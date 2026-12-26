---
id: Timmy-MAT-TLE-RECU-001
titre: Raisonnement par récurrence, prouver une infinité de résultats
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, récurrence, suite, démonstration, hérédité, bernoulli]
ordre: 1
resume: Vérifier une formule pour dix nombres ne prouve rien pour le onzième. Le raisonnement par récurrence en prouve une infinité avec deux vérifications, comme on fait tomber une rangée de dominos. Ce cours apprend à le rédiger, à repérer une fausse preuve, et à l'utiliser sur des sommes, des suites et des croissances rapides.
---

> **Fil rouge 1 (linéarité et suites)** · **Vient de** : [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) · **Sert à** : [continuité et équations](02-continuite-valeurs-intermediaires.md), [récursivité](../informatique-terminale/01-recursivite-modularite.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · section « Suites » : « Raisonner par récurrence pour établir une propriété d'une suite », « Limite de (qⁿ), après démonstration par récurrence de l'inégalité de Bernoulli »

**À la fin de ce cours, vous saurez :**

- rédiger une récurrence en trois temps (exercices 1 et 2) ;
- prouver une divisibilité et une formule de suite (exercices 3 et 4) ;
- trouver l'erreur d'une fausse preuve (exercice 5) ;
- encadrer une suite et prouver qu'elle converge (exercice 6) ;
- montrer qu'une croissance dépasse tout nombre choisi (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une rangée de dominos

Une rangée infinie de dominos est debout. Comment être sûr que tous tomberont ? Deux vérifications suffisent.

1. Le **premier** tombe.
2. Chaque domino qui tombe fait tomber le **suivant**.

Personne ne regarde les dominos un par un. On vérifie le départ, puis le passage de l'un à l'autre.

![Rangée de dominos : le premier tombe, et chacun fait tomber le suivant](img/recu-dominos.svg)

**Sur le schéma.**

- **Domino rouge.** Le départ, que l'on pousse.
- **Flèches.** Le passage d'un domino au suivant, toujours le même.
- **Interprétation.** Si l'une des deux vérifications manque, on ne peut rien conclure.

::: facile
Le 1er domino tombe.
Chacun fait tomber le suivant.
Alors tous les dominos tombent.
:::

## Pourquoi des exemples trompent

Prenez $n^2 + n + 41$. Pour $n = 0$, on trouve 41, un nombre premier. Pour $n = 1$ : 43, premier. Cela marche jusqu'à $n = 39$. Quarante réussites de suite ! Et pour $n = 40$, on trouve $1\,681 = 41 \times 41$.

Quarante exemples donnent une **conjecture**. Seule une preuve donne une certitude.

::: facile
40 essais réussis : une bonne idée.
Le 41e essai échoue.
Il faut une preuve.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Rang $n$ | le numéro du domino | $n = 5$ |
| Propriété $P(n)$ | la phrase à prouver au rang $n$ | « $2^n > n$ » |
| Initialisation | vérifier le premier rang | $2^0 = 1 > 0$ |
| Hérédité | passer d'un rang au suivant | de $n$ à $n + 1$ |
| Hypothèse de récurrence | $P(n)$, supposée vraie pour un rang $n$ fixé | on a le droit de s'en servir |
| Conjecture | une formule devinée, pas encore prouvée | $1 + 2 + 3 = 6$ |

::: facile
Initialisation : le départ.
Hérédité : le passage au suivant.
Conclusion : c'est vrai partout.
:::

# Les formules

## La rédaction en trois temps

1. **Initialisation.** « Au rang $n_0$ : … La propriété $P(n_0)$ est vraie. »
2. **Hérédité.** « Soit $n \geq n_0$ un entier tel que $P(n)$ est vraie. Montrons $P(n + 1)$. » On calcule, en se servant de $P(n)$.
3. **Conclusion.** « $P(n)$ est vraie pour tout entier $n \geq n_0$. »

Un conseil qui évite beaucoup d'erreurs : écrivez $P(n+1)$ **en toutes lettres** avant de commencer l'hérédité. Vous saurez où vous allez.

## La somme des premiers entiers

Pour tout entier $n \geq 1$ :

$$1 + 2 + \dots + n = \frac{n(n+1)}{2}$$

::: demonstration La somme des premiers entiers

**Données.** On note $S_n = 1 + 2 + \dots + n$, et $P(n)$ la phrase « $S_n = \dfrac{n(n+1)}{2}$ ».

**On cherche.** À prouver $P(n)$ pour tout entier $n \geq 1$.

**Raisonnement.** Démonstration par récurrence.

:::: calcul Initialisation, puis hérédité
- [3] **Initialisation.** $S_1 = 1$ et $\dfrac{1 \times 2}{2} = 1$ : $P(1)$ est vraie.
- [3] **Hérédité.** Soit $n \geq 1$ tel que $P(n)$ est vraie. Alors $S_{n+1} = S_n + (n+1) = \dfrac{n(n+1)}{2} + (n+1)$.
- [4] On met $(n+1)$ en facteur : $S_{n+1} = (n+1)\left(\dfrac{n}{2} + 1\right)$.
- [1] On reconnaît $P(n+1)$ :

  $$S_{n+1} = \frac{(n+1)(n+2)}{2}$$

::::

**Conclusion.** La formule est vraie pour tout entier $n \geq 1$. C'est un nombre sans unité.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm)

:::

## Quand choisir la récurrence

- La phrase dépend d'un **entier**, et doit être vraie pour tous.
- On sait passer d'un rang au suivant : une suite $u_{n+1} = f(u_n)$, une somme, une puissance.
- Si un calcul direct suffit, on le préfère. Une récurrence prouve une formule, et ne la fait pas découvrir.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Suites et limites<br/>(Première et Terminale)"] --> C["Récurrence<br/>(Terminale)"]
    C --> D["Continuité<br/>et équations (Terminale)"]
    C --> E["Récursivité<br/>en Python (Terminale)"]
```

# Exemple travaillé

**Des rangements qui doublent.** Un magasin ouvre avec 1 rayon. Chaque année, il double ses rayons, puis en ajoute 1 : $c_0 = 1$ et $c_{n+1} = 2 c_n + 1$.

**Étape 1, calculer.** On trouve 1, 3, 7, 15, 31.

**Étape 2, deviner.** À une unité près, ce sont 2, 4, 8, 16, 32. Conjecture : $c_n = 2^{n+1} - 1$.

**Étape 3, initialiser.** $2^{0+1} - 1 = 1 = c_0$. La phrase est vraie au rang 0.

**Étape 4, écrire le but.** $P(n+1)$ s'écrit : $c_{n+1} = 2^{n+2} - 1$.

**Étape 5, transmettre.** Si $c_n = 2^{n+1} - 1$, alors $c_{n+1} = 2\,(2^{n+1} - 1) + 1 = 2^{n+2} - 2 + 1 = 2^{n+2} - 1$. C'est bien le but.

**Étape 6, conclure et utiliser.** La formule est vraie pour tout entier $n$. En année 9, il y a $2^{10} - 1 = 1\,023$ rayons, sans calculer les années précédentes.

```python run
def shelves(year):
    """Follow the rule, year after year."""
    count = 1
    for _ in range(year):
        count = 2 * count + 1
    return count


for year in (0, 1, 2, 3, 4, 9):
    formula = 2 ** (year + 1) - 1
    print(f"année {year} : {shelves(year)} rayons,"
          f" formule {formula}")


def is_prime(number):
    return number > 1 and all(
        number % d for d in range(2, int(number ** 0.5) + 1))


rank = 0
while is_prime(rank * rank + rank + 41):
    rank += 1
print(f"n² + n + 41 échoue pour n = {rank}")
```

# Pièges classiques

> **Piège classique** : oublier l'initialisation. **Copie fautive :** « La propriété est héréditaire, donc elle est vraie. » **Diagnostic :** « $10^n + 1$ est un multiple de 9 » est héréditaire, et toujours fausse. **Correction :** pousser le premier domino.

> **Piège n°2** : supposer ce que l'on veut prouver. **Copie fautive :** « Supposons $P(n)$ vraie pour tout $n$. » **Diagnostic :** il n'y a plus rien à montrer. **Correction :** « Soit $n$ **un** entier tel que $P(n)$ est vraie. »

> **Piège n°3** : ne pas se servir de l'hypothèse. **Copie fautive :** un calcul où $P(n)$ n'apparaît jamais. **Diagnostic :** soit la récurrence est inutile, soit une étape est fausse. **Correction :** écrire « par hypothèse de récurrence » là où elle sert.

> **Piège n°4** : partir du résultat. **Copie fautive :** « $c_{n+1} = 2^{n+2} - 1$, donc $2 c_n + 1 = \dots$ ». **Diagnostic :** on lit la preuve à l'envers. **Correction :** partir de $c_{n+1} = 2 c_n + 1$, et arriver au but.

> **Piège n°5** : se tromper de premier rang. **Copie fautive :** « $2^n \geq n^2$ pour tout $n$ ». **Diagnostic :** c'est faux pour $n = 3$, car $8 < 9$. **Correction :** commencer à $n = 4$, et l'écrire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La phrase au rang suivant

**Difficulté : 1/5**

**Énoncé.** Écrivez $P(0)$, puis $P(n+1)$, pour chaque phrase.

1. « $3^n \geq 1 + 2n$. »
2. « $u_n = 5 \times 2^n - 3$. »
3. « $7^n - 1$ est un multiple de 6. »

**Solution**

1. **$1 \geq 1$, puis $3^{n+1} \geq 1 + 2(n+1)$**, soit $3^{n+1} \geq 2n + 3$.
2. **$u_0 = 2$, puis $u_{n+1} = 5 \times 2^{n+1} - 3$.**
3. **0 est un multiple de 6, puis « $7^{n+1} - 1$ est un multiple de 6 ».**

## Exercice 2 — Des carrés avec des impairs

**Difficulté : 2/5**

**Énoncé.** Calculez $1$, $1 + 3$, $1 + 3 + 5$ et $1 + 3 + 5 + 7$.

1. Quelle conjecture faites-vous ?
2. Le $n$-ième nombre impair est $2n - 1$. Démontrez votre conjecture.
3. Expliquez le résultat avec un dessin de carreaux.

**Solution**

1. **La somme des $n$ premiers nombres impairs vaut $n^2$.** On trouve 1, 4, 9 et 16.

2. **Par récurrence.**
   - Initialisation : pour $n = 1$, la somme vaut $1 = 1^2$.
   - Hérédité : si la somme des $n$ premiers vaut $n^2$, on ajoute le suivant, $2n + 1$. On obtient $n^2 + 2n + 1 = (n+1)^2$.
   - Conclusion : la formule est vraie pour tout $n \geq 1$.

3. **On agrandit un carré.** Pour passer de $n$ à $n + 1$ de côté, on ajoute une ligne, une colonne et un coin : $n + n + 1$ carreaux.

## Exercice 3 — Toujours un multiple de 3

**Difficulté : 3/5**

**Énoncé.** Pour tout entier $n \geq 0$, on note $a_n = 4^n - 1$.

1. Calculez $a_0$, $a_1$, $a_2$ et $a_3$.
2. Montrez que $a_{n+1} = 4 a_n + 3$.
3. Démontrez que $a_n$ est toujours un multiple de 3.

**Solution**

1. **0, 3, 15 et 63.**
2. **On développe :** $4 a_n + 3 = 4^{n+1} - 4 + 3 = 4^{n+1} - 1$.
3. **Par récurrence.**
   - Initialisation : $a_0 = 0 = 3 \times 0$.
   - Hérédité : si $a_n = 3k$ avec $k$ entier, alors $a_{n+1} = 12k + 3 = 3(4k + 1)$, et $4k + 1$ est entier.
   - Conclusion : $a_n$ est un multiple de 3 pour tout $n \geq 0$.

## Exercice 4 — Le livret d'épargne

**Difficulté : 3/5**

**Énoncé.** Vous placez 1 000 €. Chaque année, la banque ajoute 2 %, puis vous versez 100 €. On note $u_n$ la somme après $n$ années : $u_{n+1} = 1{,}02\,u_n + 100$.

1. Calculez $u_1$ et $u_2$.
2. Démontrez que $u_n = 6\,000 \times 1{,}02^n - 5\,000$.
3. Combien aurez-vous après 10 ans ?

**Solution**

1. **1 120 € et 1 242,40 €.**
2. **Par récurrence.**
   - Initialisation : $6\,000 - 5\,000 = 1\,000 = u_0$.
   - Hérédité : si la formule est vraie au rang $n$, alors $u_{n+1} = 1{,}02\,(6\,000 \times 1{,}02^n - 5\,000) + 100 = 6\,000 \times 1{,}02^{n+1} - 5\,100 + 100$. C'est la formule au rang $n + 1$.
   - Conclusion : elle est vraie pour tout $n \geq 0$.
3. **2 313,97 €.** Vous avez versé 2 000 € au total. Les intérêts font le reste.

## Exercice 5 — Tous les stylos ont la même couleur

**Difficulté : 4/5**

**Énoncé.** Voici une « preuve ». $P(n)$ : « $n$ stylos quelconques ont toujours la même couleur. »

- Initialisation : un seul stylo a la même couleur que lui-même.
- Hérédité : prenons $n + 1$ stylos. Les $n$ premiers ont la même couleur. Les $n$ derniers aussi. Les stylos communs aux deux groupes relient les deux couleurs. Donc tous ont la même.

1. Regardez votre trousse. La conclusion est-elle vraie ?
2. Où se trouve l'erreur ? Essayez avec $n + 1 = 2$.
3. Que retenir pour vos propres preuves ?

**Solution**

1. **Non.** L'une des étapes est donc fausse.
2. **Dans le passage de 1 à 2.** Avec deux stylos, le premier groupe contient le stylo A, le second contient le stylo B. Il n'y a **aucun** stylo commun. Le premier domino tombe, et ne touche pas le deuxième.
3. **Tester l'hérédité sur le premier passage.** Elle doit marcher pour **tous** les rangs, y compris le plus petit.

## Exercice 6 — L'étang

**Difficulté : 4/5**

**Énoncé.** Un étang contient 20 poissons. Chaque année, 80 % survivent, et l'on en ajoute 40 : $u_0 = 20$ et $u_{n+1} = 0{,}8\,u_n + 40$. On prend des nombres réels, pour simplifier.

1. Calculez $u_1$, $u_2$ et $u_3$.
2. Démontrez que $u_n \leq u_{n+1} \leq 200$ pour tout $n$.
3. Que peut-on dire de la suite ? Vers quel nombre va-t-elle ?

**Solution**

1. **56, 84,8 et 107,84.**
2. **Par récurrence, sur la double inégalité.**
   - Initialisation : $20 \leq 56 \leq 200$.
   - Hérédité : si $u_n \leq u_{n+1} \leq 200$, on multiplie par 0,8, qui est positif, puis on ajoute 40. L'ordre est conservé : $u_{n+1} \leq u_{n+2} \leq 0{,}8 \times 200 + 40 = 200$.
   - Conclusion : l'encadrement est vrai pour tout $n$.
3. **Elle est croissante et majorée, donc elle converge.** Sa limite $\ell$ vérifie $\ell = 0{,}8\,\ell + 40$, soit $\ell = 200$. L'étang se remplit vite, puis se stabilise.

![Nombre de poissons selon les années, vers la limite 200](img/recu-ex-etang.svg)

**Sur le graphe.**

- **Points bleus.** Les années successives : chaque point est au-dessus du précédent.
- **Trait rouge.** Le plafond de 200, jamais dépassé.
- **Interprétation.** La récurrence prouve les deux observations pour toutes les années, y compris celles que l'on ne dessine pas.

## Exercice 7 — Une petite hausse, très longtemps (exercice pivot : croissance)

**Difficulté : 5/5**

**Énoncé.** Une production augmente de 1 % chaque mois. Le patron dit : « 1 %, cela ne fait jamais beaucoup. »

**Rappel.** Le cours [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) montre qu'une suite géométrique de raison $q$ s'écrit $u_n = u_0\,q^n$. Une suite plus grande qu'une suite qui tend vers $+\infty$ tend aussi vers $+\infty$.

1. Démontrez l'**inégalité de Bernoulli** : pour tout réel $a > 0$ et tout entier $n \geq 0$, $(1 + a)^n \geq 1 + n a$.
2. Déduisez-en la limite de $q^n$ quand $q > 1$.
3. Après combien de mois est-on **sûr** que la production a doublé, avec cette inégalité ?
4. Quel est le vrai nombre de mois ? Pourquoi l'écart ?

**Solution**

1. **Par récurrence sur $n$.**

::: demonstration

**Données.** Un réel $a > 0$. $P(n)$ est la phrase « $(1 + a)^n \geq 1 + n a$ ».

**On cherche.** À prouver $P(n)$ pour tout entier $n \geq 0$.

**Raisonnement.** Démonstration par récurrence.

:::: calcul Multiplier par 1 + a
- [3] **Initialisation.** $(1 + a)^0 = 1$ et $1 + 0 \times a = 1$ : $P(0)$ est vraie.
- [3] **Hérédité.** Soit $n \geq 0$ tel que $P(n)$ est vraie. On multiplie par $1 + a$, qui est positif : $(1 + a)^{n+1} \geq (1 + n a)(1 + a)$.
- [4] On développe : $(1 + n a)(1 + a) = 1 + (n+1)\,a + n a^2$, et $n a^2 \geq 0$.
- [1] On retrouve $P(n+1)$ :

  $$(1 + a)^{n+1} \geq 1 + (n+1)\,a$$

::::

**Conclusion.** L'inégalité est vraie pour tout entier $n \geq 0$. Les deux membres sont sans unité.

:::

2. **$+\infty$.** On pose $a = q - 1 > 0$. Alors $q^n \geq 1 + n a$, et $1 + n a$ tend vers $+\infty$.

3. **100 mois.** $1 + 0{,}01\,n \geq 2$ dès que $n \geq 100$.

4. **70 mois.** $1{,}01^{70} \approx 2{,}007$. L'inégalité ne compte que la hausse sur la production de départ. En vrai, chaque hausse s'applique aussi aux hausses précédentes.

![Production multipliée par 1,01 chaque mois, au-dessus de la droite de Bernoulli](img/recu-ex-bernoulli.svg)

**Sur le graphe.**

- **Courbe bleue.** La vraie production, $1{,}01^n$.
- **Droite orange.** $1 + 0{,}01\,n$, toujours en dessous.
- **Interprétation.** La droite monte sans limite, et elle pousse la courbe vers le haut.

```python run
def months_to_reach(target, rate):
    months, level = 0, 1.0
    while level < target:
        level *= 1 + rate
        months += 1
    return months


for rate in (0.005, 0.01, 0.02, 0.05):
    true = months_to_reach(2, rate)
    sure = round(1 / rate)
    print(f"+{100 * rate:.1f} % : doublé après {true} mois,"
          f" garanti à {sure}".replace(".", ","))

checks = [(n, a / 10) for n in range(50) for a in range(1, 30)]
print("Bernoulli vérifiée sur", len(checks), "cas :",
      all((1 + a) ** n >= 1 + n * a - 1e-9 for n, a in checks))
```

**Ce que cela représente.**

- **Données.** Une hausse de 1 % par mois.
- **Méthode.** On minore : $(1 + a)^n \geq 1 + n a$.
- **Résultat.** $1{,}01^{70} \approx 2{,}007$ : la production double en 70 mois.
- **Interprétation.** Le programme vérifie 1 450 cas. La récurrence les prouve tous, et une infinité d'autres.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les deux vérifications d'une récurrence ?
2. Pourquoi quarante exemples ne suffisent-ils pas ?
3. Que suppose-t-on dans l'hérédité ?
4. Que se passe-t-il si l'on oublie l'initialisation ?
5. Un programme qui s'appelle lui-même suit la même idée. Quel cours lire ?

**Solution**

1. **Le premier rang, puis le passage au suivant.** À revoir : [Une rangée de dominos](#une-rangee-de-dominos).
2. **Le suivant peut échouer.** À revoir : [Pourquoi des exemples trompent](#pourquoi-des-exemples-trompent).
3. **Que la phrase est vraie pour un seul rang $n$, fixé.** À revoir : [La rédaction en trois temps](#la-redaction-en-trois-temps).
4. **On peut « prouver » une phrase fausse.** À revoir : [Pièges classiques](#pieges-classiques).
5. **La récursivité.** À revoir : [récursivité et modularité](../informatique-terminale/01-recursivite-modularite.md).

## L'essentiel

- Deux vérifications prouvent une infinité de résultats.
- On écrit le but $P(n+1)$ avant de calculer.
- L'hypothèse porte sur un seul rang.
- Une formule devinée doit encore être prouvée.
- Deux résultats à connaître :
  - $\boldsymbol{1 + 2 + \dots + n = \dfrac{n(n+1)}{2}}$
  - $\boldsymbol{(1 + a)^n \geq 1 + n a}$ pour $a > 0$
- Image mentale : la rangée de dominos.

# Récapitulatif / antisèche

| Étape | Ce que j'écris | Vérification |
|---|---|---|
| Énoncer | « $P(n)$ : … » | la phrase contient $n$ |
| Initialiser | « au rang $n_0$ : … » | les deux membres calculés à part |
| Annoncer | « soit $n$ tel que $P(n)$ est vraie » | un seul $n$ |
| Viser | « montrons que … » | $P(n+1)$ écrite en entier |
| Calculer | « par hypothèse de récurrence » | l'hypothèse sert |
| Conclure | « pour tout $n \geq n_0$ » | le bon premier rang |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité mathématiques de terminale générale*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921246A.htm) : les contenus et les démonstrations attendus.

## Vidéos et liens

- [Vidéos : raisonnement par récurrence (YouTube)](https://www.youtube.com/results?search_query=raisonnement+par+recurrence+terminale+specialite+cours)
- [Dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md) : une récurrence qui garantit un encadrement.
