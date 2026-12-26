---
id: Timmy-IND-FLQ-HUIT-005
titre: Résoudre un problème en 8D, pour qu'il ne revienne pas
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, 8D, cause racine, action corrective, iso 9001, non-conformité, cinq pourquoi]
metiers: [Qualité, Qualité fournisseurs, Méthodes]
ordre: 5
resume: Un client renvoie huit boîtiers sans joint. On les remplace, on s'excuse, et trois mois plus tard il en renvoie six. Réparer n'est pas résoudre. Ce cours suit les huit étapes d'une méthode née dans l'automobile, depuis la protection du client jusqu'à la preuve chiffrée que le défaut a disparu, puis la relie à la norme ISO 9001.
---

> **Fil rouge 4 (flux et qualité en production)** · **Vient de** : [plans d'expériences](plans-experiences.md), [analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) d'un procédé](../fil-2-analyse-technique/amdec-processus-fabrication.md) (fil 2) · **Sert à** : [Kaizen](../../management-de-projet/fil-3-qualite-lean/kaizen.md), [Lean Six Sigma](../../management-de-projet/fil-3-qualite-lean/lean-six-sigma.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 3e année, parcours Management de process industriel (MPI) : situation d'apprentissage et d'évaluation (SAÉ) 5.MPI.02 « Optimisation d'un processus industriel », « Mise en œuvre d'outils d'amélioration (5S, SMED, 8D …) », et ressource R5.MPI.13 « Management »

**À la fin de ce cours, vous saurez :**

- distinguer réparer et résoudre (exercice 1) ;
- décrire un problème et protéger le client (exercices 2 et 3) ;
- remonter à une cause sur laquelle on peut agir (exercice 4) ;
- situer cette méthode dans un système qualité ISO 9001 (exercice 5) ;
- prouver par des nombres qu'une action a marché (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** L'entreprise et les valeurs des exemples sont inventées.

# Ce que la notion représente

## La flaque sous l'évier

Une flaque apparaît sous l'évier. On éponge. Le lendemain, elle est revenue.

- **Éponger** protège le parquet. Il faut le faire, et vite.
- **Changer le joint** arrête la fuite.
- **Comprendre** que le joint gèle chaque hiver, et isoler le tuyau : voilà ce qui évite la prochaine flaque.

En usine, ces trois gestes portent des noms différents : la mesure de protection, la correction, puis l'**action corrective**. La méthode **8D** (huit disciplines) les met dans l'ordre et n'en oublie aucun.

::: facile
Éponger protège.
Changer le joint répare.
Isoler le tuyau évite la prochaine fuite.
Il faut faire les 3.
:::

## Les huit étapes

![Les huit étapes de la méthode 8D, regroupées en quatre temps](img/huit-etapes.svg)

**Sur le schéma.**

- **Protéger.** On réunit une équipe, on décrit le problème, on met le client à l'abri.
- **Comprendre.** On cherche la cause, avec des preuves.
- **Agir.** On choisit une action, on la pose, on vérifie qu'elle marche.
- **Partager.** On évite le même défaut ailleurs, puis on remercie l'équipe.
- **Interprétation.** La protection vient avant l'enquête. Le client n'attend pas que l'on ait compris.

::: facile
D'abord, on protège le client.
Ensuite, on cherche la cause.
Puis on agit et on vérifie.
Enfin, on partage la leçon.
:::

## Deux causes pour un seul défaut

Un boîtier sans joint est arrivé chez le client. Il a fallu **deux** échecs :

- la **cause d'apparition** : pourquoi le joint a-t-il été oublié ?
- la **cause de non-détection** : pourquoi personne ne l'a-t-il vu avant l'envoi ?

On mène donc deux enquêtes. Corriger seulement le contrôle laisse le défaut naître. Corriger seulement le montage laisse passer le défaut suivant.

::: facile
Question 1 : pourquoi le défaut est-il né ?
Question 2 : pourquoi l'a-t-on laissé partir ?
On répond aux 2 questions.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Non-conformité | une exigence n'est pas respectée | un boîtier sans joint |
| Correction | remettre en ordre ce qui est raté | remplacer les huit boîtiers |
| Action corrective | supprimer la cause | un support qui bloque sans joint |
| Cause racine | la cause que l'on peut supprimer, et qui empêche le retour | le bac de joints peut être vide sans alerte |
| Détrompeur | un montage qui rend l'erreur impossible | une prise qui n'entre que dans un sens |

::: facile
Correction : on répare la pièce.
Action corrective : on supprime la cause.
Détrompeur : l'erreur devient impossible.
:::

# Les règles et les outils

## D1 à D3 : réunir, décrire, protéger

**D1, l'équipe.** Quatre à six personnes : quelqu'un qui monte la pièce, quelqu'un qui la contrôle, les méthodes, la qualité. Un pilote a le droit de décider.

**D2, les faits.** On répond à des questions simples : qui, quoi, où, quand, comment, combien, pourquoi est-ce gênant ? Puis on compare ce qui **est** touché et ce qui **ne l'est pas**. La différence met sur la piste.

**D3, la protection.** On bloque les pièces suspectes partout : chez le client, sur la route, au magasin, sur la ligne. On trie, et on note combien on en trouve.

## D4 : remonter à la cause

On demande « pourquoi ? » plusieurs fois, souvent cinq. À chaque réponse, on exige une **preuve** : une mesure, un relevé, une observation sur place.

Trois signes montrent que l'on peut s'arrêter :

- on peut **agir** sur cette cause ;
- en la remettant, on **recrée** le défaut ;
- en la retirant, le défaut **disparaît**.

Une chaîne qui finit par « l'opérateur était distrait » n'est pas finie. Tout le monde est distrait un jour. On demande alors pourquoi une distraction suffit à livrer une pièce sans joint.

## D5 et D6 : choisir, puis prouver

Les actions n'ont pas la même force. De la plus solide à la plus faible :

1. rendre l'erreur impossible, avec un détrompeur ;
2. arrêter la machine quand elle se produit ;
3. avertir par un signal ;
4. ajouter un contrôle humain ;
5. rappeler la consigne.

Il reste à prouver l'effet. Avant l'action, une part $p$ des pièces avait le défaut. On observe maintenant $n$ pièces, toutes bonnes. Est-ce l'action, ou la chance ? Pour que la chance seule ait moins de 5 % de probabilité, il faut :

$$n \geq \frac{\ln 0{,}05}{\ln(1 - p)}$$

::: demonstration Combien de pièces bonnes pour y croire ?

**Données.** Avant l'action, chaque pièce avait le défaut avec la probabilité $p$, entre 0 et 1, indépendamment des autres.

**On cherche.** Le nombre $n$ de pièces bonnes à observer.

**Raisonnement.** Démonstration directe : on suppose que rien n'a changé, et l'on calcule la probabilité de ne voir aucun défaut.

:::: calcul Isoler le nombre de pièces
- [3] Si rien n'a changé, la probabilité de voir $n$ pièces bonnes de suite est $(1 - p)^n$.
- [3] On veut $(1 - p)^n \leq 0{,}05$. Le logarithme est croissant : $n\,\ln(1 - p) \leq \ln 0{,}05$.
- [4] On divise par $\ln(1 - p)$, qui est négatif : le sens de l'inégalité change.
- [1] On obtient :

  $$n \geq \frac{\ln 0{,}05}{\ln(1 - p)}$$

::::

**Conclusion.** Au-delà de $n$ pièces bonnes, la chance seule explique mal le résultat. Le nombre $n$ n'a pas d'unité.

**Source.** [Institut de technologie du Massachusetts (MIT), introduction aux probabilités et aux statistiques](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

:::

Pour un petit $p$, on retient $n \approx 3/p$. Avec 2 % de défauts, il faut environ 150 pièces.

## D7 et D8 : étendre et conclure

**D7.** On cherche les lignes et les produits où la même cause existe. On met à jour la gamme, l'[AMDEC](../fil-2-analyse-technique/amdec-processus-fabrication.md) et le plan de contrôle. Sinon, la leçon part avec la personne qui l'a apprise.

**D8.** On montre le résultat, on remercie, on clôture. Un problème ouvert depuis huit mois ne mobilise plus personne.

## La place de l'ISO 9001

La norme **ISO 9001** décrit ce que doit faire une organisation pour satisfaire ses clients de façon régulière. Son édition 2026 remplace celle de 2015, avec trois ans pour s'adapter. Elle garde le même moteur : planifier, faire, vérifier, agir.

- Elle **demande** de traiter chaque non-conformité, d'en chercher la cause, puis de vérifier l'effet de l'action.
- Elle **ne demande pas** la méthode 8D : chaque entreprise choisit la sienne.
- Le certificat porte sur **l'organisation**. Il ne garantit pas chaque pièce.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["AMDEC procédé<br/>imaginer la panne<br/>(BAC+3)"] --> C["Méthode 8D<br/>résoudre la panne<br/>(BAC+3)"]
    B["Plans d'expériences<br/>(BAC+3)"] --> C
    C -->|"la leçon"| A
    C --> D["Kaizen<br/>améliorer sans attendre"]
```

L'AMDEC imagine les défauts avant la production. La méthode 8D traite celui qui est passé, et enrichit l'AMDEC en retour.

# Exemple travaillé

**Huit boîtiers sans joint.** Un client a reçu 120 boîtiers étanches. Il en renvoie huit : le joint manque.

**D1.** Une monteuse, un contrôleur, un technicien méthodes, une responsable qualité qui pilote.

**D2.** On compare.

| Question | Touché | Pas touché |
|---|---|---|
| Quoi ? | boîtier B12 | boîtier B14, même ligne |
| Quand ? | vendredi, fin d'après-midi | le reste de la semaine |
| Où ? | poste 3 | poste 4 |

**D3.** Il reste 112 boîtiers chez le client, 60 en camion et 40 au magasin : 212 à trier, à 2 min pièce, soit environ 7 h. Le tri en trouve trois autres.

**D4.** Deux chaînes, vérifiées sur place.

- **Apparition.** Le joint manque → le bac était vide → le réapprovisionnement passe à 14 h → le vendredi, la cadence augmente → **rien ne signale un bac presque vide**.
- **Non-détection.** Le boîtier est parti → le contrôle a dit « bon » → il vérifie l'aspect → **l'étanchéité n'est mesurée que sur une pièce par lot**.

**D5.** Un second bac prend le relais, et le premier vide sert de signal. Le support du poste 3 reçoit un capteur : sans joint, le vissage ne démarre pas.

**D6.** Le vendredi, 8 pièces sur 120 étaient mauvaises : $p \approx 6{,}7$ %. Il faut donc 44 boîtiers bons, montés eux aussi un vendredi en fin de journée. On en observe 130, tous bons. On retire aussi un joint exprès : le vissage reste bloqué.

**D7.** Deux autres postes utilisent des bacs sans signal. On les équipe. L'AMDEC gagne une ligne.

**D8.** Dossier clos après six semaines. L'équipe présente son travail à la réunion du matin.

![Probabilité de ne voir aucun défaut par chance, selon le nombre de pièces observées ; sous 5 % à partir de 44 pièces](img/huit-preuve.svg)

**Sur le graphe.**

- **Courbe bleue.** La chance de ne voir aucun défaut si l'action n'a rien changé.
- **Ligne rouge.** Le seuil de 5 %.
- **Interprétation.** Après 10 pièces bonnes, la chance explique encore la moitié des cas. Il faut de la patience.

```python run
from math import ceil, log


def pieces_needed(rate, risk=0.05):
    """Good pieces in a row before luck becomes unlikely."""
    return ceil(log(risk) / log(1 - rate))


rate = 8 / 120
print(f"taux de départ : {100 * rate:.1f} %".replace(".", ","))
print(f"pièces à observer : {pieces_needed(rate)}")
for seen in (10, 44, 130):
    luck = 100 * (1 - rate) ** seen
    print(f"{seen} pièces bonnes : chance seule",
          f"{luck:.2f} %".replace(".", ","))
for percent in (2, 0.5, 0.1):
    count = pieces_needed(percent / 100)
    print(f"défaut de {percent} % : {count} pièces".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : arrêter après la réparation. **Copie fautive :** « Boîtiers remplacés, dossier clos. » **Diagnostic :** la cause est toujours là. **Correction :** aller jusqu'à D7.

> **Piège n°2** : enquêter avant de protéger. **Copie fautive :** « On trie quand on aura compris. » **Diagnostic :** d'autres pièces partent pendant l'enquête. **Correction :** bloquer le stock dans l'heure.

> **Piège n°3** : s'arrêter à une personne. **Copie fautive :** « Cause : erreur humaine. Action : rappel. » **Diagnostic :** la prochaine personne fera la même erreur. **Correction :** demander ce qui a rendu l'erreur possible.

> **Piège n°4** : garder le tri pour toujours. **Copie fautive :** « On contrôle tout à la main depuis deux ans. » **Diagnostic :** la mesure de protection est devenue la solution. **Correction :** une date de fin pour chaque mesure provisoire.

> **Piège n°5** : crier victoire trop tôt. **Copie fautive :** « Vingt pièces bonnes, c'est réglé. » **Diagnostic :** avec 2 % de défauts, on voit cela deux fois sur trois par chance. **Correction :** calculer $n$, puis observer dans les mêmes conditions.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Réparer, ou résoudre ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque geste, dites s'il s'agit d'une protection, d'une correction ou d'une action corrective.

1. Reprendre dix pièces mal percées.
2. Bloquer le lot au magasin.
3. Remplacer un plan périmé par un affichage relié à la base des plans.
4. Rappeler à l'équipe de bien lire le plan.

**Solution**

1. **Correction.** Les pièces sont sauvées, la cause demeure.
2. **Protection.**
3. **Action corrective.** Un vieux plan ne peut plus traîner sur le poste.
4. **Aucune des trois, ou presque.** Un rappel ne change ni la pièce, ni la cause. C'est l'action la plus faible de la liste.

## Exercice 2 — Un bon énoncé

**Difficulté : 2/5**

**Énoncé.** Le rapport dit : « Problème de peinture sur les portes, sûrement la nouvelle peinture. » On apprend que 14 portes sur 200 ont des bulles, en bas à gauche, seulement sur la cabine 2, depuis mardi. La nouvelle peinture sert dans les deux cabines depuis un mois.

1. Récrivez l'énoncé.
2. Que nous apprend la cabine 1 ?
3. Quelle question poser ensuite ?

**Solution**

1. **« Depuis mardi, 14 portes sur 200 peintes en cabine 2 ont des bulles en bas à gauche. La cabine 1 n'est pas touchée. »** Aucune cause n'y figure.
2. **La peinture n'explique pas tout.** Les deux cabines l'utilisent, et une seule a le défaut.
3. **Qu'est-ce qui a changé mardi en cabine 2 ?** Un pistolet, un filtre, un réglage de hauteur. Le bas à gauche oriente vers un geste ou une buse.

## Exercice 3 — Jusqu'où bloquer ?

**Difficulté : 3/5**

**Énoncé.** À 15 h, un contrôle trouve un perçage trop grand. Le contrôle précédent, bon, date de 10 h. La machine fait 60 pièces par heure. À 13 h, 120 pièces sont parties chez le client.

1. Combien de pièces sont suspectes ? Où sont-elles ?
2. Trier une pièce prend 30 s. Combien de temps faut-il ?
3. On veut limiter le tri à 60 pièces la prochaine fois. Que changer ?
4. Le tri montre que le défaut commence à la pièce 210. À quelle heure était-ce ?

**Solution**

1. **300 pièces, dont 120 chez le client ou en route.** Tout ce qui a été fait depuis le dernier contrôle bon est suspect.
2. **2 h 30.** $300 \times 30 = 9\,000$ s.
3. **Un contrôle par heure.** L'intervalle entre deux contrôles fixe la taille du tri.
4. **13 h 30.** $210/60 = 3{,}5$ h après 10 h. Les pièces parties à 13 h sont donc bonnes. On vérifie quand même un échantillon avant de lever le blocage.

## Exercice 4 — Une chaîne à refaire

**Difficulté : 3/5**

**Énoncé.** Des cartons partent sans étiquette. L'équipe écrit : « Pas d'étiquette → oubli → opérateur fatigué → fin de poste → rappeler la consigne. »

1. Quels sont les deux défauts de cette chaîne ?
2. Proposez une chaîne d'apparition, puis une chaîne de non-détection.
3. Choisissez une action forte pour chacune.

**Solution**

1. **Elle finit sur une personne, et elle oublie la détection.** Aucune réponse n'est prouvée non plus.
2. **Voici un exemple, à vérifier sur place.**
   - Apparition : pas d'étiquette → l'imprimante était arrêtée → le rouleau était fini → rien n'annonce la fin du rouleau.
   - Non-détection : le carton est parti → le quai ne lit pas les étiquettes → la lecture est facultative.
3. **Une alerte de fin de rouleau, et un quai qui refuse un carton non lu.** La seconde action protège aussi des causes que l'on n'a pas trouvées.

## Exercice 5 — L'auditrice pose trois questions

**Difficulté : 4/5**

**Énoncé.** Une auditrice ISO 9001 étudie un dossier : réclamation reçue le 3 mars, pièces remplacées le 5, « action : sensibilisation du personnel », dossier clos le 6.

1. Quelles étapes manquent ?
2. Le directeur répond : « Nous sommes certifiés, donc nos pièces sont bonnes. » Que penser de cette phrase ?
3. Le même défaut est revenu en juin. Pourquoi est-ce plus grave ?

**Solution**

1. **La cause, la preuve d'efficacité, et la recherche du même risque ailleurs.** En trois jours, aucune donnée n'a pu être observée.
2. **Elle confond l'organisation et la pièce.** Le certificat dit que l'entreprise sait traiter ses défauts. La conformité d'une pièce vient de sa fabrication et de ses contrôles.
3. **Le système lui-même a échoué.** Une réclamation isolée arrive partout. Un retour montre que l'action n'a pas été vérifiée. Un auditeur classe souvent ce cas en écart majeur.

## Exercice 6 — Une chance sur trois

**Difficulté : 4/5**

**Énoncé.** Un défaut touchait 2 % des pièces. Après l'action, 50 pièces sont bonnes.

1. Quelle était la probabilité de ce résultat sans aucune amélioration ?
2. Combien de pièces faut-il observer ?
3. Un autre défaut touche 0,1 % des pièces. Faites le calcul. Que proposez-vous ?

**Solution**

1. **36 %.** $0{,}98^{50} \approx 0{,}364$. On ne peut rien conclure.
2. **149 pièces.** $\ln 0{,}05/\ln 0{,}98 \approx 148{,}3$.
3. **2 995 pièces : des semaines de production.** On vérifie alors le **mécanisme**. On remet la cause exprès, et l'on regarde si l'action bloque le défaut. Dix essais provoqués valent mieux que mille pièces regardées passer.

## Exercice 7 — De quelle machine vient la pièce ? (exercice pivot : probabilités conditionnelles)

**Difficulté : 5/5**

**Énoncé.** Trois machines font le même axe. Une pièce défectueuse revient, sans marquage.

| Machine | M1 | M2 | M3 |
|---|---|---|---|
| Part de la production | 50 % | 30 % | 20 % |
| Part de défauts | 1 % | 2 % | 5 % |

**Rappel.** Le cours [probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) définit $P_A(B) = P(A \cap B)/P(A)$ : la probabilité de $B$ quand on sait que $A$ est arrivé.

1. Quelle est la part de défauts dans toute la production ?
2. Démontrez la formule qui donne la probabilité de chaque machine, sachant que la pièce est mauvaise.
3. Calculez les trois probabilités.
4. Par quelle machine commencer l'enquête ? Est-ce une preuve ?

**Solution**

1. **2,1 %.** $0{,}5 \times 0{,}01 + 0{,}3 \times 0{,}02 + 0{,}2 \times 0{,}05 = 0{,}021$.

::: demonstration

**Données.** Les événements $M_1$, $M_2$, $M_3$ : la pièce vient de cette machine, et d'une seule. L'événement $D$ : la pièce est défectueuse, avec $P(D) > 0$.

**On cherche.** La probabilité $P_D(M_i)$.

**Raisonnement.** Démonstration directe : on écrit de deux façons la probabilité d'avoir la machine $i$ **et** un défaut.

:::: calcul Retourner la condition
- [3] Par définition : $P(M_i \cap D) = P(M_i)\,P_{M_i}(D)$, et aussi $P(M_i \cap D) = P(D)\,P_D(M_i)$.
- [3] Les deux expressions sont égales. On divise par $P(D)$, qui n'est pas nul.
- [4] Les trois machines couvrent tous les cas, sans se recouvrir : $P(D)$ est la somme des trois produits $P(M_k)\,P_{M_k}(D)$.
- [1] On trouve :

  $$P_D(M_i) = \frac{P(M_i)\,P_{M_i}(D)}{\sum_k P(M_k)\,P_{M_k}(D)}$$

::::

**Conclusion.** C'est la formule de Bayes. Le résultat est un nombre sans unité, entre 0 et 1. La somme des trois vaut 1.

:::

2. **Une vérification simple.** Si une seule machine faisait des défauts, la formule lui donnerait 1.

3. **24 %, 29 % et 48 %.** Pour M3 : $0{,}010/0{,}021 \approx 0{,}476$.

4. **Par M3, sans l'accuser.** Elle fait une pièce sur cinq, et presque un défaut sur deux. Mais une fois sur deux, la pièce vient d'ailleurs. On cherche un indice : une trace d'outil, une date, un numéro de lot. Et l'on propose de marquer les pièces.

![Part de production et part des défauts des trois machines ; M3 produit 20 % et cause 48 % des défauts](img/huit-ex-machines.svg)

**Sur le graphe.**

- **Barres bleues.** La part de la production.
- **Barres rouges.** La part des défauts.
- **Interprétation.** Quand la barre rouge dépasse la bleue, la machine fait plus que sa part de défauts.

```python run
import random

random.seed(3)
SHARE = {"M1": 0.50, "M2": 0.30, "M3": 0.20}
DEFECT = {"M1": 0.01, "M2": 0.02, "M3": 0.05}

total = sum(SHARE[m] * DEFECT[m] for m in SHARE)
print(f"défauts dans la production : {100 * total:.1f} %"
      .replace(".", ","))

found = dict.fromkeys(SHARE, 0)
for _ in range(400000):
    machine = random.choices(list(SHARE), SHARE.values())[0]
    if random.random() < DEFECT[machine]:
        found[machine] += 1
count = sum(found.values())
for m in SHARE:
    formula = SHARE[m] * DEFECT[m] / total
    print(f"{m} : formule {100 * formula:.0f} %,",
          f"simulation {100 * found[m] / count:.0f} %")
```

**Ce que cela représente.**

- **Données.** Une part de production et une part de défauts par machine.
- **Méthode.** On retourne la condition : $P_D(M_3) = P(M_3)\,P_{M_3}(D)/P(D)$.
- **Résultat.** $P_D(M_3) = 0{,}010/0{,}021 \approx 0{,}48$.
- **Interprétation.** La probabilité dit où chercher d'abord. La preuve viendra de l'atelier.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Pourquoi protéger le client avant de chercher la cause ?
2. Quelles sont les deux causes à chercher ?
3. Quelle est l'action la plus solide ?
4. Un défaut touchait 2 % des pièces. Combien de pièces bonnes faut-il observer ?
5. Le problème est résolu. Quel document de prévention met-on à jour ?

**Solution**

1. **D'autres pièces partent pendant l'enquête.** À revoir : [Les huit étapes](#les-huit-etapes).
2. **Celle de l'apparition et celle de la non-détection.** À revoir : [Deux causes pour un seul défaut](#deux-causes-pour-un-seul-defaut).
3. **Rendre l'erreur impossible.** À revoir : [D5 et D6 : choisir, puis prouver](#d5-et-d6-choisir-puis-prouver).
4. **Environ 150.** À revoir : [D5 et D6 : choisir, puis prouver](#d5-et-d6-choisir-puis-prouver).
5. **L'AMDEC du procédé, avec le plan de contrôle.** À revoir : [AMDEC procédé](../fil-2-analyse-technique/amdec-processus-fabrication.md).

## L'essentiel

- On protège, on comprend, on agit, on partage.
- Un défaut livré a deux causes : il est né, et il est passé.
- Une chaîne de « pourquoi » se prouve à chaque maillon.
- On change le poste de travail avant de faire la leçon aux gens.
- L'efficacité se prouve avec assez de pièces, dans les mêmes conditions.
- Deux formules :
  - $\boldsymbol{n \geq \dfrac{\ln 0{,}05}{\ln(1 - p)}}$ pour prouver une action
  - $\boldsymbol{P_D(M_i) = \dfrac{P(M_i)\,P_{M_i}(D)}{P(D)}}$ pour savoir où chercher
- Image mentale : la flaque sous l'évier. L'éponge d'abord, le joint ensuite, l'isolation pour ne plus y revenir.

# Récapitulatif / antisèche

| Étape | Question | Preuve attendue |
|---|---|---|
| D1 | Qui travaille dessus ? | une équipe, un pilote qui décide |
| D2 | Que se passe-t-il exactement ? | des faits, touché et pas touché |
| D3 | Le client est-il à l'abri ? | pièces bloquées et triées, nombres notés |
| D4 | Pourquoi est-il né ? Pourquoi est-il passé ? | défaut recréé, puis supprimé |
| D5 | Quelle action, et de quelle force ? | détrompeur avant rappel |
| D6 | Est-ce que cela marche ? | $n$ pièces bonnes, ou défaut provoqué |
| D7 | Où cela peut-il encore arriver ? | AMDEC et gammes à jour |
| D8 | Est-ce fini ? | dossier clos, équipe remerciée |

# Ressources et liens

## Sources du cours

- [Agence spatiale américaine (NASA), règles d'enquête sur les incidents](https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPR&c=8621&s=1D) : causes directes, causes racines, preuves. En anglais.
- [Institut national de recherche et de sécurité (INRS), la méthode de l'arbre des causes](https://www.inrs.fr/media.html?refINRS=ED%206163) : une autre façon de remonter aux causes, sans chercher de coupable.
- [Institut de technologie du Massachusetts (MIT), introduction aux probabilités et aux statistiques](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) : tests, loi binomiale et formule de Bayes, en anglais.
- [Association française de normalisation (AFNOR), la certification ISO 9001](https://certification.afnor.org/qualite/certification-afaq-iso-9001) et [les éditions 2026](https://www.afnor.org/en/decryptions/environmental-protection/iso-9001-and-iso-14001-an-overview-of-the-latest-version/).
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : méthode 8D et cinq pourquoi (YouTube)](https://www.youtube.com/results?search_query=methode+8D+resolution+de+probleme+cinq+pourquoi+exemple)
- [Plans d'échantillonnage](../../mathematiques/fil-4-statistiques/plans-echantillonnage-controle-reception.md) : contrôler un lot sans regarder toutes les pièces.
