---
id: Timmy-TEC-1RE-SSYS-001
titre: Sécurité des systèmes (ISO 13849) et développement durable
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, sécurité, ISO 12100, ISO 13849, PL, catégorie, arrêt d'urgence, distance de sécurité ISO 13855, ACV, ISO 14040, bilan carbone, écoconception, économie circulaire, réparabilité]
ordre: 10
resume: La sécurité d'un système automatisé se traite par l'analyse de risque (ISO 12100) puis la norme ISO 13849-1 (catégories B à 4, niveaux de performance PL a à e, MTTFd, DC, CCF) ; on calcule la distance de sécurité S = K×T + C (ISO 13855) et l'énergie cinétique à dissiper Ec = ½ m v². Côté environnement, l'ACV (ISO 14040/14044) somme les impacts du cycle de vie en kg CO₂ éq, et l'écoconception vise démontabilité, réparabilité et recyclage. Fil rouge : barrière immatérielle à 600 mm du convoyeur (T = 0,375 s, K = 1 600 mm/s) ; bilan carbone partiel de la cellule : 594,4 kg CO₂ éq sur 10 ans.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [développement durable, ACV et sécurité (2de)](../technologie-seconde/10-developpement-durable-acv-securite.md) · [asservissements et PID (1re)](04-automatique-regulation-pid.md) · [conduite de projet (1re)](09-projet-technologique.md) · **Sert à** : synthèse de la spécialité STI2D (terminale)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · éco-conception, analyse du cycle de vie et prise en compte de la sécurité dans la conception d'un produit

> **Au-delà du programme** · Les niveaux de performance et la distance de sécurité sont calculés en BUT et en école d'ingénieurs. On les découvre ici sur un cas simple.

**À la fin de ce cours, vous saurez :**

- suivre les trois étapes de la réduction d'un risque ;
- calculer un temps d'arrêt et une distance de sécurité (exercices 1 et 2) ;
- calculer une énergie cinétique et une distance d'arrêt (exercice 3) ;
- dresser un bilan carbone partiel (exercice 4) ;
- comparer un niveau de performance atteint au niveau requis (exercice 5) ;
- calculer un taux de valorisation (exercice 6) ;
- vérifier la sécurité d'un robot (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'analyse de risque précède toute conception sûre

L'**ISO 12100** demande d'abord d'identifier les **dangers** : mécaniques, électriques, thermiques. On estime ensuite le **risque**, selon la gravité du dommage et sa probabilité. On le réduit enfin en trois étapes, dans cet ordre :

1. une **conception sûre**, qui supprime le danger ;
2. des **protecteurs** et des dispositifs de sécurité ;
3. l'**information** de l'utilisateur, en dernier recours.

Pour la cellule : on limite d'abord la vitesse et la force du robot (étape 1), un protecteur et une barrière immatérielle gardent l'accès (étape 2), un pictogramme « danger » informe (étape 3).

::: facile
On cherche les dangers avant de construire.
On rend la machine sûre dès la conception.
On ajoute des protecteurs.
On informe l'utilisateur en dernier.
:::

## ISO 13849-1 : catégories et niveaux de performance

L'**ISO 13849-1** note la fiabilité d'une **fonction de sécurité**, comme l'arrêt demandé par une barrière. La note est le **niveau de performance PL** (performance level), de **a** à **e**. Le niveau requis s'appelle PLr. La note dépend de quatre points :

- la **catégorie** du circuit : B, 1, 2, 3 ou 4 ;
- le **MTTFd** (temps moyen avant une défaillance dangereuse) : faible, moyen ou élevé ;
- la **DC** (couverture du diagnostic), la part des pannes dangereuses que le circuit détecte ;
- les précautions contre les **CCF** (défaillances de cause commune), qui touchent les deux circuits à la fois.

L'**arrêt d'urgence** (ISO 13850) admet deux **catégories d'arrêt** : 0 (coupure immédiate) et 1 (freinage contrôlé, puis coupure). La catégorie 2 garde l'énergie après l'arrêt : elle est interdite pour un arrêt d'urgence.

::: facile
Une fonction de sécurité doit marcher à tout moment.
Sa fiabilité se note de a à e.
La note e est la meilleure.
Deux circuits valent mieux qu'un seul.
Si l'un tombe en panne, l'autre arrête la machine.
:::

## La distance de sécurité sépare l'opérateur du danger

La norme **ISO 13855** fixe la distance de sécurité $S$ entre un protecteur immatériel (barrière, scrutateur laser) et la zone dangereuse :

$$S = K \times T + C$$

- $K$ est la vitesse d'approche : 2 000 mm/s pour la main. Si le calcul dépasse 500 mm, on le refait avec 1 600 mm/s, la vitesse de marche, sans descendre sous 500 mm.
- $T$ est le **temps d'arrêt total** : capteur, automate et freinage.
- $C$ est la distance déjà franchie avant la détection. Pour une barrière qui voit un doigt de 14 mm, $C = 0$.

Ce calcul est un minimum : l'édition 2024 de la norme ajoute des marges. Pour une vraie machine, on demande le calcul au fabricant de la barrière.

Le convoyeur de la cellule s'arrête en $T = 0{,}375\,\text{s}$ (mesuré au chapitre 4 de 2de).

![Une personne marche à 1 600 mm/s vers le convoyeur ; la barrière immatérielle est à 600 mm de la zone dangereuse ; l'arrêt prend 50 ms, 10 ms et 315 ms](img/10-securite-acv.svg)

::: facile
La main avance pendant que la machine freine.
La machine doit s'arrêter avant l'arrivée de la main.
Plus l'arrêt est long, plus la barrière est loin.
:::

## L'ACV mesure le coût environnemental du cycle de vie

L'**ACV (analyse du cycle de vie, ISO 14040/14044)** suit le produit de la matière première à la fin de vie. L'étude a 4 phases : objectifs, **inventaire** des flux, évaluation des impacts, interprétation.

Les impacts se chiffrent : **changement climatique** en kg CO₂ éq, **énergie primaire** en MJ, **épuisement des ressources**. L'**écoconception** agit en amont : réduction de matière, **démontabilité**, **réparabilité**, recyclage en fin de vie (crédit négatif). L'**économie circulaire** vise réemploi, réparation, recyclage.

::: facile
La barrière immatérielle arrête la machine avant l'accident.
La distance S tient compte du temps d'arrêt total.
L'ACV (analyse du cycle de vie) additionne fabrication, usage et fin de vie.
Recycler donne un crédit négatif.
Réparer vaut mieux que jeter.
:::

> **À retenir** : sécurité = analyse de risque (ISO 12100) + fonctions de sécurité normées (ISO 13849-1, PL) + distances de sécurité calculées (S = K×T + C). Environnement = ACV complète (kg CO₂ éq) et écoconception (réparer, recycler).

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Distance de sécurité | $S$ | $S = K \, T + C$ | mm |
| Énergie cinétique | $E_c$ | $E_c = \dfrac{1}{2} m v^2$ | J |
| Distance d'arrêt | $d$ | $d = \dfrac{v^2}{2 a} = \dfrac{v \, T_f}{2}$ (freinage régulier, de durée $T_f$) | m |
| Temps d'arrêt total | $T$ | $T = \tau_{capteur} + \tau_{traitement} + \tau_{freinage}$ | s |
| Impact ACV | $M$ | $M = \sum_{postes} \text{flux}_i \times FE_i$ | kg CO₂ éq |
| Conversion FE | — | $1\,\text{kWh} = 3{,}6\,\text{MJ}$ ; $FE_{MJ} = FE_{kWh}/3{,}6$ | — |
| Taux de valorisation | $t_r$ | $t_r = \dfrac{m_{recyclée} + m_{réemployée}}{m_{totale}} \times 100$ | % |

## Distance de sécurité (ISO 13855)

$$S = K \, T + C$$

**Ce que cela représente.**

- **Données.** Convoyeur à $v = 0{,}30\,\text{m/s}$ ; temps d'arrêt total mesuré $T = 0{,}375\,\text{s}$ (capteur 50 ms + automate 10 ms + freinage 315 ms) ; barrière de résolution 14 mm : $C = 0$.
- **Résultat.** Avec 2 000 mm/s, $S = 750\,\text{mm}$, plus de 500 mm. On refait le calcul : $S = 1600 \times 0{,}375 + 0 = 600\,\text{mm}$.
- **Interprétation.** Quand la main atteint la zone dangereuse, le convoyeur vient de s'arrêter.

## Énergie cinétique et distance d'arrêt

$$E_c = \frac{1}{2} m v^2 \qquad d = \frac{v^2}{2 a} = \frac{v \, T_f}{2}$$

**Ce que cela représente.**

- **Données.** Carton $m = 12\,\text{kg}$ à $v = 0{,}30\,\text{m/s}$ ; le freinage dure $T_f = 0{,}315\,\text{s}$, donc $a = v/T_f = 0{,}952\,\text{m/s}^2$.
- **Résultat.** $E_c = \frac{1}{2} \times 12 \times 0{,}09 = 0{,}54\,\text{J}$ ; $d = 0{,}30 \times 0{,}315 / 2 = 0{,}047\,\text{m}$, soit 47 mm. Avant de freiner, le carton a déjà parcouru $0{,}30 \times 0{,}060 = 0{,}018\,\text{m}$. En tout : 65 mm.
- **Interprétation.** L'énergie cinétique à dissiper au freinage est faible ici (0,54 J) : le danger vient surtout des parties en mouvement du robot (bras), pas du carton.

::: demonstration Distance de sécurité
**Données.** $K$ (mm/s), $T$ (s), $C$ (mm).

**On cherche.** $S$ (mm).

**Raisonnement.** Démonstration directe : pendant le temps d'arrêt total T, le corps avance de $K \times T$ ; on ajoute la distance $C$ déjà franchie avant la détection.
**Étape 1, le parcours pendant T.** $K T = 1600 \times 0{,}375 = 600\,\text{mm}$.
**Étape 2, ajout de C.** $S = K T + C = 600 + 0 = 600\,\text{mm}$.

**Conclusion.** $S = K T + C$ (mm) ; ici 600 mm. Analyse d'unités : (mm/s) × s + mm = mm ✓.

**Source.** [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122)
:::

## Bilan ACV et écoconception

$$M = \sum_{postes} \text{flux}_i \times FE_i$$

**Ce que cela représente.**

- **Données.** Cellule sur 10 ans (chapitre 10 de 2de) : fabrication 31,4 kg acier × 2,0 kg CO₂ éq/kg = 62,8. Usage 9644,8 kWh × 0,06 = 578,688 ; fin de vie recyclage 31,4 × (−1,5) = −47,1.
- **Résultat.** $M = 62{,}8 + 578{,}688 - 47{,}1 = 594{,}388 \approx 594{,}4\,\text{kg CO}_2\text{ éq}$ sur 10 ans, soit **59,4 kg CO₂ éq/an**.
- **Interprétation.** La phase d'usage domine (97 % du total) : c'est le rendement des moteurs (chapitre 3) qui fera baisser le bilan. Le recyclage donne un **crédit** (−47,1). Ce bilan est partiel : il oublie le transport, l'électronique et l'entretien.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $S$ | distance de sécurité | 600 mm |
| $K$ | vitesse d'approche | 1600 ou 2000 mm/s |
| $T$ | temps d'arrêt total | 0,375 s |
| $E_c$ | énergie cinétique | 0,54 J (carton) |
| $PL$ / $PLr$ | niveau de performance / requis | d atteint, d requis ✓ |
| $MTTFd$, $DC$, $CCF$ | indicateurs ISO 13849-1 | élevé, 90 %, précautions prises |
| $M$ | impact ACV | 594,4 kg CO₂ éq / 10 ans |

## Le regard du Système international

Les formules de la sécurité s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela.

On y ajoute des unités dérivées : $1\text{J} = 1\text{N·m}$, $1\text{W} = 1\text{J/s}$, $1\text{Pa} = 1\text{N/m}^2$ et le kilowattheure, hors SI ($1\text{ kWh} = 3{,}6\text{ MJ} = 3{,}6 \times 10^6\text{ J}$). Le mm/s et le mm de la norme ISO 13855 se convertissent en m/s et en m avant le calcul.

**La distance de sécurité ISO 13855, K converti en m/s avant le calcul.** Approche : $K = 1600\text{ mm/s} = 1{,}6\,\text{m/s}$ ; temps d'arrêt total du convoyeur $T = 0{,}375\text{ s}$ (50 ms capteur + 10 ms automate M221 + 315 ms freinage) :

$$S = K\,T + C = 1{,}6\,\frac{\text{m}}{\text{s}} \times 0{,}375\,\text{s} + 0 = 0{,}600\,\text{m} = 600\,\text{mm} \;✓$$

Les millimètres par seconde multipliés par des secondes donnent bien des millimètres ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $S = K\,T + C$ | $K$ en m/s (convertir les mm/s), $T$ en s, $C$ en m | $\frac{\text{m}}{\text{s}} \times \text{s} + \text{m} = \text{m}$ (mm usuel) ✓ |
| $E_c = \dfrac{1}{2} m v^2$ | $m$ en kg, $v$ en m/s | $\text{kg} \times \frac{\text{m}^2}{\text{s}^2} = \text{J}$ ✓ |
| $d = \dfrac{v^2}{2a} = \dfrac{v\,T_f}{2}$ | m/s, m/s², s | m ✓ |
| $T = \tau_{capteur} + \tau_{traitement} + \tau_{freinage}$ | s (convertir les ms) | s ✓ |
| $M = \sum_{postes} \text{flux}_i \times FE_i$ | kWh × kg CO₂ éq/kWh (ou MJ) | kg CO₂ éq (unité usuelle, pas SI) ✓ |
| $1\text{ kWh} = 3{,}6\text{ MJ} = 3{,}6 \times 10^6\text{ J}$ | — | conversion ✓ |
| $t_r = \dfrac{m_{recyclée} + m_{réemployée}}{m_{totale}} \times 100$ | kg/kg | % ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (mm, ms, kWh, bar…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : ACV, sécurité de base<br/>(ch. 10) ; régulation (1re ch. 4)"] --> B["1re : ISO 13849 (PL),<br/>S = K T + C, ACV complète"]
    B --> C["Terminale STI2D :<br/>systèmes sûrs et sobres"]
```

Le chapitre 10 de 2de donnait les bases (catégories d'arrêt, énergie cinétique, ACV simplifiée). Ce chapitre ajoute les calculs : distance $S$, niveau de performance, bilan carbone. Il s'appuie sur la [régulation](04-automatique-regulation-pid.md) (le temps d'arrêt T vient de la chaîne de commande) et le [projet](09-projet-technologique.md) (l'AMDEC alimente l'analyse de risque).

# Exemple travaillé

**Vérifier la sécurité du convoyeur de la cellule et son bilan carbone.** Barrière immatérielle devant le convoyeur ($v = 0{,}30\,\text{m/s}$). Temps d'arrêt total mesuré : $\tau_{capteur} = 50\,\text{ms}$, $\tau_{API} = 10\,\text{ms}$, $\tau_{freinage} = 315\,\text{ms}$. La barrière a une résolution de 14 mm, donc $C = 0$.

Sa fonction de sécurité a deux circuits (catégorie 3), un MTTFd élevé et une DC de 90 %. L'analyse de risque demande PLr = d. Calculer $T$, $S$, $a$, $d$, $E_c$ du carton et le PL atteint ; puis l'ACV sur 10 ans.

**Étape 1, le temps d'arrêt total.**

$$T = 0{,}050 + 0{,}010 + 0{,}315 = 0{,}375\,\text{s}$$

**Étape 2, la distance de sécurité.** Avec $K = 2000\,\text{mm/s}$, on trouve 750 mm. C'est plus de 500 mm : on refait le calcul avec 1 600 mm/s.

$$S = K \, T + C = 1600 \times 0{,}375 + 0 = 600\,\text{mm}$$

**Étape 3, décélération et distance d'arrêt.** Le freinage dure 0,315 s : $a = 0{,}30/0{,}315 = 0{,}952\,\text{m/s}^2$. Pendant les 0,060 s qui précèdent, le carton avance de 18 mm. Pendant le freinage :

$$d = \frac{v^2}{2 a} = \frac{0{,}09}{1{,}905} = 0{,}04725\,\text{m} \qquad 18 + 47{,}25 = 65{,}25\,\text{mm} \text{ en tout}$$

**Étape 4, énergie cinétique du carton.**

$$E_c = \frac{1}{2} \times 12 \times 0{,}30^2 = 0{,}54\,\text{J}$$

**Étape 5, PL atteint vs PLr.** Catégorie 3, MTTFd élevé et DC de 90 % donnent **PL d** au moins. Le niveau requis est d : la fonction est **conforme** ✓.

**Étape 6, l'ACV sur 10 ans.** (chapitre 10 de 2de)

$$M = 62{,}8 + 578{,}688 - 47{,}1 = 594{,}4\,\text{kg CO}_2\text{ éq} \quad \ \text{ donc }\  \quad 59{,}4\,\text{kg CO}_2\text{ éq/an}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = 0.050 + 0.010 + 0.315
S = 1600 * T + 0
v, m = 0.30, 12
T_f = 0.315
a = v / T_f
d = v * (T - T_f) + v * v / (2 * a)
Ec = 0.5 * m * v * v
print("T =", fr(T, 3), "s ; S = 1600 x T =", fr(S, 0), "mm")
print("a =", fr(a, 3), "m/s² ; distance totale =", fr(d * 1000, 2),
      "mm ; Ec =", fr(Ec, 2), "J")
M = 62.8 + 578.688 - 47.1
print("ACV 10 ans =", fr(M, 1), "kg CO₂ éq =", fr(M / 10, 1), "kg/an")
```

![Deux droites qui descendent : partie de 600 mm, la main atteint le danger à 0,375 s, quand la machine est arrêtée ; partie de 300 mm, elle arrive à 0,19 s, trop tôt](img/10-graphe-securite.svg)

**Sur le graphe.**

- **Axes.** Le temps depuis le passage de la barrière, et la distance qui reste jusqu'au danger.
- **Lecture.** Depuis 600 mm, la main arrive à 0,375 s, au moment de l'arrêt. Depuis 300 mm, elle arrive à 0,19 s : la machine tourne encore.
- **Interprétation.** La distance $S$ donne le temps à la machine de s'arrêter. Une barrière trop proche ne protège pas.

# Pièges classiques

> **Piège classique** : utiliser seulement le temps de freinage dans T. Le temps d'arrêt total $T = \tau_{capteur} + \tau_{API} + \tau_{freinage}$ inclut le capteur (50 ms) et l'automate (10 ms) : avec seulement 315 ms, on trouverait $S = 504\,\text{mm}$ au lieu de 600 mm. La barrière serait trop proche. **Détection** : T se mesure toujours de la détection à l'arrêt complet du mouvement dangereux.

> **Piège n°2** : confondre catégorie d'arrêt (0, 1 ou 2) et catégorie de l'ISO 13849-1 (B à 4). Ce sont deux classements différents : l'arrêt catégorie 1 (décélération contrôlée) peut être réalisé par une chaîne de sécurité de catégorie 3. **Détection** : la première décrit comment la machine s'arrête, la seconde comment le circuit est construit.

> **Piège n°3** : faire une ACV sans la fin de vie. Le recyclage donne un **crédit négatif** (−47,1 kg CO₂ éq ici) : l'omettre surestime le bilan de 8 %. **Détection** : vérifier que la liste des postes va de la matière première à la fin de vie.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Temps d'arrêt total

**Difficulté : 1/5**

Capteur 80 ms, API 10 ms, freinage 400 ms. Calculer $T$.

**Solution**

$$T = 0{,}080 + 0{,}010 + 0{,}400 = 0{,}490\,\text{s}$$

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("T = 0,080 + 0,010 + 0,400 =", fr(0.490, 3), "s")
```

::: demonstration
**Données.** $\tau_{capteur} = 80\,\text{ms}$, $\tau_{API} = 10\,\text{ms}$, $\tau_{freinage} = 400\,\text{ms}$.

**On cherche.** $T$.

**Raisonnement.** Démonstration directe : somme des trois temps.

**Conclusion.** $T = 0{,}490\,\text{s}$. Analyse d'unités : s ✓.
:::

## Exercice 2 — Distance de sécurité

**Difficulté : 2/5**

$K = 1600\,\text{mm/s}$, $T = 0{,}5\,\text{s}$, $C = 200\,\text{mm}$. Calculer $S$.

**Solution**

$$S = 1600 \times 0{,}5 + 200 = 800 + 200 = 1000\,\text{mm} = 1\,\text{m}$$

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("S = 1600 x 0,5 + 200 =", fr(1600 * 0.5 + 200, 0), "mm = 1 m")
```

::: demonstration
**Données.** $K = 1600\,\text{mm/s}$, $T = 0{,}5\,\text{s}$, $C = 200\,\text{mm}$.

**On cherche.** $S$.

**Raisonnement.** Démonstration directe : $S = K T + C$.

**Conclusion.** $S = 1000\,\text{mm}$. Analyse d'unités : mm ✓.

**Source.** [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122)
:::

## Exercice 3 — Énergie cinétique et distance d'arrêt

**Difficulté : 3/5**

Chariot $m = 50\,\text{kg}$ à $v = 1{,}0\,\text{m/s}$, $a = 2\,\text{m/s}^2$. Calculer $E_c$ et $d$.

**Solution**

$$E_c = \frac{1}{2} \times 50 \times 1^2 = 25\,\text{J} \qquad d = \frac{1^2}{2 \times 2} = 0{,}25\,\text{m} = 250\,\text{mm}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("Ec = 1/2 x 50 x 1^2 =", fr(25, 0), "J ; d = 1^2/(2 x 2) =",
      fr(0.25 * 1000, 0), "mm")
```

::: demonstration
**Données.** $m = 50\,\text{kg}$, $v = 1\,\text{m/s}$, $a = 2\,\text{m/s}^2$.

**On cherche.** $E_c$, $d$.

**Raisonnement.** Démonstration directe : $E_c = \frac{1}{2} m v^2$ ; $d = v^2/(2a)$.

**Conclusion.** $E_c = 25\,\text{J}$ ; $d = 250\,\text{mm}$. Analyse d'unités : J ✓, m ✓.
:::

## Exercice 4 — Bilan ACV partiel

**Difficulté : 3/5**

Fabrication : 10 kg d'acier × 2,0 kg CO₂ éq/kg. Usage : 500 kWh × 0,06. Fin de vie : recyclage 10 kg × (−1,5). Calculer $M$ total.

**Solution**

$$M = 10 \times 2{,}0 + 500 \times 0{,}06 + 10 \times (-1{,}5) = 20 + 30 - 15 = 35\,\text{kg CO}_2\text{ éq}$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
M = 10 * 2.0 + 500 * 0.06 - 10 * 1.5
print("M = 20 + 30 - 15 =", fr(M, 1), "kg CO₂ éq")
```

::: demonstration
**Données.** Flux et facteurs d'émission des trois postes.

**On cherche.** $M$.

**Raisonnement.** Démonstration directe : $M = \sum \text{flux} \times FE$.

**Conclusion.** $M = 35\,\text{kg CO}_2\text{ éq}$. Analyse d'unités : kg CO₂ éq ✓.
:::

## Exercice 5 — PLr et conformité

**Difficulté : 4/5**

Une fonction de sécurité a un PLr = d. La chaîne réalisée atteint PL c (catégorie 1, MTTFd élevé, sans diagnostic). Est-elle conforme ? Que faut-il pour atteindre d ?

**Solution**

$c < d$ : **non conforme**. La catégorie 1 ne dépasse jamais PL c. Il faut changer le circuit : deux canaux qui se surveillent (catégorie 3), un MTTFd élevé et une DC d'au moins 90 %.

```python run
ordre = ["a", "b", "c", "d", "e"]
print("PL c =", ordre.index("c"), "< PL d =", ordre.index("d"),
      ": non conforme, il faut un circuit de catégorie 3")
```

::: demonstration
**Données.** PLr = d, chaîne en catégorie 1, MTTFd élevé, sans diagnostic : PL c.

**On cherche.** La conformité et la correction.

**Raisonnement.** Démonstration directe : lecture du tableau ISO 13849-1 (le PL croît avec la catégorie, le MTTFd et la DC).

**Conclusion.** Non conforme (c < d) ; remède : catégorie 3, MTTFd élevé, DC de 90 %. Analyse d'unités : niveaux a-e ✓.

**Source.** [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf)
:::

## Exercice 6 — Taux de valorisation

**Difficulté : 4/5**

La cellule (masse 80 kg) est recyclée à 75 % en fin de vie ; 5 kg de pièces sont réemployées. Calculer la part de la masse qui est recyclée ou réemployée. Citer ce qui rend une machine facile à réparer.

**Solution**

$$t_r = \frac{80 \times 0{,}75 + 5}{80} \times 100 = \frac{60 + 5}{80} \times 100 = 81{,}25\,\%$$

Une machine se répare bien si elle se démonte facilement, si sa documentation est complète et si les pièces restent en vente. En France, un **indice de réparabilité** noté sur 10 existe pour certains appareils du grand public, pas pour les machines d'atelier. Depuis 2025, un indice de durabilité le remplace pour les téléviseurs et les lave-linge.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
tr = (80 * 0.75 + 5) / 80 * 100
print("taux de valorisation = (60 + 5)/80 x 100 =", fr(tr, 2), "%")
```

::: demonstration
**Données.** Masse 80 kg, recyclage 75 %, réemploi 5 kg.

**On cherche.** $t_r$.

**Raisonnement.** Démonstration directe : $t_r = (m_{recyclée} + m_{réemployée})/m_{totale} \times 100$.

**Conclusion.** $t_r = 81{,}25\,\%$. Analyse d'unités : kg/kg = % ✓.
:::

## Exercice 7 — Sécurité complète du robot de la cellule (exercice pivot : sécurité normative)

**Difficulté : 5/5**

Le bras du robot de la cellule se déplace à $v = 1{,}2\,\text{m/s}$ avec une charge de 12 kg. Un scrutateur laser balaie la zone à $H = 300\,\text{mm}$ du sol.

Le temps d'arrêt total du bras mesuré est $T = 0{,}9\,\text{s}$ (capteur 100 ms + API 10 ms + freinage 790 ms). La fonction de sécurité « détection de présence dans la zone » exige PLr = d (ISO 13849-1).

![Un scrutateur placé à 300 mm du sol voit les jambes ; la personne peut tendre le bras au-dessus du faisceau ; la distance de sécurité vaut 2 520 mm](img/10-pivot-securite.svg)

1. Calculer $T$ (vérifier 0,9 s), puis la distance de sécurité $S = K \, T + C$ avec $K = 1600\,\text{mm/s}$ et $C = 1200 - 0{,}4 H$ (au moins 850 mm) : une personne peut tendre le bras au-dessus du faisceau.
2. Calculer l'énergie cinétique du bras chargé ($m = 25 + 12 = 37\,\text{kg}$) et la distance parcourue par le bras avant l'arrêt.
3. La chaîne de sécurité est catégorie 3, MTTFd élevé, DC = 90 % : quel PL atteint-elle ? La fonction est-elle conforme (PLr = d) ?
4. Rappeler le bilan ACV de la cellule sur 10 ans. Quelles actions prolongent la durée de vie ?

**Rappel.** La distance de sécurité $S = K T + C$ et l'énergie cinétique $E_c = \frac{1}{2} m v^2$ sont dans ce chapitre. L'ACV de 2de au [chapitre 10 de 2de](../technologie-seconde/10-developpement-durable-acv-securite.md) ; la régulation qui fixe le temps d'arrêt au [chapitre 4](04-automatique-regulation-pid.md).

**Solution**

1. $T = 0{,}100 + 0{,}010 + 0{,}790 = 0{,}900\,\text{s}$ ✓ ;

   $$S = 1600 \times 0{,}9 + (1200 - 0{,}4 \times 300) = 1440 + 1080 = 2520\,\text{mm}$$

   Le terme $C$ vaut 1 080 mm, plus que le minimum de 850 mm ✓.

2. $E_c = \frac{1}{2} \times 37 \times 1{,}2^2 = 26{,}64\,\text{J}$ ; avant le freinage, le bras avance de $1{,}2 \times 0{,}110 = 0{,}132\,\text{m}$. Pendant le freinage, il avance de $1{,}2 \times 0{,}790/2 = 0{,}474\,\text{m}$. En tout : 606 mm. La zone dangereuse doit donc inclure ces 606 mm autour du bras. La distance $S$ se mesure à partir du bord de cette zone.

3. Catégorie 3, MTTFd élevé et DC de 90 % donnent **PL d** au moins. Le niveau requis est d : **fonction conforme** ✓.

4. ACV = 594,4 kg CO₂ éq / 10 ans (59,4 kg/an, usage 97 %), bilan partiel. Actions : réparer plutôt que remplacer, améliorer le rendement moteur (chapitre 3) pour baisser l'usage, prévoir le démontage en fin de vie.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
T = 0.100 + 0.010 + 0.790
H = 300
C = max(1200 - 0.4 * H, 850)
S = 1600 * T + C
v, m = 1.2, 37
Ec = 0.5 * m * v * v
d = v * 0.110 + v * 0.790 / 2
print("T =", fr(T, 3), "s ; C =", fr(C, 0), "mm ; S =", fr(S, 0), "mm")
print("Ec =", fr(Ec, 2), "J ; le bras avance de", fr(d * 1000, 0), "mm")
```

::: demonstration
**Données.** $v = 1{,}2\,\text{m/s}$, $T = 0{,}9\,\text{s}$, $K = 1600\,\text{mm/s}$, $H = 300\,\text{mm}$, $m = 37\,\text{kg}$, catégorie 3, MTTFd élevé, DC = 90 %, PLr = d.

**On cherche.** $S$, $E_c$, $d$, le PL, la conformité.

**Raisonnement.** Démonstration directe : $S = K T + C$ ; $E_c = \frac{1}{2} m v^2$ ; distance avant puis pendant le freinage ; lecture du tableau ISO 13849-1.
**Étape 1, distance.** $S = 1440 + 1080 = 2520\,\text{mm}$.
**Étape 2, arrêt.** $d = 132 + 474 = 606\,\text{mm}$, à inclure dans la zone dangereuse.
**Étape 3, PL.** Catégorie 3, MTTFd élevé, DC de 90 % : PL d, égal au niveau requis.

**Conclusion.** $S = 2520\,\text{mm}$, $E_c = 26{,}64\,\text{J}$, $d = 606\,\text{mm}$, PL d conforme. Analyse d'unités : mm ✓, J ✓, m ✓.

**Source.** [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle est la première étape pour réduire un risque ?
2. Que contient le temps d'arrêt total ?
3. Quelle distance pour $K = 1\,600$ mm/s, $T = 0{,}5$ s et $C = 200$ mm ?
4. Un arrêt d'urgence peut-il garder l'énergie sur les moteurs après l'arrêt ?
5. Quelle phase pèse le plus dans le bilan carbone de la cellule ?

**Solution**

1. Supprimer le danger dès la conception. À revoir : [L'analyse de risque précède toute conception sûre](#l-analyse-de-risque-precede-toute-conception-sure).
2. Le temps du capteur, celui de l'automate et celui du freinage. À revoir : [Pièges classiques](#pieges-classiques).
3. $1\,000\,\text{mm}$. À revoir : [Exercice 2 — Distance de sécurité](#exercice-2-distance-de-securite).
4. Non : seules les catégories 0 et 1 sont permises. À revoir : [ISO 13849-1 : catégories et niveaux de performance](#iso-13849-1-categories-et-niveaux-de-performance).
5. L'usage, à cause de l'électricité consommée. À revoir : [Bilan ACV et écoconception](#bilan-acv-et-ecoconception).

## L'essentiel

- Analyse de risque ISO 12100 : 3 étapes de réduction (conception sûre → protecteurs → information).
- ISO 13849-1 : catégories B/1/2/3/4, PL a à e, avec MTTFd, DC, CCF ; arrêt d'urgence (ISO 13850) : catégorie 0 ou 1 seulement.
- Distance de sécurité (ISO 13855) :
  - $\boldsymbol{S = K \, T + C}$ \quad $\boldsymbol{T = \tau_{capteur} + \tau_{API} + \tau_{freinage}}$
- Énergie cinétique et arrêt :
  - $\boldsymbol{E_c = \dfrac{1}{2} m v^2}$ \quad $\boldsymbol{d = \dfrac{v T_f}{2}}$
- ACV (ISO 14040/14044) :
  - $\boldsymbol{M = \sum \text{flux}_i \times FE_i}$ (kg CO₂ éq, recyclage = crédit négatif)
- Écoconception : démontabilité, réparabilité, recyclage ; taux de valorisation $t_r = (m_{recyclée} + m_{réemployée})/m_{totale}$.
- Fil rouge : barrière à 600 mm du convoyeur, T = 0,375 s, 65 mm parcourus ; robot : S = 2 520 mm, PL d ✓ ; ACV = 594,4 kg CO₂ éq/10 ans.
- Image mentale : la barrière immatérielle à sa distance calculée, et un compteur de carbone qui tourne de la matière première à la fin de vie.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Temps d'arrêt total | $T = \tau_{capteur} + \tau_{API} + \tau_{freinage}$ | Ex. 1 |
| Distance de sécurité | $S = K T + C$ (K = 2 000, puis 1 600 mm/s au-delà de 500 mm) | Exemple, ex. 2, 7 |
| Énergie cinétique, arrêt | $E_c = \frac{1}{2} m v^2$ ; $d = vT_f/2$ | Ex. 3, 7 |
| Bilan carbone (ACV) | $M = \sum \text{flux} \times FE$ | Ex. 4, 7 |
| Niveau de performance | tableau ISO 13849-1 (catégorie, MTTFd, DC) | Ex. 5, 7 |
| Taux de valorisation | $t_r = (m_{recyclée} + m_{réemployée})/m_{totale}$ | Ex. 6 |

# Ressources et liens

## Sources du cours

- [INRS, *Sécurité des équipements de travail*, brochure ED 6122](https://www.inrs.fr/media.html?refINRS=ED%206122) : distances de sécurité, vitesses d'approche et arrêts.
- [INRS, *Principes de conception des systèmes de commande*, brochure ED 6310](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf) : catégories, niveaux de performance et couverture du diagnostic.
- [ISO, *ISO 12100:2010, Sécurité des machines : appréciation et réduction du risque*](https://www.iso.org/standard/51528.html) : les trois étapes de la réduction du risque.
- [*Analyse du cycle de vie*, diaporama, université de Liège, 2022](https://orbi.uliege.be/bitstream/2268/291189/1/2022.03.10%20les%20amis%20du%20savoir%20-%20ACV.pdf) : étapes de l'analyse du cycle de vie.
- [ADEME, *Base Empreinte*, facteurs d'émission](https://base-empreinte.ademe.fr/) : facteurs d'émission.
- [Ministère chargé de l'Écologie, *Indice de réparabilité*](https://www.ecologie.gouv.fr/politiques-publiques/indice-reparabilite) : indice de réparabilité et indice de durabilité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Développement durable, ACV et sécurité (2de)](../technologie-seconde/10-developpement-durable-acv-securite.md) · [régulation PID (1re)](04-automatique-regulation-pid.md)
- [Cours — ISO 13849, PL, distance de sécurité (recherche YouTube)](https://www.youtube.com/results?search_query=ISO+13849+niveau+performance+PL+distance+s%C3%A9curit%C3%A9+cours)
- [Cours — ACV, bilan carbone, écoconception (recherche YouTube)](https://www.youtube.com/results?search_query=ACV+analyse+cycle+de+vie+bilan+carbone+%C3%A9coconception+cours)
