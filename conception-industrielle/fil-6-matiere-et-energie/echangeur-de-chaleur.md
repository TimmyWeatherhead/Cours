---
id: Timmy-IND-MEN-ECHA-006
titre: Échangeur de chaleur, passer la chaleur sans mélanger
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, échangeur, thermique, contre-courant, encrassement, récupération]
metiers: [Maintenance, Méthodes, Acquisition de moyens industriels]
ordre: 6
resume: Un canard marche sur la glace sans geler, car le sang chaud qui descend réchauffe le sang froid qui remonte. Un échangeur fait pareil avec de l'eau, de l'huile ou de l'air. Ce cours calcule sa surface, montre pourquoi le sens des écoulements change tout, et apprend à repérer un échangeur encrassé avec quatre thermomètres.
---

> **Fil rouge 6 (matière et énergie)** · **Vient de** : [chaleur et transferts](../../physique/fil-6-thermique/chaleur-transferts.md) (physique), [pompe à chaleur](pompe-a-chaleur-et-rendement.md) · **Sert à** : [préparer la maintenance](../fil-3-acquisition-et-integration/maintenance-moyen-neuf.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · complément à la ressource R5.05 « Ingénierie de construction mécanique » (mot clé « énergétique ») : l'échangeur n'est pas nommé dans ce programme

**À la fin de ce cours, vous saurez :**

- faire le bilan de deux fluides (exercice 1) ;
- comparer deux sens d'écoulement et calculer une surface (exercice 2) ;
- chiffrer l'effet du tartre et du métal (exercices 3 et 4) ;
- diagnostiquer un refroidisseur qui faiblit (exercice 5) ;
- prévoir ce qui change en hiver, et choisir une taille (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les pattes du canard

Un canard reste des heures sur la glace. Dans sa patte, l'artère qui descend touche la veine qui remonte. Le sang chaud donne sa chaleur au sang froid **avant** d'arriver au pied. Le corps reste chaud, et les deux sangs ne se mélangent pas.

Un **échangeur** fait la même chose entre deux fluides, séparés par une paroi fine.

::: facile
Le sang chaud descend.
Il réchauffe le sang froid qui remonte.
La chaleur passe, le sang reste à sa place.
:::

## Se croiser ou marcher côte à côte

Deux files de personnes se donnent des pièces. Si elles marchent **côte à côte**, les richesses s'égalisent vite, puis plus rien ne passe. Si elles se **croisent**, le plus pauvre rencontre toujours plus riche que lui, jusqu'au bout.

![Températures le long d'un échangeur, dans le même sens puis à contre-courant](img/echa-sens.svg)

**Sur le schéma.**

- **À gauche, même sens.** L'écart est énorme à l'entrée, et presque nul à la sortie.
- **À droite, sens contraires.** L'écart reste régulier.
- **Interprétation.** À contre-courant, le fluide froid peut sortir **plus chaud** que le fluide chaud à sa sortie. Dans le même sens, c'est impossible.

::: facile
Même sens : l'échange s'arrête vite.
Sens contraires : l'échange continue jusqu'au bout.
On choisit presque toujours les sens contraires.
:::

## Le manteau de tartre

Mettez des gants pour toucher un radiateur : il paraît tiède. Dans un échangeur, une fine couche de tartre ou de graisse joue le rôle du gant. Le métal est propre d'un côté, isolé de l'autre.

::: facile
Un gant bloque la chaleur.
Le tartre fait pareil.
Un échangeur se nettoie.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Capacité thermique $c$ | l'énergie pour chauffer 1 kg de 1 °C | eau : 4 180 J |
| Débit | la masse qui passe chaque seconde | 0,5 kg/s |
| Coefficient d'échange $U$ | la chaleur qui passe par m² et par degré | 2 500 W/(m²·K) |
| Contre-courant | les deux fluides se croisent | la patte du canard |
| Pincement | le plus petit écart de température | 5 °C |
| Efficacité | la part prise de tout ce qui est possible | 67 % |

::: facile
Débit : combien ça coule.
Pincement : l'endroit où l'écart est petit.
Efficacité : la part de chaleur récupérée.
:::

# Les règles et les outils

## Deux calculs, une seule puissance

La chaleur perdue par l'un est gagnée par l'autre, si l'appareil est isolé :

- côté chaud : $P = \dot m_c\,c_c\,(T_{c1} - T_{c2})$ ;
- côté froid : $P = \dot m_f\,c_f\,(T_{f2} - T_{f1})$ ;
- à travers la paroi : $P = U\,S\,\Delta T_{lm}$.

Les deux premières formules disent ce que l'on **veut**. La troisième donne la **surface** qu'il faut.

## Le bon écart moyen

L'écart entre les deux fluides change le long de l'appareil. Il vaut $\Delta T_1$ à un bout et $\Delta T_2$ à l'autre. La moyenne juste est :

$$\Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln\left(\Delta T_1/\Delta T_2\right)}$$

::: demonstration L'écart moyen logarithmique

**Données.** Des débits, des capacités thermiques et un coefficient $U$ constants. L'écart passe de $\Delta T_1$ à $\Delta T_2$, différents et positifs, pendant que la puissance échangée passe de 0 à $P$.

**On cherche.** L'écart constant $\Delta T_{lm}$ qui donnerait la même surface : $P = U\,S\,\Delta T_{lm}$.

**Raisonnement.** Démonstration directe : on découpe l'appareil en tranches, puis on additionne leurs surfaces.

:::: calcul Additionner les tranches
- [3] Chaque température varie en proportion de la puissance déjà échangée $p$. L'écart aussi : $\Delta T(p) = \Delta T_1 + \dfrac{\Delta T_2 - \Delta T_1}{P}\,p$.
- [3] Une tranche qui échange $\mathrm{d}p$ a pour surface $\mathrm{d}S = \dfrac{\mathrm{d}p}{U\,\Delta T(p)}$.
- [4] On intègre de 0 à $P$, avec une primitive en logarithme : $S = \dfrac{P}{U\,(\Delta T_2 - \Delta T_1)}\,\ln\dfrac{\Delta T_2}{\Delta T_1}$.
- [1] On isole $P/(U S)$, et l'on change les deux signes :

  $$\Delta T_{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln\left(\Delta T_1/\Delta T_2\right)}$$

::::

**Conclusion.** Le résultat est en kelvins, ou en degrés Celsius d'écart. Si les deux écarts sont égaux, la moyenne vaut cet écart.

**Source.** [Institut de technologie du Massachusetts (MIT), les échangeurs de chaleur](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node131.html)

:::

## Les obstacles s'additionnent

La chaleur traverse le premier fluide, le tartre, le métal, puis le second fluide. Chaque obstacle a une **résistance**, et elles s'ajoutent :

- $\dfrac{1}{U} = \dfrac{1}{h_1} + r + \dfrac{e}{\lambda} + \dfrac{1}{h_2}$.

$h_1$ et $h_2$ décrivent le contact avec chaque fluide, $r$ l'encrassement, $e$ l'épaisseur du métal et $\lambda$ sa conductivité. Le plus gros terme commande : c'est lui que l'on attaque.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaleur et transferts<br/>(BAC+1)"] --> C["Échangeur de chaleur<br/>(BAC+3)"]
    B["Pompe à chaleur<br/>(BAC+3)"] --> C
    C --> D["Préparer la maintenance<br/>(BAC+3)"]
```

# Exemple travaillé

**L'eau de lavage part à l'égout.** Une machine à laver rejette 0,4 kg/s d'eau à 60 °C. Elle consomme 0,5 kg/s d'eau neuve à 15 °C. On veut récupérer la chaleur, en rejetant l'eau à 30 °C.

**Étape 1, la puissance.** $P = 0{,}4 \times 4\,180 \times 30 \approx 50{,}2$ kW.

**Étape 2, l'eau neuve.** Elle gagne $50\,160/(0{,}5 \times 4\,180) = 24$ °C. Elle sort à 39 °C.

**Étape 3, le sens.** L'eau sale sort à 30 °C, l'eau neuve à 39 °C. Seul le contre-courant le permet.

**Étape 4, l'écart moyen.** Aux deux bouts : $60 - 39 = 21$ °C et $30 - 15 = 15$ °C. $\Delta T_{lm} = 6/\ln 1{,}4 \approx 17{,}8$ °C.

**Étape 5, la surface.** Avec $U = 2\,500$ : $S = 50\,160/(2\,500 \times 17{,}8) \approx 1{,}13$ m². Un appareil à plaques de cette taille tient sur une étagère.

**Étape 6, le gain.** Sur 4 000 h par an, on récupère 200 000 kWh. Avec un gaz inventé à 0,08 €/kWh et une chaudière à 85 %, cela fait près de 19 000 € par an.

**Étape 7, la vraie vie.** L'eau sale contient de la graisse et des copeaux. On ajoute un filtre, une dérivation pour nettoyer sans arrêter, et un thermomètre à chaque entrée et sortie.

```python run
from math import log

WATER = 4180


def log_mean(d1, d2):
    if abs(d1 - d2) < 1e-9:
        return d1
    return (d1 - d2) / log(d1 / d2)


def show(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


hot_flow, cold_flow = 0.4, 0.5
for hot_out in (40, 35, 30, 25, 20):
    power = hot_flow * WATER * (60 - hot_out)
    cold_out = 15 + power / (cold_flow * WATER)
    gap = log_mean(60 - cold_out, hot_out - 15)
    area = power / (2500 * gap)
    print(f"rejet à {hot_out} °C : {show(power / 1000)} kW,"
          f" eau neuve à {show(cold_out, 0)} °C,"
          f" {show(area, 2)} m²")
```

# Pièges classiques

> **Piège classique** : prendre la moyenne simple des écarts. **Copie fautive :** « $(70 + 10)/2 = 40$ °C. » **Diagnostic :** la fin de l'appareil travaille très peu. **Correction :** la moyenne logarithmique, 30,8 °C.

> **Piège n°2** : demander une sortie impossible. **Copie fautive :** « L'eau froide sortira à 65 °C », avec un fluide chaud à 60. **Diagnostic :** la chaleur va du chaud vers le froid. **Correction :** pour dépasser 60 °C, il faut une pompe à chaleur.

> **Piège n°3** : changer le métal en premier. **Copie fautive :** « Du cuivre, et tout ira mieux. » **Diagnostic :** le métal pèse souvent moins de 10 % de la résistance. **Correction :** agir sur le plus gros terme.

> **Piège n°4** : dimensionner un appareil neuf et propre. **Copie fautive :** « 1,13 m², commande passée. » **Diagnostic :** il s'encrassera. **Correction :** prévoir une marge raisonnable, et surtout le nettoyage.

> **Piège n°5** : oublier les fuites entre les fluides. **Copie fautive :** « La paroi est étanche. » **Diagnostic :** une plaque se perce un jour. **Correction :** pour un aliment ou l'eau potable, une double paroi, ou une pression plus forte du côté propre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Refroidir l'huile d'une presse

**Difficulté : 1/5**

**Énoncé.** L'huile passe de 80 à 50 °C, à 0,3 kg/s, avec $c = 2\,000$ J/(kg·K). L'eau entre à 15 °C, à 0,2 kg/s.

1. Quelle puissance faut-il évacuer ?
2. À quelle température l'eau sort-elle ?
3. On double le débit d'eau. Que devient cette température ?

**Solution**

1. **18 kW.** $0{,}3 \times 2\,000 \times 30$.
2. **36,5 °C.** Elle gagne $18\,000/(0{,}2 \times 4\,180) = 21{,}5$ °C.
3. **25,8 °C**, si la puissance ne change pas. La hausse est divisée par deux.

## Exercice 2 — Même travail, deux surfaces

**Difficulté : 2/5**

**Énoncé.** Un fluide passe de 90 à 60 °C, l'autre de 20 à 50 °C.

1. Donnez les écarts aux deux bouts, dans le même sens, puis à contre-courant.
2. Calculez les deux écarts moyens.
3. De combien la surface change-t-elle ?

**Solution**

1. **70 et 10 °C, puis 40 et 40 °C.**
2. **30,8 °C et 40 °C.** $60/\ln 7$. Quand les deux écarts sont égaux, la moyenne est cet écart.
3. **Il faut 30 % de surface en plus** dans le même sens.

## Exercice 3 — Le prix du tartre

**Difficulté : 3/5**

**Énoncé.** Propre, un appareil a $U = 2\,500$ W/(m²·K). Le tartre conduit la chaleur avec $\lambda = 2$ W/(m·K). Une couche de 0,4 mm se dépose.

1. Quelle est sa résistance ?
2. Que devient $U$ ? Quelle perte ?
3. L'inox conduit à 16 W/(m·K). À quelle épaisseur d'inox cette couche équivaut-elle ?

**Solution**

1. **0,000 2 m²·K/W.** $0{,}000\,4/2$.
2. **1 667 W/(m²·K), soit −33 %.** $1/U = 0{,}000\,4 + 0{,}000\,2$.
3. **3,2 mm.** Le tartre isole huit fois mieux que l'inox.

## Exercice 4 — Payer du cuivre ?

**Difficulté : 3/5**

**Énoncé.** Une plaque de 0,5 mm sépare deux eaux, avec $h_1 = h_2 = 5\,000$ W/(m²·K). On compare l'inox ($\lambda = 16$) et le cuivre ($\lambda = 390$).

1. Calculez $U$ dans les deux cas.
2. Le cuivre vaut-il son prix ?
3. On remplace une eau par de l'air, avec $h = 50$. Que devient $U$ ? Où placer des ailettes ?

**Solution**

1. **2 319 et 2 492 W/(m²·K).** Les deux eaux apportent déjà $0{,}000\,4$. L'inox ajoute $0{,}000\,031$.
2. **Rarement.** On gagne 7 %. L'inox résiste mieux à la corrosion.
3. **Environ 49 W/(m²·K).** L'air fait presque toute la résistance. Les ailettes vont **côté air**, pour y multiplier la surface. Le radiateur d'une voiture en est couvert.

## Exercice 5 — Quatre thermomètres

**Difficulté : 4/5**

**Énoncé.** Le refroidisseur de l'exercice 1 avait, neuf, un écart moyen de 30 °C pour 18 kW. Aujourd'hui, l'écart moyen est de 45 °C pour la même puissance. L'huile est plus chaude partout.

1. Calculez le produit $U S$ avant et maintenant.
2. L'eau se réchauffe toujours de 21,5 °C. Quelle cause écarter ? Laquelle retenir ?
3. Et si l'eau se réchauffait de 43 °C ?
4. Proposez une surveillance simple.

**Solution**

1. **600, puis 400 W/K.** Un tiers de perdu.
2. **Le débit d'eau n'a pas changé** : même puissance, même hausse. L'échange se fait moins bien : l'appareil est **encrassé**. On le nettoie.
3. **Le débit d'eau serait divisé par deux.** On cherche un filtre bouché, une vanne ou une pompe fatiguée. Un nettoyage n'aurait rien changé.
4. **Suivre $U S$ chaque mois.** On nettoie sous 450 W/K, sans attendre l'alarme de température.

## Exercice 6 — Et en hiver ?

**Difficulté : 4/5**

**Énoncé.** On reprend l'exemple travaillé. L'efficacité est la puissance divisée par le maximum possible : $\varepsilon = \dfrac{P}{C_{\min}\,(T_{c1} - T_{f1})}$, où $C_{\min}$ est le plus petit produit débit × capacité.

1. Calculez $C_{\min}$, le maximum et l'efficacité.
2. En hiver, l'eau neuve arrive à 8 °C. L'efficacité ne change presque pas. Quelle puissance ?
3. À quelle température l'eau sale sort-elle ?
4. En doublant la surface, l'efficacité passe à 83 %. Que gagne-t-on ?

**Solution**

1. **1 672 W/K, 75,2 kW et 67 %.** Le plus petit produit est celui de l'eau sale.
2. **58 kW.** $0{,}667 \times 1\,672 \times 52$.
3. **25 °C.** $60 - 58\,000/1\,672$.
4. **24 % de puissance en plus**, pour deux fois plus de surface. Les premiers mètres carrés rapportent le plus.

## Exercice 7 — Chauffer à la vapeur (exercice pivot : exponentielle)

**Difficulté : 5/5**

**Énoncé.** De la vapeur se condense à 110 °C : sa température ne change pas. De l'eau entre à 15 °C, avec $C = \dot m\,c = 2\,090$ W/K. On note $\theta$ l'écart entre la vapeur et l'eau, après une surface $s$.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) établit que les solutions de $\theta' = -a\,\theta$ sont $\theta(s) = \theta_0\,\mathrm{e}^{-a s}$.

1. Démontrez que l'écart à la sortie vaut $\theta_0\,\mathrm{e}^{-U S/C}$.
2. Avec $U S = 2\,000$ W/K, à quelle température l'eau sort-elle ?
3. Quel $U S$ faut-il pour 100 °C ? Et pour 105 °C ?
4. Que conseiller ?

**Solution**

1. **On écrit le bilan d'une petite tranche.**

::: demonstration

**Données.** Une tranche de surface $\mathrm{d}s$ transmet $U\,\theta\,\mathrm{d}s$. L'eau s'y réchauffe de $\mathrm{d}T = -\mathrm{d}\theta$, car la vapeur garde sa température. $U$ et $C$ sont constants et positifs.

**On cherche.** L'écart $\theta$ après la surface totale $S$.

**Raisonnement.** Démonstration directe : le bilan donne une équation différentielle connue.

:::: calcul Du bilan à l'exponentielle
- [3] La chaleur reçue par l'eau est celle qui traverse la paroi : $-C\,\mathrm{d}\theta = U\,\theta\,\mathrm{d}s$.
- [4] On divise par $C\,\mathrm{d}s$ : $\theta'(s) = -\dfrac{U}{C}\,\theta(s)$, avec $\theta(0) = \theta_0$.
- [1] On reconnaît l'équation du rappel, et l'on prend $s = S$ :

  $$\theta(S) = \theta_0\,\mathrm{e}^{-U S/C}$$

::::

**Conclusion.** L'écart est en kelvins. L'exposant $U S/C$ est sans unité : on l'appelle le nombre d'unités de transfert (NUT).

:::

2. **73,5 °C.** $\theta_0 = 95$ °C, et $95\,\mathrm{e}^{-0{,}957} \approx 36{,}5$ °C d'écart restant.

3. **4 700, puis 6 150 W/K.** $2\,090 \times \ln(95/10)$ et $2\,090 \times \ln(95/5)$.

4. **S'arrêter à 100 °C, si le procédé l'accepte.** Les cinq derniers degrés demandent 31 % de surface en plus. Demander 110 °C pile demanderait une surface infinie.

![Température de l'eau selon la taille de l'échangeur ; la vapeur reste à 110 degrés](img/echa-ex-nut.svg)

**Sur le graphe.**

- **Droite rouge.** La vapeur, à 110 °C.
- **Courbe bleue.** L'eau s'en approche, et n'y arrive jamais.
- **Interprétation.** La taille double, le résultat ne double pas.

```python run
from math import exp, log

STEAM, COLD, FLOW = 110, 15, 2090


def outlet(us):
    return STEAM - (STEAM - COLD) * exp(-us / FLOW)


def needed(target):
    return FLOW * log((STEAM - COLD) / (STEAM - target))


def outlet_by_slices(us, slices=100000):
    water = COLD
    for _ in range(slices):
        water += us / slices * (STEAM - water) / FLOW
    return water


for us in (1000, 2000, 4000, 8000):
    print(f"US = {us} W/K : {outlet(us):.1f} °C,"
          f" par tranches {outlet_by_slices(us):.1f} °C"
          .replace(".", ","))
for target in (90, 100, 105, 109):
    print(f"pour {target} °C : {needed(target):.0f} W/K")
```

**Ce que cela représente.**

- **Données.** Une source à température fixe, et un débit à chauffer.
- **Méthode.** On résout $\theta' = -\dfrac{U}{C}\,\theta$.
- **Résultat.** $U S \approx 4\,700$ W/K pour 100 °C.
- **Interprétation.** La même courbe décrit un café qui refroidit, un condensateur qui se charge, ou un four qui monte en température.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi croiser les deux fluides ?
2. Quelle moyenne d'écart utiliser ?
3. Que fait une fine couche de tartre ?
4. Comment distinguer un encrassement d'un manque de débit ?
5. La chaleur récupérée est trop tiède. Quel cours lire ?

**Solution**

1. **L'écart reste régulier, et l'on récupère plus.** À revoir : [Se croiser ou marcher côte à côte](#se-croiser-ou-marcher-cote-a-cote).
2. **La moyenne logarithmique.** À revoir : [Le bon écart moyen](#le-bon-ecart-moyen).
3. **Elle isole, et coûte un tiers de la puissance.** À revoir : [Le manteau de tartre](#le-manteau-de-tartre).
4. **Avec la hausse de température de l'eau.** À revoir : [Exercice 5](#exercice-5-quatre-thermometres).
5. **La pompe à chaleur.** À revoir : [pompe à chaleur et rendement](pompe-a-chaleur-et-rendement.md).

## L'essentiel

- La chaleur passe, les fluides restent séparés.
- Le contre-courant demande moins de surface.
- Le plus gros obstacle commande : on commence par lui.
- Un échangeur se surveille avec quatre thermomètres.
- Trois formules :
  - $\boldsymbol{P = \dot m\,c\,\Delta T}$ pour chaque fluide
  - $\boldsymbol{P = U\,S\,\Delta T_{lm}}$ pour la surface
  - $\boldsymbol{\Delta T_{lm} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}}$ pour l'écart moyen
- Image mentale : les pattes du canard.

# Récapitulatif / antisèche

| Ce que je vois | Ce que je pense | Ce que je fais |
|---|---|---|
| $U S$ baisse, débits normaux | encrassement | nettoyer, revoir le filtre |
| Un fluide se réchauffe beaucoup plus | son débit a baissé | pompe, vanne, filtre |
| Écart très différent entre les bouts | même sens, ou débits déséquilibrés | vérifier le raccordement |
| Un côté gaz | c'est lui qui limite | ailettes côté gaz |
| Pression qui monte à l'entrée | passages bouchés | nettoyer avant l'arrêt |
| Fluides mélangés | plaque percée | arrêter, remplacer |

# Ressources et liens

## Sources du cours

- [Institut de technologie du Massachusetts (MIT), les échangeurs de chaleur](https://web.mit.edu/16.unified/www/FALL/thermodynamics/notes/node131.html) : l'écart moyen et les deux sens, en anglais.
- [Institut de technologie du Massachusetts (MIT), énergie thermique](https://ocw.mit.edu/courses/16-050-thermal-energy-fall-2002/) : les transferts de chaleur, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : échangeur à contre-courant (YouTube)](https://www.youtube.com/results?search_query=echangeur+de+chaleur+contre+courant+dtlm+nut+cours+francais)
- [Simuler la chaleur dans une pièce](../fil-5-signaux-energie-robots/equation-chaleur-simulation.md) : quand la température change dans le temps.
