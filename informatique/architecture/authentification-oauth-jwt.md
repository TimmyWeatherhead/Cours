---
id: Timmy-INF-ARC-AUTH-001
titre: Authentification, sessions, jetons et OAuth
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, sécurité, authentification, autorisation, oauth, jwt, cookie, logarithme]
metiers: [Applications métier]
ordre: 10
resume: Changer un numéro dans une adresse, et lire la facture d'un autre. C'est la faute de sécurité la plus répandue du web, et elle n'a rien à voir avec le mot de passe. Ce cours montre comment vérifier qui parle, décider ce qu'il peut faire, garder une session sans la laisser voler, et choisir la longueur d'un identifiant que personne ne devinera.
---

> **Fil rouge Architecture des applications** · **Vient de** : [contrats d'API](contrats-api-openapi.md), [architecture en trois couches](architecture-trois-couches.md) · **Sert à** : [choisir son architecture](choisir-son-architecture.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Deploi.09 « Cybersecurité » ; apprentissage critique « AC33.03 : Appliquer une politique de sécurité au niveau de l'infrastructure »

**À la fin de ce cours, vous saurez :**

- distinguer « qui êtes-vous ? » et « avez-vous le droit ? » (exercice 1) ;
- estimer la résistance d'un mot de passe volé (exercice 2) ;
- limiter l'effet d'un jeton volé (exercice 3) ;
- régler un cookie de session (exercice 4) ;
- vérifier un parcours OAuth, corriger un accès trop large et dimensionner un identifiant (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La carte d'identité et le badge

À l'accueil d'une entreprise, on vous demande votre carte d'identité. On vous remet ensuite un badge, qui ouvre certaines portes jusqu'au soir.

Ce sont deux questions différentes :

- **l'authentification** : êtes-vous bien Léa ? C'est la carte d'identité ;
- **l'autorisation** : Léa peut-elle entrer ici ? C'est le badge, vérifié à chaque porte.

![À gauche, l'authentification une fois à l'entrée ; à droite, l'autorisation vérifiée à chaque porte](img/auth-deux-questions.svg)

**Sur le schéma.**

- **À gauche.** Une vérification, à la connexion.
- **À droite.** Une vérification par demande, faite par le serveur.
- **Interprétation.** Être connecté ne donne pas tous les droits. La plupart des fuites viennent d'une porte sans vérification.

::: facile
La carte dit qui vous êtes.
Le badge dit où vous pouvez aller.
On vérifie le badge à chaque porte.
:::

## Se souvenir du visiteur

Le web oublie tout entre deux demandes. Après la connexion, le serveur remet donc une preuve, que le navigateur renvoie à chaque fois.

- **Session** : la preuve est un numéro au hasard. Le serveur garde la fiche correspondante. Pour déconnecter quelqu'un, il efface la fiche.
- **Jeton signé**, comme le **JWT** (*JSON Web Token*) : la preuve contient les informations et une signature. Le serveur vérifie la signature sans rien chercher. Pour l'annuler avant sa fin, il faut un mécanisme en plus.

::: facile
Une session ressemble à un ticket de vestiaire.
Le numéro renvoie à une fiche.
Un jeton signé ressemble à un badge imprimé.
Tout est écrit dessus.
:::

## Prêter une clé qui n'ouvre qu'une porte

Une application d'impression veut lire vos photos, gardées chez un autre service. Lui donner votre mot de passe ouvrirait tout, pour toujours.

**OAuth 2** règle ce problème. Vous vous connectez chez le service de photos, et lui seul voit votre mot de passe. Il remet à l'application une clé limitée : « lire les photos, pendant 15 min ».

OAuth sert à **déléguer un droit**. Pour **dire qui est connecté**, on ajoute **OpenID Connect** : c'est lui qui se trouve derrière « Se connecter avec… ».

::: facile
On prête 1 clé, pas tout le trousseau.
La clé ouvre 1 porte, pendant peu de temps.
Le mot de passe reste secret.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| facteur | type de preuve | ce que l'on sait, possède ou est |
| cookie | petite donnée que le navigateur renvoie au site | numéro de session |
| jeton d'accès | clé courte, à montrer à l'API | 15 min |
| jeton de renouvellement | clé longue, pour obtenir un nouveau jeton d'accès | 30 jours |
| portée (*scope*) | droit accordé | `photos.lire` |
| rôle | groupe de droits | vendeur, gérant |

::: facile
Facteur : une preuve.
Jeton : une clé qui expire.
Rôle : une liste de droits.
:::

# Les règles et les outils

## Garder les mots de passe

On n'enregistre **jamais** un mot de passe. On enregistre son **empreinte**, calculée par une fonction que l'on ne sait pas inverser. Deux précautions s'ajoutent :

- un **sel**, une valeur au hasard propre à chaque compte : deux mots de passe égaux ont alors des empreintes différentes ;
- une fonction **lente**, faite pour cela : Argon2id, scrypt ou bcrypt.

Un quart de seconde ne gêne pas une personne qui se connecte. Il ruine celui qui veut essayer des milliards de mots.

En moyenne, trouver une valeur tirée au hasard parmi $N$ demande :

$$\overline{k} = \frac{N + 1}{2} \text{ essais}$$

::: demonstration Le nombre moyen d'essais

**Données.** Une valeur est tirée au hasard parmi $N$, toutes également probables. On les essaie une par une, sans répéter.

**On cherche.** Le nombre moyen $\overline{k}$ d'essais.

**Raisonnement.** Démonstration directe : on calcule l'espérance du rang de la bonne valeur.

:::: calcul Calculer l'espérance du rang
- [3] La bonne valeur est au rang $k$ avec la probabilité $1/N$, pour $k$ de 1 à $N$.
- [3] La moyenne vaut $\overline{k} = \dfrac{1 + 2 + \dots + N}{N}$.
- [4] La somme des $N$ premiers entiers vaut $\dfrac{N\,(N + 1)}{2}$. On divise par $N$.
- [1] On obtient :

  $$\overline{k} = \frac{N + 1}{2}$$

::::

**Conclusion.** Il faut en moyenne la moitié des essais (nombre sans unité). À $v$ essais par seconde, la recherche dure environ $N/(2v)$ secondes.

:::

Ce calcul suppose un choix **au hasard**. Un mot du dictionnaire ou `Azerty123` tombe dans les premiers essais.

## Lire un jeton signé

Un JWT a trois parties séparées par des points : l'en-tête, le contenu et la signature.

```json
{
  "iss": "https://connexion.exemple.fr",
  "aud": "api-boutique",
  "sub": "client-42",
  "role": "vendeur",
  "exp": 1772442000
}
```

- **Signé ne veut pas dire caché.** Tout le monde peut lire ce contenu. On n'y met rien de confidentiel.
- **Le serveur vérifie tout** : la signature, l'émetteur (`iss`), le destinataire (`aud`) et la date de fin (`exp`).
- **Le serveur fixe lui-même l'algorithme accepté.** Il ne croit pas celui qu'annonce l'en-tête, qui pourrait dire « aucun ».

## Ranger la preuve dans le navigateur

```http
Set-Cookie: __Host-session=9fX2…; Path=/; Secure; HttpOnly; SameSite=Lax
```

| Réglage | Effet | Attaque visée |
|---|---|---|
| `HttpOnly` | le code JavaScript ne lit pas le cookie | vol par un script injecté |
| `Secure` | envoi par HTTPS seulement | écoute du réseau |
| `SameSite=Lax` | pas d'envoi depuis un formulaire d'un autre site | demande forgée |

Deux attaques portent un nom à connaître :

- **XSS** (*Cross-Site Scripting*) : un script étranger s'exécute dans la page. On s'en protège en échappant tout texte affiché ;
- **CSRF** (*Cross-Site Request Forgery*) : un autre site fait envoyer une demande par votre navigateur, avec votre cookie. On ajoute à `SameSite` un jeton vérifié dans chaque formulaire.

Un jeton rangé dans `localStorage` est lisible par tout script de la page. Pour un site, la session en cookie `HttpOnly` reste le choix le plus simple.

## Dérouler le parcours OAuth

Le parcours recommandé s'appelle « code d'autorisation avec **PKCE** » (*Proof Key for Code Exchange*).

![Quatre échanges : l'application envoie l'utilisateur au serveur de connexion, l'utilisateur se connecte, l'application reçoit un code, puis échange ce code et son secret contre un jeton](img/auth-oauth.svg)

**Sur le schéma.**

- **Étape 1.** L'application invente un secret, et envoie seulement son empreinte.
- **Étapes 2 et 3.** L'utilisateur accepte, et un **code** court revient par le navigateur.
- **Étape 4.** L'application montre le code **et** le secret. Elle reçoit le jeton.
- **Interprétation.** Un code intercepté ne sert à rien sans le secret, qui n'est jamais passé par le navigateur.

## Donner le moins de droits possible

- **Refuser par défaut.** Une action qui n'est pas dans la liste est interdite.
- **Vérifier à chaque demande, côté serveur.** Cacher un bouton ne protège rien.
- **Vérifier la donnée, et pas seulement le rôle.** Un client peut lire une facture : la sienne.
- **Ne pas faire confiance au réseau interne.** Chaque service vérifie, même quand l'appel vient d'un service voisin. Ce principe s'appelle « zéro confiance » (*zero trust*).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Trois couches<br/>(BAC+2)"] --> C["Authentification<br/>(BAC+3)"]
    B["Contrats d'API<br/>(BAC+2)"] --> C
    C --> D["Choisir son architecture<br/>(BAC+3)"]
```

Le contrat d'API annonce les réponses 401 et 403. Ce cours dit quand les envoyer. Le chiffrement du trajet est vu en [terminale](../../lycee/informatique-terminale/05-securisation-communications.md).

# Exemple travaillé

**Les droits d'une boulangerie en ligne.** Trois rôles existent : client, vendeur, gérant.

**Étape 1, écrire le tableau des droits.**

| Action | Client | Vendeur | Gérant |
|---|---|---|---|
| lire une commande | la sienne | toutes | toutes |
| changer un prix | non | non | oui |
| rembourser | non | jusqu'à 50 € | oui |

**Étape 2, refuser par défaut.** Le programme cherche une règle qui autorise. S'il n'en trouve pas, il refuse.

**Étape 3, choisir la réponse.** Personne de connecté : **401**. Connecté, mais sans le droit : **403**. Pour la commande d'un autre, on répond souvent **404** : on ne révèle même pas qu'elle existe.

**Étape 4, tester les refus.** Un test par case du tableau, y compris les cases « non ».

```python run
def allowed(user, action, order=None, amount=0):
    """Look for a rule that says yes. Otherwise: no."""
    role = user["role"]
    if action == "lire":
        return role in ("vendeur", "gérant") or (
            role == "client" and order["client"] == user["id"])
    if action == "prix":
        return role == "gérant"
    if action == "rembourser":
        return role == "gérant" or (role == "vendeur" and amount <= 50)
    return False


def answer(user, action, **details):
    if user is None:
        return 401
    if allowed(user, action, **details):
        return 200
    return 404 if action == "lire" else 403


lea = {"id": 1, "role": "client"}
sam = {"id": 8, "role": "vendeur"}
order = {"number": 42, "client": 1}
other = {"number": 43, "client": 2}
print("personne, lire :", answer(None, "lire", order=order))
print("Léa, sa commande :", answer(lea, "lire", order=order))
print("Léa, celle d'un autre :", answer(lea, "lire", order=other))
print("Sam, rembourser 30 € :", answer(sam, "rembourser", amount=30))
print("Sam, rembourser 80 € :", answer(sam, "rembourser", amount=80))
print("Sam, action inconnue :", answer(sam, "supprimer"))
```

# Pièges classiques

> **Piège classique** : vérifier la connexion, et oublier le droit. **Copie fautive :** « Il est connecté, je renvoie la facture 1043. » **Diagnostic :** il suffit de changer le numéro pour lire celle d'un autre. **Correction :** vérifier à qui appartient la donnée.

> **Piège n°2** : cacher le bouton. **Copie fautive :** « Le client ne voit pas le bouton Supprimer. » **Diagnostic :** il peut envoyer la demande sans bouton. **Correction :** la vérification se fait sur le serveur.

> **Piège n°3** : mettre un secret dans un JWT. **Copie fautive :** « Le jeton est signé, donc protégé. » **Diagnostic :** la signature empêche de modifier, pas de lire. **Correction :** un identifiant, et rien de confidentiel.

> **Piège n°4** : utiliser une empreinte rapide. **Copie fautive :** « SHA-256 est solide, je l'utilise pour les mots de passe. » **Diagnostic :** une carte graphique en calcule des milliards par seconde. **Correction :** Argon2id, avec un sel.

> **Piège n°5** : aider l'attaquant. **Copie fautive :** « Ce compte n'existe pas. » **Diagnostic :** on peut dresser la liste des clients. **Correction :** « Adresse ou mot de passe incorrect », et une limite au nombre d'essais.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui, ou quoi ?

**Difficulté : 1/5**

**Énoncé.** Dites s'il s'agit d'authentification ou d'autorisation, et donnez le code HTTP en cas de refus :

1. un mot de passe est faux ;
2. un vendeur veut changer un prix ;
3. un jeton a expiré.

**Solution**

1. **Authentification, 401.**
2. **Autorisation, 403.** On sait qui il est, il n'a pas le droit.
3. **Authentification, 401.** La preuve n'est plus valable. L'application peut en demander une nouvelle.

## Exercice 2 — La base a été volée

**Difficulté : 2/5**

**Énoncé.** Un mot de passe est formé de 8 lettres minuscules tirées au hasard. L'attaquant a volé la base.

1. Combien y a-t-il de possibilités ?
2. L'empreinte est rapide : 10 milliards d'essais par seconde. Combien de temps faut-il en moyenne ?
3. L'empreinte est lente : il tient 4 000 essais par seconde. Même question.
4. Le mot de passe est un des 100 000 plus courants. Que devient la réponse 3 ?

**Solution**

1. **Environ 209 milliards.** $26^8 \approx 2{,}09 \times 10^{11}$.
2. **Environ 10 s.** $N/(2v) = 2{,}09 \times 10^{11}/(2 \times 10^{10})$.
3. **Environ 300 jours.** $2{,}09 \times 10^{11}/8\,000 \approx 2{,}6 \times 10^7$ s. L'attente est multipliée par 2,5 millions.
4. **12,5 s.** $100\,000/8\,000$. La fonction lente ne sauve pas un mot de passe trop courant. On refuse donc ceux des listes connues.

## Exercice 3 — Le jeton volé

**Difficulté : 3/5**

**Énoncé.** Un jeton d'accès signé est volé juste après sa création. Le serveur vérifie seulement la signature et la date de fin.

1. Pendant combien de temps le voleur peut-il s'en servir, si le jeton dure 7 jours ? 15 min ?
2. Avec 15 min, l'utilisateur doit-il se reconnecter sans arrêt ?
3. Le jeton de renouvellement est volé à son tour. Comment s'en apercevoir ?

**Solution**

1. **7 jours, ou 15 min** : 672 fois moins longtemps.
2. **Non.** L'application présente son jeton de renouvellement et reçoit un nouveau jeton d'accès. Le serveur peut refuser ce renouvellement : c'est là que l'on coupe l'accès.
3. **On le change à chaque usage.** Si un ancien jeton de renouvellement revient, deux personnes l'ont eu. Le serveur annule alors toute la famille de jetons.

```python run
class Renewals:
    """Each refresh token works once. A reuse closes the session."""

    def __init__(self):
        self.current, self.old, self.open = 1, set(), True

    def renew(self, token):
        if self.open and token == self.current:
            self.old.add(token)
            self.current += 1
            return f"nouveau jeton {self.current}"
        if token in self.old:
            self.open = False
            return "déjà utilisé : session fermée"
        return "refusé"


session = Renewals()
print("Léa montre 1 :", session.renew(1))
print("Léa montre 2 :", session.renew(2))
print("le voleur montre 2 :", session.renew(2))
print("Léa montre 3 :", session.renew(3))
```

## Exercice 4 — Un cookie à régler

**Difficulté : 3/5**

**Énoncé.** Voici un cookie : `Set-Cookie: session=1042; Path=/`.

1. Trouvez quatre défauts.
2. Corrigez-le.
3. `SameSite=Lax` laisse passer les liens ordinaires. Pourquoi une suppression ne doit-elle jamais se faire par un simple lien ?

**Solution**

1. **Un numéro qui se devine**, pas de `HttpOnly`, pas de `Secure`, pas de `SameSite` choisi.
2. `Set-Cookie: __Host-session=<128 bits au hasard>; Path=/; Secure; HttpOnly; SameSite=Lax`
3. **Un autre site pourrait vous faire suivre ce lien**, et votre cookie partirait avec. Une demande `GET` ne doit rien modifier, comme le rappelle le cours [HTTP et API REST](../developpement-web/http-api-rest.md).

## Exercice 5 — Le parcours en désordre

**Difficulté : 3/5**

**Énoncé.** Remettez les étapes dans l'ordre, puis répondez.

- a. L'application échange le code et son secret contre un jeton.
- b. L'utilisateur accepte « lire les photos ».
- c. L'application envoie le navigateur vers le serveur de connexion, avec l'empreinte d'un secret.
- d. Le navigateur revient avec un code.
- e. L'application appelle l'API avec le jeton.

1. Quel est l'ordre ?
2. Une application malveillante du téléphone intercepte le code. Que peut-elle faire ?
3. Pourquoi l'adresse de retour doit-elle être enregistrée à l'avance, au caractère près ?

**Solution**

1. **c, b, d, a, e.**
2. **Rien.** Il lui manque le secret. Le serveur calcule son empreinte et la compare à celle du début.
3. **Sinon, un attaquant ferait envoyer le code chez lui**, en modifiant l'adresse dans le lien.

## Exercice 6 — Factures sous un autre numéro

**Difficulté : 4/5**

**Énoncé.** L'adresse `/factures/1042` affiche la facture de la personne connectée. Avec `/factures/1043`, on lit celle d'un autre client. Le programme exécute :

```sql
SELECT * FROM facture WHERE numero = ?
```

1. Le problème vient-il de l'authentification ?
2. Corrigez la demande à la base.
3. Un collègue propose des numéros tirés au hasard. Qu'en pensez-vous ?
4. Quel test ajoutez-vous ?

**Solution**

1. **Non.** La personne est bien connectée. Il manque l'autorisation sur la donnée.
2. **On ajoute le propriétaire, pris dans la session** et jamais dans l'adresse :

   ```sql
   SELECT * FROM facture WHERE numero = ? AND client_id = ?
   ```

3. **C'est un complément utile, et insuffisant.** Une adresse se copie dans un courriel. La vérification reste indispensable.
4. **Deux comptes d'essai.** Le premier demande la facture du second et doit recevoir 404. On l'écrit pour chaque adresse qui contient un numéro.

## Exercice 7 — Combien de bits pour une session ? (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** Un numéro de session est tiré au hasard sur $B$ bits. Il y a $S$ sessions ouvertes. Un attaquant essaie $v$ numéros par seconde. On veut que la première trouvaille demande, en moyenne, au moins $T$ secondes.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) permet d'isoler un exposant. Ici, $\log_2 (2^B) = B$.

1. Combien d'essais faut-il en moyenne pour tomber sur une des $S$ sessions, si chaque essai est un tirage au hasard ?
2. Démontrez le nombre minimal de bits.
3. Calculez-le pour $S = 100\,000$ sessions, $v = 10\,000$ essais par seconde et $T = 100$ ans.
4. On choisit 128 bits. Combien de temps cela représente-t-il ?

**Solution**

1. **$2^B/S$ essais.** Chaque essai réussit avec la probabilité $p = S/2^B$. En moyenne, il en faut $1/p$.

::: demonstration

**Données.** Chaque essai réussit avec la probabilité $p = S/2^B$, indépendamment des autres. Le débit est $v$ et la durée voulue $T$.

**On cherche.** Le plus petit $B$ tel que la durée moyenne atteigne $T$.

**Raisonnement.** Démonstration directe : on écrit la durée moyenne, puis on isole l'exposant.

:::: calcul Isoler le nombre de bits
- [3] Il faut en moyenne $\dfrac{1}{p} = \dfrac{2^B}{S}$ essais, donc $\dfrac{2^B}{S\,v}$ secondes.
- [3] On veut $\dfrac{2^B}{S\,v} \ge T$, c'est-à-dire $2^B \ge S\,v\,T$.
- [4] Le logarithme en base 2 est croissant : il garde le sens de l'inégalité.
- [1] On trouve :

  $$B \ge \log_2 (S\,v\,T)$$

::::

**Conclusion.** Il faut au moins $\log_2(S\,v\,T)$ bits. Doubler le nombre de sessions, ou la vitesse de l'attaquant, coûte un seul bit de plus.

:::

2. **D'où vient $1/p$ ?** La démonstration du cours [architecture événementielle](architecture-evenementielle.md) additionne la même série géométrique.

3. **62 bits.** $T \approx 3{,}16 \times 10^9$ s, donc $S\,v\,T \approx 3{,}16 \times 10^{18}$, et $\log_2$ de ce nombre vaut 61,5.

4. **Environ $10^{22}$ ans.** Il reste $128 - 61{,}5 = 66{,}5$ bits de marge, donc $100 \times 2^{66{,}5}$ ans. Ces bits ne coûtent rien : 16 octets.

![Durée moyenne d'une attaque selon le nombre de bits : 32 bits moins d'une seconde, 48 bits trois jours, 64 bits 585 ans](img/auth-ex-bits.svg)

**Sur le graphe.**

- **À gauche.** Avec 32 bits, une session tombe en quelques secondes.
- **À droite.** Chaque bloc de 16 bits multiplie la durée par 65 536.
- **Interprétation.** La longueur protège mieux que toute autre astuce, à condition que le tirage soit vraiment au hasard.

```python run
import math

SESSIONS, RATE = 100_000, 10_000
YEAR = 365.25 * 24 * 3600


def attack_time(bits):
    """Mean seconds before one open session is hit."""
    return 2 ** bits / (SESSIONS * RATE)


needed = math.log2(SESSIONS * RATE * 100 * YEAR)
print("il faut", math.ceil(needed), "bits, car log2 =",
      f"{needed:.1f}".replace(".", ","))
for bits in (32, 48, 64, 128):
    seconds = attack_time(bits)
    if seconds < 3600:
        text = f"{seconds:.1f} s"
    elif seconds < YEAR:
        text = f"{seconds / 86400:.1f} jours"
    elif seconds < 1e6 * YEAR:
        text = f"{seconds / YEAR:.0f} ans"
    else:
        text = f"10^{math.log10(seconds / YEAR):.0f} ans"
    print(bits, "bits :", text.replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Des sessions $S$, une vitesse $v$ et une durée voulue $T$.
- **Méthode.** On calcule $B \ge \log_2(S\,v\,T)$.
- **Résultat.** $B = 62$ bits pour tenir 100 ans ; 128 bits en pratique.
- **Interprétation.** On ne fabrique pas soi-même ce hasard. On utilise la fonction prévue par le système, comme `secrets.token_urlsafe` en Python.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence y a-t-il entre authentification et autorisation ?
2. Peut-on lire le contenu d'un JWT sans la clé ?
3. Pourquoi une fonction lente pour les mots de passe ?
4. À quoi sert `HttpOnly` ?
5. Le mot de passe circule entre le navigateur et le site. Qu'est-ce qui empêche de le lire en route, et quel cours l'explique ?

**Solution**

1. **Qui êtes-vous, et avez-vous le droit.** À revoir : [La carte d'identité et le badge](#la-carte-d-identite-et-le-badge).
2. **Oui. La signature empêche seulement de le modifier.** À revoir : [Lire un jeton signé](#lire-un-jeton-signe).
3. **Pour que chaque essai coûte cher à l'attaquant.** À revoir : [Garder les mots de passe](#garder-les-mots-de-passe).
4. **À cacher le cookie aux scripts de la page.** À revoir : [Ranger la preuve dans le navigateur](#ranger-la-preuve-dans-le-navigateur).
5. **Le chiffrement de HTTPS.** À revoir : [sécurisation des communications](../../lycee/informatique-terminale/05-securisation-communications.md).

## L'essentiel

- On vérifie l'identité une fois, et le droit à chaque demande.
- On vérifie aussi à qui appartient la donnée.
- Un mot de passe est gardé sous forme d'empreinte lente et salée.
- Un jeton est court, lisible par tous, et vérifié en entier.
- OAuth prête un droit précis, sans donner le mot de passe.
- Deux formules :
  - $\boldsymbol{\overline{k} = \dfrac{N + 1}{2}}$ pour le nombre moyen d'essais
  - $\boldsymbol{B \ge \log_2(S\,v\,T)}$ pour la longueur d'un identifiant
- Image mentale : le badge d'entreprise. Il s'éteint le soir, et chaque porte le relit.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Connecter un visiteur sur un site | une session, cookie `HttpOnly` | Ranger la preuve |
| Garder un mot de passe | Argon2id et un sel | Garder les mots de passe |
| Laisser une autre application agir | OAuth, code et PKCE | Dérouler le parcours |
| Savoir qui est connecté ailleurs | OpenID Connect | Prêter une clé |
| Empêcher de lire la donnée d'un autre | vérifier le propriétaire | Exercice 6 |
| Limiter un vol de jeton | 15 min, et un renouvellement à usage unique | Exercice 3 |
| Choisir la taille d'un identifiant | 128 bits au hasard | Exercice 7 |

# Ressources et liens

## Sources du cours

- [OWASP, les dix risques principaux, édition 2025](https://owasp.org/Top10/2025/) : le contrôle d'accès défaillant y est premier.
- [OWASP, garder les mots de passe](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) : fonctions et réglages conseillés.
- [RFC 9700, bonnes pratiques de sécurité pour OAuth 2, 2025](https://www.rfc-editor.org/rfc/rfc9700) : code, PKCE et renouvellement.
- [RFC 7519, le format JWT](https://www.rfc-editor.org/rfc/rfc7519) et [RFC 8725, ses bonnes pratiques](https://www.rfc-editor.org/rfc/rfc8725).
- [CNIL, recommandation sur les mots de passe](https://www.cnil.fr/fr/mots-de-passe-une-nouvelle-recommandation-pour-maitriser-sa-securite) : longueur, conservation et renouvellement.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Ross Anderson, *Security Engineering*, université de Cambridge](https://www.cl.cam.ac.uk/~rja14/book.html) : un livre de référence, dont des chapitres sont libres.
- [Vidéos : OAuth 2 et JWT (YouTube)](https://www.youtube.com/results?search_query=oauth2+jwt+openid+connect+cours+francais)
