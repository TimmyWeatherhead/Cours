---
id: Timmy-IND-ABE-BBET-001
titre: Le besoin et sa validation : la bête à cornes
niveau: intermediaire
classe: BAC+1
tags: [but-gmp, analyse-fonctionnelle, besoin, bete-a-cornes]
ordre: 1
resume: Avant de chercher une machine, on énonce le besoin qu'elle doit satisfaire. La bête à cornes pose trois questions au produit (à qui rend-il service, sur quoi agit-il, dans quel but), puis la validation vérifie que ce besoin a une cause, un but et assez de stabilité pour justifier l'investissement.
---

> **Fil rouge 1 (analyse fonctionnelle du besoin)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN), NF EN 1325 (vocabulaire du management par la valeur) et NF EN 16271 (expression fonctionnelle du besoin)** · **Point de départ du fil** · **Sert à** : [Le milieu extérieur et le diagramme pieuvre](milieu-exterieur-pieuvre.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md), [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Spécifier », niveau 1 « Déterminer le besoin d'un client dans un cas simple » ; ressource R1.04 « Ingénierie de construction mécanique » ; situation d'apprentissage et d'évaluation (SAÉ) « Analyse de produit grand public » du semestre 1 ; référentiel du métier : NF EN 1325 et NF EN 16271

# Ce que la méthode représente

## Le problème : acheter une solution avant d'avoir un besoin

AeroRive emballe ses supports et ses équerres en cartons de 12 kg. En bout de ligne 3, deux opérateurs posent les cartons à la main sur des palettes. Le responsable de production demande au service industrialisation d'étudier l'automatisation de la palettisation.

Cette phrase contient déjà une solution, le robot. Or d'autres réponses existent : un palettiseur à couches, un manipulateur assisté, un changement de format de carton. Si l'on part du robot, on ne les compare jamais. On risque aussi d'oublier ce qui compte pour l'atelier : la cadence, la stabilité des palettes, la sécurité.

L'**analyse fonctionnelle du besoin** répond à ce piège. Elle décrit ce que le produit doit faire pour son utilisateur, sans dire comment il le fera. Le comment viendra plus tard, avec l'[analyse technique](#le-lien-dans-le-fil-rouge), une fois la solution choisie.

C'est le premier attendu de la compétence « Spécifier » du BUT. Au niveau 1, le programme vous demande de « formuler l'ensemble des attentes du client ». Ce cours vous en donne le premier outil.

::: facile
Une usine veut une machine pour poser des cartons sur des palettes.
Le chef écrit : il faut un robot.
Le robot est une solution.
Il existe d'autres solutions.
On commence donc par dire le **besoin**, sans choisir la machine.
:::

## Produit, besoin, fonction : les mots de la norme

La norme NF EN 1325 fixe le vocabulaire du management par la valeur. Le cours en garde trois mots, avec leur sens usuel en bureau d'études.

- **Produit.** Ce qui est fourni à un utilisateur pour satisfaire un besoin : une machine, un service, un logiciel ou un ensemble des trois. Ici, le produit est « le moyen de palettisation », un nom qui ne désigne aucune technologie.
- **Besoin.** Une nécessité ou un désir éprouvé par un utilisateur. Le besoin peut être exprimé (« palettiser plus vite ») ou implicite (« ne pas se blesser »).
- **Fonction.** L'action d'un produit, exprimée seulement en termes de finalité, par un verbe à l'infinitif suivi d'un complément : « constituer des palettes de cartons ».

L'analyse fonctionnelle relie ces trois mots. Le produit existe pour satisfaire un besoin. Il le satisfait par ses fonctions.

::: facile
Le **produit** est ce que l'on fournit à quelqu'un.
Le **besoin** est ce que cette personne veut obtenir.
Une **fonction** dit ce que le produit doit faire.
On l'écrit avec un verbe, par exemple : constituer des palettes.
:::

## La valeur : satisfaire le besoin au juste coût

La norme NF EN 12973 définit le management par la valeur. La **valeur** d'un produit grandit quand il satisfait mieux le besoin. Elle baisse quand il consomme plus de ressources pour le faire. On l'écrit souvent comme un rapport :

$$V = \frac{S}{C}$$

Ici $S$ mesure la satisfaction du besoin et $C$ le coût des ressources utilisées. Le rapport n'a pas d'unité universelle : il sert à comparer deux réponses au même besoin, notées sur la même échelle.

Voilà pourquoi on énonce d'abord le besoin. Sans lui, on ne sait pas mesurer $S$, et l'on ne peut comparer les offres que par leur prix.

::: facile
Un bon produit répond bien au besoin.
Il coûte un prix juste.
C'est sa **valeur**.
Pour mesurer la valeur, il faut d'abord connaître le besoin.
:::

# Les règles et les outils

## Règle 1 — La bête à cornes : trois questions posées au produit

La bête à cornes est l'outil de la méthode APTE (application aux techniques d'entreprise) qui énonce le besoin. On place le produit au centre et on lui pose trois questions.

- **À qui le produit rend-il service ?** C'est l'utilisateur : une personne, un service, une entreprise.
- **Sur quoi le produit agit-il ?** C'est la **matière d'œuvre**, ce que le produit modifie : des cartons, une pièce, une information.
- **Dans quel but ?** On y répond en reliant les deux premières : un verbe à l'infinitif suivi de la matière d'œuvre, qui dit ce que le produit change.

![Bête à cornes : trois questions posées au produit, l'utilisateur en haut à gauche, la matière d'œuvre en haut à droite, le produit au centre et le but en bas](img/af-bete-a-cornes.svg)

**Sur le schéma.**

- **Corne bleue.** Elle part de l'utilisateur, le bénéficiaire du service rendu.
- **Corne orange.** Elle part de la matière d'œuvre, ce que le produit transforme ou déplace.
- **Flèche violette.** Elle mène au but, encadré en vert, qui se lit comme une seule phrase.
- **Interprétation.** Les trois cases ne citent aucune technologie : un robot, un convoyeur ou une personne pourraient atteindre le même but.

## Règle 2 — Énoncer le besoin en une phrase, sans solution

On relit la bête à cornes comme une phrase : « Le produit rend service à l'utilisateur en agissant sur la matière d'œuvre pour atteindre le but. » Cette phrase est l'**énoncé du besoin**.

Trois contrôles évitent qu'une solution s'y glisse.

- **Le nom du produit est générique.** On écrit « moyen de palettisation », pas « robot six axes ».
- **Le verbe dit un résultat.** « Constituer des palettes » est un résultat ; « saisir les cartons par ventouses » décrit déjà une solution.
- **Les quantités sont celles du besoin.** La cadence et la masse des cartons viennent de la ligne de production, pas d'un catalogue de machines.

Appliquée au cas AeroRive, la bête à cornes donne l'énoncé suivant.

![Bête à cornes du futur moyen de palettisation d'AeroRive : il rend service au service conditionnement, il agit sur les cartons de 12 kg, à 20 cartons par minute, dans le but de constituer des palettes de 40 cartons prêtes à expédier, sans port de charge](img/af-bete-palettisation.svg)

**Sur le schéma.**

- **Utilisateur.** Le service conditionnement de la ligne 3, qui travaille en deux équipes.
- **Matière d'œuvre.** Des cartons de 12 kg, qui arrivent à 20 cartons par minute.
- **But.** Constituer des palettes de 40 cartons prêtes à expédier, sans port de charge pour les opérateurs.
- **Interprétation.** L'énoncé dit ce qui doit changer pour les cartons et pour les personnes ; il laisse ouvertes toutes les technologies.

## Règle 3 — Chiffrer le besoin à partir de la production

Le besoin devient utile quand il porte des nombres. Ces nombres se déduisent de la ligne, avant toute idée de machine. Le premier est la **cadence de palettes** $c_p$, en palettes par heure :

$$c_p = \frac{c_c \times 60}{n_c}$$

Ici $c_c$ est la cadence des cartons, en cartons par minute, et $n_c$ le nombre de cartons par palette.

**Ce que cela représente.**

- **Données.** $c_c = 20$ cartons/min et $n_c = 5 \times 8 = 40$ cartons par palette (5 couches de 8 cartons).
- **Méthode.** On convertit la cadence en cartons par heure, puis on divise par le nombre de cartons d'une palette : $c_p = \dfrac{20 \times 60}{40}$.
- **Résultat.** $c_p = 30$ palettes par heure, soit une palette toutes les $\dfrac{60}{c_p} = \dfrac{60}{30} = 2$ minutes.
- **Interprétation.** Le futur produit devra fermer une palette toutes les 2 minutes ; cette valeur ira dans le cahier des charges.

Le second nombre mesure la charge que portent aujourd'hui les opérateurs. C'est la **masse manutentionnée** par heure, $m_h$ :

$$m_h = c_c \times 60 \times m_c$$

**Ce que cela représente.**

- **Données.** $c_c = 20$ cartons/min et $m_c = 12$ kg par carton.
- **Méthode.** On multiplie le nombre de cartons par heure par la masse d'un carton : $m_h = 20 \times 60 \times 12$.
- **Résultat.** $m_h = 14\,400$ kg/h au poste ; pour deux opérateurs, $\dfrac{m_h}{2} = 7\,200$ kg/h chacun.
- **Interprétation.** C'est la cause du besoin : chaque opérateur soulève plus de 7 tonnes par heure, et les douleurs de dos se multiplient.

## Règle 4 — Valider le besoin : quatre questions avant d'investir

Une fois énoncé, le besoin doit encore être validé. La validation vérifie qu'il est réel et qu'il durera assez longtemps pour amortir l'investissement. La **durée d'amortissement** est le nombre d'années sur lesquelles l'entreprise répartit le prix de la machine.

La méthode APTE pose quatre questions.

- **Pourquoi le besoin existe-t-il ?** On cherche sa cause.
- **Dans quel but ?** On vérifie que le but de la bête à cornes est bien celui de l'utilisateur.
- **Qu'est-ce qui peut le faire évoluer ?** On liste les changements prévisibles : cadence, format, réglementation.
- **Qu'est-ce qui peut le faire disparaître ?** On liste ce qui rendrait le produit inutile, et l'on estime la probabilité de cette disparition.

![Validation du besoin du moyen de palettisation : cause (14,4 t soulevées par heure au poste), but (palettes de 40 cartons prêtes à expédier, sans port de charge), évolution (24 cartons par minute, carton de 8 kg) et disparition (passage aux bacs roulants), avec une probabilité de disparition de 4 % par an](img/af-validation.svg)

**Sur le schéma.**

- **Cause, en bleu.** Les 14,4 t soulevées par heure au poste, calculées à la règle 3.
- **But, en vert.** Le même que celui de la bête à cornes : des palettes de 40 cartons prêtes à expédier, sans port de charge.
- **Évolution, en orange.** La cadence pourrait passer à 24 cartons par minute, avec un carton de 8 kg : le produit devra l'accepter.
- **Disparition, en rouge.** Le client principal pourrait exiger des bacs roulants à la place des palettes ; on estime ce risque à 4 % par an.
- **Interprétation.** Les deux cases du bas laissent le besoin en place. Elles lui ajoutent des exigences et un risque à chiffrer.

## Règle 5 — Chiffrer la stabilité du besoin sur la durée d'amortissement

On note $p$ la probabilité que le besoin disparaisse pendant une année. On suppose que cette probabilité reste la même chaque année et que les années sont indépendantes. La probabilité que le besoin existe encore après $n$ années vaut alors :

$$P_n = (1 - p)^n$$

L'événement « le besoin existe encore après $n$ années » est l'intersection de $n$ événements « le besoin survit à l'année $k$ », chacun de probabilité $1 - p$. Ces événements sont supposés indépendants, donc la probabilité de leur intersection est le produit de leurs probabilités ([mémento sur les probabilités, bibmath.net](https://www.bibmath.net/formulaire/index.php?action=affiche&quoi=proba)). Le cours [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) revient sur cette indépendance.

On compare $P_n$, pour $n$ égal à la durée d'amortissement, à un **seuil de décision** fixé par l'entreprise. La disparition du besoin est un risque du projet, au sens du cours [Risques](../../management-de-projet/fil-4-pilotage/risques.md).

![Probabilité que le besoin existe encore après n années, (1 − p) puissance n, pour p = 4 % par an (courbe bleue, 0,75 à 7 ans) et p = 15 % par an (courbe orange, 0,32 à 7 ans) ; le seuil de 0,70 et l'horizon d'amortissement de 7 ans sont tracés](img/af-stabilite.svg)

**Sur le graphe.**

- **Courbe bleue.** Pour $p = 0{,}04$, on lit $P_7 = 0{,}96^7 \approx 0{,}75$ : la courbe reste au-dessus du seuil jusqu'à environ 8,7 ans.
- **Courbe orange.** Pour $p = 0{,}15$, on lit $P_7 = 0{,}85^7 \approx 0{,}32$ : la courbe passe sous le seuil vers 2,2 ans.
- **Droite verte.** Le seuil de décision d'AeroRive, 0,70.
- **Droite violette.** L'horizon d'amortissement, $n = 7$ ans, où l'on lit les deux valeurs de $P_7$.
- **Interprétation.** Avec 4 % par an, le besoin est validé sur les 7 ans d'amortissement ; avec 15 % par an, il faudrait une solution plus légère, ou louer le matériel.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (AeroRive) |
|---|---|---|
| Produit | ce qui est fourni pour satisfaire un besoin, désigné sans technologie | moyen de palettisation |
| Utilisateur | celui à qui le produit rend service | service conditionnement de la ligne 3 |
| Matière d'œuvre | ce sur quoi le produit agit | cartons de 12 kg |
| But | verbe à l'infinitif + matière d'œuvre | constituer des palettes de 40 cartons |
| Énoncé du besoin | la bête à cornes lue comme une phrase | « Le moyen de palettisation rend service au service conditionnement… » |
| $V = S / C$ | valeur : satisfaction du besoin rapportée au coût | sert à comparer les offres |
| $c_p$ | cadence de palettes, en palettes par heure | 30 palettes/h |
| $m_h$ | masse manutentionnée par heure | 14 400 kg/h |
| $p$ | probabilité annuelle de disparition du besoin | 4 % par an |
| $P_n = (1 - p)^n$ | probabilité que le besoin existe encore après $n$ années | $P_7 \approx 0{,}75$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et validation<br/>bête à cornes"] --> B["Milieu extérieur<br/>diagramme pieuvre"]
    B --> C["Fonctions de service<br/>et contraintes"]
    C --> D["Critères, niveaux<br/>et flexibilité"]
    D --> E["Cahier des charges<br/>fonctionnel"]
    E --> F["Fil 2 : analyse technique<br/>de la solution choisie"]
```

Ce cours ouvre le fil rouge. La suite du fil décrit l'environnement du produit tout au long de son cycle de vie, puis en déduit les fonctions de service. On caractérise ensuite chaque fonction par des critères chiffrés. Le tout se rassemble enfin dans le cahier des charges fonctionnel de la norme NF EN 16271.

Côté projet, le besoin validé est la première pièce du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md) : la réception finale prouvera qu'il est satisfait. Il prépare aussi la consultation des fournisseurs, traitée dans [Contrats et achats](../../management-de-projet/fil-1-predictif/contrats-achats.md). Pour un logiciel, la même démarche prend la forme des [cas d'utilisation](../../informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md).

## Contexte borné DDD : qualifier le besoin

La conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*) découpe un projet en contextes bornés. Chacun a son vocabulaire et son responsable : voir le cours sur [le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md). Ce module appartient au contexte borné **Besoin et consultation**.

Le responsable industrialisation d'AeroRive tient le modèle du besoin et de sa validation. L'équipe consigne le problème observé, son bénéficiaire, les objets concernés, le résultat recherché et les hypothèses à confirmer.

**Entrée.** Une demande de production, par exemple « il faut un robot ». **Sortie publiée.** L'événement `Besoin qualifié`, qui décrit la finalité sans verrouiller la technologie. L'invariant de passage est de pouvoir relier la demande à un problème documenté et à une autorité de décision. Le contexte du milieu extérieur reçoit ensuite cet événement pour inventorier les situations et interactions.

# Exemple travaillé

AeroRive prépare l'achat de son moyen de palettisation. Le responsable des méthodes conduit l'analyse du besoin avec la production, la maintenance et la sécurité.

**Étape 1 — Reformuler la demande.** La demande « il nous faut un robot » devient « il faut constituer des palettes sans port de charge ». Le produit s'appelle désormais « moyen de palettisation ».

**Étape 2 — Tracer la bête à cornes.** L'utilisateur est le service conditionnement ; la matière d'œuvre, les cartons de 12 kg ; le but, constituer des palettes de 40 cartons prêtes à expédier (règle 2).

**Étape 3 — Chiffrer.** La règle 3 donne $c_p = 30$ palettes par heure et $m_h = 14\,400$ kg/h. Sur un poste de durée $t_{\text{poste}} = 7$ h, la masse soulevée vaut :

$$m_{\text{poste}} = m_h \times t_{\text{poste}} = 14\,400 \times 7 = 100\,800\ \text{kg}$$

Cela représente environ 101 t par poste. Les deux opérateurs se la partagent, soit $\dfrac{m_{\text{poste}}}{2} = 50\,400$ kg chacun.

**Étape 4 — Valider.** La cause est réelle : les ports de charge. Le but est bien celui de l'atelier, et l'on note l'évolution vers 24 cartons/min. Le risque de disparition est estimé à 4 % par an ; sur 7 ans d'amortissement :

$$P_7 = (1 - p)^7 = (1 - 0{,}04)^7 = 0{,}96^7 \approx 0{,}75$$

**Ce que cela représente.**

- **Données.** $p = 0{,}04$ par an, $n = 7$ ans, seuil de décision $0{,}70$.
- **Méthode.** On élève $1 - p$ à la puissance $n$ : $P_7 = 0{,}96^7$.
- **Résultat.** $P_7 \approx 0{,}75 > 0{,}70$ : le seuil est dépassé.
- **Interprétation.** Le besoin est validé : on peut passer à l'étude du milieu extérieur.

Quelques lignes de Python refont le calcul :

```python run
CARTONS_PER_MINUTE = 20
MINUTES_PER_HOUR = 60
LAYERS_PER_PALLET = 5
CARTONS_PER_LAYER = 8
CARTON_MASS_KG = 12
SHIFT_HOURS = 7
OPERATORS = 2
YEARLY_LOSS = 0.04
YEARS = 7
THRESHOLD = 0.70

cartons_per_pallet = LAYERS_PER_PALLET * CARTONS_PER_LAYER
cartons_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
pallets_per_hour = cartons_per_hour / cartons_per_pallet
mass_per_hour = cartons_per_hour * CARTON_MASS_KG
mass_per_shift = mass_per_hour * SHIFT_HOURS
mass_per_operator = mass_per_shift / OPERATORS
survival = (1 - YEARLY_LOSS) ** YEARS

print(f"Cadence : {pallets_per_hour:.0f} palettes par heure")
print(f"Masse par heure : {mass_per_hour} kg, par poste : {mass_per_shift} kg")
print(f"Masse par opérateur et par poste : {mass_per_operator:.0f} kg")
line = f"Probabilité que le besoin existe dans {YEARS} ans : {survival:.2f}"
print(line.replace(".", ","))
print("Besoin validé" if survival >= THRESHOLD else "Besoin à revoir")
```

# Pièges classiques

> **Piège classique** : écrire une solution dans la bête à cornes. « Saisir les cartons avec une pince » décrit un robot, pas un but.
>
> Le palettiseur à couches, qui pousse des rangées entières, est alors écarté sans avoir été étudié. Il atteint pourtant souvent la même cadence, pour un coût moindre.
>
> Moyen de détection : remplacer le produit par « une personne » ; si la phrase n'a plus de sens, elle contient une solution.

> **Piège n°2** : confondre l'utilisateur et l'acheteur. Le service des achats signe la commande, mais c'est le service conditionnement qui travaillera avec la machine.
>
> Une bête à cornes écrite pour l'acheteur parle de prix ; celle de l'utilisateur parle de cadence, de réglages et de sécurité.
>
> Moyen de détection : demander « qui travaillera chaque jour avec le produit ? » et mettre cette réponse dans la corne de gauche. Le cours [Parties prenantes](../../management-de-projet/fil-1-predictif/parties-prenantes.md) aide à distinguer ces acteurs.

> **Piège n°3** : valider le besoin sans regarder sa durée. Une analyse qui s'arrête à « pourquoi » et « dans quel but » oublie que le besoin peut disparaître avant la fin de l'amortissement.
>
> Avec $p = 15\,\%$ par an, $P_7 = 0{,}85^7 \approx 0{,}32$ : il y a plus de deux chances sur trois que la machine devienne inutile avant d'être amortie.
>
> Moyen de détection : toujours répondre aux deux questions d'évolution et de disparition, et calculer $P_n$ sur la durée d'amortissement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Énoncer le besoin d'un poste de vissage

Un équipementier automobile visse à la main 4 vis par carter de boîte de vitesses. La ligne sort 90 carters par heure. Les opérateurs se plaignent de douleurs au poignet ; des vis mal serrées ont été trouvées en contrôle final. Le chef d'atelier demande « une visseuse automatique ».

1. Tracez la bête à cornes du produit, en le nommant sans solution.
2. Écrivez l'énoncé du besoin.
3. Calculez le nombre de vissages par heure que le produit devra réaliser.

**Solution.**

Le produit s'appelle « moyen de vissage des carters ». Il rend service à l'atelier d'assemblage ; il agit sur les vis et les carters ; son but est d'assembler les carters avec 4 vis serrées au couple, sans effort pour l'opérateur.

Énoncé du besoin : « Le moyen de vissage rend service à l'atelier d'assemblage en agissant sur les vis et les carters pour assembler chaque carter avec 4 vis serrées au couple, sans effort pour l'opérateur. »

Le nombre de vissages par heure vaut $90 \times 4 = 360$ vissages par heure, soit 6 par minute.

::: demonstration

**Données.** 90 carters par heure ; 4 vis par carter.

**On cherche.** Le nombre $N$ de vissages par heure.

**Raisonnement.** Démonstration directe : chaque carter demande le même nombre de vis, donc le nombre de vissages est proportionnel au nombre de carters.

**Étape 1, la relation.** Le nombre de vissages est le produit du nombre de carters par le nombre de vis par carter :

$$N = n_{\text{carters}} \times n_{\text{vis}}$$

**Étape 2, application numérique.** On remplace par les valeurs de l'énoncé :

$$N = 90 \times 4 = 360$$

**Étape 3, par minute.** Une heure compte 60 minutes, donc on divise $N$ par 60 :

$$N_{\text{min}} = \frac{N}{60} = \frac{360}{60} = 6$$

**Conclusion.** Le moyen de vissage devra réaliser 360 vissages par heure, soit 6 vissages par minute.

:::

```python run
CARTERS_PER_HOUR = 90
SCREWS_PER_CARTER = 4
MINUTES_PER_HOUR = 60

screwings_per_hour = CARTERS_PER_HOUR * SCREWS_PER_CARTER
screwings_per_minute = screwings_per_hour / MINUTES_PER_HOUR

print(f"Vissages par heure : {screwings_per_hour}")
print(f"Vissages par minute : {screwings_per_minute:.0f}")
```

## Exercice 2 — Valider un besoin qui peut disparaître

Une fonderie veut acheter un moyen d'ébavurage de carters en aluminium, amorti sur 6 ans. Son client envisage de passer à des carters injectés, livrés sans bavure. Le bureau des méthodes estime ce risque à 10 % par an. Seuil de décision : 0,60.

1. Calculez la probabilité que le besoin existe encore à la fin de l'amortissement.
2. Le besoin est-il validé ?
3. Quelle probabilité annuelle maximale permettrait d'atteindre le seuil ?

**Solution.**

$P_6 = (1 - 0{,}10)^6 = 0{,}9^6 \approx 0{,}53$. C'est moins que 0,60 : le besoin n'est pas validé sur 6 ans.

Pour atteindre le seuil, il faut $(1 - p)^6 \geq 0{,}60$, donc $1 - p \geq 0{,}60^{1/6} \approx 0{,}918$, soit $p \leq 8{,}2\,\%$ par an environ.

::: demonstration

**Données.** $p = 0{,}10$ par an, $n = 6$ ans, seuil $s = 0{,}60$.

**On cherche.** $P_6$, puis la plus grande valeur de $p$ telle que $P_6 \geq s$.

**Raisonnement.** Démonstration directe : on applique la formule de la règle 5, puis on résout une inéquation en utilisant le fait que la fonction racine sixième est croissante sur $[0\,;\,+\infty[$.

**Étape 1, la formule.** Les années sont supposées indépendantes, avec la même probabilité de disparition :

$$P_n = (1 - p)^n$$

**Étape 2, application numérique.** On remplace $p$ par $0{,}10$ et $n$ par $6$ :

$$P_6 = 0{,}9^6 \approx 0{,}531$$

**Étape 3, comparaison.** Or $0{,}531 < 0{,}60$, donc le besoin n'atteint pas le seuil sur 6 ans.

**Étape 4, l'inéquation.** On résout $(1 - p)^6 \geq 0{,}60$ en isolant $p$ :

:::: calcul Plus grande probabilité annuelle admise
- [2] On part de la condition de validation :

  $$(1 - p)^6 \geq 0{,}60$$

- [4] Les deux membres sont positifs, car $0 \leq p \leq 1$.
- [4] La racine sixième $0{,}60^{1/6}$ est le nombre positif dont la puissance sixième vaut $0{,}60$ ; on le saisit « 0,6 ^ (1 / 6) » sur la calculatrice.
- [3] La fonction racine sixième $x \mapsto x^{1/6}$ est croissante sur $[0\,;\,+\infty[$ : on l'applique aux deux membres sans changer le sens de l'inégalité.

  $$1 - p \geq 0{,}60^{1/6}$$

- [4] On retranche 1 des deux membres :

  $$-p \geq 0{,}60^{1/6} - 1$$

- [4] On multiplie les deux membres par $-1$, qui est négatif : le sens de l'inégalité change.

  $$p \leq 1 - 0{,}60^{1/6}$$

- [3] La calculatrice donne $0{,}60^{1/6} \approx 0{,}9184$, donc $1 - 0{,}60^{1/6} \approx 0{,}0816$.
- [1] Résultat :

  $$p \leq 1 - 0{,}60^{1/6} \approx 0{,}082$$

::::

**Conclusion.** $P_6 \approx 0{,}53$ : le besoin n'est pas validé ; il le serait si la probabilité annuelle de disparition restait sous 8,2 % environ.

:::

```python run
YEARLY_LOSS = 0.10
YEARS = 6
THRESHOLD = 0.60
PERCENT = 100

survival = (1 - YEARLY_LOSS) ** YEARS
max_loss = 1 - THRESHOLD ** (1 / YEARS)

print(f"P6 = {survival:.3f}".replace(".", ","))
print("Besoin validé" if survival >= THRESHOLD else "Besoin non validé")
line = f"Probabilité annuelle maximale : {max_loss * PERCENT:.1f} %"
print(line.replace(".", ","))
```

## Exercice 3 — Du « robot » au besoin validé (exercice pivot : décision)

Reprenez le cas AeroRive. La direction annonce que la cadence passera à 24 cartons par minute dans deux ans, avec un carton de 8 kg et des palettes de 6 couches de 10 cartons. Le risque de passage aux bacs roulants reste de 4 % par an ; l'amortissement, de 7 ans ; le seuil, 0,70.

1. Calculez la cadence de palettes et la masse manutentionnée par heure après le changement.
2. Le changement fait-il disparaître le besoin ? Justifiez avec la masse manutentionnée.
3. Le besoin reste-t-il validé ?

**Solution.**

Après le changement, $n_c = 6 \times 10 = 60$ cartons par palette, donc $c_p = \dfrac{24 \times 60}{60} = 24$ palettes par heure. La masse manutentionnée vaut $m_h = 24 \times 60 \times 8 = 11\,520$ kg/h.

La charge baisse de 20 %, mais chaque opérateur soulèverait encore 5,76 t par heure : la cause demeure, le besoin aussi. Le risque de disparition ne change pas, donc $P_7 \approx 0{,}75 \geq 0{,}70$ : le besoin reste validé. Le cahier des charges devra accepter les deux formats de carton.

::: demonstration

**Données.** $c_c = 24$ cartons/min, $m_c = 8$ kg, $n_c = 6 \times 10$ cartons, deux opérateurs ; $p = 0{,}04$, $n = 7$, seuil $0{,}70$.

**On cherche.** $c_p$, $m_h$, puis la décision de validation.

**Raisonnement.** Démonstration directe : on applique les formules des règles 3 et 5, puis on compare au seuil.

**Étape 1, cartons par palette.** Une palette compte 6 couches de 10 cartons :

$$n_c = 6 \times 10 = 60$$

**Étape 2, cadence de palettes.** On convertit la cadence en cartons par heure, puis on divise par $n_c$ (règle 3) :

$$c_p = \frac{c_c \times 60}{n_c} = \frac{24 \times 60}{60} = 24$$

**Étape 3, masse manutentionnée.** On multiplie les cartons par heure par la masse d'un carton (règle 3) :

$$m_h = c_c \times 60 \times m_c = 24 \times 60 \times 8 = 11\,520$$

Le poste compte deux opérateurs, donc chacun porterait la moitié, en kilogrammes par heure :

$$m_{\text{op}} = \frac{m_h}{2} = \frac{11\,520}{2} = 5\,760$$

**Étape 4, la cause.** Aujourd'hui, chaque opérateur porte $7\,200$ kg/h (règle 3). On compare les deux charges :

$$\frac{m_{\text{op}}}{7\,200} = \frac{5\,760}{7\,200} = 0{,}80$$

La charge baisse de 20 % seulement. Or 5 760 kg par heure restent une charge lourde, répétée sur tout le poste, donc la cause du besoin demeure : le changement ne fait pas disparaître le besoin.

**Étape 5, la stabilité.** $p$ et $n$ ne changent pas : on reprend la formule de la règle 5 avec $p = 0{,}04$ et $n = 7$.

:::: calcul Probabilité que le besoin existe encore après 7 ans
- [2] On part de la formule de la règle 5 :

  $$P_7 = (1 - p)^7$$

- [3] On calcule d'abord la base : $1 - p = 1 - 0{,}04 = 0{,}96$.
- [4] On élève au carré : $0{,}96^2 = 0{,}9216$.
- [4] On élève encore au carré : $0{,}96^4 = 0{,}9216^2 \approx 0{,}8493$.
- [4] Comme $7 = 4 + 2 + 1$, on écrit $0{,}96^7 = 0{,}96^4 \times 0{,}96^2 \times 0{,}96$.
- [3] Application numérique : $0{,}8493 \times 0{,}9216 \times 0{,}96 \approx 0{,}7514$.
- [1] Résultat :

  $$P_7 \approx 0{,}751$$

::::

Or $0{,}751 \geq 0{,}70$ : le seuil est atteint.

**Conclusion.** Après le changement, il faut 24 palettes par heure et le poste manutentionnerait 11 520 kg/h. Le besoin ne disparaît pas, car chaque opérateur porterait encore 5 760 kg/h. Comme $P_7 \approx 0{,}75 \geq 0{,}70$, il reste validé, avec deux formats de carton à accepter.

:::

```python run
CARTONS_PER_MINUTE = 24
MINUTES_PER_HOUR = 60
CARTON_MASS_KG = 8
LAYERS_PER_PALLET = 6
CARTONS_PER_LAYER = 10
OPERATORS = 2
CURRENT_LOAD_PER_OPERATOR_KG_H = 7200
YEARLY_LOSS = 0.04
YEARS = 7
THRESHOLD = 0.70

cartons_per_pallet = LAYERS_PER_PALLET * CARTONS_PER_LAYER
cartons_per_hour = CARTONS_PER_MINUTE * MINUTES_PER_HOUR
pallets_per_hour = cartons_per_hour / cartons_per_pallet
mass_per_hour = cartons_per_hour * CARTON_MASS_KG
mass_per_operator = mass_per_hour / OPERATORS
load_ratio = mass_per_operator / CURRENT_LOAD_PER_OPERATOR_KG_H
survival = (1 - YEARLY_LOSS) ** YEARS
decision = "besoin validé" if survival >= THRESHOLD else "besoin à revoir"

print(f"Cadence : {pallets_per_hour:.0f} palettes par heure")
print(f"Masse : {mass_per_hour} kg/h, "
      f"soit {mass_per_operator:.0f} kg/h par opérateur")
line = f"Rapport à la charge actuelle : {load_ratio:.2f}"
print(line.replace(".", ","))
print(f"P7 = {survival:.3f} -> {decision}".replace(".", ","))
```

# Ce qu'il faut retenir

- L'analyse fonctionnelle du besoin dit ce que le produit doit faire pour son utilisateur, jamais comment.

- La bête à cornes pose trois questions : à qui le produit rend-il service, sur quoi agit-il, dans quel but.

- Le besoin se chiffre à partir de la production, avant toute idée de machine.

  - $\boldsymbol{c_p = \dfrac{c_c \times 60}{n_c}}$

  - $\boldsymbol{m_h = c_c \times 60 \times m_c}$

- La validation vérifie la cause, le but, l'évolution et la disparition du besoin.

  - $\boldsymbol{P_n = (1 - p)^n}$

- La valeur compare la satisfaction du besoin à son coût : on ne peut la mesurer qu'une fois le besoin énoncé.

  - $\boldsymbol{V = \dfrac{S}{C}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Nommer le produit sans solution | nom générique : « moyen de… » | Règle 2 |
| Énoncer le besoin | bête à cornes : utilisateur, matière d'œuvre, but | Règles 1 et 2 |
| Repérer une solution cachée | remplacer le produit par « une personne » | Pièges classiques |
| Chiffrer la cadence | $c_p = c_c \times 60 / n_c$ | Règle 3 |
| Chiffrer la charge des opérateurs | $m_h = c_c \times 60 \times m_c$ | Règle 3 |
| Valider le besoin | cause, but, évolution, disparition | Règle 4 |
| Vérifier qu'il durera | $P_n = (1 - p)^n$ comparé au seuil | Règle 5 |

# Ressources et liens

- [Bête à cornes : exprimer le besoin (analyse fonctionnelle)](https://www.youtube.com/results?search_query=b%C3%AAte+%C3%A0+cornes+analyse+fonctionnelle+besoin)
- [Validation du besoin, méthode APTE](https://www.youtube.com/results?search_query=validation+du+besoin+m%C3%A9thode+APTE)
- [Management par la valeur et analyse de la valeur](https://www.youtube.com/results?search_query=management+par+la+valeur+analyse+de+la+valeur)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
- [NF EN 1325, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
