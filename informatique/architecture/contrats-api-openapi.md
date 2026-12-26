---
id: Timmy-INF-ARC-OAPI-001
titre: Contrats d'API, JSON et OpenAPI pour échanger sans surprise
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, architecture, api, json, openapi, contrat, schéma, compatibilité, virgule flottante]
metiers: [Applications métier, Web design]
ordre: 3
resume: Un champ renommé un vendredi soir, et l'application mobile ne s'ouvre plus. Une API est une promesse faite à des programmes que l'on ne connaît pas toujours. Ce cours montre comment écrire cette promesse avec JSON et OpenAPI, la vérifier à chaque modification, la faire évoluer sans rien casser, et pourquoi un prix se range en centimes.
---

> **Fil rouge Architecture des applications** · **Vient de** : [architecture en trois couches](architecture-trois-couches.md), [HTTP et API REST](../developpement-web/http-api-rest.md) · **Sert à** : [couplage, cohésion et tests](couplage-cohesion-tests.md), [monolithe ou microservices](monolithe-ou-microservices.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R4.01 « Architecture logicielle » (développement de services web, formats d'échange de données) ; apprentissage critique « AC23.01 : Concevoir et développer des applications communicantes »

**À la fin de ce cours, vous saurez :**

- repérer un document JSON mal écrit (exercice 1) ;
- choisir le bon type pour un champ (exercice 2) ;
- estimer le poids d'une réponse (exercice 3) ;
- dire si une modification casse les clients (exercice 4) ;
- lire un contrat, vérifier un message et ranger de l'argent sans erreur (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une promesse entre deux programmes

L'application mobile de « Chez Timmy » demande la fiche d'un produit au serveur. Elle attend un champ `prix`. Si le serveur envoie `price`, l'écran reste vide. Aucun des deux programmes n'a de bogue : ils ne se sont pas mis d'accord.

Une **API** (*Application Programming Interface*, interface de programmation) est la liste des demandes qu'un programme accepte. Son **contrat** écrit cette liste : les adresses, les champs, les types et les erreurs. Les deux équipes travaillent alors en même temps, chacune de son côté du contrat.

![L'équipe mobile et l'équipe serveur s'appuient sur le même contrat, qui produit la documentation, les tests et un serveur fictif](img/api-contrat.svg)

**Sur le schéma.**

- **Au centre.** Un seul fichier décrit l'échange.
- **À gauche et à droite.** Chaque équipe s'y réfère, sans attendre l'autre.
- **En bas.** Des outils en tirent la documentation, des tests et un serveur fictif.
- **Interprétation.** Le contrat est la seule référence. En cas de désaccord, on le lit.

::: facile
2 programmes se parlent.
Un contrat dit ce que chacun envoie.
Tout le monde lit le même contrat.
:::

## JSON, six formes et rien d'autre

**JSON** (*JavaScript Object Notation*) est un texte que tous les langages savent lire. Il connaît six formes de valeurs :

| Forme | Exemple |
|---|---|
| texte | `"croissant"` |
| nombre | `120` ou `4.5` |
| booléen | `true` ou `false` |
| vide | `null` |
| liste | `["beurre", "farine"]` |
| objet | `{"nom": "croissant"}` |

Il n'y a **ni date, ni monnaie, ni commentaire**. On écrit une date sous forme de texte, au format international : `"2026-03-02T08:30:00Z"`. La monnaie demande plus de soin : l'exercice 7 explique pourquoi.

::: facile
JSON (notation d'objets JavaScript) est un texte aux règles simples.
On y trouve des mots, des nombres et des listes.
Une date s'écrit comme un mot.
:::

## OpenAPI, le contrat que la machine sait lire

**OpenAPI** est un format pour décrire une API. Le fichier s'écrit en YAML, un texte organisé par des retraits, ou en JSON. Voici la fiche d'un produit :

```yaml
openapi: 3.1.0
info: { title: Boutique Chez Timmy, version: 1.2.0 }
paths:
  /produits/{id}:
    get:
      summary: Lire un produit
      parameters:
        - { name: id, in: path, required: true, schema: { type: string } }
      responses:
        "200":
          description: Le produit
          content:
            application/json:
              schema: { $ref: "#/components/schemas/Produit" }
        "404":
          description: Produit inconnu
components:
  schemas:
    Produit:
      type: object
      required: [id, nom, prix_centimes]
      properties:
        id: { type: string }
        nom: { type: string, minLength: 1 }
        prix_centimes: { type: integer, minimum: 0 }
        allergenes: { type: array, items: { type: string } }
```

**Swagger** est l'ancien nom du format. Il désigne aujourd'hui une famille d'outils, dont une page qui affiche le contrat et permet d'essayer les demandes.

::: facile
OpenAPI est une façon d'écrire le contrat.
Une machine peut le lire.
Elle en fait une page d'aide.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| point d'accès (*endpoint*) | une adresse et une méthode | `GET /produits/12` |
| schéma | description des champs et de leurs types | `Produit` |
| champ requis | champ toujours présent | `nom` |
| sérialiser | transformer un objet en texte | `json.dumps` |
| rupture | modification qui casse un client | renommer un champ |
| version sémantique | numéro majeur.mineur.correctif | 2.0.0 après une rupture |

::: facile
Schéma : la liste des champs et leurs types.
Requis : toujours présent.
Rupture : un changement qui bloque les autres.
:::

# Les règles et les outils

## Écrire le contrat d'abord, ou le tirer du code

| Méthode | On commence par | Convient à |
|---|---|---|
| contrat d'abord (*design first*) | le fichier OpenAPI, relu par les deux équipes | plusieurs équipes, ou des clients extérieurs |
| code d'abord (*code first*) | le programme, qui produit le fichier | une petite équipe, une API interne |

Dans les deux cas, un test automatique compare le contrat et le serveur à chaque modification. Un contrat que personne ne vérifie devient faux en quelques semaines.

## Nommer pour l'usage

- **Décrire ce que voit le client**, et non les tables de la base. Une table se découpe, un contrat reste.
- **Mettre l'unité dans le nom** : `prix_centimes`, `duree_s`, `masse_g`.
- **Garder un seul style** : partout `date_creation`, ou partout `dateCreation`.
- **Dire comment demander la suite** d'une longue liste, dès la première version.

## Faire évoluer sans casser

| Modification dans une réponse | Compatible ? |
|---|---|
| ajouter un champ | oui, si les clients ignorent l'inconnu |
| retirer ou renommer un champ | non |
| changer un type ou une unité | non |
| rendre facultatif un champ requis | non |

Dans une **demande**, la logique s'inverse : ajouter un champ obligatoire casse les anciens clients, le rendre facultatif ne casse rien.

Quand la rupture est inévitable, on garde les deux versions pendant un temps annoncé. On mesure l'usage de l'ancienne, on prévient ses derniers utilisateurs, puis on l'arrête.

## Un nombre JSON n'est pas toujours exact

Beaucoup de programmes, dont tous les navigateurs, rangent un nombre JSON dans un **flottant** de 64 bits. Ce format garde 53 bits significatifs. Il représente donc exactement tous les entiers jusqu'à :

$$N_{\max} = 2^{53} = 9\,007\,199\,254\,740\,992$$

::: demonstration Le premier entier perdu

**Données.** Un flottant positif s'écrit $m \times 2^e$, où $m$ est un entier de 53 bits au plus et $e$ un entier.

**On cherche.** Le plus petit entier positif qui n'a pas cette écriture.

**Raisonnement.** Démonstration directe : on compte les bits nécessaires.

:::: calcul Compter les bits
- [3] Un entier $n < 2^{53}$ s'écrit avec 53 bits au plus. On prend $m = n$ et $e = 0$ : il est exact.
- [3] $2^{53} = 2^{52} \times 2^1$ : il est exact aussi.
- [4] L'entier $2^{53} + 1$ est impair. Son dernier bit vaut 1, donc $e = 0$ : aucune puissance de 2 ne s'y met en facteur.
- [4] Il faudrait alors $m = 2^{53} + 1$, qui demande 54 bits. C'est un de trop.
- [1] Le premier entier perdu est :

  $$2^{53} + 1 = 9\,007\,199\,254\,740\,993$$

::::

**Conclusion.** Tous les entiers de 0 à $2^{53}$ sont exacts (sans unité). Au-delà, certains sont arrondis au voisin.

**Source.** [William Kahan, *Lecture Notes on the Status of IEEE Standard 754*, université de Californie à Berkeley, 1997](https://people.eecs.berkeley.edu/~wkahan/ieee754status/IEEE754.PDF).

:::

Un long identifiant voyage donc **sous forme de texte** : `"id": "1234567890123456789"`. On ne calcule jamais avec un identifiant, le texte suffit.

## Des erreurs lisibles par un programme

Le code HTTP dit quelle famille d'erreur s'est produite. Le corps explique laquelle. La norme RFC 9457 propose une forme commune :

```json
{
  "type": "https://exemple.fr/erreurs/stock-insuffisant",
  "title": "Stock insuffisant",
  "status": 409,
  "detail": "Il reste 5 croissants, 8 demandés."
}
```

Le programme se fie à `type`, qui ne change pas. La personne lit `title` et `detail`.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["HTTP et API REST<br/>(BAC+2)"] --> B["Contrats d'API<br/>(BAC+2)"]
    B --> C["Couplage et tests<br/>(BAC+2)"]
    C --> D["Microservices<br/>(BAC+3)"]
```

Le contrat remplace une connaissance intime du code voisin par une page écrite. C'est la première façon de réduire le [couplage](couplage-cohesion-tests.md) entre deux équipes.

# Exemple travaillé

**Vérifier un produit avant de l'accepter.** Le contrat exige `id`, `nom` et `prix_centimes`. Le prix est un entier positif ou nul.

**Étape 1, lire le texte.** `json.loads` transforme le texte en objet. Un texte mal écrit est refusé ici, avec le code 400.

**Étape 2, chercher les champs requis.** Chaque nom de la liste doit être présent.

**Étape 3, vérifier les types et les bornes.** Le texte `"450"` n'est pas le nombre 450. Un prix de −10 est refusé.

**Étape 4, tout annoncer d'un coup.** On renvoie la liste complète des erreurs. Le client corrige alors en une seule fois.

```python run
import json

SCHEMA = {
    "required": ["id", "nom", "prix_centimes"],
    "types": {"id": str, "nom": str, "prix_centimes": int,
              "allergenes": list},
    "minimum": {"prix_centimes": 0},
}


def problems(text):
    """Every broken rule of the contract, in one list."""
    try:
        product = json.loads(text)
    except json.JSONDecodeError as error:
        return [f"JSON mal écrit, ligne {error.lineno}"]
    found = [f"{name} manque" for name in SCHEMA["required"]
             if name not in product]
    for name, value in product.items():
        kind = SCHEMA["types"].get(name)
        if kind and type(value) is not kind:
            found.append(f"{name} : mauvais type")
        elif value is not None and name in SCHEMA["minimum"] \
                and value < SCHEMA["minimum"][name]:
            found.append(f"{name} : trop petit")
    return found or ["conforme"]


for text in ('{"id": "12", "nom": "tarte", "prix_centimes": 450}',
             '{"id": "12", "prix_centimes": "450"}',
             '{"id": "12", "nom": "tarte", "prix_centimes": -10}',
             "{'id': '12'}"):
    print(text, "->", "; ".join(problems(text)))
```

Le programme ignore un champ inconnu : c'est ce qui permet d'ajouter un champ plus tard. En production, on utilise une bibliothèque qui lit directement le schéma du contrat.

# Pièges classiques

> **Piège classique** : ranger un prix dans un nombre à virgule. **Copie fautive :** `"prix": 4.50`. **Diagnostic :** le flottant arrondit, et les totaux dérivent d'un centime. **Correction :** `"prix_centimes": 450`.

> **Piège n°2** : envoyer un long identifiant en nombre. **Copie fautive :** `"id": 1234567890123456789`. **Diagnostic :** le navigateur lit 1234567890123456800. **Correction :** des guillemets.

> **Piège n°3** : recopier la table dans l'API. **Copie fautive :** « Je renvoie toutes les colonnes, c'est plus simple. » **Diagnostic :** le mot de passe haché et la marge partent avec. **Correction :** choisir les champs un par un.

> **Piège n°4** : confondre absent et vide. **Copie fautive :** « `null`, `""` et rien du tout, c'est pareil. » **Diagnostic :** pour une mise à jour, l'un efface et l'autre ne touche à rien. **Correction :** l'écrire dans le contrat.

> **Piège n°5** : répondre 200 à une erreur. **Copie fautive :** `200 {"erreur": "stock"}`. **Diagnostic :** le client croit que la commande est passée. **Correction :** 409, avec un corps d'erreur.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Cinq fautes de JSON

**Difficulté : 1/5**

**Énoncé.** Trouvez les cinq fautes, puis réécrivez le document.

```text
{
  'nom': "tarte aux pommes",
  prix_centimes: 450,
  "en_stock": True,   // vérifié ce matin
  "allergenes": ["gluten", "lait",]
}
```

**Solution**

1. **`'nom'`** : JSON demande des guillemets doubles.
2. **`prix_centimes`** : un nom de champ prend toujours des guillemets.
3. **`True`** : la valeur s'écrit `true`.
4. **`// vérifié`** : les commentaires sont interdits.
5. **`"lait",]`** : pas de virgule après le dernier élément.

```json
{
  "nom": "tarte aux pommes",
  "prix_centimes": 450,
  "en_stock": true,
  "allergenes": ["gluten", "lait"]
}
```

## Exercice 2 — Le bon type

**Difficulté : 2/5**

**Énoncé.** Choisissez le type JSON et le nom de chaque champ :

1. un prix de 14,95 € ;
2. un numéro de téléphone ;
3. la date d'une commande ;
4. un code postal ;
5. une quantité ;
6. un commentaire facultatif.

**Solution**

| Donnée | Champ | Pourquoi |
|---|---|---|
| prix | `"prix_centimes": 1495` | un entier est exact |
| téléphone | `"telephone": "0561000000"` | le zéro du début compte |
| date | `"commande_le": "2026-03-02T08:30:00Z"` | un format sans ambiguïté, avec le fuseau |
| code postal | `"code_postal": "01000"` | on ne calcule pas avec |
| quantité | `"quantite": 3` | un entier |
| commentaire | absent, ou `"commentaire": "…"` | le contrat dit qu'il est facultatif |

**La méthode.** « Est-ce que je l'additionne ? » Si la réponse est non, c'est souvent du texte.

## Exercice 3 — Le poids d'une liste

**Difficulté : 2/5**

**Énoncé.** La liste des 500 produits occupe 110 octets par produit. Un téléphone reçoit 1,25 Mo par seconde.

1. Quel est le poids de la réponse ? En combien de temps arrive-t-elle ?
2. La boutique passe à 50 000 produits. Reprenez le calcul.
3. Proposez deux améliorations.

**Solution**

1. **55 ko, en 44 ms.** $500 \times 110 = 55\,000$ octets, et $55\,000/1\,250\,000 = 0{,}044$ s.
2. **5,5 Mo, en 4,4 s.** Cent fois plus de produits, cent fois plus de temps.
3. **Découper en pages :** `GET /produits?limite=50`, avec l'adresse de la page suivante dans la réponse. **Compresser :** les noms de champs se répètent, donc le texte se réduit beaucoup.

## Exercice 4 — Compatible ou rupture ?

**Difficulté : 3/5**

**Énoncé.** L'API est en version 1.2.0. Pour chaque modification, dites si les anciens clients continuent de marcher, puis donnez le nouveau numéro.

1. Ajouter `poids_g` dans la réponse.
2. Remplacer `prix_centimes` par `prix_euros`.
3. Ajouter un champ obligatoire `pays` dans la demande de commande.
4. Ajouter un champ facultatif `code_promo` dans la demande.
5. Corriger une faute dans la documentation.

**Solution**

1. **Compatible, 1.3.0.** Les clients ignorent le champ inconnu.
2. **Rupture, 2.0.0.** Le champ attendu disparaît.
3. **Rupture, 2.0.0.** Les anciens clients n'envoient pas `pays`.
4. **Compatible, 1.3.0.**
5. **Compatible, 1.2.1.**

**Une sortie en douceur pour la modification 2.** On ajoute `prix_euros` à côté de l'ancien champ, on prévient, puis on retire l'ancien à la version 2.

## Exercice 5 — Lire un contrat

**Difficulté : 3/5**

**Énoncé.** Reprenez le contrat du produit écrit plus haut.

1. La réponse `{"id": "12", "nom": "", "prix_centimes": 450}` est-elle conforme ?
2. Et `{"id": "12", "nom": "tarte", "prix_centimes": 450, "poids_g": 90}` ?
3. Que reçoit le client si le produit n'existe pas ?
4. Ajoutez au contrat un champ facultatif `poids_g`, entier et strictement positif.

**Solution**

1. **Non.** `minLength: 1` interdit un nom vide.
2. **Oui.** Un schéma accepte les champs en plus, sauf si l'on écrit `additionalProperties: false`.
3. **Un code 404.** Le contrat ne décrit pas encore le corps de cette erreur : c'est une amélioration à faire.
4. **Une ligne dans `properties`**, sans toucher à `required` :

```yaml
        poids_g: { type: integer, exclusiveMinimum: 0 }
```

## Exercice 6 — Le contrat vérifié à chaque modification

**Difficulté : 4/5**

**Énoncé.** On garde l'ancien schéma et le nouveau. Un programme doit bloquer la publication si une réponse casse les anciens clients.

1. Quelles trois différences doit-il chercher dans une réponse ?
2. Écrivez ce contrôle et essayez-le sur le passage de `prix_centimes` à `prix_euros`.
3. Quelle erreur ce programme ne peut-il pas voir ?

**Solution**

1. **Un champ retiré, un type changé, un champ requis devenu facultatif.**

```python run
OLD = {"id": ("texte", True), "nom": ("texte", True),
       "prix_centimes": ("entier", True)}
ADDED = {**OLD, "poids_g": ("entier", False)}
RENAMED = {"id": ("texte", True), "nom": ("texte", False),
           "prix_euros": ("nombre", True)}


def breaking_changes(old, new):
    """What an old client can no longer rely on in a response."""
    found = []
    for name, (kind, required) in old.items():
        if name not in new:
            found.append(f"{name} retiré")
        elif new[name][0] != kind:
            found.append(f"{name} change de type")
        elif required and not new[name][1]:
            found.append(f"{name} devient facultatif")
    return found


for label, new in (("ajout", ADDED), ("renommage", RENAMED)):
    found = breaking_changes(OLD, new)
    print(label, ":", "; ".join(found) or "compatible")
```

2. **Le renommage est bloqué**, avec deux raisons : `prix_centimes` retiré et `nom` facultatif.
3. **Un changement de sens.** Si `prix_centimes` contient soudain des euros, le type reste un entier. Seuls un test avec une vraie valeur et une relecture le révèlent.

## Exercice 7 — Dix centimes introuvables (exercice pivot : écriture binaire)

**Difficulté : 5/5**

**Énoncé.** Un programme additionne dix fois 0,10 € avec des flottants. Il obtient 0,9999999999999999.

**Rappel.** Le cours [binaire et hexadécimal](../../lycee/informatique-seconde/03-binaire-hexadecimal-encodage-caracteres.md) écrit un nombre avec des puissances de 2.

1. Écrivez 0,75 en binaire.
2. Démontrez que 0,1 n'a pas d'écriture binaire finie.
3. Pourquoi des centimes entiers règlent-ils le problème ? Quel montant peut-on ranger sans erreur ?
4. Trois amis partagent 10 €. Comment répartir les centimes ?

**Solution**

1. **0,11 en binaire**, car $0{,}75 = \dfrac{1}{2} + \dfrac{1}{4}$.

::: demonstration

**Données.** Un nombre a une écriture binaire finie s'il vaut $\dfrac{a}{2^k}$, avec $a$ et $k$ entiers positifs.

**On cherche.** Si $\dfrac{1}{10}$ peut s'écrire ainsi.

**Raisonnement.** Démonstration par l'absurde : on suppose que cette écriture existe.

:::: calcul Chercher la contradiction
- [3] Supposons $\dfrac{1}{10} = \dfrac{a}{2^k}$.
- [4] On multiplie par $10 \times 2^k$ : $2^k = 10\,a$.
- [4] Le nombre 5 divise $10\,a$, donc il divise $2^k$.
- [4] Or $2^k$ n'a que le facteur premier 2. C'est impossible.
- [1] Donc, pour tous les entiers $a$ et $k$ :

  $$\frac{1}{10} \ne \frac{a}{2^k}$$

::::

**Conclusion.** 0,1 n'a pas d'écriture binaire finie (nombre sans unité). La machine garde une valeur voisine, et les écarts s'ajoutent.

:::

2. **Le même argument** vaut pour toute fraction irréductible dont le dénominateur contient un facteur 5. Parmi les centimes de 0,01 à 0,99, seuls 0,25, 0,50 et 0,75 sont exacts.

![Droite graduée agrandie autour de un dixième : la valeur rangée est un peu à droite de la valeur exacte, et les dix additions finissent juste avant un](img/api-ex-flottant.svg)

**Sur le schéma.**

- **En haut.** La machine range 0,1 un tout petit peu trop haut.
- **En bas.** Chaque addition arrondit encore. Le total finit juste avant 1.
- **Interprétation.** L'écart est minuscule, mais le test « total égal à 1 » échoue.

3. **Un entier est exact jusqu'à $2^{53}$.** En centimes, cela fait environ 90 000 milliards d'euros. Cela suffit largement à la boutique.

4. **334, 333 et 333 centimes.** On divise : $1\,000 = 3 \times 333 + 1$. Le centime restant va au premier. La somme redonne exactement 10 €.

```python run
def split(cents, people):
    """Share cents so that the parts add up exactly."""
    share, left = divmod(cents, people)
    return [share + (1 if i < left else 0) for i in range(people)]


total = 0.0
for _ in range(10):
    total += 0.1
print("dix fois 0,1 :", repr(total), "| égal à 1 :", total == 1)
print("dix fois 10 centimes :", sum([10] * 10), "centimes")

exact = [c for c in range(1, 100)
         if (c / 100).as_integer_ratio()[1] <= 4]
print("centimes exacts :", exact)
print("partage :", split(1000, 3), "total", sum(split(1000, 3)))
for number in (2 ** 53, 2 ** 53 + 1, 1234567890123456789):
    print(number, "->", int(float(number)))
```

**Ce que cela représente.**

- **Données.** Un prix en euros $p$, et sa valeur $c = 100\,p$ en centimes.
- **Méthode.** On range $c$, un entier, et on divise à l'affichage : $p = c/100$.
- **Résultat.** Le calcul reste exact tant que $c \le 2^{53}$.
- **Interprétation.** L'unité écrite dans le nom du champ, `prix_centimes`, évite aussi de se tromper d'un facteur 100.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quoi sert un contrat d'API ?
2. Citez les six formes de valeurs JSON.
3. Renommer un champ d'une réponse, est-ce compatible ?
4. Pourquoi envoyer un long identifiant en texte ?
5. Un client renvoie deux fois la même commande après une coupure. Quel mécanisme évite le doublon, et quel cours l'explique ?

**Solution**

1. **À mettre les deux équipes d'accord, et à le vérifier automatiquement.** À revoir : [Une promesse entre deux programmes](#une-promesse-entre-deux-programmes).
2. **Texte, nombre, booléen, vide, liste, objet.** À revoir : [JSON, six formes et rien d'autre](#json-six-formes-et-rien-d-autre).
3. **Non, c'est une rupture.** À revoir : [Faire évoluer sans casser](#faire-evoluer-sans-casser).
4. **Au-delà de $2^{53}$, un flottant l'arrondit.** À revoir : [Un nombre JSON n'est pas toujours exact](#un-nombre-json-n-est-pas-toujours-exact).
5. **Une clé d'idempotence, jointe à la demande.** À revoir : [HTTP et API REST](../developpement-web/http-api-rest.md).

## L'essentiel

- Un contrat décrit les adresses, les champs, les types et les erreurs.
- On ajoute librement, on ne retire qu'avec une nouvelle version majeure.
- L'unité va dans le nom du champ.
- Un identifiant est du texte, un prix est un entier de centimes.
- Une erreur porte un code HTTP et un corps lisible par un programme.
- Deux résultats sur les nombres :
  - $\boldsymbol{N_{\max} = 2^{53}}$ pour les entiers toujours exacts
  - $\boldsymbol{\dfrac{1}{10} \ne \dfrac{a}{2^k}}$ : 0,1 est toujours arrondi
- Image mentale : la prise électrique. Sa forme est fixée par écrit, donc un appareil acheté ailleurs s'y branche.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Décrire une API | un fichier OpenAPI relu par les deux équipes | OpenAPI, le contrat |
| Ajouter une information | un champ facultatif, version mineure | Faire évoluer |
| Retirer un champ | annoncer, garder les deux, puis version majeure | Faire évoluer |
| Ranger de l'argent | des centimes entiers | Exercice 7 |
| Envoyer un long identifiant | du texte | Un nombre JSON |
| Renvoyer une longue liste | des pages, avec l'adresse de la suivante | Exercice 3 |
| Bloquer une rupture | comparer les deux schémas à chaque modification | Exercice 6 |

# Ressources et liens

## Sources du cours

- [RFC 8259, le format JSON](https://www.rfc-editor.org/rfc/rfc8259) : les six formes de valeurs et la limite des nombres.
- [RFC 9457, décrire une erreur d'API](https://www.rfc-editor.org/rfc/rfc9457) : les champs `type`, `title`, `status` et `detail`.
- [OpenAPI, spécification](https://spec.openapis.org/oas/latest.html) : la structure d'un contrat.
- [William Kahan, *Lecture Notes on the Status of IEEE Standard 754*, Berkeley, 1997](https://people.eecs.berkeley.edu/~wkahan/ieee754status/IEEE754.PDF) : les flottants de 64 bits.
- [Gestion sémantique de version](https://semver.org/lang/fr/) : majeur, mineur, correctif.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Comprendre JSON Schema](https://json-schema.org/understanding-json-schema/) : toutes les règles que l'on peut écrire sur un champ.
- [Python, limites de l'arithmétique à virgule flottante](https://docs.python.org/fr/3/tutorial/floatingpoint.html) : le cas de 0,1 expliqué pas à pas.
- [Vidéos : concevoir une API avec OpenAPI (YouTube)](https://www.youtube.com/results?search_query=openapi+swagger+contrat+api+cours)
