---
titre: Exponentielle et logarithme
niveau: intermediaire
classe: Terminale
tags: [terminale, exponentielle, logarithme, refroidissement, demi-vie, croissance continue]
ordre: 5
resume: Quand le temps devient continu, la suite géométrique qⁿ devient eᵏᵗ, la seule fonction égale à sa propre dérivée. Le logarithme fait le chemin inverse : il retrouve le temps qu'il faut pour refroidir, fuir ou doubler.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [suites et limites](suites-limites.md), [dérivation](derivation-vitesse.md) · **Sert à** : [intégrales](integrales.md), [formules d'addition et complexes](../fil-3-trigonometrie/formules-addition.md) (fil 3), [équations différentielles](equations-differentielles.md), [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · fonction logarithme népérien : définition comme réciproque de l'exponentielle, relation fonctionnelle, dérivée, variations, limites ; équations et inéquations · la fonction exponentielle (définition, relation fonctionnelle, dérivée de t ↦ e^(at)) est au programme de spécialité de première (BO n° 14 du 2 avril 2026)

# Ce que la notion représente

## Du « par bonds » au « en continu »

Une suite géométrique avance **par bonds** : la cadence est multipliée par 1,08 à chaque heure pile, la valeur d'une machine par 0,88 à chaque anniversaire. Mais beaucoup de phénomènes d'atelier évoluent **à chaque instant** : une pièce qui refroidit, un réservoir qui fuit, une population de bactéries dans un fluide de coupe. Il n'y a plus d'escalier, mais une courbe lisse.

La fonction **exponentielle** est cette courbe lisse. Le facteur $1{,}08^n$ par heure devient $e^{0{,}077\,t}$, où $t$ peut prendre n'importe quelle valeur, 2 h comme 2 h 17 min. Aux heures entières, les deux donnent exactement la même chose ; entre elles, l'exponentielle remplit les marches.

## La fonction égale à sa propre dérivée

Le nombre $e \approx 2{,}718$ n'est pas choisi au hasard. La **fonction exponentielle**, notée $\exp$, est définie en première comme l'**unique fonction dérivable sur $\mathbb{R}$ telle que $f' = f$ et $f(0) = 1$** ; on note $e = \exp(1)$ et $\exp(x) = e^x$. Autrement dit, le coefficient directeur de sa tangente en chaque point est égal à sa valeur : en $x = 0$, elle vaut 1 et sa tangente a une pente de 1 ; en $x = 1$, elle vaut $e$ et sa pente vaut $e$. Plus elle est haute, plus elle monte vite. C'est la traduction exacte de « la croissance est proportionnelle à ce qu'on a déjà », la règle des pourcentages, mais à chaque instant.

## Le logarithme, machine à retrouver le temps

L'exponentielle répond à « combien au bout du temps $t$ ? ». La question inverse est aussi fréquente à l'atelier : « **au bout de combien de temps** la pièce sera-t-elle à 100 °C ? ». Le **logarithme népérien** $\ln$ est la machine inverse (sa **fonction réciproque**, au programme de terminale) : pour tout réel $y > 0$, l'équation $e^x = y$ a une unique solution, notée $x = \ln y$. Les courbes de $\exp$ et de $\ln$ sont symétriques par rapport à la droite $y = x$.

```mermaid
flowchart TB
    S["Suite géométrique :<br/>× q à chaque bond"] --> E["Exponentielle :<br/>y₀ · eᵏᵗ en continu"]
    E --> D["Dérivée :<br/>(eᵏᵗ)′ = k · eᵏᵗ"]
    E --> L["Logarithme :<br/>retrouver le temps t"]
    L --> T["t = ln(y / y₀) / k"]
```

> **À retenir** : $e^{a+b} = e^a \times e^b$ : l'exponentielle **transforme les additions en multiplications** (ajouter du temps, c'est multiplier la grandeur). Le logarithme fait l'inverse : il transforme les multiplications en additions, et il **retrouve le temps**.

# Les formules

## Propriétés de l'exponentielle

$$e^0 = 1$$

$$e^{a+b} = e^a \times e^b$$

$$\left(e^{x}\right)' = e^{x}$$

$$\left(e^{kt}\right)' = k\,e^{kt}$$

L'exponentielle est toujours strictement positive et croissante. Avec un $k$ négatif, $e^{kt}$ décroît vers 0 sans jamais l'atteindre.

**Ce que cela représente.** Panneau 1 du premier dessin : les points de la suite $1{,}08^n$ et la courbe $e^{0{,}077\,t}$ qui passe exactement par eux, car $\ln 1{,}08 \approx 0{,}077$. Panneau 2 : la courbe $e^x$ et ses tangentes en $x = 0$ (pente 1, passe par $(0 \,; 1)$) et en $x = 1$ (pente $e \approx 2{,}72$, passe par $(1 \,; 2{,}72)$) : la pente est égale à la hauteur.

![1. La suite 1,08ⁿ en escalier (n de 0 à 9) et la courbe lisse e^(0,077 t) qui passe par tous ses points. 2. La courbe eˣ avec sa tangente en 0 (pente 1) et en 1 (pente e ≈ 2,72) : en chaque point, la pente est égale à la valeur](img/expo-continu.svg)

## Le logarithme népérien

Pour $x > 0$, $\ln x$ est le nombre dont l'exponentielle vaut $x$ :

$$e^{\ln x} = x \qquad \ln\left(e^{x}\right) = x$$

$$\ln 1 = 0 \qquad \ln e = 1$$

$$\ln(a\,b) = \ln a + \ln b$$

$$\ln\left(a^n\right) = n \ln a$$

$\ln x$ est négatif pour $0 < x < 1$, positif pour $x > 1$.

**Ce que cela représente.** Les courbes de $e^x$ et de $\ln x$ sont le **reflet** l'une de l'autre dans le miroir $y = x$ : le point $(0 \,; 1)$ de l'exponentielle devient $(1 \,; 0)$ sur le logarithme, $(1 \,; e)$ devient $(e \,; 1)$. Lire $\ln 10 \approx 2{,}30$, c'est lire à l'envers sur l'exponentielle le temps qu'il faut pour monter à 10.

![Les courbes eˣ et ln x, symétriques par rapport à la droite y = x ; les points (0 ; 1) et (1 ; 0), (1 ; e) et (e ; 1) se correspondent ; ln x est négatif entre 0 et 1](img/expo-ln.svg)

## Le modèle continu et le temps pour atteindre une valeur

Une grandeur qui évolue en continu au taux $k$ (en « par minute », « par heure ») :

$$y(t) = y_0\,e^{k t}$$

Croissance si $k > 0$, décroissance si $k < 0$. Pour trouver l'instant où $y$ atteint une valeur donnée, on prend le logarithme :

$$t = \frac{1}{k}\,\ln\frac{y}{y_0}$$

Pour une décroissance, la **demi-vie** est le temps au bout duquel la grandeur est divisée par 2 :

$$t_{1/2} = \frac{\ln 2}{|k|}$$

**Ce que cela représente.** Avec $k = -0{,}02$ par minute,

$$t_{1/2} = \frac{0{,}693}{0{,}02} \approx 34{,}7\text{ min}$$

Sur le dessin, partant de 100, on lit 50 à 34,7 min, 25 à 69,3 min, 12,5 à 104 min : chaque demi-vie divise par deux, **quel que soit le point de départ**. C'est la marque d'une exponentielle.

![Décroissance 100 × e^(−0,02 t) : 50 à 34,7 min, 25 à 69,3 min, 12,5 à 104 min ; chaque demi-vie de 34,7 min divise la valeur par deux](img/expo-demivie.svg)

## Le refroidissement

Une pièce chaude dans un atelier à $T_a$ ne tend pas vers 0 °C mais vers $T_a$ : c'est l'**écart** à l'ambiance qui décroît en exponentielle.

$$T(t) = T_a + (T_0 - T_a)\,e^{-k t}$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $y_0$, $T_0$ | valeur au départ | 800 °C en sortie de four |
| $k$ | taux continu, en 1/min ou 1/h | 0,02 par minute |
| $T_a$ | valeur d'équilibre | 20 °C, l'air de l'atelier |
| $t_{1/2}$ | demi-vie | 34,7 min pour diviser l'écart par 2 |
| $\ln$ | logarithme népérien | « au bout de combien de temps ? » |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Suites géométriques :<br/>× q par bonds"] --> E["Exponentielle :<br/>eᵏᵗ en continu"]
    D["Dérivation"] --> E
    E --> I["Intégrales :<br/>aire sous eᵏᵗ"]
    E --> C["Complexes :<br/>eⁱᶿ fait tourner (fil 3)"]
    E --> Q["Équations différentielles :<br/>y′ = k · y"]
    E --> F["Fiabilité :<br/>R(t) = e^(−λt) (fil 4)"]
```

Le chapitre [suites](suites-limites.md) multipliait par $q$ à chaque étape ; l'exponentielle le fait à chaque instant. Sa propriété $(e^{kt})' = k\,e^{kt}$ dit que sa vitesse de variation est proportionnelle à sa valeur : c'est exactement l'équation $y' = k\,y$, la plus simple des [équations différentielles](equations-differentielles.md), qui décrit refroidissement, charge d'un condensateur et amortissement.

Avec un exposant imaginaire, $e^{i\theta}$ fait tourner les [nombres complexes](../fil-3-trigonometrie/formules-addition.md) ; et la loi de survie d'un composant sans usure, $R(t) = e^{-\lambda t}$, est au cœur de la [fiabilité](../fil-4-statistiques/fiabilite.md).

# Exemple travaillé

**Refroidissement en sortie de four.** Une pièce sort du four à 800 °C dans un atelier à 20 °C. Sa température suit (°C, $t$ en minutes) :

$$T(t) = 20 + 780\,e^{-0{,}02\,t}$$

**Étape 1, lire le modèle.** $T_a = 20$ °C, écart initial $780$ °C, $k = 0{,}02$ par minute. L'écart est divisé par 2 toutes les

$$\frac{\ln 2}{0{,}02} \approx 34{,}7\text{ min}$$

**Étape 2, température après 1 h.**

$$T(60) = 20 + 780\,e^{-1{,}2} \approx 20 + 780 \times 0{,}301 \approx 255 \text{ °C}$$

**Étape 3, quand atteint-elle 100 °C ?** On isole l'exponentielle, puis on prend le logarithme :

$$780\,e^{-0{,}02\,t} = 80$$

$$e^{-0{,}02\,t} = \frac{80}{780}$$

$$-0{,}02\,t = \ln\frac{80}{780}$$

$$t = \frac{\ln 9{,}75}{0{,}02} \approx \frac{2{,}277}{0{,}02} \approx 114 \text{ min}$$

**Étape 4, vérifier.** $T(114) = 20 + 780\,e^{-2{,}28} \approx 20 + 780 \times 0{,}102 \approx 100$ ✓.

![1. La courbe T(t) = 20 + 780 e^(−0,02 t) pour t de 0 à 240 min, qui tend vers 20 °C ; points (60 ; 255) et (114 ; 100). 2. Le logarithme de l'écart, ln(T − 20) = 6,66 − 0,02 t, est une droite de pente −0,02 : 6,66 au départ, 4,38 quand T = 100 °C](img/expo-graphe-ex.svg)

**Sur le graphe.** Panneau 1 : la température chute vite au début (l'écart est grand, donc la pente aussi), puis de plus en plus lentement, et se couche sur l'asymptote de 20 °C. On lit 255 °C à 60 min et 100 °C à 114 min. Panneau 2 : si l'on trace le **logarithme de l'écart**, la courbe devient une **droite** de pente $-0{,}02$, de $\ln 780 \approx 6{,}66$ à $\ln 80 \approx 4{,}38$. C'est ainsi qu'on vérifie, sur des mesures réelles, qu'un refroidissement est exponentiel, et qu'on en trouve $k$ par une [droite des moindres carrés](../fil-5-algorithmique/moindres-carres.md).

# Pièges classiques

> **Piège classique** : mal saisir l'exposant. Dans $e^{-0{,}02t}$, l'exposant est **tout** le produit $-0{,}02\,t$. À la calculatrice ou en Python, on écrit `exp(-0.02*t)` avec les parenthèses ; sinon on calcule $e^{-0{,}02} \times t$.

> **Piège n°2** : oublier la température ambiante. Ce n'est pas la température qui décroît en exponentielle, c'est **l'écart** à l'ambiance. Écrire $T(t) = 800\,e^{-0{,}02t}$ ferait descendre la pièce vers 0 °C dans un atelier à 20 °C.

> **Piège n°3** : inventer des règles pour $\ln$. $\ln a + \ln b = \ln(a\,b)$, mais $\ln(a + b)$ ne se simplifie **pas**, et $\ln$ n'existe que pour des nombres strictement positifs. Le logarithme d'un nombre entre 0 et 1 est **négatif** : c'est normal quand on remonte une décroissance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Temps de doublement

Une cadence croît au taux continu de 8 % par heure : $P(t) = P_0\,e^{0{,}08\,t}$.

1. Au bout de combien de temps la cadence a-t-elle doublé ?
2. Comparer avec la croissance par bonds $P_0 \times 1{,}08^n$ du chapitre [suites](suites-limites.md).

**Solution**

1. **On cherche $t$ tel que $e^{0{,}08\,t} = 2$.**

   $$0{,}08\,t = \ln 2$$

   $$t = \frac{\ln 2}{0{,}08} \approx \frac{0{,}693}{0{,}08} \approx 8{,}66 \text{ h}$$

2. **Par bonds**, on cherche $n$ tel que $1{,}08^n = 2$ :

   $$n = \frac{\ln 2}{\ln 1{,}08} \approx \frac{0{,}693}{0{,}077} \approx 9{,}0 \text{ h}$$

   Le doublement continu est un peu plus rapide : 8 % appliqués à chaque instant rapportent un peu plus que 8 % appliqués une fois par heure ($e^{0{,}08} \approx 1{,}0833$, soit +8,33 % par heure).

::: demonstration

**Données.** $P(t) = P_0\,e^{0{,}08\,t}$ en continu ; $P_0 \times 1{,}08^n$ par bonds.

**On cherche.** Les temps de doublement des deux modèles.

**Étape 1.** $P(t) = 2P_0 \iff e^{0{,}08\,t} = 2$. Comme $\ln$ est la réciproque de $\exp$ :

$$0{,}08\,t = \ln 2 \iff t = \frac{\ln 2}{0{,}08} \approx 8{,}66$$

**Étape 2.** Par bonds, $1{,}08^n = 2$. Par $\ln(a^n) = n \ln a$ :

$$n \ln 1{,}08 = \ln 2 \iff n = \frac{\ln 2}{\ln 1{,}08} \approx 9{,}01$$

**Étape 3.** En une heure, le modèle continu multiplie par $e^{0{,}08} \approx 1{,}0833 > 1{,}08$ : il croît un peu plus vite.

**Conclusion.** La cadence double en 8,66 h environ en continu, contre 9 h environ par bonds de 8 % par heure.

:::

```python run
from math import exp, log
print("continu :", round(log(2) / 0.08, 2), "h ; par bonds :", round(log(2) / log(1.08), 2), "h")
print("coefficient horaire continu :", round(exp(0.08), 4))
```

![Les courbes e^(0,08 t) (continu) et les points 1,08ⁿ (par bonds) pour t de 0 à 12 h ; la ligne y = 2 est atteinte à 8,66 h en continu et à 9,0 h par bonds](img/expo-graphe-ex1.svg)

**Sur le graphe.** La courbe continue est toujours un peu au-dessus des points de la suite, et l'écart grandit. Elle coupe la ligne du doublement à 8,66 h ; les points de la suite la franchissent à 9 h. Les deux modèles sont proches pour un petit taux : on choisit celui qui colle au phénomène (bonds ou continu).

## Exercice 2 — Fuite d'un réservoir d'air

Le réservoir d'air comprimé d'un poste de bridage fuit : la pression suit $p(t) = 6\,e^{-k\,t}$ (bar, $t$ en minutes). On mesure 6 bar à l'arrêt du compresseur, puis 5,4 bar 10 minutes plus tard. Les vérins de bridage ont besoin d'au moins 4 bar.

1. Calculer le taux de fuite $k$.
2. Combien de temps peut-on travailler compresseur arrêté ?

**Solution**

1. **Trouver $k$ à partir de deux mesures.**

   $$6\,e^{-10\,k} = 5{,}4$$

   $$e^{-10\,k} = 0{,}9$$

   $$k = -\frac{\ln 0{,}9}{10} = \frac{\ln(6/5{,}4)}{10} \approx 0{,}0105 \text{ par minute}$$

2. **Temps pour descendre à 4 bar.**

   $$t = \frac{\ln(6/4)}{k} = \frac{\ln 1{,}5}{0{,}0105} \approx \frac{0{,}405}{0{,}0105} \approx 38{,}5 \text{ min}$$

   Vérification : $p(38{,}5) = 6\,e^{-0{,}0105 \times 38{,}5} \approx 6 \times 0{,}667 = 4{,}0$ bar ✓.

::: demonstration

**Données.** $p(t) = 6\,e^{-kt}$ ; $p(10) = 5{,}4$ bar ; besoin d'au moins 4 bar.

**On cherche.** $k$, puis la durée pendant laquelle $p(t) \ge 4$.

**Étape 1.** $6\,e^{-10k} = 5{,}4 \iff e^{-10k} = 0{,}9 \iff -10k = \ln 0{,}9$, donc :

$$k = -\frac{\ln 0{,}9}{10} \approx 0{,}01054$$

**Étape 2.** La fonction $t \mapsto 6\,e^{-kt}$ est strictement décroissante (car $-k < 0$). On résout :

$$6\,e^{-kt} \ge 4 \iff e^{-kt} \ge \frac{2}{3} \iff -kt \ge \ln\frac{2}{3} \iff t \le \frac{\ln 1{,}5}{k}$$

car $\ln$ est strictement croissante.

**Étape 3.** Numériquement :

$$t \le \frac{\ln 1{,}5}{0{,}01054} \approx 38{,}5$$

**Conclusion.** Le taux de fuite vaut environ 0,0105 par minute et l'on peut travailler environ 38,5 min compresseur arrêté.

:::

```python run
from math import exp, log
k = -log(0.9) / 10
t = log(1.5) / k
print(f"k = {k:.5f} /min ; t = {t:.1f} min ; p(t) = {6 * exp(-k * t):.3f} bar ; p(10) = {6 * exp(-k * 10):.2f} bar")
```

![La pression p(t) = 6 e^(−0,0105 t) pour t de 0 à 70 min : 5,4 bar à 10 min (mesure), 4 bar à 38,5 min (minimum des vérins), 3,2 bar à 60 min](img/expo-graphe-ex2.svg)

**Sur le graphe.** Les deux points mesurés (0 ; 6) et (10 ; 5,4) suffisent à fixer toute la courbe. La ligne des 4 bar est coupée à 38,5 min : au-delà, le bridage n'est plus garanti. Une fuite « de 10 % en 10 minutes » ne vide donc pas le réservoir en 100 minutes : la perte ralentit avec la pression.

## Exercice 3 — Quand mesurer après traitement thermique ? (exercice pivot : contrôle qualité)

**Énoncé.** Après revenu, des arbres sont mesurés sur une machine à mesurer tridimensionnelle. La mesure n'est fiable qu'en dessous de 70 °C (dilatation et limite du palpeur). Les pièces sortent à 620 °C dans un atelier à 20 °C ; pour les arbres habituels, le refroidissement suit

$$T(t) = 20 + 600\,e^{-0{,}03\,t} \qquad (\text{°C}, \; t \text{ en min})$$

![Une pièce sort du four de revenu à 620 °C et refroidit à l'air de l'atelier à 20 °C ; une sonde mesure sa température ; la machine à mesurer n'accepte la pièce qu'en dessous de 70 °C](img/expo-four.svg)

1. Quelle est la température après 30 min ? Après 2 h ?
2. À partir de quel instant peut-on mesurer ?
3. L'atelier applique la règle « on mesure après 1 h 30 ». Est-ce sûr pour ces arbres ?
4. Un nouveau lot d'arbres plus massifs refroidit moins vite : $k = 0{,}025$ par minute. La règle tient-elle encore ? Quelle consigne fixer ?

**Solution**

1. **Remplacer $t$.**

   $$T(30) = 20 + 600\,e^{-0{,}9} \approx 20 + 600 \times 0{,}407 \approx 264 \text{ °C}$$

   $$T(120) = 20 + 600\,e^{-3{,}6} \approx 20 + 600 \times 0{,}027 \approx 36 \text{ °C}$$

2. **Résoudre $T(t) \le 70$.**

   $$600\,e^{-0{,}03\,t} \le 50$$

   $$e^{-0{,}03\,t} \le \frac{1}{12}$$

   $$t \ge \frac{\ln 12}{0{,}03} \approx \frac{2{,}485}{0{,}03} \approx 83 \text{ min}$$

3. **À 90 min**, $T = 20 + 600\,e^{-2{,}7} \approx 60$ °C : c'est bon, mais avec seulement 7 min de marge.

4. **Pour les arbres massifs**, avec $k = 0{,}025$ :

   $$t \ge \frac{\ln 12}{0{,}025} \approx 99 \text{ min}$$

   À 90 min, $T = 20 + 600\,e^{-2{,}25} \approx 83$ °C : **trop chaud**, la mesure serait faussée. À 120 min, $T = 20 + 600\,e^{-3} \approx 50$ °C : bon.

```python run
from math import exp, log
for k in (0.03, 0.025):
    t_min = log(12) / k
    T90 = 20 + 600 * exp(-k * 90)
    T120 = 20 + 600 * exp(-k * 120)
    print(f"k = {k} : mesurable après {t_min:.0f} min ; T(90) = {T90:.0f} °C ; T(120) = {T120:.0f} °C")
```

::: demonstration

**Données.** $T(t) = 20 + 600\,e^{-kt}$ avec $k = 0{,}03$ puis $k = 0{,}025$ ; mesure possible si $T \le 70$.

**On cherche.** $T(30)$, $T(120)$, l'instant à partir duquel $T \le 70$, et la validité de la règle « 1 h 30 ».

**Étape 1.** Pour $k = 0{,}03$ : $T(30) = 20 + 600\,e^{-0{,}9} \approx 264$ et $T(120) = 20 + 600\,e^{-3{,}6} \approx 36$.

**Étape 2.** Pour tout $k > 0$, $\ln$ étant strictement croissante :

$$T(t) \le 70 \iff e^{-kt} \le \frac{50}{600} = \frac{1}{12} \iff -kt \le -\ln 12 \iff t \ge \frac{\ln 12}{k}$$

**Étape 3.** Pour $k = 0{,}03$, la condition donne $t \ge 82{,}8$ min environ ; 90 min conviennent ($T(90) \approx 60$).

**Étape 4.** Pour $k = 0{,}025$, elle donne $t \ge 99{,}4$ min environ ; 90 min ne conviennent pas ($T(90) \approx 83$), 120 min conviennent ($T(120) \approx 50$).

**Conclusion.** On peut mesurer après 83 min pour les arbres habituels et après 100 min pour les arbres massifs ; la règle « 1 h 30 » ne tient plus pour les seconds, et la consigne de 2 h convient aux deux.

:::

```python run
from math import exp, log
T = lambda t, k: 20 + 600 * exp(-k * t)
print("k = 0,03 : T(30) =", round(T(30, 0.03)), "°C ; T(120) =", round(T(120, 0.03)), "°C")
for k in (0.03, 0.025):
    print(f"k = {k} : seuil {log(12) / k:.1f} min ; T(90) = {T(90, k):.0f} °C ; T(120) = {T(120, k):.0f} °C")
```

![1. Refroidissement T(t) = 20 + 600 e^(−k t) pour k = 0,03 (arbres habituels) et k = 0,025 (arbres massifs), t de 0 à 180 min. 2. Zoom de 60 à 150 min : ligne des 70 °C coupée à 83 min et à 99 min ; à 90 min : 60 °C et 83 °C ; à 120 min : 36 °C et 50 °C](img/expo-graphe-ex3.svg)

**Sur le graphe.** Panneau 1 : les deux courbes partent de 620 °C et descendent vers 20 °C ; tout se joue dans le rectangle violet, agrandi au panneau 2. La ligne des 70 °C est coupée à 83 min pour les arbres habituels, à 99 min pour les massifs. La verticale « 1 h 30 » passe sous la ligne pour les premiers, mais **au-dessus** pour les seconds (83 °C) : la règle d'habitude échoue dès que la pièce change. La verticale « 2 h » est sous la ligne pour les deux.

**Décision : fixer la consigne à 2 h d'attente (36 °C et 50 °C), et pour toute nouvelle pièce, calculer $t = \frac{\ln 12}{k}$ à partir d'une courbe de refroidissement mesurée, plutôt que d'appliquer la règle des 1 h 30.**

# Ce qu'il faut retenir

- L'exponentielle transforme les additions en multiplications, et elle est égale à sa dérivée :
  - $\boldsymbol{e^{a+b} = e^a \times e^b}$
  - $\boldsymbol{\left(e^{k t}\right)' = k\,e^{k t}}$
- Le logarithme est la machine inverse :
  - $\boldsymbol{\ln\left(e^{x}\right) = x}$
  - $\boldsymbol{\ln(a\,b) = \ln a + \ln b}$
- Modèle continu, et temps pour atteindre une valeur :
  - $\boldsymbol{y(t) = y_0\,e^{k t}}$
  - $\boldsymbol{t = \dfrac{1}{k} \ln\dfrac{y}{y_0}}$
- Refroidissement : c'est l'écart à l'ambiance qui décroît :
  - $\boldsymbol{T(t) = T_a + (T_0 - T_a)\,e^{-k t}}$
- Image mentale : l'escalier de la suite lissé en courbe, et son reflet $\ln$ dans le miroir de la première bissectrice, $\boldsymbol{y = x}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser une évolution continue | $y(t) = y_0\,e^{kt}$ | Les formules |
| Trouver le temps pour atteindre une valeur | $t = \frac{1}{k}\ln\frac{y}{y_0}$ | Exemple travaillé |
| Trouver $k$ à partir de deux mesures | $k = \frac{1}{t}\ln\frac{y}{y_0}$ | Exercice 2 |
| Calculer une demi-vie, un doublement | $\frac{\ln 2}{\lvert k \rvert}$ | Exercice 1 |
| Modéliser un refroidissement | $T_a + (T_0 - T_a)\,e^{-kt}$ | Exercice 3 |
| Vérifier qu'un phénomène est exponentiel | $\ln$ de l'écart en fonction de $t$ : une droite | Exemple travaillé |

# Ressources et liens

- [YouTube — fonction exponentielle, terminale](https://www.youtube.com/results?search_query=fonction+exponentielle+terminale+cours)
- [YouTube — logarithme népérien, terminale](https://www.youtube.com/results?search_query=logarithme+n%C3%A9p%C3%A9rien+terminale+cours)
- [YouTube — loi de refroidissement de Newton](https://www.youtube.com/results?search_query=loi+de+refroidissement+de+newton+exponentielle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
