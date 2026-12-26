---
id: Timmy-TEC-1RE-FADD-001
titre: Fabrication additive et soustractive avancées
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, FAO, usinage 5 axes, HSM, MRR, rugosité Ra, FDM, SLA, SLS, SLM, coût pièce, stratégies d'usinage]
ordre: 8
resume: En usinage, la FAO choisit des stratégies (ébauche, finition) et on calcule le taux d'enlèvement MRR = ae·ap·Vf, la hauteur théorique des crêtes Rt = fz²/(8 rε) et la puissance de coupe P = kc·MRR/60000. En fabrication additive, on compare FDM (coût matière + temps), SLA/DLP (résine, couches fines) et SLS/SLM (poudre, métal). On choisit le procédé par le coût complet de la pièce. Fil rouge : le support de capteur de la cellule — dépôt de filament 3,94 € en 55 min, usinage 5,65 € en 4 min 11 s, résine trop chère.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [procédés de fabrication : usinage, FDM, assemblage (2de)](../technologie-seconde/06-procedes-fabrication-usinage-fdm-assemblage.md) · [CAO et maquettage numérique : STL, slicer (2de)](../technologie-seconde/05-cao-maquettage-numerique.md) · [matériaux et procédés de mise en forme (1re)](06-materiaux-procedes.md) · **Sert à** : [conduite de projet technologique](09-projet-technologique.md) (coût des prototypes)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · prototypage de pièces et procédés de réalisation : choix d'un procédé selon le coût, la durée et la qualité

> **Au-delà du programme** · Le débit de copeaux, la rugosité théorique et la puissance de coupe sont approfondis en BUT génie mécanique et productique.

**À la fin de ce cours, vous saurez :**

- distinguer l'ébauche, la finition et les principaux procédés additifs ;
- calculer un débit de matière enlevée et un temps d'usinage (exercices 1 et 4) ;
- estimer une rugosité et une puissance de coupe (exercices 2 et 3) ;
- estimer une durée d'impression (exercice 6) ;
- calculer le coût d'une pièce et choisir un procédé (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'usinage soustractif piloté par la FAO

La **FAO (fabrication assistée par ordinateur)** traduit le modèle de CAO (conception assistée par ordinateur) en **trajectoires d'outil**. On distingue trois stratégies :

- l'**ébauche** enlève vite la matière ;
- la **finition** suit le profil, avec une faible passe ;
- le **perçage** fait les trous.

En **3 axes**, l'outil et la pièce se déplacent en ligne droite. En **5 axes**, deux rotations s'ajoutent.

On usine des formes complexes en une seule prise, avec un outil plus court (moins de flexion). Le **HSM (High Speed Machining)** usine vite, avec de petites passes latérales ($a_e$) et de grandes vitesses de broche.

::: facile
L'ébauche enlève beaucoup de matière vite.
La finition donne la cote et l'état de surface.
Le 5 axes incline l'outil ou la pièce.
Le HSM (High Speed Machining, usinage grande vitesse) usine vite avec de petites passes.
:::

## La fabrication additive : plusieurs procédés

Quatre procédés sont courants :

- le **FDM** (dépôt de filament fondu), vu en seconde : couches de 0,1 à 0,3 mm ;
- le **SLA** (stéréolithographie) : un laser ou un écran durcit une résine liquide, par couches de 25 à 100 µm ;
- le **SLS** (frittage laser) : un laser soude une poudre de plastique ;
- le **SLM** (fusion laser) : un laser fond une poudre de métal, pour des pièces denses.

Chacun a son matériau, sa précision, son temps et son coût : on choisit par **comparaison chiffrée**.

![Trois cadres : l'usinage enlève la matière, environ 4 min et 5,65 € ; le dépôt de filament ajoute des couches, environ 55 min et 3,94 € ; la résine durcit à la lumière, 3 h 20 et 34,63 €](img/08-comparaison-procedes.svg)

::: facile
Le FDM (dépôt de filament fondu) dépose du plastique fondu, couche par couche.
Le SLA (stéréolithographie) durcit de la résine liquide, très finement.
Le SLM (fusion laser de poudre métal) fait des pièces en métal.
On compare coût, temps et finition avant de choisir.
:::

> **À retenir** : un procédé se choisit en calculant le **coût complet de la pièce** (matière + temps machine × tarif + main d'œuvre) et en vérifiant la qualité visée (rugosité Ra, précision). Le soustractif enlève (MRR), l'additif ajoute (couches).

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Taux d'enlèvement de matière | $MRR$ | $MRR = a_e \times a_p \times V_f$ | mm³/min |
| Hauteur théorique des crêtes | $R_t$ | $R_t = \dfrac{f_z^2}{8 \, r_\varepsilon}$ | mm (µm usuel) |
| Puissance de coupe | $P$ | $P = \dfrac{k_c \, MRR}{60\,000}$ ($k_c$ en N/mm², MRR en mm³/min) | W |
| Temps d'usinage d'une passe | $t$ | $t = \dfrac{L}{V_f}$ | min |
| Coût d'une pièce | $C$ | $C = C_{matière} + \dfrac{t_{machine}}{3600} \times T_{horaire} + C_{MO}$ | € |
| Temps d'impression FDM | $t_{imp}$ | $t_{imp} = \dfrac{V_{imp}}{S_{fil} \, v} \times (1 + \tau_{déplacements})$ | s |
| Temps SLA | $t_{SLA}$ | $t_{SLA} = n_{couches} \times t_{couche}$ avec $n_{couches} = H/e$, arrondi au-dessus | s |

## Le taux d'enlèvement de matière (MRR)

En fraisage, l'outil enlève un copeau de section $a_e \times a_p$ (prise latérale × profondeur) à la vitesse d'avance $V_f$ :

$$MRR = a_e \, a_p \, V_f$$

**Ce que cela représente.**

- **Données.** Fraise 2 tailles, $a_e = 6\,\text{mm}$ (le long d'un bord, moitié du diamètre), $a_p = 2\,\text{mm}$, $V_f = 994{,}65\,\text{mm/min}$.
- **Résultat.** $MRR = 6 \times 2 \times 994{,}65 = 11\,935{,}8\,\text{mm}^3\text{/min}$.
- **Interprétation.** Le MRR mesure la productivité de l'usinage : doubler $V_f$ double le MRR (mais réduit la durée de vie de l'outil).

## Rugosité théorique et puissance de coupe

L'outil laisse de petites crêtes sur la surface. Avec un rayon de bec $r_\varepsilon$, leur hauteur théorique vaut :

$$R_t = \frac{f_z^2}{8 \, r_\varepsilon}$$

La rugosité moyenne $R_a$, celle que l'on écrit sur les plans, vaut environ $R_t/4$. La puissance de coupe se calcule avec la **pression spécifique de coupe** $k_c$, environ 700 N/mm² pour l'aluminium et 2 000 pour l'acier :

$$P = \frac{k_c \, MRR}{60\,000}$$

**Ce que cela représente.**

- **Données.** $f_z = 0{,}05\,\text{mm/dent}$, $r_\varepsilon = 0{,}8\,\text{mm}$, $k_c = 700\,\text{N/mm}^2$, $MRR = 11\,935{,}8\,\text{mm}^3\text{/min}$.
- **Résultat.** $R_t = 0{,}05^2/(8 \times 0{,}8) = 3{,}9 \times 10^{-4}\,\text{mm} = 0{,}39\,\mu m$, donc $R_a \approx 0{,}1\,\mu m$ ; $P = 700 \times 11\,935{,}8/60\,000 = 139\,\text{W}$.
- **Interprétation.** La vraie rugosité mesurée vaut souvent 3 à 5 fois la valeur théorique (effets dynamiques, usure). La puissance de coupe se vérifie contre la puissance disponible de la broche.

::: demonstration Puissance de coupe par bilan énergétique
**Données.** $k_c$ (N/mm²), $MRR$ (mm³/min).

**On cherche.** $P$ en W.

**Raisonnement.** Démonstration directe : énergie par unité de volume enlevée = $k_c$ (J/mm³ = N/mm²) ; puissance = énergie × débit volumique.
**Étape 1, le débit en mm³/s.** $MRR/60$.
**Étape 2, la puissance en mW.** $P_{mW} = k_c \times MRR/60$ (car N/mm² × mm³/s = mW).
**Étape 3, en W.** $P_W = k_c \times MRR / 60\,000$.

**Conclusion.** $P = k_c \, MRR / 60\,000$ (W). Analyse d'unités : N/mm² × mm³/s = N·mm/s = mJ/s = mW ✓.

**Source.** [*Les paramètres de coupe*, cours d'analyse de fabrication, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F6_Les_param_coupe.pdf)
:::

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $a_e$, $a_p$ | prise latérale, profondeur de passe | 6 mm ; 2 mm |
| $V_f$ | avance de la table | 994,65 mm/min |
| $MRR$ | débit volumique enlevé | 11 935,8 mm³/min |
| $f_z$ | avance par dent | 0,05 mm/dent |
| $r_\varepsilon$ | rayon d'angle de la fraise | 0,8 mm |
| $R_t$, $R_a$ | hauteur des crêtes, rugosité moyenne | 0,39 µm et 0,1 µm, théoriques |
| $k_c$ | pression spécifique de coupe | 700 N/mm² (alu) |
| $T_{horaire}$ | tarif horaire machine | 60 €/h |

## Le regard du Système international

Les formules des procédés s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : $1\text{W} = 1\text{J/s}$ et $1\text{Pa} = 1\text{N/m}^2$, donc $1\text{N/mm}^2 = 10^6\text{ Pa} = 1\text{ MPa}$ (la pression spécifique de coupe $k_c$). Le mm³/min se convertit en m³/s et le µm en m avant le calcul.

**La puissance de coupe, MRR et $k_c$ convertis en SI avant le calcul.** Fraisage de l'aluminium : $MRR = 11\,935{,}8\text{ mm}^3/\text{min}$ et $k_c = 700\text{ N/mm}^2$ :

$$MRR_{SI} = 11\,935{,}8 \times 10^{-9}\,\text{m}^3 / 60\,\text{s} = 1{,}989 \times 10^{-7}\,\text{m}^3/\text{s} \qquad k_c = 700 \times 10^{6}\,\text{Pa}$$

$$P = k_c \times MRR_{SI} = 7 \times 10^{8}\,\text{Pa} \times 1{,}989 \times 10^{-7}\,\text{m}^3/\text{s} = 139\,\text{W} \;✓$$

Vérification par la formule d'atelier du chapitre : $P = \dfrac{k_c\,MRR}{60\,000} = \dfrac{700 \times 11\,935{,}8}{60\,000} = 139\,\text{W}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $MRR = a_e\,a_p\,V_f$ | mm × mm × mm/min | mm³/min (m³/s en SI) ✓ |
| $R_t = \dfrac{f_z^2}{8\,r_\varepsilon}$ | mm | mm (µm usuel : 1 µm = 10⁻⁶ m) ✓ |
| $P = \dfrac{k_c\,MRR}{60\,000}$ | $k_c$ en N/mm², $MRR$ en mm³/min | $\frac{\text{N}}{\text{mm}^2} \times \frac{\text{mm}^3}{\text{min}} \times \frac{1}{60\,000} = \text{W}$ ✓ |
| $t = \dfrac{L}{V_f}$ | mm, mm/min | min (s en SI) ✓ |
| $C = C_{matière} + \dfrac{t_{machine}}{3600} \times T_{horaire} + C_{MO}$ | $t_{machine}$ en s, $T_{horaire}$ en €/h | $\text{s} \times \frac{\text{€}}{3600\,\text{s}} = \text{€}$ ✓ |
| $t_{imp} = \dfrac{V_{imp}}{S_{fil}\,v} \times (1 + \tau_{déplacements})$ | m³, m², m/s | $\frac{\text{m}^3}{\text{m}^2 \times \text{m/s}} = \text{s}$ ✓ |
| $t_{SLA} = n_{couches} \times t_{couche}$ | sans unité, s | s ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mm, mm³/min, µm, N/mm²…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : usinage (Vc, Vf),<br/>FDM, STL (ch. 5, 6)"] --> B["1re : FAO 3/5 axes, MRR,<br/>Ra, FDM/SLA/SLM, coût"]
    B --> C["Projet (ch. 9) :<br/>coût des prototypes"]
```

Les chapitres 5 et 6 de 2de donnaient les formules de base ($V_c$, $V_f$, $t = L/V_f$, couches FDM). Ce chapitre ajoute les **stratégies FAO**, le MRR, la rugosité théorique, la puissance de coupe, et la **comparaison chiffrée des procédés additifs/soustractifs** par le coût complet — utile au [projet](09-projet-technologique.md).

# Exemple travaillé

**Usiner une rainure dans le carter en aluminium de la cellule et chiffrer le coût.** Rainure de $L = 200\,\text{mm}$, largeur $12\,\text{mm}$, profondeur totale $4\,\text{mm}$ en 2 passes de $a_p = 2\,\text{mm}$.

Fraise 3 dents, $D = 12\,\text{mm}$, $f_z = 0{,}05\,\text{mm/dent}$, $V_c = 250\,\text{m/min}$, $a_e = 12\,\text{mm}$ (la fraise coupe sur toute la largeur), $r_\varepsilon = 0{,}8\,\text{mm}$, $k_c = 700\,\text{N/mm}^2$. Tarif machine : 60 €/h. Calculer $N$, $V_f$, $MRR$, $R_t$, $P$, le temps total et le coût machine.

**Étape 1, la fréquence de broche et l'avance.**

$$N = \frac{1000 \times V_c}{\pi D} = \frac{250\,000}{\pi \times 12} = 6631\,\text{tr/min} \qquad V_f = f_z \times z \times N = 0{,}05 \times 3 \times 6631 = 994{,}65\,\text{mm/min}$$

**Étape 2, le MRR.**

$$MRR = a_e \, a_p \, V_f = 12 \times 2 \times 994{,}65 = 23\,871{,}6\,\text{mm}^3\text{/min}$$

**Étape 3, rugosité et puissance.**

$$R_t = \frac{f_z^2}{8 r_\varepsilon} = \frac{0{,}0025}{6{,}4} = 3{,}9 \times 10^{-4}\,\text{mm} = 0{,}39\,\mu m \qquad P = \frac{700 \times 23\,871{,}6}{60\,000} = 278{,}5\,\text{W}$$

**Étape 4, temps et coût.** Une passe : $t = L/V_f = 200/994{,}65 = 0{,}2011\,\text{min} = 12{,}1\,\text{s}$ ; deux passes : $t_{tot} = 24{,}1\,\text{s}$. Coût machine : $\dfrac{24{,}1}{3600} \times 60 = 0{,}40\,\text{€}$. La broche dispose de 2,2 kW : 279 W, c'est bien moins ✓.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Vc, D, z, fz = 250, 12, 3, 0.05
N = 1000 * Vc / (math.pi * D)
Vf = fz * z * N
ae, ap, L = 12, 2, 200
MRR = ae * ap * Vf
Rt = fz ** 2 / (8 * 0.8)
P = 700 * MRR / 60000
t = 2 * L / Vf
cout = t / 3600 * 60
print("N =", fr(N, 0), "tr/min ; Vf =", fr(Vf, 2), "mm/min")
print("MRR =", fr(MRR, 1), "mm³/min ; Rt =", fr(Rt * 1000, 2), "µm ; P =",
      fr(P, 1), "W")
print("t total (2 passes) =", fr(t, 1), "s ; coût machine =", fr(cout, 2), "€")
```

![Deux barres : l'ébauche enlève 23 872 mm³ par minute, la finition 3 581, soit 6,7 fois moins](img/08-graphe-mrr.svg)

**Sur le graphe.**

- **Barres.** L'ébauche (grande $a_p$) a un MRR élevé (23 872 mm³/min) ; la finition (petite $a_p = 0{,}3\,\text{mm}$) un MRR 6,7 fois plus faible (3 581 mm³/min).
- **Lecture.** À la même avance, une passe de finition dure autant qu'une passe d'ébauche, 12,1 s, pour 6,7 fois moins de matière.
- **Interprétation.** On ébauche vite (gros MRR), on finit lentement (petite passe, bonne rugosité) : c'est la règle des stratégies FAO.

# Pièges classiques

> **Piège classique** : calculer le MRR en mélangeant mm et m. $a_e = 0{,}006\,\text{m}$, $a_p = 0{,}002\,\text{m}$, $V_f = 0{,}99465\,\text{m/min}$ donnent $MRR = 1{,}19 \times 10^{-5}\,\text{m}^3\text{/min}$. Lire ce nombre en mm³/min le rend un milliard de fois trop petit : 1 m³ vaut $10^9$ mm³. **Détection** : écrire l'unité à chaque facteur et convertir avant.

> **Piège n°2** : prendre la rugosité théorique pour la rugosité réelle. La vraie valeur mesurée (rugosimètre) vaut souvent 3 à 5 fois la valeur théorique, à cause des vibrations et de l'usure de l'outil. **Détection** : la cote « Ra 0,8 » du dessin exige une stratégie de finition (petit $f_z$, petit $a_p$), pas seulement un calcul.

> **Piège n°3** : oublier les déplacements à vide en FDM. Le temps $t = V_{imp}/(S_{fil} v)$ ne compte que la dépose ; les déplacements rapides ajoutent 10 à 30 % au temps réel affiché par le slicer. **Détection** : comparer le temps calculé au temps du slicer ; retenir le plus grand.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — MRR simple

**Difficulté : 1/5**

$a_e = 4\,\text{mm}$, $a_p = 1\,\text{mm}$, $V_f = 500\,\text{mm/min}$. Calculer le MRR.

**Solution**

$$MRR = 4 \times 1 \times 500 = 2000\,\text{mm}^3\text{/min}$$

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("MRR = 4 x 1 x 500 =", fr(4 * 1 * 500, 0), "mm3/min")
```

::: demonstration
**Données.** $a_e = 4\,\text{mm}$, $a_p = 1\,\text{mm}$, $V_f = 500\,\text{mm/min}$.

**On cherche.** $MRR$.

**Raisonnement.** Démonstration directe : $MRR = a_e a_p V_f$.

**Conclusion.** $2000\,\text{mm}^3\text{/min}$. Analyse d'unités : mm × mm × mm/min = mm³/min ✓.
:::

## Exercice 2 — Rugosité théorique

**Difficulté : 2/5**

$f_z = 0{,}08\,\text{mm/dent}$, $r_\varepsilon = 1\,\text{mm}$. Calculer $R_t$, puis une estimation de $R_a$, en µm.

**Solution**

$$R_t = \frac{0{,}08^2}{8 \times 1} = \frac{0{,}0064}{8} = 8 \times 10^{-4}\,\text{mm} = 0{,}8\,\mu m \qquad R_a \approx \frac{0{,}8}{4} = 0{,}2\,\mu m$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Rt = 0.08 ** 2 / 8 * 1000
print("Rt =", fr(Rt, 2), "µm ; Ra environ", fr(Rt / 4, 2), "µm")
```

::: demonstration
**Données.** $f_z = 0{,}08\,\text{mm}$, $r_\varepsilon = 1\,\text{mm}$.

**On cherche.** $R_t$ et $R_a$.

**Raisonnement.** Démonstration directe : $R_t = f_z^2/(8 r_\varepsilon)$.

**Conclusion.** $R_t = 0{,}8\,\mu m$ et $R_a \approx 0{,}2\,\mu m$. Analyse d'unités : mm²/mm = mm ✓.
:::

## Exercice 3 — Puissance de coupe

**Difficulté : 3/5**

$k_c = 2000\,\text{N/mm}^2$ (acier), $MRR = 6000\,\text{mm}^3\text{/min}$. Calculer $P$ en W. La broche développe 3 kW : passe-t-elle ?

**Solution**

$$P = \frac{2000 \times 6000}{60\,000} = 200\,\text{W}$$

200 W ≪ 3000 W ✓ : la broche passe largement (avec un rendement de 0,8, le moteur absorbe $200/0{,}8 = 250$ W).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("P = 2000 x 6000 / 60000 =", fr(2000 * 6000 / 60000, 0),
      "W (broche 3 kW : OK)")
```

::: demonstration
**Données.** $k_c = 2000\,\text{N/mm}^2$, $MRR = 6000\,\text{mm}^3\text{/min}$.

**On cherche.** $P$.

**Raisonnement.** Démonstration directe : $P = k_c MRR/60000$.

**Conclusion.** $P = 200\,\text{W}$. Analyse d'unités : W ✓.
:::

## Exercice 4 — Temps d'usinage

**Difficulté : 3/5**

$L = 350\,\text{mm}$, $V_f = 800\,\text{mm/min}$, 3 passes identiques. Calculer le temps total en s.

**Solution**

$$t = 3 \times \frac{350}{800} = 3 \times 0{,}4375 = 1{,}3125\,\text{min} = 78{,}75\,\text{s}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("t = 3 x 350/800 =", fr(3 * 350 / 800 * 60, 2), "s")
```

::: demonstration
**Données.** $L = 350\,\text{mm}$, $V_f = 800\,\text{mm/min}$, 3 passes.

**On cherche.** $t$ total.

**Raisonnement.** Démonstration directe : $t = n_{passes} \times L/V_f$.

**Conclusion.** $t = 78{,}75\,\text{s}$. Analyse d'unités : min × 60 = s ✓.
:::

## Exercice 5 — Coût d'une pièce usinée

**Difficulté : 4/5**

Bloc alu 60×60×30 mm à 5 €/kg ($\rho = 2700\,\text{kg/m}^3$), temps machine 251 s, tarif 60 €/h, main d'œuvre 10 min à 30 €/h. Calculer le coût complet.

**Solution**

Masse : $V = 108\,\text{cm}^3 = 1{,}08 \times 10^{-4}\,\text{m}^3$ → $m = 2700 \times 1{,}08 \times 10^{-4} = 0{,}2916\,\text{kg}$ → matière $= 1{,}46\,\text{€}$. Machine : $251/3600 \times 60 = 4{,}18\,\text{€}$. MO : $10/60 \times 30 = 5\,\text{€}$. Total :

$$C = 1{,}46 + 4{,}18 + 5 = 10{,}64\,\text{€}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m = 2700 * 108e-6
C = m * 5 + 251 / 3600 * 60 + 10 / 60 * 30
print("matiere =", fr(m * 5, 2), "€ ; machine =", fr(251 / 3600 * 60, 2),
      "€ ; MO =", fr(10 / 60 * 30, 1), "€ ; total =", fr(C, 2), "€")
```

::: demonstration
**Données.** Bloc 60×60×30 mm alu, 5 €/kg, 251 s à 60 €/h, 10 min MO à 30 €/h.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $C = \rho V \times prix_{kg} + t/3600 \times T + t_{MO}/60 \times T_{MO}$.

**Conclusion.** $C = 10{,}64\,\text{€}$. Analyse d'unités : € ✓.
:::

## Exercice 6 — Temps FDM avec déplacements à vide

**Difficulté : 4/5**

Pièce de $V_{imp} = 10\,000\,\text{mm}^3$, filament $d = 1{,}75\,\text{mm}$ ($S_{fil} = \pi d^2/4$), $v = 1{,}5\,\text{mm/s}$ (vitesse du filament qui entre dans la tête), déplacements à vide +20 %. Calculer $t_{imp}$.

**Solution**

$$S_{fil} = \frac{\pi \times 1{,}75^2}{4} = 2{,}4053\,\text{mm}^2 \qquad t = \frac{10\,000}{2{,}4053 \times 1{,}5} \times 1{,}20 = 2\,772 \times 1{,}20 = 3\,326\,\text{s} \approx 55\,\text{min}$$

```python run
import math
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
S = math.pi / 4 * 1.75 ** 2
t = 10000 / (S * 1.5) * 1.20
print("S_fil =", fr(S, 4), "mm2 ; t =", fr(t, 0), "s, soit", fr(t / 60, 1),
      "min (dépose seule :", fr(t / 1.20, 0), "s)")
```

::: demonstration
**Données.** $V_{imp} = 10\,000\,\text{mm}^3$, $d = 1{,}75\,\text{mm}$, $v = 1{,}5\,\text{mm/s}$, +20 %.

**On cherche.** $t_{imp}$.

**Raisonnement.** Démonstration directe : $t = V/(S v) \times (1 + \tau)$.

**Conclusion.** $t = 3\,326\,\text{s}$, soit environ 55 min. Analyse d'unités : mm³/(mm²·mm/s) = s ✓.
:::

## Exercice 7 — Choisir le procédé du support de capteur (exercice pivot : fabrication)

**Difficulté : 5/5**

On doit fabriquer le support de capteur de la cellule (50 × 50 × 20 mm, volume plein 50 cm³). Trois choix : le **FDM** en plastique PLA (acide polylactique), l'**usinage** dans un bloc d'aluminium de 60 × 60 × 30 mm, ou le **SLA** en résine.

- FDM : remplissage à 20 %, donc $V_{imp} = 10\,\text{cm}^3$. Filament 20 €/kg, $\rho_{PLA} = 1{,}24\,\text{g/cm}^3$, $S_{fil} = 2{,}4053\,\text{mm}^2$, $v = 1{,}5\,\text{mm/s}$, +20 % déplacements, tarif imprimante 4 €/h.
- Usinage : alu 5 €/kg, $\rho_{alu} = 2700\,\text{kg/m}^3$, environ 50 000 mm³ à enlever, avec $MRR = 11\,935{,}8\,\text{mm}^3\text{/min}$, tarif machine 60 €/h.
- SLA : résine 100 €/L, volume pièce + 30 % de supports, $H = 20\,\text{mm}$, couche $e = 0{,}05\,\text{mm}$, 30 s par couche, tarif 10 €/h.

On ne compte pas ici le réglage des machines. Pour la pièce définitive, on exige une rugosité $R_a \leq 3{,}2\,\mu m$.

![Un tableau compare coût, durée et rugosité des trois procédés ; dessous, le filament est retenu pour le prototype et l'usinage pour la pièce définitive](img/08-pivot-procede.svg)

1. Calculer le coût FDM (matière + machine).
2. Calculer le coût usinage (bloc, puis temps de coupe × tarif).
3. Calculer le coût SLA (résine + couches × temps × tarif).
4. Décider : prototype et pièce définitive (justifier avec Ra et coût).

**Rappel.** Le temps d'impression FDM et la taille du STL ont été vus au [chapitre 5 de 2de](../technologie-seconde/05-cao-maquettage-numerique.md) ; le MRR et la rugosité théorique dans ce chapitre.

**Solution**

1. **FDM.** Masse : $m = 1{,}24 \times 10 = 12{,}4\,\text{g}$ → matière $= 0{,}0124 \times 20 = 0{,}248\,\text{€}$. Temps : $t = 3\,326\,\text{s}$ (exercice 6) → machine $= 3\,326/3600 \times 4 = 3{,}70\,\text{€}$. Total : $C_{FDM} = 3{,}94\,\text{€}$.

2. **Usinage.** Matière : $m = 2700 \times 1{,}08 \times 10^{-4} = 0{,}2916\,\text{kg}$ → 1,46 €. Temps de coupe : on enlève $V = 50\,000\,\text{mm}^3$ ; $t = 50\,000/11\,935{,}8 = 4{,}19\,\text{min} = 251\,\text{s}$ → machine $= 251/3600 \times 60 = 4{,}19\,\text{€}$. Total : $C_{usinage} = 5{,}65\,\text{€}$. Rugosité : $R_a \approx 0{,}1\,\mu m$ en théorie. Même 5 fois plus grande, elle reste sous 3,2 µm ✓.

3. **SLA.** Volume : $10 \times 1{,}3 = 13\,\text{cm}^3 = 0{,}013\,\ell$ → résine $= 1{,}30\,\text{€}$. Couches : $n = 20/0{,}05 = 400$ ; temps $= 400 \times 30 = 12\,000\,\text{s} = 3{,}33\,\text{h}$ → machine $= 3{,}33 \times 10 = 33{,}33\,\text{€}$. Total : $C_{SLA} = 34{,}63\,\text{€}$.

4. **Décision.** Prototype : **FDM**, 3,94 €, 55 min, et la machine travaille seule. Pièce définitive : **usinage**, 5,65 €, rugosité conforme. Le FDM laisse une rugosité d'environ 15 µm, au-dessus des 3,2 µm exigés. Le SLA coûte trop cher pour cette pièce simple : 34,63 €.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
m_fdm = 1.24 * 10 / 1000
t_fdm = 10000 / (2.4053 * 1.5) * 1.20
C_fdm = m_fdm * 20 + t_fdm / 3600 * 4
m_alu = 2700 * 60 * 60 * 30 * 1e-9
t_us = 50000 / 11935.8 * 60
C_us = m_alu * 5 + t_us / 3600 * 60
V_sla = 10 * 1.3 / 1000
n = math.ceil(20 / 0.05)
t_sla = n * 30
C_sla = V_sla * 100 + t_sla / 3600 * 10
print("FDM : t =", fr(t_fdm / 60, 0), "min ; C =", fr(C_fdm, 2), "€")
print("usinage : t =", fr(t_us, 0), "s ; C =", fr(C_us, 2), "€")
print("SLA : n =", n, "couches ; t =", fr(t_sla / 3600, 2), "h ; C =",
      fr(C_sla, 2), "€")
```

::: demonstration
**Données.** Géométrie et tarifs des trois procédés.

**On cherche.** Les trois coûts et la décision.

**Raisonnement.** Démonstration directe : coût = matière + temps machine × tarif ; le temps FDM vient du slicing, l'usinage du MRR, le SLA du nombre de couches.
**Étape 1, FDM.** $C = 3{,}94\,\text{€}$, $t = 55\,\text{min}$.
**Étape 2, usinage.** $C = 5{,}65\,\text{€}$, $t = 251\,\text{s}$, $R_a$ bien sous 3,2 µm ✓.
**Étape 3, SLA.** $C = 34{,}63\,\text{€}$, $t = 3{,}33\,\text{h}$.

**Conclusion.** Prototype en FDM (3,94 €), pièce définitive en usinage (5,65 €, rugosité conforme). Analyse d'unités : € ✓, s ✓.

**Source.** [*Les paramètres de coupe*, cours d'analyse de fabrication, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F6_Les_param_coupe.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que cherche l'ébauche ? Et la finition ?
2. Quel débit pour $a_e = 4$ mm, $a_p = 1$ mm et $V_f = 500$ mm/min ?
3. Que comprend le coût complet d'une pièce ?
4. La rugosité mesurée est-elle égale à la rugosité théorique ?
5. Pourquoi la pièce définitive est-elle usinée ?

**Solution**

1. L'ébauche enlève vite la matière. La finition donne la cote et l'état de surface. À revoir : [L'usinage soustractif piloté par la FAO](#l-usinage-soustractif-pilote-par-la-fao).
2. $2\,000\,\text{mm}^3\text{/min}$. À revoir : [Exercice 1 — MRR simple](#exercice-1-mrr-simple).
3. La matière, le temps de machine et la main-d'œuvre. À revoir : [La fabrication additive : plusieurs procédés](#la-fabrication-additive-plusieurs-procedes).
4. Non, elle est souvent plus grande : vibrations, usure de l'outil. À revoir : [Pièges classiques](#pieges-classiques).
5. Le dépôt de filament laisse une surface trop rugueuse pour l'exigence. À revoir : [Exercice 7 — Choisir le procédé du support de capteur (exercice pivot : fabrication)](#exercice-7-choisir-le-procede-du-support-de-capteur-exercice-pivot-fabrication).

## L'essentiel

- FAO : stratégies d'ébauche (gros MRR) puis de finition (petite passe, Ra visée) ; 3 axes / 5 axes ; HSM.
- Usinage :
  - $\boldsymbol{MRR = a_e \, a_p \, V_f}$ (mm³/min)
  - $\boldsymbol{R_t = \dfrac{f_z^2}{8 r_\varepsilon}}$ (hauteur théorique des crêtes ; $R_a \approx R_t/4$)
  - $\boldsymbol{P = \dfrac{k_c \, MRR}{60\,000}}$ (W, kc en N/mm²)
- Coût complet d'une pièce :
  - $\boldsymbol{C = C_{matière} + \dfrac{t_{machine}}{3600} T_{horaire} + C_{MO}}$
- Additif : FDM ($t = V_{imp}/(S_{fil} v) \times (1+\tau)$), SLA ($n = H/e$ couches), SLS/SLM (poudre).
- Fil rouge : support de capteur — FDM 3,94 € en 55 min ; usinage 5,65 € en 4 min 11 s ; SLA 34,63 €.
- Image mentale : ébauche rapide en gros copeaux, finition lente en petits copeaux brillants.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Productivité d'usinage | $MRR = a_e a_p V_f$ | Exemple, ex. 1 |
| Rugosité visée | $R_t = f_z^2/(8 r_\varepsilon)$ | Ex. 2 |
| Puissance de coupe | $P = k_c MRR/60000$ | Ex. 3 |
| Temps d'usinage | $t = n_{passes} L/V_f$ | Ex. 4 |
| Coût complet d'une pièce | $C = C_{matière} + t/3600 \times T + C_{MO}$ | Ex. 5, 7 |
| Temps FDM (avec déplacements) | $t = V/(S v) \times 1{,}2$ | Ex. 6 |
| Choisir un procédé | comparer C, t, Ra | Ex. 7 |

# Ressources et liens

## Sources du cours

- [*Les paramètres de coupe*, cours d'analyse de fabrication, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F6_Les_param_coupe.pdf) : vitesses, avance et débit de copeaux.
- [David Trif, *Rugosité et frettage, solutions*, université de Liège, 2012](https://orbi.uliege.be/bitstream/2268/37987/1/Solutions_Frettage.pdf) : hauteur théorique des crêtes et rugosité moyenne.
- [Ministère de l'Éducation nationale, *Programmes de spécialité de première STI2D*, BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) : procédés et prototypage en première STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Procédés de fabrication (2de)](../technologie-seconde/06-procedes-fabrication-usinage-fdm-assemblage.md) · [CAO et maquettage numérique (2de)](../technologie-seconde/05-cao-maquettage-numerique.md)
- [Cours — FAO, stratégies d'usinage, MRR (recherche YouTube)](https://www.youtube.com/results?search_query=FAO+strat%C3%A9gies+usinage+MRR+fraisage+cours)
- [Cours — impression 3D avancée : FDM, SLA, SLS, SLM (recherche YouTube)](https://www.youtube.com/results?search_query=impression+3D+FDM+SLA+SLS+SLM+comparaison+cours)
