---
id: Timmy-MAT-LIN-INTE-001
titre: Intégrales : de la vitesse à la distance, de la puissance à l'énergie
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, intégrale, primitive, aire, valeur moyenne, énergie]
metiers: [Méthodes, Maintenance, Conception mécanique et calcul]
ordre: 7
resume: L'intégrale additionne une grandeur qui varie : c'est l'aire sous la courbe, limite d'une somme de rectangles. Elle fait le chemin inverse de la dérivée, de la vitesse à la distance et de la puissance à l'énergie.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [dérivation](derivation-vitesse.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [dérivées et différentielles (F111)](derivees-differentielles.md), [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2), [équations différentielles](equations-differentielles.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · primitives, équations différentielles y′ = f ; calcul intégral : intégrale d'une fonction continue positive comme aire sous la courbe, théorème fondamental, linéarité, positivité, relation de Chasles, valeur moyenne, intégration par parties ; méthode des rectangles (algorithmique)

**À la fin de ce cours, vous saurez :**

- lire une aire sous une courbe et l'approcher par des rectangles (exemple travaillé, exercice 1) ;
- calculer une intégrale avec une primitive (exercices 1, 2 et 4) ;
- distinguer un déplacement d'une distance (exercice 3) ;
- intégrer un produit par parties (exercice 5) ;
- trouver une énergie, une moyenne ou un travail (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Additionner ce qui varie

Votre compteur de vélo est cassé pour les kilomètres, mais il affiche encore la vitesse. Vous la notez toutes les minutes. Le soir, vous pouvez retrouver la distance : chaque minute, vous avez avancé d'environ « vitesse × 1 minute ». Il reste à tout additionner. L'intégrale fait cela, avec des tranches de temps aussi fines qu'on veut.
<!-- zone-niveau additionner-ce-qui-varie : Seconde → Terminale -->
::: niveau Seconde
Un plateau roule à 20 m/min pendant 10 min. La distance parcourue vaut :

$$d = v \times t = 20 \times 10 = 200 \text{ m}$$

Sur le graphique de la vitesse en fonction du temps, c'est l'**aire d'un rectangle** de hauteur 20 et de largeur 10. Une presse de 15 kW qui tourne 8 s consomme de même :

$$E = P \times t = 15 \times 8 = 120 \text{ kJ}$$

Quand la vitesse change, on fait trois gestes :

- **Découper** le temps en tranches très fines : dans chacune, la vitesse change à peine.
- **Multiplier** : vitesse × durée de la tranche donne l'aire d'un petit rectangle.
- **Additionner** toutes ces aires : on obtient l'**aire sous la courbe**, c'est-à-dire la distance.
:::

::: niveau Première
À vitesse constante, la distance est l'aire du rectangle sous la courbe de la vitesse : $20 \times 10 = 200$ m. À puissance constante, l'énergie aussi : $15 \times 8 = 120$ kJ.

Quand la vitesse $v(t)$ varie sur $[a \,; b]$, on découpe cet intervalle en $n$ tranches de même largeur $h$. Dans chaque tranche, la vitesse est presque constante, d'où un petit rectangle :

$$d \approx h \times v(t_1) + h \times v(t_2) + \dots + h \times v(t_n)$$

Cette somme approche l'**aire sous la courbe** ; plus $n$ est grand, meilleure est l'approximation.
:::

::: niveau Terminale
Un plateau roule à 20 m/min pendant 10 min : il parcourt $20 \times 10 = 200$ m. Sur la courbe représentative de la vitesse, ce produit est l'**aire du rectangle** de hauteur 20 et de largeur 10. Une presse qui absorbe 15 kW pendant 8 s consomme $15 \times 8 = 120$ kJ : encore un rectangle.

Mais à l'atelier, la vitesse et la puissance changent sans cesse : on ne peut plus multiplier « une » vitesse par la durée. L'idée de l'intégrale tient en trois gestes :

- **Découper.** On partage la durée en tranches si fines que, dans chacune, la vitesse est presque constante.
- **Multiplier.** Dans chaque tranche, vitesse × durée donne un petit rectangle.
- **Additionner.** La somme de toutes les tranches est l'**aire sous la courbe**.
:::

::: facile
Un plateau roule à 20 m/min pendant 10 min.
Il parcourt $20 \times 10 = 200$ m.
Sur le graphique, c'est l'aire d'un rectangle.
Souvent, la vitesse change tout le temps.
On coupe le temps en tranches très fines.
On additionne les petits rectangles.
On obtient l'**aire sous la courbe**.
:::

## Plus les tranches sont fines, plus c'est exact

<!-- zone-niveau definition-integrale : Seconde → Terminale -->
::: niveau Seconde
Avec 2 rectangles, l'erreur se voit : des coins dépassent de la courbe, d'autres manquent. Avec 5 rectangles, l'erreur diminue ; avec 20, on ne la voit plus. Les sommes se rapprochent de l'**aire exacte** sous la courbe.

Pour une fonction $f$ positive sur $[a \,; b]$, cette aire est celle du domaine limité par la courbe de $f$, l'axe des abscisses et les droites verticales d'équations $x = a$ et $x = b$. En terminale, on l'appelle l'**intégrale** de $f$ et on la note :

$$\int_a^b f(x)\,\mathrm{d}x$$

:::

::: niveau Première
Avec 2, puis 5, puis 20 rectangles, l'erreur diminue : les sommes des aires des rectangles se rapprochent d'une valeur, comme une suite qui converge. Cette valeur est l'**aire exacte**, en unités d'aire, sous la courbe.

Pour $f$ continue et positive sur $[a \,; b]$, c'est l'aire du domaine entre la courbe, l'axe des abscisses et les droites d'équations $x = a$ et $x = b$. On l'appelle l'**intégrale** de $f$ de $a$ à $b$ :

$$\int_a^b f(x)\,\mathrm{d}x$$

Le signe $\int$ est un S allongé, pour « somme ».
:::

::: niveau Terminale
Avec 2 rectangles, on fait une erreur visible : les coins des rectangles débordent ou manquent. Avec 5, l'erreur diminue ; avec 20, on ne la voit plus. L'**intégrale** est la valeur vers laquelle tend la somme quand le nombre de tranches devient infini.

En terminale, on prend une fonction $f$ **continue et positive** sur $[a \,; b]$. Son intégrale est l'**aire**, en unités d'aire, du domaine sous la courbe. Ce domaine est limité par l'axe des abscisses et les droites d'équations $x = a$ et $x = b$. On la note :

$$\int_a^b f(x)\,\mathrm{d}x$$

Le signe $\int$ est un S allongé, pour « somme » ; $f(x)\,\mathrm{d}x$ rappelle un rectangle de hauteur $f(x)$ et de largeur minuscule $\mathrm{d}x$.
:::

::: facile
Avec des tranches larges, on fait une erreur.
Avec des tranches fines, l'erreur devient petite.
L'**intégrale** est l'aire exacte sous la courbe.
On l'écrit $\int_a^b f(x)\,\mathrm{d}x$.
Le signe $\int$ est un S, comme « somme ».
:::

## Intégrer, c'est dériver à l'envers

<!-- zone-niveau integrer-deriver-envers : Seconde → Terminale -->
::: niveau Seconde
Si l'on connaît la distance et la durée, on trouve la vitesse moyenne en divisant :

$$v = \frac{d}{t} = \frac{200}{10} = 20 \text{ m/min}$$

L'intégrale fait le **chemin inverse** : en additionnant vitesse × durée, tranche après tranche, on retrouve la distance. Parfois, on connaît la position $F(t)$ du plateau à chaque instant. S'il avance sans jamais reculer, la distance parcourue entre les instants $a$ et $b$ vaut $F(b) - F(a)$. On n'a plus besoin des rectangles.
:::

::: niveau Première
Dériver la position donne la vitesse : $F'(t) = v(t)$. Intégrer fait le **chemin inverse** : en additionnant la vitesse instant après instant, on retrouve la distance parcourue.

Le **théorème fondamental**, vu en terminale, évite d'additionner une infinité de rectangles. Il suffit de trouver une fonction $F$ dont la dérivée est $f$, appelée **primitive** de $f$. Si $F' = f$, alors :

$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$$

:::

::: niveau Terminale
Dériver faisait **descendre** : de la position à la vitesse. Intégrer fait **remonter** : en additionnant la vitesse instant après instant, on retrouve la distance parcourue. Ce lien est le **théorème fondamental**. Il évite d'additionner une infinité de rectangles : il suffit de trouver une **primitive** de $f$, une fonction $F$ dont la dérivée est $f$.
:::

```mermaid
flowchart TB
    V["Grandeur qui varie :<br/>vitesse, puissance"] --> R["Découper en tranches :<br/>rectangles"]
    R --> S["Additionner :<br/>somme des aires"]
    S --> I["Tranches infiniment fines :<br/>l'intégrale"]
    I --> F["Calcul exact :<br/>F(b) − F(a), avec F′ = f"]
```

> **À retenir** : l'intégrale **additionne une grandeur qui varie**. C'est l'aire sous la courbe. Distance = intégrale de la vitesse, énergie = intégrale de la puissance. On la calcule avec une primitive, la fonction dont la dérivée est celle qu'on intègre.

::: facile
Dériver : on passe de la position à la vitesse.
Intégrer : on passe de la vitesse à la position.
Intégrer, c'est donc dériver à l'envers.
On cherche une fonction $F$ dont la dérivée est $f$.
Cette fonction $F$ s'appelle une **primitive**.
:::

# Les formules

## Approfondissement : l'intégrale comme limite d'une somme

On découpe $[a \,; b]$ en $n$ tranches de largeur $h = \frac{b - a}{n}$, et on prend la hauteur au milieu $m_i$ de chaque tranche :

$$S_n = h \times \big(f(m_1) + f(m_2) + \dots + f(m_n)\big)$$

$$\int_a^b f(x)\,\mathrm{d}x = \lim_{n \to \infty} S_n$$

**Ce que cela représente.**

- **Données.** La vitesse $v(t) = 6t - 0{,}3t^2$ sur $[0 \,; 10]$, découpée en 2, 5 puis 20 rectangles.
- **Méthode.** Avec 2 rectangles de largeur 5, on prend les hauteurs au milieu : $v(2{,}5) = 13{,}125$ et $v(7{,}5) = 28{,}125$.
- **Résultat.** $S_2 = 5 \times (13{,}125 + 28{,}125) = 206{,}25$, puis $S_5 = 201$ et $S_{20} \approx 200{,}06$.
- **Interprétation.** Les sommes se rapprochent de **200**, l'aire exacte sous la courbe.

![La vitesse v(t) = 6t − 0,3t² sur [0 ; 10] découpée en 2, 5 et 20 rectangles : les sommes valent 206,25, puis 201, puis 200,06, et se rapprochent de l'aire exacte 200](img/integ-rectangles.svg)

::: demonstration Les sommes de rectangles tendent vers l'intégrale

**Données.** Une fonction $f$ continue, positive et croissante sur $[a \,; b]$, l'aire $I = \int_a^b f(x)\,\mathrm{d}x$ et les points $x_i = a + i\,h$, avec $h = \frac{b - a}{n}$.

**On cherche.** Pourquoi $S_n$ tend vers $I$ quand $n$ tend vers l'infini.

**Raisonnement.** Démonstration directe : on encadre l'aire et la somme $S_n$ entre deux sommes de rectangles, puis on montre que l'écart tend vers 0.

**Étape 1, encadrer chaque tranche.** Sur $[x_{i-1} \,; x_i]$, la fonction croît, donc $f(x_{i-1}) \le f(x) \le f(x_i)$ pour tout $x$ de la tranche. Le milieu $m_i$ est dans la tranche, donc aussi :

$$f(x_{i-1}) \le f(m_i) \le f(x_i)$$

**Étape 2, encadrer l'aire.** L'aire de la tranche est comprise entre deux rectangles de largeur $h$ : celui du dessous, de hauteur $f(x_{i-1})$, et celui du dessus, de hauteur $f(x_i)$. On note $s_n$ la somme des $n$ rectangles du dessous et $T_n$ celle des $n$ rectangles du dessus :

$$s_n = h \times \big(f(x_0) + f(x_1) + \dots + f(x_{n-1})\big)$$

et

$$T_n = h \times \big(f(x_1) + f(x_2) + \dots + f(x_n)\big)$$

L'aire totale $I$ est la somme des aires des tranches, donc :

$$s_n \le I \le T_n$$

**Étape 3, encadrer la somme.** On multiplie l'encadrement de l'étape 1 par $h > 0$, ce qui garde le sens des inégalités, puis on additionne les $n$ tranches :

$$s_n \le S_n \le T_n$$

**Étape 4, mesurer l'écart.** $I$ et $S_n$ sont dans le même intervalle $[s_n \,; T_n]$, donc leur écart est au plus sa longueur.

:::: calcul La longueur de l'intervalle [s_n ; T_n]
- [3] On écrit la différence des deux sommes, en mettant $h$ en facteur :

  $$T_n - s_n = h \times \big(f(x_1) + \dots + f(x_n) - f(x_0) - \dots - f(x_{n-1})\big)$$

- [4] Les termes $f(x_1)$, …, $f(x_{n-1})$ sont dans les deux sommes : ils s'annulent deux à deux. Il reste le dernier terme de $T_n$ et le premier de $s_n$ :

  $$T_n - s_n = h\big(f(x_n) - f(x_0)\big)$$

- [4] On remplace $x_0 = a$, $x_n = b$ et $h = \dfrac{b - a}{n}$ :

  $$T_n - s_n = \frac{(b - a)\big(f(b) - f(a)\big)}{n}$$

- [3] Les nombres $I$ et $S_n$ sont tous deux dans l'intervalle $[s_n \,; T_n]$ : leur écart est au plus la longueur $T_n - s_n$ de cet intervalle.
- [1] L'écart entre la somme et l'intégrale est majoré :

  $$\lvert S_n - I \rvert \le \frac{(b - a)\big(f(b) - f(a)\big)}{n}$$

::::

Le numérateur ne dépend pas de $n$, donc cette borne tend vers 0 quand $n$ tend vers l'infini. Par le théorème des gendarmes, $\lvert S_n - I \rvert$ tend vers 0.

**Étape 5, l'exemple.** La vitesse $v(t) = 6t - 0{,}3t^2 = t\,(6 - 0{,}3t)$ est positive sur $[0 \,; 10]$, et elle y croît, car $v'(t) = 6 - 0{,}6t \ge 0$ pour $t \le 10$. On a $v(0) = 0$ et $v(10) = 60 - 30 = 30$, donc la borne vaut :

$$\frac{(10 - 0) \times (30 - 0)}{n} = \frac{300}{n}$$

Pour $n = 20$, elle garantit un écart d'au plus 15 ; la somme calculée fait bien mieux : $S_{20} \approx 200{,}06$, à 0,06 de 200.

**Conclusion.** Pour $f$ continue, positive et croissante, $S_n$ tend vers $I$. Pour une fonction décroissante, on échange les deux rectangles. Pour une fonction seulement continue, la preuve utilise la continuité uniforme (théorème de Heine) : c'est un résultat d'université.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, proposition 1.3.2, proposition 2.2.2 et théorème 2.1.1](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) · [Programme de spécialité mathématiques de terminale, Éduscol, calcul intégral et méthode des rectangles](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

## Le théorème fondamental

Si $f$ est continue sur $[a \,; b]$ et si $F$ est une primitive de $f$ sur cet intervalle, c'est-à-dire $F' = f$ :

$$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$$

On écrit souvent $\big[F(x)\big]_a^b$ pour $F(b) - F(a)$.

**Ce que cela représente.**

- **Données.** $A(x)$ est l'aire sous la courbe de $a$ jusqu'à $x$.
- **Méthode.** Quand $x$ avance de $h$, l'aire gagne une bande presque rectangulaire de hauteur $f(x)$ et de largeur $h$ (dessin) :

  $$A(x + h) - A(x) \approx f(x) \times h$$

- **Résultat.** Le taux de variation de l'aire tend vers la hauteur : $A'(x) = f(x)$.
- **Interprétation.** **La dérivée de l'aire est la courbe elle-même** : l'aire est une primitive de $f$, d'où la formule.

![L'aire A(x) sous la courbe f de a à x ; quand x avance de h, l'aire gagne une bande de hauteur f(x) et de largeur h : A(x + h) − A(x) ≈ f(x) × h, donc A′(x) = f(x)](img/integ-fondamental.svg)

::: demonstration Le théorème fondamental

**Données.** Une fonction $f$ continue, positive et croissante sur $[a \,; b]$, l'aire $A(x) = \int_a^x f(t)\,\mathrm{d}t$ et une primitive $F$ de $f$.

**On cherche.** Pourquoi $\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$.

**Raisonnement.** Démonstration directe : on montre d'abord que $A$ est une primitive de $f$ (démonstration du programme de terminale), puis on compare $A$ et $F$.

**Étape 1, encadrer la bande.** Soit $x$ dans $[a \,; b[$ et $h > 0$ tel que $x + h \le b$. La différence $A(x + h) - A(x)$ est l'aire de la bande comprise entre $x$ et $x + h$.

Sur cette bande, la fonction croît, donc $f(x) \le f(t) \le f(x + h)$ pour tout $t$ de $[x \,; x + h]$. La bande contient le rectangle de largeur $h$ et de hauteur $f(x)$. Elle est contenue dans celui de hauteur $f(x + h)$ :

$$h\,f(x) \le A(x + h) - A(x) \le h\,f(x + h)$$

**Étape 2, diviser par la largeur.** On divise par $h > 0$, ce qui garde le sens des inégalités :

$$f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h)$$

**Étape 3, faire tendre $h$ vers 0.** La fonction $f$ est continue en $x$, donc $f(x + h)$ tend vers $f(x)$ quand $h$ tend vers 0. Le taux de variation est coincé entre $f(x)$ et $f(x + h)$ : par le théorème des gendarmes, il tend vers $f(x)$.

**Étape 4, le cas $h < 0$.** Pour $x$ dans $]a \,; b]$ et $x + h \ge a$, le même raisonnement sur la bande $[x + h \,; x]$ donne l'encadrement suivant, donc la même limite :

$$f(x + h) \le \frac{A(x + h) - A(x)}{h} \le f(x)$$

Ainsi $A$ est dérivable sur $[a \,; b]$ (à droite en $a$, à gauche en $b$) et :

$$A'(x) = f(x)$$

**Étape 5, comparer les deux primitives.** $A$ et $F$ ont la même dérivée $f$, donc $(F - A)' = 0$ sur l'intervalle $[a \,; b]$. Une fonction de dérivée nulle sur un intervalle est constante : il existe un réel $C$ tel que $F = A + C$.

**Étape 6, conclure le calcul.** On évalue $F$ en $b$ et en $a$.

:::: calcul De F(b) − F(a) à l'intégrale
- [3] On écrit $F$ en $b$ et en $a$ avec la relation $F = A + C$ :

  $$F(b) - F(a) = \big(A(b) + C\big) - \big(A(a) + C\big)$$

- [4] Les constantes s'annulent :

  $$F(b) - F(a) = A(b) - A(a)$$

- [4] L'aire de $a$ à $a$ est nulle, donc $A(a) = 0$ ; et $A(b)$ est l'aire de $a$ à $b$, c'est-à-dire l'intégrale :

  $$A(b) - A(a) = \int_a^b f(x)\,\mathrm{d}x$$

- [1] Le théorème fondamental :

  $$\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)$$

::::

**Conclusion.** Pour $f$ continue, positive et croissante, l'intégrale vaut $F(b) - F(a)$ pour toute primitive $F$.

- **Fonction continue et positive.** Le programme de terminale admet que $A$ est une primitive de $f$ ; l'étape 6 conclut de la même façon.
- **Fonction continue de signe quelconque.** Le programme admet qu'elle a des primitives et **définit** l'intégrale par $F(b) - F(a)$.

**Source.** [Programme de spécialité mathématiques de terminale, Éduscol, calcul intégral, démonstration « fonction positive croissante »](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) · [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, corollaire 2.3.1, proposition 2.3.3 et théorème 2.3.1](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf)

:::

## Les primitives à connaître

On les retrouve en lisant le tableau des dérivées à l'envers, et on vérifie toujours en dérivant.

| Fonction $f$ | Une primitive $F$ | Vérification |
|---|---|---|
| $k$ (constante) | $k\,x$ | $(kx)' = k$ |
| $x^n$ ($n \neq -1$) | $\dfrac{x^{n+1}}{n+1}$ | on abaisse $n + 1$ et on divise : $x^n$ |
| $\dfrac{1}{x}$ ($x > 0$) | $\ln x$ | |
| $e^{k t}$ ($k \neq 0$) | $\dfrac{e^{k t}}{k}$ | $\left(\frac{e^{kt}}{k}\right)' = e^{kt}$ |
| $\cos t$ | $\sin t$ | |
| $\sin t$ | $-\cos t$ | |

L'intégrale est **linéaire**, et elle se découpe (relation de Chasles) :

$$\int_a^b \big(\alpha f + \beta g\big) = \alpha \int_a^b f + \beta \int_a^b g$$

$$\int_a^b f = \int_a^c f + \int_c^b f$$

::: demonstration Les primitives du tableau

**Données.** Les fonctions du tableau, chacune sur un intervalle où elle est définie, avec $n$ entier relatif, $n \neq -1$ (et $x \neq 0$ si $n < 0$), et $k$ réel non nul.

**On cherche.** Pourquoi chaque fonction $F$ du tableau est une primitive de $f$.

**Raisonnement.** Démonstration directe : par définition, $F$ est une primitive de $f$ quand $F' = f$ ; on dérive donc chaque $F$.

**Étape 1, la puissance.**

:::: calcul La dérivée de x^(n+1) / (n+1)
- [4] La dérivée d'une puissance est $(x^p)' = p\,x^{p-1}$ ; avec $p = n + 1$, elle donne $(x^{n+1})' = (n+1)\,x^{n}$.
- [3] Le nombre $\dfrac{1}{n+1}$ existe, car $n \neq -1$ ; c'est un facteur constant, qui reste devant la dérivée :

  $$\left(\frac{x^{n+1}}{n+1}\right)' = \frac{(n+1)\,x^{n}}{n+1}$$

- [4] On simplifie par $n + 1$, qui n'est pas nul :

  $$\frac{(n+1)\,x^{n}}{n+1} = x^n$$

- [1] La primitive de la puissance :

  $$\left(\frac{x^{n+1}}{n+1}\right)' = x^n$$

::::

**Étape 2, l'exponentielle.**

:::: calcul La dérivée de e^(kt) / k
- [4] La dérivée de $e^{u}$ est $u'\,e^{u}$ ; avec $u(t) = kt$ et $u'(t) = k$, elle donne $(e^{kt})' = k\,e^{kt}$.
- [3] Le nombre $\dfrac{1}{k}$ existe, car $k \neq 0$ ; c'est un facteur constant, qui reste devant la dérivée :

  $$\left(\frac{e^{kt}}{k}\right)' = \frac{k\,e^{kt}}{k}$$

- [4] On simplifie par $k$, qui n'est pas nul :

  $$\frac{k\,e^{kt}}{k} = e^{kt}$$

- [1] La primitive de l'exponentielle :

  $$\left(\frac{e^{kt}}{k}\right)' = e^{kt}$$

::::

**Étape 3, les autres lignes.** Les dérivées du cours donnent $(k\,x)' = k$, $(\ln x)' = \frac{1}{x}$ pour $x > 0$, $(\sin t)' = \cos t$, et $(-\cos t)' = -(-\sin t) = \sin t$.

**Conclusion.** Chaque fonction $F$ du tableau vérifie $F' = f$ : c'est une primitive de $f$. Toute autre primitive s'en déduit en ajoutant une constante.

**Source.** [Programme de spécialité mathématiques de terminale, Éduscol, primitives des fonctions de référence](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) · [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, définition 2.3.1 et proposition 2.3.3](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf)

:::

::: demonstration Linéarité et relation de Chasles

**Données.** Deux fonctions $f$ et $g$ continues sur un intervalle qui contient $a$, $b$ et $c$. Leurs primitives sont $F$ et $G$ ; $\alpha$ et $\beta$ sont deux réels.

**On cherche.** Pourquoi l'intégrale est linéaire et se découpe en $c$.

**Raisonnement.** Démonstration directe : on écrit chaque intégrale avec une primitive, par le théorème fondamental.

**Étape 1, la linéarité.**

:::: calcul Une primitive de αf + βg
- [3] La dérivée d'une somme est la somme des dérivées, et un facteur constant sort de la dérivée :

  $$(\alpha F + \beta G)' = \alpha F' + \beta G' = \alpha f + \beta g$$

- [4] Donc $\alpha F + \beta G$ est une primitive de $\alpha f + \beta g$ ; par le théorème fondamental, on l'évalue en $b$ et en $a$ :

  $$\int_a^b (\alpha f + \beta g) = \big(\alpha F(b) + \beta G(b)\big) - \big(\alpha F(a) + \beta G(a)\big)$$

- [4] On regroupe les termes en $\alpha$ et les termes en $\beta$ :

  $$\int_a^b (\alpha f + \beta g) = \alpha\big(F(b) - F(a)\big) + \beta\big(G(b) - G(a)\big)$$

- [4] Par le théorème fondamental, $F(b) - F(a) = \int_a^b f$ et $G(b) - G(a) = \int_a^b g$.
- [1] La linéarité de l'intégrale :

  $$\int_a^b (\alpha f + \beta g) = \alpha \int_a^b f + \beta \int_a^b g$$

::::

**Étape 2, la relation de Chasles.** Par le théorème fondamental, $\int_a^b f = F(b) - F(a)$. On ajoute et on retranche $F(c)$ :

$$F(b) - F(a) = \big(F(c) - F(a)\big) + \big(F(b) - F(c)\big)$$

Chaque parenthèse est une intégrale, par le théorème fondamental :

$$\int_a^b f = \int_a^c f + \int_c^b f$$

**Conclusion.** L'intégrale est linéaire, et elle se découpe en tout point $c$ : ce sont deux conséquences directes du théorème fondamental.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, propositions 2.2.3 et 2.2.4](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) · [Programme de spécialité mathématiques de terminale, Éduscol, linéarité et relation de Chasles](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

## La valeur moyenne

La valeur moyenne de $f$ sur $[a \,; b]$ est la hauteur du rectangle qui a la même aire :

$$\mu = \frac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x$$

**Ce que cela représente.**

- **Données.** Le plateau parcourt 200 m en 10 min.
- **Méthode.** On divise l'aire par la largeur de l'intervalle : $\mu = 200 / 10$.
- **Résultat.** $\mu = 20$ m/min.
- **Interprétation.** Le rectangle de hauteur 20 a la même aire que la zone sous la courbe. Ce qui dépasse au-dessus du rectangle compense ce qui manque en dessous (dessin de l'exemple travaillé).

::: demonstration La valeur moyenne

**Données.** Une fonction $f$ continue sur $[a \,; b]$, avec $a < b$. On admet qu'elle y atteint un minimum $m$ et un maximum $M$.

**On cherche.** Pourquoi le rectangle de hauteur $\mu$ a la même aire, et pourquoi $\mu$ est une valeur prise par $f$.

**Raisonnement.** Démonstration directe : on multiplie la définition par la largeur, puis on intègre l'encadrement $m \le f \le M$.

**Étape 1, la même aire.** On multiplie la définition de $\mu$ par $b - a$ :

$$\mu\,(b - a) = \int_a^b f(x)\,\mathrm{d}x$$

Quand $f$ est positive, $\mu$ l'est aussi : à gauche, on lit l'aire du rectangle de hauteur $\mu$ et de largeur $b - a$, à droite l'aire sous la courbe.

**Étape 2, encadrer la moyenne.**

:::: calcul De m ≤ f ≤ M à m ≤ μ ≤ M
- [3] On intègre l'encadrement $m \le f(x) \le M$ de $a$ à $b$ ; l'intégration des inégalités (positivité de l'intégrale) garde l'ordre, car $a < b$ :

  $$\int_a^b m\,\mathrm{d}x \le \int_a^b f(x)\,\mathrm{d}x \le \int_a^b M\,\mathrm{d}x$$

- [4] Une primitive de la constante $m$ est $x \mapsto m\,x$, donc $\int_a^b m\,\mathrm{d}x = m\,b - m\,a = m\,(b - a)$ ; de même pour $M$ :

  $$m\,(b - a) \le \int_a^b f(x)\,\mathrm{d}x \le M\,(b - a)$$

- [4] On divise par $b - a$, qui est strictement positif :

  $$m \le \frac{1}{b - a}\int_a^b f(x)\,\mathrm{d}x \le M$$

- [1] La moyenne est encadrée par le minimum et le maximum :

  $$m \le \mu \le M$$

::::

**Étape 3, une valeur atteinte.** La fonction $f$ est continue sur $[a \,; b]$ et prend les valeurs $m$ et $M$, en deux points de cet intervalle. Le réel $\mu$ est compris entre $m$ et $M$. Le théorème des valeurs intermédiaires donne donc un réel $c$ de $[a \,; b]$ tel que $f(c) = \mu$.

**Conclusion.** La valeur moyenne est la hauteur du rectangle de même aire. Elle est comprise entre le minimum et le maximum, et la fonction l'atteint au moins une fois.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, définition 2.2.1, corollaire 2.2.1 et proposition 2.2.9](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) · [Programme de spécialité mathématiques de terminale, Éduscol, positivité et intégration des inégalités, valeur moyenne d'une fonction](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

## Aire au-dessus et en dessous de l'axe

Là où $f$ est négative, l'intégrale compte l'aire **en négatif**. Pour une vitesse, l'intégrale donne alors le **déplacement** (les reculs se retranchent) ; pour la **distance** parcourue, on intègre $|v|$, en découpant aux changements de signe (exercice 3).

::: demonstration L'aire comptée en négatif

**Données.** Une fonction $f$ continue et négative sur $[a \,; b]$, et l'aire $\mathcal{A}$ du domaine compris entre la courbe, l'axe des abscisses et les droites $x = a$ et $x = b$.

**On cherche.** Pourquoi $\int_a^b f(x)\,\mathrm{d}x = -\mathcal{A}$.

**Raisonnement.** Démonstration directe : on passe à la fonction $-f$, qui est positive, puis on utilise la linéarité.

**Étape 1, la fonction symétrique.** La fonction $f$ est négative, donc $-f$ est positive ; elle est continue comme $f$. Sa courbe est la symétrique de celle de $f$ par rapport à l'axe des abscisses, donc le domaine sous sa courbe a la même aire :

$$\int_a^b \big(-f(x)\big)\,\mathrm{d}x = \mathcal{A}$$

**Étape 2, la linéarité.**

:::: calcul De l'aire de −f à l'intégrale de f
- [3] On écrit $f$ comme $-1$ fois la fonction $-f$ :

  $$\int_a^b f(x)\,\mathrm{d}x = \int_a^b (-1)\big(-f(x)\big)\,\mathrm{d}x$$

- [4] La linéarité fait sortir le facteur constant $-1$ :

  $$\int_a^b (-1)\big(-f(x)\big)\,\mathrm{d}x = -\int_a^b \big(-f(x)\big)\,\mathrm{d}x$$

- [4] On remplace par l'aire trouvée à l'étape 1 :

  $$-\int_a^b \big(-f(x)\big)\,\mathrm{d}x = -\mathcal{A}$$

- [1] L'intégrale d'une fonction négative :

  $$\int_a^b f(x)\,\mathrm{d}x = -\mathcal{A}$$

::::

**Étape 3, un changement de signe.** Si $f$ change de signe en $c$, la relation de Chasles découpe l'intégrale en $c$. Chaque morceau compte son aire avec le signe de $f$ : les aires sous l'axe se retranchent.

**Conclusion.** Là où $f$ est négative, l'intégrale vaut l'opposé de l'aire ; pour une vitesse, elle donne le déplacement, et la distance demande d'intégrer $\lvert v \rvert$.

**Source.** [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009, propositions 2.2.3 et 2.2.4](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) · [Programme de spécialité mathématiques de terminale, Éduscol, intégrale d'une fonction continue de signe quelconque](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

## L'intégration par parties

Elle sert à intégrer un **produit**, quand l'un des facteurs devient plus simple en le dérivant :

$$\int_a^b u(x)\,v'(x)\,\mathrm{d}x = \big[u(x)\,v(x)\big]_a^b - \int_a^b u'(x)\,v(x)\,\mathrm{d}x$$

- $u$ : le facteur que l'on dérive, souvent $x$ ou $t$ ;
- $v'$ : le facteur dont on connaît une primitive $v$ ;
- $u$ et $v$ sont dérivables, et leurs dérivées sont continues.

**Ce que cela représente.**

- **Données.** On cherche $\int_0^1 x\,e^{x}\,\mathrm{d}x$. On prend $u = x$ et $v' = e^x$, donc $u' = 1$ et $v = e^x$.
- **Résultat.** $\int_0^1 x\,e^{x}\,\mathrm{d}x = \big[x\,e^x\big]_0^1 - \int_0^1 e^x\,\mathrm{d}x = e - (e - 1) = 1$.
- **Interprétation.** Le facteur $x$ a disparu de la seconde intégrale : elle se calcule avec le tableau des primitives.

::: demonstration L'intégration par parties

**Données.** Deux fonctions $u$ et $v$ dérivables sur $[a \,; b]$, dont les dérivées sont continues.

**On cherche.** Le lien entre l'intégrale de $u\,v'$ et celle de $u'\,v$.

**Raisonnement.** Démonstration directe : on intègre la dérivée d'un produit.

:::: calcul De la dérivée du produit à la formule
- [3] La dérivée d'un produit est $(u\,v)' = u'\,v + u\,v'$. On isole le terme cherché :

  $$u\,v' = (u\,v)' - u'\,v$$

- [4] On intègre de $a$ à $b$, avec la linéarité :

  $$\int_a^b u\,v' = \int_a^b (u\,v)' - \int_a^b u'\,v$$

- [1] Le produit $u\,v$ est une primitive de $(u\,v)'$, donc le théorème fondamental donne :

  $$\int_a^b u\,v' = \big[u\,v\big]_a^b - \int_a^b u'\,v$$

::::

**Conclusion.** Intégrer $u\,v'$ revient à calculer $u\,v$ aux deux bornes, puis à intégrer $u'\,v$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Calcul intégral »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) · [Programme de spécialité mathématiques de terminale, Éduscol, intégration par parties](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf)

:::

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\int_a^b$ | somme de $a$ à $b$ | de $t = 0$ à $t = 10$ min |
| $f(x)\,\mathrm{d}x$ | un rectangle : valeur × tranche | vitesse × petite durée |
| $F$ | primitive : $F' = f$ | la position, quand $f$ est la vitesse |
| $F(b) - F(a)$ | le résultat de la somme | distance parcourue, énergie consommée |
| $\mu$ | valeur moyenne | vitesse moyenne, puissance moyenne |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dérivation :<br/>descendre"] --> I["Intégration :<br/>remonter"]
    E["Exponentielle"] --> I
    I --> C["Calcul intégral (F211) :<br/>par parties, impropres"]
    I --> P["Plusieurs variables (F311) :<br/>volumes"]
    I --> A["Courbes (F411) :<br/>longueur d'arc"]
    I --> Q["Équations<br/>différentielles"]
```

La [dérivation](derivation-vitesse.md) donnait la vitesse à partir de la position ; l'intégrale fait le chemin inverse. Elle s'applique aussi à l'[exponentielle](exponentielle-logarithme.md), indispensable pour les énergies de démarrage et les refroidissements.

Au BUT, trois cours s'en servent :

- le [calcul intégral (F211)](calcul-integral.md) ajoute des techniques, et des intégrales sur un intervalle infini pour la fiabilité ;
- les [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md) passent de l'aire sous une courbe au **volume sous une surface** ;
- les [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) additionnent de petits morceaux d'arc pour mesurer une trajectoire d'outil.

# Exemple travaillé

**La distance parcourue par un plateau.** La vitesse d'un plateau de convoyeur, en m/min, est $v(t) = 6t - 0{,}3t^2$ pendant 10 minutes. Quelle distance parcourt-il ?

**Étape 1, chercher une primitive.** Pour $6t$, on prend $3t^2$ ; pour $0{,}3\,t^2$, on prend $0{,}1\,t^3$ :

$$X(t) = 3t^2 - 0{,}1\,t^3$$

Vérification : $X'(t) = 6t - 0{,}3\,t^2 = v(t)$ ✓.

**Étape 2, calculer l'intégrale.**

$$\int_0^{10} v(t)\,\mathrm{d}t = X(10) - X(0) = (300 - 100) - 0 = 200 \text{ m}$$

**Étape 3, la vitesse moyenne.**

$$\mu = \frac{200}{10} = 20 \text{ m/min}$$

**Étape 4, contrôler par des rectangles.** Un petit programme refait la somme avec de plus en plus de tranches :

```python run
DURATION = 10  # min


def speed(t):
    return 6 * t - 0.3 * t**2


for slices in [2, 5, 20, 100]:
    width = DURATION / slices
    distance = width * sum(speed((i + 0.5) * width) for i in range(slices))
    print(f"{slices:>4} rectangles : {distance:.3f} m".replace(".", ","))

# distance holds the finest sum, with 100 rectangles
mean_speed = distance / DURATION
print(f"vitesse moyenne : {mean_speed:.1f} m/min".replace(".", ","))
```

![1. La vitesse v(t) = 6t − 0,3t² sur [0 ; 10], l'aire sous la courbe (200 m) et le rectangle de même aire, de hauteur 20 m/min. 2. La position X(t) = 3t² − 0,1t³, qui part de 0 et arrive à 200 m ; sa pente en t = 5 vaut v(5) = 22,5](img/integ-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La zone bleue sous la courbe vaut 200 m ; le rectangle orange de hauteur 20 m/min a la même aire.
- **Compensation.** La courbe passe sous le rectangle avant 4,2 min et au-dessus ensuite : les deux écarts se compensent.
- **Panneau 2.** La position $X(t)$ monte de 0 à 200 m ; sa pente en $t = 5$ est la vitesse : $v(5) = 30 - 7{,}5 = 22{,}5$ m/min.
- **Interprétation.** Dériver la courbe de droite donne celle de gauche ; intégrer celle de gauche donne celle de droite.

# Pièges classiques

> **Piège classique** : oublier de diviser par le nouvel exposant.
>
> - **Copie fautive.** « Une primitive de $t^2$ est $t^3$. »
> - **Diagnostic.** La dérivée de $t^3$ est $3t^2$, trois fois trop.
> - **Correction.** On divise par 3 : une primitive est $\dfrac{t^3}{3}$. On dérive toujours pour vérifier.

> **Piège n°2** : oublier le facteur de l'exponentielle.
>
> - **Copie fautive.** « Une primitive de $e^{-t/2}$ est $e^{-t/2}$. »
> - **Diagnostic.** La dérivée de $e^{-t/2}$ est $-\dfrac{1}{2}\,e^{-t/2}$.
> - **Correction.** On divise par $k = -\dfrac{1}{2}$ : une primitive est $-2\,e^{-t/2}$. Le signe et le facteur 2 comptent tous les deux.

> **Piège n°3** : confondre distance et déplacement.
>
> - **Copie fautive.** « $v(t) = 2 - 2t$ de 0 à 2 : l'intégrale est nulle, donc rien n'a bougé. »
> - **Diagnostic.** L'objet avance de 1, puis recule de 1. Les deux aires se compensent.
> - **Correction.** On découpe en $t = 1$, où la vitesse s'annule. La distance vaut $1 + 1 = 2$.

> **Piège n°4** : oublier la valeur en 0.
>
> - **Copie fautive.** « $\int_0^1 e^{t}\,\mathrm{d}t = e^1 = e$. »
> - **Diagnostic.** On a écrit $F(b)$ sans retrancher $F(a)$. Or $e^0 = 1$, et pas 0.
> - **Correction.** $\int_0^1 e^{t}\,\mathrm{d}t = e - 1 \approx 1{,}718$.

> **Piège n°5** : prendre la moyenne des deux bouts.
>
> - **Copie fautive.** « $f(x) = x^2$ de 0 à 3 : la moyenne est $(0 + 9)/2 = 4{,}5$. »
> - **Diagnostic.** Ce calcul ne marche que pour une droite. La parabole reste longtemps basse.
> - **Correction.** $\mu = \left(\int_0^3 x^2\,\mathrm{d}x\right)/3 = 9/3 = 3$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Retrouver l'aire d'un trapèze

**Difficulté : 1/5**

Une tôle a la forme du domaine compris entre l'axe des abscisses, les droites $x = 0$ et $x = 4$, et la droite $y = 2x + 1$ (en dm).

1. Calculer $\displaystyle\int_0^4 (2x + 1)\,\mathrm{d}x$ avec une primitive.
2. Vérifier avec la formule de l'aire d'un trapèze.

**Solution**

1. **Primitive.** $F(x) = x^2 + x$ convient, car $F'(x) = 2x + 1$ :

   $$\int_0^4 (2x + 1)\,\mathrm{d}x = F(4) - F(0) = 16 + 4 - 0 = 20$$

2. **Trapèze.** Les bases mesurent $f(0) = 1$ et $f(4) = 9$, la hauteur 4 :

   $$\frac{(1 + 9) \times 4}{2} = 20 \text{ dm}^2$$

::: demonstration

**Données.** $f(x) = m\,x + p$ sur $[0 \,; L]$, positive, avec $m = 2$, $p = 1$ et $L = 4$ dm.

**On cherche.** L'intégrale de $f$, puis la comparaison avec l'aire du trapèze.

**Raisonnement.** Démonstration directe : théorème fondamental, puis formule géométrique.

:::: calcul L'intégrale et le trapèze
- [3] La fonction $F(x) = \dfrac{m\,x^2}{2} + p\,x$ a pour dérivée $m\,x + p$, et $F(0) = 0$ :

  $$\int_0^L f(x)\,\mathrm{d}x = F(L) - F(0) = \frac{m\,L^2}{2} + p\,L$$

- [4] Le trapèze a pour bases $f(0) = p$ et $f(L) = m\,L + p$, et pour hauteur $L$ :

  $$\mathcal{A} = \frac{p + (m\,L + p)}{2} \times L$$

- [1] On développe, et l'on retrouve l'intégrale :

  $$\mathcal{A} = \frac{m\,L^2}{2} + p\,L$$

::::

**Application numérique.** $\mathcal{A} = 2 \times 4^2/2 + 1 \times 4 = 16 + 4 = 20$ dm².

**Conclusion.** Les deux calculs donnent 20 dm², l'aire de la tôle.

:::

```python run
LOWER, UPPER = 0, 4
RECTANGLE_COUNT = 1000


def line(x):
    return 2 * x + 1


width = (UPPER - LOWER) / RECTANGLE_COUNT
middles = [LOWER + (i + 0.5) * width for i in range(RECTANGLE_COUNT)]
riemann = width * sum(line(x) for x in middles)
primitive = (UPPER**2 + UPPER) - (LOWER**2 + LOWER)
trapezoid = (line(LOWER) + line(UPPER)) * (UPPER - LOWER) / 2
text = (f"rectangles : {riemann:.4f} ; primitive : {primitive} ; "
        f"trapèze : {trapezoid}")
print(text.replace(".", ","))
```

![La droite y = 2x + 1 pour x de 0 à 5 ; entre 0 et 4, l'aire sous la droite est un trapèze de bases 1 et 9 et de hauteur 4 : 20](img/integ-trapeze.svg)

**Sur le graphe.**

- **Aire bleue.** Le trapèze sous la droite, entre $(0 \,; 1)$ et $(4 \,; 9)$.
- **Lecture.** Les deux bases verticales mesurent 1 et 9 ; la largeur vaut 4.
- **Interprétation.** Pour une droite, la géométrie suffit ; l'intégrale donne le même résultat et marchera aussi pour une courbe.

## Exercice 2 — Primitives et aires

**Difficulté : 2/5**

1. Trouver une primitive de $f(x) = x^3$, de $g(t) = e^{-0{,}5\,t}$ et de $h(t) = 4\cos t$.
2. Calculer $\displaystyle\int_0^2 x^3\,\mathrm{d}x$, $\displaystyle\int_0^2 e^{-0{,}5\,t}\,\mathrm{d}t$ et $\displaystyle\int_0^{\pi/2} 4\cos t\,\mathrm{d}t$.

**Solution**

1. **Primitives, vérifiées en dérivant.**

   $$F(x) = \frac{x^4}{4}$$

   $$G(t) = \frac{e^{-0{,}5\,t}}{-0{,}5} = -2\,e^{-0{,}5\,t}$$

   $$H(t) = 4\sin t$$

   Vérification pour $G$ : $G'(t) = -2 \times (-0{,}5)\,e^{-0{,}5\,t} = e^{-0{,}5\,t}$ ✓.

2. **$F(b) - F(a)$.**

   $$\int_0^2 x^3\,\mathrm{d}x = \frac{2^4}{4} - 0 = 4$$

   $$\int_0^2 e^{-0{,}5\,t}\,\mathrm{d}t = -2\,e^{-1} + 2 = 2\,(1 - e^{-1}) \approx 1{,}264$$

   $$\int_0^{\pi/2} 4\cos t\,\mathrm{d}t = 4\sin\frac{\pi}{2} - 4\sin 0 = 4$$

::: demonstration

**Données.** $f(x) = x^n$ avec $n = 3$ ; $g(t) = e^{-kt}$ avec $k = 0{,}5$ ; $h(t) = A\cos t$ avec $A = 4$. La borne $b$ vaut 2 pour les deux premières.

**On cherche.** Une primitive de chacune, puis les trois intégrales.

**Raisonnement.** Démonstration directe : on lit le tableau des primitives, puis on applique le théorème fondamental.

:::: calcul Trois primitives, trois intégrales
- [3] Pour la puissance, $F(x) = \dfrac{x^{n+1}}{n+1}$, et $F(0) = 0$ :

  $$\int_0^b x^n\,\mathrm{d}x = \frac{b^{n+1}}{n+1}$$

- [4] Pour l'exponentielle, $G(t) = -\dfrac{1}{k}\,e^{-kt}$, et $G(0) = -\dfrac{1}{k}$ :

  $$\int_0^b e^{-kt}\,\mathrm{d}t = G(b) - G(0) = \frac{1}{k}\left(1 - e^{-kb}\right)$$

- [1] Pour le cosinus, $H(t) = A \sin t$, avec $\sin(\pi/2) = 1$ et $\sin 0 = 0$ :

  $$\int_0^{\pi/2} A\cos t\,\mathrm{d}t = A$$

::::

**Application numérique.** On remplace $n$, $k$, $A$ et $b$ :

$$\frac{2^4}{4} = 4 \qquad \frac{1 - e^{-1}}{0{,}5} \approx 1{,}264 \qquad A = 4$$

**Conclusion.** Les trois intégrales valent 4, $2\,(1 - e^{-1}) \approx 1{,}264$ et 4.

:::

```python run
from math import cos, exp, pi

SLICES = 10_000


def midpoint_sum(f, a, b):
    width = (b - a) / SLICES
    return width * sum(f(a + (i + 0.5) * width) for i in range(SLICES))


def cube(x):
    return x**3


def decay(t):
    return exp(-0.5 * t)


def four_cos(t):
    return 4 * cos(t)


exact_decay = 2 * (1 - exp(-1))
results = [
    ("∫ x³ de 0 à 2", midpoint_sum(cube, 0, 2)),
    ("∫ e^(-0,5t) de 0 à 2", midpoint_sum(decay, 0, 2)),
    ("formule 2(1 - e^(-1))", exact_decay),
    ("∫ 4 cos t de 0 à π/2", midpoint_sum(four_cos, 0, pi / 2)),
]
for label, value in results:
    print(label, "≈", f"{value:.3f}".replace(".", ","))
```

![Trois aires : 1. sous x³ de 0 à 2, aire 4 ; 2. sous e^(−0,5 t) de 0 à 2, aire 1,264 ; 3. sous 4 cos t de 0 à π/2, aire 4](img/integ-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Sous $x^3$, l'aire est presque toute à droite, là où la courbe monte vite : $4 = 16 / 4$, le quart du rectangle $2 \times 8$.
- **Panneau 2.** Sous $e^{-0{,}5t}$, l'aire vaut $1{,}264 \approx 0{,}63 \times 2$, un peu plus de la moitié du rectangle $2 \times 1$.
- **Panneau 3.** Sous l'arche de $4\cos t$, l'aire vaut exactement 4, soit environ 64 % du rectangle $(\pi/2) \times 4 \approx 6{,}28$.
- **Interprétation.** Chaque aire se compare au rectangle qui encadre la courbe : elle en est une fraction.

## Exercice 3 — Navette qui dépasse puis recule

**Difficulté : 3/5**

La navette d'un magasin automatique va vers un emplacement, le dépasse, puis revient. Sa vitesse est $v(t) = 30 - 10\,t$ (m/min) pendant 5 min.

1. À quel instant la navette s'arrête-t-elle pour repartir en arrière ?
2. Calculer son déplacement final (position d'arrivée par rapport au départ).
3. Calculer la distance totale parcourue (qui compte pour l'usure du rail).

**Solution**

1. **Vitesse nulle.** $30 - 10\,t = 0$ pour $t = 3$ min. Avant, $v > 0$ (aller) ; après, $v < 0$ (retour).

2. **Déplacement : on intègre $v$ sans découper.** Une primitive est $X(t) = 30\,t - 5\,t^2$ :

   $$\int_0^5 v(t)\,\mathrm{d}t = X(5) - X(0) = 150 - 125 = 25 \text{ m}$$

3. **Distance : on découpe en $t = 3$.**

   $$\int_0^3 v(t)\,\mathrm{d}t = X(3) - X(0) = 90 - 45 = 45 \text{ m}$$

   $$\int_3^5 v(t)\,\mathrm{d}t = X(5) - X(3) = 25 - 45 = -20 \text{ m}$$

   La navette fait 45 m à l'aller et 20 m au retour : **distance 65 m**, pour un déplacement de 25 m.

::: demonstration

**Données.** $v(t) = v_0 - a\,t$ sur $[0 \,; T]$, avec $v_0 = 30$ m/min, $a = 10$ m/min par minute et $T = 5$ min.

**On cherche.** L'instant d'arrêt, le déplacement et la distance parcourue.

**Raisonnement.** Démonstration directe : le signe de $v$, une primitive, puis la relation de Chasles là où $v$ change de signe.

:::: calcul De la vitesse à la distance
- [3] La vitesse s'annule en $t_s$, positive avant, négative après :

  $$t_s = \frac{v_0}{a}$$

- [4] Une primitive de $v$ est $X(t) = v_0\,t - \dfrac{a\,t^2}{2}$, avec $X(0) = 0$. Le déplacement est :

  $$\int_0^T v(t)\,\mathrm{d}t = X(T)$$

- [4] Pour la distance, on découpe en $t_s$. Sur $[t_s \,; T]$, on a $\lvert v \rvert = -v$ :

  $$D = \big(X(t_s) - X(0)\big) - \big(X(T) - X(t_s)\big)$$

- [1] On regroupe :

  $$D = 2\,X(t_s) - X(T)$$

::::

**Application numérique.** $t_s = 30/10 = 3$ min, $X(3) = 90 - 45 = 45$ m et $X(5) = 150 - 125 = 25$ m. Donc $D = 2 \times 45 - 25 = 65$ m.

**Conclusion.** La navette s'arrête à 3 min. Son déplacement est de 25 m, et elle a parcouru 65 m.

:::

```python run
DURATION = 5  # min
START_SPEED = 30  # m/min
DECELERATION = 10  # m/min per min
SLICES = 100_000


def speed(t):
    return START_SPEED - DECELERATION * t


stop_time = START_SPEED / DECELERATION
width = DURATION / SLICES
midpoints = [(i + 0.5) * width for i in range(SLICES)]
displacement = width * sum(speed(t) for t in midpoints)
forward = width * sum(speed(t) for t in midpoints if t < stop_time)
backward = -width * sum(speed(t) for t in midpoints if t > stop_time)
distance = forward + backward
print(f"arrêt : t = {stop_time:.0f} min")
print(f"déplacement ≈ {displacement:.1f} m".replace(".", ","))
print(f"aller ≈ {forward:.1f} m".replace(".", ","))
print(f"retour ≈ {backward:.1f} m".replace(".", ","))
print(f"distance ≈ {distance:.1f} m".replace(".", ","))
```

![1. La vitesse v(t) = 30 − 10t sur [0 ; 5] : aire positive 45 de 0 à 3 (aller), aire négative 20 de 3 à 5 (retour). 2. La position X(t) = 30t − 5t² monte jusqu'à 45 m en t = 3, puis redescend à 25 m](img/integ-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Le triangle bleu au-dessus de l'axe (aire 45) est l'aller ; le triangle orange en dessous (aire 20) est le retour, compté négativement : $45 - 20 = 25$.
- **Panneau 2.** La position monte jusqu'à 45 m, avec une tangente horizontale en $t = 3$ (vitesse nulle), puis redescend à 25 m.
- **Interprétation.** La distance parcourue additionne la montée et la descente : $45 + 20 = 65$ m.

## Exercice 4 — Aire d'une plaque découpée au laser

**Difficulté : 3/5**

Une plaque est découpée entre la parabole $y = 4x - x^2$ et la droite $y = x$ (en dm). La tôle pèse 8 kg/m².

1. Trouver les points d'intersection des deux courbes.
2. Montrer que la parabole est au-dessus de la droite entre ces points.
3. Calculer l'aire de la plaque, puis sa masse.

**Solution**

1. **Intersections.** $4x - x^2 = x$ équivaut à $x\,(3 - x) = 0$ : $x = 0$ ou $x = 3$, d'où les points $(0 \,; 0)$ et $(3 \,; 3)$.

2. **Position.** $(4x - x^2) - x = x\,(3 - x)$ est positif sur $[0 \,; 3]$, produit de deux facteurs positifs.

3. **Aire.**

   $$\mathcal{A} = \int_0^3 (3x - x^2)\,\mathrm{d}x = \left[\frac{3x^2}{2} - \frac{x^3}{3}\right]_0^3 = \frac{27}{2} - 9 = 4{,}5 \text{ dm}^2$$

   Soit $0{,}045$ m², et une masse de $8 \times 0{,}045 = 0{,}36$ kg.

::: demonstration

**Données.** $f(x) = p\,x - x^2$ avec $p = 4$, et $g(x) = x$, en dm. La tôle a une masse surfacique $\rho = 8$ kg/m².

**On cherche.** Les intersections, la position relative, l'aire entre les courbes et la masse.

**Raisonnement.** Démonstration directe : on étudie le signe de $f - g$, puis on intègre $f - g$ entre les intersections.

:::: calcul De l'écart à l'aire
- [3] On pose $d = p - 1$ et l'on factorise l'écart :

  $$f(x) - g(x) = p\,x - x^2 - x = x\,(d - x)$$

- [4] Un produit est nul quand l'un des facteurs est nul : $x = 0$ ou $x = d$. Entre les deux, $x \ge 0$ et $d - x \ge 0$, donc $f \ge g$.
- [4] On intègre « haut moins bas », avec la primitive $\dfrac{d\,x^2}{2} - \dfrac{x^3}{3}$, nulle en 0 :

  $$\mathcal{A} = \int_0^d (d\,x - x^2)\,\mathrm{d}x = \frac{d^3}{2} - \frac{d^3}{3}$$

- [1] On réduit au même dénominateur, puis on multiplie par la masse surfacique :

  $$\mathcal{A} = \frac{d^3}{6} \qquad M = \rho\,\mathcal{A}$$

::::

**Application numérique.** $d = 3$, donc $\mathcal{A} = 27/6 = 4{,}5$ dm², soit $0{,}045$ m². Et $M = 8 \times 0{,}045 = 0{,}36$ kg.

**Conclusion.** Les courbes se coupent en $(0 \,; 0)$ et $(3 \,; 3)$. La plaque mesure 4,5 dm² et pèse 0,36 kg.

:::

```python run
LOWER, UPPER = 0, 3
SHEET_DENSITY = 8  # kg/m²
DM2_PER_M2 = 100
RECTANGLE_COUNT = 1000


def gap(x):
    return (4 * x - x**2) - x


width = (UPPER - LOWER) / RECTANGLE_COUNT
middles = [LOWER + (i + 0.5) * width for i in range(RECTANGLE_COUNT)]
area = width * sum(gap(x) for x in middles)
text = (f"aire ≈ {area:.4f} dm² ; masse ≈ "
        f"{SHEET_DENSITY * area / DM2_PER_M2:.3f} kg")
print(text.replace(".", ","))
```

![La parabole y = 4x − x² et la droite y = x pour x de 0 à 4 dm ; elles se coupent en (0 ; 0) et (3 ; 3) ; l'aire entre elles vaut 4,5 dm²](img/integ-plaque.svg)

**Sur le graphe.**

- **Courbe bleue et droite orange.** Elles se croisent en $(0 \,; 0)$ et $(3 \,; 3)$, bords de la plaque.
- **Aire bleue.** Entre ces points, la parabole est au-dessus : on intègre « haut moins bas ».
- **Interprétation.** Au-delà de 3, la droite repasse au-dessus : intégrer jusqu'à 4 sans regarder le signe donnerait une aire fausse.

## Exercice 5 — Volume pompé par une pompe doseuse

**Difficulté : 4/5**

Au démarrage, le débit d'une pompe doseuse vaut $Q(t) = 6\,t\,e^{-t/2}$ (L/min, $t$ en min). Le bac à remplir contient 15 L.

1. Avec une intégration par parties, montrer que $\displaystyle\int_0^4 t\,e^{-t/2}\,\mathrm{d}t = 4 - 12\,e^{-2}$.
2. En déduire le volume pompé en 4 min et le débit moyen.
3. Le bac est-il plein au bout de 4 min ?

**Solution**

1. **Par parties**, avec $u = t$, $u' = 1$, $v' = e^{-t/2}$ et $v = -2\,e^{-t/2}$ :

   $$\int_0^4 t\,e^{-t/2}\,\mathrm{d}t = \Big[-2t\,e^{-t/2}\Big]_0^4 + 2\int_0^4 e^{-t/2}\,\mathrm{d}t = -8\,e^{-2} + 4\,(1 - e^{-2}) = 4 - 12\,e^{-2}$$

2. **Volume et moyenne.**

   $$V = 6\,(4 - 12\,e^{-2}) = 24 - 72\,e^{-2} \approx 14{,}26 \text{ L}$$

   Le débit moyen vaut $14{,}26 / 4 \approx 3{,}56$ L/min.

3. **Non** : il manque environ 0,74 L.

::: demonstration

**Données.** $Q(t) = A\,t\,e^{-kt}$ sur $[0 \,; T]$, avec $A = 6$ L/min par minute, $k = 0{,}5$ par minute et $T = 4$ min. Le bac contient 15 L.

**On cherche.** L'intégrale de $t\,e^{-kt}$, le volume $V$ et le débit moyen.

**Raisonnement.** Démonstration directe : intégration par parties, linéarité, puis définition de la valeur moyenne.

:::: calcul L'intégration par parties
- [3] On pose $u = t$ et $v' = e^{-kt}$, donc $u' = 1$ et $v = -\dfrac{1}{k}\,e^{-kt}$ :

  $$\int_0^T t\,e^{-kt}\,\mathrm{d}t = \left[-\frac{t}{k}\,e^{-kt}\right]_0^T + \frac{1}{k}\int_0^T e^{-kt}\,\mathrm{d}t$$

- [4] Le crochet est nul en 0. La seconde intégrale vaut $\dfrac{1}{k}\left(1 - e^{-kT}\right)$ :

  $$\int_0^T t\,e^{-kt}\,\mathrm{d}t = -\frac{T}{k}\,e^{-kT} + \frac{1}{k^2}\left(1 - e^{-kT}\right)$$

- [1] Par linéarité, puis en divisant par la durée :

  $$V = A \int_0^T t\,e^{-kt}\,\mathrm{d}t \qquad \mu = \frac{V}{T}$$

::::

**Application numérique.** $\dfrac{T}{k} = 8$ et $1/k^2 = 4$, donc l'intégrale vaut $-8\,e^{-2} + 4 - 4\,e^{-2} = 4 - 12\,e^{-2}$. Puis $V = 24 - 72\,e^{-2} \approx 14{,}26$ L et $\mu \approx 3{,}56$ L/min.

**Conclusion.** En 4 min, la pompe débite 14,26 L environ, soit 3,56 L/min en moyenne. Le bac de 15 L n'est pas plein.

:::

```python run
from math import exp

AMPLITUDE = 6  # L/min par minute
DECAY = 0.5  # par minute
DURATION = 4  # min
TANK = 15  # L
RECTANGLE_COUNT = 10_000


def flow(time):
    return AMPLITUDE * time * exp(-DECAY * time)


width = DURATION / RECTANGLE_COUNT
volume = sum(flow((i + 0.5) * width) for i in range(RECTANGLE_COUNT)) * width
exact = 24 - 72 * exp(-2)
text = (f"volume ≈ {volume:.3f} L ; formule {exact:.3f} L ; débit "
        f"moyen {exact / DURATION:.3f} L/min")
print(text.replace(".", ","))
print(f"manque pour remplir le bac : {TANK - exact:.2f} L".replace(".", ","))
```

![Le débit Q(t) = 6t e^(−t/2), en L/min, pour t de 0 à 6 min : maximum 12/e ≈ 4,41 en t = 2 ; l'aire de 0 à 4 min est le volume pompé, 14,26 L ; la ligne du débit moyen est à 3,56 L/min](img/integ-pompe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le débit monte jusqu'à 4,41 L/min à $t = 2$ min, puis décroît.
- **Aire bleue.** Le volume pompé en 4 min : 14,26 L.
- **Ligne orange.** Le rectangle de hauteur 3,56 L/min sur 4 min a la même aire : c'est le débit moyen.
- **Interprétation.** Même au débit maximal, il faudrait 3,4 min pour 15 L ; avec la montée et la descente, 4 min ne suffisent pas.

## Exercice 6 — Énergie d'un cycle de presse

**Difficulté : 4/5**

**Énoncé.** La puissance absorbée par une presse pendant un cycle de 8 s suit $P(t) = 15\,e^{-t/2}$ (kW, $t$ en s) : un pic au démarrage, puis une décroissance.

![Presse hydraulique : moteur, pompe et vérin au-dessus d'une matrice ; un wattmètre enregistre la puissance absorbée pendant le cycle de 8 s, avec un pic de 15 kW au démarrage](img/integ-presse.svg)

1. Calculer l'énergie consommée par cycle, en kJ.
2. Convertir en kWh (1 kWh = 3 600 kJ) et chiffrer le coût de 10 000 cycles à 0,15 €/kWh.
3. Le fournisseur avait estimé « 15 kW × 8 s = 120 kJ par cycle ». Critiquer.
4. Une servo-presse concurrente a un pic plus élevé, $P_2(t) = 20\,e^{-t}$ (kW). L'atelier fait un million de cycles par an. Laquelle choisir pour l'énergie ?

**Solution**

1. **Intégrer la puissance.** Une primitive de $15\,e^{-t/2}$ est $-30\,e^{-t/2}$ :

   $$W = \int_0^8 15\,e^{-t/2}\,\mathrm{d}t = \Big[-30\,e^{-t/2}\Big]_0^8 = 30\,(1 - e^{-4}) \approx 29{,}45 \text{ kJ}$$

2. **Conversion.**

   $$\frac{29{,}45}{3\,600} \approx 0{,}00818 \text{ kWh par cycle}$$

   Pour 10 000 cycles : 81,8 kWh, soit $81{,}8 \times 0{,}15 \approx 12{,}3$ €.

3. **Le pic n'est pas la moyenne.** Multiplier le pic par la durée revient à prendre le rectangle de hauteur 15 kW : c'est **4 fois trop**. La puissance moyenne réelle est

   $$\mu = \frac{29{,}45}{8} \approx 3{,}7 \text{ kW}$$

4. **Servo-presse.** Une primitive de $20\,e^{-t}$ est $-20\,e^{-t}$ :

   $$W_2 = \int_0^8 20\,e^{-t}\,\mathrm{d}t = 20\,(1 - e^{-8}) \approx 19{,}99 \text{ kJ}$$

   Malgré un pic plus haut (20 kW contre 15), elle consomme 9,46 kJ de moins par cycle. Sur un million de cycles :

   $$\frac{(W - W_2) \times 10^6}{3\,600} = \frac{9{,}457\ldots \times 10^6}{3\,600} \approx 2\,627 \text{ kWh}$$

   soit environ **394 € par an**.

::: demonstration

**Données.** Une puissance $P(t) = P_0\,e^{-kt}$ sur $[0 \,; T]$, avec $T = 8$ s. Presse : $P_0 = 15$ kW et $k = 0{,}5$ par seconde. Servo-presse : $P_0 = 20$ kW et $k = 1$ par seconde.

**On cherche.** L'énergie par cycle de chaque machine, la puissance moyenne et le gain annuel.

**Raisonnement.** Démonstration directe : une primitive de la puissance donne l'énergie.

:::: calcul L'énergie d'un cycle
- [3] Une primitive de $P$ est $-\dfrac{P_0}{k}\,e^{-kt}$ :

  $$W = \int_0^T P_0\,e^{-kt}\,\mathrm{d}t = \left[-\frac{P_0}{k}\,e^{-kt}\right]_0^T$$

- [4] On évalue aux deux bornes, avec $e^0 = 1$ :

  $$W = \frac{P_0}{k}\left(1 - e^{-kT}\right)$$

- [1] Comme $P(t) \le P_0$, l'énergie est majorée par le rectangle du pic :

  $$W \le P_0\,T$$

::::

**Application numérique.** Une énergie en kW·s est en kJ :

- **Presse.** $W = 30\,(1 - e^{-4}) \approx 29{,}45$ kJ, bien moins que $15 \times 8 = 120$ kJ. La puissance moyenne vaut $29{,}45 / 8 \approx 3{,}7$ kW.
- **Servo-presse.** $W_2 = 20\,(1 - e^{-8}) \approx 19{,}99$ kJ.
- **Gain.** L'écart est de 9,46 kJ par cycle. Pour un million de cycles, il vaut environ 2 627 kWh, soit 394 €.

**Conclusion.** La presse consomme 29,45 kJ par cycle, quatre fois moins que l'estimation du fournisseur. La servo-presse consomme 19,99 kJ et fait gagner 394 € par an.

:::

```python run
from math import exp

CYCLE_DURATION = 8  # s
PEAK_POWER = 15  # kW
PRESS_DECAY = 0.5  # 1/s, P(t) = 15 e^(-t/2)
SERVO_PEAK_POWER = 20  # kW
SERVO_DECAY = 1  # 1/s, P2(t) = 20 e^(-t)
KJ_PER_KWH = 3600
PRICE_PER_KWH = 0.15  # €
BATCH_CYCLES = 10_000
CYCLES_PER_YEAR = 1_000_000

press_amplitude = PEAK_POWER / PRESS_DECAY  # kJ, primitive -30 e^(-t/2)
press_energy = press_amplitude * (1 - exp(-PRESS_DECAY * CYCLE_DURATION))
batch_kwh = press_energy * BATCH_CYCLES / KJ_PER_KWH
batch_cost = batch_kwh * PRICE_PER_KWH
peak_estimate = PEAK_POWER * CYCLE_DURATION  # kJ
overestimate = peak_estimate / press_energy
mean_power = press_energy / CYCLE_DURATION
servo_amplitude = SERVO_PEAK_POWER / SERVO_DECAY  # kJ, primitive -20 e^(-t)
servo_energy = servo_amplitude * (1 - exp(-SERVO_DECAY * CYCLE_DURATION))
saving_per_cycle = press_energy - servo_energy
yearly_kwh = saving_per_cycle * CYCLES_PER_YEAR / KJ_PER_KWH
yearly_euros = yearly_kwh * PRICE_PER_KWH

print(f"presse : W = {press_energy:.2f} kJ par cycle".replace(".", ","))
text = f"10 000 cycles : {batch_kwh:.1f} kWh, {batch_cost:.1f} €"
print(text.replace(".", ","))
print(f"estimation {peak_estimate} kJ, environ {overestimate:.0f} fois trop")
print(f"puissance moyenne : {mean_power:.1f} kW".replace(".", ","))
print(f"servo-presse : W2 = {servo_energy:.2f} kJ par cycle".replace(".", ","))
print(f"écart : {saving_per_cycle:.2f} kJ par cycle".replace(".", ","))
print(f"gain : {yearly_kwh:.0f} kWh, soit {yearly_euros:.0f} € par an")
```

![Puissance de la presse P(t) = 15 e^(−t/2) (aire 29,45 kJ) et de la servo-presse P₂(t) = 20 e^(−t) (aire 19,99 kJ) sur 8 s ; le rectangle pointillé 15 kW × 8 s = 120 kJ de l'estimation fautive](img/integ-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle pointillé.** L'estimation du fournisseur : $15 \times 8 = 120$ kJ, bien plus que l'aire sous la courbe bleue (29,45 kJ).
- **Courbe orange.** La servo-presse part plus haut, mais retombe beaucoup plus vite : son aire vaut 19,99 kJ.
- **Interprétation.** **C'est l'aire qui se paie, pas le pic.**

**Décision : pour l'énergie, on choisit la servo-presse. Elle économise environ 2 600 kWh et 394 € par an. Avant de commander, on vérifie que l'abonnement électrique accepte son pic de 20 kW, et l'on compare les prix d'achat.**

## Exercice 7 — Arrêter un chariot sur une butée à ressort (exercice pivot : sécurité d'un convoyeur)

**Difficulté : 5/5**

En bout de convoyeur, un chariot de 200 kg peut arriver à 1,5 m/s sur une butée à ressort progressif. Quand la butée est écrasée de $x$ mètres, elle repousse le chariot avec la force

$$F(x) = 2\,000\,x + 6\,000\,x^2 \qquad (\text{N})$$

La butée peut s'écraser de 0,40 m au plus, et la décélération du chariot ne doit pas dépasser 9,81 m/s² (1 g).

![Chariot de 200 kg arrivant à 1,5 m/s sur une butée à ressort progressif ; x est l'écrasement de la butée, 0,40 m au plus avant la fin de course](img/integ-butee.svg)

1. Expliquer pourquoi le travail de la force de la butée, pour un écrasement $d$, vaut $W(d) = \displaystyle\int_0^d F(x)\,\mathrm{d}x$. Calculer $W(d)$.
2. Avec le théorème de l'énergie cinétique, montrer que le chariot s'arrête pour l'écrasement $d$ tel que $W(d) = 225$ J.
3. Montrer que cette équation a une seule solution, comprise entre 0,36 et 0,37 m.
4. La butée convient-elle ?

**Rappel.** Une force constante $F$ fournit, sur un déplacement $\ell$ dans son sens, le travail $W = F\,\ell$ : voir [Travail d'une force](../../physique/fil-3-energie-puissance/travail-energie.md). La variation de l'énergie cinétique $E_c = \frac{1}{2}\,m\,v^2$ est égale à la somme des travaux : voir [Énergie cinétique](../../physique/fil-3-energie-puissance/energie-cinetique-potentielle.md).

**Solution**

1. **Force variable.** Sur un petit écrasement $\mathrm{d}x$, la force change peu : elle fournit $F(x)\,\mathrm{d}x$. En additionnant ces tranches, on obtient l'aire sous la courbe de $F$, donc une intégrale :

   $$W(d) = \Big[1\,000\,x^2 + 2\,000\,x^3\Big]_0^d = 1\,000\,d^2 + 2\,000\,d^3$$

2. **Énergie cinétique.** Au contact :

   $$E_c = \frac{1}{2} \times 200 \times 1{,}5^2 = 225 \text{ J}$$

   À l'arrêt, $E_c = 0$. La butée freine, son travail est résistant : $0 - 225 = -W(d)$, d'où $W(d) = 225$.

3. **Solution unique.** $W$ est strictement croissante sur $[0 \,; 0{,}4]$, avec $W(0{,}36) \approx 222{,}9$ et $W(0{,}37) \approx 238{,}2$. Par le théorème des valeurs intermédiaires, l'équation a une seule solution $d$, et une dichotomie donne $d \approx 0{,}361$ m.

4. **Vérifications.** $d \approx 0{,}361$ m < 0,40 m. La force maximale vaut $F(d) \approx 1\,506$ N, donc la décélération maximale vaut $1\,506 / 200 \approx 7{,}5$ m/s² < 9,81 m/s². **La butée convient.**

::: demonstration

**Données.** $m = 200$ kg, $v_0 = 1{,}5$ m/s, $F(x) = \alpha\,x + \beta\,x^2$ avec $\alpha = 2\,000$ N/m et $\beta = 6\,000$ N/m². Écrasement au plus 0,40 m, décélération au plus 9,81 m/s².

**On cherche.** Le travail $W(d)$, l'écrasement à l'arrêt, puis les deux vérifications.

**Raisonnement.** Démonstration directe : travail comme intégrale, théorème de l'énergie cinétique, puis théorème des valeurs intermédiaires.

**Étape 1, le travail et l'arrêt.** Sur un petit écrasement, la force est presque constante. La somme des petits travaux est l'aire sous $F$ :

:::: calcul L'équation de l'arrêt
- [3] Une primitive de $F$ est $\dfrac{\alpha\,x^2}{2} + \dfrac{\beta\,x^3}{3}$, nulle en 0 :

  $$W(d) = \int_0^d F(x)\,\mathrm{d}x = \frac{\alpha\,d^2}{2} + \frac{\beta\,d^3}{3}$$

- [4] Le poids et la réaction du rail ne travaillent pas. La butée s'oppose au mouvement, donc son travail est $-W(d)$ :

  $$0 - \frac{1}{2}\,m\,v_0^2 = -W(d)$$

- [1] À l'arrêt, la butée a absorbé toute l'énergie du chariot :

  $$W(d) = \frac{1}{2}\,m\,v_0^2$$

::::

**Étape 2, une seule solution.** Pour $d > 0$, $W'(d) = F(d) > 0$. La fonction $W$ est donc continue et strictement croissante. Si l'énergie est comprise entre deux valeurs de $W$, le théorème des valeurs intermédiaires donne une solution unique entre les deux points.

**Étape 3, la décélération.** La force est maximale en fin d'écrasement, car $F$ est croissante :

$$a_{\max} = \frac{F(d)}{m}$$

**Application numérique.** On remplace :

- **Énergie.** $0{,}5 \times 200 \times 1{,}5^2 = 225$ J, et $W(d) = 1\,000\,d^2 + 2\,000\,d^3$.
- **Encadrement.** $W(0{,}36) \approx 222{,}9$ et $W(0{,}37) \approx 238{,}2$. La dichotomie donne $d \approx 0{,}361$ m.
- **Décélération.** $F(d) \approx 1\,506$ N, donc $a_{\max} \approx 7{,}5$ m/s².

**Conclusion.** Le chariot s'arrête après 0,361 m, sous les 0,40 m disponibles. La décélération atteint 7,5 m/s², sous la limite de 9,81 m/s² : la butée convient.

:::

```python run
MASS = 200  # kg
SPEED = 1.5  # m/s
MAX_TRAVEL = 0.40  # m
MAX_DECELERATION = 9.81  # m/s²
PRECISION = 1e-6  # m


def force(x):
    return 2000 * x + 6000 * x**2


def work(x):
    return 1000 * x**2 + 2000 * x**3


kinetic_energy = MASS * SPEED**2 / 2
low, high = 0.36, 0.37
while high - low > PRECISION:
    middle = (low + high) / 2
    if work(middle) < kinetic_energy:
        low = middle
    else:
        high = middle
stop = (low + high) / 2
text = (f"Ec = {kinetic_energy:.0f} J ; W(0,36) = {work(0.36):.3f} "
        f"; W(0,37) = {work(0.37):.3f}")
print(text.replace(".", ","))
print(f"arrêt à d = {stop:.4f} m (course {MAX_TRAVEL} m)".replace(".", ","))
text = (f"force maximale {force(stop):.0f} N ; décélération "
        f"{force(stop) / MASS:.2f} m/s² (limite {MAX_DECELERATION})")
print(text.replace(".", ","))
```

![La force de la butée F(x) = 2 000x + 6 000x², en N, pour x de 0 à 0,4 m ; l'aire sous la courbe de 0 à d ≈ 0,361 m vaut 225 J ; F(d) ≈ 1 506 N ; la fin de course est à 0,40 m](img/integ-butee-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La force croît de plus en plus vite : c'est le ressort « progressif ».
- **Aire bleue.** Le travail de la butée : elle atteint 225 J, toute l'énergie du chariot, en $d \approx 0{,}361$ m.
- **Point violet.** $(0{,}361 \,; 1\,506)$ : la force la plus grande, qui donne la décélération maximale.
- **Ligne rouge.** La fin de course, à 0,40 m.
- **Interprétation.** L'aire grossit de plus en plus vite en fin d'écrasement : les derniers centimètres absorbent beaucoup d'énergie, et il reste ici 4 cm de marge.

**Décision : la butée convient. Il reste 4 cm de course et la décélération est sous la limite. Si le chariot peut arriver plus vite que 1,5 m/s, on refait le calcul.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Inès affirme : « Une intégrale est une aire, donc elle est toujours positive. » Vrai ou faux ? Donnez un contre-exemple.
2. Calculez $\displaystyle\int_1^3 2x\,\mathrm{d}x$.
3. Une puissance suit $\boldsymbol{P(t) = 3t^2}$, en watts, de 0 à 2 s.
   - **Question a.** Quelle est l'énergie consommée ?
   - **Question b.** Quelle est la puissance moyenne ?
4. Donnez une primitive de $e^{5t}$, puis vérifiez en dérivant.
5. Cette question vient du cours sur l'exponentielle. Résolvez $\boldsymbol{e^{-0{,}1\,t} = 0{,}5}$.

**Solution**

1. **Faux.** $\boldsymbol{\int_0^1 (-1)\,\mathrm{d}x = -1}$. Sous l'axe, l'aire est comptée en négatif. À revoir : [Aire au-dessus et en dessous de l'axe](#aire-au-dessus-et-en-dessous-de-l-axe).
2. **8.** $\boldsymbol{\big[x^2\big]_1^3 = 9 - 1}$. À revoir : [Le théorème fondamental](#le-theoreme-fondamental).
3. **On intègre, puis on divise par la durée.** À revoir : [La valeur moyenne](#la-valeur-moyenne).
   - **Réponse a.** $\boldsymbol{\big[t^3\big]_0^2 = 8}$ J.
   - **Réponse b.** $\boldsymbol{8/2 = 4}$ W.
4. **$\frac{e^{5t}}{5}$.** Sa dérivée est $\boldsymbol{\frac{5\,e^{5t}}{5} = e^{5t}}$. À revoir : [Les primitives à connaître](#les-primitives-a-connaitre).
5. **$\boldsymbol{t = 10 \ln 2 \approx 6{,}93}$.** À revoir : [exponentielle et logarithme](exponentielle-logarithme.md).

## L'essentiel

- L'intégrale est l'aire sous la courbe. On la calcule avec une primitive :
  - $\boldsymbol{\displaystyle\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)}$, avec $\boldsymbol{F' = f}$
- Deux primitives servent partout :
  - une primitive de $\boldsymbol{x^n}$ est $\boldsymbol{\dfrac{x^{n+1}}{n+1}}$, pour $\boldsymbol{n \neq -1}$
  - une primitive de $\boldsymbol{e^{kt}}$ est $\boldsymbol{\dfrac{e^{kt}}{k}}$
- La valeur moyenne est la hauteur du rectangle de même aire :
  - $\boldsymbol{\mu = \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,\mathrm{d}x}$
- Un produit s'intègre souvent par parties :
  - $\boldsymbol{\displaystyle\int_a^b u\,v' = \big[u\,v\big]_a^b - \int_a^b u'\,v}$
- L'intégrale de la vitesse donne le déplacement, celle de la puissance donne l'énergie. Pour une distance, on découpe là où la vitesse s'annule.
- Image mentale : le carnet du cycliste. Chaque minute ajoute un petit rectangle, et leur somme est le chemin parcouru.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une intégrale | primitive, puis $F(b) - F(a)$ | Exemple travaillé, exercice 1 |
| Intégrer une puissance, une exponentielle | $\frac{x^{n+1}}{n+1}$, $\frac{e^{kt}}{k}$ | Exercice 2 |
| Approcher une intégrale numériquement | somme de rectangles au milieu | Exemple travaillé |
| Distance à partir d'une vitesse | $\int \lvert v \rvert$, découpé aux arrêts | Exercice 3 |
| Aire entre deux courbes | $\int_a^b (f - g)$, avec $f \ge g$ entre les intersections | Exercice 4 |
| Intégrer un produit $t\,e^{kt}$ | par parties : $\int u\,v' = \big[u\,v\big] - \int u'\,v$ | L'intégration par parties, exercice 5 |
| Énergie à partir d'une puissance | $W = \int P\,\mathrm{d}t$ | Exercice 6 |
| Valeur moyenne | $\mu = \frac{1}{b-a}\int_a^b f$ | Les formules, exercices 5 et 6 |
| Travail d'une force variable | $W = \int_0^d F(x)\,\mathrm{d}x$, puis théorème de l'énergie cinétique | Exercice 7 |

# Ressources et liens

## Sources du cours

- [J.-C. Breton, *Intégrale de Riemann*, cours de L3, université de Rennes 1, 2009](https://perso.univ-rennes1.fr/jean-christophe.breton/Fichiers/Integrale_Riemann.pdf) : sommes de rectangles, théorème fondamental, linéarité, valeur moyenne.
- [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) : calcul intégral au lycée, intégration par parties.
- [Programme de spécialité mathématiques de terminale (Éduscol)](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) : contenus et capacités attendues.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calcul intégral : tout le cours en vidéo](https://youtu.be/pFKzXZrMVxs)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer une intégrale par calcul d'aire](https://youtu.be/jkxNKkmEXZA)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une intégrale à partir d'une primitive](https://youtu.be/Z3vKJJE57Uw)
- [YouTube — intégrale et aire sous la courbe, terminale](https://www.youtube.com/results?search_query=int%C3%A9grale+aire+sous+la+courbe+terminale)
- [YouTube — primitives, terminale](https://www.youtube.com/results?search_query=primitives+terminale+cours)
- [YouTube — valeur moyenne d'une fonction](https://www.youtube.com/results?search_query=valeur+moyenne+fonction+int%C3%A9grale+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
