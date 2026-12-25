---
id: Timmy-INF-BDD-NSQL-001
titre: Choisir une base NoSQL, documents, clés et colonnes larges
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, base de données, NoSQL, document, clé-valeur, cache, partition, modélisation]
metiers: [Bases de données]
ordre: 1
resume: Une équipe abandonne ses tables pour une base à la mode. Six mois plus tard, le nom d'un client est écrit de trois façons, et personne ne sait laquelle est la bonne. L'outil n'y est pour rien, c'est le modèle qui a changé. Ce cours montre ce que chaque famille de bases fait bien, ce qu'elle laisse à votre charge, et comment choisir à partir des lectures réelles.
---

> **Fil rouge Bases de données** · **Vient de** : [normaliser une base](normaliser-une-base.md), [index et requêtes rapides](index-requetes-rapides.md) · **Sert à** : [répartir une base](repartir-une-base.md), [mesures en continu](mesures-en-continu.md), [bases orientées graphe](bases-orientees-graphe.md), [graphes de connaissance](graphes-de-connaissance.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.10 « Nouveaux paradigmes de base de données » ; compétence « Gérer », niveau 3, « AC34.01 : Capturer et stocker des ensembles volumineux et complexes de données hétérogènes »

**À la fin de ce cours, vous saurez :**

- reconnaître la famille de base adaptée à un besoin (exercice 1) ;
- décider entre imbriquer et relier (exercices 2 et 3) ;
- choisir une clé de partition (exercice 4) ;
- calculer ce qu'apporte un cache (exercices 5 et 7) ;
- défendre un choix, y compris celui de garder des tables (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Partir des lectures, et non des objets

Avec des tables, on décrit d'abord les objets et leurs liens. Les requêtes viennent ensuite. Presque toutes les questions restent possibles, grâce aux jointures.

Les bases dites **NoSQL** (*not only SQL*, « pas seulement SQL ») prennent souvent le chemin inverse. On liste les écrans et leurs lectures, puis on range les données pour répondre à ces lectures d'un seul coup. On gagne en vitesse. On perd en souplesse : une question imprévue peut obliger à tout ranger autrement.

::: facile
Avec des tables, on range d'abord, on demande ensuite.
Avec le NoSQL, on commence par la question.
On range alors les données pour cette question.
:::

## Quatre familles

![Clé et valeur : une étiquette mène à un contenu ; documents : une fiche avec des listes ; colonnes larges : des mesures rangées par capteur ; graphes : des points reliés](img/nsq-familles.svg)

**Sur le schéma.**

- **Clé et valeur.** Un casier par étiquette. On connaît l'étiquette, on obtient le contenu. Exemple : Redis.
- **Documents.** Une fiche complète, avec ses listes à l'intérieur. Exemple : MongoDB.
- **Colonnes larges.** Des groupes de lignes triées, répartis sur plusieurs serveurs. Exemple : Cassandra.
- **Graphes.** Des objets reliés, pour suivre des chemins. Voir le cours sur les [bases orientées graphe](bases-orientees-graphe.md).
- **Interprétation.** Chaque famille excelle dans une façon de lire. Aucune ne remplace toutes les autres.

::: facile
Il existe 4 grandes familles.
Chacune répond très vite à 1 type de question.
On choisit selon la question.
:::

## La copie, cette fois, est voulue

La [normalisation](normaliser-une-base.md) écrit chaque fait une seule fois. Un document fait souvent le contraire : il recopie le nom du client dans chaque commande, pour éviter une jointure.

Cette copie a un prix. Si le nom change, il faut le corriger partout. La base ne le fera pas pour vous. Avant de copier, on se demande donc : ce fait change-t-il souvent, et qui le corrigera ?

::: facile
Copier une donnée accélère la lecture.
Il faut ensuite corriger toutes les copies.
On copie surtout ce qui change rarement.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| document | fiche avec des champs et des listes | une machine et ses pièces |
| imbriquer | mettre une donnée dans la fiche | les pièces dans la machine |
| relier | noter seulement l'identifiant | `client_id: 42` |
| clé de partition | valeur qui choisit le groupe de rangement | le capteur et le jour |
| cache | copie rapide et temporaire | une page déjà calculée |
| durée de vie | temps avant l'effacement automatique | 60 s |

::: facile
Imbriquer : mettre dedans.
Relier : noter où c'est.
Cache : une copie rapide qui expire.
:::

# Les règles et les outils

## Imbriquer ou relier

![À gauche, trois tables reliées par deux jointures ; à droite, un seul document contenant ses pièces et ses interventions](img/nsq-document.svg)

**Sur le schéma.**

- **À gauche.** Chaque fait est écrit une fois. L'écran demande deux jointures.
- **À droite.** Une lecture ramène tout l'écran.
- **Interprétation.** Le document convient si les éléments sont lus, modifiés et supprimés ensemble.

Quatre questions suffisent pour décider :

| Question | On imbrique | On relie |
|---|---|---|
| Combien d'éléments ? | peu, avec un maximum connu | beaucoup, ou sans limite |
| Sont-ils lus ensemble ? | presque toujours | rarement |
| Vivent-ils seuls ? | non, ils suivent la fiche | oui, d'autres s'en servent |
| Changent-ils souvent ? | peu | beaucoup |

MongoDB limite un document à 16 Mio (mébioctets). Bien avant cette limite, une fiche trop grosse ralentit chaque lecture.

## Ranger par clé et par ordre

Dans Cassandra, la clé primaire a deux parties :

```sql
CREATE TABLE releve_par_capteur (
    capteur_id int,
    jour       date,
    instant    timestamp,
    valeur     double,
    PRIMARY KEY ((capteur_id, jour), instant)
);
```

![Le relevé du capteur 7 le 2 mars va dans le groupe du même capteur et du même jour, trié par heure](img/nsq-partition.svg)

**Sur le schéma.**

- **Clé de partition.** Le couple `(capteur_id, jour)` choisit le groupe, donc le serveur.
- **Colonne de tri.** L'instant range les lignes à l'intérieur du groupe.
- **Interprétation.** « Le capteur 7, le 2 mars » se lit d'un seul morceau. « Tous les capteurs au-dessus de 80 degrés » demanderait de parcourir tous les groupes.

Cette seconde question exige une seconde table, remplie en même temps. On écrit deux fois pour lire une fois.

## Garder une copie rapide

Un cache garde en mémoire les réponses déjà calculées. Le programme cherche d'abord dans le cache. S'il ne trouve rien, il interroge la base, puis range la réponse avec une durée de vie.

On note $h$ la part des demandes trouvées dans le cache, $t_c$ le temps de lecture du cache et $t_b$ celui de la base. Le temps moyen $T$ vaut :

$$T = t_c + (1 - h)\,t_b$$

::: demonstration Le temps moyen avec un cache

**Données.** Chaque demande consulte le cache, en un temps $t_c$. Une part $h$ y trouve sa réponse. Les autres interrogent ensuite la base, en un temps $t_b$.

**On cherche.** Le temps moyen $T$ d'une demande.

**Raisonnement.** Démonstration directe : on sépare les deux cas, puis on fait la moyenne pondérée.

:::: calcul Moyenne des deux cas
- [3] Réponse trouvée, avec la probabilité $h$ : le temps vaut $t_c$.
- [3] Réponse absente, avec la probabilité $1 - h$ : le temps vaut $t_c + t_b$.
- [4] La moyenne vaut $T = h\,t_c + (1 - h)(t_c + t_b)$.
- [4] On développe : $T = h\,t_c + (1 - h)\,t_c + (1 - h)\,t_b$.
- [1] Les deux premiers termes font $t_c$ :

  $$T = t_c + (1 - h)\,t_b$$

::::

**Conclusion.** Le temps moyen vaut $t_c + (1 - h)\,t_b$, en millisecondes si les deux temps sont en millisecondes.

**Source.** [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018, théorème 19.4.6 sur la moyenne par cas](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf).

:::

## Ce que la base ne fait plus pour vous

| Une base relationnelle vérifie | Dans beaucoup de bases NoSQL |
|---|---|
| le type de chaque colonne | à demander par une règle de validation, ou à programmer |
| l'existence du client cité | à vérifier dans le programme |
| une transaction sur plusieurs tables | possible parfois, souvent limitée ou plus lente |
| une lecture toujours à jour | un réglage, quand les données ont plusieurs copies |

« Sans schéma » ne veut pas dire sans structure. La structure existe toujours : elle est dans le programme, au lieu d'être dans la base.

Il existe aussi un chemin intermédiaire. PostgreSQL range des documents JSON (*JavaScript Object Notation*, un format de texte structuré) dans une colonne `jsonb`, à côté des colonnes ordinaires :

```sql
CREATE TABLE machine (
    id              integer PRIMARY KEY,
    nom             text NOT NULL,
    caracteristiques jsonb NOT NULL
);
CREATE INDEX machine_caracteristiques
ON machine USING gin (caracteristiques);

SELECT nom FROM machine
WHERE caracteristiques @> '{"tension": 400}';
```

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Normaliser une base<br/>(BAC+2)"] --> B["Index et requêtes rapides<br/>(BAC+2)"]
    B --> C["Choisir une base NoSQL<br/>(BAC+3)"]
    C --> D["Graphes de connaissance<br/>(BAC+3)"]
```

Ce cours prend le contre-pied de la [normalisation](normaliser-une-base.md), et il faut la connaître pour s'en écarter sans risque. Avant de changer de base, on vérifie toujours si un bon [index](index-requetes-rapides.md) ne suffit pas.

# Exemple travaillé

**Que met-on dans la fiche d'une machine ?** L'écran « machine » montre ses caractéristiques, ses 12 pièces, ses interventions et les mesures du jour. Une pièce occupe 200 octets, une intervention 500 et une mesure 60. La machine reçoit 30 interventions par an, et une mesure par minute.

**Étape 1, les pièces.** $12 \times 200 = 2\,400$ octets, soit 2,4 ko. Leur nombre est fixe, et elles sont toujours lues avec la machine. **On les imbrique.**

**Étape 2, les interventions.** En dix ans, $30 \times 10 \times 500 = 150\,000$ octets, soit 150 ko. Cela tient, mais la liste grandit toujours, et l'écran n'en montre que cinq. **On imbrique les cinq dernières, et on range l'historique à part.**

**Étape 3, les mesures d'une année.** Une année compte $365 \times 24 \times 60 = 525\,600$ minutes. La taille vaut $525\,600 \times 60 \approx 31{,}5 \times 10^6$ octets, soit 31,5 Mo. **Impossible :** la limite est de 16 Mio, soit environ 16,8 Mo.

**Étape 4, un document par jour.** $1\,440 \times 60 = 86\,400$ octets, soit 86,4 ko. C'est exactement ce que l'écran demande. **On crée un document par machine et par jour.**

```python run
import json

LIMIT = 16 * 1024 * 1024                       # 16 mebibytes
SIZES = {
    "pièces": 12 * 200,
    "interventions, 10 ans": 30 * 10 * 500,
    "mesures, 1 an": 365 * 24 * 60 * 60,
    "mesures, 1 jour": 24 * 60 * 60,
}
for name, size in SIZES.items():
    verdict = "possible" if size < LIMIT else "trop gros"
    shown = f"{size / 1000:,.1f}".replace(",", " ").replace(".", ",")
    print(f"{name} : {shown} ko, {verdict}")

machine = {
    "_id": 12,
    "nom": "Tour 12",
    "pieces": [{"nom": "courroie", "usure": 80},
               {"nom": "filtre", "usure": 20}],
    "dernieres_interventions": [{"jour": "2026-03-02", "type": "filtre"}],
}
worn = [p["nom"] for p in machine["pieces"] if p["usure"] >= 50]
print("pièces à surveiller :", worn)
print("taille de la fiche :", len(json.dumps(machine)), "caractères")
```

La même recherche s'écrit ainsi dans MongoDB :

```javascript
db.machine.find(
  { "pieces.usure": { $gte: 50 } },
  { nom: 1, pieces: 1 }
)
```

# Pièges classiques

> **Piège classique** : choisir par mode. **Copie fautive :** « Les grandes entreprises l'utilisent, donc on passe au NoSQL. » **Diagnostic :** elles ont des milliers de serveurs, et vous une table de 50 000 lignes. **Correction :** mesurer le besoin, puis essayer un index.

> **Piège n°2** : une liste sans limite dans un document. **Copie fautive :** « J'ajoute chaque mesure dans la fiche du capteur. » **Diagnostic :** la fiche grossit chaque minute, jusqu'au refus. **Correction :** découper par jour ou par mois.

> **Piège n°3** : imiter des tables. **Copie fautive :** « Je crée une collection par table, et je fais les jointures dans le programme. » **Diagnostic :** on perd les avantages des deux mondes. **Correction :** ranger selon les écrans, ou garder une base relationnelle.

> **Piège n°4** : un cache sans durée de vie. **Copie fautive :** « Le prix est dans le cache, c'est rapide. » **Diagnostic :** l'ancien prix reste affiché pour toujours. **Correction :** une durée de vie, et un effacement quand le prix change.

> **Piège n°5** : une clé de partition qui concentre tout. **Copie fautive :** « Je partitionne par jour. » **Diagnostic :** toutes les écritures du jour vont au même groupe, donc aux mêmes serveurs. **Correction :** ajouter une valeur qui répartit, comme le capteur.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À chaque besoin sa famille

**Difficulté : 1/5**

**Énoncé.** Choisissez une famille : clé et valeur, documents, colonnes larges, graphe, ou tables.

1. La session d'un visiteur connecté, valable 30 minutes.
2. La comptabilité de l'entreprise.
3. Un catalogue où une perceuse et un gant ont des caractéristiques différentes.
4. Dix mille capteurs, une mesure par seconde chacun.
5. Les pièces touchées par un lot défectueux, à travers huit niveaux d'assemblage.

**Solution**

1. **Clé et valeur.** On connaît toujours l'identifiant, et la durée de vie efface seule la session.
2. **Tables.** Les règles sont strictes et les questions nombreuses.
3. **Documents**, ou une colonne `jsonb` dans une table. Chaque produit a ses propres champs.
4. **Colonnes larges.** Beaucoup d'écritures, et des lectures par capteur et par période.
5. **Graphe.** On suit des liens de proche en proche.

## Exercice 2 — Imbriquer ou relier ?

**Difficulté : 2/5**

**Énoncé.** Une boutique utilise des documents. Décidez pour chaque cas.

1. Les lignes d'une commande, dans la commande.
2. Les avis d'un produit, dans le produit.
3. L'adresse de livraison, dans la commande.
4. Le stock restant, dans chaque commande.

**Solution**

1. **Imbriquer.** Elles sont peu nombreuses, et on les lit toujours avec la commande.
2. **Relier.** Un produit populaire peut recevoir des milliers d'avis. On peut imbriquer les trois plus récents.
3. **Imbriquer, donc copier.** La commande doit garder l'adresse du jour de l'achat, même si le client déménage.
4. **Ni l'un ni l'autre.** Le stock change sans cesse et appartient au produit. Une copie serait fausse en quelques minutes.

## Exercice 3 — Le client change de nom

**Difficulté : 3/5**

**Énoncé.** Le nom du client est copié dans chacune de ses 3 000 commandes. Une correction de document prend 0,5 ms. Le nom change une fois par an, et l'écran « commande » est lu 200 000 fois par an. Éviter la copie coûterait une lecture de plus, soit 2 ms, à chaque affichage.

1. Combien de temps coûte la mise à jour des copies ?
2. Combien de temps la copie fait-elle gagner en un an ?
3. Que voit un lecteur pendant la mise à jour ?
4. Faut-il toujours corriger les anciennes commandes ?

**Solution**

1. **Une seconde et demie**, car $3\,000 \times 0{,}5 = 1\,500$ ms.
2. **Quatre cents secondes**, car $200\,000 \times 2 = 400\,000$ ms. La copie est largement rentable.
3. **Un mélange.** Certaines commandes portent l'ancien nom, d'autres le nouveau. On garde donc l'identifiant du client dans chaque commande : lui ne change jamais.
4. **Non.** Une facture émise garde le nom du jour. On corrige les commandes en cours, et on conserve les documents officiels.

**La leçon.** Une copie peut être un historique voulu, comme sur la facture, ou un raccourci à tenir à jour. Écrivez dans le modèle de laquelle il s'agit.

## Exercice 4 — La bonne clé de partition

**Difficulté : 3/5**

**Énoncé.** On enregistre 2 000 capteurs, une mesure par seconde chacun. Une mesure occupe 50 octets. L'équipe vise des groupes de moins de 100 Mo. L'écran montre un capteur sur une journée.

1. Clé `(capteur_id)` : quelle taille atteint un groupe en un an ?
2. Clé `(jour)` : quelle taille par groupe ? Où vont les écritures ?
3. Clé `(capteur_id, jour)` : quelle taille ? Combien de groupes par jour ?
4. L'écran doit aussi montrer un mois entier. Que faire ?

**Solution**

1. **Environ 1,6 Go**, car $31\,536\,000 \times 50 \approx 1{,}58 \times 10^9$ octets. Le groupe grandit sans fin.
2. **Environ 8,6 Go**, car $2\,000 \times 86\,400 \times 50 = 8{,}64 \times 10^9$ octets. Toutes les écritures du jour visent le même groupe.
3. **Environ 4,3 Mo**, car $86\,400 \times 50 = 4\,320\,000$ octets. Il y a 2 000 groupes par jour, bien répartis. C'est le bon choix.
4. **Une seconde table, avec une moyenne par heure.** Un mois compte $30 \times 24 = 720$ valeurs, largement assez pour une courbe. Lire 30 groupes d'une journée resterait possible, avec 2,6 millions de points inutiles à l'écran.

## Exercice 5 — Que rapporte un cache ?

**Difficulté : 4/5**

**Énoncé.** La base répond en 40 ms et le cache en 1 ms. Le service reçoit 2 000 demandes par seconde.

1. Le cache répond à 60 % des demandes. Quel est le temps moyen ?
2. Quelle part $h$ faut-il pour une moyenne de 5 ms ?
3. Combien de demandes par seconde atteignent encore la base dans ce cas ?
4. Le cache redémarre, vide. Que se passe-t-il ?

**Solution**

:::: calcul Temps moyen et part cherchée
- [3] On utilise $T = t_c + (1 - h)\,t_b$.
- [2] Pour $h = 0{,}6$ : $T = 1 + 0{,}4 \times 40 = 17$ ms.
- [4] On isole $h$ : $1 - h = \dfrac{T - t_c}{t_b}$.
- [2] Pour $T = 5$ ms : $1 - h = \dfrac{5 - 1}{40} = 0{,}1$.
- [1] La part cherchée vaut :

  $$h = 0{,}9$$

::::

![Temps moyen selon la part trouvée dans le cache : 17 ms à 60 pour cent, 5 ms à 90 pour cent](img/nsq-ex-cache.svg)

**Sur le graphe.**

- **Trait rouge.** Le temps sans cache.
- **Droite bleue.** Chaque point de pourcentage gagné retire 0,4 ms.
- **Interprétation.** Un cache presque jamais utile ferait perdre du temps : à zéro, on lit le cache pour rien.

3. **Deux cents par seconde**, car $2\,000 \times 0{,}1 = 200$.
4. **La base reçoit d'un coup les 2 000 demandes par seconde**, dix fois plus que d'habitude. Elle peut s'effondrer. On remplit le cache peu à peu avant d'ouvrir le service, et on limite les demandes simultanées pour une même clé.

## Exercice 6 — Défendre un choix

**Difficulté : 4/5**

**Énoncé.** Une PME (petite ou moyenne entreprise) gère 300 clients, 50 000 commandes et leurs factures. Un développeur propose MongoDB, « parce que les produits ont des caractéristiques variables ». Deux personnes entretiennent le logiciel.

1. Le volume justifie-t-il de quitter les tables ?
2. Comment traiter les caractéristiques variables ?
3. Donnez deux risques du changement.
4. Dans quel cas changeriez-vous d'avis ?

**Solution**

1. **Non.** Cinquante mille lignes tiennent dans la mémoire d'un ordinateur ordinaire.
2. **Une colonne `jsonb`** pour les caractéristiques, à côté du nom, du prix et de la référence.
3. **Les liens entre commandes, factures et clients** ne seraient plus vérifiés de la même façon. **L'équipe** devrait apprendre, sauvegarder et surveiller un outil de plus.
4. **Si les lectures sont presque toutes « une fiche entière par identifiant »**, si le volume dépasse un serveur, ou si l'équipe maîtrise déjà l'outil. On le vérifie alors avec un essai chiffré.

**La leçon.** Un choix s'écrit : le besoin, les options, la décision et ce qui la ferait changer.

## Exercice 7 — Un petit cache pour beaucoup de demandes (exercice pivot : logarithme)

**Difficulté : 5/5**

**Énoncé.** Une boutique propose $N = 10\,000$ fiches. La fiche classée $i$ par popularité est demandée avec une fréquence proportionnelle à $1/i$. La deuxième est donc demandée deux fois moins que la première. Le cache garde les $k$ fiches les plus demandées.

On note $H_n = 1 + \dfrac{1}{2} + \dots + \dfrac{1}{n}$.

**Rappel.** Le cours [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) montre que le logarithme grandit de plus en plus lentement. Pour $n$ grand, $H_n \approx \ln n + 0{,}577$.

1. Démontrez la part $h$ des demandes trouvées dans le cache.
2. Calculez $h$ pour $k = 100$, soit 1 % des fiches.
3. Même question pour $k = 1\,000$. Que rapporte un cache dix fois plus grand ?
4. Le modèle suppose un classement stable. Que se passe-t-il un jour de soldes ?

**Solution**

::: demonstration

**Données.** La fiche de rang $i$ est demandée avec la probabilité $p_i = c/i$, où $c$ est une constante. Le cache garde les rangs 1 à $k$, avec $k \leq N$.

**On cherche.** La probabilité $h$ qu'une demande vise une fiche du cache.

**Raisonnement.** Démonstration directe : on trouve $c$, puis on additionne les probabilités.

:::: calcul Additionner les fréquences
- [3] Les $N$ probabilités font 1 : $c\left(1 + \dfrac{1}{2} + \dots + \dfrac{1}{N}\right) = 1$.
- [4] La parenthèse vaut $H_N$, donc $c = \dfrac{1}{H_N}$.
- [4] Le cache couvre les rangs 1 à $k$ : $h = c\left(1 + \dfrac{1}{2} + \dots + \dfrac{1}{k}\right) = c\,H_k$.
- [1] On remplace $c$ :

  $$h = \frac{H_k}{H_N}$$

::::

**Conclusion.** Le cache répond à une part $H_k/H_N$ des demandes (sans unité). Elle vaut 1 si toutes les fiches y sont.

:::

:::: calcul Applications numériques
- [2] Pour toutes les fiches : $H_N \approx \ln 10\,000 + 0{,}577 = 9{,}210 + 0{,}577 = 9{,}787$.
- [2] Pour 100 fiches : $H_k \approx 4{,}605 + 0{,}577 = 5{,}182$, donc $h \approx 0{,}53$.
- [2] Pour 1 000 fiches : $H_k \approx 6{,}908 + 0{,}577 = 7{,}485$, donc $h \approx 0{,}76$.
- [4] La différence vient de $\ln(10\,k) - \ln k = \ln 10$, quel que soit $k$.
- [1] Multiplier le cache par dix ajoute :

  $$\frac{\ln 10}{H_N} = \frac{2{,}303}{9{,}787} \approx 0{,}24$$

::::

![Part des demandes trouvées selon la taille du cache : 53 pour cent avec 1 pour cent des fiches, 76 pour cent avec 10 pour cent](img/nsq-ex-popularite.svg)

**Sur le graphe.**

- **Trait rouge.** Si toutes les fiches étaient aussi demandées, 1 % du cache donnerait 1 % des réponses.
- **Courbe bleue.** Quelques fiches vedettes suffisent à couvrir la moitié des demandes.
- **Interprétation.** Les premières fiches rapportent beaucoup, les suivantes de moins en moins.

4. **Le classement change en quelques minutes.** Les nouvelles vedettes manquent au cache, et la base reçoit la vague. Une durée de vie courte et une éviction des fiches les moins utilisées aident le cache à suivre.

```python run
from math import log


def harmonic(n):
    return sum(1 / i for i in range(1, n + 1))


SHEETS = 10_000
total = harmonic(SHEETS)
for kept in (10, 100, 1_000, SHEETS):
    exact = harmonic(kept) / total
    mean_ms = 1 + (1 - exact) * 40
    print(f"{kept} fiches : {100 * exact:.1f} % trouvées,".replace(".", ","),
          f"{mean_ms:.1f} ms en moyenne".replace(".", ","))
approx = log(SHEETS) + 0.577
print("H_N exact et approché :", f"{total:.3f}".replace(".", ","),
      "et", f"{approx:.3f}".replace(".", ","))
```

**Ce que cela représente.**

- **Données.** Un catalogue de $N$ fiches et un cache de $k$ fiches.
- **Méthode.** On calcule $h = H_k/H_N$, puis le temps moyen $T = t_c + (1 - h)\,t_b$.
- **Résultat.** Avec 1 % des fiches, $h \approx 53$ %.
- **Interprétation.** Un petit cache bien rempli vaut souvent mieux qu'un grand.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Par quoi commence-t-on un modèle NoSQL ?
2. Citez deux signes qu'une liste ne doit pas être imbriquée.
3. À quoi servent les deux parties de la clé `((capteur_id, jour), instant)` ?
4. Le cache répond en 2 ms, la base en 50 ms, et $h = 0{,}8$. Quel est le temps moyen ?
5. Une adresse est recopiée dans 40 fiches. Quel cours décrit le risque, et comment s'appelle-t-il ?

**Solution**

1. **Par la liste des lectures.** À revoir : [Partir des lectures, et non des objets](#partir-des-lectures-et-non-des-objets).
2. **Elle grandit sans limite, ou d'autres fiches s'en servent.** À revoir : [Imbriquer ou relier](#imbriquer-ou-relier).
3. **La première choisit le groupe, la seconde trie dans le groupe.** À revoir : [Ranger par clé et par ordre](#ranger-par-cle-et-par-ordre).
4. **Douze millisecondes**, car $2 + 0{,}2 \times 50 = 12$. À revoir : [Garder une copie rapide](#garder-une-copie-rapide).
5. **[Normaliser une base](normaliser-une-base.md).** C'est l'anomalie de modification : une copie oubliée contredit les autres. À revoir : [La copie, cette fois, est voulue](#la-copie-cette-fois-est-voulue).

## L'essentiel

- On part des lectures, puis on range les données pour elles.
- Clé et valeur, documents, colonnes larges, graphes : chaque famille a sa question favorite.
- On imbrique ce qui est petit, limité et lu ensemble.
- Chaque copie doit avoir un responsable et une règle de mise à jour.
- La clé de partition garde des groupes petits et bien répartis.
- Deux formules pour un cache :
  - $\boldsymbol{T = t_c + (1 - h)\,t_b}$
  - $\boldsymbol{h = \dfrac{H_k}{H_N}}$ si la demande de rang $i$ suit $1/i$
- Les tables restent un excellent choix par défaut.
- Image mentale : la cuisine. Les outils du quotidien sont sous la main, et le reste est rangé au placard.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Retrouver un contenu par son étiquette | clé et valeur | Quatre familles |
| Lire une fiche entière | document | Imbriquer ou relier |
| Écrire beaucoup de mesures | colonnes larges | Ranger par clé et par ordre |
| Suivre des liens | graphe | Quatre familles |
| Garder des champs variables dans une table | colonne `jsonb` | Ce que la base ne fait plus pour vous |
| Éviter un document trop gros | découper par jour ou par mois | Exemple travaillé |
| Répartir les écritures | clé de partition à deux valeurs | Exercice 4 |
| Prévoir le gain d'un cache | $T = t_c + (1 - h)\,t_b$ | Exercice 5 |
| Choisir la taille d'un cache | $h = H_k/H_N$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Documentation de MongoDB : modéliser les données](https://www.mongodb.com/docs/manual/data-modeling/) : imbriquer ou relier.
- [Documentation de MongoDB : les limites](https://www.mongodb.com/docs/manual/reference/limits/) : 16 mébioctets par document.
- [Documentation de Cassandra : partir des requêtes](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/data-modeling_rdbms.html)
- [Documentation de Redis : la durée de vie d'une clé](https://redis.io/docs/latest/commands/expire/)
- [Documentation de PostgreSQL : les documents JSON](https://www.postgresql.org/docs/current/datatype-json.html) : `jsonb` et index.
- [Eric Lehman, Tom Leighton et Albert Meyer, *Mathematics for Computer Science*, MIT, 2018](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) : théorème 19.4.6, et partie 14.4.2 sur les nombres $H_n$.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [Vidéos : modéliser des données dans une base NoSQL (YouTube)](https://www.youtube.com/results?search_query=nosql+modelisation+documents+cle+valeur+cours)
