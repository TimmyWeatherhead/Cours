---
id: Timmy-PHY-TLE-SORG-001
titre: Synthèses organiques : rendement, étapes et chimie verte
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, physique-chimie, synthèse organique, rendement, chimie verte, économie d'atomes, facteur E, catalyse]
ordre: 2
resume: Une synthèse organique suit des étapes obligées : transformation, séparation, purification, analyse du produit. Son rendement η = n_exp/n_théo (en %) se calcule avec le réactif limitant. La chimie verte évalue une synthèse par l'économie d'atomes E_a et le facteur E (masse de déchets par masse de produit), pour choisir la voie la plus propre en atelier.
---

> **Fil rouge 2 (constitution et transformations de la matière)** · **Vient de** : [spectroscopies UV-visible, IR et RMN](01-structure-matiere-spectroscopies.md) · [avancement, réactif limitant, rendement (2de)](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md) · **Sert à** : [équilibres chimiques](03-equilibres-chimiques.md)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Constitution et transformations de la matière » : étapes d'un protocole de synthèse, rendement, optimisation de la vitesse et du rendement, stratégie de synthèse multi-étapes, synthèses respectueuses de l'environnement

> **Au-delà du programme** · l'économie d'atomes et le facteur E sont deux outils de calcul de la chimie verte. Le programme demande de comparer des procédés pour réduire leur impact. Il n'impose pas ces deux outils.

**À la fin de ce cours, vous saurez :**

- trouver le réactif limitant et la masse théorique (exercices 1 et 2) ;
- calculer un rendement et une économie d'atomes (exercices 2 et 3) ;
- mesurer les déchets d'un procédé avec le facteur E (exercice 4) ;
- traiter une réaction dont les coefficients diffèrent (exercice 5) ;
- choisir entre deux voies de synthèse (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les quatre étapes d'une synthèse

Fabriquer une espèce chimique ne se résume pas à « faire réagir ». Une synthèse industrielle ou de laboratoire suit quatre étapes, dans cet ordre :

1. **Transformation** : on fait réagir les réactifs (souvent avec un catalyseur et un solvant, à température contrôlée) ;
2. **Séparation** : on isole le produit brut du milieu réactionnel (filtration, décantation, extraction liquide-liquide) ;
3. **Purification** : on élimine les impuretés (recristallisation, distillation, chromatographie) ;
4. **Analyse** : on identifie le produit et on contrôle sa pureté par spectroscopie ([UV-visible, IR, RMN](01-structure-matiere-spectroscopies.md)).

![1. Schéma des quatre étapes d'une synthèse : transformation (réactifs + catalyseur), séparation, purification, analyse par spectroscopies. 2. Le rendement compare la quantité de produit obtenue n_exp à la quantité théorique n_théo : η = 60 % dans l'exemple](img/02-etapes-synthese.svg)

À l'atelier GMP, on synthétise par exemple des esters utilisés comme solvants dégraissants pour le nettoyage des ventouses du robot de la cellule de palettisation. La qualité du produit final se contrôle par IR (pureté) et le rendement se calcule sur la balance.

::: facile
Une synthèse suit 4 étapes.
On transforme, on sépare, on purifie, on analyse.
Le rendement compare le produit obtenu au produit prévu.
Un bon rendement vaut par exemple 60 %.
La chimie verte vise moins de déchets.
:::

## Pourquoi le rendement n'atteint-il jamais 100 % ?

Le **rendement** $\eta$ compare la quantité de produit réellement obtenue $n_{exp}$ à la quantité théorique $n_{théo}$ que donnerait la réaction si elle était totale et sans perte :

$$\eta = \frac{n_{exp}}{n_{théo}} \times 100\ \%$$

Il est inférieur à 100 % à cause des pertes mécaniques (transvasements, filtration), de la réaction incomplète (équilibre, voir [chapitre 03](03-equilibres-chimiques.md)) et des réactions parasites. En industrie, on cherche à la fois un bon rendement **et** une bonne sélectivité (un seul produit parmi plusieurs possibles).

::: facile
Un rendement de 100 % est un idéal.
Certaines réactions s'arrêtent avant la fin.
Chaque lavage emporte un peu de produit.
Le rendement compare le produit obtenu au maximum possible.
:::

> **À retenir** : le rendement d'une synthèse vaut $\eta = n_{exp}/n_{théo} \times 100\ \%$ ; la chimie verte évalue la synthèse par l'économie d'atomes $E_{\text{at}}$ et le facteur $E = m_{\text{déchets}}/m_{\text{produit}}$.

# Les formules

## Le rendement : η = n_exp / n_théo

La quantité théorique se lit sur le **réactif limitant** : avec l'équation-bilan et les quantités initiales, on calcule l'avancement maximal $x_{max}$, d'où $n_{théo}$ du produit ([avancement, cours de 2de](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md)). Le rendement s'écrit aussi avec les masses :

$$\eta = \frac{n_{exp}}{n_{théo}} \times 100\ \% = \frac{m_{exp}}{m_{théo}} \times 100\ \%$$

**Ce que cela représente.**

- **Données.** La masse (ou la quantité de matière) de produit réellement obtenue $m_{exp}$, et la masse théorique $m_{théo} = n_{théo} \times M$.
- **Résultat.** $\eta$ en pour cent, sans unité.
- **Interprétation.** $\eta = 60\ \%$ signifie que 60 % de la matière théoriquement récupérable l'a été ; le reste est perdu ou resté en solution.
- **Unités.** rapport de deux mol (ou deux g) × 100 % : sans unité ✓.

::: demonstration Le rendement d'une synthèse
**Données.** Une équation-bilan, les quantités initiales de réactifs, et la quantité de produit effectivement obtenue $n_{exp}$.

**On cherche.** Le rendement $\eta$.

**Raisonnement.** Démonstration directe : on détermine d'abord le réactif limitant, donc $n_{théo}$, puis on forme le rapport.
**Étape 1, réactif limitant.** On calcule $x_{max}$ avec chaque réactif ; le plus petit $x_{max}$ gagne.

:::: calcul Du réactif limitant au rendement
- [4] $n_{théo} = \nu_{\text{produit}} \times x_{max}$ (ν = coefficient stœchiométrique du produit).
- [3] $\eta = \dfrac{n_{exp}}{n_{théo}}$ (rapport de deux quantités de matière, en mol).
- [2] On exprime en pour cent : $\eta = \dfrac{n_{exp}}{n_{théo}} \times 100$.
- [1] $\eta = \dfrac{n_{exp}}{n_{théo}} \times 100\ \%$.
::::

**Conclusion.** $\eta = \dfrac{n_{exp}}{n_{théo}} \times 100\ \%$ ; $\eta \leq 100\ \%$ (unité : %).

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

## L'économie d'atomes : E_at = M_produit / Σ M_réactifs

L'**économie d'atomes** mesure la proportion des atomes des réactifs qui se retrouvent dans le produit utile :

$$E_{\text{at}} = \frac{M_{\text{produit}}}{\sum M_{\text{réactifs}}} \times 100\ \%$$

**Ce que cela représente.**

- **Données.** Les masses molaires du produit et de tous les réactifs de l'équation-bilan (les coefficients stœchiométriques sont dans les $M$ sommées avec leurs ν).
- **Résultat.** $E_{\text{at}}$ en %, toujours $\leq 100\ \%$.
- **Interprétation.** $E_{\text{at}} = 100\ \%$ pour une addition (tous les atomes des réactifs sont dans le produit) ; faible pour une substitution qui rejette un sous-produit.
- **Unités.** (g/mol)/(g/mol) × 100 % ✓.

## Le facteur E : masse de déchets par masse de produit

Le **facteur E** complète l'économie d'atomes en comptant tous les déchets (sous-produits, solvants, catalyseur non recyclé) :

$$E = \frac{m_{\text{déchets}}}{m_{\text{produit}}}$$

**Ce que cela représente.**

- **Données.** La masse totale de déchets du procédé et la masse de produit utile.
- **Résultat.** $E$ sans unité ; $E = 0$ est le procédé idéal (aucun déchet).
- **Interprétation.** En pharmacie, $E$ dépasse souvent 25 ; en chimie lourde, il est proche de 1. Moins $E$ est grand, plus la synthèse est « verte ».
- **Unités.** g/g = sans unité ✓.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\eta$ | rendement de la synthèse (%) | 60 % pour l'ester de rinçage |
| $n_{théo}$ | quantité théorique de produit (mol) | 0,50 mol d'ester visés |
| $n_{exp}$ | quantité expérimentale (mol) | 0,30 mol obtenus |
| $E_{\text{at}}$ | économie d'atomes (%) | 76 % pour la synthèse de l'ester |
| $E$ | facteur E (sans unité) | 0,25 kg de déchets par kg de produit |
| $x_{max}$ | avancement maximal (mol) | limité par l'acide carboxylique |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Les unités dérivées de ce chapitre sont le joule (J) et le watt (W). En chimie, on pèse usuellement en gramme : **le gramme n'est pas l'unité SI de masse**, $1\ \text{g} = 10^{-3}\ \text{kg}$ ; le litre non plus : $1\ \text{L} = 10^{-3}\ \text{m}^3$.

**Exemple — le bilan de masse de la cellule de palettisation.** Sur une semaine, la cellule (convoyeur 48 W, robot à ventouses, automate M221) a produit $m_{\text{produit}} = 2{,}40\ \text{kg}$ de laque de protection et généré $m_{\text{déchets}} = 600\ \text{g}$ de solvants usés. On convertit **avant** de calculer : $600\ \text{g} = 0{,}600\ \text{kg}$. Facteur E :

$$E = \frac{m_{\text{déchets}}}{m_{\text{produit}}} = \frac{0{,}600\ \text{kg}}{2{,}40\ \text{kg}} = 0{,}25$$

**Vérification** : le calcul en grammes donne le même rapport sans unité, $600/2\,400 = 0{,}25$ ✓. C'est un rapport de deux masses : l'unité s'élimine.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $\eta = \dfrac{n_{exp}}{n_{théo}} \times 100\ \%$ | $n$ en mol | mol/mol × 100 % = % ✓ |
| $m_{théo} = n_{théo} \times M$ | $n$ en mol, $M$ en kg/mol (SI) ou g/mol | mol × (kg/mol) = kg ✓ |
| $E_{\text{at}} = \dfrac{M_{\text{produit}}}{\sum M_{\text{réactifs}}} \times 100\ \%$ | $M$ en g/mol (ou kg/mol) | (g/mol)/(g/mol) × 100 % ✓ |
| $E = \dfrac{m_{\text{déchets}}}{m_{\text{produit}}}$ | $m$ en kg (SI) ou g | kg/kg = sans unité ✓ |
| $n = \dfrac{m}{M}$ | $m$ en kg, $M$ en kg/mol | kg/(kg/mol) = mol ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : dans $E = m_{\text{déchets}}/m_{\text{produit}}$, les deux masses doivent être dans la même unité (kg en SI). Une donnée arrivée en g, en mL ou en kWh se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Avancement, réactif<br/>limitant (2de)"] --> B["Synthèse organique<br/>4 étapes"]
    C["Spectroscopies<br/>(chap. 1)"] --> D["Analyse du<br/>produit"]
    B --> D
    B --> E["Rendement<br/>chimie verte"]
    E --> F["Équilibres<br/>(chap. 3)"]
```

En seconde, vous avez appris à mener un tableau d'avancement et à trouver le [réactif limitant](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md). Ce chapitre réutilise cet outil pour calculer $n_{théo}$, puis il ajoute deux indicateurs de qualité : le rendement $\eta$ et les indicateurs de chimie verte ($E_{\text{at}}$, $E$). Le produit obtenu se contrôle ensuite par [spectroscopie](01-structure-matiere-spectroscopies.md).

Ce cours sert au [chapitre 03](03-equilibres-chimiques.md) : quand la transformation est un équilibre, le rendement est limité par la constante d'équilibre. Le choix des conditions (excès d'un réactif) déplace cet équilibre.

# Exemple travaillé

**Synthèse de l'éthanoate d'éthyle (solvant dégraissant) en atelier.** Dans un ballon, on fait réagir $n_1 = 0{,}50$ mol d'acide éthanoïque CH₃COOH et $n_2 = 0{,}50$ mol d'éthanol C₂H₅OH, avec de l'acide sulfurique comme catalyseur :

$$\text{CH}_3\text{COOH} + \text{C}_2\text{H}_5\text{OH} \rightleftharpoons \text{CH}_3\text{COOCH}_2\text{CH}_3 + \text{H}_2\text{O}$$

Après séparation et purification, on récupère $m_{exp} = 26{,}4$ g d'éthanoate d'éthyle ($M = 88{,}10\ \text{g/mol}$). Calculer le rendement $\eta$ et l'économie d'atomes $E_{\text{at}}$ ($M(\text{acide}) = 60{,}05\ \text{g/mol}$, $M(\text{éthanol}) = 46{,}07\ \text{g/mol}$).

![1. Bilan de la synthèse : 0,50 mol d'acide + 0,50 mol d'éthanol donnent n_théo = 0,50 mol d'ester, soit m_théo = 44,05 g ; masse obtenue m_exp = 26,4 g. 2. Barres comparées : m_théo = 44,05 g et m_exp = 26,4 g, d'où η = 26,4/44,05 = 59,9 % ≈ 60 %](img/02-exemple-ester.svg)

**Étape 1, le réactif limitant.** Les coefficients sont 1:1 et $n_1 = n_2 = 0{,}50$ mol : aucun réactif n'est en excès, $x_{max} = 0{,}50$ mol et $n_{théo} = 0{,}50$ mol d'ester.

**Étape 2, la masse théorique.**

$$m_{théo} = n_{théo} \times M = 0{,}50 \times 88{,}10 = 44{,}05\ \text{g}$$

**Étape 3, le rendement.**

$$\eta = \frac{m_{exp}}{m_{théo}} \times 100 = \frac{26{,}4}{44{,}05} \times 100 = 59{,}9\ \% \approx 60\ \%$$

**Étape 4, l'économie d'atomes.**

$$E_{\text{at}} = \frac{M_{\text{ester}}}{M_{\text{acide}} + M_{\text{éthanol}}} \times 100 = \frac{88{,}10}{60{,}05 + 46{,}07} \times 100 = \frac{88{,}10}{106{,}12} \times 100 = 83{,}0\ \%$$

**Étape 5, vérifier.** $\eta < 100\ \%$ ✓ (pertes à la séparation) ; $E_{\text{at}} = 83\ \% < 100\ \%$ car l'eau H₂O (18,02 g/mol) est sous-produit ✓. L'analyse IR du produit montre la bande C=O à $1\,740\ \text{cm}^{-1}$ et l'absence de bande O–H large : produit pur ✓.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n1, n2 = 0.50, 0.50                       # mol
M_ester, M_acide, M_ethanol = 88.10, 60.05, 46.07   # g/mol
m_exp = 26.4                              # g
n_theo = min(n1, n2)                      # coefficients 1:1
m_theo = n_theo * M_ester
eta = m_exp / m_theo * 100
E_at = M_ester / (M_acide + M_ethanol) * 100
print("n_theo =", fr(n_theo, 2), "mol ;  m_theo =", fr(m_theo, 2), "g")
print("eta = m_exp/m_theo =", fr(eta, 1), "%")
print("E_at =", fr(E_at, 1), "%  (eau sous-produit : 18,02 g/mol)")
```

**Sur le schéma.**

- **Interprétation.** Le panneau 1 résume le bilan : $m_{théo} = 44{,}05$ g visée, $m_{exp} = 26{,}4$ g obtenue ; le panneau 2 compare les deux barres, et le rapport des hauteurs se lit directement : $26{,}4/44{,}05 = 0{,}599$, soit $\eta \approx 60\ \%$ ✓.

# Pièges classiques

> **Piège classique** : calculer $n_{théo}$ avec le mauvais réactif (celui en excès). Avec 0,50 mol d'acide et 0,80 mol d'éthanol, $n_{théo}$ vaut toujours 0,50 mol (acide limitant), pas 0,80 mol. **Détection** : écrire le tableau d'avancement et chercher le premier réactif qui s'annule.

> **Piège n°2** : confondre rendement $\eta$ et économie d'atomes $E_{\text{at}}$. Le rendement compare le réel au théorique (il dépend des pertes) ; l'économie d'atomes ne dépend que de l'équation-bilan (géométrie de la réaction). **Détection** : $\eta$ se calcule avec des masses mesurées, $E_{\text{at}}$ avec des masses molaires.

> **Piège n°3** : exprimer le rendement « en grammes » sans vérifier l'homogénéité, ou mélanger g et kg dans le facteur E. Avec $m_{\text{déchets}} = 600$ g et $m_{\text{produit}} = 2{,}40$ kg, $E = 600/2{,}40 = 250$ si l'on oublie la conversion, au lieu de $E = 0{,}600/2{,}40 = 0{,}25$. **Détection** : convertir en SI (kg) avant de diviser.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rendement direct

**Difficulté : 1/5**

Une synthèse vise $m_{théo} = 25{,}0$ g de produit. On en obtient $m_{exp} = 18{,}5$ g. Calculer le rendement $\eta$.

**Solution**

$$\eta = \frac{m_{exp}}{m_{théo}} \times 100 = \frac{18{,}5}{25{,}0} \times 100 = 74{,}0\ \%$$

Vérification : $18{,}5 < 25{,}0$, donc $\eta < 100\ \%$ ✓.

::: demonstration
**Données.** $m_{théo} = 25{,}0$ g ; $m_{exp} = 18{,}5$ g.

**On cherche.** $\eta$.

**Raisonnement.** Démonstration directe : $\eta = m_{exp}/m_{théo} \times 100$.

**Conclusion.** $\eta = 74{,}0\ \%$. Unités : g/g × 100 % = % ✓.
:::

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

m_exp, m_theo = 18.5, 25.0
print("eta =", fr(m_exp / m_theo * 100, 1), "%")
```

## Exercice 2 — Rendement à partir des quantités de matière

**Difficulté : 2/5**

On fait réagir $n = 0{,}80$ mol d'un réactif limitant qui produit un composé de masse molaire $M = 58{,}44\ \text{g/mol}$ avec un coefficient 1. On récupère $n_{exp} = 0{,}60$ mol de produit. Calculer $n_{théo}$, $m_{exp}$ et le rendement $\eta$.

**Solution**

$$n_{théo} = 0{,}80\ \text{mol} \qquad m_{exp} = n_{exp} \times M = 0{,}60 \times 58{,}44 = 35{,}064\ \text{g}$$

$$\eta = \frac{n_{exp}}{n_{théo}} \times 100 = \frac{0{,}60}{0{,}80} \times 100 = 75{,}0\ \%$$

Vérification : $m_{théo} = 0{,}80 \times 58{,}44 = 46{,}752$ g et $35{,}064/46{,}752 = 0{,}750$ ✓ (même rendement par les masses).

::: demonstration
**Données.** $n_{théo} = 0{,}80$ mol ; $n_{exp} = 0{,}60$ mol ; $M = 58{,}44\ \text{g/mol}$.

**On cherche.** $m_{exp}$ et $\eta$.

**Raisonnement.** Démonstration directe : $m_{exp} = n_{exp} M$, puis $\eta = n_{exp}/n_{théo} \times 100$.

**Conclusion.** $m_{exp} = 35{,}064$ g ≈ 35,1 g ; $\eta = 75{,}0\ \%$.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n_theo, n_exp, M = 0.80, 0.60, 58.44
m_exp = n_exp * M
print("m_exp =", fr(m_exp, 3), "g ;  eta =", fr(n_exp / n_theo * 100, 1), "%")
print("verif masses :", fr(m_exp / (n_theo * M) * 100, 1), "%")
```

## Exercice 3 — Économie d'atomes de la synthèse de l'aspirine

**Difficulté : 3/5**

Synthèse de l'aspirine : acide salicylique C₇H₆O₃ ($M = 138{,}12\ \text{g/mol}$) + anhydride éthanoïque C₄H₆O₃ ($M = 102{,}09\ \text{g/mol}$) → aspirine C₉H₈O₄ ($M = 180{,}16\ \text{g/mol}$) + acide éthanoïque C₂H₄O₂ ($M = 60{,}05\ \text{g/mol}$). Calculer l'économie d'atomes $E_{\text{at}}$.

**Solution**

$$E_{\text{at}} = \frac{M_{\text{aspirine}}}{M_{\text{salicylique}} + M_{\text{anhydride}}} \times 100 = \frac{180{,}16}{138{,}12 + 102{,}09} \times 100 = \frac{180{,}16}{240{,}21} \times 100 = 75{,}0\ \%$$

Vérification : $M_{\text{aspirine}} + M_{\text{acide éthanoïque}} = 180{,}16 + 60{,}05 = 240{,}21$ g = somme des réactifs ✓ (conservation de la masse), donc 25 % des atomes partent en sous-produit.

::: demonstration
**Données.** Équation-bilan de la synthèse de l'aspirine et les quatre masses molaires.

**On cherche.** $E_{\text{at}}$.

**Raisonnement.** Démonstration directe : définition de l'économie d'atomes, rapport des masses molaires.

**Conclusion.** $E_{\text{at}} = 75{,}0\ \%$. Unités : (g/mol)/(g/mol) × 100 % = % ✓.
:::

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

M = {"aspirine": 180.16, "salicylique": 138.12, "anhydride": 102.09,
     "ethanoique": 60.05}
E_at = M["aspirine"] / (M["salicylique"] + M["anhydride"]) * 100
print("E_at =", fr(E_at, 1), "%")
print("verif masse : aspirine + sous-produit =",
      fr(M["aspirine"] + M["ethanoique"], 2), "= réactifs",
      fr(M["salicylique"] + M["anhydride"], 2), "g/mol")
```

## Exercice 4 — Facteur E d'un procédé

**Difficulté : 3/5**

Un procédé produit $m_{\text{produit}} = 5{,}0\ \text{kg}$ de principe actif et génère $m_{\text{déchets}} = 1{,}25\ \text{kg}$ de déchets (sous-produits + solvants). Calculer le facteur E. Si l'usine produit 40 tonnes de produit par an, quelle masse de déchets cela représente-t-il ?

**Solution**

$$E = \frac{m_{\text{déchets}}}{m_{\text{produit}}} = \frac{1{,}25}{5{,}0} = 0{,}25$$

Masse annuelle de déchets : $m_{\text{déchets}} = E \times m_{\text{produit}} = 0{,}25 \times 40\ \text{t} = 10\ \text{t}$ (soit $10\,000\ \text{kg} = 10^{7}\ \text{g}$).

Vérification : $0{,}25 = 1/4$, donc un quart de la masse produite part en déchets ✓.

::: demonstration
**Données.** $m_{\text{produit}} = 5{,}0$ kg ; $m_{\text{déchets}} = 1{,}25$ kg ; production annuelle 40 t.

**On cherche.** $E$ et la masse annuelle de déchets.

**Raisonnement.** Démonstration directe : définition du facteur E, puis proportionnalité.

**Conclusion.** $E = 0{,}25$ (sans unité) ; 10 t de déchets par an. Unités : kg/kg ✓, t ✓.
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

E = 1.25 / 5.0
print("E =", fr(E, 2), "(sans unite)")
print("dechets annuels = E x 40 t =", fr(E * 40, 1), "t =",
      fr(E * 40 * 1000, 0), "kg")
```

## Exercice 5 — Réactif limitant et rendement en atelier

**Difficulté : 4/5**

Pour nettoyer une cuve entartrée de la cellule de palettisation, on fait réagir de l'acide chlorhydrique HCl ($n_1 = 1{,}2$ mol) sur du carbonate de calcium CaCO₃ ($n_2 = 0{,}80$ mol) :

$$2\ \text{HCl} + \text{CaCO}_3 \rightarrow \text{CaCl}_2 + \text{CO}_2 + \text{H}_2\text{O}$$

Le CO₂ produit est récupéré : $V_{exp} = 8{,}9$ L à 25 °C sous 1,013 bar ($R = 8{,}314\ \text{J·mol}^{-1}\text{·K}^{-1}$). Calculer le réactif limitant, $n_{théo}(\text{CO}_2)$ et le rendement.

**Solution**

- **Réactif limitant.** HCl exigerait $x_{max,1} = n_1/2 = 0{,}60$ mol ; CaCO₃ exigerait $x_{max,2} = n_2/1 = 0{,}80$ mol. Le plus petit est $x_{max} = 0{,}60$ mol : **HCl est limitant**.
- **Quantité théorique de CO₂.** $n_{théo} = x_{max} = 0{,}60$ mol.
- **Quantité expérimentale.** $n_{exp} = \dfrac{PV}{RT} = \dfrac{1{,}013 \times 10^{5} \times 8{,}9 \times 10^{-3}}{8{,}314 \times 298} = 0{,}364\ \text{mol}$.
- **Rendement.**

$$\eta = \frac{n_{exp}}{n_{théo}} \times 100 = \frac{0{,}364}{0{,}60} \times 100 = 60{,}6\ \% \approx 61\ \%$$

Vérification : $x_{max} = 0{,}60$ mol vient bien de HCl (0,60 < 0,80) ✓.

::: demonstration
**Données.** $n(\text{HCl}) = 1{,}2$ mol ; $n(\text{CaCO}_3) = 0{,}80$ mol ; $V_{exp} = 8{,}9$ L ; $P = 1{,}013 \times 10^{5}$ Pa ; $T = 298$ K.

**On cherche.** Le réactif limitant, $n_{théo}$ et $\eta$.

**Raisonnement.** Démonstration directe : comparaison des $x_{max}$ possibles, gaz parfait $PV = nRT$ ([équations, maths de 3e](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) pour isoler $n$), puis rapport.

**Conclusion.** HCl limitant ; $n_{théo} = 0{,}60$ mol ; $n_{exp} = 0{,}364$ mol ; $\eta = 61\ \%$. Unités : mol, L, Pa, K, J·mol⁻¹·K⁻¹ ✓.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n_HCl, n_CaCO3 = 1.2, 0.80
x_max = min(n_HCl / 2, n_CaCO3 / 1)
P, V, R, T = 1.013e5, 8.9e-3, 8.314, 298.0   # Pa, m^3 (8,9 L), J/mol/K, K
n_exp = P * V / (R * T)
print("x_max =", fr(x_max, 2), "mol (HCl limitant) ;  n_exp = PV/RT =",
      fr(n_exp, 3), "mol")
print("eta =", fr(n_exp / x_max * 100, 1), "%")
```

## Exercice 6 — Choisir la voie la plus verte

**Difficulté : 4/5**

Deux voies mènent au même produit P ($M = 120\ \text{g/mol}$) :

- **Voie A** : R1 ($M = 150\ \text{g/mol}$) → P ($M = 120\ \text{g/mol}$) + D1 ($M = 30\ \text{g/mol}$), rendement 90 %, solvant recyclé ;
- **Voie B** : R2 ($M = 70\ \text{g/mol}$) + R3 ($M = 50\ \text{g/mol}$) → P, avec catalyseur, rendement 95 %, mais solvant non recyclé (déchet).

Pour produire 1,0 kg de P, calculer pour chaque voie. L'économie d'atomes, la masse de réactifs consommés et la masse de déchets (sous-produit + solvant perdu 0,50 kg par kg de produit pour la voie B). Quelle voie choisir ?

**Solution**

- **Voie A.** L'équation R1 → P + D1 se vérifie en masse molaire : $150 = 120 + 30$ ✓ (conservation de la masse). Alors :

$$E_{\text{at,A}} = \frac{M_P}{M_{R1}} \times 100 = \frac{120}{150} \times 100 = 80{,}0\ \%$$

Masse de R1 pour 1,0 kg de P au rendement 90 % : $m_{R1} = \dfrac{1{,}0 \times 150}{0{,}90 \times 120} = 1{,}39\ \text{kg}$. Déchets : sous-produit D1 (30 g/mol) + pertes de rendement : $m_{\text{déchets,A}} = m_{R1} - m_P = 1{,}39 - 1{,}0 = 0{,}39\ \text{kg}$, donc $E_A = 0{,}39$.

- **Voie B.** $E_{\text{at,B}} = \dfrac{120}{70 + 50} \times 100 = 100\ \%$. Masse de réactifs : $m_{R2+R3} = \dfrac{1{,}0 \times 120}{0{,}95} = 1{,}263\ \text{kg}$ (car $E_{\text{at}} = 100\ \%$, les réactifs ne forment que P au niveau bilan ; la perte de rendement vient des pertes de manipulation). Déchets : pertes de rendement $1{,}263 - 1{,}0 = 0{,}263\ \text{kg}$ + solvant perdu 0,50 kg = $0{,}763\ \text{kg}$, donc $E_B = 0{,}76$.

**Décision.** La voie B a une meilleure économie d'atomes (100 % contre 80 %) et un meilleur rendement (95 % contre 90 %). Son facteur E est bien plus mauvais (0,76 contre 0,39), à cause du solvant perdu. **On choisit la voie B si le solvant est recyclé** (ce qui ramènerait $E_B$ à 0,263) ; sinon la voie A.

En atelier, la décision se prend sur le facteur E global.

::: demonstration
**Données.** Voie A : R1 (150 g/mol) → P (120 g/mol) + D1 (30 g/mol), η = 90 %. Voie B : R2 + R3 (70 + 50 g/mol) → P, η = 95 %, solvant perdu 0,50 kg/kg.

**On cherche.** $E_{\text{at}}$, masses de réactifs et facteurs E des deux voies.

**Raisonnement.** Démonstration directe : définitions de $E_{\text{at}}$ et du facteur E, bilans de masse.

**Conclusion.** $E_{\text{at,A}} = 80\ \%$, $E_A = 0{,}39$ ; $E_{\text{at,B}} = 100\ \%$, $E_B = 0{,}76$ (0,263 avec solvant recyclé). Choix : B si solvant recyclé, sinon A.
:::

```python run
def fr(x, nd=3):
    return format(x, "." + str(nd) + "f").replace(".", ",")

M_P = 120.0
# Voie A
E_at_A = M_P / 150.0 * 100
m_R1 = 1.0 * 150.0 / (0.90 * M_P)
E_A = m_R1 - 1.0
# Voie B
E_at_B = M_P / (70.0 + 50.0) * 100
m_R = 1.0 * M_P / 0.95
E_B = (m_R - 1.0) + 0.50
print("voie A : E_at =", fr(E_at_A, 1), "%,  m_R1 =", fr(m_R1, 2), "kg,  E =",
      fr(E_A, 2))
print("voie B : E_at =", fr(E_at_B, 1), "%,  m_R =", fr(m_R, 3), "kg,  E =",
      fr(E_B, 2), "(0,26 si solvant recycle)")
```

## Exercice 7 — Synthèse du solvant de rinçage de la cellule de palettisation (exercice pivot : chimie verte en atelier)

**Difficulté : 5/5**

La cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) a besoin d'un solvant dégraissant, l'éthanoate d'éthyle, pour nettoyer les ventouses. On en synthétise au laboratoire de l'atelier : acide éthanoïque ($n_1 = 0{,}80$ mol, $M = 60{,}05\ \text{g/mol}$) + éthanol ($n_2 = 1{,}0$ mol, $M = 46{,}07\ \text{g/mol}$) avec catalyseur acide sulfurique :

$$\text{CH}_3\text{COOH} + \text{C}_2\text{H}_5\text{OH} \rightleftharpoons \text{CH}_3\text{COOCH}_2\text{CH}_3 + \text{H}_2\text{O}$$

Après 4 étapes (transformation, séparation, purification, analyse), on obtient $m_{exp} = 56{,}4$ g d'ester ($M = 88{,}10\ \text{g/mol}$). Comme la réaction est limitée par un équilibre, on élimine l'eau au fur et à mesure : sans cela, le rendement plafonnerait vers 73 % (voir le [chapitre 3](03-equilibres-chimiques.md)). L'eau retirée et l'éthanol en excès sont récupérés. Les déchets restants, pesés, valent $m_{\text{déchets}} = 14{,}1$ g.

![1. Le montage : ballon chauffant avec les deux réactifs et le catalyseur, réfrigérant, puis séparation et purification ; la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) utilise l'ester produit. 2. Le bilan : n_théo = 0,80 mol, m_théo = 70,48 g, m_exp = 56,4 g, η = 80,0 %, E_at = 83,0 %, E = 0,25](img/02-pivot-reacteur.svg)

**Rappel.** Le réactif limitant se trouve en comparant les $x_{max}$ possibles ([avancement, cours de 2de](../physique-chimie-seconde/05-avancement-reactif-limitant-rendement.md)). Le produit se contrôle par spectroscopie IR ([chapitre 1](01-structure-matiere-spectroscopies.md)) ; la dilution conserve $n$ ([solutions, cours de 1re](../physique-chimie-premiere/01-quantite-matiere-solutions-avancees.md)).

1. Quel est le réactif limitant ? Calculer $n_{théo}$ et $m_{théo}$.
2. Calculer le rendement $\eta$ et l'économie d'atomes $E_{\text{at}}$.
3. Calculer le facteur E (convertir les grammes en kilogrammes avant).
4. Décision : le cahier des charges exige $\eta \geq 75\ \%$ et $E \leq 0{,}30$. La synthèse est-elle conforme ?

**Solution**

1. **Réactif limitant.** Coefficients 1:1 ; $x_{max,1} = 0{,}80$ mol (acide) et $x_{max,2} = 1{,}0$ mol (éthanol) : **l'acide éthanoïque est limitant**, $n_{théo} = 0{,}80$ mol.

$$m_{théo} = n_{théo} \times M = 0{,}80 \times 88{,}10 = 70{,}48\ \text{g}$$

2. **Rendement et économie d'atomes.**

$$\eta = \frac{m_{exp}}{m_{théo}} \times 100 = \frac{56{,}4}{70{,}48} \times 100 = 80{,}0\ \%$$

$$E_{\text{at}} = \frac{88{,}10}{60{,}05 + 46{,}07} \times 100 = 83{,}0\ \%$$

3. **Facteur E (en SI).** $m_{exp} = 56{,}4\ \text{g} = 0{,}0564\ \text{kg}$ ; $m_{\text{déchets}} = 14{,}1\ \text{g} = 0{,}0141\ \text{kg}$ :

$$E = \frac{0{,}0141}{0{,}0564} = 0{,}25$$

4. **Décision.** $\eta = 80{,}0\ \% \geq 75\ \%$ ✓ et $E = 0{,}25 \leq 0{,}30$ ✓ : **la synthèse est conforme**.

::: demonstration
**Données.** $n_1 = 0{,}80$ mol d'acide, $n_2 = 1{,}0$ mol d'éthanol ; $m_{exp} = 56{,}4$ g ; $m_{\text{déchets}} = 14{,}1$ g ; $M_{\text{ester}} = 88{,}10$ g/mol.

**On cherche.** Réactif limitant, $\eta$, $E_{\text{at}}$, $E$, conformité.

**Raisonnement.** Démonstration directe : comparaison des $x_{max}$, rendement, économie d'atomes, facteur E en unités SI.
**Étape 1, limitant.** $x_{max} = \min(0{,}80 ; 1{,}0) = 0{,}80$ mol (acide).
**Étape 2, rendement.** $\eta = 56{,}4/70{,}48 \times 100 = 80{,}0\ \%$.
**Étape 3, facteur E.** $E = 0{,}0141/0{,}0564 = 0{,}25$.

**Conclusion.** $\eta = 80{,}0\ \%$ ; $E_{\text{at}} = 83{,}0\ \%$ ; $E = 0{,}25$ : synthèse conforme. Unités : %, kg/kg ✓.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf)
:::

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n_acide, n_ethanol = 0.80, 1.0
M_ester, M_acide, M_ethanol = 88.10, 60.05, 46.07
m_exp_g, m_dechets_g = 56.4, 14.1
x_max = min(n_acide, n_ethanol)
m_theo = x_max * M_ester
eta = m_exp_g / m_theo * 100
E_at = M_ester / (M_acide + M_ethanol) * 100
E = (m_dechets_g / 1000) / (m_exp_g / 1000)      # conversion g -> kg avant
print("x_max =", fr(x_max, 2), "mol ;  m_theo =", fr(m_theo, 2), "g")
print("eta =", fr(eta, 1), "%,  E_at =", fr(E_at, 1), "%,  E =", fr(E, 2))
print("conforme :", eta >= 75 and E <= 0.30)
```

**Sur le schéma.**

- **Interprétation.** Le montage (panneau 1) montre les 4 étapes de la synthèse dans l'atelier de la cellule. Le bilan (panneau 2) se lit : $n_{théo} = 0{,}80$ mol (acide limitant), $m_{théo} = 70{,}48$ g, $m_{exp} = 56{,}4$ g, d'où $\eta = 80{,}0\ \%$ et $E = 0{,}25$ après conversion g → kg : la synthèse est conforme au cahier des charges.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les quatre étapes d'une synthèse ?
2. On attend 50 g de produit et on en pèse 40 g. Quel est le rendement ?
3. Quel réactif fixe la masse théorique ?
4. Un procédé donne 2 kg de produit et 1 kg de déchets. Combien vaut le facteur E ?
5. Un catalyseur augmente-t-il le rendement final ?

**Solution**

1. Transformer, séparer, purifier, analyser. À revoir : [Les quatre étapes d'une synthèse](#les-quatre-etapes-d-une-synthese).
2. $40/50 = 80\ \%$. À revoir : [Exemple travaillé](#exemple-travaille).
3. Le réactif limitant, celui qui s'épuise le premier. À revoir : [Exercice 7 — Synthèse du solvant de rinçage de la cellule de palettisation (exercice pivot : chimie verte en atelier)](#exercice-7-synthese-du-solvant-de-rincage-de-la-cellule-de-palettisation-exercice-pivot-chimie-verte-en-atelier).
4. $1/2 = 0{,}5$. À revoir : [Le facteur E : masse de déchets par masse de produit](#le-facteur-e-masse-de-dechets-par-masse-de-produit).
5. Non. Il accélère la réaction, sans changer l'état final. À revoir : [Pourquoi le rendement n'atteint-il jamais 100 % ?](#pourquoi-le-rendement-n-atteint-il-jamais-100).

## L'essentiel

- Une synthèse suit quatre étapes : transformation, séparation, purification, analyse :
  - $\boldsymbol{\text{réaction} \rightarrow \text{isolement} \rightarrow \text{purification} \rightarrow \text{contrôle}}$
- Le rendement compare le réel au théorique :
  - $\boldsymbol{\eta = \dfrac{n_{exp}}{n_{théo}} \times 100\ \% = \dfrac{m_{exp}}{m_{théo}} \times 100\ \%}$
- L'économie d'atomes et le facteur E évaluent la chimie verte :
  - $\boldsymbol{E_{\text{at}} = \dfrac{M_{\text{produit}}}{\sum M_{\text{réactifs}}} \times 100\ \% \qquad E = \dfrac{m_{\text{déchets}}}{m_{\text{produit}}}}$
- Le réactif limitant fixe $n_{théo}$ : on compare les $x_{max}$ de chaque réactif.
- Image mentale : la synthèse est une chaîne en quatre maillons ; le rendement mesure le maillon « transformation », la chimie verte mesure toute la chaîne.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le réactif limitant | comparer les $x_{max} = n_i/\nu_i$ | Exemple travaillé, exercice 5 |
| Calculer un rendement | $\eta = m_{exp}/m_{théo} \times 100\ \%$ | Les formules, exercices 1-2 |
| Évaluer l'économie d'atomes | $E_{\text{at}} = M_{\text{produit}}/\sum M_{\text{réactifs}} \times 100\ \%$ | Exercice 3 |
| Évaluer les déchets | facteur $E = m_{\text{déchets}}/m_{\text{produit}}$ (en kg) | Exercice 4, exercice 7 |
| Choisir une voie de synthèse | comparer $\eta$, $E_{\text{at}}$, $E$ des deux voies | Exercice 6 |
| Contrôler le produit | spectroscopies IR, RMN, UV-visible | Chapitre 1, exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de physique-chimie de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : rendement, optimisation et stratégies de synthèse.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de seconde générale et technologique*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/98/9/spe634_annexe_1062989.pdf) : synthèse d'une espèce chimique, premières étapes.
- [Commission internationale des masses atomiques, *Standard Atomic Weights* (en anglais)](https://ciaaw.org/atomic-weights.htm) : masses atomiques utilisées pour les masses molaires.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Vidéo — Paul Andersen (Bozeman Science) : chimie verte et 12 principes](https://www.youtube.com/results?search_query=chimie+verte+12+principes+Paul+Andersen)
- [YouTube — synthèse organique, rendement, réactif limitant, terminale](https://www.youtube.com/results?search_query=synthese+organique+rendement+reactif+limitant+terminale)
- [YouTube — économie d'atomes et facteur E, chimie verte, terminale](https://www.youtube.com/results?search_query=economie+atomes+facteur+E+chimie+verte+terminale)
