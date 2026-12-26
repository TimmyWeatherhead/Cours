---
id: Timmy-TEC-2DE-CENE-001
titre: La chaîne d'énergie — préactionneurs, actionneurs, rendement global
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, chaîne d'énergie, préactionneur, variateur, moteur triphasé, vérin, rendement, cos phi, couple, tr/min, ohm]
ordre: 2
resume: Au-delà de la 3e (alimenter, distribuer, convertir, transmettre), on distingue préactionneurs (variateur, distributeur) et actionneurs (moteur, vérin). On calcule le rendement global (produit des rendements), le courant triphasé I = P/(√3 U cos φ), le couple C = P/Ω avec Ω en rad/s, la force d'un vérin F = p S. Unités SI : V, A, Ω, W, J, Pa, N·m, rad/s, tr/min.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [la chaîne d'énergie en 3e](../../college/technologie-3eme/02-chaine-energie.md) · [l'énergie et le rendement en 3e](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · [objet et écoconception](01-objet-technique-innovation-ecoconception.md) · **Sert à** : [automatique : Grafcet, API, scrutation](04-automatique-grafcet-api-scrutation.md) · [procédés de fabrication](06-procedes-fabrication-usinage-fdm-assemblage.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · thème « Ondes et signaux » : loi d'Ohm, tension et intensité dans un circuit

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». Le courant triphasé, le facteur de puissance $\cos\varphi$ et le couple d'un moteur sont étudiés plus tard, en STI2D ou en BUT.

**À la fin de ce cours, vous saurez :**

- distinguer un préactionneur d'un actionneur ;
- calculer un rendement global et des pertes (exercices 3 et 6) ;
- calculer un courant (exercices 1 et 2) ;
- passer des tours par minute aux radians par seconde (exercice 4) ;
- calculer la force d'un vérin (exercice 5) ;
- réunir tous ces calculs (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Préactionner, puis actionner

En 3e, la fonction DISTRIBUER dosait l'énergie. En 2de, on la découpe en deux : le **préactionneur** reçoit l'ordre de l'automate et dose l'énergie (variateur de vitesse pour un moteur, distributeur pneumatique pour un vérin, relais, gradateur). L'**actionneur** convertit cette énergie en mouvement (moteur électrique, vérin, résistance chauffante).

::: facile
Le préactionneur reçoit l'ordre et dose l'énergie.
L'actionneur transforme l'énergie en mouvement.
Un variateur pilote un moteur.
Un distributeur pilote un vérin.
:::

## Le rendement global d'une chaîne

Chaque étage perd un peu d'énergie (chaleur, frottements). Le **rendement global** est le **produit** des rendements de chaque étage — pas leur somme : $\eta_{glob} = \eta_1 \times \eta_2 \times \cdots$. Les pertes se lisent sur la différence entre puissance absorbée et puissance utile.

![Quatre étages fléchés : alimenter, préactionner avec un variateur, actionner avec un moteur, transmettre avec un réducteur ; le bilan donne 2 021 W absorbés, 1 500 W utiles et 521 W perdus ; à côté, un distributeur commande un vérin](img/02-chaine-complete.svg)

::: facile
Chaque étage perd un peu d'énergie.
Le rendement dit quelle part reste.
On multiplie les rendements des étages.
Le résultat est plus petit que chacun d'eux.
Ce qui manque est parti en chaleur.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Puissance absorbée (mono, résistif) | $P$ | $P = U \times I$ | W |
| Puissance absorbée (mono, cos φ) | $P$ | $P = U \times I \times \cos\varphi$ | W |
| Puissance absorbée (triphasé) | $P$ | $P = \sqrt{3} \times U \times I \times \cos\varphi$ | W |
| Courant (loi d'Ohm) | $I$ | $I = \dfrac{U}{R}$ | A |
| Puissance (loi d'Ohm) | $P$ | $P = \dfrac{U^2}{R} = R \, I^2$ | W |
| Rendement global | $\eta_{glob}$ | $\eta_{glob} = \eta_1 \times \eta_2 \times \cdots \times \eta_n$ | sans unité |
| Puissance absorbée d'une chaîne | $P_{abs}$ | $P_{abs} = \dfrac{P_{utile}}{\eta_{glob}}$ | W |
| Vitesse angulaire | $\Omega$ | $\Omega = \dfrac{2 \pi N}{60}$ avec $N$ en tr/min | rad/s |
| Couple moteur | $C$ | $C = \dfrac{P}{\Omega}$ | N·m |
| Force d'un vérin | $F$ | $F = p \times S$ (S = section du piston) | N |

## Le regard du Système international

- Unités de base et dérivées : le **volt** V, l'**ampère** A, l'**ohm** $\Omega$ avec $1\,\Omega = 1\,\text{V/A}$ ; le **watt** $1\,\text{W} = 1\,\text{J/s} = 1\,\text{V·A}$ ; le **pascal** $1\,\text{Pa} = 1\,\text{N/m}^2$ ; le newton-mètre $1\,\text{N·m} = 1\,\text{J}$.
- Le **tr/min** n'est pas SI : $1\,\text{tr/min} = \dfrac{2\pi}{60}\,\text{rad/s} \approx 0{,}1047\,\text{rad/s}$. Dans $C = P/\Omega$, $\Omega$ est en **rad/s**, jamais en tr/min. Le **bar** : $1\,\text{bar} = 10^5\,\text{Pa}$ ; le cm² : $1\,\text{cm}^2 = 10^{-4}\,\text{m}^2$. Convertir avant.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $P = \sqrt{3}\, U I \cos\varphi$ | V × A = W | W ✓ |
| $I = U/R$ | V / Ω = V/(V/A) | A ✓ |
| $C = P/\Omega$ | W / (rad/s) = J/rad | N·m ✓ (le rad est sans dimension) |
| $F = p S$ | Pa × m² = N/m² × m² | N ✓ |
| $\Omega = 2\pi N/60$ | tr/min × (rad/tr) × (min/s) | rad/s ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : chaîne d'énergie<br/>W, P, eta (ch. 2)"] --> B["2de : préactionneurs,<br/>actionneurs, eta global"]
    B --> C["Automatique (ch. 4) :<br/>l'automate pilote les préactionneurs"]
    B --> D["Procédés (ch. 6) :<br/>puissance de coupe du fraisage"]
```

Dans la cellule de palettisation, l'automate M221 envoie ses ordres aux **préactionneurs** (variateur du tapis, distributeur des ventouses) ; les **actionneurs** (moteur du robot, vérins) exécutent. Ce chapitre chiffre ce que la chaîne consomme réellement.

# Exemple travaillé

**Quel bilan électrique pour le moteur du robot de la cellule ?** Le robot développe $P_{utile} = 1500\,\text{W}$ à la sortie de sa transmission. L'arbre du moteur tourne à $N = 2850\,\text{tr/min}$. La chaîne comporte un variateur ($\eta_v = 0{,}97$), le moteur ($\eta_m = 0{,}85$) et un réducteur ($\eta_t = 0{,}90$), alimentés en triphasé sous $U = 400\,\text{V}$.

Vue du réseau, l'installation a un facteur de puissance $\cos\varphi = 0{,}86$. Calculer le rendement global, la puissance absorbée au réseau, le courant de ligne, le couple à l'arbre, et les pertes.

**Étape 1, le rendement global.** C'est le produit des trois rendements :

$$\eta_{glob} = 0{,}97 \times 0{,}85 \times 0{,}90 = 0{,}74205$$

**Étape 2, la puissance absorbée.** On inverse le rendement global :

$$P_{abs} = \frac{P_{utile}}{\eta_{glob}} = \frac{1500}{0{,}74205} = 2021{,}4271\,\text{W} \approx 2021{,}43\,\text{W}$$

Pertes : $P_{pertes} = 2021{,}4271 - 1500 = 521{,}4271\,\text{W} \approx 521{,}43\,\text{W}$ (de la chaleur).

**Étape 3, le courant de ligne (triphasé).** $P = \sqrt{3}\, U I \cos\varphi$, donc :

$$I = \frac{P_{abs}}{\sqrt{3} \times U \times \cos\varphi} = \frac{2021{,}4271}{1{,}7320508 \times 400 \times 0{,}86} = \frac{2021{,}4271}{595{,}83} = 3{,}3926\,\text{A} \approx 3{,}39\,\text{A}$$

Contrôle par l'autre chemin : $I = \dfrac{P_{utile}}{\eta_{glob} \sqrt{3} U \cos\varphi} = \dfrac{1500}{0{,}74205 \times 595{,}83} = 3{,}3926\,\text{A}$ ✓.

**Étape 4, le couple à l'arbre du moteur.** Avant le réducteur, la puissance vaut $P_{arbre} = 1500/0{,}90 = 1666{,}67\,\text{W}$. On calcule la vitesse angulaire en rad/s, puis le couple :

$$\Omega = \frac{2 \pi \times 2850}{60} = 298{,}4513\,\text{rad/s} \qquad C = \frac{P_{arbre}}{\Omega} = \frac{1666{,}67}{298{,}4513} = 5{,}5844\,\text{N·m}$$

Contrôle : $C = \dfrac{60 \, P_{arbre}}{2 \pi N} = \dfrac{60 \times 1666{,}67}{2 \pi \times 2850} = 5{,}5844\,\text{N·m}$ ✓. Après le réducteur, l'arbre tourne moins vite et le couple est plus grand.

**Étape 5, interpréter.** La chaîne ne rend que $74{,}2$ % de l'énergie absorbée. Si l'on supprimait le variateur ($\eta_v = 1$) : $\eta = 0{,}85 \times 0{,}90 = 0{,}765$, $P_{abs} = 1960{,}78\,\text{W}$, soit une économie de $60{,}64\,\text{W}$ à cette vitesse — mais on perdrait le réglage de vitesse, qui fait souvent économiser bien plus.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_u, eta_v, eta_m, eta_t, cosphi, U = 1500, 0.97, 0.85, 0.90, 0.86, 400
eta_g = eta_v * eta_m * eta_t
P_abs = P_u / eta_g
I = P_abs / (math.sqrt(3) * U * cosphi)
N = 2850
Om = 2 * math.pi * N / 60
C = P_u / eta_t / Om
print("eta global =", fr(eta_g, 5), "; P abs =", fr(P_abs, 2), "W ; pertes =",
      fr(P_abs - P_u, 2), "W")
print("I ligne =", fr(I, 4), "A (approche", fr(I, 2), "A) ; Omega =",
      fr(Om, 2), "rad/s ; C =", fr(C, 4), "N.m (approche", fr(C, 2), ")")
```

![Quatre barres de plus en plus basses : 2 021 W absorbés, 1 961 W après le variateur, 1 667 W après le moteur, 1 500 W après le réducteur ; la part perdue est en rouge](img/02-cascade-puissances.svg)

**Sur le graphe.**

- **Barres.** Chaque barre est la puissance restante après un étage : $2021{,}43 \to 1960{,}78 \to 1666{,}67 \to 1500\,\text{W}$.
- **Lecture.** La dernière barre est la puissance utile ; la somme des différences entre barres donne les pertes, $521{,}43\,\text{W}$.
- **Interprétation.** Le rendement global se lit directement : $\eta_{glob} = 1500 / 2021{,}43 = 0{,}74205$ ✓.

# Pièges classiques

> **Piège classique** : oublier cos φ. En alternatif, $P = U I \cos\varphi$ (mono) ou $\sqrt{3} U I \cos\varphi$ (tri). Sans $\cos\varphi = 0{,}86$, on trouve $I = 2021{,}43/692{,}82 = 2{,}92\,\text{A}$ au lieu de $3{,}39\,\text{A}$ : le câble serait sous-dimensionné. **Détection** : un moteur a toujours un $\cos\varphi < 1$.

> **Piège n°2** : confondre 230 V et 400 V. En triphasé, $U = 400\,\text{V}$ est la **tension composée** entre deux phases ; la tension simple (phase-neutre) vaut $230\,\text{V}$. Mettre 230 dans la formule triphasée donne un courant $\sqrt{3}$ fois trop grand. **Détection** : la formule triphasée exige $U$ composée.

> **Piège n°3** : tr/min au lieu de rad/s dans C = P/Ω. Avec $N = 2850$ tr/min pris pour des rad/s, on trouve $C = 1666{,}67/2850 = 0{,}58\,\text{N·m}$ au lieu de $5{,}58\,\text{N·m}$ : presque 10 fois trop peu. **Détection** : $\Omega = 2\pi N/60$ d'abord.

> **Piège n°4** : sommer les rendements. $0{,}97 + 0{,}85 + 0{,}90 = 2{,}72$ n'a aucun sens ($\eta \leq 1$). Le rendement global est le **produit** : $0{,}74205$. **Détection** : un rendement > 1 est toujours faux.

> **Piège n°5** : bar et cm² dans F = p S. Un piston de 50 mm de diamètre a une section $S = 19{,}63$ cm². Avec $p = 6$ (bar) et $S = 19{,}63$ (cm²), $F = 6 \times 19{,}63 = 117{,}8$ est faux (et faux d'unité) : il faut $600\,000\,\text{Pa} \times 1{,}9635 \times 10^{-3}\,\text{m}^2 = 1178{,}10\,\text{N}$. **Détection** : convertir en Pa et m² avant.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Loi d'Ohm d'un radiateur

**Difficulté : 1/5**

Un radiateur de résistance $R = 46\,\Omega$ est branché sous $U = 230\,\text{V}$. Calculer le courant $I$, puis la puissance $P$ par $P = U I$ et par $P = U^2/R$.

**Solution.** $I = U/R = 230/46 = 5\,\text{A}$. $P = U \times I = 230 \times 5 = 1150\,\text{W}$ ; contrôle $P = U^2/R = 230^2/46 = 52\,900/46 = 1150\,\text{W}$ ✓ (et $P = R I^2 = 46 \times 25 = 1150\,\text{W}$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
R, U = 46, 230
I = U / R
print("I = U/R =", fr(I, 1), "A ; P = U x I =", fr(U * I, 0),
      "W ; controle P = U^2/R =", fr(U * U / R, 0), "W")
```

::: demonstration
**Données.** $U$ (V), $R$ ($\Omega$).

**On cherche.** $I$ puis $P$.

**Raisonnement.** Démonstration directe : loi d'Ohm : $I = U/R$ ; puissance dissipée : $P = U I = U^2/R = R I^2$.

**Conclusion.** $I = U/R$ (A) ; $P = U^2/R$ (W). Analyse d'unités : V/Ω = A ✓ ; V²/Ω = V·A = W ✓.
:::

## Exercice 2 — Courant d'un moteur monophasé

**Difficulté : 2/5**

Un moteur monophasé absorbe $P = 500\,\text{W}$ sous $U = 230\,\text{V}$ avec $\cos\varphi = 0{,}80$. Calculer le courant. Que vaudrait-il si on oubliait $\cos\varphi$ ?

**Solution.** $I = \dfrac{P}{U \cos\varphi} = \dfrac{500}{230 \times 0{,}80} = \dfrac{500}{184} = 2{,}7174\,\text{A} \approx 2{,}72\,\text{A}$. Sans $\cos\varphi$ : $500/230 = 2{,}17\,\text{A}$, sous-estimé de 20 %.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P, U, cosphi = 500, 230, 0.80
I = P / (U * cosphi)
print("moteur mono : I = P/(U x cosphi) =", fr(I, 4), "A (approche", fr(I, 2),
      "A) ; sans cosphi on aurait", fr(P / U, 2), "A")
```

::: demonstration
**Données.** $P$ (W), $U$ (V), $\cos\varphi$ sans unité.

**On cherche.** $I$.

**Raisonnement.** Démonstration directe : $P = U I \cos\varphi$ donc $I = P/(U \cos\varphi)$.

**Conclusion.** $I = \dfrac{P}{U \cos\varphi}$. Analyse d'unités : W/V = A ✓ (le cos φ est sans dimension).
:::

## Exercice 3 — Rendement de deux étages

**Difficulté : 3/5**

Une chaîne comporte deux étages de rendements $\eta_1 = 0{,}90$ et $\eta_2 = 0{,}80$, et fournit $P_{utile} = 400\,\text{W}$. Calculer le rendement global, la puissance absorbée et les pertes.

**Solution.** $\eta_{glob} = 0{,}90 \times 0{,}80 = 0{,}72$ ; $P_{abs} = 400/0{,}72 = 555{,}56\,\text{W}$ ; pertes $= 555{,}56 - 400 = 155{,}56\,\text{W}$. Contrôle : $0{,}72 \times 555{,}56 = 400$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
eta = 0.90 * 0.80
P_u = 400
P_abs = P_u / eta
print("eta global =", fr(eta, 2), "; P abs =", fr(P_abs, 2), "W ; pertes =",
      fr(P_abs - P_u, 2), "W")
```

::: demonstration
**Données.** $\eta_1$, $\eta_2$, $P_{utile}$.

**On cherche.** $\eta_{glob}$, $P_{abs}$, pertes.

**Raisonnement.** Démonstration directe : conservation de la puissance à chaque étage : $P_{abs} \eta_1 \eta_2 = P_{utile}$.

**Conclusion.** $\eta_{glob} = \eta_1 \eta_2$ et $P_{abs} = P_{utile}/(\eta_1 \eta_2)$. Analyse d'unités : W/W = sans unité ✓.
:::

## Exercice 4 — Énergie cinétique d'un volant

**Difficulté : 4/5**

Un volant d'inertie $J = 0{,}5\,\text{kg·m}^2$ tourne à $N = 3000\,\text{tr/min}$. Calculer sa vitesse angulaire en rad/s, puis son énergie cinétique $E_c = \dfrac{1}{2} J \Omega^2$, et recontrôler $N$ depuis $\Omega$.

**Solution.** $\Omega = 2\pi \times 3000/60 = 314{,}16\,\text{rad/s}$ ; $E_c = 0{,}5 \times 0{,}5 \times 314{,}16^2 = 24\,674\,\text{J}$. Contrôle inverse : $N = 60\Omega/(2\pi) = 3000\,\text{tr/min}$ ✓.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
J, N = 0.5, 3000
Om = 2 * math.pi * N / 60
Ec = 0.5 * J * Om * Om
print("Omega =", fr(Om, 2), "rad/s ; Ec = 1/2 J Omega^2 =", fr(Ec, 0),
      "J ; controle N = 60 Omega / (2 pi) =", fr(60 * Om / (2 * math.pi), 1),
      "tr/min")
```

::: demonstration
**Données.** $J$ (kg·m²), $N$ (tr/min).

**On cherche.** $\Omega$ puis $E_c$.

**Raisonnement.** Démonstration directe : $\Omega = 2\pi N/60$ ; énergie cinétique de rotation : $E_c = \frac{1}{2} J \Omega^2$.

**Conclusion.** $E_c = \dfrac{1}{2} J \left(\dfrac{2\pi N}{60}\right)^2$ (J). Analyse d'unités : kg·m² × (rad/s)² = kg·m²/s² = J ✓ (le rad est sans dimension).
:::

## Exercice 5 — Force d'un vérin

**Difficulté : 3/5**

Un vérin est alimenté sous $p = 6\,\text{bar}$ ; son piston a un diamètre $D = 40\,\text{mm}$. Calculer sa section en m² et la force développée $F = p \times S$.

**Solution.** $p = 6 \times 10^5 = 600\,000\,\text{Pa}$ ; $S = \pi D^2/4 = \pi \times (0{,}040)^2/4 = 1{,}2566 \times 10^{-3}\,\text{m}^2$ ; $F = 600\,000 \times 1{,}2566 \times 10^{-3} = 753{,}98\,\text{N}$. C'est la force théorique, en poussant : les frottements en retirent une partie. En tirant, la tige occupe de la place et la force baisse.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
p = 6 * 1e5
D = 40e-3
S = math.pi / 4 * D * D
print("S =", fr(S * 1e3, 4), "x 10^-3 m2 ; F = p x S =", fr(p * S, 2),
      "N ; rappel : 6 bar =", fr(p, 0), "Pa")
```

::: demonstration
**Données.** $p$ (Pa), $D$ (m).

**On cherche.** $S$ puis $F$.

**Raisonnement.** Démonstration directe : section d'un disque : $S = \pi D^2/4$ ; poussée : $F = p S$.

**Conclusion.** $F = \dfrac{\pi D^2}{4} \, p$ (N). Analyse d'unités : m² × N/m² = N ✓.
:::

## Exercice 6 — Les pertes pendant une heure

**Difficulté : 4/5**

Les pertes de la chaîne du robot valent $521{,}4271\,\text{W}$. Quelle énergie est perdue en une heure ? Donner le résultat en J, puis en MJ.

**Solution.** $E = P \times t = 521{,}4271 \times 3600 = 1\,877\,138\,\text{J} \approx 1{,}88\,\text{MJ}$. C'est l'énergie thermique dissipée chaque heure.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
pertes = 521.4271
E = pertes * 3600
print("pertes par heure :", fr(E, 0), "J =", fr(E / 1e6, 2), "MJ")
```

::: demonstration
**Données.** $P$ (W), $t = 1\,\text{h} = 3600\,\text{s}$.

**On cherche.** $E$ en J puis MJ.

**Raisonnement.** Démonstration directe : $E = P t$ ; $1\,\text{MJ} = 10^6\,\text{J}$.

**Conclusion.** $E = 3600 \, P$ (J) $= 3{,}6 \times 10^{-3} P$ (MJ). Analyse d'unités : W × s = J ✓.
:::

## Exercice 7 — La chaîne quelconque

**Difficulté : 5/5**

Généraliser : une chaîne de $n$ étages de rendements $\eta_1, \dots, \eta_n$, alimentée en triphasé ($U$, $\cos\varphi$), dont le dernier étage est un réducteur. Elle fournit $P_{utile}$ et son moteur tourne à $N$ tr/min. Donner $\eta_{glob}$, $P_{abs}$, $I$, $C$. Application : $n = 3$, $\eta = (0{,}97; 0{,}85; 0{,}90)$, $U = 400\,\text{V}$, $\cos\varphi = 0{,}86$, $N = 2850\,\text{tr/min}$.

**Solution.** $\eta_{glob} = \eta_1 \times \eta_2 \times \cdots \times \eta_n$ ; $P_{abs} = P_{utile}/\eta_{glob}$ ; $I = P_{abs}/(\sqrt{3} U \cos\varphi)$ ; $C = 60 P_{utile}/(2\pi N \eta_n)$, car le réducteur vient après l'arbre du moteur. Application : on retrouve l'exemple travaillé ($\eta_{glob} = 0{,}74205$, $P_{abs} = 2021{,}43\,\text{W}$, $I = 3{,}39\,\text{A}$, $C = 5{,}58\,\text{N·m}$). **Ouverture** : la puissance de coupe en fraisage suit le même modèle $P = F \, v$ — chapitre 6.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_u, U, cosphi, N = 1500, 400, 0.86, 2850
etas = [0.97, 0.85, 0.90]
eta_g = 1.0
for e in etas:
    eta_g *= e
P_abs = P_u / eta_g
I = P_abs / (math.sqrt(3) * U * cosphi)
C = 60 * P_u / etas[-1] / (2 * math.pi * N)
print("eta_g =", fr(eta_g, 5), "; P abs =", fr(P_abs, 2), "W ; I =", fr(I, 2),
      "A ; C =", fr(C, 2), "N.m")
```

::: demonstration
**Données.** $\eta_i$, $P_{utile}$, $U$, $\cos\varphi$, $N$.

**On cherche.** $\eta_{glob}$, $P_{abs}$, $I$, $C$.

**Raisonnement.** Démonstration directe : bilan de puissance en cascade : $P_{utile} = P_{abs} \eta_1 \times \eta_2 \times \cdots \times \eta_n$ ; formule triphasée ; $\Omega = 2\pi N/60$ et $C = P_{arbre}/\Omega$ avec $P_{arbre} = P_{utile}/\eta_n$.

**Conclusion.** $\eta_{glob} = (\eta_1 \times \cdots \times \eta_n)$, $P_{abs} = P_{utile}/(\eta_1 \times \cdots \times \eta_n)$, $I = P_{abs}/(\sqrt{3} U \cos\varphi)$, $C = 60 P_{utile}/(2\pi N \eta_n)$. Analyse d'unités : W/(V·A) = A ✓ ; W/(rad/s) = N·m ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait un préactionneur ?
2. Quel est le rendement de deux étages de 0,90 et 0,80 ?
3. Dans quelle unité faut-il la vitesse pour calculer un couple ?
4. Quelle force donne une pression de 6 bar sur 0,001 m² ?
5. Où va l'énergie perdue par un moteur ?

**Solution**

1. Il reçoit l'ordre de l'automate et dose l'énergie envoyée à l'actionneur. À revoir : [Préactionner, puis actionner](#preactionner-puis-actionner).
2. $0{,}90 \times 0{,}80 = 0{,}72$. À revoir : [Exercice 3 — Rendement de deux étages](#exercice-3-rendement-de-deux-etages).
3. En radians par seconde. À revoir : [Pièges classiques](#pieges-classiques).
4. $600\,000 \times 0{,}001 = 600\,\text{N}$. À revoir : [Exercice 5 — Force d'un vérin](#exercice-5-force-d-un-verin).
5. Surtout en chaleur. À revoir : [Le rendement global d'une chaîne](#le-rendement-global-d-une-chaine).

## L'essentiel

- Préactionneur (dose l'énergie) → actionneur (convertit en mouvement) → transmission.
- $\eta_{glob} = \eta_1 \times \eta_2 \times \cdots \times \eta_n$ (produit, jamais somme) ; $P_{abs} = P_{utile}/\eta_{glob}$.
- Triphasé : $P = \sqrt{3}\, U I \cos\varphi$ avec $U = 400\,\text{V}$ composée ; mono : $P = U I \cos\varphi$. Loi d'Ohm : $I = U/R$, $P = U^2/R$.
- $\Omega = 2\pi N/60$ (rad/s) ; $C = P/\Omega$ (N·m) ; $F_{vérin} = p \, S$ (Pa × m² = N).
- Fil rouge : robot $1500\,\text{W}$ utiles, $2850\,\text{tr/min}$ → $\eta_{glob} = 0{,}74205$, $P_{abs} = 2021{,}43\,\text{W}$, $I = 3{,}39\,\text{A}$, $C = 5{,}58\,\text{N·m}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Rendement global | $\eta_{glob} = (\eta_1 \times \cdots \times \eta_n)$ | sans unité | Exemple, étape 1 |
| Puissance absorbée | $P_{abs} = P_{utile}/\eta_{glob}$ | W | Étape 2 |
| Courant triphasé | $I = P/(\sqrt{3}\,U\cos\varphi)$ | A | Étape 3, ex. 2, 7 |
| Couple moteur | $C = P/\Omega$, $\Omega = 2\pi N/60$ | N·m | Étape 4 |
| Force d'un vérin | $F = p S$, $S = \pi D^2/4$ | N | Ex. 5, piège 5 |
| Loi d'Ohm | $I = U/R$ ; $P = U^2/R$ | A ; W | Ex. 1 |
| Énergie de rotation | $E_c = \frac{1}{2} J \Omega^2$ | J | Ex. 4 |

# Ressources et liens

## Sources du cours

- [L. Francis, *Courant, résistance et force électromotrice*, cours de physique, UCLouvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours11-resistances.pdf) : loi d'Ohm et puissance électrique.
- [Georges Stentz, *Circuits électriques alimentés en régime sinusoïdal monophasé et triphasé équilibré*, École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/stentz1/3KEL1M01/PDF/3KEL1M01-SN2021.pdf) : puissance et courant en triphasé.
- [Thierry Nowak, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine, 2021](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : puissance, couple et vitesse d'un moteur.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Rotational Kinetic Energy » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/rke.html) : énergie cinétique de rotation.
- [R. Nave, *HyperPhysics*, université d'État de Géorgie, « Pressure » (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/press.html) : pression, force et surface.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [La chaîne d'énergie en 3e](../../college/technologie-3eme/02-chaine-energie.md)
- [Cours — moteur asynchrone, cos φ, puissance triphasée (recherche YouTube)](https://www.youtube.com/results?search_query=puissance+triphas%C3%A9e+cos+phi+cours)
