---
id: Timmy-TEC-2DE-OTEC-001
titre: L'objet technique, l'innovation et l'écoconception
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, objet technique, innovation, écoconception, cycle de vie, kWh, bilan carbone]
ordre: 1
resume: Un objet technique répond à un besoin, mais il a aussi un coût environnemental sur tout son cycle de vie. On y calcule l'énergie consommée E = P × t (en kWh et en MJ), le coût en € et les émissions en kg CO₂ éq. Fil rouge : le convoyeur de la cellule de palettisation (48 W, 8 h/j, 220 j/an).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [l'objet technique et le besoin en 3e](../../college/technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) · [l'énergie : sources, conversions, rendement en 3e](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · [le projet technique en 3e](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md) · **Sert à** : [gestion de projet industriel](09-gestion-projet-industriel.md) · [développement durable, ACV et sécurité](10-developpement-durable-acv-securite.md)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · compétences de calcul : convertir des unités et utiliser une relation entre grandeurs

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». L'énergie électrique $E = P \times t$ est déjà vue au collège.

**À la fin de ce cours, vous saurez :**

- reconnaître une innovation de produit, de procédé ou d'usage ;
- calculer une énergie en kilowattheures et en joules (exercices 1, 4 et 6) ;
- chiffrer le coût de l'électricité (exercice 2) ;
- estimer des émissions de gaz à effet de serre (exercice 3) ;
- étendre le calcul à plusieurs années (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'objet technique répond à un besoin, et innove

En 3e, vous avez mené la **bête à cornes** de la cellule de palettisation. Elle rend service à l'opérateur logistique, elle agit sur les cartons de $12\,\text{kg}$, son but est d'empiler automatiquement $12$ cartons par couche.

La cellule est une **innovation d'usage** (plus personne ne porte de cartons) et une **innovation de procédé** (l'automatisation remplace le travail manuel). Une innovation peut aussi porter sur le **produit** lui-même (nouveau matériau, nouvelle forme).

::: facile
Un objet technique répond à un besoin.
L'innovation change l'objet, le procédé ou l'usage.
Toute innovation se juge aussi à son coût environnemental.
:::

## L'écoconception pense le cycle de vie

L'**écoconception**, c'est concevoir l'objet en pensant à **toutes les étapes de sa vie** : extraction des matières, fabrication, transport, usage, fin de vie (recyclage, mise au rebut). Chaque étape consomme de l'énergie et émet des gaz à effet de serre.

Le **cycle de vie** est donc la boucle complète. Pour une machine qui tourne tous les jours, la phase d'usage pèse souvent lourd. Pour un objet peu utilisé, c'est plutôt la fabrication : il faut calculer.

![Cinq étapes en boucle : matières, fabrication, transport, usage, fin de vie, avec le recyclage qui rend de la matière au départ ; l'usage du convoyeur compte 84,48 kWh, 21,12 € et 5,07 kg CO₂ éq par an](img/01-cycle-vie.svg)

::: facile
Un objet a une vie, comme un produit du quotidien.
On prend la matière, on fabrique, on transporte.
On utilise l'objet, puis on le recycle.
Chaque étape consomme de l'énergie.
Écoconcevoir, c'est penser à toutes ces étapes.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Énergie | $E$ | $E = P \times t$ | kWh (usuel) ou J (SI) |
| Énergie (conversion) | $E$ | $1\,\text{kWh} = 3{,}6\,\text{MJ} = 3{,}6 \times 10^6\,\text{J}$ | — |
| Coût de l'énergie | $C$ | $C = E \times p_{kWh}$ | € |
| Émissions de CO₂ | $M$ | $M = E \times FE$ | kg CO₂ éq |
| Énergie cumulée | $E(j)$ | $E(j) = \dfrac{P}{1000} \times h_j \times j$ | kWh |

## Le regard du Système international

- Le **joule** est l'unité SI de l'énergie : $1\,\text{J} = 1\,\text{N·m} = 1\,\text{kg·m}^2\text{/s}^2$, et $1\,\text{W} = 1\,\text{J/s}$. Le **kWh** n'est pas une unité SI, mais c'est l'unité usuelle des fournisseurs d'électricité : $1\,\text{kWh} = 1\,\text{kW} \times 1\,\text{h} = 1000\,\text{W} \times 3600\,\text{s} = 3{,}6 \times 10^6\,\text{J} = 3{,}6\,\text{MJ}$. **Convertir avant de calculer**, jamais après.
- L'**euro (€)** et le **kg CO₂ éq** ne sont pas des unités SI : ce sont des unités usuelles (coût, bilan carbone). On les garde telles quelles, sans les mélanger dans un calcul d'homogénéité SI.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $E = P t$ | W × s = J/s × s | J ✓ (kW × h = 3,6 MJ = kWh) |
| $C = E \, p_{kWh}$ | kWh × €/kWh | € ✓ |
| $M = E \, FE$ | kWh × kg CO₂ éq/kWh | kg CO₂ éq ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : besoin + bête à cornes<br/>(ch. 1)"] --> B["2de : objet, innovation,<br/>écoconception"]
    B --> C["Gestion de projet<br/>(ch. 9) : coût complet"]
    B --> D["ACV et sécurité<br/>(ch. 10) : bilan sur 10 ans"]
```

La cellule de palettisation a un **coût d'usage** : son convoyeur absorbe $P_{abs} = 48\,\text{W}$ (chapitre 2 de 3e). Ce chapitre chiffre ce coût en énergie, en euros et en émissions ; le chapitre 10 le réintégrera dans l'analyse du cycle de vie complète.

# Exemple travaillé

**Quel bilan annuel pour le convoyeur de la cellule ?** Le convoyeur absorbe $P_{abs} = 48\,\text{W}$, fonctionne $h_j = 8\,\text{h}$ par jour, $j_{an} = 220$ jours par an. On prend un prix de $0{,}25\,\text{€}$ par kWh et un facteur d'émission $FE = 0{,}06\,\text{kg CO}_2\text{ éq/kWh}$.

Ce sont des valeurs d'exemple, du même ordre que les valeurs françaises. Calculer l'énergie annuelle en kWh, MJ et J, le coût annuel, et les émissions annuelles.

**Étape 1, l'énergie en kWh.** On convertit la puissance en kW (diviser par 1000) **avant** de calculer :

$$E = \frac{48}{1000} \times 8 \times 220 = 0{,}048 \times 1760 = 84{,}48\,\text{kWh}$$

**Étape 2, les conversions en unités SI.** Par définition du kWh :

$$E = 84{,}48 \times 3{,}6 = 304{,}128\,\text{MJ} \qquad E = 84{,}48 \times 3{,}6 \times 10^6 = 304\,128\,000\,\text{J}$$

Contrôle par l'autre chemin : $E = P \times t = 48 \times (8 \times 3600) \times 220 = 48 \times 28\,800 \times 220 = 304\,128\,000\,\text{J}$ ✓.

**Étape 3, le coût annuel.** $C = E \times p_{kWh}$ :

$$C = 84{,}48 \times 0{,}25 = 21{,}12\,\text{€/an}$$

**Étape 4, les émissions annuelles.** $M = E \times FE$ :

$$M = 84{,}48 \times 0{,}06 = 5{,}0688\,\text{kg CO}_2\text{ éq/an} \approx 5{,}07\,\text{kg CO}_2\text{ éq/an} \text{ (valeur approchée)}$$

**Étape 5, interpréter.** Sur les $10$ ans de vie visée : $E = 844{,}8\,\text{kWh}$, $C = 211{,}2\,\text{€}$ et $M = 50{,}688 \approx 50{,}7\,\text{kg CO}_2\text{ éq}$. L'usage du convoyeur seul émet donc environ $5\,\text{kg CO}_2\text{ éq}$ par an — c'est ce poste que l'ACV du chapitre 10 additionnera aux autres.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_abs, h_j, j_an, prix, FE = 48, 8, 220, 0.25, 0.06
E_kWh = P_abs / 1000 * h_j * j_an
E_MJ = E_kWh * 3.6
E_J = P_abs * h_j * 3600 * j_an
print("E =", fr(E_kWh, 2), "kWh =", fr(E_MJ, 3), "MJ =", fr(E_J, 0),
      "J (controle kWh x 3,6 =", fr(E_kWh * 3.6, 3), "MJ)")
print("coût =", fr(E_kWh * prix, 2), "€/an ; emissions =", fr(E_kWh * FE, 4),
      "kg CO₂ éq/an (approche", fr(E_kWh * FE, 2), ")")
```

![Une droite partant de zéro montre l'énergie du convoyeur : 42,24 kWh au bout de 110 jours, 84,48 kWh au bout de 220 jours](img/01-graphe-energie.svg)

**Sur le graphe.**

- **Droite.** L'énergie cumulée est proportionnelle au nombre de jours : $E(j) = 0{,}384 \times j$ kWh (pente = puissance en kW × heures par jour).
- **Lecture.** Au jour $j = 220$, on lit $E = 84{,}48\,\text{kWh}$ ; la graduation $42{,}24\,\text{kWh}$ (moitié) est atteinte au jour $j = 110$.
- **Interprétation.** La pente, c'est la puissance : un appareil plus puissant monte plus vite et coûte plus cher chaque jour.

# Pièges classiques

> **Piège classique** : confondre kW et kWh. Le kW est une **puissance** (un débit d'énergie), le kWh une **énergie** (une quantité). « Le convoyeur fait 48 kWh » est faux : il développe $48\,\text{W} = 0{,}048\,\text{kW}$. **Détection** : vérifier l'unité avant de conclure.

> **Piège n°2** : oublier la conversion h → s dans le SI. Dans $E = P \times t$ en joules, $t$ doit être en secondes : $8\,\text{h} = 28\,800\,\text{s}$. Avec des heures, on obtient des « W·h », pas des joules. **Détection** : $1\,\text{kWh} = 3{,}6\,\text{MJ}$ sert de pont de contrôle.

> **Piège n°3** : mélanger kg CO₂ éq et unités SI. Le kg CO₂ éq est une unité de **bilan carbone**, pas une unité SI : on ne la convertit pas en joules. **Détection** : un tableau d'homogénéité sépare les colonnes SI des colonnes « indicateurs environnementaux ».

> **Piège n°4** : croire le facteur d'émission universel. Le facteur dépend du pays et de l'année. Pour la France, la Base Empreinte de l'ADEME (Agence de la transition écologique) donnait environ $0{,}046\,\text{kg CO}_2\text{ éq/kWh}$ en 2025. Un pays qui brûle du charbon peut dépasser dix fois cette valeur. **Détection** : un résultat sans facteur ni source n'est pas exploitable.

> **Piège n°5** : arrondir le FE ou le prix avant le calcul. Remplacer $0{,}06$ par $0{,}1$ fausse le résultat de 67 %. On garde la valeur exacte et on n'arrondit qu'à la dernière ligne. **Détection** : « valeur approchée » annoncée en bout de calcul.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Énergie d'une LED

**Difficulté : 1/5**

Une LED de $7\,\text{W}$ reste allumée $5\,\text{h}$. Calculer l'énergie consommée en Wh, puis en kWh.

**Solution.** $E = P \times t = 7 \times 5 = 35\,\text{Wh} = 0{,}035\,\text{kWh}$. Unités : W × h = Wh ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 7 * 5
print("LED 7 W x 5 h : E =", fr(E, 0), "Wh =", fr(E / 1000, 3), "kWh")
```

::: demonstration
**Données.** Une puissance $P$ (W) et une durée $t$ (h).

**On cherche.** L'énergie $E$.

**Raisonnement.** Démonstration directe : définition de l'énergie électrique : $E = P \, t$.

**Conclusion.** $E = P t$ (Wh, ou J si $t$ en s). Analyse d'unités : W × h = (J/s) × h ; avec $1\,\text{h} = 3600\,\text{s}$, W·h = 3600 J ✓.
:::

## Exercice 2 — Coût annuel d'un aspirateur

**Difficulté : 2/5**

Un aspirateur de $1200\,\text{W}$ fonctionne $30\,\text{min}$ par semaine, $52$ semaines par an. Calculer l'énergie annuelle en kWh et le coût annuel à $0{,}25\,\text{€/kWh}$.

**Solution.** $t = 0{,}5\,\text{h} \times 52 = 26\,\text{h}$ ; $E = 1{,}2 \times 26 = 31{,}2\,\text{kWh}$ ; $C = 31{,}2 \times 0{,}25 = 7{,}80\,\text{€/an}$. Contrôle : $1200\,\text{W} = 1{,}2\,\text{kW}$ (conversion avant le calcul) ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 1.2 * 0.5 * 52
print("aspirateur : E =", fr(E, 1), "kWh/an ; coût =", fr(E * 0.25, 2), "€/an")
```

::: demonstration
**Données.** $P$ en kW, durée totale $T = t_{sem} \times n_{sem}$ en h, prix $p_{kWh}$.

**On cherche.** $E$ puis $C$.

**Raisonnement.** Démonstration directe : $E = P \, T$ ; $C = E \, p_{kWh}$.

**Conclusion.** $C = P \, T \, p_{kWh}$ (€). Analyse d'unités : kW × h × €/kWh = € ✓.
:::

## Exercice 3 — Émissions et conversion en MJ

**Difficulté : 2/5**

Reprendre l'aspirateur ($E = 31{,}2\,\text{kWh}$). Calculer ses émissions annuelles avec $FE = 0{,}06\,\text{kg CO}_2\text{ éq/kWh}$, et convertir $E$ en MJ.

**Solution.** $M = 31{,}2 \times 0{,}06 = 1{,}872\,\text{kg CO}_2\text{ éq} \approx 1{,}87\,\text{kg}$ (valeur approchée) ; $E = 31{,}2 \times 3{,}6 = 112{,}32\,\text{MJ}$. Contrôle : $1{,}872\,\text{kg} = 31{,}2 \times 0{,}06$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 31.2
print("31,2 kWh =", fr(E * 3.6, 2), "MJ ; emissions =", fr(E * 0.06, 3),
      "kg CO₂ éq (approche", fr(E * 0.06, 2), ")")
```

::: demonstration
**Données.** $E$ en kWh, facteur d'émission $FE$.

**On cherche.** $M$ et $E$ en MJ.

**Raisonnement.** Démonstration directe : $M = E \, FE$ ; $1\,\text{kWh} = 3{,}6\,\text{MJ}$.

**Conclusion.** $M = E \, FE$ (kg CO₂ éq) et $E_{MJ} = 3{,}6 \, E_{kWh}$. Analyse d'unités : kWh × kg/kWh = kg ✓ ; kWh × MJ/kWh = MJ ✓.
:::

## Exercice 4 — Le joule, unité SI

**Difficulté : 4/5**

Convertir l'énergie annuelle du convoyeur ($E = 84{,}48\,\text{kWh}$) en joules avec $E = P \times t$ et $t$ en secondes, puis dire combien de kWh vaut $1\,\text{GJ}$.

**Solution.** Par jour : $t = 8 \times 3600 = 28\,800\,\text{s}$, donc $E_{jour} = 48 \times 28\,800 = 1\,382\,400\,\text{J}$. Par an : $E = 1\,382\,400 \times 220 = 304\,128\,000\,\text{J} = 304{,}128\,\text{MJ}$ ✓ (on retrouve l'étape 2). Et $1\,\text{GJ} = 1000\,\text{MJ} = \dfrac{1000}{3{,}6} \approx 277{,}78\,\text{kWh}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E_J = 48 * 8 * 3600 * 220
print("E =", fr(E_J, 0), "J =", fr(E_J / 1e6, 3), "MJ ; 1 GJ =",
      fr(1000 / 3.6, 2), "kWh")
```

::: demonstration
**Données.** $P$ en W, $t$ en s ; $1\,\text{kWh} = 3{,}6 \times 10^6\,\text{J}$.

**On cherche.** $E$ en J, et la conversion GJ → kWh.

**Raisonnement.** Démonstration directe : $E = P t$ ; $1\,\text{GJ} = 10^9\,\text{J}$, donc $1\,\text{GJ} = \dfrac{10^9}{3{,}6 \times 10^6} = \dfrac{1000}{3{,}6}\,\text{kWh}$.

**Conclusion.** $E = P t$ (J) et $1\,\text{GJ} \approx 277{,}78\,\text{kWh}$. Analyse d'unités : W × s = J ✓ ; J ÷ (J/kWh) = kWh ✓.
:::

## Exercice 5 — Lecture du graphe

**Difficulté : 3/5**

Sur le graphe de l'exemple travaillé, à quel jour l'énergie cumulée atteint-elle la moitié de $84{,}48\,\text{kWh}$, soit $42{,}24\,\text{kWh}$ ?

**Solution.** Lecture graphique : la droite $E = 0{,}384 \, j$ coupe $42{,}24\,\text{kWh}$ en $j = \dfrac{42{,}24}{0{,}384} = 110$ jours. C'est la moitié de 220, comme prévu par la proportionnalité.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("jour ou E cumulee = 42,24 kWh : j = 42,24 / 0,384 =",
      fr(42.24 / 0.384, 1))
```

::: demonstration
**Données.** $E(j) = k \, j$ avec $k = P h_j / 1000$.

**On cherche.** $j$ tel que $E(j) = E_{max}/2$.

**Raisonnement.** Démonstration directe : $j = \dfrac{E_{max}/2}{k} = \dfrac{j_{max}}{2}$ car $E_{max} = k \, j_{max}$.

**Conclusion.** La moitié de l'énergie est consommée à la moitié du temps : la droite passe par l'origine. Analyse d'unités : kWh ÷ (kWh/j) = j ✓.
:::

## Exercice 6 — Le même calcul pour un robot

**Difficulté : 3/5**

Le robot de la cellule absorbe $500\,\text{W}$ en moyenne, $8\,\text{h}$ par jour et $220$ jours par an. Calculer son énergie annuelle en kWh puis en MJ, et la comparer à celle du convoyeur.

**Solution.** $E = 0{,}5 \times 8 \times 220 = 880\,\text{kWh}$, soit $880 \times 3{,}6 = 3\,168\,\text{MJ}$. Rapport : $880 / 84{,}48 \approx 10{,}4$. Le robot consomme environ 10 fois plus que le convoyeur : c'est par lui qu'il faut commencer les économies.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E_kWh = 0.5 * 8 * 220
print("robot :", fr(E_kWh, 0), "kWh =", fr(E_kWh * 3.6, 0), "MJ")
print("rapport au convoyeur :", fr(E_kWh / 84.48, 1))
```

::: demonstration
**Données.** Deux appareils de puissances $P_1$ et $P_2$, utilisés pendant la même durée $t$.

**On cherche.** Le rapport de leurs énergies.

**Raisonnement.** Démonstration directe : $E_1 = P_1 t$ et $E_2 = P_2 t$, donc $\dfrac{E_1}{E_2} = \dfrac{P_1 t}{P_2 t} = \dfrac{P_1}{P_2}$.

**Conclusion.** À durée égale, le rapport des énergies est celui des puissances : $500/48 \approx 10{,}4$. Analyse d'unités : W/W = sans unité ✓.
:::

## Exercice 7 — Le bilan sur n années

**Difficulté : 5/5**

Généraliser : pour une durée de vie de $n$ années, exprimer littéralement $E_n$, $C_n$ et $M_n$ en fonction de $P$, $h_j$, $j_{an}$, $p_{kWh}$, $FE$ et $n$. Application : $n = 10$.

**Solution.** $E_n = n \times \dfrac{P}{1000} \times h_j \times j_{an}$ (kWh) ; $C_n = E_n \times p_{kWh}$ (€) ; $M_n = E_n \times FE$ (kg CO₂ éq). Application : $E_{10} = 844{,}8\,\text{kWh}$, $C_{10} = 211{,}2\,\text{€}$, $M_{10} = 50{,}688 \approx 50{,}7\,\text{kg CO}_2\text{ éq}$. **Ouverture** : ces émissions d'usage ne sont qu'un poste de l'ACV — le chapitre 10 ajoute fabrication et fin de vie.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
n = 10
print("sur", n, "ans : E =", fr(n * 84.48, 1), "kWh ; coût =",
      fr(n * 21.12, 1), "€ ; emissions =", fr(n * 5.0688, 3),
      "kg CO₂ éq (approche", fr(n * 5.0688, 1), ")")
```

::: demonstration
**Données.** $P$ (W), $h_j$ (h/j), $j_{an}$ (j/an), $p_{kWh}$ (€/kWh), $FE$ (kg CO₂ éq/kWh), $n$ (an).

**On cherche.** $E_n$, $C_n$, $M_n$.

**Raisonnement.** Démonstration directe : $E_1 = \dfrac{P}{1000} h_j j_{an}$ ; par linéarité sur les années, $E_n = n E_1$ ; puis $C_n = E_n p_{kWh}$ et $M_n = E_n FE$.

**Conclusion.** $E_n = n \, P h_j j_{an} / 1000$, $C_n = E_n \, p_{kWh}$, $M_n = E_n \, FE$. Analyse d'unités : W × h × j / 1000 = kWh ✓ ; kWh × €/kWh = € ✓ ; kWh × kg/kWh = kg ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les cinq étapes du cycle de vie ?
2. Combien de mégajoules vaut 1 kWh ?
3. Quelle énergie consomme une machine de 48 W pendant 8 h ?
4. Le kilowatt mesure-t-il une énergie ?
5. Que faut-il toujours donner avec un facteur d'émission ?

**Solution**

1. Matières, fabrication, transport, usage et fin de vie. À revoir : [L'écoconception pense le cycle de vie](#l-ecoconception-pense-le-cycle-de-vie).
2. $3{,}6\,\text{MJ}$. À revoir : [Le regard du Système international](#le-regard-du-systeme-international).
3. $0{,}048 \times 8 = 0{,}384\,\text{kWh}$. À revoir : [Exemple travaillé](#exemple-travaille).
4. Non, une puissance. L'énergie se mesure en kilowattheures ou en joules. À revoir : [Pièges classiques](#pieges-classiques).
5. Le pays, l'année et la source. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Un objet technique répond à un besoin ; l'innovation porte sur le produit, le procédé ou l'usage.
- L'écoconception raisonne sur le **cycle de vie** complet ; la phase d'usage pèse souvent lourd pour une machine.
- $E = P \times t$ : kW × h = kWh (usuel), W × s = J (SI) ; $1\,\text{kWh} = 3{,}6\,\text{MJ} = 3{,}6 \times 10^6\,\text{J}$. Convertir **avant** de calculer.
- $C = E \times p_{kWh}$ (€) ; $M = E \times FE$ (kg CO₂ éq, hors SI) : toujours citer le facteur d'émission.
- Fil rouge : le convoyeur ($48\,\text{W}$, $8\,\text{h/j}$, $220$ j/an) → $84{,}48\,\text{kWh/an}$, $21{,}12\,\text{€/an}$, $5{,}07\,\text{kg CO}_2\text{ éq/an}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Énergie électrique | $E = P \times t$ | kWh ou J | Exemple, ex. 1 |
| Convertir kWh ↔ MJ ↔ J | $1\,\text{kWh} = 3{,}6\,\text{MJ} = 3{,}6 \times 10^6\,\text{J}$ | — | Étape 2, ex. 4, 6 |
| Coût de l'énergie | $C = E \times p_{kWh}$ | € | Ex. 2 |
| Émissions de CO₂ | $M = E \times FE$ | kg CO₂ éq | Ex. 3 |
| Énergie cumulée | $E(j) = 0{,}384 \times j$ | kWh | Exemple, graphe |
| Bilan sur $n$ ans | $E_n = n \, E_1$ | kWh | Ex. 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de création et innovation technologiques et de sciences de l'ingénieur de seconde*, annexe, 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901570A.htm) : cycle de vie, innovation et démarche de création.
- [ADEME, *Base Empreinte*, facteurs d'émission](https://base-empreinte.ademe.fr/) : facteurs d'émission, dont celui de l'électricité en France.
- [*Analyse du cycle de vie*, diaporama, université de Liège, 2022](https://orbi.uliege.be/bitstream/2268/291189/1/2022.03.10%20les%20amis%20du%20savoir%20-%20ACV.pdf) : étapes d'une analyse du cycle de vie.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : joule, watt et heure.

## Vidéos et liens
