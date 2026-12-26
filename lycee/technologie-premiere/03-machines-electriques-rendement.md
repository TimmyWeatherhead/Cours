---
id: Timmy-TEC-1RE-MELE-001
titre: Machines électriques : moteur asynchrone, rendement et bilan de puissance
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, moteur asynchrone, champ tournant, glissement, rendement, bilan de puissance, cos phi, variateur, couplage étoile triangle]
ordre: 3
resume: Le moteur asynchrone triphasé crée un champ tournant de vitesse de synchronisme Ns = 60 f / p ; le rotor tourne un peu moins vite, au glissement g = (Ns − N)/Ns. On dresse le bilan de puissance complet (Pabs = √3 U I cos φ, pertes Joule, fer, mécaniques, Pu, rendement η), on calcule le couple C = P/Ω, et on corrige le cos φ par batterie de condensateurs. Fil rouge : le moteur du robot de la cellule (400 V, 50 Hz, 2 paires de pôles, N = 1425 tr/min, g = 5 %, η = 74,2 %).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [la chaîne d'énergie : préactionneurs, actionneurs, rendement global (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) · [objet, innovation et écoconception : E = P × t (2de)](../technologie-seconde/01-objet-technique-innovation-ecoconception.md) · **Sert à** : [asservissements et correcteurs PID](04-automatique-regulation-pid.md) · [sécurité des systèmes](10-securite-systemes-durabilite.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de première STI2D (BO spécial n° 1 du 22 janvier 2019) · énergie : puissance et énergie électriques, bilan de puissance, rendement d'un convertisseur

> **Au-delà du programme** · Le moteur asynchrone, le glissement et la compensation du facteur de puissance sont étudiés surtout après le bac.

**À la fin de ce cours, vous saurez :**

- expliquer pourquoi le rotor tourne moins vite que le champ (exercices 1 et 2) ;
- établir un bilan de puissance et un rendement (exercices 3 et 6) ;
- calculer un couple à partir d'une puissance et d'une vitesse (exercice 4) ;
- choisir une batterie de condensateurs (exercice 5) ;
- comparer deux vitesses de marche (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le champ tournant entraîne le rotor

Le **moteur asynchrone triphasé** a deux parties. Le **stator** porte trois bobines, alimentées en triphasé 400 V, 50 Hz. Il crée un **champ magnétique tournant** à la vitesse de **synchronisme** $N_s$, en tr/min. Le **rotor**, une cage d'écureuil, est entraîné par ce champ.

Le rotor tourne toujours **un peu moins vite** que le champ : cette différence s'appelle le **glissement** $g$. Sans glissement, aucun courant ne serait créé dans le rotor, et plus rien ne l'entraînerait.

::: facile
Le stator crée un champ qui tourne.
Le rotor suit le champ, mais un peu moins vite.
La différence s'appelle le glissement.
Sans glissement, pas de couple.
:::

## La plaque signalétique et le couplage

La **plaque signalétique** du moteur indique : tension nominale (230/400 V), couplage (étoile Y ou triangle Δ selon le réseau), fréquence, puissance utile nominale, vitesse nominale, cos φ, rendement nominal.

Sur un réseau de 400 V, en **étoile**, chaque bobine reçoit la tension simple 230 V ; en **triangle**, la tension composée 400 V. Un moteur 230/400 V se branche en **étoile sur le 400 V**.

::: facile
La plaque est la carte d'identité du moteur.
Elle donne la tension, le courant et la vitesse.
Le couplage dit comment relier les 3 bobines.
Il dépend de la tension du réseau.
:::

## Le bilan de puissance : de l'absorbé à l'utile

Entre la puissance absorbée au réseau $P_{abs}$ et la puissance utile mécanique $P_u$ à l'arbre, le moteur perd de l'énergie :

- **pertes Joule** : les bobines chauffent, 60 % du total ici ;
- **pertes fer** : les tôles chauffent sous l'effet du champ, 15 % ;
- **pertes mécaniques** : frottements et ventilateur, 25 %.

 Le **rendement** vaut $\eta = P_u / P_{abs}$.

![Une large flèche : 2 021,6 W entrent, 1 500 W sortent à l'arbre, soit 74,2 % ; trois flèches rouges partent vers le bas : 313 W de pertes Joule, 78,2 W de pertes fer et 130,4 W de pertes mécaniques](img/03-bilan-puissance.svg)

::: facile
Le moteur absorbe de la puissance au réseau.
Il chauffe un peu (pertes Joule, fer, mécaniques).
Il rend le reste à l'arbre : c'est la puissance utile.
Le rendement compare utile et absorbé.
:::

> **À retenir** : un moteur asynchrone tourne à $N = N_s(1 - g)$ avec $N_s = 60 f/p$ ; son bilan de puissance s'écrit $P_{abs} = P_u + P_{pertes}$, et son rendement $\eta = P_u/P_{abs}$ vaut typiquement 70 à 95 %.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Vitesse de synchronisme | $N_s$ | $N_s = \dfrac{60 \, f}{p}$ ($p$ = paires de pôles) | tr/min |
| Glissement | $g$ | $g = \dfrac{N_s - N}{N_s}$ | sans unité (ou %) |
| Vitesse du rotor | $N$ | $N = N_s (1 - g)$ | tr/min |
| Puissance absorbée (triphasé) | $P_{abs}$ | $P_{abs} = \sqrt{3} \, U \, I \, \cos\varphi$ | W |
| Puissance réactive | $Q$ | $Q = \sqrt{3} \, U \, I \, \sin\varphi$ | var |
| Puissance apparente | $S$ | $S = \sqrt{3} \, U \, I = \sqrt{P^2 + Q^2}$ | VA |
| Bilan de puissance | — | $P_{abs} = P_u + P_{Joule} + P_{fer} + P_{meca}$ | W |
| Rendement | $\eta$ | $\eta = \dfrac{P_u}{P_{abs}}$ | sans unité |
| Vitesse angulaire | $\Omega$ | $\Omega = \dfrac{2 \pi N}{60}$ | rad/s |
| Couple à l'arbre | $C$ | $C = \dfrac{P_u}{\Omega}$ | N·m |
| Puissance réactive à compenser | $Q_C$ | $Q_C = P \, (\tan\varphi - \tan\varphi')$ | var |

## Vitesse de synchronisme et glissement

Le champ tournant dépend de la fréquence $f$ et du nombre de **paires de pôles** $p$ du stator :

$$N_s = \frac{60 \, f}{p} \qquad g = \frac{N_s - N}{N_s} \qquad N = N_s (1 - g)$$

**Ce que cela représente.**

- **Données.** Réseau $f = 50\,\text{Hz}$, stator à $p = 2$ paires de pôles (4 pôles), rotor mesuré à $N = 1425\,\text{tr/min}$.
- **Résultat.** $N_s = 60 \times 50 / 2 = 1500\,\text{tr/min}$ ; $g = (1500 - 1425)/1500 = 0{,}05 = 5\,\%$.
- **Interprétation.** À vide, $g \approx 0$ et $N \approx N_s$ ; en charge, $g$ augmente (2 à 8 % selon la taille du moteur) : le rotor « glisse » par rapport au champ. Le glissement transmet la puissance au rotor.

::: demonstration Vitesse de synchronisme
**Données.** Fréquence $f$ (Hz), $p$ paires de pôles.

**On cherche.** $N_s$ en tr/min.

**Raisonnement.** Démonstration directe : le champ fait un tour en $p$ périodes, soit un tour tous les $p/f$ secondes ; en tr/min, multiplier par 60.
**Étape 1, la période du champ.** $T_{champ} = p / f$ (s par tour).
**Étape 2, la fréquence de rotation.** $N_s = 60 / T_{champ} = 60 f / p$ (tr/min).

**Conclusion.** $N_s = 60 f / p$ en tr/min. Analyse d'unités : 1/s × s/min = tr/min ✓.

**Source.** [Thierry Nowak, « Moteur asynchrone, étude des grandeurs caractéristiques », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_modele_1.html)
:::

## Le bilan de puissance et le rendement

$$P_{abs} = P_u + P_{pertes} \qquad \eta = \frac{P_u}{P_{abs}}$$

**Ce que cela représente.**

- **Données.** Moteur du robot : $U = 400\,\text{V}$, $I = 3{,}39\,\text{A}$, $\cos\varphi = 0{,}86$, $P_u = 1500\,\text{W}$.
- **Méthode.** $P_{abs} = \sqrt{3} \times 400 \times 3{,}39 \times 0{,}86 = 2021{,}6\,\text{W}$ ; pertes $= 2021{,}6 - 1500 = 521{,}6\,\text{W}$.
- **Résultat.** $\eta = 1500 / 2021{,}6 = 0{,}742 = 74{,}2\,\%$.
- **Interprétation.** Sur 100 W absorbés, 74 W partent à l'arbre et 26 W chauffent le moteur. La répartition choisie pour les 521,6 W : Joule 313 W (60 %), fer 78,2 W (15 %), mécaniques 130,4 W (25 %).

## Le couple à l'arbre et la correction du cos φ

Le couple mécanique vaut $C = P_u / \Omega$ avec $\Omega$ en **rad/s** (jamais en tr/min). Pour relever le $\cos\varphi$ de $\varphi$ à $\varphi'$ (éviter la pénalité du fournisseur d'énergie), une **batterie de condensateurs** fournit :

$$Q_C = P \, (\tan\varphi - \tan\varphi')$$

**Ce que cela représente.**

- **Données.** $P = 2021{,}6\,\text{W}$, $\cos\varphi = 0{,}86$ ($\tan\varphi = 0{,}593$), objectif $\cos\varphi' = 0{,}95$ ($\tan\varphi' = 0{,}329$).
- **Résultat.** $Q_C = 2021{,}6 \times (0{,}5934 - 0{,}3287) = 535\,\text{var}$, soit 3 condensateurs d'environ 178 var. On les place côté réseau, jamais entre un variateur et son moteur.
- **Interprétation.** Le courant de ligne baisse alors de 3,39 A à $2021{,}6/(1{,}732 \times 400 \times 0{,}95) = 3{,}07\,\text{A}$ : les câbles et le transformateur sont moins chargés.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $N_s$ | vitesse de synchronisme | 1500 tr/min à 50 Hz, p = 2 |
| $g$ | glissement | 5 % en charge nominale |
| $P_{abs}$ | puissance absorbée au réseau | 2021,6 W |
| $P_u$ | puissance utile à l'arbre | 1500 W |
| $\eta$ | rendement | 74,2 % |
| $C$ | couple à l'arbre | 10,05 N·m |
| $Q_C$ | puissance réactive des condensateurs | 535 var |

## Le regard du Système international

Les formules de la chaîne d'énergie s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela.

On y ajoute des unités dérivées : $1\text{W} = 1\text{V·A} = 1\text{J/s}$, $1\text{N·m} = 1\text{J}$. La puissance apparente se compte en volts-ampères (VA) et la puissance réactive en vars. La vitesse angulaire est en rad/s. Le tr/min n'est pas une unité SI : $1\text{ tr/min} = \frac{2\pi}{60}\text{ rad/s}$.

**Le couple à l'arbre, tr/min converti en rad/s avant le calcul.** Le rotor du moteur du robot tourne à $N = 1425\text{ tr/min}$ :

$$\Omega = \frac{2\pi N}{60} = \frac{2\pi \times 1425}{60} = 149{,}2\,\text{rad/s}$$

$$C = \frac{P_u}{\Omega} = \frac{1500\,\text{W}}{149{,}2\,\text{rad/s}} = 10{,}05\,\text{N·m} \;✓$$

Vérification en avant : $P_u = C\,\Omega = 10{,}05 \times 149{,}2 = 1499{,}9 \approx 1500\,\text{W}$ ✓ (le rad étant sans dimension, W/(rad/s) = N·m).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $N_s = \dfrac{60\,f}{p}$ | $f$ en Hz = s⁻¹, $p$ sans unité | $\text{s}^{-1} \times \text{s/min} = \text{tr/min}$ ✓ |
| $g = \dfrac{N_s - N}{N_s}$ | tr/min | $\frac{\text{tr/min}}{\text{tr/min}} = 1$ (sans unité) ✓ |
| $N = N_s(1 - g)$ | tr/min | tr/min ✓ |
| $P_{abs} = \sqrt{3}\,U\,I\,\cos\varphi$ | $U$ en V, $I$ en A | $\text{V·A} = \text{W}$ ✓ |
| $Q = \sqrt{3}\,U\,I\,\sin\varphi$ | V, A | var ✓ |
| $S = \sqrt{3}\,U\,I = \sqrt{P^2 + Q^2}$ | V, A | VA ✓ |
| $P_{abs} = P_u + P_{Joule} + P_{fer} + P_{meca}$ | W | W ✓ |
| $\eta = \dfrac{P_u}{P_{abs}}$ | W / W | sans unité ✓ |
| $\Omega = \dfrac{2\pi N}{60}$ | $N$ en tr/min | $\frac{\text{rad}}{\text{tr}} \times \frac{\text{tr}}{\text{min}} \times \frac{\text{min}}{\text{s}} = \text{rad/s}$ ✓ |
| $C = \dfrac{P_u}{\Omega}$ | W, rad/s | $\frac{\text{W}}{\text{rad/s}} = \text{N·m}$ ✓ |
| $Q_C = P\,(\tan\varphi - \tan\varphi')$ | W | var ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mm, tr/min, kWh, mbar, °C…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : chaîne d'énergie,<br/>P = √3 U I cos φ (ch. 2)"] --> B["1re : moteur asynchrone,<br/>glissement, bilan complet"]
    B --> C["Régulation PID (ch. 4) :<br/>le variateur règle N"]
    B --> D["Sécurité (ch. 10) :<br/>coupure, arrêt d'urgence"]
```

Le chapitre 2 de 2de donnait les formules de base ($P = \sqrt{3} U I \cos\varphi$, $\eta_{glob}$, $C = P/\Omega$). Ce chapitre détaille la machine elle-même : d'où vient la vitesse, pourquoi le glissement, quelles pertes, et comment compenser le $\cos\varphi$ — utile pour la [régulation de vitesse](04-automatique-regulation-pid.md) (variateur) et la [sécurité](10-securite-systemes-durabilite.md).

# Exemple travaillé

**Bilan complet du moteur du robot de la cellule.** C'est un moteur ancien à 4 pôles, différent de celui du chapitre 2 de seconde. Un moteur neuf de cette taille atteint environ 85 % de rendement.

Réseau triphasé $U = 400\,\text{V}$, $f = 50\,\text{Hz}$, stator $p = 2$ paires de pôles. Plaque : $N = 1425\,\text{tr/min}$, $I = 3{,}39\,\text{A}$, $\cos\varphi = 0{,}86$, $P_u = 1500\,\text{W}$. Calculer $N_s$, $g$, $P_{abs}$, les pertes et leur répartition, $\eta$, le couple $C$ à l'arbre.

**Étape 1, vitesse de synchronisme et glissement.**

$$N_s = \frac{60 \times 50}{2} = 1500\,\text{tr/min} \qquad g = \frac{1500 - 1425}{1500} = 0{,}05 = 5\,\%$$

**Étape 2, puissance absorbée.**

$$P_{abs} = \sqrt{3} \times 400 \times 3{,}39 \times 0{,}86 = 1{,}7320508 \times 400 \times 3{,}39 \times 0{,}86 = 2021{,}6\,\text{W}$$

**Étape 3, pertes et rendement.** Pertes $= 2021{,}6 - 1500 = 521{,}6\,\text{W}$ ; répartition : Joule $0{,}60 \times 521{,}6 = 313{,}0\,\text{W}$, fer $0{,}15 \times 521{,}6 = 78{,}2\,\text{W}$, mécaniques $0{,}25 \times 521{,}6 = 130{,}4\,\text{W}$ (somme 521,6 W ✓). Rendement :

$$\eta = \frac{1500}{2021{,}6} = 0{,}742 = 74{,}2\,\%$$

**Étape 4, couple à l'arbre.** $\Omega = 2\pi \times 1425 / 60 = 149{,}23\,\text{rad/s}$ ;

$$C = \frac{P_u}{\Omega} = \frac{1500}{149{,}23} = 10{,}05\,\text{N·m}$$

**Étape 5, interpréter.** Après le réducteur ($\eta_t = 0{,}90$, rapport $i = 20$), le couple utile vaut $C_{utile} = i \, \eta_t \, C = 20 \times 0{,}90 \times 10{,}05 = 180{,}9\,\text{N·m}$ et la vitesse $N_{utile} = 1425/20 = 71{,}25\,\text{tr/min}$. Le réducteur ralentit et augmente le couple.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
U, I, cosphi, f, p, N, Pu = 400, 3.39, 0.86, 50, 2, 1425, 1500
Ns = 60 * f / p
g = (Ns - N) / Ns
Pabs = math.sqrt(3) * U * I * cosphi
pertes = Pabs - Pu
eta = Pu / Pabs
Om = 2 * math.pi * N / 60
C = Pu / Om
print("Ns =", fr(Ns, 0), "tr/min ; g =", fr(g * 100, 1), "%")
print("Pabs =", fr(Pabs, 1), "W ; pertes =", fr(pertes, 1), "W (Joule",
      fr(0.60 * pertes, 1), ", fer", fr(0.15 * pertes, 1), ", meca",
      fr(0.25 * pertes, 1), ")")
print("eta =", fr(eta * 100, 1), "% ; C =", fr(C, 2),
      "N.m ; après reducteur i=20, eta_t=0,90 : C_utile =",
      fr(20 * 0.90 * C, 1), "N.m")
```

![Le rendement part de zéro à vide, atteint 62 % au quart de charge, puis environ 74 % près du plein régime, où la courbe devient presque plate](img/03-courbe-rendement.svg)

**Sur le graphe.**

- **Courbe.** À vide, le rendement est nul. Puis $\eta$ monte vite avec la charge. On a supposé les pertes fer et mécaniques fixes, et les pertes Joule proportionnelles au carré de la charge.
- **Lecture.** Au quart de la charge, soit 375 W utiles, $\eta = 62\,\%$. À pleine charge, soit 1 500 W, $\eta = 74{,}2\,\%$.
- **Interprétation.** Un moteur trop gros pour son travail a un mauvais rendement. On choisit un moteur dont la puissance est proche du besoin.

# Pièges classiques

> **Piège classique** : confondre N et Ns. $N_s = 1500\,\text{tr/min}$ est la vitesse du **champ**, pas du rotor ; le rotor tourne à $N = 1425\,\text{tr/min}$. Prendre 1500 dans $C = P/\Omega$ donne $C = 1500/157{,}08 = 9{,}55\,\text{N·m}$ au lieu de 10,05 N·m. **Détection** : la plaque signalétique donne toujours $N$, jamais $N_s$.

> **Piège n°2** : exprimer le glissement en tr/min. $g = 75\,\text{tr/min}$ est faux : $g = 75/1500 = 0{,}05 = 5\,\%$ (sans unité). **Détection** : $g$ est un rapport de deux vitesses, il est sans unité.

> **Piège n°3** : oublier cos φ dans Pabs, ou confondre P, Q et S. $P = \sqrt{3} U I \cos\varphi$ (W), $Q = \sqrt{3} U I \sin\varphi$ (var), $S = \sqrt{3} U I$ (VA). Oublier $\cos\varphi$ donne $I = 2021{,}6/692{,}8 = 2{,}92\,\text{A}$ au lieu de 3,39 A : le câble serait sous-dimensionné de 14 %. **Détection** : toujours écrire les trois puissances avec leur unité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Vitesse de synchronisme

**Difficulté : 1/5**

$f = 50\,\text{Hz}$, $p = 1$ paire de pôles. Calculer $N_s$. Même question pour $p = 3$.

**Solution**

$$N_s = \frac{60 \times 50}{1} = 3000\,\text{tr/min} \qquad N_s = \frac{60 \times 50}{3} = 1000\,\text{tr/min}$$

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
for p in (1, 2, 3, 4):
    print("p =", p, "→ Ns = 60 x 50 /", p, "=", fr(60 * 50 / p, 0), "tr/min")
```

::: demonstration
**Données.** $f = 50\,\text{Hz}$, $p$.

**On cherche.** $N_s$.

**Raisonnement.** Démonstration directe : $N_s = 60 f / p$.

**Conclusion.** 3000 tr/min (p = 1), 1000 tr/min (p = 3). Analyse d'unités : tr/min ✓.
:::

## Exercice 2 — Glissement

**Difficulté : 2/5**

$N_s = 1500\,\text{tr/min}$, $N = 1455\,\text{tr/min}$. Calculer $g$ en % et la vitesse angulaire $\Omega$ du rotor en rad/s.

**Solution**

$$g = \frac{1500 - 1455}{1500} \times 100 = \frac{45}{1500} \times 100 = 3\,\% \qquad \Omega = \frac{2\pi \times 1455}{60} = 152{,}36\,\text{rad/s}$$

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("g =", fr((1500 - 1455) / 1500 * 100, 1), "% ; Omega =",
      fr(2 * math.pi * 1455 / 60, 2), "rad/s")
```

::: demonstration
**Données.** $N_s = 1500$, $N = 1455\,\text{tr/min}$.

**On cherche.** $g$ et $\Omega$.

**Raisonnement.** Démonstration directe : $g = (N_s - N)/N_s$ ; $\Omega = 2\pi N/60$.

**Conclusion.** $g = 3\,\%$ ; $\Omega = 152{,}36\,\text{rad/s}$. Analyse d'unités : sans unité ✓ ; rad/s ✓.
:::

## Exercice 3 — Puissance absorbée et rendement

**Difficulté : 3/5**

Un moteur triphasé 400 V, $I = 5\,\text{A}$, $\cos\varphi = 0{,}80$ fournit $P_u = 2200\,\text{W}$. Calculer $P_{abs}$, les pertes et $\eta$.

**Solution**

$$P_{abs} = \sqrt{3} \times 400 \times 5 \times 0{,}80 = 2771{,}3\,\text{W} \qquad \eta = \frac{2200}{2771{,}3} = 0{,}794 = 79{,}4\,\%$$

Pertes $= 2771{,}3 - 2200 = 571{,}3\,\text{W}$.

```python run
import math
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Pabs = math.sqrt(3) * 400 * 5 * 0.80
print("Pabs =", fr(Pabs, 1), "W ; pertes =", fr(Pabs - 2200, 1), "W ; eta =",
      fr(2200 / Pabs * 100, 1), "%")
```

::: demonstration
**Données.** $U = 400\,\text{V}$, $I = 5\,\text{A}$, $\cos\varphi = 0{,}80$, $P_u = 2200\,\text{W}$.

**On cherche.** $P_{abs}$, pertes, $\eta$.

**Raisonnement.** Démonstration directe : formule triphasée, puis bilan et quotient.

**Conclusion.** $P_{abs} = 2771{,}3\,\text{W}$ ; pertes $= 571{,}3\,\text{W}$ ; $\eta = 79{,}4\,\%$. Analyse d'unités : W ✓.
:::

## Exercice 4 — Couple à l'arbre

**Difficulté : 3/5**

$P_u = 1500\,\text{W}$ à $N = 1425\,\text{tr/min}$. Calculer $C = P_u/\Omega$. Que vaudrait $C$ si on oubliait la conversion en rad/s ?

**Solution**

$$\Omega = \frac{2\pi \times 1425}{60} = 149{,}23\,\text{rad/s} \qquad C = \frac{1500}{149{,}23} = 10{,}05\,\text{N·m}$$

Sans conversion : $1500/1425 = 1{,}05\,\text{N·m}$ — faux d'un facteur $2\pi/60 \approx 0{,}105$.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Om = 2 * math.pi * 1425 / 60
print("Omega =", fr(Om, 2), "rad/s ; C =", fr(1500 / Om, 2),
      "N.m ; erreur si tr/min :", fr(1500 / 1425, 2), "N.m")
```

::: demonstration
**Données.** $P_u = 1500\,\text{W}$, $N = 1425\,\text{tr/min}$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $\Omega = 2\pi N/60$ puis $C = P_u/\Omega$.

**Conclusion.** $C = 10{,}05\,\text{N·m}$. Analyse d'unités : W/(rad/s) = N·m ✓ (rad sans dimension).
:::

## Exercice 5 — Puissance réactive et batterie de condensateurs

**Difficulté : 4/5**

Moteur 400 V, $I = 3{,}39\,\text{A}$, $\cos\varphi = 0{,}86$ ($P_{abs} = 2021{,}6\,\text{W}$). On vise $\cos\varphi' = 0{,}95$. Calculer $Q$ initiale, $Q_C$ à fournir et le nouveau courant de ligne.

**Solution**

$\sin\varphi = \sqrt{1 - 0{,}86^2} = 0{,}5103$ ; $Q = \sqrt{3} \times 400 \times 3{,}39 \times 0{,}5103 = 1198\,\text{var}$. $\tan\varphi = 0{,}5934$, $\tan\varphi' = \sqrt{1 - 0{,}95^2}/0{,}95 = 0{,}3287$.

$$Q_C = 2021{,}6 \times (0{,}5934 - 0{,}3287) = 2021{,}6 \times 0{,}2647 = 535\,\text{var}$$

Nouveau courant : $I' = \dfrac{2021{,}6}{\sqrt{3} \times 400 \times 0{,}95} = 3{,}07\,\text{A}$ (contre 3,39 A, soit −9,4 %).

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
U, I, cosphi = 400, 3.39, 0.86
P = math.sqrt(3) * U * I * cosphi
sinphi = math.sqrt(1 - cosphi ** 2)
Q = math.sqrt(3) * U * I * sinphi
Qc = P * (sinphi / cosphi - math.sqrt(1 - 0.95 ** 2) / 0.95)
Ip = P / (math.sqrt(3) * U * 0.95)
print("P =", fr(P, 1), "W ; Q =", fr(Q, 0), "var ; QC =", fr(Qc, 0),
      "var ; I' =", fr(Ip, 2), "A (au lieu de", fr(I, 2), "A)")
```

::: demonstration
**Données.** $U$, $I$, $\cos\varphi = 0{,}86$, objectif $\cos\varphi' = 0{,}95$.

**On cherche.** $Q$, $Q_C$, $I'$.

**Raisonnement.** Démonstration directe : $Q = \sqrt{3} U I \sin\varphi$ ; $Q_C = P(\tan\varphi - \tan\varphi')$ ; $I' = P/(\sqrt{3} U \cos\varphi')$.

**Conclusion.** $Q = 1198\,\text{var}$ ; $Q_C = 535\,\text{var}$ ; $I' = 3{,}07\,\text{A}$. Analyse d'unités : var ✓, A ✓.
:::

## Exercice 6 — Pertes détaillées d'un moteur

**Difficulté : 4/5**

$P_{abs} = 2021{,}6\,\text{W}$, $P_u = 1500\,\text{W}$. Répartir les pertes (Joule 60 %, fer 15 %, mécaniques 25 %) en watts et vérifier la somme.

**Solution**

Pertes $= 521{,}6\,\text{W}$ ; Joule $= 0{,}60 \times 521{,}6 = 313{,}0\,\text{W}$ ; fer $= 0{,}15 \times 521{,}6 = 78{,}2\,\text{W}$ ; méca $= 0{,}25 \times 521{,}6 = 130{,}4\,\text{W}$. Somme : $313{,}0 + 78{,}2 + 130{,}4 = 521{,}6\,\text{W}$ ✓.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
pertes = 2021.6 - 1500
print("pertes =", fr(pertes, 1), "W ; Joule =", fr(0.60 * pertes, 1),
      "; fer =", fr(0.15 * pertes, 1), "; meca =", fr(0.25 * pertes, 1),
      "; somme =", fr(0.60 * pertes + 0.15 * pertes + 0.25 * pertes, 1), "W")
```

::: demonstration
**Données.** $P_{abs}$, $P_u$, répartition 60/15/25.

**On cherche.** Les trois pertes en W.

**Raisonnement.** Démonstration directe : pertes = Pabs − Pu ; chaque poste = fraction × pertes.

**Conclusion.** 313,0 W ; 78,2 W ; 130,4 W, somme 521,6 W ✓. Analyse d'unités : W ✓.
:::

## Exercice 7 — Bilan journalier du moteur de la cellule (exercice pivot : énergie)

**Difficulté : 5/5**

Le moteur du robot de la cellule fonctionne comme dans l'exemple travaillé ($P_{abs} = 2021{,}6\,\text{W}$, $N = 1425\,\text{tr/min}$, $g = 5\,\%$). La cellule produit 8 h/jour, 220 j/an. Le variateur maintient le rapport U/f constant : à mi-vitesse (autour de 675 tr/min), la tension vaut $U' = 200\,\text{V}$ et le courant reste 3,39 A.

![Le réseau, le variateur, le moteur et le réducteur se suivent ; un tableau compare la pleine vitesse et la mi-vitesse : 400 et 200 V, 50 et 25 Hz, 1 425 et 675 tr/min, 2 021,6 et 1 010,8 W](img/03-pivot-moteur.svg)

1. Vérifier $g = 5\,\%$ et calculer le couple $C$ à l'arbre à pleine vitesse.
2. Calculer l'énergie absorbée sur une journée de 8 h ($E = P_{abs} \times t$), en J et en kWh.
3. À mi-vitesse (U' = 200 V, f' = 25 Hz), calculer $N_s'$ et $P_{abs}'$ (I et cos φ inchangés). Quelle énergie absorbe une journée moitié pleine vitesse, moitié mi-vitesse ? L'énergie par carton a-t-elle baissé ?

**Rappel.** L'énergie électrique se calcule par $E = P \times t$ avec $t$ en secondes pour des joules, et $1\,\text{kWh} = 3{,}6\,\text{MJ}$ ([objet, innovation et écoconception, 2de](../technologie-seconde/01-objet-technique-innovation-ecoconception.md)). Le champ tournant vaut $N_s = 60 f/p$.

**Solution**

1. $g = (1500 - 1425)/1500 = 5\,\%$ ✓ ; $C = 1500/149{,}23 = 10{,}05\,\text{N·m}$.

2. $t = 8 \times 3600 = 28\,800\,\text{s}$ ;

   $$E = 2021{,}6 \times 28\,800 = 58\,222\,208\,\text{J} = 58{,}22\,\text{MJ} = 16{,}17\,\text{kWh}$$

3. À mi-vitesse : $N_s' = 60 \times 25 / 2 = 750\,\text{tr/min}$ ; $P_{abs}' = \sqrt{3} \times 200 \times 3{,}39 \times 0{,}86 = 1010{,}8\,\text{W}$ (la moitié, car U est divisée par 2). Journée moitié/mi : $E' = (2021{,}6 + 1010{,}8)/2 \times 28\,800 = 1516{,}2 \times 28\,800 = 43\,666\,656\,\text{J} = 12{,}13\,\text{kWh}$. On absorbe $16{,}17 - 12{,}13 = 4{,}04\,\text{kWh}$ de moins, soit 25 %. Mais la cellule déplace aussi 25 % de cartons en moins : l'énergie par carton ne change pas.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Pabs, t = 2021.6, 8 * 3600
E = Pabs * t
Pabs2 = math.sqrt(3) * 200 * 3.39 * 0.86
E2 = (Pabs + Pabs2) / 2 * t
print("g =", fr((1500 - 1425) / 1500 * 100, 1), "% ; C =",
      fr(1500 / (2 * math.pi * 1425 / 60), 2), "N.m")
print("E jour =", fr(E, 0), "J =", fr(E / 3.6e6, 2),
      "kWh ; mi-vitesse : Ns' =", fr(60 * 25 / 2, 0), "tr/min, Pabs' =",
      fr(Pabs2, 1), "W")
print("E jour mixte =", fr(E2 / 3.6e6, 2), "kWh ; en moins =",
      fr((E - E2) / 3.6e6, 2), "kWh/jour (", fr((E - E2) / E * 100, 1), "%)")
```

::: demonstration
**Données.** $P_{abs} = 2021{,}6\,\text{W}$, $t = 28\,800\,\text{s}$, mi-vitesse $U' = 200\,\text{V}$, $f' = 25\,\text{Hz}$, $I$ et $\cos\varphi$ constants.

**On cherche.** $g$, $C$, $E$ en J et kWh, $P_{abs}'$, la différence.

**Raisonnement.** Démonstration directe : glissement ; $C = P_u/\Omega$ ; $E = P t$ ; à U/f constant, $P \propto U$ donc $P_{abs}' = P_{abs}/2$.
**Étape 1, glissement et couple.** $g = 5\,\%$ ; $C = 10{,}05\,\text{N·m}$.
**Étape 2, énergie journalière.** $E = 58\,222\,208\,\text{J} = 16{,}17\,\text{kWh}$.
**Étape 3, mi-vitesse.** $N_s' = 750\,\text{tr/min}$ ; $P_{abs}' = 1010{,}8\,\text{W}$ ; 4,04 kWh de moins par jour (25 %).

**Conclusion.** La journée mixte absorbe 25 % d'énergie en moins, pour 25 % de cartons en moins. Ralentir est utile quand on a moins à transporter, pour ne pas tourner à vide. Analyse d'unités : W × s = J ✓ ; J / 3,6×10⁶ = kWh ✓.

**Source.** [Thierry Nowak, « Moteur asynchrone, étude des grandeurs caractéristiques », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_modele_1.html)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi le rotor ne rattrape-t-il pas le champ ?
2. Quelle vitesse de champ pour 50 Hz et 2 paires de pôles ?
3. Quelles sont les trois familles de pertes ?
4. Que faut-il convertir avant de calculer un couple ?
5. À couple égal, ralentir réduit-il l'énergie par carton ?

**Solution**

1. À la même vitesse, plus aucun courant ne serait créé dans le rotor, donc plus aucun couple. À revoir : [Le champ tournant entraîne le rotor](#le-champ-tournant-entraine-le-rotor).
2. $60 \times 50/2 = 1\,500\,\text{tr/min}$. À revoir : [Vitesse de synchronisme et glissement](#vitesse-de-synchronisme-et-glissement).
3. Les pertes Joule, les pertes fer et les pertes mécaniques. À revoir : [Le bilan de puissance : de l'absorbé à l'utile](#le-bilan-de-puissance-de-l-absorbe-a-l-utile).
4. Les tours par minute en radians par seconde. À revoir : [Le couple à l'arbre et la correction du cos φ](#le-couple-a-l-arbre-et-la-correction-du-cos).
5. Non dans notre modèle : on absorbe moins, mais on déplace moins de cartons. À revoir : [Exercice 7 — Bilan journalier du moteur de la cellule (exercice pivot : énergie)](#exercice-7-bilan-journalier-du-moteur-de-la-cellule-exercice-pivot-energie).

## L'essentiel

- Champ tournant : $\boldsymbol{N_s = 60 f / p}$ (tr/min) ; le rotor glisse : $\boldsymbol{g = (N_s - N)/N_s}$ et $\boldsymbol{N = N_s(1-g)}$.
- Puissance triphasée : $\boldsymbol{P_{abs} = \sqrt{3}\, U I \cos\varphi}$ (W) ; $Q = \sqrt{3}\, U I \sin\varphi$ (var) ; $S = \sqrt{P^2 + Q^2}$ (VA).
- Bilan : $\boldsymbol{P_{abs} = P_u + P_{pertes}}$ (Joule, fer, mécaniques) ; $\boldsymbol{\eta = P_u / P_{abs}}$.
- Couple : $\boldsymbol{C = P_u / \Omega}$ avec $\boldsymbol{\Omega = 2\pi N/60}$ (rad/s, jamais tr/min).
- Compensation : $\boldsymbol{Q_C = P(\tan\varphi - \tan\varphi')}$ (var).
- Fil rouge : moteur cellule $N_s = 1500$, $N = 1425$, $g = 5\,\%$, $P_{abs} = 2021{,}6\,\text{W}$, $\eta = 74{,}2\,\%$, $C = 10{,}05\,\text{N·m}$.
- Image mentale : le rotor qui « court après » le champ tournant, à 5 % près.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Vitesse du champ tournant | $N_s = 60 f / p$ | Ex. 1 |
| Glissement | $g = (N_s - N)/N_s$ | Ex. 2 |
| Puissance absorbée triphasée | $P_{abs} = \sqrt{3} U I \cos\varphi$ | Ex. 3, 5 |
| Rendement | $\eta = P_u / P_{abs}$ | Exemple, ex. 3 |
| Couple à l'arbre | $C = P_u/\Omega$, $\Omega = 2\pi N/60$ | Ex. 4, 7 |
| Compenser le cos φ | $Q_C = P(\tan\varphi - \tan\varphi')$ | Ex. 5 |
| Énergie sur une durée | $E = P \times t$ ; 1 kWh = 3,6 MJ | Ex. 7 |

# Ressources et liens

## Sources du cours

- [Thierry Nowak, « Moteur asynchrone, étude des grandeurs caractéristiques », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_modele_1.html) : vitesse de synchronisme, glissement et couple.
- [Thierry Nowak, « La variation de vitesse du moteur asynchrone », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/mas_variation_vitesse.html) : variation de vitesse à rapport tension sur fréquence constant.
- [Georges Stentz, *Circuits électriques alimentés en régime sinusoïdal monophasé et triphasé équilibré*, École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/stentz1/3KEL1M01/PDF/3KEL1M01-SN2021.pdf) : puissances en triphasé et compensation.
- [Thierry Nowak, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : couple tiré de la puissance et de la vitesse.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [La chaîne d'énergie : préactionneurs, actionneurs, rendement (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md)
- [Cours — moteur asynchrone triphasé, glissement, plaque signalétique (recherche YouTube)](https://www.youtube.com/results?search_query=moteur+asynchrone+triphas%C3%A9+glissement+plaque+signal%C3%A9tique+cours)
- [Cours — bilan de puissance, rendement, compensation cos phi (recherche YouTube)](https://www.youtube.com/results?search_query=bilan+de+puissance+moteur+rendement+compensation+cos+phi+cours)
