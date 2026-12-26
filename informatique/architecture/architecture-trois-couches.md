---
id: Timmy-INF-ARC-TIER-001
titre: Architecture en trois couches et MVC, séparer l'écran, les règles et les données
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, architecture, trois couches, mvc, contrôleur, vue, modèle, requêtes, remise]
metiers: [Applications métier, Web design]
ordre: 2
resume: Le prix affiché dit une chose, la facture en dit une autre, et personne ne sait où se calcule la remise. Séparer l'écran, les règles et les données évite ce désordre. Ce cours montre le rôle de chaque couche, le trajet d'une demande dans le modèle MVC, l'erreur qui multiplie les requêtes et la remise qui fait payer moins en achetant plus.
---

> **Fil rouge Architecture des applications** · **Vient de** : [virtualisation et cloud](virtualisation-et-cloud.md), [HTTP et API REST](../developpement-web/http-api-rest.md) · **Sert à** : [contrats d'API](contrats-api-openapi.md), [monolithe ou microservices](monolithe-ou-microservices.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R4.01 « Architecture logicielle » (patrons d'architecture : MVC, MVVM ; accès aux données) ; apprentissage critique « AC21.03 : Adopter de bonnes pratiques de conception et de programmation »

**À la fin de ce cours, vous saurez :**

- ranger une ligne de code dans la bonne couche (exercice 1) ;
- suivre une demande du clic à la réponse (exercice 2) ;
- refuser une commande au bon endroit (exercice 3) ;
- trouver la couche lente et réduire les requêtes (exercices 4 et 5) ;
- répartir les visiteurs sur plusieurs serveurs et corriger une remise (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois métiers dans une application

Dans un restaurant, le serveur prend la commande, le cuisinier la prépare et le magasinier tient la réserve. Personne ne fait le travail de l'autre.

Une application web se range de la même façon, en trois couches :

- la **présentation** montre et reçoit ;
- le **métier** applique les règles : prix, stock, remise ;
- les **données** sont lues et écrites par la dernière couche.

![Trois couches empilées : présentation, métier et données ; les demandes descendent et les réponses remontent](img/trois-couches.svg)

**Sur le schéma.**

- **Flèches qui descendent.** Une couche demande un service à celle du dessous.
- **Flèches qui remontent.** La réponse revient par le même chemin.
- **Interprétation.** La présentation n'accède jamais directement aux données. Toute règle passe donc par le métier.

::: facile
1 couche montre.
1 couche décide.
1 couche garde les données.
Chacune parle à sa voisine.
:::

## Couche ou machine ?

Une couche range le **code**. Un étage (*tier*) désigne une **machine**. Les trois couches peuvent vivre sur un seul serveur, au début. Plus tard, on place la base de données sur sa propre machine, sans changer les règles métier.

| Installation | Avantage | Limite |
|---|---|---|
| tout sur 1 serveur | simple et peu coûteux | une panne arrête tout |
| application et base séparées | on protège et on règle la base à part | un trajet réseau de plus |
| plusieurs serveurs d'application | on tient plus de visiteurs | il faut répartir les demandes |

::: facile
Une couche range le code.
Une machine fait tourner le code.
3 couches peuvent tenir sur 1 machine.
:::

## MVC, trois rôles côté serveur

Le modèle **MVC** (modèle, vue, contrôleur) organise le trajet d'une demande :

- le **contrôleur** reçoit la demande, la vérifie et appelle le métier ;
- le **modèle** contient les objets et les règles ;
- la **vue** met la réponse en forme, en HTML ou en JSON.

![Le navigateur envoie une demande au contrôleur, qui interroge le modèle, puis confie le résultat à la vue ; la vue renvoie la page](img/trois-mvc.svg)

**Sur le schéma.**

- **Numéros 1 et 2.** La demande arrive au contrôleur, qui appelle le modèle.
- **Numéros 3 et 4.** Le résultat passe par la vue, puis repart au navigateur.
- **Interprétation.** Le contrôleur est un aiguilleur : il reste court.

MVC et trois couches se complètent. La vue et le contrôleur vivent dans la présentation. Le modèle porte le métier. L'accès aux données se cache derrière lui, comme dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md).

::: facile
Le contrôleur reçoit la demande.
Le modèle applique les règles.
La vue prépare la page.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| couche | partie du code avec un seul rôle | la couche métier |
| contrôleur | point d'entrée d'une demande | `POST /commandes` |
| vue | mise en forme de la réponse | une page HTML |
| dépôt (*repository*) | objet qui lit et écrit les données | `OrderRepository` |
| MVVM | variante côté écran : la vue suit un objet qui la décrit | une page réactive |
| sans état | le serveur ne garde rien entre deux demandes | panier rangé en base |

::: facile
Contrôleur : la porte d'entrée.
Vue : ce que l'on voit.
Dépôt : celui qui range et retrouve.
:::

# Les règles et les outils

## Une règle, un seul endroit

La remise se calcule dans la couche métier, et nulle part ailleurs. L'écran peut l'annoncer, pour aider le client. Le serveur la **recalcule** toujours : le navigateur appartient au visiteur, qui peut modifier ce qu'il envoie.

Une question aide à ranger une ligne : « si je remplace le site par une application mobile, cette ligne change-t-elle ? » Si oui, elle appartient à la présentation. Sinon, elle appartient au métier ou aux données.

## Les dépendances descendent

La présentation connaît le métier. Le métier ignore la présentation : il ne contient ni HTML, ni code de réponse HTTP. Il signale un problème avec ses mots, « stock insuffisant ». Le contrôleur traduit ce mot en code 409.

Ce sens unique a un effet pratique : on teste les règles sans navigateur et sans base, comme dans le cours [écrire les tests d'abord](../conception-logicielle/tests-d-abord.md).

## Compter les allers-retours vers la base

La page des commandes affiche $n$ commandes avec leur client. Un code naïf fait une requête pour la liste, puis une requête **par commande** pour le client. On parle du problème « $N + 1$ ».

Chaque requête coûte un aller-retour $r$ sur le réseau, puis un travail $q$ par ligne lue. Le temps gagné par une seule requête avec [jointure](../bases-de-donnees/jointures-sql.md) vaut :

$$\Delta T = n\,r$$

::: demonstration Le coût du problème N + 1

**Données.** On lit $n$ commandes et leurs $n$ clients. Une requête coûte $r$ pour l'aller-retour, plus $q$ par ligne lue. On suppose que la jointure lit aussi $2n$ lignes.

**On cherche.** L'écart de durée $\Delta T$ entre les deux méthodes.

**Raisonnement.** Démonstration directe : on compte les allers-retours et les lignes de chaque méthode.

:::: calcul Compter les requêtes
- [3] Méthode naïve : $1 + n$ requêtes et $2n$ lignes, donc $T_1 = (n + 1)\,r + 2n\,q$.
- [3] Avec une jointure : une requête et $2n$ lignes, donc $T_2 = r + 2n\,q$.
- [4] On soustrait. Le travail sur les lignes disparaît.
- [1] Il reste :

  $$\Delta T = T_1 - T_2 = n\,r$$

::::

**Conclusion.** On gagne $n\,r$ secondes. Le gain grandit avec le nombre de lignes affichées et avec la distance entre l'application et la base.

**Source.** [Junwen Yang et ses coauteurs, *How not to structure your database-backed web applications*, université de Chicago, 2018](http://hyperloop.cs.uchicago.edu/220-HowNotStructure.pdf).

:::

Avec 100 commandes et un aller-retour de 1 ms, la page gagne déjà 100 ms.

## Garder les serveurs sans mémoire

Si un serveur garde le panier dans sa propre mémoire, le visiteur doit toujours revenir au même serveur. Si ce serveur s'arrête, le panier disparaît. On range donc le panier dans la base ou dans un cache partagé. Chaque serveur d'application peut alors répondre à n'importe qui : on dit qu'il est **sans état**.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Virtualisation et cloud<br/>(BAC+2)"] --> B["Trois couches et MVC<br/>(BAC+2)"]
    B --> C["Contrats d'API<br/>(BAC+2)"]
    C --> D["Monolithe ou microservices<br/>(BAC+3)"]
```

Les couches découpent l'application **par rôle**. Le cours [monolithe ou microservices](monolithe-ou-microservices.md) la découpera **par métier** : catalogue, commande, livraison.

# Exemple travaillé

**Commander trois croissants.** Le client clique sur « Commander ». Il reste cinq croissants à 1,20 € et la boutique offre 10 % dès 100 € d'achat.

**Étape 1, le contrôleur.** Il lit la demande `POST /commandes`, vérifie qu'elle contient un produit et une quantité entière, puis appelle le service de commande.

**Étape 2, le métier.** Le stock suffit : $5 \ge 3$. Le total vaut $3 \times 1{,}20 = 3{,}60$ €. La remise ne s'applique pas.

**Étape 3, les données.** Le dépôt écrit la commande et baisse le stock à 2, dans une seule [transaction](../bases-de-donnees/transactions-acces-simultanes.md).

**Étape 4, la réponse.** Le contrôleur renvoie le code 201 et la vue affiche « Commande enregistrée ». Pour une nouvelle demande de trois croissants, le métier refuse. Le contrôleur renvoie alors 409.

```python run
class OutOfStock(Exception):
    """Business error: no HTTP word here."""


class StockRepository:                       # data layer
    def __init__(self, stock):
        self.stock = stock

    def available(self, product):
        return self.stock.get(product, 0)

    def remove(self, product, quantity):
        self.stock[product] -= quantity


class OrderService:                          # business layer
    PRICES = {"croissant": 120}              # in cents

    def __init__(self, repository):
        self.repository = repository

    def order(self, product, quantity):
        if self.repository.available(product) < quantity:
            raise OutOfStock(product)
        self.repository.remove(product, quantity)
        return self.PRICES[product] * quantity


def controller(service, body):               # presentation layer
    quantity = body.get("quantity")
    if not isinstance(quantity, int) or quantity < 1:
        return 400, "quantité invalide"
    try:
        cents = service.order(body["product"], quantity)
    except OutOfStock as error:
        return 409, f"stock insuffisant : {error}"
    return 201, f"total {cents / 100:.2f} €".replace(".", ",")


service = OrderService(StockRepository({"croissant": 5}))
for quantity in (3, 3, 0):
    print(quantity, controller(service, {"product": "croissant",
                                         "quantity": quantity}))
```

# Pièges classiques

> **Piège classique** : calculer le prix dans la page seulement. **Copie fautive :** « Le JavaScript envoie le total au serveur. » **Diagnostic :** un visiteur peut envoyer un total de 1 €. **Correction :** le serveur recalcule tout à partir des produits.

> **Piège n°2** : écrire du SQL dans la vue. **Copie fautive :** « C'est plus rapide à coder. » **Diagnostic :** la même requête se recopie dans dix pages. **Correction :** un dépôt, appelé par le métier.

> **Piège n°3** : gonfler le contrôleur. **Copie fautive :** « Je vérifie le stock ici, juste avant d'appeler. » **Diagnostic :** l'application mobile, qui passe ailleurs, oublie la règle. **Correction :** la règle va dans le service.

> **Piège n°4** : interroger la base dans une boucle. **Copie fautive :** « Pour chaque commande, je cherche le client. » **Diagnostic :** 100 commandes font 101 requêtes. **Correction :** une jointure, ou une liste d'identifiants.

> **Piège n°5** : renvoyer l'erreur brute. **Copie fautive :** « J'affiche le message de la base au client. » **Diagnostic :** le message dévoile le nom des tables. **Correction :** un message clair pour le client, le détail dans le journal.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À chaque ligne sa couche

**Difficulté : 1/5**

**Énoncé.** Placez chaque tâche dans la présentation, le métier ou les données :

1. afficher le prix avec deux décimales et le signe € ;
2. refuser une commande de plus de 50 articles ;
3. lire la fiche d'un client dans la base ;
4. choisir la langue de la page ;
5. calculer la taxe d'une facture.

**Solution**

- **Présentation :** tâches 1 et 4.
- **Métier :** tâches 2 et 5.
- **Données :** tâche 3.

**Un contrôle.** Remplacez le site par une application mobile. Les tâches 1 et 4 changent, les règles 2 et 5 restent.

## Exercice 2 — Remettre le trajet en ordre

**Difficulté : 2/5**

**Énoncé.** Un client ouvre la fiche d'un produit. Remettez les étapes dans l'ordre et dites quel élément agit :

- a. la page HTML est fabriquée ;
- b. la demande `GET /produits/12` arrive ;
- c. la fiche est lue dans la base ;
- d. le prix remisé est calculé.

**Solution**

1. **b, le contrôleur** reçoit la demande.
2. **c, le dépôt** lit la fiche, à la demande du modèle.
3. **d, le modèle** calcule le prix remisé.
4. **a, la vue** fabrique la page.

## Exercice 3 — Cinq en stock, huit demandés

**Difficulté : 2/5**

**Énoncé.** Il reste 5 croissants. Une demande en veut 8.

1. Quelle couche refuse ?
2. Quel code HTTP reçoit le navigateur, et qui le choisit ?
3. Deux clients demandent 3 croissants au même instant. Comment éviter un stock négatif ?

**Solution**

1. **Le métier.** C'est lui qui connaît la règle « on ne vend pas plus que le stock ».
2. **409, choisi par le contrôleur.** Il traduit « stock insuffisant ». Le code 400 conviendrait à une demande mal écrite.
3. **Vérifier et baisser le stock d'un seul geste.** Par exemple : `UPDATE stock SET quantite = quantite - 3 WHERE produit_id = 12 AND quantite >= 3`. Si aucune ligne ne change, la commande est refusée. Le cours [transactions](../bases-de-donnees/transactions-acces-simultanes.md) détaille ce cas.

## Exercice 4 — Où part le temps ?

**Difficulté : 3/5**

**Énoncé.** Une page met 800 ms : 100 ms de réseau, 50 ms de présentation, 200 ms de métier et 450 ms de base de données.

1. Quelle part du temps la base prend-elle ?
2. On rend la base 3 fois plus rapide. Combien de temps prend la page ?
3. On rend plutôt la présentation 10 fois plus rapide. Comparez.

**Solution**

1. **56 %.** $450/800 = 0{,}5625$.
2. **500 ms.** La base passe à 150 ms, et le reste garde ses 350 ms.
3. **755 ms.** La présentation passe de 50 à 5 ms. Un gain spectaculaire sur une petite part se voit à peine.

![Temps de la page en trois cas : 800 millisecondes au départ, 500 avec une base trois fois plus rapide, 755 avec une présentation dix fois plus rapide](img/trois-ex-temps.svg)

**Sur le graphe.**

- **Partie rouge.** La base domine : c'est elle qu'il faut traiter.
- **Partie verte.** La présentation compte peu.
- **Interprétation.** On mesure d'abord, puis on améliore la plus grosse part.

## Exercice 5 — Cent une requêtes

**Difficulté : 3/5**

**Énoncé.** La page « Mes commandes » affiche 100 commandes et leur client. L'aller-retour vers la base dure 2 ms. Chaque ligne lue coûte 0,02 ms.

1. Combien de temps prend le code qui fait une requête par commande ?
2. Combien prend une jointure ?
3. Écrivez cette jointure.
4. Retrouvez l'écart avec la formule du cours.

**Solution**

1. **206 ms.** $101 \times 2 + 200 \times 0{,}02 = 202 + 4$.
2. **6 ms.** $2 + 4$.
3. **La requête :**

```sql
SELECT o.numero, o.date_commande, c.nom
FROM commande AS o
JOIN client AS c ON c.client_id = o.client_id
ORDER BY o.date_commande DESC
LIMIT 100;
```

4. **200 ms.** $n\,r = 100 \times 2$, et $206 - 6 = 200$.

## Exercice 6 — Un gros serveur ou deux moyens ?

**Difficulté : 4/5**

**Énoncé.** La boutique grandit. Offre 1 : un gros serveur à 150 € par mois. Offre 2 : deux serveurs moyens à 40 € chacun, plus un répartiteur de charge à 15 €. Chaque offre supporte la charge.

1. Comparez les prix.
2. Que se passe-t-il si un serveur tombe ?
3. Le panier est gardé dans la mémoire du serveur. Que va remarquer un client avec l'offre 2 ? Comment corriger ?
4. Quel élément reste unique dans l'offre 2 ?

**Solution**

1. **95 € contre 150 €.** $2 \times 40 + 15 = 95$.
2. **Offre 1 :** la boutique est fermée. **Offre 2 :** le second serveur continue, à condition de tenir seul la charge.
3. **Son panier apparaît et disparaît**, selon le serveur qui répond. On range les paniers dans la base ou dans un cache partagé.
4. **Le répartiteur et la base de données.** Il faut aussi les doubler pour supprimer tout point unique de panne. Le cours [monter en charge](monter-en-charge.md) y revient.

## Exercice 7 — Payer moins en achetant plus (exercice pivot : fonctions définies par morceaux)

**Difficulté : 5/5**

**Énoncé.** La boutique annonce : « 10 % de remise dès 100 € d'achat, 15 % dès 200 €, sur tout le panier ».

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) relie une baisse de 10 % à une multiplication par 0,90.

1. Écrivez le prix payé $f(x)$ pour un panier de $x$ euros. Calculez $f(250)$.
2. Comparez $f(95)$ et $f(100)$. Que remarquez-vous ?
3. Démontrez quels paniers sont perdants autour d'un seuil $s$ avec une remise $r$.
4. Proposez une règle sans saut, puis codez les deux dans la couche métier.

**Solution**

1. **Trois morceaux.** $f(x) = x$ si $x < 100$ ; $f(x) = 0{,}90\,x$ si $100 \le x < 200$ ; $f(x) = 0{,}85\,x$ si $x \ge 200$. Donc $f(250) = 212{,}50$ €.

2. **$f(95) = 95$ € et $f(100) = 90$ €.** Le client paie moins en ajoutant un article de 5 €.

::: demonstration

**Données.** Avant le seuil $s$, on paie $x$. Dès le seuil, on paie $(1 - r)\,x$, avec $0 < r < 1$.

**On cherche.** Les paniers $x < s$ qui paient plus que le panier de $s$ euros.

**Raisonnement.** Démonstration directe : on compare le prix d'un panier sous le seuil au prix du seuil.

:::: calcul Comparer au prix du seuil
- [3] Le panier de $s$ euros paie $(1 - r)\,s$.
- [3] Un panier $x < s$ paie $x$.
- [4] Il est perdant si $x > (1 - r)\,s$.
- [1] Les paniers perdants sont donc ceux de l'intervalle :

  $$(1 - r)\,s < x < s$$

::::

**Conclusion.** Cet intervalle a pour largeur $r\,s$, en euros : c'est la remise obtenue au seuil.

:::

3. **Premier seuil :** de 90 à 100 €. **Second seuil :** on passe de 0,90 à 0,85. Un panier est perdant si $0{,}90\,x > 170$, donc de 188,89 € à 200 €.

![Prix payé selon le panier : la courbe saute vers le bas à 100 et à 200 euros ; la règle par tranches monte sans saut](img/trois-ex-remise.svg)

**Sur le graphe.**

- **Ligne rouge.** Elle tombe de 100 à 90 €, puis de 180 à 170 €.
- **Ligne verte.** La remise porte seulement sur la tranche qui dépasse.
- **Interprétation.** Une ligne qui monte toujours ne crée aucun panier perdant.

4. **La remise par tranches.** Rien jusqu'à 100 €, 10 % sur la part entre 100 et 200 €, 15 % sur la part au-delà. Pour 250 € : $100 + 90 + 42{,}50 = 232{,}50$ €. Le client paie plus qu'avec la première règle : c'est un choix commercial, à faire valider.

```python run
def whole_basket(cents):
    """Discount on the whole basket: the price can drop."""
    rate = 15 if cents >= 20_000 else 10 if cents >= 10_000 else 0
    return cents * (100 - rate) // 100


def by_slices(cents):
    """Discount on each slice: the price never drops."""
    low = min(cents, 10_000)
    middle = min(max(cents - 10_000, 0), 10_000)
    high = max(cents - 20_000, 0)
    return low + middle * 90 // 100 + high * 85 // 100


def losing(rule):
    """Baskets, in euros, that cost more than a bigger one."""
    prices = [rule(euros * 100) for euros in range(301)]
    return [x for x in range(300) if prices[x] > min(prices[x + 1:])]


for euros in (95, 100, 195, 200, 250):
    pair = [f"{rule(euros * 100) / 100:.2f}".replace(".", ",")
            for rule in (whole_basket, by_slices)]
    print(euros, "€ : panier entier", pair[0], "| tranches", pair[1])
print("perdants, panier entier :", losing(whole_basket))
print("perdants, tranches :", losing(by_slices))
```

**Ce que cela représente.**

- **Données.** Un seuil $s$ et un taux de remise $r$.
- **Méthode.** On cherche les $x < s$ qui vérifient $x > (1 - r)\,s$.
- **Résultat.** Les paniers perdants vérifient $(1 - r)\,s < x < s$.
- **Interprétation.** Une règle rangée dans une seule couche se teste, se discute et se corrige en un seul endroit.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Citez les trois couches et leur rôle.
2. Qui reçoit la demande dans MVC ?
3. Pourquoi le serveur recalcule-t-il le prix affiché par la page ?
4. Une liste de 100 lignes lance 101 requêtes. Que faites-vous ?
5. Vous voulez que le métier ignore complètement la base de données. Quelle architecture va plus loin que les trois couches, et quel cours l'explique ?

**Solution**

1. **Présentation, métier, données : montrer, décider, garder.** À revoir : [Trois métiers dans une application](#trois-metiers-dans-une-application).
2. **Le contrôleur.** À revoir : [MVC, trois rôles côté serveur](#mvc-trois-roles-cote-serveur).
3. **Le visiteur peut modifier ce que son navigateur envoie.** À revoir : [Une règle, un seul endroit](#une-regle-un-seul-endroit).
4. **Une jointure, donc une seule requête.** À revoir : [Compter les allers-retours vers la base](#compter-les-allers-retours-vers-la-base).
5. **L'architecture hexagonale.** Les données dépendent alors du métier. À revoir : [ports et adaptateurs](../conception-logicielle/architecture-hexagonale.md).

## L'essentiel

- La présentation montre, le métier décide, les données gardent.
- Le contrôleur reste court et ne contient aucune règle.
- Le serveur refait toujours les calculs importants.
- On améliore la couche la plus lente, après l'avoir mesurée.
- Un serveur sans état se remplace et se multiplie.
- Deux formules :
  - $\boldsymbol{\Delta T = n\,r}$ pour le temps perdu par une requête dans une boucle
  - $\boldsymbol{(1 - r)\,s < x < s}$ pour les paniers perdants d'une remise au seuil $s$
- Image mentale : le restaurant. Le serveur prend la commande, le cuisinier applique la recette, le magasinier tient la réserve.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Ranger une ligne de code | imaginer l'application mobile | Une règle, un seul endroit |
| Traduire une erreur métier | le contrôleur choisit le code HTTP | Les dépendances descendent |
| Accélérer une liste | une jointure au lieu d'une boucle | Compter les allers-retours |
| Choisir quoi optimiser | mesurer la part de chaque couche | Exercice 4 |
| Ajouter un serveur | sortir le panier de la mémoire | Garder les serveurs sans mémoire |
| Éviter une remise absurde | remise par tranches | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Junwen Yang et ses coauteurs, *How not to structure your database-backed web applications*, université de Chicago, 2018](http://hyperloop.cs.uchicago.edu/220-HowNotStructure.pdf) : les erreurs d'accès aux données dans douze applications réelles.
- [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, MIT, 2009](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/) : modularité et couches.
- [Django, vue d'ensemble](https://docs.djangoproject.com/fr/5.2/intro/overview/) : un exemple concret de modèle, de vue et de gabarit.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [MDN, le modèle MVC](https://developer.mozilla.org/fr/docs/Glossary/MVC) : une définition courte et illustrée.
- [Vidéos : architecture trois tiers et MVC (YouTube)](https://www.youtube.com/results?search_query=architecture+3+tiers+mvc+cours)
