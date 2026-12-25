---
id: Timmy-PHY-2DE-ECOU-001
titre: Électricité en courant continu — tension U, intensité I, loi d'Ohm, puissance et énergie
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, physique-chimie, électricité, courant continu, tension U, volt, intensité I, ampère, résistance R, ohm, loi d'Ohm U = RI, puissance P = UI, watt, énergie E = Pt, joule, kWh]
ordre: 11
resume: En courant continu, un récepteur aux bornes duquel règne une tension U (en volts, V) est traversé par un courant d'intensité I (en ampères, A). La loi d'Ohm lie les trois : U = R·I, avec R en ohms (Ω = V/A). La puissance reçue vaut P = U·I (en watts) et l'énergie E = P·t (en joules ; en kWh sur le compteur, 1 kWh = 3,6 MJ).
---

> **Fil rouge 2 (grandeurs & mesures SI) et 1 (proportionnalité)** · **Vient de** : [énergie : P = W/Δt, E = P·t, kWh](09-energie-travail-puissance.md) · [chaîne d'énergie — alimenter en 24 V](../../college/technologie-3eme/02-chaine-energie.md) (3e technologie) · [énergie, kWh, coût — 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · **Sert à** : projets (capteurs, moteurs) ; courant alternatif du secteur (terminale)

> **Programme officiel** · Programme de physique-chimie de seconde générale et technologique (BO spécial n° 1 du 22 janvier 2019) · partie « Ondes et signaux », signaux et capteurs : tension, intensité, caractéristique tension-courant d'un dipôle, résistance, loi d'Ohm, loi des mailles

> **Au-delà du programme** · la puissance $P = U I$ et l'énergie $E = P t$ viennent du collège ; elles sont reprises en première.

**À la fin de ce cours, vous saurez :**

- appliquer la loi d'Ohm dans les deux sens (exercices 1 et 3) ;
- calculer une puissance et une énergie électriques (exercice 2) ;
- faire le bilan de consommation d'une machine (exercice 4) ;
- traiter deux résistances en série (exercice 5) ;
- compléter un tableau et généraliser (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Tension, intensité, résistance

Aux bornes de l'alimentation 24 V de l'automate, on mesure une **tension** $U = 24\,V$ (en volts) ; le moteur du tapis est traversé par un **courant** d'intensité $I = 2{,}5\,A$ (en ampères). Pour une **résistance** $R$ (en ohms, Ω), les deux grandeurs sont liées par la **loi d'Ohm** :

$$U = R \times I \qquad \left(1\,\Omega = 1\,V/A\right)$$

Pour le moteur, $R = U/I = 24/2{,}5 = 9{,}60\,\Omega$ est une **résistance équivalente** : elle vaut pour ce point de fonctionnement seulement. Un vrai moteur ne suit pas la loi d'Ohm.

::: facile
U en volts (V) : « pression » électrique aux bornes.
I en ampères (A) : débit de charges dans le fil.
R en ohms (Ω = V/A) : frein du récepteur.
Loi d'Ohm : U = R·I.
:::

## Puissance et énergie électriques

Un récepteur sous tension U et traversé par I reçoit la **puissance** $P = U \times I$ (en watts, W) ; pendant une durée $t$, il reçoit l'**énergie** $E = P \times t = U\,I\,t$ (en joules). Le compteur facture en kWh : $1\,kWh = 3{,}6 \times 10^6\,J$.

::: facile
La puissance vaut P = U × I, en watts.
L'énergie vaut E = P × t.
Sur la facture, on compte en kWh.
1 kWh = 1 000 W pendant 1 heure.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité SI |
|---|---|---|---|
| Tension | $U$ | — | V |
| Intensité | $I$ | — | A (unité de base) |
| Résistance | $R$ | $R = \dfrac{U}{I}$ (loi d'Ohm $U = R\,I$) | Ω = V/A |
| Puissance électrique | $P$ | $P = U\,I = R\,I^2 = \dfrac{U^2}{R}$ | W = V·A |
| Énergie électrique | $E$ | $E = P\,t = U\,I\,t$ | J (1 kWh = 3,6 MJ) |

## Le regard du Système international

L'**ampère (A)** est l'une des 7 unités de base du SI (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units). Unités dérivées : $1\,V = 1\,W/A$ ; $1\,\Omega = 1\,V/A$ ; $1\,W = 1\,V\cdot A = 1\,J/s$ ; $1\,J = 1\,W\cdot s$. Conversions avant le calcul : 8 h = 28 800 s ; 1,5 kW = 1500 W ; 1 mA = 10⁻³ A ; 1 kWh = 3,6×10⁶ J.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Vérification d'homogénéité | Résultat |
|---|---|---|
| $U = R\,I$ | Ω × A = (V/A) × A | V ✓ |
| $P = U\,I$ | V × A | W ✓ |
| $P = R\,I^2$ | (V/A) × A² | V·A = W ✓ |
| $E = P\,t$ | W × s | J ✓ |
| $E_{kWh} = P_{kW} \times t_h$ | kW × h | kWh ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["9 · P = W/Δt, E = P.t,<br/>kWh (SI)"] --> B["11 · Électricité :<br/>U = RI, P = UI, E = UIt"]
    T["Chaîne d'énergie 24 V<br/>(3e techno, ch. 2)"] --> B
    K["kWh, coût, rendement<br/>(3e techno, ch. 6)"] --> B
    B --> C["Projets : capteurs, moteurs,<br/>bilans énergétiques (1re)"]
```

Le chapitre 9 définissait la puissance et l'énergie (W, J, kWh). Ce chapitre les applique au courant continu. La loi d'Ohm relie U, I, R, et P = U·I donne la puissance reçue. Les alimentations 24 V de l'atelier (chaîne d'énergie, 3e technologie) en sont l'application concrète.

# Exemple travaillé

**Bilan électrique du moteur du convoyeur.** L'automate alimente le moteur sous $U = 24\,V$ ; en fonctionnement, le courant vaut $I = 2{,}5\,A$. Le moteur tourne $t = 8\,h$ par jour. Calculer R, P, E (en J, MJ, kWh) et le coût journalier (0,25 EUR/kWh).

**Étape 1, la résistance équivalente du moteur.** On calcule le rapport $R = U/I = 24/2{,}5 = 9{,}60\,\Omega$.

**Étape 2, la puissance reçue.** $P = U\,I = 24 \times 2{,}5 = 60{,}0\,W$ (aussi $P = R\,I^2 = 9{,}60 \times 6{,}25 = 60{,}0\,W$ ✓).

**Étape 3, l'énergie journalière, deux chemins.** Conversion : $t = 8\,h = 28 800\,s$. Chemin 1 : $E = P\,t = 60{,}0 \times 28 800 = 1 728 000\,J$. Chemin 2 : $E = U\,I\,t = 24 \times 2{,}5 \times 28 800 = 1 728 000\,J$ ✓. Conversions : $E = 1{,}728\,MJ = 0{,}48\,kWh$ (car $1\,kWh = 3{,}6\,MJ$).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
U, I = 24.0, 2.5
R = U / I
P = U * I
t = 8.0 * 3600
E = P * t
print("R = U/I =", fr(R, 2), "Ω ; P = U.I =", fr(P, 1), "W")
print("E = P.t =", format(int(E), ",d").replace(",", " "), "J =",
      fr(E / 1e6, 3), "MJ =", fr(E / 3.6e6, 2), "kWh")
print("chemin 2 : E = U.I.t =", format(int(U * I * t), ",d").replace(",", " "),
      "J (identique)")
print("coût = 0,48 kWh × 0,25 EUR/kWh =", fr(E / 3.6e6 * 0.25, 2), "EUR/jour")
```

![Circuit : alimentation 24 V, moteur de R = 9,60 Ω traversé par I = 2,5 A ; P = U·I = 60,0 W ; E = 1 728 000 J = 1,728 MJ = 0,48 kWh en 8 h → 0,12 EUR/jour](img/11-circuit-moteur.svg)

![Graphe U(I) pour R = 100 Ω : droite de pente R ; lecture 0,15 A → 15,0 V et 0,20 A → 20,0 V](img/11-loi-ohm.svg)

**Sur le graphe.**

- **Droite U(I).** À R fixée, U est proportionnelle à I (fil 1) : pente = R = 100 Ω. Lecture : à I = 0,15 A, U = 15,0 V ; pour U = 8 V, I = 0,08 A.
- **Circuit.** Le moteur « freine » le courant : R = 9,60 Ω sous 24 V laisse passer 2,5 A.
- **Interprétation.** P = U·I se lit directement sur le schéma : 24 V × 2,5 A = 60,0 W.

**Étape 4, le coût.** $C = 0{,}48\,kWh \times 0{,}25\,EUR/kWh = 0{,}12\,EUR/jour$ (même méthode que le [chapitre 6 de technologie 3e](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)).

**Étape 5, interpréter.** Toute la journée, le moteur a reçu 1 728 000 J, facturés 0,48 kWh. Plus tard viendra le courant alternatif du secteur (230 V, 50 Hz).

# Pièges classiques

> **Piège classique** : confondre U et I. U (V) se mesure **aux bornes** (voltmètre en parallèle) ; I (A) se mesure **dans le fil** (ampèremètre en série). **Détection** : le schéma de branchement.

> **Piège n°2** : appliquer U = RI avec des unités mélangées. mA, kV, kΩ : convertir avant (1 mA = 10⁻³ A). **Détection** : écrire la conversion.

> **Piège n°3** : P = UI exige U et I du même récepteur. Ne pas mélanger la tension du secteur (230 V) et le courant d'un autre appareil. **Détection** : un seul récepteur à la fois.

> **Piège n°4** : kW × s ou kWh × h. $E = P\,t$ : W × s = J, ou kW × h = kWh. 1,5 kW × 28 800 s serait faux (facteur 1000). **Détection** : convertir (1,5 kW = 1500 W).

> **Piège n°5** : oublier le 3,6 entre kWh et MJ. 1 kWh = 3,6 MJ = 3 600 000 J. **Détection** : 1 kWh = 1000 W × 3600 s.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Loi d'Ohm

**Difficulté : 1/5**

1. Une résistance R = 60 Ω est soumise à U = 12 V. Calculer I.
2. Une résistance R = 20 Ω est parcourue par I = 0,5 A. Calculer U.

**Solution.** 1. $I = U/R = 12/60 = 0{,}20\,A$. 2. $U = R\,I = 20 \times 0{,}5 = 10{,}0\,V$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("R = 60 Ω sous U = 12 V : I = U/R =", fr(12 / 60, 2), "A")
print("R = 20 Ω parcourue par I = 0,5 A : U = R.I =", fr(20 * 0.5, 1), "V")
```

::: demonstration
**Données.** Tension $U$ (V), résistance $R$ (Ω).

**On cherche.** $I$ ; ou $U$ connaissant $I$.

**Raisonnement.** Démonstration directe : loi d'Ohm : $U = R\,I$ ; on isole la lettre cherchée en divisant ou multipliant les deux membres.

**Conclusion.** $I = U/R$ ; $U = R\,I$. Analyse d'unités : V/Ω = V/(V/A) = A ✓.
:::

## Exercice 2 — Puissance et énergie d'une lampe

**Difficulté : 2/5**

Une lampe est branchée sur le secteur : U = 230 V, I = 0,20 A. Elle fonctionne 3 h.

1. Calculer la puissance P reçue.
2. Calculer l'énergie E en joules puis en kWh.

**Solution.** 1. $P = U\,I = 230 \times 0{,}20 = 46{,}0\,W$. 2. $t = 3\,h = 10 800\,s$ ; $E = P\,t = 46{,}0 \times 10 800 = 496 800\,J = 0{,}138\,kWh$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P = 230.0 * 0.20
E = P * 3.0 * 3600
print("P = U.I = 230 × 0,20 =", fr(P, 1), "W")
print("E = P.t = 46,0 W × 3 h =", format(int(E), ",d").replace(",", " "),
      "J =", fr(E / 3.6e6, 3), "kWh")
```

::: demonstration
**Données.** $U$, $I$, durée $t$.

**On cherche.** $P$ puis $E$.

**Raisonnement.** Démonstration directe : $P = U\,I$ (définition de la puissance électrique reçue) ; $E = P\,t$ (chapitre 9).

**Conclusion.** $P = U\,I$ (W) ; $E = U\,I\,t$ (J ; kWh = kW×h). Analyse d'unités : V·A = W ; W·s = J ✓.
:::

## Exercice 3 — Lecture du graphe U(I)

**Difficulté : 3/5**

Pour une résistance R = 100 Ω (graphe U(I) de l'exemple) :

1. Lire U pour I = 0,15 A.
2. Lire I pour U = 8 V.

**Solution.** 1. $U = R\,I = 100 \times 0{,}15 = 15{,}0\,V$. 2. $I = U/R = 8/100 = 0{,}08\,A$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
R = 100.0
print("lecture U(I) : à I = 0,15 A, U = R.I =", fr(R * 0.15, 1),
      "V ; pour U = 8 V, I = U/R =", fr(8 / R, 2), "A")
```

::: demonstration
**Données.** $R$ fixée ; graphe U(I).

**On cherche.** $U(I)$ et $I(U)$.

**Raisonnement.** Démonstration directe : $U = R\,I$ : droite de pente R passant par l'origine ; lecture dans les deux sens (proportionnalité, fil 1).

**Conclusion.** $U = R\,I$ ; $I = U/R$. Analyse d'unités : V, A ✓.
:::

## Exercice 4 — Pivot SI inter-matières : bilan de la cellule de palettisation

**Difficulté : 4/5**

La cellule de l'atelier (lien [chaîne d'énergie, 3e technologie](../../college/technologie-3eme/02-chaine-energie.md) et [énergie kWh, 3e technologie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)) absorbe $P = 1{,}5\,kW$ sous $U = 230\,V$. Elle tourne 8 h par jour, 220 jours par an. Le kWh coûte 0,25 EUR.

1. Calculer l'intensité I du moteur (avec $I = P/U$ ; c'est un calcul simplifié, car en alternatif un moteur appelle un peu plus de courant).
2. Calculer E en kWh, le coût journalier et annuel.

**Solution.** 1. $I = P/U = 1500/230 = 6{,}52\,A$. 2. $E = 1{,}5 \times 8 = 12{,}0\,kWh$ ; coût $= 12 \times 0{,}25 = 3{,}00\,EUR/jour$ ; annuel $= 3{,}00 \times 220 = 660\,EUR/an$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P, U = 1500.0, 230.0
I = P / U
print("moteur 1,5 kW sous 230 V : I = P/U =", fr(I, 2), "A")
E_kWh = 1.5 * 8.0
print("E = P.t =", fr(E_kWh, 1), "kWh/jour ; coût =", fr(E_kWh * 0.25, 2),
      "EUR/jour ; an (220 j) =", fr(E_kWh * 0.25 * 220, 0), "EUR")
```

![Cellule de palettisation : moteur 1,5 kW sous 230 V → I = 6,52 A ; E = 12,0 kWh/jour ; coût 3,00 EUR/jour, 660 EUR/an](img/11-cellule-kwh.svg)

**Sur le graphe.**

- **Interprétation.** 1,5 kW sous 230 V donnent 6,52 A. En 8 h, la cellule consomme 12,0 kWh. Cela coûte 3,00 EUR par jour, soit 660 EUR par an : c'est un critère du cahier des charges (CdCF, chapitre 10 de technologie 3e).

::: demonstration
**Données.** Puissance $P$ (W), tension $U$ (V), durée $t$, prix $p$ (EUR/kWh), nombre de jours $N$.

**On cherche.** $I$, $E$, coût.

**Raisonnement.** Démonstration directe : $P = U\,I$ donc $I = P/U$ ; $E = P\,t$ (kWh = kW×h) ; coût $= E_{kWh} \times p$ par jour, × N par an.

**Conclusion.** $I = P/U$ ; $C_{an} = N\,p\,P_{kW}\,t_h$. Analyse d'unités : W/V = A ; j × EUR/kWh × kWh = EUR ✓.
:::

## Exercice 5 — Deux résistances en série

**Difficulté : 2/5**

Deux résistances R₁ = 100 Ω et R₂ = 220 Ω sont branchées en série sous U = 12 V.

1. Calculer R_eq = R₁ + R₂ et I.
2. Calculer les tensions U₁ et U₂ aux bornes de chacune (loi d'Ohm) et vérifier U₁ + U₂ = U.

**Solution.** 1. $R_{eq} = 100 + 220 = 320\,\Omega$ ; $I = U/R_{eq} = 12/320 = 0{,}0375\,A = 37{,}5\,mA$. 2. $U_1 = R_1 I = 3{,}75\,V$ ; $U_2 = R_2 I = 8{,}25\,V$ ; $3{,}75 + 8{,}25 = 12{,}0\,V$ ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
R1, R2, U = 100.0, 220.0, 12.0
Req = R1 + R2
I = U / Req
print("R_eq = R1 + R2 =", fr(Req, 1), "Ω ; I = U/R_eq =", fr(I, 4), "A =",
      fr(I * 1000, 1), "mA")
print("U1 = R1.I =", fr(R1 * I, 2), "V ; U2 = R2.I =", fr(R2 * I, 2),
      "V ; check U1+U2 =", fr(R1 * I + R2 * I, 2), "V")
```

::: demonstration
**Données.** $R_1$, $R_2$ en série, tension totale $U$.

**On cherche.** $R_{eq}$, $I$, $U_1$, $U_2$.

**Raisonnement.** Démonstration directe : en série, même courant I ; $U = U_1 + U_2 = R_1 I + R_2 I = (R_1 + R_2) I$, donc $R_{eq} = R_1 + R_2$ et $I = U/R_{eq}$ ; puis $U_i = R_i I$.

**Conclusion.** $R_{eq} = R_1 + R_2$, $I = U/R_{eq}$, $U_i = R_i I$. Analyse d'unités : Ω, A, V ✓.
:::

## Exercice 6 — Tableau U, I, R, P

**Difficulté : 3/5**

Compléter le tableau :

| Récepteur | U (V) | I (A) | R (Ω) | P (W) |
|---|---|---|---|---|
| résistance 60 Ω sous 12 V | 12 | ? | 60 | ? |
| lampe 46 W sous 230 V | 230 | ? | ? | 46 |
| LED 3,6 W sous 12 V | 12 | ? | ? | 3,6 |

**Solution.** Résistance : I = 0,20 A, P = 12 × 0,20 = 2,40 W. Lampe : I = 46/230 = 0,20 A, R = 230/0,20 = 1150 Ω. LED : I = 3,6/12 = 0,30 A, R = 12²/3,6 = 40,0 Ω.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
rows = [("résistance 60 Ω sous 12 V", 12.0, 12 / 60, 60.0, 12 * 12 / 60),
        ("lampe 46 W sous 230 V", 230.0, 0.20, 230 * 0.2 / 0.2, 46.0),
        ("LED 3,6 W sous 12 V", 12.0, 3.6 / 12, 12 ** 2 / 3.6, 3.6)]
for nom, U, I, R, P in rows:
    print(nom, ": U =", fr(U, 1), "V ; I =", fr(I, 2), "A ; R =", fr(R, 1),
          "Ω ; P =", fr(P, 1), "W")
```

::: demonstration
**Données.** Deux des quatre grandeurs $U$, $I$, $R$, $P$.

**On cherche.** Les autres.

**Raisonnement.** Démonstration directe : $U = R\,I$ et $P = U\,I$ : deux relations, donc deux grandeurs suffisent.

**Conclusion.** $I = U/R = P/U$ ; $R = U/I = U^2/P$ ; $P = U\,I$. Analyse d'unités : A, Ω, W ✓.
:::

## Exercice 7 — Généralisation littérale : puissance et énergie en continu

**Difficulté : 5/5**

Pour un récepteur de résistance $R$ sous tension $U$ et parcouru par $I$, pendant une durée $t$ :

1. Exprimer littéralement $P$ de trois façons (avec U et I, avec R et I, avec U et R), puis $E$.
2. Application : moteur du tapis (U = 24 V, I = 2,5 A, t = 8 h) — retrouver R, P, E, coût.
3. Ouverture : le secteur est à 230 V, 50 Hz ; calculer la période T de la tension (lien chapitre 10 : $f = 1/T$).

**Solution.**

1. $P = U\,I = R\,I^2 = U^2/R$ (car $U = R\,I$) ; $E = P\,t = U\,I\,t$ (J) ; en kWh : $E_{kWh} = P_{kW}\,t_h$.
2. R = 9,60 Ω ; P = 60,0 W ; E = 1 728 000 J = 0,48 kWh ; coût 0,12 EUR/jour.
3. $T = 1/50 = 20\,ms$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
U, I, R = 24.0, 2.5, 24.0 / 2.5
print("P = U.I =", fr(U * I, 1), "W ; aussi P = R.I^2 =", fr(R * I ** 2, 1),
      "W ; et P = U^2/R =", fr(U ** 2 / R, 1), "W")
t = 8.0 * 3600
print("E = P.t = U.I.t =", format(int(U * I * t), ",d").replace(",", " "),
      "J =", fr(U * I * t / 3.6e6, 2), "kWh")
print("T secteur 50 Hz : T = 1/f =", fr(1 / 50 * 1000, 1), "ms")
```

::: demonstration
**Données.** Récepteur $R$ sous $U$, traversé par $I$, durée $t$.

**On cherche.** $P$ et $E$.

**Raisonnement.** Démonstration directe : $P = U\,I$ (définition) ; avec $U = R\,I$ : $P = R\,I^2$ et $P = U^2/R$ ; puis $E = P\,t$.

**Conclusion.** $P = U\,I = R\,I^2 = U^2/R$ (W) ; $E = U\,I\,t$ (J ou kWh). Analyse d'unités : V·A = W ; W·s = J ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle tension aux bornes de 50 Ω parcourus par 0,2 A ?
2. Où place-t-on un ampèremètre ?
3. Combien coûtent 10 kWh à 0,25 EUR le kWh ?
4. Que valent deux résistances de 100 Ω et 220 Ω en série ?
5. Un moteur suit-il la loi d'Ohm ?

**Solution**

1. $50 \times 0{,}2 = 10\,V$. À revoir : [Exercice 1 — Loi d'Ohm](#exercice-1-loi-d-ohm).
2. En série, dans le fil. Le voltmètre se place en parallèle. À revoir : [Pièges classiques](#pieges-classiques).
3. $10 \times 0{,}25 = 2{,}50$ EUR. À revoir : [Exemple travaillé](#exemple-travaille).
4. $100 + 220 = 320\,\Omega$. À revoir : [Exercice 5 — Deux résistances en série](#exercice-5-deux-resistances-en-serie).
5. Non. Le rapport $U/I$ change avec sa vitesse et sa charge ; on parle de résistance équivalente en un point de fonctionnement. À revoir : [Tension, intensité, résistance](#tension-intensite-resistance).

## L'essentiel

- **Tension** U (V, aux bornes), **intensité** I (A, dans le fil), **résistance** R (Ω = V/A).
- **Loi d'Ohm** : $U = R\,I$ ; graphe U(I) = droite de pente R.
- **Puissance** : $P = U\,I = R\,I^2 = U^2/R$ (W) ; **énergie** : $E = P\,t = U\,I\,t$ (J ; kWh = kW×h ; 1 kWh = 3,6 MJ).
- En série : $R_{eq} = R_1 + R_2 + \dots$ ; $U = U_1 + U_2 + \dots$
- Conversions avant le calcul : h → s, kW → W, mA → A, kWh → J (×3,6×10⁶).
- Coût : $C = E_{kWh} \times$ prix du kWh.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Intensité (loi d'Ohm) | $I = U/R$ | A | Exemple, ex. 1 |
| Tension aux bornes | $U = R\,I$ | V | Ex. 1, 5 |
| Puissance reçue | $P = U\,I = R I^2 = U^2/R$ | W | Exemple, ex. 2, 7 |
| Énergie | $E = P\,t$ (J) ; kWh = kW×h | J, kWh | Exemple, ex. 2, 4 |
| Coût | $C = E_{kWh} \times p$ | EUR | Ex. 4 (pivot) |
| Série | $R_{eq} = \sum R_i$ ; $U = \sum U_i$ | Ω, V | Ex. 5 |
| Lecture U(I) | pente = R | Ω | Ex. 3 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : signaux et capteurs, loi d'Ohm et loi des mailles.
- [L. Francis, *Courant, résistance et force électromotrice*, cours de physique, UCLouvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours11-resistances.pdf) : loi d'Ohm, puissance électrique et kWh.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : définition de l'ampère et unités dérivées.

## Vidéos et liens

- [Chaîne d'énergie — alimentation 24 V (3e technologie)](../../college/technologie-3eme/02-chaine-energie.md)
- [Énergie, kWh, coût, rendement (3e technologie)](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md)
