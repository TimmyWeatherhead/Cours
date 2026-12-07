---
titre: Intégrales : de la vitesse à la distance, de la puissance à l'énergie
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, intégrale, primitive, aire, valeur moyenne, énergie]
ordre: 7
resume: L'intégrale additionne une grandeur qui varie : c'est l'aire sous la courbe, limite d'une somme de rectangles. Elle fait le chemin inverse de la dérivée, de la vitesse à la distance et de la puissance à l'énergie.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [dérivation](derivation-vitesse.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [dérivées et différentielles (F111)](derivees-differentielles.md), [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2), [équations différentielles](equations-differentielles.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · primitives, équations différentielles y′ = f ; calcul intégral : intégrale d'une fonction continue positive comme aire sous la courbe, théorème fondamental, linéarité, positivité, relation de Chasles, valeur moyenne, intégration par parties ; méthode des rectangles (algorithmique)

# Ce que la notion représente

## Additionner ce qui varie

Un plateau roule à 20 m/min pendant 10 min : il parcourt $20 \times 10 = 200$ m. Sur la courbe représentative de la vitesse, ce produit est l'**aire du rectangle** de hauteur 20 et de largeur 10. Une presse qui absorbe 15 kW pendant 8 s consomme $15 \times 8 = 120$ kJ : encore un rectangle.

Mais à l'atelier, la vitesse et la puissance changent sans cesse : on ne peut plus multiplier « une » vitesse par la durée. L'idée de l'intégrale tient en trois gestes :

- **Découper.** On partage la durée en tranches si fines que, dans chacune, la vitesse est presque constante.
- **Multiplier.** Dans chaque tranche, vitesse × durée donne un petit rectangle.
- **Additionner.** La somme de toutes les tranches est l'**aire sous la courbe**.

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

Avec 2 rectangles, on fait une erreur visible : les coins des rectangles débordent ou manquent. Avec 5, l'erreur diminue ; avec 20, on ne la voit plus. L'**intégrale** est la valeur vers laquelle tend la somme quand le nombre de tranches devient infini.

En terminale, pour une fonction $f$ **continue et positive** sur $[a \,; b]$, on la définit directement comme l'**aire**, en unités d'aire, du domaine compris entre la courbe, l'axe des abscisses et les droites d'équations $x = a$ et $x = b$. On la note

$$\int_a^b f(x)\,\mathrm{d}x$$

Le signe $\int$ est un S allongé, pour « somme » ; $f(x)\,\mathrm{d}x$ rappelle un rectangle de hauteur $f(x)$ et de largeur minuscule $\mathrm{d}x$.

::: facile
Avec des tranches larges, on fait une erreur.
Avec des tranches fines, l'erreur devient petite.
L'**intégrale** est l'aire exacte sous la courbe.
On l'écrit $\int_a^b f(x)\,\mathrm{d}x$.
Le signe $\int$ est un S, comme « somme ».
:::

## Intégrer, c'est dériver à l'envers

Dériver faisait **descendre** : de la position à la vitesse. Intégrer fait **remonter** : en additionnant la vitesse instant après instant, on retrouve la distance parcourue. Ce lien, le **théorème fondamental**, rend le calcul possible sans additionner une infinité de rectangles : il suffit de trouver une fonction $F$ dont la dérivée est $f$, une **primitive**.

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

## Les primitives à connaître

On les retrouve en lisant le tableau des dérivées à l'envers, et on vérifie toujours en dérivant.

| Fonction $f$ | Une primitive $F$ | Vérification |
|---|---|---|
| $k$ (constante) | $k\,x$ | $(kx)' = k$ |
| $x^n$ ($n \neq -1$) | $\dfrac{x^{n+1}}{n+1}$ | on abaisse $n + 1$ et on divise : $x^n$ |
| $\dfrac{1}{x}$ ($x > 0$) | $\ln x$ | |
| $e^{k t}$ | $\dfrac{e^{k t}}{k}$ | $\left(\frac{e^{kt}}{k}\right)' = e^{kt}$ |
| $\cos t$ | $\sin t$ | |
| $\sin t$ | $-\cos t$ | |

L'intégrale est **linéaire**, et elle se découpe (relation de Chasles) :

$$\int_a^b \big(\alpha f + \beta g\big) = \alpha \int_a^b f + \beta \int_a^b g$$

$$\int_a^b f = \int_a^c f + \int_c^b f$$

## La valeur moyenne

La valeur moyenne de $f$ sur $[a \,; b]$ est la hauteur du rectangle qui a la même aire :

$$\mu = \frac{1}{b - a} \int_a^b f(x)\,\mathrm{d}x$$

**Ce que cela représente.**

- **Données.** Le plateau parcourt 200 m en 10 min.
- **Méthode.** On divise l'aire par la largeur de l'intervalle : $\mu = 200 / 10$.
- **Résultat.** $\mu = 20$ m/min.
- **Interprétation.** Le rectangle de hauteur 20 a la même aire que la zone sous la courbe : ce que la courbe dépasse au-dessus du rectangle compense exactement ce qui manque en dessous (dessin de l'exemple travaillé).

## Aire au-dessus et en dessous de l'axe

Là où $f$ est négative, l'intégrale compte l'aire **en négatif**. Pour une vitesse, l'intégrale donne alors le **déplacement** (les reculs se retranchent) ; pour la **distance** parcourue, on intègre $|v|$, en découpant aux changements de signe (exercice 2).

| Symbole | Signification | Exemple GMP |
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

Au BUT, le [calcul intégral (F211)](calcul-integral.md) ajoute des techniques (intégration par parties, intégrales sur un intervalle infini pour la fiabilité) ; les [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md) passent de l'aire sous une courbe au **volume sous une surface** ; les [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) additionnent de petits morceaux d'arc pour mesurer la longueur d'une trajectoire d'outil.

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
def v(t):
    return 6 * t - 0.3 * t**2

for n in [2, 5, 20, 100]:
    h = 10 / n
    S = h * sum(v((i + 0.5) * h) for i in range(n))
    print(f"{n:>4} rectangles : {S:.3f} m")
```

![1. La vitesse v(t) = 6t − 0,3t² sur [0 ; 10], l'aire sous la courbe (200 m) et le rectangle de même aire, de hauteur 20 m/min. 2. La position X(t) = 3t² − 0,1t³, qui part de 0 et arrive à 200 m ; sa pente en t = 5 vaut v(5) = 22,5](img/integ-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La zone bleue sous la courbe vaut 200 m ; le rectangle orange de hauteur 20 m/min a la même aire.
- **Compensation.** La courbe passe sous le rectangle avant 4,2 min et au-dessus ensuite : les deux écarts se compensent.
- **Panneau 2.** La position $X(t)$ monte de 0 à 200 m ; sa pente en $t = 5$ est la vitesse : $v(5) = 30 - 7{,}5 = 22{,}5$ m/min.
- **Interprétation.** Dériver la courbe de droite donne celle de gauche ; intégrer celle de gauche donne celle de droite.

# Pièges classiques

> **Piège classique** : oublier de diviser par le nouvel exposant. Une primitive de $t^2$ est $\frac{t^3}{3}$, pas $t^3$. Le réflexe : dériver le résultat pour vérifier qu'on retrouve la fonction de départ.

> **Piège n°2** : oublier le facteur $\frac{1}{k}$ pour l'exponentielle. Une primitive de $e^{-t/2}$ est $\frac{e^{-t/2}}{-1/2} = -2\,e^{-t/2}$ : le signe moins et le facteur 2 comptent tous les deux.

> **Piège n°3** : intégrer une vitesse qui change de signe sans découper. Si $v$ devient négative, $\int v$ donne le **déplacement** final, pas la **distance** parcourue. Pour la distance (usure d'un guidage, temps de cycle), on découpe aux instants où $v = 0$ et on additionne les valeurs absolues.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Primitives et aires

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

**Données.** $f(x) = x^3$, $g(t) = e^{-0{,}5t}$, $h(t) = 4\cos t$.

**On cherche.** Une primitive de chacune, puis les trois intégrales.

**Raisonnement.** Démonstration directe : une primitive vérifiée en dérivant, puis le théorème fondamental de l'analyse.

**Étape 1.** Par lecture inverse du tableau des dérivées : $F(x) = \dfrac{x^4}{4}$, $G(t) = -2\,e^{-0{,}5t}$, $H(t) = 4\sin t$. On vérifie en dérivant : $F'(x) = x^3$, $G'(t) = -2 \times (-0{,}5)\,e^{-0{,}5t} = e^{-0{,}5t}$, $H'(t) = 4\cos t$.

**Étape 2.** Par le théorème fondamental, $\int_a^b f = F(b) - F(a)$. Pour la première, on évalue $F$ en 2 puis en 0 :

$$\int_0^2 x^3\,\mathrm{d}x = \frac{2^4}{4} - \frac{0^4}{4} = 4$$

**Étape 3.** Pour la deuxième, on évalue $G$ en 2 puis en 0, avec $e^0 = 1$ :

$$\int_0^2 e^{-0{,}5t}\,\mathrm{d}t = -2\,e^{-1} - (-2) = 2(1 - e^{-1})$$

**Étape 4.** Pour la troisième, on évalue $H$ en $\pi/2$ puis en 0, avec $\sin(\pi/2) = 1$ et $\sin 0 = 0$ :

$$\int_0^{\pi/2} 4\cos t\,\mathrm{d}t = 4 \times 1 - 4 \times 0 = 4$$

**Conclusion.** Les trois intégrales valent 4, $2(1 - e^{-1}) \approx 1{,}264$ et 4.

:::

```python run
from math import exp, cos, pi
def rect(f, a, b, n=10_000):
    h = (b - a) / n
    return h * sum(f(a + (i + 0.5) * h) for i in range(n))
print("∫x³ ≈", round(rect(lambda x: x**3, 0, 2), 4))
print("∫e^(-0,5t) ≈", round(rect(lambda t: exp(-0.5 * t), 0, 2), 4), " formule :", round(2 * (1 - exp(-1)), 4))
print("∫4cos t ≈", round(rect(lambda t: 4 * cos(t), 0, pi / 2), 4))
```

![Trois aires : 1. sous x³ de 0 à 2, aire 4 ; 2. sous e^(−0,5 t) de 0 à 2, aire 1,264 ; 3. sous 4 cos t de 0 à π/2, aire 4](img/integ-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Sous $x^3$, l'aire est presque toute à droite, là où la courbe monte vite : $4 = 16 / 4$, le quart du rectangle $2 \times 8$.
- **Panneau 2.** Sous $e^{-0{,}5t}$, l'aire vaut $1{,}264 \approx 0{,}63 \times 2$, un peu plus de la moitié du rectangle $2 \times 1$.
- **Panneau 3.** Sous l'arche de $4\cos t$, l'aire vaut exactement 4, soit environ 64 % du rectangle $(\pi/2) \times 4 \approx 6{,}28$.
- **Interprétation.** Chaque aire se compare au rectangle qui encadre la courbe : elle en est une fraction.

## Exercice 2 — Navette qui dépasse puis recule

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

**Données.** $v(t) = 30 - 10t$ (m/min) pour $t \in [0 \,; 5]$.

**On cherche.** L'instant d'arrêt, le déplacement $\int_0^5 v$ et la distance $\int_0^5 |v|$.

**Raisonnement.** Démonstration directe : le signe de $v$, une primitive, puis la relation de Chasles là où $v$ change de signe.

**Étape 1.** $v(t) = 0 \iff t = 3$ ; $v$ est positive sur $[0 \,; 3]$ et négative sur $[3 \,; 5]$.

**Étape 2.** $X(t) = 30t - 5t^2$ est une primitive de $v$, donc :

$$\int_0^5 v(t)\,\mathrm{d}t = X(5) - X(0) = 150 - 125 = 25$$

**Étape 3.** Par la relation de Chasles, en découpant en 3 où $v$ change de signe :

$$\int_0^5 |v(t)|\,\mathrm{d}t = \int_0^3 v(t)\,\mathrm{d}t - \int_3^5 v(t)\,\mathrm{d}t = (X(3) - X(0)) - (X(5) - X(3)) = 45 - (-20) = 65$$

**Conclusion.** La navette s'arrête à $t = 3$ min ; son déplacement final est 25 m et la distance parcourue est 65 m (45 m aller, 20 m retour).

:::

```python run
v = lambda t: 30 - 10 * t
n = 100_000; h = 5 / n
ts = [(i + 0.5) * h for i in range(n)]
print("déplacement ≈", round(h * sum(v(t) for t in ts), 3), "m")
print("distance ≈", round(h * sum(abs(v(t)) for t in ts), 3), "m")
```

![1. La vitesse v(t) = 30 − 10t sur [0 ; 5] : aire positive 45 de 0 à 3 (aller), aire négative 20 de 3 à 5 (retour). 2. La position X(t) = 30t − 5t² monte jusqu'à 45 m en t = 3, puis redescend à 25 m](img/integ-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Le triangle bleu au-dessus de l'axe (aire 45) est l'aller ; le triangle orange en dessous (aire 20) est le retour, compté négativement : $45 - 20 = 25$.
- **Panneau 2.** La position monte jusqu'à 45 m, avec une tangente horizontale en $t = 3$ (vitesse nulle), puis redescend à 25 m.
- **Interprétation.** La distance parcourue additionne la montée et la descente : $45 + 20 = 65$ m.

## Exercice 3 — Énergie d'un cycle de presse (exercice pivot : bilan énergétique)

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

   $$\frac{9{,}46 \times 10^6}{3\,600} \approx 2\,627 \text{ kWh}$$

   soit environ **394 € par an**.

```python run
from math import exp
W1 = 30 * (1 - exp(-4))      # kJ, presse actuelle
W2 = 20 * (1 - exp(-8))      # kJ, servo-presse
gain_kWh = (W1 - W2) * 1e6 / 3600
print(f"W1 = {W1:.2f} kJ, W2 = {W2:.2f} kJ")
print(f"gain : {gain_kWh:.0f} kWh/an, soit {gain_kWh * 0.15:.0f} €/an")
```

::: demonstration

**Données.** $P(t) = 15\,e^{-t/2}$ et $P_2(t) = 20\,e^{-t}$ (kW) sur $[0 \,; 8]$ ; 1 kWh = 3 600 kJ ; 0,15 €/kWh.

**On cherche.** Les énergies par cycle, le coût de 10 000 cycles et le gain annuel sur un million de cycles.

**Raisonnement.** Démonstration directe : une primitive de chaque puissance donne l'énergie, puis la positivité de l'intégrale contrôle l'ordre de grandeur.

**Étape 1.** $-30\,e^{-t/2}$ est une primitive de $P$, donc :

$$W = \Big[-30\,e^{-t/2}\Big]_0^8 = -30\,e^{-4} + 30 = 30(1 - e^{-4}) \approx 29{,}45$$

**Étape 2.** Pour 10 000 cycles : $29{,}45 \times 10^4 \div 3\,600 \approx 81{,}8$ kWh, soit environ 12,3 €.

**Étape 3.** La fonction $P$ est positive et majorée par $P(0) = 15$ sur $[0 \,; 8]$ ; par positivité de l'intégrale, $W \le 15 \times 8 = 120$, et l'écart est grand car $P$ décroît vite. La valeur moyenne vaut $29{,}45 \div 8 \approx 3{,}7$ kW.

**Étape 4.** $-20\,e^{-t}$ est une primitive de $P_2$, donc $W_2 = 20(1 - e^{-8}) \approx 19{,}99$. Le gain vaut $W - W_2 \approx 9{,}46$ kJ par cycle, soit sur un million de cycles :

$$\frac{9{,}46 \times 10^6}{3\,600} \approx 2\,627 \text{ kWh}$$

**Conclusion.** La presse consomme environ 29,45 kJ par cycle (12,3 € pour 10 000 cycles), quatre fois moins que l'estimation de 120 kJ ; la servo-presse consomme 19,99 kJ et fait gagner environ 2 627 kWh, soit 394 € par an.

:::

```python run
from math import exp
W1, W2 = 30 * (1 - exp(-4)), 20 * (1 - exp(-8))
print(f"W1 = {W1:.2f} kJ ; 10 000 cycles : {W1 * 1e4 / 3600:.1f} kWh, {W1 * 1e4 / 3600 * 0.15:.1f} €")
print(f"puissance moyenne : {W1 / 8:.2f} kW ; W2 = {W2:.2f} kJ")
g = (W1 - W2) * 1e6 / 3600
print(f"gain : {g:.0f} kWh/an, {g * 0.15:.0f} €/an")
```

![Puissance de la presse P(t) = 15 e^(−t/2) (aire 29,45 kJ) et de la servo-presse P₂(t) = 20 e^(−t) (aire 19,99 kJ) sur 8 s ; le rectangle pointillé 15 kW × 8 s = 120 kJ de l'estimation fautive](img/integ-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle pointillé.** L'estimation du fournisseur : $15 \times 8 = 120$ kJ, bien plus que l'aire sous la courbe bleue (29,45 kJ).
- **Courbe orange.** La servo-presse part plus haut, mais retombe beaucoup plus vite : son aire vaut 19,99 kJ.
- **Interprétation.** **C'est l'aire qui se paie, pas le pic.**

**Décision : on choisit la servo-presse, qui économise environ 2 600 kWh et 394 € par an malgré son pic de puissance plus élevé (à vérifier : l'abonnement électrique doit accepter le pic de 20 kW).**

# Ce qu'il faut retenir

- L'intégrale est l'aire sous la courbe, limite des sommes de rectangles ; on la calcule avec une primitive :
  - $\boldsymbol{\displaystyle\int_a^b f(x)\,\mathrm{d}x = F(b) - F(a)}$, avec $\boldsymbol{F' = f}$
- Les primitives à connaître :
  - $\boldsymbol{x^n \;\to\; \dfrac{x^{n+1}}{n+1}}$
  - $\boldsymbol{e^{kt} \;\to\; \dfrac{e^{kt}}{k}}$
- La valeur moyenne est la hauteur du rectangle de même aire :
  - $\boldsymbol{\mu = \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,\mathrm{d}x}$
- Distance = intégrale de la vitesse ; énergie = intégrale de la puissance ; si la vitesse change de signe, on découpe.
- Image mentale : l'aire sous la courbe, découpée en rectangles de plus en plus fins.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une intégrale | primitive, puis $F(b) - F(a)$ | Exemple travaillé |
| Intégrer une puissance, une exponentielle | $\frac{x^{n+1}}{n+1}$, $\frac{e^{kt}}{k}$ | Exercice 1 |
| Approcher une intégrale numériquement | somme de rectangles au milieu | Exemple travaillé |
| Distance à partir d'une vitesse | $\int \lvert v \rvert$, découpé aux arrêts | Exercice 2 |
| Énergie à partir d'une puissance | $W = \int P\,\mathrm{d}t$ | Exercice 3 |
| Valeur moyenne | $\mu = \frac{1}{b-a}\int_a^b f$ | Les formules, exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calcul intégral : tout le cours en vidéo](https://youtu.be/pFKzXZrMVxs)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer une intégrale par calcul d'aire](https://youtu.be/jkxNKkmEXZA)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une intégrale à partir d'une primitive](https://youtu.be/Z3vKJJE57Uw)
- [YouTube — intégrale et aire sous la courbe, terminale](https://www.youtube.com/results?search_query=int%C3%A9grale+aire+sous+la+courbe+terminale)
- [YouTube — primitives, terminale](https://www.youtube.com/results?search_query=primitives+terminale+cours)
- [YouTube — valeur moyenne d'une fonction](https://www.youtube.com/results?search_query=valeur+moyenne+fonction+int%C3%A9grale+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
