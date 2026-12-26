---
id: Timmy-INF-TLE-PLOG-001
titre: Projets logiciels : tests, intégration continue, qualité et déploiement
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, projet logiciel, tests unitaires, couverture, intégration continue, CI, qualité, dette technique, déploiement]
ordre: 9
resume: Un projet logiciel fiable (ici le pilotage de la cellule de palettisation) se construit avec des tests unitaires (assert), une couverture mesurée, un pipeline d'intégration continue (build → tests → déploiement) qui bloque en cas d'échec, et une mesure de la qualité (dette technique, taille du dépôt, durée et énergie de la CI en unités SI).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [récursivité, modularité, paquets](01-recursivite-modularite.md) · [calcul distribué et big data](08-calcul-distribue-big-data.md) · [sécurisation TLS/HTTPS](05-securisation-communications.md) · **Sert à** : projet de terminale NSI (spécialité)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubrique « Langages et programmation » : mise au point des programmes, gestion des bugs, assertions, modules et documentation

> **Au-delà du programme** · la couverture de tests, l'intégration continue et la dette technique sont des pratiques professionnelles. Elles vont plus loin que ce programme et servent dans les projets.

**À la fin de ce cours, vous saurez :**

- écrire des tests avec `assert` (exercices 1 et 2) ;
- mesurer une couverture de tests (exercice 3) ;
- calculer la durée et l'énergie d'un pipeline (exercice 4) ;
- estimer un temps de déploiement (exercice 5) ;
- suivre la dette technique et livrer un projet (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un projet, ce n'est pas que du code

Le pilotage de la cellule de palettisation (convoyeur 48 W, robot à ventouses, automate M221) est un **projet logiciel**.

Un dépôt versionné (git), des modules testés, un pipeline d'**intégration continue** (CI) qui rejoue les tests à chaque modification, et un déploiement automatique sur le poste de supervision. La **qualité** se mesure : couverture de tests, dette technique (TODO), taille du dépôt.

::: facile
Un projet contient du code et des tests.
Un dépôt garde toutes les versions.
On peut revenir à une ancienne version.
Plusieurs personnes travaillent ensemble.
:::

## La pyramide des tests

Les **tests unitaires** vérifient une fonction isolée (ex. `assert factorielle(5) == 120`) : rapides et nombreux, ils forment la base de la pyramide. Les **tests d'intégration** vérifient que les modules travaillent bien ensemble (module + base de données).

Les tests de **bout en bout** (E2E) simulent l'utilisateur complet, jusqu'au déploiement sur le poste de supervision : plus rares et plus lents, au sommet de la pyramide.

![Pyramide des tests du projet palettisation : tests unitaires (rapides, nombreux, assert) à la base, tests d'intégration au milieu, tests de bout en bout (déploiement sur le poste de supervision) au sommet ; couverture mesurée 3/3 = 100 %](img/09-tests.svg)

::: facile
En bas : beaucoup de petits tests rapides.
Au milieu : des tests de plusieurs parties ensemble.
En haut : quelques tests du programme entier.
:::

## L'intégration continue (CI)

À chaque commit, le serveur CI exécute le **pipeline** : build (45 s), tests (120 s), déploiement (30 s). Si une étape échoue, le pipeline passe au **rouge** et le déploiement est bloqué : on ne déploie jamais un code non testé.

Une machine qui bouge demande une prudence de plus : une personne valide la mise en service sur place, car des tests réussis ne garantissent pas la sécurité.

![Pipeline CI du projet palettisation : build OK 45 s → tests OK 120 s → déploiement OK 30 s sur le poste de supervision, pipeline VERT ; durée 195 s = 3,25 min ; énergie du serveur CI E = 200 W × 195 s = 39000 J ; dépôt de 49664 o = 49,7 ko déployé en 0,0040 s à 100 Mbit/s](img/09-pipeline-ci.svg)

::: facile
On écrit des tests pour chaque fonction.

Le serveur rejoue les tests tout seul.

Si un test échoue, le déploiement est bloqué.

La qualité se mesure en pourcentage.
:::

```mermaid
flowchart TB
    A["commit sur le dépôt"] --> B["build (45 s)"]
    B --> C["tests (120 s)"]
    C --> D{"tout est OK ?"}
    D -- "oui" --> E["pipeline VERT<br/>déploiement (30 s) sur le poste de supervision"]
    D -- "non" --> F["pipeline ROUGE<br/>déploiement bloqué"]
```

> **À retenir** : un projet se juge à ses tests (pyramide : unitaires, intégration, E2E), à sa couverture mesurée, et à son pipeline CI (VERT/ROUGE) qui déploie automatiquement. La qualité du logiciel de la cellule se mesure en %, en octets, en secondes et en joules.

# Les formules

## La couverture de tests

La **couverture** rapporte les lignes exécutées par les tests aux lignes totales du code :

$$C = \frac{\text{lignes exécutées}}{\text{lignes totales}} \times 100\,\%$$

**Ce que cela représente.**

- **Données.** Pour simplifier, on place 3 repères dans la fonction `ajouter_colis` : test de présence, ajout, retour « déjà là ». Les tests passent par les 3.
- **Résultat.** $C = 3/3 = 100\,\%$.
- **Interprétation.** 100 % de couverture ne prouve pas l'absence de bogue, mais garantit que chaque ligne a été exécutée au moins une fois.

## La durée et l'énergie d'un pipeline CI

La durée totale d'un pipeline est la somme de ses étapes ; l'énergie du serveur CI de puissance $P$ vaut :

$$T = \sum_i t_i \;(\text{s}) \qquad E = P \times T \;(\text{J})$$

**Ce que cela représente.**

- **Données.** build 45 s + tests 120 s + déploiement 30 s ; serveur CI de 200 W.
- **Résultat.** $T = 195\,\text{s} = 3{,}25\,\text{min}$ ; $E = 200 \times 195 = 39\,000\,\text{J}$.
- **Interprétation.** Chaque commit coûte 39 kJ au serveur CI : une CI trop lente décourage les petits commits fréquents.

::: demonstration La couverture se mesure
**Données.** Un traceur enregistre les lignes exécutées pendant les tests.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Les tests exécutent les 3 lignes de la fonction (test, ajout, deja).
**Étape 2.** $C = 3/3 \times 100 = 100\,\%$.

**Conclusion.** Couverture complète sur ce module. Analyse d'unités : pourcentage (sans unité SI).

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## La taille d'un dépôt et le temps de déploiement

Un dépôt pèse la somme de ses fichiers ; le déploiement à un débit $D$ (bit/s) dure :

$$T_{\text{dépôt}} = \sum_i T_i \;(\text{o}) \qquad t = \frac{8\,T_{\text{dépôt}}}{D}\;(\text{s})$$

**Ce que cela représente.**

- **Données.** Dépôt du projet : src 31 864 o + tests 12 000 o + docs 5 000 o + .ci 800 o ; réseau de l'atelier 100 Mbit/s = $10^8$ bit/s.
- **Résultat.** $T_{\text{dépôt}} = 49\,664\,\text{o} = 49{,}7\,\text{ko}$ ; $t = 8 \times 49\,664 / 10^8 = 0{,}0040\,\text{s}$.
- **Interprétation.** Le transfert d'un petit dépôt prend 4 millisecondes. Sur les 30 s du déploiement, presque tout le temps sert donc à autre chose : installer, redémarrer, vérifier.

## La dette technique

La **dette technique** se compte en lignes restant à faire (TODO, FIXME) :

$$N_{\text{TODO}} = \text{nombre de TODO dans le code}$$

**Ce que cela représente.**

- **Données.** Le module palettisation contient 2 TODO (« valider la masse », « tests manquants »).
- **Résultat.** $N_{\text{TODO}} = 2$ à traiter avant la release.
- **Interprétation.** Chaque TODO est un emprunt : il faudra le rembourser (écrire le code ou le test) avant la prochaine version.

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $C$ | couverture de tests (%) | 100 % |
| $T$ | durée du pipeline (s) | 195 s = 3,25 min |
| $E$ | énergie du serveur CI (J) | 39 000 J |
| $T_{\text{dépôt}}$ | taille du dépôt (o) | 49 664 o = 49,7 ko |
| $N_{\text{TODO}}$ | dette technique | 2 |
| $t$ | temps de déploiement (s) | 0,0040 s |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des tailles en octets (1 o = 8 bit), des durées en secondes (1 min = 60 s), des débits en bit/s et des énergies en joules.

**La facture énergétique d'une CI sur la cellule de palettisation.** Le pipeline du projet (build 45 s + tests 120 s + déploiement 30 s) tourne sur un serveur CI de 200 W. On convertit **avant** le calcul : la durée totale $T = 195\,\text{s}$ (déjà en SI) vaut $195/60 = 3{,}25\,\text{min}$ ; l'énergie vaut :

$$E = P \times T = 200\,\text{W} \times 195\,\text{s} = 39\,000\,\text{J} = 39\,\text{kJ}$$

Le dépôt de 49 664 o se déploie sur le poste de supervision (convoyeur 48 W, robot à ventouses) via le réseau de l'atelier à 100 Mbit/s. Conversion avant calcul : $100\,\text{Mbit}/\text{s} = 10^8\,\text{bit}/\text{s}$ ; $49\,664\,\text{o} = 397\,312\,\text{bit}$ :

$$t = \frac{397\,312\,\text{bit}}{10^8\,\text{bit}/\text{s}} = 0{,}0040\,\text{s}$$

Vérifications : $39\,000\,\text{J} \div 195\,\text{s} = 200\,\text{W}$ ✓ ; $0{,}0040\,\text{s} \times 10^8\,\text{bit}/\text{s} \div 8 = 49\,664\,\text{o}$ ✓ ; $49\,664 / 1\,000 = 49{,}7\,\text{ko}$ ✓ (1 ko = 1000 o).

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $C = \frac{\text{lignes exécutées}}{\text{lignes totales}} \times 100$ | sans unité → % | ratio × 100 ✓ |
| $T = \sum t_i$ | secondes | s + s + s = s ✓ |
| $E = P \times T$ | W × s | J ✓ |
| $T_{\text{dépôt}} = \sum T_i$ | octets | o + o + o = o ✓ |
| $t = 8\,T_{\text{dépôt}}/D$ | o et bit/s | bit ÷ bit/s = s ✓ |
| $T = 195\,\text{s} = 3{,}25\,\text{min}$ | s → min | 1 min = 60 s ✓ |

**Règle.** On n'additionne et on n'égale que des grandeurs de **même unité**. On convertit **avant** le calcul : 1 ko = 1 000 o, 1 min = 60 s et 1 Mbit/s = $10^6$ bit/s.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["ch. 1 : modularité,<br/>paquets"] --> B["ch. 9 : projet testé,<br/>CI, déploiement"]
    A["ch. 8 : calcul distribué"] --> B
    B --> C["projet de terminale NSI<br/>(spécialité)"]
    B --> D["métiers du logiciel<br/>(développeur, DevOps)"]
```

Tous les chapitres précédents convergeaient vers un logiciel : [paquets réutilisables](01-recursivite-modularite.md), [algorithmes efficaces](03-diviser-regner-plus-courts-chemins.md), [données stockées](04-bases-de-donnees-avancees.md), [communications sécurisées](05-securisation-communications.md), [IHM accessible](06-ihm-web-avancee.md), [objets connectés](07-objets-connectes-protocoles.md), [calcul distribué](08-calcul-distribue-big-data.md). Ce chapitre donne la méthode pour les assembler en un projet fiable : tests, CI, déploiement — la base du projet de terminale NSI.

# Exemple travaillé

**Mettre en place la qualité du projet « palettisation » : tests unitaires, couverture, pipeline CI avec durée et énergie en SI.**

**Étape 1, tests unitaires avec assert.**

```python run
def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)

assert factorielle(0) == 1
assert factorielle(1) == 1
assert factorielle(5) == 120
print("3 tests unitaires : OK (0! = 1, 1! = 1, 5! = 120)")
```

**Étape 2, mesurer la couverture d'une fonction métier.**

```python run
trace = []
def ajouter_trace(palette, colis):
    trace.append("test")
    if colis not in palette["colis"]:
        trace.append("ajout")
        palette["colis"].append(colis)
        return True
    trace.append("deja")
    return False

p = {"colis": []}
print(ajouter_trace(p, "c101"), "→ c101 ajouté")
print(ajouter_trace(p, "c101"), "→ c101 déjà la")
lignes_couvertes = len(set(trace))
print("couverture :", lignes_couvertes, "/ 3 =",
      round(100 * lignes_couvertes / 3), "%")
```

**Étape 3, dérouler le pipeline CI et calculer en SI.**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

etapes = {"build": "OK", "tests": "OK", "déploiement": "OK"}
duree_s = {"build": 45, "tests": 120, "déploiement": 30}
for e in etapes:
    print(e, "->", etapes[e])
print("pipeline :",
      "VERT" if all(v == "OK" for v in etapes.values()) else "ROUGE")
total = sum(duree_s.values())
print("durée CI :", total, "s =", fr(total / 60, 2), "min")
print("énergie serveur CI 200 W : E =", fr(200.0 * total, 0), "J")

tailles = {"src": 31864, "tests": 12000, "docs": 5000, ".ci": 800}
total_o = sum(tailles.values())
print("dépôt :", total_o, "o =", fr(total_o / 1000, 1), "ko")
debit = 100 * 1000 * 1000
t = total_o * 8 / debit
print("déploiement sur le poste de supervision à 100 Mbit/s : t =", fr(t, 4),
      "s")
print("vérification :", round(t * debit / 8), "o =", total_o, "?",
      round(t * debit / 8) == total_o)
```

![Exemple travaillé : 3 tests unitaires OK (factorielle), couverture 3/3 = 100 % (ajouter_colis), pipeline CI VERT en 195 s = 3,25 min, serveur CI 200 W donc E = 39000 J ; un test en échec bloque le déploiement (pipeline ROUGE)](img/09-exemple.svg)

**Sur le schéma.**

- **Données lues.** 3 assert OK ; couverture 100 % ; pipeline VERT ; 195 s = 3,25 min ; E = 39 000 J ; dépôt 49,7 ko ; déploiement 0,0040 s.
- **Vérification du calcul.** $45 + 120 + 30 = 195\,\text{s}$ ✓ ; $195/60 = 3{,}25\,\text{min}$ ✓ ; $200 \times 195 = 39\,000\,\text{J}$ ✓ ; $8 \times 49\,664 / 10^8 = 0{,}0040\,\text{s}$ ✓.
- **Interprétation.** Chaque commit est testé en 3,25 min pour 39 kJ : le projet reste déployable à tout moment sur le poste de supervision.

**Étape 4, interpréter pour l'atelier.** Sans CI, une régression (un `assert` qui échoue) atteindrait la cellule et pourrait l'arrêter ; avec le pipeline, le déploiement est bloqué tant que les tests ne passent pas.

# Pièges classiques

> **Piège classique** : écrire du code sans tests, « on verra plus tard ». Une régression (ici `factorielle(5)` qui renverrait 121) atteindrait la production ; le pipeline CI la bloque en ROUGE. **Détection** : un assert par cas (cas nominal, cas limite 0, cas d'erreur) ; mesurer la couverture (viser 100 % sur les modules métier).

> **Piège n°2** : confondre couverture et qualité. 100 % de couverture ne garantit pas l'absence de bogue (les valeurs limites comptent), et un test qui ne vérifie rien (assert True) couvre aussi. **Détection** : chaque test doit comporter un `assert` sur le résultat attendu, y compris les cas limites (0, liste vide, doublon).

> **Piège n°3** : laisser la dette technique s'accumuler. Chaque TODO (« valider la masse », « tests manquants ») est un emprunt : 2 TODO dans le module palettisation devront être remboursés avant la release. **Détection** : compter les TODO (`re.findall(r"TODO", code)`) dans la CI et les afficher dans le rapport de qualité.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tests unitaires de factorielle

**Difficulté : 1/5**

Écrire la fonction `factorielle(n)` (récursive, [chapitre 1](01-recursivite-modularite.md)) et 3 tests unitaires avec `assert` : cas de base 0, cas 1, cas nominal 5. Que se passe-t-il si un assert échoue ?

**Solution**

```python run
def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)

assert factorielle(0) == 1
assert factorielle(1) == 1
assert factorielle(5) == 120
print("3 tests unitaires : OK")
```

Si un `assert` échoue, Python lève `AssertionError` : le test est ROUGE et le pipeline CI bloque le déploiement.

::: demonstration Un assert qui échoue bloque
**Données.** `assert factorielle(5) == 121` (faux).

**On cherche.** Ce qui se passe.

**Raisonnement.** Démonstration directe.
**Étape 1.** `assert` évalue la condition ; si elle est fausse, il lève `AssertionError`.
**Étape 2.** Le processus de test s'arrête avec une erreur : le pipeline passe au rouge.

**Conclusion.** Aucun déploiement n'a lieu tant que le test échoue. Analyse d'unités : sans unité.

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 2 — Fonction métier et ses cas limites

**Difficulté : 2/5**

Écrire `ajouter_colis(palette, colis)` qui ajoute un colis à une palette s'il n'y est pas déjà (renvoie `True` si ajouté, `False` sinon). Tester 3 cas : ajout simple, doublon, longueur résultante.

**Solution**

```python run
def ajouter_colis(palette, colis):
    if colis not in palette["colis"]:
        palette["colis"].append(colis)
        return True
    return False

p = {"colis": []}
assert ajouter_colis(p, "c101") is True
assert ajouter_colis(p, "c101") is False
assert len(p["colis"]) == 1
print("3 tests : OK ; palette =", p["colis"])
```

Les 3 cas passent : ajout (True), doublon (False), et la palette contient bien 1 colis.

::: demonstration Le doublon est un cas limite
**Données.** Une palette contenant déjà « c101 ».

**On cherche.** Le comportement sur un doublon.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le test de présence `colis not in palette["colis"]` est faux pour un doublon.
**Étape 2.** La fonction renvoie False sans ajouter : la liste reste inchangée.

**Conclusion.** Pas de doublon dans la palette. Analyse d'unités : sans unité.

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 3 — Couverture d'un module

**Difficulté : 3/5**

Avec un traceur qui enregistre les lignes exécutées, mesurer la couverture de `ajouter_colis` (3 lignes : test, ajout, déjà) après deux appels (ajout + doublon). Quel pourcentage obtient-on ? Pourquoi faut-il les deux appels ?

**Solution**

```python run
trace = []
def ajouter_trace(palette, colis):
    trace.append("test")
    if colis not in palette["colis"]:
        trace.append("ajout")
        palette["colis"].append(colis)
        return True
    trace.append("deja")
    return False

p = {"colis": []}
ajouter_trace(p, "c101")
ajouter_trace(p, "c101")
couv = len(set(trace))
print("lignes exécutées :", couv, "/ 3 =", round(100 * couv / 3), "%")
```

Couverture 100 % : le premier appel couvre « test » et « ajout », le second couvre « deja » — il faut les deux appels pour tout exécuter.

::: demonstration La couverture somme les branches
**Données.** Un traceur de lignes + deux appels couvrant les 3 lignes.

**On cherche.** $C$.

**Raisonnement.** Démonstration directe.
**Étape 1.** L'ensemble des lignes exécutées vaut {test, ajout, deja} = 3 lignes.
**Étape 2.** $C = 3/3 \times 100 = 100\,\%$.

**Conclusion.** Toutes les branches ont été testées. Analyse d'unités : % (sans unité SI).

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 4 — Pipeline CI : durée et énergie en SI

**Difficulté : 3/5**

Le pipeline du projet palettisation dure : build 45 s, tests 120 s, déploiement 30 s. Calculer la durée totale en secondes puis en minutes (1 min = 60 s), et l'énergie consommée par le serveur CI de 200 W. Vérifier l'homogénéité (W × s = J).

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

duree_s = {"build": 45, "tests": 120, "déploiement": 30}
total = sum(duree_s.values())
print("durée CI :", total, "s =", fr(total / 60, 2), "min")
E = 200.0 * total
print("E = 200 W x", total, "s =", fr(E, 0), "J")
print("vérification :", fr(E / total, 0), "W ?", round(E / total) == 200)
```

$T = 195\,\text{s} = 3{,}25\,\text{min}$ ; $E = 39\,000\,\text{J}$ ; vérification $39\,000/195 = 200\,\text{W}$ ✓.

::: demonstration Énergie d'une CI
**Données.** $P = 200\,\text{W}$, $T = 195\,\text{s}$.

**On cherche.** $E$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $T = 45 + 120 + 30 = 195\,\text{s}$ (déjà en SI).
**Étape 2.** $E = P \times T = 39\,000\,\text{J}$ ; $1\,\text{min} = 60\,\text{s}$ donc $T = 3{,}25\,\text{min}$.

**Conclusion.** $E = 39\,\text{kJ}$ par exécution de pipeline. Analyse d'unités : J = W·s.

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 5 — Taille du dépôt et temps de déploiement

**Difficulté : 4/5**

Le dépôt du projet pèse : src 31 864 o, tests 12 000 o, docs 5 000 o, .ci 800 o. Calculer sa taille en o puis en ko (1 ko = 1000 o). Déployé sur le poste de supervision à 100 Mbit/s (= $10^8$ bit/s), combien de temps dure le déploiement ? Vérifier en retrouvant la taille.

**Solution**

```python run
def fr(x, nd=4):
    return format(x, "." + str(nd) + "f").replace(".", ",")

tailles = {"src": 31864, "tests": 12000, "docs": 5000, ".ci": 800}
total_o = sum(tailles.values())
print("dépôt :", total_o, "o =", fr(total_o / 1000, 1), "ko")
debit = 100 * 1000 * 1000
t = total_o * 8 / debit
print("déploiement à 100 Mbit/s : t =", fr(t, 4), "s")
print("vérification :", round(t * debit / 8), "o =", total_o, "?",
      round(t * debit / 8) == total_o)
```

49 664 o = 49,7 ko ; $t = 8 \times 49\,664 / 10^8 = 0{,}0040\,\text{s}$ ; vérification ✓.

::: demonstration Temps de déploiement
**Données.** $T_{\text{dépôt}} = 49\,664\,\text{o}$, $D = 10^8\,\text{bit}/\text{s}$.

**On cherche.** $t$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le dépôt fait $8 \times 49\,664 = 397\,312$ bits.
**Étape 2.** $t = 397\,312 / 10^8 = 0{,}0040\,\text{s}$.

**Conclusion.** Le transfert dure 4 ms : ce n'est pas lui qui ralentit un déploiement. Analyse d'unités : bit ÷ bit/s = s.

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 6 — Dette technique : compter les TODO

**Difficulté : 4/5**

Dans un extrait de code du module palettisation, compter les lignes de code et les TODO avec le module `re`. Quelle dette technique reste-t-il à rembourser ? Pourquoi la CI doit-elle l'afficher ?

**Solution**

```python run
import re

code = ("def ajouter_colis(p, c):\n"
        "    # TODO: valider la masse du colis\n"
        "    if c not in p['colis']:\n"
        "        p['colis'].append(c)\n"
        "# TODO: tests manquants pour le doublon\n")
lignes = [l for l in code.split("\n") if l.strip()]
todos = len(re.findall(r"TODO", code))
print("lignes non vides :", len(lignes), "; TODO :", todos)
print("dette technique :", todos, "TODO a rembourser avant la release")
```

5 lignes, dont 2 commentaires `TODO` : la dette vaut 2 ; la CI l'affiche à chaque build pour ne pas l'oublier.

::: demonstration La dette se compte
**Données.** Un code source.

**On cherche.** Le nombre de TODO.

**Raisonnement.** Démonstration directe.
**Étape 1.** `re.findall(r"TODO", code)` trouve chaque occurrence.
**Étape 2.** Chaque TODO est une ligne à écrire plus tard : la dette vaut ce compte.

**Conclusion.** $N_{\text{TODO}} = 2$. Analyse d'unités : sans unité (un compte).

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

## Exercice 7 — Projet complet de la cellule de palettisation (exercice pivot : génie logiciel)

**Difficulté : 5/5**

On veut livrer le projet logiciel de la cellule de palettisation. Le module est testé, sa couverture est mesurée et sa dette est comptée. On déroule ensuite le pipeline CI, puis on déploie le dépôt sur le poste de supervision.

![Projet complet de la cellule : dépôt git de 49664 octets = 49,7 ko avec 2 TODO ; CI VERT en 195 s = 3,25 min (serveur 200 W, E = 39000 J) ; déploiement sur le poste de supervision en 0,0040 s à 100 Mbit/s en HTTPS ; cellule : convoyeur 48 W, robot à ventouses ; vérifications SI en bas](img/09-pivot-cellule.svg)

1. Écrire `ajouter_colis` et ses 3 tests unitaires (ajout, doublon, longueur) ; mesurer la couverture.
2. Compter les TODO du module (dette technique) avec `re`.
3. Dérouler le pipeline CI (build 45 s, tests 120 s, déploiement 30 s) : durée en s et en min, énergie du serveur de 200 W. Donner aussi la taille du dépôt en o et en ko, et le temps de transfert à 100 Mbit/s.

**Rappel.** Les fonctions récursives et les paquets viennent du [chapitre 1](01-recursivite-modularite.md) ; le déploiement sécurisé (HTTPS) du [chapitre 5](05-securisation-communications.md). Les conversions SI (ko = 1000 o, Mbit/s = 10⁶ bit/s, min = 60 s) suivent la règle du [chapitre 8](08-calcul-distribue-big-data.md) : convertir avant de calculer.

**Solution**

```python run
import re

def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

# 1. module + tests + couverture
def ajouter_colis(palette, colis):
    if colis not in palette["colis"]:
        palette["colis"].append(colis)
        return True
    return False

p = {"colis": []}
assert ajouter_colis(p, "c101") is True
assert ajouter_colis(p, "c101") is False
assert len(p["colis"]) == 1
print("tests : 3 OK ; palette =", p["colis"], "; couverture 3/3 = 100 %")

# 2. dette technique
code = "def f(p):\n    # TODO: valider la masse\n    return p\n# TODO: tests manquants\n"
print("TODO :", len(re.findall(r"TODO", code)))

# 3. CI + SI
etapes = {"build": "OK", "tests": "OK", "déploiement": "OK"}
duree_s = {"build": 45, "tests": 120, "déploiement": 30}
total = sum(duree_s.values())
print("pipeline :",
      "VERT" if all(v == "OK" for v in etapes.values()) else "ROUGE")
print("durée CI :", total, "s =", fr(total / 60, 2), "min ; E = 200 W x",
      total, "s =", fr(200.0 * total, 0), "J")

tailles = {"src": 31864, "tests": 12000, "docs": 5000, ".ci": 800}
total_o = sum(tailles.values())
print("dépôt :", total_o, "o =", fr(total_o / 1000, 1), "ko")
t = total_o * 8 / 100_000_000
print("déploiement : t =", fr(t, 4), "s ; vérification",
      round(t * 100_000_000 / 8), "o =", total_o, "?",
      round(t * 100_000_000 / 8) == total_o)
```

1. 3 tests OK, couverture 100 % ✓.
2. Dette : 2 TODO ✓.
3. Pipeline VERT ; 195 s = 3,25 min ; E = 39 000 J ; dépôt 49 664 o = 49,7 ko. Déploiement t = 0,0040 s ✓ (homogène : W·s = J, bit ÷ bit/s = s).

::: demonstration Bilan qualité du projet
**Données.** Module palettisation, dépôt 49 664 o, pipeline 195 s, serveur CI 200 W, réseau 100 Mbit/s.

**On cherche.** Le bilan qualité + SI.

**Raisonnement.** Démonstration directe.
**Étape 1.** Tests unitaires 3 OK, couverture 100 %, dette 2 TODO.
**Étape 2.** CI : $T = 195\,\text{s} = 3{,}25\,\text{min}$, $E = 200 \times 195 = 39\,000\,\text{J}$.
**Étape 3.** Déploiement : $t = 8 \times 49\,664 / 10^8 = 0{,}0040\,\text{s}$ à 100 Mbit/s.

**Conclusion.** Projet VERT, transféré en 4 ms, pour 39 kJ de CI. Analyse d'unités : %, o, s, min, J, bit/s.

**Source.** [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/)
:::

**Tests, couverture, CI, dette comptée, déploiement mesuré en SI : le projet de la cellule de palettisation est livré proprement, à chaque commit.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait `assert` quand la condition est fausse ?
2. Quels tests sont les plus nombreux ?
3. Une couverture de 100 % prouve-t-elle l'absence de bogue ?
4. Que se passe-t-il quand une étape du pipeline échoue ?
5. Combien de temps durent des étapes de 45, 120 et 30 s ?

**Solution**

1. Il lève `AssertionError` et arrête le programme. À revoir : [Exercice 1 — Tests unitaires de factorielle](#exercice-1-tests-unitaires-de-factorielle).
2. Les tests unitaires. À revoir : [La pyramide des tests](#la-pyramide-des-tests).
3. Non. Elle dit que tout le code a été exécuté au moins une fois. À revoir : [Pièges classiques](#pieges-classiques).
4. Le déploiement est bloqué. À revoir : [L'intégration continue (CI)](#l-integration-continue-ci).
5. 195 s, soit 3,25 min. À revoir : [Exercice 4 — Pipeline CI : durée et énergie en SI](#exercice-4-pipeline-ci-duree-et-energie-en-si).

## L'essentiel

- **Pyramide des tests** : unitaires (assert, rapides) → intégration → bout en bout (déploiement sur le poste de supervision).
- **Couverture** : $\boldsymbol{C = \frac{\text{lignes exécutées}}{\text{lignes totales}} \times 100\,\%}$ (ici 100 %).
- **Pipeline CI** : build → tests → déploiement ; ROUGE = déploiement bloqué :
  - $\boldsymbol{T = \sum t_i}$ (s), $\boldsymbol{E = P \times T}$ (J) — 195 s, 39 000 J pour 200 W
- **Dépôt** : $\boldsymbol{T_{\text{dépôt}} = \sum T_i}$ (o, 1 ko = 1000 o) ; déploiement $\boldsymbol{t = 8T_{\text{dépôt}}/D}$ (s) — 49,7 ko en 0,0040 s à 100 Mbit/s.
- **Dette technique** : compter les TODO et les afficher dans la CI.
- Image mentale : le pipeline CI est un gardien à l'entrée de l'atelier — il ne laisse passer que le code testé (pipeline VERT) vers la cellule.
- En atelier : le projet « palettisation » a 3 tests réussis, une couverture de 100 % et 2 tâches en attente. Le pipeline dure 3,25 min et consomme 39 kJ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Vérifier une fonction isolée | tests unitaires `assert` | Exercice 1-2 |
| Mesurer la qualité des tests | couverture $C$ en % | Exercice 3 |
| Bloquer les régressions | pipeline CI VERT/ROUGE | Exemple travaillé |
| Chiffrer le coût d'une CI | $T = \sum t_i$ s, $E = P \times T$ J | Exercice 4, SI |
| Dimensionner un déploiement | $T_{\text{dépôt}}$ en ko, $t = 8T_{\text{dépôt}}/D$ s | Exercice 5 |
| Suivre la dette | compter les TODO avec `re` | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : mise au point des programmes et modularité.
- [MIT, cours 6.005 *Software Construction*, « Testing », en anglais](https://web.mit.edu/6.005/www/fa15/classes/03-testing/) : choix des tests, couverture et tests automatiques.
- [Fondation Python, module *unittest*, en français](https://docs.python.org/fr/3/library/unittest.html) : tests unitaires en Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — tests unitaires en Python, assert et pytest, terminale NSI](https://www.youtube.com/results?search_query=tests+unitaires+python+assert+pytest+NSI+terminale+cours)
- [YouTube — intégration continue, pipeline CI, GitHub Actions expliqué](https://www.youtube.com/results?search_query=integration+continue+pipeline+CI+GitHub+Actions+explication+cours)
- [YouTube — qualité logicielle, couverture de tests, dette technique](https://www.youtube.com/results?search_query=qualite+logicielle+couverture+tests+dette+technique+explication+cours)
