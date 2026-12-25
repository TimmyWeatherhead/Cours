---
id: Timmy-IND-ABE-CCHA-001
titre: Le cahier des charges fonctionnel
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, cahier-des-charges, consultation, reception]
ordre: 5
resume: Le cahier des charges fonctionnel est la référence du besoin d'AeroRive, de ses exigences et des réponses des fournisseurs, avant la conception de la cellule. On y apprend ses trois parties, la traçabilité jusqu'aux essais de réception, le classement des offres et la transmission d'une version approuvée aux étapes suivantes du projet.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : norme française (NF) et européenne (EN) NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel** · **Vient de** : [Critères, niveaux et flexibilité](criteres-niveaux-flexibilite.md) · **Sert à** : [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md), [fil 2 (analyse technique de la solution choisie)](../fil-2-analyse-technique/analyse-fonctionnelle-interne.md), [analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) du moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 2 « Déterminer le besoin d'un client dans un cas industriel en collaboration » et niveau 3 « Déterminer le besoin d'un client dans un cas industriel » ; composante essentielle « En traduisant de façon pertinente et exhaustive les caractéristiques attendues en exigences techniques » ; référentiel du métier : NF EN 16271 et NF EN 12973

**À la fin de ce cours, vous saurez :**

- ranger chaque information dans la bonne partie du document (exercice 1) ;
- vérifier que chaque exigence pourra être prouvée (exercice 2) ;
- comparer des offres par leur satisfaction et leur coût (exercices 3 et 5) ;
- répondre à un fournisseur qui laisse une case vide (exercice 4) ;
- dire si le choix tient quand les coûts ou la durée changent (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème : trois fournisseurs, trois réponses incomparables

AeroRive fabrique des supports et des équerres aéronautiques, les emballe en cartons identifiés et veut automatiser leur palettisation. L'entreprise a validé son besoin, décrit le milieu extérieur et caractérisé chaque fonction par un critère, un niveau et une flexibilité. Il reste à consulter des fournisseurs. Le service industrialisation envoie un CdCF aux candidats.

Trois offres reviennent. La première annonce 30 cartons par minute, la deuxième une « grande souplesse », la troisième un prix très bas sans parler de cadence. Aucune ne répond aux mêmes questions. On ne peut ni les comparer ni dire laquelle satisfait le besoin.

Le **cahier des charges fonctionnel** (CdCF) évite ce désordre. Il transmet à tous les fournisseurs le même besoin, chiffré de la même manière, et leur demande de répondre dans le même cadre.

::: facile
L'usine demande des offres à plusieurs fournisseurs.
Chaque fournisseur répond à sa façon.
Les réponses sont alors difficiles à comparer.
Le **cahier des charges fonctionnel** pose les mêmes questions à tous.
:::

## Ce que dit la norme : exprimer le besoin, pas la solution

La norme NF EN 16271 décrit l'expression fonctionnelle du besoin et le cahier des charges fonctionnel. Elle remplace l'ancienne norme française NF X50-151. En substance, elle définit le CdCF ainsi.

- **Un document du demandeur.** Celui qui a le besoin l'écrit, ou le fait écrire, avant de connaître la solution.
- **Un besoin exprimé en fonctions.** Le texte décrit des fonctions de service et des contraintes, jamais des pièces ou des technologies.
- **Des fonctions caractérisées.** Chaque fonction porte un ou plusieurs critères d'appréciation, avec un niveau et une flexibilité.
- **Un appel à proposer.** Le fournisseur reste libre du « comment », pourvu qu'il atteigne les niveaux demandés.

Le CdCF rassemble le travail des quatre cours précédents. La bête à cornes, la pieuvre, les fonctions et leurs critères deviennent un seul document, signé et diffusé.

::: facile
La norme dit comment écrire ce document.
Le **demandeur** écrit le document.
Il décrit des **fonctions**, avec des nombres.
Le **fournisseur** choisit la machine qui atteint ces nombres.
:::

## Cahier des charges fonctionnel ou spécification technique

Un **cahier des charges technique**, ou spécification technique, décrit une solution : « palettiseur à couches, pince à rouleaux, convoyeur d'accumulation de 6 m ». Il dit comment faire. Le CdCF dit seulement ce qu'il faut obtenir.

Cette différence décide qui doit corriger une machine trop lente.

- **Avec un CdCF.** Le fournisseur choisit la solution et s'engage sur les niveaux. Si la cadence n'est pas atteinte, c'est à lui de corriger.
- **Avec une spécification imposée.** Le demandeur a choisi la solution. Si la machine livrée est conforme mais trop lente, le fournisseur n'a commis aucune faute.
- **Dans la suite du projet.** Le fournisseur retenu rédige lui-même sa spécification technique. Elle répond au CdCF, critère par critère, et ouvre l'analyse technique du fil 2.

::: facile
Un autre document décrit une machine : c'est une **spécification**.
Le **cahier des charges** dit le **but** à atteindre.
Le fournisseur choisit la machine.
Il s'engage à atteindre les nombres du but.
:::

## Pour aller plus loin : le document devient un contrat

Dans un grand projet, le cahier des charges est joint au contrat. On lui ajoute alors quatre choses :

- **Un numéro par exigence.** « CdCF-12 : cadence au nouveau format d'au moins 24 palettes/h, F0 ». On cite ce numéro en réunion, dans l'offre et dans le compte rendu d'essai.
- **Un ordre entre les documents.** Si l'offre contredit le cahier des charges, lequel compte ? Le contrat le dit d'avance.
- **Une procédure de modification.** Changer un niveau demande une fiche chiffrée, puis un accord signé, appelé avenant.
- **Un essai par exigence.** Avec sa méthode et la valeur qui décide.

Le cahier des charges dit ce qui est demandé. Le contrat dit qui paie l'écart : voir [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md).

::: facile
Le document peut entrer dans le **contrat**.
Chaque exigence reçoit un **numéro**.
Un changement demande un accord écrit et signé.
:::

## Quand ce document aide, quand il gêne

| Situation | Le cahier des charges fonctionnel… | Quoi faire |
|---|---|---|
| Plusieurs solutions sont possibles | **aide** : chacun propose la sienne | appeler les variantes |
| Un fournisseur est déjà choisi | **aide** encore : il fixe ce qu'on recevra | garder la partie 2 et les essais |
| On achète une pièce sur catalogue | **gêne** : trop long pour rien | donner la référence et la quantité |
| La machine doit s'ajouter à un parc identique | **gêne** si l'on cache cette contrainte | l'écrire comme une contrainte, avec sa raison |
| Personne ne sait ce qu'il veut | **gêne** : on chiffre des idées floues | revenir à la [bête à cornes](besoin-bete-a-cornes.md) |

::: facile
Ce document sert quand plusieurs machines peuvent convenir.
Pour une simple pièce, une référence suffit.
:::

# Les règles et les outils

## Règle 1 : écrire trois parties, dans cet ordre

Cette règle évite qu'un fournisseur cherche l'information, ou pire, l'invente. La norme organise le CdCF en grandes parties. Le cours en retient trois, qui répondent chacune à une question du fournisseur.

![Structure du cahier des charges fonctionnel en trois parties : 1, présentation du problème et du contexte (AeroRive, cellule de palettisation, enjeux et limites) ; 2, expression fonctionnelle du besoin (fonctions de service et contraintes, chacune avec critère, niveau et flexibilité de F0 à F3) ; 3, cadre de réponse demandé aux fournisseurs (tableau de réponse, coût global sur 7 ans, appel à variantes). Le demandeur écrit le document, les fournisseurs y répondent.](img/cdcf-structure.svg)

**Sur le schéma.**

- **Cadre bleu, partie 1.** Le contexte : qui demande, pour quelle ligne, quels cartons, quels enjeux, quelles limites d'étude. Le fournisseur y apprend pourquoi on le consulte.
- **Cadre vert, partie 2.** L'expression fonctionnelle du besoin : les fonctions de service et les contraintes, chacune caractérisée par critère, niveau et flexibilité.
- **Cadre orange, partie 3.** Le cadre de réponse : le tableau que chaque fournisseur remplit, le coût global demandé et l'appel à variantes.
- **Flèches violette et brune.** La flèche violette part du demandeur, qui écrit le document. La flèche brune le porte aux fournisseurs, qui y répondent par leurs offres.
- **Interprétation.** Aucun cadre ne nomme une technologie : le palettiseur à couches et le manipulateur assisté peuvent répondre au même document.

La partie 3 contient souvent un **appel à variantes**. Le demandeur y invite chaque fournisseur à proposer, en plus de son offre de base, une autre solution qui atteint les mêmes niveaux. Il découvre parfois ainsi une réponse qu'il n'aurait pas imaginée.

## Règle 2 : mettre le besoin dans un tableau

Cette règle évite les exigences perdues au milieu d'un paragraphe. La partie 2 tient dans un tableau. Une ligne par critère, et pour chaque critère son niveau, sa limite d'acceptation et sa flexibilité. Ce tableau reprend celui du [cours précédent](criteres-niveaux-flexibilite.md), avec les codes des fonctions ; en voici un extrait.

| Fonction | Critère | Niveau | Limite | Flexibilité |
|---|---|---|---|---|
| FP1 (fonction principale) : constituer des palettes européennes (EUR) | cadence au format actuel | au moins 30 palettes/h | 30 palettes/h | F0 |
| FP1 | cadence au nouveau format | au moins 24 palettes/h | 24 palettes/h | F0 |
| FP1 | hauteur de palette chargée | au plus 1 144 mm | 1 144 mm | F0 |
| FP1 | disponibilité sur 10 jours | au moins 95 % | 93 % | F1 |
| FC5 (fonction contrainte) : résister à l'ambiance | température de fonctionnement | de 5 à 30 °C | mêmes valeurs | F0 |
| FC6 (fonction contrainte) : protéger les personnes | niveau sonore au poste | au plus 75 dB(A) | 78 dB(A) | F1 |
| FC8 (fonction contrainte) : accepter les deux formats | temps de changement de format | au plus 15 min | 20 min | F2 |

Les quatre classes de flexibilité, définies au cours précédent, disent ce qui se négocie.

- **F0, flexibilité nulle.** Le niveau est impératif. Une offre qui ne l'atteint pas est éliminée.
- **F1, flexibilité faible.** Un écart léger peut s'accepter, s'il est justifié.
- **F2, flexibilité moyenne.** Le niveau se discute avec le fournisseur.
- **F3, flexibilité forte.** Le niveau est indicatif.

## Règle 3 : relire le document avant de l'envoyer

Cette règle évite de corriger une exigence quand les offres sont déjà arrivées. La relecture comporte trois contrôles.

- **Une revue avec les parties prenantes.** Production, maintenance, sécurité, achats et qualité relisent le texte ensemble. Chacune vérifie que son besoin y figure : voir [Parties prenantes](../../management-de-projet/fil-1-predictif/parties-prenantes.md).
- **Chaque critère est vérifiable.** On doit pouvoir le mesurer et trancher par oui ou par non. « Machine fiable » ne se mesure pas ; « disponibilité d'au moins 95 % sur 10 jours de production » se mesure.
- **La traçabilité.** Chaque fonction mène à un critère, et chaque critère à l'essai de réception qui le prouvera.

![Traçabilité du cahier des charges : chaque fonction (en bleu) porte un critère avec son niveau et sa flexibilité (en vert), et chaque critère a son essai de réception, chez le fournisseur (en violet) ou sur le site (en orange). Exemples : FP1, cadence au nouveau format d'au moins 24 palettes par heure, F0, essai d'une heure ; FC8, changement de format en 15 min au plus, F2, essai chronométré ; FP1, disponibilité d'au moins 95 %, F1, 10 jours de production.](img/cdcf-tracabilite.svg)

**Sur le schéma.**

- **Colonne bleue.** Les fonctions, écrites avec un verbe à l'infinitif, sans solution.
- **Colonne verte.** Le critère de chaque fonction, avec son niveau chiffré et sa flexibilité.
- **Cadres violets.** Les essais faits chez le fournisseur, avant expédition : la cadence et le changement de format s'y mesurent.
- **Cadre orange.** L'essai fait sur le site : la disponibilité ne se prouve qu'en production réelle, sur 10 jours.
- **Interprétation.** Chaque ligne se lit de gauche à droite sans trou : c'est la traçabilité. Une case vide à droite signale un critère que personne ne prouvera.

On mesure la traçabilité par le **taux de couverture** $\tau$, la part des critères qui ont un essai :

$$\tau = \frac{n_e}{n}$$

Ici $n$ est le nombre de critères d'acceptation du CdCF et $n_e$ le nombre de critères vérifiables qui ont un essai de réception prévu. On vise $\tau = 1$, soit 100 % de couverture des critères par un essai. Ce taux ne mesure pas, à lui seul, la conformité réglementaire de la machine.

## Règle 4 : imposer le même tableau de réponse

Cette règle évite de comparer trois documents qui ne parlent pas de la même chose. Pour chaque exigence, le fournisseur remplit six cases.

| Case à remplir | Question à laquelle elle répond |
|---|---|
| Numéro de l'exigence | À quelle ligne répond-on ? |
| Statut | Conforme, écart, sans réponse ou variante ? |
| Valeur garantie | Quel niveau le fournisseur s'engage-t-il à atteindre ? |
| Preuve | Quel document, calcul ou essai le montrera ? |
| Condition | Qu'est-ce qui peut changer le coût, le délai ou le résultat ? |
| Responsable et date | Qui fournit la preuve, et quand ? |

Trois lectures à retenir :

- « Conforme » sans valeur ni preuve : **à préciser**.
- Case vide : **question ouverte**, jamais un oui.
- Variante : on la juge **à part**, après avoir vérifié qu'elle tient les niveaux impératifs.

::: facile
Chaque fournisseur remplit le même tableau.
Une case vide n'est pas un oui.
On demande alors une réponse écrite.
:::

## Règle 5 : mettre la loi avant les notes

Cette règle évite d'acheter une machine qu'on n'a pas le droit de mettre en service. La machine d'AeroRive sera **mise sur le marché**, c'est-à-dire fournie pour la première fois, après le 20 janvier 2027. Elle relève donc du [règlement (UE) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj?locale=fr) de l'Union européenne sur les machines.

Le fabricant a trois tâches, dans cet ordre :

1. traiter les exigences de santé et de sécurité ;
2. écrire la documentation technique ;
3. suivre la procédure d'évaluation, puis signer la déclaration de conformité et poser le marquage CE.

La conformité ne reçoit pas de note : un bon prix ne la remplace pas. Le cahier des charges demande donc à part :

| Point à vérifier | Ce que l'offre doit dire |
|---|---|
| Périmètre | ce qui est fourni, ce qui ne l'est pas |
| Rôles | qui est le fabricant de l'ensemble installé |
| Procédure | laquelle s'applique, et qui la suit |
| Documents | quand arrivent la déclaration et la notice |

**Attention.** Ce tableau aide à suivre les preuves. Il ne rend pas la machine conforme. Le [cours sur l'AMDEC](../fil-2-analyse-technique/vers-amdec.md) reprend ces obligations.

::: facile
La sécurité passe avant le prix.
On demande qui fournit chaque document.
On vérifie tout avant de démarrer la machine.
:::

## Règle 6 : comparer les offres par leur valeur

Cette règle évite de choisir la moins chère, ou la plus belle, sans regarder l'autre côté. Les offres reçues se classent dans une **grille de dépouillement**, qui suit le tableau de la partie 2. La notation est celle du [cours précédent](criteres-niveaux-flexibilite.md), règles 4 et 5 ; on ne la change pas d'un cours à l'autre. On procède en trois temps.

- **Les critères F0 d'abord.** Une offre qui manque un seul niveau F0 est éliminée, quel que soit son prix.
- **La note globale ensuite.** Chaque critère reçoit une note $n_i$ de 0 à 4, selon la part $r$ de la tolérance consommée. Les poids $w_i$ viennent du tri croisé et totalisent 1.
- **La valeur enfin.** On rapporte la satisfaction au coût global de l'offre.

La **note globale** $N$ et la **satisfaction** $S$, entre 0 et 1, valent :

$$N = \sum_{i} w_i \, n_i \qquad S = \frac{N}{4}$$

$N$ est une moyenne pondérée : les poids sont positifs et totalisent 1. Elle reste donc entre la plus petite et la plus grande note, soit $0 \leq N \leq 4$. En divisant par 4, on obtient $0 \leq S \leq 1$.

Le **coût global** $C$ ajoute au prix d'achat $C_a$ les dépenses d'exploitation $C_e$ par an, sur la durée d'amortissement de $N_{an}$ années :

$$C = C_a + N_{an} \times C_e$$

La **valeur** de l'offre est le rapport vu au premier cours. On exprime $C$ en millions d'euros (M€) : $V$ se lit alors en satisfaction par million d'euros.

$$V = \frac{S}{C}$$

**Ce que cela représente.**

- **Données.** Une offre de note globale $N = 3{,}60$ sur 4, achetée et installée pour $C_a = 260$ k€, exploitée pour $C_e = 14$ k€ par an pendant $N_{an} = 7$ ans.
- **Résultat.** $S = 3{,}60/4 = 0{,}90$, $C = 260 + 7 \times 14 = 358$ k€, soit 0,358 M€, et $V = 0{,}90/0{,}358 \approx 2{,}51$ par M€.
- **Interprétation.** Ce nombre, pris seul, ne dit pas si l'offre est bonne. Il sert à comparer des offres notées sur la même grille, avec le même coût global.

## Règle 7 : préparer la réception dès maintenant

Cette règle évite de découvrir un défaut quand la machine est déjà payée et vissée au sol. Le CdCF dit aussi comment la machine sera reçue. La réception se fait en deux temps, qui reprennent la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

- **Essais de réception en usine (FAT).** Le sigle vient de l'anglais *factory acceptance test*. La machine est essayée chez le fournisseur, avant expédition, avec des cartons représentatifs fournis par AeroRive.
- **Essais de réception sur site (SAT).** Le sigle vient de l'anglais *site acceptance test*. La machine est essayée dans l'atelier, raccordée à la ligne 3, en production réelle.

Les essais en usine prouvent les critères qui se mesurent hors de l'atelier : cadence, changement de format, hauteur de palette. Les essais sur site prouvent ceux qui dépendent de l'atelier : ambiance, raccordement, disponibilité. Le lieu d'essai de chaque critère du tableau de la partie 2 se fixe donc dès la rédaction.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| CdCF | cahier des charges fonctionnel : besoin exprimé en fonctions caractérisées | document de consultation du moyen de palettisation |
| Spécification technique | description d'une solution | rédigée par le fournisseur retenu |
| Appel à variantes | invitation à proposer une autre solution qui atteint les niveaux | partie 3 du CdCF |
| F0 à F3 | classes de flexibilité, de nulle à forte | cadence : F0 |
| $\tau = n_e / n$ | taux de couverture des critères par un essai | viser 100 % |
| $w_i$ | poids du critère $i$, issu du tri croisé, avec $\sum w_i = 1$ | changement de format : 0,15 |
| $n_i$ | note de l'offre sur le critère $i$, de 0 à 4 | 2 pour 18 min |
| $N = \sum w_i n_i$ | note globale de l'offre, sur 4 | 3,60 |
| $S = N / 4$ | satisfaction du besoin, de 0 à 1 | 0,90 |
| $C = C_a + N_{an} \times C_e$ | coût global sur la durée d'amortissement | 0,358 M€ sur 7 ans |
| $V = S / C$ | valeur de l'offre, par million d'euros | 2,51 par M€ |
| FAT | essais de réception en usine, chez le fournisseur | 1 h de production d'essai |
| SAT | essais de réception sur site | 10 jours de production |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et validation<br/>bête à cornes"] --> B["Milieu extérieur<br/>diagramme pieuvre"]
    B --> C["Fonctions de service<br/>et contraintes"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
    E --> F["Consultation<br/>contrats et achats"]
    E --> G["Réception<br/>cycle en V"]
    E --> H["Fil 2 : analyse technique<br/>de la solution choisie"]
    H --> I["Fil 3 : chantier<br/>et réception"]
```

Ce cours ferme le fil rouge 1. Le [cours précédent](criteres-niveaux-flexibilite.md) a donné à chaque fonction un critère, un niveau et une flexibilité, et a noté des offres. Le CdCF assemble ces pièces en un document unique, que tous les fournisseurs reçoivent.

Trois suites en partent. La consultation et le contrat sont traités dans [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md). La réception suit la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md). L'offre retenue ouvre enfin le fil 2, l'[analyse technique de la solution choisie](../fil-2-analyse-technique/analyse-fonctionnelle-interne.md), et le métier d'acquisition de moyens industriels. Le [fil 3](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md) suit ensuite le chantier et la réception du moyen retenu.

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours ferme le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Besoin et consultation**. Il reçoit l'événement `Critères d'acceptation définis`. Il transmet `CdCF approuvé`, puis `Offre retenue`, avec les raisons du choix. Chaque exigence garde son numéro : on ne réécrit pas une version passée, on en crée une nouvelle.

# Exemple travaillé

Le responsable des méthodes rédige la partie 2 du CdCF du moyen de palettisation. Les niveaux doivent couvrir les deux formats de carton : celui d'aujourd'hui et celui annoncé dans deux ans.

**Étape 1, rappeler les deux formats.** Aujourd'hui : carton de 12 kg, 400 × 300 × 200 mm, 20 cartons/min, palettes de 5 couches de 8 cartons. Dans deux ans : carton de 8 kg, 400 × 240 × 160 mm, 24 cartons/min, 6 couches de 10 cartons.

**Étape 2, chiffrer la cadence.** On note $c_c$ la cadence des cartons, en cartons par minute, et $n_c$ le nombre de cartons par palette. L'indice 1 désigne le format actuel, l'indice 2 le nouveau. Une heure compte 60 minutes, donc la cadence de palettes $c_p$, en palettes par heure, vaut :

$$c_p = \frac{60 \times c_c}{n_c}$$

:::: calcul Cadence de palettes des deux formats
- [3] Format actuel : $n_c = 5 \times 8 = 40$ cartons par palette, pour $c_c = 20$ cartons/min.
- [4] En une heure, la ligne sort $60 \times 20 = 1\,200$ cartons, et $1\,200 / 40 = 30$.
- [2] Format actuel :

  $$c_{p,1} = \frac{60 \times 20}{40} = 30$$

- [3] Nouveau format : $n_c = 6 \times 10 = 60$ cartons par palette, pour $c_c = 24$ cartons/min.
- [4] En une heure, la ligne sort $60 \times 24 = 1\,440$ cartons, et $1\,440 / 60 = 24$.
- [2] Nouveau format :

  $$c_{p,2} = \frac{60 \times 24}{60} = 24$$

- [1] Résultat : $c_{p,1} = 30$ palettes/h et $c_{p,2} = 24$ palettes/h.

::::

Le CdCF garde donc deux niveaux F0, un par format : au moins 30 palettes/h aujourd'hui, au moins 24 palettes/h dans deux ans. Un seul chiffre ne suffit pas, car le format le plus rapide en cartons n'est pas le plus rapide en palettes.

**Étape 3, chiffrer la masse et la hauteur des palettes.** La palette vide pèse $m_0 \approx 25$ kg et mesure $h_0 = 144$ mm de haut. Avec $m_c$ la masse d'un carton, en kg, la masse chargée vaut $m = n_c \times m_c + m_0$, en kg :

$$m_1 = 40 \times 12 + 25 = 505 \qquad m_2 = 60 \times 8 + 25 = 505$$

On note $n_k$ le nombre de couches et $h_c$ la hauteur d'un carton, en mm. La hauteur chargée vaut $h = n_k \times h_c + h_0$, en mm :

$$h_1 = 5 \times 200 + 144 = 1\,144 \qquad h_2 = 6 \times 160 + 144 = 1\,104$$

**Ce que cela représente.**

- **Données.** Format 1 : 40 cartons de 12 kg, 5 couches de 200 mm. Format 2 : 60 cartons de 8 kg, 6 couches de 160 mm. Palette de 25 kg et 144 mm.
- **Résultat.** $m = 505$ kg pour les deux formats et $h = h_1 = 1\,144$ mm.
- **Interprétation.** Toute offre doit porter des palettes chargées de 505 kg et empiler jusqu'à 1 144 mm, sans dépasser cette hauteur.

**Étape 4, remplir le tableau.** Les deux cadences et la hauteur figurent déjà au tableau de la règle 2. Le responsable ajoute la ligne « masse de palette chargée acceptée au poste, au moins 505 kg, F0 ».

**Étape 5, placer les essais.** La cadence, la masse, la hauteur et le changement de format seront mesurés en usine (FAT). L'ambiance, le raccordement aux énergies et la disponibilité le seront sur site (SAT).

Ce programme calcule les niveaux à demander. Remplacez les cartons par les vôtres :

```python run
MINUTES_PER_HOUR = 60
EMPTY_PALLET_KG = 25
EMPTY_PALLET_MM = 144
FORMATS = {
    "actuel": {"cartons_per_min": 20, "layers": 5, "cartons_per_layer": 8,
               "carton_kg": 12, "carton_mm": 200},
    "futur": {"cartons_per_min": 24, "layers": 6, "cartons_per_layer": 10,
              "carton_kg": 8, "carton_mm": 160},
}

results = {}
for name, data in FORMATS.items():
    cartons_per_pallet = data["layers"] * data["cartons_per_layer"]
    cartons_per_hour = MINUTES_PER_HOUR * data["cartons_per_min"]
    pallets_per_hour = cartons_per_hour / cartons_per_pallet
    mass_kg = cartons_per_pallet * data["carton_kg"] + EMPTY_PALLET_KG
    height_mm = data["layers"] * data["carton_mm"] + EMPTY_PALLET_MM
    results[name] = (pallets_per_hour, mass_kg, height_mm)
    print(f"Format {name} : {pallets_per_hour:.0f} palettes/h, "
          f"{mass_kg} kg, {height_mm} mm")

for name, (pallets_per_hour, _, _) in results.items():
    print(f"Niveau F0 de cadence, format {name} : "
          f"au moins {pallets_per_hour:.0f} palettes/h")
max_mass_kg = max(mass_kg for _, mass_kg, _ in results.values())
max_height_mm = max(height_mm for _, _, height_mm in results.values())
print(f"Charge à porter : {max_mass_kg} kg")
print(f"Hauteur maximale : {max_height_mm} mm")
```

# Pièges classiques

> **Piège classique** : glisser une solution dans le document.
>
> **Copie fautive.** « Pince à ventouses montée sur un bras à six axes. »
>
> **Diagnostic.** Remplacez le produit par « une personne » : la phrase n'a plus de sens, donc elle décrit une solution. Si la machine est trop lente, la faute revient au demandeur.
>
> **Correction.** « Constituer des palettes EUR, au moins 24 palettes/h au nouveau format. »

> **Piège n°2** : écrire une exigence sans dire comment on la vérifiera.
>
> **Copie fautive.** « Machine robuste. Essai : conformité au cahier des charges. »
>
> **Diagnostic.** L'essai ne dit ni quoi mesurer, ni avec quoi, ni à partir de quelle valeur on refuse.
>
> **Correction.** « Au plus 2 arrêts par poste de 7 h. Essai : relevé des arrêts sur 10 jours, sur le site. »

> **Piège n°3** : calculer la valeur avant de contrôler les F0.
>
> **Copie fautive.** « Le manipulateur a une valeur de 6,37, contre 2,68 et 2,51. On l'achète. »
>
> **Diagnostic.** Il fait 18 palettes/h pour 24 demandées. Son petit prix cache une machine qui ne tient pas la ligne.
>
> **Correction.** La ligne F0 est la première de la grille. On ne calcule rien pour une offre éliminée.

> **Piège n°4** : lire un silence comme un accord.
>
> **Copie fautive.** « Le fournisseur n'a rien écrit sur la formation, donc elle est comprise. »
>
> **Diagnostic.** Qui pourra l'exiger à la livraison ? Personne : rien n'est écrit.
>
> **Correction.** Case vide, question posée par écrit, réponse jointe à l'offre.

> **Piège n°5** : comparer des coûts qui ne couvrent pas la même chose.
>
> **Copie fautive.** Offre A : achat et entretien, sur 7 ans. Offre B : achat seul, sur 5 ans.
>
> **Diagnostic.** Les deux nombres ne répondent pas à la même question.
>
> **Correction.** Même durée, mêmes postes de dépense, écrits dans la partie 3 avant l'envoi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dans quelle partie ?

**Difficulté : 1/5**

Voici six phrases du cahier des charges d'une table élévatrice :

- **a.** « Lever une charge de 300 kg au moins. »
- **b.** « Donner le coût sur 5 ans, entretien compris. »
- **c.** « L'atelier reçoit 40 moules par jour ; deux personnes se sont blessées au dos. »
- **d.** « Utiliser un vérin hydraulique. »
- **e.** « Accepter une prise de 230 V. »
- **f.** « Une autre solution qui tient les niveaux peut être proposée. »

1. Ranger chaque phrase dans la partie 1 (contexte), 2 (besoin) ou 3 (réponse).
2. Une phrase n'a sa place nulle part. Laquelle ? Que mettre à la place ?

**Solution**

1. Partie 1 : c. Partie 2 : a et e. Partie 3 : b et f.

2. La phrase **d** : c'est une solution. On demande : qu'est-ce que le vérin apporte ? Sans doute une montée sans à-coup. On écrit alors : « Monter sans à-coup : arrêt en moins de 20 mm. » Un vérin électrique pourra répondre aussi.

## Exercice 2 — Les exigences que personne ne vérifiera

**Difficulté : 2/5**

Voici le premier projet de cahier des charges du moyen de palettisation.

| N° | Critère | Essai prévu |
|---|---|---|
| 1 | cadence au nouveau format, au moins 24 palettes/h | usine : 1 h de production |
| 2 | cartons de 12 kg et de 8 kg | usine : essai des deux formats |
| 3 | changement de format en 15 min au plus | usine : chronomètre |
| 4 | hauteur de palette, 1 144 mm au plus | usine : mesure de 10 palettes |
| 5 | « machine fiable » | aucun |
| 6 | disponibilité d'au moins 95 % sur 10 jours | site : relevé des arrêts |
| 7 | « facile à nettoyer » | aucun |
| 8 | fonctionner de 5 à 30 °C | site : relevé sur 10 jours |
| 9 | aucun port de charge au poste | aucun |
| 10 | surface au sol, 25 m² au plus | site : mesure |

1. Calculer le taux de couverture.
2. Corriger les lignes 5, 7 et 9.
3. Le fournisseur propose « conforme au règlement » comme essai pour ces trois lignes. Que répondre ?
4. La ligne 8 est-elle vraiment prouvée par un essai de 10 jours en juin ?

**Solution**

1. Sept critères sur dix ont un essai : $\tau = 7/10 = 70$ %.

2. Par exemple :

| N° | Critère réécrit | Essai |
|---|---|---|
| 5 | au plus 2 arrêts par poste de 7 h | site : relevé des arrêts |
| 7 | nettoyage en 20 min au plus, sans outil | usine : chronomètre |
| 9 | inchangé, il était déjà clair | site : observation d'un poste complet |

3. Non. Cette phrase ne dit ni quoi mesurer, ni comment, ni quand on refuse. Et le règlement ne parle pas du temps de nettoyage.

4. Non : en juin, il ne fait pas 5 °C. Il faut un essai en hiver, ou un document du fournisseur sur la tenue au froid. Un taux de 100 % dit qu'un essai existe, pas qu'il est **bon**.

## Exercice 3 — La meilleure machine ou la meilleure affaire ?

**Difficulté : 3/5**

Deux offres passent tous les critères F0. Le coût se calcule sur 5 ans.

| Offre | Note globale | Achat et installation | Exploitation par an |
|---|---|---|---|
| X | 2,88 | 120 k€ | 12 k€ |
| Y | 3,20 | 165 k€ | 15 k€ |

1. Calculer la satisfaction et le coût global de chaque offre.
2. Calculer leur valeur. Laquelle choisir ?
3. Quel coût global donnerait à Y la valeur de X ?

**Solution**

1. $S_X = 2{,}88/4 = 0{,}72$ et $S_Y = 3{,}20/4 = 0{,}80$. Coûts : $120 + 5 \times 12 = 180$ k€ et $165 + 5 \times 15 = 240$ k€.

2. $V_X = 0{,}72/0{,}180 = 4{,}00$ et $V_Y = 0{,}80/0{,}240 \approx 3{,}33$ par million d'euros. **X** est la meilleure affaire, même si Y répond mieux au besoin.

3. Il faut $0{,}80/C = 4{,}00$, donc $C = 0{,}200$ M€ : 40 k€ de moins. L'acheteur a son objectif de négociation.

**À retenir.** La valeur dit combien de satisfaction on achète par euro. Si le besoin réclame plus de 0,72, il faut le dire **avant**, avec une note minimale.

## Exercice 4 — Que répondre à Mécapont ?

**Difficulté : 3/5**

L'offre de Mécapont contient :

- une liste des raccordements, sans nom de responsable ;
- un plan d'essais en usine ;
- un **projet** de déclaration de conformité, sans numéro de série ;
- rien sur l'exigence 18, le contenu de la formation de maintenance. Le commercial dit au téléphone : « Elle est comprise dans le prix. »

1. Pour chaque point, dire s'il est clos, à compléter ou ouvert.
2. Écrire la question à poser pour l'exigence 18.
3. Le projet de déclaration est-il une faute du fournisseur ?

**Solution**

1. Aucun point n'est clos :

| Point | État | Ce qui manque |
|---|---|---|
| raccordements | à compléter | un responsable par ligne |
| plan d'essais | à compléter | le comparer aux critères du cahier des charges |
| déclaration | à compléter | la version finale, pour cette machine précise |
| exigence 18 | ouvert | tout : le prix ne dit pas le contenu |

2. « Exigence 18 : merci d'indiquer par écrit les sujets traités, la durée, le nombre de personnes formées et la façon de vérifier ce qu'elles ont appris. »

3. Non. La machine n'est pas encore construite : la déclaration finale ne peut pas exister. On note seulement sa date, avant la mise en service.

## Exercice 5 — Choisir le moyen de palettisation

**Difficulté : 4/5**

AeroRive a reçu trois offres. Les niveaux, les limites et les poids sont ceux du [cours précédent](criteres-niveaux-flexibilite.md#exemple-travaille). Le coût se calcule sur 7 ans.

| Critère | Poids | A : palettiseur à couches | B : robot (Mécapont) | C : manipulateur assisté |
|---|---|---|---|---|
| C1 cadence (F0, ≥ 24 palettes/h) | 0,35 | 30 | 28 | 18 |
| C2 bruit (≤ 75 dB(A), limite 78) | 0,35 | 74 | 75,5 | 72 |
| C3 changement de format (≤ 15 min, limite 20) | 0,15 | 18 | 12 | 10 |
| C4 formation (≤ 2 jours, limite 4) | 0,10 | 2 | 3 | 1 |
| C5 maintenance (≤ 2 h par semaine, limite 3) | 0,05 | 2,5 | 2 | 1 |
| achat et installation | — | 260 k€ | 210 k€ | 60 k€ |
| exploitation par an | — | 14 k€ | 16 k€ | 6 k€ |

1. Quelle offre est éliminée ?
2. Noter les deux autres, puis calculer $N$, $S$ et $C$.
3. Calculer leur valeur et choisir.
4. De combien l'offre perdante devrait-elle baisser son coût ?

**Solution**

1. **C** : 18 palettes/h, sous le niveau F0 de 24.

2. Pour A, les valeurs de $r$ sont négative, 0,6, 0 et 0,5 : notes 4, 4, 2, 4, 2. Pour B : 0,17, négative, 0,5 et 0 : notes 4, 3, 4, 2, 4.

| Offre | $N$ | $S$ | $C$ | $V$ |
|---|---|---|---|---|
| A | 3,60 | 0,90 | $260 + 7 \times 14 = 358$ k€ | 2,51 par M€ |
| B | 3,45 | 0,8625 | $210 + 7 \times 16 = 322$ k€ | 2,68 par M€ |

3. **B**. Elle est un peu plus bruyante, mais elle coûte 36 k€ de moins et change vite de format. Le futur carton rendra ce changement fréquent.

4. Il faut $0{,}90/C = 0{,}8625/0{,}322$, donc $C = 0{,}336$ M€ : **22 k€** de moins.

![Grille de dépouillement des trois offres : C, éliminée sur la cadence ; A, N = 3,60, coût 0,358 M€, valeur 2,51 ; B, N = 3,45, coût 0,322 M€, valeur 2,68, retenue](img/cdcf-grille.svg)

**Sur le schéma.**

- **Ligne rouge.** Le critère F0, contrôlé en premier. L'offre C sort ici.
- **Case bleue encadrée.** La meilleure valeur.
- **Interprétation.** A gagne sur le bruit et la formation, B sur le reste et sur le coût.

![Satisfaction en fonction du coût global : offre A en 0,358 M€ et 0,90, offre B en 0,322 M€ et 0,86, offre C en 0,102 M€ et 0,65, barrée car éliminée ; chaque droite partant de l'origine réunit les offres de même valeur](img/cdcf-valeur.svg)

**Sur le graphe.**

- **Droites.** Toutes les offres d'une même droite ont la même valeur. Plus la droite est raide, plus la valeur est grande.
- **Croix rouge.** L'offre C serait la plus raide de toutes : c'est le piège n°3.
- **Interprétation.** Pour égaler B, l'offre A doit glisser vers la gauche jusqu'à la droite bleue.

**Décision.** AeroRive retient l'**offre B de Mécapont**. La suite du fil rouge part de ce choix.

## Exercice 6 — Les dépenses oubliées

**Difficulté : 4/5**

Après le choix, le service maintenance fait remarquer que deux dépenses manquaient :

| Offre | Maintenance par an | Outillage par an |
|---|---|---|
| A | 5 k€ | 3 k€ |
| B | 7 k€ | 5 k€ |

1. Recalculer le coût sur 7 ans et la valeur des deux offres.
2. Le classement change-t-il ?
3. Les coûts annoncés sont justes à 5 % près. Que conclure ?
4. Quelle ligne aurait évité cette surprise ?

**Solution**

1. Le coût annuel de A devient $14 + 5 + 3 = 22$ k€, celui de B $16 + 7 + 5 = 28$ k€ :

| Offre | Coût sur 7 ans | Valeur |
|---|---|---|
| A | $260 + 7 \times 22 = 414$ k€ | $0{,}90/0{,}414 \approx 2{,}17$ |
| B | $210 + 7 \times 28 = 406$ k€ | $0{,}8625/0{,}406 \approx 2{,}12$ |

2. Oui : A passe devant, de 2 % environ.

3. Un écart de 2 % est plus petit que l'incertitude de 5 %. **Les deux offres se valent.** On décide alors avec ce que la note ne dit pas : le délai, les garanties, la place au sol, l'expérience du fournisseur.

4. Dans la partie 3 du cahier des charges : « coût sur 7 ans, avec énergie, maintenance, outillage et pièces ». La liste des dépenses s'écrit avant d'envoyer, pas après.

**Décision.** AeroRive garde B : elle change de format en 12 min au lieu de 18, et son robot pourra servir ailleurs. Le compte rendu écrit cette raison, et non « B a la meilleure valeur ».

## Exercice 7 — Combien d'années garder la machine ? (exercice pivot : fonctions affines)

**Difficulté : 5/5**

On garde les dépenses complètes de l'exercice 6. La durée $t$, en années, devient l'inconnue. Le coût d'une offre est alors une fonction affine :

$$C(t) = a\,t + b$$

où $b$ est l'achat et $a$ la dépense annuelle, en milliers d'euros.

1. Écrire $C_A(t)$ et $C_B(t)$. Quelle offre coûte le moins cher au début ? Et après longtemps ?
2. Montrer, en symboles, que A a une meilleure valeur que B si et seulement si $S_A\,C_B(t) > S_B\,C_A(t)$.
3. En déduire la durée à partir de laquelle A devient la meilleure affaire.
4. À partir de quelle durée A coûte-t-elle **moins cher** que B ? Pourquoi les deux durées diffèrent-elles ?
5. AeroRive change ses cartons dans 2 ans et ne sait pas ce qu'elle fera dans 10 ans. Que dire au directeur ?

**Rappel.** [Proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : dans $a\,t + b$, $b$ est la valeur au départ et $a$ ce qu'on ajoute à chaque année.

**Solution**

1. $C_A(t) = 22t + 260$ et $C_B(t) = 28t + 210$. B coûte moins cher au début (210 contre 260). Après longtemps, c'est A, car elle dépense moins chaque année.

2. A est meilleure quand $S_A/C_A > S_B/C_B$. Les deux coûts sont positifs : on multiplie par $C_A \times C_B$ sans changer le sens. On obtient $S_A\,C_B > S_B\,C_A$.

3. On remplace :

$$0{,}90\,(28t + 210) > 0{,}8625\,(22t + 260)$$

   En développant, $25{,}2t + 189 > 18{,}975t + 224{,}25$. On regroupe : $6{,}225t > 35{,}25$, donc $t > 5{,}7$ ans environ.

4. $22t + 260 < 28t + 210$ donne $6t > 50$, donc $t > 8{,}3$ ans environ. A devient la meilleure affaire **avant** d'être la moins chère, car elle satisfait mieux le besoin.

5. « Moins de 5 ans : B. Plus de 8 ans : A. Entre les deux, les offres se valent. » La question à lui poser est donc : combien de temps garderons-nous cette machine ?

Ce programme cherche la durée d'équilibre. Remplacez les nombres par ceux de vos offres :

```python run
# satisfaction, achat (k€), dépense par an (k€)
OFFER_A = (0.90, 260, 22)
OFFER_B = (0.8625, 210, 28)

def value(offer, years):
    satisfaction, purchase, yearly = offer
    return satisfaction / (purchase + yearly * years) * 1000

for years in (3, 5, 7, 10):
    a, b = value(OFFER_A, years), value(OFFER_B, years)
    best = "A" if a > b else "B"
    line = f"{years} ans : A {a:.2f}, B {b:.2f}, meilleure : {best}"
    print(line.replace(".", ","))

(s_a, p_a, y_a), (s_b, p_b, y_b) = OFFER_A, OFFER_B
balance = (s_b * p_a - s_a * p_b) / (s_a * y_b - s_b * y_a)
print(f"équilibre à {balance:.1f} ans".replace(".", ","))
```

![Exercice 7 : valeur des offres A et B selon la durée d'utilisation ; B est devant jusqu'à 5,7 ans, A ensuite, et les deux courbes restent proches entre 4 et 8 ans](img/cdcf-ex-duree.svg)

**Sur le graphe.**

- **À gauche.** B est au-dessus : son achat est moins cher.
- **Point de croisement.** À 5,7 ans, les deux offres ont la même valeur.
- **Interprétation.** Les courbes restent proches longtemps : la durée compte plus que la deuxième décimale.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Le cahier des charges fonctionnel impose une marque de moteur. Est-ce correct ? Répondez par oui ou non et justifiez.
2. Dans quelle partie du document demande-t-on le coût sur 7 ans ?
3. Huit critères sur dix ont un essai. Que vaut le taux de couverture ?
4. Une offre a une satisfaction de 0,9 et un coût global de 0,3 M€. Que vaut sa valeur ?
5. Où vérifie-t-on la disponibilité sur 10 jours : en usine ou sur le site ?

**Solution**

1. **Non.** C'est une solution, pas un besoin. À revoir : [Piège 1](#pieges-classiques).
2. **La partie 3**, le cadre de réponse. À revoir : [Règle 1](#regle-1-ecrire-trois-parties-dans-cet-ordre).
3. **80 %.** À revoir : [Règle 3](#regle-3-relire-le-document-avant-de-l-envoyer).
4. **3 par million d'euros.** $0{,}9/0{,}3 = 3$. À revoir : [Règle 6](#regle-6-comparer-les-offres-par-leur-valeur).
5. **Sur le site**, en production réelle. À revoir : [Règle 7](#regle-7-preparer-la-reception-des-maintenant).

## L'essentiel

- Le document dit ce qu'il faut obtenir. Le fournisseur dit comment.
- Trois parties : le contexte, le besoin chiffré, le cadre de réponse.
- Chaque critère a son essai. La part des critères couverts :
  - $\boldsymbol{\tau = \dfrac{n_e}{n}}$
- La loi d'abord, les F0 ensuite, les notes après.
- Le coût global sur la durée choisie, puis la valeur :
  - $\boldsymbol{C = C_a + N_{an} \times C_e}$
  - $\boldsymbol{V = \dfrac{S}{C}}$
- Une case vide n'est jamais un oui.
- Image mentale : une même feuille d'examen pour tous. Les questions sont identiques, les réponses libres, et le barème est écrit avant de ramasser les copies.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Organiser le document | contexte, besoin chiffré, cadre de réponse | Règle 1 |
| Écrire une exigence | fonction + critère + niveau + limite + classe | Règle 2 |
| Repérer une solution cachée | remplacer le produit par « une personne » | Piège 1 |
| Vérifier que tout sera prouvé | critères avec un essai ÷ nombre de critères, viser 100 % | Règle 3 |
| Lire une réponse | valeur + preuve + condition + date ; case vide : question ouverte | Règle 4 |
| Traiter la conformité | à part, sans note, avant de comparer | Règle 5 |
| Comparer deux offres | satisfaction ÷ coût global, sur la même durée | Règle 6 |
| Trouver l'objectif de négociation | écrire l'égalité des valeurs et chercher le coût | Exercice 3 |
| Tester un choix | changer les coûts et la durée, regarder si le classement tient | Exercices 6 et 7 |
| Placer un essai | en usine si c'est possible sans l'atelier, sinon sur le site | Règle 7 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : contenu du cahier des charges fonctionnel, différence avec le cahier des charges technique.
- [Règlement (UE) 2023/1230 sur les machines, EUR-Lex](https://eur-lex.europa.eu/eli/reg/2023/1230/oj?locale=fr) : obligations du fabricant (article 10) et date d'application (article 54).

## Vidéos et liens

- [Vidéos : rédiger un cahier des charges fonctionnel (YouTube)](https://www.youtube.com/results?search_query=r%C3%A9diger+un+cahier+des+charges+fonctionnel)
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
