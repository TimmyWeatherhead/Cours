---
id: Timmy-MAT-LIN-CINT-001
titre: Calcul intégral (F211)
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F211, par parties, changement de variable, intégrale impropre, moment quadratique, MTBF]
metiers: [Conception mécanique et calcul, Maintenance, Méthodes]
ordre: 10
resume: Trois outils pour intégrer les vraies courbes de l'atelier : par parties pour un produit, changement de variable pour une composée, passage à la limite pour une borne infinie. Énergie d'un démarrage, moment quadratique d'une poutre, durée de vie moyenne d'un capteur.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F211 (S2)** · **Vient de** : [intégrales (Tle)](integrales.md), [dérivées et différentielles (F111)](derivees-differentielles.md), [formule de Taylor](formule-taylor.md) · **Sert à** : [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2), [torseurs et statique](../fil-2-geometrie-vecteurs/torseurs-statique.md) (fil 2), [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources de mathématiques R1.03 puis R2.04 « Mathématiques appliquées et outils scientifiques » ; repère : fiche F211 (calcul intégral : primitives, intégration par parties, changement de variable, intégrales impropres, applications aux moments et aux grandeurs moyennes) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitres « Techniques fondamentales de calcul différentiel et intégral » et « Intégration » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- intégrer un produit avec l'intégration par parties (exemple travaillé, exercices 2 et 5) ;
- intégrer une composée avec un changement de variable (exercices 2, 6 et 7) ;
- calculer une valeur moyenne et une valeur efficace (exercices 1 et 4) ;
- dire si une intégrale jusqu'à l'infini a une valeur finie (exercices 5 et 6) ;
- calculer un moment quadratique et choisir une section (exercices 3 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des courbes industrielles plus coriaces

Vous arrosez le jardin. Vous ouvrez le robinet, le débit monte, puis il retombe quand la citerne se vide. La quantité d'eau versée est l'aire sous la courbe du débit. Mais quelle primitive prendre pour une courbe qui monte puis redescend ?

Au lycée, on intégrait des fonctions dont la primitive se lit directement dans un tableau : $x^n$, $e^{kt}$, $\cos t$. À l'atelier, les courbes sont souvent plus coriaces :

- un **produit** de deux fonctions : la puissance d'un moteur qui démarre, $P(t) = 400\,t\,e^{-t/10}$, monte puis retombe ;
- une **composée** : $x\,e^{x^2}$, où une fonction est « enfermée » dans une autre ;
- une **borne infinie** : la durée de vie moyenne d'un composant additionne sa probabilité de survie jusqu'à $t = +\infty$.

La fiche F211 apporte un outil pour chacun de ces cas.

::: facile
Au lycée, on trouve vite la primitive d'une fonction simple.
À l'atelier, les fonctions sont plus difficiles.
Parfois, on multiplie 2 fonctions : c'est un **produit**.
Parfois, une fonction est dans une autre : c'est une **composée**.
Parfois, on va jusqu'à l'**infini**.
Ce cours donne 1 outil pour chaque cas.
:::

## Par parties : la règle du produit, à l'envers

<!-- zone-niveau par-parties : Première → BAC+1 -->
::: niveau Première
On sait dériver un produit : $(u\,v)' = u'\,v + u\,v'$. Prenons $u(t) = t$ et $v(t) = -10\,e^{-t/10}$, donc $u'(t) = 1$ et $v'(t) = e^{-t/10}$. On cherche une fonction $F$ dont la dérivée est $t\,e^{-t/10}$ :

$$F(t) = -10\,t\,e^{-t/10} - 100\,e^{-t/10}$$

$$F'(t) = -10\,e^{-t/10} + t\,e^{-t/10} + 10\,e^{-t/10} = t\,e^{-t/10}$$

La règle du produit, lue **à l'envers**, a donné $F$. En terminale, $F$ s'appelle une **primitive** et cette méthode l'**intégration par parties**.
:::

::: niveau Terminale
La règle $(u\,v)' = u'\,v + u\,v'$, intégrée de $a$ à $b$, donne l'**intégration par parties** :

$$\int_a^b u\,v' = \big[u\,v\big]_a^b - \int_a^b u'\,v$$

Pour $t\,e^{-t/10}$, on dérive le facteur qui se **simplifie** et on intègre l'autre :

$$u = t \;\to\; u' = 1 \qquad v' = e^{-t/10} \;\to\; v = -10\,e^{-t/10}$$

L'intégrale qui reste, celle de $-10\,e^{-t/10}$, se calcule avec une primitive usuelle.
:::

::: niveau BAC+1
On sait dériver un produit : $(u\,v)' = u'\,v + u\,v'$. En intégrant cette égalité, on obtient une façon d'intégrer un produit $u\,v'$ : on **échange** l'intégrale difficile contre une autre, $\int u'\,v$, qu'on espère plus simple. Le bon choix consiste à dériver le facteur qui se **simplifie** en dérivant ($t$ devient 1) et à intégrer celui qui se laisse intégrer sans grossir ($e^{-t/10}$).
:::

::: facile
On sait dériver un produit de 2 fonctions.
On utilise cette règle à l'envers.
On change une intégrale difficile en une intégrale plus simple.
Cette méthode s'appelle l'**intégration par parties**.
:::

## Changement de variable : regraduer l'axe

<!-- zone-niveau changement-variable : Première → BAC+1 -->
::: niveau Première
Dans $x\,e^{x^2}$, l'exponentielle contient $x^2$. On change de graduation sur l'axe horizontal : on pose $u = x^2$. Les bornes changent aussi :

$$x = 0 \;\to\; u = 0 \qquad x = 2 \;\to\; u = 4$$

L'aire sous la courbe de $x\,e^{x^2}$ entre 0 et 2 est égale à l'aire sous la courbe de la fonction plus simple

$$u \mapsto \frac{1}{2}\,e^u$$

entre 0 et 4 : environ 26,8 (dessin plus bas). La même aire est seulement découpée autrement.
:::

::: niveau Terminale
Dans $x\,e^{x^2}$, le facteur $x$ est, à 2 près, la dérivée de $x^2$. Avec la primitive usuelle de $u'\,e^u$ :

$$x\,e^{x^2} = \frac{1}{2} \times 2x\,e^{x^2} \qquad \text{donc} \qquad \int_0^2 x\,e^{x^2}\,\mathrm{d}x = \left[\frac{1}{2}\,e^{x^2}\right]_0^2 = \frac{e^4 - 1}{2}$$

Le **changement de variable** fait la même chose en posant $u = x^2$ : on regradue l'axe, et la borne $x = 2$ devient $u = 4$. L'aire ne change pas.
:::

::: niveau BAC+1
Dans $x\,e^{x^2}$, le facteur $x$ est (à 2 près) la dérivée de $x^2$. Si on pose $u = x^2$, l'intégrale devient celle de $\frac{1}{2}e^u$, immédiate. Géométriquement, on **regradue l'axe horizontal** : l'aire ne change pas, seule la façon de la découper change. Les bornes changent avec la graduation.
:::

::: facile
On change de variable : on pose par exemple $u = x^2$.
L'intégrale devient plus simple.
L'aire reste la même.
Attention : il faut aussi changer les **bornes**.
:::

## Jusqu'à l'infini : additionner sans fin, et rester fini

<!-- zone-niveau integrale-impropre : Première → BAC+1 -->
::: niveau Première
Une aire qui s'étend jusqu'à l'infini peut avoir une valeur **finie**. Sous la courbe de la fonction inverse du carré, de 1 jusqu'à $N$, l'aire vaut (calcul vu en terminale) :

$$t \mapsto \frac{1}{t^2} \qquad \text{aire} = 1 - \frac{1}{N}$$

$$N = 10 \to 0{,}9 \qquad N = 100 \to 0{,}99 \qquad N = 1\,000 \to 0{,}999$$

Comme une suite, ces aires ont pour limite **1**. Sous la courbe de la fonction inverse, pour les mêmes $N$, elles valent environ 2,3 ; 4,6 ; 6,9 et grandissent sans fin.
:::

::: niveau Terminale
On intègre de 1 jusqu'à une borne $N$, puis on cherche la limite quand $N \to +\infty$ :

$$\int_1^N \frac{\mathrm{d}t}{t^2} = \left[-\frac{1}{t}\right]_1^N = 1 - \frac{1}{N} \xrightarrow[N \to +\infty]{} 1$$

$$\int_1^N \frac{\mathrm{d}t}{t} = \ln N \xrightarrow[N \to +\infty]{} +\infty$$

Si la limite est finie, l'aire jusqu'à l'infini est finie. Après le bac, on parle d'**intégrale impropre** qui **converge** (ici pour $1/t^2$) ou **diverge** (pour $1/t$).
:::

::: niveau BAC+1
Une aire qui s'étend jusqu'à l'infini peut être **finie**, si la courbe redescend vers 0 assez vite. On intègre jusqu'à une borne $N$, puis on regarde si le résultat se stabilise quand $N$ grandit : c'est une **intégrale impropre**. Si elle se stabilise, elle **converge** ; sinon, elle **diverge**.
:::

```mermaid
flowchart TB
    Q["Quelle intégrale ?"] --> P["Un produit :<br/>t · e^(−t/10)"]
    Q --> C["Une composée :<br/>x · e^(x²)"]
    Q --> I["Une borne infinie :<br/>de 0 à +∞"]
    P --> PP["Par parties"]
    C --> CV["Changement de variable,<br/>bornes comprises"]
    I --> L["Limite quand N → +∞ :<br/>converge ou diverge"]
```

> **À retenir** : un produit → **par parties** ; une composée → **changement de variable** (sans oublier les bornes) ; une borne infinie → **intégrale impropre**, dont on vérifie d'abord qu'elle converge. Décroître vers 0 ne suffit pas : il faut décroître assez vite.

::: facile
On calcule une aire qui va jusqu'à l'infini.
Cette aire peut quand même avoir une valeur finie.
Pour cela, la courbe doit descendre vite vers 0.
C'est une **intégrale impropre**.
Si l'aire a une valeur finie, l'intégrale **converge**.
:::

# Les formules

## Intégration par parties

Si $u$ et $v$ sont dérivables sur $[a \,; b]$, avec des dérivées continues :

$$\int_a^b u(t)\,v'(t)\,\mathrm{d}t = \Big[u(t)\,v(t)\Big]_a^b - \int_a^b u'(t)\,v(t)\,\mathrm{d}t$$

- $u$ : le facteur qu'on dérive ;
- $v'$ : le facteur qu'on intègre, et $v$ une de ses primitives ;
- $\big[u\,v\big]_a^b$ : la différence $u(b)\,v(b) - u(a)\,v(a)$.

Par exemple, pour $\int_0^{\pi} t \sin t\,\mathrm{d}t$, on prend $u = t$ et $v = -\cos t$ :

$$\int_0^{\pi} t \sin t\,\mathrm{d}t = \Big[-t\cos t\Big]_0^{\pi} + \int_0^{\pi} \cos t\,\mathrm{d}t = \pi + 0 = \pi$$

::: demonstration La formule d'intégration par parties

**Données.** $u$ et $v$ sont dérivables sur $[a \,; b]$, avec des dérivées continues.

**On cherche.** L'intégrale de $u\,v'$ en fonction de celle de $u'\,v$.

**Raisonnement.** Démonstration directe : on part de la dérivée d'un produit, puis on intègre.

:::: calcul De la règle du produit à la formule
- [3] On isole $u\,v'$ dans la règle du produit :

  $$u\,v' = (u\,v)' - u'\,v$$

- [4] Ces fonctions sont continues, donc on peut les intégrer de $a$ à $b$ ; l'intégrale est linéaire :

  $$\int_a^b u\,v' = \int_a^b (u\,v)' - \int_a^b u'\,v$$

- [1] $u\,v$ est une primitive de $(u\,v)'$ :

  $$\int_a^b u\,v' = \Big[u\,v\Big]_a^b - \int_a^b u'\,v$$

::::

**Conclusion.** L'intégrale de $u\,v'$ s'échange contre celle de $u'\,v$. Les deux membres ont la même unité, celle de $u \times v$.

**Source.** [Arnaud Bodin, *Intégrales*, Exo7, théorème 6](https://exo7.emath.fr/cours/ch_int.pdf)

:::

**Ce que cela représente.**

- **Données.** Le chemin $(v \,; u)$ quand $t$ va de $a$ à $b$ (dessin).
- **Méthode.** Le grand rectangle $u(b)\,v(b)$ moins le petit $u(a)\,v(a)$ se partage en deux zones : sous le chemin, d'aire $\int u\,\mathrm{d}v$ ; à sa gauche, d'aire $\int v\,\mathrm{d}u$.
- **Résultat.** $\int u\,\mathrm{d}v + \int v\,\mathrm{d}u = u(b)\,v(b) - u(a)\,v(a) = [u\,v]_a^b$.
- **Interprétation.** Connaître l'une des deux aires donne l'autre : c'est l'intégration par parties.

![Un chemin du point (v(a) ; u(a)) au point (v(b) ; u(b)) dans le plan (v ; u) ; la zone sous le chemin a pour aire ∫u dv, la zone à gauche ∫v du ; ensemble, elles remplissent le rectangle u(b)v(b) privé du rectangle u(a)v(a)](img/calc-parties.svg)

## Changement de variable

Avec $u = g(x)$, donc $\mathrm{d}u = g'(x)\,\mathrm{d}x$ :

$$\int_a^b f\big(g(x)\big)\,g'(x)\,\mathrm{d}x = \int_{g(a)}^{g(b)} f(u)\,\mathrm{d}u$$

- $g$ : la fonction intérieure, dérivable, de dérivée continue ;
- $f$ : la fonction extérieure, continue ;
- $g(a)$ et $g(b)$ : les **nouvelles bornes**.

Par exemple, dans $\int_0^1 2x\,(x^2 + 1)^2\,\mathrm{d}x$, on pose $u = x^2 + 1$. Les bornes 0 et 1 deviennent 1 et 2 :

$$\int_0^1 2x\,(x^2 + 1)^2\,\mathrm{d}x = \int_1^2 u^2\,\mathrm{d}u = \frac{8 - 1}{3} = \frac{7}{3}$$

::: demonstration La formule du changement de variable

**Données.** $f$ est continue. $g$ est dérivable sur $[a \,; b]$, de dérivée continue.

**On cherche.** L'intégrale de $f(g(x))\,g'(x)$ entre $a$ et $b$.

**Raisonnement.** Démonstration directe : on reconnaît la dérivée d'une fonction composée.

:::: calcul De la dérivée composée à la formule
- [3] $f$ est continue, donc elle a une primitive $F$. On dérive $F(g(x))$ :

  $$\big(F(g(x))\big)' = F'(g(x)) \times g'(x) = f(g(x))\,g'(x)$$

- [4] $F(g(x))$ est donc une primitive de la fonction à intégrer :

  $$\int_a^b f(g(x))\,g'(x)\,\mathrm{d}x = F(g(b)) - F(g(a))$$

- [1] Cette différence est aussi l'intégrale de $f$ entre $g(a)$ et $g(b)$ :

  $$\int_a^b f(g(x))\,g'(x)\,\mathrm{d}x = \int_{g(a)}^{g(b)} f(u)\,\mathrm{d}u$$

::::

**Conclusion.** L'intégrale ne change pas quand on change ensemble la variable, $\mathrm{d}x$ et les bornes. Elle garde donc la même unité.

**Source.** [Arnaud Bodin, *Intégrales*, Exo7, théorème 7](https://exo7.emath.fr/cours/ch_int.pdf)

:::

**Ce que cela représente.**

- **Données.** Panneau 1 : l'aire sous $x\,e^{x^2}$ de 0 à 2. Panneau 2 : l'aire sous $\frac{1}{2}e^u$ de 0 à 4.
- **Méthode.** Avec $u = x^2$, une tranche de largeur $\mathrm{d}x$ à gauche devient une tranche $\mathrm{d}u = 2x\,\mathrm{d}x$ à droite, et la borne $x = 2$ devient $u = 4$.
- **Résultat.** Les deux aires sont égales :

  $$\int_0^2 x\,e^{x^2}\,\mathrm{d}x = \int_0^4 \frac{1}{2}\,e^u\,\mathrm{d}u = \frac{e^4 - 1}{2} \approx 26{,}8$$

- **Interprétation.** Ce sont deux découpages de la **même** aire : la tranche de droite est plus large quand $x$ grandit, mais moins haute dans la même proportion.

![1. L'aire sous x e^(x²) de 0 à 2. 2. L'aire sous ½ eᵘ de 0 à 4. Les deux valent (e⁴ − 1)/2 ≈ 26,8 : la borne 2 en x devient 4 en u](img/calc-chgt.svg)

## Intégrales impropres

On intègre jusqu'à $N$, puis on fait tendre $N$ vers l'infini :

$$\int_0^{+\infty} f(t)\,\mathrm{d}t = \lim_{N \to +\infty} \int_0^{N} f(t)\,\mathrm{d}t$$

- $N$ : une borne provisoire, finie, sur laquelle on sait calculer ;
- **converge** : la limite existe et elle est finie ;
- **diverge** : dans tous les autres cas.

Le premier résultat de référence concerne l'exponentielle, avec $\lambda > 0$ :

$$\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$$

Le second concerne les puissances. L'intégrale suivante converge si $p > 1$, et diverge si $p \le 1$ :

$$\int_1^{+\infty} \frac{\mathrm{d}t}{t^p}$$

Quand elle converge, elle vaut $\dfrac{1}{p - 1}$. Par exemple, pour $p = 3$, elle vaut $\dfrac{1}{2}$.

::: demonstration Les deux intégrales de référence

**Données.** Un nombre $\lambda > 0$ et un nombre $p$ réel.

**On cherche.** La limite des intégrales de $e^{-\lambda t}$ sur $[0 \,; N]$ et de $\dfrac{1}{t^p}$ sur $[1 \,; N]$.

**Raisonnement.** Raisonnement par disjonction de cas : l'exponentielle, puis les puissances avec $p \neq 1$ et $p = 1$.

:::: calcul L'exponentielle
- [3] Une primitive de $e^{-\lambda t}$ est $-\dfrac{e^{-\lambda t}}{\lambda}$ :

  $$\int_0^{N} e^{-\lambda t}\,\mathrm{d}t = \frac{1 - e^{-\lambda N}}{\lambda}$$

- [4] Comme $\lambda > 0$, $e^{-\lambda N}$ tend vers 0.
- [1] La limite est finie :

  $$\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \frac{1}{\lambda}$$

::::

**Les puissances.** On calcule d'abord jusqu'à $N$ :

:::: calcul Les puissances de t
- [3] Pour $p \neq 1$, une primitive de $t^{-p}$ est $\dfrac{t^{1-p}}{1 - p}$ :

  $$\int_1^{N} \frac{\mathrm{d}t}{t^p} = \frac{N^{1-p} - 1}{1 - p}$$

- [4] Si $p > 1$, l'exposant $1 - p$ est négatif : $N^{1-p}$ tend vers 0, et l'intégrale vers $\dfrac{1}{p - 1}$.
- [4] Si $p < 1$, l'exposant est positif : $N^{1-p}$ tend vers l'infini, et l'intégrale diverge.
- [1] Si $p = 1$, l'intégrale vaut $\ln N$, qui tend aussi vers l'infini.

::::

**Conclusion.** La première intégrale vaut $\dfrac{1}{\lambda}$ ; si $t$ est en heures, elle est en heures. La seconde converge seulement si $p > 1$.

**Source.** [*Intégrales impropres*, Exo7, d'après des cours de Luc Rozoy, Bernard Ycart et Raymond Mortini, révisé par Arnaud Bodin, partie « Intégrales de Riemann »](https://exo7.emath.fr/cours/ch_intimp.pdf)

:::

**Ce que cela représente.**

- **Données.** Les courbes de $1/t$ et de $1/t^2$ à partir de 1 : toutes deux tendent vers 0.
- **Méthode.** On calcule l'aire jusqu'à $N$ avec une primitive : $\int_1^N \mathrm{d}t/t^2 = 1 - 1/N$ et $\int_1^N \mathrm{d}t/t = \ln N$.
- **Résultat.** $1 - 1/N \to 1$, tandis que $\ln 10 \approx 2{,}3$, $\ln 100 \approx 4{,}6$, $\ln 1000 \approx 6{,}9$ et $\ln N \to +\infty$.
- **Interprétation.** Deux courbes qui se ressemblent : l'aire sous $1/t^2$ se stabilise à **1**, celle sous $1/t$ grandit **sans fin**, de plus en plus lentement.

![1. Les courbes 1/t et 1/t² à partir de t = 1, toutes deux vers 0. 2. Les aires jusqu'à N : ln N pour 1/t, qui grandit sans fin (2,3 ; 4,6 ; 6,9), et 1 − 1/N pour 1/t², qui se stabilise à 1](img/calc-impropre.svg)

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $u\,v'$ | produit : $u$ à dériver, $v'$ à intégrer | $t \times e^{-t/10}$ |
| $\big[u\,v\big]_a^b$ | terme « tout intégré », pris aux bornes | $-300\,e^{-3}$ au démarrage d'un moteur |
| $u = g(x)$ | nouvelle variable | $u = 1 + \frac{t}{1000}$ |
| $\lim\limits_{N \to +\infty}$ | intégrer jusqu'à $N$, puis $N$ très grand | durée de vie sans limite |
| converge | l'aire infinie reste finie | durée de vie moyenne $= \frac{1}{\lambda}$ |
| $I$ | moment quadratique d'une section | $\frac{b\,h^3}{12}$ pour un fer plat |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    I["Intégrales (Tle) :<br/>primitives usuelles"] --> C["Calcul intégral (F211)"]
    D["Différentielles (F111)"] --> C
    C --> M["Plusieurs variables (F311) :<br/>intégrales doubles"]
    C --> R["Statique, RDM :<br/>moment quadratique"]
    C --> F["Fiabilité (fil 4) :<br/>MTBF = ∫ R(t) dt"]
    C --> A["Courbes (F411) :<br/>longueur d'arc"]
```

Le chapitre [intégrales](integrales.md) donnait le sens (aire, limite de sommes) et les primitives usuelles ; F211 rend l'outil utilisable sur les vraies courbes. Le moment quadratique de l'exercice 3 est une intégrale de $y^2$ sur une section : il revient en [statique](../fil-2-geometrie-vecteurs/torseurs-statique.md) et dans les [intégrales doubles (F311)](fonctions-plusieurs-variables.md).

L'intégrale impropre mène à la [fiabilité](../fil-4-statistiques/fiabilite.md) du fil 4. La durée de vie moyenne d'un composant s'appelle la moyenne des temps de bon fonctionnement (MTBF). C'est l'aire sous sa courbe de survie $R(t)$, de 0 à l'infini.

# Exemple travaillé

**Énergie d'un démarrage moteur.** Au démarrage, la puissance absorbée par un moteur de convoyeur suit $P(t) = 400\,t\,e^{-t/10}$ (W, $t$ en s). Quelle énergie consomme-t-il pendant les 30 premières secondes ?

**Étape 1, reconnaître un produit.** $t \times e^{-t/10}$ : par parties, en dérivant $t$ (qui devient 1) et en intégrant l'exponentielle.

$$u = t \qquad u' = 1 \qquad v' = e^{-t/10} \qquad v = -10\,e^{-t/10}$$

**Étape 2, appliquer la formule.**

$$\int_0^{30} t\,e^{-t/10}\,\mathrm{d}t = \Big[-10\,t\,e^{-t/10}\Big]_0^{30} + 10\int_0^{30} e^{-t/10}\,\mathrm{d}t$$

$$= -300\,e^{-3} + 100\,(1 - e^{-3}) = 100 - 400\,e^{-3}$$

**Étape 3, l'énergie.**

$$W = 400 \times (100 - 400\,e^{-3}) \approx 400 \times 80{,}09 \approx 32\,030 \text{ J} \approx 32 \text{ kJ}$$

**Étape 4, le pic.** $P'(t) = 400\,e^{-t/10}\left(1 - \frac{t}{10}\right)$ s'annule en $t = 10$ s :

$$P(10) = 4\,000\,e^{-1} \approx 1\,472 \text{ W}$$

**Étape 5, jusqu'à l'infini.** Si le démarrage durait indéfiniment, l'énergie totale serait l'intégrale impropre :

$$\int_0^{+\infty} 400\,t\,e^{-t/10}\,\mathrm{d}t = 400 \times 100 = 40\,000 \text{ J}$$

car, sur $[0 \,; N]$, la même intégration par parties donne $\int_0^N t\,e^{-t/10}\,\mathrm{d}t = 100 - (10\,N + 100)\,e^{-N/10}$, et $N\,e^{-N/10} \to 0$ (croissances comparées) : la limite vaut 100. Les 30 premières secondes en contiennent déjà environ 80 %.

```python run
from math import exp

POWER_FACTOR = 400  # W/s : P(t) = 400 t e^(-t/10)
TIME_CONSTANT = 10  # s
DURATION = 30  # s
STEP_COUNT = 30_000


def power(t):
    return POWER_FACTOR * t * exp(-t / TIME_CONSTANT)


def antiderivative(t):
    """F(t) = -10 t e^(-t/10) - 100 e^(-t/10), primitive de t e^(-t/10)."""
    decay = exp(-t / TIME_CONSTANT)
    return -TIME_CONSTANT * t * decay - TIME_CONSTANT**2 * decay


step = DURATION / STEP_COUNT
heights = [power((i + 0.5) * step) for i in range(STEP_COUNT)]
energy_rectangles = step * sum(heights)
integral_by_parts = antiderivative(DURATION) - antiderivative(0)
energy_by_parts = POWER_FACTOR * integral_by_parts
text = f"F(30) − F(0) = 100 − 400 e^(−3) ≈ {integral_by_parts:.2f}"
print(text.replace(".", ","))
print(f"énergie (rectangles) : {round(energy_rectangles, -1):.0f} J")
print(f"énergie (par parties) : {round(energy_by_parts, -1):.0f} J")
print(f"pic de puissance P(10) ≈ {power(TIME_CONSTANT):.0f} W")
```

![1. La puissance P(t) = 400 t e^(−t/10) sur 0 à 60 s : pic de 1 472 W à 10 s, aire de 32 kJ entre 0 et 30 s. 2. L'énergie cumulée E(t), qui vaut 32 kJ à 30 s et se rapproche de 40 kJ](img/calc-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La puissance monte jusqu'à $P(10) \approx 1\,472$ W, puis retombe lentement ; l'aire colorée entre 0 et 30 s vaut 32 kJ.
- **Panneau 2.** L'énergie cumulée monte vite, puis se couche vers 40 kJ, la valeur de l'intégrale impropre.
- **Interprétation.** La partie au-delà de 30 s n'ajoute plus que $40 - 32 = 8$ kJ, étalés sur un temps infini.

# Pièges classiques

> **Piège classique** : inverser les rôles dans l'intégration par parties.
>
> - **Copie fautive.** « Pour $t\,e^{-t/10}$, je dérive l'exponentielle et j'intègre $t$. »
> - **Diagnostic.** Il apparaît $\dfrac{t^2}{2}\,e^{-t/10}$ : l'intégrale restante est plus compliquée que la première.
> - **Correction.** On dérive ce qui se simplifie (polynôme, $\ln$). On intègre ce qui reste stable ($e^{kt}$, $\cos$, $\sin$).

> **Piège n°2** : oublier de changer les bornes.
>
> - **Copie fautive.** « $\int_0^2 x\,e^{x^2}\,\mathrm{d}x = 0{,}5\int_0^2 e^u\,\mathrm{d}u \approx 3{,}19$. »
> - **Diagnostic.** Les bornes 0 et 2 sont celles de $x$. Pour $u = x^2$, elles valent 0 et 4.
> - **Correction.** $0{,}5\int_0^4 e^u\,\mathrm{d}u \approx 26{,}8$.

> **Piège n°3** : croire qu'une courbe qui tend vers 0 a une aire finie.
>
> - **Copie fautive.** « $\dfrac{1}{t}$ tend vers 0, donc $\displaystyle\int_1^{+\infty} \frac{\mathrm{d}t}{t}$ converge. »
> - **Diagnostic.** L'aire jusqu'à $N$ vaut $\ln N$, qui grandit sans fin.
> - **Correction.** Il faut décroître **assez vite** : pour $\dfrac{1}{t^p}$, il faut $p > 1$.

> **Piège n°4** : oublier de transformer $\mathrm{d}x$.
>
> - **Copie fautive.** « Avec $u = 3x$, $\displaystyle\int_0^1 e^{3x}\,\mathrm{d}x = \int_0^3 e^u\,\mathrm{d}u$. »
> - **Diagnostic.** $\mathrm{d}u = 3\,\mathrm{d}x$ : le résultat est 3 fois trop grand.
> - **Correction.** $\displaystyle\int_0^1 e^{3x}\,\mathrm{d}x = \frac{1}{3}\int_0^3 e^u\,\mathrm{d}u$.

> **Piège n°5** : perdre un signe dans l'intégration par parties.
>
> - **Copie fautive.** « $v = -10\,e^{-t/10}$, donc il reste $-10\displaystyle\int e^{-t/10}\,\mathrm{d}t$. »
> - **Diagnostic.** La formule contient déjà un signe moins devant $\int u'\,v$. Moins par moins donne plus.
> - **Correction.** Il reste $+10\displaystyle\int e^{-t/10}\,\mathrm{d}t$. On écrit $v$ entre parenthèses pour ne pas l'oublier.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Valeur moyenne d'une tension redressée

**Difficulté : 1/5**

Un pont de diodes redresse la tension du réseau pour alimenter un électroaimant de bridage. La tension obtenue est $u(t) = 325\,\lvert\sin(100\pi t)\rvert$ (en V, $t$ en s) : elle reprend la même forme toutes les 0,01 s, et sur $[0 \,; 0{,}01]$ elle vaut $325 \sin(100\pi t)$.

1. Calculer $\displaystyle\int_0^{0{,}01} 325 \sin(100\pi t)\,\mathrm{d}t$.
2. En déduire la valeur moyenne $\bar{u}$ de la tension sur une demi-période.

**Solution**

1. **Primitive de $\sin(a t)$** : $-\frac{\cos(a t)}{a}$, avec $a = 100\pi$.

   $$\int_0^{0{,}01} 325 \sin(100\pi t)\,\mathrm{d}t = \frac{325}{100\pi}\Big[-\cos(100\pi t)\Big]_0^{0{,}01} = \frac{325 \times 2}{100\pi} = \frac{6{,}5}{\pi} \approx 2{,}07 \text{ V·s}$$

2. **Valeur moyenne** : l'intégrale divisée par la durée.

   $$\bar{u} = \frac{1}{0{,}01} \times \frac{6{,}5}{\pi} = \frac{650}{\pi} \approx 206{,}9 \text{ V}$$

::: demonstration

**Données.** $u(t) = U_m \sin(\omega t)$ sur une demi-période, de durée $D = \dfrac{\pi}{\omega}$. $U_m = 325$ V et $\omega = 100\pi$ rad/s.

**On cherche.** L'aire $A = \displaystyle\int_0^D u(t)\,\mathrm{d}t$, puis la valeur moyenne $\bar{u}$.

**Raisonnement.** Démonstration directe : une primitive du sinus, puis la définition de la valeur moyenne.

:::: calcul L'aire et la moyenne
- [3] Une primitive de $\sin(\omega t)$ est $-\dfrac{\cos(\omega t)}{\omega}$ :

  $$A = \frac{U_m}{\omega}\,\big(\cos 0 - \cos(\omega D)\big)$$

- [4] $\omega D = \pi$ et $\cos\pi = -1$, donc la parenthèse vaut 2 :

  $$A = \frac{2\,U_m}{\omega}$$

- [1] On divise par la durée $D = \dfrac{\pi}{\omega}$ :

  $$\bar{u} = \frac{A}{D} = \frac{2\,U_m}{\pi}$$

::::

**Application numérique.** $A = 650/(100\pi) \approx 2{,}07$ V·s et $\bar{u} = 650/\pi \approx 206{,}9$ V.

**Conclusion.** L'aire vaut environ 2,07 V·s et la tension moyenne environ 206,9 V.

:::

```python run
from math import pi, sin

PEAK_VOLTAGE = 325  # V
ANGULAR_SPEED = 100 * pi  # rad/s
HALF_PERIOD = 0.01  # s
STEP_COUNT = 100_000


def voltage(time):
    return PEAK_VOLTAGE * abs(sin(ANGULAR_SPEED * time))


step = HALF_PERIOD / STEP_COUNT
area = sum(voltage((i + 0.5) * step) for i in range(STEP_COUNT)) * step
print(f"aire ≈ {area:.4f} V·s ; 6,5/π = {6.5 / pi:.4f}".replace(".", ","))
text = (f"valeur moyenne ≈ {area / HALF_PERIOD:.1f} V ; 650/π = "
        f"{650 / pi:.1f} V")
print(text.replace(".", ","))
```

![La tension redressée u(t) = 325 |sin(100π t)| pour t de 0 à 20 ms : deux alternances, aire de 6,5/π ≈ 2,07 V·s sous la première ; la ligne de la valeur moyenne est à 650/π ≈ 206,9 V](img/calc-redresse.svg)

**Sur le graphe.**

- **Aire bleue.** Sous la première alternance, elle vaut $6{,}5/\pi \approx 2{,}07$ V·s.
- **Ligne orange.** Le rectangle de hauteur 206,9 V et de largeur 10 ms a la même aire : c'est le sens de la valeur moyenne.
- **Interprétation.** La moyenne vaut environ 64 % de la crête ($2/\pi \approx 0{,}637$) : un voltmètre en continu lit 207 V, pas 325 V.

## Exercice 2 — Par parties et changement de variable

**Difficulté : 2/5**

Calculer $\displaystyle\int_0^1 x\,e^{2x}\,\mathrm{d}x$ et $\displaystyle\int_0^2 x\,e^{x^2}\,\mathrm{d}x$.

**Solution**

1. **Un produit : par parties**, avec $u = x$, $u' = 1$, $v' = e^{2x}$, $v = \frac{e^{2x}}{2}$.

   $$\int_0^1 x\,e^{2x}\,\mathrm{d}x = \left[\frac{x\,e^{2x}}{2}\right]_0^1 - \int_0^1 \frac{e^{2x}}{2}\,\mathrm{d}x$$

   $$= \frac{e^2}{2} - \frac{e^2 - 1}{4} = \frac{e^2 + 1}{4} \approx 2{,}10$$

2. **Une composée : $u = x^2$**, $\mathrm{d}u = 2x\,\mathrm{d}x$ ; bornes : $x = 0 \to u = 0$, $x = 2 \to u = 4$.

   $$\int_0^2 x\,e^{x^2}\,\mathrm{d}x = \frac{1}{2}\int_0^4 e^{u}\,\mathrm{d}u = \frac{e^4 - 1}{2} \approx 26{,}8$$

::: demonstration

**Données.** $I = \displaystyle\int_0^1 x\,e^{2x}\,\mathrm{d}x$ et $J = \displaystyle\int_0^2 x\,e^{x^2}\,\mathrm{d}x$, sans unité.

**On cherche.** Les valeurs exactes de $I$ et de $J$.

**Raisonnement.** Démonstration directe : une intégration par parties pour $I$, un changement de variable pour $J$.

:::: calcul Le produit, par parties
- [3] On pose $u = x$ et $v' = e^{2x}$, donc $u' = 1$ et $v = \dfrac{e^{2x}}{2}$ :

  $$I = \left[\frac{x\,e^{2x}}{2}\right]_0^1 - \int_0^1 \frac{e^{2x}}{2}\,\mathrm{d}x$$

- [4] Une primitive de $\dfrac{e^{2x}}{2}$ est $\dfrac{e^{2x}}{4}$ :

  $$I = \frac{e^2}{2} - \frac{e^2 - 1}{4}$$

- [1] On met au même dénominateur :

  $$I = \frac{e^2 + 1}{4}$$

::::

**La composée.** On change de variable :

:::: calcul La composée, avec u = x²
- [3] On pose $u = x^2$, donc $\mathrm{d}u = 2x\,\mathrm{d}x$ et $x\,\mathrm{d}x = \dfrac{\mathrm{d}u}{2}$.
- [4] Les bornes 0 et 2 deviennent 0 et 4 :

  $$J = \frac{1}{2}\int_0^4 e^u\,\mathrm{d}u$$

- [1] Une primitive de $e^u$ est $e^u$ :

  $$J = \frac{e^4 - 1}{2}$$

::::

**Application numérique.** $I \approx 8{,}389/4 \approx 2{,}10$ et $J \approx 53{,}598/2 \approx 26{,}8$.

**Conclusion.** $I = (e^2 + 1)/4 \approx 2{,}10$ et $J = (e^4 - 1)/2 \approx 26{,}8$, sans unité.

:::

```python run
from math import exp

STEP_COUNT = 200_000


def midpoint_integral(function, start, end, count=STEP_COUNT):
    step = (end - start) / count
    heights = [function(start + (i + 0.5) * step) for i in range(count)]
    return step * sum(heights)


def integrand_i(x):
    return x * exp(2 * x)


def integrand_j(x):
    return x * exp(x**2)


i_rectangles = midpoint_integral(integrand_i, 0, 1)
i_formula = (exp(2) + 1) / 4
j_rectangles = midpoint_integral(integrand_j, 0, 2)
j_formula = (exp(4) - 1) / 2
text = f"I ≈ {i_rectangles:.2f} (rectangles) ; (e² + 1)/4 ≈ {i_formula:.2f}"
print(text.replace(".", ","))
text = f"J ≈ {j_rectangles:.1f} (rectangles) ; (e⁴ − 1)/2 ≈ {j_formula:.1f}"
print(text.replace(".", ","))
```

![1. L'aire sous x e^(2x) de 0 à 1, qui vaut (e² + 1)/4 ≈ 2,10. 2. L'aire sous x e^(x²) de 0 à 2, qui vaut (e⁴ − 1)/2 ≈ 26,8 ; la courbe atteint 2e⁴ ≈ 109 en x = 2](img/calc-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La courbe $x\,e^{2x}$ part de 0 et monte jusqu'à $e^2 \approx 7{,}4$ ; l'aire, $(e^2 + 1)/4 \approx 2{,}10$, est surtout concentrée à droite.
- **Panneau 2.** $x\,e^{x^2}$ explose : $2\,e^4 \approx 109$ en $x = 2$ ; presque toute l'aire de 26,8 est dans le dernier demi-intervalle.
- **Interprétation.** Un calcul par rectangles grossiers y serait très imprécis ; le calcul exact ne l'est pas.

## Exercice 3 — Moment quadratique d'une poutre

**Difficulté : 3/5**

Une règle plate plie facilement à plat, et presque pas sur sa tranche. Cette rigidité dépend du **moment quadratique** de la section. Il additionne les petites bandes de matière, chacune pesée par le carré de sa distance $y$ à l'axe :

$$I = \int_{-h/2}^{h/2} b\,y^2\,\mathrm{d}y$$

pour une section rectangulaire de largeur $b$ et de hauteur $h$.

1. Calculer $I$ en fonction de $b$ et $h$.
2. Une barre de 20 × 60 mm travaille posée « sur chant » ($b = 20$, $h = 60$) ou « à plat » ($b = 60$, $h = 20$). Comparer.

**Solution**

1. **Primitive de $y^2$.**

   $$I = b\left[\frac{y^3}{3}\right]_{-h/2}^{h/2} = \frac{b}{3}\left(\frac{h^3}{8} + \frac{h^3}{8}\right) = \frac{b\,h^3}{12}$$

2. **Les deux positions.**

   $$I_{\text{chant}} = \frac{20 \times 60^3}{12} = 360\,000 \text{ mm}^4$$

   $$I_{\text{plat}} = \frac{60 \times 20^3}{12} = 40\,000 \text{ mm}^4$$

   Même matière, même section, mais la barre sur chant est **9 fois plus rigide**. La hauteur est au cube : elle place la matière loin de l'axe, là où $y^2$ est grand.

::: demonstration

**Données.** Une section rectangulaire de largeur $b$ et de hauteur $h$. La barre mesure 20 mm sur 60 mm.

**On cherche.** Le moment quadratique $I$, puis le rapport entre les deux positions.

**Raisonnement.** Démonstration directe : une primitive de $y^2$ donne la formule, qu'on applique aux deux positions.

:::: calcul Le moment quadratique du rectangle
- [3] Une primitive de $y^2$ est $\dfrac{y^3}{3}$, et $b$ est constant :

  $$I = b\left[\frac{y^3}{3}\right]_{-h/2}^{h/2}$$

- [4] $\left(\dfrac{h}{2}\right)^3 = \dfrac{h^3}{8}$, et la borne négative change deux fois de signe :

  $$I = \frac{b}{3}\left(\frac{h^3}{8} + \frac{h^3}{8}\right)$$

- [1] On réduit :

  $$I = \frac{b\,h^3}{12}$$

::::

**Le rapport.** En échangeant $b$ et $h$, on obtient $\dfrac{b\,h^3}{h\,b^3} = \left(\dfrac{h}{b}\right)^2$.

**Application numérique.** On remplace :

- **Sur chant.** $20 \times 60^3 / 12 = 360\,000$ mm⁴.
- **À plat.** $60 \times 20^3 / 12 = 40\,000$ mm⁴.
- **Rapport.** $(60 / 20)^2 = 9$.

**Conclusion.** $I = \dfrac{b\,h^3}{12}$, en mm⁴. La barre sur chant est 9 fois plus rigide qu'à plat.

:::

```python run
STRIP_COUNT = 100_000


def second_moment(width, height, strip_count=STRIP_COUNT):
    """Sum of the strips b y² dy, midpoint of each strip."""
    dy = height / strip_count
    total = 0.0
    for i in range(strip_count):
        y = -height / 2 + (i + 0.5) * dy
        total += width * y**2 * dy
    return total


on_edge = second_moment(20, 60)  # b = 20 mm, h = 60 mm
flat = second_moment(60, 20)  # b = 60 mm, h = 20 mm
print(f"sur chant ≈ {on_edge:.0f} mm⁴ ; à plat ≈ {flat:.0f} mm⁴")
print(f"rapport ≈ {on_edge / flat:.0f}")
```

![1. La section 20 × 60 sur chant, découpée en bandes horizontales de largeur b ; les bandes éloignées de l'axe comptent plus (poids y²). 2. La fonction b y² sur [−30 ; 30] pour la barre sur chant : l'aire sous la courbe vaut 360 000 mm⁴ ; à plat, sur [−10 ; 10] avec b = 60 : 40 000 mm⁴](img/calc-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Chaque bande de la section est colorée selon son poids $y^2$ : les bandes du haut et du bas, loin de l'axe, pèsent le plus.
- **Sur chant.** L'aire bleue sous $b\,y^2$ s'étend de −30 à +30 et monte jusqu'à $20 \times 30^2 = 18\,000$.
- **À plat.** L'aire orange ne va que de −10 à +10 et ne dépasse pas $60 \times 10^2 = 6\,000$.
- **Interprétation.** Le rapport des aires est $360\,000 / 40\,000 = 9$ : dans $I = b\,h^3/12$, la hauteur compte au cube.

## Exercice 4 — Valeur efficace de la tension du réseau

**Difficulté : 3/5**

La tension du réseau vaut $u(t) = 325 \sin(100\pi t)$ (en V, $t$ en s), de période $T = 0{,}02$ s. Sa valeur efficace est

$$U_{\text{eff}} = \sqrt{\frac{1}{T}\int_0^{T} u(t)^2\,\mathrm{d}t}$$

C'est la tension continue qui chaufferait autant une résistance.

1. Linéariser $\sin^2 a$, puis calculer $\displaystyle\int_0^{0{,}02} \sin^2(100\pi t)\,\mathrm{d}t$.
2. En déduire $U_{\text{eff}}$. Reconnaître la tension annoncée du réseau.
3. Le constructeur de l'électroaimant de l'exercice 1 appelle **facteur de forme** le quotient $U_{\text{eff}} / \bar{u}$. Le calculer.

**Solution**

1. **Linéarisation.** $\sin^2 a = \dfrac{1 - \cos 2a}{2}$, donc :

   $$\int_0^{0{,}02} \sin^2(100\pi t)\,\mathrm{d}t = \left[\frac{t}{2} - \frac{\sin(200\pi t)}{400\pi}\right]_0^{0{,}02} = 0{,}01$$

   car $\sin(4\pi) = \sin 0 = 0$.

2. **Valeur efficace.**

   $$U_{\text{eff}} = \sqrt{\frac{325^2 \times 0{,}01}{0{,}02}} = \frac{325}{\sqrt{2}} \approx 229{,}8 \text{ V}$$

   On retrouve les **230 V** du réseau.

3. **Facteur de forme.**

   $$\frac{U_{\text{eff}}}{\bar{u}} = \frac{325 / \sqrt{2}}{650 / \pi} = \frac{\pi}{2\sqrt{2}} \approx 1{,}11$$

::: demonstration

**Données.** $u(t) = U_m \sin(\omega t)$, de période $T = \dfrac{2\pi}{\omega}$. $U_m = 325$ V et $T = 0{,}02$ s. Moyenne redressée : $\bar{u} = \dfrac{2\,U_m}{\pi}$ (exercice 1).

**On cherche.** L'intégrale de $\sin^2(\omega t)$ sur une période, $U_{\text{eff}}$ et le facteur de forme.

**Raisonnement.** Démonstration directe : on transforme le carré en somme, dont on connaît une primitive.

:::: calcul Du carré à la valeur efficace
- [3] La formule $\cos 2a = 1 - 2\sin^2 a$ donne $\sin^2 a = \dfrac{1 - \cos 2a}{2}$ :

  $$\int_0^T \sin^2(\omega t)\,\mathrm{d}t = \left[\frac{t}{2} - \frac{\sin(2\omega t)}{4\omega}\right]_0^T$$

- [4] $2\omega T = 4\pi$, et $\sin 4\pi = \sin 0 = 0$ :

  $$\int_0^T \sin^2(\omega t)\,\mathrm{d}t = \frac{T}{2}$$

- [4] On multiplie par $U_m^2$, on divise par $T$, puis on prend la racine carrée :

  $$U_{\text{eff}} = \sqrt{\frac{U_m^2}{T} \times \frac{T}{2}} = \frac{U_m}{\sqrt{2}}$$

- [1] On divise par la moyenne redressée :

  $$\frac{U_{\text{eff}}}{\bar{u}} = \frac{U_m}{\sqrt{2}} \times \frac{\pi}{2\,U_m} = \frac{\pi}{2\sqrt{2}}$$

::::

**Application numérique.** $T/2 = 0{,}01$ s, $U_{\text{eff}} = 325/\sqrt{2} \approx 229{,}8$ V et $\pi/(2\sqrt{2}) \approx 1{,}11$.

**Conclusion.** La valeur efficace est d'environ 229,8 V : c'est le réseau 230 V. Le facteur de forme vaut 1,11, sans unité.

:::

```python run
from math import pi, sin, sqrt

PEAK_VOLTAGE = 325  # V
ANGULAR_SPEED = 100 * pi  # rad/s
PERIOD = 0.02  # s
STEP_COUNT = 100_000

step = PERIOD / STEP_COUNT
squares = [sin(ANGULAR_SPEED * (i + 0.5) * step) ** 2
           for i in range(STEP_COUNT)]
square_area = sum(squares) * step
rms_voltage = sqrt(PEAK_VOLTAGE ** 2 * square_area / PERIOD)
mean_rectified = 2 * PEAK_VOLTAGE / pi

print(f"intégrale de sin² ≈ {square_area:.5f} s".replace(".", ","))
exact_rms = PEAK_VOLTAGE / sqrt(2)
text = f"U_eff ≈ {rms_voltage:.1f} V ; 325/√2 = {exact_rms:.1f} V"
print(text.replace(".", ","))
text = f"facteur de forme ≈ {rms_voltage / mean_rectified:.3f}"
print(text.replace(".", ","))
```

![Le carré u(t)² = 325² sin²(100π t) pour t de 0 à 20 ms, en milliers de V² : il oscille entre 0 et 105,6 ; la ligne de sa moyenne est à 325²/2 ≈ 52,8](img/calc-efficace.svg)

**Sur le graphe.**

- **Courbe bleue.** $u^2$ reste positif et oscille deux fois plus vite que $u$ : c'est la forme $\frac{1 - \cos 2a}{2}$.
- **Ligne orange.** À mi-hauteur, 52,8 milliers de V² : les bosses au-dessus comblent exactement les creux en dessous.
- **Interprétation.** La moyenne de $u^2$ vaut la moitié de son maximum ; la racine carrée donne $325/\sqrt{2} \approx 230$ V.

## Exercice 5 — Durée moyenne de fonctionnement d'une électrovanne

**Difficulté : 4/5**

La durée de fonctionnement $T$ (en heures) d'une électrovanne de presse avant sa première panne suit une loi de densité

$$f(t) = \frac{1}{500}\,e^{-t/500} \qquad (t \ge 0)$$

La probabilité que la vanne tienne plus de $a$ heures est $\displaystyle\int_a^{+\infty} f(t)\,\mathrm{d}t$, et sa durée moyenne est $\displaystyle\int_0^{+\infty} t\,f(t)\,\mathrm{d}t$.

1. Vérifier que $\displaystyle\int_0^{+\infty} f(t)\,\mathrm{d}t = 1$.
2. Calculer la durée moyenne, par parties sur $[0 \,; N]$ puis par passage à la limite.
3. Quelle proportion des vannes dépasse 1 000 h ?

**Solution**

1. **Intégrale de la densité.** $\displaystyle\int_0^{N} f(t)\,\mathrm{d}t = 1 - e^{-N/500}$, qui tend vers 1.

2. **Par parties**, avec $u = t$, $u' = 1$, $v' = f(t)$, $v = -e^{-t/500}$ :

   $$\int_0^{N} t\,f(t)\,\mathrm{d}t = -N\,e^{-N/500} + 500\left(1 - e^{-N/500}\right)$$

   Par croissances comparées, $N\,e^{-N/500}$ tend vers 0 : la durée moyenne vaut **500 h**.

3. **Survie à 1 000 h.**

   $$\int_{1000}^{+\infty} f(t)\,\mathrm{d}t = e^{-2} \approx 0{,}135$$

   Environ 13,5 % des vannes dépassent 1 000 h.

::: demonstration

**Données.** $f(t) = \dfrac{1}{\tau}\,e^{-t/\tau}$ pour $t \ge 0$, avec $\tau = 500$ h. On teste la durée $a = 1\,000$ h.

**On cherche.** L'intégrale de $f$, la durée moyenne et la part des vannes qui dépassent $a$.

**Raisonnement.** Démonstration directe : on calcule chaque intégrale jusqu'à $N$, puis on fait tendre $N$ vers l'infini.

:::: calcul L'aire totale et la part au-delà de a
- [3] Une primitive de $f$ est $-e^{-t/\tau}$ :

  $$\int_a^N f(t)\,\mathrm{d}t = e^{-a/\tau} - e^{-N/\tau}$$

- [4] $e^{-N/\tau}$ tend vers 0 :

  $$\int_a^{+\infty} f(t)\,\mathrm{d}t = e^{-a/\tau}$$

- [1] Pour $a = 0$, on trouve $e^0 = 1$ : l'aire totale vaut 1.

::::

**La durée moyenne.** On intègre $t\,f(t)$ par parties :

:::: calcul La durée moyenne
- [3] On pose $u = t$ et $v = -e^{-t/\tau}$, donc $u' = 1$ et $v' = f$ :

  $$\int_0^N t\,f(t)\,\mathrm{d}t = -N\,e^{-N/\tau} + \int_0^N e^{-t/\tau}\,\mathrm{d}t$$

- [4] La dernière intégrale vaut $\tau\left(1 - e^{-N/\tau}\right)$.
- [4] L'exponentielle l'emporte sur $N$ : $N\,e^{-N/\tau}$ tend vers 0.
- [1] Il reste :

  $$\int_0^{+\infty} t\,f(t)\,\mathrm{d}t = \tau$$

::::

**Application numérique.** $\tau = 500$ h et $e^{-1000/500} = e^{-2} \approx 0{,}135$.

**Conclusion.** La durée moyenne est de 500 h. Environ 13,5 % des vannes dépassent 1 000 h.

:::

```python run
from math import exp

MEAN_LIFE = 500  # h
CHECK_TIME = 1000  # h


def mean_up_to(bound):
    """Intégrale de t f(t) de 0 à bound, par la formule obtenue par parties."""
    decay = exp(-bound / MEAN_LIFE)
    return -bound * decay + MEAN_LIFE * (1 - decay)


for bound in (1_000, 5_000, 10_000, 20_000):
    text = f"N = {bound:>6} h : intégrale ≈ {mean_up_to(bound):.3f} h"
    print(text.replace(".", ","))
text = f"part au-delà de {CHECK_TIME} h : {exp(-CHECK_TIME / MEAN_LIFE):.4f}"
print(text.replace(".", ","))
```

![La fonction g(t) = t f(t) = t × (1/500) e^(−t/500) pour t de 0 à 3 000 h, en millièmes : maximum en t = 500 h (0,736) ; l'aire sous la courbe, prolongée jusqu'à l'infini, vaut la durée moyenne, 500 h](img/calc-electrovanne.svg)

**Sur le graphe.**

- **Courbe bleue.** $t\,f(t)$ monte jusqu'à $t = 500$ h, puis décroît : la queue s'écrase assez vite pour que l'aire reste finie.
- **Aire bleue.** Prolongée jusqu'à l'infini, elle vaut 500 h ; jusqu'à 3 000 h, elle en contient déjà 98 %.
- **Interprétation.** La moyenne de 500 h ne dit pas que chaque vanne tient 500 h : 13,5 % dépassent 1 000 h, et 63 % lâchent avant 500 h.

## Exercice 6 — Durée de vie moyenne d'un capteur

**Difficulté : 4/5**

Un capteur de proximité détecte la présence d'une pièce sur un convoyeur. Trois fournisseurs en proposent un. Chacun donne la probabilité $R(t)$ qu'un capteur fonctionne encore après $t$ heures :

$$R_1(t) = e^{-t/8000} \qquad R_2(t) = \frac{1}{1 + t/1000} \qquad R_3(t) = \frac{1}{(1 + t/1000)^2}$$

La durée de vie moyenne, notée MTBF, est l'aire sous la courbe de survie :

$$\text{MTBF} = \int_0^{+\infty} R(t)\,\mathrm{d}t$$

![Trois fiches de fournisseurs pour un capteur de proximité : fournisseur 1, R₁(t) = e^(−t/8000) ; fournisseur 2, R₂(t) = 1 / (1 + t/1000) ; fournisseur 3, R₃(t) = 1 / (1 + t/1000)²](img/calc-capteurs.svg)

1. Calculer la MTBF du fournisseur 1.
2. Calculer la MTBF des fournisseurs 2 et 3. Que se passe-t-il pour le fournisseur 2 ?
3. Comparer la proportion de capteurs encore en service après 8 000 h. Quel fournisseur choisir ?

**Solution**

1. **Exponentielle : converge.**

   $$\int_0^{+\infty} e^{-t/8000}\,\mathrm{d}t = \lim_{N \to +\infty}\Big[-8000\,e^{-t/8000}\Big]_0^{N} = 8\,000 \text{ h}$$

2. **Fournisseur 2 : diverge.** Avec le changement de variable $u = 1 + \frac{t}{1000}$ :

   $$\int_0^{N} \frac{\mathrm{d}t}{1 + t/1000} = 1000\,\ln\!\left(1 + \frac{N}{1000}\right) \xrightarrow[N \to +\infty]{} +\infty$$

   La queue décroît comme $\frac{1}{t}$ ($p = 1$) : l'intégrale **diverge**. Ce modèle n'a pas de MTBF. $R_2(t)$ tend bien vers 0, mais trop lentement : trop de capteurs dureraient des millions d'heures, ce qui est irréaliste.

   **Fournisseur 3 : converge** ($p = 2 > 1$).

   $$\int_0^{N} \frac{\mathrm{d}t}{(1 + t/1000)^2} = 1000\left(1 - \frac{1}{1 + N/1000}\right) \xrightarrow[N \to +\infty]{} 1\,000 \text{ h}$$

3. **Survie à 8 000 h.**

   $$R_1(8000) = e^{-1} \approx 37\,\% \qquad R_2(8000) = \frac{1}{9} \approx 11\,\% \qquad R_3(8000) = \frac{1}{81} \approx 1{,}2\,\%$$

```python run
from math import exp, log

MTBF_1 = 8000  # h
SCALE = 1000  # h

for upper_bound in [10**4, 10**5, 10**6, 10**7, 10**8]:
    area_1 = MTBF_1 * (1 - exp(-upper_bound / MTBF_1))
    area_2 = SCALE * log(1 + upper_bound / SCALE)
    area_3 = SCALE * (1 - 1 / (1 + upper_bound / SCALE))
    bound_text = f"{upper_bound:>11,}".replace(",", " ")
    areas = f"R1 {area_1:6.0f} ; R2 {area_2:6.0f} ; R3 {area_3:5.0f}"
    print(f"N = {bound_text} h : {areas}")
```

::: demonstration

**Données.** $R_1(t) = e^{-t/\tau}$, $R_2(t) = \dfrac{1}{1 + t/s}$ et $R_3(t) = \dfrac{1}{(1 + t/s)^2}$, avec $\tau = 8\,000$ h et $s = 1\,000$ h.

**On cherche.** L'aire sous chaque courbe jusqu'à l'infini, puis la part de capteurs en service à 8 000 h.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque fournisseur, jusqu'à $N$ puis à la limite.

:::: calcul Fournisseur 1
- [3] Une primitive de $e^{-t/\tau}$ est $-\tau\,e^{-t/\tau}$ :

  $$\int_0^N R_1(t)\,\mathrm{d}t = \tau\left(1 - e^{-N/\tau}\right)$$

- [4] $e^{-N/\tau}$ tend vers 0.
- [1] L'aire tend vers $\tau$ : l'intégrale converge.

::::

**Fournisseurs 2 et 3.** Le même changement de variable sert deux fois :

:::: calcul Le changement de variable u = 1 + t/s
- [3] On pose $u = 1 + \dfrac{t}{s}$, donc $\mathrm{d}t = s\,\mathrm{d}u$. Les bornes deviennent 1 et $1 + \dfrac{N}{s}$.
- [4] Pour $R_2$, une primitive de $\dfrac{1}{u}$ est $\ln u$ :

  $$\int_0^N R_2(t)\,\mathrm{d}t = s\,\ln\left(1 + \frac{N}{s}\right)$$

- [4] Ce logarithme tend vers l'infini : l'intégrale diverge.
- [1] Pour $R_3$, une primitive de $\dfrac{1}{u^2}$ est $-\dfrac{1}{u}$, et l'aire tend vers $s$ :

  $$\int_0^N R_3(t)\,\mathrm{d}t = s\left(1 - \frac{1}{1 + N/s}\right)$$

::::

**Application numérique.** $\tau = 8\,000$ h et $s = 1\,000$ h. À 8 000 h, on lit :

- **Fournisseur 1.** $e^{-1} \approx 0{,}37$.
- **Fournisseur 2.** $1/(1 + 8) \approx 0{,}11$.
- **Fournisseur 3.** $1/(1 + 8)^2 \approx 0{,}012$.

**Conclusion.** Le fournisseur 1 a une durée de vie moyenne de 8 000 h, le fournisseur 3 de 1 000 h. Celle du fournisseur 2 n'existe pas.

:::

```python run
from math import exp, log

MTBF_1 = 8000  # h
SCALE = 1000  # h
CHECK_TIME = 8000  # h


def survival_1(t):
    return exp(-t / MTBF_1)


def survival_2(t):
    return 1 / (1 + t / SCALE)


def survival_3(t):
    return 1 / (1 + t / SCALE)**2


SUPPLIERS = [("R1", survival_1), ("R2", survival_2), ("R3", survival_3)]
for name, survival in SUPPLIERS:
    share = survival(CHECK_TIME)
    print(f"{name}(8000) ≈ {100 * share:.2g} %".replace(".", ","))
area_2_million = SCALE * log(1 + 10**6 / SCALE)
area_2_billion = SCALE * log(1 + 10**9 / SCALE)
print(f"aire sous R2, N = 10⁶ h : {area_2_million:.0f} h")
print(f"aire sous R2, N = 10⁹ h : {area_2_billion:.0f} h")
```

![1. Les trois courbes de survie R₁, R₂, R₃ de 0 à 20 000 h ; à 8 000 h : 37 %, 11 %, 1,2 %. 2. L'aire sous chaque courbe de 0 à N, avec N de 10² à 10⁸ h en échelle logarithmique : R₁ se stabilise à 8 000 h, R₃ à 1 000 h, R₂ grandit sans fin et dépasse 8 000 vers N ≈ 3 millions d'heures](img/calc-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** $R_3$ s'effondre vite, $R_2$ et $R_1$ restent plus haut ; $R_2$ a une longue « queue » qui ne s'écrase presque pas.
- **Panneau 2.** Axe des $N$ en échelle logarithmique : l'aire sous $R_1$ se stabilise à 8 000 h, celle sous $R_3$ à 1 000 h.
- **Divergence.** L'aire sous $R_2$, $1000\,\ln(1 + N/1000)$, monte en ligne droite sans se stabiliser ; elle atteint 8 000 h pour $N = 1000\,(e^8 - 1) \approx 3$ millions d'heures.
- **Interprétation.** Un tel chiffre n'a aucun sens physique : le modèle $R_2$ ne permet pas de calculer un MTBF.

**Décision : on retient le fournisseur 1, avec une durée de vie moyenne de 8 000 h. On écarte le fournisseur 3, et on demande au fournisseur 2 un autre modèle de fiabilité.**

## Exercice 7 — Bras de potence : rond plein ou tube ? (exercice pivot : choix d'une section)

**Difficulté : 5/5**

Dans un atelier, une potence sert à soulever des pièces lourdes : c'est un bras horizontal fixé à un poteau. Ce bras mesure $L = 800$ mm et porte une charge $F = 2\,000$ N à son extrémité.

Le bureau d'études hésite entre trois sections en acier : un rond plein de diamètre 50 mm, un tube de 60 × 5 mm et un tube de 50 × 4 mm. Pour un tube, on donne le diamètre extérieur, puis l'épaisseur. La contrainte ne doit pas dépasser **160 MPa**.

![Bras de potence en console de 800 mm encastré dans un poteau, charge F = 2 000 N au bout ; trois sections au choix : rond plein, diamètre 50 mm, tube de 60 × 5 mm, tube de 50 × 4 mm](img/calc-potence.svg)

1. Découper le disque de rayon $R$ en bandes horizontales : à la hauteur $y$, la bande a pour largeur $2\sqrt{R^2 - y^2}$. Montrer, avec le changement de variable $y = R \sin\theta$, que le moment quadratique du disque vaut

   $$I = \int_{-R}^{R} y^2 \times 2\sqrt{R^2 - y^2}\,\mathrm{d}y = \frac{\pi R^4}{4}$$

2. En déduire le moment quadratique d'un tube de rayons $R$ (extérieur) et $r$ (intérieur).
3. Calculer la contrainte maximale dans chaque section.
4. Quelle section choisir ? Comparer les masses.

**Rappel.** Dans une poutre en flexion, la contrainte normale vaut $\sigma = \dfrac{M\,y}{I}$ : elle est maximale sur la fibre la plus éloignée de l'axe, ici $y = R$. Pour une console de longueur $L$ chargée par $F$ au bout, le moment fléchissant est maximal à l'encastrement. Il vaut $M = F\,L$ (voir le cours [Contraintes normales en flexion : choisir un profilé](../../resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md)).

**Solution**

1. **Changement de variable.** $y = R\sin\theta$ avec $\theta \in \left[-\frac{\pi}{2} \,; \frac{\pi}{2}\right]$ : $\mathrm{d}y = R\cos\theta\,\mathrm{d}\theta$ et $\sqrt{R^2 - y^2} = R\cos\theta$, car $\cos\theta \ge 0$.

   $$I = 2R^4 \int_{-\pi/2}^{\pi/2} \sin^2\theta\,\cos^2\theta\,\mathrm{d}\theta$$

   Or $\sin^2\theta\,\cos^2\theta = \dfrac{\sin^2 2\theta}{4} = \dfrac{1 - \cos 4\theta}{8}$, dont l'intégrale sur un intervalle de longueur $\pi$ vaut $\dfrac{\pi}{8}$.

   $$I = 2R^4 \times \frac{\pi}{8} = \frac{\pi R^4}{4}$$

2. **Tube.** L'intégrale est additive : le tube, c'est le grand disque moins le petit.

   $$I_{\text{tube}} = \frac{\pi\,(R^4 - r^4)}{4}$$

3. **Contraintes**, avec $M = F\,L = 1{,}6 \times 10^6$ N·mm :

   | Section | $I$ (mm⁴) | $\sigma = M\,R / I$ (MPa) |
   |---|---|---|
   | rond plein Ø 50 | 306 796 | 130,4 |
   | tube 60 × 5 | 329 376 | 145,7 |
   | tube 50 × 4 | 154 051 | 259,7 |

4. **Choix.** Le tube 50 × 4 dépasse 160 MPa : refusé. Le rond plein et le tube 60 × 5 conviennent. Les masses sont proportionnelles aux aires des sections : $625\pi \approx 1\,963$ mm² pour le rond plein, $275\pi \approx 864$ mm² pour le tube. **Le tube 60 × 5 tient la charge avec 44 % de la masse du rond plein.**

::: demonstration

**Données.** Un disque de rayon $R$, un tube de rayons $R$ et $r$. $F = 2\,000$ N, $L = 800$ mm, $\sigma = \dfrac{M\,y}{I}$, $M = F\,L$ et $\sigma \le 160$ MPa.

**On cherche.** $I$ pour un disque, puis pour un tube, les trois contraintes et la section la plus légère qui convient.

**Raisonnement.** Démonstration directe : un changement de variable pour le disque, une soustraction pour le tube, puis les nombres.

:::: calcul Le moment quadratique du disque
- [3] On pose $y = R\sin\theta$, donc $\mathrm{d}y = R\cos\theta\,\mathrm{d}\theta$. Les bornes $-R$ et $R$ deviennent $-\dfrac{\pi}{2}$ et $\dfrac{\pi}{2}$.
- [4] Sur cet intervalle, $\cos\theta \ge 0$, donc $\sqrt{R^2 - y^2} = R\cos\theta$ :

  $$I = 2R^4\int_{-\pi/2}^{\pi/2} \sin^2\theta\,\cos^2\theta\,\mathrm{d}\theta$$

- [4] $\sin 2\theta = 2\sin\theta\cos\theta$, puis on transforme le carré du sinus :

  $$\sin^2\theta\,\cos^2\theta = \frac{\sin^2 2\theta}{4} = \frac{1 - \cos 4\theta}{8}$$

- [4] Une primitive est $\dfrac{\theta}{8} - \dfrac{\sin 4\theta}{32}$. Le sinus est nul aux deux bornes, donc l'intégrale vaut $\dfrac{\pi}{8}$.
- [1] On remplace :

  $$I = 2R^4 \times \frac{\pi}{8} = \frac{\pi R^4}{4}$$

::::

**Le tube.** C'est le disque de rayon $R$ privé du disque de rayon $r$ :

$$I_{\text{tube}} = \frac{\pi\,(R^4 - r^4)}{4}$$

**La contrainte.** Elle est maximale en $y = R$, et vaut $\sigma = \dfrac{F\,L\,R}{I}$.

**Application numérique.** $M = 2\,000 \times 800 = 1{,}6 \times 10^6$ N·mm :

- **Rond plein.** $R = 25$ mm, $I \approx 306\,796$ mm⁴ et $\sigma \approx 130{,}4$ MPa.
- **Tube 60 × 5.** $R = 30$ mm, $r = 25$ mm, $I \approx 329\,376$ mm⁴ et $\sigma \approx 145{,}7$ MPa.
- **Tube 50 × 4.** $R = 25$ mm, $r = 21$ mm, $I \approx 154\,051$ mm⁴ et $\sigma \approx 259{,}7$ MPa.
- **Masses.** Elles suivent les aires : $(30^2 - 25^2)/25^2 = 275/625 = 0{,}44$ entre le tube 60 × 5 et le rond plein.

**Conclusion.** Le tube 50 × 4 dépasse 160 MPa : il est refusé. Le tube 60 × 5 convient, avec 145,7 MPa et 44 % de la masse du rond plein.

:::

```python run
from math import pi, sqrt

LOAD = 2000  # N
ARM_LENGTH = 800  # mm
ALLOWED_STRESS = 160  # MPa
STRIP_COUNT = 200_000
SECTIONS = {
    "rond plein Ø 50": (25, 0),
    "tube 60 × 5": (30, 25),
    "tube 50 × 4": (25, 21),
}


def disc_second_moment(radius):
    """Somme des bandes y² × 2√(R² − y²) dy, de −R à R (point milieu)."""
    dy = 2 * radius / STRIP_COUNT
    total = 0.0
    for i in range(STRIP_COUNT):
        y = -radius + (i + 0.5) * dy
        total += y**2 * 2 * sqrt(radius**2 - y**2) * dy
    return total


print(f"disque R = 25, par bandes : {disc_second_moment(25):.0f} mm⁴")
print(f"disque R = 25, π R⁴ / 4 : {pi * 25**4 / 4:.0f} mm⁴")
bending_moment = LOAD * ARM_LENGTH
for name, (outer, inner) in SECTIONS.items():
    inertia = pi * (outer**4 - inner**4) / 4
    stress = bending_moment * outer / inertia
    area = pi * (outer**2 - inner**2)
    verdict = "convient" if stress <= ALLOWED_STRESS else "refusé"
    print(f"{name} : I = {inertia:.0f} mm⁴ ; aire = {area:.0f} mm²")
    print(f"  σ = {stress:.1f} MPa, {verdict}".replace(".", ","))
```

![La fonction h(y) = 2 y² √(25² − y²) pour y de −25 à 25 mm, en milliers de mm³ : nulle au centre et aux bords, maximum ≈ 12,0 en y = ±20,4 ; l'aire sous la courbe vaut I = π × 25⁴ / 4 ≈ 306 796 mm⁴](img/calc-potence-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le poids de chaque bande du rond plein : nul sur l'axe ($y = 0$), maximal vers $y = \pm 20{,}4$ mm, nul au bord où la bande n'a plus de largeur.
- **Aire bleue.** Elle vaut $I = \pi \times 25^4 / 4 \approx 306\,796$ mm⁴.
- **Creux central.** La matière proche de l'axe ne compte presque pas : c'est elle que le tube enlève.
- **Interprétation.** Le tube 60 × 5 place toute sa matière loin de l'axe : moins de matière, mais un moment quadratique plus grand que celui du rond plein.

**Décision : on retient le tube 60 × 5, 56 % plus léger que le rond plein, avec 145,7 MPa pour 160 MPa admis. On refuse le tube 50 × 4.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Karim affirme : « La fonction $\dfrac{1}{\sqrt{t}}$ tend vers 0, donc son aire de 1 à l'infini est finie. » Vrai ou faux ? Dites pourquoi.
2. Écrivez la formule d'intégration par parties.
3. On cherche $\displaystyle\int_0^1 t\,e^{t}\,\mathrm{d}t$.
   - **Question a.** Quel facteur dérivez-vous ?
   - **Question b.** Combien vaut cette intégrale ?
4. Calculez $\displaystyle\int_0^1 2x\,(x^2 + 1)^3\,\mathrm{d}x$ avec $\boldsymbol{u = x^2 + 1}$.
5. Cette question vient du cours sur la formule de Taylor. Écrivez le polynôme d'ordre 2 de $e^x$ en 0.

**Solution**

1. **Faux.** Ici $\boldsymbol{p = \frac{1}{2}}$, et il faut $\boldsymbol{p > 1}$. L'aire jusqu'à $N$ vaut $2\sqrt{N} - 2$, qui grandit sans fin. À revoir : [Intégrales impropres](#integrales-impropres).
2. **$\boldsymbol{\int_a^b u\,v' = \big[u\,v\big]_a^b - \int_a^b u'\,v}$.** À revoir : [Intégration par parties](#integration-par-parties).
3. **On intègre un produit, donc par parties.** À revoir : [Intégration par parties](#integration-par-parties).
   - **Réponse a.** $\boldsymbol{t}$, car sa dérivée est 1.
   - **Réponse b.** $\boldsymbol{\big[t\,e^t\big]_0^1 - \int_0^1 e^t\,\mathrm{d}t = e - (e - 1) = 1}$.
4. **3,75.** Les bornes deviennent 1 et 2 : $\boldsymbol{\int_1^2 u^3\,\mathrm{d}u = \frac{16 - 1}{4}}$. À revoir : [Changement de variable](#changement-de-variable).
5. **$1 + x + \frac{x^2}{2}$.** À revoir : [formule de Taylor](formule-taylor.md).

## L'essentiel

- Un produit : par parties, en dérivant le facteur qui se simplifie :
  - $\boldsymbol{\displaystyle\int_a^b u\,v' = \Big[u\,v\Big]_a^b - \int_a^b u'\,v}$
- Une composée : changement de variable, bornes comprises :
  - $\boldsymbol{\displaystyle\int_a^b f\big(g(x)\big)\,g'(x)\,\mathrm{d}x = \int_{g(a)}^{g(b)} f(u)\,\mathrm{d}u}$
- Une borne infinie : limite quand $N \to +\infty$ :
  - $\boldsymbol{\displaystyle\int_0^{+\infty} e^{-\lambda t}\,\mathrm{d}t = \dfrac{1}{\lambda}}$
  - $\boldsymbol{\displaystyle\int_1^{+\infty} \dfrac{\mathrm{d}t}{t^p}}$ converge seulement si $\boldsymbol{p > 1}$
- Moments quadratiques d'un rectangle et d'un disque :
  - $\boldsymbol{I = \dfrac{b\,h^3}{12} \qquad I = \dfrac{\pi R^4}{4}}$
- Image mentale : on regradue l'axe sans changer l'aire. Une aire sans fin en largeur peut rester finie.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une valeur moyenne | $\frac{1}{b - a}\int_a^b u(t)\,\mathrm{d}t$ | Exercice 1 |
| Intégrer un produit | par parties | Exemple travaillé, exercice 2 |
| Intégrer une composée | $u = g(x)$, changer les bornes | Exercice 2 |
| Calculer un moment quadratique | $I = \int b\,y^2\,\mathrm{d}y = \frac{b\,h^3}{12}$ | Exercice 3 |
| Intégrer un carré de sinus | $\sin^2 a = \frac{1 - \cos 2a}{2}$ ; valeur efficace $\frac{U}{\sqrt{2}}$ | Exercice 4 |
| Intégrer jusqu'à l'infini | $\lim_{N \to +\infty} \int_0^N$ | Les formules |
| Calculer une durée moyenne | par parties sur $[0 \,; N]$, puis $N \to +\infty$ | Exercice 5 |
| Calculer une MTBF | $\int_0^{+\infty} R(t)\,\mathrm{d}t$ | Exercice 6 |
| Valider un modèle de durée de vie | vérifier que l'intégrale converge | Exercice 6 |
| Moment quadratique d'un disque, d'un tube | $y = R\sin\theta$ : $\frac{\pi R^4}{4}$ ; tube $\frac{\pi (R^4 - r^4)}{4}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, *Intégrales*, Exo7](https://exo7.emath.fr/cours/ch_int.pdf) : intégration par parties, changement de variable.
- [*Intégrales impropres*, Exo7, d'après des cours de Luc Rozoy, Bernard Ycart et Raymond Mortini, révisé par Arnaud Bodin](https://exo7.emath.fr/cours/ch_intimp.pdf) : convergence, intégrales de Riemann.

## Vidéos et liens

- [Vidéo — Exo7 (Université de Lille) : Intégrales, partie 1 : l'intégrale de Riemann](https://pod.univ-lille.fr/exo7/integrales/video/1012-integrales-partie-1-lintegrale-de-riemann/)
- [Vidéo — Exo7 (Université de Lille) : Intégrales, partie 4 : intégration par parties, changement de variable](https://pod.univ-lille.fr/exo7/integrales/video/1015-integrales-partie-4-integration-par-parties-changement-de-variable/)
- [YouTube — intégration par parties](https://www.youtube.com/results?search_query=int%C3%A9gration+par+parties+cours)
- [YouTube — changement de variable dans une intégrale](https://www.youtube.com/results?search_query=changement+de+variable+int%C3%A9grale+cours)
- [YouTube — intégrales impropres et convergence](https://www.youtube.com/results?search_query=int%C3%A9grale+impropre+convergence+cours)
- [YouTube — moment quadratique d'une section](https://www.youtube.com/results?search_query=moment+quadratique+section+rectangulaire+bh3%2F12)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
