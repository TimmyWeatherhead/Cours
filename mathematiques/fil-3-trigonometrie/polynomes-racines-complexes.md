---
id: Timmy-MAT-TRI-PRAC-001
titre: Polynômes et racines complexes : factoriser par z − a
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, polynômes, racines complexes, factorisation par z − a, racines conjuguées, racines n-ièmes de l'unité, vibrations]
metiers: [Conception mécanique et calcul, Automatisme]
ordre: 5
resume: Une équation de degré 3 ou plus se résout quand on connaît une de ses solutions : on factorise, et il reste une équation plus simple. Avec les nombres complexes, on trouve aussi les solutions qui ne se voient pas sur une courbe. Elles servent à placer des trous sur un cercle et à savoir si une vibration s'éteint.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [Nombres complexes](nombres-complexes.md) · [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) (fil 1) · **Sert à** : [Transmissions, engrenages et vibrations](transmissions-engrenages-vibrations.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · Nombres complexes, « Équations polynomiales » : « Solutions complexes d'une équation du second degré à coefficients réels. Factorisation de zⁿ − aⁿ par z − a. Si P est un polynôme et P(a) = 0, factorisation de P par z − a. Un polynôme de degré n admet au plus n racines. » ; capacités attendues : « Résoudre une équation polynomiale de degré 2 à coefficients réels. Résoudre une équation de degré 3 à coefficients réels dont une racine est connue. Factoriser un polynôme dont une racine est connue. » ; démonstrations : « Factorisation de zⁿ − aⁿ par z − a. Factorisation de P(z) par z − a si P(a) = 0. » et « Le nombre de solutions d'une équation polynomiale est inférieur ou égal à son degré. » ; « Nombres complexes : point de vue algébrique » : « Conjugaison. Propriétés algébriques. », démonstration « Conjugué d'un produit, d'un inverse, d'une puissance entière. » ; « Utilisation des nombres complexes en géométrie » : « Racines n-ièmes de l'unité. Description de l'ensemble 𝕌n des racines n-ièmes de l'unité. Représentation géométrique. Cas particuliers : n = 2, 3, 4. », démonstration « Détermination de l'ensemble 𝕌n. » · les formules de Viète, « problème possible » du programme, sont un approfondissement

**À la fin de ce cours, vous saurez :**

- vérifier qu'un nombre est racine d'un polynôme, puis factoriser (exercices 1 et 2) ;
- trouver une deuxième racine avec le conjugué (exercices 1, 3 et 5) ;
- résoudre une équation de degré 3 dont une racine est connue (exercices 3 et 7) ;
- placer sur un cercle les solutions d'une équation comme $z^3 = 8$ (exercices 2 et 4) ;
- dire si une vibration s'éteint, en lisant les racines (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le second degré, revu dans ℂ

On plie une plaque de tôle pour en faire un bac de 8 litres. La hauteur $x$ du bac, en centimètres, vérifie une équation avec $x^3$. Un essai montre que 10 convient. Y a-t-il d'autres hauteurs possibles ? Ce cours donne la méthode, et l'exercice 7 la réponse.

<!-- zone-niveau second-degre-dans-c : Seconde → Terminale -->
::: niveau Seconde
En Seconde, vous résolvez des équations produit nul : $(x + 1)(x - 3) = 0$ équivaut à $x + 1 = 0$ ou $x - 3 = 0$, soit $x = -1$ ou $x = 3$. **Chaque facteur du premier degré donne une solution.** En développant, $(x + 1)(x - 3) = x^2 - 2x - 3$.

Certaines équations n'ont aucune solution réelle : $x^2 = -1$, par exemple, car un carré est toujours positif ou nul. En Terminale, option mathématiques expertes, le cours [Nombres complexes](nombres-complexes.md) crée de nouveaux nombres où elle a deux solutions. Ce cours va ensuite au-delà de $x^2$ : $x^3$, $x^4$, et ainsi de suite.
:::

::: niveau Première
En Première, vous factorisez une fonction polynôme du second degré : si elle a deux racines $x_1$ et $x_2$, alors $f(x) = a(x - x_1)(x - x_2)$. Par exemple, $x^2 - 2x - 3 = (x + 1)(x - 3)$, de racines $-1$ et $3$. **Chaque racine donne un facteur du premier degré.**

Quand $\Delta < 0$, il n'y a pas de racine réelle : $x^2 - 2x + 2$ a $\Delta = 4 - 8 = -4$. En Terminale, option mathématiques expertes, le cours [Nombres complexes](nombres-complexes.md) lève cet obstacle : l'équation a alors deux racines complexes **conjuguées**. Ce cours passe ensuite du degré 2 à un degré $n$ quelconque.
:::

::: niveau Terminale
En première, vous avez factorisé une fonction polynôme du second degré : si elle a deux racines $x_1$ et $x_2$, alors $f(x) = a(x - x_1)(x - x_2)$. **Chaque racine donne un facteur du premier degré.** Le cours [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) l'a démontré.

Quand $\Delta < 0$, il n'y avait pas de racine réelle. Le cours [Nombres complexes](nombres-complexes.md) a levé cet obstacle : dans $\mathbb{C}$, l'équation a deux racines **conjuguées**. Ce cours fait le pas suivant : il passe du degré 2 à un degré $n$ quelconque.
:::

::: facile
En première, une racine donne un facteur.
Par exemple, $-1$ et $3$ donnent $(x + 1)(x - 3)$.
Quand $\Delta < 0$, il n'y a pas de racine réelle.
Dans $\mathbb{C}$, il y a alors 2 racines conjuguées.
Ce cours va plus loin que le degré 2.
:::

## Un polynôme de degré n

Un **polynôme de degré $n$** à coefficients complexes est une fonction de la variable complexe $z$ qui s'écrit :

$$P(z) = a_n z^n + a_{n-1} z^{n-1} + \dots + a_1 z + a_0$$

Les nombres $a_0$, $a_1$, …, $a_n$ sont ses **coefficients**, et le **coefficient dominant** $a_n$ n'est pas nul. Un nombre $a$ est une **racine** de $P$ si $P(a) = 0$. Résoudre l'**équation polynomiale** $P(z) = 0$, c'est trouver toutes ses racines.

Par exemple, $P(z) = z^3 - 3z^2 + 4z - 2$ est de degré 3. Ses coefficients sont réels : $a_3 = 1$, $a_2 = -3$, $a_1 = 4$, $a_0 = -2$. Et $1$ est une racine, car $P(1) = 1 - 3 + 4 - 2 = 0$.

::: facile
Un polynôme est une somme de puissances de $z$.
On multiplie chaque puissance par un nombre : un coefficient.
Le degré est la plus grande puissance.
Une racine est un nombre qui donne 0.
:::

## Une racine, un facteur

<!-- zone-niveau une-racine-un-facteur : Seconde → Terminale -->
::: niveau Seconde
Vous savez développer : $(x - 1)(x^2 - 2x + 2) = x^3 - 3x^2 + 4x - 2$. Le théorème central du cours fait le chemin inverse : **si un nombre $a$ annule l'expression, on peut la factoriser par $x - a$**. Ici, $1$ l'annule, car $1 - 3 + 4 - 2 = 0$. Il reste une équation produit nul, plus simple à résoudre.
:::

::: niveau Première
Le théorème central du cours prolonge la Première : **si $P(a) = 0$, alors $P(x) = (x - a)\,Q(x)$**, où $Q$ est un polynôme de degré un de moins. On cherche ensuite les racines de $Q$, qui est plus simple. Pour un degré 3, il reste un second degré, que l'on résout avec le discriminant $\Delta$.
:::

::: niveau Terminale
Le théorème central du cours prolonge la première : **si $P(a) = 0$, alors $P(z) = (z - a)\,Q(z)$**, où $Q$ est un polynôme de degré $n - 1$. On cherche ensuite les racines de $Q$, qui est plus simple. Pour un degré 3, il reste un second degré, que l'on sait résoudre.
:::

**Ce que cela représente.**

- **Données.** Le polynôme $P(z) = z^3 - 3z^2 + 4z - 2$ du dessin, panneaux 2 et 3, et sa racine $1$.
- **Méthode.** On factorise par $z - 1$, puis on résout le second degré qui reste :

  $$P(z) = (z - 1)(z^2 - 2z + 2)$$

- **Résultat.** Le facteur $z^2 - 2z + 2$ a $\Delta = 4 - 8 = -4$, donc deux racines $z = 1 \pm i$.
- **Interprétation.** Sur les réels, la courbe ne coupe l'axe qu'une fois (panneau 2). Dans $\mathbb{C}$, on voit les trois racines (panneau 3) : trois racines, trois facteurs.

![1. La parabole x² − 2x − 3 = (x + 1)(x − 3) coupe l'axe en −1 et 3 : deux racines, deux facteurs. 2. La courbe de P(x) = x³ − 3x² + 4x − 2 = (x − 1)(x² − 2x + 2) ne coupe l'axe qu'en 1. 3. Dans le plan complexe, les trois racines de P : 1, 1 + i et 1 − i](img/polyc-racines.svg)

::: facile
Si un nombre $a$ annule $P$, on peut écrire $P(z) = (z - a) \times Q(z)$.
Le polynôme $Q$ a un degré de moins.
On cherche alors les racines de $Q$.
Pour un degré 3, il reste un degré 2.
:::

## Pas plus de racines que le degré

<!-- zone-niveau au-plus-n-racines : Seconde → Terminale -->
::: niveau Seconde
Chaque solution « consomme » un facteur $x - a$, et chaque facteur fait baisser de 1 la plus grande puissance de $x$, le **degré**. Une expression de degré $n$ s'annule donc au plus $n$ fois. Par exemple, $x^2 - 2x - 3 = 0$ a au plus 2 solutions : ce sont $-1$ et $3$. On sait alors qu'on les a **toutes** trouvées.
:::

::: niveau Première
Chaque racine « consomme » un facteur $x - a$, et chaque facteur fait baisser le degré de 1. Vous le savez pour le second degré : au plus 2 racines. De même, un polynôme de degré $n$ a au plus $n$ racines.

C'est ce qui permet d'écrire « on a trouvé **toutes** les solutions » à la fin d'une résolution.
:::

::: niveau Terminale
Chaque racine « consomme » un facteur $z - a$, et chaque facteur fait baisser le degré de 1. Un polynôme de degré $n$ ne peut donc pas avoir plus de $n$ racines. C'est ce qui permet d'écrire « on a trouvé **toutes** les solutions » à la fin d'une résolution.
:::

```mermaid
flowchart TB
    P["P(z) de degré n<br/>P(a) = 0"] --> F["P(z) = (z − a)·Q(z)<br/>Q de degré n − 1"]
    F --> R["Racines de P<br/>a et celles de Q"]
    R --> N["Au plus n racines"]
    F --> D["Degré 3 ?<br/>il reste un degré 2"]
    D --> C["Δ < 0, coefficients réels<br/>racines conjuguées"]
```

<!-- zone-niveau racines-conjuguees : Seconde → Terminale -->
::: niveau Seconde
Une dernière propriété se voit sur tous les dessins de ce cours. Quand les nombres de l'expression sont **réels**, les solutions complexes de Terminale vont **par paires** : leurs points sont symétriques par rapport à l'axe des abscisses. Par exemple, $1 + i$ et $1 - i$ sont placés aux points $(1 \,; 1)$ et $(1 \,; -1)$.
:::

::: niveau Première
Une dernière propriété se voit sur tous les dessins de ce cours. Quand les coefficients sont **réels**, les racines complexes non réelles vont **par paires conjuguées** : $1 + i$ et $1 - i$, aux points $(1 \,; 1)$ et $(1 \,; -1)$, symétriques par rapport à l'axe des abscisses. C'est le cas des deux racines d'un second degré à $\Delta < 0$.
:::

::: niveau Terminale
Une dernière propriété se voit sur tous les dessins de ce cours. Quand les coefficients sont **réels**, les racines non réelles vont **par paires conjuguées**, symétriques par rapport à l'axe réel : $1 + i$ et $1 - i$, par exemple.
:::

> **À retenir** :
>
> - **Une racine, un facteur.** Si $a$ est racine, on peut factoriser par $z - a$.
> - **Le nombre de racines.** Un polynôme de degré $n$ a au plus $n$ racines.
> - **Les paires.** Si les coefficients sont réels, les racines non réelles sont conjuguées deux à deux.

::: facile
Chaque racine donne un facteur.
Chaque facteur enlève 1 au degré.
Donc un polynôme de degré $n$ a au plus $n$ racines.
Si les coefficients sont réels, les racines non réelles vont par 2.
Chacune a sa jumelle de l'autre côté de l'axe horizontal.
:::

# Les formules

## L'identité zⁿ − aⁿ = (z − a)(zⁿ⁻¹ + … + aⁿ⁻¹)

Vous connaissez déjà $z^2 - a^2 = (z - a)(z + a)$. La même factorisation existe pour toutes les puissances. Pour tout entier $n \ge 1$ et tous complexes $z$ et $a$ :

$$z^n - a^n = (z - a)\left(z^{n-1} + a\,z^{n-2} + a^2 z^{n-3} + \dots + a^{n-2} z + a^{n-1}\right)$$

- $n$ : l'exposant, un entier au moins égal à 1 ;
- $z$ et $a$ : deux nombres complexes ;
- le second facteur : une somme de $n$ termes $a^k z^{n-1-k}$, pour $k$ de 0 à $n - 1$.

Dans chaque terme, les exposants de $a$ et de $z$ ont pour somme $n - 1$. Le programme demande de savoir démontrer cette formule.

::: demonstration La factorisation de zⁿ − aⁿ

**Données.** Un entier $n \ge 1$ et deux nombres complexes $z$ et $a$. On note $S = z^{n-1} + a\,z^{n-2} + \dots + a^{n-2} z + a^{n-1}$.

**On cherche.** À démontrer que $(z - a)\,S = z^n - a^n$.

**Raisonnement.** Démonstration directe : on développe le produit, puis on constate que les termes s'éliminent deux à deux.

**Étape 1, développer.**

:::: calcul Développement de (z − a) S
- [3] On distribue le facteur $z - a$ : le produit vaut $z\,S - a\,S$.
- [3] On multiplie chaque terme de $S$ par $z$ ; chaque exposant de $z$ augmente de 1 :

  $$z\,S = z^n + a\,z^{n-1} + a^2 z^{n-2} + \dots + a^{n-1} z$$

- [3] On multiplie chaque terme de $S$ par $a$ ; chaque exposant de $a$ augmente de 1 :

  $$a\,S = a\,z^{n-1} + a^2 z^{n-2} + \dots + a^{n-1} z + a^n$$

- [4] Les termes $a\,z^{n-1}$, $a^2 z^{n-2}$, …, $a^{n-1} z$ sont dans les deux lignes. Dans la différence $z\,S - a\,S$, ils s'éliminent deux à deux.
- [4] Il reste le premier terme de $z\,S$ et le dernier terme de $a\,S$ :

  $$z\,S - a\,S = z^n - a^n$$

- [1] Identité :

  $$z^n - a^n = (z - a)\left(z^{n-1} + a\,z^{n-2} + \dots + a^{n-2} z + a^{n-1}\right)$$

::::

**Étape 2, la racine $a$.** En prenant $z = a$, le membre de gauche vaut $a^n - a^n = 0$. Le facteur $z - a$ s'annule bien en $a$.

**Conclusion.** Pour tout entier $n \ge 1$ et tous complexes $z$ et $a$, $z^n - a^n = (z - a)\left(z^{n-1} + a\,z^{n-2} + \dots + a^{n-1}\right)$.

**Source.** [Programme de mathématiques expertes de terminale générale, Éduscol, 2019, équations polynomiales, première démonstration](https://eduscol.education.gouv.fr/sites/default/files/document/spe264annexe1158825pdf-84165.pdf)

:::

```python run
def second_factor(z, a, n):
    return sum(a**k * z**(n - 1 - k) for k in range(n))


tests = [(2 + 1j, 1 - 3j, 3), (0.5 - 2j, 2, 5), (3j, -1 + 1j, 8)]
for z, a, n in tests:
    gap = abs((z - a) * second_factor(z, a, n) - (z**n - a**n))
    shown = f"{gap:.3f}".replace(".", ",")
    print(f"n = {n} : écart entre les deux membres = {shown}")
```

Le programme affiche un écart nul, au millième près, pour trois choix de $z$, $a$ et $n$. C'est un contrôle sur trois exemples : la preuve est la démonstration.

**Ce que cela représente.**

- **Données.** $n = 3$ et $a = 2$, au panneau 1 du dessin.
- **Méthode.** Dans le développement, les termes $2z^2$ et $4z$ apparaissent avec les deux signes :

  $$z^3 - 2^3 = (z - 2)(z^2 + 2z + 4)$$

- **Résultat.** Le facteur $z^2 + 2z + 4$ a $\Delta = 4 - 16 = -12 < 0$, donc deux racines :

  $$z = \frac{-2 \pm i\sqrt{12}}{2} = -1 \pm i\sqrt{3}$$

- **Interprétation.** L'équation $z^3 = 8$ a trois solutions, $2$ et $-1 \pm i\sqrt{3}$. Chacune a pour module $\sqrt{1 + 3} = 2$ : elles sont sur le cercle de rayon 2 (panneau 2).

![1. Le développement de (z − 2)(z² + 2z + 4) en deux lignes : z × (…) donne z³ + 2z² + 4z, −2 × (…) donne −2z² − 4z − 8 ; les termes en z² et en z s'éliminent, il reste z³ − 8. 2. Les trois racines de z³ = 8, 2, −1 + i√3 et −1 − i√3, sommets d'un triangle équilatéral inscrit dans le cercle de rayon 2](img/polyc-identite.svg)

## La factorisation par z − a d'un polynôme qui s'annule en a

L'identité précédente donne la propriété centrale du cours. Soit $P$ un polynôme de degré $n \ge 1$. **Si $P(a) = 0$, il existe un polynôme $Q$ de degré $n - 1$ tel que, pour tout complexe $z$ :**

$$P(z) = (z - a)\,Q(z)$$

- $a$ : une racine de $P$ ;
- $Q$ : le **quotient**, qui a le même coefficient dominant que $P$.

Par exemple, $z^3 - 1$ s'annule en 1, et $z^3 - 1 = (z - 1)(z^2 + z + 1)$. Le programme demande aussi de savoir démontrer cette propriété.

::: demonstration Une racine donne un facteur

**Données.** $P(z) = a_n z^n + \dots + a_1 z + a_0$, de degré $n \ge 1$, avec $a_n \neq 0$, et un complexe $a$ tel que $P(a) = 0$.

**On cherche.** Un polynôme $Q$ de degré $n - 1$ tel que $P(z) = (z - a)\,Q(z)$.

**Raisonnement.** Démonstration directe : on écrit $P(z) - P(a)$ comme une somme de termes $a_k(z^k - a^k)$, puis on factorise chacun par $z - a$ avec l'identité précédente.

**Étape 1, faire apparaître les différences de puissances.**

:::: calcul P(z) − P(a), terme à terme
- [3] Comme $P(a) = 0$, on a $P(z) = P(z) - P(a)$.
- [4] On écrit la différence terme à terme ; les termes constants $a_0$ s'éliminent :

  $$P(z) - P(a) = a_n(z^n - a^n) + \dots + a_2(z^2 - a^2) + a_1(z - a)$$

- [3] D'après l'identité précédente, pour chaque $k$ de 1 à $n$, $z^k - a^k = (z - a)\,S_k(z)$, avec :

  $$S_k(z) = z^{k-1} + a\,z^{k-2} + \dots + a^{k-1}$$

- [4] $S_k$ est un polynôme de degré $k - 1$, de coefficient dominant 1 ; pour $k = 1$, $S_1(z) = 1$.
- [3] On remplace chaque différence, puis on met $z - a$ en facteur commun :

  $$P(z) = (z - a)\left(a_n S_n(z) + \dots + a_2 S_2(z) + a_1\right)$$

- [1] Factorisation, avec $Q(z) = a_n S_n(z) + \dots + a_2 S_2(z) + a_1$ :

  $$P(z) = (z - a)\,Q(z)$$

::::

**Étape 2, le degré de $Q$.** Dans $Q(z)$, seul le terme $a_n S_n(z)$ contient $z^{n-1}$, avec le coefficient $a_n$. Les autres termes sont de degré au plus $n - 2$. Or $a_n \neq 0$, donc $Q$ est de degré $n - 1$, de coefficient dominant $a_n$.

**Conclusion.** Si $P$ est de degré $n \ge 1$ et $P(a) = 0$, alors $P(z) = (z - a)\,Q(z)$ pour tout complexe $z$. Le polynôme $Q$ est de degré $n - 1$ et a le même coefficient dominant que $P$.

**Source.** [Arnaud Bodin, *Polynômes*, Exo7, troisième partie, proposition 7](https://exo7.emath.fr/cours/ch_polynomes.pdf)

:::

```python run
def evaluate(coefficients, z):
    total = 0
    for c in coefficients:
        total = total * z + c
    return total


p = [1, -3, 4, -2]     # z³ − 3z² + 4z − 2
q = [1, -2, 2]         # z² − 2z + 2
print("P(1) =", evaluate(p, 1))
points = [0, 2, 1j, 3 - 2j]
gap = max(abs(evaluate(p, z) - (z - 1) * evaluate(q, z)) for z in points)
shown = f"{gap:.3f}".replace(".", ",")
print(f"plus grand écart entre P(z) et (z − 1) Q(z) : {shown}")
```

Le programme affiche $P(1) = 0$ et un écart nul : les deux écritures de $P$ donnent la même valeur en quatre points.

En pratique, on ne refait pas la démonstration : on trouve $Q$ par **identification des coefficients**. On écrit $Q(z) = z^2 + bz + c$, on développe $(z - a)\,Q(z)$, puis on égale les coefficients à ceux de $P$. Deux polynômes égaux pour tout $z$ ont les mêmes coefficients : le programme l'admet.

**Ce que cela représente.**

- **Données.** $P(z) = z^3 - 3z^2 + 4z - 2$ et sa racine $1$ (dessin, panneau 1).
- **Méthode.** On développe et on identifie :

  $$(z - 1)(z^2 + bz + c) = z^3 + (b - 1)z^2 + (c - b)z - c$$

- **Résultat.** En $z^2$, $b - 1 = -3$, donc $b = -2$. En $1$, $-c = -2$, donc $c = 2$. Contrôle en $z$ : $c - b = 2 + 2 = 4$.
- **Interprétation.** Sur les réels (panneau 2), $Q(x) = (x - 1)^2 + 1 \ge 1$. Donc $P(x) = (x - 1)\,Q(x)$ a le signe de $x - 1$ : une seule racine réelle.

![1. Le tableau d'identification : les coefficients de (z − 1)(z² + bz + c), soit 1, b − 1, c − b, −c, égalés à ceux de P, soit 1, −3, 4, −2 ; b = −2, c = 2 et le contrôle c − b = 4. 2. Sur les réels, la courbe de P(x), la droite x − 1 et la parabole Q(x) = x² − 2x + 2, de minimum Q(1) = 1](img/polyc-factorisation.svg)

## Au plus n racines

Le programme demande de démontrer que **le nombre de solutions d'une équation polynomiale est inférieur ou égal à son degré**. On s'appuie sur une propriété de $\mathbb{C}$ : un produit est nul si et seulement si l'un de ses facteurs est nul. Elle se démontre avec l'inverse : si $u \neq 0$ et $uv = 0$, alors $v = u^{-1} \times 0 = 0$.

::: demonstration Le nombre de racines ne dépasse pas le degré

**Données.** Pour tout entier $n \ge 1$, la propriété $\mathcal{P}(n)$ : « tout polynôme de degré $n$ a au plus $n$ racines ».

**On cherche.** À démontrer $\mathcal{P}(n)$ pour tout entier $n \ge 1$.

**Raisonnement.** Démonstration par récurrence : initialisation au degré 1, puis hérédité avec la factorisation par $z - a$.

**Étape 1, initialisation.** Un polynôme de degré 1 s'écrit $P(z) = a_1 z + a_0$, avec $a_1 \neq 0$. On résout $P(z) = 0$ :

:::: calcul Racine d'un polynôme de degré 1
- [3] On retire $a_0$ aux deux membres de $a_1 z + a_0 = 0$ :

  $$a_1 z = -a_0$$

- [4] On divise les deux membres par $a_1$, qui n'est pas nul.
- [1] Une seule racine :

  $$z = -\frac{a_0}{a_1}$$

::::

Donc $\mathcal{P}(1)$ est vraie.

**Étape 2, hérédité.** Supposons $\mathcal{P}(k)$ vraie pour un entier $k \ge 1$. Soit $P$ un polynôme de degré $k + 1$.

- Si $P$ n'a aucune racine, il en a 0, donc au plus $k + 1$.
- Sinon, soit $a$ une racine. D'après la factorisation, $P(z) = (z - a)\,Q(z)$, avec $Q$ de degré $k$.

**Étape 3, les racines de $P$.** Un produit est nul si et seulement si l'un des facteurs est nul :

$$P(z) = 0 \quad \text{si et seulement si} \quad z = a \ \text{ou} \ Q(z) = 0$$

Les racines de $P$ sont donc $a$ et les racines de $Q$. Or $Q$ a au plus $k$ racines, d'après $\mathcal{P}(k)$. Ainsi $P$ a au plus $k + 1$ racines : $\mathcal{P}(k + 1)$ est vraie.

**Conclusion.** Par récurrence, pour tout entier $n \ge 1$, un polynôme de degré $n$ a au plus $n$ racines : l'équation $P(z) = 0$ a au plus $n$ solutions.

**Source.** [Programme de mathématiques expertes de terminale générale, Éduscol, 2019, équations polynomiales, démonstration sur le nombre de solutions](https://eduscol.education.gouv.fr/sites/default/files/document/spe264annexe1158825pdf-84165.pdf)

:::

```python run
import cmath


def evaluate(coefficients, z):
    total = 0
    for c in coefficients:
        total = total * z + c
    return total


cubic = [1, 0, -3, 2]   # z³ − 3z + 2 = (z − 1)²(z + 2)
print("P(1) =", evaluate(cubic, 1), "; P(−2) =", evaluate(cubic, -2))
roots_of_8 = [2 * cmath.exp(2j * cmath.pi * k / 3) for k in range(3)]
worst = max(abs(z**3 - 8) for z in roots_of_8)
shown = f"{worst:.3f}".replace(".", ",")
print(f"z³ = 8 pour les 3 racines : plus grand écart {shown}")
```

Le programme vérifie que $1$ et $-2$ annulent $z^3 - 3z + 2$, et que les trois racines du dessin de l'identité vérifient $z^3 = 8$.

**Ce que cela représente.**

- **Données.** Deux polynômes de degré 3 : $z^3 - 8$ et $z^3 - 3z + 2$.
- **Méthode.** On les factorise :

  $$z^3 - 3z + 2 = (z - 1)^2(z + 2)$$

- **Résultat.** $z^3 - 8 = 0$ a trois solutions distinctes, $2$ et $-1 \pm i\sqrt{3}$ ; $z^3 - 3z + 2 = 0$ n'en a que deux, $z = 1$ et $z = -2$.
- **Interprétation.** Le théorème dit « au plus » $n$ racines, pas « exactement ». Une racine peut compter deux fois dans la factorisation : on dit qu'elle est **double**.

## L'équation du second degré à coefficients réels quand Δ < 0

C'est un rappel du cours [Nombres complexes](nombres-complexes.md). Pour $az^2 + bz + c = 0$, avec $a$, $b$, $c$ réels, $a \neq 0$ et $\Delta = b^2 - 4ac < 0$, les deux solutions sont conjuguées :

$$z_1 = \frac{-b + i\sqrt{-\Delta}}{2a} \qquad z_2 = \frac{-b - i\sqrt{-\Delta}}{2a}$$

Leur somme et leur produit sont réels, et ce sont les mêmes formules qu'en première :

$$z_1 + z_2 = -\frac{b}{a} \qquad z_1 z_2 = |z_1|^2 = \frac{c}{a}$$

**Ce que cela représente.**

- **Données.** Le facteur $Q(z) = z^2 - 2z + 2$ du dessin de la factorisation : $a = 1$, $b = -2$, $c = 2$.
- **Méthode.** $\Delta = (-2)^2 - 4 \times 1 \times 2 = -4 < 0$, donc $\sqrt{-\Delta} = 2$.
- **Résultat.** Les deux racines sont conjuguées :

  $$z_{1,2} = \frac{2 \pm 2i}{2} = 1 \pm i$$

- **Interprétation.** Leur produit vaut $(1 + i)(1 - i) = 1 + 1 = 2$. C'est bien $c / a = 2 / 1$, et c'est le carré du module : $|1 + i|^2 = 2$.

::: demonstration Les deux racines, leur somme et leur produit

**Données.** $az^2 + bz + c = 0$, avec $a$, $b$, $c$ réels, $a \neq 0$ et $\Delta = b^2 - 4ac < 0$.

**On cherche.** Les deux solutions, puis leur somme et leur produit.

**Raisonnement.** Démonstration directe : la forme canonique, une différence de deux carrés, puis un calcul avec les deux solutions.

**Étape 1, les deux solutions.**

:::: calcul De la forme canonique aux racines
- [3] On met $a$ en facteur et on fait apparaître un carré :

  $$az^2 + bz + c = a\left[\left(z + \frac{b}{2a}\right)^2 - \frac{\Delta}{4a^2}\right]$$

- [4] $-\Delta$ est un réel positif et $i^2 = -1$, donc $\Delta$ est le carré de $i\sqrt{-\Delta}$.
- [3] Le crochet est nul quand les deux carrés sont égaux, donc quand les deux nombres sont égaux ou opposés :

  $$z + \frac{b}{2a} = \pm\frac{i\sqrt{-\Delta}}{2a}$$

- [1] On retire $b / (2a)$ aux deux membres :

  $$z_1 = \frac{-b + i\sqrt{-\Delta}}{2a} \qquad z_2 = \frac{-b - i\sqrt{-\Delta}}{2a}$$

::::

**Étape 2, la somme et le produit.**

:::: calcul Additionner et multiplier les deux racines
- [3] Dans la somme, les termes en $i$ s'éliminent :

  $$z_1 + z_2 = \frac{-2b}{2a} = -\frac{b}{a}$$

- [4] Le produit est de la forme $(u + v)(u - v) = u^2 - v^2$, avec $u = -b$ et $v = i\sqrt{-\Delta}$ :

  $$z_1 z_2 = \frac{b^2 - \Delta}{4a^2}$$

- [1] On remplace $\Delta$ par $b^2 - 4ac$, puis on simplifie par $4a$ :

  $$z_1 z_2 = \frac{4ac}{4a^2} = \frac{c}{a}$$

::::

**Conclusion.** Les deux racines sont conjuguées ; leur somme vaut $-b / a$ et leur produit $c / a$, deux réels sans unité.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, deuxième partie, proposition 4 et corollaire 1](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

## Polynôme à coefficients réels : les racines non réelles sont conjuguées

Le conjugué d'une somme est la somme des conjugués. La même règle vaut pour un produit et pour une puissance entière. Par exemple, $i(1 + i) = -1 + i$ a pour conjugué $-1 - i$, et $-i(1 - i) = -1 - i$ aussi.

Appliquées à un polynôme, ces règles donnent : **si $P$ est à coefficients réels et si $P(z_0) = 0$, alors $P(\overline{z_0}) = 0$.**

::: demonstration Le conjugué d'une racine est racine

**Données.** $P(z) = a_n z^n + \dots + a_1 z + a_0$, avec des coefficients $a_k$ **réels**, et un complexe $z_0$ tel que $P(z_0) = 0$.

**On cherche.** À démontrer que $P(\overline{z_0}) = 0$.

**Raisonnement.** Démonstration directe : on calcule le conjugué de $P(z_0)$ avec les propriétés de la conjugaison.

**Étape 1, conjuguer $P(z_0)$.**

:::: calcul Le conjugué de P(z₀)
- [3] Le conjugué d'une somme est la somme des conjugués :

  $$\overline{P(z_0)} = \overline{a_n z_0^n} + \dots + \overline{a_1 z_0} + \overline{a_0}$$

- [4] Le conjugué d'un produit est le produit des conjugués, et celui d'une puissance est la puissance du conjugué : $\overline{a_k z_0^k} = \overline{a_k}\;\overline{z_0}^{\,k}$.
- [4] Chaque $a_k$ est réel, donc égal à son conjugué : $\overline{a_k} = a_k$.
- [3] On remplace dans la somme :

  $$\overline{P(z_0)} = a_n\,\overline{z_0}^{\,n} + \dots + a_1\,\overline{z_0} + a_0$$

- [1] On reconnaît $P$ calculé en $\overline{z_0}$ :

  $$\overline{P(z_0)} = P(\overline{z_0})$$

::::

**Étape 2, conclure.** Or $P(z_0) = 0$, et le conjugué de 0 est 0 :

$$P(\overline{z_0}) = \overline{P(z_0)} = \overline{0} = 0$$

**Conclusion.** Si $P$ est à coefficients réels, le conjugué d'une racine est encore une racine : les racines non réelles de $P$ vont par paires conjuguées.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, première partie, conjugué](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

```python run
def evaluate(coefficients, z):
    total = 0
    for c in coefficients:
        total = total * z + c
    return total


def fr(z):
    sign = "−" if z.imag < 0 else "+"
    return f"{z.real:.0f} {sign} {abs(z.imag):.0f}i".replace("-", "−")


real_p = [1, -2, 6, -2, 5]      # z⁴ − 2z³ + 6z² − 2z + 5
complex_p = [1, -3j, -2]        # z² − 3iz − 2
for z in (1j, 1 + 2j):
    image, mirror = evaluate(real_p, z), evaluate(real_p, z.conjugate())
    print(f"P({fr(z)}) = {abs(image):.0f}")
    print(f"P({fr(z.conjugate())}) = {abs(mirror):.0f}")
print("z² − 3iz − 2 en i :", fr(evaluate(complex_p, 1j)))
print("z² − 3iz − 2 en −i :", fr(evaluate(complex_p, -1j)))
```

Le programme trouve $0$ en $i$, $-i$, $1 + 2i$ et $1 - 2i$. Pour le polynôme à coefficients non réels, il trouve $0$ en $i$ mais $-6$ en $-i$.

**Ce que cela représente.**

- **Données.** $P(z) = z^4 - 2z^3 + 6z^2 - 2z + 5$, à coefficients réels (panneau 1), et $z^2 - 3iz - 2$ (panneau 2).
- **Méthode.** On factorise chacun :

  $$z^4 - 2z^3 + 6z^2 - 2z + 5 = (z^2 + 1)(z^2 - 2z + 5)$$

- **Résultat.** Les racines du premier sont $\pm i$ et $1 \pm 2i$. Le second vaut $(z - i)(z - 2i)$, de racines $i$ et $2i$, mais $(-i)^2 - 3i(-i) - 2 = -1 - 3 - 2 = -6 \neq 0$.
- **Interprétation.** Coefficients réels : le nuage des racines est symétrique par rapport à l'axe réel. Sans cette hypothèse, la symétrie disparaît.

![1. Les racines de z⁴ − 2z³ + 6z² − 2z + 5 = (z² + 1)(z² − 2z + 5), à coefficients réels : i et −i, 1 + 2i et 1 − 2i, symétriques par rapport à l'axe réel. 2. Les racines de z² − 3iz − 2 = (z − i)(z − 2i), i et 2i ; leurs conjugués −i et −2i ne sont pas racines](img/polyc-conjuguees.svg)

## Les racines n-ièmes de l'unité

Les **racines $n$-ièmes de l'unité** sont les solutions de $z^n = 1$ ; leur ensemble se note $\mathbb{U}_n$. Le polynôme $z^n - 1$ est de degré $n$ : il a au plus $n$ racines. La forme exponentielle permet d'en trouver exactement $n$.

$$\mathbb{U}_n = \left\{ e^{\frac{2ik\pi}{n}} \ ;\ k = 0, 1, \dots, n - 1 \right\}$$

- $n$ : le nombre de racines ;
- $k$ : le numéro de la racine, de 0 à $n - 1$ ;
- $2k\pi / n$ : l'argument de la racine numéro $k$, en radians.

::: demonstration Les n solutions de zⁿ = 1

**Données.** Un entier $n \ge 1$ et l'équation $z^n = 1$.

**On cherche.** L'ensemble $\mathbb{U}_n$ de ses solutions.

**Raisonnement.** Démonstration directe : on écrit $z$ sous forme exponentielle, on compare modules et arguments, puis on compte les solutions avec le théorème « au plus $n$ racines ».

**Étape 1, module et argument.**

:::: calcul Résolution de zⁿ = 1
- [3] Le nombre 0 n'est pas solution, car $0^n = 0 \neq 1$. On écrit donc $z = r\,e^{i\theta}$, avec $r > 0$.
- [3] D'après la formule de Moivre :

  $$z^n = r^n e^{in\theta}$$

- [4] Deux complexes non nuls sont égaux si et seulement s'ils ont le même module et le même argument à $2\pi$ près. Le module de 1 vaut 1 et un argument de 1 vaut 0.
- [4] Modules : $r^n = 1$ avec $r > 0$ réel, donc $r = 1$.
- [4] Arguments : $n\theta = 2k\pi$ avec $k$ entier ; on divise par $n$, non nul.
- [1] Les solutions sont les nombres :

  $$z = e^{\frac{2ik\pi}{n}} \qquad k \in \mathbb{Z}$$

::::

**Étape 2, compter les solutions.** Pour $k = 0, 1, \dots, n - 1$, les arguments $2k\pi / n$ sont dans $[0 \,;\, 2\pi[$ et distincts : on obtient $n$ points distincts du cercle. Or $z^n - 1$ a au plus $n$ racines. Il n'y en a donc pas d'autre : changer $k$ de $n$ fait un tour complet.

**Conclusion.** $\mathbb{U}_n$ compte exactement $n$ éléments, les nombres $e^{\frac{2ik\pi}{n}}$ pour $k = 0, 1, \dots, n - 1$, tous de module 1.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, troisième partie, proposition 6](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

```python run
import cmath


def fr(x):
    return f"{round(x, 3) + 0:g}".replace(".", ",").replace("-", "−")


def fr_complex(z):
    sign = "−" if round(z.imag, 3) < 0 else "+"
    return f"{fr(z.real)} {sign} {fr(abs(z.imag))}i"


for n in (2, 3, 4):
    roots = [cmath.exp(2j * cmath.pi * k / n) for k in range(n)]
    worst = max(abs(z**n - 1) for z in roots)
    print(f"n = {n} :", " ; ".join(fr_complex(z) for z in roots))
    print(f"  plus grand écart entre zⁿ et 1 : {fr(worst)}")
```

Le programme retrouve les racines du dessin, arrondies au millième : $\sqrt{3} / 2 \approx 0{,}866$.

**Ce que cela représente.**

- **Données.** Les cas $n = 2$, $3$ et $4$ demandés par le programme, aux trois panneaux du dessin.
- **Méthode.** On remplace $k$ par $0, 1, \dots, n - 1$ dans $e^{\frac{2ik\pi}{n}}$. Pour $n = 3$, avec $k = 1$ :

  $$e^{\frac{2i\pi}{3}} = \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3} = -\frac{1}{2} + i\frac{\sqrt{3}}{2}$$

- **Résultat.** $\mathbb{U}_2 = \{1 \,;\, -1\}$, $\mathbb{U}_3 = \left\{1 \,;\, -\frac{1}{2} + i\frac{\sqrt{3}}{2} \,;\, -\frac{1}{2} - i\frac{\sqrt{3}}{2}\right\}$ et $\mathbb{U}_4 = \{1 \,;\, i \,;\, -1 \,;\, -i\}$.
- **Interprétation.** Les racines sont régulièrement espacées sur le cercle de rayon 1, tous les $360° / n$ : un segment, un triangle équilatéral, un carré.

![Les racines n-ièmes de l'unité sur le cercle de rayon 1. 1. n = 2 : 1 et −1. 2. n = 3 : 1, −1/2 + i√3/2 et −1/2 − i√3/2, aux angles 0°, 120° et 240°, triangle équilatéral. 3. n = 4 : 1, i, −1 et −i, carré](img/polyc-unite.svg)

## Approfondissement : les formules de Viète en degré 3

Le programme les cite comme « problème possible ». Si $P(z) = az^3 + bz^2 + cz + d$ a pour racines $z_1$, $z_2$ et $z_3$, alors $P(z) = a(z - z_1)(z - z_2)(z - z_3)$. Une racine double est écrite deux fois. En développant et en identifiant :

$$z_1 + z_2 + z_3 = -\frac{b}{a} \qquad z_1 z_2 z_3 = -\frac{d}{a}$$

**Ce que cela représente.**

- **Données.** $P(z) = z^3 - 3z^2 + 4z - 2$, de racines $1$, $1 + i$, $1 - i$.
- **Méthode.** Somme et produit des racines :

  $$1 + (1 + i) + (1 - i) = 3 \qquad 1 \times (1 + i)(1 - i) = 2$$

- **Résultat.** Avec les coefficients, $-b / a = 3 / 1 = 3$ et $-d / a = 2 / 1 = 2$ : on retrouve les mêmes nombres.
- **Interprétation.** Comme en première, la somme et le produit des racines servent à **contrôler** une résolution.

::: demonstration La somme et le produit des trois racines

**Données.** $P(z) = az^3 + bz^2 + cz + d$, avec $a \neq 0$, de racines $z_1$, $z_2$ et $z_3$, une racine double étant écrite deux fois.

**On cherche.** La somme et le produit des racines, avec les coefficients de $P$.

**Raisonnement.** Démonstration directe : on développe la forme factorisée, puis on identifie les coefficients.

**Étape unique, développer et identifier.**

:::: calcul De la forme factorisée aux coefficients
- [3] On part de la forme factorisée : chaque racine donne un facteur, et le coefficient dominant reste $a$ :

  $$P(z) = a(z - z_1)(z - z_2)(z - z_3)$$

- [4] On développe les deux premières parenthèses :

  $$(z - z_1)(z - z_2) = z^2 - (z_1 + z_2)z + z_1 z_2$$

- [4] On multiplie par $z - z_3$. Le coefficient de $z^2$ est $-(z_1 + z_2 + z_3)$ et le terme constant est $-z_1 z_2 z_3$.
- [3] On multiplie par $a$, puis on égale aux coefficients de $P$ :

  $$b = -a(z_1 + z_2 + z_3) \qquad d = -a\,z_1 z_2 z_3$$

- [1] On divise par $-a$, qui n'est pas nul :

  $$z_1 + z_2 + z_3 = -\frac{b}{a} \qquad z_1 z_2 z_3 = -\frac{d}{a}$$

::::

**Conclusion.** Les coefficients donnent la somme et le produit des racines, des nombres sans unité, sans résoudre l'équation.

**Source.** [Arnaud Bodin, *Polynômes*, Exo7, troisième partie, théorème 6 (forme factorisée)](https://exo7.emath.fr/cours/ch_polynomes.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P(z)$ | polynôme de la variable complexe $z$ | équation caractéristique $20r^2 + 560r + 50\,000$ d'une pompe |
| $n$ | degré, plus grande puissance de $z$ | 2 pour un système masse-ressort, 4 pour deux masses couplées |
| $a$ | racine : $P(a) = 0$ | $-14 + 48i$, racine de l'exercice 6 |
| $Q(z)$ | quotient : $P(z) = (z - a)\,Q(z)$, de degré $n - 1$ | le second degré qui reste après une racine évidente |
| $\overline{z}$ | conjugué de $z$ | $-14 - 48i$, l'autre racine de la pompe |
| $\mathbb{U}_n$ | racines $n$-ièmes de l'unité, $z^n = 1$ | positions de $n$ trous régulièrement répartis sur un cercle |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Second degré (1ère)<br/>une racine, un facteur"] --> N["Polynômes (Tle)<br/>factoriser par z − a"]
    C["Nombres complexes (Tle)<br/>Δ < 0, conjugué"] --> N
    N --> U["Racines de l'unité<br/>polygones réguliers"]
    N --> V["Vibrations (BUT)<br/>racines −λ ± iω"]
    N --> B["BUT : équations<br/>différentielles"]
```

Le cours de première [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) écrivait $f(x) = a(x - x_1)(x - x_2)$ quand $\Delta > 0$. Le cours [Nombres complexes](nombres-complexes.md) a donné deux racines conjuguées quand $\Delta < 0$. Ce cours étend la règle à tous les degrés : une racine $a$ donne un facteur $z - a$.

Au BUT, le cours [Transmissions, engrenages et vibrations](transmissions-engrenages-vibrations.md) étudie les vibrations des machines. Une pièce sur un support élastique obéit à une équation différentielle. Chercher ses solutions sous la forme $e^{rt}$ mène à une équation polynomiale en $r$ : l'**équation caractéristique**. Ses racines complexes conjuguées donnent l'amortissement et la pulsation de la vibration (exercice 6).

# Exemple travaillé

**Résoudre une équation de degré 3 dont une racine est évidente.** On veut résoudre dans $\mathbb{C}$ l'équation $P(z) = 0$, avec :

$$P(z) = z^3 - 4z^2 + 9z - 10$$

**Étape 1, chercher une racine évidente.** Les coefficients sont entiers : on essaie les petits entiers qui divisent le terme constant $-10$. $P(1) = 1 - 4 + 9 - 10 = -4$, ce n'est pas 0. On essaie 2 :

$$P(2) = 8 - 16 + 18 - 10 = 0$$

Donc $2$ est racine, et $P(z) = (z - 2)\,Q(z)$ avec $Q$ de degré 2.

**Étape 2, trouver $Q$ par identification.** Le coefficient dominant de $Q$ est celui de $P$, soit 1. On pose $Q(z) = z^2 + bz + c$ et on développe :

$$(z - 2)(z^2 + bz + c) = z^3 + (b - 2)z^2 + (c - 2b)z - 2c$$

On égale les coefficients à ceux de $P$. En $z^2$ : $b - 2 = -4$, donc $b = -2$. En $1$ : $-2c = -10$, donc $c = 5$. Contrôle en $z$ :

$$c - 2b = 5 + 4 = 9$$

Ainsi $P(z) = (z - 2)(z^2 - 2z + 5)$.

**Étape 3, résoudre le second degré.** Pour $z^2 - 2z + 5$, le discriminant est négatif :

$$\Delta = (-2)^2 - 4 \times 1 \times 5 = 4 - 20 = -16$$

Donc $\sqrt{-\Delta} = 4$, et les deux racines sont conjuguées :

$$z = \frac{2 \pm 4i}{2} = 1 \pm 2i$$

**Étape 4, conclure.** Un produit est nul si et seulement si l'un des facteurs est nul. Les solutions sont $2$, $1 + 2i$ et $1 - 2i$. Le degré vaut 3 : il n'y en a pas d'autre.

**Étape 5, vérifier.** Avec les formules de Viète, la somme et le produit des racines :

$$2 + (1 + 2i) + (1 - 2i) = 4 \qquad 2 \times (1 + 2i)(1 - 2i) = 2 \times 5 = 10$$

Les coefficients donnent bien les mêmes nombres : $-b / a = 4$ et $-d / a = 10$.

![1. Sur les réels, la courbe de P(x) = x³ − 4x² + 9x − 10 coupe l'axe des abscisses seulement en 2 ; P(0) = −10 ; la parabole Q(x) = x² − 2x + 5, de minimum Q(1) = 4, reste au-dessus de l'axe. 2. Dans le plan complexe, les trois racines 2, 1 + 2i et 1 − 2i](img/polyc-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $P(x)$ part de $P(0) = -10$ et coupe l'axe en $x = 2$ seulement : une seule racine réelle.
- **Parabole violette.** $Q(x) = (x - 1)^2 + 4 \ge 4$ ne touche jamais l'axe ; son sommet est $(1 \,;\, 4)$, car $Q(1) = 1 - 2 + 5 = 4$.
- **Panneau 2.** Les racines $1 \pm 2i$ ont pour partie réelle 1, l'abscisse du sommet de $Q$, et pour partie imaginaire $\pm 2 = \pm\sqrt{4}$.
- **Interprétation.** Les deux racines non réelles sont symétriques par rapport à l'axe réel, car $P$ est à coefficients réels.

**Étape 6, interpréter.** La racine évidente a fait baisser le degré de 3 à 2. Le second degré qui reste a $\Delta < 0$ : il donne la paire de racines conjuguées. C'est la méthode à suivre pour toute équation de degré 3 à coefficients réels dont une racine est connue.

# Pièges classiques

> **Piège classique** : croire que le conjugué d'une racine est toujours racine.
>
> - **Copie fautive.** « $z^2 - 3iz - 2$ s'annule en $i$, donc aussi en $-i$. »
> - **Diagnostic.** En $-i$, on trouve $-1 - 3 - 2 = -6$, pas 0. Le coefficient $-3i$ n'est pas réel.
> - **Correction.** On vérifie d'abord que tous les coefficients sont réels. Ici, les racines sont $i$ et $2i$.

> **Piège n°2** : oublier le coefficient dominant dans le quotient.
>
> - **Copie fautive.** « $2z^3 - 16 = (z - 2)(z^2 + 2z + 4)$. »
> - **Diagnostic.** En $z = 0$, le premier membre vaut $-16$ et le second $-8$. Il manque le facteur 2.
> - **Correction.** Le quotient garde le coefficient dominant de $P$ : $2z^3 - 16 = (z - 2)(2z^2 + 4z + 8)$.

> **Piège n°3** : croire qu'un polynôme de degré $n$ a toujours $n$ racines différentes.
>
> - **Copie fautive.** « $z^3 - 3z + 2$ est de degré 3, donc il a trois racines différentes. »
> - **Diagnostic.** Ce polynôme vaut $(z - 1)^2(z + 2)$ : la racine 1 compte deux fois.
> - **Correction.** Le théorème dit « au plus » $n$ racines. Ici, il y en a deux : 1 et $-2$.

> **Piège n°4** : perdre des solutions en prenant une racine.
>
> - **Copie fautive.** « $z^4 = 16$, donc $z = 2$. »
> - **Diagnostic.** Une seule solution pour un degré 4 : il en manque peut-être.
> - **Correction.** On factorise $z^4 - 16$. Dans $\mathbb{C}$, il y a quatre solutions : $2$, $-2$, $2i$ et $-2i$.

> **Piège n°5** : diviser par un facteur qui peut être nul.
>
> - **Copie fautive.** « $z(z - 3) = 2z$ ; je divise par $z$, donc $z - 3 = 2$ et $z = 5$. »
> - **Diagnostic.** On ne divise pas par zéro : le cas $z = 0$ a disparu, et c'est une solution.
> - **Correction.** On met tout dans un membre et on factorise : $z(z - 5) = 0$, donc $z = 0$ ou $z = 5$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une racine donnée, deux racines déduites

**Difficulté : 1/5**

On pose $P(z) = z^3 + z^2 + z + 1$.

1. Vérifier que $i$ est racine de $P$.
2. Justifier sans calcul que $-i$ est aussi racine de $P$.
3. Vérifier que $-1$ est racine de $P$, puis que $P(z) = (z + 1)(z^2 + 1)$.

**Solution**

1. **Racine $i$.** $i^2 = -1$ et $i^3 = -i$, donc $P(i) = -i - 1 + i + 1 = 0$.
2. **Racine $-i$.** Les coefficients de $P$ sont réels : le conjugué $-i$ d'une racine est aussi racine.
3. **Racine $-1$ et factorisation.** $P(-1) = -1 + 1 - 1 + 1 = 0$. On développe :

   $$(z + 1)(z^2 + 1) = z^3 + z + z^2 + 1 = P(z)$$

   Les racines de $P$ sont $-1$, $i$ et $-i$ : trois racines pour un polynôme de degré 3.

::: demonstration

**Données.** $P(z) = z^3 + z^2 + z + 1$, à coefficients réels.

**On cherche.** Les racines $i$, $-i$ et $-1$, puis la factorisation.

**Raisonnement.** Démonstration directe : calcul de $P(i)$ et de $P(-1)$, propriété des racines conjuguées, puis développement.

**Étape 1, les trois racines.**

:::: calcul P calculé en i, en −i et en −1
- [3] On calcule les puissances de $i$ : $i^2 = -1$ et $i^3 = i^2 \times i = -i$. Donc :

  $$P(i) = -i + (-1) + i + 1 = 0$$

- [4] Les coefficients sont réels, donc le conjugué de $P(i)$ est $P(-i)$. Le conjugué de 0 est 0 :

  $$P(-i) = \overline{P(i)} = 0$$

- [1] On remplace $z$ par $-1$ :

  $$P(-1) = -1 + 1 - 1 + 1 = 0$$

::::

**Étape 2, la factorisation.**

:::: calcul Développer le produit proposé
- [3] On multiplie $z^2 + 1$ par $z$, puis par 1 :

  $$(z + 1)(z^2 + 1) = z^3 + z + z^2 + 1$$

- [4] On range par degrés décroissants et on reconnaît $P(z)$.
- [1] La factorisation :

  $$P(z) = (z + 1)(z^2 + 1)$$

::::

**Conclusion.** $i$, $-i$ et $-1$ sont racines de $P$, et $P(z) = (z + 1)(z^2 + 1)$. Le degré est 3 : il n'y a pas d'autre racine.

:::

```python run
COEFFICIENTS = [1, 1, 1, 1]   # z³ + z² + z + 1


def evaluate(coefficients, z):
    value = 0
    for c in coefficients:
        value = value * z + c   # Horner scheme
    return value

for name, z in (("i", 1j), ("−i", -1j), ("−1", -1)):
    print(f"P({name}) = {abs(evaluate(COEFFICIENTS, z)):g}")
```

![Exercice 1 : dans le plan complexe, à la même échelle sur les deux axes, les trois racines de P(z) = z³ + z² + z + 1 = (z + 1)(z² + 1) : i et sa conjuguée −i, symétriques par rapport à l'axe réel, et la racine réelle −1 ; toutes sur le cercle de rayon 1](img/polyc-trois-racines.svg)

**Sur le graphe.**

- **Point bleu.** La racine donnée, $i$.
- **Point orange.** Sa conjuguée $-i$, symétrique par rapport à l'axe réel (tirets violets).
- **Point vert.** La racine réelle $-1$, seule sur l'axe réel.
- **Interprétation.** Il y a trois racines, et les racines non réelles vont par paires : la troisième est forcément réelle.

## Exercice 2 — Les quatre solutions de z⁴ = 16

**Difficulté : 2/5**

1. Écrire $z^4 - 16$ sous la forme $(z - 2)\,R(z)$ à l'aide de l'identité $z^n - a^n$.
2. Montrer que $-2$ est racine de $R$, puis factoriser $R(z)$ par $z + 2$.
3. Résoudre dans $\mathbb{C}$ l'équation $z^4 = 16$. Combien a-t-elle de solutions ?

**Solution**

1. **Identité.** Avec $n = 4$ et $a = 2$ :

   $$z^4 - 2^4 = (z - 2)(z^3 + 2z^2 + 4z + 8)$$

   Donc $R(z) = z^3 + 2z^2 + 4z + 8$.

2. **Deuxième racine.** $R(-2) = -8 + 8 - 8 + 8 = 0$. On identifie $R(z) = (z + 2)(z^2 + bz + c)$ et on trouve $b = 0$, $c = 4$ :

   $$R(z) = (z + 2)(z^2 + 4)$$

3. **Solutions.** $z^2 + 4 = 0$ a $\Delta = -16$, donc $z = \pm 2i$. Les solutions sont $2$, $-2$, $2i$ et $-2i$ : quatre solutions, autant que le degré.

::: demonstration

**Données.** L'équation $z^4 = 16$, soit $z^4 - 16 = 0$, avec $16 = 2^4$.

**On cherche.** Toutes ses solutions dans $\mathbb{C}$.

**Raisonnement.** Démonstration directe : l'identité $z^n - a^n$ donne un premier facteur, une racine évidente en donne un second, puis on résout le second degré qui reste.

**Étape 1, factoriser.**

:::: calcul Factorisation de z⁴ − 16
- [3] L'identité $z^n - a^n = (z - a)(z^{n-1} + \dots + a^{n-1})$, avec $n = 4$ et $a = 2$, donne :

  $$z^4 - 16 = (z - 2)(z^3 + 2z^2 + 4z + 8)$$

- [4] Les termes du second facteur sont $z^3$, $2z^2$, $2^2 z = 4z$ et $2^3 = 8$.
- [3] On calcule $R(z) = z^3 + 2z^2 + 4z + 8$ en $-2$ :

  $$R(-2) = -8 + 8 - 8 + 8 = 0$$

- [3] Donc $R(z) = (z + 2)(z^2 + bz + c)$, et on développe :

  $$(z + 2)(z^2 + bz + c) = z^3 + (b + 2)z^2 + (c + 2b)z + 2c$$

- [4] En $z^2$ : $b + 2 = 2$, donc $b = 0$. En $1$ : $2c = 8$, donc $c = 4$. Contrôle en $z$ : $c + 2b = 4$.
- [1] Factorisation :

  $$z^4 - 16 = (z - 2)(z + 2)(z^2 + 4)$$

::::

**Étape 2, le second degré.** Pour $z^2 + 4$, on a $\Delta = 0 - 4 \times 1 \times 4 = -16 < 0$ et $\sqrt{-\Delta} = 4$ :

$$z = \frac{0 \pm 4i}{2} = \pm 2i$$

**Étape 3, toutes les solutions.** Un produit est nul si et seulement si l'un des facteurs est nul : $z = 2$, $z = -2$ ou $z = \pm 2i$. Le polynôme est de degré 4, donc il n'a pas d'autre racine.

**Conclusion.** L'équation $z^4 = 16$ a exactement quatre solutions dans $\mathbb{C}$ : $2$, $-2$, $2i$ et $-2i$.

:::

```python run
solutions = {"2": 2, "−2": -2, "2i": 2j, "−2i": -2j}
for name, z in solutions.items():
    print(f"z = {name} : z⁴ = {complex(z**4).real:.0f}")
print("nombre de solutions :", len(solutions))
```

![1. La courbe de x⁴ − 16 sur les réels, de minimum −16 en 0, coupe l'axe des abscisses en −2 et 2 seulement. 2. Dans le plan complexe, les quatre solutions 2, 2i, −2 et −2i de z⁴ = 16, sommets d'un carré inscrit dans le cercle de rayon 2](img/polyc-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Sur les réels, la courbe ne coupe l'axe qu'en $\pm 2$ : on ne voit que deux solutions.
- **Panneau 2.** Les quatre solutions ont pour module 2 : $|2i| = |-2i| = 2$. Elles sont sur le cercle de rayon 2, tous les 90°.
- **Lien avec $\mathbb{U}_4$.** Ce sont les racines quatrièmes de l'unité multipliées par 2 :

  $$2 \times \{1 \,;\, i \,;\, -1 \,;\, -i\} = \{2 \,;\, 2i \,;\, -2 \,;\, -2i\}$$

- **Interprétation.** Le carré du dessin $\mathbb{U}_4$ est agrandi deux fois : $z^4 = 16$ a autant de solutions que son degré.

## Exercice 3 — Une racine complexe connue

**Difficulté : 3/5**

Soit $P(z) = z^3 - 3z^2 + z + 5$.

1. Vérifier que $2 + i$ est racine de $P$.
2. Justifier sans calcul que $2 - i$ est aussi racine de $P$.
3. Développer $(z - (2 + i))(z - (2 - i))$.
4. En déduire la factorisation de $P(z)$ et toutes ses racines.

**Solution**

1. **Vérification.** $(2 + i)^2 = 4 + 4i - 1 = 3 + 4i$, puis $(2 + i)^3 = (3 + 4i)(2 + i) = 2 + 11i$. Donc :

   $$P(2 + i) = (2 + 11i) - 3(3 + 4i) + (2 + i) + 5 = 0$$

2. **Conjuguée.** Les coefficients de $P$ sont réels, donc le conjugué $2 - i$ d'une racine est racine.

3. **Produit.** C'est le second degré dont $2 \pm i$ sont les racines :

   $$(z - (2 + i))(z - (2 - i)) = z^2 - 4z + 5$$

4. **Factorisation.** On identifie $P(z) = (z^2 - 4z + 5)(z + d)$ : le terme constant donne $5d = 5$, donc $d = 1$. Ainsi $P(z) = (z + 1)(z^2 - 4z + 5)$ ; les racines sont $-1$, $2 + i$ et $2 - i$.

::: demonstration

**Données.** $P(z) = z^3 - 3z^2 + z + 5$, à coefficients réels, et le complexe $2 + i$.

**On cherche.** La factorisation de $P(z)$ et toutes ses racines.

**Raisonnement.** Démonstration directe : on vérifie la racine, la conjugaison en donne une deuxième, puis l'identification donne la troisième.

**Étape 1, vérifier que $2 + i$ est racine.**

:::: calcul Calcul de P(2 + i)
- [3] On développe le carré avec $i^2 = -1$ :

  $$(2 + i)^2 = 4 + 4i + i^2 = 3 + 4i$$

- [4] On multiplie par $2 + i$ pour obtenir le cube :

  $$(2 + i)^3 = (3 + 4i)(2 + i) = 6 + 3i + 8i + 4i^2 = 2 + 11i$$

- [3] On remplace dans $P$ :

  $$P(2 + i) = (2 + 11i) - (9 + 12i) + (2 + i) + 5$$

- [4] On regroupe les parties réelles, $2 - 9 + 2 + 5 = 0$, et les parties imaginaires, $11 - 12 + 1 = 0$.
- [1] Résultat :

  $$P(2 + i) = 0$$

::::

**Étape 2, la racine conjuguée.** Les coefficients 1, $-3$, 1 et 5 sont réels. D'après la propriété des racines conjuguées, $P(2 - i) = \overline{P(2 + i)} = 0$.

**Étape 3, le facteur du second degré.**

:::: calcul Produit des deux facteurs conjugués
- [3] On regroupe $z - 2$ dans chaque facteur : le produit est de la forme $(u - i)(u + i)$, avec $u = z - 2$.
- [4] L'identité $(u - i)(u + i) = u^2 - i^2 = u^2 + 1$ donne :

  $$(z - 2)^2 + 1 = z^2 - 4z + 4 + 1$$

- [1] Facteur du second degré :

  $$(z - (2 + i))(z - (2 - i)) = z^2 - 4z + 5$$

::::

**Étape 4, le dernier facteur.** $P$ s'annule en $2 + i$ ; on le factorise par $z - (2 + i)$. Le quotient s'annule en $2 - i$, car $P(2 - i) = 0$ et $(2 - i) - (2 + i) = -2i \neq 0$ ; on le factorise donc par $z - (2 - i)$. Le second quotient est de degré 1 et de coefficient dominant 1. On l'écrit $z + d$ et on développe :

$$(z^2 - 4z + 5)(z + d) = z^3 + (d - 4)z^2 + (5 - 4d)z + 5d$$

En $z^2$ : $d - 4 = -3$, donc $d = 1$. Contrôles : $5 - 4d = 1$ et $5d = 5$.

**Conclusion.** $P(z) = (z + 1)(z^2 - 4z + 5)$ ; les racines de $P$ sont $-1$, $2 + i$ et $2 - i$.

:::

```python run
def evaluate(coefficients, z):
    total = 0
    for c in coefficients:
        total = total * z + c
    return total


p = [1, -3, 1, 5]
roots = {"−1": -1, "2 + i": 2 + 1j, "2 − i": 2 - 1j}
for name, z in roots.items():
    print(f"racine {name} : P = {abs(evaluate(p, z)):.0f}")
pair_sum = (2 + 1j) + (2 - 1j)
pair_product = (2 + 1j) * (2 - 1j)
print(f"facteur : z² − {pair_sum.real:.0f}z + {pair_product.real:.0f}")
print(f"somme des racines : {sum(roots.values()).real:.0f} ; −b/a = 3")
```

![1. La courbe de P(x) = x³ − 3x² + x + 5 sur les réels coupe l'axe des abscisses seulement en −1 ; P(0) = 5. 2. Dans le plan complexe, la racine donnée 2 + i, sa conjuguée 2 − i et la racine réelle −1](img/polyc-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La courbe passe par $(0 \,;\, 5)$ et coupe l'axe en $-1$ seulement : $P(-1) = -1 - 3 - 1 + 5 = 0$.
- **Panneau 2.** La racine donnée $2 + i$ et sa conjuguée $2 - i$ sont symétriques par rapport à l'axe réel.
- **Contrôle.** La somme des racines vaut $-1 + 4 = 3$. C'est bien $-b / a$, avec $b = -3$ et $a = 1$ (formule de Viète).
- **Interprétation.** Connaître une racine non réelle d'un polynôme réel de degré 3, c'est en connaître deux : il ne reste qu'un facteur du premier degré à trouver.

## Exercice 4 — Trois trous à 120°

**Difficulté : 3/5**

Un flasque est une plaque ronde qui ferme ou soutient une machine. Celui-ci porte trois trous. Leurs centres, repérés en centimètres dans le plan complexe, sont les solutions de l'équation $z^3 = 8$.

1. Factoriser $z^3 - 8$ par $z - 2$ à l'aide de l'identité $z^n - a^n$.
2. Résoudre $z^3 = 8$ dans $\mathbb{C}$.
3. Montrer que les trois trous sont sur un cercle de rayon 2 cm et calculer la distance entre deux trous voisins.

**Solution**

1. **Factorisation.** Avec $n = 3$ et $a = 2$ : $z^3 - 8 = (z - 2)(z^2 + 2z + 4)$.
2. **Solutions.** $z^2 + 2z + 4 = 0$ a pour discriminant $\Delta = 4 - 16 = -12$. Ses racines sont :

   $$z = \frac{-2 \pm i\sqrt{12}}{2} = -1 \pm i\sqrt{3}$$

   Les solutions sont $2$, $-1 + i\sqrt{3}$ et $-1 - i\sqrt{3}$.
3. **Cercle et distance.** $\lvert -1 \pm i\sqrt{3} \rvert = \sqrt{1 + 3} = 2$ : les trois trous sont à 2 cm du centre. La distance entre $2$ et $-1 + i\sqrt{3}$ vaut $\lvert -3 + i\sqrt{3} \rvert = \sqrt{12} = 2\sqrt{3} \approx 3{,}46$ cm. Les deux autres distances sont égales à celle-ci.

::: demonstration

**Données.** L'équation $z^3 = 8$ ; l'identité $z^n - a^n = (z - a)(z^{n-1} + a\,z^{n-2} + \dots + a^{n-1})$.

**On cherche.** Les trois solutions, leur module et la distance entre deux d'entre elles.

**Raisonnement.** Démonstration directe : factorisation par $z - 2$, puis second degré à discriminant négatif.

**Étape 1, la factorisation.** Avec $n = 3$ et $a = 2$, le second facteur est $z^2 + 2z + 2^2$ :

$$z^3 - 8 = (z - 2)(z^2 + 2z + 4)$$

**Étape 2, le second degré.** Un produit est nul si et seulement si l'un des facteurs est nul. Pour le second facteur, $\Delta = 2^2 - 4 \times 1 \times 4 = -12 < 0$, donc deux racines complexes conjuguées :

$$z = \frac{-2 \pm i\sqrt{12}}{2}$$

Or $\sqrt{12} = 2\sqrt{3}$, donc $z = -1 \pm i\sqrt{3}$.

**Étape 3, les modules.** $\lvert 2 \rvert = 2$, et $\lvert -1 + i\sqrt{3} \rvert = \sqrt{(-1)^2 + 3} = 2$ ; de même pour la conjuguée. Les trois points sont sur le cercle de centre $O$ et de rayon 2.

**Étape 4, la distance.** La distance entre deux points est le module de la différence de leurs affixes :

$$\lvert (-1 + i\sqrt{3}) - 2 \rvert = \lvert -3 + i\sqrt{3} \rvert = \sqrt{9 + 3} = 2\sqrt{3} \approx 3{,}46$$

Le point $-1 - i\sqrt{3}$ est le symétrique de $-1 + i\sqrt{3}$ par rapport à l'axe réel : il est à la même distance de 2. Ces deux points ont la même partie réelle : ils sont distants de $2\sqrt{3}$, le double de $\sqrt{3}$.

Les trois distances sont égales : le triangle est équilatéral.

**Conclusion.** Les solutions de $z^3 = 8$ sont $2$ et $-1 \pm i\sqrt{3}$ ; les trous sont sur un cercle de rayon 2 cm, à $2\sqrt{3} \approx 3{,}46$ cm les uns des autres.

:::

```python run
from math import sqrt

TARGET = 8
roots = [complex(2, 0), complex(-1, sqrt(3)), complex(-1, -sqrt(3))]


def fr(value):
    return f"{value:.2f}".replace(".", ",").replace("-", "−")


def show(z):
    sign = "−" if z.imag < 0 else "+"
    return f"{fr(z.real)} {sign} {fr(abs(z.imag))}i"

for z in roots:
    print(f"z = {show(z)} : z³ = {fr((z ** 3).real)} ; |z| = {fr(abs(z))}")
print(f"distance entre deux trous : {fr(abs(roots[1] - roots[0]))} cm")
```

![Exercice 4 : trois trous de perçage, solutions de z³ = 8, à l'échelle (cm) : 2, −1 + i√3 ≈ −1 + 1,73i et −1 − i√3, sur le cercle de rayon 2, espacés de 120° ; ils forment un triangle équilatéral de côté 2√3 ≈ 3,46 cm](img/polyc-trois-trous.svg)

**Sur le graphe.**

- **Cercle.** Les trois solutions sont sur le cercle de rayon 2 : leur module vaut $\sqrt[3]{8} = 2$.
- **Angles.** Elles sont espacées de 120°, le tiers d'un tour.
- **Triangle.** Elles forment un triangle équilatéral de côté $2\sqrt{3} \approx 3{,}46$ cm.
- **Interprétation.** Ce sont les racines cubiques de l'unité, $1$, $e^{2i\pi/3}$ et $e^{-2i\pi/3}$, multipliées par 2.

## Exercice 5 — Stabilité d'un axe asservi

**Difficulté : 4/5**

Sur une machine-outil, un axe **asservi** est déplacé par un moteur qui corrige sans cesse sa position. S'il est mal réglé, il vibre. Au BUT, on associe à ce réglage un polynôme, dit **caractéristique**. Ici, c'est :

$$P(z) = z^4 + 4z^3 + 9z^2 + 16z + 20$$

On admet que chaque racine $-\lambda + i\omega$ correspond à un mouvement en $e^{-\lambda t}\cos(\omega t)$, où $t$ est le temps en secondes. L'axe est **stable** si toutes les racines ont une partie réelle strictement négative : alors toutes les oscillations s'éteignent.

1. Vérifier que $2i$ est racine de $P$. En déduire une deuxième racine.
2. En déduire que $P(z) = (z^2 + 4)(z^2 + 4z + 5)$, puis toutes les racines de $P$.
3. L'axe est-il stable ? Décrire le mouvement qui ne s'éteint pas.

**Solution**

1. **Racine $2i$.** $(2i)^2 = -4$, $(2i)^3 = -8i$, $(2i)^4 = 16$. Donc $P(2i) = 16 - 32i - 36 + 32i + 20 = 0$. Les coefficients sont réels : $-2i$ est aussi racine.
2. **Factorisation.** $(z - 2i)(z + 2i) = z^2 + 4$. En identifiant $P(z) = (z^2 + 4)(z^2 + bz + c)$, on trouve $b = 4$ et $c = 5$. Le second facteur a $\Delta = 16 - 20 = -4$, d'où $z = -2 \pm i$. Les racines sont $2i$, $-2i$, $-2 + i$ et $-2 - i$.
3. **Stabilité.** $-2 \pm i$ ont une partie réelle $-2 < 0$ : leur oscillation s'éteint. Mais $\pm 2i$ ont une partie réelle nulle : le mouvement en $\cos(2t)$ ne s'éteint pas. L'axe n'est **pas stable** ; il oscille sans fin, avec une période $2\pi / 2 = \pi \approx 3{,}14$ s.

::: demonstration

**Données.** $P(z) = z^4 + 4z^3 + 9z^2 + 16z + 20$, à coefficients réels ; critère : toutes les parties réelles strictement négatives.

**On cherche.** Les quatre racines, puis la stabilité.

**Raisonnement.** Démonstration directe : calcul de $P(2i)$, racine conjuguée, factorisation par identification, second degré à discriminant négatif.

**Étape 1, les racines $2i$ et $-2i$.**

:::: calcul P calculé en 2i
- [3] On calcule les puissances de $2i$ : son carré vaut $-4$, son cube $-8i$ et sa puissance quatrième 16.
- [4] On remplace dans $P$ :

  $$P(2i) = 16 - 32i - 36 + 32i + 20$$

- [3] Les parties réelles ont pour somme 0, les parties imaginaires aussi.
- [1] Le nombre $2i$ est racine, et son conjugué $-2i$ aussi, car les coefficients sont réels :

  $$P(2i) = P(-2i) = 0$$

::::

**Étape 2, la factorisation.**

:::: calcul Un facteur du second degré, puis l'autre
- [3] Les racines $2i$ et $-2i$ donnent le facteur :

  $$(z - 2i)(z + 2i) = z^2 + 4$$

- [3] On écrit $P(z) = (z^2 + 4)(z^2 + bz + c)$ et on développe :

  $$P(z) = z^4 + bz^3 + (c + 4)z^2 + 4bz + 4c$$

- [4] On identifie : $b = 4$, puis $c + 4 = 9$ donne $c = 5$. Contrôles : $4b = 16$ et $4c = 20$.
- [1] La factorisation :

  $$P(z) = (z^2 + 4)(z^2 + 4z + 5)$$

::::

**Étape 3, le second facteur.** $z^2 + 4z + 5$ a pour discriminant $\Delta = 16 - 20 = -4 < 0$ :

$$z = \frac{-4 \pm 2i}{2} = -2 \pm i$$

**Étape 4, la stabilité.** Les racines $-2 \pm i$ ont une partie réelle $-2 < 0$. Les racines $\pm 2i$ ont une partie réelle nulle : le critère n'est pas vérifié. Le mouvement associé, $\cos(2t)$, a une pulsation de 2 rad/s ; sa période vaut $2\pi / 2 = \pi$ s.

**Conclusion.** $P(z) = (z^2 + 4)(z^2 + 4z + 5)$, de racines $\pm 2i$ et $-2 \pm i$. L'axe n'est pas stable : une oscillation de période $\pi \approx 3{,}14$ s ne s'éteint pas.

:::

```python run
from math import pi

COEFFICIENTS = [1, 4, 9, 16, 20]   # z⁴ + 4z³ + 9z² + 16z + 20
ROOTS = [2j, -2j, complex(-2, 1), complex(-2, -1)]


def evaluate(coefficients, z):
    value = 0
    for c in coefficients:
        value = value * z + c   # Horner scheme
    return value

def show(z):
    imaginary = "i" if abs(z.imag) == 1 else f"{abs(z.imag):g}i"
    if z.real == 0:
        return ("−" if z.imag < 0 else "") + imaginary
    sign = "−" if z.imag < 0 else "+"
    return f"{z.real:g} {sign} {imaginary}".replace("-", "−")

for z in ROOTS:
    sign = "< 0" if z.real < 0 else "= 0"
    size = abs(evaluate(COEFFICIENTS, z))
    print(f"racine {show(z)} : |P| = {size:g} ; partie réelle {sign}")
stable = all(z.real < 0 for z in ROOTS)
period = 2 * pi / 2   # s, the undamped roots are ±2i
print("axe stable :", "oui" if stable else "non")
print(f"période du mouvement qui reste : {period:.2f} s".replace(".", ","))
```

![Exercice 5 : les quatre racines de P(z) = z⁴ + 4z³ + 9z² + 16z + 20 = (z² + 4)(z² + 4z + 5) dans le plan complexe, à la même échelle ; −2 + i et −2 − i dans le demi-plan Re < 0 (vert : la vibration s'éteint) ; 2i et −2i sur l'axe imaginaire, en bordure (la vibration ne s'éteint pas)](img/polyc-asservissement.svg)

**Sur le graphe.**

- **Zone verte.** Le demi-plan des parties réelles négatives : les racines qui s'y trouvent donnent des oscillations amorties.
- **Points verts.** $-2 \pm i$, bien à l'intérieur : leur oscillation s'éteint, divisée par $e^{2} \approx 7{,}4$ chaque seconde.
- **Points rouges.** $\pm 2i$, sur l'axe imaginaire, en bordure : leur oscillation garde la même amplitude.
- **Interprétation.** Il suffit d'une seule paire de racines hors de la zone verte pour que l'axe ne soit pas stable : il faut revoir le réglage.

## Exercice 6 — La pompe sur plots élastiques

**Difficulté : 4/5**

**Énoncé.** Une pompe de masse $m = 20$ kg est posée sur des plots en caoutchouc. Ils se comportent comme un ressort de raideur $k = 50\,000$ N/m et un amortisseur de coefficient $c = 560$ N·s/m. Après un choc, la pompe vibre verticalement.

Au BUT, on montre que les solutions de la forme $x(t) = e^{rt}$ conviennent quand $r$ est racine de l'**équation caractéristique** :

$$m r^2 + c r + k = 0$$

Si les racines sont $r = -\lambda \pm i\omega$, la pompe **vibre** à la pulsation $\omega$ (en rad/s), avec une amplitude qui décroît comme $e^{-\lambda t}$ : $\lambda$ est l'**amortissement**. On l'admet ici.

![1. La pompe de 20 kg sur ses plots : un ressort de raideur k = 50 000 N/m et un amortisseur c = 560 N·s/m, entre la pompe et le bâti. 2. Les racines de 20r² + cr + 50 000 = 0 pour c = 0, 560, 1 200 et 2 000 N·s/m : ±50i, −14 ± 48i, −30 ± 40i et −50 (double), toutes sur le cercle de rayon √(k/m) = 50](img/polyc-pompe.svg)

1. Résoudre dans $\mathbb{C}$ l'équation $20r^2 + 560r + 50\,000 = 0$.
2. Donner l'amortissement $\lambda$, la pulsation $\omega$ et la période $T = 2\pi / \omega$. Calculer le module des racines et le comparer à $\sqrt{k/m}$.
3. Pour quelles valeurs de $c$ la pompe revient-elle en place **sans osciller**, c'est-à-dire avec des racines réelles ? Des plots de $c = 1\,200$ N·s/m suffiraient-ils ?

**Solution**

1. **Racines.** On divise par 20 : $r^2 + 28r + 2\,500 = 0$. Puis :

   $$\Delta = 28^2 - 4 \times 2\,500 = 784 - 10\,000 = -9\,216 = -96^2$$

   Les racines sont donc :

   $$r = \frac{-28 \pm 96i}{2} = -14 \pm 48i$$

2. **Lecture.** L'amortissement vaut $\lambda = 14$ s⁻¹ et la pulsation $\omega = 48$ rad/s. La période est :

   $$T = \frac{2\pi}{48} \approx 0{,}131 \text{ s}$$

   Le module vaut $|r| = \sqrt{14^2 + 48^2} = \sqrt{2\,500} = 50$, et $\sqrt{k/m} = \sqrt{2\,500} = 50$ : c'est le même nombre.

3. **Sans oscillation.** Il faut $\Delta \ge 0$, soit $c^2 \ge 4mk = 4\,000\,000$, donc $c \ge 2\,000$ N·s/m. Avec $c = 1\,200$, les racines sont $-30 \pm 40i$ : la pompe oscille encore, plus lentement (40 rad/s), mais s'amortit plus vite.

::: demonstration

**Données.** $m = 20$ kg, $k = 50\,000$ N/m, $c = 560$ N·s/m ; l'équation caractéristique $m r^2 + c r + k = 0$.

**On cherche.** Les racines, $\lambda$, $\omega$, $T$ et $|r|$ ; puis les valeurs de $c$ qui donnent des racines réelles.

**Raisonnement.** Démonstration directe : on résout l'équation du second degré avec les symboles et on lit les parties réelle et imaginaire. On étudie ensuite le signe du discriminant, puis on remplace.

**Étape 1, les racines avec les symboles.**

:::: calcul Racines de m r² + c r + k = 0
- [3] Le discriminant de l'équation est :

  $$\Delta = c^2 - 4mk$$

- [4] S'il est négatif, les coefficients étant réels, les racines sont conjuguées :

  $$r = \frac{-c \pm i\sqrt{-\Delta}}{2m}$$

- [3] On identifie avec $r = -\lambda \pm i\omega$ :

  $$\lambda = \frac{c}{2m} \qquad \omega = \frac{\sqrt{-\Delta}}{2m}$$

- [1] La période est la durée d'un tour de $2\pi$ rad à la pulsation $\omega$ :

  $$T = \frac{2\pi}{\omega}$$

::::

**Étape 2, le module des racines.**

:::: calcul Le module avec m et k
- [3] Le produit de deux racines conjuguées est le carré de leur module.
- [4] Ce produit est le quotient du terme constant par le coefficient dominant :

  $$|r|^2 = \frac{k}{m}$$

- [1] Un module est positif :

  $$|r| = \sqrt{\frac{k}{m}}$$

::::

**Étape 3, la condition sans oscillation.**

:::: calcul Signe du discriminant en fonction de c
- [3] Les racines sont réelles quand le discriminant est positif ou nul :

  $$c^2 \ge 4mk$$

- [4] $c$ est positif et la fonction racine carrée est croissante sur $[0 \,;\, +\infty[$.
- [1] La condition sur le coefficient $c$ de l'amortisseur :

  $$c \ge 2\sqrt{mk}$$

::::

**Étape 4, les racines en nombres.** Le produit $4mk$ vaut $4 \times 20 \times 50\,000 = 4\,000\,000$. Le discriminant :

$$560^2 - 4\,000\,000 = -3\,686\,400$$

Sa valeur opposée est le carré de 1 920. Les racines ont pour partie réelle $-560 / 40 = -14$ et pour partie imaginaire $\pm 1\,920 / 40 = \pm 48$. La période :

$$\frac{2\pi}{48} \approx 0{,}131 \text{ s}$$

Le module :

$$\sqrt{\frac{50\,000}{20}} = \sqrt{2\,500} = 50$$

Contrôle : $\sqrt{14^2 + 48^2} = \sqrt{2\,500} = 50$.

**Étape 5, la condition en nombres.** La limite vaut :

$$2\sqrt{20 \times 50\,000} = 2\,000 \text{ N·s/m}$$

Avec 1 200 N·s/m, le discriminant $1\,200^2 - 4\,000\,000 = -2\,560\,000$ est négatif, et 2 560 000 est le carré de 1 600. Les racines sont $-30 \pm 40i$ : la pompe oscille encore.

**Conclusion.** Les racines sont $-14 \pm 48i$ : amortissement 14 s⁻¹, pulsation 48 rad/s, période $T \approx 0{,}131$ s, module $50 = \sqrt{k/m}$. La pompe revient sans osciller seulement si $c \ge 2\,000$ N·s/m ; avec $c = 1\,200$ N·s/m, elle oscille encore.

:::

```python run
import cmath
import math

m, k = 20, 50_000
for c in (560, 1200, 2000):
    delta = c**2 - 4 * m * k
    r1 = (-c + cmath.sqrt(delta)) / (2 * m)
    root = f"{r1.real:.0f} ± {abs(r1.imag):.0f}i"
    line = f"c = {c} : Δ = {delta:,} ; r = {root} ; |r| = {abs(r1):.0f}"
    print(line.replace(",", " ").replace("-", "−"))
period = 2 * math.pi / 48
factor = math.exp(-14 * period)
print(f"T = {period:.3f} s".replace(".", ","))
print(f"amplitude multipliée par {factor:.3f}".replace(".", ","))
```

Le programme retrouve $-14 \pm 48i$, $-30 \pm 40i$ et la racine double $-50$, toutes de module 50. Il donne $T \approx 0{,}131$ s et un facteur $e^{-14T} \approx 0{,}160$ par période.

![1. Dans le plan complexe, à la même échelle sur les deux axes, les racines −14 + 48i et −14 − 48i sur le cercle de rayon √(k/m) = 50 : amortissement 14 sur l'axe réel, pulsation 48 sur l'axe imaginaire. 2. La vibration x(t) = 2e⁻¹⁴ᵗ cos(48t) en mm, entre les enveloppes ±2e⁻¹⁴ᵗ : x(0) = 2, période T ≈ 0,131 s et x(T) ≈ 0,32 mm](img/polyc-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les racines sont à la distance 50 de l'origine. La partie réelle $-14$ mesure l'amortissement, la partie imaginaire $\pm 48$ la pulsation.
- **Panneau 2.** On trace la vibration $x(t) = 2e^{-14t}\cos(48t)$, une solution possible après un choc qui écarte la pompe de 2 mm.
- **Période.** Deux sommets successifs de la courbe sont séparés par une période, $T \approx 0{,}131$ s. Au bout de ce temps, la courbe touche de nouveau l'enveloppe.
- **Amplitude.** À chaque période, elle est multipliée par $e^{-14T} \approx 0{,}160$, d'où $x(T) \approx 2 \times 0{,}160 = 0{,}32$ mm.
- **Interprétation.** Plus la racine est loin à gauche, plus la vibration s'éteint vite. Elle ne cesse d'osciller que si les racines arrivent sur l'axe réel, pour $c \ge 2\,000$ N·s/m.

**Décision : avec les plots actuels, la pompe oscille, mais son amplitude est divisée par environ 6 à chaque période. Pour qu'elle revienne sans osciller, il faudrait $c \ge 2\,000$ N·s/m ; des plots de 1 200 N·s/m ne suffisent pas.**

## Exercice 7 — Plier un bac à copeaux de 8 litres (exercice pivot : fabrication)

**Difficulté : 5/5**

**Énoncé.** Un chaudronnier fabrique un bac à copeaux dans une tôle de 60 × 40 cm. Il découpe un carré de côté $x$ (en cm) à chaque coin, puis plie les quatre bords pour former un bac sans couvercle, de hauteur $x$.

Le bac doit contenir **exactement 8 litres** ($8\,000$ cm³), et l'atelier demande une hauteur d'au moins 8 cm pour que les copeaux ne débordent pas.

![Exercice 7, le patron du bac à copeaux (à l'échelle) : tôle de 60 × 40 cm ; on découpe un carré de côté x à chaque coin (orange), puis on plie les quatre bords (tirets) ; le fond mesure (60 − 2x) × (40 − 2x) et la hauteur x ; dessiné pour x = 10 cm](img/polyc-bac.svg)

**Rappel.** Le [second degré](../fil-1-linearite/polynomes-second-degre.md) : si $\Delta = b^2 - 4ac > 0$, l'équation $az^2 + bz + c = 0$ a deux solutions réelles, $(-b - \sqrt{\Delta}) / (2a)$ et $(-b + \sqrt{\Delta}) / (2a)$.

**Rappel.** La [dérivation](../fil-1-linearite/derivation-vitesse.md) : si $V'$ s'annule en changeant de signe, de + à −, la fonction $V$ y atteint un maximum.

1. Montrer que le volume vaut $V(x) = x(60 - 2x)(40 - 2x)$, pour $0 < x < 20$, et que $V(x) = 8\,000$ équivaut à $x^3 - 50x^2 + 600x - 2\,000 = 0$.
2. Vérifier que 10 est racine, puis factoriser par $x - 10$ et trouver toutes les solutions. Lesquelles conviennent ?
3. Quel volume maximal peut-on obtenir avec cette tôle, et pour quel $x$ ?
4. Quelle découpe choisir ?

**Solution**

1. **Volume.** Le fond mesure $(60 - 2x) \times (40 - 2x)$ et la hauteur $x$. On développe : $V(x) = 4x^3 - 200x^2 + 2\,400x$. L'équation $V(x) = 8\,000$, divisée par 4, donne $x^3 - 50x^2 + 600x - 2\,000 = 0$.
2. **Solutions.** $10^3 - 50 \times 100 + 6\,000 - 2\,000 = 0$. Par identification, le polynôme vaut $(x - 10)(x^2 - 40x + 200)$. Le second facteur a $\Delta = 800$, d'où $x = 20 \pm 10\sqrt{2}$. Seules $x = 10$ et $x = 20 - 10\sqrt{2} \approx 5{,}86$ sont entre 0 et 20 cm.
3. **Maximum.** $V'(x) = 12x^2 - 400x + 2\,400$ s'annule, de + à −, en $x = (100 - \sqrt{2\,800}) / 6 \approx 7{,}85$ cm : le volume maximal vaut environ 8 450 cm³.
4. **Choix.** La solution $x \approx 5{,}86$ cm donne un bac trop bas. On retient $x = 10$ cm : un bac de 40 × 20 × 10 cm.

::: demonstration

**Données.** La tôle a pour longueur $L = 60$ cm et pour largeur $\ell = 40$ cm. Les carrés ont pour côté $x$, avec $0 < x < 20$. Le volume voulu est $8\,000$ cm³ et la hauteur vaut au moins 8 cm.

**On cherche.** L'équation du problème, ses solutions, le volume maximal, puis la découpe à choisir.

**Raisonnement.** Démonstration directe : mise en équation avec les symboles, factorisation par une racine évidente, second degré, puis étude du signe de la dérivée.

**Étape 1, le volume et sa dérivée.** Après découpe et pliage, le fond mesure $L - 2x$ par $\ell - 2x$ et la hauteur vaut $x$.

:::: calcul Le volume en fonction de x
- [3] Le volume est le produit des trois dimensions :

  $$V(x) = x(L - 2x)(\ell - 2x)$$

- [4] On développe les deux parenthèses, puis on multiplie par $x$ :

  $$V(x) = 4x^3 - 2(L + \ell)x^2 + L\ell\,x$$

- [1] On dérive terme à terme :

  $$V'(x) = 12x^2 - 4(L + \ell)x + L\ell$$

::::

**Étape 2, la forme de la factorisation.** Si $x_0$ est une solution de l'équation $x^3 + px^2 + qx + s = 0$, le premier membre se factorise par $x - x_0$.

:::: calcul Identifier les coefficients du quotient
- [3] On développe la forme cherchée :

  $$(x - x_0)(x^2 + bx + c) = x^3 + (b - x_0)x^2 + (c - b\,x_0)x - c\,x_0$$

- [4] On égale les coefficients de $x^2$ : $b - x_0 = p$. On égale les coefficients de $x$ : $c - b\,x_0 = q$.
- [1] Les coefficients du second facteur :

  $$b = p + x_0 \qquad c = q + b\,x_0$$

::::

**Étape 3, l'équation en nombres.** On remplace $L$, $\ell$ et le volume voulu, puis on divise par 4 :

$$x^3 - 50x^2 + 600x - 2\,000 = 0$$

Pour $x = 10$, le premier membre vaut $1\,000 - 5\,000 + 6\,000 - 2\,000$, soit 0 : 10 est solution.

**Étape 4, les autres solutions.** Le second facteur a pour coefficients $-50 + 10 = -40$ et $600 - 400 = 200$, soit $x^2 - 40x + 200$. Son discriminant vaut $1\,600 - 800 = 800$, et ses racines sont :

$$\frac{40 \pm \sqrt{800}}{2}$$

On trouve $20 + 10\sqrt{2} \approx 34{,}14$, écartée car supérieure à 20, et $20 - 10\sqrt{2} \approx 5{,}86$.

**Étape 5, le maximum.** La dérivée est $12x^2 - 400x + 2\,400$, soit $4(3x^2 - 100x + 600)$. Le trinôme entre parenthèses a pour discriminant $10\,000 - 7\,200 = 2\,800$. Sa plus petite racine :

$$\frac{100 - \sqrt{2\,800}}{6} \approx 7{,}85$$

L'autre racine, environ 25,5, est hors de l'intervalle. Entre 0 et 20, la dérivée est positive avant 7,85 et négative après : le volume y atteint son maximum, environ 8 450 cm³.

**Étape 6, le choix.** La hauteur doit être d'au moins 8 cm : $5{,}86 < 8$ est écartée, $10 \geq 8$ convient.

**Conclusion.** Le bac contient 8 litres pour $x = 10$ cm ou $x = 20 - 10\sqrt{2} \approx 5{,}86$ cm ; le volume maximal est d'environ 8 450 cm³, pour $x \approx 7{,}85$ cm. Avec la hauteur minimale de 8 cm, on découpe des carrés de 10 cm.

:::

```python run
from math import sqrt

LENGTH, WIDTH = 60, 40     # cm, sheet
TARGET = 8000              # cm³, 8 litres
MIN_HEIGHT = 8             # cm


def volume(x):
    return x * (LENGTH - 2 * x) * (WIDTH - 2 * x)


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")

delta = 40 ** 2 - 4 * 200
candidates = [10, (40 - sqrt(delta)) / 2, (40 + sqrt(delta)) / 2]
valid = [x for x in candidates if 0 < x < WIDTH / 2]
for x in valid:
    answer = "oui" if x >= MIN_HEIGHT else "non"
    print(f"x = {fr(x)} cm : V = {fr(volume(x), 0)} cm³")
    print(f"  hauteur suffisante : {answer}")
x_max = (100 - sqrt(100 ** 2 - 4 * 3 * 600)) / 6
print(f"maximum : V ≈ {fr(volume(x_max), 0)} cm³")
print(f"  pour x ≈ {fr(x_max)} cm")
print(f"bac retenu : {LENGTH - 20} × {WIDTH - 20} × 10 cm")
```

![Exercice 7 : volume V(x) = x(60 − 2x)(40 − 2x) du bac, en cm³, pour x de 0 à 20 cm ; la droite V = 8 000 cm³ coupe la courbe en x = 20 − 10√2 ≈ 5,86 cm et en x = 10 cm ; le volume est maximal, ≈ 8 450 cm³, pour x ≈ 7,85 cm ; la zone verte est celle des hauteurs d'au moins 8 cm](img/polyc-bac-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le volume part de 0 (pas de bord), monte jusqu'à environ 8 450 cm³, puis redescend à 0 pour $x = 20$ (plus de fond).
- **Ligne orange.** Les 8 000 cm³ voulus : elle coupe la courbe deux fois, en 5,86 et en 10 cm.
- **Zone verte.** Les hauteurs d'au moins 8 cm : seule la solution 10 cm y tombe.
- **Interprétation.** Le maximum est à peine au-dessus des 8 litres : une tôle de 60 × 40 cm suffit tout juste.

**Décision : on découpe un carré de 10 cm à chaque coin de la tôle, puis on plie. Le bac mesure 40 × 20 × 10 cm et contient exactement 8 litres.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Le polynôme $z^3 - 7z + 6$ s'annule en 2. Par quel facteur peut-on le factoriser, et quel est le degré du quotient ?
2. Un polynôme de degré 5 peut-il avoir 6 racines différentes ?
3. Un polynôme à coefficients réels a pour racine $3 - 2i$. Donnez une autre racine.
4. Combien l'équation $\boldsymbol{z^6 = 1}$ a-t-elle de solutions dans $\mathbb{C}$ ? Quel angle sépare deux solutions voisines sur le cercle ?
5. Cette question vient du cours sur les nombres complexes. Quel est le module de $3 - 4i$ ?

**Solution**

1. **Par z − 2, et le quotient est de degré 2.** Une racine 2 donne le facteur z − 2, et le degré baisse de 1. À revoir : [Une racine, un facteur](#une-racine-un-facteur).
2. **Non.** Un polynôme de degré 5 a au plus 5 racines. À revoir : [Pas plus de racines que le degré](#pas-plus-de-racines-que-le-degre).
3. **3 + 2i.** Les coefficients sont réels, donc le conjugué est aussi racine. À revoir : [les racines non réelles sont conjuguées](#polynome-a-coefficients-reels-les-racines-non-reelles-sont-conjuguees).
4. **6 solutions, séparées de 60°.** On partage le tour complet, 360°, en 6 parts égales. À revoir : [Les racines n-ièmes de l'unité](#les-racines-n-iemes-de-l-unite).
5. **5.** 9 plus 16 font 25, qui est le carré de 5. À revoir : [Nombres complexes](nombres-complexes.md).

## L'essentiel

- L'identité des puissances, démontrée en développant :
  - $\boldsymbol{z^n - a^n = (z - a)\left(z^{n-1} + a\,z^{n-2} + \dots + a^{n-1}\right)}$
- Une racine donne un facteur, et le quotient a un degré de moins :
  - $\boldsymbol{P(a) = 0}$
  - $\boldsymbol{P(z) = (z - a)\,Q(z)}$
- Un polynôme de degré $n$ a au plus $n$ racines.
- Second degré à coefficients réels, discriminant négatif :
  - $\boldsymbol{z_{1,2} = \dfrac{-b \pm i\sqrt{-\Delta}}{2a}}$
- Coefficients réels : le conjugué d'une racine est une racine.
  - $\boldsymbol{P(\overline{z_0}) = \overline{P(z_0)}}$
- Les racines $n$-ièmes de l'unité, régulièrement réparties sur le cercle de rayon 1 :
  - $\boldsymbol{z^n = 1}$
  - $\boldsymbol{z = e^{\frac{2ik\pi}{n}}, \ k = 0, \dots, n - 1}$
- À quoi cela sert : trouver toutes les solutions d'une équation, répartir des trous sur un cercle, savoir si une vibration s'éteint.
- Image mentale : chaque racine est un point du plan complexe. À coefficients réels, l'axe réel est un miroir entre les racines.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Factoriser $z^n - a^n$ | $(z - a)(z^{n-1} + a\,z^{n-2} + \dots + a^{n-1})$ | Exercices 2 et 4 |
| Factoriser un polynôme dont une racine $a$ est connue | $P(z) = (z - a)\,Q(z)$, puis identification des coefficients | Exemple travaillé, étape 2 ; exercice 7 |
| Trouver une racine évidente | essayer $\pm 1$, $\pm 2$… parmi les diviseurs du terme constant | Exemple travaillé, étape 1 ; exercice 1 |
| Résoudre un second degré réel avec $\Delta < 0$ | $\frac{-b \pm i\sqrt{-\Delta}}{2a}$ | Exercices 4 et 6 |
| Utiliser une racine non réelle d'un polynôme réel | sa conjuguée est racine ; produit $z^2 - 2\,\mathrm{Re}(z_0)\,z + \lvert z_0 \rvert^2$ | Exercices 1, 3 et 5 |
| Dire qu'on a toutes les solutions | au plus $n$ racines pour le degré $n$ | Exercice 2 |
| Résoudre $z^n = 1$ | $e^{\frac{2ik\pi}{n}}$, $k = 0, \dots, n - 1$ | Les formules |
| Contrôler les trois racines d'un degré 3 | somme $-b / a$, produit $-d / a$ | Exemple travaillé, étape 5 |
| Juger la stabilité d'un système | toutes les racines avec $\mathrm{Re} < 0$ | Exercice 5 |
| Lire une vibration | racines $-\lambda \pm i\omega$ ; $T = \frac{2\pi}{\omega}$ | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Programme de mathématiques expertes de terminale générale, Éduscol, 2019](https://eduscol.education.gouv.fr/sites/default/files/document/spe264annexe1158825pdf-84165.pdf) : démonstrations de la factorisation de zⁿ − aⁿ et du nombre de racines.
- [Arnaud Bodin, *Polynômes*, Exo7](https://exo7.emath.fr/cours/ch_polynomes.pdf) : démonstrations de la factorisation par z − a et des formules de Viète.
- [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7](https://exo7.emath.fr/cours/ch_complexes.pdf) : démonstrations sur le second degré, le conjugué et les racines de l'unité.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Résoudre une équation du second degré dans ℂ](https://youtu.be/KCnorHy5FE4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Factoriser un polynôme de degré 3 avec une racine connue](https://youtu.be/1Y-JtI6nNXU)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Résoudre une équation de degré 3 avec une racine connue](https://youtu.be/KqghKmQ9gOk)
- [YouTube — factorisation de zⁿ − aⁿ, mathématiques expertes](https://www.youtube.com/results?search_query=factorisation+z%5En+-+a%5En+maths+expertes)
- [YouTube — polynômes et racines complexes, terminale, mathématiques expertes](https://www.youtube.com/results?search_query=polyn%C3%B4mes+racines+complexes+terminale+maths+expertes)
- [YouTube — équation de degré 3 avec une racine connue](https://www.youtube.com/results?search_query=%C3%A9quation+degr%C3%A9+3+racine+%C3%A9vidente+complexe+terminale)
- [YouTube — racines n-ièmes de l'unité](https://www.youtube.com/results?search_query=racines+n-i%C3%A8mes+de+l%27unit%C3%A9+maths+expertes)
- [YouTube — équation caractéristique d'un système masse-ressort amorti](https://www.youtube.com/results?search_query=%C3%A9quation+caract%C3%A9ristique+masse+ressort+amortisseur)
- [Bibm@th — cours et démonstrations](https://www.bibmath.net/index.php)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
