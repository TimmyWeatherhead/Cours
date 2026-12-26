---
id: Timmy-TEC-TLE-MPRE-001
titre: Maintenance prédictive, GMAO et jumeau numérique
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, maintenance, prédictive, préventive, corrective, MTBF, MTTR, disponibilité, GMAO, jumeau numérique, vibrations, thermographie, courbe en baignoire]
ordre: 8
resume: Maintenir une ligne, c'est choisir entre maintenance corrective (on répare après la panne), préventive systématique (on remplace à échéance) et prédictive (on mesure l'état réel : vibrations, température, huile, et on intervient juste avant la panne). La GMAO centralise ordres de travail, stocks et historique ; le jumeau numérique confronte le modèle à la mesure en temps réel. On calcule MTBF, MTTR et la disponibilité. Fil rouge : le convoyeur de la cellule (MTBF 293 h, MTTR 1,5 h, disponibilité 99,5 %).
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [modélisation, simulation et jumeau numérique (1re)](../technologie-premiere/02-modelisation-simulation-jumeau.md) · [capteurs et chaîne de mesure (1re)](../technologie-premiere/05-capteurs-metrologie.md) · [énergie et environnement (tle ch. 7)](07-energie-environnement-systeme.md) · [sécurité des machines (tle ch. 5)](05-securite-machines-iso.md) · **Sert à** : [industrie 4.0 : IoT, supervision, MES](09-industrie-4-0-iot.md) · [développement durable et écoconception (ch. 10)](10-developpement-durable-ecoconception.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · instrumentation : capteurs, seuils et exploitation d'une série de mesures

> **Au-delà du programme** · La fiabilité, la disponibilité et l'analyse des vibrations sont étudiées après le bac, en BUT et en école d'ingénieurs.

**À la fin de ce cours, vous saurez :**

- lire la courbe en baignoire ;
- distinguer trois stratégies de maintenance ;
- calculer un temps moyen entre pannes (exercices 1, 4 et 7) ;
- calculer une durée moyenne de réparation et une disponibilité (exercices 2, 3 et 7) ;
- comparer deux stratégies par leur coût (exercices 5 et 7) ;
- situer une vibration par rapport à un seuil (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La courbe en baignoire classe les pannes dans le temps

Le **taux de défaillance** $\lambda$ est le nombre de pannes par heure de fonctionnement. Pour beaucoup de machines, il suit une **courbe en baignoire** :

- la **jeunesse** : les défauts de fabrication apparaissent, puis $\lambda$ baisse ;
- la **vie utile** : les pannes arrivent au hasard, $\lambda$ est à peu près constant ;
- l'**usure** : $\lambda$ augmente.

La maintenance prédictive surveille le début de l'usure et agit **avant** la panne.

![Courbe du taux de pannes : il baisse pendant la jeunesse, reste bas et plat pendant la vie utile, puis monte avec l'usure ; un repère marque l'intervention au début de l'usure](img/08-baignoire.svg)

::: facile
Au début, les pannes viennent des défauts de fabrication.
Au milieu, elles sont aléatoires.
À la fin, c'est l'usure.
La maintenance prédictive intervient avant la panne.
On mesure les vibrations, la température, l'huile.
:::

## Trois stratégies de maintenance

- **Corrective** : on répare après la panne. Elle convient aux pièces bon marché et sans danger, mais l'arrêt est subi.
- **Préventive systématique** : on remplace à date fixe, par exemple un roulement toutes les 5 000 h, même s'il est encore bon.
- **Préventive conditionnelle / prédictive** : on mesure l'état réel : vibrations, température, huile. Un seuil dépassé déclenche l'intervention. La prédictive va plus loin : elle estime la date où le seuil sera atteint.

::: facile
On peut réparer après la panne.
On peut changer la pièce à date fixe.
On peut aussi mesurer son état.
On la change alors au bon moment.
La mesure évite de jeter une pièce encore bonne.
:::

## La GMAO et le jumeau numérique pilotent la maintenance

La **GMAO** (gestion de maintenance assistée par ordinateur) est un logiciel. Il garde la liste des machines, les ordres de travail, le stock de pièces et l'historique des pannes.

Le **jumeau numérique** du convoyeur calcule la température et les vibrations attendues. On les compare aux mesures. Un écart anormal donne l'alerte avant la panne.

::: facile
Un logiciel garde la liste des machines et des pannes.
Il prévoit les interventions.
Le jumeau numérique est une copie de la machine sur ordinateur.
On compare la copie à la vraie machine.
Un écart annonce un problème.
:::

> **À retenir** : on suit la maintenance avec trois nombres : temps entre pannes, durée de réparation et disponibilité. Les mesures permettent ensuite de prévoir la panne au lieu de la subir.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Taux de défaillance | $\lambda$ | $\lambda = \dfrac{n_{pannes}}{T_{fonct}}$ | h⁻¹ |
| MTBF (temps moyen de fonctionnement entre pannes) | $MTBF$ | $MTBF = \dfrac{T_{fonct}}{n_{pannes}} = \dfrac{1}{\lambda}$ | h |
| MTTR (durée moyenne de réparation) | $MTTR$ | $MTTR = \dfrac{\sum t_{réparation}}{n_{pannes}}$ | h |
| Disponibilité | $A$ | $A = \dfrac{MTBF}{MTBF + MTTR}$ | sans unité (ou %) |
| Coût de maintenance | $C_m$ | $C_m = C_{prév} + n_{pannes} \times C_{corr}$ | €/an |
| Seuils de vibration, petite machine | $v_{eff}$ | surveiller dès 1,8 ; dangereux dès 4,5 mm/s | mm/s |

## MTBF, MTTR et disponibilité

Sur une période où l'équipement a fonctionné $T_{fonct}$ heures avec $n$ pannes, de durées de réparation $t_i$ :

$$MTBF = \frac{T_{fonct}}{n} \qquad MTTR = \frac{\sum t_i}{n} \qquad A = \frac{MTBF}{MTBF + MTTR}$$

**Ce que cela représente.**

- **Données.** Convoyeur de la cellule sur 12 mois : $T_{fonct} = 1\,760\,\text{h}$, $n = 6$ pannes, durées de réparation : 2,0 ; 1,0 ; 1,5 ; 0,5 ; 2,5 ; 1,5 h (somme 9,0 h).
- **Résultat.** $MTBF = \dfrac{1\,760}{6} = 293{,}3\,\text{h}$ ; $MTTR = \dfrac{9{,}0}{6} = 1{,}5\,\text{h}$ ; $A = \dfrac{293{,}3}{293{,}3 + 1{,}5} = 0{,}9949 = 99{,}49\,\%$.
- **Interprétation.** Le convoyeur est disponible 99,49 % du temps. Il tombe pourtant en panne toutes les 293 h, soit 37 jours de travail de 8 h.

::: demonstration Disponibilité d'un équipement (MTBF, MTTR)
**Données.** $T_{fonct} = 1\,760\,\text{h}$, $n = 6$ pannes, $\sum t_i = 9{,}0\,\text{h}$.

**On cherche.** $MTBF$, $MTTR$, $A$.

**Raisonnement.** Démonstration directe : définitions des indicateurs de maintenance.
**Étape 1, MTBF.** $MTBF = T_{fonct}/n = 1\,760/6 = 293{,}3\,\text{h}$.
**Étape 2, MTTR.** $MTTR = \sum t_i / n = 9{,}0/6 = 1{,}5\,\text{h}$.
**Étape 3, disponibilité.** $A = MTBF/(MTBF+MTTR)$.
:::: calcul MTBF, MTTR, disponibilité du convoyeur
- [4] T fonct = 8 h/j x 220 j = 1 760 h ; n = 6 pannes.
- [4] MTBF = 1 760 / 6 = 293,3 h (= 1,056 x 10^6 s en SI).
- [3] Somme des réparations = 2,0 + 1,0 + 1,5 + 0,5 + 2,5 + 1,5 = 9,0 h.
- [2] MTTR = 9,0 / 6 = 1,5 h.
- [1] A = 293,3 / (293,3 + 1,5) = 0,9949 = 99,49 %.
::::

**Conclusion.** $MTBF = 293{,}3\,\text{h}$, $MTTR = 1{,}5\,\text{h}$, $A = 99{,}49\,\%$. Analyse d'unités : h ✓ ; sans unité pour $A$ ✓.

**Source.** [Lawrence Leemis, *Reliability*, College of William and Mary (en anglais)](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf)
:::

## Le coût de maintenance arbitre préventif contre correctif

$$C_m = C_{prév} + n_{pannes} \times C_{corr}$$

**Ce que cela représente.**

- **Données.** Cellule : préventif (graissage, contrôles) $C_{prév} = 300\,\text{€/an}$ ; chaque panne corrective coûte $C_{corr} = 150\,\text{€}$ (déplacement, pièce et arrêt) ; $n = 6$ pannes/an.
- **Résultat.** $C_m = 300 + 6 \times 150 = 1\,200\,\text{€/an}$, dont 75 % en correctif.
- **Interprétation.** Les pannes coûtent trois fois plus que l'entretien. Il est donc utile de chercher à en éviter, à condition de compter aussi le prix des capteurs.

## La norme ISO 10816 classe les vibrations

La **vitesse efficace de vibration** $v_{eff}$, en mm/s, indique l'état d'une machine. Pour une petite machine, jusqu'à 15 kW, comme notre convoyeur, on utilise souvent quatre zones :

- **A**, sous 0,71 mm/s : machine neuve ;
- **B**, de 0,71 à 1,80 mm/s : bon état ;
- **C**, de 1,80 à 4,50 mm/s : à surveiller, réparation à prévoir ;
- **D**, au-dessus de 4,50 mm/s : dangereux, on arrête.

Ces seuils viennent de la norme ISO 10816-1, remplacée depuis par la norme ISO 20816-1. Une grosse machine a des seuils plus hauts.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $\lambda$ | taux de défaillance (h⁻¹) | 6/1 760 = 3,41 × 10⁻³ h⁻¹ |
| $MTBF$ | durée moyenne entre pannes (h) | 293,3 h |
| $MTTR$ | durée moyenne de réparation (h) | 1,5 h |
| $A$ | disponibilité (%) | 99,49 % |
| $v_{eff}$ | vitesse vibratoire efficace (mm/s) | surveiller dès 1,8 ; arrêter dès 4,5 |
| $C_m$ | coût de maintenance (€/an) | 1 200 €/an |

## Le regard du Système international

Les grandeurs de la maintenance s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute les unités dérivées (newton, pascal, joule, watt, hertz $1\text{Hz} = 1\text{s}^{-1}$). L'heure du MTBF et le mm/s des vibrations se convertissent **avant** le calcul.

**MTBF en secondes et seuil vibratoire en m/s.** $MTBF = 293{,}3\,\text{h}$ : $1\text{ h} = 3\,600\,\text{s}$, donc $MTBF = 293{,}3 \times 3\,600 = 1{,}056 \times 10^{6}\,\text{s}$. Le seuil de la zone C vaut $1{,}8\,\text{mm/s}$ : $1\text{ mm} = 10^{-3}\,\text{m}$, donc $v_{alerte} = 1{,}8 \times 10^{-3}\,\text{m/s}$. La fréquence de rotation du moteur (1 450 tr/min) vaut $f = \dfrac{1\,450}{60} = 24{,}17\,\text{Hz}$ (tr/min → Hz : diviser par 60, 1 Hz = 1 s⁻¹).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\lambda = n/T_{fonct}$ | $n$ sans unité, $T$ en h (ou s) | h⁻¹ (ou s⁻¹) ✓ |
| $MTBF = T_{fonct}/n$ | $T$ en h, converti en s si besoin | h (× 3 600 = s) ✓ |
| $MTTR = \sum t_i/n$ | $t_i$ en h | h ✓ |
| $A = MTBF/(MTBF+MTTR)$ | h / h | sans unité ✓ |
| $C_m = C_{prév} + n C_{corr}$ | €, nombre, € | €/an ✓ |
| $v_{eff}$ | mm/s → 10⁻³ m/s | m/s en SI ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (h → s, mm/s → m/s, tr/min → Hz), puis calculer en unités SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re : jumeau numérique,<br/>capteurs"] --> B["Tle ch. 5-7 : sécurité,<br/>énergie, ACV"]
    B --> C["Tle ch. 8 : maintenance<br/>MTBF, MTTR, GMAO"]
    C --> D["Industrie 4.0 : IoT,<br/>supervision (ch. 9)"]
    C --> E["Écoconception,<br/>durée de vie (ch. 10)"]
```

Le [jumeau numérique](../technologie-premiere/02-modelisation-simulation-jumeau.md) de 1re modélisait la cellule ; ce chapitre lui donne de vraies mesures pour **prévoir** les pannes. Une machine qui dure plus longtemps réduit aussi le [bilan carbone](07-energie-environnement-systeme.md).

# Exemple travaillé

**Le convoyeur de la cellule est-il bien maintenu, et faut-il passer en prédictif ?** Sur 12 mois : $T_{fonct} = 1\,760\,\text{h}$, 6 pannes (durées 2,0 ; 1,0 ; 1,5 ; 0,5 ; 2,5 ; 1,5 h).

Coûts : préventif 300 €/an, correctif 150 €/panne. Option prédictive : capteur de vibrations 500 € + analyse mensuelle 100 €/an, qui ramènerait les pannes à 2/an. Calculer $\lambda$, MTBF, MTTR, $A$, et comparer les deux coûts de maintenance.

**Étape 1, les indicateurs.**

$$\lambda = \frac{6}{1\,760} = 3{,}41 \times 10^{-3}\,\text{h}^{-1} \; ; \; MTBF = \frac{1\,760}{6} = 293{,}3\,\text{h} \; ; \; MTTR = \frac{9{,}0}{6} = 1{,}5\,\text{h}$$

$$A = \frac{293{,}3}{293{,}3 + 1{,}5} = 0{,}9949 = 99{,}49\,\%$$

**Étape 2, les coûts.** Actuel : $C_m = 300 + 6 \times 150 = 1\,200\,\text{€/an}$. Prédictif, la première année : $C_m' = 300 + 500 + 100 + 2 \times 150 = 1\,200\,\text{€}$. Les années suivantes, les capteurs sont déjà payés : $300 + 100 + 2 \times 150 = 700\,\text{€/an}$.

**Étape 3, la décision.** La première année, le coût est le même avec 4 pannes de moins. Ensuite, on économise 500 € par an. On retient la maintenance **prédictive**, avec une alerte à 1,8 mm/s.

**Étape 4, vérifier.** Ordre de grandeur : 293 h à raison de 8 h par jour font 37 jours. Sur 220 jours, cela donne bien 6 pannes ✓. La disponibilité ne dépasse jamais 100 % ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T = 1760
n = 6
t_reps = [2.0, 1.0, 1.5, 0.5, 2.5, 1.5]
lam = n / T
mtbf = T / n
mttr = sum(t_reps) / n
A = mtbf / (mtbf + mttr)
C_actuel = 300 + n * 150
C_pred = 300 + 500 + 100 + 2 * 150
print("MTBF =", fr(mtbf, 1), "h ; MTTR =", fr(mttr, 1), "h ; A =",
      fr(A * 100, 2), "%")
print("aujourd'hui :", C_actuel, "€/an")
print("prédictif :", C_pred, "€ puis", C_pred - 500, "€/an")
```

![Les capteurs du convoyeur envoient leurs mesures à l'automate, puis au jumeau numérique et à la GMAO, qui crée l'ordre de travail ; sous le schéma, une échelle place 2,6 mm/s dans la zone C](img/08-gmao-jumeau.svg)

**Sur le schéma.**

- **Lecture.** Les mesures vont de gauche à droite : capteurs, automate, jumeau numérique, GMAO. L'échelle du bas range la mesure dans une des quatre zones.
- **Interprétation.** La mesure de l'exercice 7 est dans la zone C : on prévoit le changement du roulement avant la panne.

# Pièges classiques

> **Piège classique** : confondre MTBF et durée de vie. Le MTBF (293 h) est la durée moyenne **entre deux pannes**, pas la durée de vie du convoyeur, bien plus longue. **Détection** : MTBF se calcule sur une période observée, avec le nombre de pannes.

> **Piège n°2** : calculer la disponibilité avec les heures d'arrêt mais sans les heures de fonctionnement. $A = \dfrac{MTBF}{MTBF + MTTR}$ exige MTBF et MTTR **en même unité** (h ici, ou s après conversion) : mélanger h et min fausse tout. **Détection** : convertir avant (1 h = 3 600 s).

> **Piège n°3** : croire que la préventive systématique est toujours mieux que la corrective. Remplacer un roulement encore bon coûte une pièce et un arrêt. Pour une ampoule, attendre la panne suffit. **Détection** : comparer les coûts $C_m$ des trois stratégies sur des données réelles.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — MTBF simple

**Difficulté : 1/5**

Un équipement a fonctionné 2 000 h avec 4 pannes. Calculer le MTBF.

**Solution**

$$MTBF = \frac{2\,000}{4} = 500\,\text{h}$$

```python run
print("MTBF = 2000 / 4 =", 2000 / 4, "h")
```

::: demonstration
**Données.** $T_{fonct} = 2\,000\,\text{h}$, $n = 4$.

**On cherche.** $MTBF$.

**Raisonnement.** Démonstration directe : $MTBF = T_{fonct}/n$.

**Conclusion.** $MTBF = 500\,\text{h}$. Analyse d'unités : h ✓.
:::

## Exercice 2 — MTTR simple

**Difficulté : 2/5**

3 pannes ont duré 1 h, 2 h et 3 h. Calculer le MTTR.

**Solution**

$$MTTR = \frac{1 + 2 + 3}{3} = \frac{6}{3} = 2\,\text{h}$$

```python run
print("MTTR = (1+2+3)/3 =", (1 + 2 + 3) / 3, "h")
```

::: demonstration
**Données.** $t_i = 1, 2, 3\,\text{h}$ ; $n = 3$.

**On cherche.** $MTTR$.

**Raisonnement.** Démonstration directe : $MTTR = \sum t_i / n$.

**Conclusion.** $MTTR = 2\,\text{h}$. Analyse d'unités : h ✓.
:::

## Exercice 3 — Disponibilité

**Difficulté : 3/5**

$MTBF = 400\,\text{h}$, $MTTR = 4\,\text{h}$. Calculer la disponibilité en %.

**Solution**

$$A = \frac{400}{400 + 4} = \frac{400}{404} = 0{,}9901 = 99{,}01\,\%$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
A = 400 / (400 + 4)
print("A = 400 / 404 =", fr(A * 100, 2), "%")
```

::: demonstration
**Données.** $MTBF = 400\,\text{h}$, $MTTR = 4\,\text{h}$.

**On cherche.** $A$.

**Raisonnement.** Démonstration directe : $A = MTBF/(MTBF+MTTR)$ (mêmes unités h).

**Conclusion.** $A = 99{,}01\,\%$. Analyse d'unités : h/h = 1 ✓.
:::

## Exercice 4 — Taux de défaillance

**Difficulté : 3/5**

10 pannes en 5 000 h de fonctionnement. Calculer $\lambda$ en h⁻¹ et MTBF.

**Solution**

$$\lambda = \frac{10}{5\,000} = 2 \times 10^{-3}\,\text{h}^{-1} \; ; \; MTBF = \frac{1}{\lambda} = 500\,\text{h}$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
lam = 10 / 5000
print("lambda =", fr(lam * 1000, 1), "x10^-3 h^-1 ; MTBF = 1/lambda =",
      1 / lam, "h")
```

::: demonstration
**Données.** $n = 10$, $T = 5\,000\,\text{h}$.

**On cherche.** $\lambda$ et $MTBF$.

**Raisonnement.** Démonstration directe : $\lambda = n/T$ ; $MTBF = 1/\lambda$.

**Conclusion.** $\lambda = 2 \times 10^{-3}\,\text{h}^{-1}$ ; $MTBF = 500\,\text{h}$. Analyse d'unités : h⁻¹ ✓.
:::

## Exercice 5 — Coût de maintenance

**Difficulté : 4/5**

Préventif : 400 €/an. Correctif : 200 €/panne, 5 pannes/an. Calculer $C_m$ et la part du correctif.

**Solution**

$$C_m = 400 + 5 \times 200 = 1\,400\,\text{€/an} \; ; \; \text{part correctif} = \frac{1\,000}{1\,400} \times 100 = 71{,}4\,\%$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Cm = 400 + 5 * 200
print("C maint =", Cm, "€/an ; part correctif =", fr(5 * 200 / Cm * 100, 1),
      "%")
```

::: demonstration
**Données.** $C_{prév} = 400\,\text{€/an}$, $C_{corr} = 200\,\text{€}$, $n = 5$.

**On cherche.** $C_m$ et la part du correctif.

**Raisonnement.** Démonstration directe : $C_m = C_{prév} + n C_{corr}$.

**Conclusion.** $C_m = 1\,400\,\text{€/an}$ ; 71,4 % en correctif. Analyse d'unités : €/an ✓.
:::

## Exercice 6 — Conversion vibratoire SI

**Difficulté : 4/5**

Un moteur tourne à 1 450 tr/min. Calculer sa fréquence en Hz. Le seuil de la zone C est 1,8 mm/s : le convertir en m/s.

**Solution**

$$f = \frac{1\,450}{60} = 24{,}17\,\text{Hz} \; ; \; v_{alerte} = 1{,}8\,\text{mm/s} = 1{,}8 \times 10^{-3}\,\text{m/s}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("f = 1450/60 =", fr(1450 / 60, 2), "Hz ; v alerte = 1,8 mm/s =", 1.8e-3,
      "m/s")
```

::: demonstration
**Données.** $N = 1\,450\,\text{tr/min}$ ; $v = 1{,}8\,\text{mm/s}$.

**On cherche.** $f$ en Hz et $v$ en m/s.

**Raisonnement.** Démonstration directe : $f = N/60$ (1 Hz = 1 s⁻¹) ; $1\text{ mm} = 10^{-3}\,\text{m}$.

**Conclusion.** $f = 24{,}17\,\text{Hz}$ ; $v = 1{,}8 \times 10^{-3}\,\text{m/s}$. Analyse d'unités : Hz = s⁻¹ ✓ ; m/s ✓.
:::

## Exercice 7 — Dossier maintenance du convoyeur (exercice pivot : prédictif, GMAO, jumeau)

**Difficulté : 5/5**

On veut décider la stratégie de maintenance du convoyeur de la cellule (48 W, 0,30 m/s, moteur 1 450 tr/min). Données GMAO sur 12 mois : $T_{fonct} = 1\,760\,\text{h}$, 6 pannes (2,0 ; 1,0 ; 1,5 ; 0,5 ; 2,5 ; 1,5 h).

Coûts : préventif 300 €/an, correctif 150 €/panne. Option prédictive : 500 € de capteurs + 100 €/an d'analyse, pannes ramenées à 2. Vibration mesurée : $v_{eff} = 2{,}6\,\text{mm/s}$ ; c'est une petite machine.

![Trois barres de coût annuel : 1 200 € aujourd'hui avec 6 pannes, 1 200 € la première année avec les capteurs, puis 700 € les années suivantes](img/08-pivot-maintenance.svg)

1. Calculer $\lambda$, $MTBF$, $MTTR$, $A$ (en %). Que penser de ces valeurs ?
2. Comparer les coûts de maintenance actuel et prédictif. Quelle stratégie retenir ?
3. Dans quelle zone se trouve la vibration mesurée ? Que faire ? La convertir en m/s.

**Rappel.** Les indicateurs de maintenance valent $MTBF = T_{fonct}/n$, $MTTR = \sum t_i/n$, $A = MTBF/(MTBF+MTTR)$ ([maintenance prédictive, GMAO et jumeau numérique](08-maintenance-predictive.md), section « Les formules »). Pour une petite machine, la zone C commence à 1,8 mm/s et la zone D à 4,5 mm/s.

**Solution**

1. **Indicateurs.**

   $$\lambda = \frac{6}{1\,760} = 3{,}41 \times 10^{-3}\,\text{h}^{-1} \; ; \; MTBF = 293{,}3\,\text{h} \; ; \; MTTR = 1{,}5\,\text{h} \; ; \; A = 99{,}49\,\%$$

   La disponibilité est bonne, car les réparations sont courtes. Mais une panne tous les 37 jours reste fréquente.

2. **Coûts.** Actuel : $300 + 6 \times 150 = 1\,200\,\text{€/an}$. Prédictif : $300 + 500 + 100 + 2 \times 150 = 1\,200\,\text{€}$ la première année, puis $700\,\text{€/an}$. On retient la **prédictive** : 4 pannes de moins, et 500 € d'économie par an ensuite.

3. **Action vibratoire.** $v_{eff} = 2{,}6\,\text{mm/s} = 2{,}6 \times 10^{-3}\,\text{m/s}$, entre 1,8 et 4,5 mm/s : c'est la zone C. On cherche la cause, sans doute le roulement. On crée un **ordre de travail** pour le changer au prochain arrêt prévu, et on mesure chaque semaine en attendant.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

T, n = 1760, 6
t_reps = [2.0, 1.0, 1.5, 0.5, 2.5, 1.5]
lam = n / T
mtbf = T / n
mttr = sum(t_reps) / n
A = mtbf / (mtbf + mttr)
C_act = 300 + n * 150
C_pred = 300 + 500 + 100 + 2 * 150
print("lambda =", fr(lam * 1000, 2), "x10^-3 h^-1 ; MTBF =", fr(mtbf, 1), "h")
print("MTTR =", fr(mttr, 1), "h ; A =", fr(A * 100, 2), "%")
print("aujourd'hui :", C_act, "€/an")
print("prédictif :", C_pred, "€ puis", C_pred - 500, "€/an")
print("zone C :", 1.8 < 2.6 < 4.5)
```

::: demonstration
**Données.** $T_{fonct} = 1\,760\,\text{h}$, $n = 6$, $\sum t_i = 9{,}0\,\text{h}$ ; coûts 300/150 € ; option prédictive 500 + 100 €, 2 pannes ; $v_{eff} = 2{,}6\,\text{mm/s}$.

**On cherche.** $\lambda$, $MTBF$, $MTTR$, $A$, les coûts, l'action vibratoire.

**Raisonnement.** Démonstration directe : indicateurs de maintenance, comparaison des coûts, puis lecture des zones de vibration.
**Étape 1, indicateurs.** $\lambda = 3{,}41 \times 10^{-3}\,\text{h}^{-1}$ ; $MTBF = 293{,}3\,\text{h}$ ; $MTTR = 1{,}5\,\text{h}$ ; $A = 99{,}49\,\%$.
**Étape 2, coûts.** 1 200 €/an aujourd'hui ; 1 200 € puis 700 €/an en prédictif.
**Étape 3, vibrations.** $2{,}6\,\text{mm/s} = 2{,}6 \times 10^{-3}\,\text{m/s}$ en zone C : changer le roulement au prochain arrêt prévu.

**Conclusion.** On passe en prédictif et on planifie le changement du roulement. Analyse d'unités : h⁻¹, h, %, €/an, m/s ✓.

**Source.** [Lawrence Leemis, *Reliability*, College of William and Mary (en anglais)](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois zones de la courbe en baignoire ?
2. Quelle stratégie s'appuie sur des mesures ?
3. Que vaut le MTBF pour 2 000 h et 4 pannes ?
4. Comment calcule-t-on la disponibilité ?
5. À partir de quelle vibration surveille-t-on une petite machine ?

**Solution**

1. La jeunesse, la vie utile et l'usure. À revoir : [La courbe en baignoire classe les pannes dans le temps](#la-courbe-en-baignoire-classe-les-pannes-dans-le-temps).
2. La maintenance conditionnelle ou prédictive. À revoir : [Trois stratégies de maintenance](#trois-strategies-de-maintenance).
3. $2\,000/4 = 500\,\text{h}$. À revoir : [MTBF, MTTR et disponibilité](#mtbf-mttr-et-disponibilite).
4. $A = MTBF/(MTBF + MTTR)$, avec la même unité. À revoir : [MTBF, MTTR et disponibilité](#mtbf-mttr-et-disponibilite).
5. À partir de 1,8 mm/s, l'entrée de la zone C. À revoir : [La norme ISO 10816 classe les vibrations](#la-norme-iso-10816-classe-les-vibrations).

## L'essentiel

- La **courbe en baignoire** classe les pannes : jeunesse, vie utile ($\lambda$ constant), usure.
- Les **indicateurs** :
  - $\boldsymbol{MTBF = \dfrac{T_{fonct}}{n}}$ ; $\boldsymbol{MTTR = \dfrac{\sum t_i}{n}}$ ; $\boldsymbol{A = \dfrac{MTBF}{MTBF + MTTR}}$
- Trois stratégies : **corrective** (après), **préventive systématique** (à échéance), **prédictive** (selon une mesure). On compare leur coût total : $C_m = C_{prév} + n \, C_{corr}$.
- **GMAO** : machines, ordres de travail, stock, historique. **Jumeau numérique** : modèle comparé aux mesures.
- Vibrations d'une petite machine : à surveiller dès 1,8 mm/s, dangereuses dès 4,5 mm/s.
- Image mentale : la baignoire dont la zone d'usure est surveillée par un capteur de vibrations.
- En GMP : prévoir une panne coûte souvent moins cher que la subir.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer MTBF | $MTBF = T_{fonct}/n$ | Ex. 1, 4, 7 |
| Calculer MTTR | $MTTR = \sum t_i/n$ | Ex. 2, 7 |
| Disponibilité | $A = MTBF/(MTBF+MTTR)$ | Ex. 3, 7 |
| Coût de maintenance | $C_m = C_{prév} + n C_{corr}$ | Ex. 5, 7 |
| Surveiller l'usure | $v_{eff}$ (mm/s) et zones A à D | Ex. 6, 7 |
| Piloter la maintenance | GMAO + jumeau numérique | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [Lawrence Leemis, *Reliability*, College of William and Mary (en anglais)](https://www.cs.wm.edu/~andreas/umsa/lectures/m-rel.pdf) : le taux de défaillance et la courbe en baignoire.
- [Omar Djebili, *Contribution à la maintenance prédictive par analyse vibratoire*, thèse de l'université de Reims, 2013](https://theses.fr/2013REIMS030.pdf) : la surveillance des roulements par les vibrations.
- [ISO, *ISO 10816-1:1995*, évaluation des vibrations des machines, extrait public en français](https://cdn.standards.iteh.ai/samples/18866/05036d6a024248f49cb1aad6203a7148/ISO-10816-1-1995.pdf) : les zones A à D.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : l'instrumentation en STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Modélisation et jumeau numérique (1re)](../technologie-premiere/02-modelisation-simulation-jumeau.md) · [Capteurs et métrologie (1re)](../technologie-premiere/05-capteurs-metrologie.md)
- [Cours — MTBF, MTTR, GMAO, maintenance prédictive, vibrations (recherche YouTube)](https://www.youtube.com/results?search_query=MTBF+MTTR+disponibilit%C3%A9+GMAO+maintenance+pr%C3%A9dictive+vibrations+cours)
