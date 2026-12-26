---
id: Timmy-TEC-1RE-CMET-001
titre: Capteurs, chaîne de mesure et métrologie
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, capteurs, TOR, codeur incrémental, 4-20 mA, PT100, IO-Link, métrologie, justesse, fidélité, linéarité, hystérésis, classe]
ordre: 5
resume: Les capteurs industriels se classent en tout-ou-rien (TOR : inductif, capacitif, optique) et analogiques (4-20 mA, 0-10 V, PT100, codeur incrémental, jauges de déformation, ultrasons, vision, IO-Link). Chacun se caractérise par ses qualités métrologiques : étendue, résolution, justesse, fidélité, linéarité, hystérésis, temps de réponse, classe de précision. Fil rouge : le codeur de 1024 impulsions du convoyeur (roue de 100 mm) donne une résolution de 0,0767 mm et 978 impulsions/s à 0,30 m/s.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md) · **Sert à** : [mesures et incertitudes GUM](07-mesures-incertitudes-gum.md) · [asservissements et PID](04-automatique-regulation-pid.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de première STI2D (BO spécial n° 1 du 22 janvier 2019) · mesure et incertitudes : choisir un capteur, exploiter ses caractéristiques (étendue, sensibilité, résolution, temps de réponse)

> **Au-delà du programme** · Le codeur en quadrature et la boucle 4-20 mA complètent le programme avec des exemples d'atelier.

**À la fin de ce cours, vous saurez :**

- choisir entre un capteur tout ou rien et un capteur analogique ;
- convertir une mesure en courant, puis en tension (exercices 1 et 2) ;
- calculer la résolution d'un codeur (exercice 3) ;
- exploiter une classe de précision (exercice 4) ;
- lire une température, une hystérésis et une linéarité (exercices 5 et 6) ;
- dimensionner une chaîne de mesure complète (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux grandes familles : TOR et analogique

Un capteur **TOR (tout ou rien)** délivre un état binaire : 0 ou 24 V (fin de course, inductif, capacitif, optique). Un capteur **analogique** délivre un signal qui varie de façon continue avec la grandeur mesurée :

- un courant **4–20 mA** : 4 mA pour une mesure nulle, 0 mA pour un défaut de ligne ;
- une tension **0–10 V** ;
- une résistance, comme la sonde PT100.

D'autres capteurs envoient des impulsions (le codeur) ou un message numérique (la liaison IO-Link).

Dans la cellule, un capteur TOR détecte le carton, un capteur de vide 4–20 mA mesure la dépression, et un codeur suit la position du convoyeur.

::: facile
Un capteur TOR (tout ou rien) dit oui ou non (0 ou 24 V).
Un capteur analogique donne une valeur continue (4-20 mA, 0-10 V).
4 mA signifie zéro mesuré ; 0 mA signifie fil coupé.
Le codeur compte des impulsions pour la position.
:::

## La chaîne de mesure et ses qualités métrologiques

La **chaîne de mesure** complète va du capteur au conditionnement (amplification, filtrage), puis au CAN (convertisseur analogique-numérique), à l'automate et à l'écran de l'opérateur ([chapitre 7 de 2de](../technologie-seconde/07-mesures-etalonnage-incertitudes.md)). Un capteur se juge sur ses **caractéristiques métrologiques** :

- son **étendue de mesure** (EM), la plage qu'il couvre ;
- sa **résolution**, le plus petit écart visible ;
- sa **justesse**, la proximité de la vraie valeur ;
- sa **fidélité**, la faible dispersion des mesures ;
- sa **linéarité** et son **hystérésis**, l'écart entre la montée et la descente ;
- son **temps de réponse** et sa **dérive** dans le temps ;
- sa **classe de précision**, l'erreur maximale en % de l'étendue.

![Six cadres : le capteur tout ou rien, la sortie 4-20 mA, le codeur, la sonde PT100, le capteur à ultrasons et la liaison IO-Link, avec la question à laquelle chacun répond](img/05-familles-capteurs.svg)

::: facile
L'étendue, c'est la plage de mesure (0 à 1 bar).
La résolution, c'est le plus petit écart visible.
La justesse, c'est la proximité de la vraie valeur.
La fidélité, c'est la répétabilité des mesures.
La classe, c'est l'erreur max en pour cent de l'étendue.
:::

> **À retenir** : choisir un capteur, c'est vérifier que son étendue couvre le mesurande, que sa résolution suffit, et que sa classe de précision convient (chapitre 7). La boucle 4–20 mA détecte les fils coupés (0 mA).

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Boucle 4–20 mA | $I$ | $I = 4 + 16 \, \dfrac{p}{p_{max}}$ | mA |
| Shunt | $U$ | $U = R \, I$ (I en A) | V |
| Résolution angulaire d'un codeur | $\alpha_{res}$ | $\alpha_{res} = \dfrac{360}{4 N}$ (quadrature) | ° |
| Résolution linéaire | $r_{lin}$ | $r_{lin} = \dfrac{\pi D}{4 N}$ | m |
| Fréquence des impulsions | $f_{imp}$ | $f_{imp} = \dfrac{v}{\pi D} \times N$ | Hz |
| Erreur relative | $e_r$ | $e_r = \dfrac{\lvert m - v \rvert }{v} \times 100$ | % |
| Erreur de linéarité | $e_{lin}$ | $e_{lin} = \dfrac{\max_i \lvert y_i - \hat{y}_i \rvert }{EM} \times 100$ | % de EM |
| Hystérésis | $h$ | $h = \dfrac{\lvert m_{montée} - m_{descente} \rvert }{EM} \times 100$ | % de EM |
| Classe de précision | — | erreur max = classe × EM / 100 | unité du mesurande |
| Sonde PT100 | $R$ | $R(T) = R_0 (1 + \alpha T)$ avec $R_0 = 100\,\Omega$, $\alpha = 3{,}85 \times 10^{-3}\,\text{°C}^{-1}$ | Ω |

## Le codeur incrémental et la quadrature

Un **codeur incrémental** de $N$ impulsions/tour, lu en **quadrature** (les deux voies A et B déphasées de 90° comptent fronts montants et descendants), donne $4N$ fronts par tour :

$$\alpha_{res} = \frac{360}{4 N} \,° \qquad r_{lin} = \frac{\pi D}{4 N} \qquad f_{imp} = \frac{v}{\pi D} \, N$$

**Ce que cela représente.**

- **Données.** Codeur $N = 1024$ impulsions/tour sur une roue de diamètre $D = 100\,\text{mm}$ ; convoyeur à $v = 0{,}30\,\text{m/s}$.
- **Résultat.** $\alpha_{res} = 360/4096 = 0{,}0879\,°$ ; $r_{lin} = \pi \times 0{,}100 / 4096 = 7{,}669 \times 10^{-5}\,\text{m} = 0{,}0767\,\text{mm}$ ; $f_{imp} = 0{,}30/0{,}31416 \times 1024 = 977{,}8\,\text{Hz}$.
- **Interprétation.** Chaque front vaut 0,0767 mm. Lire ce signal brut demanderait plus de 1 956 lectures par seconde. Une **entrée de comptage rapide** compte donc les fronts, et le cycle de 10 ms lit le total.

## Linéarité, hystérésis et classe

Sur un étalonnage, la droite des moindres carrés $\hat{y}$ sert de référence :

$$e_{lin} = \frac{\max_i |y_i - \hat{y}_i|}{EM} \times 100 \qquad h = \frac{|m_{montée} - m_{descente}|}{EM} \times 100$$

La **classe de précision** c (ex. 0,5) garantit que l'erreur absolue reste inférieure à $c \times EM / 100$ sur toute l'étendue.

**Ce que cela représente.**

- **Données.** Capteur de vide 0–1 bar de classe 0,5 ; mesure identique en montée et descente.
- **Résultat.** Erreur max garantie : $0{,}5 \times 1 / 100 = 0{,}005\,\text{bar} = 5\,\text{mbar}$ ; hystérésis $h = 0\,\%$ si montée = descente.
- **Interprétation.** La classe borne la **justesse**, pas la résolution. Un capteur de classe 0,5 avec un CAN 12 bits a un quantum d'environ 0,3 mbar, bien plus fin que son erreur garantie de 5 mbar.

::: demonstration Boucle 4–20 mA vivante
**Données.** Capteur de plage $p_{max}$, sortie 4–20 mA.

**On cherche.** Le courant pour une mesure $p$, et la signification de 0 mA.

**Raisonnement.** Démonstration directe : proportionnalité entre 4 et 20 mA sur la plage ; 0 mA est hors plage.
**Étape 1, la formule.** $I = 4 + 16 \, p / p_{max}$.
**Étape 2, les cas limites.** $p = 0 \to I = 4\,\text{mA}$ (mesure nulle, ligne OK) ; $p = p_{max} \to I = 20\,\text{mA}$ ; $I = 0\,\text{mA}$ : fil coupé ou capteur mort (défaut détecté).

**Conclusion.** $I = 4 + 16 p/p_{max}$ (mA) ; la boucle « vivante » distingue mesure nulle et défaut. Analyse d'unités : mA ✓.

**Source.** [BIPM, *Vocabulaire international de métrologie* (VIM), JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1)
:::

## Temps de réponse et dérive

Un capteur se comporte souvent comme un **premier ordre** de constante de temps $\tau$ : sa réponse à un échelon atteint 95 % de la valeur finale en :

$$t_{95} \approx 3 \, \tau$$

La **dérive** est la variation du zéro (ou du gain) dans le temps, exprimée en % de l'étendue par an. Elle impose un **étalonnage périodique**, tous les 12 mois par exemple, avec un étalon dont la valeur est connue.

**Ce que cela représente.**

- **Données.** Une sonde de température de constante $\tau = 5\,\text{s}$. Un capteur de vide qui dérive de 0,2 % de l'étendue par an.
- **Résultat.** $t_{95} = 15\,\text{s}$ : on attend ce temps avant de noter la température. La dérive après 1 an vaut 0,2 % de 1 bar, soit 2 mbar.
- **Interprétation.** Un capteur lent (grand $\tau$) dégrade la stabilité de la boucle ; un capteur qui dérive fausse la mesure sans que l'automate le voie.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $N$ | impulsions/tour du codeur | 1024 |
| $D$ | diamètre de la roue codeuse | 100 mm |
| $r_{lin}$ | résolution linéaire | 0,0767 mm |
| $f_{imp}$ | fréquence des impulsions | 978 Hz |
| $EM$ | étendue de mesure | 0–1 bar |
| $e_{lin}$, $h$ | linéarité, hystérésis (% EM) | 0,4 % ; 0,8 % (exercice 6) |
| $c$ | classe de précision | 0,5 → 5 mbar max |

## Le regard du Système international

Les formules de la chaîne de mesure s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : $1\text{V} = 1\,\Omega\text{·A}$ (shunt), $1\text{Hz} = 1\text{s}^{-1}$, $1\text{Pa} = 1\text{N/m}^2$ avec $1\text{ bar} = 10^5\text{ Pa}$.

Le mA se convertit en A avant $U = R\,I$ ($1\text{ mA} = 10^{-3}\text{ A}$), et les °C de la PT100 sont des intervalles de température : 1 °C = 1 K en différence.

**Le codeur de la roue, diamètre converti en mètres avant le calcul.** Roue de $D = 100\text{ mm} = 0{,}100\text{ m}$ (conversion mm → m avant), codeur de $N = 1024$ impulsions/tour lu en quadrature :

$$r_{lin} = \frac{\pi D}{4N} = \frac{\pi \times 0{,}100}{4096} = 7{,}669 \times 10^{-5}\,\text{m} = 0{,}0767\,\text{mm} \;✓$$

$$f_{imp} = \frac{v}{\pi D} \times N = \frac{0{,}30}{0{,}31416} \times 1024 = 977{,}8\,\text{Hz} \;✓$$

Sur la boucle 4–20 mA du capteur de vide, même règle : $I = 12\text{ mA} = 0{,}012\text{ A}$ avant $U = R\,I$ (Ω × A = V ✓).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $I = 4 + 16\,\dfrac{p}{p_{max}}$ | $p$, $p_{max}$ en bar (même unité) | mA ✓ |
| $U = R\,I$ | $R$ en Ω, $I$ en A (convertir les mA) | $\Omega \times \text{A} = \text{V}$ ✓ |
| $\alpha_{res} = \dfrac{360}{4N}$ | $N$ en impulsions/tour | ° ✓ |
| $r_{lin} = \dfrac{\pi D}{4N}$ | $D$ en m (convertir les mm) | m ✓ |
| $f_{imp} = \dfrac{v}{\pi D} \times N$ | $v$ en m/s, $D$ en m | $\frac{\text{m/s}}{\text{m}} = \text{s}^{-1} = \text{Hz}$ ✓ |
| $e_r = \dfrac{\lvert m - v \rvert }{v} \times 100$ | $m$, $v$ même unité | % ✓ |
| $e_{lin} = \dfrac{\max_i \lvert y_i - \hat{y}_i \rvert }{EM} \times 100$ | $EM$ même unité que les $y_i$ | % de EM ✓ |
| $h = \dfrac{\lvert m_{montée} - m_{descente} \rvert }{EM} \times 100$ | idem | % de EM ✓ |
| erreur max = classe × EM / 100 | classe sans unité | unité du mesurande ✓ |
| $R(T) = R_0(1 + \alpha T)$ | $R_0$ en Ω, $\alpha$ en °C⁻¹, $T$ en °C | Ω ✓ (1 °C = 1 K en intervalle) |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mm, mA, bar, °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : CAN, Shannon,<br/>étalonnage (ch. 3, 7)"] --> B["1re : familles de capteurs,<br/>qualités métrologiques"]
    B --> C["GUM, incertitudes<br/>(ch. 7)"]
    B --> D["Régulation PID (ch. 4) :<br/>le capteur referme la boucle"]
```

Le chapitre 3 de 2de donnait le quantum du CAN et Shannon ; le chapitre 7 de 2de la droite d'étalonnage. Ce chapitre inventorie les capteurs réels et leurs qualités métrologiques, que le [chapitre 7 sur le GUM](07-mesures-incertitudes-gum.md) traduira en incertitudes.

# Exemple travaillé

**Dimensionner le codeur de position du convoyeur de la cellule.** Roue codeuse de diamètre $D = 100\,\text{mm}$, codeur incrémental $N = 1024$ impulsions/tour, convoyeur à $v = 0{,}30\,\text{m/s}$. Calculer la résolution linéaire et la fréquence des impulsions. En déduire la fréquence d'échantillonnage que demanderait le signal brut (Shannon). Le M221 a un cycle de 10 ms : comment doit-il lire le codeur ?

**Étape 1, la résolution linéaire.** Circonférence : $C = \pi D = \pi \times 0{,}100 = 0{,}31416\,\text{m}$. En quadrature, $4N = 4096$ fronts/tour :

$$r_{lin} = \frac{C}{4 N} = \frac{0{,}31416}{4096} = 7{,}669 \times 10^{-5}\,\text{m} = 0{,}0767\,\text{mm}$$

**Étape 2, la fréquence des impulsions.** Tours par seconde : $0{,}30/0{,}31416 = 0{,}9549\,\text{tr/s}$ ;

$$f_{imp} = 0{,}9549 \times 1024 = 977{,}8\,\text{Hz}$$

**Étape 3, Shannon sur le signal brut.** Il faudrait $f_e > 2 f_{imp} = 1955{,}6\,\text{Hz}$, soit $T_e < 0{,}511\,\text{ms}$. Le scan du M221 ($T_e = 10\,\text{ms}$, $f_e = 100\,\text{Hz}$) **ne convient pas** pour échantillonner le signal brut.

**Étape 4, le mode de lecture adapté.** Le M221 compte les fronts sur une **entrée de comptage rapide**, indépendante du cycle ; la scrutation de 10 ms lit la position comptée. La position est « fraîche » à $v \times T_e = 0{,}30 \times 0{,}010 = 3\,\text{mm}$ près, et la résolution du comptage (0,0767 mm) est bien meilleure.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
D, N, v = 0.100, 1024, 0.30
C = math.pi * D
r_lin = C / (4 * N)
f_imp = v / C * N
f_e_min = 2 * f_imp
print("C =", fr(C, 5), "m ; r_lin = C/(4N) =", fr(r_lin * 1000, 4), "mm")
print("f_imp =", fr(f_imp, 1), "Hz ; Shannon : f_e >", fr(f_e_min, 1),
      "Hz, soit T_e <", fr(1 / f_e_min * 1000, 3), "ms")
print("scan 10 ms : position fraîche à", fr(v * 0.010 * 1000, 1),
      "mm près ; comptage rapide, résolution", fr(r_lin * 1000, 4), "mm")
```

![Deux signaux en créneaux, la voie B en retard d'un quart de période sur la voie A ; une période dure 1,02 ms et compte 4 fronts, soit 0,0767 mm de convoyeur par front](img/05-graphe-codeur.svg)

**Sur le graphe.**

- **Signal.** Le créneau A/B du codeur commute à $f_{imp} = 978\,\text{Hz}$ (période ≈ 1,02 ms) ; en quadrature, 4 fronts par période, soit 3 911 fronts par seconde.
- **Lecture.** La voie B arrive un quart de période après la voie A : le tapis avance. Si B arrivait avant A, il reculerait.
- **Interprétation.** Résolution du comptage 0,0767 mm ; fraîcheur au scan 3 mm : la position lue à l'automate a au plus 3 mm de retard.

# Pièges classiques

> **Piège classique** : confondre résolution et justesse. Un CAN 12 bits donne un quantum d'environ 0,3 mbar sur 0–1 bar. Un capteur de classe 0,5 peut pourtant se tromper de 5 mbar ([chapitre 7 de 2de](../technologie-seconde/07-mesures-etalonnage-incertitudes.md)). **Détection** : la résolution vient du nombre de bits, la justesse se vérifie par un étalonnage.

> **Piège n°2** : oublier la quadrature ×4 du codeur. Avec $N = 1024$ sans quadrature, on calcule $r_{lin} = 0{,}3068\,\text{mm}$ au lieu de 0,0767 mm : erreur d'un facteur 4. **Détection** : compter les fronts montants ET descendants des deux voies, soit $4N$.

> **Piège n°3** : lire 0 mA comme « mesure nulle » sur une boucle 4–20 mA. 4 mA = zéro mesuré (ligne vivante) ; 0 mA = défaut (fil coupé, capteur mort) : l'automate doit lever une alarme. **Détection** : la boucle 4–20 mA existe justement pour distinguer les deux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Boucle 4–20 mA

**Difficulté : 1/5**

Capteur 0–10 bar en 4–20 mA. Calculer $I$ pour $p = 2{,}5\,\text{bar}$ et pour $p = 0$. Que vaut $I$ à $p = 10\,\text{bar}$ ?

**Solution**

$$I = 4 + 16 \times \frac{2{,}5}{10} = 4 + 4 = 8\,\text{mA} \qquad I(0) = 4\,\text{mA} \qquad I(10) = 20\,\text{mA}$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("p = 2,5 bar → I =", fr(4 + 16 * 2.5 / 10, 1),
      "mA ; p = 0 → 4 mA ; p = 10 → 20 mA")
```

::: demonstration
**Données.** $p_{max} = 10\,\text{bar}$, boucle 4–20 mA.

**On cherche.** $I(p)$.

**Raisonnement.** Démonstration directe : proportionnalité $I = 4 + 16 p/p_{max}$.

**Conclusion.** 8 mA ; 4 mA ; 20 mA. Analyse d'unités : mA ✓.
:::

## Exercice 2 — Shunt 250 Ω

**Difficulté : 2/5**

$R = 250\,\Omega$, $I = 13{,}6\,\text{mA}$. Calculer $U = R I$ (I en A).

**Solution**

$$U = 250 \times 0{,}0136 = 3{,}4\,\text{V}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("U = 250 x 0,0136 =", fr(250 * 0.0136, 2), "V")
```

::: demonstration
**Données.** $R = 250\,\Omega$, $I = 13{,}6\,\text{mA} = 0{,}0136\,\text{A}$.

**On cherche.** $U$.

**Raisonnement.** Démonstration directe : loi d'Ohm $U = R I$.

**Conclusion.** $U = 3{,}4\,\text{V}$. Analyse d'unités : Ω × A = V ✓.
:::

## Exercice 3 — Résolution d'un codeur

**Difficulté : 3/5**

Codeur $N = 500$ impulsions/tour, roue $D = 50\,\text{mm}$. Calculer $r_{lin}$ en quadrature, puis sans quadrature.

**Solution**

$$r_{lin} = \frac{\pi \times 0{,}050}{4 \times 500} = \frac{0{,}15708}{2000} = 7{,}854 \times 10^{-5}\,\text{m} = 0{,}0785\,\text{mm}$$

Sans quadrature : $0{,}314\,\text{mm}$ (4 fois plus).

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("quadrature : r_lin =", fr(math.pi * 0.050 / 2000 * 1000, 4),
      "mm ; sans :", fr(math.pi * 0.050 / 500 * 1000, 3), "mm")
```

::: demonstration
**Données.** $N = 500$, $D = 50\,\text{mm}$.

**On cherche.** $r_{lin}$.

**Raisonnement.** Démonstration directe : $r_{lin} = \pi D/(4N)$ (quadrature) ou $\pi D/N$.

**Conclusion.** 0,0785 mm en quadrature ; 0,314 mm sinon. Analyse d'unités : m ✓.
:::

## Exercice 4 — Classe de précision

**Difficulté : 3/5**

Capteur 0–250 bar de classe 0,25. Calculer l'erreur max absolue en bar, et en % de la lecture à 100 bar.

**Solution**

Erreur max : $0{,}25 \times 250 / 100 = 0{,}625\,\text{bar}$. À 100 bar, l'erreur relative vaut $\dfrac{0{,}625}{100} \times 100 = 0{,}625\,\%$ de la lecture (mais 0,25 % de l'EM).

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("erreur max =", fr(0.25 * 250 / 100, 3), "bar ; relative à 100 bar =",
      fr(0.625 / 100 * 100, 3), "% de la lecture")
```

::: demonstration
**Données.** EM = 250 bar, classe 0,25.

**On cherche.** L'erreur max absolue et relative à 100 bar.

**Raisonnement.** Démonstration directe : erreur max = classe × EM/100 ; relative = erreur/lecture × 100.

**Conclusion.** 0,625 bar ; 0,625 % à 100 bar. Analyse d'unités : bar ✓, % ✓.
:::

## Exercice 5 — PT100

**Difficulté : 4/5**

PT100 : $R_0 = 100\,\Omega$ à 0 °C, $\alpha = 3{,}85 \times 10^{-3}\,\text{°C}^{-1}$. Calculer $R$ à 100 °C et la température pour $R = 138{,}5\,\Omega$. Quelle température mesure une PT1000 ($R_0 = 1000\,\Omega$, même $\alpha$) à $R = 1385\,\Omega$ ?

**Solution**

$$R(100) = 100 \times (1 + 3{,}85 \times 10^{-3} \times 100) = 100 \times 1{,}385 = 138{,}5\,\Omega$$

Inversion : $T = \dfrac{R/R_0 - 1}{\alpha} = \dfrac{1{,}385 - 1}{3{,}85 \times 10^{-3}} = \dfrac{0{,}385}{0{,}00385} = 100\,\text{°C}$. La PT1000 à 1385 Ω indique aussi 100 °C (même rapport $R/R_0$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
a = 3.85e-3
print("R(100 °C) =", fr(100 * (1 + a * 100), 1), "ohm ; T pour 138,5 ohm =",
      fr((138.5 / 100 - 1) / a, 1), "°C ; PT1000 :",
      fr((1385 / 1000 - 1) / a, 1), "°C")
```

::: demonstration
**Données.** $R_0$, $\alpha$, $R$.

**On cherche.** $T$.

**Raisonnement.** Démonstration directe : $R = R_0(1 + \alpha T)$ donc $T = (R/R_0 - 1)/\alpha$.

**Conclusion.** $R(100) = 138{,}5\,\Omega$ ; $T(138{,}5\,\Omega) = 100\,\text{°C}$. Analyse d'unités : Ω ✓, °C ✓.
:::

## Exercice 6 — Hystérésis et linéarité

**Difficulté : 4/5**

Étalonnage d'un capteur 0–10 bar : en montée à 5 bar, $y = 5{,}04\,\text{bar}$ ; en descente à 5 bar, $y = 4{,}96\,\text{bar}$. La droite des moindres carrés donne $\hat{y}(5) = 5{,}00$. Calculer $h$ et la contribution à $e_{lin}$ en % de EM.

**Solution**

$$h = \frac{|5{,}04 - 4{,}96|}{10} \times 100 = 0{,}8\,\% \qquad e_{lin} \geq \frac{|5{,}04 - 5{,}00|}{10} \times 100 = 0{,}4\,\%$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("h = |5,04 - 4,96| / 10 x 100 =", fr(abs(5.04 - 4.96) / 10 * 100, 1),
      "% EM ; e_lin >= |5,04 - 5,00| / 10 x 100 =",
      fr(abs(5.04 - 5.00) / 10 * 100, 1), "% EM")
```

::: demonstration
**Données.** EM = 10 bar, montée 5,04, descente 4,96, droite ŷ = 5,00.

**On cherche.** $h$, $e_{lin}$.

**Raisonnement.** Démonstration directe : $h = |montée - descente|/EM \times 100$ ; $e_{lin} = \max|y_i - \hat{y}_i|/EM \times 100$.

**Conclusion.** $h = 0{,}8\,\%$ ; $e_{lin} \geq 0{,}4\,\%$. Analyse d'unités : bar/bar = 1 ✓.
:::

## Exercice 7 — Chaîne de mesure complète du capteur de vide (exercice pivot : métrologie)

**Difficulté : 5/5**

On dimensionne la chaîne de mesure de la dépression des ventouses : capteur de vide 0–1 bar, classe 0,5, sortie 4–20 mA. Shunt $R = 250\,\Omega$ ; CAN 12 bits du M221 (plage 0–5 V) ; scrutation 10 ms.

Le signal de dépression varie au plus à $f_{max} = 20\,\text{Hz}$. La ventouse doit tenir un carton de 12 kg avec 4 ventouses de 30 mm et une marge de sécurité de 1,5.

![Le capteur de vide, la résistance de 250 ohms, le convertisseur et l'automate se suivent ; dessous, un axe de pression : 0,60 bar est sous le minimum de 0,6246 bar, 0,65 bar est au-dessus](img/05-pivot-chaine-mesure.svg)

1. Calculer le quantum du CAN en mV et en mbar (via le shunt et la boucle 4–20 mA).
2. Vérifier Shannon avec le scan de 10 ms.
3. Calculer la force exigée (carton 12 kg × g × marge 1,5) et la dépression minimale requise ($F_{tot} = 4 \, p \, S$). Quelle consigne choisir avec un capteur de classe 0,5 ?

**Rappel.** Le quantum du CAN vaut $q = U_{max}/2^n$ et Shannon $f_e > 2 f_{max}$ ([chaîne d'information, 2de](../technologie-seconde/03-chaine-information-capteurs-can.md)) ; la force d'une ventouse vaut $F = p S$ avec $S = \pi D^2/4$ ([chaîne d'énergie, 2de](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md)).

**Solution**

1. **Quantum.** $q_V = 5/2^{12} = 1{,}2207\,\text{mV}$. De 4 à 20 mA, la résistance de 250 Ω donne de 1 à 5 V. Une variation de 1 bar fait donc varier la tension de 4 V. Un pas de 1,2207 mV correspond à $q_p = 1{,}2207/4 = 0{,}305\,\text{mbar}$.

2. **Shannon.** $f_e = 1/0{,}010 = 100\,\text{Hz} \geq 2 \times 20 = 40\,\text{Hz}$ ✓ (marge × 2,5).

3. **Force et dépression minimale.** Poids du carton : $P = 12 \times 9{,}81 = 117{,}72\,\text{N}$. Force exigée : $F_{ex} = 1{,}5 \times 117{,}72 = 176{,}58\,\text{N}$. Par ventouse : $176{,}58/4 = 44{,}14\,\text{N}$. Section : $S = \pi \times 0{,}030^2/4 = 7{,}0686 \times 10^{-4}\,\text{m}^2$. Dépression minimale :

   $$p_{min} = \frac{F_{ex}/4}{S} = \frac{44{,}14}{7{,}0686 \times 10^{-4}} = 62\,457\,\text{Pa} = 0{,}6246\,\text{bar}$$

   Une consigne de 0,60 bar ne suffit donc pas, même avec un capteur parfait.

   Le capteur de classe 0,5 peut se tromper de 0,005 bar. Il faut lire au moins $0{,}6246 + 0{,}005 = 0{,}6296\,\text{bar}$. On choisit **0,65 bar**. Au pire, la vraie dépression vaut 0,645 bar, et $F = 4 \times 0{,}645 \times 10^5 \times 7{,}0686 \times 10^{-4} = 182{,}4\,\text{N}$ : c'est plus que 176,58 N ✓.

```python run
import math
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")
q_V = 5 / 2**12
q_p = q_V / 4
print("q =", fr(q_V * 1000, 4), "mV =", fr(q_p * 1000, 4),
      "mbar ; f_e = 100 Hz >= 40 Hz : Shannon OK")
P = 12 * 9.81
F_ex = 1.5 * P
S = math.pi / 4 * 0.030 ** 2
p_min = (F_ex / 4) / S
print("P carton =", fr(P, 2), "N ; F exigee =", fr(F_ex, 2), "N ; p_min =",
      fr(p_min / 1e5, 4), "bar")
for consigne in (0.60, 0.65):
    F_min = 4 * (consigne - 0.005) * 1e5 * S
    avis = "suffisant" if F_min >= F_ex else "insuffisant"
    print("consigne", fr(consigne, 2), "bar : F min =", fr(F_min, 1), "N,",
          avis)
```

::: demonstration
**Données.** Capteur de vide 0–1 bar classe 0,5, 4–20 mA, shunt 250 Ω, CAN 12 bits sur 5 V. $f_{max} = 20\,\text{Hz}$, $T_e = 10\,\text{ms}$. Carton 12 kg, marge 1,5, 4 ventouses de 30 mm.

**On cherche.** $q$, la condition de Shannon, $p_{min}$, la consigne.

**Raisonnement.** Démonstration directe : $q = U_{max}/2^n$ et 4 V pour 1 bar ; Shannon ; $F = 4 p S$ ; erreur de classe = 0,5 % × EM.

**Étape 1, quantum.** $q_V = 1{,}22\,\text{mV}$ ; $q_p = 0{,}305\,\text{mbar}$.
**Étape 2, Shannon.** 100 Hz ≥ 40 Hz ✓.
**Étape 3, dépression minimale.** $p_{min} = 0{,}6246\,\text{bar}$.
**Étape 4, consigne.** Il faut au moins 0,6296 bar avec l'erreur de classe. À 0,65 bar, $F$ vaut au moins 182,4 N.

**Conclusion.** $q = 1{,}22\,\text{mV}$, soit 0,305 mbar ; Shannon est respecté ; $p_{min} = 0{,}6246\,\text{bar}$ ; la consigne de 0,65 bar convient avec un capteur de classe 0,5. Analyse d'unités : mV ✓, mbar ✓, bar ✓, N ✓.

**Source.** [BIPM, *Vocabulaire international de métrologie* (VIM), JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que signifie 0 mA sur une boucle 4-20 mA ?
2. Combien de fronts donne un codeur de 1 024 impulsions par tour en quadrature ?
3. Quelle erreur maximale pour un capteur 0 à 10 bar de classe 0,5 ?
4. La résolution dit-elle si la mesure est juste ?
5. Au bout de combien de temps un capteur atteint-il 95 % de sa valeur finale ?

**Solution**

1. Un défaut : le fil est coupé ou le capteur est en panne. À revoir : [Pièges classiques](#pieges-classiques).
2. $4 \times 1\,024 = 4\,096$ fronts par tour. À revoir : [Le codeur incrémental et la quadrature](#le-codeur-incremental-et-la-quadrature).
3. $0{,}5 \times 10/100 = 0{,}05\,\text{bar}$. À revoir : [Linéarité, hystérésis et classe](#linearite-hysteresis-et-classe).
4. Non, elle dit seulement quel petit écart est visible. À revoir : [Pièges classiques](#pieges-classiques).
5. Après environ 3 fois sa constante de temps. À revoir : [Temps de réponse et dérive](#temps-de-reponse-et-derive).

## L'essentiel

- TOR (0/24 V) ou analogique (4–20 mA, 0–10 V, PT100, codeur, IO-Link) ; la boucle 4–20 mA est « vivante » :
  - $\boldsymbol{I = 4 + 16 \, p / p_{max}}$
- Codeur incrémental en quadrature :
  - $\boldsymbol{r_{lin} = \dfrac{\pi D}{4 N}}$ \quad $\boldsymbol{f_{imp} = \dfrac{v}{\pi D} N}$
- Qualités métrologiques : étendue, résolution, justesse, fidélité, linéarité, hystérésis, temps de réponse :
  - $\boldsymbol{e_{lin} = \dfrac{\max |y_i - \hat{y}_i|}{EM} \times 100}$ \quad $\boldsymbol{h = \dfrac{|m_{montée} - m_{descente}|}{EM} \times 100}$
- Classe c : erreur max = $c \times EM/100$ ; PT100 : $\boldsymbol{R(T) = R_0(1 + \alpha T)}$.
- Fil rouge : codeur 1024 impulsions, roue 100 mm → 0,0767 mm, 978 Hz à 0,30 m/s.
- Image mentale : le capteur est l'œil de l'automate ; sa classe borne la confiance qu'on peut avoir en sa mesure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une mesure en 4–20 mA | $I = 4 + 16 p/p_{max}$ | Ex. 1 |
| Shunt courant → tension | $U = R I$ (I en A) | Ex. 2 |
| Résolution d'un codeur | $r_{lin} = \pi D/(4N)$ | Exemple, ex. 3 |
| Fréquence des impulsions | $f_{imp} = vN/(\pi D)$ | Exemple |
| Erreur max d'une classe | classe × EM/100 | Ex. 4 |
| Température d'une PT100 | $T = (R/R_0 - 1)/\alpha$ | Ex. 5 |
| Hystérésis, linéarité | $h$, $e_{lin}$ en % EM | Ex. 6, 7 |

# Ressources et liens

## Sources du cours

- [*Capteurs industriels usuels*, cours de techniques de mesures, École polytechnique fédérale de Lausanne (EPFL)](https://wiki.epfl.ch/me301-tdm/documents/TDMLesCapteursSansTemp.pdf) : codeurs, quadrature et résolution.
- [BIPM, *Vocabulaire international de métrologie* (VIM), JCGM 200:2012](https://www.bipm.org/documents/20126/2071204/JCGM_200_2012.pdf/f0e1ad45-d337-bbeb-53a6-15fe649d0ff1) : étendue, résolution, justesse, fidélité et classe.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Analog-to-Digital Conversion » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/Electronic/adc.html) : conversion analogique-numérique.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Pressure » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/press.html) : pression, force et surface.

## Vidéos et liens

- [Chaîne d'information : CAN, Shannon (2de)](../technologie-seconde/03-chaine-information-capteurs-can.md) · [mesures, étalonnage, incertitudes (2de)](../technologie-seconde/07-mesures-etalonnage-incertitudes.md)
- [Cours — capteurs industriels, codeur incrémental, 4-20 mA (recherche YouTube)](https://www.youtube.com/results?search_query=capteurs+industriels+codeur+incr%C3%A9mental+4-20+mA+cours)
- [Cours — métrologie, classe de précision, étalonnage (recherche YouTube)](https://www.youtube.com/results?search_query=m%C3%A9trologie+classe+pr%C3%A9cision+%C3%A9talonnage+capteur+cours)
