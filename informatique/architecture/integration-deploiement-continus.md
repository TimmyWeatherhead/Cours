---
id: Timmy-INF-ARC-CICD-001
titre: Intégration et déploiement continus, livrer souvent sans trembler
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, intégration continue, déploiement continu, devops, canari, dora, logarithme]
metiers: [Applications métier, Développement avec l'IA]
ordre: 7
resume: Une livraison par trimestre, trois cents modifications d'un coup, et une nuit blanche pour trouver la fautive. Livrer plus souvent paraît risqué, et c'est l'inverse qui se produit. Ce cours montre comment tester et livrer automatiquement chaque modification, revenir en arrière en une minute, et combien de visiteurs suffisent pour repérer une version défectueuse.
---

> **Fil rouge Architecture des applications** · **Vient de** : [conteneurs et Kubernetes](conteneurs-kubernetes.md), [couplage, cohésion et tests](couplage-cohesion-tests.md) · **Sert à** : [observabilité et fiabilité](observabilite-fiabilite.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.07 « Automatisation de la chaîne de production » (intégration et déploiement continus) ; apprentissage critique « AC33.01 : Créer des processus de traitement automatisé (solution de gestion de configuration et de parc, intégration et déploiement continu...) »

**À la fin de ce cours, vous saurez :**

- estimer la durée d'une suite de tests (exercice 1) ;
- ranger les étapes d'une chaîne (exercice 2) ;
- réagir à un secret publié par erreur (exercice 3) ;
- mesurer l'effet d'un test capricieux et d'un essai limité (exercices 4 et 5) ;
- calculer les indicateurs d'une équipe et la durée d'un essai (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Goûter le plat à chaque étape

Un cuisinier goûte sa sauce après chaque ingrédient. S'il attend la fin, il sait qu'elle est ratée, sans savoir pourquoi.

L'**intégration continue** applique cette idée au code. Chaque modification rejoint la branche commune au moins une fois par jour. Une machine fabrique alors le programme et lance les tests. Si un test échoue, on le sait en quelques minutes, et la modification fautive est encore fraîche.

::: facile
On ajoute un petit morceau à la fois.
Une machine vérifie tout de suite.
Une erreur se trouve vite.
:::

## Du code à la production

Une **chaîne de livraison** (*pipeline*) enchaîne des étapes. Chaque étape doit réussir pour ouvrir la suivante.

![Chaîne de livraison : vérifier le code, lancer les tests, fabriquer l'image, essayer en préproduction, livrer en production](img/cicd-chaine.svg)

**Sur le schéma.**

- **Trois premières étapes.** L'intégration continue, à chaque modification.
- **Deux dernières.** La livraison de la même image, sans la refabriquer.
- **Interprétation.** Plus on avance, plus l'étape est longue et proche du réel. Une erreur doit s'arrêter le plus tôt possible.

Deux formules se partagent le sigle CD :

- la **livraison continue** : tout est prêt, une personne appuie sur le bouton ;
- le **déploiement continu** : si tout est vert, la mise en ligne est automatique.

::: facile
Le code passe plusieurs portes.
1 porte fermée arrête tout.
À la fin, le site est mis à jour.
:::

## Mettre en ligne n'est pas montrer

On peut installer un code nouveau et le garder éteint. Un **interrupteur de fonction** (*feature flag*) décide qui le voit : personne, l'équipe, 5 % des clients, puis tous.

Cette séparation change tout. La mise en ligne devient un geste technique, sans enjeu. L'ouverture au public devient un choix de l'équipe métier, que l'on annule en une seconde.

::: facile
Le nouveau code est installé, mais éteint.
On l'allume pour quelques personnes.
Si cela va mal, on l'éteint.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| branche commune | version de référence du code | `main` |
| artefact | résultat fabriqué une seule fois | une image `1.4.2` |
| préproduction | copie de la production, pour essayer | `essai.exemple.fr` |
| canari | nouvelle version servie à une petite part des visiteurs | 10 % |
| bleu-vert | deux installations complètes, on bascule de l'une à l'autre | retour immédiat |
| test capricieux (*flaky*) | échoue parfois sans raison dans le code | un délai trop court |

::: facile
Artefact : l'objet fabriqué, prêt à livrer.
Canari : quelques visiteurs essaient d'abord.
Capricieux : un test qui change d'avis.
:::

# Les règles et les outils

## Écrire la chaîne à côté du code

La chaîne est un fichier du dépôt. On la relit et on la modifie comme le reste. Voici un exemple pour GitHub Actions :

```yaml
name: verifier
on: [push, pull_request]
permissions: { contents: read }
jobs:
  tests:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with: { python-version: "3.13", cache: pip }
      - run: pip install -r requirements.txt
      - run: python -m ruff check .
      - run: python -m unittest discover -s tests
```

- **`permissions`** donne le strict nécessaire : ici, lire.
- **`timeout-minutes`** arrête une étape bloquée.
- **Les secrets** viennent d'un coffre, jamais du fichier.

## Des petits lots

Des modifications arrivent toutes les $d$ heures. On les livre par lots de $n$. En moyenne, une modification attend :

$$\overline{a} = \frac{(n - 1)\,d}{2}$$

::: demonstration L'attente moyenne dans un lot

**Données.** Les modifications 1 à $n$ arrivent à intervalles réguliers de durée $d$. Le lot part dès l'arrivée de la dernière.

**On cherche.** La moyenne $\overline{a}$ des attentes.

**Raisonnement.** Démonstration directe : on écrit l'attente de chacune, puis on fait la moyenne.

:::: calcul Faire la moyenne
- [3] La modification $i$ attend encore $n - i$ arrivées : son attente vaut $(n - i)\,d$.
- [4] La somme des attentes vaut $d\,\big((n - 1) + (n - 2) + \dots + 1 + 0\big) = d\,\dfrac{n\,(n - 1)}{2}$.
- [4] On divise par les $n$ modifications.
- [1] Il vient :

  $$\overline{a} = \frac{(n - 1)\,d}{2}$$

::::

**Conclusion.** L'attente moyenne est $(n - 1)\,d/2$, dans l'unité de $d$. Elle s'annule quand on livre chaque modification seule.

:::

Avec une modification toutes les 2 h et des lots de 20, l'attente moyenne est de 19 h de travail. Un petit lot a un second avantage : en cas de panne, il y a moins de suspects.

## Trouver la fautive en coupant en deux

Si le lot de 64 modifications est cassé, on essaie celle du milieu. Elle marche ? La fautive est après. Elle échoue ? La fautive est avant. Il suffit de $\log_2 64 = 6$ essais. La commande `git bisect` automatise cette [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md).

## Revenir en arrière

- **Garder l'image précédente.** Le retour consiste à relancer `1.4.1`. Cela prend une minute.
- **Préparer la base en deux temps.** On ajoute la nouvelle colonne, on livre le code, puis on retire l'ancienne plus tard. À tout moment, l'ancien code peut revenir.
- **S'entraîner.** Un retour jamais essayé échoue le jour où l'on en a besoin.

## Mesurer la livraison

Le programme de recherche DORA suit cinq indicateurs :

| Indicateur | Question |
|---|---|
| délai de livraison | combien de temps entre l'enregistrement du code et la production ? |
| fréquence | combien de mises en ligne par semaine ? |
| taux d'échec | quelle part des mises en ligne demande une correction immédiate ? |
| temps de rétablissement | en combien de temps répare-t-on une mise en ligne ratée ? |
| taux de reprise | quelle part des mises en ligne répare un incident, sans avoir été prévue ? |

On les regarde ensemble. Livrer plus vite en cassant plus souvent n'est pas un progrès. Ces chiffres servent à une équipe pour se comparer à elle-même, jamais à classer des personnes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Couplage et tests<br/>(BAC+2)"] --> C["Déploiement continu<br/>(BAC+3)"]
    B["Conteneurs<br/>(BAC+3)"] --> C
    C --> D["Observabilité et fiabilité<br/>(BAC+3)"]
```

Les tests disent si l'on peut livrer. Le conteneur est ce que l'on livre. L'[observabilité](observabilite-fiabilite.md) dit si la livraison se passe bien.

# Exemple travaillé

**Livrer la nouvelle page de paiement.** La boutique reçoit 10 000 demandes par heure.

**Étape 1, l'intégration.** La modification est petite : 80 lignes. Vérification du style, tests et fabrication de l'image prennent 6 min.

**Étape 2, la préproduction.** La même image est lancée avec une base d'essai. Un parcours complet, du panier au reçu, est joué automatiquement.

**Étape 3, le canari.** La version `1.4.2` reçoit 1 % des demandes, puis 10 %, puis 50 %, puis tout. À chaque palier, on compare son taux d'erreur à celui de l'ancienne version.

**Étape 4, l'arrêt automatique.** À 10 %, le taux d'erreur atteint 2 % au lieu de 0,1 %. La chaîne renvoie tout le monde vers la version `1.4.1`.

```python run
USUAL_ERROR = 0.001
STAGES = (0.01, 0.10, 0.50, 1.00)
REQUESTS = 10_000                      # per hour, one hour per stage


def release(error_at, limit=5):
    """Go on while the new version stays under limit x usual."""
    hurt = 0
    for share in STAGES:
        served = round(REQUESTS * share)
        errors = round(served * error_at(share))
        hurt += errors
        rate = errors / served
        print(f"  {share:4.0%} : {served} demandes, {errors} erreurs")
        if rate > limit * USUAL_ERROR:
            return f"arrêt, {hurt} erreurs au total"
    return f"livrée, {hurt} erreurs au total"


print("version saine")
print(" ", release(lambda share: 0.001))
print("version qui casse sous la charge")
print(" ", release(lambda share: 0.001 if share < 0.05 else 0.02))
print("sans canari :", round(REQUESTS * 0.02), "erreurs par heure")
```

# Pièges classiques

> **Piège classique** : laisser une chaîne rouge. **Copie fautive :** « Elle est rouge depuis lundi, c'est connu. » **Diagnostic :** une seconde erreur se cache derrière la première. **Correction :** réparer ou annuler la modification avant tout autre travail.

> **Piège n°2** : garder une branche trois semaines. **Copie fautive :** « Je fusionnerai quand tout sera fini. » **Diagnostic :** le code commun a changé, la fusion prend deux jours. **Correction :** des petits morceaux, cachés derrière un interrupteur.

> **Piège n°3** : refabriquer pour la production. **Copie fautive :** « On relance la fabrication sur le serveur. » **Diagnostic :** une bibliothèque a changé entre-temps, on livre un programme jamais testé. **Correction :** une seule image, du test à la production.

> **Piège n°4** : relancer un test jusqu'au vert. **Copie fautive :** « Il passe à la troisième fois. » **Diagnostic :** il cache peut-être un vrai défaut de synchronisation. **Correction :** l'isoler, chercher la cause, le réparer.

> **Piège n°5** : oublier les interrupteurs. **Copie fautive :** « On enlèvera l'ancien code plus tard. » **Diagnostic :** cinquante interrupteurs font des milliers de combinaisons. **Correction :** une date de retrait pour chacun.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Attendre moins

**Difficulté : 1/5**

**Énoncé.** La suite compte 240 tests de 2 s chacun.

1. Combien de temps dure-t-elle à la suite ? Et sur 4 machines ?
2. La préparation de chaque machine prend 30 s. Combien de temps faut-il avec 4 machines ? Avec 16 ?
3. Que remarquez-vous ?

**Solution**

1. **8 min, puis 2 min.** $240 \times 2 = 480$ s, et $480/4 = 120$ s.
2. **2 min 30 s, puis 1 min.** $120 + 30 = 150$ s, et $480/16 + 30 = 60$ s.
3. **La préparation compte de plus en plus.** Quatre fois plus de machines ne donnent que 2,5 fois moins d'attente. Le cours [monter en charge](monter-en-charge.md) explique cette limite.

## Exercice 2 — Échouer tôt

**Difficulté : 2/5**

**Énoncé.** Trois vérifications s'enchaînent. La chaîne s'arrête au premier échec.

| Vérification | Durée | Échoue |
|---|---|---|
| style | 20 s | 10 fois sur 100 |
| tests unitaires | 60 s | 8 fois sur 100 |
| parcours complet | 600 s | 5 fois sur 100 |

1. Quelle est la durée moyenne dans cet ordre ?
2. Et dans l'ordre inverse ?
3. Quand a-t-on la réponse, si le style est mauvais ?

**Solution**

1. **571 s.** $20 + 0{,}90 \times 60 + 0{,}90 \times 0{,}92 \times 600 = 20 + 54 + 496{,}8$.
2. **674 s.** $600 + 0{,}95 \times 60 + 0{,}95 \times 0{,}92 \times 20 = 600 + 57 + 17{,}5$.
3. **Après 20 s, contre 11 min.** La moyenne change peu, mais la personne reçoit sa réponse pendant qu'elle y pense encore.

## Exercice 3 — La clé publiée

**Difficulté : 3/5**

**Énoncé.** Un développeur enregistre par erreur la clé du service de paiement dans le dépôt, puis l'efface dans la modification suivante.

1. La clé est-elle à l'abri ?
2. Que faites-vous dans l'ordre ?
3. Comment éviter la prochaine fois ?

**Solution**

1. **Non.** L'historique garde la première version. Des robots parcourent les dépôts publics sans arrêt.
2. **Révoquer la clé tout de suite**, en créer une nouvelle dans le coffre, puis chercher dans les journaux du service de paiement un usage anormal. Nettoyer l'historique vient après, et ne remplace pas la révocation.
3. **Une recherche de secrets** avant chaque enregistrement et dans la chaîne. Et des clés de courte durée, qui expirent seules.

## Exercice 4 — Le test qui change d'avis

**Difficulté : 3/5**

**Énoncé.** Un test échoue sans raison 5 fois sur 100. La chaîne tourne 10 fois par jour.

1. Quelle est la probabilité d'au moins un faux échec dans la journée ?
2. Le projet compte bientôt 20 tests de ce genre. Quelle part des passages de la chaîne échoue à tort ?
3. Une étude cite l'attente d'un résultat, l'ordre des tests et les accès simultanés comme causes principales. Proposez un remède pour chacune.

**Solution**

1. **40 %.** On passe par le contraire, comme dans le cours [monolithe ou microservices](monolithe-ou-microservices.md) : $1 - 0{,}95^{10} \approx 0{,}401$.
2. **64 %.** $1 - 0{,}95^{20} \approx 0{,}642$. Plus personne ne croit une chaîne rouge.
3. **L'attente :** attendre l'événement, et non une durée fixe. **L'ordre :** remettre les données à zéro avant chaque test. **Les accès simultanés :** protéger la donnée partagée, car le défaut est souvent dans le programme.

## Exercice 5 — Un canari dans la mine

**Difficulté : 3/5**

**Énoncé.** Le site reçoit 10 000 demandes par heure. La nouvelle version échoue 2 fois sur 100.

1. Combien d'erreurs par heure avec un canari à 10 % ? Et sans canari ?
2. On s'en aperçoit au bout de 15 min. Combien d'erreurs dans chaque cas ?
3. Un visiteur voit tantôt l'ancienne version, tantôt la nouvelle. Comment l'éviter ?

**Solution**

1. **20 contre 200.** $10\,000 \times 0{,}10 \times 0{,}02 = 20$.
2. **5 contre 50.** On divise par quatre.
3. **Répartir par visiteur, et non par demande.** On calcule un nombre de 0 à 99 à partir de son identifiant. Les nombres inférieurs à 10 vont toujours au canari.

## Exercice 6 — Le tableau de bord de l'équipe

**Difficulté : 4/5**

**Énoncé.** Voici cinq mises en ligne d'une semaine de cinq jours. Les heures sont comptées depuis lundi 0 h.

| Code enregistré | En production | Échec ? | Rétabli |
|---|---|---|---|
| 9 | 11 | non | |
| 10 | 33 | non | |
| 30 | 34 | oui | 35 |
| 56 | 59 | non | |
| 80 | 106 | non | |

1. Calculez la fréquence, le délai médian, le taux d'échec et le temps de rétablissement.
2. Pourquoi la médiane plutôt que la moyenne ?
3. Quelle question posez-vous à l'équipe ?

**Solution**

```python run
from statistics import mean, median

RELEASES = [(9, 11, None), (10, 33, None), (30, 34, 35),
            (56, 59, None), (80, 106, None)]

delays = [live - commit for commit, live, _ in RELEASES]
repairs = [fixed - live for _, live, fixed in RELEASES if fixed]
print("fréquence :", len(RELEASES) / 5, "par jour")
print("délais :", sorted(delays), "h")
print("médiane :", median(delays), "h, moyenne :",
      f"{mean(delays):.1f} h".replace(".", ","))
print("taux d'échec :", f"{len(repairs) / len(RELEASES):.0%}")
print("rétablissement :", mean(repairs), "h")
```

1. **Une par jour, 4 h, 20 %, 1 h.**
2. **Deux livraisons ont attendu près d'une journée.** Elles tirent la moyenne à 11,6 h, alors que la moitié des modifications passe en 4 h au plus.
3. **« Qu'est-ce qui a retenu les deux longues ? »** Souvent, une relecture attendue ou une seule personne autorisée à livrer.

## Exercice 7 — Combien de demandes pour être sûr ? (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** L'ancienne version ne produit jamais une certaine erreur. La nouvelle la produit avec une probabilité $p$ à chaque demande, sans que l'on sache $p$. On veut la voir au moins une fois avec une confiance $c$.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) donne $\ln(a^n) = n\,\ln a$, et $\ln a < 0$ quand $0 < a < 1$.

1. Quelle est la probabilité de voir au moins une erreur en $n$ demandes ?
2. Démontrez le nombre minimal de demandes.
3. Calculez-le pour $c = 95$ %, avec $p = 1$ %, puis $p = 0{,}1$ %.
4. Le canari reçoit 1 000 demandes par heure. Combien de temps doit-il durer dans chaque cas ?

**Solution**

1. $1 - (1 - p)^n$, par l'événement contraire « aucune erreur ».

::: demonstration

**Données.** $0 < p < 1$ et $0 < c < 1$. Les demandes sont indépendantes.

**On cherche.** Le plus petit entier $n$ tel que $1 - (1 - p)^n \ge c$.

**Raisonnement.** Démonstration directe : on isole la puissance, puis on prend le logarithme.

:::: calcul Isoler l'exposant
- [3] La condition s'écrit $(1 - p)^n \le 1 - c$.
- [4] Le logarithme est croissant : $n\,\ln(1 - p) \le \ln(1 - c)$.
- [4] On divise par $\ln(1 - p)$, qui est négatif : le sens de l'inégalité change.
- [1] On obtient :

  $$n \ge \frac{\ln(1 - c)}{\ln(1 - p)}$$

::::

**Conclusion.** Il faut le premier entier au moins égal à ce quotient (nombre de demandes, sans unité). Plus l'erreur est rare, plus l'essai est long.

:::

2. **Une approximation utile.** Pour $c = 95$ % et $p$ petit, $n \approx 3/p$, car $\ln 0{,}05 \approx -3$ et $\ln(1 - p) \approx -p$.

3. **299 demandes, puis 2 995.** Une erreur dix fois plus rare demande dix fois plus d'essais.

4. **18 min, puis 3 h.** $299/1\,000$ h fait environ 18 min, et $2\,995/1\,000$ h environ 3 h.

![Probabilité d'avoir vu l'erreur selon le nombre de demandes : 95 pour cent à 299 demandes pour une erreur sur cent, à 2995 pour une erreur sur mille](img/cicd-ex-canari.svg)

**Sur le graphe.**

- **Courbe verte.** L'erreur fréquente se voit presque tout de suite.
- **Courbe orange.** L'erreur rare demande de la patience.
- **Interprétation.** Un canari de cinq minutes ne prouve rien sur une erreur rare.

```python run
import math


def requests_needed(p, confidence=0.95):
    return math.ceil(math.log(1 - confidence) / math.log(1 - p))


for p in (0.05, 0.01, 0.001):
    n = requests_needed(p)
    minutes = 60 * n / 1000
    print(f"p = {100 * p:g} %".replace(".", ","), ":", n,
          "demandes, environ", round(minutes), "min | 3/p =",
          round(3 / p))
```

**Ce que cela représente.**

- **Données.** La probabilité $p$ de l'erreur et la confiance $c$ voulue.
- **Méthode.** On calcule $n \ge \ln(1 - c)/\ln(1 - p)$.
- **Résultat.** $n = 299$ pour $p = 1$ %, et $n = 2\,995$ pour $p = 0{,}1$ %.
- **Interprétation.** La durée d'un essai se calcule avant de commencer, d'après l'erreur que l'on veut voir.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que fait l'intégration continue ?
2. Quelle différence y a-t-il entre livraison continue et déploiement continu ?
3. Pourquoi des petits lots sont-ils plus sûrs ?
4. Que faire en premier quand une clé secrète est publiée ?
5. Un test échoue une fois sur vingt sans raison. Quel cours explique comment écrire un test qui ne dépend que de ses données ?

**Solution**

1. **Elle fabrique et teste chaque modification dès son arrivée.** À revoir : [Goûter le plat à chaque étape](#gouter-le-plat-a-chaque-etape).
2. **Dans la première, une personne décide de la mise en ligne.** À revoir : [Du code à la production](#du-code-a-la-production).
3. **Ils attendent moins, et la fautive se trouve vite.** À revoir : [Des petits lots](#des-petits-lots).
4. **La révoquer.** À revoir : [exercice 3](#exercice-3-la-cle-publiee).
5. **Préparer, agir, vérifier, avec des données remises à zéro.** À revoir : [écrire les tests d'abord](../conception-logicielle/tests-d-abord.md).

## L'essentiel

- Chaque modification rejoint vite la branche commune et passe les tests.
- On fabrique une seule image, et c'est elle qui avance jusqu'à la production.
- On installe d'abord, on ouvre au public ensuite.
- On sait revenir en arrière en une minute, et on s'y entraîne.
- On mesure ensemble la vitesse et la solidité.
- Deux formules :
  - $\boldsymbol{\overline{a} = \dfrac{(n - 1)\,d}{2}}$ pour l'attente dans un lot
  - $\boldsymbol{n \ge \dfrac{\ln(1 - c)}{\ln(1 - p)}}$ pour voir une erreur de probabilité $p$
- Image mentale : le cuisinier qui goûte. Une cuillère après chaque ingrédient vaut mieux qu'une grande assiette à la fin.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Vérifier chaque modification | une chaîne dans le dépôt | Écrire la chaîne |
| Avoir une réponse rapide | les étapes courtes d'abord | Exercice 2 |
| Livrer un travail inachevé | un interrupteur éteint | Mettre en ligne n'est pas montrer |
| Limiter les dégâts | un canari, avec arrêt automatique | Exemple travaillé |
| Trouver la modification fautive | couper en deux | Trouver la fautive |
| Fixer la durée d'un essai | $n \approx 3/p$ demandes | Exercice 7 |

# Ressources et liens

## Sources du cours

- [DORA, les indicateurs de livraison](https://dora.dev/guides/dora-metrics/) : définitions et précautions d'emploi.
- [Qingzhou Luo et ses coauteurs, *An Empirical Analysis of Flaky Tests*, université de l'Illinois, 2014](https://mir.cs.illinois.edu/~marinov/publications/LuoETAL14FlakyTestsAnalysis.pdf) : causes et remèdes des tests capricieux.
- [GitHub, intégration continue](https://docs.github.com/fr/actions/get-started/continuous-integration) : écrire une chaîne.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Pro Git, en français](https://git-scm.com/book/fr/v2) : les branches, et la recherche d'une modification fautive.
- [Vidéos : intégration et déploiement continus (YouTube)](https://www.youtube.com/results?search_query=integration+continue+deploiement+continu+cours)
