---
id: Timmy-MAT-2DE-INEQ-002
titre: Inéquations et tableaux de signes, trouver quand c'est rentable
niveau: intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, inéquation, tableau de signes, produit, quotient, factorisation]
ordre: 2
resume: À partir de combien d'entrées une carte d'abonnement est-elle rentable ? À quel prix un stand gagne-t-il de l'argent ? Ces questions attendent un intervalle, pas un seul nombre. Ce cours apprend à résoudre une inéquation, puis à lire le signe d'un produit dans un tableau, comme on suit deux interrupteurs.
---

> **Fil rouge 1 (linéarité et suites)** · **Vient de** : [intervalles et valeur absolue](01-intervalles-valeur-absolue.md), [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) · **Sert à** : [équations de droites](03-equations-de-droites.md), [second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · domaine « Équations et inéquations » : inéquations du premier degré, signe d'une expression affine, tableaux de signes d'un produit et d'un quotient

**À la fin de ce cours, vous saurez :**

- résoudre une inéquation du premier degré (exercices 1 et 2) ;
- dresser le tableau de signes d'un produit (exercice 3) ;
- traiter un quotient, sans oublier la valeur interdite (exercice 4) ;
- repérer deux erreurs fréquentes (exercice 5) ;
- transformer un problème en signe à étudier (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une balance qui penche

Une équation est une balance en équilibre. Une **inéquation** est une balance qui penche. Si vous ajoutez 3 kg des deux côtés, elle penche toujours du même côté. Si vous doublez tout, aussi.

Mais si vous **changez les signes**, tout se retourne. $2 < 5$, et pourtant $-2 > -5$. Sur un thermomètre, −2 est plus haut que −5.

![Une droite graduée : multiplier par −1 retourne l'ordre de 2 et 5](img/ineq-miroir.svg)

**Sur le schéma.**

- **À droite de 0.** 2 est avant 5.
- **À gauche de 0.** −5 est avant −2 : l'ordre s'est retourné.
- **Interprétation.** Multiplier par un nombre négatif agit comme un miroir placé en 0.

::: facile
2 est plus petit que 5.
Mais −2 est plus grand que −5.
Le signe moins retourne l'ordre.
:::

## Deux interrupteurs

Imaginez une lampe commandée par deux interrupteurs, en haut et en bas d'un escalier. Chaque fois que l'on en touche un, la lampe change d'état.

Le signe d'un **produit** fonctionne pareil. Chaque facteur qui change de signe fait changer le produit de signe. Deux facteurs négatifs donnent un résultat positif.

::: facile
Plus par plus : plus.
Moins par moins : plus.
Plus par moins : moins.
:::

## La réponse est un ensemble

Une équation donne souvent un nombre. Une inéquation donne une **infinité** de nombres : un intervalle, ou plusieurs. « À partir de 25 entrées » est une réponse d'inéquation.

::: facile
Équation : quel nombre ?
Inéquation : quels nombres ?
La réponse est un intervalle.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Inéquation | une inégalité avec une inconnue | $3x - 7 < 5$ |
| Expression affine | de la forme $ax + b$ | $-4x + 8$ |
| Racine | valeur qui rend l'expression nulle | 2 pour $-4x + 8$ |
| Facteur | un morceau d'un produit | $x - 1$ dans $(x - 1)(x - 5)$ |
| Valeur interdite | valeur qui annule un dénominateur | $-1$ dans $\dfrac{1}{x + 1}$ |

::: facile
Racine : là où l'expression vaut 0.
Valeur interdite : là où l'on diviserait par 0.
:::

# Les formules

## Les trois règles

- **Ajouter** ou retrancher le même nombre des deux côtés garde le sens.
- **Multiplier** ou diviser par un nombre **positif** garde le sens.
- **Multiplier** ou diviser par un nombre **négatif** retourne le sens.

## Le signe d'une expression affine

Si $a > 0$, l'expression $ax + b$ est positive après sa racine :

$$ax + b > 0 \quad \text{équivaut à} \quad x > -\frac{b}{a}$$

::: demonstration Le signe de ax + b

**Données.** Deux nombres $a$ et $b$, avec $a > 0$.

**On cherche.** Les $x$ tels que $ax + b > 0$.

**Raisonnement.** Démonstration directe : chaque étape garde les mêmes solutions.

:::: calcul Isoler x
- [3] On part de l'inéquation $ax + b > 0$.
- [3] On retranche $b$ des deux côtés : $ax > -b$.
- [4] On divise par $a$. Il est positif, donc le sens est conservé.
- [1] Il reste :

  $$x > -\frac{b}{a}$$

::::

**Conclusion.** L'expression est négative avant $-\dfrac{b}{a}$, nulle en ce point, positive après. Si $a < 0$, la dernière division retourne le sens : positive avant, négative après.

**Source.** [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A)

:::

Une image pour retenir : $ax + b$ est la hauteur d'une droite. Si elle monte, elle est d'abord sous l'axe, puis au-dessus.

## Le tableau de signes

1. Mettre **tout** d'un seul côté, avec 0 de l'autre.
2. **Factoriser**.
3. Chercher la racine de chaque facteur, et les ranger dans l'ordre.
4. Une ligne par facteur, puis la ligne du produit.
5. Lire la réponse dans la dernière ligne.

Pour un quotient, la méthode est la même. La racine du dénominateur est une valeur interdite : on la marque par une **double barre**.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Équations<br/>(3e et Seconde)"] --> C["Inéquations et<br/>signes (Seconde)"]
    B["Intervalles<br/>(Seconde)"] --> C
    C --> D["Second degré<br/>(Seconde et Première)"]
    C --> E["Signe d'une dérivée<br/>(Première)"]
```

# Exemple travaillé

**Un stand de crêpes.** Une crêpe coûte 2 € à fabriquer. Au prix de $x$ euros, le stand en vend $100 - 10x$. À quels prix gagne-t-il de l'argent ?

**Étape 1, écrire le gain.** Gain par crêpe : $x - 2$. Gain total : $G(x) = (x - 2)(100 - 10x)$.

**Étape 2, chercher les racines.** $x - 2 = 0$ donne 2. $100 - 10x = 0$ donne 10.

**Étape 3, dresser le tableau.**

| $x$ | avant 2 | entre 2 et 10 | après 10 |
|---|---|---|---|
| $x - 2$ | − | + | + |
| $100 - 10x$ | + | + | − |
| $G(x)$ | − | **+** | − |

**Étape 4, lire.** $G(x) > 0$ pour $x \in \,]2 \,; 10[$.

**Étape 5, comprendre.** Sous 2 €, chaque crêpe fait perdre de l'argent. Au-dessus de 10 €, la formule donne un nombre négatif de clients : elle n'a plus de sens.

**Étape 6, vérifier avec une valeur.** À 5 € : $3 \times 50 = 150$ €. C'est positif, comme prévu.

![Gain du stand selon le prix : positif entre 2 et 10 euros](img/ineq-crepes.svg)

**Sur le graphe.**

- **Courbe bleue.** Le gain, nul à 2 € et à 10 €.
- **Zone verte.** Les prix qui font gagner de l'argent.
- **Interprétation.** Le tableau de signes donne la zone verte sans tracer la courbe.

```python run
def gain(price):
    return (price - 2) * (100 - 10 * price)


for price in (1, 2, 4, 5, 6, 8, 10):
    value = gain(price)
    if value > 0:
        verdict = "gain"
    elif value < 0:
        verdict = "perte"
    else:
        verdict = "ni gain ni perte"
    print(f"{price:2} € : {value:4} € ({verdict})")

good = [p for p in range(0, 13) if gain(p) >= 120]
print("au moins 120 € pour un prix entier de",
      min(good), "à", max(good), "€")
```

# Pièges classiques

> **Piège classique** : oublier de retourner le sens. **Copie fautive :** « $-2x \leq -6$, donc $x \leq 3$. » **Diagnostic :** avec $x = 0$, on aurait $0 \leq -6$, ce qui est faux. **Correction :** $x \geq 3$. Testez toujours une valeur.

> **Piège n°2** : diviser par $x$ sans connaître son signe. **Copie fautive :** « $x^2 > 3x$, donc $x > 3$. » **Diagnostic :** $x = -1$ marche aussi : $1 > -3$. **Correction :** $x^2 - 3x > 0$, puis $x(x - 3) > 0$.

> **Piège n°3** : prendre une racine carrée trop vite. **Copie fautive :** « $x^2 < 4$, donc $x < 2$. » **Diagnostic :** $-5$ est plus petit que 2, et $25 > 4$. **Correction :** $-2 < x < 2$.

> **Piège n°4** : garder la valeur interdite. **Copie fautive :** « $\dfrac{2x - 6}{x + 1} \geq 0$ pour $x \leq -1$. » **Diagnostic :** en −1, on divise par 0. **Correction :** $x < -1$.

> **Piège n°5** : faire le tableau sans 0 à droite. **Copie fautive :** « $(x - 4)(x - 8) \leq 5$ : signes de $x - 4$ et de $x - 8$. » **Diagnostic :** le tableau compare à 0, et à rien d'autre. **Correction :** tout ramener d'un côté, puis factoriser.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Résoudre

**Difficulté : 1/5**

**Énoncé.** Donnez la réponse sous forme d'intervalle.

1. $3x - 7 < 5$.
2. $-2x + 6 \leq 0$.
3. $5x + 1 \geq 2x - 8$.

**Solution**

1. **$]-\infty \,; 4[$.** $3x < 12$.
2. **$[3 \,; +\infty[$.** $-2x \leq -6$, puis on divise par −2 : le sens change.
3. **$[-3 \,; +\infty[$.** $3x \geq -9$.

## Exercice 2 — La carte de piscine

**Difficulté : 2/5**

**Énoncé.** Sans carte, une entrée coûte 4 €. Avec une carte à 60 € par an, elle coûte 1,50 €.

1. Écrivez le prix de $x$ entrées, sans carte, puis avec.
2. À partir de combien d'entrées la carte est-elle rentable ?
3. Vous irez une fois par semaine pendant 20 semaines. Que choisir ?

**Solution**

1. **$4x$ et $60 + 1{,}5x$.**
2. **À partir de 25 entrées.** $4x > 60 + 1{,}5x$, donc $2{,}5x > 60$, soit $x > 24$. À 24 entrées, les deux prix sont égaux.
3. **Sans carte.** 80 €, contre 90 € avec la carte.

## Exercice 3 — Un produit

**Difficulté : 3/5**

**Énoncé.** Résolvez avec un tableau de signes.

1. $(x - 1)(x - 5) < 0$.
2. $x^2 > 9$.
3. $x^2 \leq 3x$.

**Solution**

1. **$]1 \,; 5[$.** Les facteurs sont de signes contraires entre les deux racines.

| $x$ | avant 1 | entre 1 et 5 | après 5 |
|---|---|---|---|
| $x - 1$ | − | + | + |
| $x - 5$ | − | − | + |
| produit | + | **−** | + |

2. **$]-\infty \,; -3[ \,\cup\, ]3 \,; +\infty[$.** On écrit $x^2 - 9 = (x - 3)(x + 3) > 0$.
3. **$[0 \,; 3]$.** On écrit $x(x - 3) \leq 0$.

## Exercice 4 — Un quotient

**Difficulté : 3/5**

**Énoncé.** On étudie $Q(x) = \dfrac{2x - 6}{x + 1}$.

1. Quelle est la valeur interdite ?
2. Dressez le tableau de signes.
3. Résolvez $Q(x) \geq 0$.

**Solution**

1. **−1.**
2. **Racine du haut : 3.**

| $x$ | avant −1 | entre −1 et 3 | après 3 |
|---|---|---|---|
| $2x - 6$ | − | − | + |
| $x + 1$ | − | + | + |
| $Q(x)$ | **+** | − | **+** |

3. **$]-\infty \,; -1[ \,\cup\, [3 \,; +\infty[$.** On exclut −1, et l'on garde 3, où le quotient vaut 0.

## Exercice 5 — Corriger une copie

**Difficulté : 4/5**

**Énoncé.** Un élève résout $\dfrac{1}{x} < 2$. Il écrit : « $1 < 2x$, donc $x > 0{,}5$. »

1. Testez $x = -1$. Que remarquez-vous ?
2. Quelle étape est fausse ?
3. Résolvez correctement.

**Solution**

1. **−1 convient :** $\dfrac{1}{-1} = -1 < 2$. Pourtant, il n'est pas dans la réponse.
2. **La multiplication par $x$.** Son signe est inconnu. Si $x$ est négatif, le sens change.
3. **$]-\infty \,; 0[ \,\cup\, ]0{,}5 \,; +\infty[$.** On écrit $\dfrac{1}{x} - 2 < 0$, soit $\dfrac{1 - 2x}{x} < 0$. Les racines sont 0,5 en haut, et 0, valeur interdite, en bas.

## Exercice 6 — L'enclos

**Difficulté : 4/5**

**Énoncé.** Avec 40 m de grillage, vous faites un enclos rectangulaire. Un côté mesure $x$ mètres. Vous voulez au moins 75 m².

1. Montrez que l'aire vaut $x(20 - x)$.
2. Vérifiez que $x^2 - 20x + 75 = (x - 5)(x - 15)$.
3. Quelles valeurs de $x$ conviennent ?
4. Quelle forme donne la plus grande aire, à votre avis ?

**Solution**

1. **Le demi-périmètre vaut 20.** L'autre côté mesure $20 - x$.
2. **On développe :** $x^2 - 15x - 5x + 75$.
3. **$[5 \,; 15]$.** $x(20 - x) \geq 75$ équivaut à $x^2 - 20x + 75 \leq 0$, donc à $(x - 5)(x - 15) \leq 0$.
4. **Le carré.** Pour $x = 10$, l'aire vaut 100 m². C'est le milieu de l'intervalle trouvé.

## Exercice 7 — S'arrêter à temps (exercice pivot : vitesse)

**Difficulté : 5/5**

**Énoncé.** Une voiture roule à $v$ mètres par seconde. Le conducteur met 1 seconde à réagir. Puis il freine, sur route sèche, pendant $\dfrac{v^2}{14}$ mètres. Un enfant traverse à 28 m.

**Rappel.** Le cours [mouvement et vitesse](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md) donne $d = v\,t$ quand la vitesse est constante. Pour passer des mètres par seconde aux kilomètres par heure, on multiplie par 3,6.

1. Écrivez la distance d'arrêt $D(v)$.
2. Démontrez pour quelles vitesses la voiture s'arrête à temps.
3. Convertissez en km/h. Que remarquez-vous ?
4. Sur route mouillée, le freinage est deux fois plus long. Quelle vitesse ne faut-il pas dépasser ? Utilisez le programme.

![Distance d'arrêt selon la vitesse : réaction, puis freinage](img/ineq-ex-arret.svg)

**Sur le graphe.**

- **Partie orange.** La distance parcourue avant de freiner.
- **Partie bleue.** Le freinage, qui grandit comme le carré de la vitesse.
- **Interprétation.** À 90 km/h, il faut plus de deux fois la distance de 50 km/h.

**Solution**

1. **$D(v) = v + \dfrac{v^2}{14}$.** La réaction prend $v \times 1$ mètre.

2. **On résout $D(v) \leq 28$.**

::: demonstration

**Données.** $D(v) = v + \dfrac{v^2}{14}$, avec $v \geq 0$, en mètres par seconde.

**On cherche.** Les vitesses telles que $D(v) \leq 28$ m.

**Raisonnement.** Démonstration directe : on se ramène au signe d'un produit.

:::: calcul Ramener à zéro, puis factoriser
- [3] On multiplie par 14, qui est positif : $14v + v^2 \leq 392$.
- [3] On met tout du même côté : $v^2 + 14v - 392 \leq 0$.
- [4] On factorise : $(v + 28)(v - 14) = v^2 + 14v - 392$. Vous pouvez le vérifier en développant.
- [4] Comme $v \geq 0$, le facteur $v + 28$ est positif. Le produit a le signe de $v - 14$.
- [1] La condition devient :

  $$0 \leq v \leq 14$$

::::

**Conclusion.** La voiture s'arrête avant l'enfant si sa vitesse ne dépasse pas 14 m/s.

:::

3. **50,4 km/h.** C'est presque exactement la limite en ville. À 60 km/h, la voiture roule encore à près de 40 km/h quand elle atteint l'enfant.

4. **Environ 39 km/h.** Le freinage devient $\dfrac{v^2}{7}$, et le programme trouve 10,9 m/s. Rouler à 50 km/h sous la pluie est donc déjà trop rapide.

```python run
def stopping(speed, braking=14, reaction=1):
    return speed * reaction + speed ** 2 / braking


def fastest(distance, braking):
    """Largest speed, step 0.1 km/h."""
    kmh = 0.0
    while stopping((kmh + 0.1) / 3.6, braking) <= distance:
        kmh += 0.1
    return kmh


for kmh in (30, 50, 90, 130):
    dry = stopping(kmh / 3.6)
    wet = stopping(kmh / 3.6, braking=7)
    print(f"{kmh:3} km/h : sec {dry:.0f} m,"
          f" mouillé {wet:.0f} m")
for name, braking in (("sec", 14), ("mouillé", 7)):
    print(f"28 m, {name} : {fastest(28, braking):.0f} km/h")
```

**Ce que cela représente.**

- **Données.** 1 seconde de réaction et 28 m devant soi.
- **Méthode.** On résout $(v + 28)(v - 14) \leq 0$.
- **Résultat.** $v \leq 14$ m/s, soit 50 km/h.
- **Interprétation.** Une limite de vitesse est la solution d'une inéquation. Elle suppose un conducteur attentif et une route sèche.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quand retourne-t-on le sens d'une inégalité ?
2. Quel est le signe d'un produit de deux nombres négatifs ?
3. Par quoi commencer pour résoudre $x^2 > 3x$ ?
4. Que marque la double barre ?
5. Comment lire une inéquation sur un graphique de droites ? Quel cours lire ?

**Solution**

1. **Quand on multiplie ou divise par un nombre négatif.** À revoir : [Les trois règles](#les-trois-regles).
2. **Positif.** À revoir : [Deux interrupteurs](#deux-interrupteurs).
3. **Par tout mettre d'un côté, puis factoriser.** À revoir : [Le tableau de signes](#le-tableau-de-signes).
4. **Une valeur interdite.** À revoir : [Exercice 4](#exercice-4-un-quotient).
5. **On compare les hauteurs de deux droites.** À revoir : [équations de droites](03-equations-de-droites.md).

## L'essentiel

- La réponse est un intervalle, ou plusieurs.
- Un nombre négatif retourne le sens.
- On ne multiplie jamais par une inconnue de signe inconnu.
- Zéro à droite, produit à gauche, puis tableau.
- Un test avec une valeur simple attrape presque toutes les erreurs.
- Le résultat à connaître : si $a > 0$, $\boldsymbol{ax + b > 0}$ équivaut à $\boldsymbol{x > -\dfrac{b}{a}}$.
- Image mentale : la lampe aux deux interrupteurs.

# Récapitulatif / antisèche

| Je vois | Je fais |
|---|---|
| $ax + b \leq c$ | j'isole $x$, attention au signe de $a$ |
| un produit et 0 | tableau, une ligne par facteur |
| $x^2 \leq k$, avec $k > 0$ | $-\sqrt{k} \leq x \leq \sqrt{k}$ |
| $x^2 \geq k$, avec $k > 0$ | $x \leq -\sqrt{k}$ ou $x \geq \sqrt{k}$ |
| un quotient | valeur interdite d'abord |
| autre chose que 0 à droite | je retranche, puis je factorise |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : les contenus attendus.

## Vidéos et liens

- [Vidéos : inéquations et tableaux de signes (YouTube)](https://www.youtube.com/results?search_query=inequation+tableau+de+signes+seconde+cours)
- [Second degré](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : quand on ne trouve pas la factorisation.
