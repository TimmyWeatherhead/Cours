---
id: Timmy-PHY-3EM-ELC-005
titre: Circuits électriques : loi d'Ohm, puissance et sécurité
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, électricité, circuit, loi d'Ohm, U = R I, puissance, P = U I, watt, sécurité]
ordre: 5
resume: Un circuit électrique comporte un générateur (fournit l'énergie) et des récepteurs (la consomment), reliés par des fils. La tension U se mesure en volts (V), l'intensité I en ampères (A). Pour un résistor, la loi d'Ohm donne U = R·I. La puissance reçue est P = U·I (en W) et l'énergie E = P·t (chapitre 4). La cellule de palettisation est alimentée en 230 V.
---

> **Fil rouge 1 (linéarité) et 2 (grandeurs SI)** · **Vient de** : [énergie : formes et transferts](04-energie-formes-transferts.md) · **Sert à** : [ondes et signaux](06-ondes-signaux-lumiere.md) · [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md), [chaîne d'information](../technologie-3eme/03-chaine-information.md) (capteurs TOR) → électricité (2de : condensateur, régime sinusoïdal)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · l'énergie et ses conversions : circuit électrique, générateur, récepteur, tension, intensité, loi d'Ohm, puissance, énergie, risques et sécurité

# Ce que la notion représente

## Un circuit est une boucle fermée

Un **circuit électrique** comporte au moins un **générateur** (pile, alimentation 230 V du réseau) qui fournit de l'énergie électrique, et un ou plusieurs **récepteurs** (lampe, moteur, résistance) qui la transforment, reliés par des **fils conducteurs**. Le courant ne circule que si le circuit est **fermé** ; un interrupteur ouvert bloque le passage.

::: facile
Un **circuit** = générateur + fils + récepteurs, en boucle fermée.
Le **générateur** fournit l'énergie (pile, réseau 230 V).
Un **récepteur** la transforme (lampe, moteur).
Circuit ouvert = courant nul.
:::

![1. Circuit fermé : générateur 230 V, fils, lampe allumée. 2. Circuit ouvert : interrupteur ouvert, lampe éteinte, I = 0](img/circuit-boucle.svg)

## Tension et intensité

- La **tension** $U$ entre deux points se mesure en **volt (V)** avec un **voltmètre** branché en **dérivation** (en parallèle) aux bornes du récepteur. Le réseau domestique fournit $U = 230\,V$.
- L'**intensité** $I$ du courant se mesure en **ampère (A)** avec un **ampèremètre** branché en **série** dans le circuit.

## La loi d'Ohm pour un résistor

Pour un **résistor** de résistance $R$ (en ohms, symbole $\Omega$), la tension à ses bornes et l'intensité qui le traverse sont proportionnelles :

$$U = R \times I$$

**Ce que cela représente.** Plus la résistance est grande, plus il faut de tension pour faire passer le même courant. C'est une proportionnalité (fil 1) : la tension est « poussée », l'intensité est le « débit » qui en résulte.

::: facile
**Loi d'Ohm** : U = R × I.
U en volt (V), I en ampère (A), R en ohm (Ω).
Exemple : R = 460 Ω sous 230 V donne I = 0,5 A.
:::

```mermaid
flowchart LR
    G["Générateur<br/>U = 230 V"] --> L["Lampe (résistor R)"]
    L --> G
    V["Voltmètre en dérivation<br/>mesure U aux bornes de R"] -.-> L
    A["Ampèremètre en série<br/>mesure I"] --- L
```

## Puissance et énergie reçues

Un récepteur de tension $U$ traversé par un courant d'intensité $I$ reçoit la puissance :

$$P = U \times I$$

et l'énergie (chapitre 4) :

$$E = P \times t = U \times I \times t$$

> **À retenir** : dans un résistor, $U = R\,I$ ; la puissance reçue vaut $P = U\,I$ (W) ; l'énergie vaut $E = P\,t$ (J ou kWh).

# Les formules

## Loi d'Ohm et puissance

$$U = R \times I \qquad I = \frac{U}{R} \qquad R = \frac{U}{I}$$

$$P = U \times I \qquad E = P \times t = U \times I \times t$$

**Ce que cela représente.**

- **Données.** Une lampe de la cellule est branchée sur le réseau : $U = 230\,V$. Sa résistance mesurée est $R = 460\,\Omega$.
- **Méthode.** On calcule d'abord l'intensité par la loi d'Ohm, puis la puissance.
- **Résultat.**

  $$I = \frac{U}{R} = \frac{230}{460} = 0{,}5\,A \qquad P = U \times I = 230 \times 0{,}5 = 115\,W$$

- **Interprétation.** La lampe reçoit 115 W : en 2 h, elle consomme $E = 115 \times 7200 = 828\,000\,J = 0{,}23\,kWh$.

![1. La loi d'Ohm : droite U = R I de pente 460, à U = 230 V on lit I = 0,5 A. 2. La puissance P = U I = 115 W](img/circuit-ohm-lampe.svg)

| Symbole | Signification | Unité SI | Appareil de mesure |
|---|---|---|---|
| $U$ | tension | V (volt) | voltmètre, en dérivation |
| $I$ | intensité du courant | A (ampère) | ampèremètre, en série |
| $R$ | résistance | $\Omega$ (ohm) | ohmmètre |
| $P$ | puissance | W (watt) | — |
| $E$ | énergie | J (kWh usuel) | compteur |

## Le regard du Système international

- Unités de base : **ampère (A)** pour l'intensité, **seconde (s)**, **mètre (m)**, **kilogramme (kg)** (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Unités dérivées : $1\,\text{V} = 1\,\text{W/A} = 1\,\text{kg·m}^2\text{·s}^{-3}\text{·A}^{-1}$ ; $1\,\Omega = 1\,\text{V/A}$ ; $1\,\text{W} = 1\,\text{J/s} = 1\,\text{V·A}$.

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $U = R \times I$ | $\Omega \times A = V$ ✓ |
| $P = U \times I$ | $V \times A = W$ ✓ |
| $E = U \times I \times t$ | $W \times s = J$ ✓ |

**Règle.** Convertir avant : $P = 1{,}5\,kW = 1500\,W$, $t = 8\,h = 28\,800\,s$. Ne jamais mélanger mA et A : $500\,mA = 0{,}5\,A$.

## Sécurité électrique

Le réseau 230 V est **dangereux** : jamais de fil dénudé, jamais d'intervention sous tension, terre et disjoncteur différentiel obligatoires sur l'armoire de la cellule ([sécurité des systèmes](../technologie-3eme/10-projet-technique-cdcf-maquettage.md)). Un court-circuit (résistance quasi nulle) provoque une intensité énorme : c'est le rôle du **fusible**/disjoncteur de couper.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Énergie (ch. 4)<br/>E = P × t"] --> P["Puissance électrique<br/>P = U·I"]
    P --> O["Loi d'Ohm<br/>U = R·I"]
    O --> C["Chaîne d'énergie<br/>(technologie ch. 2)"]
    P --> S["Signaux (ch. 6)"]
    O --> E2["Électricité avancée<br/>(2de : condensateur, sinusoïdal)"]
```

Ce chapitre applique $E = P\,t$ du [chapitre 4](04-energie-formes-transferts.md) au courant électrique, avec la loi d'Ohm comme nouvelle proportionnalité. La [chaîne d'énergie](../technologie-3eme/02-chaine-energie.md) de la technologie retrouve le moteur de la cellule : 230 V, intensité, puissance mécanique.

# Exemple travaillé

**Quelle intensité circule dans le moteur de la cellule ?** Le moteur est modélisé par un résistor de $R = 46\,\Omega$ sous $U = 230\,V$. Quelle est la puissance reçue ? Quelle énergie en 8 h ?

**Étape 1, la loi d'Ohm.**

$$I = \frac{U}{R} = \frac{230}{46} = 5\,A$$

**Étape 2, la puissance.**

$$P = U \times I = 230 \times 5 = 1150\,W = 1{,}15\,kW$$

**Étape 3, l'énergie en 8 h.** $t = 28\,800\,s$ :

$$E = P \times t = 1150 \times 28\,800 = 3{,}312\times 10^7\,J = 33{,}12\,MJ = 9{,}2\,kWh$$

```python run
U, R = 230, 46
I = U / R
P = U * I
t = 8 * 3600
E = P * t
print(f"I = {U}/{R} = {I} A ; P = {U} × {I} = {P} W = {P/1000} kW")
print(f"E = {P} × {t} = {E:.3e} J = {E/3.6e6} kWh")
```

![1. La droite U = 46 I : à U = 230 V, I = 5 A. 2. La droite P = 230 I : à I = 5 A, P = 1150 W](img/circuit-exemple-moteur.svg)

**Sur le graphe.** Panneau 1 : on lit I = 5 A pour U = 230 V. Panneau 2 : la puissance est proportionnelle à I (réseau à U fixe), P = 1150 W.

**Étape 4, interpréter.** Le moteur reçoit 1,15 kW électriques ; avec le rendement 0,80 du [chapitre 4](04-energie-formes-transferts.md), il fournit 0,92 kW mécaniques au tapis.

# Pièges classiques

> **Piège 1** : brancher le voltmètre en série ou l'ampèremètre en dérivation. Le voltmètre se branche **en dérivation** (parallèle), l'ampèremètre **en série** **Détection :** un ampèremètre en parallèle crée un court-circuit dangereux.

> **Piège 2** : confondre tension et intensité. La tension est entre deux points (V, parallèle) ; l'intensité traverse le récepteur (A, série) **Détection :** « aux bornes de » → V ; « dans » → A.

> **Piège 3** : appliquer U = R·I à n'importe quel récepteur. La loi d'Ohm stricte ne vaut que pour un **résistor** (lampe à filament, résistance). Un moteur n'est pas un pur résistor **Détection :** l'énoncé dit « résistor » ou « lampe ».

> **Piège 4** : calculer avec des mA sans convertir. $I = 500\,mA$ et $R = 46\,\Omega$ : $U = 46 \times 500 = 23\,000\,V$ est faux ; il faut $I = 0{,}5\,A$, donc $U = 23\,V$ **Détection :** convertir mA → A avant.

> **Piège 5** : oublier que P = U·I suppose U et I au même récepteur. Dans un circuit en série, I est la même partout mais U se répartit ; la puissance totale est la somme des puissances **Détection :** faire le bilan récepteur par récepteur.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Loi d'Ohm, trois calculs (×1)

Un résistor de $R = 100\,\Omega$ est soumis à $U = 12\,V$. Calculer $I$. Puis : avec $R = 100\,\Omega$ et $I = 0{,}2\,A$, calculer $U$. Enfin : avec $U = 9\,V$ et $I = 0{,}3\,A$, calculer $R$.

**Solution**

1. $I = \dfrac{U}{R} = \dfrac{12}{100} = 0{,}12\,A$.
2. $U = R \times I = 100 \times 0{,}2 = 20\,V$.
3. $R = \dfrac{U}{I} = \dfrac{9}{0{,}3} = 30\,\Omega$.

Vérifications : $100 \times 0{,}12 = 12$ ✓ ; $100 \times 0{,}3 = 30$... non : $R = 9/0{,}3 = 30\,\Omega$ et $30 \times 0{,}3 = 9$ ✓.

::: demonstration

**Données.** Deux des trois grandeurs $U$, $R$, $I$.

**On cherche.** La troisième.

**Raisonnement.** De $U = R\,I$ : en divisant par $R \neq 0$, $I = \dfrac{U}{R}$ ; en multipliant par $I$, $U = R\,I$ ; en divisant par $I \neq 0$, $R = \dfrac{U}{I}$.

**Conclusion.** Les trois formules inverses : $I = \frac{U}{R}$, $U = R\,I$, $R = \frac{U}{I}$ ✓ (homogénéité : V/Ω = A, etc.).

:::

```python run
print("I = 12/100 =", 12/100, "A")
print("U = 100 × 0,2 =", 100*0.2, "V")
print("R = 9/0,3 =", 9/0.3, "Ω")
```

## Exercice 2 — Puissance d'une lampe (×2)

Une lampe est branchée sur $U = 230\,V$ et traversée par $I = 0{,}5\,A$. Calculer la puissance reçue, puis l'énergie consommée en 3 h (en J et en kWh).

**Solution.**

$$P = U \times I = 230 \times 0{,}5 = 115\,W$$

$$E = P \times t = 115 \times 10\,800 = 1\,242\,000\,J = 1{,}242\,MJ = 0{,}345\,kWh$$

Vérification : $0{,}115\,kW \times 3\,h = 0{,}345\,kWh$ ✓.

::: demonstration

**Données.** $U$ en V, $I$ en A, $t$ en s.

**On cherche.** $P$ puis $E$.

**Raisonnement.** La puissance électrique reçue est $P = U\,I$ ; l'énergie est $E = P\,t$ (chapitre 4) :

$$E = U\,I\,t$$

**Conclusion.** $E = U\,I\,t$, homogène : $V \times A \times s = W \times s = J$ ✓.

:::

```python run
U, I, t = 230, 0.5, 3 * 3600
P = U * I
E = P * t
print(f"P = {U} × {I} = {P} W ; E = {P} × {t} = {E:.0f} J = {E/3.6e6:.3f} kWh")
```

## Exercice 3 — Résistance d'un chauffage (×3)

Un radiateur de la cellule reçoit $P = 2000\,W$ sous $U = 230\,V$. Calculer l'intensité $I$, puis la résistance $R$ du radiateur.

**Solution.** De $P = U\,I$ : $I = \dfrac{P}{U} = \dfrac{2000}{230} \approx 8{,}70\,A$ (valeur approchée). Puis $R = \dfrac{U}{I} = \dfrac{230}{8{,}70} \approx 26{,}4\,\Omega$. Mieux, en calcul exact : $I = \dfrac{2000}{230} = \dfrac{200}{23}\,A$ et $R = \dfrac{U^2}{P} = \dfrac{230^2}{2000} = \dfrac{52\,900}{2000} = 26{,}45\,\Omega$.

Vérification : $U = R\,I = 26{,}45 \times \frac{200}{23} = 230$ V ✓.

::: demonstration

**Données.** $P = U\,I$ et $U = R\,I$.

**On cherche.** $R$ en fonction de $U$ et $P$ seulement.

**Raisonnement.** De $P = U\,I$, on tire $I = \dfrac{P}{U}$. En remplaçant dans $U = R\,I$ :

$$U = R \times \frac{P}{U} \Rightarrow R = \frac{U^2}{P}$$

**Conclusion.** $R = \dfrac{U^2}{P}$, homogène : $\dfrac{V^2}{W} = \dfrac{V^2}{V·A} = \dfrac{V}{A} = \Omega$ ✓.

:::

```python run
U, P = 230, 2000
I = P / U
R = U**2 / P
print(f"I = {P}/{U} = {I:.2f} A ; R = U²/P = {U**2}/{P} = {R:.2f} Ω")
print(f"vérification : R × I = {R*I:.1f} V")
```

![La droite I = U/R pour R = 26,45 Ω : à U = 230 V, I ≈ 8,70 A ; P = 2000 W](img/circuit-ex3-radiateur.svg)

**Sur le graphe.** On lit I ≈ 8,7 A pour U = 230 V sur la droite de pente 1/R ; la puissance P = U·I vaut bien 2000 W.

## Exercice 4 — Bilan électrique de l'armoire de la cellule (×4, exercice pivot : cellule de palettisation)

L'armoire de la cellule de palettisation ([chaîne d'énergie](../technologie-3eme/02-chaine-energie.md)) alimente sous 230 V : le moteur du tapis (modélisé par $R_M = 46\,\Omega$), une lampe de signalisation ($R_L = 460\,\Omega$), et un automate ($R_A = 1150\,\Omega$), tous branchés en dérivation (parallèle) sur le réseau.

1. Calculer l'intensité dans chaque branche.
2. Calculer la puissance totale reçue.
3. Calculer l'énergie consommée en 8 h (kWh) et le coût à 0,25 €/kWh.

**Solution.** En dérivation, chaque récepteur voit $U = 230\,V$.

1. $I_M = \dfrac{230}{46} = 5\,A$ ; $I_L = \dfrac{230}{460} = 0{,}5\,A$ ; $I_A = \dfrac{230}{1150} = 0{,}2\,A$. Intensité totale (somme, en parallèle) : $I_{tot} = 5 + 0{,}5 + 0{,}2 = 5{,}7\,A$.
2. $P_{tot} = U \times I_{tot} = 230 \times 5{,}7 = 1311\,W$ (ou somme des puissances : 1150 + 115 + 46 = 1311 W ✓).
3. $E = P \times t = 1{,}311\,kW \times 8\,h = 10{,}488\,kWh \approx 10{,}5\,kWh$ ; coût : $10{,}488 \times 0{,}25 \approx 2{,}62\,€$.

::: demonstration

**Données.** Récepteurs en dérivation sous la même tension $U$, de résistances $R_i$.

**On cherche.** L'intensité totale et la puissance totale.

**Raisonnement.** En dérivation, chaque branche a la tension $U$ : $I_i = \dfrac{U}{R_i}$. L'intensité totale est la somme des intensités de branche (loi des nœuds) : $I_{tot} = \sum I_i$. La puissance totale vaut :

$$P_{tot} = U \times I_{tot} = U \sum_i \frac{U}{R_i} = \sum_i \frac{U^2}{R_i} = \sum_i P_i$$

**Conclusion.** En dérivation, les puissances s'ajoutent : $P_{tot} = \sum P_i$ ✓ (homogène en W).

:::

```python run
U = 230
branches = [("moteur", 46), ("lampe", 460), ("automate", 1150)]
I = {nom: U / R for nom, R in branches}
P = {nom: U * i for nom, i in I.items()}
Itot, Ptot = sum(I.values()), sum(P.values())
print("I :", {k: round(v, 2) for k, v in I.items()}, "A ; I_tot =", round(Itot, 2), "A")
print(f"P_tot = {U} × {Itot:.1f} = {Ptot:.0f} W ; E (8 h) = {Ptot/1000*8:.3f} kWh ; coût = {Ptot/1000*8*0.25:.2f} €")
```

![Schéma en dérivation : trois branches (moteur 5 A, lampe 0,5 A, automate 0,2 A) sous 230 V ; I_tot = 5,7 A ; P_tot = 1311 W](img/circuit-ex4-derivation.svg)

**Sur le graphe.** Chaque branche a ses 230 V ; les intensités s'ajoutent : 5 + 0,5 + 0,2 = 5,7 A, et P = U·I_tot = 1311 W.

## Exercice 5 — Puissance en lettres, cas série/parallèle (×5, synthèse)

Deux résistors $R_1$ et $R_2 = 2R_1$. On les branche d'abord **en série** sous une tension $U$, puis **en dérivation** sous la même tension $U$.

1. Exprimer la résistance équivalente $R_{s\acute{e}rie}$ en fonction de $R_1$. Calculer $P_{s\acute{e}rie} = \dfrac{U^2}{R_{s\acute{e}rie}}$.
2. Exprimer $R_{parall\grave{e}le}$ et $P_{parall\grave{e}le} = \dfrac{U^2}{R_{parall\grave{e}le}}$.
3. Calculer le rapport $\dfrac{P_{parall\grave{e}le}}{P_{s\acute{e}rie}}$ et interpréter.

**Solution.**

1. En série : $R_{s\acute{e}rie} = R_1 + R_2 = 3R_1$, donc $P_{s\acute{e}rie} = \dfrac{U^2}{3R_1}$.
2. En dérivation : $\dfrac{1}{R_{par}} = \dfrac{1}{R_1} + \dfrac{1}{2R_1} = \dfrac{3}{2R_1}$, donc $R_{par} = \dfrac{2R_1}{3}$ et $P_{par} = \dfrac{U^2}{2R_1/3} = \dfrac{3U^2}{2R_1}$.
3. $\dfrac{P_{par}}{P_{s\acute{e}rie}} = \dfrac{3U^2/(2R_1)}{U^2/(3R_1)} = \dfrac{3}{2} \times 3 = \dfrac{9}{2} = 4{,}5$. En parallèle, la résistance équivalente est plus petite que la plus petite des deux, donc la puissance est plus grande.

::: demonstration

**Théorème.** Pour deux résistors $R_1$, $R_2$ sous tension $U$ : en série $R_{s} = R_1 + R_2$ et $P_s = \dfrac{U^2}{R_s}$ ; en dérivation $\dfrac{1}{R_p} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$ et $P_p = \dfrac{U^2}{R_p}$.

**Démonstration.** En série, la même intensité $I$ traverse les deux résistors et les tensions s'ajoutent : $U = U_1 + U_2 = R_1 I + R_2 I = (R_1 + R_2)\,I$, donc $R_s = R_1 + R_2$. En dérivation, la tension $U$ est commune et les intensités s'ajoutent : $I = I_1 + I_2 = \dfrac{U}{R_1} + \dfrac{U}{R_2} = U\left(\dfrac{1}{R_1} + \dfrac{1}{R_2}\right)$, donc $\dfrac{1}{R_p} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$. La puissance reçue par l'ensemble vaut $P = U\,I = \dfrac{U^2}{R_{eq}}$ dans les deux cas. **Analyse d'unités** : $\dfrac{V^2}{\Omega} = W$ ✓.

:::

```python run
U, R1 = 230, 100
R2 = 2 * R1
Rs, Rp = R1 + R2, 1 / (1/R1 + 1/R2)
Ps, Pp = U**2 / Rs, U**2 / Rp
print(f"R_série = {Rs} Ω, P = {Ps:.1f} W ; R_par = {Rp:.2f} Ω, P = {Pp:.1f} W ; rapport = {Pp/Ps}")
```

# Ce qu'il faut retenir

- Circuit = générateur + fils + récepteurs en boucle **fermée**.
- **Tension** $U$ (V, voltmètre en dérivation) ; **intensité** $I$ (A, ampèremètre en série).
- **Loi d'Ohm** (résistor) :
  - $\boldsymbol{U = R \times I}$, $\boldsymbol{I = \dfrac{U}{R}}$, $\boldsymbol{R = \dfrac{U}{I}}$
- **Puissance** reçue : $\boldsymbol{P = U \times I}$ (W) ; **énergie** : $\boldsymbol{E = P \times t = U \times I \times t}$.
- En dérivation sous même tension : les puissances s'ajoutent, $P_{tot} = \sum P_i$.
- Sécurité : 230 V est dangereux ; jamais d'intervention sous tension.
- Image mentale : la tension pousse, l'intensité circule, la résistance freine.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Intensité dans un résistor | $I = \frac{U}{R}$ | Exercice 1 |
| Tension aux bornes d'un résistor | $U = R \times I$ | Exercice 1 |
| Puissance reçue | $P = U \times I$ | Exemple travaillé |
| Énergie consommée | $E = U \times I \times t$ | Exercice 2 |
| Résistance depuis P et U | $R = \frac{U^2}{P}$ | Exercice 3 |
| Bilan de plusieurs récepteurs en dérivation | $P_{tot} = \sum U^2/R_i$ | Exercice 4 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — loi d'Ohm U = R I, 3e](https://www.youtube.com/results?search_query=loi+d%27Ohm+U%3DRI+3%C3%A8me+cours)
- [YouTube — puissance électrique P = U I, énergie kWh](https://www.youtube.com/results?search_query=puissance+%C3%A9lectrique+P%3DUI+%C3%A9nergie+kWh+3%C3%A8me)
- [Chaîne d'énergie (technologie 3e, ch. 2)](../technologie-3eme/02-chaine-energie.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
