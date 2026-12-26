---
id: Timmy-INF-ARC-CHOI-001
titre: Choisir son architecture, décider et savoir pourquoi
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, architecture, décision, adr, c4, coût, compromis, espérance]
metiers: [Applications métier]
ordre: 12
resume: « On a toujours fait comme ça » et « Tout le monde passe au cloud » sont deux façons de ne pas décider. Une architecture se choisit d'après des besoins écrits, un coût sur trois ans et une question simple, pourra-t-on revenir en arrière ? Ce cours montre comment comparer deux solutions, vérifier que le résultat est solide, et laisser une trace que l'équipe suivante comprendra.
---

> **Fil rouge Architecture des applications** · **Vient de** : [monolithe ou microservices](monolithe-ou-microservices.md), [observabilité et fiabilité](observabilite-fiabilite.md) · **Sert à** : [un modèle de langage sur sa machine](modele-de-langage-local.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Real.08 « Qualité de développement » ; apprentissages critiques « AC31.01 : Choisir et implémenter les architectures adaptées » et « AC35.01 : Mesurer les impacts économiques, sociétaux et technologiques d'un projet informatique »

**À la fin de ce cours, vous saurez :**

- transformer un souhait vague en exigence mesurable (exercice 1) ;
- comparer deux coûts sur plusieurs années (exercice 2) ;
- noter des solutions et vérifier que le classement tient (exercices 3 et 4) ;
- distinguer une décision réversible d'une décision qui engage (exercice 5) ;
- rédiger une fiche de décision, et choisir entre agir maintenant et attendre (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Choisir un véhicule

Un camion transporte beaucoup, une moto se faufile. Aucun des deux n'est « le meilleur ». Tout dépend du trajet, du chargement et du budget.

Une **architecture** est l'ensemble des décisions difficiles à changer ensuite : le découpage, les échanges, l'endroit où vivent les données. Choisir, c'est accepter un **compromis** : on gagne une qualité, on en paie le prix ailleurs.

::: facile
Il existe plusieurs bons choix.
Chacun a un avantage et un prix.
On part du besoin.
:::

## Du besoin à la décision

![Chemin d'une décision : besoins mesurés, contraintes, deux ou trois options, comparaison, décision écrite, puis révision](img/choix-chemin.svg)

**Sur le schéma.**

- **Besoins et contraintes.** Ce que le système doit faire, et ce que l'on ne peut pas changer : le budget, la date, les compétences.
- **Options.** Deux ou trois, dont la plus simple.
- **Décision écrite.** Le choix, ses raisons, et ce qui ferait changer d'avis.
- **Interprétation.** La flèche de retour compte autant que les autres : une décision se relit quand les besoins changent.

::: facile
On écrit d'abord le besoin.
On compare 2 ou 3 solutions.
On note pourquoi on a choisi.
:::

## Les portes à sens unique

Certaines décisions s'annulent en une heure : une bibliothèque d'affichage, une page. D'autres engagent des années : la forme des données, un langage, un fournisseur dont on utilise les outils propres.

On décide vite les premières. On prend son temps pour les secondes, et l'on cherche à les rendre réversibles. Une [interface bien placée](../conception-logicielle/architecture-hexagonale.md) transforme souvent une porte à sens unique en porte battante.

::: facile
Un choix facile à annuler se fait vite.
Un choix difficile à annuler se prépare.
On essaie en petit avant de s'engager.
:::

## Le vocabulaire

| Terme | Définition | Exemple |
|---|---|---|
| exigence de qualité | comment le système doit se comporter | « 95 % des pages en moins de 300 ms » |
| contrainte | ce qui s'impose | données hébergées en Europe |
| ADR (*architecture decision record*) | fiche courte qui garde une décision | « Fiche 7 : PostgreSQL » |
| coût total de possession | tout ce que l'on paie sur la durée | achat, énergie, personnes |
| dette technique | raccourci à rembourser plus tard | une copie de code |

::: facile
Exigence : ce que l'on attend, avec un nombre.
Contrainte : ce que l'on subit.
Fiche : la mémoire du choix.
:::

# Les règles et les outils

## Écrire une exigence qui se vérifie

« Le site doit être rapide » ne se vérifie pas. On écrit une situation, une mesure et une limite :

> Un vendredi de soldes, avec 1 200 demandes par seconde, 95 % des pages produit s'affichent en moins de 300 ms.

Trois ou quatre exigences comptent vraiment. Si tout est prioritaire, rien ne l'est.

## Dessiner à quatre niveaux

Le modèle **C4** propose quatre vues, comme une carte que l'on agrandit :

1. **Contexte** : le système, ses utilisateurs, les systèmes voisins ;
2. **Conteneurs** : ce qui tourne séparément, comme le site, l'API et la base ;
3. **Composants** : les parties d'un conteneur ;
4. **Code** : rarement utile, le programme suffit.

Le mot « conteneur » désigne ici une partie qui s'exécute, et non une image Docker. Les deux premiers dessins suffisent à la plupart des réunions.

## Comparer avec des poids

On note chaque option de 1 à 5 sur chaque critère, puis on calcule la moyenne pondérée. Les notes viennent de mesures ou d'essais quand c'est possible.

Le résultat dépend des poids, qui sont discutables. On se demande donc : **à partir de quel poids le classement change-t-il ?** Soit un critère où $B$ dépasse $A$, de notes $x_A < x_B$. Sur les autres critères, $A$ garde une moyenne $m_A$ supérieure à $m_B$. Le classement bascule pour le poids :

$$w^* = \frac{m_A - m_B}{(m_A - m_B) + (x_B - x_A)}$$

::: demonstration Le poids qui renverse le classement

**Données.** Le critère étudié a le poids $w$, entre 0 et 1. Les autres se partagent $1 - w$ en gardant leurs proportions : leurs moyennes $m_A > m_B$ ne changent donc pas. On a $x_A < x_B$.

**On cherche.** Le poids $w^*$ pour lequel les deux notes sont égales.

**Raisonnement.** Démonstration directe : on écrit les deux notes en fonction de $w$, puis on les égale.

:::: calcul Égaler les deux notes
- [3] Les notes valent $N_A = w\,x_A + (1 - w)\,m_A$ et $N_B = w\,x_B + (1 - w)\,m_B$.
- [3] Leur écart vaut $N_A - N_B = (1 - w)\,(m_A - m_B) - w\,(x_B - x_A)$.
- [4] On l'annule : $m_A - m_B = w\,\big((m_A - m_B) + (x_B - x_A)\big)$.
- [4] Le facteur de $w$ est une somme de deux nombres positifs : on peut diviser.
- [1] On obtient :

  $$w^* = \frac{m_A - m_B}{(m_A - m_B) + (x_B - x_A)}$$

::::

**Conclusion.** En dessous de $w^*$, $A$ gagne ; au-dessus, $B$ gagne (poids sans unité). Un seuil très éloigné du poids choisi rend la décision solide.

:::

## Compter tout ce que l'on paie

Un coût total réunit la mise en place, puis chaque mois : l'hébergement, les licences, l'énergie et surtout **le temps des personnes**. On ajoute le coût de sortie : que faudrait-il pour partir ?

L'option la moins chère le premier mois est souvent la plus chère la troisième année. On trace donc les deux coûts sur la durée prévue.

## Tenir compte de l'équipe

Dans une équipe de $n$ personnes, il existe $\dfrac{n\,(n - 1)}{2}$ paires à tenir au courant. À 6, cela fait 15 paires. À 12, cela en fait 66. Deux équipes de 6 en ont 30, plus un échange entre équipes.

Le découpage du logiciel finit par ressembler à celui des équipes. Ce constat porte le nom de **loi de Conway**. On dessine donc les deux ensemble.

## Garder la trace

Une fiche de décision tient sur une page : le contexte, la décision, les options écartées, les conséquences. On ne la corrige pas après coup. Si l'on change d'avis, une nouvelle fiche remplace l'ancienne et la cite.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Monolithe ou microservices<br/>(BAC+3)"] --> D["Choisir son architecture<br/>(BAC+3)"]
    B["Monter en charge<br/>(BAC+3)"] --> D
    C["Observabilité<br/>(BAC+3)"] --> D
    D --> E["Modèle de langage local<br/>(BAC+3)"]
```

Les cours précédents donnent les options et leurs limites chiffrées. Celui-ci dit comment trancher.

# Exemple travaillé

**Une jeune boutique, 6 développeurs, un lancement dans 6 mois.** Faut-il un monolithe rangé en modules, ou des microservices ?

**Étape 1, les critères et les poids.** Le délai compte le plus.

| Critère | Poids | Monolithe | Microservices |
|---|---|---|---|
| délai de lancement | 35 % | 5 | 2 |
| coût d'exploitation | 25 % | 5 | 2 |
| montée en charge | 20 % | 3 | 5 |
| autonomie des équipes | 20 % | 2 | 5 |

**Étape 2, les notes.** Monolithe : $1{,}75 + 1{,}25 + 0{,}60 + 0{,}40 = 4{,}0$. Microservices : $0{,}70 + 0{,}50 + 1{,}00 + 1{,}00 = 3{,}2$.

**Étape 3, la solidité.** On fait varier le poids de l'autonomie. Sur les autres critères, $m_A = 4{,}5$ et $m_B = 2{,}75$. Le classement bascule à $w^* = 1{,}75/(1{,}75 + 3) \approx 37$ %. On en est loin, avec 20 %.

**Étape 4, la fiche.**

> **Fiche 3. Un monolithe rangé en modules.** *Acceptée, 2 mars 2026.*
>
> **Contexte.** Six développeurs, lancement en septembre, 50 demandes par seconde attendues.
>
> **Décision.** Un seul programme, un module par domaine, une base par module dans le même serveur.
>
> **Écarté.** Les microservices : trop de temps d'exploitation pour six personnes.
>
> **Conséquences.** Tout se livre ensemble. À revoir si l'équipe dépasse 15 personnes, ou si un module a besoin de dix fois plus de machines que les autres.

```python run
WEIGHTS = {"délai": 0.35, "exploitation": 0.25,
           "charge": 0.20, "autonomie": 0.20}
MONOLITH = {"délai": 5, "exploitation": 5, "charge": 3, "autonomie": 2}
SERVICES = {"délai": 2, "exploitation": 2, "charge": 5, "autonomie": 5}


def score(marks, weights):
    return sum(weights[c] * marks[c] for c in weights)


def flip_weight(first, second, criterion):
    """Weight of one criterion for which both options are equal."""
    rest = {c: w for c, w in WEIGHTS.items() if c != criterion}
    total = sum(rest.values())
    gap = (score(first, rest) - score(second, rest)) / total
    return gap / (gap + second[criterion] - first[criterion])


print("monolithe :", f"{score(MONOLITH, WEIGHTS):.2f}".replace(".", ","))
print("services :", f"{score(SERVICES, WEIGHTS):.2f}".replace(".", ","))
for criterion in ("charge", "autonomie"):
    limit = flip_weight(MONOLITH, SERVICES, criterion)
    print(f"{criterion} : bascule à {limit:.0%},",
          f"poids choisi {WEIGHTS[criterion]:.0%}")
```

# Pièges classiques

> **Piège classique** : choisir l'outil avant le besoin. **Copie fautive :** « On va utiliser Kubernetes. Pour quoi faire, on verra. » **Diagnostic :** le besoin est inventé pour justifier l'outil. **Correction :** trois exigences chiffrées, puis les options.

> **Piège n°2** : copier un géant. **Copie fautive :** « Cette grande plateforme de films a des centaines de services. » **Diagnostic :** elle a aussi des milliers d'ingénieurs. **Correction :** chercher un exemple de même taille que soi.

> **Piège n°3** : ajuster les poids après avoir vu les notes. **Copie fautive :** « Mon favori perd, je monte l'autonomie à 45 %. » **Diagnostic :** le tableau ne décide plus rien. **Correction :** fixer les poids à plusieurs, avant de noter.

> **Piège n°4** : oublier les personnes dans le coût. **Copie fautive :** « Le logiciel est gratuit. » **Diagnostic :** une journée par semaine pour l'entretenir coûte bien plus qu'une licence. **Correction :** compter les heures.

> **Piège n°5** : tout prévoir pour dans dix ans. **Copie fautive :** « Et si l'on avait un million de clients ? » **Diagnostic :** on paie aujourd'hui une complexité qui ne servira peut-être jamais. **Correction :** noter le signal qui déclenchera le changement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Des souhaits aux exigences

**Difficulté : 1/5**

**Énoncé.** Récrivez ces souhaits pour que l'on puisse les vérifier :

1. « Le site doit toujours marcher. »
2. « Il faut que ce soit sécurisé. »
3. « On doit pouvoir le modifier facilement. »

**Solution.** Voici une réponse possible, à discuter avec le client :

1. **99,9 % de demandes réussies sur 30 jours**, et un retour au service en moins de 30 min.
2. **Un compte bloqué 15 min après 10 essais ratés**, et une faille grave corrigée en moins de 7 jours.
3. **Un nouveau moyen de paiement ajouté en 5 jours**, sans toucher au module du catalogue.

## Exercice 2 — Trois ans de factures

**Difficulté : 2/5**

**Énoncé.** L'option A coûte 30 000 € de mise en place, puis 500 € par mois. L'option B coûte 12 000 €, puis 1 200 € par mois.

1. Quel est le coût de chacune sur 3 ans ?
2. Au bout de combien de mois A devient-elle la moins chère ?
3. Le projet a une chance sur deux d'être arrêté au bout d'un an. Cela change-t-il votre avis ?

**Solution**

1. **48 000 € et 55 200 €.** $30\,000 + 36 \times 500$, et $12\,000 + 36 \times 1\,200$.
2. **26 mois.** L'écart de départ est de 18 000 €, et A rattrape 700 € par mois : $18\,000/700 \approx 25{,}7$.
3. **Oui.** Sur un an, A coûte 36 000 € et B 26 400 €. En moyenne, A coûte 42 000 € et B 40 800 €. B devient un peu moins chère, et elle engage moins au départ.

![Coût cumulé des options A et B selon le nombre de mois ; les droites se croisent à 26 mois, vers 43 000 euros](img/choix-ex-cout.svg)

**Sur le graphe.**

- **Droite bleue.** A part de haut et monte doucement.
- **Droite orange.** B part de bas et monte vite.
- **Interprétation.** La bonne réponse dépend de la durée. La question utile est donc : combien de temps ce projet vivra-t-il ?

## Exercice 3 — Une matrice à compléter

**Difficulté : 3/5**

**Énoncé.** On compare un hébergement géré et ses propres serveurs, avec trois critères : coût (40 %), charge de travail (40 %) et maîtrise (20 %). Notes de l'hébergement géré : 3, 5, 2. Notes des serveurs : 4, 2, 5.

1. Calculez les deux notes.
2. Un responsable veut un critère éliminatoire : « les données restent en Europe ». Où le placer ?
3. L'écart final est faible. Qu'en concluez-vous ?

**Solution**

1. **3,6 et 3,4.** $0{,}4 \times 3 + 0{,}4 \times 5 + 0{,}2 \times 2 = 3{,}6$, et $0{,}4 \times 4 + 0{,}4 \times 2 + 0{,}2 \times 5 = 3{,}4$.
2. **Avant la matrice.** C'est une contrainte. Une option qui ne la respecte pas est écartée, quelle que soit sa note.
3. **Le tableau ne tranche pas.** On précise les notes par un essai, ou l'on choisit l'option la plus facile à quitter.

## Exercice 4 — Jusqu'où tient le choix ?

**Difficulté : 3/5**

**Énoncé.** On reprend l'exercice 3 et l'on fait varier le poids $w$ de la maîtrise. Les deux autres critères gardent des poids égaux entre eux.

1. Calculez les moyennes sur les deux autres critères.
2. Pour quel poids le classement s'inverse-t-il ?
3. Ce choix est-il solide ?

**Solution**

1. **4 et 3.** $(3 + 5)/2 = 4$ et $(4 + 2)/2 = 3$.
2. **25 %.** $w^* = \dfrac{4 - 3}{(4 - 3) + (5 - 2)} = \dfrac{1}{4}$.
3. **Non.** Le poids choisi est de 20 %. Il suffit de 5 points de plus pour changer de gagnant. On présente donc les deux options, avec cette limite.

## Exercice 5 — Porte battante ou sens unique ?

**Difficulté : 3/5**

**Énoncé.** Classez ces décisions, et proposez un moyen de rendre la moins réversible plus facile à annuler :

1. la couleur des boutons ;
2. le service de paiement ;
3. l'identifiant des clients : leur adresse électronique ;
4. le nom d'une fonction interne.

**Solution**

- **Faciles à annuler :** 1 et 4.
- **Plus difficile :** 2. On place le service derrière une interface à nous : changer de fournisseur ne touche qu'un seul fichier.
- **Très difficile :** 3. L'adresse se retrouve dans toutes les tables, et les gens en changent. On choisit un numéro interne, et l'adresse reste une simple donnée.

## Exercice 6 — Écrire la fiche

**Difficulté : 4/5**

**Énoncé.** L'équipe a choisi PostgreSQL plutôt qu'une base de documents. Raisons : les commandes ont besoin de transactions, et trois développeurs le connaissent déjà. Regret : la recherche dans les textes sera moins riche.

Rédigez la fiche en moins de cent mots. Ajoutez le signal qui ferait revoir la décision.

**Solution**

> **Fiche 7. PostgreSQL pour la boutique.** *Acceptée, 9 mars 2026.*
>
> **Contexte.** Une commande touche le stock, le paiement et la facture. Trois développeurs sur six connaissent PostgreSQL.
>
> **Décision.** Une base PostgreSQL gérée par l'hébergeur.
>
> **Écarté.** Une base de documents : la cohérence entre documents serait à écrire nous-mêmes.
>
> **Conséquences.** La recherche dans les textes sera simple. À revoir si plus d'un client sur dix cherche sans rien trouver.

On vérifie quatre points : une seule décision, des raisons vérifiables, un inconvénient assumé, un signal mesurable.

## Exercice 7 — Maintenant, ou plus tard ? (exercice pivot : espérance)

**Difficulté : 5/5**

**Énoncé.** Faut-il découper l'application dès maintenant ? Le découpage immédiat coûte $C = 40\,000$ €, plus $M = 20\,000$ € d'entretien sur la période, utile ou non. Si l'on attend et que le besoin arrive, le découpage tardif coûte $K = 90\,000$ €. Le besoin arrive avec la probabilité $p$.

**Rappel.** Le cours [probabilités](../../mathematiques/fil-4-statistiques/probabilites-simples.md) définit l'espérance : chaque valeur est pondérée par sa probabilité.

1. Quel est le coût moyen de chaque stratégie ?
2. Démontrez le seuil $p^*$ au-dessus duquel il faut découper maintenant.
3. L'équipe estime $p = 60$ %. Que fait-on ?
4. Un essai de deux semaines, à 4 000 €, dirait avec certitude si le besoin arrivera. Vaut-il son prix ?

**Solution**

1. **$C + M$ si l'on découpe, $p\,K$ si l'on attend.**

::: demonstration

**Données.** Trois coûts positifs $C$, $M$ et $K$, avec $K > C + M$. Le besoin arrive avec la probabilité $p$.

**On cherche.** Les valeurs de $p$ pour lesquelles agir maintenant coûte moins, en moyenne.

**Raisonnement.** Démonstration directe : on compare deux espérances.

:::: calcul Comparer deux coûts moyens
- [3] Agir maintenant : le coût est certain, $C + M$.
- [3] Attendre : on paie $K$ avec la probabilité $p$, et 0 sinon. La moyenne vaut $p\,K$.
- [4] Agir gagne si $C + M < p\,K$. On divise par $K > 0$ : le sens est conservé.
- [1] Le seuil est donc :

  $$p^* = \frac{C + M}{K}$$

::::

**Conclusion.** On agit maintenant si $p > p^*$ (probabilité sans unité). Comme $K > C + M$, ce seuil est bien inférieur à 1.

:::

2. **Ici, $p^* = 60\,000/90\,000 \approx 67$ %.**

3. **On attend.** 60 % est sous le seuil. Attendre coûte 54 000 € en moyenne, contre 60 000 €.

4. **Oui.** Après l'essai, on découpe seulement si le besoin est sûr, au coût de 60 000 €. En moyenne : $4\,000 + 0{,}60 \times 60\,000 = 40\,000$ €. On gagne 14 000 €. Attention : un essai réel se trompe parfois, et ce gain est un maximum.

![Coût moyen selon la probabilité du besoin : agir maintenant coûte 60 000 euros, attendre coûte 90 000 fois p, les droites se croisent à 67 pour cent ; avec un essai le coût est toujours plus bas entre 13 et 93 pour cent](img/choix-ex-attendre.svg)

**Sur le graphe.**

- **Ligne bleue.** Le coût certain d'agir maintenant.
- **Droite orange.** Le coût moyen de l'attente.
- **Droite verte.** L'essai d'abord : la plus basse dans presque tous les cas.
- **Interprétation.** Quand on hésite, la meilleure option est souvent d'apprendre à peu de frais.

```python run
NOW, UPKEEP, LATER, TRIAL = 40_000, 20_000, 90_000, 4_000


def costs(p):
    """Mean cost of three strategies."""
    return {"agir": NOW + UPKEEP,
            "attendre": p * LATER,
            "essayer d'abord": TRIAL + p * (NOW + UPKEEP)}


print(f"seuil sans essai : {(NOW + UPKEEP) / LATER:.0%}")
for percent in (5, 30, 60, 80, 95):
    found = costs(percent / 100)
    best = min(found, key=found.get)
    print(f"{percent} % :", best,
          f"({found[best]:,.0f} €)".replace(",", " "))
low = TRIAL / (LATER - NOW - UPKEEP)
high = 1 - TRIAL / (NOW + UPKEEP)
print(f"l'essai gagne entre {low:.0%} et {high:.0%}")
```

**Ce que cela représente.**

- **Données.** Les coûts $C$, $M$ et $K$, et une probabilité $p$ estimée.
- **Méthode.** On compare $p$ au seuil $p^* = (C + M)/K$.
- **Résultat.** $p^* \approx 67$ %, et l'essai ramène le coût moyen à 40 000 €, soit $4\,000 + p\,(C + M)$ pour $p = 0{,}6$.
- **Interprétation.** Personne ne connaît $p$ exactement. Le seuil suffit : il dit de quoi l'équipe doit être convaincue.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi « le site doit être rapide » est-il une mauvaise exigence ?
2. Que contient une fiche de décision ?
3. Que faire quand deux options ont presque la même note ?
4. Combien de paires y a-t-il dans une équipe de 12 personnes ?
5. Une boutique de six développeurs hésite à se découper en services. Quels avantages et quels coûts compare-t-elle, et quel cours les détaille ?

**Solution**

1. **On ne peut pas la vérifier.** À revoir : [Écrire une exigence qui se vérifie](#ecrire-une-exigence-qui-se-verifie).
2. **Le contexte, la décision, les options écartées et les conséquences.** À revoir : [Garder la trace](#garder-la-trace).
3. **Faire un essai, ou prendre la plus facile à quitter.** À revoir : [exercice 3](#exercice-3-une-matrice-a-completer).
4. **66.** À revoir : [Tenir compte de l'équipe](#tenir-compte-de-l-equipe).
5. **L'autonomie contre les appels par le réseau et l'exploitation.** À revoir : [monolithe ou microservices](monolithe-ou-microservices.md).

## L'essentiel

- On part de trois ou quatre exigences chiffrées.
- On compare deux ou trois options, dont la plus simple.
- On vérifie que le classement résiste à d'autres poids.
- On compte les personnes dans le coût, et sur plusieurs années.
- On décide vite ce qui s'annule, et l'on prépare ce qui engage.
- On écrit la décision et le signal qui la fera revoir.
- Deux formules :
  - $\boldsymbol{w^* = \dfrac{m_A - m_B}{(m_A - m_B) + (x_B - x_A)}}$ pour le poids qui renverse
  - $\boldsymbol{p^* = \dfrac{C + M}{K}}$ pour agir ou attendre
- Image mentale : le camion et la moto. On regarde le trajet avant le catalogue.

# Récapitulatif / antisèche

| Ce que je veux faire | Solution | Section |
|---|---|---|
| Clarifier un besoin | une situation, une mesure, une limite | Écrire une exigence |
| Montrer le système | les deux premiers dessins C4 | Dessiner à quatre niveaux |
| Comparer des options | contraintes d'abord, matrice ensuite | Exercice 3 |
| Savoir si le choix est solide | calculer $w^*$ | Exercice 4 |
| Comparer deux prix | le coût total sur la durée prévue | Exercice 2 |
| Hésiter entre agir et attendre | comparer $p$ à $p^*$, ou essayer | Exercice 7 |
| Ne pas oublier les raisons | une fiche d'une page | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Simon Brown, le modèle C4](https://c4model.com/) : quatre niveaux de dessin.
- [Fiches de décision d'architecture](https://adr.github.io/) : modèles et exemples.
- [Université libre de Bruxelles, sensibilité d'un classement aux poids des critères, 2025](https://dipot.ulb.ac.be/dspace/bitstream/2013/396612/3/Omega2025note.pdf).
- [Jerome Saltzer et Frans Kaashoek, *Principles of Computer System Design*, MIT](https://ocw.mit.edu/courses/res-6-004-principles-of-computer-system-design-an-introduction-spring-2009/) : les compromis d'un système.
- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf)

## Vidéos et liens

- [ARCEP, l'empreinte environnementale du numérique](https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/lempreinte-environnementale-du-numerique.html) : un critère à ajouter à la matrice.
- [Vidéos : choisir une architecture logicielle (YouTube)](https://www.youtube.com/results?search_query=choisir+architecture+logicielle+adr+c4+model+francais)
