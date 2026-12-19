---
id: Timmy-PHY-3EM-ENE-004
titre: Énergie : formes, transferts et conservation
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, énergie, joule, watt, kWh, puissance, conservation, rendement]
ordre: 4
resume: L'énergie se mesure en joules (J, unité SI) ; on rencontre souvent le kWh (1 kWh = 3,6 MJ). La puissance P = E/t se mesure en watts (W). L'énergie se transforme d'une forme à l'autre (électrique → mouvement → chaleur) sans jamais se créer ni disparaître : c'est la conservation de l'énergie. À l'atelier, la cellule de palettisation consomme 1,5 kW pendant 8 h.
---

> **Fil rouge 1 (linéarité) et 2 (grandeurs SI)** · **Vient de** : [masse volumique](01-constitution-matiere-masse-volumique.md), [mouvement et vitesse](02-mouvement-vitesse-referentiel.md) · **Sert à** : [circuits électriques](05-circuits-electriques-loi-ohm.md) (E = P·t, P = U·I) · [énergie, conversions, rendement (technologie)](../technologie-3eme/06-energie-sources-conversions-rendement.md) → énergie mécanique (2de)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · l'énergie et ses conversions : formes d'énergie, transferts, conservation, puissance, unités J et kWh

# Ce que la notion représente

## L'énergie se mesure en joules

L'**énergie** est ce qui permet de faire fonctionner les machines, de chauffer, d'éclairer. Dans le SI, elle se mesure en **joule (J)** : $1\,\text{J} = 1\,\text{N·m} = 1\,\text{W·s}$. Les factures d'électricité utilisent le **kilowattheure (kWh)** : $1\,\text{kWh} = 3{,}6\,\text{MJ} = 3{,}6 \times 10^6\,J$.

::: facile
L'énergie se mesure en **joule (J)**.
Sur la facture : le **kWh**. 1 kWh = 3 600 000 J.
:::

## Les formes d'énergie

- **énergie cinétique** (mouvement) : un carton lancé sur le tapis ;
- **énergie potentielle de position** : un carton en hauteur sur la palette ;
- **énergie électrique** : le courant du réseau 230 V ;
- **énergie thermique** (chaleur) : les pertes du moteur ;
- **énergie chimique** : dans les aliments, les batteries.

## Transferts et conservation

L'énergie passe d'un objet à un autre ou change de forme : c'est un **transfert**. Mais au total, elle ne se crée pas et ne disparaît pas :

$$E_{re\c{c}ue\ totale} = E_{c\acute{e}d\acute{e}e\ totale}$$

Dans la cellule de palettisation : électricité → mouvement du tapis (moteur) → chaleur (pertes). L'énergie utile est le mouvement ; le reste chauffe le moteur.

```mermaid
flowchart LR
    E["Énergie électrique<br/>(réseau)"] --> M["Moteur : énergie<br/>cinétique (tapis)"]
    E --> C["Pertes thermiques<br/>(chaleur)"]
    M --> A["Carton déplacé<br/>(travail mécanique)"]
```

## La puissance mesure le débit d'énergie

La **puissance** $P$ est l'énergie transférée par seconde :

$$P = \frac{E}{t}$$

Unité SI : le **watt (W)**, avec $1\,\text{W} = 1\,\text{J/s}$. Une cellule qui consomme $E = P \times t$ : avec $P = 1500\,W$ pendant $t = 8\,h = 28\,800\,s$ :

$$E = 1500 \times 28\,800 = 43\,200\,000\,J = 43{,}2\,MJ = 12\,kWh$$

> **À retenir** : l'énergie se mesure en joules (ou kWh), la puissance en watts, et on a toujours $E = P \times t$ — la même formule de proportionnalité que [maths ch. 1](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md).

# Les formules

## Énergie, puissance, durée

$$E = P \times t \qquad P = \frac{E}{t} \qquad t = \frac{E}{P}$$

**Ce que cela représente.**

- **Données.** La cellule de palettisation a une puissance $P = 1{,}5\,kW = 1500\,W$ et fonctionne $t = 8\,h$.
- **Méthode.** On convertit en unités SI : $t = 8 \times 3600 = 28\,800\,s$.
- **Résultat.**

  $$E = 1500 \times 28\,800 = 4{,}32 \times 10^7\,J = 43{,}2\,MJ$$

  soit $E = \frac{43{,}2}{3{,}6} = 12\,kWh$.

- **Interprétation.** En 8 h, la cellule consomme 12 kWh. À 0,25 €/kWh, cela coûte $12 \times 0{,}25 = 3{,}00$ €.

![1. La chaîne des conversions : 1500 W × 28 800 s = 43,2 MJ = 12 kWh. 2. Le coût : 12 kWh × 0,25 €/kWh = 3,00 €](img/energie-cellule.svg)

| Symbole | Signification | Unité SI | Usuel |
|---|---|---|---|
| $E$ | énergie | J | kWh (1 kWh = 3,6 MJ) |
| $P$ | puissance | W | kW |
| $t$ | durée | s | h, min |

## Le regard du Système international

- Unités de base : seconde (s), mètre (m), kilogramme (kg) (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Unités dérivées : $1\,\text{J} = 1\,\text{kg·m}^2\text{·s}^{-2} = 1\,\text{N·m} = 1\,\text{W·s}$ ; $1\,\text{W} = 1\,\text{J/s}$.
- Le kWh est hors SI mais omniprésent : $1\,\text{kWh} = 10^3\,\text{W} \times 3600\,\text{s} = 3{,}6\times 10^6\,\text{J} = 3{,}6\,\text{MJ}$ (préfixes k et M : [maths ch. 3](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md)).

**Tableau d'homogénéité.**

| Formule | Vérification |
|---|---|
| $E = P \times t$ | $W \times s = J$ ✓ |
| $P = U \times I$ (ch. 5) | $V \times A = W$ ✓ |
| conversion kWh → J | $kWh \times 3{,}6\times 10^6 = J$ ✓ |

**Règle.** Convertir avant : $8\,h = 28\,800\,s$, $1{,}5\,kW = 1500\,W$. Jamais de mélange h/W dans $E = P\,t$ en unités SI ; pour avoir des kWh, on peut aussi calculer $E_{kWh} = P_{kW} \times t_h$ directement.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Maths fil 1 :<br/>proportionnalité y = k x"] --> E["E = P × t<br/>(proportionnelle à t)"]
    E --> C["Circuits : P = U·I,<br/>E = P·t (ch. 5)"]
    E --> T["Technologie ch. 6 :<br/>rendements, pertes"]
    C --> S["Signaux et ondes (ch. 6)<br/>énergie transportée"]
```

La formule $E = P\,t$ est une **proportionnalité** (fil 1 des maths) : à puissance constante, l'énergie est proportionnelle à la durée. Le chapitre 5 applique cette formule au courant électrique ; la [technologie](../technologie-3eme/06-energie-sources-conversions-rendement.md) ajoute le rendement des conversions.

# Exemple travaillé

**Quel coût énergétique pour une journée de palettisation ?** La cellule consomme $P = 1{,}5\,kW$ en moyenne, fonctionne $8\,h$ par jour, et le kWh est facturé 0,25 €.

**Étape 1, calculer l'énergie en kWh.**

$$E = P \times t = 1{,}5 \times 8 = 12\,kWh$$

**Étape 2, vérifier en joules.** $E = 12 \times 3{,}6\times 10^6 = 4{,}32\times 10^7\,J = 43{,}2\,MJ$ ✓ (mêmes unités converties avant).

**Étape 3, calculer le coût.**

$$C = E \times \text{prix}_{kWh} = 12 \times 0{,}25 = 3{,}00\,€$$

```python run
P_kW, t_h, prix = 1.5, 8, 0.25
E_kWh = P_kW * t_h
print(f"E = {P_kW} kW × {t_h} h = {E_kWh} kWh = {E_kWh*3.6:.1f} MJ")
print(f"coût = {E_kWh} × {prix} = {E_kWh*prix:.2f} €")
```

![1. Barre de l'énergie : 12 kWh = 43,2 MJ pour 8 h à 1,5 kW. 2. Le coût : 3,00 €](img/energie-exemple-cout.svg)

**Sur le graphe.** Le panneau 1 montre la conversion kWh → MJ (× 3,6) ; le panneau 2 applique le prix au kWh : 12 × 0,25 = 3,00 €.

**Étape 4, interpréter.** 220 jours de production par an coûtent $220 \times 3{,}00 = 660\,€$ d'électricité pour cette cellule — un poste à surveiller dans le [CdCF du projet](../technologie-3eme/10-projet-technique-cdcf-maquettage.md).

# Pièges classiques

> **Piège 1** : confondre énergie (J, kWh) et puissance (W). « La cellule consomme 1,5 kW » est une puissance ; « elle a consommé 12 kWh » est une énergie **Détection :** kW = débit, kWh = quantité.

> **Piège 2** : calculer E = P × t avec des heures et des watts. $1500\,W \times 8\,h = 12\,000$ « J » est faux : convertir $t = 28\,800\,s$ d'abord, ou utiliser $P$ en kW et $t$ en h pour avoir des kWh **Détection :** unités SI d'abord, puis conversion du résultat.

> **Piège 3** : croire que l'énergie se perd. Dans les pertes, elle devient de la **chaleur** : elle n'est pas perdue, elle est transférée (moins utile) **Détection :** écrire le bilan complet, pas seulement la partie utile.

> **Piège 4** : confondre kWh et kW/h. Le kW/h n'existe pas : le kWh est un produit (kW × h) **Détection :** lire « kilowattheure » = kilowatt × heure.

> **Piège 5** : oublier le rendement dans un bilan. Si le moteur a un rendement de 85 %, 12 kWh électriques ne donnent pas 12 kWh mécaniques mais $12 \times 0{,}85 = 10{,}2\,kWh$ utiles **Détection :** préciser « utile » ou « absorbée » dans chaque bilan.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Difficulté : **×1** simple · **×2** moyen · **×3** confirmé · **×4** difficile · **×5** très difficile.

## Exercice 1 — Conversions J ↔ kWh (×1)

Convertir : 1. $3{,}6\,MJ$ en kWh ; 2. $7{,}2 \times 10^6\,J$ en kWh ; 3. $5\,kWh$ en J.

**Solution**

1. $3{,}6\,MJ = 3{,}6\times 10^6\,J = 1\,kWh$.
2. $7{,}2\times 10^6\,J = 2\,kWh$.
3. $5\,kWh = 5 \times 3{,}6\times 10^6 = 1{,}8\times 10^7\,J = 18\,MJ$.

Vérification : 1 kWh = 3,6 MJ, donc 5 kWh = 18 MJ ✓.

::: demonstration

**Données.** $1\,kWh = 10^3\,W \times 3600\,s$.

**On cherche.** Le facteur entre kWh et J.

**Raisonnement.**

$$1\,\text{kWh} = 10^3\,\text{W} \times 3600\,\text{s} = 3{,}6\times 10^6\,\text{J} = 3{,}6\,\text{MJ}$$

**Conclusion.** $1\,kWh = 3{,}6\times 10^6\,J$ ✓ (homogène : $W \times s = J$).

:::

```python run
print("3,6 MJ =", 3.6e6 / 3.6e6, "kWh")
print("7,2e6 J =", 7.2e6 / 3.6e6, "kWh")
print("5 kWh =", 5 * 3.6e6, "J =", 5 * 3.6, "MJ")
```

## Exercice 2 — Durée de fonctionnement d'une lampe (×2)

Une lampe de la cellule a une puissance $P = 100\,W$. Elle a consommé $E = 0{,}5\,kWh$. Pendant combien de temps a-t-elle fonctionné (en h, puis en s) ?

**Solution.** On inverse $E = P \times t$. Convertir : $E = 0{,}5 \times 3{,}6\times 10^6 = 1{,}8\times 10^6\,J$ et $P = 100\,W$.

$$t = \frac{E}{P} = \frac{1{,}8\times 10^6}{100} = 18\,000\,s = 5\,h$$

Vérification : $100\,W \times 5\,h = 0{,}1\,kW \times 5\,h = 0{,}5\,kWh$ ✓.

::: demonstration

**Données.** $E$ en J, $P$ en W.

**On cherche.** $t$.

**Raisonnement.** De $E = P\,t$, on divise par $P \neq 0$ :

$$t = \frac{E}{P}$$

**Conclusion.** $t = \dfrac{E}{P}$, homogène : $\dfrac{J}{W} = \dfrac{W·s}{W} = s$ ✓.

:::

```python run
E_J, P = 0.5 * 3.6e6, 100
t = E_J / P
print(f"t = {E_J:.0f}/{P} = {t:.0f} s = {t/3600} h")
```

## Exercice 3 — Puissance d'un moteur (×3)

Le moteur du tapis fournit une énergie $E = 2{,}16\,MJ$ en $t = 10\,min$. Calculer sa puissance en W, puis en kW.

**Solution.** $E = 2{,}16\times 10^6\,J$, $t = 10 \times 60 = 600\,s$.

$$P = \frac{E}{t} = \frac{2{,}16\times 10^6}{600} = 3600\,W = 3{,}6\,kW$$

Vérification : $3600\,W \times 600\,s = 2{,}16\times 10^6\,J$ ✓.

::: demonstration

**Données.** $E$ en J, $t$ en s.

**On cherche.** $P$.

**Raisonnement.** De $E = P\,t$, on divise par $t \neq 0$ :

$$P = \frac{E}{t}$$

**Conclusion.** $P = \dfrac{E}{t}$, homogène : $\dfrac{J}{s} = W$ ✓.

:::

```python run
E, t = 2.16e6, 600
P = E / t
print(f"P = {E:.0f}/{t} = {P:.0f} W = {P/1000} kW")
```

![La droite E = P t avec P = 3600 W : à t = 600 s, E = 2,16 MJ](img/energie-ex3-puissance.svg)

**Sur le graphe.** On lit $E = 2{,}16\,MJ$ pour $t = 600\,s$ ; la pente de la droite est la puissance, 3600 W.

## Exercice 4 — Bilan de la journée de la cellule (×4, exercice pivot : cellule de palettisation)

La cellule de palettisation fonctionne $8\,h$ à $P = 1{,}5\,kW$ (moyenne). Le rendement global de la chaîne d'énergie (moteur + transmissions, voir [technologie ch. 6](../technologie-3eme/06-energie-sources-conversions-rendement.md)) est $\eta = 0{,}80$. Le kWh est à 0,25 €.

1. Énergie absorbée (kWh et MJ).
2. Énergie utile (mécanique).
3. Énergie perdue en chaleur.
4. Coût de la journée ; coût annuel sur 220 jours.

**Solution.**

1. $E_{abs} = 1{,}5 \times 8 = 12\,kWh = 43{,}2\,MJ$.
2. $E_{utile} = \eta \times E_{abs} = 0{,}80 \times 12 = 9{,}6\,kWh$.
3. $E_{pertes} = 12 - 9{,}6 = 2{,}4\,kWh$ (en chaleur).
4. Coût jour : $12 \times 0{,}25 = 3{,}00\,€$ ; coût an : $220 \times 3{,}00 = 660\,€$.

::: demonstration

**Données.** $E_{abs}$, rendement $\eta$ (sans unité, $0 < \eta \leq 1$).

**On cherche.** $E_{utile}$ et $E_{pertes}$.

**Raisonnement.** Par définition du rendement : $\eta = \dfrac{E_{utile}}{E_{abs}}$, donc $E_{utile} = \eta\,E_{abs}$. La conservation de l'énergie donne :

$$E_{abs} = E_{utile} + E_{pertes} \Rightarrow E_{pertes} = (1 - \eta)\,E_{abs}$$

**Conclusion.** $E_{utile} = \eta\,E_{abs}$ et $E_{pertes} = (1-\eta)\,E_{abs}$ ✓ (homogène en joules).

:::

```python run
P, t, eta, prix, jours = 1.5, 8, 0.80, 0.25, 220
E_abs = P * t
E_utile = eta * E_abs
print(f"E_abs = {E_abs} kWh = {E_abs*3.6} MJ ; E_utile = {E_utile} kWh")
print(f"E_pertes = {E_abs - E_utile} kWh ; coût jour = {E_abs*prix:.2f} € ; an = {E_abs*prix*jours:.0f} €")
```

![Schéma de bilan : 12 kWh absorbés → 9,6 kWh utiles (mouvement) + 2,4 kWh perdus (chaleur), rendement 0,80](img/energie-ex4-bilan.svg)

**Sur le graphe.** La barre « absorbée » se sépare en « utile » (80 %) et « pertes » (20 %) : la somme redonne bien 12 kWh.

## Exercice 5 — Puissance en lettres, formule générale (×5, synthèse)

Un récepteur de puissance $P$ fonctionne pendant une durée $t$. Un deuxième récepteur de puissance $P' = 2P$ fonctionne pendant $t' = t/2$.

1. Exprimer les énergies $E$ et $E'$ en fonction de $P$ et $t$.
2. Montrer que $E = E'$. Que dire des puissances ?
3. Généralisation : deux récepteurs consomment la même énergie si $P_1 t_1 = P_2 t_2$. Illustrer avec un exemple chiffré.

**Solution.**

1. $E = P\,t$ et $E' = P'\,t' = 2P \times \frac{t}{2} = P\,t$.
2. $E = E' = P\,t$ : même énergie, mais le deuxième a une puissance double sur une durée moitié.
3. Exemple : 100 W pendant 5 h = 0,5 kWh ; 500 W pendant 1 h = 0,5 kWh.

::: demonstration

**Théorème.** Deux récepteurs consomment la même énergie si et seulement si le produit puissance × durée est le même :

$$E_1 = E_2 \iff P_1\,t_1 = P_2\,t_2$$

**Démonstration.** Par définition, $E_1 = P_1 t_1$ et $E_2 = P_2 t_2$. L'égalité $E_1 = E_2$ équivaut donc à $P_1 t_1 = P_2 t_2$. **Interprétation** : puissance et durée jouent des rôles symétriques (grandeurs inversement proportionnelles à énergie fixée). **Analyse d'unités** : $W \times s = J$ des deux côtés ✓.

:::

```python run
P, t = 100, 5
E1 = P * t / 1000
E2 = 2 * P * (t / 2) / 1000
print(f"E1 = {E1} kWh ; E2 = 2P × t/2 = {E2} kWh ; égaux : {E1 == E2}")
```

# Ce qu'il faut retenir

- L'**énergie** se mesure en **J** (SI) ou **kWh** : $\boldsymbol{1\,kWh = 3{,}6\,MJ = 3{,}6 \times 10^6\,J}$.
- La **puissance** se mesure en **W** : $\boldsymbol{1\,W = 1\,J/s}$.
- Lien fondamental (proportionnalité) :
  - $\boldsymbol{E = P \times t}$, $\boldsymbol{P = \dfrac{E}{t}}$, $\boldsymbol{t = \dfrac{E}{P}}$
- **Conservation de l'énergie** : $E_{re\c{c}ue} = E_{c\acute{e}d\acute{e}e}$ ; les « pertes » sont de la chaleur.
- Rendement : $\eta = \dfrac{E_{utile}}{E_{absorb\acute{e}e}} \leq 1$.
- Image mentale : l'énergie est de l'eau qui coule (J) ; la puissance est le débit (W).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Énergie consommée | $E = P \times t$ (unités SI d'abord) | Exemple travaillé |
| Puissance d'un appareil | $P = \frac{E}{t}$ | Exercice 3 |
| Durée de fonctionnement | $t = \frac{E}{P}$ | Exercice 2 |
| Convertir kWh ↔ MJ | × 3,6 | Exercice 1 |
| Bilan avec rendement | $E_{utile} = \eta E_{abs}$ | Exercice 4 |

# Ressources et liens

- [éduscol — enseigner au cycle 4 (programme de physique-chimie)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [BIPM — les 7 unités de base du SI](https://www.bipm.org/fr/measurement-units/si-base-units)
- [YouTube — énergie, puissance, kWh, 3e](https://www.youtube.com/results?search_query=%C3%A9nergie+puissance+kWh+3%C3%A8me+cours)
- [YouTube — conservation de l'énergie, transferts](https://www.youtube.com/results?search_query=conservation+%C3%A9nergie+transferts+3%C3%A8me)
- [Énergie, conversions et rendement (technologie 3e, ch. 6)](../technologie-3eme/06-energie-sources-conversions-rendement.md)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
