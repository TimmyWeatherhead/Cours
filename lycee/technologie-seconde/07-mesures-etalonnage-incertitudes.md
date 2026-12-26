---
id: Timmy-TEC-2DE-META-001
titre: Mesures et capteurs — chaîne de mesure, étalonnage, incertitudes
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, mesure, capteur 4-20 mA, chaîne de mesure, étalonnage, moindres carrés, incertitude, écart type]
ordre: 7
resume: Une chaîne de mesure complète va du capteur (4-20 mA) au conditionneur, au shunt (U = R I), au CAN, à l'API et à l'IHM. L'étalonnage trace la droite des moindres carrés I = a p + b (deux formules de la pente), donne l'erreur de linéarité, et l'incertitude élargie U = k s (k = 2). Fil rouge : le vacuostat 0-1 bar des ventouses de la cellule.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [la chaîne d'information en 3e](../../college/technologie-3eme/03-chaine-information.md) · [signaux et codage en 3e](../../college/technologie-3eme/07-signaux-codage-information.md) · [chaîne d'information : CAN, Shannon](03-chaine-information-capteurs-can.md) · [automatique](04-automatique-grafcet-api-scrutation.md) · **Sert à** : [gestion de projet industriel](09-gestion-projet-industriel.md) (contrôle qualité)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · « Mesure et incertitudes » : dispersion, incertitude-type et écriture d'un résultat

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». La droite des moindres carrés et l'incertitude élargie sont étudiées plus tard. La calculatrice fait ces calculs.

**À la fin de ce cours, vous saurez :**

- décrire une chaîne de mesure 4-20 mA ;
- passer d'une pression à un courant puis à une tension (exercices 1, 2 et 4) ;
- calculer le pas d'un convertisseur (exercice 3) ;
- juger l'écart d'un capteur à sa droite (exercice 5) ;
- lire une mesure avec son incertitude (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La chaîne de mesure complète

Une **chaîne de mesure** relie le mesurande (ici la dépression du vacuostat) à l'affichage. Le **capteur** transforme 0 à 1 bar en 4 à 20 mA. Un **conditionneur** amplifie et filtre. Une résistance de 250 Ω, le **shunt**, change le courant en tension : $U = R \times I$, de 1 à 5 V.

Puis le **CAN** (convertisseur analogique-numérique), l'**API** (automate programmable industriel) et l'**IHM** (interface homme-machine, l'écran). La boucle 4–20 mA a l'avantage de distinguer « capteur débranché » (0 mA) de « mesure nulle » (4 mA).

::: facile
Le capteur sort un courant 4-20 mA.
Une résistance de 250 ohm le convertit en 1-5 V.
Le CAN (convertisseur analogique-numérique) numérise la tension.
L'API (automate programmable industriel) calcule la valeur en bar.
Un écran l'affiche.
:::

## Étalonner, c'est tracer la droite réelle

L'**étalonnage** compare le capteur à une **référence** (étalon) en plusieurs points : on obtient des couples $(x_i ; y_i)$ et on trace la **droite des moindres carrés** $y = a x + b$.

L'**erreur de linéarité** est l'écart maximal entre les points mesurés et la droite. L'**incertitude élargie** $U = k \times s$ (avec $k = 2$, soit environ 95 %) caractérise la dispersion. La lettre $U$ désigne aussi la tension : l'unité, V ou mA, lève le doute.

![Le capteur donne 4 à 20 mA, une résistance de 250 Ω en fait 1 à 5 V, le convertisseur en fait un nombre et l'automate calcule la pression ; sur l'échelle, 0 mA signale un fil coupé et 4 mA une pression nulle](img/07-chaine-mesure.svg)

::: facile
On applique des pressions bien connues.
On note le courant donné par le capteur.
On trace la droite la plus proche des points.
Ensuite, un courant lu donne une pression.
L'incertitude dit de combien on peut se tromper.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Boucle 4-20 mA | $I$ | $I = 4 + 16 \times \dfrac{p}{p_{max}}$ | mA |
| Shunt | $U$ | $U = R \times I$ | V |
| Pente (moindres carrés) | $a$ | $a = \dfrac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \dfrac{\sum x_i y_i - n \bar{x} \bar{y}}{\sum x_i^2 - n \bar{x}^2}$ | unité de y / unité de x |
| Ordonnée à l'origine | $b$ | $b = \bar{y} - a \bar{x}$ | unité de y |
| Écart type des résidus | $s$ | $s = \sqrt{\dfrac{\sum (y_i - \hat{y}_i)^2}{n - 2}}$ | unité de y |
| Incertitude élargie | $U$ | $U = k \, s$ (k = 2) | unité de y |
| Lecture inverse | $p$ | $p = \dfrac{I - b}{a}$ | unité de x |

## Le regard du Système international

- **Ampère** A (avec $1\,\text{mA} = 10^{-3}\,\text{A}$), **volt** V, **ohm** $\Omega$ : $U = R I$ donne $\Omega \times A = V$ ✓. La pente $a = 15{,}96\,\text{mA/bar} = 0{,}01596\,\text{A/bar}$ ; en SI avec des pascals : $1\,\text{bar} = 10^5\,\text{Pa}$, donc $a = 1{,}596 \times 10^{-7}\,\text{A/Pa}$. Le bar n'est pas SI : convertir avant.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $U = R I$ | Ω × A | V ✓ |
| $I = 4 + 16 \, p/p_{max}$ | mA + mA | mA ✓ |
| $a$ (pente) | mA/bar | mA/bar ✓ |
| $s$, $U = k s$ | mA | mA ✓ |
| $p = (I-b)/a$ | mA / (mA/bar) | bar ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaîne d'information (ch. 3) :<br/>capteur, CAN, Shannon"] --> B["Mesures (ch. 7) :<br/>étalonnage, incertitudes"]
    B --> C["Gestion de projet (ch. 9) :<br/>contrôle qualité, recette"]
```

Le vacuostat des ventouses (fil rouge 3e : dépression 0,6 bar) doit être étalonné : c'est lui qui dit « la ventouse tient le carton ». Ce chapitre donne la droite de conversion et l'incertitude de la mesure.

# Exemple travaillé

**Étalonner le vacuostat 0–1 bar (sortie 4–20 mA) de la cellule.** Cinq points de référence donnent : $(0 ; 4{,}02)$, $(0{,}25 ; 8{,}05)$, $(0{,}5 ; 12{,}01)$, $(0{,}75 ; 16{,}03)$, $(1 ; 19{,}98)$ (p en bar, I en mA). Calculer $\bar{x}$, $\bar{y}$, la pente $a$ par les deux formules, l'ordonnée $b$, l'erreur de linéarité maximale, l'écart type $s$, l'incertitude élargie $U = 2s$, puis lire la mesure $I = 12{,}10\,\text{mA}$.

**Étape 1, les moyennes.** $\bar{x} = (0 + 0{,}25 + 0{,}5 + 0{,}75 + 1)/5 = 0{,}5\,\text{bar}$ ; $\bar{y} = (4{,}02 + 8{,}05 + 12{,}01 + 16{,}03 + 19{,}98)/5 = 60{,}09/5 = 12{,}018\,\text{mA}$.

**Étape 2, la pente par deux chemins.** Chemin 1 : $\sum (x_i - \bar{x})(y_i - \bar{y}) = 9{,}975$ et $\sum (x_i - \bar{x})^2 = 0{,}625$, donc $a = 9{,}975/0{,}625 = 15{,}96\,\text{mA/bar}$. Chemin 2 : $\sum x_i y_i = 40{,}02$, $\sum x_i^2 = 1{,}875$, donc $a = (40{,}02 - 5 \times 0{,}5 \times 12{,}018)/(1{,}875 - 5 \times 0{,}25) = 9{,}975/0{,}625 = 15{,}96\,\text{mA/bar}$ ✓. Ordonnée : $b = \bar{y} - a \bar{x} = 12{,}018 - 15{,}96 \times 0{,}5 = 4{,}038\,\text{mA}$. Droite : $I = 15{,}96 \, p + 4{,}038$.

**Étape 3, l'erreur de linéarité.** Résidus $y_i - \hat{y}_i$ : $-0{,}018$ ; $+0{,}022$ ; $-0{,}008$ ; $+0{,}022$ ; $-0{,}018\,\text{mA}$. Erreur max : $0{,}022\,\text{mA}$, soit $\dfrac{0{,}022}{16} \times 100 = 0{,}1375\,\%$ de la pleine échelle (16 mA), et $0{,}022/15{,}96 = 1{,}38\,\text{mbar}$ en pression.

**Étape 4, l'incertitude élargie.** $s = \sqrt{\dfrac{\sum \text{résidus}^2}{n-2}} = \sqrt{\dfrac{0{,}00168}{3}} = 0{,}0237\,\text{mA}$. Avec $k = 2$, valeur courante : $U = 2 s = 0{,}0473\,\text{mA}$, soit en pression $U_p = U/a = 0{,}0473/15{,}96 = 2{,}97\,\text{mbar}$. Contrôle par l'autre chemin : $SS_{res} = \sum y_i^2 - b \sum y_i - a \sum x_i y_i = 0{,}00168$ ✓.

**Étape 5, lecture d'une mesure.** $I = 12{,}10\,\text{mA}$ : $p = \dfrac{I - b}{a} = \dfrac{12{,}10 - 4{,}038}{15{,}96} = \dfrac{8{,}062}{15{,}96} = 0{,}50514\,\text{bar} \approx 0{,}505\,\text{bar} \pm 0{,}003\,\text{bar}$. Le cahier des charges demande 0,6 bar. Même avec l'incertitude, on est en dessous : l'automate doit attendre avant de soulever le carton.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P = [0.0, 0.25, 0.5, 0.75, 1.0]
I = [4.02, 8.05, 12.01, 16.03, 19.98]
n = len(P)
xb, yb = sum(P) / n, sum(I) / n
a = sum((x - xb) * (y - yb) for x,
        y in zip(P, I)) / sum((x - xb) ** 2 for x in P)
a2 = (sum(x * y for x,
      y in zip(P, I)) - n * xb * yb) / (sum(x * x for x in P) - n * xb * xb)
b = yb - a * xb
print("x barre =", fr(xb, 2), "bar ; y barre =", fr(yb, 3), "mA ; pente a =",
      fr(a, 2), "= chemin2", fr(a2, 2), "mA/bar ; b =", fr(b, 3), "mA")
res = [y - (a * x + b) for x, y in zip(P, I)]
import math
s = math.sqrt(sum(r * r for r in res) / (n - 2))
print("residus :", [fr(r, 3) for r in res])
print("erreur max =", fr(max(abs(r) for r in res), 3), "mA =",
      fr(max(abs(r) for r in res) / 16 * 100, 4), "% PE ; s =", fr(s, 4),
      "mA ; U = 2s =", fr(2 * s, 4), "mA =", fr(2 * s / a * 1000, 2), "mbar")
print("lecture I = 12,10 mA : p = (I - b)/a =", fr((12.10 - b) / a, 5),
      "bar +/-", fr(2 * s / a, 3), "bar (approche)")
```

![Cinq points rouges de 0 à 1 bar sont presque exactement sur une droite montante, de 4 mA à 20 mA ; le point de 0,5 bar est à 12,01 mA](img/07-droite-etalonnage.svg)

**Sur le graphe.**

- **Droite.** $I = 15{,}96 \, p + 4{,}038$ : pente $15{,}96\,\text{mA/bar}$, ordonnée à l'origine $4{,}038\,\text{mA}$ (les 4 mA de la boucle, plus un petit décalage).
- **Points rouges.** Les 5 points d'étalonnage ; l'écart max à la droite est $0{,}022\,\text{mA}$.
- **Interprétation.** Pour lire une pression, on part de $I$ sur l'axe vertical, on rejoint la droite, on descend sur $p$ : c'est $p = (I-b)/a$.

# Pièges classiques

> **Piège classique** : un seul point d'étalonnage. Avec un seul point, on « calibre » en supposant $b = 4$ mA exact : ici le vrai $b$ vaut $4{,}038\,\text{mA}$, d'où une erreur systématique. **Détection** : au moins 5 points répartis sur la plage.

> **Piège n°2** : mA contre A. La pente $15{,}96\,\text{mA/bar}$ vaut $0{,}01596\,\text{A/bar}$ en SI. Oublier le ÷1000 fausse $U = R I$ d'un facteur 1000. **Détection** : $1\,\text{mA} = 10^{-3}\,\text{A}$.

> **Piège n°3** : erreur absolue, relative, % de la pleine échelle. $0{,}022\,\text{mA}$ absolu = $0{,}022/12{,}018 = 0{,}18\,\%$ de la valeur moyenne, mais $0{,}1375\,\%$ de la **pleine échelle** (16 mA) : les fiches techniques donnent souvent ce dernier. **Détection** : préciser « % de PE ».

> **Piège n°4** : oublier k = 2. L'incertitude élargie est $U = k \, s$ avec $k = 2$ (≈ 95 %) ; écrire $U = s$ sous-estime l'incertitude de moitié. Avec 5 points seulement, $k = 2$ reste une approximation : le vrai coefficient serait plus proche de 3. **Détection** : toujours indiquer la valeur de $k$.

> **Piège n°5** : confondre justesse et fidélité. Un capteur est juste si la moyenne de ses mesures tombe près de la vraie valeur. Il est fidèle si ses mesures répétées sont serrées. Un capteur peut être fidèle et faux. **Détection** : pour juger la fidélité, il faut répéter la même mesure plusieurs fois.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Boucle 4–20 mA

**Difficulté : 1/5**

Capteur 0–10 bar en 4–20 mA. Quelle intensité pour $p = 5\,\text{bar}$ ?

**Solution.** $I = 4 + 16 \times 5/10 = 12\,\text{mA}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("capteur 0-10 bar, 4-20 mA : p = 5 bar → I = 4 + 16 x 5/10 =",
      fr(4 + 16 * 5 / 10, 1), "mA")
```

::: demonstration
**Données.** Boucle 4–20 mA sur une plage $p_{max}$.

**On cherche.** $I$ pour $p$.

**Raisonnement.** Démonstration directe : $I = 4 + 16 \, p/p_{max}$ (proportionnalité entre 4 et 20 mA).

**Conclusion.** $I = 4 + 16 \, p/p_{max}$ (mA). Analyse d'unités : mA ✓.
:::

## Exercice 2 — Le shunt 250 Ω

**Difficulté : 2/5**

La résistance de shunt vaut $R = 250\,\Omega$. Quelles tensions pour $I = 4$, $12$ et $20\,\text{mA}$ ?

**Solution.** $U = R I$ avec $I$ en A : $U = 250 \times 0{,}004 = 1\,\text{V}$ ; $250 \times 0{,}012 = 3\,\text{V}$ ; $250 \times 0{,}020 = 5\,\text{V}$. Plage 1–5 V.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for I in (4, 12, 20):
    print("I =", I, "mA → U = 250 x", fr(I / 1000, 3), "=",
          fr(250 * I / 1000, 1), "V")
```

::: demonstration
**Données.** $R = 250\,\Omega$, $I$ en mA.

**On cherche.** $U$.

**Raisonnement.** Démonstration directe : loi d'Ohm $U = R I$ avec $I$ en ampères ($1\,\text{mA} = 10^{-3}\,\text{A}$).

**Conclusion.** $U = R I$ (V). Analyse d'unités : Ω × A = V ✓.
:::

## Exercice 3 — Quantum du CAN sur la boucle 4–20 mA

**Difficulté : 3/5**

Un CAN 12 bits découpe en 4096 pas la seule plage utile de 4 à 20 mA, soit 16 mA. Calculer le quantum en µA, puis en mbar pour un capteur 0–10 bar.

**Solution.** $q = 16/2^{12} = 3{,}90625\,\text{µA} \approx 3{,}91\,\text{µA}$ ; en pression : $10/4096 = 2{,}4414\,\text{mbar}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q = 16 / 2**12 * 1000
print("CAN 12 bits sur 16 mA : q =", fr(q, 5), "µA (approche", fr(q, 2),
      ") ; sur 0-10 bar :", fr(10 / 2**12 * 1000, 4), "mbar")
```

::: demonstration
**Données.** Plage 16 mA, $n = 12$ bits ; plage 10 bar.

**On cherche.** $q$.

**Raisonnement.** Démonstration directe : $q = \Delta I / 2^n$ ; correspondance linéaire : $q_p = \Delta p / 2^n$.

**Conclusion.** $q_I = 16/4096\,\text{mA} = 3{,}90625\,\text{µA}$ ; $q_p = 2{,}4414\,\text{mbar}$. Analyse d'unités : mA ✓, bar ✓.
:::

## Exercice 4 — Pente en unités SI

**Difficulté : 4/5**

Exprimer la pente en A/bar et l'ordonnée en A. Puis utiliser $U = R I$ : quelle est la tension par bar avec la résistance de 250 Ω ?

**Solution.** $a = 15{,}96/1000 = 0{,}01596\,\text{A/bar}$ ; $b = 0{,}004038\,\text{A}$. Tension par bar : $R \times a = 250 \times 0{,}01596 = 3{,}99\,\text{V/bar} \approx 4\,\text{V/bar}$. Contrôle : la tension passe de 1 V à 5 V quand la pression passe de 0 à 1 bar, soit 4 V pour 1 bar ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("pente en SI : a =", fr(15.96 / 1000, 5), "A/bar ; b =",
      fr(4.038 / 1000, 6), "A ; controle U = R I : 250 ohm x 0,01596 A =",
      fr(250 * 0.01596, 4), "V/bar")
```

::: demonstration
**Données.** $a$ en mA/bar, $R$.

**On cherche.** $a$ en A/bar et $U$ par bar.

**Raisonnement.** Démonstration directe : $1\,\text{mA} = 10^{-3}\,\text{A}$ ; $U = R I$.

**Conclusion.** $a_{SI} = 10^{-3} a$ (A/bar) ; $U/bar = R a_{SI}$ (V/bar). Analyse d'unités : Ω × A = V ✓.
:::

## Exercice 5 — Erreur de linéarité en % de la pleine échelle

**Difficulté : 3/5**

L'erreur max vaut $0{,}022\,\text{mA}$. La donner en % de la pleine échelle (16 mA) et en mbar.

**Solution.** $0{,}022/16 \times 100 = 0{,}1375\,\% \approx 0{,}14\,\%$ ; en pression : $0{,}022/15{,}96 = 1{,}38\,\text{mbar}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("erreur relative : 0,022 / 16 =", fr(0.022 / 16 * 100, 4),
      "% de la pleine echelle ; en bar :", fr(0.022 / 15.96 * 1000, 2), "mbar")
```

::: demonstration
**Données.** Erreur max $\varepsilon$ (mA), pleine échelle 16 mA, pente $a$.

**On cherche.** Le % de PE et l'équivalent en bar.

**Raisonnement.** Démonstration directe : $\varepsilon/16 \times 100$ ; $\varepsilon/a$.

**Conclusion.** $0{,}1375\,\%$ PE et $1{,}38\,\text{mbar}$. Analyse d'unités : mA/mA = % ✓ ; mA/(mA/bar) = bar ✓.
:::

## Exercice 6 — Incertitude élargie et lecture

**Difficulté : 4/5**

Avec les résidus de l'exemple ($-0{,}018$ ; $+0{,}022$ ; $-0{,}008$ ; $+0{,}022$ ; $-0{,}018$), calculer $s$, $U = 2s$ en mA et en mbar, puis lire $I = 12{,}10\,\text{mA}$.

**Solution.** $s = \sqrt{0{,}00168/3} = 0{,}0237\,\text{mA}$ ; $U = 0{,}0473\,\text{mA} = 2{,}97\,\text{mbar}$ ; $p = (12{,}10 - 4{,}038)/15{,}96 = 0{,}50514\,\text{bar} \approx 0{,}505\,\text{bar} \pm 0{,}003\,\text{bar}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
res = [-0.018, 0.022, -0.008, 0.022, -0.018]
s = math.sqrt(sum(r * r for r in res) / 3)
print("s =", fr(s, 4), "mA ; U = 2 s =", fr(2 * s, 4),
      "mA ; p = (12,10 - 4,038)/15,96 =", fr((12.10 - 4.038) / 15.96, 5),
      "bar ; U en bar =", fr(2 * s / 15.96 * 1000, 2), "mbar")
```

::: demonstration
**Données.** Résidus $r_i$, $n = 5$, $a$, $b$, $I_{mes}$.

**On cherche.** $s$, $U$, $p$.

**Raisonnement.** Démonstration directe : $s = \sqrt{\sum r_i^2/(n-2)}$ ; $U = 2 s$ ; $p = (I_{mes} - b)/a$.

**Conclusion.** $s = 0{,}0237\,\text{mA}$ ; $U = 0{,}0473\,\text{mA}$ ; $p = 0{,}50514\,\text{bar}$. Analyse d'unités : mA ✓ ; mA/(mA/bar) = bar ✓.
:::

## Exercice 7 — L'étalonnage quelconque

**Difficulté : 5/5**

Généraliser : $n$ points $(x_i ; y_i)$, droite $y = a x + b$, résidus, $s$, $U = 2 s$, lecture $x = (y - b)/a$. Donner les formules de $a$ (les deux formes), $b$, $s$. Application : l'exemple travaillé.

**Solution.** $a = \dfrac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sum (x_i-\bar{x})^2} = \dfrac{\sum x_i y_i - n \bar{x}\bar{y}}{\sum x_i^2 - n \bar{x}^2}$ ; $b = \bar{y} - a \bar{x}$ ; $s = \sqrt{\dfrac{\sum (y_i - \hat{y}_i)^2}{n-2}}$ ; $U = 2 s$ ; lecture $x = (y-b)/a$. Application : $a = 15{,}96\,\text{mA/bar}$, $b = 4{,}038\,\text{mA}$, $s = 0{,}0237\,\text{mA}$, $U = 0{,}0473\,\text{mA}$, $p = 0{,}50514\,\text{bar}$. **Ouverture** : en production, on contrôle la qualité avec ces incertitudes (chapitre 9).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
import math
xs = [0.0, 0.25, 0.5, 0.75, 1.0]
ys = [4.02, 8.05, 12.01, 16.03, 19.98]
n = len(xs)
xb, yb = sum(xs) / n, sum(ys) / n
a = (sum(x * y for x,
     y in zip(xs, ys)) - n * xb * yb) / (sum(x * x for x in xs) - n * xb * xb)
b = yb - a * xb
res = [y - (a * x + b) for x, y in zip(xs, ys)]
s = math.sqrt(sum(r * r for r in res) / (n - 2))
print("a =", fr(a, 2), "mA/bar ; b =", fr(b, 3), "mA ; s =", fr(s, 4),
      "mA ; U =", fr(2 * s, 4), "mA ; lecture : p = (12,10 -", fr(b, 3), ") /",
      fr(a, 2), "=", fr((12.10 - b) / a, 5), "bar")
```

::: demonstration
**Données.** $n$ points $(x_i, y_i)$.

**On cherche.** $a$, $b$, $s$, $U$, la lecture.

**Raisonnement.** Démonstration directe : on admet les formules des moindres carrés : elles rendent la somme $\sum (y_i - a x_i - b)^2$ la plus petite possible. Pour la lecture, $y = a x + b$ donne $y - b = a x$, puis $x = (y - b)/a$ car $a \neq 0$.

**Conclusion.** $a = \dfrac{\sum xy - n\bar{x}\bar{y}}{\sum x^2 - n\bar{x}^2}$, $b = \bar{y} - a\bar{x}$, $s = \sqrt{\sum r_i^2/(n-2)}$, $U = 2s$, $x = (y-b)/a$. Analyse d'unités : cohérente de part en part ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que signifie un courant de 0 mA sur une boucle 4-20 mA ?
2. Quelle tension apparaît sur 250 Ω traversés par 12 mA ?
3. À quoi sert l'étalonnage ?
4. Comment retrouve-t-on la pression à partir du courant ?
5. Pourquoi écrire « ± 0,003 bar » ?

**Solution**

1. Une panne, par exemple un fil coupé. La mesure nulle donne 4 mA. À revoir : [La chaîne de mesure complète](#la-chaine-de-mesure-complete).
2. $250 \times 0{,}012 = 3\,\text{V}$. À revoir : [Exercice 2 — Le shunt 250 Ω](#exercice-2-le-shunt-250).
3. À relier le courant lu à la vraie pression, avec des références connues. À revoir : [Étalonner, c'est tracer la droite réelle](#etalonner-c-est-tracer-la-droite-reelle).
4. On calcule $p = (I - b)/a$. À revoir : [Exemple travaillé](#exemple-travaille).
5. Pour dire dans quel intervalle se trouve probablement la vraie valeur. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Chaîne de mesure : capteur 4–20 mA → conditionneur → shunt 250 Ω (1–5 V) → CAN → API → IHM.
- Moindres carrés : $a = \dfrac{\sum xy - n\bar{x}\bar{y}}{\sum x^2 - n\bar{x}^2}$ (équivalent à $\dfrac{\sum (x-\bar{x})(y-\bar{y})}{\sum (x-\bar{x})^2}$) ; $b = \bar{y} - a \bar{x}$.
- Écart maximal à la droite : $0{,}022\,\text{mA}$, soit $0{,}14\,\%$ de la pleine échelle. Dispersion : $s = 0{,}0237\,\text{mA}$ ; $U = 2 s = 0{,}0473\,\text{mA} = 2{,}97\,\text{mbar}$.
- Lecture : $p = (I - b)/a$. Fil rouge : $I = 12{,}10\,\text{mA}$ → $p = 0{,}505 \pm 0{,}003\,\text{bar}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Boucle 4–20 mA | $I = 4 + 16 \, p/p_{max}$ | mA | Ex. 1 |
| Shunt | $U = R I$ (I en A) | V | Ex. 2 |
| Pente (2 formules) | $a = \dfrac{\sum xy - n\bar{x}\bar{y}}{\sum x^2 - n\bar{x}^2}$ | mA/bar | Exemple, ex. 7 |
| Ordonnée | $b = \bar{y} - a \bar{x}$ | mA | Exemple |
| Écart type, incertitude | $s = \sqrt{\sum r^2/(n-2)}$ ; $U = 2 s$ | mA | Ex. 6 |
| Lecture | $p = (I-b)/a$ | bar | Ex. 6, 7 |

# Ressources et liens

## Sources du cours

- [BIPM, *Guide pour l'expression de l'incertitude de mesure* (GUM), JCGM 100:2008, en français](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf/53384399-1e6d-b598-dd17-2831a6b5b812) : incertitude-type, incertitude élargie et facteur d'élargissement.
- [BIPM, *Vocabulaire international de métrologie* (VIM), JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1) : étalonnage, justesse et fidélité.
- [Xavier Gendre, *Introduction à la statistique exploratoire*, université de Toulouse, 2012](https://www.math.univ-toulouse.fr/~xgendre/ens/l3sid/StatExplo.pdf) : droite des moindres carrés.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : ampère, volt et ohm.

## Vidéos et liens

- [Chaîne d'information en 3e](../../college/technologie-3eme/03-chaine-information.md)
- [Cours — droite des moindres carrés, régression linéaire (recherche YouTube)](https://www.youtube.com/results?search_query=r%C3%A9gression+lin%C3%A9aire+moindres+carr%C3%A9s+cours)
