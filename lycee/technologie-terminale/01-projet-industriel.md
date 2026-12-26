---
id: Timmy-TEC-TLE-PIND-001
titre: Projet industriel : conception et prototypage du système
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, technologie, sti2d, projet industriel, cycle en V, maquettage, prototypage, recette, PERT, Gantt, TRS, ROI]
ordre: 1
resume: Conduire un projet industriel en terminale, c'est suivre le cycle en V : du besoin exprimé au CdCF jusqu'au prototype validé par la recette. On planifie les tâches (Gantt, PERT, chemin critique), on calcule le temps alloué par pièce et les pertes d'une ligne, puis on juge la rentabilité. Fil rouge : la cellule de palettisation, 6 cartons par minute, 34 600 €, projet en 14 semaines.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [conduite de projet technologique (1re)](../technologie-premiere/09-projet-technologique.md) · [ingénierie et conception : CdCF (1re)](../technologie-premiere/01-besoin-exigences-ingenierie-systeme.md) · [gestion de projet industriel : CdCF, planning (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [modélisation et jumeau numérique (1re)](../technologie-premiere/02-modelisation-simulation-jumeau.md) · **Sert à** : [systèmes automatisés et sécurité fonctionnelle](02-systemes-automatises-securite.md) · [gestion de production : lean et ordonnancement](03-gestion-production-lean.md)

> **Programme officiel** · Programme de physique-chimie et mathématiques de terminale STI2D (BO spécial n° 8 du 25 juillet 2019) · mener une démarche de projet pour répondre à une problématique technologique : planifier, prototyper, tester et valider

> **Au-delà du programme** · Le chemin critique, le taux de rendement synthétique et le calcul de rentabilité sont étudiés après le bac, en BUT et en école d'ingénieurs.

**À la fin de ce cours, vous saurez :**

- situer chaque étape d'un projet dans le cycle en V ;
- distinguer une maquette numérique et un prototype ;
- trouver le chemin critique et les marges (exercices 5 et 7) ;
- calculer un temps alloué par pièce (exercice 1) ;
- mesurer les pertes d'une ligne avec le TRS (exercices 3 et 4) ;
- juger la rentabilité d'un projet (exercices 2, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le cycle en V conduit le projet du besoin au prototype validé

Un **projet industriel** suit le **cycle en V**. On descend d'abord : le besoin est écrit dans le CdCF (cahier des charges fonctionnel), puis viennent la conception et la maquette numérique. En bas du V se trouve le **prototype**.

On remonte ensuite par les vérifications : essais de chaque partie, essais d'ensemble, puis **recette**. La recette mesure le système réel devant le client. Un PV (procès-verbal) en écrit le résultat.

Chaque étape de la descente a son essai en face : la recette vérifie le CdCF. Si l'on saute un essai, on risque de livrer un système non conforme sans le savoir.

![Un V : on descend du besoin à la conception puis à la maquette numérique, on passe par le prototype réel, puis on remonte par les essais de chaque partie, les essais d'ensemble et la recette ; des pointillés relient chaque étape à l'essai qui la vérifie](img/01-cycle-v.svg)

::: facile
Le projet suit un chemin en forme de V.
On descend du besoin à la conception.
On construit le prototype en bas.
On remonte par les essais.
La recette mesure le système réel.
Le procès-verbal (PV) conclut : conforme ou non.
:::

## Maquettage numérique et prototype ne sont pas la même chose

La **maquette numérique** est dessinée en CAO (conception assistée par ordinateur). Elle ne coûte presque rien à modifier. Le **prototype** est réel : on le fabrique, on le branche, on le mesure.

On passe de l'un à l'autre par le **prototypage rapide** : impression 3D ou découpe laser. La règle du projet : on itère sur la maquette, on valide sur le prototype.

::: facile
La maquette numérique existe dans l'ordinateur.
On la corrige en quelques clics.
Le prototype est un objet réel.
On le branche et on le mesure.
La maquette sert à chercher, le prototype sert à prouver.
:::

## Le planning se lit en chemin critique

Les tâches du projet (analyse, conception, programme automate, assemblage, essais) ont des **durées** et des **prédécesseurs**. Le diagramme de **Gantt** place chaque tâche dans le temps. Le réseau **PERT** (méthode de programmation et d'évaluation des tâches) calcule les dates au plus tôt et au plus tard.

Le **chemin critique** est la suite de tâches sans marge : il fixe la durée totale du projet. Un retard sur une tâche critique décale donc tout le projet. Une tâche qui a de la marge peut glisser, tant que son retard reste inférieur à cette marge.

::: facile
Chaque tâche a une durée et un prédécesseur.
Le Gantt montre les tâches dans le temps.
Le réseau PERT (méthode des dates et des marges) trouve le chemin critique.
Le chemin critique est la suite des tâches sans marge.
La durée du projet est la somme des durées du chemin critique.
:::

> **À retenir** : un projet industriel se conduit en cycle en V. On conçoit sur maquette numérique, on valide sur prototype réel — et se planifie par le chemin critique PERT, qui donne la durée minimale du projet.

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Durée du projet (chemin critique) | $D_{projet}$ | somme des durées des tâches critiques | semaine |
| Marge totale d'une tâche | $M$ | début au plus tard moins début au plus tôt : $M = LS - ES$ | semaine |
| Temps alloué par pièce (*takt time*) | $T_t$ | $T_t = \dfrac{T_{ouvrable}}{D}$ | s/unité |
| TRS (taux de rendement synthétique) | $TRS$ | $TRS = A \times P \times Q$ | sans unité (ou %) |
| Disponibilité | $A$ | $A = \dfrac{T_{fonct}}{T_{fonct} + T_{arrêt}}$ | sans unité |
| Performance | $P$ | $P = \dfrac{T_{cycle\ théorique}}{T_{cycle\ réel}}$ | sans unité |
| Qualité | $Q$ | $Q = \dfrac{n_{bonnes}}{n_{totales}}$ | sans unité |
| ROI (retour sur investissement) sur la durée de vie | $ROI$ | $ROI = \dfrac{G_{tot} - I}{I} \times 100$ | % |
| Délai de récupération | $DR$ | $DR = \dfrac{I}{G_{an}}$ | an |

## Le chemin critique fixe la durée du projet (PERT)

Chaque tâche $i$ a une durée $d_i$. On note $ES_i$ son début au plus tôt et $EF_i$ sa fin au plus tôt : $EF_i = ES_i + d_i$. Une tâche commence quand tous ses prédécesseurs sont finis : $ES_i$ est donc le plus grand de leurs $EF$.

On note $LS_i$ le début au plus tard, sans retarder le projet. La **marge totale** $M_i = LS_i - ES_i$ est le retard permis. Sur le chemin critique, elle est nulle.

$$D_{projet} = \sum_{i \in \text{critique}} d_i$$

**Ce que cela représente.**

- **Données.** Durées en semaines : A 2, B 4, C 2, D 4, E 3, F 2, G 3. B, C et D suivent A ; E suit B et C ; F suit D et E ; G suit F.
- **Méthode.** A finit à 2, B à 6, C à 4, D à 6. E attend B et C : elle commence à 6 et finit à 9. F attend D et E : elle commence à 9 et finit à 11. G finit à 14.
- **Résultat.** Chemin critique : A → B → E → F → G (marges nulles) ; $D_{projet} = 2+4+3+2+3 = 14$ semaines. Marge de C : $ES(E) - EF(C) = 6 - 4 = 2$ sem. Marge de D : $ES(F) - EF(D) = 9 - 6 = 3$ sem.
- **Interprétation.** C et D peuvent glisser de 2 et 3 semaines sans retarder la livraison ; B, E, F, G ne peuvent pas : on surveille ces tâches en priorité, ainsi que A.

::: demonstration Durée du projet par le chemin critique (PERT)
**Données.** Réseau de tâches A à G avec durées et prédécesseurs du texte.

**On cherche.** $D_{projet}$ et les marges totales.

**Raisonnement.** Démonstration directe : propagation des dates au plus tôt, puis lecture des marges. Ici, C et D n'ont chacune qu'un successeur, et il est critique : leur marge se lit donc sur ses dates au plus tôt.
**Étape 1, dates au plus tôt.** $ES = \max(EF_{\text{prédécesseurs}})$, $EF = ES + d$ : on obtient EF(A)=2, EF(B)=6, EF(C)=4, EF(D)=6, EF(E)=9, EF(F)=11, EF(G)=14.
**Étape 2, marges.** $M_i = ES_{successeur} - EF_i$ : $M_C = 6-4 = 2$ sem, $M_D = 9-6 = 3$ sem, les autres tâches ont $M = 0$.
:::: calcul Chemin critique et marges
- [4] A : ES = 0, EF = 0 + 2 = 2 sem.
- [4] B : ES = EF(A) = 2, EF = 2 + 4 = 6 sem.
- [4] C : ES = 2, EF = 2 + 2 = 4 sem ; D : ES = 2, EF = 2 + 4 = 6 sem.
- [4] E : ES = max(EF(B), EF(C)) = max(6, 4) = 6, EF = 6 + 3 = 9 sem.
- [4] F : ES = max(EF(D), EF(E)) = max(6, 9) = 9, EF = 9 + 2 = 11 sem.
- [3] G : ES = 11, EF = 11 + 3 = 14 sem.
- [2] Tâches de marge nulle : A, B, E, F, G.
- [1] $D_{projet} = 14$ sem ; $M_C = 2$ sem ; $M_D = 3$ sem.
::::

**Conclusion.** $D_{projet} = \sum_{i \in \text{critique}} d_i = 14$ semaines ; les tâches C et D ont respectivement 2 et 3 semaines de marge totale. Analyse d'unités : sem + sem = sem ✓.

**Source.** [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, INRAE, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf)
:::

## Le takt time cale la production sur la demande

Quand on ne produit que ce qui est demandé, chaque pièce a un temps alloué : le **takt time** $T_t$. Le mot vient de l'allemand *Takt*, la mesure en musique.

$$T_t = \frac{T_{ouvrable}}{D}$$

**Ce que cela représente.**

- **Données.** Journée de 8 h = 480 min ouvrables ; demande $D = 2\,880$ cartons/jour (soit 6 cartons/min).
- **Résultat.** $T_t = \dfrac{480}{2\,880} = \dfrac{1}{6}$ min $= 10$ s/carton.
- **Interprétation.** Chaque poste dispose de 10 s au plus par carton. C'est l'exigence du CdCF : 6 cartons/min au moins, avec la flexibilité F0, donc sans négociation.

## Le TRS mesure le rendement réel d'une ligne

Le **taux de rendement synthétique (TRS)** décompose les pertes d'une ligne de production en trois facteurs :

$$TRS = A \times P \times Q \quad \text{avec} \quad A = \frac{T_{fonct}}{T_{fonct} + T_{arrêt}} \; ; \; P = \frac{T_{cycle\ théorique}}{T_{cycle\ réel}} \; ; \; Q = \frac{n_{bonnes}}{n_{totales}}$$

**Ce que cela représente.**

- **Données.** Ligne de la cellule sur 8 h : arrêts 38 min, cycle théorique 10 s, cycle réel 10,5 s. La ligne tourne donc 442 min et fait $442 \times 60/10{,}5 \approx 2\,525$ cartons, dont 2 endommagés.
- **Résultat.** $A = \dfrac{480 - 38}{480} = 0{,}921$ ; $P = \dfrac{10}{10{,}5} = 0{,}952$ ; $Q = \dfrac{2\,523}{2\,525} = 0{,}9992$ ; $TRS = A \times P \times Q = 0{,}876$ soit $87{,}6\,\%$.
- **Interprétation.** La ligne sort 2 523 bons cartons au lieu de 2 880 : 87,6 % de la demande. Il faut donc réduire les arrêts et accélérer le cycle, ou travailler plus longtemps.

## Le ROI juge la rentabilité du projet

Sur une durée de vie de $n_{an}$ années, avec un investissement $I$ et un gain annuel $G_{an}$ (économie de main-d'œuvre, rebuts évités) :

$$ROI = \frac{n_{an} \, G_{an} - I}{I} \times 100 \qquad DR = \frac{I}{G_{an}}$$

**Ce que cela représente.**

- **Données.** Cellule : $I = 34\,600\,\text{€}$, $G_{an} = 12\,400\,\text{€/an}$ (une partie du temps d'un opérateur, occupé à d'autres tâches), $n_{an} = 5$ ans.
- **Résultat.** $ROI = \dfrac{5 \times 12\,400 - 34\,600}{34\,600} \times 100 = \dfrac{27\,400}{34\,600} \times 100 = 79{,}2\,\%$ ; $DR = \dfrac{34\,600}{12\,400} = 2{,}79$ ans (valeur approchée).
- **Interprétation.** L'investissement est remboursé en 2,8 ans, pour une cellule qui sert 5 ans. Ce calcul simple oublie l'entretien et la valeur de l'argent dans le temps.

| Symbole | Signification | Dans la cellule |
|---|---|---|
| $T_t$ | takt time (s/unité) | 10 s/carton |
| $TRS$ | taux de rendement synthétique | 87,6 % |
| $A, P, Q$ | disponibilité, performance, qualité | 0,921 ; 0,952 ; 0,9992 |
| $D_{projet}$ | durée du projet (sem) | 14 sem |
| $M_i$ | marge totale de la tâche $i$ (sem) | 2 sem pour C |
| $ROI$, $DR$ | retour sur investissement (%), délai de récupération (an) | 79,2 % ; 2,79 ans |

## Le regard du Système international

Les formules du projet s'écrivent avec les [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units) du SI (Système international) : mètre, kilogramme, seconde, ampère, kelvin, mole et candela. On y ajoute des unités dérivées : le joule $1\text{J} = 1\text{N·m} = 1\text{W·s}$, le watt $1\text{W} = 1\text{J/s}$, le newton $1\text{N} = 1\text{kg·m·s}^{-2}$. La semaine, l'euro et le pourcentage ne sont pas des unités du SI.

**La force de préhension du robot à ventouses, convertie en SI avant le calcul.** La dépression de maintien vaut $\Delta p = 0{,}6\,\text{bar}$. Or $1\text{ bar} = 10^{5}\text{ Pa}$, donc $\Delta p = 0{,}6 \times 10^{5}\,\text{Pa} = 6{,}0 \times 10^{4}\,\text{Pa}$ (conversion **avant** le calcul).

Pour ce projet, on monte 4 ventouses de 50 mm de diamètre, plus grandes qu'en première. Chacune a une section de $20\,\text{cm}^{2}$ environ : $1\text{ cm}^{2} = 10^{-4}\text{ m}^{2}$, donc $S = 4 \times 20 \times 10^{-4}\,\text{m}^{2} = 8{,}0 \times 10^{-3}\,\text{m}^{2}$. La force de maintien est :

$$F = \Delta p \times S = 6{,}0 \times 10^{4}\,\text{Pa} \times 8{,}0 \times 10^{-3}\,\text{m}^{2} = 480\,\text{N}$$

Le poids du carton vaut $P = m \, g = 12\,\text{kg} \times 9{,}81\,\text{m/s}^{2} = 117{,}72\,\text{N}$ (arrondi à $117{,}7\,\text{N}$). Le coefficient de sécurité vaut $\dfrac{480}{117{,}7} = 4{,}08$ : il dépasse largement 2, la valeur minimale choisie ici ✓.

**L'énergie du convoyeur 48 W, en joules.** Le convoyeur développe $P = 48\,\text{W}$ ; en une journée de $8\,\text{h} = 8 \times 3\,600\,\text{s} = 28\,800\,\text{s}$ :

$$E = P \times t = 48\,\text{W} \times 28\,800\,\text{s} = 1\,382\,400\,\text{J} = 1{,}3824\,\text{MJ}$$

et en kWh (1 kWh = 3,6 MJ) : $E = \dfrac{1{,}3824}{3{,}6} = 0{,}384\,\text{kWh/jour}$ ; sur 220 jours : $84{,}48\,\text{kWh/an}$, soit $21{,}12\,\text{€/an}$ à $0{,}25\,\text{€/kWh}$ ✓ (même calcul que le coût de fonctionnement du CdCF).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $T_t = T_{ouvrable}/D$ | $T_{ouvrable}$ en s, $D$ en unités | s/unité ✓ (10 s/carton) |
| $TRS = A \times P \times Q$ | facteurs sans unité | sans unité (on affiche %) ✓ |
| $A = T_{fonct}/(T_{fonct}+T_{arrêt})$ | durées en s (ou min, idem) | s/s = 1 ✓ |
| $ROI = (n_{an} G_{an} - I)/I \times 100$ | $I$, $G_{an}$ en €, $n_{an}$ en an | €/€ = 1, donc % ✓ |
| $DR = I/G_{an}$ | $I$ en €, $G_{an}$ en €/an | $\text{€}/(\text{€/an}) = \text{an}$ ✓ |
| $F = \Delta p \times S$ | $\Delta p$ en Pa, $S$ en m² | $\text{Pa} \times \text{m}^{2} = \text{N}$ ✓ |
| $E = P \times t$ | $P$ en W, $t$ en s | $\text{W} \times \text{s} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. On convertit d'abord (bar → Pa, cm² → m², h → s, kWh → J), puis on calcule dans les unités SI de la formule.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : CdCF,<br/>planning Gantt"] --> B["1re : projet technologique,<br/>cycle en V, recette"]
    B --> C["Tle : projet industriel,<br/>PERT, TRS, ROI"]
    C --> D["Systèmes automatisés<br/>et sécurité (ch. 2)"]
    C --> E["Gestion de production<br/>lean, flux tirés (ch. 3)"]
```

En 2de, le [planning Gantt](../technologie-seconde/09-gestion-projet-industriel.md) posait les tâches du projet cellule. En 1re, le [projet technologique](../technologie-premiere/09-projet-technologique.md) déroulait le cycle en V jusqu'à la recette. Ce chapitre donne les calculs qui servent à conduire un projet : chemin critique, temps par pièce, TRS et rentabilité. La cellule sera automatisée au [chapitre 2](02-systemes-automatises-securite.md) puis sa production organisée au [chapitre 3](03-gestion-production-lean.md).

# Exemple travaillé

**Planifier le projet de la cellule de palettisation et juger sa rentabilité.** Le réseau PERT est celui de la section « Les formules » (tâches A à G, durées en semaines).

La cellule coûte $I = 34\,600\,\text{€}$ et économise $G_{an} = 12\,400\,\text{€/an}$ pendant $n_{an} = 5$ ans. La production visée est de 2 880 cartons/jour sur 480 min ouvrables. Calculer la durée du projet, le takt time, le ROI et le délai de récupération.

**Étape 1, la durée du projet.** Par propagation des dates au plus tôt (démonstration ci-dessus) : chemin critique A → B → E → F → G.

$$D_{projet} = 2 + 4 + 3 + 2 + 3 = 14\,\text{semaines}$$

**Étape 2, le takt time.**

$$T_t = \frac{480\,\text{min}}{2\,880} = \frac{1}{6}\,\text{min} = 10\,\text{s/carton}$$

La cellule respecte son CdCF si chaque poste tient 10 s par carton.

**Étape 3, la rentabilité.**

$$ROI = \frac{5 \times 12\,400 - 34\,600}{34\,600} \times 100 = \frac{27\,400}{34\,600} \times 100 = 79{,}19\,\% \approx 79{,}2\,\%$$

$$DR = \frac{34\,600}{12\,400} = 2{,}7903\,\text{an} \approx 2{,}8\,\text{an}$$

**Étape 4, vérifier.** Ordre de grandeur : 5 ans de gain = 62 000 € > 34 600 € d'investissement, donc ROI positif ✓. Le délai de récupération 2,8 ans est inférieur aux 5 ans de durée de vie ✓. Le takt time 10 s/carton correspond à 6 cartons/min ✓ (cohérence avec le CdCF).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

d_projet = 2 + 4 + 3 + 2 + 3
takt_min = 480 / 2880
I, G_an, n_an = 34600, 12400, 5
roi = (n_an * G_an - I) / I * 100
dr = I / G_an
print("durée du projet (chemin critique A-B-E-F-G) :", d_projet, "semaines")
print("takt time :", fr(takt_min * 60, 1), "s/carton, soit",
      fr(60 / (takt_min * 60), 1), "cartons/min")
print("ROI sur 5 ans :", fr(roi, 1), "% ; delai de recuperation :", fr(dr, 2),
      "ans")
```

![Planning sur 14 semaines : les tâches A, B, E, F et G, en rouge, se suivent sans trou ; C et D, en bleu, ont une marge de 2 et 3 semaines en pointillés](img/01-gantt-pert.svg)

**Sur le schéma.**

- **Lecture.** Les barres A, B, E, F, G se touchent sans trou : c'est le chemin critique (14 sem). C et D finissent avant que la tâche suivante commence : l'écart est leur marge.
- **Interprétation.** Tout retard sur A, B, E, F ou G décale la livraison. C et D peuvent attendre un peu.

# Pièges classiques

> **Piège classique** : confondre maquette numérique et prototype. Une maquette CAO validée en simulation ne prouve pas que le système réel tient son CdCF : seule la recette sur le prototype réel conclut. **Détection** : sans PV de recette, le projet n'est pas validé.

> **Piège n°2** : oublier la marge dans le planning. Dire « le projet dure 14 semaines » sans dire que seules 5 tâches sont critiques conduit à surveiller les mauvaises tâches. **Détection** : toujours calculer les marges totales avant de dire qui est prioritaire.

> **Piège n°3** : confondre TRS et rendement. Le rendement compare deux puissances (utile/reçue) ; le TRS mesure les pertes de temps d'une ligne (arrêts, cadence, rebuts). Un moteur peut avoir un excellent rendement sur une ligne souvent arrêtée. **Détection** : le TRS se calcule avec des durées et des pièces, sans aucun watt.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Takt time d'une ligne

**Difficulté : 1/5**

Une ligne ouvre 7 h/jour (420 min) et doit livrer 1 400 pièces/jour. Calculer le takt time en secondes par pièce.

**Solution**

$$T_t = \frac{420 \times 60}{1\,400} = \frac{25\,200}{1\,400} = 18\,\text{s/pièce}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("takt time = 420 x 60 / 1400 =", fr(420 * 60 / 1400, 1), "s/piece")
```

::: demonstration
**Données.** $T_{ouvrable} = 420\,\text{min} = 25\,200\,\text{s}$, $D = 1\,400$ pièces.

**On cherche.** $T_t$.

**Raisonnement.** Démonstration directe : $T_t = T_{ouvrable}/D$.

**Conclusion.** $T_t = 25\,200/1\,400 = 18\,\text{s/pièce}$. Analyse d'unités : s/pièce ✓.
:::

## Exercice 2 — ROI simple

**Difficulté : 2/5**

Un investissement de $I = 8\,000\,\text{€}$ rapporte $G_{an} = 2\,000\,\text{€/an}$ pendant 5 ans. Calculer le ROI et le délai de récupération.

**Solution**

$$ROI = \frac{5 \times 2\,000 - 8\,000}{8\,000} \times 100 = \frac{2\,000}{8\,000} \times 100 = 25\,\%$$

$$DR = \frac{8\,000}{2\,000} = 4\,\text{an}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
I, G, n = 8000, 2000, 5
print("ROI =", fr((n * G - I) / I * 100, 1), "% ; DR =", fr(I / G, 1), "ans")
```

::: demonstration
**Données.** $I = 8\,000\,\text{€}$, $G_{an} = 2\,000\,\text{€/an}$, $n_{an} = 5$ ans.

**On cherche.** $ROI$ et $DR$.

**Raisonnement.** Démonstration directe : définitions du ROI et du délai de récupération.

**Conclusion.** $ROI = 25\,\%$ et $DR = 4$ ans. Analyse d'unités : €/€ = 1 (%) ; €/(€/an) = an ✓.
:::

## Exercice 3 — Disponibilité d'une ligne

**Difficulté : 3/5**

Sur 8 h de fonctionnement prévu, la ligne de palettisation s'arrête 48 min (bourrage, changement de palette). Calculer la disponibilité $A$.

**Solution**

$$A = \frac{480 - 48}{480} = \frac{432}{480} = 0{,}90 \;\text{soit}\; 90\,\%$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("disponibilite A = (480 - 48) / 480 =", fr((480 - 48) / 480 * 100, 1),
      "%")
```

::: demonstration
**Données.** $T_{fonct} + T_{arrêt} = 480\,\text{min}$, $T_{arrêt} = 48\,\text{min}$.

**On cherche.** $A$.

**Raisonnement.** Démonstration directe : $A = T_{fonct}/(T_{fonct}+T_{arrêt})$.

**Conclusion.** $A = 432/480 = 0{,}90 = 90\,\%$. Analyse d'unités : min/min = 1 ✓.
:::

## Exercice 4 — TRS complet d'une ligne

**Difficulté : 3/5**

La ligne de la cellule a : disponibilité 90 %, cycle théorique 10 s, cycle réel 11 s, 5 pièces rebutées sur 1 000. Calculer le TRS en %.

**Solution**

$$P = \frac{10}{11} = 0{,}909 \; ; \; Q = \frac{995}{1\,000} = 0{,}995$$

$$TRS = 0{,}90 \times 0{,}909 \times 0{,}995 = 0{,}8140 \;\text{soit}\; 81{,}4\,\%$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
A, P, Q = 0.90, 10 / 11, 995 / 1000
print("P =", fr(P * 100, 1), "% ; Q =", fr(Q * 100, 2), "% ; TRS =",
      fr(A * P * Q * 100, 1), "%")
```

::: demonstration
**Données.** $A = 0{,}90$, $T_{th} = 10\,\text{s}$, $T_{réel} = 11\,\text{s}$, 5 rebuts sur 1 000.

**On cherche.** $TRS$.

**Raisonnement.** Démonstration directe : $TRS = A \times P \times Q$ avec $P = T_{th}/T_{réel}$ et $Q = n_{bonnes}/n_{totales}$.

**Conclusion.** $TRS = 0{,}90 \times (10/11) \times 0{,}995 = 0{,}814 = 81{,}4\,\%$. Analyse d'unités : sans unité ✓.
:::

## Exercice 5 — Marge totale d'une tâche

**Difficulté : 4/5**

La tâche C, choix des capteurs, dure 2 semaines. Elle suit A, qui dure 2 semaines. Elle précède E, qui commence au plus tôt à la semaine 6. Calculer EF(C), ES(E) et la marge totale de C.

**Solution**

$$EF(C) = ES(C) + d_C = 2 + 2 = 4\,\text{semaines}$$

$$ES(E) = \max(EF(B), EF(C)) = 6\,\text{semaines} \quad \ \text{ donc }\  \quad M_C = ES(E) - EF(C) = 6 - 4 = 2\,\text{semaines}$$

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")
EF_C = 2 + 2
ES_E = 6
print("EF(C) =", EF_C, "sem ; ES(E) =", ES_E, "sem ; marge totale de C =",
      fr(ES_E - EF_C, 1), "sem")
```

::: demonstration
**Données.** $d_A = 2$, $d_C = 2$, prédécesseur de C = A ; ES(E) = 6 sem.

**On cherche.** $EF(C)$ et $M_C$.

**Raisonnement.** Démonstration directe : $EF = ES + d$ ; marge totale $M = ES_{succ} - EF$.

**Conclusion.** $EF(C) = 4$ sem, $M_C = 6 - 4 = 2$ sem. Analyse d'unités : sem ✓.
:::

## Exercice 6 — Coût de revient d'une palette

**Difficulté : 4/5**

Une palette complète (60 cartons de 12 kg) coûte : énergie 0,42 €, main-d'œuvre 3,10 €, amortissement de la cellule 1,85 €, consommables (ventouses) 0,60 €. Calculer le coût de revient d'une palette et celui d'un carton.

**Solution**

$$C_{palette} = 0{,}42 + 3{,}10 + 1{,}85 + 0{,}60 = 5{,}97\,\text{€}$$

$$C_{carton} = \frac{5{,}97}{60} = 0{,}0995\,\text{€} \approx 0{,}10\,\text{€/carton}$$

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
C = 0.42 + 3.10 + 1.85 + 0.60
print("coût palette =", fr(C, 2), "€ ; coût carton =", fr(C / 60, 4), "€")
```

::: demonstration
**Données.** Quatre postes de coût en € par palette de 60 cartons.

**On cherche.** $C_{palette}$ et $C_{carton}$.

**Raisonnement.** Démonstration directe : somme des postes, puis division par 60.

**Conclusion.** $C_{palette} = 5{,}97\,\text{€}$ ; $C_{carton} \approx 0{,}0995\,\text{€}$. Analyse d'unités : € ✓ ; €/palette ÷ cartons = €/carton ✓.
:::

## Exercice 7 — Planning PERT et décision de lancement (exercice pivot : conduite de projet)

**Difficulté : 5/5**

On lance le projet de la cellule de palettisation. Voici les tâches, avec leur durée en semaines. 

- A, besoin : 2.
- B, conception : 4, après A.
- C, capteurs : 2, après A.
- D, programme de l'automate : 4, après A.
- E, assemblage : 3, après B et C.
- F, recette : 2, après D et E.
- G, mise en série : 3, après F.

Budget $I = 34\,600\,\text{€}$, gain $G_{an} = 12\,400\,\text{€/an}$ sur 5 ans. Production visée : 2 880 cartons/jour sur 480 min.

![Réseau des tâches : A mène à B, C et D ; B et C mènent à E ; D et E mènent à F, puis G. Le chemin A, B, E, F, G est en rouge ; la marge vaut 2 semaines pour C et 3 pour D](img/01-pivot-projet.svg)

1. Calculer les dates au plus tôt EF de chaque tâche et la durée du projet.
2. Quelles sont les tâches du chemin critique ? Quelles sont les marges de C et D ?
3. Calculer le takt time, le ROI et le délai de récupération. Le lancement est-il accepté ?

**Rappel.** La date au plus tôt d'une tâche vaut $ES = \max(EF_{\text{prédécesseurs}})$ et sa fin au plus tôt $EF = ES + d$ ; la marge totale vaut $M = ES_{succ} - EF$ ([projet industriel : conception et prototypage](01-projet-industriel.md), section « Les formules »). Le ROI se calcule sur la durée de vie : $ROI = (n_{an} G_{an} - I)/I \times 100$.

**Solution**

1. **Dates au plus tôt.** EF(A) = 2 ; EF(B) = 6 ; EF(C) = 4 ; EF(D) = 6. ES(E) = max(6, 4) = 6, EF(E) = 9 ; ES(F) = max(6, 9) = 9, EF(F) = 11 ; EF(G) = 14.

   $$D_{projet} = 14\,\text{semaines}$$

2. **Chemin critique et marges.** Tâches de marge nulle : A, B, E, F, G (chemin A → B → E → F → G). Marges : $M_C = 6 - 4 = 2$ sem ; $M_D = 9 - 6 = 3$ sem.

3. **Takt time, ROI, DR.**

   $$T_t = \frac{480 \times 60}{2\,880} = 10\,\text{s/carton} \; ; \; ROI = \frac{5 \times 12\,400 - 34\,600}{34\,600} \times 100 = 79{,}2\,\% \; ; \; DR = \frac{34\,600}{12\,400} \approx 2{,}8\,\text{an}$$

   **Décision** : lancement accepté. Le projet dure 14 semaines et se rembourse en 2,8 ans, avant la fin des 5 ans. Les 10 s par carton deviennent l'objectif de la recette. On surveille d'abord A, B, E, F et G.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

ef = {}
ef["A"] = 2
ef["B"] = ef["A"] + 4
ef["C"] = ef["A"] + 2
ef["D"] = ef["A"] + 4
es_e = max(ef["B"], ef["C"])
ef["E"] = es_e + 3
es_f = max(ef["D"], ef["E"])
ef["F"] = es_f + 2
ef["G"] = ef["F"] + 3
print("EF :", ef)
print("durée projet =", ef["G"], "sem ; marge C =", es_e - ef["C"],
      "sem ; marge D =", es_f - ef["D"], "sem")
I, G, n = 34600, 12400, 5
print("takt =", fr(480 * 60 / 2880, 1), "s/carton ; ROI =",
      fr((n * G - I) / I * 100, 1), "% ; DR =", fr(I / G, 2),
      "ans → lancement accepte")
```

::: demonstration
**Données.** Réseau PERT A-G (durées, prédécesseurs), $I = 34\,600\,\text{€}$, $G_{an} = 12\,400\,\text{€/an}$, $n_{an} = 5$ ans, 480 min/jour, 2 880 cartons/jour.

**On cherche.** $D_{projet}$, le chemin critique, $T_t$, $ROI$, $DR$, la décision.

**Raisonnement.** Démonstration directe : propagation des dates au plus tôt, marges, puis formules du takt time, du ROI et du DR.
**Étape 1, dates.** EF(A)=2, EF(B)=6, EF(C)=4, EF(D)=6, EF(E)=9, EF(F)=11, EF(G)=14.
**Étape 2, marges.** $M_C = 2$ sem, $M_D = 3$ sem ; critique = A, B, E, F, G.
**Étape 3, rentabilité.** $T_t = 10\,\text{s/carton}$ ; $ROI = 79{,}2\,\%$ ; $DR \approx 2{,}8$ ans < 5 ans.

**Conclusion.** $D_{projet} = 14$ sem ; lancement accepté. Analyse d'unités : sem ✓, s/carton ✓, % ✓, an ✓.

**Source.** [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, INRAE, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf)
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle étape du cycle en V vérifie le cahier des charges ?
2. Qu'est-ce que le chemin critique ?
3. Combien de temps par carton pour 2 880 cartons en 480 min ?
4. Quels sont les trois facteurs du TRS ?
5. Que vaut le délai de récupération pour 34 600 € investis et 12 400 € gagnés par an ?

**Solution**

1. La recette, faite sur le système réel. À revoir : [Le cycle en V conduit le projet du besoin au prototype validé](#le-cycle-en-v-conduit-le-projet-du-besoin-au-prototype-valide).
2. La suite de tâches sans marge : elle fixe la durée du projet. À revoir : [Le planning se lit en chemin critique](#le-planning-se-lit-en-chemin-critique).
3. $480 \times 60/2\,880 = 10\,\text{s}$. À revoir : [Le takt time cale la production sur la demande](#le-takt-time-cale-la-production-sur-la-demande).
4. La disponibilité, la performance et la qualité. À revoir : [Le TRS mesure le rendement réel d'une ligne](#le-trs-mesure-le-rendement-reel-d-une-ligne).
5. $34\,600/12\,400 = 2{,}8$ ans environ. À revoir : [Le ROI juge la rentabilité du projet](#le-roi-juge-la-rentabilite-du-projet).

## L'essentiel

- Le projet industriel suit le **cycle en V** : besoin → CdCF → conception → prototype → recette (PV de conformité).
- Le **chemin critique PERT** fixe la durée du projet :
  - $\boldsymbol{D_{projet} = \displaystyle\sum_{i \in \text{critique}} d_i}$
  - $\boldsymbol{M_i = ES_{successeur} - EF_i}$
- En flux tirés, le **takt time** cale la production sur la demande :
  - $\boldsymbol{T_t = \dfrac{T_{ouvrable}}{D}}$
- Le **TRS** mesure les pertes de la ligne :
  - $\boldsymbol{TRS = A \times P \times Q}$
- La **rentabilité** se juge par le ROI et le délai de récupération :
  - $\boldsymbol{ROI = \dfrac{n_{an}\, G_{an} - I}{I} \times 100}$ ; $\boldsymbol{DR = \dfrac{I}{G_{an}}}$
- Image mentale : le V du projet dont la branche montante (recette) seule prouve que le système tient son CdCF.
- En GMP : tout projet se chiffre (PERT, TRS, ROI) avant d'être lancé.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Planifier un projet | Gantt + PERT, chemin critique | Les formules, ex. 5, 7 |
| Calculer la durée du projet | $D_{projet} = \sum d_i$ (critique) | Exemple travaillé |
| Cadencer une ligne | takt time $T_t = T_{ouvrable}/D$ | Ex. 1, 7 |
| Mesurer les pertes d'une ligne | $TRS = A \times P \times Q$ | Ex. 3, 4 |
| Juger la rentabilité | $ROI$, $DR = I/G_{an}$ | Ex. 2, 7 |
| Chiffrer un coût de production | somme des postes de coût | Ex. 6 |
| Valider le système livré | recette + PV de conformité | Ce que la notion représente |

# Ressources et liens

## Sources du cours

- [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, INRAE, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf) : les graphes, les dates au plus tôt et le chemin critique.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie et mathématiques de terminale STI2D*, BO spécial n° 8 du 25 juillet 2019](https://www.education.gouv.fr/bo/19/Special8/MENE1921261A.htm) : la démarche de projet en STI2D.
- [*La politique d'investissement*, leçon 5, Aunege, université numérique](https://moodle.luniversitenumerique.fr/pluginfile.php/4241/mod_resource/content/0/Lecon_5_AUNEGE_La_politique_dinvestissement.pdf) : le délai de récupération et la rentabilité.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : les unités du SI.

## Vidéos et liens

- [Conduite de projet technologique (1re)](../technologie-premiere/09-projet-technologique.md) · [Gestion de projet industriel (2de)](../technologie-seconde/09-gestion-projet-industriel.md) · [Ingénierie et conception : CdCF (1re)](../technologie-premiere/01-besoin-exigences-ingenierie-systeme.md)
- [Cours — PERT, chemin critique, Gantt (recherche YouTube)](https://www.youtube.com/results?search_query=methode+PERT+chemin+critique+cours+gestion+de+projet)
- [Cours — TRS, OEE, takt time, lean (recherche YouTube)](https://www.youtube.com/results?search_query=TRS+OEE+takt+time+lean+production+cours)
