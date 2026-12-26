---
id: Timmy-IND-SER-CHAL-005
titre: Simuler la chaleur dans une pièce, case par case
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, équation de la chaleur, différences finies, simulation, diffusivité, nombre de biot]
metiers: [Énergie, Conception mécanique et calcul, Méthodes]
ordre: 5
resume: Une plaque sort du four. Quand pourra-t-on la toucher ? Selon le modèle choisi, un calcul répond deux secondes ou une demi-heure. Ce cours montre d'où vient l'équation de la chaleur, comment la résoudre avec un tableau de cases et une simple moyenne, comment choisir le bon modèle, et pourquoi une simulation peut exploser sans aucune faute de frappe.
---

> **Fil rouge 5 (signaux, énergie et robots)** · **Vient de** : [chaleur et transferts thermiques](../../physique/fil-6-thermique/chaleur-transferts.md) (physique), [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) (mathématiques) · **Sert à** : [jumeau numérique](../fil-3-acquisition-et-integration/jumeau-numerique.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, ressource R6.02 « Mathématiques Appliquées et Outils Scientifiques » : initiation aux équations aux dérivées partielles (EDP) linéaires et « Initiation aux calculs numériques »

**À la fin de ce cours, vous saurez :**

- estimer un temps de chauffe de tête (exercices 1 et 2) ;
- choisir entre un modèle à une température et un modèle détaillé (exercice 3) ;
- prévoir l'effet d'une épaisseur ou d'une durée (exercices 4 et 5) ;
- découper une pièce en cases et estimer le coût du calcul (exercice 6) ;
- choisir un pas de temps qui n'explose pas (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une rumeur dans une file d'attente

Des personnes attendent en file. La première connaît une nouvelle. À chaque minute, chacun parle seulement à ses deux voisins. La nouvelle avance, vite au début, puis de plus en plus lentement.

La chaleur se propage pareil. Chaque tranche de matière n'échange qu'avec ses voisines. Elle se rapproche de leur **moyenne**.

::: facile
Chacun parle à ses 2 voisins.
La nouvelle avance pas à pas.
La chaleur fait pareil dans le métal.
:::

## Une pièce coupée en cases

![Une barre coupée en cases, chaude à gauche ; la chaleur passe d'une case à sa voisine](img/chal-cases.svg)

**Sur le schéma.**

- **Cases.** On suppose la température uniforme dans chacune.
- **Flèches.** La chaleur va du chaud vers le froid.
- **Interprétation.** Une case se réchauffe si elle reçoit plus qu'elle ne donne. Au milieu d'une pente régulière, elle reçoit autant qu'elle donne : rien ne change.

::: facile
On coupe la pièce en petites cases.
Chaque case a une seule température.
On calcule ce qui entre et ce qui sort.
:::

## Deux fois plus épais, quatre fois plus long

Une plaque de 1 cm d'acier s'égalise en quelques secondes. Un bloc de 10 cm, dix fois plus épais, prend **cent fois** plus de temps.

Le temps suit le **carré** de la distance. Les cuisiniers le savent : deux petits rôtis cuisent plus vite qu'un gros.

::: facile
Épaisseur × 2 : temps × 4.
Épaisseur × 10 : temps × 100.
Le temps suit le carré.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Conductivité $\lambda$ | facilité à laisser passer la chaleur | acier : 50 W/(m·K) |
| Diffusivité $D$ | vitesse à laquelle la température s'égalise | acier : $1{,}3 \cdot 10^{-5}$ m²/s |
| Condition aux bords | ce que l'on impose à la surface | un air à 20 °C |
| Coefficient d'échange $h$ | facilité à passer de la surface à l'air | 20 W/(m²·K) |
| Nombre de Biot | difficulté à traverser la pièce, comparée à la difficulté de sortir | 0,002 |
| Pas | taille d'une case, ou durée d'une étape | 1 cm, 3 s |

::: facile
Conductivité : la chaleur passe bien ou mal.
Diffusivité : la température s'égalise vite ou non.
Pas : la taille d'une case.
:::

# Les règles et les outils

## L'équation de la chaleur

La température $T$ dépend de la place $x$ et du temps $t$. On note $\dfrac{\partial T}{\partial t}$ sa variation dans le temps, à une place fixée. L'équation dit :

$$\frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2}$$

::: demonstration Le bilan d'une tranche

**Données.** Une tranche de surface $S$ et d'épaisseur $\mathrm{d}x$. La matière a une masse volumique $\rho$, une capacité thermique $c$ et une conductivité $\lambda$. La loi de Fourier donne la puissance qui traverse une section : $\Phi = -\lambda S\,\dfrac{\partial T}{\partial x}$.

**On cherche.** L'équation que suit $T$.

**Raisonnement.** Démonstration directe : ce qui entre, moins ce qui sort, réchauffe la tranche.

:::: calcul Écrire le bilan
- [3] Puissance gardée : $\Phi(x) - \Phi(x + \mathrm{d}x) = -\dfrac{\partial \Phi}{\partial x}\,\mathrm{d}x = \lambda S\,\dfrac{\partial^2 T}{\partial x^2}\,\mathrm{d}x$.
- [3] Cette puissance réchauffe la masse $\rho S\,\mathrm{d}x$ : elle vaut aussi $\rho S\,\mathrm{d}x\,c\,\dfrac{\partial T}{\partial t}$.
- [4] On égalise, puis on divise par $\rho\,c\,S\,\mathrm{d}x$. On pose $D = \dfrac{\lambda}{\rho\,c}$.
- [1] On obtient :

  $$\frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2}$$

::::

**Conclusion.** Une bosse de température s'aplatit, un creux se remplit. $D$ est en m²/s : on en tire l'ordre de grandeur d'un temps, $L^2/D$, en secondes.

**Source.** [J. Lienhard, Institut de technologie du Massachusetts (MIT), *A Heat Transfer Textbook*](https://ahtt.mit.edu/)

:::

## La même équation, avec des cases

On coupe la pièce en cases de largeur $\Delta x$, et le temps en étapes $\Delta t$. La nouvelle température d'une case dépend d'elle et de ses deux voisines :

- $T_i^{\text{nouveau}} = r\,T_{i-1} + (1 - 2r)\,T_i + r\,T_{i+1}$ ;
- $r = \dfrac{D\,\Delta t}{\Delta x^2}$, un nombre sans unité.

C'est une **moyenne pondérée** des trois cases. Elle reste raisonnable tant que $r \leq \tfrac{1}{2}$. L'exercice 7 montre ce qui arrive au-delà.

## Le bon modèle : le nombre de Biot

Avant de découper, on se demande si c'est utile. On compare deux difficultés, avec la demi-épaisseur $e$ :

- $\text{Bi} = \dfrac{h\,e}{\lambda}$ ;
- si $\text{Bi} < 0{,}1$, la pièce a presque **une seule température**. Une équation différentielle suffit, avec la constante de temps $\tau = \dfrac{\rho\,c\,e}{h}$ ;
- sinon, le cœur et la peau diffèrent : on découpe.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaleur et transferts<br/>(BAC+1)"] --> C["Simuler la chaleur<br/>(BAC+3)"]
    B["Équations différentielles<br/>(BAC+2)"] --> C
    C --> D["Jumeau numérique<br/>(BAC+5)"]
```

# Exemple travaillé

**Une plaque sort de l'étuve.** De l'acier, 10 mm d'épaisseur, à 80 °C. L'air est à 20 °C, avec $h = 20$ W/(m²·K). Un opérateur doit la prendre en main à 30 °C.

**Étape 1, un premier calcul, faux.** On suppose que la surface passe tout de suite à 20 °C. L'équation donne 30 °C à cœur en **2 secondes** environ. Personne ne prendrait cette plaque à la main 2 secondes après l'étuve.

**Étape 2, le nombre de Biot.** $\text{Bi} = \dfrac{20 \times 0{,}005}{50} = 0{,}002$. La chaleur traverse l'acier sans effort. Elle a du mal à passer dans l'air.

**Étape 3, le bon modèle.** Une seule température, et $\tau = \dfrac{7\,800 \times 480 \times 0{,}005}{20} = 936$ s.

**Étape 4, le temps d'attente.** L'écart passe de 60 à 10 °C : $t = 936 \times \ln 6 \approx 1\,677$ s, soit **28 minutes**.

**Étape 5, gagner du temps.** Un ventilateur multiplie $h$ par trois : on tombe à 9 minutes. Un acier plus conducteur ne changerait rien.

![Refroidissement de la plaque : le modèle faux tombe en 2 secondes, le bon modèle prend 28 minutes](img/chal-plaque.svg)

**Sur le graphe.**

- **Ligne rouge.** Le modèle faux : une chute immédiate.
- **Courbe bleue.** Le bon modèle, avec l'air.
- **Courbe verte.** Avec un ventilateur.
- **Interprétation.** L'équation était juste dans les deux cas. La condition au bord était fausse.

```python run
from math import log

RHO, HEAT, CONDUCTIVITY = 7800, 480, 50
HALF = 0.005


def biot(h):
    return h * HALF / CONDUCTIVITY


def cooling_time(h, start=80, air=20, end=30):
    tau = RHO * HEAT * HALF / h
    return tau * log((start - air) / (end - air))


def simulate(h, minutes, dt=1.0):
    """One temperature for the whole plate, step by step."""
    t = 80.0
    for _ in range(int(60 * minutes / dt)):
        t -= dt * h * (t - 20) / (RHO * HEAT * HALF)
    return t


for name, h in (("air calme", 20), ("ventilateur", 60)):
    minutes = cooling_time(h) / 60
    print(f"{name} : Bi = {biot(h):.3f}, attendre"
          f" {minutes:.0f} min,".replace(".", ","),
          f"simulation {simulate(h, minutes):.1f} °C"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : imposer la température de l'air à la surface. **Copie fautive :** « L'air est à 20 °C, donc la surface aussi. » **Diagnostic :** l'air échange mal, la surface reste chaude. **Correction :** calculer le nombre de Biot, et garder $h$ dans le modèle.

> **Piège n°2** : doubler le temps quand l'épaisseur double. **Copie fautive :** « Ce plastique refroidit en 8 s pour 2 mm, donc en 16 s pour 4 mm. » **Diagnostic :** à l'intérieur, le temps suit le carré. **Correction :** 32 s.

> **Piège n°3** : confondre conductivité et diffusivité. **Copie fautive :** « L'aluminium est froid, car il est à 15 °C. » **Diagnostic :** il est à la même température que le bois. Il prend la chaleur de la main plus vite. **Correction :** mesurer avec un thermomètre.

> **Piège n°4** : affiner les cases sans toucher au temps. **Copie fautive :** « Je divise $\Delta x$ par 2 pour être plus précis. » **Diagnostic :** $r$ est multiplié par 4, et la simulation explose. **Correction :** diviser $\Delta t$ par 4.

> **Piège n°5** : croire une belle image. **Copie fautive :** « Les couleurs sont lisses, donc c'est juste. » **Diagnostic :** une condition fausse donne une image tout aussi belle. **Correction :** comparer avec un calcul de tête et avec une mesure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Diffusivités : acier $1{,}3 \cdot 10^{-5}$ m²/s, béton $7 \cdot 10^{-7}$ m²/s.

## Exercice 1 — Calcul de tête

**Difficulté : 1/5**

**Énoncé.** L'ordre de grandeur du temps est $L^2/D$. Estimez-le pour :

1. 1 cm d'acier ;
2. 10 cm d'acier ;
3. 20 cm de béton.

**Solution**

1. **8 s.** $10^{-4}/(1{,}3 \cdot 10^{-5})$.
2. **13 min.** Cent fois plus.
3. **16 h.** $0{,}04/(7 \cdot 10^{-7}) \approx 57\,000$ s. Un mur épais lisse la chaleur du jour et de la nuit.

## Exercice 2 — Deux pas à la main

**Difficulté : 2/5**

**Énoncé.** Cinq cases sont à 0, 0, 100, 0, 0 °C. On prend $r = 0{,}25$. Les deux cases du bord restent à 0.

1. Calculez les températures après une étape.
2. Et après deux étapes.
3. La somme a-t-elle changé ?

**Solution**

1. **0 ; 25 ; 50 ; 25 ; 0.** La case du milieu garde la moitié, chaque voisine reçoit un quart.
2. **0 ; 25 ; 37,5 ; 25 ; 0.** Pour la deuxième case : $0{,}25 \times 0 + 0{,}5 \times 25 + 0{,}25 \times 50 = 25$.
3. **Pas à la première étape, puis oui : 87,5 au lieu de 100.** Les bords maintenus à 0 absorbent la chaleur.

## Exercice 3 — Faut-il découper ?

**Difficulté : 3/5**

**Énoncé.** Calculez le nombre de Biot, puis choisissez le modèle.

1. Une tôle d'acier de 4 mm dans l'air, $h = 20$.
2. Un bloc d'acier de 10 cm trempé dans l'eau, $h = 5\,000$.
3. Une plaque de plastique de 10 mm dans l'air, avec $\lambda = 0{,}2$ W/(m·K).

**Solution**

1. **0,0008 : une seule température.**
2. **5 : on découpe.** La peau est froide quand le cœur est encore rouge. Cet écart crée des contraintes, et parfois des fissures.
3. **0,5 : on découpe.** Le même air, une épaisseur modeste, et pourtant le plastique traîne.

## Exercice 4 — Le prix d'un millimètre

**Difficulté : 3/5**

**Énoncé.** Une pièce en plastique moulée de 2 mm refroidit en 8 s dans son moule. Ce temps suit le carré de l'épaisseur. Le reste du cycle dure 12 s.

1. Combien de temps faut-il pour 3 mm ? Pour 4 mm ?
2. Que devient la production par heure ?
3. Un concepteur veut une pièce plus rigide. Que lui proposez-vous ?

**Solution**

1. **18 s, puis 32 s.** $8 \times (3/2)^2$ et $8 \times 2^2$.
2. **De 180 à 120, puis 82 pièces.** Le cycle passe de 20 à 30, puis à 44 s.
3. **Des nervures fines.** Elles rigidifient sans ajouter d'épaisseur. Un seul millimètre coûte ici un tiers de la production.

## Exercice 5 — La vague de chaleur dans un mur

**Difficulté : 4/5**

**Énoncé.** La température extérieure varie chaque jour comme une sinusoïde de période $P$. Dans un mur épais, l'amplitude est divisée par $e \approx 2{,}7$ à chaque distance $\delta = \sqrt{D P/\pi}$, et la vague prend un retard $\dfrac{x}{\delta} \cdot \dfrac{P}{2\pi}$.

1. Calculez $\delta$ pour le béton et une période d'un jour.
2. Dehors, l'écart est de ±10 °C. Que reste-t-il à 20 cm ?
3. Avec quel retard ? Qu'en tirer pour une maison ?
4. Refaites le calcul de $\delta$ pour une période d'un an.

**Solution**

1. **14 cm.** $\sqrt{7 \cdot 10^{-7} \times 86\,400/\pi} \approx 0{,}139$ m.
2. **±2,4 °C.** $e^{-0{,}2/0{,}139} \approx 0{,}24$.
3. **5 h 30 environ.** La chaleur de 16 h arrive vers 21 h 30. On ouvre alors les fenêtres.
4. **2,7 m.** Voilà pourquoi une cave profonde garde la même température toute l'année.

![Température dehors et à 20 cm dans le béton ; la vague est quatre fois plus petite et en retard de 5 h 30](img/chal-ex-mur.svg)

**Sur le graphe.**

- **Courbe orange.** Dehors.
- **Courbe bleue.** À 20 cm dans le mur.
- **Interprétation.** Le mur fait deux choses à la fois : il réduit, et il retarde.

## Exercice 6 — La facture du détail

**Difficulté : 4/5**

**Énoncé.** Une simulation à une dimension utilise 100 cases et $r = 0{,}5$. On divise $\Delta x$ par deux.

1. Combien de cases ? Combien d'étapes de temps en plus ?
2. Par combien le calcul est-il multiplié ?
3. Même question pour une pièce en trois dimensions.
4. Le calcul en trois dimensions durait 10 min. Que proposez-vous ?

**Solution**

1. **200 cases, et quatre fois plus d'étapes.** $\Delta t$ suit $\Delta x^2$.
2. **Par 8.**
3. **Par 32.** Huit fois plus de cases, quatre fois plus d'étapes.
4. **Il durerait 5 h 20.** On affine seulement près des bords, là où la température change vite. On utilise la symétrie : un quart de la pièce suffit souvent. Une méthode dite implicite permet aussi de grands pas de temps.

## Exercice 7 — La simulation qui explose (exercice pivot : moyenne pondérée)

**Difficulté : 5/5**

**Énoncé.** On simule une barre d'acier de 10 cm, coupée en cases de 1 cm. L'extrémité gauche passe à 100 °C, la droite reste à 0 °C.

**Rappel.** Le cours [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) définit la moyenne pondérée. Quand les poids sont positifs et de somme 1, elle reste entre la plus petite et la plus grande valeur.

1. Quel est le plus grand pas de temps avec $r = 0{,}5$ ?
2. Démontrez que la simulation reste alors entre 0 et 100 °C.
3. Avec $r = 0{,}6$, on part de cases alternées : +1, −1, +1, −1… Que devient ce motif à chaque étape ?
4. Que conseillez-vous à une personne qui voit −4 000 °C sur son écran ?

**Solution**

1. **3,8 s.** $\Delta t = \dfrac{0{,}5 \times 10^{-4}}{1{,}3 \cdot 10^{-5}} \approx 3{,}85$ s.

2. **On regarde les poids.**

::: demonstration

**Données.** $T_i^{\text{nouveau}} = r\,T_{i-1} + (1 - 2r)\,T_i + r\,T_{i+1}$, avec $0 < r \leq \tfrac{1}{2}$. Toutes les températures de départ et des bords sont entre $m$ et $M$.

**On cherche.** À montrer que cela reste vrai à chaque étape.

**Raisonnement.** Démonstration par récurrence : on suppose les températures entre $m$ et $M$ à une étape, et l'on passe à la suivante.

:::: calcul Encadrer une moyenne
- [3] Les poids sont $r$, $1 - 2r$ et $r$. Leur somme vaut 1, et tous sont positifs ou nuls, car $r \leq \tfrac{1}{2}$.
- [3] Chaque voisine est au plus $M$ : $T_i^{\text{nouveau}} \leq r M + (1 - 2r) M + r M = M$.
- [4] De même, chaque voisine est au moins $m$. La propriété passe donc à l'étape suivante, et elle est vraie au départ.
- [1] À toute étape :

  $$m \leq T_i \leq M$$

::::

**Conclusion.** Les températures restent entre 0 et 100 °C. Si $r$ dépasse $\tfrac{1}{2}$, le poids du milieu devient **négatif** : ce n'est plus une moyenne, et rien ne la retient.

:::

3. **Il est multiplié par −1,4.** Une case +1 a deux voisines à −1 : $-0{,}6 + (1 - 1{,}2) - 0{,}6 = -1{,}4$. En trente étapes, une erreur d'un millième devient 24. La plus petite erreur d'arrondi suffit.

4. **Calculer $r$ avant de chercher une faute.** Si $r > 0{,}5$, on réduit $\Delta t$. Des valeurs qui changent de signe d'une case à l'autre sont la signature de ce défaut.

![Barre simulée après 24 étapes ; courbe lisse avec r = 0,45, dents de scie avec r = 0,55](img/chal-ex-stabilite.svg)

**Sur le graphe.**

- **Courbe bleue.** $r = 0{,}45$ : une descente régulière.
- **Courbe rouge.** $r = 0{,}55$ : des dents de scie qui grandissent.
- **Interprétation.** Les deux programmes sont identiques. Un seul nombre les sépare.

```python run
def simulate(r, steps, cells=11):
    """Left end at 100 degrees, right end at 0."""
    bar = [100.0] + [0.0] * (cells - 1)
    for _ in range(steps):
        inside = [r * a + (1 - 2 * r) * b + r * c
                  for a, b, c in zip(bar, bar[1:], bar[2:])]
        bar = [100.0] + inside + [0.0]
    return bar


STEP = 0.01 ** 2 / 1.3e-5
for r in (0.25, 0.50, 0.55, 0.60):
    bar = simulate(r, 100)
    low, high = min(bar), max(bar)
    print(f"r = {r:.2f}, étape de {r * STEP:.1f} s :"
          f" entre {low:.0f} et {high:.0f} °C".replace(".", ","))
middle = simulate(0.5, 2000)[5]
print(f"au milieu, à la fin : {middle:.0f} °C")
```

**Ce que cela représente.**

- **Données.** La diffusivité et la taille des cases.
- **Méthode.** On calcule $r = D\,\Delta t/\Delta x^2$, puis on compare à un demi.
- **Résultat.** $\Delta t \approx 3{,}8$ s au plus, pour des cases de 1 cm.
- **Interprétation.** Pendant une étape, la chaleur ne doit pas avoir le temps de sauter une case.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Avec quoi une tranche de matière échange-t-elle sa chaleur ?
2. L'épaisseur triple. Que devient le temps de chauffe à cœur ?
3. Le nombre de Biot vaut 0,01. Quel modèle choisir ?
4. Quelle valeur de $r$ ne faut-il pas dépasser ?
5. La simulation est juste sur le papier. Quel cours apprend à la corriger avec une mesure ?

**Solution**

1. **Avec ses voisines seulement.** À revoir : [Une rumeur dans une file d'attente](#une-rumeur-dans-une-file-d-attente).
2. **Il est multiplié par neuf.** À revoir : [Deux fois plus épais, quatre fois plus long](#deux-fois-plus-epais-quatre-fois-plus-long).
3. **Une seule température pour toute la pièce.** À revoir : [Le bon modèle](#le-bon-modele-le-nombre-de-biot).
4. **Un demi.** À revoir : [La même équation, avec des cases](#la-meme-equation-avec-des-cases).
5. **Le jumeau numérique.** À revoir : [jumeau numérique](../fil-3-acquisition-et-integration/jumeau-numerique.md).

## L'essentiel

- La chaleur passe de voisin en voisin, et la température se lisse.
- Le temps suit le carré de la distance.
- On calcule le nombre de Biot avant de découper.
- Une mauvaise condition au bord ruine un calcul juste.
- Une simulation se vérifie avec un calcul de tête et une mesure.
- Trois formules :
  - $\boldsymbol{t \approx L^2/D}$ pour un ordre de grandeur
  - $\boldsymbol{\text{Bi} = h\,e/\lambda}$ pour choisir le modèle
  - $\boldsymbol{r = D\,\Delta t/\Delta x^2 \leq \tfrac{1}{2}}$ pour rester stable
- Image mentale : la rumeur dans la file d'attente.

# Récapitulatif / antisèche

| Étape | Ce que je fais | Contrôle |
|---|---|---|
| 1 | estimer le temps avec $L^2/D$ | ordre de grandeur plausible |
| 2 | calculer le nombre de Biot | sous 0,1 : une seule température |
| 3 | choisir les conditions aux bords | air, eau, contact, isolant |
| 4 | couper en cases | assez fines près des bords |
| 5 | choisir $\Delta t$ | $r \leq \tfrac{1}{2}$ |
| 6 | recommencer avec des cases deux fois plus fines | le résultat ne bouge presque plus |

# Ressources et liens

## Sources du cours

- [J. Lienhard, Institut de technologie du Massachusetts (MIT), *A Heat Transfer Textbook*](https://ahtt.mit.edu/) : un livre complet, gratuit, en anglais.
- [Institut de technologie du Massachusetts (MIT), équations aux dérivées partielles linéaires](https://ocw.mit.edu/courses/18-303-linear-partial-differential-equations-fall-2006/) : l'équation de la chaleur et sa résolution, en anglais.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : équation de la chaleur et différences finies (YouTube)](https://www.youtube.com/results?search_query=equation+de+la+chaleur+differences+finies+python+cours+francais)
- [Éléments finis de barre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-barres.md) : la même idée de découpage, pour les efforts.
