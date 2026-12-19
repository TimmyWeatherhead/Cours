---
id: Timmy-TEC-3EM-ESOU-001
titre: Énergie — sources, conversions, rendement
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, énergie, kWh, MJ, rendement, pertes, conversion, coût]
ordre: 6
resume: L'énergie se mesure en joules (SI) ; on utilise souvent le kWh (1 kWh = 3,6 MJ). Toute conversion a un rendement η = E_utile/E_absorbée ≤ 1 ; les pertes se dissipent en chaleur. On calcule l'énergie d'une journée E = P × t et son coût. Fil rouge : la cellule de palettisation, 1,5 kW pendant 8 h.
---

> **Fil rouge 1 (linéarité & proportionnalité) et 2 (grandeurs SI)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [objets communicants et IoT](08-objets-communicants-iot.md) (consommation des objets connectés) · [projet technique](10-projet-technique-cdcf-maquettage.md) (bilan énergétique du CdCF)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · formes et conversions d'énergie, efficacité énergétique, choix d'une source d'énergie

# Ce que la notion représente

## L'énergie se mesure, se convertit, se perd

L'**énergie** est ce qui permet de faire fonctionner la cellule : l'électricité du réseau est convertie en mouvement par le moteur, en dépression par le compresseur. Une partie se perd toujours en chaleur : c'est la **conservation de l'énergie** :

$$E_{absorbée} = E_{utile} + E_{pertes}$$

Le **rendement** mesure la part utile :

$$\eta = \frac{E_{utile}}{E_{absorbée}} \leq 1$$

::: facile
L'énergie se mesure en **joules (J)** dans le SI (Système international).
On utilise souvent le **kWh** : 1 kWh = 3,6 MJ (mégajoules).
Une conversion perd toujours un peu d'énergie.
Le **rendement** η = utile / absorbé est ≤ 1.
:::

## Sources d'énergie

La cellule est alimentée par le **réseau électrique** (mix de sources : nucléaire, renouvelables, fossiles selon les pays) et par un **compresseur** (électricité → air comprimé). Les sources se classent en **renouvelables** (soleil, vent, eau) et **non renouvelables** (charbon, pétrole, gaz, nucléaire). Le choix d'une source se fait sur le coût, le rendement et l'empreinte carbone.

::: facile
Le réseau électrique alimente la cellule en 230 V.
Le compresseur fournit l'air comprimé (6 bar).
Toute conversion a un rendement η ≤ 1.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Énergie | $E$ | $E = P \times t$ — proportionnalité [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md) | J (SI), kWh, MJ |
| Puissance | $P$ | $P = \dfrac{E}{t}$ | W (SI) |
| Rendement | $\eta$ | $\eta = \dfrac{E_{utile}}{E_{absorbée}}$ | sans unité |
| Pertes | $E_p$ | $E_p = E_{absorbée} - E_{utile}$ | J, kWh |
| Rendement d'une chaîne | $\eta_{tot}$ | $\eta_{tot} = \eta_1 \times \eta_2 \times \dots$ | sans unité |
| Coût | $C$ | $C = E_{kWh} \times \text{prix}_{kWh}$ | EUR |

## Le regard du Système international

- Le joule (J) est l'unité SI de l'énergie : $1\,J = 1\,W \times 1\,s = 1\,N·m$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Le wattheure (Wh) et le kWh sont des unités usuelles hors SI mais omniprésentes : $1\,kWh = 1000\,W \times 3600\,s = 3{,}6 \times 10^6\,J = 3{,}6\,MJ$ (puissances de 10 et préfixes k/M : [chapitre maths 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)). Donc $1\,MJ = 0{,}2778\,kWh$ (valeur approchée).
- Conversions à faire avant le calcul : $8\,h = 28\,800\,s$ ; $1{,}5\,kW = 1500\,W$.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $E = P t$ | W × s = J/s × s | J ✓ |
| $E_{kWh} = P_{kW} \times t_h$ | kW × h | kWh ✓ |
| $\eta = E_u/E_a$ | J / J | sans unité ✓ |
| $C = E_{kWh} \times p$ | kWh × EUR/kWh | EUR ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Chaîne d'énergie<br/>P, W, η (ch. 2)"] --> B["Bilan énergétique<br/>E = P t, kWh, pertes (ch. 6)"]
    B --> C["Coût et empreinte<br/>d'un objet connecté (ch. 8)"]
    B --> D["Bilan énergétique<br/>du CdCF (ch. 10)"]
```

Le chapitre 2 donnait la puissance instantanée (W) ; ce chapitre la « met à l'échelle du temps » : énergie = puissance × durée. C'est le fil 1 (proportionnalité) appliqué à l'énergie.

# Exemple travaillé

**Bilan énergétique d'une journée de la cellule.** La cellule absorbe $P = 1{,}5\,kW$ en fonctionnement, $8\,h$ par jour. La chaîne a trois étages de rendement : moteur $\eta_1 = 0{,}75$, transmission $\eta_2 = 0{,}90$, préhension $\eta_3 = 0{,}95$. Le kWh coûte $0{,}25\,EUR$. Calculer l'énergie absorbée en kWh, MJ et J, le rendement global, l'énergie utile, les pertes, et le coût journalier et annuel (220 jours).

**Étape 1, énergie absorbée en kWh.** $E = P \times t$ avec $P$ en kW et $t$ en h :

$$E_{abs} = 1{,}5 \times 8 = 12\,kWh$$

**Étape 2, conversions.** Chemin kWh → MJ : $E = 12 \times 3{,}6 = 43{,}2\,MJ$. Chemin SI direct : $P = 1500\,W$, $t = 8 \times 3600 = 28\,800\,s$, donc

$$E = 1500 \times 28\,800 = 43\,200\,000\,J = 43{,}2\,MJ \;✓$$

**Étape 3, rendement global.** Les étages sont en cascade, leurs rendements se multiplient :

$$\eta = 0{,}75 \times 0{,}90 \times 0{,}95 = 0{,}64125 \approx 0{,}641 \text{ (valeur approchée, soit } 64{,}1\,\%)$$

![Rendement d'une chaîne en cascade : 0,75 x 0,90 x 0,95 = 0,641, soit 64,1 %](img/06-rendements-chaine.svg)

**Étape 4, utile et pertes.**

$$E_{utile} = 12 \times 0{,}64125 = 7{,}695\,kWh \approx 7{,}7\,kWh\ \text{(valeur approchée)}$$

$$E_{pertes} = 12 - 7{,}695 = 4{,}305\,kWh \approx 4{,}3\,kWh\ \text{(valeur approchée)}$$

Contrôle : $7{,}695 + 4{,}305 = 12$ ✓ (conservation de l'énergie).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
P_kW, t_h = 1.5, 8.0
E_kWh = P_kW * t_h
E_MJ = E_kWh * 3.6
E_J = P_kW * 1000 * t_h * 3600
eta = 0.75 * 0.90 * 0.95
print("E abs =", fr(P_kW, 1), "kW x", fr(t_h, 0), "h =", fr(E_kWh, 1), "kWh =", fr(E_MJ, 1), "MJ =", format(int(E_J), ",d").replace(",", " "), "J")
print("eta = 0,75 x 0,90 x 0,95 =", fr(eta, 3), "; E utile =", fr(E_kWh * eta, 3), "kWh ; pertes =", fr(E_kWh * (1 - eta), 3), "kWh")
print("cout =", fr(E_kWh * 0.25, 2), "EUR/jour ; an =", fr(E_kWh * 0.25 * 220, 0), "EUR")
```

![Bilan d'une journée : 12 kWh absorbés (43,2 MJ) se répartissent en 4,3 kWh de pertes et 7,7 kWh utiles (rendement global 0,641 ; contrôle 12 = 7,695 + 4,305)](img/06-bilan-energie.svg)

![Conversions : 12 kWh = 43,2 MJ = 43 200 000 J (1 kWh = 3,6 MJ = 3 600 000 J)](img/06-conversions-kwh-mj-j.svg)

**Sur le graphe.**

- **Flèche haute.** Les pertes (chaleur du moteur, des frottements) : $4{,}3\,kWh$, soit environ $36\,\%$ de l'absorbé (pourcentage d'un tout : [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md)).
- **Flèche basse.** L'utile : $7{,}7\,kWh$ de mouvement des cartons.
- **Interprétation.** Le rendement global $0{,}641$ est le produit des trois étages.

**Étape 5, coût.** $C = 12 \times 0{,}25 = 3{,}00\,EUR/jour$, soit $3{,}00 \times 220 = 660\,EUR/an$. C'est un critère du CdCF (chapitre 10).

# Pièges classiques

> **Piège 1 — Multiplier des kW par des secondes.** $E = P \times t$ exige des unités cohérentes : kW avec h donne des kWh ; W avec s donne des J. $1{,}5\,kW \times 28\,800\,s = 43\,200\,kJ = 43{,}2\,MJ = 12\,kWh$ : kW × s donne des kJ, pas des J (d'où le facteur 1000 avec les joules). **Détection** : convertir d'abord ($1{,}5\,kW = 1500\,W$).

> **Piège 2 — Additionner les rendements.** $\eta_{tot} = 0{,}75 + 0{,}90 + 0{,}95$ serait absurde (> 1) : les rendements en cascade se **multiplient**. **Détection** : un rendement total est toujours ≤ chaque rendement.

> **Piège 3 — Oublier le facteur 3,6.** 1 kWh n'est pas 1 MJ : c'est 3,6 MJ. **Détection** : 1 kWh = 1000 W × 3600 s.

> **Piège 4 — Inverser utile et absorbé dans η.** $\eta = E_{utile}/E_{absorbée}$ ; écrire l'inverse donne un nombre > 1, impossible. **Détection** : η ≤ 1 toujours.

> **Piège 5 — Confondre énergie et puissance.** La facture facture des kWh (énergie), pas des kW (puissance). **Détection** : kW = débit, kWh = quantité.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Énergie d'un appareil

Un appareil de $P = 2{,}5\,kW$ fonctionne $t = 4\,h$. Calculer $E$ en kWh puis en MJ.

**Solution.** $E = 2{,}5 \times 4 = 10\,kWh = 10 \times 3{,}6 = 36\,MJ$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 2.5 * 4
print("E = P x t =", fr(2.5, 1), "kW x 4 h =", fr(E, 1), "kWh =", fr(E * 3.6, 0), "MJ")
```

::: demonstration
**Données.** $P$ (kW), $t$ (h).
**On cherche.** $E$.
**Raisonnement.** $E = P t$ ; conversion $1\,kWh = 3{,}6\,MJ$.
**Conclusion.** $E = P t$ (kWh) $= 3{,}6 \, P t$ (MJ). Analyse d'unités : kW × h = kWh ; kWh × 3,6 MJ/kWh = MJ ✓.
:::

## Exercice 2 (×2) — Conversions kWh ↔ MJ

Convertir $5\,kWh$ en MJ, et $72\,MJ$ en kWh.

**Solution.** $5 \times 3{,}6 = 18\,MJ$ ; $72 / 3{,}6 = 20\,kWh$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("5 kWh =", fr(5 * 3.6, 0), "MJ ; 72 MJ =", fr(72 / 3.6, 0), "kWh")
```

::: demonstration
**Données.** Une énergie en kWh ou en MJ.
**On cherche.** L'autre unité.
**Raisonnement.** $1\,kWh = 3{,}6 \times 10^6\,J = 3{,}6\,MJ$ ; donc $E_{MJ} = 3{,}6 \, E_{kWh}$ et $E_{kWh} = E_{MJ}/3{,}6$.
**Conclusion.** Facteur 3,6 entre kWh et MJ. Analyse d'unités : 1 kWh = 10³ W × 3600 s = 3,6×10⁶ J = 3,6 MJ ✓ (et 1 MJ = 0,2778 kWh, valeur approchée).
:::

## Exercice 3 (×2) — Rendement d'un chargeur

Un chargeur a un rendement $\eta = 0{,}80$ et fournit $E_{utile} = 8\,kWh$. Calculer l'énergie absorbée et les pertes.

**Solution.** $E_{abs} = E_{utile}/\eta = 8/0{,}80 = 10\,kWh$ ; pertes $= 10 - 8 = 2\,kWh$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Eu, eta = 8.0, 0.80
Ea = Eu / eta
print("E abs = E utile / eta =", fr(Ea, 1), "kWh ; pertes =", fr(Ea - Eu, 1), "kWh")
```

::: demonstration
**Données.** $E_u$, $\eta$.
**On cherche.** $E_a$, $E_p$.
**Raisonnement.** $\eta = E_u/E_a$ donc $E_a = E_u/\eta$ ; conservation : $E_p = E_a - E_u$.
**Conclusion.** $E_a = E_u/\eta$, $E_p = E_u(1/\eta - 1)$. Analyse d'unités : kWh/kWh = sans unité ✓.
:::

## Exercice 4 (×3) — Rendement d'une chaîne de trois étages

Une chaîne a $\eta_1 = 0{,}75$, $\eta_2 = 0{,}90$, $\eta_3 = 0{,}95$ et absorbe $E_a = 12\,kWh$. Calculer le rendement global, l'utile et les pertes.

**Solution.** $\eta_{tot} = 0{,}75 \times 0{,}90 \times 0{,}95 = 0{,}64125 \approx 64{,}1\,\%$ (valeur approchée). $E_u = 12 \times 0{,}64125 = 7{,}695\,kWh$ ; $E_p = 12 - 7{,}695 = 4{,}305\,kWh$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
eta = 0.75 * 0.90 * 0.95
Ea = 12.0
print("eta total =", fr(eta, 5), "=", fr(eta * 100, 1), "% ; E utile =", fr(Ea * eta, 3), "kWh ; pertes =", fr(Ea * (1 - eta), 3), "kWh")
```

::: demonstration
**Données.** $\eta_i$, $E_a$.
**On cherche.** $\eta_{tot}$, $E_u$, $E_p$.
**Raisonnement.** En cascade, $E_{u,i} = \eta_i E_{a,i}$ ; le produit télescope : $E_u = (\prod \eta_i) E_a$.
**Conclusion.** $\eta_{tot} = \prod \eta_i$, $E_u = \eta_{tot} E_a$, $E_p = (1 - \eta_{tot}) E_a$. Analyse d'unités : produit de nombres sans unité ✓.
:::

## Exercice 5 (×3) — Coût annuel de la cellule

La cellule consomme $12\,kWh/jour$, le kWh coûte $0{,}25\,EUR$, l'usine tourne $220$ jours/an. Calculer le coût journalier et annuel.

**Solution.** $C_{jour} = 12 \times 0{,}25 = 3{,}00\,EUR$ ; $C_{an} = 3{,}00 \times 220 = 660\,EUR/an$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("cout jour = 12 kWh x 0,25 EUR/kWh =", fr(12 * 0.25, 2), "EUR ; an (220 j) =", fr(12 * 0.25 * 220, 0), "EUR")
```

::: demonstration
**Données.** $E_{kWh}$, prix $p$ (EUR/kWh), $N$ jours.
**On cherche.** Les coûts.
**Raisonnement.** $C = E_{kWh} \times p$ par jour, puis × $N$.
**Conclusion.** $C_{an} = N \, p \, E_{kWh}$. Analyse d'unités : j × EUR/kWh × kWh = EUR ✓.
:::

## Exercice 6 (×4) — Pivot SI : puissance moyenne du tapis (lien ch. 1 et 2)

Le tapis exerce $P_{inst} = 36\,W$ pendant $2{,}0\,s$ pour déplacer un carton de $W = 72\,J$, à la cadence $c = 0{,}1\,carton/s$ (chapitre 1). Calculer la puissance moyenne du tapis par deux chemins : $P_{moy} = W \times c$ et $P_{moy} = P_{inst} \times \dfrac{t_{marche}}{t_{cycle}}$ avec $t_{cycle} = 10\,s$.

**Solution.** Chemin 1 : $P_{moy} = 72 \times 0{,}1 = 7{,}2\,W$. Chemin 2 : $P_{moy} = 36 \times \dfrac{2{,}0}{10{,}0} = 36 \times 0{,}2 = 7{,}2\,W$ ✓. Le tapis ne tourne que 20 % du temps : sa puissance moyenne est bien inférieure à sa puissance instantanée.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
W, c = 72, 0.1
print("P moyenne = W x c =", fr(W * c, 1), "W ; chemin 2 : P inst x duree/periode =", fr(36 * 2.0 / 10.0, 1), "W")
```

::: demonstration
**Données.** $W$ (J par carton), $c$ (carton/s) ; ou $P_{inst}$, $t_{marche}$, $t_{cycle}$.
**On cherche.** $P_{moy}$.
**Raisonnement.** $P_{moy} = W c$ (énergie × cadence) ; et $W = P_{inst} t_{marche}$, $c = 1/t_{cycle}$ ; donc $P_{moy} = P_{inst} t_{marche}/t_{cycle}$.
**Conclusion.** $P_{moy} = W c = P_{inst} \dfrac{t_{marche}}{t_{cycle}}$. Analyse d'unités : J × s⁻¹ = W ; W × s/s = W ✓.
:::

## Exercice 7 (×5) — Généralisation littérale : le bilan énergétique

Une machine absorbe $E_a$ avec un rendement $\eta$, fonctionne $t$ heures à la puissance $P$. Donner littéralement : $E_a$, $E_u$, $E_p$, et le coût $C$ si le kWh coûte $p$. Application : retrouver l'exemple travaillé ($P = 1{,}5\,kW$, $t = 8\,h$, $\eta = 0{,}64125$, $p = 0{,}25\,EUR/kWh$). Ouvrir vers le chapitre 10 : ce bilan entrera dans le CdCF (critère « coût de fonctionnement ≤ … »).

**Solution.** $E_a = P t$ ; $E_u = \eta P t$ ; $E_p = (1-\eta) P t$ ; $C = p \, P_{kW} \, t$. Application : $E_a = 12\,kWh$, $E_u = 7{,}695\,kWh$, $E_p = 4{,}305\,kWh$, $C = 3{,}00\,EUR/jour$ : on retrouve l'exemple. **Ouverture** : au chapitre 10, on exigera par exemple « coût < 4 EUR/jour » avec sa marge.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
def bilan(P, t, eta):
    Ea = P * t
    return Ea, Ea * eta, Ea * (1 - eta)
print("bilan(1,5 kW, 8 h, 0,641) : abs, utile, pertes =", [fr(x, 3) for x in bilan(1.5, 8, 0.64125)], "kWh")
```

::: demonstration
**Données.** $P$, $t$, $\eta$, $p$.
**On cherche.** Le bilan complet.
**Raisonnement.** $E_a = P t$ ; $\eta = E_u/E_a$ ; $E_a = E_u + E_p$ ; $C = p E_{kWh}$.
**Conclusion.** $E_u = \eta P t$, $E_p = (1-\eta) P t$, $C = p P_{kW} t$. Analyse d'unités : W × s = J ; EUR/kWh × kWh = EUR ✓.
:::

# Ce qu'il faut retenir

- $E = P \times t$ : J (SI) = W × s ; kWh = kW × h ; **1 kWh = 3,6 MJ = 3 600 000 J**.
- $\eta = E_{utile}/E_{absorbée} \leq 1$ ; chaîne en cascade : $\eta_{tot} = \prod \eta_i$ ; pertes $= E_a - E_u$.
- Coût : $C = E_{kWh} \times p_{kWh}$ (EUR).
- Puissance moyenne : $P_{moy} = W \times c = P_{inst} \times t_{marche}/t_{cycle}$.
- Toujours des unités cohérentes : kW+h → kWh ; W+s → J.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Énergie d'un appareil | $E = P t$ | kWh ou J | Exemple, ex. 1 |
| Conversion kWh ↔ MJ | × 3,6 ou ÷ 3,6 | — | Ex. 2 |
| Rendement d'un étage | $\eta = E_u/E_a$ | — | Ex. 3 |
| Rendement d'une chaîne | $\eta_{tot} = \prod \eta_i$ | — | Exemple, ex. 4 |
| Coût | $C = E_{kWh} \times p$ | EUR | Ex. 5 |
| Puissance moyenne | $P_{moy} = W c$ | W | Ex. 6 (pivot SI) |
| Bilan complet | $E_u = \eta P t$, $E_p = (1-\eta)P t$ | kWh | Ex. 7 |

# Ressources et liens

- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Unités SI : joule, watt (BIPM)](https://www.bipm.org/fr/measurement-units/si-base-units)
- [RTE — mix électrique et kWh (données publiques)](https://www.rte-france.com/)
- [Cours de technologie — énergie, rendement (recherche YouTube)](https://www.youtube.com/results?search_query=technologie+3eme+%C3%A9nergie+kWh+rendement+pertes)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
