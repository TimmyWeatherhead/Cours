---
id: Timmy-TEC-2DE-GPRO-001
titre: Gestion de projet industriel — CdCF, planning de Gantt, coûts, rentabilité
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, technologie, gestion de projet, CdCF, Gantt, chemin critique, marge, coût, retour sur investissement]
ordre: 9
resume: Un projet industriel se pilote avec un CdCF (fonctions, niveaux d'exigence F0 à F3, flexibilité), un planning de Gantt (tâches, antériorités), le chemin critique (le plus long chemin) et les marges, puis des coûts (investissement, main d'œuvre = heures × taux horaire) et la rentabilité (temps de retour = investissement / gain annuel). Fil rouge : le projet de la cellule de palettisation (14 semaines, 37 400 €).
---

> **Fil rouge 1 (linéarité) et 2 (grandeurs SI)** · **Vient de** : [la représentation fonctionnelle en 3e](../../college/technologie-3eme/04-representation-fonctionnelle.md) · [le projet technique en 3e](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md) · [objet, innovation, écoconception](01-objet-technique-innovation-ecoconception.md) · [CAO et maquettage](05-cao-maquettage-numerique.md) · **Sert à** : [développement durable, ACV et sécurité](10-developpement-durable-acv-securite.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · compétences « modéliser » et « calculer » : proportionnalité, fonction linéaire

> **Au-delà du programme** · la technologie est une option en seconde. Ce chapitre complète « création et innovation technologiques » et « sciences de l'ingénieur ». Le chemin critique et le temps de retour sont repris en STI2D, en BUT et en management de projet.

**À la fin de ce cours, vous saurez :**

- lire un cahier des charges et un planning ;
- trouver la durée d'un projet et une marge (exercices 1, 2 et 6) ;
- calculer le coût du travail et le coût total (exercices 3 et 5) ;
- calculer un temps de retour (exercice 4) ;
- réunir planning, coûts et gain (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le CdCF précise les exigences

Le **cahier des charges fonctionnel (CdCF)** liste les **fonctions de service** avec leur **niveau d'exigence** et leur **flexibilité** : F0 = impératif, F1/F2/F3 = de plus en plus négociables. Exemple pour la cellule : cadence $\geq 6$ cartons/min (F0), coût de la machine $\leq 15\,000\,\text{€}$ (F1, +10 % négociable), encombrement $\leq 2{,}0 \times 1{,}5\,\text{m}$ (F0).

::: facile
Une fonction a un niveau d'exigence (F0 à F3).
F0 = on ne négocie pas.
La flexibilité dit de combien on peut dépasser.
Le CdCF se valide par une recette (essais).
:::

## Le planning et le chemin critique

Le **planning de Gantt** place les tâches dans le temps en respectant les **antériorités**. La **durée du projet** est le **plus long chemin** du réseau de tâches — le **chemin critique** (en rouge). Toute tâche hors chemin critique a une **marge** : elle peut glisser d'autant sans retarder le projet.

![Cinq barres sur 14 semaines : étude 3, conception 5, assemblage 4 et essais 2 se suivent en rouge ; la programmation, 2 semaines, est à côté en bleu avec une marge de 7 semaines](img/09-gantt-projet.svg)

::: facile
Certaines tâches attendent la fin d'une autre.
D'autres peuvent avancer en même temps.
Le chemin le plus long fixe la fin du projet.
Un retard sur ce chemin retarde tout.
Les autres tâches ont une marge.
:::

# Les formules

| Grandeur | Symbole | Formule | Unité |
|---|---|---|---|
| Début d'une tâche | — | $\text{début} = \max(\text{fins des antécédents})$ | semaine |
| Durée du projet | $D$ | $D = \text{longueur du plus long chemin}$ | semaine |
| Marge d'une tâche | — | $\text{marge} = D - \text{longueur du chemin passant par la tâche}$ | semaine |
| Main d'œuvre | $C_{MO}$ | $C_{MO} = n_h \times \text{taux}$ | € |
| Coût total | $C$ | $C = I + C_{MO}$ | € |
| Temps de retour | $t_r$ | $t_r = \dfrac{I}{G}$ | an (G = gain annuel) |

## Le regard du Système international

- L'**euro (€)** n'est pas une unité SI : c'est l'unité usuelle des coûts. Le **temps** se compte en secondes SI, mais un projet se planifie en **semaines** ($1\,\text{sem} = 7\,\text{j} = 604\,800\,\text{s}$) et l'année en $365{,}25\,\text{j}$. Convertir avant.
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $C_{MO} = n_h \times \text{taux}$ | h × €/h | € ✓ |
| $t_r = I/G$ | € / (€/an) | an ✓ |
| $G = g_{mois} \times 12$ | €/mois × 12 | €/an ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e : projet, CdCF, recette (ch. 10)"] --> B["2de : Gantt, chemin critique,<br/>coûts, rentabilité"]
    B --> C["ACV et sécurité (ch. 10) :<br/>le projet dans son cycle de vie"]
```

Le projet de la cellule de palettisation (CdCF de la 3e : 6 cartons/min, 12 kg, 15 000 €) se planifie ici : 5 tâches, 14 semaines, et une rentabilité calculée.

# Exemple travaillé

**Quel planning et quelle rentabilité pour le projet cellule ?** Le projet a cinq tâches :

- T1, étude du cahier des charges : 3 semaines ;
- T2, conception et maquettage : 5 semaines, après T1 ;
- T3, programmation de l'automate M221 : 2 semaines, après T1 ;
- T4, assemblage : 4 semaines, après T2 ;
- T5, essais de recette : 2 semaines, après T3 et T4.

L'investissement machine vaut $I = 15\,000\,\text{€}$ (limite du cahier des charges).

Une personne travaille sur chaque tâche, 5 jours de 8 h par semaine, au coût chargé de $35\,\text{€/h}$. La cellule évite un poste d'opérateur à 2 200 € par mois. Calculer les dates, la durée du projet, le chemin critique et la marge de T3. Calculer ensuite les coûts, le gain annuel et le temps de retour.

**Étape 1, débuts et fins.** T1 : [0 ; 3] ; T2 : [3 ; 8] ; T3 : [3 ; 5] ; T4 : [8 ; 12] ; T5 : [max(5, 12) ; 14] = [12 ; 14]. Durée du projet : $D = 14$ semaines.

**Étape 2, chemin critique et marge.** Deux chemins : T1→T2→T4→T5 = 3+5+4+2 = 14 sem ; T1→T3→T5 = 3+2+2 = 7 sem. Le chemin critique est le **max** : T1→T2→T4→T5 (14 sem). Marge de T3 : $14 - 7 = 7$ semaines. (Chemin 2 : propagation des dates, étape 1 : même résultat ✓.)

**Étape 3, les coûts.** On paie le travail de **toutes** les tâches : $3 + 5 + 2 + 4 + 2 = 16$ semaines. Main d'œuvre : $n_h = 16 \times 5 \times 8 = 640\,\text{h}$ ; $C_{MO} = 640 \times 35 = 22\,400\,\text{€}$. Coût total : $C = 15\,000 + 22\,400 = 37\,400\,\text{€}$.

**Étape 4, la rentabilité.** On néglige l'énergie et l'entretien de la cellule. Gain annuel : $G = 2200 \times 12 = 26\,400\,\text{€/an}$. Temps de retour de la machine : $t_r = I/G = 15\,000/26\,400 = 0{,}5682\,\text{an}$. Contrôle par l'autre chemin (en mois) : $t_r = 15\,000/2200 = 6{,}82$ mois $= 6{,}82/12 = 0{,}568\,\text{an}$ ✓ (soit environ **6,8 mois**).

**Étape 5, interpréter.** Le projet complet (machine + développement) est remboursé en $37\,400/26\,400 = 1{,}42\,\text{an}$, soit **17 mois**. Le cahier des charges est respecté : la machine coûte 15 000 € et la cadence de 6 cartons/min laisse 10 s par carton (chapitre 4).

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
taches = [("T1", 3, []), ("T2", 5, ["T1"]), ("T3", 2, ["T1"]),
          ("T4", 4, ["T2"]), ("T5", 2, ["T3", "T4"])]
fin = {}
for nom, d, antes in taches:
    fin[nom] = max([fin[a] for a in antes], default=0) + d
duree = max(fin.values())
chemins = {"T1-T2-T4-T5": 3 + 5 + 4 + 2, "T1-T3-T5": 3 + 2 + 2}
print("fins :", ", ".join(k + " = " + str(fin[k]) for k in fin))
print("durée du projet =", duree, "sem")
print("chemin critique =", max(chemins.values()), "sem", "; marge T3 =",
      duree - chemins["T1-T3-T5"], "sem")
h_MO = sum(d for _, d, _ in taches) * 5 * 8
cout_MO = h_MO * 35
print("MO :", h_MO, "h x 35 €/h =", fr(cout_MO, 0), "€ ; total = 15000 +",
      fr(cout_MO, 0), "=", fr(15000 + cout_MO, 0), "€")
gain = 2200 * 12
print("gain = 2200 x 12 =", fr(gain, 0),
      "€/an ; retour machine = 15000/26400 =", fr(15000 / gain, 4), "an =",
      fr(15000 / 2200, 2), "mois ; projet =", fr(37400 / gain, 2), "an =",
      fr(37400 / gain * 12, 1), "mois")
```

![Une droite montante donne le gain cumulé mois après mois ; elle atteint 15 000 € à 6,8 mois et 37 400 € à 17 mois](img/09-graphe-rentabilite.svg)

**Sur le graphe.**

- **Droite.** Le gain cumulé augmente de 2 200 € par mois, soit 26 400 € par an.
- **Seuils.** La droite coupe 15 000 € au bout de 6,8 mois et 37 400 € au bout de 17 mois.
- **Interprétation.** Après le temps de retour, chaque année rapporte 26 400 € : la cellule est rentable.

# Pièges classiques

> **Piège classique** : somme de toutes les tâches. 3+5+2+4+2 = 16 sem ≠ 14 : T3 avance en **parallèle** de T2. La durée du projet est celle du **plus long chemin**. La somme, 16 semaines, sert au calcul du coût. **Détection** : dessiner le réseau.

> **Piège n°2** : marge confondue avec durée. La marge de T3 vaut 7 sem (14 − 7), pas 2 sem (sa durée). **Détection** : marge = D − longueur du chemin de la tâche.

> **Piège n°3** : taux horaire non chargé. Le coût de la main d'œuvre (MO) utilise le taux **chargé** (35 €/h ici, salaire + charges), pas le salaire net. **Détection** : « taux horaire chargé » dans l'énoncé.

> **Piège n°4** : temps de retour en mois pris pour des années. $t_r = 6{,}82$ : 6,82 **mois**, soit 0,568 an. **Détection** : €/(€/mois) = mois ; €/(€/an) = an.

> **Piège n°5** : investissement et coût de fonctionnement mélangés. Les 15 000 € sont l'achat de la machine (investissement) ; les 22 400 € paient le travail du projet. Le temps de retour « machine seule » (6,8 mois) diffère du retour « projet complet » (17 mois). **Détection** : deux postes, deux calculs.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Durée du chemin critique

**Difficulté : 1/5**

Chemin T1→T2→T4→T5 avec les durées 3, 5, 4, 2 sem. Calculer la durée.

**Solution.** $3 + 5 + 4 + 2 = 14$ semaines.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("chemin T1-T2-T4-T5 : 3+5+4+2 =", 3 + 5 + 4 + 2, "sem")
```

::: demonstration
**Données.** Durées $d_1, d_2, d_4, d_5$ le long du chemin critique.

**On cherche.** $D$.

**Raisonnement.** Démonstration directe : le long d'un chemin, les tâches se succèdent : on somme.

**Conclusion.** $D = d_1 + d_2 + d_4 + d_5 = 14$ sem. Analyse d'unités : sem ✓.
:::

## Exercice 2 — Marge de T3

**Difficulté : 2/5**

Durée du projet 14 sem ; chemin passant par T3 : T1→T3→T5 = 3+2+2. Calculer la marge de T3.

**Solution.** Marge $= 14 - 7 = 7$ semaines : T3 peut glisser de 7 semaines sans retarder le projet.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("marge de T3 = 14 - (3+2+2) =", 14 - (3 + 2 + 2), "sem")
```

::: demonstration
**Données.** $D = 14$, longueur du chemin de T3 $= 7$.

**On cherche.** La marge.

**Raisonnement.** Démonstration directe : marge $= D - \text{chemin}(T3)$.

**Conclusion.** marge $= 7$ sem. Analyse d'unités : sem − sem = sem ✓.
:::

## Exercice 3 — Coût de la main d'œuvre

**Difficulté : 3/5**

Une personne travaille 10 semaines, 5 jours par semaine et 8 h par jour, au taux chargé de 30 €/h. Calculer $C_{MO}$.

**Solution.** $n_h = 10 \times 5 \times 8 = 400\,\text{h}$ ; $C_{MO} = 400 \times 30 = 12\,000\,\text{€}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("MO : 10 sem x 5 j x 8 h x 30 €/h =", 10 * 5 * 8 * 30, "€")
```

::: demonstration
**Données.** $n_{sem}$, $n_j$, $n_h/j$, taux.

**On cherche.** $C_{MO}$.

**Raisonnement.** Démonstration directe : $n_h = n_{sem} \times n_j \times n_{h/j}$ ; $C_{MO} = n_h \times \text{taux}$.

**Conclusion.** $C_{MO} = n_{sem} \, n_j \, n_{h/j} \, \text{taux}$ (€). Analyse d'unités : h × €/h = € ✓.
:::

## Exercice 4 — Temps de retour en mois puis en années

**Difficulté : 4/5**

Investissement $I = 15\,000\,\text{€}$, gain 2 200 € par mois. Calculer $t_r$ en mois, puis en années (1 an = 12 mois).

**Solution.** $t_r = 15\,000/2200 = 6{,}82$ mois $= 6{,}82/12 = 0{,}568\,\text{an}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("retour = 15000 € / 2200 €/mois =", fr(15000 / 2200, 2), "mois =",
      fr(15000 / 2200 / 12, 4), "an (controle)")
```

::: demonstration
**Données.** $I$ (€), $g$ (€/mois).

**On cherche.** $t_r$ en mois et en an.

**Raisonnement.** Démonstration directe : $t_r = I/g$ (mois) ; diviser par 12 pour des années.

**Conclusion.** $t_r = I/g$ (mois) $= I/(12 g)$ (an). Analyse d'unités : €/(€/mois) = mois ✓.
:::

## Exercice 5 — Coût total d'un projet

**Difficulté : 3/5**

Investissement 15 000 € + MO de l'exercice 3 (12 000 €). Calculer le coût total.

**Solution.** $C = 15\,000 + 12\,000 = 27\,000\,\text{€}$.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("coût total = 15000 + 12000 =", 15000 + 12000, "€")
```

::: demonstration
**Données.** $I$, $C_{MO}$.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe : $C = I + C_{MO}$.

**Conclusion.** $C = I + C_{MO}$ (€). Analyse d'unités : € + € = € ✓.
:::

## Exercice 6 — Le plus long chemin

**Difficulté : 4/5**

Deux chemins possibles : A = 14 sem, B = 7 sem. Lequel est critique, et quelle est la durée du projet ?

**Solution.** Le chemin critique est le **max** : A (14 sem). Durée du projet = 14 sem.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
print("chemin A = 14, chemin B = 7 → critique = max =", max(14, 7), "sem")
```

::: demonstration
**Données.** Longueurs des chemins $L_1$, $L_2$.

**On cherche.** Le critique et $D$.

**Raisonnement.** Démonstration directe : les chemins s'exécutent en parallèle ; le projet finit au dernier : $D = \max(L_i)$.

**Conclusion.** $D = \max_i L_i$ ; critique = chemin réalisant ce max. Analyse d'unités : sem ✓.
:::

## Exercice 7 — Le projet quelconque

**Difficulté : 5/5**

Généraliser : $n$ tâches avec antériorités, durées $d_i$ ; investissement $I$ ; MO au taux $\tau$ sur $n_h$ heures ; gain annuel $G$. Donner la durée du projet, le coût total, le temps de retour, et la condition de rentabilité sur $N$ ans. Application : l'exemple travaillé.

**Solution.** $D$ est la longueur du plus long chemin ; $C = I + n_h \tau$ ; $t_r = I/G$ ; rentable sur $N$ ans si $N \times G > C$. Le nombre d'heures $n_h$ se compte sur toutes les tâches, même parallèles.

Application : $D = 14$ sem, $C = 37\,400\,\text{€}$, $t_r = 0{,}568\,\text{an}$ (6,8 mois) pour la machine seule ; sur 10 ans : $10 \times 26\,400 = 264\,000 > 37\,400$ ✓. **Ouverture** : le coût carbone du projet se calcule au chapitre 10.

```python run
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
I, taux, travail, sem_j, j_h, gain_m = 15000, 35, 16, 5, 8, 2200
cout_MO = travail * sem_j * j_h * taux
cout = I + cout_MO
t_ret = I / (gain_m * 12)
print("coût MO =", fr(cout_MO, 0), "€ ; coût total =", fr(cout, 0),
      "€ ; retour = I/gain =", fr(t_ret, 4), "an =", fr(I / gain_m, 2), "mois")
```

::: demonstration
**Données.** Réseau de tâches, $I$, $n_h$, $\tau$, $G$.

**On cherche.** $D$, $C$, $t_r$, la condition.

**Raisonnement.** Démonstration directe : début(t) = max fins(antécédents) ; $D$ = max des fins ; $C = I + n_h \tau$ ; $t_r = I/G$ ; rentabilité à $N$ ans : $N G > C$.

**Conclusion.** $D = \max$ fins ; $C = I + n_h \tau$ ; $t_r = I/G$ ; rentable sur $N$ ans si $N G > C$. Analyse d'unités : sem ✓, € ✓, an ✓.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que veut dire F0 dans un cahier des charges ?
2. Qu'est-ce que le chemin critique ?
3. Quand une tâche peut-elle commencer ?
4. Quel est le temps de retour de 15 000 € avec un gain de 2 200 € par mois ?
5. Pourquoi compter 16 semaines de travail pour un projet de 14 semaines ?

**Solution**

1. L'exigence est impérative : elle ne se négocie pas. À revoir : [Le CdCF précise les exigences](#le-cdcf-precise-les-exigences).
2. Le plus long chemin de tâches. Il fixe la durée du projet. À revoir : [Le planning et le chemin critique](#le-planning-et-le-chemin-critique).
3. Quand toutes les tâches dont elle dépend sont finies. À revoir : [Les formules](#les-formules).
4. $15\,000/2\,200 \approx 6{,}8$ mois. À revoir : [Exercice 4 — Temps de retour en mois puis en années](#exercice-4-temps-de-retour-en-mois-puis-en-annees).
5. Parce que deux tâches avancent en même temps, avec deux personnes. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- CdCF : fonctions + niveaux F0 (impératif) à F3 + flexibilité ; recette = essais de validation.
- Gantt : débuts = max des fins des antécédents ; durée du projet = **max des chemins** (chemin critique) ; marge = D − chemin de la tâche.
- Coûts : $C_{MO} = n_h \times \text{taux}$ (taux chargé) ; $C = I + C_{MO}$ (€, hors SI).
- Rentabilité : $t_r = I/G$ (an) ; Fil rouge : 14 sem, marge T3 = 7 sem, $C_{MO} = 22\,400\,\text{€}$, $C = 37\,400\,\text{€}$, $G = 26\,400\,\text{€/an}$, $t_r = 0{,}568\,\text{an} = 6{,}8$ mois.

# Récapitulatif / antisèche

| Ce que je veux faire | Formule | Unité | Section |
|---|---|---|---|
| Durée du projet | $D$ = plus long chemin | semaine | Ex. 1, 6 |
| Marge d'une tâche | $D - \text{chemin(tâche)}$ | semaine | Ex. 2 |
| Coût MO | $n_h \times \text{taux}$ | € | Ex. 3 |
| Coût total | $I + C_{MO}$ | € | Ex. 5 |
| Temps de retour | $I/G$ (an) ou $I/g$ (mois) | an, mois | Ex. 4, 7 |

# Ressources et liens

## Sources du cours

- [Simon de Givry et Thomas Schiex, *Introduction à la théorie des graphes*, INRAE, 2012](https://miat.inrae.fr/schiex/Export/Sup2012.pdf) : plus long chemin et ordonnancement.
- [Ministère de l'Éducation nationale, *Programme de création et innovation technologiques et de sciences de l'ingénieur de seconde*, annexe, 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901570A.htm) : travail en équipe, coût et contraintes dans un projet.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : seconde, heure et jour.

## Vidéos et liens

- [Le projet technique en 3e : CdCF, recette, planning](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md)
- [Cours — diagramme de Gantt, chemin critique (recherche YouTube)](https://www.youtube.com/results?search_query=diagramme+de+Gantt+chemin+critique+cours+gestion+de+projet)
