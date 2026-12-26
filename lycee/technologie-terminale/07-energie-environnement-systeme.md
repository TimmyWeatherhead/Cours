---
id: Timmy-TEC-TLE-EENV-001
titre: Énergie et environnement des systèmes industriels (ACV, bilan carbone)
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, énergie, rendement, ACV, bilan carbone, GES, scopes 1 2 3, ISO 14040, facteur d'émission, kWh, CO₂ éq]
ordre: 7
resume: Toute machine consomme de l'énergie : on dresse son bilan énergétique (P = E/t, rendements en cascade η = Π ηi) et son bilan carbone (émissions = activité × facteur d'émission, scopes 1-2-3). L'analyse du cycle de vie (ACV, ISO 14040) évalue tous les impacts d'un système, de la matière première à la fin de vie. Fil rouge : la cellule de palettisation (convoyeur 48 W, robot 0,5 kW, automate 5 W ; ~350 kWh/an, ~20 kg CO₂ éq/an en usage).
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [énergie : sources, conversions, rendement (3e)](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · [chaîne d'énergie et rendements (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) · [développement durable, ACV et sécurité (2de)](../technologie-seconde/10-developpement-durable-acv-securite.md) · [machines électriques et rendement (1re)](../technologie-premiere/03-machines-electriques-rendement.md) · **Sert à** : [maintenance prédictive, GMAO, jumeau numérique](08-maintenance-predictive.md) · [développement durable et écoconception (ch. 10)](10-developpement-durable-ecoconception.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · énergie, puissance et rendement d'une chaîne de conversion ; énergie électrique

> **Au-delà du programme** · L'analyse du cycle de vie et le bilan des gaz à effet de serre sont traités en spécialité ingénierie, innovation et développement durable, puis après le bac.

**À la fin de ce cours, vous saurez :**

- convertir des kilowattheures en joules (exercices 1 et 5) ;
- calculer un rendement global (exercices 2, 3 et 7) ;
- faire le bilan d'énergie d'un système, poste par poste (exercice 7) ;
- calculer un bilan carbone (exercices 4 et 7) ;
- calculer le coût de l'électricité (exercice 6) ;
- nommer les étapes d'une analyse du cycle de vie.

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le bilan énergétique suit la puissance le long de la chaîne

Le réseau fournit $P_{absorbée}$, puis chaque étage en perd une partie en chaleur : variateur, moteur, mécanique. Chacun a un rendement $\eta_i$. Le **rendement global** est le produit des rendements en cascade. L'**énergie** consommée sur une durée $t$ vaut $E = P \times t$ : c'est elle que facture le fournisseur (en kWh).

![La puissance diminue le long de la chaîne : 48 W pris au réseau, 45,6 W après le variateur, 34,2 W après le moteur, 30,8 W utiles après la mécanique](img/07-bilan-energie.svg)

::: facile
La puissance se transforme à chaque étage.
Chaque étage a un rendement plus petit que 1.
Le rendement global est le produit des rendements.
L'énergie est la puissance multipliée par la durée.
Le fournisseur facture en kilowattheures (kWh).
:::

## L'ACV regarde le système sur tout son cycle de vie

L'**ACV** (analyse du cycle de vie) suit un système de l'extraction des matières premières jusqu'à la fin de vie. Les normes ISO 14040 et 14044 la décrivent en quatre phases :

1. fixer l'objectif et le périmètre ;
2. faire l'inventaire des matières, de l'énergie et des rejets ;
3. évaluer les impacts : climat, ressources, santé ;
4. interpréter et chercher des améliorations.

![Les cinq étapes de la vie de la cellule, de l'extraction à la fin de vie, et le bilan annuel : 200 kg pour la construction contre 19,85 kg pour l'électricité](img/07-acv-cycle.svg)

::: facile
On suit le produit du début à la fin.
On extrait la matière, on fabrique, on transporte.
On utilise, puis on recycle.
Chaque étape a un effet sur la planète.
On cherche l'étape qui pèse le plus.
:::

## Le bilan carbone compte les gaz à effet de serre 
Le **bilan carbone** exprime les GES (gaz à effet de serre) en **kg CO₂ éq** (kilogrammes équivalents de CO₂). On multiplie chaque activité par son FE (facteur d'émission), puis on additionne : $B = \sum A_i \times FE_i$.

On range les émissions en trois périmètres, appelés **scopes** :

- **scope 1** : ce qu'on brûle sur place ;
- **scope 2** : l'électricité achetée ;
- **scope 3** : tout le reste, dont les matières, le transport et la fin de vie.

Dans ce cours, on prend 0,057 kg CO₂ éq par kWh d'électricité en France. Cette valeur change chaque année : on vérifie toujours sa date.

::: facile
Le bilan carbone compte les gaz qui réchauffent la planète.
Chaque activité en rejette une certaine quantité.
On multiplie, puis on additionne.
Le scope 1 est ce qu'on brûle sur place.
Le scope 2 est l'électricité achetée.
Le scope 3 est tout le reste.
:::

> **À retenir** : un système se juge sur son énergie, $E = P\,t$, et sur son carbone, $B = \sum A_i \times FE_i$. On regarde toute sa vie, pas seulement son usage.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Puissance | $P$ | $P = \dfrac{E}{t}$ | W |
| Énergie | $E$ | $E = P \, t$ | J (ou kWh : 1 kWh = 3,6 MJ) |
| Rendement d'un étage | $\eta_i$ | $\eta_i = \dfrac{P_{utile}}{P_{absorbée}}$ | sans unité (0-1) |
| Rendement global | $\eta_g$ | $\eta_g = \prod_i \eta_i$ | sans unité |
| Bilan carbone | $B$ | $B = \sum_i A_i \times FE_i$ | kg CO₂ éq |
| Énergie en kWh | $E_{kWh}$ | $E_{kWh} = P_{kW} \times t_h$ | kWh |

## L'énergie se calcule puissance × durée

$$E = P \times t \qquad P = \frac{E}{t}$$

**Ce que cela représente.**

- **Données.** Convoyeur de la cellule : $P = 48\,\text{W} = 0{,}048\,\text{kW}$, fonctionnement $8\,\text{h/jour} \times 220\,\text{j/an}$.
- **Résultat.** $E = 0{,}048 \times 8 \times 220 = 84{,}48\,\text{kWh/an}$ ; en joules : $84{,}48 \times 3{,}6 \times 10^{6} = 3{,}04 \times 10^{8}\,\text{J/an}$.
- **Interprétation.** C'est la même énergie, écrite avec deux unités. Le kWh sert sur la facture ; le joule est l'unité du SI.

::: demonstration Énergie annuelle du convoyeur, en kWh puis en joules
**Données.** $P = 48\,\text{W}$, $t = 8 \times 220 = 1\,760\,\text{h/an}$.

**On cherche.** $E$ en kWh et en J.

**Raisonnement.** Démonstration directe : $E = P t$, avec conversion kW et kWh → J.
**Étape 1, en kWh.** $P = 0{,}048\,\text{kW}$ ; $E = 0{,}048 \times 1\,760 = 84{,}48\,\text{kWh}$.
**Étape 2, conversion SI.** $1\text{ kWh} = 3{,}6 \times 10^{6}\,\text{J}$.
**Étape 3, en joules.** $E = 84{,}48 \times 3{,}6 \times 10^{6} = 3{,}041 \times 10^{8}\,\text{J}$.
:::: calcul Énergie du convoyeur sur un an
- [4] P = 48 W = 0,048 kW ; t = 8 h/j x 220 j = 1 760 h.
- [4] E = 0,048 kW x 1 760 h = 84,48 kWh.
- [3] Conversion : 1 kWh = 3,6 x 10^6 J.
- [2] E = 84,48 x 3,6 x 10^6 J = 3,041 x 10^8 J.
- [1] E = 84,48 kWh/an = 3,04 x 10^8 J/an.
::::

**Conclusion.** $E = 84{,}48\,\text{kWh/an} = 3{,}04 \times 10^{8}\,\text{J/an}$. Analyse d'unités : kW × h = kWh ✓ ; kWh × J/kWh = J ✓.

**Source.** [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf)
:::

## Le rendement global est le produit des rendements

$$\eta_g = \prod_i \eta_i = \frac{P_{utile}}{P_{absorbée}}$$

**Ce que cela représente.**

- **Données.** Chaîne du convoyeur : variateur $\eta_1 = 0{,}95$, moteur $\eta_2 = 0{,}75$, mécanique (réducteur + tapis) $\eta_3 = 0{,}90$ ; $P_{absorbée} = 48\,\text{W}$.
- **Résultat.** $\eta_g = 0{,}95 \times 0{,}75 \times 0{,}90 = 0{,}641$ ; $P_{utile} = 0{,}641 \times 48 = 30{,}8\,\text{W}$.
- **Interprétation.** Sur 48 W absorbés, 30,8 W font avancer le tapis. Les 17,2 W restants partent en chaleur dans les trois étages.

## Le bilan carbone somme activité × facteur d'émission

$$B = \sum_i A_i \times FE_i$$

**Ce que cela représente.**

- **Données.** Usage de la cellule : électricité $A = 348\,\text{kWh/an}$ (convoyeur 84,48 + robot 220 + automate 43,8) ; FE de l'électricité : $FE = 0{,}057\,\text{kg CO}_{2}\text{éq/kWh}$.
- **Résultat.** Électricité (scope 2) : $B_2 = 348{,}28 \times 0{,}057 = 19{,}85\,\text{kg CO}_{2}\text{éq/an}$. Construction (scope 3) : 500 kg de matériaux à 4 kg CO₂ éq/kg, répartis sur 10 ans, donc $B_3 = \dfrac{500 \times 4}{10} = 200\,\text{kg CO}_{2}\text{éq/an}$.
- **Interprétation.** Le total approche 220 kg CO₂ éq/an, dont 91 % pour la **construction**. Le facteur 4 est une moyenne supposée. Le meilleur levier est de faire durer la cellule.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $P$ | puissance (W) | 48 W (convoyeur) |
| $E$ | énergie (J ou kWh) | 84,48 kWh/an |
| $\eta_i$, $\eta_g$ | rendement étage / global | 0,95... ; 0,641 |
| $B$ | bilan carbone (kg CO₂ éq) | ~220 kg/an |
| $A_i$, $FE_i$ | activité, facteur d'émission | 348,28 kWh ; 0,057 kg/kWh |
| scopes 1, 2, 3 | sur place, électricité, reste | 0 ; 19,85 ; 200 kg/an |

## Le regard du Système international

Les grandeurs de l'énergie s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : joule $1\text{J} = 1\text{N·m} = 1\text{W·s}$, watt $1\text{W} = 1\text{J/s}$. Le kWh et le kg CO₂ éq ne sont **pas** des unités SI : on les convertit avant de comparer.

**L'énergie du convoyeur, en joules SI.** $P = 48\,\text{W}$, $t = 8\,\text{h} = 8 \times 3\,600\,\text{s} = 28\,800\,\text{s}$ (conversion h → s avant le calcul) :

$$E = P \times t = 48\,\text{W} \times 28\,800\,\text{s} = 1\,382\,400\,\text{J} = 1{,}3824\,\text{MJ/jour}$$

et $1{,}3824\,\text{MJ} \times 220\,\text{j} = 304{,}13\,\text{MJ} = 84{,}48\,\text{kWh}$ ✓ ($1\text{ kWh} = 3{,}6\,\text{MJ}$). **L'énergie du robot** : $P = 0{,}5\,\text{kW} = 500\,\text{W}$, 2 h/j = 7 200 s, 220 j :

$$E_{robot} = 500 \times 7\,200 \times 220 = 7{,}92 \times 10^{8}\,\text{J} = 792\,\text{MJ} = 220\,\text{kWh/an}$$

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $E = P \, t$ | $P$ en W, $t$ en s | $\text{W} \times \text{s} = \text{J}$ ✓ |
| $P = E/t$ | $E$ en J, $t$ en s | $\text{J/s} = \text{W}$ ✓ |
| $\eta_g = \prod \eta_i$ | sans unité | sans unité (0-1) ✓ |
| $E_{kWh} = P_{kW} \times t_h$ | kW, h | kWh (× 3,6 MJ = J) ✓ |
| $B = \sum A_i FE_i$ | $A_i$ en kWh, $FE_i$ en kg CO₂ éq/kWh | kWh × kg/kWh = kg CO₂ éq ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : convertir avant de calculer (h → s, kW → W, kWh → J). Puis calculer en unités SI ; le kWh et le kg CO₂ éq restent des unités usuelles hors SI.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : énergie,<br/>conversions, rendement"] --> B["2de : chaîne d'énergie,<br/>ACV (ch. 10)"]
    B --> C["Tle : bilan énergie,<br/>ACV ISO 14040, carbone"]
    C --> D["Maintenance prédictive<br/>(ch. 8)"]
    C --> E["Écoconception,<br/>économie circulaire (ch. 10)"]
```

En 3e, les [conversions d'énergie](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) posaient $E = P t$ et le rendement ; en 2de, la [chaîne d'énergie](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) calculait les rendements en cascade. Ce chapitre fait le **bilan d'énergie** de la cellule et son **bilan carbone**. Les améliorations sont au [chapitre 10](10-developpement-durable-ecoconception.md).

# Exemple travaillé

**Bilan énergétique et bilan carbone annuels de la cellule de palettisation.** La cellule fonctionne 8 h/jour, 220 jours/an. Postes : convoyeur $P_1 = 48\,\text{W}$ (8 h/j), robot $P_2 = 500\,\text{W}$ (2 h/j), automate et écran $P_3 = 5\,\text{W}$ (24 h/j, 365 j).

Chaîne du convoyeur : $\eta_{var} = 0{,}95$, $\eta_{mot} = 0{,}75$, $\eta_{meca} = 0{,}90$. FE électricité : 0,057 kg CO₂ éq/kWh. Calculer l'énergie totale, le rendement global du convoyeur, la puissance utile, et le bilan carbone scope 2.

**Étape 1, les énergies annuelles.**

$$E_1 = 0{,}048 \times 8 \times 220 = 84{,}48\,\text{kWh} \; ; \; E_2 = 0{,}5 \times 2 \times 220 = 220\,\text{kWh} \; ; \; E_3 = 0{,}005 \times 24 \times 365 = 43{,}8\,\text{kWh}$$

$$E_{tot} = 84{,}48 + 220 + 43{,}8 = 348{,}28\,\text{kWh/an}$$

**Étape 2, le rendement global du convoyeur et la puissance utile.**

$$\eta_g = 0{,}95 \times 0{,}75 \times 0{,}90 = 0{,}641 \; ; \; P_{utile} = 0{,}641 \times 48 = 30{,}8\,\text{W}$$

**Étape 3, le bilan carbone scope 2.**

$$B_2 = 348{,}28 \times 0{,}057 = 19{,}85\,\text{kg CO}_{2}\text{éq/an}$$

**Étape 4, vérifier.** Ordre de grandeur : une ampoule de 40 W allumée toute l'année consomme 350 kWh environ. La cellule consomme autant ✓. Conversion : 348,28 kWh = 348,28 × 3,6 = 1 253,8 MJ = 1,25 GJ/an ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E1 = 0.048 * 8 * 220
E2 = 0.5 * 2 * 220
E3 = 0.005 * 24 * 365
Etot = E1 + E2 + E3
eta = 0.95 * 0.75 * 0.90
B2 = Etot * 0.057
print("E convoyeur =", fr(E1, 2), "kWh ; E robot =", fr(E2, 1),
      "kWh ; E automate =", fr(E3, 1), "kWh")
print("E totale =", fr(Etot, 2), "kWh/an =", fr(Etot * 3.6, 1),
      "MJ/an ; coût =", fr(Etot * 0.25, 2), "€/an")
print("eta global convoyeur =", fr(eta, 3), "; P utile =", fr(eta * 48, 1),
      "W ; B scope 2 =", fr(B2, 2), "kg CO₂ éq/an")
```

![Trois barres d'énergie par an : robot 220 kWh, convoyeur 84,48 kWh, automate 43,8 kWh ; total 348,28 kWh, 87 € et 19,85 kg d'équivalent CO₂](img/07-pivot-carbone.svg)

**Sur le schéma.**

- **Lecture.** Chaque barre donne l'énergie d'un poste sur un an. Leur somme vaut 348,28 kWh.
- **Interprétation.** Le robot consomme 63 % de l'énergie, alors qu'il tourne 2 h par jour. L'automate, dix fois moins puissant que le convoyeur, consomme pourtant la moitié de son énergie : il ne s'éteint jamais.

# Pièges classiques

> **Piège classique** : additionner des puissances sans les durées. Dire « la cellule consomme 48 + 500 + 5 = 553 W » donne une puissance maximale, pas une énergie. Il faut calculer $E = P \times t$ **par poste**, avec sa durée réelle. **Détection** : un bilan énergétique se fait poste par poste, en kWh.

> **Piège n°2** : confondre rendement global et somme des rendements. $\eta_g = 0{,}95 \times 0{,}75 \times 0{,}90 = 0{,}641$, pas 2,60. **Détection** : le produit de nombres < 1 est < 1 ; la somme n'a pas de sens physique ici.

> **Piège n°3** : oublier le scope 3 (construction) dans le bilan carbone. L'usage de la cellule ne fait que 19,85 kg CO₂ éq/an ; la construction amortie en fait ~200 kg/an : compter l'électricité seule fausse la décision. **Détection** : toujours demander les trois scopes.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Énergie simple

**Difficulté : 1/5**

Une lampe de 10 W fonctionne 5 h. Calculer l'énergie en kWh puis en MJ.

**Solution**

$$E = 0{,}010\,\text{kW} \times 5\,\text{h} = 0{,}05\,\text{kWh} = 0{,}05 \times 3{,}6 = 0{,}18\,\text{MJ}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E = 0.010 * 5
print("E = 0,010 kW x 5 h =", fr(E, 2), "kWh =", fr(E * 3.6, 2), "MJ")
```

::: demonstration
**Données.** $P = 10\,\text{W} = 0{,}010\,\text{kW}$, $t = 5\,\text{h}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe : $E = P t$ ; 1 kWh = 3,6 MJ.

**Conclusion.** $E = 0{,}05\,\text{kWh} = 0{,}18\,\text{MJ}$. Analyse d'unités : kW·h = kWh ✓.
:::

## Exercice 2 — Rendement d'un étage

**Difficulté : 2/5**

Un moteur absorbe 800 W et fournit 600 W. Calculer son rendement.

**Solution**

$$\eta = \frac{600}{800} = 0{,}75 = 75\,\%$$

```python run
print("eta = 600 / 800 =", 600 / 800 * 100, "%")
```

::: demonstration
**Données.** $P_{abs} = 800\,\text{W}$, $P_{utile} = 600\,\text{W}$.

**On cherche.** $\eta$.

**Raisonnement.** Démonstration directe : $\eta = P_{utile}/P_{absorbée}$.

**Conclusion.** $\eta = 0{,}75$. Analyse d'unités : W/W = 1 ✓.
:::

## Exercice 3 — Rendement global en cascade

**Difficulté : 3/5**

Trois étages de rendements 0,90 ; 0,80 ; 0,95. Calculer le rendement global et la puissance utile si $P_{absorbée} = 1\,000\,\text{W}$.

**Solution**

$$\eta_g = 0{,}90 \times 0{,}80 \times 0{,}95 = 0{,}684 \; ; \; P_{utile} = 684\,\text{W}$$

```python run
eta = 0.90 * 0.80 * 0.95
print("eta global =", eta, "; P utile =", eta * 1000, "W")
```

::: demonstration
**Données.** $\eta_1 = 0{,}90$, $\eta_2 = 0{,}80$, $\eta_3 = 0{,}95$, $P_{abs} = 1\,000\,\text{W}$.

**On cherche.** $\eta_g$, $P_{utile}$.

**Raisonnement.** Démonstration directe : $\eta_g = \prod \eta_i$ ; $P_{utile} = \eta_g P_{abs}$.

**Conclusion.** $\eta_g = 0{,}684$ ; $P_{utile} = 684\,\text{W}$. Analyse d'unités : W ✓.
:::

## Exercice 4 — Bilan carbone scope 2 simple

**Difficulté : 3/5**

Une machine consomme 1 200 kWh/an. FE = 0,057 kg CO₂ éq/kWh. Calculer le bilan carbone annuel.

**Solution**

$$B = 1\,200 \times 0{,}057 = 68{,}4\,\text{kg CO}_{2}\text{éq/an}$$

```python run
print("B = 1200 x 0,057 =", 1200 * 0.057, "kg CO₂ éq/an")
```

::: demonstration
**Données.** $A = 1\,200\,\text{kWh/an}$, $FE = 0{,}057\,\text{kg CO}_2\text{éq/kWh}$.

**On cherche.** $B$.

**Raisonnement.** Démonstration directe : $B = A \times FE$.

**Conclusion.** $B = 68{,}4\,\text{kg CO}_{2}\text{éq/an}$. Analyse d'unités : kWh × kg/kWh = kg CO₂ éq ✓.
:::

## Exercice 5 — Conversion kWh en J

**Difficulté : 4/5**

Convertir 84,48 kWh en joules, puis en MJ. Vérifier avec $E = P t$ ($P = 48\,\text{W}$, $t = 1\,760\,\text{h}$).

**Solution**

$$84{,}48\,\text{kWh} = 84{,}48 \times 3{,}6 \times 10^{6} = 3{,}041 \times 10^{8}\,\text{J} = 304{,}1\,\text{MJ}$$

Vérification : $t = 1\,760 \times 3\,600 = 6\,336\,000\,\text{s}$ ; $E = 48 \times 6\,336\,000 = 3{,}041 \times 10^{8}\,\text{J}$ ✓.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
E_kwh = 84.48
E_j = E_kwh * 3.6e6
E_verif = 48 * (1760 * 3600)
print("84,48 kWh =", fr(E_j, 0), "J =", fr(E_j / 1e6, 1),
      "MJ ; vérification P x t =", fr(E_verif, 0), "J")
```

::: demonstration
**Données.** $E = 84{,}48\,\text{kWh}$ ; $P = 48\,\text{W}$, $t = 1\,760\,\text{h}$.

**On cherche.** $E$ en J, et la vérification par $P t$.

**Raisonnement.** Démonstration directe : $1\text{ kWh} = 3{,}6 \times 10^{6}\,\text{J}$ ; $E = P t$ avec $t$ en s.

**Conclusion.** $E = 3{,}041 \times 10^{8}\,\text{J} = 304{,}1\,\text{MJ}$, identique par les deux chemins ✓. Analyse d'unités : J ✓.
:::

## Exercice 6 — Coût de l'énergie

**Difficulté : 4/5**

L'électricité coûte 0,25 €/kWh. La cellule consomme 348,28 kWh/an. Calculer son coût annuel. Quelle est sa part dans le coût de possession ? La cellule coûte 34 600 €, répartis sur 10 ans, plus 300 €/an d'entretien.

**Solution**

$$C_{elec} = 348{,}28 \times 0{,}25 = 87{,}07\,\text{€/an}$$

Coût de possession annuel : $C_{pos} = 3\,460 + 300 + 87{,}07 = 3\,847{,}07\,\text{€/an}$. Part de l'électricité : $\dfrac{87{,}07}{3\,847{,}07} \times 100 = 2{,}26\,\%$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Ce = 348.28 * 0.25
Cpos = 3460 + 300 + Ce
print("coût elec =", fr(Ce, 2), "€/an ; coût possession =", fr(Cpos, 2),
      "€/an ; part elec =", fr(Ce / Cpos * 100, 2), "%")
```

::: demonstration
**Données.** $E = 348{,}28\,\text{kWh/an}$, prix 0,25 €/kWh ; amortissement 3 460 €/an ; maintenance 300 €/an.

**On cherche.** $C_{elec}$ et sa part dans $C_{pos}$.

**Raisonnement.** Démonstration directe : $C_{elec} = E \times \text{prix}$ ; $C_{pos}$ est la somme de l'amortissement, de la maintenance et de $C_{elec}$.

**Conclusion.** $C_{elec} = 87{,}07\,\text{€/an}$ ; part 2,26 % de 3 847,07 €/an. Analyse d'unités : € ✓.
:::

## Exercice 7 — Bilan énergétique et carbone complet de la cellule (exercice pivot : ACV et bilan carbone)

**Difficulté : 5/5**

On dresse le bilan environnemental annuel de la cellule de palettisation (8 h/j, 220 j/an) : 

- convoyeur 48 W, 8 h/j ; robot 500 W, 2 h/j ; automate et écran 5 W, 24 h/j, 365 j ;
- rendements du convoyeur : variateur 0,95, moteur 0,75, mécanique 0,90 ;
- électricité : 0,057 kg CO₂ éq/kWh et 0,25 €/kWh ;
- construction : 500 kg de matériaux à 4 kg CO₂ éq/kg, pour 10 ans.

![Trois barres d'énergie par an : robot 220 kWh, convoyeur 84,48 kWh, automate 43,8 kWh ; total 348,28 kWh, 87 € et 19,85 kg d'équivalent CO₂](img/07-pivot-carbone.svg)

1. Calculer l'énergie totale annuelle (kWh et MJ) et le coût de l'électricité.
2. Calculer le rendement global du convoyeur, la puissance utile, et le bilan carbone scopes 2 et 3. Quel poste domine ?
3. Quelles actions réduisent l'empreinte carbone de la cellule ? Penser à la construction, à l'usage et à la fin de vie.

**Rappel.** L'énergie vaut $E = P t$ (avec $t$ en h pour des kWh, en s pour des J) ; le rendement global est le produit des rendements. Le bilan carbone vaut $B = \sum A_i FE_i$ avec les trois scopes ([énergie et environnement des systèmes industriels](07-energie-environnement-systeme.md), section « Les formules »). L'ACV suit les 4 phases de l'ISO 14040 (objectif, inventaire, impacts, interprétation).

**Solution**

1. **Énergie et coût.**

   $$E_{tot} = 84{,}48 + 220 + 43{,}8 = 348{,}28\,\text{kWh/an} = 1\,253{,}8\,\text{MJ/an} \; ; \; C_{elec} = 348{,}28 \times 0{,}25 = 87{,}07\,\text{€/an}$$

2. **Rendement et carbone.**

   $$\eta_g = 0{,}95 \times 0{,}75 \times 0{,}90 = 0{,}641 \; ; \; P_{utile} = 30{,}8\,\text{W}$$

   $$B_2 = 348{,}28 \times 0{,}057 = 19{,}85\,\text{kg CO}_{2}\text{éq/an} \; ; \; B_3 = \frac{500 \times 4}{10} = 200\,\text{kg CO}_{2}\text{éq/an}$$

   Total ≈ 220 kg CO₂ éq/an : c'est la **construction (scope 3)** qui domine (91 %), pas l'usage.

3. **Actions.** Faire durer la cellule 20 ans au lieu de 10 divise $B_3$ par 2 : 100 kg/an au lieu de 200. On peut aussi utiliser moins de matière, ou de la matière recyclée. Côté usage, on met le robot en veille, car il consomme 63 % de l'énergie.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E1, E2, E3 = 0.048 * 8 * 220, 0.5 * 2 * 220, 0.005 * 24 * 365
Etot = E1 + E2 + E3
eta = 0.95 * 0.75 * 0.90
B2 = Etot * 0.057
B3 = 500 * 4 / 10
print("E tot =", fr(Etot, 2), "kWh/an =", fr(Etot * 3.6, 1),
      "MJ ; coût elec =", fr(Etot * 0.25, 2), "€/an")
print("eta global =", fr(eta, 3), "; P utile =", fr(eta * 48, 1), "W")
print("B scope 2 =", fr(B2, 2), "kg CO2eq/an ; B scope 3 =", fr(B3, 1),
      "kg CO2eq/an ; total ~", fr(B2 + B3, 0), "kg/an (91 % construction)")
```

::: demonstration
**Données.** Postes et durées de la cellule ; rendements 0,95/0,75/0,90 ; FE 0,057 kg CO₂ éq/kWh. Construction 500 kg à 4 kg CO₂ éq/kg sur 10 ans ; prix 0,25 €/kWh.

**On cherche.** $E_{tot}$, $C_{elec}$, $\eta_g$, $P_{utile}$, $B_2$, $B_3$, les actions.

**Raisonnement.** Démonstration directe : formules d'énergie, de rendement en cascade et de bilan carbone par scope.
**Étape 1, énergie.** $E_{tot} = 348{,}28\,\text{kWh/an}$ ; coût 87,07 €/an.
**Étape 2, rendement.** $\eta_g = 0{,}641$ ; $P_{utile} = 30{,}8\,\text{W}$.
**Étape 3, carbone.** $B_2 = 19{,}85$ ; $B_3 = 200$ kg CO₂ éq/an ; la construction domine.

**Conclusion.** Environ 220 kg CO₂ éq/an, surtout pour la construction. On agit d'abord sur la durée de vie et sur la masse de matière. Analyse d'unités : kWh, MJ, W, kg CO₂ éq, € ✓.

**Source.** [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que vaut 1 kWh en joules ?
2. Comment obtient-on un rendement global ?
3. Que contient le scope 2 ?
4. Quelles sont les quatre phases d'une ACV ?
5. Pourquoi allonger la durée de vie de la cellule ?

**Solution**

1. 3 600 000 J, soit 3,6 MJ. À revoir : [L'énergie se calcule puissance × durée](#l-energie-se-calcule-puissance-duree).
2. On multiplie les rendements de chaque étage. À revoir : [Le rendement global est le produit des rendements](#le-rendement-global-est-le-produit-des-rendements).
3. Les émissions de l'électricité achetée. À revoir : [Le bilan carbone compte les gaz à effet de serre ](#le-bilan-carbone-compte-les-gaz-a-effet-de-serre).
4. Objectif, inventaire, impacts, interprétation. À revoir : [L'ACV regarde le système sur tout son cycle de vie](#l-acv-regarde-le-systeme-sur-tout-son-cycle-de-vie).
5. Sa construction pèse 91 % du bilan : on la répartit sur plus d'années. À revoir : [Le bilan carbone somme activité × facteur d'émission](#le-bilan-carbone-somme-activite-facteur-d-emission).

## L'essentiel

- **Bilan énergétique** : $E = P\,t$ poste par poste ; rendement global en cascade :
  - $\boldsymbol{\eta_g = \prod_i \eta_i = \dfrac{P_{utile}}{P_{absorbée}}}$
- **Unités** : $1\text{ kWh} = 3{,}6\,\text{MJ} = 3{,}6 \times 10^{6}\,\text{J}$ ; $P$ en W, $t$ en s pour des J.
- **ACV (ISO 14040/14044)** : 4 phases : objectif, inventaire, impacts, interprétation.
- **Bilan carbone** : $B = \sum A_i \times FE_i$ (kg CO₂ éq), scopes 1 (sur place), 2 (électricité), 3 (tout le reste) :
  - $\boldsymbol{B_{2} = E_{kWh} \times FE_{élec}}$ avec $FE_{élec} \approx 0{,}057\,\text{kg CO}_2\text{éq/kWh}$ en France
- Image mentale : la chaîne d'énergie avec ses rendements en cascade, et la barre du carbone, dominée ici par la construction.
- En GMP : la cellule doit consommer peu et durer longtemps.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une énergie | $E = P t$ (kWh ou J) | Ex. 1, 5, 7 |
| Rendement d'un étage | $\eta = P_{utile}/P_{abs}$ | Ex. 2 |
| Rendement global | $\eta_g = \prod \eta_i$ | Ex. 3, 7 |
| Bilan carbone | $B = A \times FE$ par scope | Ex. 4, 7 |
| Coût de l'énergie | $C = E_{kWh} \times \text{prix}$ | Ex. 6, 7 |
| ACV complète | ISO 14040 : 4 phases | Ce que la notion représente |

# Ressources et liens

## Sources du cours

- [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf) : la puissance et l'énergie.
- [ADEME, *Bilans GES*, méthode du bilan des gaz à effet de serre](https://bilans-ges.ademe.fr) : les facteurs d'émission et les scopes.
- [*Analyse du cycle de vie*, diaporama, université de Liège, 2022](https://orbi.uliege.be/bitstream/2268/291189/1/2022.03.10%20les%20amis%20du%20savoir%20-%20ACV.pdf) : les étapes d'une analyse du cycle de vie.
- [ADEME, *Base Empreinte*, facteurs d'émission](https://base-empreinte.ademe.fr/) : l'analyse du cycle de vie.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : l'énergie et les rendements en STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Énergie : sources, conversions, rendement (3e)](../../college/technologie-3eme/06-energie-sources-conversions-rendement.md) · [Chaîne d'énergie (2de)](../technologie-seconde/02-chaine-energie-preactionneurs-actionneurs.md) · [Machines électriques et rendement (1re)](../technologie-premiere/03-machines-electriques-rendement.md)
- [Cours — bilan carbone, ACV, scopes 1 2 3, kWh (recherche YouTube)](https://www.youtube.com/results?search_query=bilan+carbone+ACV+analyse+cycle+de+vie+scopes+1+2+3+kWh+cours)
