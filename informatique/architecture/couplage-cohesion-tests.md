---
id: Timmy-INF-ARC-COUP-001
titre: Couplage, cohésion et tests, écrire du code qui se modifie sans crainte
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, architecture, couplage, cohésion, modularité, tests, couverture, dette technique]
metiers: [Applications métier, Développement avec l'IA]
ordre: 4
resume: On change le texte d'un courriel et le calcul des taxes tombe en panne. Un code où tout dépend de tout devient impossible à modifier. Ce cours montre comment mesurer les liens entre modules, regrouper ce qui change ensemble, choisir combien de tests écrire à chaque niveau, et pourquoi 100 % de couverture ne prouve pas que le programme est juste.
---

> **Fil rouge Architecture des applications** · **Vient de** : [contrats d'API](contrats-api-openapi.md), [écrire les tests d'abord](../conception-logicielle/tests-d-abord.md) · **Sert à** : [monolithe ou microservices](monolithe-ou-microservices.md), [intégration et déploiement continus](integration-deploiement-continus.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R4.02 « Qualité de développement » ; apprentissages critiques « AC21.03 : Adopter de bonnes pratiques de conception et de programmation » et « AC21.04 : Vérifier et valider la qualité de l'application par les tests »

**À la fin de ce cours, vous saurez :**

- calculer une couverture et dire ce qu'elle ne prouve pas (exercices 1 et 5) ;
- mesurer la stabilité d'un module (exercice 2) ;
- reconnaître un module qui fait trop de choses (exercices 3 et 6) ;
- répartir les tests par niveau (exercice 4) ;
- compter les liens possibles entre modules (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le fil que l'on tire

Vous débranchez une lampe, et la télévision s'éteint. Quelqu'un avait tout branché sur la même multiprise. Dans un programme, cela arrive aussi : on modifie un module, et un autre casse.

Le **couplage** mesure à quel point un module dépend des autres. Moins il y a de liens, moins une modification se propage. On garde les liens utiles, et on les fait passer par une petite porte bien définie : une **interface**.

![À gauche, six modules tous reliés entre eux ; à droite, deux groupes de trois modules reliés par une seule interface](img/coup-liens.svg)

**Sur le schéma.**

- **À gauche.** Quinze liens : toute modification peut toucher les cinq autres modules.
- **À droite.** Sept liens. Un changement reste le plus souvent dans son groupe.
- **Interprétation.** Le nombre de modules est le même. Seule la façon de les relier change.

::: facile
Un module dépend souvent d'un autre.
Chaque lien peut transmettre une panne.
Moins de liens, moins de surprises.
:::

## Ce qui change ensemble reste ensemble

La **cohésion** mesure si le contenu d'un module va bien ensemble. Un tiroir de couverts a une forte cohésion. Le tiroir du fond, avec les piles, la ficelle et un vieux ticket, n'en a aucune.

Une question suffit : « combien de raisons différentes ont fait modifier ce fichier depuis un an ? » Une seule raison, la cohésion est forte. Cinq raisons, le fichier mérite d'être découpé.

::: facile
Un bon module fait 1 seule chose.
On range ensemble ce qui change ensemble.
Un fichier fourre-tout se découpe.
:::

## Trois niveaux de tests

| Niveau | Il vérifie | Durée typique |
|---|---|---|
| unitaire | une règle, sans base ni réseau | quelques millisecondes |
| intégration | deux pièces ensemble, par exemple le dépôt et la base | quelques dixièmes de seconde |
| bout en bout (*end to end*) | un parcours complet dans le navigateur | plusieurs secondes |

On écrit beaucoup de tests rapides et peu de tests longs. Le dessin forme une **pyramide**.

![Pyramide des tests : beaucoup de tests unitaires en bas, moins de tests d'intégration au milieu, peu de tests de bout en bout en haut](img/coup-pyramide.svg)

**Sur le schéma.**

- **En bas.** Les tests unitaires sont rapides et désignent la ligne fautive.
- **En haut.** Un test de bout en bout ressemble au vrai usage, mais il est lent et parfois capricieux.
- **Interprétation.** Chaque niveau attrape des erreurs que les autres laissent passer.

::: facile
Un petit test vérifie 1 règle.
Un grand test vérifie tout un parcours.
On écrit beaucoup de petits tests.
On écrit peu de grands tests.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| couverture | part des lignes lancées par les tests | 75 % |
| doublure | faux objet qui remplace la base ou le réseau | un faux courriel |
| non-régression | test écrit après une panne, pour qu'elle ne revienne pas | le cas du 29 février |
| dette technique | travail reporté qui ralentit la suite | trois copies de la même règle |
| remaniement | changer la forme du code sans changer son effet | extraire une fonction |

::: facile
Couverture : les lignes essayées par les tests.
Doublure : un faux qui remplace le vrai.
Dette : ce que l'on devra réparer plus tard.
:::

# Les règles et les outils

## Mesurer la stabilité d'un module

On compte deux nombres : $C_s$, les modules dont il dépend (liens qui **sortent**), et $C_e$, les modules qui dépendent de lui (liens qui **entrent**). L'**instabilité** vaut :

$$I = \frac{C_s}{C_s + C_e}$$

- $I$ proche de 0 : beaucoup de modules comptent sur lui. Il doit peu changer.
- $I$ proche de 1 : personne ne compte sur lui. On le modifie sans risque.

**La règle.** Les liens vont du moins stable vers le plus stable. La page web dépend du calcul des prix, jamais l'inverse.

::: demonstration L'instabilité reste entre 0 et 1

**Données.** Deux entiers $C_s \ge 0$ et $C_e \ge 0$, avec $C_s + C_e > 0$ : le module a au moins un lien.

**On cherche.** L'intervalle où se trouve $I = \dfrac{C_s}{C_s + C_e}$.

**Raisonnement.** Démonstration directe : on encadre le numérateur.

:::: calcul Encadrer le numérateur
- [3] Comme $C_e \ge 0$, on a $0 \le C_s \le C_s + C_e$.
- [4] On divise par $C_s + C_e$, qui est positif : l'ordre est conservé.
- [1] On obtient :

  $$0 \le I \le 1$$

::::

**Conclusion.** $I$ est un nombre sans unité, entre 0 et 1. Il vaut 0 si rien ne sort, et 1 si rien n'entre.

:::

## Découper pour tester moins

Une fonction contient $k$ conditions indépendantes, chacune vraie ou fausse. Pour tout essayer, il faut $2^k$ cas. On sépare la fonction en deux, avec $a$ conditions d'un côté et $b$ de l'autre, où $a + b = k$. Le nombre de cas devient :

$$N = 2^a + 2^b$$

::: demonstration Un produit devient une somme

**Données.** Une fonction réunit $a + b$ conditions indépendantes. On la découpe en deux fonctions qui ne partagent aucune condition.

**On cherche.** Le nombre de cas à essayer avant et après.

**Raisonnement.** Démonstration directe : on compte les combinaisons.

:::: calcul Compter les combinaisons
- [3] Chaque condition a 2 valeurs. Avec $a + b$ conditions réunies, il y a $2^{a+b} = 2^a \times 2^b$ cas.
- [3] Une fois séparées, la première fonction a $2^a$ cas et la seconde $2^b$.
- [4] Chacune se teste seule : les deux nombres s'ajoutent.
- [1] Le nombre de cas devient :

  $$N = 2^a + 2^b$$

::::

**Conclusion.** Un produit de cas devient une somme (nombre sans unité). Dès que $a \ge 2$ et $b \ge 1$, la somme est plus petite que le produit.

**Source.** [Max Goldman et Rob Miller, *Reading 3: Testing*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/).

:::

Il reste à vérifier que les deux morceaux sont bien branchés. Un ou deux tests d'intégration suffisent.

## Ce que dit la couverture

$$c = \frac{\text{lignes lancées par les tests}}{\text{lignes totales}}$$

Une ligne jamais lancée n'est certainement pas vérifiée. Une ligne lancée ne l'est pas forcément : il faut encore que le test **compare** le résultat. La couverture montre donc les oublis, et non la qualité.

::: demonstration Couverture complète, programme faux

**Données.** La règle voulue : 10 % de remise dès 100 €. Le code écrit `if total > 100`. Deux tests existent : 50 € et 150 €.

**On cherche.** Si une couverture de 100 % garantit un code juste.

**Raisonnement.** Démonstration directe : un seul exemple contraire suffit.

:::: calcul Suivre les deux tests
- [3] Le test à 150 € lance la ligne de la remise. Le test à 50 € lance l'autre ligne.
- [4] Toutes les lignes sont lancées : $c = 1$, soit 100 %. Les deux tests réussissent.
- [4] Pour 100 €, la règle demande 90 €. Le code rend 100 €, car $100 > 100$ est faux.
- [1] On a donc à la fois :

  $$c = 1 \quad \text{et} \quad \text{un résultat faux}$$

::::

**Conclusion.** Une couverture de 100 % (sans unité) ne garantit pas un programme juste. Il manque le test à la limite, 100 €.

:::

Pour juger les tests eux-mêmes, on abîme exprès le code : on remplace `>=` par `>`, ou `+` par `-`. Si aucun test n'échoue, il en manque un. Cette méthode s'appelle le **test par mutation**.

## Couper un lien avec une interface

Le module des commandes envoie un courriel. S'il appelle directement le service de messagerie, on ne peut plus le tester sans réseau. On lui donne plutôt un objet qui sait « prévenir » :

```python
class OrderService:
    def __init__(self, repository, notifier):   # both are given
        self.repository = repository
        self.notifier = notifier
```

En production, `notifier` envoie un courriel. Dans les tests, il remplit une liste. Le cours sur l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) généralise cette idée.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Contrats d'API<br/>(BAC+2)"] --> B["Couplage et tests<br/>(BAC+2)"]
    B --> C["Monolithe ou microservices<br/>(BAC+3)"]
    B --> D["Intégration continue<br/>(BAC+3)"]
```

On ne découpe bien une application en services que si ses modules sont déjà peu liés. Et une livraison automatique n'est sûre que si les tests le sont.

# Exemple travaillé

**Une fonction, deux sujets.** La boutique calcule le prix final d'un panier dans une seule fonction. Trois conditions portent sur la remise : client fidèle, gros panier, code promo. Trois autres portent sur le port : point relais, livraison express, envoi à l'étranger.

**Étape 1, compter les cas.** Six conditions donnent $2^6 = 64$ cas.

**Étape 2, chercher les raisons de changer.** Le service commercial décide des remises. Le transporteur décide du port. Il y a deux raisons : on fait deux fonctions.

**Étape 3, recompter.** $2^3 + 2^3 = 16$ cas, quatre fois moins.

**Étape 4, vérifier que rien n'a changé.** On compare l'ancienne et la nouvelle version sur les 64 cas. C'est un remaniement : la forme change, le résultat reste.

```python run
from itertools import product


def price_all_in_one(loyal, big, promo, relay, express, abroad):
    cents = 12_000 if big else 4_000
    rate = 5 * loyal + 10 * big + 5 * promo
    cents = cents * (100 - rate) // 100
    shipping = 300 if relay else 600
    if express:
        shipping += 500
    if abroad:
        shipping *= 2
    return cents + shipping


def discounted(loyal, big, promo):
    cents = 12_000 if big else 4_000
    return cents * (100 - 5 * loyal - 10 * big - 5 * promo) // 100


def shipping_cost(relay, express, abroad):
    cents = (300 if relay else 600) + 500 * express
    return cents * 2 if abroad else cents


CASES = list(product((False, True), repeat=6))
same = all(price_all_in_one(*case)
           == discounted(*case[:3]) + shipping_cost(*case[3:])
           for case in CASES)
print("cas avant :", len(CASES), "| cas après :", 2 ** 3 + 2 ** 3)
print("même résultat partout :", "oui" if same else "non")
```

# Pièges classiques

> **Piège classique** : ranger tout ce qui gêne dans `utils.py`. **Copie fautive :** « C'est utile partout, donc c'est un utilitaire. » **Diagnostic :** dates, couleurs et courriels changent pour des raisons différentes. **Correction :** un module par sujet, avec un nom du métier.

> **Piège n°2** : viser 100 % de couverture. **Copie fautive :** « Il manque 3 %, j'ajoute des tests sans vérification. » **Diagnostic :** le chiffre monte, la protection reste la même. **Correction :** tester d'abord les règles et leurs limites.

> **Piège n°3** : créer un cercle. **Copie fautive :** « Commande appelle Client, qui appelle Commande. » **Diagnostic :** on ne peut plus tester ni livrer l'un sans l'autre. **Correction :** sortir la partie commune dans un troisième module.

> **Piège n°4** : tout remplacer par des doublures. **Copie fautive :** « Mes 200 tests passent, et la page est cassée. » **Diagnostic :** les faux objets ne ressemblent plus aux vrais. **Correction :** quelques tests d'intégration avec la vraie base.

> **Piège n°5** : factoriser trop tôt. **Copie fautive :** « Deux fonctions se ressemblent, je les fusionne. » **Diagnostic :** elles évoluent ensuite dans deux directions. **Correction :** attendre la troisième copie, et la même raison de changer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois quarts couverts

**Difficulté : 1/5**

**Énoncé.** Les tests lancent 450 des 600 lignes du module des commandes.

1. Quelle est la couverture ?
2. Les 150 lignes restantes contiennent le remboursement et une page d'aide. Que testez-vous d'abord ?
3. Un test appelle `rembourser(commande)` sans rien vérifier. Que change-t-il ?

**Solution**

1. **75 %.** $450/600 = 0{,}75$.
2. **Le remboursement.** Une erreur y coûte de l'argent.
3. **La couverture monte, la protection non.** Il détecte seulement un arrêt brutal du programme. Il faut comparer le montant rendu au montant attendu.

## Exercice 2 — Qui doit rester stable ?

**Difficulté : 2/5**

**Énoncé.** Le module `Facturation` dépend de 7 modules, et 1 module dépend de lui. Le module `Montant` ne dépend de rien, et 9 modules dépendent de lui.

1. Calculez l'instabilité de chacun.
2. Lequel modifiez-vous le plus prudemment ?
3. `Montant` commence à appeler `Facturation` pour arrondir. Que répondez-vous ?

**Solution**

1. **0,875 et 0.** $I = 7/(7+1)$ pour `Facturation` et $I = 0/(0+9)$ pour `Montant`.
2. **`Montant`.** Une erreur y toucherait neuf modules.
3. **Non.** Le lien irait du plus stable vers le moins stable, et créerait un cercle si `Facturation` utilise `Montant`. La règle d'arrondi doit vivre dans `Montant`.

## Exercice 3 — Trois tiroirs

**Difficulté : 2/5**

**Énoncé.** Jugez la cohésion de chaque module :

- a. `remise.py` : les règles de remise ;
- b. `utils.py` : dates, couleurs, courriels, PDF ;
- c. `panier.py` : ajout, retrait, total.

**Solution**

- **a, forte.** Une seule raison de changer : la politique commerciale.
- **b, faible.** Quatre sujets, quatre raisons de changer.
- **c, forte.** Les trois fonctions travaillent sur le même panier.

**Un indice.** Si le nom d'un module contient « et », « divers » ou « utilitaire », regardez-le de plus près.

## Exercice 4 — Une heure ou quatre minutes ?

**Difficulté : 3/5**

**Énoncé.** Un test unitaire dure 10 ms, un test d'intégration 0,5 s et un test de bout en bout 20 s. L'équipe écrit 100 tests.

1. Combien dure la répartition 70, 20, 10 ?
2. Et la répartition inverse 10, 20, 70 ?
3. On lance la suite 15 fois par jour. Combien de temps attend-on dans chaque cas ?

**Solution**

1. **3 min 31 s.** $70 \times 0{,}01 + 20 \times 0{,}5 + 10 \times 20 = 210{,}7$ s.
2. **23 min 30 s.** $0{,}1 + 10 + 1\,400 = 1\,410{,}1$ s.
3. **53 min, contre 5 h 53 min.** Avec la seconde répartition, personne ne lance plus la suite avant de livrer.

Les nombres 70, 20 et 10 sont un ordre de grandeur, pas une norme. Une application faite surtout d'échanges avec une base demande plus de tests d'intégration.

## Exercice 5 — Abîmer le code pour juger les tests

**Difficulté : 3/5**

**Énoncé.** La remise est de 10 % dès 100 €. Un collègue a écrit deux tests : 50 € donne 50 €, et 150 € donne 135 €.

1. Quelle est la couverture ?
2. On abîme le code de trois façons : `>` au lieu de `>=`, 20 % au lieu de 10 %, seuil à 120 € au lieu de 100 €. Quelles erreurs les tests voient-ils ?
3. Quel test ajoutez-vous ?

**Solution**

1. **100 %.** Les deux branches sont lancées.
2. **Une seule sur trois :** les 20 %.
3. **Le test à 100 €**, qui doit donner 90 €. Il voit les deux erreurs restantes.

```python run
def discount(limit=100, rate=10, strict=False):
    """Build a discount rule, right or damaged on purpose."""
    def rule(euros):
        reached = euros > limit if strict else euros >= limit
        return euros * (100 - rate) / 100 if reached else euros
    return rule


MUTANTS = {"> au lieu de >=": discount(strict=True),
           "20 % au lieu de 10 %": discount(rate=20),
           "seuil à 120 €": discount(limit=120)}
FIRST_TESTS = {50: 50, 150: 135}

for tests in (FIRST_TESTS, {**FIRST_TESTS, 100: 90}):
    assert all(discount()(x) == y for x, y in tests.items())
    caught = [name for name, rule in MUTANTS.items()
              if any(rule(x) != y for x, y in tests.items())]
    print(len(tests), "tests :", len(caught), "erreur(s) vue(s) sur",
          len(MUTANTS), "->", ", ".join(caught))
```

## Exercice 6 — L'objet qui sait tout faire

**Difficulté : 4/5**

**Énoncé.** La classe `Commande` calcule le total, écrit dans la base, envoie un courriel et fabrique un PDF. Elle compte 900 lignes.

1. Donnez ses raisons de changer.
2. Proposez un découpage.
3. Dans quel ordre travaillez-vous, sans arrêter les livraisons ?

**Solution**

1. **Quatre raisons :** la règle de prix, la forme de la base, le texte du courriel, la mise en page du PDF.
2. **Quatre pièces :** `Commande` garde les règles ; `DepotCommandes` lit et écrit ; `Notification` prévient ; `BonDeCommande` met en page. Un service les appelle dans l'ordre.
3. **Par petits pas.** On écrit d'abord des tests qui fixent le comportement actuel. On sort ensuite une pièce à la fois, le PDF par exemple, et on livre. Les 900 lignes ne sont jamais réécrites d'un coup.

## Exercice 7 — Combien de liens possibles ? (exercice pivot : dénombrement)

**Difficulté : 5/5**

**Énoncé.** Une application contient $n$ modules. Deux modules sont liés, ou non.

**Rappel.** Le cours [modéliser des relations avec des graphes](../../mathematiques/fil-6-graphes-reseaux/graphes-modeles-relations.md) représente les modules par des points et les liens par des traits.

1. Combien de liens au plus avec 3 modules ? Et avec 4 ?
2. Démontrez la formule générale.
3. On passe de 10 à 20 modules. Par combien le nombre de liens possibles est-il multiplié ?
4. On range 20 modules en 4 groupes de 5. Les groupes sont reliés deux à deux par une seule interface. Combien de liens au plus ?

**Solution**

1. **3, puis 6.**

::: demonstration

**Données.** $L_n$ est le nombre maximal de liens entre $n$ modules, un lien au plus par paire.

**On cherche.** Une expression de $L_n$ pour tout $n \ge 1$.

**Raisonnement.** Démonstration par récurrence : on vérifie la formule pour 1 module, puis on ajoute un module.

:::: calcul Ajouter un module
- [3] Départ : avec 1 module, $L_1 = 0$, et $\dfrac{1 \times 0}{2} = 0$. La formule est vraie.
- [3] Supposons $L_n = \dfrac{n\,(n - 1)}{2}$ pour un certain $n$.
- [4] Le module ajouté peut se lier aux $n$ autres : $L_{n+1} = L_n + n$.
- [4] On réduit : $\dfrac{n\,(n - 1) + 2n}{2} = \dfrac{(n + 1)\,n}{2}$. C'est la formule au rang $n + 1$.
- [1] Donc, pour tout $n \ge 1$ :

  $$L_n = \frac{n\,(n - 1)}{2}$$

::::

**Conclusion.** Le nombre maximal de liens est $n(n-1)/2$ (sans unité). Il grandit comme le carré du nombre de modules.

:::

2. **Une vérification.** $L_3 = 3$ et $L_4 = 6$, comme à la question 1.

3. **4,2 fois plus.** $L_{10} = 45$ et $L_{20} = 190$. Deux fois plus de modules, quatre fois plus de liens à surveiller.

4. **46 liens.** Chaque groupe en a au plus $L_5 = 10$, soit 40. Les 4 groupes ont $L_4 = 6$ interfaces. On passe de 190 à 46.

![Nombre maximal de liens selon le nombre de modules : la courbe sans groupes atteint 190 pour 20 modules, celle avec groupes de cinq atteint 46](img/coup-ex-liens.svg)

**Sur le graphe.**

- **Courbe rouge.** Tout peut dépendre de tout.
- **Courbe verte.** Les modules sont rangés par groupes de cinq.
- **Interprétation.** Découper en groupes ralentit fortement la croissance, sans l'arrêter.

```python run
def links(n):
    return n * (n - 1) // 2


def grouped(n, size):
    """Full links inside each group, one interface per pair."""
    groups = n // size
    return groups * links(size) + links(groups)


for n in (5, 10, 20, 40):
    print(n, "modules :", links(n), "liens possibles, ou",
          grouped(n, 5), "par groupes de 5")
```

**Ce que cela représente.**

- **Données.** Un nombre $n$ de modules.
- **Méthode.** On calcule $L_n = n\,(n - 1)/2$ pour chaque groupe, puis entre les groupes.
- **Résultat.** $L_{20} = 190$, contre $4 \times L_5 + L_4 = 46$ avec quatre groupes.
- **Interprétation.** Une bonne frontière évite plus de travail qu'une bonne documentation.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que mesure le couplage ? Et la cohésion ?
2. Un module a une instabilité de 0. Que cela signifie-t-il ?
3. Pourquoi écrire plus de tests unitaires que de tests de bout en bout ?
4. Une couverture de 100 % prouve-t-elle que le code est juste ?
5. Vous écrivez une nouvelle règle de prix. Faut-il commencer par le code ou par le test, et quel cours l'explique ?

**Solution**

1. **Les liens entre modules, puis l'unité d'un module.** À revoir : [Le fil que l'on tire](#le-fil-que-l-on-tire) et [Ce qui change ensemble reste ensemble](#ce-qui-change-ensemble-reste-ensemble).
2. **Il ne dépend de rien, et d'autres comptent sur lui.** À revoir : [Mesurer la stabilité d'un module](#mesurer-la-stabilite-d-un-module).
3. **Ils sont rapides et désignent la cause.** À revoir : [Trois niveaux de tests](#trois-niveaux-de-tests).
4. **Non, il peut manquer un test à la limite.** À revoir : [Ce que dit la couverture](#ce-que-dit-la-couverture).
5. **Par le test.** À revoir : [écrire les tests d'abord](../conception-logicielle/tests-d-abord.md).

## L'essentiel

- Peu de liens entre les modules, une seule raison de changer dans chacun.
- Les liens vont vers les modules les plus stables, sans former de cercle.
- Beaucoup de tests rapides, quelques tests longs.
- La couverture montre les oublis, pas la qualité.
- On teste toujours la valeur limite.
- Trois formules :
  - $\boldsymbol{I = \dfrac{C_s}{C_s + C_e}}$ pour l'instabilité
  - $\boldsymbol{N = 2^a + 2^b}$ au lieu de $2^{a+b}$ quand on sépare
  - $\boldsymbol{L_n = \dfrac{n\,(n - 1)}{2}}$ pour les liens possibles
- Image mentale : la multiprise. Si tout y est branché, on n'ose plus rien débrancher.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Savoir si un module est fourre-tout | compter ses raisons de changer | Ce qui change ensemble |
| Savoir si je peux le modifier | calculer son instabilité | Mesurer la stabilité |
| Réduire le nombre de cas à tester | séparer les conditions indépendantes | Découper pour tester moins |
| Tester sans réseau | donner une doublure | Couper un lien |
| Juger mes tests | abîmer le code exprès | Exercice 5 |
| Découper un très gros objet | fixer le comportement, puis une pièce à la fois | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Max Goldman et Rob Miller, *Reading 3: Testing*, MIT, 2022](https://web.mit.edu/6.031/www/sp22/classes/03-testing/) : choisir les cas, les limites et la couverture.
- [David Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules*, université Carnegie-Mellon, 1971](https://prl.ccs.neu.edu/img/p-tr-1971.pdf) : cacher dans chaque module une décision qui peut changer.
- [Edsger Dijkstra, *On the role of scientific thought*, 1974](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html) : séparer les sujets pour les étudier un par un.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Python, le module `unittest`](https://docs.python.org/fr/3/library/unittest.html) : écrire et lancer des tests.
- [Vidéos : couplage, cohésion et pyramide des tests (YouTube)](https://www.youtube.com/results?search_query=couplage+cohesion+pyramide+des+tests+cours)
