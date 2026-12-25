---
id: Timmy-PHY-1RE-CCHI-001
titre: Cinétique chimique : vitesse de réaction, catalyse, temps de demi-réaction
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, physique-chimie, cinétique chimique, vitesse de réaction, ordre 1, temps de demi-réaction, catalyseur, spectrophotométrie, loi de Beer-Lambert]
ordre: 4
resume: La vitesse volumique de réaction mesure la variation de concentration par unité de temps. Pour une réaction d'ordre 1, la vitesse vaut v = k[A] et la concentration du réactif A décroît en exponentielle de −kt, avec un temps de demi-réaction t₁/₂ = ln 2 / k. La température et le catalyseur augmentent k. On suit la réaction par spectrophotométrie.
---

> **Fil rouge 2 (constitution et transformations de la matière) et 5 (logique, mesures et signaux)** · **Vient de** : [avancement et réactif limitant (2de)](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md) · [titrages acide-base (1re)](03-acides-bases-ph-pka-titrage.md) · **Sert à** : [condensateur, régime transitoire RC : constante de temps analogue à t₁/₂](09-electricite-condensateur-rc.md)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · partie « Constitution et transformations de la matière » : évolution des quantités de matière lors d'une transformation, absorbance, loi de Beer-Lambert

> **Au-delà du programme** · la vitesse volumique, la loi de vitesse d'ordre 1, le temps de demi-réaction et la catalyse sont au programme de terminale. La fonction exponentielle est vue en première, le logarithme népérien $\ln$ en terminale.

**À la fin de ce cours, vous saurez :**

- calculer un temps de demi-réaction (exercices 1 et 6) ;
- trouver une concentration ou une vitesse à un instant donné (exercices 2 et 3) ;
- trouver la constante de vitesse avec deux mesures (exercice 4) ;
- passer de l'absorbance à la concentration (exercice 5) ;
- régler une durée de passage sur un convoyeur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une réaction ne se fait pas en un éclair

Quand on mélange deux réactifs, les produits n'apparaissent pas d'un coup : la concentration des réactifs **diminue au cours du temps**. La **cinétique chimique** étudie cette évolution. La grandeur centrale est la **vitesse volumique de réaction** :

$$v = \frac{1}{V} \times \frac{dx}{dt}$$

où $x$ est l'avancement (mol) et $V$ le volume du milieu (L) : $v$ s'exprime en mol/(L·s), souvent en mol/(L·min).

::: facile
Une réaction met du temps.
Les réactifs disparaissent peu à peu.
La vitesse dit à quelle allure.
On la mesure en mol par litre et par seconde.
:::

## Le temps de demi-réaction t₁/₂

Pour une réaction d'**ordre 1** (le cas le plus simple), la vitesse est proportionnelle à la concentration du réactif A : $v = k \times [A]$, avec $k$ la **constante de vitesse**. On montre alors que :

$$[A]\,(t) = [A]_0 \, e^{-kt} \qquad \text{et} \qquad t_{1/2} = \frac{\ln 2}{k}$$

Le **temps de demi-réaction** $t_{1/2}$ est la durée au bout de laquelle la moitié du réactif a disparu : $[A]\,(t_{1/2}) = [A]_0 / 2$. Il ne dépend pas de la concentration initiale.

![Courbe exacte de la concentration du réactif A en fonction de t : [A] = 0,10 e^(−0,050 t) pour k = 0,050 min⁻¹ ; à t₁/₂ = 13,9 min, [A] = 0,050 mol/L (moitié) ; à t = 20 min, [A] = 0,0368 mol/L](img/04-courbe-decay.svg)

::: facile
Le temps de demi-réaction s'écrit t₁/₂.
Après 1 fois t₁/₂, il reste la moitié du réactif.
Après 2 fois t₁/₂, il reste le quart.
Après 3 fois t₁/₂, il reste 12,5 %.
:::

## Deux leviers pour accélérer : température et catalyseur

- La **température** : chauffer augmente la constante de vitesse $k$ (loi d'Arrhenius) car les molécules s'agitent et se heurtent plus fort.
- Le **catalyseur** : une espèce qui accélère la réaction en ouvrant un chemin à plus basse **énergie d'activation**, sans apparaître dans le bilan : il n'est ni consommé ni produit.

![1. La température augmente k : les molécules se heurtent plus souvent et plus fort. 2. Le catalyseur abaisse l'énergie d'activation Ea sans changer réactifs ni produits](img/04-facteurs.svg)

::: facile
Chauffer accélère la réaction.
Les molécules se heurtent plus fort et plus souvent.
Un catalyseur accélère aussi la réaction.
On le retrouve intact à la fin.
:::

## Suivre la réaction par spectrophotométrie

Si le réactif (ou le produit) est coloré, on mesure son **absorbance** $A$ au spectrophotomètre. La **loi de Beer-Lambert** dit que $A$ est proportionnelle à la concentration :

$$A = \varepsilon \, l \, C$$

($\varepsilon$ : coefficient d'absorption molaire, $l$ : épaisseur de la cuve, $C$ : concentration). Au-delà de $A = 2$ environ, l'appareil devient imprécis : on dilue l'échantillon, ou on choisit une cuve plus fine. On trace $A(t)$, donc $[A]\,(t) = A(t)/(\varepsilon l)$.

::: facile
Une solution colorée absorbe la lumière.
L'appareil mesure cette absorption : l'absorbance A.
A est proportionnelle à la concentration.
Quand A est divisée par 2, la concentration aussi.
:::

> **À retenir** : pour une réaction d'ordre 1, $[A]\,(t) = [A]_0 e^{-kt}$ et $t_{1/2} = \ln 2/k$ ; la vitesse $v = k[A]$ ; chauffer ou catalyser augmente $k$.

# Les formules

## La vitesse volumique de réaction

$$v = \frac{1}{V} \times \frac{dx}{dt} = -\frac{d[A]}{dt} = k\,[A] \ \text{(ordre 1)}$$

**Ce que cela représente.**

- **Données.** L'avancement $x$ (mol), le volume $V$ (L), le temps $t$.
- **Résultat.** $v$ en mol/(L·s) ; pour une réaction d'ordre 1, $v = k [A]$.
- **Interprétation.** Pour la décomposition de H₂O₂ avec $k = 0{,}050$ min⁻¹ et $[A]_0 = 0{,}10$ mol/L, la vitesse initiale vaut $v_0 = k [A]_0 = 0{,}0050$ mol/(L·min).
- **Unités.** k en s⁻¹ (ou min⁻¹) ; v en mol/(L·s) ✓.

## La loi de vitesse d'ordre 1 et le temps de demi-réaction

$$[A]\,(t) = [A]_0 \, e^{-kt} \qquad t_{1/2} = \frac{\ln 2}{k}$$

**Ce que cela représente.**

- **Données.** $[A]_0$ et la constante de vitesse $k$.
- **Résultat.** $[A]\,(t)$ à tout instant ; $t_{1/2} = \ln 2 / k = 0{,}693/k$.
- **Interprétation.** Avec $k = 0{,}050$ min⁻¹ : $t_{1/2} = 13{,}9$ min ; à $t = 20$ min, $[A] = 0{,}10 \times e^{-1{,}0} = 0{,}0368$ mol/L.

::: demonstration La solution de l'équation d'ordre 1 et t₁/₂
**Données.** Loi de vitesse $v = -\dfrac{d[A]}{dt} = k\,[A]$ (ordre 1), avec $[A]\,(0) = [A]_0$.

**On cherche.** $[A]\,(t)$ et $t_{1/2}$.

**Raisonnement.** Démonstration directe : on sépare les variables et on intègre.
**Étape 1, séparation des variables.** $-\dfrac{d[A]}{[A]} = k\,dt$.

:::: calcul Intégration de la loi d'ordre 1
- [4] On intègre de 0 à t : $\int_{[A]_0}^{[A]} -\dfrac{d[A]}{[A]} = \int_0^t k\,dt$.
- [3] Le membre de gauche vaut $-\ln\dfrac{[A]}{[A]_0} = \ln\dfrac{[A]_0}{[A]}$.
- [2] Le membre de droite vaut $k\,t$.
- [1] Donc $\ln\dfrac{[A]_0}{[A]} = k\,t$, soit $[A] = [A]_0 e^{-kt}$.
::::

**Étape 2, temps de demi-réaction.** On cherche $t_{1/2}$ tel que $[A]\,(t_{1/2}) = [A]_0/2$ : $\ln 2 = k\,t_{1/2}$, donc $t_{1/2} = \ln 2 / k$.

**Conclusion.** $[A]\,(t) = [A]_0 e^{-kt}$ et $t_{1/2} = \dfrac{\ln 2}{k} = \dfrac{0{,}693}{k}$ (k en min⁻¹ donne t₁/₂ en min).

**Source.** [Manon Leconte, *Cinétique : la loi de vitesse*, diaporama, ENS de Lyon](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/cinetique/diapo_Loi_vitesse.pdf)
:::

## La loi de Beer-Lambert (suivi spectrophotométrique)

$$A = \varepsilon \, l \, C$$

**Ce que cela représente.**

- **Données.** L'absorbance $A$ (sans unité), l'épaisseur $l$ de la cuve (cm), la concentration $C$ (mol/L).
- **Résultat.** $A = \varepsilon l C$ ; le produit $\varepsilon l$ est la pente de la droite $A = f(C)$.
- **Interprétation.** Si $A = 2{,}5$ pour $C = 0{,}050$ mol/L, alors $\varepsilon l = 2{,}5/0{,}050 = 50$ L/mol, et pour $C = 0{,}020$ mol/L, $A = 50 \times 0{,}020 = 1{,}0$.

![Droite de Beer-Lambert A = ε l C de pente 50 L/mol : points (0,050 mol/L ; A = 2,5) et (0,020 mol/L ; A = 1,0)](img/04-beer.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $v$ | vitesse volumique de réaction (mol/(L·s)) | 0,0050 mol/(L·min) au départ |
| $k$ | constante de vitesse (s⁻¹ ou min⁻¹) | 0,050 min⁻¹ pour H₂O₂ |
| $t_{1/2}$ | temps de demi-réaction (s ou min) | 13,9 min |
| $A$ | absorbance (sans unité) | 2,5 à 0,050 mol/L |
| $\varepsilon l$ | pente de Beer-Lambert (L/mol) | 50 L/mol |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ici, la vitesse volumique s'exprime en SI en $\text{mol}/(\text{m}^3\cdot\text{s})$ et la constante de vitesse $k$ en $\text{s}^{-1}$.

**Exemple — suivi spectrophotométrique du bain de rinçage de la cellule de palettisation (décomposition de H₂O₂).** La constante de vitesse mesurée vaut $k = 0{,}050\,\text{min}^{-1}$. On convertit **avant** de calculer : $k = 0{,}050/60 = 8{,}3 \times 10^{-4}\,\text{s}^{-1}$. Calcul : $t_{1/2} = \ln 2/k = 0{,}693/(8{,}3 \times 10^{-4}) = 8{,}3 \times 10^{2}\,\text{s}$. **Vérification** en minutes : $t_{1/2} = 0{,}693/0{,}050 = 13{,}9\ \text{min}$ et $13{,}9 \times 60 = 8{,}3 \times 10^{2}\,\text{s}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $v = \frac{1}{V}\frac{dx}{dt} = k[A]$ | $x$ en mol, $V$ en $\text{m}^3$ (SI), $t$ en s, $k$ en $\text{s}^{-1}$ | $\text{mol}/(\text{m}^3\cdot\text{s})$ ✓ |
| $[A]\,(t) = [A]_0\,e^{-kt}$ | $[A]$ en mol/L, $k$ en $\text{s}^{-1}$, $t$ en s | l'exposant $k\,t$ est sans unité ✓ |
| $t_{1/2} = \ln 2/k$ | $k$ en $\text{s}^{-1}$ | $1/\text{s}^{-1} = \text{s}$ ✓ |
| $A = \varepsilon\,l\,C$ | $A$ sans unité, $l$ en cm (cuve), $C$ en mol/L, $\varepsilon l$ en L/mol | produit sans unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $t_{1/2} = \ln 2/k$ exige $k$ en $\text{s}^{-1}$ pour obtenir des secondes. Une donnée arrivée en min⁻¹ se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : avancement x<br/>réactif limitant"] --> B["1re : cinétique<br/>v, k, t1/2"]
    C["1re ch3 : titrage<br/>réaction totale"] --> B
    B --> D["Suivi d'une réaction<br/>par spectrophotométrie"]
    B --> E["ch9 : régime RC<br/>constante de temps τ"]
```

En seconde, vous avez suivi une réaction par le **tableau d'avancement** ([cours de 2de](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md)). Ce chapitre donne la version « continue » — la concentration varie à chaque instant, et non plus seulement avant/après. Le titrage du [chapitre 03](03-acides-bases-ph-pka-titrage.md) reposait sur une réaction **totale et rapide** ; ici, on s'intéresse aux réactions qui mettent du temps.

Ce cours sert au chapitre [09](09-electricite-condensateur-rc.md) : la charge d'un condensateur suit la même forme exponentielle, avec une **constante de temps** τ à la place de $1/k$.

# Exemple travaillé

**Décomposition de l'eau oxygénée H₂O₂ catalysée**, suivie par spectrophotométrie. On donne $[A]_0 = 0{,}10$ mol/L et $k = 0{,}050$ min⁻¹.

1. Calculer le temps de demi-réaction $t_{1/2}$.
2. Calculer la concentration à $t = 20$ min et la vitesse à cet instant.
3. La cuve a $\varepsilon l = 50$ L/mol. Quelle absorbance mesure-t-on à $t = 20$ min ?

**Étape 1, le temps de demi-réaction.**

$$t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{0{,}050} = 13{,}86 \approx 13{,}9\ \text{min}$$

**Étape 2, la concentration à t = 20 min.**

$$[A]\,(20) = [A]_0 \, e^{-kt} = 0{,}10 \times e^{-0{,}050 \times 20} = 0{,}10 \times e^{-1{,}0} = 0{,}0368\ \text{mol/L}$$

**Étape 3, la vitesse à t = 20 min.** $v = k [A] = 0{,}050 \times 0{,}0368 = 1{,}84 \times 10^{-3}$ mol/(L·min). (Au départ : $v_0 = 0{,}0050$ mol/(L·min), soit 2,7 fois plus.)

**Étape 4, l'absorbance.**

$$A = \varepsilon l \, [A] = 50 \times 0{,}0368 = 1{,}84$$

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k, A0, epsl = 0.050, 0.10, 50.0
t12 = math.log(2) / k
A20 = A0 * math.exp(-k * 20)
v20 = k * A20
print("t1/2 = ln2/k =", fr(t12, 2), "min  (13,9 min)")
print("[A] (20 min) = 0,10 x e^-1,0 =", fr(A20, 4), "mol/L")
print("v(20 min) = k[A] =", fr(v20, 4), "mol/(L.min) ;  v0 =", fr(k * A0, 4),
      "mol/(L.min)")
print("A(20 min) = eps.l.[A] =", fr(epsl * A20, 2))
print("ln 2 =", fr(math.log(2), 3), " (t1/2 = ln2/k)")
```

![Courbe exacte de la concentration du réactif A : [A] = [A]₀ e^(−kt) avec k = 0,050 min⁻¹ et [A]₀ = 0,10 mol/L ; t₁/₂ = 13,9 min marqué à [A] = 0,050 mol/L ; point à t = 20 min, [A] = 0,0368 mol/L](img/04-courbe-decay.svg)

**Sur le graphe.**

- **Courbe.** La concentration décroît en exponentielle : elle est divisée par 2 tous les 13,9 min (t₁/₂ constant, propriété de l'ordre 1).
- **Lecture.** À $t = 20$ min, on lit $[A] = 0{,}0368$ mol/L ✓ (étape 2).
- **Interprétation.** Plus le temps passe, plus la réaction ralentit (v proportionnelle à [A]) : la courbe s'aplatit.

# Pièges classiques

> **Piège classique** : confondre $t_{1/2}$ et la durée totale de la réaction. Après $t_{1/2}$, il reste la moitié du réactif ; après $2 t_{1/2}$, le quart ; la réaction n'est jamais « finie » en théorie (ordre 1). **Détection** : $[A]\,(n\,t_{1/2}) = [A]_0 / 2^n$.

> **Piège n°2** : croire que $t_{1/2}$ dépend de $[A]_0$. Pour l'ordre 1, $t_{1/2} = \ln 2/k$ : il ne dépend **que de k**. Si un « t₁/₂ » change quand on change la concentration initiale, la réaction n'est pas d'ordre 1. **Détection** : mesurer t₁/₂ à deux concentrations initiales différentes.

> **Piège n°3** : mélanger les unités de temps pour k. Si $k = 0{,}050$ min⁻¹, alors $t$ doit être en **minutes** dans $e^{-kt}$ ; avec des secondes, on trouve $e^{-3}$ au lieu de $e^{-1}$. **Détection** : écrire l'unité de k et convertir t en conséquence (k en s⁻¹ ↔ t en s).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Temps de demi-réaction

**Difficulté : 1/5**

Une réaction d'ordre 1 a pour constante de vitesse $k = 0{,}10$ min⁻¹. Calculer son temps de demi-réaction $t_{1/2}$.

**Solution**

$$t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{0{,}10} = 6{,}93\ \text{min}$$

::: demonstration
**Données.** $k = 0{,}10$ min⁻¹.

**On cherche.** $t_{1/2}$.

**Raisonnement.** Démonstration directe : $t_{1/2} = \ln 2 / k$.

**Conclusion.** $t_{1/2} = 6{,}93$ min.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k = 0.10
print("t1/2 = ln2/k =", fr(math.log(2) / k, 2), "min  (6,93 min)")
```

## Exercice 2 — Concentration à un instant donné

**Difficulté : 2/5**

Pour la réaction de l'exemple ($k = 0{,}050$ min⁻¹, $[A]_0 = 0{,}10$ mol/L), calculer $[A]$ à $t = 10$ min.

**Solution**

$$[A]\,(10) = 0{,}10 \times e^{-0{,}050 \times 10} = 0{,}10 \times e^{-0{,}5} = 0{,}0607\ \text{mol/L}$$

Vérification : à $t = 10$ min < $t_{1/2} = 13{,}9$ min, il reste plus de la moitié de 0,10 mol/L : 0,0607 > 0,050 ✓.

::: demonstration
**Données.** $k = 0{,}050$ min⁻¹ ; $[A]_0 = 0{,}10$ mol/L ; $t = 10$ min.

**On cherche.** $[A]\,(10)$.

**Raisonnement.** Démonstration directe : $[A] = [A]_0 e^{-kt}$.

**Conclusion.** $[A]\,(10) = 0{,}0607$ mol/L.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k, A0, t = 0.050, 0.10, 10.0
A = A0 * math.exp(-k * t)
print("[A] (10 min) = 0,10 x e^(-0,5) =", fr(A, 4), "mol/L  (0,0607 mol/L)")
```

## Exercice 3 — Vitesse initiale et à t₁/₂

**Difficulté : 3/5**

Pour $k = 0{,}050$ min⁻¹ et $[A]_0 = 0{,}10$ mol/L : calculer la vitesse $v_0$ à $t = 0$, puis la vitesse à $t = t_{1/2}$.

**Solution**

$$v_0 = k [A]_0 = 0{,}050 \times 0{,}10 = 5{,}0 \times 10^{-3}\ \text{mol/(L·min)}$$

À $t = t_{1/2} = 13{,}9$ min, $[A] = [A]_0/2$, donc :

$$v(t_{1/2}) = k \times \frac{[A]_0}{2} = \frac{v_0}{2} = 2{,}5 \times 10^{-3}\ \text{mol/(L·min)}$$

La vitesse est divisée par 2 quand la concentration l'est : c'est la définition de l'ordre 1.

::: demonstration
**Données.** $k = 0{,}050$ min⁻¹ ; $[A]_0 = 0{,}10$ mol/L.

**On cherche.** $v_0$ et $v(t_{1/2})$.

**Raisonnement.** Démonstration directe : $v = k[A]$ ; à $t_{1/2}$, $[A] = [A]_0/2$.

**Conclusion.** $v_0 = 5{,}0 \times 10^{-3}$ mol/(L·min) ; $v(t_{1/2}) = 2{,}5 \times 10^{-3}$ mol/(L·min) = $v_0/2$.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k, A0 = 0.050, 0.10
v0 = k * A0
print("v0 = k.[A]0 =", fr(v0, 4), "mol/(L.min)")
print("v(t1/2) = v0/2 =", fr(v0 / 2, 4), "mol/(L.min)")
```

## Exercice 4 — Constante de vitesse à partir de deux mesures

**Difficulté : 3/5**

On mesure $[A]_0 = 0{,}10$ mol/L à $t = 0$ et $[A] = 0{,}025$ mol/L à $t = 20$ min. En déduire la constante de vitesse $k$ (ordre 1), puis $t_{1/2}$.

**Solution**

De $[A] = [A]_0 e^{-kt}$ : $\ln\dfrac{[A]_0}{[A]} = kt$, donc

$$k = \frac{1}{t}\ln\frac{[A]_0}{[A]} = \frac{1}{20}\ln\frac{0{,}10}{0{,}025} = \frac{\ln 4}{20} = \frac{1{,}386}{20} = 0{,}0693\ \text{min}^{-1}$$

$$t_{1/2} = \frac{0{,}693}{0{,}0693} = 10{,}0\ \text{min}$$

Vérification : en 20 min = 2 t₁/₂, la concentration est divisée par 4 : 0,10/4 = 0,025 ✓.

::: demonstration
**Données.** $[A]_0 = 0{,}10$ mol/L ; $[A]\,(20) = 0{,}025$ mol/L.

**On cherche.** $k$ et $t_{1/2}$.

**Raisonnement.** Démonstration directe : linéarisation de la loi d'ordre 1, $\ln([A]_0/[A]) = kt$.

**Conclusion.** $k = 0{,}0693$ min⁻¹ ; $t_{1/2} = 10{,}0$ min.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

A0, A, t = 0.10, 0.025, 20.0
k = math.log(A0 / A) / t
print("k = ln(0,10/0,025)/20 = ln4/20 =", fr(k, 4), "min^-1  (0,0693 min^-1)")
print("t1/2 = ln2/k =", fr(math.log(2) / k, 1), "min  (10,0 min)")
```

## Exercice 5 — Suivi spectrophotométrique (Beer-Lambert)

**Difficulté : 4/5**

Lors d'un suivi spectrophotométrique, on mesure une absorbance $A = 2{,}5$ pour une concentration $C = 0{,}050$ mol/L.

1. En déduire le produit $\varepsilon l$.
2. Quelle absorbance mesurerait-on pour $C = 0{,}020$ mol/L ?
3. À $t = 20$ min de l'exemple travaillé, l'absorbance vaut 1,84 : en déduire la concentration restante.

**Solution**

1. $\varepsilon l = A/C = 2{,}5/0{,}050 = 50$ L/mol.
2. $A = \varepsilon l \, C = 50 \times 0{,}020 = 1{,}0$.
3. $C = A/(\varepsilon l) = 1{,}84/50 = 0{,}0368$ mol/L ✓ (on retrouve l'étape 2 de l'exemple).

::: demonstration
**Données.** $A = 2{,}5$ à $C = 0{,}050$ mol/L ; loi de Beer-Lambert $A = \varepsilon l C$.

**On cherche.** $\varepsilon l$, puis $A(0{,}020)$ et $C(1{,}84)$.

**Raisonnement.** Démonstration directe : proportionnalité, $\varepsilon l = A/C$.

**Conclusion.** $\varepsilon l = 50$ L/mol ; $A = 1{,}0$ pour 0,020 mol/L ; $C = 0{,}0368$ mol/L pour A = 1,84.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

epsl = 2.5 / 0.050
print("eps.l = A/C =", fr(epsl, 1), "L/mol")
print("A(0,020 mol/L) =", fr(epsl * 0.020, 1))
print("C(A=1,84) = 1,84/50 =", fr(1.84 / epsl, 4), "mol/L")
```

## Exercice 6 — Effet de la température et du catalyseur

**Difficulté : 4/5**

La constante de vitesse d'une réaction vaut $k = 0{,}10$ min⁻¹ à 20 °C. À 40 °C, elle double : $k' = 0{,}20$ min⁻¹.

1. Calculer $t_{1/2}$ à 20 °C puis à 40 °C.
2. Un catalyseur est ajouté à 20 °C : il abaisse l'énergie d'activation et multiplie k par 4. Calculer le nouveau $t_{1/2}$.
3. Le catalyseur change-t-il la quantité de produit formé au bout de 30 min ? Et à la fin de la réaction ? Justifier.

**Solution**

1. $t_{1/2} = \ln 2 / 0{,}10 = 6{,}93$ min à 20 °C ; $t_{1/2}' = \ln 2 / 0{,}20 = 3{,}47$ min à 40 °C (divisé par 2 quand k double).
2. Avec catalyseur à 20 °C : $k'' = 4 \times 0{,}10 = 0{,}40$ min⁻¹, donc $t_{1/2}'' = 0{,}693/0{,}40 = 1{,}73$ min.
3. À 30 min, un peu : sans catalyseur, il reste $e^{-3} = 5\ \%$ du réactif ; avec lui, il ne reste presque rien. Mais **la quantité finale est la même** : le catalyseur accélère la réaction, il ne change pas l'équation bilan.

::: demonstration
**Données.** $k = 0{,}10$ min⁻¹ ; $k' = 0{,}20$ min⁻¹ ; $k'' = 0{,}40$ min⁻¹.

**On cherche.** Les trois $t_{1/2}$ et l'effet du catalyseur sur le bilan.

**Raisonnement.** Démonstration directe : $t_{1/2} = \ln 2/k$ ; le catalyseur n'apparaît pas dans l'équation bilan.

**Conclusion.** $t_{1/2} = 6{,}93$ min, $3{,}47$ min, $1{,}73$ min ; le catalyseur ne change pas la quantité finale de produit.
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

for nom, k in [("20 °C", 0.10), ("40 °C", 0.20), ("20 °C + catalyseur", 0.40)]:
    print(nom, ": k =", k, "min^-1 -> t1/2 =", fr(math.log(2) / k, 2), "min")
```

## Exercice 7 — Régler le temps de séjour de la colle sur le convoyeur (exercice pivot : cinétique en atelier)

**Difficulté : 5/5**

Dans la cellule de palettisation, une colle est déposée sur les caisses avant leur palettisation. La prise de la colle suit une réaction d'ordre 1 de constante $k = 0{,}10$ min⁻¹. Le fabricant exige que la colle soit prise à au moins 70 % au moment où le robot à ventouses saisit la caisse.

![1. Le convoyeur de 25 m à 1,2 m/min avec les caisses encolées. 2. Le poste de collage (k = 0,10 min⁻¹) et le calcul : t₁/₂ = 6,93 min, séjour 3×t₁/₂ = 20,8 min, [A]/[A]₀ = e^(−2,08) = 0,125 soit 87,5 % de prise ; 25 m / 1,2 m/min = 20,8 min](img/04-pivot-colle.svg)

**Rappel.** Le temps de séjour d'une caisse sur un convoyeur se calcule par $t = d/v$ (mouvement uniforme : [mouvement et vitesse, cours de 2de](../physique-chimie-seconde/07-mouvement-referentiels-vitesse.md)). Pour une réaction d'ordre 1, $[A]\,(t) = [A]_0 e^{-kt}$ (ce chapitre) : la fraction « prise » vaut $1 - [A]/[A]_0$.

1. Calculer le temps de demi-réaction $t_{1/2}$ de la prise de colle.
2. On décide d'attendre $3 \times t_{1/2}$ sur le convoyeur. Quelle fraction de colle est prise ?
3. Le convoyeur fait 25 m et avance à 1,2 m/min. Quel est le temps de séjour ? La caisse atteint-elle les 70 % exigés ?

**Solution**

1. **Temps de demi-réaction.**

$$t_{1/2} = \frac{\ln 2}{k} = \frac{0{,}693}{0{,}10} = 6{,}93\ \text{min}$$

2. **Temps de séjour et fraction prise.** Le convoyeur fait $d = 25$ m à $v = 1{,}2$ m/min, donc

$$t = \frac{d}{v} = \frac{25}{1{,}2} = 20{,}8\ \text{min} = 3{,}00 \times t_{1/2}$$

   Il reste alors $[A]/[A]_0 = e^{-kt} = e^{-0{,}10 \times 20{,}8} = e^{-2{,}08} = 0{,}125$ de colle non prise, soit la fraction prise :

$$1 - 0{,}125 = 0{,}875 = 87{,}5\ \%$$

   (Autre chemin : après $n$ temps de demi-réaction, il reste $1/2^n$ ; ici $n = 3$, donc il reste 1/8 et 87,5 % est pris.)

3. **Décision.** $87{,}5\ \% > 70\ \%$ ✓ : **le réglage convient**, la caisse arrive à 87,5 % de prise au robot à ventouses.

::: demonstration
**Données.** $k = 0{,}10$ min⁻¹ ; seuil 70 % ; convoyeur $d = 25$ m à $v = 1{,}2$ m/min.

**On cherche.** $t_{1/2}$, la fraction prise après le séjour, et la décision.

**Raisonnement.** Démonstration directe : $t_{1/2} = \ln2/k$ ; $t = d/v$ ; fraction prise $= 1 - e^{-kt}$.
**Étape 1.** $t_{1/2} = 6{,}93$ min.
**Étape 2.** $t = 25/1{,}2 = 20{,}8$ min $= 3 t_{1/2}$ ; fraction prise $= 1 - e^{-2{,}08} = 0{,}875$.
**Étape 3, décision.** 87,5 % > 70 % : le convoyeur convient.

**Conclusion.** $t_{1/2} = 6{,}93$ min ; séjour 20,8 min ; 87,5 % de prise ; réglage validé. Unités : min, % ✓.

**Source.** [Manon Leconte, *Cinétique : la loi de vitesse*, diaporama, ENS de Lyon](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/cinetique/diapo_Loi_vitesse.pdf)
:::

```python run
import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

k, d, v = 0.10, 25.0, 1.2
t12 = math.log(2) / k
t = d / v
prise = 1 - math.exp(-k * t)
print("t1/2 = ln2/k =", fr(t12, 2), "min  (6,93 min)")
print("sejour t = d/v = 25/1,2 =", fr(t, 1), "min =", fr(t / t12, 2), "x t1/2")
print("fraction prise = 1 - e^(-k.t) =", fr(prise * 100, 1),
      "%  (87,5 %) > 70 % -> OK")
```

**Sur le schéma.**

- **Interprétation.** Le convoyeur de 25 m à 1,2 m/min impose un temps de séjour de 20,8 min ≈ 3 t₁/₂. La colle est alors prise à 87,5 %, au-dessus des 70 % exigés : le poste de collage est bien réglé.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que mesure la vitesse volumique d'une réaction ?
2. Que reste-t-il du réactif après deux temps de demi-réaction ?
3. Pour $k = 0{,}10\,\text{min}^{-1}$, combien vaut $t_{1/2}$ ?
4. Citez deux moyens d'accélérer une réaction.
5. L'absorbance est divisée par 2. Que devient la concentration ?

**Solution**

1. La quantité de matière qui réagit, par litre et par seconde. À revoir : [Une réaction ne se fait pas en un éclair](#une-reaction-ne-se-fait-pas-en-un-eclair).
2. Le quart. À revoir : [Pièges classiques](#pieges-classiques).
3. $0{,}693/0{,}10 = 6{,}93\,\text{min}$. À revoir : [Exercice 1 — Temps de demi-réaction](#exercice-1-temps-de-demi-reaction).
4. Chauffer, ou ajouter un catalyseur. À revoir : [Deux leviers pour accélérer : température et catalyseur](#deux-leviers-pour-accelerer-temperature-et-catalyseur).
5. Elle est divisée par 2 : les deux sont proportionnelles. À revoir : [Suivre la réaction par spectrophotométrie](#suivre-la-reaction-par-spectrophotometrie).

## L'essentiel

- Vitesse volumique de réaction :
  - $\boldsymbol{v = \dfrac{1}{V}\dfrac{dx}{dt}}$
- Réaction d'ordre 1 : $v = k[A]$, donc la concentration décroît en exponentielle :
  - $\boldsymbol{[A]\,(t) = [A]_0\, e^{-kt}}$
- Temps de demi-réaction (indépendant de $[A]_0$ pour l'ordre 1) :
  - $\boldsymbol{t_{1/2} = \dfrac{\ln 2}{k} = \dfrac{0{,}693}{k}}$
- Deux leviers : la température et le catalyseur augmentent $k$ (le catalyseur ne change pas le bilan).
- Suivi spectrophotométrique :
  - $\boldsymbol{A = \varepsilon\, l\, C}$
- Image mentale : la courbe exponentielle qui s'aplatit, coupée en deux à chaque t₁/₂.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Temps de demi-réaction (ordre 1) | $t_{1/2} = \ln 2 / k$ | Les formules, exercice 1 |
| Concentration à l'instant t | $[A] = [A]_0 e^{-kt}$ | Exemple, exercice 2 |
| Vitesse à l'instant t | $v = k [A]$ | Exercice 3 |
| k à partir de deux mesures | $k = \ln([A]_0/[A])/t$ | Exercice 4 |
| Absorbance d'une solution | $A = \varepsilon l C$ | Exercice 5 |
| Effet température / catalyseur | k augmente, t₁/₂ diminue | Exercice 6 |
| Temps de séjour d'un convoyeur | $t = d/v$ | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : vitesse volumique, loi de vitesse d'ordre 1, temps de demi-réaction et catalyse.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/43/2/spe635_annexe_1063432.pdf) : absorbance et loi de Beer-Lambert.
- [Manon Leconte, *Cinétique : la loi de vitesse*, diaporama, ENS de Lyon](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/cinetique/diapo_Loi_vitesse.pdf) : loi de vitesse et temps de demi-réaction.
- [Manon Leconte, *Dosages*, chimie analytique, ENS de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/analyse/dosages.pdf) : emploi de la loi de Beer-Lambert pour un dosage.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — cinétique chimique, vitesse de réaction et temps de demi-réaction, première](https://www.youtube.com/results?search_query=cin%C3%A9tique+chimique+vitesse+de+r%C3%A9action+temps+de+demi-r%C3%A9action+premi%C3%A8re)
- [YouTube — loi de Beer-Lambert et suivi spectrophotométrique](https://www.youtube.com/results?search_query=loi+de+Beer-Lambert+absorbance+spectrophotom%C3%A9trie+cours)
- [Avancement et réactif limitant — cours de 2de](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md)
