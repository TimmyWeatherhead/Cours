---
id: Timmy-INF-WEB-HAPI-001
titre: "HTTP et API REST : exposer le domaine sur le web"
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, web, http, api-rest, json, ddd]
metiers: [Automatisme, Développement avec l'IA]
ordre: 4
resume: Quand on appuie sur « Enregistrer », la tablette envoie une demande à un ordinateur distant, qui répond par un code et un court message. Ce cours apprend à lire et à écrire ces échanges, à choisir le bon code de réponse, à renvoyer une demande sans créer de doublon, et à garder les règles de l'atelier à un seul endroit.
---

> **Fil rouge Développement web** · **Vient de** : [structurer une page web](html-semantique.md), [accessibilité](accessibilite-rgaa.md), [architecture hexagonale](../conception-logicielle/architecture-hexagonale.md) · **Sert à** : [bases relationnelles](../bases-de-donnees/bases-relationnelles-sql.md), [patrons de conception](../design-patterns/design-patterns.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.01 : Élaborer et implémenter les spécifications fonctionnelles et non fonctionnelles à partir des exigences » ; ressource R3.01 « Développement web » (semestre 3)

**À la fin de ce cours, vous saurez :**

- choisir une méthode et une adresse (exercices 1 et 2) ;
- prévoir le code d'une réponse (exercice 3) ;
- écrire et mesurer un message JSON (exercice 4) ;
- répéter une demande sans doublon ni surcharge (exercices 5 et 6) ;
- assembler et tester une API (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : la tablette et le serveur

Le technicien de l'atelier ouvre, sur sa tablette, la page « Bon de travail WO-2026-014 » écrite au cours [HTML sémantique](html-semantique.md). Il saisit 120 min dans le formulaire « Enregistrer une intervention » et appuie sur le bouton.

La règle du budget de 480 min ne vit pas dans la tablette. Elle vit dans l'agrégat `WorkOrder`, sur le serveur de la GMAO (gestion de maintenance assistée par ordinateur). Il faut donc un protocole : la tablette demande, le serveur répond.

Le formulaire du cours HTML envoie ses champs au format des formulaires, `minutes=120&comment=…`. Pour parler au serveur de la GMAO, un script de la page envoie le même contenu en JSON. C'est ce message JSON que ce cours étudie.

Ce protocole est **HTTP** (*HyperText Transfer Protocol*, protocole de transfert hypertexte). Le sens de chaque méthode et de chaque code, sa sémantique, est fixé par la **RFC 9110** de l'IETF (groupe de travail de l'ingénierie d'Internet), en 2022. Une RFC est un document de normalisation d'Internet.

::: facile
Le technicien appuie sur un bouton.
La tablette demande à un autre ordinateur.
Cet ordinateur répond oui ou non.
:::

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

::: facile
Chaque bon a son adresse, comme une maison.
L'adresse dit quoi.
La méthode dit quoi en faire.
:::

## JSON, la langue commune

Le corps des messages est écrit en **JSON** (*JavaScript Object Notation*), défini par la **RFC 8259** (2017). JSON a quatre types simples : chaîne, nombre, booléen (`true`, `false`), `null`. Il a deux types composés : l'**objet** (paires nom-valeur entre accolades) et le **tableau** (liste entre crochets).

La réponse au `GET` du bon `WO-2026-014` est l'objet suivant.

```json
{"id": "WO-2026-014", "machine": "PRESSE-03", "budget_minutes": 480,
 "total_minutes": 360, "remaining_minutes": 120}
```

Ce texte est une **représentation** du bon : une copie de son état, pas le bon lui-même. Le « R » de REST vient de là.

::: facile
Le message est un petit texte bien rangé.
Chaque donnée a un nom et une valeur.
Par exemple : `"minutes": 120`.
:::

# Les règles et les outils

## Règle 1 : Une requête a quatre parties, on les range dans un objet-valeur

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

::: facile
Une demande a 4 parties.
Le verbe, l'adresse, les étiquettes et le contenu.
C'est comme une lettre dans son enveloppe.
:::

## Règle 2 : Choisir la méthode : sûre, idempotente ou non

Notons $s$ l'état du serveur et $r(s)$ l'état après une requête $r$. La RFC 9110 (sections 9.2.1 et 9.2.2) définit deux propriétés.

- **Méthode sûre.** Elle ne modifie pas l'état : $r(s) = s$. `GET` est sûre : lire un bon ne le change pas.
- **Méthode idempotente.** La répéter a le même effet qu'une fois : $r(r(s)) = r(s)$. `PUT` et `DELETE` le sont.

Une méthode sûre est toujours idempotente. La preuve tient en une ligne.

::: demonstration Une méthode sûre est idempotente

**Données.** Une requête $r$ sûre : pour tout état $x$ du serveur, $r(x) = x$.

**On cherche.** Une preuve que $r(r(s)) = r(s)$ pour tout état $s$.

**Raisonnement.** Démonstration directe : on applique l'hypothèse à un état bien choisi.

:::: calcul Choisir le bon état
- [3] L'hypothèse vaut pour tout état $x$ : $r(x) = x$.
- [4] On la lit avec $x = r(s)$, l'état que laisse une première requête.
- [1] On obtient :

  $$r(r(s)) = r(s)$$

::::

**Conclusion.** Une requête qui ne change rien peut être répétée autant de fois qu'on veut.

**Source.** [Massachusetts Institute of Technology (MIT), *Mathematics for Computer Science* (Lehman, Leighton, Meyer, 2018)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : démonstrations et propriétés vraies pour tout élément. Les deux définitions viennent de la RFC 9110.

:::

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

::: facile
Lire 2 fois laisse tout en place.
Remplacer 2 fois donne le même résultat.
Ajouter 2 fois ajoute 2 choses.
:::

## Règle 3 : Le code d'état dit qui a raison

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

## Règle 4 : JSON se lit avec `json.loads` et s'écrit avec `json.dumps`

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

::: facile
`dumps` écrit le message.
`loads` lit le message.
Un message mal écrit donne le code 400.
:::

## Règle 5 : L'API est un adaptateur primaire : elle traduit, le domaine décide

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

Le **routeur** est un dictionnaire : sa clé est la paire (méthode, motif du chemin), sa valeur est le gestionnaire. Il parcourt ses routes et garde la première qui reconnaît la requête. Si aucune ne convient, il répond 404. L'exercice 7 l'écrit en entier.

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

**Échange 1, lire le bon.** La tablette envoie `GET /api/work-orders/WO-2026-014`. Cette méthode sûre ne change pas le bon. Réponse 200 : total 360 min, reste 120 min.

**Échange 2, enregistrer 180 min.** La tablette envoie `POST …/interventions` avec `{"minutes": 180}`. Le corps est bien formé : pas de 400. Le service charge le bon, le domaine calcule $360 + 180 = 540$ min et lève `DomainError`. Réponse 422, le bon garde 360 min.

**Échange 3, enregistrer 120 min.** Même requête avec `{"minutes": 120}`. Le domaine calcule $360 + 120 = 480$ min, accepte, et le service enregistre. Réponse 201, avec `{"remaining_minutes": 0}`.

![Les échanges 2 et 3 entre la tablette, l'API, le service et le bon : 180 minutes sont refusées par le bon et donnent 422, 120 minutes sont acceptées et donnent 201](img/hap-echange.svg)

**Sur le schéma.**

- **Vers la droite.** La demande traverse l'API et le service sans être jugée.
- **Colonne de droite.** Le bon compare au budget : lui seul dit oui ou non.
- **Interprétation.** Vers la gauche, l'API change la décision en code : 422 ou 201.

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

> **Piège classique** : répondre 200 à tout. **Copie fautive :** code 200, avec `{"error": "budget dépassé"}` dans le corps. **Diagnostic :** la tablette et les journaux lisent d'abord le code ; ils croient l'intervention enregistrée. **Correction :** 422 pour ce refus, et un test par code (exercice 3).

> **Piège n°2** : copier la règle du budget dans l'API. **Copie fautive :** `if total + minutes > 480` dans le gestionnaire. **Diagnostic :** la règle existe à deux endroits ; un second écran l'oubliera. **Correction :** le gestionnaire attrape `DomainError`, sans jamais comparer des minutes.

> **Piège n°3** : renvoyer 500 pour un refus de l'atelier. **Copie fautive :** laisser `DomainError` remonter jusqu'au serveur. **Diagnostic :** le technicien croit à une panne, alors que 180 min dépassent le budget. **Correction :** 422 pour un refus prévu ; un 500 signale toujours un défaut à corriger.

> **Piège n°4** : renvoyer un `POST` sans précaution. **Copie fautive :** « pas de réponse ? on renvoie. » **Diagnostic :** la première demande est peut-être arrivée ; seule la réponse s'est perdue. L'intervention compte alors deux fois. **Correction :** joindre un numéro unique à la demande (exercice 5).

> **Piège n°5** : confondre caractères et octets. **Copie fautive :** « 52 caractères, donc `Content-Length: 52`. » **Diagnostic :** chaque « é » occupe 2 octets ; le serveur lirait un corps coupé. **Correction :** compter après l'encodage, avec `len(body.encode("utf-8"))` (exercice 4).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le comptoir de la bibliothèque

**Difficulté : 1/5**

**Énoncé.** Une bibliothèque a une API. Pour chaque action, donnez la méthode, puis dites si l'on peut répéter la demande sans risque.

1. Lire la fiche du livre 42.
2. Ajouter un avis sur le livre 42.
3. Remplacer son adresse par une nouvelle, écrite en entier.
4. Supprimer sa réservation n° 7.

**Solution**

| Action | Méthode | Répéter sans risque ? |
|---|---|---|
| lire la fiche | `GET` | oui : lire ne change rien |
| ajouter un avis | `POST` | non : deux demandes, deux avis |
| remplacer l'adresse | `PUT` | oui : la même adresse, écrite deux fois |
| supprimer la réservation | `DELETE` | oui : elle est déjà supprimée |

**La méthode.** Imaginez que vous appuyez deux fois sur le bouton. Si le résultat final est le même qu'avec un seul appui, la demande est idempotente.

## Exercice 2 — De bonnes adresses

**Difficulté : 2/5**

**Énoncé.** Un stagiaire propose ces cinq requêtes pour une API de recettes de cuisine.

| Requête proposée | Ce qu'elle fait |
|---|---|
| `GET /getAllRecipes` | lire toutes les recettes |
| `POST /recipes/12/delete` | supprimer la recette 12 |
| `GET /recipes/12/addComment?text=miam` | ajouter un commentaire |
| `POST /updateRecipe` | remplacer la recette 12 |
| `GET /recipe-ingredients-of-12` | lire les ingrédients de la recette 12 |

1. Corrigez chaque requête.
2. Laquelle est la plus dangereuse ? Pourquoi ?

**Solution**

| Requête corrigée | Ce qui change |
|---|---|
| `GET /recipes` | un nom au pluriel, sans verbe |
| `DELETE /recipes/12` | le verbe passe dans la méthode |
| `POST /recipes/12/comments` | on crée un commentaire, avec le texte dans le corps |
| `PUT /recipes/12` | l'adresse dit quelle recette |
| `GET /recipes/12/ingredients` | l'adresse suit l'ordre : la recette, puis ses ingrédients |

2. **La troisième.** Un `GET` promet de ne rien changer. Un navigateur ou un moteur de recherche peut donc l'appeler tout seul, et chaque visite ajouterait un commentaire.

## Exercice 3 — Prévoir le code de six échanges

**Difficulté : 3/5**

**Énoncé.** Le bon `WO-2026-014` a un total de 360 min pour un budget de 480 min. Le bon `WO-2026-099` n'existe pas. Chaque échange part seul, sur le bon à 360 min.

| Échange | Requête | Corps |
|---|---|---|
| a | `GET …/WO-2026-014` | aucun |
| b | `POST …/WO-2026-014/interventions` | `{"minutes": 120}` |
| c | `POST …/WO-2026-014/interventions` | `{"minutes": 180}` |
| d | `GET …/WO-2026-099` | aucun |
| e | `POST …/WO-2026-014/interventions` | `{"minutes": "deux heures"}` |
| f | `POST …/WO-2026-099/interventions` | `{"minutes": 120}` |

1. Donnez le code de chaque échange.
2. Combien de réponses dans chaque classe ?
3. Le corps de l'échange e est du JSON correct. Pourquoi est-il refusé ?

**Solution**

On pose trois questions, toujours dans le même ordre : le message est-il lisible, le bon existe-t-il, l'atelier accepte-t-il ?

![Arbre des codes : message illisible, 400 ; bon inconnu, 404 ; budget dépassé, 422 ; sinon 200 pour une lecture ou 201 pour une création](img/hap-codes.svg)

**Sur le schéma.**

- **Vers la droite.** La première réponse « non » arrête tout et donne le code.
- **Vers le bas.** On passe à la question suivante.
- **Interprétation.** Les deux premières questions sont pour l'API et le dépôt ; la troisième est pour le domaine seul.

| Échange | Ce qui se passe | Code |
|---|---|---|
| a | bon connu, simple lecture | 200 |
| b | $360 + 120 = 480 \leq 480$ | 201 |
| c | $360 + 180 = 540 > 480$ | 422 |
| d | bon inconnu | 404 |
| e | `minutes` n'est pas un entier | 400 |
| f | message lisible, bon inconnu | 404 |

2. **Deux et quatre.** Deux réponses de classe 2, quatre de classe 4. Aucune de classe 5 : chaque cas est prévu.
3. **Le sens manque.** `"deux heures"` est une chaîne. Le JSON se lit, mais `read_minutes` attend un entier.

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
## Exercice 4 — Écrire et relire le corps d'un `POST`

**Difficulté : 3/5**

**Énoncé.** Le technicien enregistre 120 min avec le commentaire « Joint de vérin changé ». L'en-tête `Content-Length` donne la longueur du corps en **octets**.

En `UTF-8`, « é » occupe 2 octets et une lettre sans accent 1 octet.

1. Écrivez le corps avec `json.dumps(…, ensure_ascii=False)`, puis comptez ses caractères.
2. On note $N$ le nombre de caractères et $e$ le nombre de « é ». Écrivez le nombre d'octets $L$, puis calculez-le.
3. Relisez le corps avec `json.loads`. Que retrouve-t-on ?

**Solution**

Le corps est `{"minutes": 120, "comment": "Joint de vérin changé"}`.

:::: calcul Nombre d'octets du corps
- [3] Les $N - e$ caractères sans accent valent 1 octet, les $e$ autres 2 octets : $L = (N - e) + 2e$.
- [4] On réduit : $L = N + e$. Chaque « é » ajoute un octet au nombre de caractères.
- [2] Le début, jusqu'à la virgule exclue, a 15 caractères ; la suite en a 37. Donc $N = 15 + 37 = 52$, et $e = 2$.
- [1] On obtient :

  $$L = 52 + 2 = 54 \text{ octets}$$

::::

3. **Le même dictionnaire.** Le nombre redevient un `int`, la chaîne une `str`, accents compris.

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
## Exercice 5 — Appuyer cinq fois sans doublon

**Difficulté : 4/5**

**Énoncé.** Le Wi-Fi coupe. Le technicien appuie cinq fois sur « Enregistrer » pour une intervention de 60 min. Le bon est à 360 min, pour un budget de 480 min.

1. Les cinq `POST` arrivent. Que contient le bon à la fin ?
2. La tablette joint maintenant un numéro unique à la demande, le même aux cinq envois. Le serveur garde les numéros déjà traités. Que contient le bon ?
3. Démontrez qu'une requête idempotente, envoyée $n$ fois, a le même effet qu'une seule fois, pour tout $n \geq 1$.
4. Où ranger la liste des numéros déjà vus ?

**Solution**

1. **480 min, donc 60 de trop.** Les deux premiers passent : 420, puis 480. Les trois suivants dépassent le budget et reçoivent 422.
2. **420 min.** Le premier envoi est traité. Pour les quatre autres, le serveur reconnaît le numéro et renvoie la première réponse.

![Minutes du bon après chaque envoi : sans numéro, 420 puis 480 ; avec un numéro, 420 à chaque fois](img/hap-repeter.svg)

**Sur le graphique.**

- **Barres rouges.** Sans numéro, le deuxième envoi compte comme une nouvelle intervention.
- **Barres vertes.** Avec le numéro, plus rien ne bouge après le premier envoi.
- **Interprétation.** Sans numéro, le budget a limité les dégâts, mais il ne les a pas empêchés.

::: demonstration

**Données.** Une requête $r$ idempotente : $r(r(s)) = r(s)$ pour tout état $s$. On note $r^n(s)$ l'état après $n$ envois.

**On cherche.** Une preuve que $r^n(s) = r(s)$ pour tout entier $n \geq 1$.

**Raisonnement.** Démonstration par récurrence sur le nombre $n$ d'envois.

:::: calcul Un envoi de plus ne change rien
- [3] Initialisation, pour $n = 1$ : $r^1(s) = r(s)$.
- [3] Hérédité : on suppose $r^n(s) = r(s)$. Un envoi de plus donne $r^{n+1}(s) = r(r^n(s))$.
- [4] On remplace $r^n(s)$ par $r(s)$, puis on utilise l'idempotence : $r^{n+1}(s) = r(r(s)) = r(s)$.
- [1] La propriété est vraie pour tout $n \geq 1$ :

  $$r^n(s) = r(s)$$

::::

**Conclusion.** Deux envois sans effet supplémentaire suffisent à garantir que mille n'en auront pas non plus.

:::

4. **Avec le bon, dans la même écriture.** Si le serveur s'arrêtait entre les deux, il garderait l'intervention sans se souvenir du numéro.

```python run
BUDGET_MIN, START_MIN, REQUEST_MIN, CLICKS = 480, 360, 60, 5


def send(total, seen, key):
    if key is not None and key in seen:
        return total, seen[key]
    status = 201 if total + REQUEST_MIN <= BUDGET_MIN else 422
    total += REQUEST_MIN if status == 201 else 0
    if key is not None:
        seen[key] = status
    return total, status


for label, key in (("sans numéro", None), ("avec numéro", "a7f3")):
    total, seen, history = START_MIN, {}, []
    for _ in range(CLICKS):
        total, status = send(total, seen, key)
        history.append(f"{status}/{total}")
    print(f"{label} : {' '.join(history)}")
```

## Exercice 6 — Attendre de plus en plus longtemps

**Difficulté : 4/5**

**Énoncé.** Le serveur redémarre. Chaque tablette lui demande par un `GET` s'il est revenu. Elle attend $a$ secondes, demande, attend le double, demande encore, et ainsi de suite.

1. Montrez que la durée totale de $n$ attentes vaut $S_n = a\,(2^n - 1)$.
2. Avec $a = 2$ s, combien de demandes part-il en 5 minutes ?
3. Combien en partirait-il avec une attente fixe de 2 s ?
4. L'atelier a 40 tablettes. Comparez le nombre total de demandes.

**Solution**

:::: calcul Somme des attentes
- [3] Les attentes sont $a$, $2a$, $4a$, jusqu'à $2^{n-1}a$, donc $S_n = a + 2a + \dots + 2^{n-1}a$.
- [4] On double : $2S_n = 2a + 4a + \dots + 2^n a$. En soustrayant $S_n$, tous les termes du milieu disparaissent.
- [1] Il reste le dernier moins le premier :

  $$S_n = 2^n a - a = a\,(2^n - 1)$$

::::

Il reste à compter les demandes en 5 minutes, soit 300 s.

:::: calcul Nombre de demandes en 300 s
- [3] On cherche le plus grand $n$ tel que $a\,(2^n - 1) \leq D$, où $D$ est la durée.
- [4] On isole la puissance : $2^n \leq D / a + 1$.
- [2] Ici, $2^n \leq 300 / 2 + 1 = 151$. Or $2^7 = 128$ et $2^8 = 256$.
- [1] Le plus grand entier est :

  $$n = 7$$

::::

3. **150 demandes**, car $300 / 2 = 150$.
4. **6 000 contre 280.** $40 \times 150 = 6\,000$ et $40 \times 7 = 280$. Le serveur qui redémarre reçoit 21 fois moins de demandes.

![Instants des demandes d'une tablette pendant 5 minutes : une ligne serrée de 150 traits pour l'attente fixe, 7 traits de plus en plus espacés pour l'attente doublée](img/hap-attente.svg)

**Sur le graphique.**

- **Ligne du haut.** Une demande toutes les 2 secondes, même quand rien ne change.
- **Ligne du bas.** Des demandes à 2, 6, 14, 30, 62, 126 et 254 s.
- **Interprétation.** Le prix à payer est un peu de retard : si le serveur revient à 130 s, la tablette ne le voit qu'à 254 s.

Le serveur peut aussi donner lui-même le délai, avec l'en-tête `Retry-After`.

## Exercice 7 — Un routeur et ses tests (exercice pivot : API REST de la GMAO)

**Difficulté : 5/5**

**Énoncé.** On assemble l'API de bout en bout, sans réseau. Les pièces sont le domaine, le service `RecordIntervention`, un dépôt en mémoire et un routeur, qui reçoit une `Request` et rend une `Response`.

**Rappel.** Comme dans le cours [Tests d'abord](../conception-logicielle/tests-d-abord.md), chaque test prépare, agit, puis vérifie.

1. Écrivez le routeur, qui répond à `GET /api/work-orders/<id>` et à `POST /api/work-orders/<id>/interventions`.
2. Testez trois cas : 120 min donne 201 et un reste de 0 ; 180 min donne 422 et le bon garde 360 min ; un bon inconnu donne 404.
3. Démontrez qu'une réponse 201 garantit un total enregistré qui respecte le budget.

**Solution**

::: demonstration

**Données.** Un budget $B$, un total $T$ avant la demande, une durée $d$. On note $T'$ le total enregistré.

**On cherche.** Une preuve que la réponse 201 entraîne $T' \leq B$.

**Raisonnement.** Démonstration par contraposée : on suppose $T + d > B$, et l'on montre que la réponse n'est pas 201.

**Étape 1, le refus.** Si $T + d > B$, `add_intervention` lève `DomainError` avant l'ajout. Le gestionnaire l'attrape et rend 422. L'instruction qui rend 201, la dernière, n'est jamais atteinte.

**Étape 2, le total enregistré.** Une réponse 201 donne donc $T + d \leq B$. Or le service a ajouté $d$ puis enregistré le bon : $T' = T + d$, d'où $T' \leq B$.

**Conclusion.** Un code 201 garantit toujours un bon dans son budget (minutes).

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
**Ce que cela représente.**

- **Données.** $T = 360$ min, $B = 480$ min, demandes de 120 et de 180 min.
- **Méthode.** Le domaine calcule $T' = T + d$, puis le compare à $B$ ; le routeur ne fait que traduire.
- **Résultat.** $360 + 120 = 480$ donne 201 ; $360 + 180 = 540 > 480$ donne 422 ; le bon inconnu donne 404.
- **Interprétation.** Les tests passent sans réseau, car toute la décision est dans le domaine.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les quatre parties d'une requête ?
2. Une réponse porte le code 404. Qui s'est trompé ?
3. Pourquoi un `PUT` peut-il être répété sans risque ?
4. `{"minutes": true}` doit-il être accepté ?
5. L'atelier change le budget maximal de tous les bons.
   - **Question a.** Quel fichier faut-il modifier ?
   - **Question b.** Et dans l'API ?

**Solution**

1. **Méthode, chemin, en-têtes et corps.** À revoir : [Règle 1](#regle-1-une-requete-a-quatre-parties-on-les-range-dans-un-objet-valeur).
2. **Le client : il demande une chose qui n'existe pas.** À revoir : [Règle 3](#regle-3-le-code-d-etat-dit-qui-a-raison).
3. **Il remplace la ressource entière : la deuxième fois écrit la même chose.** À revoir : [Règle 2](#regle-2-choisir-la-methode-sure-idempotente-ou-non).
4. **Non : ce n'est pas un nombre, même si Python le croit.** À revoir : [Règle 4](#regle-4-json-se-lit-avec-json-loads-et-s-ecrit-avec-json-dumps).
5. **La règle vit à un seul endroit.** À revoir : [Règle 5](#regle-5-l-api-est-un-adaptateur-primaire-elle-traduit-le-domaine-decide).
   - **Réponse a.** Celui du domaine, avec `WorkOrder`.
   - **Réponse b.** Rien : elle traduit seulement la décision.

## L'essentiel

- Le client demande, le serveur répond : une requête, puis une réponse avec un code.
- `GET` lit, `POST` crée, `PUT` remplace, `DELETE` supprime.
- Une requête idempotente se répète sans risque :
  - $\boldsymbol{r(r(s)) = r(s)}$
- Le premier chiffre du code dit tout : 2 réussi, 4 erreur du client, 5 erreur du serveur.
- 400 : message illisible. 422 : message lu, refusé par l'atelier.
- Une adresse est faite de noms ; le verbe est dans la méthode.
- L'API lit, appelle, traduit. Elle ne décide jamais.
- Image mentale : le serveur d'un restaurant. Il note la commande, la porte en cuisine et rapporte la réponse. Il ne cuisine pas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil ou règle | Section |
|---|---|---|
| Représenter une requête | objet-valeur `Request` figé | Règle 1 |
| Choisir la méthode | lire : `GET` ; créer : `POST` ; remplacer : `PUT` | Règle 2, exercice 1 |
| Nommer une ressource | des noms au pluriel, sans verbe | Exercice 2 |
| Choisir le code | illisible 400, inconnu 404, refusé 422, créé 201 | Règle 3, exercice 3 |
| Lire et écrire le corps | `json.loads`, `json.dumps(…, ensure_ascii=False)` | Règle 4 |
| Calculer `Content-Length` | $L = N + e$ quand seuls des « é » ont un accent | Exercice 4 |
| Répéter un `POST` sans doublon | un numéro unique par demande | Exercice 5 |
| Ménager un serveur qui redémarre | attentes doublées, $S_n = a\,(2^n - 1)$ | Exercice 6 |
| Brancher l'API sur le domaine | lire, appeler le service, traduire | Règle 5, exercice 7 |

# Ressources et liens

## Sources du cours

- [RFC 9110, *HTTP Semantics* (IETF, 2022)](https://www.rfc-editor.org/rfc/rfc9110) : méthodes, parties 9.2.1 et 9.2.2 ; codes, partie 15 ; `Retry-After`, partie 10.2.3.
- [RFC 8259, *The JavaScript Object Notation (JSON) Data Interchange Format* (IETF, 2017)](https://www.rfc-editor.org/rfc/rfc8259)
- [Roy Fielding, thèse, chapitre 5 : *Representational State Transfer* (2000)](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)
- [MIT, *Mathematics for Computer Science* (Lehman, Leighton, Meyer, 2018)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : récurrence, p. 147 ; sommes géométriques, p. 618.

## Vidéos et liens

- [Vidéo — Cookie connecté : HTTP en 4 minutes](https://youtu.be/WGdOWtKL5nA)
- [Vidéo — Kodaps : c'est quoi une API REST ?](https://youtu.be/SC4sEiBje1Q)
- [MDN (documentation web de Mozilla), codes de statut de réponse HTTP](https://developer.mozilla.org/fr/docs/Web/HTTP/Reference/Status)
- [Martin Fowler, *Richardson Maturity Model* (2010)](https://martinfowler.com/articles/richardsonMaturityModel.html)
- [Alistair Cockburn, *Hexagonal Architecture* (2005)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Documentation Python : `json`, encodeur et décodeur JSON](https://docs.python.org/fr/3/library/json.html)
