---
id: Timmy-INF-WEB-HAPI-001
titre: "HTTP et API REST : exposer le domaine sur le web"
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, web, http, api-rest, json, ddd]
ordre: 4
resume: La tablette de l'atelier et le serveur de la GMAO échangent des requêtes et des réponses HTTP, dont le corps est écrit en JSON. Ce cours définit les méthodes, les codes d'état et les ressources d'une API REST, puis construit cette API comme un adaptateur primaire qui appelle le service d'application RecordIntervention.
---

> **Fil rouge (développement web)** · **Référentiel : RFC (Request for Comments) 9110, HTTP (protocole de transfert hypertexte) Semantics, 2022 ; RFC 8259, JSON (notation objet issue de JavaScript), 2017** · **Vient de** : [HTML sémantique](html-semantique.md), [Accessibilité et RGAA (référentiel général d'amélioration de l'accessibilité)](accessibilite-rgaa.md), [L'architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) · **Sert à** : [Bases relationnelles et SQL (langage de requêtes structuré)](../bases-de-donnees/bases-relationnelles-sql.md), [Design patterns](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.01 : Élaborer et implémenter les spécifications fonctionnelles et non fonctionnelles à partir des exigences » ; ressource R3.01 « Développement web » (semestre 3)

# Ce que la méthode représente

## Le problème : la tablette et le serveur

Le technicien de l'atelier ouvre, sur sa tablette, la page « Bon de travail WO-2026-014 » écrite au cours [HTML sémantique](html-semantique.md). Il saisit 120 min dans le formulaire « Enregistrer une intervention » et appuie sur le bouton.

La règle du budget de 480 min ne vit pas dans la tablette. Elle vit dans l'agrégat `WorkOrder`, sur le serveur de la GMAO (gestion de maintenance assistée par ordinateur). Il faut donc un protocole : la tablette demande, le serveur répond.

Le formulaire du cours HTML envoie ses champs au format des formulaires, `minutes=120&comment=…`. Pour parler au serveur de la GMAO, un script de la page envoie le même contenu en JSON. C'est ce message JSON que ce cours étudie.

Ce protocole est **HTTP** (*HyperText Transfer Protocol*, protocole de transfert hypertexte). Le sens de chaque méthode et de chaque code, sa sémantique, est fixé par la **RFC 9110** de l'IETF (groupe de travail de l'ingénierie d'Internet), en 2022. Une RFC est un document de normalisation d'Internet.

## Client, serveur, requête, réponse

Un **client** est le programme qui envoie une demande : ici le navigateur de la tablette. Un **serveur** est le programme qui l'attend et y répond : ici l'application de la GMAO.

Une **requête** HTTP est le message du client. Elle contient quatre parties.

- **Méthode.** Le verbe de l'action : `GET` pour lire, `POST` pour créer, `PUT` pour remplacer, `DELETE` pour supprimer.
- **Chemin.** L'adresse de la ressource sur le serveur, par exemple `/api/work-orders/WO-2026-014`.
- **En-têtes.** Des paires nom-valeur qui décrivent le message, comme `Content-Type: application/json`.
- **Corps.** Les données envoyées, facultatives : vide pour un `GET`, un objet JSON pour un `POST`.

Une **réponse** HTTP est le message du serveur. Elle porte un **code d'état** à trois chiffres (201, 404…), des en-têtes et un corps. Le client lit d'abord le code, puis le corps.

```mermaid
flowchart TB
    T["Tablette<br/>client HTTP"] -->|"requête POST"| A["API web<br/>adaptateur primaire"]
    A -->|"appel"| S["RecordIntervention<br/>service d'application"]
    S -->|"add_intervention"| W["WorkOrder<br/>agrégat"]
    A -->|"réponse 201 ou 422"| T
```

**Sur le schéma.**

- **Tablette.** Le client envoie la requête et attend la réponse : il ne connaît ni le service ni l'agrégat.
- **API web.** L'API (interface de programmation) traduit la requête en appel du service, puis le résultat en réponse HTTP.
- **Service et agrégat.** Le service charge le bon ; l'agrégat accepte ou refuse l'intervention.
- **Interprétation.** HTTP ne transporte que des messages : la décision métier reste dans le domaine, au centre.

Les messages HTTP circulent en clair sur le réseau. **HTTPS** (HTTP sécurisé) est le même protocole, chiffré par TLS (sécurité de la couche de transport). Une API de production ne s'expose qu'en HTTPS.

::: facile
La tablette du technicien parle au serveur de l'atelier.
Elle utilise **HTTP** (protocole de transfert hypertexte).
La tablette envoie une **requête** : c'est une demande.
Le serveur renvoie une **réponse**.
La réponse porte un **code d'état** de 3 chiffres.
Le serveur garde la règle des minutes.
:::

## Une ressource, une URL

Une **ressource** est une chose du domaine que l'on peut nommer : un bon de travail, la liste de ses interventions. Une **URL** (*Uniform Resource Locator*, localisateur uniforme de ressource) est son adresse unique. Une **API** (*Application Programming Interface*, interface de programmation d'application) est l'ensemble des requêtes qu'un programme accepte.

Une API est **REST** (transfert d'état de représentation) quand elle suit le style décrit par Roy Fielding en 2000. Ses ressources sont nommées par des URL et manipulées par les méthodes HTTP standard.

Le serveur ne garde aucune **session** entre deux requêtes (il est dit *sans état*). Chaque requête porte tout ce qu'il faut pour être comprise, sans rien attendre de la précédente. La tablette redonne donc `WO-2026-014` dans chaque chemin. Le serveur garde bien l'état des bons, mais dans son dépôt, pas en mémoire de la conversation.

L'API de la GMAO a deux ressources : le bon, lu par `GET /api/work-orders/WO-2026-014`, et ses interventions, créées par `POST /api/work-orders/WO-2026-014/interventions`.

Le chemin est fait de **noms**, au pluriel, et jamais de verbes : on écrit `POST …/interventions`, pas `GET …/addIntervention`. Le verbe est déjà porté par la méthode.

## JSON, la langue commune

Le corps des messages est écrit en **JSON** (*JavaScript Object Notation*), défini par la **RFC 8259** (2017). JSON a quatre types simples : chaîne, nombre, booléen (`true`, `false`), `null`. Il a deux types composés : l'**objet** (paires nom-valeur entre accolades) et le **tableau** (liste entre crochets).

La réponse au `GET` du bon `WO-2026-014` est l'objet suivant.

```json
{"id": "WO-2026-014", "machine": "PRESSE-03", "budget_minutes": 480,
 "total_minutes": 360, "remaining_minutes": 120}
```

Ce texte est une **représentation** du bon : une copie de son état, pas le bon lui-même. Le « R » de REST vient de là.

# Les règles et les outils

## Règle 1 — Une requête a quatre parties, on les range dans un objet-valeur

Sur le réseau, une requête est un texte. La première ligne donne la méthode et le chemin ; les en-têtes suivent, une ligne chacun ; une ligne vide sépare le corps.

```text
POST /api/work-orders/WO-2026-014/interventions HTTP/1.1
Host: gmao.atelier.example
Content-Type: application/json

{"minutes": 120, "comment": "Joint de vérin changé"}
```

Dans l'adaptateur, on range ces quatre parties dans un **objet-valeur** immuable, au sens du cours [Entités, objets-valeurs et agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md). La réponse `Response` suit le même modèle, avec `status`, `headers` et `body`.

```python
from dataclasses import dataclass

HeaderList = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Request:
    method: str
    path: str
    headers: HeaderList = ()
    body: str = ""
```

Les en-têtes sont rangés dans un tuple de paires. Un dictionnaire se modifie, or un objet figé ne doit contenir que des valeurs qu'on ne peut pas changer. `Request` et `Response` appartiennent à l'infrastructure ; le domaine ne les importe jamais.

## Règle 2 — Choisir la méthode : sûre, idempotente ou non

Notons $s$ l'état du serveur et $r(s)$ l'état après une requête $r$. La RFC 9110 (sections 9.2.1 et 9.2.2) définit deux propriétés.

- **Méthode sûre.** Elle ne modifie pas l'état : $r(s) = s$. `GET` est sûre : lire un bon ne le change pas.
- **Méthode idempotente.** La répéter a le même effet qu'une fois : $r(r(s)) = r(s)$. `PUT` et `DELETE` le sont.

**Propriété.** Toute méthode sûre est idempotente. Démonstration directe :

:::: calcul Une méthode sûre est idempotente
- [3] Hypothèse : la méthode est sûre, donc pour tout état $x$ du serveur :

  $$r(x) = x$$

- [4] Cette égalité vaut pour **tout** état $x$. On peut donc la lire avec l'état particulier $x = r(s)$, celui que laisse une première requête.
- [2] On remplace $x$ par $r(s)$ dans l'hypothèse :

  $$r(r(s)) = r(s)$$

- [4] L'état $s$ étant quelconque, c'est exactement la définition d'une méthode idempotente.
- [1] Résultat : une méthode sûre vérifie $r(r(s)) = r(s)$, elle est idempotente.

::::

La réciproque est fausse : `PUT` est idempotente, mais pas sûre, puisqu'elle remplace la ressource.

| Méthode | Sens | Sûre | Idempotente |
|---|---|---|---|
| `GET` | lire une représentation | oui | oui |
| `POST` | traiter les données envoyées, ici créer une intervention | non | non |
| `PUT` | remplacer la ressource | non | oui |
| `DELETE` | supprimer la ressource | non | oui |

`POST` n'est pas idempotente. Partons d'un bon à 360 min et envoyons deux fois la même requête de 60 min.

**Ce que cela représente.**

- **Données.** État $s$ : total $T = 360$ min, budget $B = 480$ min ; requête $r$ : `POST` d'une durée $d = 60$ min.
- **Méthode.** Une fois : $T_1 = T + d = 360 + 60 = 420$ min. Deux fois : $T_2 = T_1 + d = T + 2d = 360 + 2 \times 60 = 480$ min. Les deux totaux restent $\leq B$ : le domaine accepte chaque fois.
- **Résultat.** $T_2 = 480 \neq T_1 = 420$, donc $r(r(s)) \neq r(s)$.
- **Interprétation.** Une tablette qui renvoie un `POST` après une coupure du Wi-Fi peut enregistrer l'intervention deux fois.

```python run
BUDGET_MIN = 480
START_TOTAL_MIN = 360
REQUEST_MIN = 60


def post_once(total: int) -> int:
    new_total = total + REQUEST_MIN
    if new_total > BUDGET_MIN:
        return total
    return new_total


once = post_once(START_TOTAL_MIN)
twice = post_once(once)
print(f"Après un POST : {once} min ; après deux POST : {twice} min")
print(f"POST idempotente ici : {once == twice}")
```

## Règle 3 — Le code d'état dit qui a raison

Le premier chiffre du code donne sa **classe** : $c = \lfloor n / 100 \rfloor$, où $n$ est le code et $\lfloor \; \rfloor$ la partie entière : $\lfloor 422 / 100 \rfloor = \lfloor 4{,}22 \rfloor = 4$.

La classe 2 dit « réussi », la classe 4 « le client s'est trompé », la classe 5 « le serveur a échoué ». Les classes 1 (information) et 3 (redirection) existent aussi ; l'API de la GMAO ne les emploie pas.

| Code | Nom (RFC 9110) | Quand la GMAO le renvoie |
|---|---|---|
| 200 | `OK` | `GET` d'un bon qui existe |
| 201 | `Created` | intervention enregistrée par `POST` |
| 204 | `No Content` | réussite sans corps, par exemple après un `DELETE` |
| 400 | `Bad Request` | corps illisible : JSON mal formé, `minutes` absent ou non entier |
| 404 | `Not Found` | bon inconnu, ou chemin sans route |
| 422 | `Unprocessable Content` | requête bien écrite, refusée par le domaine (540 > 480 min) |
| 500 | `Internal Server Error` | erreur imprévue du serveur |

La différence entre 400 et 422 est celle du DDD (conception pilotée par le domaine). Le 400 vient de l'adaptateur, qui ne sait pas lire le message. Le 422 vient du domaine, qui a lu le message et applique une règle de l'atelier.

Dans le code, chaque code devient une constante nommée, `HTTP_CREATED = 201` par exemple, et sa classe se calcule par `status // 100`.

::: facile
Le premier chiffre du code donne le sens de la réponse.
Le chiffre 2 veut dire : **réussi**.
Le chiffre 4 veut dire : le client a fait une erreur.
Le chiffre 5 veut dire : le serveur a eu un problème.
Le code 400 dit : le message est illisible.
Le code 422 dit : l'atelier refuse la demande.
:::

## Règle 4 — JSON se lit avec `json.loads` et s'écrit avec `json.dumps`

Le module [`json`](https://docs.python.org/fr/3/library/json.html) de la bibliothèque standard fait la traduction. `json.dumps` transforme un objet Python en texte JSON ; `json.loads` fait l'inverse, et lève `json.JSONDecodeError` sur un texte mal formé.

Un objet JSON devient un `dict`, un tableau une `list`, une chaîne une `str`, un nombre entier un `int` ; `true`, `false` et `null` deviennent `True`, `False` et `None`.

Par défaut, `json.dumps` remplace chaque caractère non ASCII (code américain normalisé pour l'échange d'information) par une séquence `\u…` : « é » devient `\u00e9`. On passe `ensure_ascii=False` pour garder les accents des commentaires du technicien, lisibles dans le corps.

```python
import json


def read_minutes(body: str) -> int:
    try:
        data = json.loads(body)
    except json.JSONDecodeError as error:
        raise ValueError("JSON mal formé") from error
    minutes = data.get("minutes") if isinstance(data, dict) else None
    if not isinstance(minutes, int) or isinstance(minutes, bool):
        raise ValueError("champ minutes absent ou non entier")
    return minutes
```

Le test `isinstance(minutes, bool)` a sa raison d'être. En Python, `True` est un `int` : sans ce test, `{"minutes": true}` passerait pour 1 min.

## Règle 5 — L'API est un adaptateur primaire : elle traduit, le domaine décide

L'API web est un **adaptateur primaire**, au sens du cours [L'architecture hexagonale](../conception-logicielle/architecture-hexagonale.md). Une **route** associe une méthode et un chemin à une fonction, le **gestionnaire** (*handler*). Chaque gestionnaire suit trois temps.

1. **Lire** la requête : chemin et corps ; une erreur de lecture donne 400.
2. **Appeler** le service d'application, jamais l'agrégat directement.
3. **Traduire** le résultat ou le refus en code d'état : 201, 404 ou 422.

```python
def post_intervention(service: RecordIntervention, order_id: str,
                      request: Request) -> Response:
    try:
        minutes = read_minutes(request.body)
    except ValueError as error:
        return error_response(HTTP_BAD_REQUEST, str(error))
    try:
        remaining = service(order_id, minutes)
    except KeyError:
        return error_response(HTTP_NOT_FOUND, f"bon {order_id} inconnu")
    except DomainError as refusal:
        return error_response(HTTP_UNPROCESSABLE, str(refusal))
    return json_response(HTTP_CREATED, {"remaining_minutes": remaining})
```

Ici, le service rend le reste en minutes, un entier, que la réponse JSON écrit tel quel. Les fonctions `error_response` et `json_response` fabriquent une `Response` dont le corps est un objet JSON.

Le **routeur** est un dictionnaire : sa clé est la paire (méthode, motif du chemin), sa valeur est le gestionnaire. Il parcourt ses routes et garde la première qui reconnaît la requête. Si aucune ne convient, il répond 404. L'exercice 3 l'écrit en entier.

Le motif du chemin est une **expression régulière** du module [`re`](https://docs.python.org/fr/3/library/re.html). Dans `/api/work-orders/([A-Z0-9-]+)`, les parenthèses capturent l'identifiant du bon (majuscules, chiffres, tirets) ; `re.fullmatch` exige que tout le chemin corresponde.

Pour un chemin connu appelé avec une méthode non prévue, la RFC 9110 prévoit le code 405 (*Method Not Allowed*) ; notre routeur simplifié répond 404.

::: facile
L'**API** (interface de programmation) est la porte d'entrée du serveur.
L'API fait 3 choses.
Elle lit la demande.
Elle appelle le service de l'atelier.
Elle traduit la décision en code de réponse.
L'atelier décide, l'API transmet.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    H["HTML sémantique<br/>formulaire"] --> C["CSS<br/>tablette 800 px"]
    C --> R["Accessibilité<br/>RGAA 4.1.2"]
    R --> P["HTTP et API REST<br/>adaptateur primaire"]
    X["Architecture hexagonale<br/>RecordIntervention"] --> P
    P --> Q["Bases relationnelles<br/>adaptateur secondaire"]
```

Les trois premiers cours du chapitre ont construit la page : sa structure en [HTML](html-semantique.md), sa mise en page en [CSS](css-mise-en-page.md), son [accessibilité](accessibilite-rgaa.md) pour un technicien ganté en pleine lumière.

Ce cours relie la page au domaine. Le formulaire envoie un `POST`. L'API appelle `RecordIntervention`, vu dans le cours sur [l'architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), et le dépôt garde le bon. Ce dépôt pourra devenir une base [SQL](../bases-de-donnees/bases-relationnelles-sql.md) sans toucher à l'API.

# Exemple travaillé

Le bon `WO-2026-014` (budget 480 min, interventions de 90, 150 et 120 min) reçoit trois échanges.

**Échange 1 — Lire le bon.** La tablette envoie `GET /api/work-orders/WO-2026-014`. Cette méthode sûre ne change pas le bon. Réponse 200 : total 360 min, reste 120 min.

**Échange 2 — Enregistrer 180 min.** La tablette envoie `POST …/interventions` avec `{"minutes": 180}`. Le corps est bien formé : pas de 400. Le service charge le bon, le domaine calcule $360 + 180 = 540$ min et lève `DomainError`. Réponse 422, le bon garde 360 min.

**Échange 3 — Enregistrer 120 min.** Même requête avec `{"minutes": 120}`. Le domaine calcule $360 + 120 = 480$ min, accepte, et le service enregistre. Réponse 201, avec `{"remaining_minutes": 0}`.

**Ce que cela représente.**

- **Données.** Budget $B = 480$ min ; total enregistré $T = 360$ min ; demandes de 180 puis 120 min.
- **Méthode.** Le domaine compare $T + d$ au budget $B$ : $360 + 180 = 540 > 480$ et $360 + 120 = 480 \leq 480$.
- **Résultat.** Codes 200, 422 puis 201 ; reste final $B - (T + d) = 480 - (360 + 120) = 0$ min.
- **Interprétation.** L'API n'a fait aucun calcul de minutes : elle a lu, appelé, traduit. Le refus de 180 min vient du domaine.

```python run
import json

BUDGET_MIN = 480
DONE_MIN = (90, 150, 120)
REQUESTS_MIN = (180, 120)
HTTP_OK = 200
HTTP_CREATED = 201
HTTP_UNPROCESSABLE = 422


class DomainError(Exception):
    pass


def add_minutes(total: int, minutes: int) -> int:
    """Domain rule: the new total may not exceed the budget."""
    new_total = total + minutes
    if new_total > BUDGET_MIN:
        raise DomainError(f"{new_total} min > {BUDGET_MIN} min")
    return new_total


total = sum(DONE_MIN)
remaining = BUDGET_MIN - total
print(f"GET -> {HTTP_OK} total {total} min, reste {remaining} min")
for minutes in REQUESTS_MIN:
    body = json.dumps({"minutes": minutes})
    try:
        total = add_minutes(total, minutes)
    except DomainError as refusal:
        print(f"POST {body} -> {HTTP_UNPROCESSABLE} ({refusal})")
        continue
    answer = json.dumps({"remaining_minutes": BUDGET_MIN - total})
    print(f"POST {body} -> {HTTP_CREATED} {answer}")
```

# Pièges classiques

> **Piège classique** : répondre 200 à tout, avec `{"error": "budget dépassé"}` dans le corps. Le client, les journaux et les outils de supervision lisent le code d'abord. Un script qui vérifie « code de classe 2 » croit que l'intervention est enregistrée.
>
> Moyen de détection : chaque ligne du tableau des codes a son test, qui vérifie le code et non seulement le corps.

> **Piège n°2** : mettre la règle du budget dans le gestionnaire HTTP. Un `if total + minutes > 480` dans `post_intervention` donne le bon code 422. Mais la règle existe alors à deux endroits : la ligne de commande ou un second écran l'oublieront.
>
> Moyen de détection : le gestionnaire ne contient aucune condition sur des minutes ; il n'attrape que `DomainError`.

> **Piège n°3** : renvoyer 500 pour un refus métier. Une `DomainError` non attrapée remonte jusqu'au serveur, qui répond « erreur interne ». Le technicien croit à une panne, alors que l'atelier a seulement refusé 180 min de trop.
>
> Moyen de détection : un refus prévu par le domaine donne 422 ; un 500 dans les journaux signale toujours un défaut à corriger.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Prévoir le code d'état de six échanges

Le bon `WO-2026-014` a un total de 360 min pour un budget de 480 min ; le bon `WO-2026-099` n'existe pas. Le gestionnaire du `POST` lit d'abord le corps, puis appelle le service.

| Échange | Requête | Corps |
|---|---|---|
| a | `GET /api/work-orders/WO-2026-014` | aucun |
| b | `POST /api/work-orders/WO-2026-014/interventions` | `{"minutes": 120}` |
| c | `POST /api/work-orders/WO-2026-014/interventions` | `{"minutes": 180}` |
| d | `GET /api/work-orders/WO-2026-099` | aucun |
| e | `POST /api/work-orders/WO-2026-014/interventions` | `{"minutes": "deux heures"}` |
| f | `POST /api/work-orders/WO-2026-099/interventions` | `{"minutes": 120}` |

1. Donnez le code d'état de chaque échange, chacun étant envoyé seul sur le bon à 360 min.
2. Comptez les réponses de chaque classe.

**Solution.**

Les codes sont : a 200, b 201, c 422, d 404, e 400, f 404. Deux réponses sont de classe 2 (réussite) et quatre de classe 4 (erreur du client). Aucune n'est de classe 5 : chaque cas est prévu.

::: demonstration

**Données.** Six requêtes ; total $T = 360$ min, budget $B = 480$ min ; `WO-2026-099` inconnu.

**On cherche.** Le code de chaque réponse, puis le nombre de réponses par classe.

**Raisonnement.** Raisonnement par disjonction de cas : le gestionnaire teste dans l'ordre la lecture du corps, l'existence du bon, puis la règle du domaine ; ces cas couvrent toutes les requêtes.

**Étape 1, les cas.** D'après la règle 5, une requête tombe dans le premier cas qui la concerne.

:::: calcul Code de chaque échange
- [3] Cas 1, corps illisible : le gestionnaire répond 400 avant tout appel du service.
- [3] Cas 2, bon inconnu : le dépôt lève `KeyError`, le gestionnaire répond 404.
- [3] Cas 3, refus du domaine si $T + d > B$ : 422. Cas 4, sinon : 201 pour un `POST`, 200 pour un `GET`.
- [3] Échange a : `GET` d'un bon connu, cas 4, code 200. Échange d : `GET` d'un bon inconnu, cas 2, code 404.
- [4] Un `GET` n'a pas de corps : le cas 1 ne le concerne pas.
- [3] Échange b : $360 + 120 = 480 \leq 480$, cas 4, code 201.
- [4] L'égalité $T + d = B$ est permise : le domaine ne refuse que si $T + d > B$, au sens strict.
- [3] Échange c : $360 + 180 = 540 > 480$, cas 3, code 422.
- [3] Échange e : `"deux heures"` est une chaîne JSON, pas un entier, cas 1, code 400.
- [4] Le corps de l'échange e est du JSON bien formé : c'est le contrôle `isinstance(minutes, int)` de `read_minutes` qui le refuse.
- [3] Échange f : corps lisible, bon inconnu, cas 2, code 404.
- [2] Codes : 200, 201, 422, 404, 400, 404.
- [1] Résultat : classe 2, deux réponses ; classe 4, quatre réponses ; $2 + 4 = 6$ échanges.

::::

**Étape 2, les classes.** D'après la règle 3, la classe est $c = \lfloor n / 100 \rfloor$. Or $\lfloor 200 / 100 \rfloor = \lfloor 201 / 100 \rfloor = 2$, et les quatre autres codes sont entre 400 et 499, donc de classe 4.

**Conclusion.** Les codes sont 200, 201, 422, 404, 400 et 404 : 2 réponses de classe 2 et 4 de classe 4.

:::

```python run
import json
from collections import Counter

BUDGET_MIN = 480
KNOWN_TOTALS_MIN = {"WO-2026-014": 360}
STATUS_CLASS_SIZE = 100
SUCCESS_CLASS = 2
CLIENT_ERROR_CLASS = 4
HTTP_OK = 200
HTTP_CREATED = 201
HTTP_BAD_REQUEST = 400
HTTP_NOT_FOUND = 404
HTTP_UNPROCESSABLE = 422
EXCHANGES = {
    "a": ("GET", "WO-2026-014", ""),
    "b": ("POST", "WO-2026-014", '{"minutes": 120}'),
    "c": ("POST", "WO-2026-014", '{"minutes": 180}'),
    "d": ("GET", "WO-2026-099", ""),
    "e": ("POST", "WO-2026-014", '{"minutes": "deux heures"}'),
    "f": ("POST", "WO-2026-099", '{"minutes": 120}'),
}


def expected_status(method: str, order_id: str, body: str) -> int:
    minutes = 0
    if method == "POST":
        minutes = json.loads(body).get("minutes")
        if not isinstance(minutes, int) or isinstance(minutes, bool):
            return HTTP_BAD_REQUEST
    if order_id not in KNOWN_TOTALS_MIN:
        return HTTP_NOT_FOUND
    if method == "GET":
        return HTTP_OK
    if KNOWN_TOTALS_MIN[order_id] + minutes > BUDGET_MIN:
        return HTTP_UNPROCESSABLE
    return HTTP_CREATED


codes = {name: expected_status(*exchange)
         for name, exchange in EXCHANGES.items()}
listing = ", ".join(f"{name} {code}" for name, code in codes.items())
print(f"Codes : {listing}")
classes = Counter(code // STATUS_CLASS_SIZE for code in codes.values())
print(f"Classe 2 : {classes[SUCCESS_CLASS]} ; "
      f"classe 4 : {classes[CLIENT_ERROR_CLASS]}")
```

## Exercice 2 — Écrire et relire le corps JSON d'un `POST`

Le technicien enregistre 120 min avec le commentaire « Joint de vérin changé ». L'en-tête `Content-Length` d'une requête donne la longueur du corps en **octets**, dans l'encodage `UTF-8`.

1. Écrivez le corps avec `json.dumps(…, ensure_ascii=False)` et comptez ses caractères.
2. Calculez la valeur de `Content-Length`, sachant que « é » occupe 2 octets en `UTF-8` et que chaque caractère ASCII en occupe 1.
3. Relisez le corps avec `json.loads` et vérifiez qu'on retrouve l'objet de départ.

**Solution.**

Le corps est `{"minutes": 120, "comment": "Joint de vérin changé"}`. Il compte 52 caractères, dont 2 « é », donc 54 octets : `Content-Length: 54`. La relecture redonne le même dictionnaire.

::: demonstration

**Données.** Objet $\{\texttt{minutes} : 120,\ \texttt{comment} : \text{« Joint de vérin changé »}\}$ ; « é » vaut 2 octets, un caractère ASCII 1 octet.

**On cherche.** Le nombre $N$ de caractères du corps et le nombre $L$ d'octets.

**Raisonnement.** Démonstration directe : on compte les caractères morceau par morceau, puis on ajoute un octet par « é ».

**Étape 1, les caractères.** On découpe le texte produit par `json.dumps`, avec son séparateur par défaut `", "` entre deux paires et `": "` entre un nom et sa valeur.

:::: calcul Longueur du corps
- [4] `{` vaut 1 caractère ; `"minutes"` vaut $7 + 2 = 9$ caractères avec ses guillemets ; `": "` vaut 2 ; `120` vaut 3.
- [3] Première paire et accolade : $1 + 9 + 2 + 3 = 15$ caractères.
- [4] Le séparateur `", "` vaut 2 ; `"comment"` vaut $7 + 2 = 9$ ; `": "` vaut 2.
- [4] Le commentaire « Joint de vérin changé » a $5 + 1 + 2 + 1 + 5 + 1 + 6 = 21$ caractères, soit $21 + 2 = 23$ avec ses guillemets.
- [3] Seconde paire et accolade fermante : $2 + 9 + 2 + 23 + 1 = 37$ caractères.
- [2] Total : $N = 15 + 37 = 52$ caractères.
- [3] Notons $e$ le nombre de « é » : $e = 2$. Les $N - e = 52 - 2 = 50$ caractères ASCII valent 1 octet chacun, les $e$ « é » valent 2 octets chacun.
- [2] Donc $L = (N - e) \times 1 + e \times 2 = N + e$.
- [1] Résultat : $L = 52 + 2 = 54$ octets.

::::

**Étape 2, la relecture.** D'après la règle 4, l'objet JSON redevient un `dict`, le nombre un `int` et la chaîne une `str`. Donc `json.loads(json.dumps(objet))` redonne un dictionnaire égal à l'objet de départ.

**Conclusion.** Le corps fait 52 caractères et 54 octets : l'en-tête vaut `Content-Length: 54`, et la relecture redonne l'objet de départ.

:::

```python run
import json

MINUTES = 120
COMMENT = "Joint de vérin changé"
ENCODING = "utf-8"

payload = {"minutes": MINUTES, "comment": COMMENT}
body = json.dumps(payload, ensure_ascii=False)
escaped = json.dumps(payload)
print(f"Corps : {body}")
print(f"Caractères : {len(body)} ; octets : {len(body.encode(ENCODING))}")
print(f"Sans ensure_ascii=False : {len(escaped)} caractères")
print(f"Relecture identique : {json.loads(body) == payload}")
```

## Exercice 3 — Un routeur en mémoire et ses tests (exercice pivot : API REST de la GMAO)

On assemble l'API de bout en bout, sans réseau, et on la teste comme au cours [Tests d'abord](../conception-logicielle/tests-d-abord.md). Les pièces sont : domaine (`Duration`, `WorkOrder`), service d'application (`RecordIntervention`), dépôt en mémoire, et un routeur en dictionnaire qui reçoit une `Request` et rend une `Response`.

1. Écrivez le routeur, qui répond à `GET /api/work-orders/<id>` et à `POST /api/work-orders/<id>/interventions`.
2. Écrivez trois tests : 120 min sur `WO-2026-014` donne 201 et un reste de 0 min ; 180 min donne 422 et le bon garde 360 min ; un bon inconnu donne 404.
3. Démontrez que la réponse 201 n'est rendue que si le bon enregistré respecte son budget.

**Solution.**

Les trois tests passent. Le gestionnaire du `POST` ne rend 201 qu'après le retour normal du service, donc après `add_intervention` et `save`. Or `add_intervention` lève `DomainError` dès que $T + d > B$.

::: demonstration

**Données.** Budget $B = 480$ min ; total $T = 360$ min ; demandes de 120 et 180 min ; bon inconnu `WO-2026-099`.

**On cherche.** Les trois codes, et la preuve que 201 implique $T' \leq B$, où $T'$ est le total enregistré.

**Raisonnement.** Démonstration par contraposée : pour « si la réponse est 201, alors $T + d \leq B$ », on démontre « si $T + d > B$, alors la réponse n'est pas 201 ».

**Étape 1, le chemin du 201.** Dans `_post_intervention`, l'instruction qui rend 201 est la dernière. On l'atteint seulement si `read_minutes` et l'appel du service n'ont levé aucune exception. Le service a alors ajouté la durée $d$ et enregistré le bon par `save`, donc $T' = T + d$.

**Étape 2, la contraposée.** Supposons $T + d > B$. Le service appelle `add_intervention`, qui teste cette inégalité et lève `DomainError` avant l'ajout. Le gestionnaire l'attrape et rend 422 : la dernière instruction n'est pas atteinte, donc la réponse n'est pas 201.

**Étape 3, le total enregistré.** Par contraposée, une réponse 201 donne $T + d \leq B$. Or, d'après l'étape 1, $T' = T + d$ ; ainsi $T' \leq B$.

**Étape 4, les demandes de l'énoncé.** On applique ce résultat aux trois tests.

:::: calcul Les trois réponses
- [4] La condition de refus du domaine est $T + d > B$, testée avant tout ajout et avant `save`.
- [3] Demande de 120 min : $T + d = 360 + 120 = 480 \leq 480$, pas de refus, réponse 201 et reste $B - (T + d) = 480 - 480 = 0$ min.
- [3] Demande de 180 min : $T + d = 360 + 180 = 540 > 480$, `DomainError`, réponse 422 ; le bon garde $T = 360$ min, soit un reste $B - T = 120$ min.
- [4] Bon `WO-2026-099` : le dépôt lève `KeyError` avant tout calcul de minutes, le gestionnaire rend 404.
- [1] Résultat : codes 201, 422 et 404 ; restes enregistrés 0 min et 120 min.

::::

**Conclusion.** Par contraposée, une réponse 201 garantit $T' \leq 480$ min ; les tests obtiennent 201 (reste 0 min), 422 (le bon garde 360 min) et 404.

:::

```python run
import json
import re
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol

BUDGET_MIN = 480
DONE_MIN = (90, 150, 120)
FITTING_MIN = 120
OVERRUN_MIN = 180
ORDER_ID = "WO-2026-014"
UNKNOWN_ID = "WO-2026-099"
HTTP_OK = 200
HTTP_CREATED = 201
HTTP_BAD_REQUEST = 400
HTTP_NOT_FOUND = 404
HTTP_UNPROCESSABLE = 422
MACHINE = "PRESSE-03"
INTERVENTIONS_URL = "/api/work-orders/{}/interventions"
ORDER_PATH = r"/api/work-orders/([A-Z0-9-]+)"


class DomainError(Exception):
    pass


@dataclass(frozen=True)
class Duration:
    minutes: int

    def __post_init__(self) -> None:
        if self.minutes <= 0:
            raise DomainError("une durée doit être positive")


@dataclass
class WorkOrder:
    order_id: str
    machine: str
    budget: Duration
    interventions: list[Duration] = field(default_factory=list)

    def total(self) -> int:
        return sum(duration.minutes for duration in self.interventions)

    def remaining(self) -> int:
        return self.budget.minutes - self.total()

    def add_intervention(self, duration: Duration) -> None:
        new_total = self.total() + duration.minutes
        if new_total > self.budget.minutes:
            raise DomainError(f"{new_total} min > "
                              f"{self.budget.minutes} min")
        self.interventions.append(duration)


class WorkOrderRepository(Protocol):
    def get(self, order_id: str) -> WorkOrder: ...

    def save(self, order: WorkOrder) -> None: ...


class RecordIntervention:
    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository

    def __call__(self, order_id: str, minutes: int) -> int:
        order = self._repository.get(order_id)
        order.add_intervention(Duration(minutes))
        self._repository.save(order)
        return order.remaining()


class InMemoryWorkOrderRepository:
    def __init__(self) -> None:
        self._orders: dict[str, WorkOrder] = {}

    def get(self, order_id: str) -> WorkOrder:
        return self._orders[order_id]

    def save(self, order: WorkOrder) -> None:
        self._orders[order.order_id] = order


HeaderList = tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class Request:
    method: str
    path: str
    headers: HeaderList = ()
    body: str = ""


@dataclass(frozen=True)
class Response:
    status: int
    headers: HeaderList
    body: str


def read_minutes(body: str) -> int:
    try:
        data = json.loads(body)
    except json.JSONDecodeError as error:
        raise ValueError("JSON mal formé") from error
    minutes = data.get("minutes") if isinstance(data, dict) else None
    if not isinstance(minutes, int) or isinstance(minutes, bool):
        raise ValueError("champ minutes absent ou non entier")
    return minutes


JSON_HEADERS: HeaderList = (("Content-Type", "application/json"),)


def json_response(status: int, data: dict) -> Response:
    body = json.dumps(data, ensure_ascii=False)
    return Response(status, JSON_HEADERS, body)


class WorkOrderApi:
    def __init__(self, repository: WorkOrderRepository) -> None:
        self._repository = repository
        self._record = RecordIntervention(repository)
        self._routes: dict[tuple[str, str], Callable] = {
            ("GET", ORDER_PATH): self._get_order,
            ("POST", ORDER_PATH + "/interventions"):
                self._post_intervention,
        }

    def handle(self, request: Request) -> Response:
        for (method, pattern), handler in self._routes.items():
            match = re.fullmatch(pattern, request.path)
            if match and method == request.method:
                return handler(match.group(1), request)
        return json_response(HTTP_NOT_FOUND, {"error": "route inconnue"})

    def _get_order(self, order_id: str, request: Request) -> Response:
        try:
            order = self._repository.get(order_id)
        except KeyError:
            return json_response(HTTP_NOT_FOUND, {"error": "bon inconnu"})
        return json_response(HTTP_OK, {
            "id": order.order_id, "machine": order.machine,
            "budget_minutes": order.budget.minutes,
            "total_minutes": order.total(),
            "remaining_minutes": order.remaining()})

    def _post_intervention(self, order_id: str,
                           request: Request) -> Response:
        try:
            minutes = read_minutes(request.body)
        except ValueError as error:
            return json_response(HTTP_BAD_REQUEST, {"error": str(error)})
        try:
            remaining = self._record(order_id, minutes)
        except KeyError:
            return json_response(HTTP_NOT_FOUND, {"error": "bon inconnu"})
        except DomainError as refusal:
            return json_response(HTTP_UNPROCESSABLE,
                                 {"error": str(refusal)})
        return json_response(HTTP_CREATED,
                             {"remaining_minutes": remaining})


def arrange() -> tuple[InMemoryWorkOrderRepository, WorkOrderApi]:
    repository = InMemoryWorkOrderRepository()
    done = [Duration(minutes) for minutes in DONE_MIN]
    order = WorkOrder(ORDER_ID, MACHINE, Duration(BUDGET_MIN), done)
    repository.save(order)
    return repository, WorkOrderApi(repository)


def post(api: WorkOrderApi, order_id: str, minutes: int) -> Response:
    body = json.dumps({"minutes": minutes})
    path = INTERVENTIONS_URL.format(order_id)
    return api.handle(Request("POST", path, JSON_HEADERS, body))


def test_created_within_budget() -> None:
    _, api = arrange()
    response = post(api, ORDER_ID, FITTING_MIN)
    assert response.status == HTTP_CREATED
    assert json.loads(response.body) == {"remaining_minutes": 0}
    print(f"120 min : {response.status} {response.body}")


def test_unprocessable_when_budget_overrun() -> None:
    repository, api = arrange()
    response = post(api, ORDER_ID, OVERRUN_MIN)
    assert response.status == HTTP_UNPROCESSABLE
    assert repository.get(ORDER_ID).total() == sum(DONE_MIN)
    print(f"180 min : {response.status} {response.body}")


def test_not_found_for_unknown_order() -> None:
    _, api = arrange()
    response = post(api, UNKNOWN_ID, FITTING_MIN)
    assert response.status == HTTP_NOT_FOUND
    print(f"{UNKNOWN_ID} : {response.status} {response.body}")


TESTS = [test_created_within_budget,
         test_unprocessable_when_budget_overrun,
         test_not_found_for_unknown_order]
for test in TESTS:
    test()
_, demo_api = arrange()
reading = demo_api.handle(Request("GET", f"/api/work-orders/{ORDER_ID}"))
print(f"GET {ORDER_ID} : {reading.status} {reading.body}")
print(f"{len(TESTS)} tests réussis")
```

# Ce qu'il faut retenir

- HTTP échange des requêtes (méthode, chemin, en-têtes, corps) et des réponses (code d'état, en-têtes, corps) entre un client et un serveur ; la RFC 9110 en fixe le sens.
- Une méthode sûre ne modifie pas l'état ; une méthode idempotente a le même effet répétée qu'une fois. `GET` est sûre ; `PUT` et `DELETE` sont idempotentes ; `POST` n'est ni l'une ni l'autre.
  - $\boldsymbol{r(s) = s}$ (sûre) ; $\boldsymbol{r(r(s)) = r(s)}$ (idempotente)
- Le code d'état dit qui a raison : 2xx réussite, 4xx erreur du client, 5xx erreur du serveur. 400 : message illisible ; 422 : message lu, refusé par le domaine.
- Une API REST nomme des ressources par des URL faites de noms ; le verbe est porté par la méthode. Le corps est en JSON (RFC 8259), lu par `json.loads` et écrit par `json.dumps`.
- L'API est un adaptateur primaire : elle lit, appelle le service d'application, traduit. La règle métier reste dans l'agrégat.
- En production, l'API ne s'expose qu'en HTTPS.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle | Section |
|---|---|---|
| Représenter une requête dans l'adaptateur | objet-valeur `Request` figé | Règle 1 |
| Choisir la méthode | lire : `GET` ; créer : `POST` ; remplacer : `PUT` | Règle 2 |
| Savoir si répéter une requête est sans risque | idempotente : $r(r(s)) = r(s)$ | Règle 2 |
| Choisir le code d'état | 200, 201, 204, 400, 404, 422, 500 | Règle 3, exercice 1 |
| Lire et écrire le corps | `json.loads`, `json.dumps(…, ensure_ascii=False)` | Règle 4, exercice 2 |
| Calculer `Content-Length` | octets en `UTF-8`, pas caractères | Exercice 2 |
| Brancher l'API sur le domaine | gestionnaire : lire, appeler le service, traduire | Règle 5 |
| Tester l'API sans réseau | routeur en dictionnaire et fonctions `test_…` | Exercice 3 |

# Ressources et liens

- [RFC 9110, *HTTP Semantics* (IETF, 2022)](https://www.rfc-editor.org/rfc/rfc9110)
- [RFC 8259, *The JavaScript Object Notation (JSON) Data Interchange Format* (IETF, 2017)](https://www.rfc-editor.org/rfc/rfc8259)
- [MDN (documentation web de Mozilla), codes de statut de réponse HTTP](https://developer.mozilla.org/fr/docs/Web/HTTP/Reference/Status)
- [Roy Fielding, thèse, chapitre 5 : *Representational State Transfer* (2000)](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [Martin Fowler, *Richardson Maturity Model* (2010)](https://martinfowler.com/articles/richardsonMaturityModel.html)
- [Alistair Cockburn, *Hexagonal Architecture* (2005)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Eric Evans, *DDD Reference* (Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
- [Documentation Python : `json`, encodeur et décodeur JSON](https://docs.python.org/fr/3/library/json.html)
- [Documentation Python : `dataclasses`, instances figées](https://docs.python.org/fr/3/library/dataclasses.html)
