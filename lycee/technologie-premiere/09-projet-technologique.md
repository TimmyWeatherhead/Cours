---
id: Timmy-TEC-1RE-PTEC-001
titre: Conduite de projet technologique
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, projet, cycle en V, PERT, Gantt, chemin critique, marges, AMDEC, criticité, VAN, TRI, délai de récupération, DOE, recette]
ordre: 9
resume: Un projet industriel se conduit en cycle en V (besoin, CdCF, conception, réalisation, recette, DOE). On planifie en PERT/Gantt (dates au plus tôt/tard, marges totale et libre, chemin critique), on gère les risques par AMDEC (criticité C = G × O × D), et on juge la rentabilité par la VAN, le TRI et le délai de récupération. Fil rouge : le projet cellule (14 semaines, 34 600 €, gain 12 000 €/an, VAN = 13 312 € à 8 %, TRI ≈ 21,7 %, DDR = 2,88 ans).
---

> **Fil rouge 5 (logique & algorithmique) et 2 (grandeurs & mesures SI)** · **Vient de** : [gestion de projet industriel : CdCF, Gantt, coûts (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [ingénierie et conception : CdCF (1re)](01-besoin-exigences-ingenierie-systeme.md) · [modélisation et jumeau numérique (1re)](02-modelisation-simulation-jumeau.md) · [fabrication avancée (1re)](08-fabrication-additive-soustractive.md) · **Sert à** : [sécurité des systèmes et durabilité](10-securite-systemes-durabilite.md)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · conduite de projet : démarche, organisation et planification, analyse des risques, comparaison de solutions selon leur coût

> **Au-delà du programme** · Les marges, la valeur actuelle nette et le taux de rentabilité interne sont approfondis en BUT et en école d'ingénieurs.

**À la fin de ce cours, vous saurez :**

- situer chaque étape d'un projet dans le cycle en V ;
- calculer une marge et trouver un chemin critique (exercices 1 et 5) ;
- classer des risques (exercice 2) ;
- calculer une valeur actuelle nette et un délai de récupération (exercices 3 et 4) ;
- chiffrer une heure de travail (exercice 6) ;
- prendre une décision argumentée sur un projet complet (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le cycle en V structure le projet

Le **cycle en V** descend du besoin à la réalisation, puis remonte par les essais. Le besoin est écrit dans le CdCF (cahier des charges fonctionnel, [chapitre 1](01-besoin-exigences-ingenierie-systeme.md)).

Chaque étape produit un **livrable** : un document, une maquette ou un PV (procès-verbal) d'essai. Le **DOE (dossier d'ouvrage exécuté)** archive tout ce qui a été réellement fait (plans « tel que construit », programmes, PV de recette).

::: facile
On descend du besoin à la réalisation.
On remonte par les essais et la recette.
Chaque étape a un livrable.
Le DOE (dossier d'ouvrage exécuté) archive le projet tel que réalisé.
:::

## PERT et Gantt planifient, les marges protègent

Le **réseau PERT** (Program Evaluation and Review Technique, technique d'évaluation et de suivi de projet) relie les tâches par leurs antériorités. On calcule pour chacune la date de début au **plus tôt** (ET) et au **plus tard** (LT).

La **marge totale** $MT = LT - ET$ dit de combien une tâche peut glisser sans retarder le projet ; la **marge libre** ne regarde que les successeurs immédiats. Le **chemin critique** (marge nulle) fixe la durée du projet. Le **diagramme de Gantt** affiche tout cela en barres.

::: facile
Chaque tâche a une durée.
Certaines tâches attendent la fin d'une autre.
Le planning montre l'ordre des tâches.
La marge est le retard permis.
Une tâche critique a une marge nulle.
:::

## Les risques se notent en AMDEC, la rentabilité en VAN/TRI

L'**AMDEC** (analyse des modes de défaillance, de leurs effets et de leur criticité) note chaque risque de 1 à 5 : la **gravité G**, l'**occurrence O** et la **détection D**. Plus la panne est difficile à voir, plus D est grand.

La **criticité** $C = G \times O \times D$ (1 à 125) ordonne les actions. Côté argent, on compare l'investissement $I$ aux flux futurs actualisés : **VAN** (valeur actuelle nette), **TRI** (taux de rentabilité interne, VAN = 0) et **délai de récupération** (DDR).

![Un V : on descend du besoin à la conception, à l'étude de détail puis à la réalisation ; on remonte par les essais de chaque partie, les essais d'ensemble et la recette, chacun relié à l'étape d'en face](img/09-cycle-v.svg)

::: facile
Le PERT (Program Evaluation and Review Technique) dit quelles tâches ne peuvent pas attendre.
La marge totale dit combien de temps une tâche peut prendre de retard.
L'AMDEC (analyse des modes de défaillance) cote les risques.
C'est gravité fois occurrence fois détection.
La VAN (valeur actuelle nette) dit si le projet rapporte de l'argent.
:::

> **À retenir** : avant de lancer un projet, on le planifie, on classe ses risques et on chiffre sa rentabilité. Les outils : le chemin critique, la criticité C = G×O×D et la VAN.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Marge totale | $MT$ | $MT = LT - ET$ | semaines |
| Marge libre | $ML$ | $ML = \min(ET_{suiv}) - EF$ | semaines |
| Durée du projet | $D$ | $D = \text{somme des durées du plus long chemin}$ (chemin critique) | semaines |
| Criticité AMDEC | $C$ | $C = G \times O \times D$ | 1 à 125 |
| Valeur actuelle nette | $VAN$ | $VAN = -I + \sum_{t=1}^{n} \dfrac{F_t}{(1+a)^t}$ | € |
| TRI | — | taux $a$ tel que $VAN(a) = 0$ | % |
| Délai de récupération | $DDR$ | $DDR = \dfrac{I}{G_{annuel}}$ | années |
| Facteur d'annuité | — | $\sum_{t=1}^n \frac{1}{(1+a)^t} = \frac{1 - (1+a)^{-n}}{a}$ | sans unité |
| Coût horaire chargé | $T_h$ | $T_h = \dfrac{\text{salaire annuel chargé}}{n_{heures/an}}$ | €/h |

## Chemin critique et marges

Pour chaque tâche, on part du début du projet :

- le début au plus tôt **ET** est la plus grande des fins au plus tôt des tâches précédentes ;
- la fin au plus tôt **EF** vaut ET + durée.

Puis on repart de la fin :

- la fin au plus tard **LF** est le plus petit des débuts au plus tard des tâches suivantes ;
- le début au plus tard **LT** vaut LF − durée.

Les marges s'en déduisent :

$$MT = LT - ET \qquad ML = \min(ET_{suiv}) - EF$$

**Ce que cela représente.**

- **Données.** Réseau du projet cellule : T1 étude (3 sem) → T2 CAO (5 sem) → T4 assemblage (4 sem) → T5 recette (2 sem) ; T3 programmation (2 sem) après T1, avant T5.
- **Méthode.** On calcule $MT = LT - ET$. Au plus tôt, T1 commence à 0, T2 et T3 à 3, T4 à 8, T5 à 12. Au plus tard, T3 commence à 10, et les autres tâches aux mêmes dates.
- **Résultat.** Durée : $D = 3 + 5 + 4 + 2 = 14$ semaines. Marge de T3 : $MT = 10 - 3 = 7$ semaines. Les autres marges sont nulles.
- **Interprétation.** T3 (programmation du M221) peut glisser de 7 semaines sans retarder la livraison : on peut donc retarder T3 sans danger, mais pas les autres tâches.

## Criticité AMDEC

$$C = G \times O \times D$$

**Ce que cela représente.**

- **Données.** Carton non saisi : G = 3 (arrêt), O = 2 (rare), D = 2 (le capteur de vide le détecte). Collision du robot : G = 5, O = 1, D = 3.
- **Résultat.** Carton : $C = 3 \times 2 \times 2 = 12$. Collision : $C = 5 \times 1 \times 3 = 15$.
- **Interprétation.** On traite d'abord la collision, avec un protecteur fixe et une détection de présence ([chapitre 10](10-securite-systemes-durabilite.md)). Un risque de gravité 5 se traite toujours. Vient ensuite le réglage de la dépression à 0,65 bar ([chapitre 5](05-capteurs-metrologie.md)).

::: demonstration Formule de la VAN
**Données.** Investissement $I$, flux annuels $F_t$, taux d'actualisation $a$, durée $n$.

**On cherche.** $VAN$.

**Raisonnement.** Démonstration directe : chaque flux futur est ramené à aujourd'hui par $(1+a)^{-t}$ (un euro dans 1 an vaut $1/(1+a)$ aujourd'hui).
**Étape 1, actualisation.** $VA_t = F_t / (1+a)^t$.
**Étape 2, somme.** $VAN = -I + \sum VA_t = -I + F \dfrac{1 - (1+a)^{-n}}{a}$ (flux constants).

**Conclusion.** $VAN = -I + F \dfrac{1-(1+a)^{-n}}{a}$ (€). Analyse d'unités : € ✓.
:::

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $ET$, $LT$ | début au plus tôt / au plus tard | T3 : 3 / 10 sem |
| $MT$, $ML$ | marges totale, libre | T3 : 7 sem |
| $G$, $O$, $D$ | gravité, occurrence, détection (1-5) | 3, 2, 2 |
| $C$ | criticité AMDEC | 12 à 15 ici |
| $I$, $F_t$, $a$ | investissement, flux, taux | 34 600 € ; 12 000 €/an ; 8 % |
| $VAN$, $TRI$, $DDR$ | rentabilité | 13 312 € ; ≈ 21,7 % ; 2,88 ans |

## Le regard du Système international

Les formules de la conduite de projet s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. En gestion de projet, on travaille en semaines, jours et heures (unités usuelles) : $1\text{ sem} = 604\,800\text{ s}$, $1\text{ h} = 3600\text{ s}$. L'euro (€) n'est pas une unité SI.

**Le coût horaire chargé et la durée du projet, convertis avant le calcul.** Ingénieur payé $42\,000\text{ €/an}$ pour $1\,750\text{ h/an}$ :

$$T_h = \frac{42\,000\,\text{€}}{1\,750\,\text{h/an}} = 24\,\text{€/h}$$

et la durée du projet cellule, $14\text{ sem}$, en unités SI : $14 \times 604\,800\,\text{s} = 8\,467\,200\,\text{s}$. Vérification : $24\,\text{€/h} \times 1\,750\,\text{h} = 42\,000\,\text{€}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $MT = LT - ET$, $ML = \min(ET_{suiv}) - EF$ | semaines | sem − sem = sem ✓ |
| $D = \text{somme des durées du plus long chemin}$ | semaines | sem ✓ |
| $C = G \times O \times D$ | G, O, D sans unité (1 à 5) | sans unité (1 à 125) ✓ |
| $VAN = -I + \sum_{t=1}^{n} \dfrac{F_t}{(1+a)^t}$ | $I$, $F_t$ en €, $a$ sans unité, $t$ en an | € ✓ |
| TRI : taux $a$ tel que $VAN(a) = 0$ | sans unité | % ✓ |
| $DDR = \dfrac{I}{G_{annuel}}$ | €, €/an | an ✓ |
| $\sum_{t=1}^n \dfrac{1}{(1+a)^t} = \dfrac{1 - (1+a)^{-n}}{a}$ | — | sans unité ✓ |
| $T_h = \dfrac{\text{salaire annuel chargé}}{n_{heures/an}}$ | €, h/an | €/h ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Une donnée dans une autre unité (sem, h, an, €…) se convertit dans l'unité de la formule **avant** tout calcul.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["1re : CdCF (ch. 1),<br/>jumeau (ch. 2), procédés (ch. 8)"] --> B["Projet en cycle V :<br/>PERT, AMDEC, VAN/TRI"]
    B --> C["Sécurité et durabilité<br/>(ch. 10) : risques et impacts"]
```

Le chapitre 9 de 2de posait le CdCF, le Gantt et le coût du projet cellule. Ce chapitre ajoute la **conduite complète** : marges PERT, AMDEC, VAN/TRI/DDR. C'est la base du projet de première, avant le [chapitre 10](10-securite-systemes-durabilite.md).

# Exemple travaillé

**Planifier et juger la rentabilité du projet cellule.** Le réseau a cinq tâches :

- T1, étude du CdCF : 3 semaines ;
- T2, CAO (conception assistée par ordinateur) et maquette : 5 semaines, après T1 ;
- T3, programmation de l'automate : 2 semaines, après T1 ;
- T4, assemblage : 4 semaines, après T2 ;
- T5, essais et recette : 2 semaines, après T3 et T4.

Investissement $I = 34\,600\,\text{€}$ : c'est un nouveau devis, plus bas que les 37 400 € du chapitre de seconde. Gain annuel $F = 12\,000\,\text{€/an}$ (main-d'œuvre économisée, avant les frais de fonctionnement), taux $a = 8\,\%$, durée $n = 5$ ans. Calculer ET/LT, les marges, la durée du projet, la VAN, le DDR et estimer le TRI.

**Étape 1, les dates au plus tôt.** T1 : ET = 0, EF = 3. T2 : ET = 3, EF = 8. T3 : ET = 3, EF = 5. T4 : ET = 8, EF = 12. T5 : ET = max(12, 5) = 12, EF = 14. **Durée du projet : 14 semaines.**

**Étape 2, les dates au plus tard et les marges.** T5 : LT = 12. T4 : LT = 8. T3 : LT = 12 − 2 = 10. T2 : LT = 8 − 5 = 3. T1 : LT = min(3, 10) − 3 = 0.

Les tâches T1, T2, T4 et T5 ont une marge nulle : c'est le **chemin critique**. Pour T3, $MT = 10 - 3 = 7$ semaines.

**Étape 3, la VAN.** Facteur d'annuité : $\dfrac{1 - 1{,}08^{-5}}{0{,}08} = \dfrac{1 - 0{,}680583}{0{,}08} = 3{,}99271$ ;

$$VAN = -34\,600 + 12\,000 \times 3{,}99271 = -34\,600 + 47\,912{,}5 = 13\,312{,}5\,\text{€} > 0 \;✓$$

**Étape 4, le DDR.**

$$DDR = \frac{34\,600}{12\,000} = 2{,}883\,\text{ans}$$

**Étape 5, le TRI.** On cherche le taux qui rend la VAN nulle, par essais :

- à 18 %, la VAN vaut +2 926 € ;
- à 20 %, elle vaut +1 287 € ;
- à 22 %, elle vaut −236 €.

Le TRI est donc entre 20 et 22 %. Une règle de trois donne $20 + 2 \times \dfrac{1\,287}{1\,287 + 236} \approx 21{,}7\,\%$. C'est plus que les 8 % demandés : le projet est rentable.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("--- PERT ---")
duree = {"T1": 3, "T2": 5, "T3": 2, "T4": 4, "T5": 2}
ET = {"T1": 0, "T2": 3, "T3": 3, "T4": 8, "T5": 12}
LT = {"T5": 12, "T4": 8, "T3": 10, "T2": 3, "T1": 0}
for t in duree:
    print(t, ": ET =", ET[t], "; LT =", LT[t], "; marge totale =",
          LT[t] - ET[t], "sem")
print("durée projet =", ET["T5"] + duree["T5"],
      "sem ; chemin critique T1-T2-T4-T5")
print("--- VAN et TRI ---")
I, F, a, n = 34600, 12000, 0.08, 5
fact = (1 - (1 + a) ** -n) / a
VAN = -I + F * fact
print("facteur d'annuité (8 %, 5 ans) =", fr(fact, 5), "; VAN =", fr(VAN, 1),
      "€ ; DDR =", fr(I / F, 2), "ans")
def van(taux):
    return -I + F * (1 - (1 + taux) ** -n) / taux
for tx in (0.18, 0.20, 0.22):
    print("VAN à", fr(tx * 100, 0), "% =", fr(van(tx), 0), "€")
tri = 0.20 + 0.02 * van(0.20) / (van(0.20) - van(0.22))
print("TRI ~", fr(tri * 100, 1), "%")
```

![Cinq barres sur 14 semaines : T1, T2, T4 et T5 se suivent en rouge, sans marge ; T3 dure 2 semaines à partir de la semaine 3 et peut glisser de 7 semaines](img/09-gantt-pert.svg)

**Sur le graphe.**

- **Barres.** T1, T2, T4 et T5 se suivent en rouge : c'est le chemin critique. T3 est à part, avec sa marge de 7 semaines.
- **Lecture.** La durée du projet se lit à la fin de T5 : 14 sem. La marge de T3 se lit entre la fin de sa barre (5) et le début de T5 (12) : 7 sem.
- **Interprétation.** Toute tâche du chemin critique qui prend du retard décale la livraison ; T3 peut absorber 7 sem d'imprévu.

# Pièges classiques

> **Piège classique** : confondre marge totale et marge libre. La marge totale ($MT = LT - ET$) regarde tout le projet ; la marge libre ne regarde que les successeurs immédiats. Une tâche peut avoir une grande marge totale et une marge libre nulle (elle bloque quand même son successeur). **Détection** : calculer les deux quand un doute existe.

> **Piège n°2** : calculer la VAN sans actualiser (somme brute des flux). $5 \times 12\,000 = 60\,000\,\text{€}$ paraît énorme, mais actualisés à 8 % ils ne valent que 47 912 € : la VAN réelle vaut 13 312 €, pas 25 400 €. **Détection** : toujours diviser le flux de l'année $t$ par $(1+a)^t$.

> **Piège n°3** : oublier les coûts de fonctionnement dans le DDR. $DDR = I/G_{annuel}$ utilise le **gain net** (économie de main d'œuvre moins coût de fonctionnement : énergie, maintenance). Avec 320 €/an de fonctionnement, le gain net vaut 11 680 €/an et DDR = 2,96 ans, pas 2,88 ans. **Détection** : DDR sur gain net, VAN sur flux nets.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Marge totale

**Difficulté : 1/5**

Une tâche a ET = 4 sem et LT = 9 sem. Calculer sa marge totale. Est-elle sur le chemin critique ?

**Solution**

$$MT = LT - ET = 9 - 4 = 5\,\text{sem}$$

La marge est positive : la tâche **n'est pas** sur le chemin critique ; elle peut glisser de 5 sem.

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("MT = 9 - 4 =", fr(9 - 4, 0), "sem ; pas sur le chemin critique")
```

::: demonstration
**Données.** ET = 4, LT = 9 (sem).

**On cherche.** MT.

**Raisonnement.** Démonstration directe : $MT = LT - ET$.

**Conclusion.** $MT = 5\,\text{sem}$. Analyse d'unités : sem ✓.
:::

## Exercice 2 — Criticité AMDEC

**Difficulté : 2/5**

Risque « rupture de convoyeur » : G = 4, O = 2, D = 3. Calculer la criticité et classer (seuil d'action : C ≥ 12).

**Solution**

$$C = 4 \times 2 \times 3 = 24 \geq 12$$

Le risque est **à traiter en priorité** (maintenance préventive, stock de courroie).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C = 4 * 2 * 3
print("C = 4 x 2 x 3 =", fr(C, 0), ">= 12 : à traiter en priorité")
```

::: demonstration
**Données.** G = 4, O = 2, D = 3.

**On cherche.** C.

**Raisonnement.** Démonstration directe : $C = G O D$.

**Conclusion.** $C = 24$. Analyse d'unités : sans unité ✓.
:::

## Exercice 3 — VAN simple

**Difficulté : 3/5**

$I = 10\,000\,\text{€}$, $F = 4000\,\text{€/an}$, $a = 10\,\%$, $n = 3$ ans. Calculer la VAN.

**Solution**

Facteur : $\dfrac{1 - 1{,}10^{-3}}{0{,}10} = \dfrac{1 - 0{,}751315}{0{,}10} = 2{,}48685$ ;

$$VAN = -10\,000 + 4000 \times 2{,}48685 = -10\,000 + 9947{,}4 = -52{,}6\,\text{€} < 0$$

Le projet **n'est pas rentable** à 10 % sur 3 ans.

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
a, n, F, I = 0.10, 3, 4000, 10000
fact = (1 - (1 + a) ** -n) / a
print("facteur =", fr(fact, 5), "; VAN = -10000 + 4000 x", fr(fact, 5), "=",
      fr(-I + F * fact, 1), "€ (négatif : pas rentable)")
```

::: demonstration
**Données.** $I = 10\,000$, $F = 4000$, $a = 0{,}10$, $n = 3$.

**On cherche.** VAN.

**Raisonnement.** Démonstration directe : $VAN = -I + F(1-(1+a)^{-n})/a$.

**Conclusion.** $VAN = -52{,}6\,\text{€}$. Analyse d'unités : € ✓.
:::

## Exercice 4 — DDR

**Difficulté : 3/5**

$I = 25\,000\,\text{€}$, gain net $G = 8000\,\text{€/an}$. Calculer le DDR. Interpréter.

**Solution**

$$DDR = \frac{25\,000}{8000} = 3{,}125\,\text{ans}$$

L'investissement est remboursé en un peu plus de 3 ans. Ce délai ignore l'actualisation : la VAN reste le meilleur juge.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("DDR = 25000 / 8000 =", fr(25000 / 8000, 3), "ans")
```

::: demonstration
**Données.** $I = 25\,000\,\text{€}$, $G = 8000\,\text{€/an}$.

**On cherche.** DDR.

**Raisonnement.** Démonstration directe : $DDR = I/G$.

**Conclusion.** $DDR = 3{,}125\,\text{ans}$. Analyse d'unités : €/(€/an) = an ✓.
:::

## Exercice 5 — Chemin critique

**Difficulté : 4/5**

Réseau : A (2) → B (3) → D (2) ; A → C (5) → D. Calculer la durée du projet et le chemin critique.

**Solution**

Chemin A-B-D : 2+3+2 = 7 ; chemin A-C-D : 2+5+2 = 9. **Durée = 9 sem, chemin critique A-C-D** (B a une marge de 2 sem).

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")
abd, acd = 2 + 3 + 2, 2 + 5 + 2
print("A-B-D =", abd, "sem ; A-C-D =", acd, "sem ; durée =", max(abd, acd),
      "; critique = A-C-D ; marge de B =", fr(acd - abd, 0), "sem")
```

::: demonstration
**Données.** Réseau A→B→D et A→C→D, durées 2, 3, 5, 2.

**On cherche.** Durée et chemin critique.

**Raisonnement.** Démonstration directe : la durée est le plus long chemin (max des sommes).

**Conclusion.** 9 sem ; critique A-C-D. Analyse d'unités : sem ✓.
:::

## Exercice 6 — Coût horaire chargé

**Difficulté : 4/5**

Opérateur : salaire brut 28 000 €/an, charges patronales 45 %, 1600 h/an travaillées. Calculer le coût horaire chargé. Un réglage prend 10 min : combien coûte-t-il en main d'œuvre ?

**Solution**

$$T_h = \frac{28\,000 \times 1{,}45}{1600} = \frac{40\,600}{1600} = 25{,}375\,\text{€/h} \qquad C_{MO} = \frac{10}{60} \times 25{,}375 = 4{,}23\,\text{€}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
Th = 28000 * 1.45 / 1600
print("T_h = 28000 x 1,45 / 1600 =", fr(Th, 3), "€/h ; 10 min =",
      fr(10 / 60 * Th, 2), "€")
```

::: demonstration
**Données.** 28 000 €/an, charges 45 %, 1600 h/an.

**On cherche.** $T_h$ et le coût de 10 min.

**Raisonnement.** Démonstration directe : $T_h = \text{salaire chargé}/\text{heures}$ ; coût = $T_h \times t$.

**Conclusion.** $T_h = 25{,}375\,\text{€/h}$ ; 10 min = 4,23 €. Analyse d'unités : €/h ✓, € ✓.
:::

## Exercice 7 — Projet complet de la cellule : AMDEC et rentabilité (exercice pivot : gestion de projet)

**Difficulté : 5/5**

On lance le projet de la cellule de palettisation (14 semaines, investissement $I = 34\,600\,\text{€}$). L'AMDEC du projet relève trois risques :

- R1, carton non saisi : G = 3, O = 2, D = 2 ;
- R2, collision du robot avec l'opérateur : G = 5, O = 1, D = 3 ;
- R3, moteur livré en retard : G = 3, O = 3, D = 4.

Le gain annuel net (main d'œuvre économisée 12 000 €/an moins fonctionnement 320 €/an) vaut 11 680 €/an. Durée de vie visée : 5 ans, taux 8 %.

![Une courbe qui descend : la valeur actuelle nette vaut 12 035 € à 8 %, elle s'annule à 20,4 %, puis elle devient négative](img/09-pivot-projet.svg)

1. Calculer les criticités C1, C2, C3 et classer les actions par ordre de priorité.
2. Calculer la VAN à 8 % sur 5 ans avec le gain net. Le projet est-il rentable ?
3. Calculer le DDR. Encadrer le TRI en calculant la VAN à 20 % puis à 21 %.
4. Rédiger la ligne « décision » du comité de projet.

**Rappel.** Le CdCF et la recette du projet cellule sont au [chapitre 1](01-besoin-exigences-ingenierie-systeme.md) ; le planning Gantt de 2de au [chapitre 9 de 2de](../technologie-seconde/09-gestion-projet-industriel.md) ; les formules VAN/DDR dans ce chapitre.

**Solution**

1. **Criticités.** $C_1 = 3 \times 2 \times 2 = 12$ ; $C_2 = 5 \times 1 \times 3 = 15$ ; $C_3 = 3 \times 3 \times 4 = 36$. R3 a la plus forte criticité, mais R2 peut blesser gravement : sa gravité vaut 5. On traite donc **R2 d'abord, puis R3, puis R1**.
   - R2 : protecteur fixe et détection de présence ([chapitre 10](10-securite-systemes-durabilite.md)).
   - R3 : un second fournisseur pour le moteur.
   - R1 : dépression réglée à 0,65 bar ([chapitre 5](05-capteurs-metrologie.md)).

2. **VAN.** Facteur à 8 %, 5 ans : 3,99271 ;

   $$VAN = -34\,600 + 11\,680 \times 3{,}99271 = -34\,600 + 46\,635 = 12\,035\,\text{€} > 0 \;✓$$

   **Rentable.**

3. **DDR.**

   $$DDR = \frac{34\,600}{11\,680} = 2{,}962\,\text{ans}$$

   TRI : à 20 %, le facteur vaut 2,9906 et la VAN 34 930 − 34 600 = +330 €. À 21 %, le facteur vaut 2,9260 et la VAN 34 176 − 34 600 = −424 €. La VAN s'annule entre les deux : **TRI ≈ 20,4 %**.

4. **Décision du comité.** « Projet accepté : VAN = 12 035 € à 8 %, TRI ≈ 20,4 %, DDR = 2,96 ans ; actions AMDEC lancées dans l'ordre R2, R3, R1. »

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C = [3 * 2 * 2, 5 * 1 * 3, 3 * 3 * 4]
print("criticités : R1 =", C[0], "; R2 =", C[1], "; R3 =", C[2],
      "; gravité 5 pour R2 : ordre R2, R3, R1")
I, G, a, n = 34600, 11680, 0.08, 5
fact = (1 - (1 + a) ** -n) / a
VAN = -I + G * fact
print("VAN (8 %, 5 ans) =", fr(VAN, 0), "€ ; DDR =", fr(I / G, 2), "ans")
def van(taux):
    return -I + G * (1 - (1 + taux) ** -n) / taux
tri = 0.20 + 0.01 * van(0.20) / (van(0.20) - van(0.21))
print("VAN(20%) =", fr(van(0.20), 0), "€ ; VAN(21%) =", fr(van(0.21), 0),
      "€ ; TRI ~", fr(tri * 100, 1), "%")
```

::: demonstration
**Données.** Trois risques AMDEC, $I = 34\,600\,\text{€}$, gain net 11 680 €/an, $a = 8\,\%$, $n = 5$.

**On cherche.** Les criticités, la VAN, le DDR, le TRI, la décision.

**Raisonnement.** Démonstration directe : $C = GOD$ ; $VAN = -I + G(1-(1+a)^{-n})/a$ ; $DDR = I/G$ ; TRI par encadrement de VAN = 0.

**Étape 1, AMDEC.** C1 = 12, C2 = 15, C3 = 36 ; R2 a une gravité de 5 : ordre R2, R3, R1.
**Étape 2, VAN.** 12 035 € > 0 : rentable.
**Étape 3, DDR.** 2,96 ans.
**Étape 4, TRI.** ≈ 20,4 % entre 20 et 21 %.

**Conclusion.** Décision : projet accepté, actions AMDEC dans l'ordre R2, R3, R1. Analyse d'unités : € ✓, ans ✓, % ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que vérifient les essais d'ensemble dans le cycle en V ?
2. Une tâche peut commencer entre la semaine 4 et la semaine 9. Quelle est sa marge ?
3. Pourquoi traiter un risque de gravité 5 même si sa criticité est faible ?
4. Que veut dire une valeur actuelle nette positive ?
5. Que vaut la valeur actuelle nette quand le taux est égal au taux de rentabilité interne ?

**Solution**

1. Ce qui a été écrit en face, pendant la conception. À revoir : [Le cycle en V structure le projet](#le-cycle-en-v-structure-le-projet).
2. $9 - 4 = 5$ semaines. À revoir : [Chemin critique et marges](#chemin-critique-et-marges).
3. Parce qu'une personne peut être gravement blessée. À revoir : [Criticité AMDEC](#criticite-amdec).
4. Le projet rapporte plus que le taux demandé. À revoir : [Les risques se notent en AMDEC, la rentabilité en VAN/TRI](#les-risques-se-notent-en-amdec-la-rentabilite-en-van-tri).
5. Elle vaut 0. À revoir : [Les risques se notent en AMDEC, la rentabilité en VAN/TRI](#les-risques-se-notent-en-amdec-la-rentabilite-en-van-tri).

## L'essentiel

- Cycle en V : besoin/CdCF → conception → réalisation → recette → DOE, avec livrables à chaque étape.
- PERT/Gantt : ET/EF, LT/LF ;
  - $\boldsymbol{MT = LT - ET}$ \quad $\boldsymbol{ML = \min(ET_{suiv}) - EF}$
  - chemin critique = tâches de marge nulle ; durée = plus long chemin.
- AMDEC :
  - $\boldsymbol{C = G \times O \times D}$ (1 à 125 ; on traite C ≥ 12, et toujours la gravité 5)
- Rentabilité :
  - $\boldsymbol{VAN = -I + \sum \dfrac{F_t}{(1+a)^t}}$ \quad $\boldsymbol{DDR = \dfrac{I}{G_{annuel}}}$ \quad TRI : VAN = 0
- Fil rouge : projet cellule — 14 sem, critique T1-T2-T4-T5, T3 marge 7 sem ; VAN = 12 035 €, TRI ≈ 20,4 %, DDR = 2,96 ans ; AMDEC R3 = 36, R2 = 15, R1 = 12.
- Image mentale : le V du projet, les barres du planning, et la courbe de la VAN qui coupe zéro au TRI.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Marge d'une tâche | $MT = LT - ET$ ; $ML$ | Ex. 1 |
| Chemin critique, durée | plus long chemin du réseau | Ex. 5 |
| Coter un risque | $C = G O D$ | Ex. 2, 7 |
| VAN d'un projet | $-I + F(1-(1+a)^{-n})/a$ | Ex. 3, 7 |
| Délai de récupération | $DDR = I/G$ | Ex. 4, 7 |
| Coût horaire chargé | salaire chargé / heures | Ex. 6 |
| TRI | taux où VAN = 0 (encadrement) | Ex. 7 |

# Ressources et liens

## Sources du cours

- [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, INRAE, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf) : plus longs chemins et ordonnancement.
- [*La politique d'investissement*, leçon 5, Aunege, université numérique](https://moodle.luniversitenumerique.fr/pluginfile.php/4241/mod_resource/content/0/Lecon_5_AUNEGE_La_politique_dinvestissement.pdf) : valeur actuelle nette, taux de rentabilité interne et délai de récupération.
- [AFNOR, *NF EN IEC 60812*, analyse des modes de défaillance et de leurs effets, 2018](https://www.boutique.afnor.org/en-gb/standard/nf-en-iec-60812/failure-modes-and-effects-analysis-fmea-and-fmeca/fa190819/82106) : gravité, occurrence, détection.
- [Ministère de l'Éducation nationale, *Programmes de spécialité de première STI2D*, BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) : conduite de projet en première STI2D.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [Gestion de projet industriel : CdCF, Gantt, coûts (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [CdCF et recette (1re)](01-besoin-exigences-ingenierie-systeme.md)
- [Cours — PERT, chemin critique, marges (recherche YouTube)](https://www.youtube.com/results?search_query=PERT+chemin+critique+marges+cours+gestion+de+projet)
- [Cours — AMDEC, VAN, TRI (recherche YouTube)](https://www.youtube.com/results?search_query=AMDEC+criticit%C3%A9+VAN+TRI+cours)
