---
id: Timmy-IND-FLQ-PREV-001
titre: Prévoir la demande, et mesurer de combien on se trompe
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, prévision, moyenne mobile, lissage exponentiel, biais, tendance, saisonnalité]
metiers: [Approvisionnement et logistique, Méthodes]
ordre: 1
resume: Combien de filtres faudra-t-il le mois prochain ? Personne ne le sait, et il faut pourtant commander aujourd'hui. Ce cours apprend à prévoir avec trois méthodes simples, à mesurer leur erreur sur le passé, puis à repérer celle qui se trompe toujours dans le même sens. L'erreur mesurée devient un stock de sécurité.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [calcul des besoins (MRP)](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md), [statistiques descriptives](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) (fil 4), [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) (fil 1) · **Sert à** : [lot économique de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md), [calculer la capacité d'une ligne](../fil-3-acquisition-et-integration/calculer-capacite-ligne.md) (conception industrielle)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, parcours Management de process industriel (MPI), ressource R6.MPI.08 « Management » : « Mettre en œuvre les méthodes de prévisions commerciales »

**À la fin de ce cours, vous saurez :**

- prévoir avec une moyenne mobile (exercice 1) ;
- prévoir avec un lissage exponentiel (exercices 2 et 4) ;
- calculer un biais et une erreur absolue moyenne (exercice 3) ;
- tenir compte des saisons, puis fixer un stock de sécurité (exercices 5 et 6) ;
- expliquer pourquoi un lissage court toujours derrière une hausse (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** L'entreprise et les valeurs des exemples sont inventées.

# Ce que la notion représente

## Le boulanger du dimanche

Un boulanger pétrit le samedi soir pour le dimanche. Il ne connaît pas encore ses clients. Il regarde les dimanches passés : 210, 190, 205, 195 baguettes. Il en prépare 200.

Il se trompera de quelques baguettes. Ce n'est pas grave, à deux conditions : connaître la taille habituelle de l'erreur, et ne pas se tromper toujours du même côté.

Une **prévision** est donc un couple : une valeur, et une erreur habituelle.

::: facile
Prévoir, c'est regarder le passé.
On se trompe toujours un peu.
On note de combien on se trompe.
:::

## Ce que contient un historique

![Un historique se décompose en trois : un niveau, une tendance, des saisons, plus du hasard](img/prev-composantes.svg)

**Sur le schéma.**

- **Niveau.** La valeur autour de laquelle on tourne.
- **Tendance.** Une hausse ou une baisse régulière.
- **Saison.** Un motif qui revient : chaque lundi, chaque été.
- **Interprétation.** Le hasard s'ajoute à tout cela. Aucune méthode ne le prévoit. Une bonne méthode l'ignore.

::: facile
Le niveau, c'est la valeur habituelle.
La tendance monte ou descend.
La saison revient à date fixe.
Le hasard est imprévisible.
:::

## Écouter le passé récent, sans paniquer

La demande vaut 100 depuis des mois. Ce mois-ci, elle vaut 140. Est-ce un accident, ou un nouveau client ?

- Une méthode **réactive** suit tout de suite. Si c'était un accident, elle fait commander trop.
- Une méthode **stable** bouge à peine. Si c'est un nouveau client, elle met des mois à comprendre.

Aucun réglage ne réunit ces qualités. On choisit selon le coût de chaque erreur, et on l'essaie sur le passé.

::: facile
Une méthode nerveuse suit tout, même les accidents.
Une méthode calme comprend en retard.
On choisit l'une ou l'autre.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Horizon | combien de temps à l'avance on prévoit | un mois |
| Erreur | le réel moins le prévu | 22 − 19 = +3 |
| Biais | la moyenne des erreurs, avec leur signe | +1,8 : on prévoit trop bas |
| Erreur absolue moyenne (MAD) | la taille habituelle de l'erreur, sans son signe | 1,8 filtre |
| Essai rétrospectif | rejouer la méthode sur le passé connu | mois 4 à 12 |

::: facile
Erreur : le réel moins le prévu.
Biais : se tromper toujours du même côté.
On teste une méthode sur le passé.
:::

# Les règles et les outils

## La moyenne mobile

On note $x_t$ la demande du mois $t$, et $p_{t+1}$ la prévision du mois suivant. On prend la moyenne des $n$ derniers mois : $p_{t+1} = \dfrac{x_t + x_{t-1} + \dots + x_{t-n+1}}{n}$.

Avec 27, 26 et 28 filtres, la prévision est $p = 81/3 = 27$ filtres. Un grand $n$ calme la prévision ; un petit $n$ la rend réactive.

## Le lissage exponentiel

On corrige la dernière prévision d'une partie $\alpha$ de son erreur, avec $\alpha$ entre 0 et 1 :

$$p_{t+1} = p_t + \alpha\,(x_t - p_t)$$

La même formule s'écrit aussi $p_{t+1} = \alpha\,x_t + (1 - \alpha)\,p_t$. On garde **un seul nombre** en mémoire par article, contre $n$ pour la moyenne mobile.

::: demonstration Le lissage est une moyenne de tout le passé

**Données.** Une première prévision $p_1$, un réglage $\alpha$ entre 0 et 1, et la règle $p_{t+1} = \alpha\,x_t + (1 - \alpha)\,p_t$. On pose $c = 1 - \alpha$.

**On cherche.** Le poids de chaque demande passée dans $p_{t+1}$.

**Raisonnement.** Démonstration directe : on remplace chaque prévision par la précédente, puis on additionne les poids.

:::: calcul Remonter le temps
- [3] On remplace $p_t$ par $\alpha\,x_{t-1} + c\,p_{t-1}$ : $p_{t+1} = \alpha\,x_t + \alpha\,c\,x_{t-1} + c^2\,p_{t-1}$.
- [3] On continue jusqu'au premier mois : le mois situé $k$ mois avant $t$ reçoit le poids $\alpha\,c^k$, et $p_1$ reçoit $c^t$.
- [4] La somme des $t$ poids des demandes est celle d'une suite géométrique : $\alpha\,\dfrac{1 - c^t}{1 - c} = 1 - c^t$, car $1 - c = \alpha$.
- [1] Avec le poids de $p_1$, le total vaut :

  $$(1 - c^t) + c^t = 1$$

::::

**Conclusion.** La prévision est une vraie moyenne pondérée, dans l'unité de la demande. Les poids diminuent quand on remonte dans le passé.

**Source.** [Université Duke, moyennes mobiles et lissages](https://people.duke.edu/~rnau/411avg.htm)

:::

Avec $\alpha = 0{,}3$, les poids sont 30 %, 21 %, 14,7 %, 10,3 %… Le mot « exponentiel » vient de cette décroissance.

## Suivre une tendance : la méthode de Holt

On garde deux nombres par article, que l'on corrige chaque mois :

- **le niveau** : $L_t = \alpha\,x_t + (1 - \alpha)\,(L_{t-1} + T_{t-1})$ ;
- **la pente** : $T_t = \beta\,(L_t - L_{t-1}) + (1 - \beta)\,T_{t-1}$, avec son propre réglage $\beta$.

La prévision à $h$ mois prolonge la droite : $p_{t+h} = L_t + h\,T_t$.

## Mesurer l'erreur

L'erreur du mois est $e_t = x_t - p_t$. Sur $m$ mois, on calcule deux nombres.

- **Le biais** vaut $\frac{1}{m}\sum e_t$. Il doit rester proche de zéro. S'il est positif, on prévoit trop bas.
- **La MAD** vaut $\frac{1}{m}\sum |e_t|$. Elle donne l'erreur habituelle, en pièces.

Si les erreurs suivent une loi normale centrée, leur écart type vaut environ $1{,}25 \times \text{MAD}$. Ce lien sert à calculer le stock de sécurité.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Statistiques<br/>descriptives"] --> C["Prévoir<br/>la demande<br/>(BAC+3)"]
    B["Suites<br/>et limites"] --> C
    C --> D["Calcul<br/>des besoins (MRP)"]
    C --> E["Stock<br/>de sécurité"]
```

La prévision donne le programme de livraison. Le [calcul des besoins](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md) en tire les commandes. Une erreur au départ se retrouve à tous les étages de la nomenclature.

# Exemple travaillé

**Combien de filtres pour janvier ?** Un atelier change ses filtres d'aspiration selon l'encrassement. Voici sa consommation, de janvier à décembre : 18, 20, 19, 22, 21, 24, 23, 25, 24, 27, 26, 28.

**Étape 1, regarder.** La moyenne de l'année vaut 23,1. Les trois derniers mois tournent autour de 27. La consommation monte : la moyenne de l'année raconte le passé.

**Étape 2, essayer trois méthodes sur le passé.** On fait comme si l'on ne connaissait pas l'avenir, puis on compare. Les neuf mois d'avril à décembre servent d'essai.

| Méthode | Biais | MAD | Prévision de janvier |
|---|---|---|---|
| Moyenne mobile sur 3 mois | +1,78 | 1,78 | 27,0 |
| Lissage, $\alpha = 0{,}3$ | +2,61 | 2,61 | 25,8 |
| Holt, $\alpha = 0{,}3$ et $\beta = 0{,}1$ | −0,29 | 1,00 | 28,8 |

**Étape 3, lire le biais.** Pour les deux premières, le biais est **égal** à la MAD : aucune erreur n'est négative. Elles ont prévu trop bas, ou juste, pendant neuf mois.

**Étape 4, décider.** On retient Holt. On prévoit 29 filtres, avec une erreur habituelle d'un filtre.

![Consommation réelle et prévisions ; le lissage reste sous la courbe, Holt la suit](img/prev-methodes.svg)

**Sur le graphe.**

- **Points noirs.** La consommation réelle.
- **Ligne orange.** Le lissage simple, toujours en dessous.
- **Ligne verte.** La méthode de Holt, tantôt au-dessus, tantôt en dessous.
- **Interprétation.** Une bonne prévision traverse le nuage de points. Une prévision biaisée le longe.

```python run
DEMAND = [18, 20, 19, 22, 21, 24, 23, 25, 24, 27, 26, 28]


def moving_average(data, n):
    return [None] * n + [sum(data[i - n:i]) / n
                         for i in range(n, len(data) + 1)]


def smoothing(data, alpha):
    forecast = [data[0]]
    for x in data:
        forecast.append(forecast[-1] + alpha * (x - forecast[-1]))
    return forecast


def holt(data, alpha, beta, level, slope):
    forecast = []
    for x in data:
        forecast.append(level + slope)
        new = alpha * x + (1 - alpha) * (level + slope)
        slope = beta * (new - level) + (1 - beta) * slope
        level = new
    return forecast + [level + slope]


def score(forecast, start=3):
    errors = [x - p for x, p in zip(DEMAND[start:], forecast[start:])]
    m = len(errors)
    return sum(errors) / m, sum(abs(e) for e in errors) / m


methods = {"moyenne mobile": moving_average(DEMAND, 3),
           "lissage": smoothing(DEMAND, 0.3),
           "Holt": holt(DEMAND, 0.3, 0.1, 17, 1)}
for name, forecast in methods.items():
    bias, mad = score(forecast)
    print(f"{name} : biais {bias:+.2f}, MAD {mad:.2f},".replace(".", ","),
          f"prochain mois {forecast[-1]:.1f}".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : donner la prévision seule. **Copie fautive :** « Il faudra 29 filtres. » **Diagnostic :** le magasin commande 29 et manque une fois sur deux. **Correction :** « 29 filtres, à un près en général. »

> **Piège n°2** : oublier le signe des erreurs. **Copie fautive :** « La MAD est de 1,8 filtre, c'est correct. » **Diagnostic :** le biais vaut aussi +1,8 : la méthode est toujours en retard. **Correction :** calculer les deux nombres.

> **Piège n°3** : régler la méthode sur les mois qui servent à la juger. **Copie fautive :** « Avec α = 0,83, l'erreur passée est minimale. » **Diagnostic :** on a appris le hasard par cœur. **Correction :** régler sur une partie de l'historique, juger sur l'autre.

> **Piège n°4** : prévoir des ventes quand on veut la demande. **Copie fautive :** « Zéro vendu en mai, donc zéro demandé. » **Diagnostic :** le rayon était vide. **Correction :** noter les commandes refusées, ou écarter le mois de rupture.

> **Piège n°5** : oublier ce que l'on sait déjà. **Copie fautive :** « L'historique dit 29. » **Diagnostic :** une deuxième machine démarre en janvier, et tout le monde le sait. **Correction :** corriger à la main, en écrivant la raison.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois mois, ou six ?

**Difficulté : 1/5**

**Énoncé.** Un magasin a vendu 40, 44, 42, 50, 52, 54 joints en six mois.

1. Calculez la prévision du mois 7 avec $n = 3$, puis avec $n = 6$.
2. Laquelle est la plus prudente ici, si une rupture arrête une machine ?

**Solution**

1. **52, puis 47.** $(50 + 52 + 54)/3 = 52$ et $282/6 = 47$.
2. **La première.** Les ventes ont changé de niveau au mois 4. La moyenne sur six mois mélange deux époques.

## Exercice 2 — Un pas, puis deux

**Difficulté : 2/5**

**Énoncé.** La prévision était de 100 pièces. La demande réelle est de 120, puis de 90 le mois suivant. On prend $\alpha = 0{,}2$.

1. Calculez les deux prévisions suivantes.
2. Refaites le calcul avec $\alpha = 0{,}8$.
3. Quel réglage choisir si les 120 et 90 ne sont que du hasard ?

**Solution**

1. **104, puis 101,2.** $100 + 0{,}2 \times 20 = 104$, puis $104 + 0{,}2 \times (90 - 104) = 101{,}2$.
2. **116, puis 95,2.** $100 + 0{,}8 \times 20 = 116$, puis $116 + 0{,}8 \times (90 - 116) = 95{,}2$.
3. **0,2.** L'autre réglage court après chaque accident, et le fournisseur subit des commandes en dents de scie.

## Exercice 3 — Deux méthodes, une même MAD

**Difficulté : 2/5**

**Énoncé.** Sur quatre mois, la méthode A se trompe de +5, −4, +3, −4. La méthode B se trompe de +4, +4, +4, +4.

1. Calculez le biais et la MAD de chaque méthode.
2. Laquelle peut-on corriger en une minute ? Comment ?
3. On ajoute un mois où B se trompe de +20. Quelle mesure change le plus ?

**Solution**

1. **A : biais 0, MAD 4. B : biais +4, MAD 4.**
2. **B.** On ajoute 4 à chaque prévision, et l'erreur disparaît. Celle de A est du hasard.
3. **La racine de l'erreur quadratique moyenne**, si on la calcule : elle passe de 4 à 9,6, car les erreurs sont mises au carré. La MAD passe de 4 à 7,2. On prend la première quand une grosse erreur coûte beaucoup plus cher que plusieurs petites.

## Exercice 4 — Combien de mois pour comprendre ?

**Difficulté : 3/5**

**Énoncé.** La demande valait 100. Un client arrive : elle vaut maintenant 140, tous les mois. La prévision part de 100.

1. Montrez que l'écart entre la demande et la prévision est multiplié par $1 - \alpha$ chaque mois.
2. Avec $\alpha = 0{,}2$, au bout de combien de mois l'écart passe-t-il sous 4 pièces ?
3. Même question avec $\alpha = 0{,}5$. Que fait-on en pratique ?

**Solution**

1. **On calcule le nouvel écart.** $140 - p_{t+1} = 140 - p_t - \alpha\,(140 - p_t) = (1 - \alpha)(140 - p_t)$.
2. **11 mois.** On veut $40 \times 0{,}8^k < 4$, donc $0{,}8^k < 0{,}1$. Comme $\ln 0{,}8$ est négatif, l'inégalité change de sens : $k > \ln 0{,}1/\ln 0{,}8 \approx 10{,}3$.
3. **4 mois.** $\ln 0{,}1/\ln 0{,}5 \approx 3{,}3$. En pratique, on n'attend pas : on sait qu'un client est arrivé, donc on remet la prévision à 140 à la main.

## Exercice 5 — Quatre trimestres inégaux

**Difficulté : 4/5**

**Énoncé.** Voici les ventes par trimestre. Année 1 : 100, 80, 120, 90. Année 2 : 110, 88, 132, 99.

1. Calculez la moyenne de chaque trimestre, puis la moyenne générale.
2. Le coefficient saisonnier est leur rapport. Calculez les quatre.
3. On attend 472 ventes l'année prochaine. Prévoyez chaque trimestre.
4. Un collègue applique un lissage simple sur les huit valeurs. Que va-t-il se passer ?

**Solution**

1. **105, 84, 126, 94,5, et 102,375 en général.**
2. **1,026 ; 0,821 ; 1,231 ; 0,923.** Leur somme vaut 4 : c'est la vérification.
3. **121, 97, 145 et 109.** On part de $472/4 = 118$ et on multiplie par chaque coefficient. Le total redonne 472.
4. **Il prévoira trop haut après le trimestre 3, trop bas après le trimestre 2.** Le lissage prend la saison pour du hasard. On divise d'abord par le coefficient, on lisse, puis on remultiplie.

![Coefficients saisonniers des quatre trimestres, autour de 1](img/prev-ex-saisons.svg)

**Sur le graphe.**

- **Barres.** Le coefficient de chaque trimestre.
- **Ligne pointillée.** La valeur 1, un trimestre moyen.
- **Interprétation.** Le troisième trimestre vend 23 % de plus que la moyenne. Il se prépare au deuxième.

## Exercice 6 — De l'erreur au stock

**Difficulté : 4/5**

**Énoncé.** On reprend les filtres de l'exemple. Le fournisseur livre en un mois. On accepte de manquer 2,5 % du temps : le coefficient de la loi normale est alors 1,96.

1. Calculez le stock de sécurité avec Holt (MAD de 1,00).
2. Calculez-le avec le lissage (MAD de 2,61), sans rien corriger. Pourquoi ce calcul est-il faux ?
3. Un filtre coûte 80 €, et garder du stock coûte 20 % par an. La méthode de Holt vaut-elle l'effort ?

**Solution**

1. **3 filtres.** $1{,}96 \times 1{,}25 \times 1{,}00 = 2{,}45$, arrondi au-dessus.
2. **7 filtres.** $1{,}96 \times 1{,}25 \times 2{,}61 \approx 6{,}4$. La formule suppose des erreurs centrées sur zéro. Ici, le biais vaut +2,61. Il fallait d'abord changer de méthode.
3. **Pour cet article seul, à peine.** Quatre filtres de moins font 320 €, donc 64 € par an. Pour 2 000 articles gérés par le même programme, la réponse change.

Une erreur mesurée sur un mois ne vaut que pour un délai d'un mois. Pour quatre mois de délai, l'écart type est à peu près doublé, si les erreurs sont indépendantes : c'est la racine de 4.

## Exercice 7 — Le retard qui ne se rattrape jamais (exercice pivot : suites)

**Difficulté : 5/5**

**Énoncé.** La demande monte de $b$ pièces chaque mois, sans hasard : $x_{t+1} = x_t + b$. On prévoit avec un lissage simple. On note $e_t = x_t - p_t$ le retard de la prévision.

**Rappel.** Le cours [suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md) étudie les suites géométriques : si $0 < q < 1$, alors $q^t$ tend vers 0.

1. Démontrez que $e_{t+1} = (1 - \alpha)\,e_t + b$.
2. Trouvez la limite du retard.
3. Calculez-la pour $b = 0{,}9$ et $\alpha = 0{,}3$. Comparez avec le biais de l'exemple.
4. Peut-on supprimer ce retard en augmentant $\alpha$ ?

**Solution**

1. **On écrit le retard du mois suivant.** $e_{t+1} = x_t + b - p_t - \alpha\,(x_t - p_t) = (1 - \alpha)\,e_t + b$.

::: demonstration

**Données.** La suite $e_{t+1} = (1 - \alpha)\,e_t + b$, avec $0 < \alpha < 1$.

**On cherche.** La limite de $e_t$.

**Raisonnement.** Démonstration directe : on retire la valeur fixe, et il reste une suite géométrique.

:::: calcul Se ramener à une suite géométrique
- [3] La valeur fixe $\ell$ vérifie $\ell = (1 - \alpha)\,\ell + b$, donc $\alpha\,\ell = b$ et $\ell = b/\alpha$.
- [3] On pose $u_t = e_t - \ell$. En soustrayant les deux égalités, on trouve $u_{t+1} = (1 - \alpha)\,u_t$.
- [4] Donc $u_t = (1 - \alpha)^{t-1}\,u_1$. Comme $0 < 1 - \alpha < 1$, cette suite tend vers 0.
- [1] Le retard tend vers :

  $$\ell = \frac{b}{\alpha}$$

::::

**Conclusion.** Le retard se stabilise à $b/\alpha$ pièces. Il ne disparaît jamais.

**Source.** [Université Duke, moyennes mobiles et lissages](https://people.duke.edu/~rnau/411avg.htm)

:::

2. **La limite est $b/\alpha$**, quelle que soit la première prévision.

3. **3 filtres.** $0{,}9/0{,}3 = 3$. Le biais mesuré était de 2,61, car le retard partait de zéro et montait encore.

4. **On le réduit, sans l'annuler.** Avec $\alpha = 1$, il vaut encore $b$. Et la prévision recopie alors tout le hasard du dernier mois. Il faut une méthode qui connaît la pente : Holt.

![Le retard du lissage monte puis se stabilise à b/alpha : 3 pour alpha = 0,3 et 1,8 pour alpha = 0,5](img/prev-ex-retard.svg)

**Sur le graphe.**

- **Points orange.** Le retard avec $\alpha = 0{,}3$ : il plafonne à 3.
- **Points bleus.** Le retard avec $\alpha = 0{,}5$ : il plafonne à 1,8, plus vite.
- **Interprétation.** Le plafond est un biais permanent. Un biais constant sur plusieurs mois révèle une tendance oubliée.

```python run
SLOPE = 0.9


def lag(alpha, months):
    """Lag of simple smoothing behind a steady rise."""
    demand, forecast, lags = 18.0, 18.0, []
    for _ in range(months):
        lags.append(demand - forecast)
        forecast += alpha * (demand - forecast)
        demand += SLOPE
    return lags


for alpha in (0.3, 0.5, 1.0):
    values = lag(alpha, 40)
    print(f"alpha {alpha} : retard {values[5]:.2f} au mois 6,"
          f" {values[-1]:.2f} au mois 40,"
          f" formule {SLOPE / alpha:.2f}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Une hausse $b$ par mois et un réglage $\alpha$.
- **Méthode.** On étudie la suite $e_{t+1} = (1 - \alpha)\,e_t + b$.
- **Résultat.** $\ell = b/\alpha = 3$ filtres de retard permanent.
- **Interprétation.** Le défaut vient de la méthode, et aucun réglage ne le corrige. On change de modèle.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que faut-il donner avec une prévision ?
2. Que fait un grand $\alpha$ ?
3. La MAD vaut 6 et le biais +6. Que dites-vous ?
4. Pourquoi essayer une méthode sur le passé avant de l'utiliser ?
5. La prévision est faite. Quel cours en tire les commandes, pièce par pièce ?

**Solution**

1. **Son erreur habituelle.** À revoir : [Le boulanger du dimanche](#le-boulanger-du-dimanche).
2. **Il rend la prévision réactive, et nerveuse.** À revoir : [Écouter le passé récent, sans paniquer](#ecouter-le-passe-recent-sans-paniquer).
3. **On prévoit toujours trop bas : la méthode ne convient pas.** À revoir : [Mesurer l'erreur](#mesurer-l-erreur).
4. **On connaît la réponse, donc on peut compter ses erreurs.** À revoir : [Exemple travaillé](#exemple-travaille).
5. **Le calcul des besoins.** À revoir : [MRP](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md).

## L'essentiel

- Une prévision se donne avec son erreur habituelle.
- On compare les méthodes sur le passé, avec le biais et la MAD.
- Un biais durable révèle une tendance ou une saison oubliée.
- Ce que l'on sait déjà se corrige à la main, par écrit.
- Trois formules :
  - $\boldsymbol{p_{t+1} = p_t + \alpha\,(x_t - p_t)}$ pour le lissage
  - $\boldsymbol{p_{t+h} = L_t + h\,T_t}$ avec une tendance
  - $\boldsymbol{\ell = b/\alpha}$ pour le retard du lissage
- Image mentale : conduire en regardant le rétroviseur. En ligne droite, cela passe. Dans un virage, il faut lever les yeux.

# Récapitulatif / antisèche

| Ce que je vois | Méthode | À surveiller |
|---|---|---|
| Un niveau stable et du hasard | lissage, $\alpha$ de 0,1 à 0,3 | la MAD |
| Une hausse ou une baisse régulière | Holt | le biais |
| Un motif qui revient | coefficients saisonniers | leur somme |
| Un changement brutal et connu | correction à la main | la raison écrite |
| Des mois sans vente | commandes refusées, ou mois écarté | les ruptures |
| Un stock de sécurité à fixer | $1{,}25 \times \text{MAD}$, puis loi normale | un biais proche de zéro |

# Ressources et liens

## Sources du cours

- [Hyndman et Athanasopoulos, *Forecasting: Principles and Practice*](https://otexts.com/fpp3/) : le manuel de référence, en ligne et en anglais. Voir [le lissage exponentiel et Holt](https://otexts.com/fpp3/ses.html) et [la mesure des erreurs](https://otexts.com/fpp3/accuracy.html).
- [Institut de mesure américain (NIST), le lissage exponentiel](https://www.itl.nist.gov/div898/handbook/pmc/section4/pmc43.htm) : son manuel de statistiques industrielles.
- [Université Duke, moyennes mobiles et lissages](https://people.duke.edu/~rnau/411avg.htm) : le retard de chaque méthode, avec des exemples.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : prévision de la demande et lissage exponentiel (YouTube)](https://www.youtube.com/results?search_query=prevision+de+la+demande+lissage+exponentiel+holt+cours)
- [Calcul des besoins (MRP)](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md) : l'étape suivante.
