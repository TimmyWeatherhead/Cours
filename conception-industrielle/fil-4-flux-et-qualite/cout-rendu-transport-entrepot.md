---
id: Timmy-IND-FLQ-REND-004
titre: Coût rendu, transport et entrepôt, le vrai prix d'une pièce qui voyage
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, chaîne logistique, incoterm, coût rendu, transport, entrepôt, stock en transit]
metiers: [Approvisionnement et logistique, Acquisition de moyens industriels, Qualité fournisseurs]
ordre: 4
resume: Un filtre coûte 80 € en Allemagne et 55 € en Asie. L'affaire semble entendue. Mais le second voyage cinq semaines, passe la douane, dort en stock et peut arriver en retard. Ce cours apprend à calculer le coût rendu à l'atelier, à savoir qui paie si le conteneur tombe à l'eau, à choisir entre l'avion et le bateau, puis à placer un entrepôt.
---

> **Fil rouge 4 (flux et qualité en production)** · **Vient de** : [ordonnancer un atelier](ordonnancer-un-atelier.md), [lot économique de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md) (fil 6 de mathématiques) · **Sert à** : [négociation et coût complet](../../management-de-projet/fil-1-predictif/negociation-cout-complet.md) (management de projet), [consulter les fournisseurs](../fil-3-acquisition-et-integration/exigences-consultation-fournisseurs.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, parcours Management de process industriel (MPI), ressource R6.MPI.08 « Management », partie « Supply chain » : « Gérer les entrepôts et les transports » et « mesurer les performances de la chaîne logistique globale »

**À la fin de ce cours, vous saurez :**

- dire qui paie et qui porte le risque pendant le voyage (exercice 1) ;
- mesurer la ponctualité d'un fournisseur (exercice 2) ;
- calculer un coût rendu, douane comprise (exercice 3) ;
- choisir un mode de transport en comptant le stock qui voyage (exercices 4 et 6) ;
- ranger et placer un entrepôt (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les entreprises, les prix, les délais et les taux de droits de douane des exemples sont inventés. Le vrai taux dépend du produit et de son pays d'origine.

# Ce que la notion représente

## Le canapé en promotion

Un canapé coûte 400 € au magasin du coin, livraison comprise. Le même vaut 300 € dans un entrepôt à 200 km. Il faut louer une camionnette, faire le plein, trouver un ami costaud et perdre un samedi. S'il se déchire sur l'autoroute, c'est pour vous.

Le prix de l'étiquette ne se compare donc pas. On compare le prix du canapé **dans le salon**.

En usine, on parle de **coût rendu** : tout ce que l'on a dépensé quand la pièce est prête à servir, dans l'atelier.

::: facile
Le prix affiché cache des frais.
On ajoute le voyage, la douane et le stockage.
On compare les prix à l'arrivée.
:::

## Les étapes d'un voyage

![Le trajet d'une pièce, de l'usine du fournisseur à l'atelier, avec les postes de coût de chaque étape](img/rendu-trajet.svg)

**Sur le schéma.**

- **Avant le port.** Emballage, camion, formalités d'export.
- **Transport principal.** Bateau, avion, train ou camion, et l'assurance.
- **Arrivée.** Droits de douane, puis camion jusqu'à l'atelier.
- **Réception.** Déchargement, contrôle, rangement.
- **Interprétation.** À chaque étape, deux questions : qui paie ? Et si la marchandise est perdue, pour qui est la perte ?

::: facile
La pièce passe par plusieurs mains.
Chaque étape coûte de l'argent.
Chaque étape prend du temps.
:::

## Qui paie, et qui perd en cas d'accident

Le vendeur et l'acheteur règlent ces deux questions avec un code de trois lettres, l'**Incoterm**, suivi d'un lieu. Les règles 2020 en comptent onze. En voici six.

| Code | Le vendeur paie jusqu'à | Le risque passe à l'acheteur |
|---|---|---|
| À l'usine (EXW) | rien : la marchandise est à disposition chez lui | chez le vendeur |
| Franco transporteur (FCA) | la remise au transporteur de l'acheteur | à cette remise |
| Franco à bord (FOB) | le chargement sur le navire (mer seulement) | une fois à bord |
| Port payé, assurance comprise (CIP) | la destination, avec l'assurance | dès la remise au **premier transporteur** |
| Rendu au lieu convenu (DAP) | la destination, avant déchargement | à destination |
| Rendu droits acquittés (DDP) | la destination, douane comprise | à destination |

La ligne CIP surprend : le vendeur paie le voyage, et pourtant le risque est à l'acheteur. **Payer et risquer sont deux choses différentes.**

::: facile
3 lettres et un lieu règlent tout.
Elles disent qui paie.
Elles disent aussi qui perd en cas d'accident.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Coût rendu | tout ce qui est payé jusqu'à l'atelier | 77 € au lieu de 55 € |
| Stock en transit | les pièces achetées qui voyagent encore | 23 filtres en mer |
| Quai | l'endroit où l'on charge et décharge les camions | réception du matin |
| Logiciel d'entrepôt (WMS) | il sait où se trouve chaque lot | allée 4, étage 2 |
| Quarantaine | lot reçu, interdit d'emploi avant contrôle | étiquette rouge |

::: facile
Stock en transit : des pièces payées, encore en route.
Quarantaine : on attend le contrôle avant d'utiliser.
:::

# Les règles et les outils

## Calculer le coût rendu

On additionne, pour une année et pour chaque fournisseur :

- **le prix d'achat**, au lieu fixé par l'Incoterm ;
- **le transport et l'assurance** qui restent à payer ;
- **les droits de douane** ;
- **la réception** : déchargement, contrôle, papiers ;
- **l'argent immobilisé** : stock en transit et stock de sécurité.

La **taxe sur la valeur ajoutée (TVA)** n'est pas dans la liste. Une entreprise qui la récupère la déclare et la déduit en même temps. Elle ne coûte donc rien, et la compter fausse la comparaison.

## La douane, dans le bon ordre

1. La **valeur en douane** part du prix payé. On y ajoute le transport et l'assurance **jusqu'à l'entrée dans l'Union européenne**, s'ils ne sont pas déjà dans le prix.
2. Le droit de douane est un pourcentage de cette valeur.
3. Le trajet du port d'entrée à l'atelier n'entre pas dans la valeur en douane.

## Le prix du stock qui voyage

Des pièces en mer sont payées, ou promises, et ne servent à rien. Ce capital a un coût : un taux $r$ par an, souvent autour de 20 % avec les frais et les risques.

On achète pour $V$ euros par an. Chaque envoi voyage $L$ semaines. Le stock en transit coûte, par an :

$$C_t = r\,V\,\frac{L}{52}$$

::: demonstration Combien vaut ce qui est en route ?

**Données.** Une valeur $V$ achetée par an, un voyage de $L$ semaines, un taux annuel $r$. Une année compte 52 semaines.

**On cherche.** Le coût annuel $C_t$ de l'argent immobilisé pendant les voyages.

**Raisonnement.** Démonstration directe : on suit chaque euro, puis on additionne.

:::: calcul Compter des euros pendant une durée
- [3] Un euro de marchandise reste immobilisé $L/52$ année par voyage.
- [3] L'immobiliser une année coûte $r$. Pendant le voyage, il coûte donc $r\,L/52$.
- [4] Sur l'année, $V$ euros font ce voyage. On multiplie par $V$.
- [1] On obtient :

  $$C_t = r\,V\,\frac{L}{52}$$

::::

**Conclusion.** Le coût est en euros par an. La taille des envois n'intervient pas : un gros conteneur par mois ou un petit par semaine immobilisent la même valeur moyenne en mer.

**Source.** [Université de Washington, performances des systèmes et loi de Little](https://homes.cs.washington.edu/~lazowska/qsp/)

:::

## Mesurer le service rendu

- **Livraisons à l'heure (OTD)** : part des livraisons arrivées à la date promise.
- **Livraisons à l'heure et complètes (OTIF)** : la même part, en ne comptant que les livraisons complètes.

Le second nombre est toujours le plus petit. C'est lui que ressent l'atelier : une livraison à l'heure sans les vis ne sert à rien.

## Ranger un entrepôt

- **Adresser** : chaque emplacement porte un numéro, lu par le logiciel.
- **Rapprocher du quai** ce qui sort souvent.
- **Sortir dans le bon ordre** : le premier entré d'abord, ou la date limite la plus proche pour une colle ou un joint.
- **Séparer** ce qui attend un contrôle. Le logiciel doit refuser la sortie d'un lot en quarantaine.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Calcul<br/>des besoins (MRP)<br/>(BAC+2)"] --> C["Coût rendu,<br/>transport, entrepôt<br/>(BAC+3)"]
    B["Lot économique<br/>de Wilson<br/>(BAC+2)"] --> C
    C --> D["Consulter<br/>les fournisseurs"]
    C --> E["Négociation<br/>et coût complet"]
```

Le [lot de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md) dit combien commander à la fois. Le coût rendu dit chez qui, et par quel chemin.

# Exemple travaillé

**Deux fournisseurs de filtres.** L'atelier en utilise 240 par an. L'argent immobilisé coûte 20 % par an.

| | A, Allemagne | B, Asie |
|---|---|---|
| Prix et Incoterm | 80 € DAP atelier | 55 € FOB port d'Asie |
| Livraisons | 12 par an | 4 par an |
| Transport principal et assurance | compris | 3 000 € par an |
| Droit de douane | aucun, dans l'Union | 3 % |
| Du port à l'atelier | compris | 900 € par an |
| Réception d'une livraison | 30 € | 50 € |
| Durée du voyage | 3 jours | 5 semaines |
| Stock de sécurité | 5 filtres | 30 filtres |

**Étape 1, le prix d'achat.** 19 200 € pour A, 13 200 € pour B. L'écart affiché est de 31 %.

**Étape 2, la douane de B.** La valeur en douane est $13\,200 + 3\,000 = 16\,200$ €. Le droit vaut $0{,}03 \times 16\,200 = 486$ €.

**Étape 3, l'argent immobilisé.** Pour B, le transit coûte $0{,}20 \times 13\,200 \times 5/52 \approx 254$ €. Trente filtres de sécurité, comptés 70 €, coûtent 420 €. Pour A, la sécurité coûte 80 €, et le voyage de trois jours environ 32 €.

**Étape 4, le total.** A revient à **81,97 €** par filtre, et B à **76,92 €**. L'écart réel est de 6 %, soit environ 1 200 € par an.

**Étape 5, décider.** Un seul envoi urgent par avion efface ce gain. On garde B si la qualité est stable et si A accepte de dépanner. Si l'arrêt de la ligne coûte cher, A est le choix raisonnable.

![Coût rendu par filtre chez les deux fournisseurs ; 82 euros contre 77 euros](img/rendu-comparaison.svg)

**Sur le graphe.**

- **Partie bleue.** Le prix d'achat : l'écart paraît énorme.
- **Partie orange.** Tout ce que le prix ne dit pas.
- **Interprétation.** Chez B, il s'ajoute 22 € à un prix de 55 €. Une offre lointaine se juge à l'arrivée.

```python run
YEARLY, RATE = 240, 0.20


def landed_cost(price, freight, duty, inland, deliveries, handling,
                weeks, safety, safety_value):
    purchase = price * YEARLY
    customs = duty * (purchase + freight)
    transit = RATE * purchase * weeks / 52
    stock = RATE * safety * safety_value
    return {"achat": purchase, "transport": freight + inland,
            "douane": customs, "réception": deliveries * handling,
            "immobilisé": transit + stock}


OFFERS = {
    "A": landed_cost(80, 0, 0, 0, 12, 30, 3 / 7, 5, 80),
    "B": landed_cost(55, 3000, 0.03, 900, 4, 50, 5, 30, 70)}
for name, parts in OFFERS.items():
    total = sum(parts.values())
    print(name, ", ".join(f"{k} {v:.0f}" for k, v in parts.items()))
    print(f"  total {total:.0f} euros,",
          f"soit {total / YEARLY:.2f} par filtre".replace(".", ","))
gap = sum(OFFERS["A"].values()) - sum(OFFERS["B"].values())
print(f"écart par an : {gap:.0f} euros")
```

# Pièges classiques

> **Piège classique** : comparer deux prix avec deux Incoterms. **Copie fautive :** « 55 € contre 80 €, on prend le premier. » **Diagnostic :** l'un s'arrête au port d'Asie, l'autre arrive à l'atelier. **Correction :** ramener les deux offres au même lieu.

> **Piège n°2** : compter la TVA comme un coût. **Copie fautive :** « Il faut ajouter 20 % au prix d'Asie. » **Diagnostic :** l'entreprise la déduit. **Correction :** ne garder que les droits de douane.

> **Piège n°3** : croire que celui qui paie le voyage porte le risque. **Copie fautive :** « C'est en CIP, donc le vendeur remplacera la machine tombée à l'eau. » **Diagnostic :** le risque est passé au premier transporteur. **Correction :** lire les deux colonnes, puis vérifier l'assurance.

> **Piège n°4** : écrire l'Incoterm sans lieu. **Copie fautive :** « Conditions : DAP. » **Diagnostic :** rendu où ? Au port, ou au pied de la machine ? **Correction :** le code, l'adresse exacte et l'année : « DAP, 12 rue des Forges, Incoterms 2020 ».

> **Piège n°5** : compter le stock en mer comme disponible. **Copie fautive :** « Il reste 60 filtres, dont 60 sur le bateau. » **Diagnostic :** l'armoire est vide. **Correction :** les noter en réception prévue, avec une date et un doute.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le conteneur est tombé

**Difficulté : 1/5**

**Énoncé.** Une tempête fait tomber un conteneur en pleine mer. Pour qui est la perte, avec chacun de ces contrats ?

1. FOB, port de départ.
2. DAP, atelier de l'acheteur.
3. CIP, atelier de l'acheteur.

**Solution**

1. **L'acheteur.** Le risque est passé une fois la marchandise à bord. Il a dû prendre une assurance.
2. **Le vendeur.** Il porte le risque jusqu'à l'arrivée.
3. **L'acheteur, que l'assurance indemnise.** Le vendeur a payé cette assurance pour lui. Il faut réclamer vite, avec les preuves.

## Exercice 2 — À l'heure, mais incomplet

**Difficulté : 2/5**

**Énoncé.** Sur 200 livraisons, 184 sont arrivées à l'heure. Parmi elles, 10 étaient incomplètes.

1. Calculez les deux indicateurs.
2. Le fournisseur annonce « 92 % de service ». Que répondez-vous ?
3. Une machine a besoin de quatre pièces, venues de quatre fournisseurs à 87 % chacun. Quelle est la chance de tout avoir à l'heure ?

**Solution**

1. **92 % à l'heure, et 87 % à l'heure et complètes.** $184/200$ et $174/200$.
2. **« Vous avez raison, et l'atelier s'est arrêté dix fois de plus. »** On inscrit l'indicateur choisi dans le contrat.
3. **57 %.** $0{,}87^4 \approx 0{,}573$, si les retards sont indépendants. Quatre fournisseurs corrects font un montage en retard presque une fois sur deux.

## Exercice 3 — Une machine passe la frontière

**Difficulté : 3/5**

**Énoncé.** Une machine est achetée 40 000 € FOB. Le bateau coûte 2 800 €, l'assurance 200 €. Le camion du port à l'atelier coûte 900 €. Le droit de douane est de 2,5 %.

1. Calculez la valeur en douane, puis le droit.
2. Calculez le coût rendu.
3. Un collègue ajoute 20 % de TVA. Que devient son total ? Pourquoi le refuser ?

**Solution**

1. **43 000 €, puis 1 075 €.** $40\,000 + 2\,800 + 200$, et $0{,}025 \times 43\,000$. Le camion n'y entre pas.
2. **44 975 €.** $43\,000 + 1\,075 + 900$. Il restera l'installation et les essais.
3. **53 970 €.** Il ajoute 8 995 € que l'entreprise déclare et déduit le même mois. Sa comparaison écarterait à tort toutes les offres lointaines.

## Exercice 4 — L'avion ou le bateau ?

**Difficulté : 3/5**

**Énoncé.** Une pièce de 200 kg manque. L'avion coûte 1 200 € et prend 3 jours. Le bateau coûte 150 € et prend 30 jours.

1. À partir de quel coût d'arrêt par jour l'avion est-il rentable ?
2. L'arrêt coûte 5 000 € par jour. Quelle est la décision ?
3. Par tonne et par kilomètre, on compte 0,8 kg de gaz à effet de serre en avion et 0,01 kg en bateau. Le trajet fait 10 000 km par avion et 20 000 km par mer. Comparez.

**Solution**

1. **39 € par jour.** $(1\,200 - 150)/(30 - 3) = 1\,050/27 \approx 38{,}9$.
2. **L'avion, sans hésiter.** Il évite 27 jours, soit 135 000 €.
3. **1 600 kg contre 40 kg : quarante fois plus.** L'avion se justifie pour dépanner. S'il devient une habitude, le problème est ailleurs : stock de sécurité, prévision, ou pièce sans second fournisseur.

## Exercice 5 — Ranger pour moins marcher

**Difficulté : 3/5**

**Énoncé.** Trois articles sortent 60, 30 et 10 fois par jour. Trois places sont libres, à 10, 30 et 60 m du quai.

1. Quelle distance fait-on par jour avec le meilleur rangement ? Avec le pire ?
2. À 1 m/s, combien de temps cela représente-t-il ?
3. Pour un joint qui se périme, quelle règle de sortie choisir ?

**Solution**

1. **4 200 m et 9 200 m.** Au mieux : $2 \times (60 \times 10 + 30 \times 30 + 10 \times 60)$. Au pire : $2 \times (60 \times 60 + 30 \times 30 + 10 \times 10)$. Le facteur 2 compte l'aller et le retour.
2. **83 minutes d'écart chaque jour.** $5\,000$ s.
3. **La date limite la plus proche sort d'abord.** Un lot arrivé hier peut se périmer avant celui du mois dernier.

## Exercice 6 — Le train, ou le bateau ?

**Difficulté : 4/5**

**Énoncé.** Une entreprise achète pour $V$ euros par an en Asie. Le bateau met 5 semaines et coûte 4 000 € par an. Le train met 2 semaines et coûte 7 500 €. Le taux est de 20 %.

1. Comparez les coûts pour $V = 120\,000$ €.
2. Comparez pour $V = 400\,000$ €.
3. À partir de quelle valeur le train gagne-t-il ?

**Solution**

1. **6 308 € en bateau, 8 423 € en train.** Le transit coûte $0{,}2 \times 120\,000 \times 5/52 \approx 2\,308$ €, contre 923 €.
2. **11 692 € en bateau, 10 577 € en train.**
3. **Environ 303 000 €.** Les trois semaines gagnées doivent payer 3 500 € : $0{,}2\,V \times 3/52 = 3\,500$, donc $V \approx 303\,333$ €.

![Coût annuel du bateau et du train selon la valeur achetée ; les droites se croisent vers 303 000 euros](img/rendu-ex-seuil.svg)

**Sur le graphe.**

- **Droite bleue.** Le bateau part de bas et monte vite.
- **Droite orange.** Le train part de haut et monte lentement.
- **Interprétation.** Plus la marchandise vaut cher, plus le temps compte. Voilà pourquoi l'électronique prend souvent l'avion, et le sable jamais.

## Exercice 7 — Où poser l'entrepôt ? (exercice pivot : fonctions affines)

**Difficulté : 5/5**

**Énoncé.** Quatre clients sont le long d'une même autoroute. Un camion fait l'aller simple pour chaque livraison.

| Client | P | Q | R | S |
|---|---|---|---|---|
| Position | 0 km | 40 km | 100 km | 300 km |
| Livraisons par semaine | 30 | 25 | 10 | 20 |

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) étudie les fonctions affines : une pente négative fait baisser la fonction, une pente positive la fait monter.

1. Calculez la distance hebdomadaire pour un entrepôt au km 0, puis au km 40.
2. Démontrez où se trouve le meilleur endroit.
3. Un collègue propose la position moyenne pondérée. Où tombe-t-elle ? Que coûte-t-elle ?
4. Le client S déménage au km 500. Que devient la meilleure place ?

**Solution**

1. **8 000 km, puis 7 000 km.** Au km 40 : $30 \times 40 + 0 + 10 \times 60 + 20 \times 260 = 7\,000$.

::: demonstration

**Données.** L'entrepôt est en $x$, entre deux clients voisins. Il y a $G$ livraisons vers la gauche et $D$ vers la droite.

**On cherche.** Le sens dans lequel la distance totale $f(x)$ diminue.

**Raisonnement.** Démonstration directe : on déplace l'entrepôt d'une petite longueur $h$ vers la droite, sans dépasser le client suivant.

:::: calcul Compter ce que change un déplacement
- [3] Chaque livraison vers la gauche s'allonge de $h$. Ensemble, elles ajoutent $G\,h$.
- [3] Chaque livraison vers la droite raccourcit de $h$. Ensemble, elles retirent $D\,h$.
- [4] Entre deux clients, $f$ est donc affine, de pente $G - D$. Elle baisse tant que $G < D$, puis monte.
- [1] Le minimum est au client où l'on franchit la moitié du total :

  $$G - D \text{ passe de négatif à positif}$$

::::

**Conclusion.** Le meilleur endroit est la **médiane pondérée** : la position, en kilomètres, où les livraisons cumulées atteignent la moitié du total.

:::

2. **Le km 40.** Le total est de 85, et sa moitié de 42,5. Les cumuls valent 30, puis 55 : la moitié est franchie au client Q.

3. **Au km 94, pour 8 353 km.** La moyenne vaut $(25 \times 40 + 10 \times 100 + 20 \times 300)/85 \approx 94{,}1$. C'est 19 % de plus : la moyenne se laisse attirer par le client lointain.

4. **Elle ne bouge pas.** Les cumuls ne changent pas. La distance totale augmente, mais aucun autre endroit ne fait mieux.

![Distance hebdomadaire selon la position de l'entrepôt ; minimum de 7 000 km au km 40](img/rendu-ex-entrepot.svg)

**Sur le graphe.**

- **Segments.** La pente change à chaque client.
- **Point vert.** La médiane pondérée, au km 40.
- **Point rouge.** La moyenne pondérée, au km 94.
- **Interprétation.** Le creux est à un client, là où la pente change de signe.

```python run
CLIENTS = {0: 30, 40: 25, 100: 10, 300: 20}    # km: trips a week


def distance(x, clients):
    return sum(n * abs(x - km) for km, n in clients.items())


def weighted_median(clients):
    half, total = sum(clients.values()) / 2, 0
    for km in sorted(clients):
        total += clients[km]
        if total >= half:
            return km


best = min(range(301), key=lambda x: distance(x, CLIENTS))
mean = (sum(km * n for km, n in CLIENTS.items())
        / sum(CLIENTS.values()))
print("meilleur kilomètre, en les essayant tous :", best)
print("médiane pondérée :", weighted_median(CLIENTS))
print(f"distance : {distance(best, CLIENTS)} km par semaine")
print(f"moyenne pondérée : km {mean:.0f},",
      f"{distance(mean, CLIENTS):.0f} km")
moved = {0: 30, 40: 25, 100: 10, 500: 20}
print("après le déménagement :", weighted_median(moved))
```

**Ce que cela représente.**

- **Données.** Des positions et des nombres de livraisons.
- **Méthode.** On cumule jusqu'à la moitié : $30 < 42{,}5 < 55$.
- **Résultat.** $x = 40$ km, pour 7 000 km par semaine.
- **Interprétation.** Pour des distances, on prend la médiane. Un terrain moins cher ou une sortie d'autoroute peut ensuite décider autrement.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que faut-il ajouter à un prix FOB pour comparer deux offres ?
2. En CIP, qui porte le risque pendant le voyage ?
3. Pourquoi la TVA n'entre-t-elle pas dans le coût rendu ?
4. Quel indicateur choisir : à l'heure, ou à l'heure et complète ?
5. Une fois le fournisseur choisi, quel cours dit combien commander à la fois ?

**Solution**

1. **Transport, assurance, douane, réception et argent immobilisé.** À revoir : [Calculer le coût rendu](#calculer-le-cout-rendu).
2. **L'acheteur, dès la remise au premier transporteur.** À revoir : [Qui paie, et qui perd en cas d'accident](#qui-paie-et-qui-perd-en-cas-d-accident).
3. **L'entreprise la déduit.** À revoir : [Calculer le coût rendu](#calculer-le-cout-rendu).
4. **À l'heure et complète.** À revoir : [Mesurer le service rendu](#mesurer-le-service-rendu).
5. **Le lot économique de Wilson.** À revoir : [gestion des stocks](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md).

## L'essentiel

- On compare des coûts rendus, au même lieu.
- L'Incoterm règle deux choses : qui paie, et qui porte le risque.
- Le temps de voyage coûte de l'argent, même sans incident.
- L'avion dépanne. S'il revient souvent, on cherche la cause.
- Ce qui sort souvent se range près du quai.
- Deux formules :
  - $\boldsymbol{C_t = r\,V\,\dfrac{L}{52}}$ pour le stock en transit
  - $\boldsymbol{G - D}$ pour la pente : l'entrepôt se place où elle change de signe
- Image mentale : le canapé dans le salon, et non sur l'étiquette du magasin.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Comparer deux fournisseurs | coût rendu par pièce | Exemple travaillé |
| Savoir qui supporte une perte | colonne « risque » de l'Incoterm | Exercice 1 |
| Calculer un droit de douane | valeur à l'entrée dans l'Union × taux | Exercice 3 |
| Choisir un mode de transport | seuil d'arrêt par jour, ou valeur annuelle | Exercices 4 et 6 |
| Juger un fournisseur | livraisons à l'heure et complètes | Exercice 2 |
| Placer un entrepôt | médiane pondérée | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Douane française, les règles Incoterms 2020 et la valeur en douane](https://www.douane.gouv.fr/incoterms-performance-et-valeur-en-douane) : les onze règles, et leur effet sur le calcul.
- [Douane française, la valeur en douane à l'importation](https://www.douane.gouv.fr/fiche/valeur-en-douane-de-votre-marchandise-limportation) : ce que l'on ajoute, ce que l'on retire.
- [Douane française, l'essentiel sur la TVA à l'importation](https://www.douane.gouv.fr/fiche/tva-limportation-les-essentiels) et [l'autoliquidation automatique](https://www.douane.gouv.fr/demarche/beneficier-automatiquement-de-lautoliquidation-de-la-tva-limport).
- [Université de Washington, performances des systèmes et loi de Little](https://homes.cs.washington.edu/~lazowska/qsp/) : le lien entre débit, durée et quantité en cours.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : Incoterms 2020 et coût rendu (YouTube)](https://www.youtube.com/results?search_query=incoterms+2020+explication+transfert+risques+cout+rendu)
- [Chambre de commerce internationale, les règles Incoterms](https://iccwbo.org/business-solutions/incoterms-rules/incoterms-2020/) : l'organisme qui écrit ces règles, en anglais.
