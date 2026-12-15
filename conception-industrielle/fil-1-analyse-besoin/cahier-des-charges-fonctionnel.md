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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 2 « Déterminer le besoin d'un client dans un cas industriel en collaboration » et niveau 3 « Déterminer le besoin d'un client dans un cas industriel » ; composante essentielle « En traduisant de façon pertinente et exhaustive les caractéristiques attendues en exigences techniques » ; référentiel du métier : NF EN 16271 et NF EN 12973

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

## Approfondissement : structurer un cahier des charges contractuel (BAC+5)

Au niveau ingénieur, le CdCF devient une pièce du contrat. Le diplôme d'ingénieur du Conservatoire national des arts et métiers (Cnam), spécialité mécanique, en fait un bloc de compétences (BC01) : « Formuler et rédiger les éléments d'étude ou de prescription de produits ou systèmes mécaniques industriels complexes ».

Un CdCF contractuel ajoute quatre exigences de forme au document de consultation.

- **Chaque exigence porte un identifiant.** On écrit par exemple « CdCF-12 : cadence au nouveau format d'au moins 24 palettes/h, flexibilité F0 ». L'identifiant se cite en réunion, dans l'offre et dans le compte rendu d'essai.
- **Un ordre de préséance des documents.** Le contrat dit lequel l'emporte en cas de contradiction : contrat, puis CdCF, puis offre du fournisseur, par exemple.
- **Une procédure de modification.** Toute évolution d'un niveau passe par une fiche de modification chiffrée, puis par un avenant signé.
- **Des critères d'acceptation.** Chaque exigence renvoie à l'essai qui la prouvera, avec la méthode de mesure et le seuil d'acceptation.

Ces clauses relèvent des [contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md) : le CdCF fixe le contenu, le contrat fixe qui paie l'écart.

::: facile
Pour un grand projet, le document entre dans le **contrat**.
Chaque exigence reçoit un **numéro**.
Le contrat dit quel document compte en premier.
Un changement demande un accord écrit et signé.
:::

# Les règles et les outils

## Règle 1 — Trois parties, dans cet ordre

La norme organise le CdCF en grandes parties. Le cours en retient trois, qui répondent chacune à une question du fournisseur.

![Structure du cahier des charges fonctionnel en trois parties : 1, présentation du problème et du contexte (AeroRive, cellule de palettisation, enjeux et limites) ; 2, expression fonctionnelle du besoin (fonctions de service et contraintes, chacune avec critère, niveau et flexibilité de F0 à F3) ; 3, cadre de réponse demandé aux fournisseurs (tableau de réponse, coût global sur 7 ans, appel à variantes). Le demandeur écrit le document, les fournisseurs y répondent.](img/cdcf-structure.svg)

**Sur le schéma.**

- **Cadre bleu, partie 1.** Le contexte : qui demande, pour quelle ligne, quels cartons, quels enjeux, quelles limites d'étude. Le fournisseur y apprend pourquoi on le consulte.
- **Cadre vert, partie 2.** L'expression fonctionnelle du besoin : les fonctions de service et les contraintes, chacune caractérisée par critère, niveau et flexibilité.
- **Cadre orange, partie 3.** Le cadre de réponse : le tableau que chaque fournisseur remplit, le coût global demandé et l'appel à variantes.
- **Flèches violette et brune.** La flèche violette part du demandeur, qui écrit le document. La flèche brune le porte aux fournisseurs, qui y répondent par leurs offres.
- **Interprétation.** Aucun cadre ne nomme une technologie : le palettiseur à couches et le manipulateur assisté peuvent répondre au même document.

La partie 3 contient souvent un **appel à variantes**. Le demandeur y invite chaque fournisseur à proposer, en plus de son offre de base, une autre solution qui atteint les mêmes niveaux. Il découvre parfois ainsi une réponse qu'il n'aurait pas imaginée.

## Règle 2 — Le tableau des fonctions caractérisées

La partie 2 tient dans un tableau. Une ligne par critère, et pour chaque critère son niveau, sa limite d'acceptation et sa flexibilité. Ce tableau reprend celui du [cours précédent](criteres-niveaux-flexibilite.md), avec les codes des fonctions ; en voici un extrait.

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

## Règle 3 — Valider le CdCF avant de l'envoyer

Un CdCF se relit avant de partir chez les fournisseurs. La validation comporte trois contrôles.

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

## Préparer une réponse fournisseur vérifiable

Pour comparer les offres, le demandeur impose à tous le même cadre de réponse. Pour chaque exigence, le fournisseur doit donner sa réponse, la preuve annoncée, les écarts et les hypothèses qui conditionnent son engagement.

| Champ de la réponse | Question à laquelle il répond |
|---|---|
| Identifiant de l'exigence | À quelle ligne du CdCF répond-on ? |
| Statut | Conforme, écart, non répondu ou variante ? |
| Valeur garantie | Quel niveau le fournisseur s'engage-t-il à atteindre ? |
| Preuve proposée | Quel document, calcul, inspection ou essai le démontrera ? |
| Hypothèse ou exclusion | Quelle condition peut déplacer le coût, le délai ou le résultat ? |
| Responsable et jalon | Qui fournit la preuve, et quand sera-t-elle disponible ? |

Une réponse « conforme » sans valeur mesurable ni preuve proposée reste à clarifier. Une réponse « non répondu » n'est pas une conformité implicite. Les variantes se dépouillent séparément de l'offre de base : on vérifie d'abord qu'elles satisfont les exigences impératives, puis on compare leurs avantages.

::: facile
Chaque fournisseur répond dans le même tableau.
Il indique les écarts et les hypothèses.
Il explique comment il prouvera chaque réponse.
Une case vide reste une question ouverte.
:::

### Les exigences réglementaires forment un seuil d'admissibilité

Le moyen neuf sera mis sur le marché ou en service à partir du 20 janvier 2027. Le projet retient donc le règlement de l'Union européenne (UE) 2023/1230 comme référence ([Règlement (UE) 2023/1230, article 10 et article 54](https://eur-lex.europa.eu/eli/reg/2023/1230/en)).

Le fabricant y a trois tâches principales :

- **Exigences.** Il traite les exigences essentielles de santé et de sécurité.
- **Documentation.** Il établit la documentation technique de la machine.
- **Conformité.** Il suit la procédure d'évaluation de la conformité applicable. Ensuite seulement, il établit la déclaration UE de conformité et appose le marquage CE (Conformité européenne).

Les obligations exactes dépendent du produit, de son périmètre et de la procédure qui lui est applicable.

Le demandeur ne transforme donc pas la conformité en un critère pondéré que le prix pourrait compenser. Il demande au fournisseur d'identifier son rôle, le périmètre de la machine et les preuves attendues. Les écarts réglementaires ou les pièces manquantes sont des points bloquants à clarifier avant une décision d'achat ou une mise en service.

| Exigence ou point à instruire | Réponse demandée dans l'offre | Vérification prévue |
|---|---|---|
| Périmètre fourni et limites de la machine | Description des ensembles, interfaces et éléments exclus | Revue de la spécification et des plans |
| Rôle de chaque acteur | Fabricant, intégrateur, fournisseur, utilisateur ou autre rôle pertinent | Matrice de responsabilités contractuelle |
| Exigences applicables | Liste argumentée des exigences identifiées par le responsable concerné | Revue de conception et du dossier de preuves |
| Évaluation de conformité applicable | Procédure envisagée et personne qui la porte | Vérification documentaire avant mise en service |
| Déclaration UE et marquage CE | Documents et conditions de disponibilité annoncés | Contrôle d'identité, de périmètre et de cohérence |
| Exigences du CdCF | Valeur garantie, preuve, essai et critère d'acceptation | Essais en usine (FAT), essais sur site (SAT) ou contrôle documentaire, selon le cas |

Cette matrice de consultation aide à suivre les preuves. Elle ne constitue pas elle-même une procédure de conformité et ne certifie pas la machine.

::: facile
La sécurité passe avant le prix.
On demande qui fournit chaque preuve.
On vérifie les documents avant la mise en service.
Il faut aussi évaluer la conformité de la machine.
:::

### Niveau avancé : coût de possession et incertitudes de l'offre

La comparaison économique s'améliore quand le coût couvre toute la période d'analyse choisie. Le dossier chiffre l'achat, l'installation et l'exploitation. Il peut y ajouter la maintenance, l'outillage, la formation, les consommables, les arrêts planifiés, les coûts de qualification et la fin de vie. On n'ajoute une ligne que si les offres utilisent la même période et des hypothèses comparables.

Le coût complet n'est pas une valeur certaine. Le demandeur note donc ses hypothèses : heures annuelles, énergie, nombre d'opérateurs, fréquence d'entretien, durée de vie et prix des consommables.

Au niveau BAC+5, on compare les offres par scénarios bas, central et haut, puis par leur sensibilité aux hypothèses dominantes. Une valeur moyenne ne doit pas masquer un risque de disponibilité ou un écart impératif.

Le tableau de décision sépare donc trois étages :

1. **Admissibilité** : exigences impératives, périmètre clair et écarts traités.
2. **Valeur technique** : critères pondérés, preuves annoncées et risques de réalisation.
3. **Décision économique** : coût de possession cohérent, hypothèses explicites et analyse de sensibilité si nécessaire.

Cet ordre évite de retenir une offre « rentable » qui ne répond pas au besoin, ou dont les preuves attendues manquent.

## Règle 4 — Dépouiller les offres : note globale, coût global, valeur

Les offres reçues se classent dans une **grille de dépouillement**, qui suit le tableau de la partie 2. La notation est celle du [cours précédent](criteres-niveaux-flexibilite.md), règles 4 et 5 ; on ne la change pas d'un cours à l'autre. On procède en trois temps.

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
- **Méthode.** On calcule $S = \dfrac{3{,}60}{4}$, puis $C = 260 + 7 \times 14$ en k€, puis $V = \dfrac{S}{C}$ avec $C$ en M€.
- **Résultat.** $S = 0{,}90$, $C = 358$ k€ $= 0{,}358$ M€ et $V = \dfrac{0{,}90}{0{,}358} \approx 2{,}51$ par M€.
- **Interprétation.** Ce nombre, pris seul, ne dit pas si l'offre est bonne. Il sert à comparer des offres notées sur la même grille, avec le même coût global.

## Règle 5 — Préparer la réception dès le CdCF

Le CdCF dit aussi comment la machine sera reçue. La réception se fait en deux temps, qui reprennent la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

- **Essais de réception en usine (FAT).** Le sigle vient de l'anglais *factory acceptance test*. La machine est essayée chez le fournisseur, avant expédition, avec des cartons représentatifs fournis par AeroRive.
- **Essais de réception sur site (SAT).** Le sigle vient de l'anglais *site acceptance test*. La machine est essayée dans l'atelier, raccordée à la ligne 3, en production réelle.

Les essais en usine prouvent les critères qui se mesurent hors de l'atelier : cadence, changement de format, hauteur de palette. Les essais sur site prouvent ceux qui dépendent de l'atelier : ambiance, raccordement, disponibilité. Le lieu d'essai de chaque critère du tableau de la partie 2 se fixe donc dès la rédaction.

## Tableau des symboles et termes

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

## Contexte borné DDD : besoin et consultation

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), un contexte borné a son vocabulaire et son responsable : voir le cours sur [les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md). Ce contexte-ci appartient au demandeur industriel.

Il fait référence pour le besoin, les fonctions attendues, leurs critères, niveaux et flexibilités. Il fait aussi référence pour la réponse de chaque fournisseur, comparée au CdCF : par exemple, la cadence garantie par Mécapont. Il ne devient pas propriétaire de la conception détaillée, du contrat d'achat ni de la conformité du fabricant.

**Entrées.** `Besoin qualifié`, `Milieu décrit`, `Fonctions de service priorisées`, `Critères d'acceptation définis`, hypothèses de cadence et retours des parties prenantes. **Sorties.** `CdCF approuvé`, matrice de réponse comprise, `Offre retenue` motivée et exigences reliées à leurs preuves et essais contractuels.

Le contexte suivant reçoit les exigences approuvées comme base de conception.

**Invariant.** Une exigence conserve son identifiant et sa révision ; une modification ne réécrit pas sans trace les résultats d'une offre ou d'un essai antérieur. Les clauses d'achat restent dans le contexte [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md).

# Exemple travaillé

Le responsable des méthodes rédige la partie 2 du CdCF du moyen de palettisation. Les niveaux doivent couvrir les deux formats de carton : celui d'aujourd'hui et celui annoncé dans deux ans.

**Étape 1 — Rappeler les deux formats.** Aujourd'hui : carton de 12 kg, 400 × 300 × 200 mm, 20 cartons/min, palettes de 5 couches de 8 cartons. Dans deux ans : carton de 8 kg, 400 × 240 × 160 mm, 24 cartons/min, 6 couches de 10 cartons.

**Étape 2 — Chiffrer la cadence.** On note $c_c$ la cadence des cartons, en cartons par minute, et $n_c$ le nombre de cartons par palette. L'indice 1 désigne le format actuel, l'indice 2 le nouveau. Une heure compte 60 minutes, donc la cadence de palettes $c_p$, en palettes par heure, vaut :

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

**Étape 3 — Chiffrer la masse et la hauteur des palettes.** La palette vide pèse $m_0 \approx 25$ kg et mesure $h_0 = 144$ mm de haut. Avec $m_c$ la masse d'un carton, en kg, la masse chargée vaut $m = n_c \times m_c + m_0$, en kg :

$$m_1 = 40 \times 12 + 25 = 505 \qquad m_2 = 60 \times 8 + 25 = 505$$

On note $n_k$ le nombre de couches et $h_c$ la hauteur d'un carton, en mm. La hauteur chargée vaut $h = n_k \times h_c + h_0$, en mm :

$$h_1 = 5 \times 200 + 144 = 1\,144 \qquad h_2 = 6 \times 160 + 144 = 1\,104$$

**Ce que cela représente.**

- **Données.** Format 1 : 40 cartons de 12 kg, 5 couches de 200 mm. Format 2 : 60 cartons de 8 kg, 6 couches de 160 mm. Palette de 25 kg et 144 mm.
- **Méthode.** On calcule chaque grandeur pour les deux formats, puis on garde le cas le plus exigeant : $m = \max(m_1\,;\,m_2)$ et $h = \max(h_1\,;\,h_2)$.
- **Résultat.** $m = 505$ kg pour les deux formats et $h = h_1 = 1\,144$ mm.
- **Interprétation.** Toute offre doit porter des palettes chargées de 505 kg et empiler jusqu'à 1 144 mm, sans dépasser cette hauteur.

**Étape 4 — Remplir le tableau.** Les deux cadences et la hauteur figurent déjà au tableau de la règle 2. Le responsable ajoute la ligne « masse de palette chargée acceptée au poste, au moins 505 kg, F0 ».

**Étape 5 — Placer les essais.** La cadence, la masse, la hauteur et le changement de format seront mesurés en usine (FAT). L'ambiance, le raccordement aux énergies et la disponibilité le seront sur site (SAT).

Le calcul des niveaux se vérifie en quelques lignes :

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

> **Piège classique** : glisser une solution dans le CdCF. « Pince à ventouses, six axes » transforme le document en spécification technique.
>
> Le palettiseur à couches ne peut plus répondre, et le demandeur porte seul le [risque](../../management-de-projet/fil-4-pilotage/risques.md) d'une solution mal choisie.
>
> Moyen de détection : relire chaque ligne en remplaçant le produit par « une personne » ; si la phrase n'a plus de sens, elle décrit une solution.

> **Piège n°2** : écrire des critères invérifiables. « Machine robuste et facile à nettoyer » ne peut être ni prouvé ni contesté.
>
> À la réception, chaque partie lit le mot à sa façon. Le litige commence au moment où le projet devrait se clore.
>
> Moyen de détection : pour chaque critère, nommer l'essai, l'instrument et le seuil ; calculer $\tau = n_e / n$ et viser 100 %.

> **Piège n°3** : classer les offres par la valeur avant d'appliquer les critères F0. Le manipulateur assisté de l'exercice 3, noté 0 sur la cadence au lieu d'être éliminé, obtiendrait $S = 0{,}65$ pour 0,102 M€, soit $V \approx 6{,}37$ par M€.
>
> C'est plus du double de la valeur des autres offres. Mais il plafonne à 18 palettes/h au nouveau format, sous le niveau F0 de 24 : il ne satisfait pas le besoin, quel que soit son prix.
>
> Moyen de détection : faire de la ligne F0 la première ligne de la grille, et ne noter que les offres qui la passent.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Contrôler la traçabilité d'un projet de CdCF

Le premier projet de CdCF du moyen de palettisation contient 10 critères. Le responsable des méthodes a noté, pour chacun, l'essai de réception prévu.

| N° | Critère | Essai prévu |
|---|---|---|
| 1 | cadence au nouveau format d'au moins 24 palettes/h, F0 | usine : 1 h de production d'essai |
| 2 | accepter les cartons de 12 kg et de 8 kg, F0 | usine : essai des deux formats |
| 3 | changement de format en 15 min au plus, F2 | usine : changement chronométré |
| 4 | hauteur de palette de 1 144 mm au plus, F0 | usine : mesure de 10 palettes |
| 5 | « machine fiable » | aucun |
| 6 | disponibilité d'au moins 95 % sur 10 jours, F1 | site : relevé des arrêts |
| 7 | « facile à nettoyer » | aucun |
| 8 | fonctionner de 5 à 30 °C dans les poussières d'emballage, F0 | site : 10 jours de production |
| 9 | aucun port de charge au poste, F0 | aucun |
| 10 | surface au sol de 25 m² au plus, limite 30 m², F2 | site : relevé d'implantation |

1. Quels critères sont invérifiables ? Proposez pour chacun un critère mesurable.
2. Calculez le taux de couverture $\tau$ de ce projet.
3. Après correction, combien d'essais se feront en usine et combien sur site ?

**Solution.**

Les critères 5 et 7 sont invérifiables. On les réécrit : « au plus 2 arrêts par poste de 7 h, F1 » et « nettoyage complet en 20 min au plus, par un opérateur, sans outil, F2 ». Le critère 9 est mesurable mais n'a pas d'essai : on ajoute « site : observation d'un poste complet ».

Sur 10 critères, 7 ont un essai, donc $\tau = 7 / 10 = 0{,}70$, soit 70 %. Après correction, le nettoyage s'essaie en usine et les arrêts sur site : 5 essais en usine (1, 2, 3, 4, 7) et 5 sur site (5, 6, 8, 9, 10).

::: demonstration

**Données.** $n = 10$ critères ; critères sans essai : 5, 7 et 9.

**On cherche.** Le taux de couverture $\tau$ avant correction, puis la répartition des essais après correction.

**Raisonnement.** Démonstration directe : on compte les critères qui ont un essai, puis on applique la définition du taux de couverture.

**Étape 1, la définition.** Le taux de couverture est la part des critères qui ont un essai de réception :

$$\tau = \frac{n_e}{n}$$

**Étape 2, le décompte.** Trois critères n'ont pas d'essai, donc le nombre de critères couverts vaut :

$$n_e = 10 - 3 = 7$$

**Étape 3, application numérique.** On remplace dans la définition :

$$\tau = \frac{7}{10} = 0{,}70$$

**Étape 4, après correction.** Les critères 5 et 7 deviennent mesurables et reçoivent un essai, comme le critère 9.

:::: calcul Taux de couverture et répartition après correction
- [3] Les trois critères sans essai en reçoivent un : $n_e = 7 + 3 = 10$.
- [4] On applique la définition : $\tau = \dfrac{n_e}{n} = \dfrac{10}{10}$.
- [3] Essais en usine : critères 1, 2, 3, 4 et 7, soit $n_{\text{usine}} = 5$.
- [3] Essais sur site : critères 5, 6, 8, 9 et 10, soit $n_{\text{site}} = 5$.
- [4] Contrôle : chaque critère a un seul lieu d'essai, donc $n_{\text{usine}} + n_{\text{site}} = 5 + 5 = 10 = n$.
- [1] Résultat : $\tau = 1$, soit 100 %, avec 5 essais en usine et 5 essais sur site.

::::

**Conclusion.** Le projet a un taux de couverture de 70 % ; corrigé, il atteint 100 %, avec 5 essais en usine et 5 essais sur site.

:::

```python run
CRITERIA_COUNT = 10
WITHOUT_TEST = [5, 7, 9]
FACTORY_TESTS = [1, 2, 3, 4, 7]
SITE_TESTS = [5, 6, 8, 9, 10]

PERCENT = 100

covered = CRITERIA_COUNT - len(WITHOUT_TEST)
coverage = covered / CRITERIA_COUNT
print(f"Critères couverts : {covered} sur {CRITERIA_COUNT}")
print(f"Taux de couverture avant correction : {coverage * PERCENT:.0f} %")
covered_after = covered + len(WITHOUT_TEST)
tested = len(FACTORY_TESTS) + len(SITE_TESTS)
assert tested == covered_after, "each criterion needs exactly one test"
coverage_after = covered_after / CRITERIA_COUNT
print(f"Après correction : {coverage_after * PERCENT:.0f} %")
print(f"Essais en usine : {len(FACTORY_TESTS)}, "
      f"essais sur site : {len(SITE_TESTS)}")
```

## Exercice 2 — Comparer deux offres par leur valeur

Chez AeroRive, un premier dépouillement simplifié compare deux architectures possibles pour le moyen de palettisation, amorti sur 5 ans. Les deux offres passent tous les critères F0. Elles ont été notées avec la grille du cours précédent, notes de 0 à 4 pondérées.

- **Offre X.** Note globale $N_X = 2{,}88$ sur 4 ; achat et installation 120 k€ ; exploitation 12 k€ par an.
- **Offre Y.** Note globale $N_Y = 3{,}20$ sur 4 ; achat et installation 165 k€ ; exploitation 15 k€ par an.

1. Calculez la satisfaction $S$ et le coût global $C$ de chaque offre, en millions d'euros.
2. Calculez la valeur de chaque offre. Laquelle retenir ?
3. Jusqu'à quel coût global l'offre Y devrait-elle descendre pour égaler la valeur de X ?

**Solution.**

Les satisfactions valent $S_X = 2{,}88 / 4 = 0{,}72$ et $S_Y = 3{,}20 / 4 = 0{,}80$. Les coûts globaux valent $C_X = 120 + 5 \times 12 = 180$ k€ $= 0{,}180$ M€ et $C_Y = 165 + 5 \times 15 = 240$ k€ $= 0{,}240$ M€.

On en tire $V_X = 0{,}72 / 0{,}180 = 4{,}00$ et $V_Y = 0{,}80 / 0{,}240 \approx 3{,}33$ par million d'euros. L'offre X a la meilleure valeur, bien que Y satisfasse mieux le besoin.

Pour égaler X, il faudrait $C_Y^{*} = 0{,}80 / 4{,}00 = 0{,}200$ M€, soit 40 k€ de moins sur le coût global. L'acheteur peut en faire un objectif de négociation.

::: demonstration

**Données.** $N_{an} = 5$ ans ; $N_X = 2{,}88$, $C_{a,X} = 120$ k€, $C_{e,X} = 12$ k€/an ; $N_Y = 3{,}20$, $C_{a,Y} = 165$ k€, $C_{e,Y} = 15$ k€/an.

**On cherche.** $S_X$, $S_Y$, $C_X$, $C_Y$, $V_X$, $V_Y$, puis le coût $C_Y^{*}$ tel que $V_Y = V_X$.

**Raisonnement.** Démonstration directe : on applique les formules de la règle 4, puis on résout une équation du premier degré en $C$.

**Étape 1, les satisfactions.** D'après $S = N / 4$ :

$$S_X = \frac{2{,}88}{4} = 0{,}72 \qquad S_Y = \frac{3{,}20}{4} = 0{,}80$$

**Étape 2, les coûts globaux.** D'après $C = C_a + N_{an} \times C_e$, en k€ :

$$C_X = 120 + 5 \times 12 = 180 \qquad C_Y = 165 + 5 \times 15 = 240$$

En millions d'euros, $C_X = 0{,}180$ et $C_Y = 0{,}240$.

**Étape 3, les valeurs.** D'après $V = S / C$ :

$$V_X = \frac{0{,}72}{0{,}180} = 4{,}00 \qquad V_Y = \frac{0{,}80}{0{,}240} \approx 3{,}33$$

Or $4{,}00 > 3{,}33$, donc l'offre X a la meilleure valeur. Sans arrondi, le produit en croix le confirme : $S_X \times C_Y = 0{,}1728$ dépasse $S_Y \times C_X = 0{,}144$.

**Étape 4, le coût d'égalité.** On cherche le coût global $C_Y^{*}$ qui donnerait à Y la valeur de X.

:::: calcul Coût global qui donnerait à Y la valeur de X
- [2] On écrit l'égalité des valeurs :

  $$\frac{S_Y}{C_Y^{*}} = V_X$$

- [4] Un coût global est strictement positif : $C_Y^{*} > 0$, et $V_X > 0$.
- [3] On multiplie les deux membres par $C_Y^{*}$ : $S_Y = V_X \times C_Y^{*}$.
- [3] On divise les deux membres par $V_X$, qui n'est pas nul : $C_Y^{*} = \dfrac{S_Y}{V_X}$.
- [4] Application numérique : $\dfrac{0{,}80}{4{,}00} = 0{,}200$.
- [1] Résultat :

  $$C_Y^{*} = 0{,}200$$

::::

La baisse nécessaire vaut donc $0{,}240 - 0{,}200 = 0{,}040$ M€, soit 40 k€. Contrôle : $0{,}80 / 0{,}200 = 4{,}00$, la valeur de X.

**Conclusion.** $V_X = 4{,}00$ et $V_Y \approx 3{,}33$ par million d'euros. Dans ce dépouillement simplifié, X a la meilleure valeur ; Y n'égalerait X qu'avec un coût global de 0,200 M€, soit 40 k€ de moins. L'exercice 3 reprend le même projet avec le jeu d'offres détaillé du cas principal.

:::

```python run
YEARS = 5
NOTE_MAX = 4
KILO_PER_MEGA = 1000
# Global note N, purchase and installation (k€), operation per year (k€)
OFFERS = {"X": (2.88, 120, 12), "Y": (3.20, 165, 15)}


def french(text):
    """Write the decimal separator as a comma."""
    return text.replace(".", ",")


satisfactions = {}
costs = {}
values = {}
for name, (note, purchase, yearly) in OFFERS.items():
    satisfactions[name] = note / NOTE_MAX
    costs[name] = (purchase + YEARS * yearly) / KILO_PER_MEGA
    values[name] = satisfactions[name] / costs[name]
    print(french(f"Offre {name} : S = {satisfactions[name]:.2f}, "
                 f"C = {costs[name]:.3f} M€, "
                 f"V = {values[name]:.2f} par M€"))

target_cost = satisfactions["Y"] / values["X"]
reduction_k = (costs["Y"] - target_cost) * KILO_PER_MEGA
print(french(f"Coût global d'égalité pour Y : {target_cost:.3f} M€"))
print(f"Baisse nécessaire : {reduction_k:.0f} k€")
```

## Exercice 3 — Choisir le moyen de palettisation (exercice pivot : décision)

AeroRive a envoyé son CdCF à trois fournisseurs. L'amortissement se fait sur 7 ans. Les offres sont jugées sur les cinq critères de l'exemple travaillé du cours précédent, avec ses niveaux, ses limites, ses classes et ses poids. Les critères C4 et C5 relèvent de la conduite par l'opérateur (FC1) et de l'entretien par le technicien (FC2).

| Critère (fonction, classe, niveau, limite) | Poids | A : palettiseur à couches | B : robot polyarticulé (Mécapont) | C : manipulateur assisté |
|---|---|---|---|---|
| C1 cadence au nouveau format (FP1, F0, au moins 24 palettes/h) | 0,35 | 30 palettes/h | 28 palettes/h | 18 palettes/h |
| C2 niveau sonore au poste (FC6, F1, 75 dB(A), limite 78) | 0,35 | 74 dB(A) | 75,5 dB(A) | 72 dB(A) |
| C3 changement de format (FC8, F2, 15 min, limite 20) | 0,15 | 18 min | 12 min | 10 min |
| C4 formation de l'opérateur (FC1, F3, 2 jours, limite 4) | 0,10 | 2 jours | 3 jours | 1 jour |
| C5 maintenance préventive (FC2, F2, 2 h par semaine, limite 3) | 0,05 | 2,5 h | 2 h | 1 h |
| achat et installation | — | 260 k€ | 210 k€ | 60 k€ |
| exploitation par an | — | 14 k€ | 16 k€ | 6 k€ |

1. Appliquez le critère F0. Quelle offre est éliminée ?
2. Notez les critères des offres restantes, puis calculez $N$, $S$ et le coût global $C$.
3. Calculez leur valeur $V = S / C$, avec $C$ en millions d'euros, et argumentez le choix.
4. De combien l'offre perdante devrait-elle baisser son coût global pour égaler l'autre ?

**Solution.**

L'offre C plafonne à 18 palettes/h, sous le niveau F0 de 24 : elle est éliminée sans être notée. Les offres A et B passent, avec la note 4 sur C1.

Les notes valent 4, 4, 2, 4, 2 pour A et 4, 3, 4, 2, 4 pour B. On trouve $N_A = 3{,}60$ et $N_B = 3{,}45$, donc $S_A = 0{,}90$ et $S_B \approx 0{,}86$. Les coûts globaux valent $C_A = 0{,}358$ M€ et $C_B = 0{,}322$ M€.

On en tire $V_A \approx 2{,}51$ et $V_B \approx 2{,}68$ par million d'euros. On retient l'offre B de Mécapont. Elle satisfait un peu moins le besoin, à cause du bruit, mais coûte 36 k€ de moins sur 7 ans. Elle obtient aussi la note 4 sur le changement de format, que le futur carton rendra fréquent.

L'offre A égalerait B avec un coût global de 0,336 M€, soit 22 k€ de moins : c'est l'argument de négociation à lui opposer.

![Grille de dépouillement des trois offres, notes de 0 à 4 du cours précédent : le critère C1 de flexibilité F0, cadence au nouveau format d'au moins 24 palettes par heure, élimine le manipulateur assisté (18 palettes par heure). Palettiseur à couches : notes 4, 4, 2, 4, 2, N = 3,60, S = 0,90, coût global 0,358 M€, valeur 2,51 par M€ ; robot polyarticulé : notes 4, 3, 4, 2, 4, N = 3,45, S = 0,86, coût global 0,322 M€, valeur 2,68 par M€, retenu.](img/cdcf-grille.svg)

**Sur le schéma.**

- **Ligne rouge.** Le critère F0 : la colonne C porte « 18 : éliminée » en rouge, et l'offre sort de la grille.
- **Valeurs orange et bleues.** Chaque valeur annoncée par A ou B, suivie de sa note de 0 à 4 ; les poids sont dans la deuxième colonne.
- **Quatre dernières lignes.** $N$, $S$, $C$ et $V$ de chaque offre ; la case bleue encadre la meilleure valeur, 2,68.
- **Interprétation.** A gagne sur le bruit et la formation, B sur le changement de format, la maintenance et le coût : la valeur tranche.

![Satisfaction S en fonction du coût global C, en millions d'euros, avec les droites d'iso-valeur S = V × C pour V = 1, 2 et 4 par M€ (en gris), V = 2,51 (orange, passe par l'offre A à 0,358 M€ et 0,90) et V = 2,68 (bleu, passe par l'offre B à 0,322 M€ et 0,86). L'offre C (0,102 M€ et 0,65, valeur 6,37) est barrée en rouge sur sa droite d'iso-valeur : éliminée sur le critère F0 de cadence.](img/cdcf-valeur.svg)

**Sur le graphe.**

- **Droites grises.** Les droites d'iso-valeur $S = V \times C$ pour $V = 1$, 2 et 4 par M€ : toutes les offres d'une même droite ont la même valeur.
- **Point et droite orange.** L'offre A, en $(0{,}358\,;\,0{,}90)$, sur la droite $V \approx 2{,}51$.
- **Point et droite bleus.** L'offre B, en $(0{,}322\,;\,0{,}86)$, sur la droite $V \approx 2{,}68$, plus pentue que l'orange.
- **Croix et pointillés rouges.** L'offre C, en $(0{,}102\,;\,0{,}65)$, aurait une valeur de 6,37 si l'on oubliait le critère F0 ; elle reste éliminée.
- **Interprétation.** Plus la droite d'une offre est pentue, plus sa valeur est grande. B est au-dessus de la droite de A : elle l'emporte.

::: demonstration

**Données.** Poids $w = (0{,}35\,;\,0{,}35\,;\,0{,}15\,;\,0{,}10\,;\,0{,}05)$ ; valeurs, niveaux et limites du tableau ; $N_{an} = 7$ ans ; coûts du tableau.

**On cherche.** L'offre éliminée, puis $N$, $S$, $C$ et $V$ des offres A et B, la décision et le coût d'égalité.

**Raisonnement.** Démonstration directe : on applique le critère F0, puis la grille de notation du cours précédent et les formules de la règle 4, puis on compare les valeurs.

**Étape 1, le critère F0.** Or $18 < 24$, donc l'offre C n'atteint pas le niveau impératif : elle est éliminée. Comme $30 \geq 24$ et $28 \geq 24$, A et B restent, avec $n_1 = 4$.

**Étape 2, les rapports de A.** Pour chaque critère, $x$ est la valeur de l'offre, $x_N$ le niveau et $x_L$ la limite. On applique $r = (x - x_N)/(x_L - x_N)$ aux critères C2 à C5 :

$$r_2 = \frac{74 - 75}{78 - 75} \approx -0{,}33 \qquad r_3 = \frac{18 - 15}{20 - 15} = 0{,}6$$

Les deux derniers critères donnent $r_4 = \dfrac{2 - 2}{4 - 2} = 0$ et $r_5 = \dfrac{2{,}5 - 2}{3 - 2} = 0{,}5$. Or $r_2 \leq 0$ et $r_4 \leq 0$, tandis que $1/3 < 0{,}6 \leq 2/3$ et $1/3 < 0{,}5 \leq 2/3$. La grille de la règle 5 du cours précédent donne donc les notes 4, 2, 4 et 2.

**Étape 3, les rapports de B.** De la même manière :

$$r_2 = \frac{75{,}5 - 75}{78 - 75} \approx 0{,}17 \qquad r_3 = \frac{12 - 15}{20 - 15} = -0{,}6$$

Puis $r_4 = \dfrac{3 - 2}{4 - 2} = 0{,}5$ et $r_5 = \dfrac{2 - 2}{3 - 2} = 0$. Or $0 < 0{,}17 \leq 1/3$, $r_3 \leq 0$, $1/3 < 0{,}5 \leq 2/3$ et $r_5 \leq 0$. La grille donne donc les notes 3, 4, 2 et 4.

**Étape 4, les notes globales.** D'après $N = \sum w_i n_i$ :

$$N_A = 0{,}35 \times 4 + 0{,}35 \times 4 + 0{,}15 \times 2 + 0{,}10 \times 4 + 0{,}05 \times 2 = 3{,}60$$

On procède de même pour B :

$$N_B = 0{,}35 \times 4 + 0{,}35 \times 3 + 0{,}15 \times 4 + 0{,}10 \times 2 + 0{,}05 \times 4 = 3{,}45$$

Ainsi $S_A = 3{,}60 / 4 = 0{,}90$ et $S_B = 3{,}45 / 4 = 0{,}8625$.

**Étape 5, les coûts globaux.** D'après $C = C_a + N_{an} \times C_e$, en k€ :

$$C_A = 260 + 7 \times 14 = 358 \qquad C_B = 210 + 7 \times 16 = 322$$

En millions d'euros, $C_A = 0{,}358$ et $C_B = 0{,}322$.

**Étape 6, les valeurs.** D'après $V = S / C$ :

$$V_A = \frac{0{,}90}{0{,}358} \approx 2{,}51 \qquad V_B = \frac{0{,}8625}{0{,}322} \approx 2{,}68$$

Ainsi $V_B > V_A$. Le contre-calcul sans arrondi le confirme, par produit en croix des coûts positifs : $S_B \times C_A = 0{,}308\,775$ dépasse $S_A \times C_B = 0{,}2898$.

**Étape 7, le coût d'égalité.** On cherche le coût global $C_A^{*}$ qui donnerait à A la valeur de B :

:::: calcul Coût global qui égaliserait les deux offres
- [2] On écrit l'égalité des valeurs :

  $$\frac{S_A}{C_A^{*}} = \frac{S_B}{C_B}$$

- [4] Les coûts sont strictement positifs et $S_B \neq 0$ : on peut multiplier par $C_A^{*}$ et $C_B$, puis diviser par $S_B$.
- [3] On isole $C_A^{*}$ par un produit en croix :

  $$C_A^{*} = \frac{S_A \times C_B}{S_B}$$

- [3] On remplace par les valeurs : $C_A^{*} = \dfrac{0{,}90 \times 0{,}322}{0{,}8625}$.
- [4] Le numérateur vaut $0{,}90 \times 0{,}322 = 0{,}2898$, et $0{,}2898 / 0{,}8625 = 0{,}336$.
- [1] Résultat :

  $$C_A^{*} = 0{,}336$$

::::

La baisse nécessaire vaut donc $0{,}358 - 0{,}336 = 0{,}022$ M€, soit 22 k€. Contrôle : $0{,}90 / 0{,}336 \approx 2{,}68$, la valeur de B.

**Conclusion.** L'offre C est éliminée ; $V_A \approx 2{,}51$ et $V_B \approx 2{,}68$ par million d'euros : on retient B, sauf si A baisse son coût global d'au moins 22 k€, jusqu'à 0,336 M€.

:::

```python run
YEARS = 7
NOTE_MAX = 4
KILO_PER_MEGA = 1000
WEIGHTS = [0.35, 0.35, 0.15, 0.10, 0.05]
LEVELS = [24, 75, 15, 2, 2]
LIMITS = [24, 78, 20, 4, 3]
IS_MINIMUM = [True, False, False, False, False]
# Upper bound of the ratio r for each note (rule 5 of the previous course)
NOTE_BOUNDS = [(0, 4), (1 / 3, 3), (2 / 3, 2), (1, 1)]
OFFERS = {
    "A": {"values": [30, 74, 18, 2, 2.5], "purchase": 260, "yearly": 14},
    "B": {"values": [28, 75.5, 12, 3, 2], "purchase": 210, "yearly": 16},
    "C": {"values": [18, 72, 10, 1, 1], "purchase": 60, "yearly": 6},
}


def french(text):
    """Write the decimal separator as a comma."""
    return text.replace(".", ",")


def grade(value, level, limit, is_minimum):
    """Return (note, eliminated) for one criterion."""
    if limit == level:  # F0: no tolerance, the level must be reached
        reached = value >= level if is_minimum else value <= level
        return (NOTE_MAX, False) if reached else (0, True)
    ratio = (value - level) / (limit - level)
    for bound, note in NOTE_BOUNDS:
        if ratio <= bound:
            return note, False
    return 0, False


results = {}
for name, offer in OFFERS.items():
    criteria = zip(offer["values"], LEVELS, LIMITS, IS_MINIMUM)
    graded = [grade(*criterion) for criterion in criteria]
    notes = [note for note, _ in graded]
    eliminated = any(out for _, out in graded)
    global_note = sum(w * n for w, n in zip(WEIGHTS, notes))
    satisfaction = global_note / NOTE_MAX
    cost = (offer["purchase"] + YEARS * offer["yearly"]) / KILO_PER_MEGA
    value = satisfaction / cost
    if eliminated:
        print(french(f"Offre {name} : éliminée (F0) ; "
                     f"sans le F0, V vaudrait {value:.2f} par M€"))
        continue
    results[name] = (satisfaction, cost, value)
    print(french(f"Offre {name} : notes {notes}, N = {global_note:.2f}, "
                 f"S = {satisfaction:.4f}, C = {cost:.3f} M€, "
                 f"V = {value:.2f} par M€"))

best = max(results, key=lambda name: results[name][2])
other = min(results, key=lambda name: results[name][2])
print(f"Offre retenue : {best}")
other_satisfaction, other_cost, _ = results[other]
break_even = other_satisfaction / results[best][2]
reduction_k = (other_cost - break_even) * KILO_PER_MEGA
print(french(f"{other} égalerait {best} à C = {break_even:.3f} M€, "
             f"soit {reduction_k:.0f} k€ de baisse"))
```

## Exercice 4 — Traiter les écarts et les preuves de l'offre retenue

AeroRive poursuit le même achat. Après le dépouillement de l'exercice 3, l'entreprise demande à l'offre B de compléter sa réponse. Le fournisseur déclare que la cellule satisfait les exigences applicables.

Il joint une déclaration UE encore au stade de projet, une liste d'interfaces et un plan d'essais FAT. La déclaration ne porte pas encore le numéro de série du moyen livré. L'offre ne répond pas à l'exigence CC-18, qui porte sur le contenu de la formation de maintenance.

1. Classez chaque réponse comme fermée, à compléter ou ouverte.
2. Peut-on considérer CC-18 comme satisfaite parce que la formation est comprise dans le prix ?
3. La déclaration projet suffit-elle à clore la vérification documentaire avant mise en service ?
4. Proposez une demande écrite au fournisseur pour chaque point ouvert.

::: demonstration
**Données.** Le dossier contient une déclaration UE provisoire, une liste d'interfaces et un plan FAT. Le contenu de la formation de maintenance manque.

**On cherche.** L'état de preuve de chaque exigence et les demandes de clarification.

**Raisonnement.** Démonstration directe : on distingue une promesse commerciale, une preuve prévue et une preuve finale associée au moyen livré. Le prix ne remplace pas le contenu d'une exigence. Une pièce provisoire ne prouve pas l'état final du produit.

**Étape 1.** La liste d'interfaces est reçue ; elle reste à valider avec le site. Le plan FAT est reçu ; ses critères doivent être comparés au CdCF.

**Étape 2.** CC-18 reste ouverte : le contrat dit que la formation est incluse, mais ne précise ni contenu, ni durée, ni évaluation.

**Étape 3.** La déclaration en projet est une pièce à compléter. Le dossier final doit être cohérent avec l'identité, le périmètre et la configuration livrés.

**Étape 4.** Demander une version finale de chaque livrable à son jalon, et un programme de formation précisant objectifs, durée, public et preuve de réalisation.

**Conclusion.** La liste d'interfaces et le plan FAT sont à compléter, et l'exigence de formation reste ouverte. La déclaration en projet est à compléter : elle ne suffit pas à clore la vérification documentaire. Aucune exigence n'est fermée par un prix ou une promesse. Les points ouverts reçoivent un responsable et une date.
:::

## Exercice 5 — Comparer les coûts sur la période d'analyse

Pour le même projet, l'équipe décide d'ajouter la maintenance préventive et l'outillage au coût étudié sur sept ans. Les données de l'exercice 3 restent valables.

| Offre | Achat et installation | Exploitation par an | Maintenance par an | Outillage par an |
|---|---|---|---|---|
| A | 260 k€ | 14 k€ | 5 k€ | 3 k€ |
| B | 210 k€ | 16 k€ | 7 k€ | 5 k€ |

1. Calculez le coût sur sept ans de chaque offre.
2. Recalculez leur valeur avec les satisfactions de l'exercice 3.
3. Expliquez pourquoi ce classement ne suffit toujours pas à décider de l'achat.

::: demonstration
**Données.** $S_A = 0{,}90$, $S_B = 3{,}45/4 = 0{,}8625$. La période vaut 7 ans.

**On cherche.** Les coûts élargis et les valeurs des offres A et B.

**Raisonnement.** Démonstration directe : on additionne les coûts annuels comparables, puis on les multiplie par la même durée. On ajoute le coût initial. La valeur reste $V = S/C$ avec $C$ en M€.

**Étape 1, les coûts.** On applique $C = C_a + N_{an} \times C_e$, où $C_e$ regroupe maintenant l'exploitation, la maintenance et l'outillage.

:::: calcul Coût sur sept ans des deux offres
- [3] Pour A, le coût annuel vaut $14 + 5 + 3 = 22$ k€.
- [4] Sur 7 ans, ce coût vaut $7 \times 22 = 154$ k€.
- [3] On ajoute l'achat et l'installation : $C_A = 260 + 154 = 414$ k€.
- [3] Pour B, le coût annuel vaut $16 + 7 + 5 = 28$ k€.
- [4] Sur 7 ans, ce coût vaut $7 \times 28 = 196$ k€.
- [3] On ajoute l'achat et l'installation : $C_B = 210 + 196 = 406$ k€.
- [1] Résultat : $C_A = 0{,}414$ M€ et $C_B = 0{,}406$ M€.
::::

**Étape 2, les valeurs.** D'après $V = S/C$, on a $V_A = S_A/C_A$ et $V_B = S_B/C_B$. Application numérique : $V_A = 0{,}90/0{,}414 \approx 2{,}17$ par M€ et $V_B = 0{,}8625/0{,}406 \approx 2{,}12$ par M€. Contre-calcul sans arrondi, par produit en croix des coûts positifs : $S_A \times C_B = 0{,}365\,4$ dépasse $S_B \times C_A \approx 0{,}357\,1$.

**Étape 3, la décision.** La comparaison ne décide pas à la place du groupe. Il faut vérifier les exigences impératives, la disponibilité des preuves, les hypothèses, les risques et les conditions du chantier.

**Conclusion.** Avec ces postes de coûts, A obtient la meilleure valeur : $V_A \approx 2{,}17$ contre $V_B \approx 2{,}12$ par M€. Le choix reste conditionné à l'admissibilité de l'offre et à la validation de ses preuves.
:::

```python run
YEARS = 7
KILO_PER_MEGA = 1000
# Satisfaction S, purchase and installation (k€), yearly costs (k€):
# operation, maintenance, tooling
OFFERS = {
    "A": (3.60 / 4, 260, [14, 5, 3]),
    "B": (3.45 / 4, 210, [16, 7, 5]),
}


def french(text):
    """Write the decimal separator as a comma."""
    return text.replace(".", ",")


for name, (satisfaction, purchase, yearly_costs) in OFFERS.items():
    yearly = sum(yearly_costs)
    cost_k = purchase + YEARS * yearly
    cost_m = cost_k / KILO_PER_MEGA
    value = satisfaction / cost_m
    print(french(f"Offre {name} : {yearly} k€ par an, C = {cost_k} k€ "
                 f"= {cost_m:.3f} M€, V = {value:.2f} par M€"))
```

## Exercice 6 — Fermer la couverture des critères par les essais

Le tableau du CdCF compte 10 critères de réception. Sept ont un essai défini. Trois restent sans méthode, instrument ou seuil d'acceptation. Le fournisseur propose d'inscrire « conformité au règlement » comme essai unique pour ces trois lignes.

1. Calculez le taux de couverture actuel.
2. Expliquez pourquoi la phrase du fournisseur ne ferme pas ces trois critères.
3. Proposez une action pour rendre la matrice exploitable.

::: demonstration
**Données.** $n = 10$ critères et $n_e = 7$ critères avec essai prévu.

**On cherche.** Le taux de couverture et les informations qui manquent.

**Raisonnement.** Démonstration directe : on applique $\tau = n_e/n$. Un essai doit avoir un objet, une méthode et un résultat attendu. Une déclaration générale ne précise pas comment vérifier chacun des critères.

**Étape 1.** D'après la définition, $\tau = n_e/n$. Application numérique : $\tau = 7/10 = 0{,}70$, soit 70 %.

**Étape 2.** « Conformité au règlement » ne nomme ni critère du CdCF, ni méthode de mesure, ni document à examiner, ni résultat d'acceptation.

**Étape 3.** Faire compléter chaque ligne par un responsable, une preuve documentaire ou un essai, un jalon et un seuil. Recalculer $\tau$ une fois les trois lignes renseignées.

**Conclusion.** Le taux passe à 100 % seulement si chacun des dix critères possède une vérification définie. Ce chiffre reste une mesure de couverture du CdCF, pas une déclaration de conformité réglementaire.
:::

```python run
CRITERIA_COUNT = 10
TESTED_COUNT = 7
PERCENT = 100

coverage = TESTED_COUNT / CRITERIA_COUNT
missing = CRITERIA_COUNT - TESTED_COUNT
print(f"Taux de couverture : {coverage * PERCENT:.0f} %")
print(f"Critères sans vérification définie : {missing}")
coverage_after = (TESTED_COUNT + missing) / CRITERIA_COUNT
print(f"Après les trois lignes complétées : {coverage_after * PERCENT:.0f} %")
```

## Exercice 7 — Décider si le dossier peut passer au chantier

Le projet de palettiseur neuf entre en préparation de site. Les exigences de cadence et de bruit sont couvertes par des essais prévus. La déclaration UE finale, l'identité de la configuration et le plan de levage restent à recevoir. La maintenance a validé l'accès aux organes courants ; l'équipe du site n'a pas encore approuvé les interfaces électriques.

1. Classez les points comme clos, ouverts ou bloquants pour le jalon de démarrage du chantier.
2. Définissez les responsabilités et les dates à attribuer.
3. Peut-on annoncer une clôture de la consultation et de la préparation du site ?

::: demonstration
**Données.** Deux critères ont une méthode d'essai. Trois éléments documentaires ou de préparation ne sont pas disponibles ; une interface électrique n'est pas approuvée.

**On cherche.** Les conditions à lever avant le jalon.

**Raisonnement.** Démonstration directe : une consultation peut conduire à un choix conditionnel. Le démarrage des travaux exige toutefois que les interfaces, responsabilités et moyens de chantier soient suffisamment définis. Les preuves de conformité du moyen suivent leur propre jalon et ne sont pas remplacées par une réception commerciale.

**Étape 1.** Les accès maintenance sont clos après validation. Les interfaces électriques sont ouvertes et bloquent les travaux qui en dépendent. Le plan de levage manque pour planifier la manutention. La déclaration finale et l'identité de configuration restent des livrables à suivre avant les vérifications prévues pour la mise en service.

**Étape 2.** Le fournisseur remet le plan de levage et les documents convenus. Le responsable électrique du site valide les interfaces. Le chef de projet inscrit un responsable, une échéance et un critère de fermeture pour chaque action.

**Étape 3.** La consultation peut être close si la décision et ses conditions sont consignées. La préparation du site ne peut être déclarée close tant que l'interface et les éléments requis pour le chantier restent ouverts.

**Conclusion.** La décision d'achat, le feu vert chantier, la réception et la mise en service sont des jalons distincts, avec des preuves propres.
:::

# Ce qu'il faut retenir

- Le cahier des charges fonctionnel exprime le besoin du demandeur en fonctions de service et en contraintes, sans imposer de solution.

- Il compte trois parties : le problème et son contexte, l'expression fonctionnelle du besoin, le cadre de réponse avec l'appel à variantes.

- Chaque fonction porte un critère, un niveau et une flexibilité de F0 à F3 ; une offre qui manque un niveau F0 est éliminée.

- On valide le CdCF par une revue avec les parties prenantes, des critères vérifiables et la traçabilité jusqu'aux essais de réception.

  - $\boldsymbol{\tau = \dfrac{n_e}{n}}$

  - Un taux de couverture des critères de 100 % signifie que chaque critère retenu possède une méthode ou un essai prévu. Il ne prouve pas, à lui seul, la conformité réglementaire du moyen.

- On dépouille les offres avec la notation du cours précédent, puis par leur coût global et leur valeur.

  - $\boldsymbol{N = \sum_i w_i \, n_i}$

  - $\boldsymbol{S = \dfrac{N}{4}}$

  - $\boldsymbol{C = C_a + N_{an} \times C_e}$

  - $\boldsymbol{V = \dfrac{S}{C}}$

- Le CdCF prépare la réception : essais en usine chez le fournisseur, puis essais sur site, comme dans la branche droite du cycle en V.

- La réponse du fournisseur doit rendre visibles les conformités, réserves, hypothèses, exclusions, variantes et preuves à fournir. Une offre commerciale ne remplace pas les documents et évaluations de conformité requis pour le moyen neuf.

- À partir du 20 janvier 2027, le projet de moyen neuf s'appuie sur le règlement (UE) 2023/1230. Le fil 2 reprend ses obligations avec l'analyse des modes de défaillance, de leurs effets et de leur criticité (AMDEC) : [Des fonctions techniques à l'AMDEC](../fil-2-analyse-technique/vers-amdec.md).

- Le fil 3 suit ensuite les risques et les jalons du chantier : [AMDEC du moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Organiser le document | trois parties : contexte, expression fonctionnelle, cadre de réponse | Règle 1 |
| Écrire le besoin chiffré | tableau fonction, critère, niveau, flexibilité | Règle 2 |
| Repérer une solution cachée | remplacer le produit par « une personne » | Pièges classiques |
| Vérifier la traçabilité | $\tau = n_e / n$, viser 100 % | Règle 3 |
| Évaluer la couverture | vérifier qu'un essai est prévu pour chaque critère ; cela ne prouve pas la conformité réglementaire | Règle 3 et exercices 6 et 7 |
| Éliminer une offre | un niveau F0 manqué suffit | Règle 4 |
| Examiner une offre | matrice de réponse, écarts, hypothèses et preuves attendues | Préparer une réponse fournisseur |
| Noter une offre | notes de 0 à 4 par $r$, $N = \sum w_i n_i$, $S = N / 4$ | Règle 4 et cours précédent |
| Chiffrer son coût | expliciter acquisition, installation, énergie, maintenance, consommables et période d'analyse | Règle 4 |
| Comparer les offres | $V = S / C$, droites d'iso-valeur | Règle 4 et exercice 3 |
| Préparer la réception | essais en usine (FAT), essais sur site (SAT) | Règle 5 |
| Autoriser le chantier | vérifier les prérequis, interfaces, responsables et conditions de sécurité | Exercice 7 et [AMDEC du moyen neuf, chantier et réception](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md) |

# Ressources et liens

- [Rédiger un cahier des charges fonctionnel](https://www.youtube.com/results?search_query=r%C3%A9diger+un+cahier+des+charges+fonctionnel)
- [Grille de dépouillement d'un appel d'offres](https://www.youtube.com/results?search_query=grille+d%C3%A9pouillement+appel+d%27offres+industriel)
- [Essais de réception en usine et sur site (FAT et SAT)](https://www.youtube.com/results?search_query=FAT+SAT+r%C3%A9ception+machine+industrielle)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
- [Règlement (UE) 2023/1230 relatif aux machines — texte officiel EUR-Lex](https://eur-lex.europa.eu/eli/reg/2023/1230/en)
- [AMDEC du moyen neuf, du chantier et de la réception — suite du fil rouge](../fil-3-acquisition-et-integration/amdec-moyen-neuf-chantier-reception.md)
