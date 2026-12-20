---
id: Timmy-MGT-QLE-KAIZ-001
titre: Kaizen : améliorer un peu, tous les jours, avec ceux qui font
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, kaizen, amelioration-continue]
ordre: 2
resume: La boucle d'amélioration continue par petits pas — chantier kaizen de 5 jours, PDCA, 5 pourquoi, SMED et standardisation — appliquée à la réduction du temps de changement d'une série de montage de 45 à 12 minutes, avec carte de contrôle avant/après.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : M. Imai, *Kaizen* (1986) ; S. Shingo, Single Minute Exchange of Die (SMED), 1985 ; ISO 9001:2026 (amélioration continue)** · **Vient de** : [Lean](lean.md) · **Sert à** : [Lean Six Sigma](lean-six-sigma.md), [CMMI](cmmi.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.06 « Production - Méthodes » et R3.08 « Organisation et pilotage industriel » (amélioration continue, PDCA (Plan, Do, Check, Act)) ; référentiel du métier : M. Imai, *Kaizen, the key to Japan's competitive success* (1986), et S. Shingo pour le SMED (1985), sans norme ISO propre au kaizen ; l'amélioration continue est une exigence d'ISO 9001:2026, et les cartes de contrôle suivent ISO 7870-2:2023

**À la fin de ce cours, vous saurez :**

- situer une action dans la boucle PDCA (exercice 1) ;
- comparer un temps de cycle au takt (exercice 2) ;
- réduire un temps d'arrêt avec la méthode SMED (exercices 3 et 6) ;
- remonter à une cause avec les 5 pourquoi (exercice 4) ;
- vérifier qu'un gain tient, puis choisir le pas suivant (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Le problème que le kaizen résout

Le cours [Lean](lean.md) a donné la carte : où sont les gaspillages (muda), où passe la valeur. Mais une carte ne fait pas avancer l'atelier.

Prenons un atelier de montage qui change de série en 45 minutes, deux fois par jour, sur deux équipes de 8 h. Une fois le changement réduit à 12 minutes, combien de temps de production gagne-t-on ?

**Ce que cela représente.**

- **Données.** Changement actuel 45 min, objectif 12 min, 2 changements par jour, 2 équipes de 8 h.
- **Méthode.** Le gain d'un changement vaut $45 - 12 = 33$ min ; le temps d'ouverture vaut $T_o = 2 \times 8 \times 60 = 960$ min.
- **Résultat.** Gain par jour : $2 \times 33 = 66$ min, soit $\dfrac{66}{960} \approx 6{,}9\ \%$ du temps d'ouverture.
- **Interprétation.** Près de 7 % de capacité retrouvée sans acheter de machine : c'est l'ordre de grandeur d'un bon chantier kaizen.

Le **kaizen** (« changement vers le mieux », M. Imai, 1986) transforme ce diagnostic en mouvement :

- des **petits pas**, faits **par ceux qui font** ;
- **tous les jours**, sur tous les postes ;
- chaque pas figé dans un **standard écrit**, jusqu'au pas suivant.

La différence avec un projet d'amélioration classique n'est pas la taille du gain mais le moteur. Un projet Six Sigma mobilise des experts pendant des semaines pour un saut chiffré. Un kaizen mobilise l'équipe elle-même, pendant quelques heures, pour un pas modeste, mais tous les jours.

Les deux se complètent et ne se remplacent pas : le fil le montrera avec [Lean Six Sigma](lean-six-sigma.md).

::: facile
Une carte montre les problèmes.
Elle fait peu avancer à elle seule.
Le **kaizen** fait de petits progrès chaque jour.
Ce sont les opérateurs qui proposent ces progrès.
:::

## Le PDCA : la boucle d'un pas d'amélioration

Chaque pas de kaizen suit la **roue de Deming**, ou cycle **PDCA** (dessin 1) :

- **Planifier** (*Plan*) : observer au **gemba**, le lieu réel du travail, mesurer, émettre une hypothèse ;
- **Faire** (*Do*) : essayer sur un poste, pendant un jour ;
- **Vérifier** (*Check*) : comparer les mesures avant et après ;
- **Agir** (*Act*) : standardiser si c'est mieux, étendre aux autres postes, ou abandonner honnêtement.

```mermaid
flowchart TB
    P["Plan<br/>observer au gemba<br/>mesurer, hypothèse"] --> D["Do<br/>essayer sur 1 poste<br/>1 jour"]
    D --> C["Check<br/>comparer avant / après<br/>chiffres, pas impressions"]
    C --> A{"Amélioré ?"}
    A -- "oui" --> S["Standardiser<br/>écrire, afficher, former"]
    A -- "non" --> P
    S --> P
```

La boucle n'a pas de fin, et c'est voulu : le standard d'aujourd'hui est le point de départ de demain. M. Imai appelle SDCA (Standardize, Do, Check, Act) la boucle qui maintient un standard, et PDCA celle qui l'améliore.

[CMMI](cmmi.md) appliquera la même mécanique à l'échelle d'une organisation, sous le nom d'amélioration des processus.

> **À retenir** : un pas de kaizen n'est terminé que lorsque le nouveau fonctionnement est écrit dans un standard et vérifié par des mesures ; sinon il s'efface en quelques semaines.

::: facile
Chaque progrès suit 4 étapes.
1. On **prévoit** : on observe et on mesure.
2. On **fait** : on essaie en petit.
3. On **vérifie** : on mesure le résultat.
4. On **agit** : on garde la bonne solution.
Puis on recommence.
:::

## Le chantier kaizen de 5 jours

L'unité de travail du kaizen est le **chantier** : une semaine, une équipe mixte et un objectif chiffré unique. L'équipe type compte deux opérateurs, un chef d'équipe, un technicien des méthodes et un technicien de maintenance. Le déroulé type est le suivant (dessin 2).

```mermaid
flowchart TB
    J1["Jour 1<br/>formation, objectif chiffré<br/>état des lieux"] --> J2["Jour 2<br/>observation au gemba<br/>chronométrage"]
    J2 --> J3["Jour 3<br/>analyse 5 pourquoi<br/>idées, choix"]
    J3 --> J4["Jour 4<br/>essais sur la machine<br/>mesures"]
    J4 --> J5["Jour 5<br/>standard écrit<br/>présentation à la direction"]
```

Le jour 5 se termine par une présentation faite par les opérateurs eux-mêmes à la direction. C'est le garde-fou contre le « kaizen de bureau », écrit par les méthodes seuls, loin du poste.

::: facile
Un **chantier kaizen** dure 1 semaine.
Une petite équipe mixte y travaille.
Elle observe, essaie et mesure.
Le 5e jour, les opérateurs présentent le résultat à la direction.
:::

## Le SMED : l'exemple emblématique

Le **SMED** (*Single Minute Exchange of Die*, S. Shingo, 1985) vise un changement de série en moins de 10 minutes, un nombre de minutes à un seul chiffre. Il distingue deux sortes d'opérations :

- les **opérations internes** : elles exigent l'arrêt de la machine (débridage de l'ancien outillage, montage du nouveau) ;
- les **opérations externes** : elles se font machine en marche (préparer les pièces, apporter l'outillage).

La méthode avance en trois temps (dessin 3) :

1. **Séparer** : sortir de l'arrêt les opérations déjà externes. Sur l'atelier de montage, l'outillage et les premières pièces étaient cherchés **pendant** l'arrêt : 13 minutes sorties de l'arrêt sans un euro investi.
2. **Convertir** : transformer des opérations internes en externes, par exemple un préréglage hors machine sur un gabarit.
3. **Simplifier** : raccourcir les opérations internes qui restent, par exemple des attaches rapides au lieu de vis.

![Dessin 3 : décomposition SMED du changement de série ; avant, 32 minutes internes et 13 minutes externes faites machine arrêtée, soit 45 minutes ; après, 12 minutes internes, 28 minutes faites machine en marche et 5 minutes supprimées](img/kaizen-smed.svg)

**Sur le schéma.**

- **Barre du haut.** 32 minutes internes et 13 minutes externes mal placées : la machine reste arrêtée $32 + 13 = 45$ min.
- **Barre du bas.** 12 minutes internes ; $13 + 6 + 6 + 3 = 28$ min passent machine en marche ; 5 minutes disparaissent grâce aux attaches rapides.
- **Interprétation.** Le temps de changement n'est pas une fatalité technique : c'est une somme d'habitudes, que l'on défait minute par minute.

La mesure avant et après le prouve ; la carte de contrôle montre en plus que le gain **tient** dans le temps, ce qui est la vraie difficulté (dessin 4).

::: facile
On change d'outil sur une machine.
Pendant ce temps, la machine est arrêtée.
On prépare le plus de choses possible avant l'arrêt.
On rend le reste plus rapide.
Le changement d'outil devient beaucoup plus court.
:::

# Les règles et les indicateurs

## Le standard écrit : la mémoire du pas

Un **standard** décrit le meilleur moyen connu **aujourd'hui** : les étapes, les temps attendus, les points de contrôle. Il a trois usages :

- former un nouvel arrivant ;
- détecter une dérive, quand le temps réel s'écarte du standard ;
- servir de point de départ au prochain kaizen.

Un standard non daté n'est pas un standard. Un standard qui n'a pas été révisé depuis plus d'un an n'est plus vivant.

Sur l'atelier de montage, le standard écrit après le chantier annonce 12 minutes. La carte de contrôle des changements suivants dit, mesure par mesure, si ce standard est tenu ou s'il se dégrade déjà (dessin 4).

## La carte de contrôle : vérifier que le gain tient

Une **carte de contrôle** porte les mesures successives d'un processus, avec sa moyenne et ses deux **limites de contrôle**. Tant que les points restent entre les limites, sans tendance, le processus est dit **stable** (ou maîtrisé).

On mesure la dispersion par l'**écart type** des $n$ mesures $x_1, \dots, x_n$, de moyenne $\bar{x}$ :

$$\sigma = \sqrt{\frac{1}{n}\sum_{i=1}^{n} (x_i - \bar{x})^2}$$

Les limites de contrôle se placent à trois écarts types de part et d'autre de la moyenne :

$$\text{LCI} = \bar{x} - 3\sigma \qquad \text{LCS} = \bar{x} + 3\sigma$$

**Ce que cela représente.**

- **Données.** Avant chantier, 10 changements : $\bar{x} = 45{,}7$ min et $\sigma \approx 1{,}8$ min. Après chantier : $\bar{x} = 12{,}0$ min et $\sigma \approx 0{,}63$ min.
- **Méthode.** Avant : $3\sigma \approx 3 \times 1{,}79 \approx 5{,}4$ min. Après : $3\sigma \approx 3 \times 0{,}632 \approx 1{,}9$ min.
- **Résultat.** Avant, les limites valent $45{,}7 - 5{,}4 = 40{,}3$ et $45{,}7 + 5{,}4 = 51{,}1$ min ; après, $12{,}0 - 1{,}9 = 10{,}1$ et $12{,}0 + 1{,}9 = 13{,}9$ min.
- **Interprétation.** Le processus a changé de niveau et s'est resserré : c'est le « Check » du PDCA, chiffré.

Le détail de ces deux écarts types est dans l'exemple travaillé.

## Les 5 pourquoi : remonter à la cause, pas au coupable

Un essai de série rate son réglage : 6 minutes perdues. L'équipe pose cinq fois la question « pourquoi ? » :

1. Pourquoi le réglage a-t-il raté ? Le gabarit était mal posé.
2. Pourquoi ? Le repère était masqué par des copeaux.
3. Pourquoi ? Il n'y a pas de soufflette au poste.
4. Pourquoi ? Le matériel de nettoyage est en dotation commune, au fond de l'atelier.
5. Pourquoi ? Personne n'a jamais listé le matériel d'un poste dans le standard.

La contre-mesure est un standard de poste avec la liste de son outillage, et non la consigne « faire attention au réglage ».

La chaîne s'arrête quand la contre-mesure porte sur **l'organisation ou le matériel**, jamais sur l'attention humaine : « faire attention » n'est pas un standard.

## Le takt time : la cadence imposée par le client

Le cours [Lean](lean.md) a défini le **takt time** ; le kaizen le reprend comme cible de chaque pas d'amélioration :

$$\text{Takt} = \frac{\text{temps disponible}}{\text{demande client}}$$

**Ce que cela représente.**

- **Données.** Une ligne dispose de 440 minutes par jour ; le client demande 800 pièces par jour.
- **Méthode.** On convertit en secondes : $440 \times 60 = 26\,400$ s, puis $\text{Takt} = \dfrac{26\,400}{800}$.
- **Résultat.** $\text{Takt} = 33$ s par pièce.
- **Interprétation.** Tout poste dont le temps de cycle dépasse 33 s est candidat au prochain chantier.

Le changement de série se traite à part, car il ne revient pas à chaque pièce. Mais il réduit le temps réellement disponible : c'est ainsi que le SMED augmente la capacité sans machine neuve.

## Tableau des symboles et termes

| Terme | Signification | Exemple de terrain |
|---|---|---|
| PDCA | Planifier, Faire, Vérifier, Agir | Boucle du chantier SMED |
| Gemba | Le lieu réel du travail | Observation au poste le jour 2 |
| Muda | Gaspillage : ce que le client ne paie pas | Recherche d'outillage machine arrêtée |
| Interne / externe | Opération machine arrêtée / en marche | 32 min internes avant chantier |
| Standard | Meilleur moyen connu, écrit et daté | 12 min affichées au poste |
| $\bar{x} \pm 3\sigma$ | Limites de contrôle du processus | Après chantier : 10,1 à 13,9 min |
| Takt | Cadence imposée par la demande | 33 s par pièce |

## Approfondissement : la carte aux valeurs individuelles de la norme

Pour des mesures prises une à une, la norme ISO 7870-2:2023 (cartes de Shewhart) n'estime pas $\sigma$ par l'écart type, mais par la moyenne $\overline{MR}$ des **étendues mobiles** $MR_i = |x_i - x_{i-1}|$ :

$$\hat{\sigma} = \frac{\overline{MR}}{1{,}128}$$

**Ce que cela représente.**

- **Données.** Avant chantier, les 9 étendues mobiles valent 5, 2, 2, 3, 2, 4, 5, 2 et 1 min.
- **Méthode.** $\overline{MR} = \dfrac{26}{9} \approx 2{,}89$ min, donc $\hat{\sigma} = \dfrac{2{,}89}{1{,}128} \approx 2{,}56$ min.
- **Résultat.** Limites : $45{,}7 - 3 \times 2{,}56 \approx 38{,}0$ et $45{,}7 + 3 \times 2{,}56 \approx 53{,}4$ min ; après chantier, $\hat{\sigma} \approx 0{,}79$ et les limites valent 9,6 et 14,4 min.
- **Interprétation.** Les limites s'élargissent un peu, mais la conclusion ne change pas : aucun point hors limites, deux processus distincts.

```python run
before = [43, 48, 46, 44, 47, 45, 49, 44, 46, 45]
after = [12, 13, 12, 11, 12, 13, 12, 12, 11, 12]
D2 = 1.128  # constante d2 pour des étendues mobiles de 2 mesures

def moving_range_limits(series):
    mean = sum(series) / len(series)
    ranges = [abs(series[i] - series[i - 1]) for i in range(1, len(series))]
    mean_range = sum(ranges) / len(ranges)
    sigma_hat = mean_range / D2
    return mean_range, sigma_hat, mean - 3 * sigma_hat, mean + 3 * sigma_hat

for name, series in (("avant", before), ("après", after)):
    mean_range, sigma_hat, low, high = moving_range_limits(series)
    print(f"{name} : MR moyen {mean_range:.2f} min, sigma estimé {sigma_hat:.2f} min, "
          f"limites {low:.1f} à {high:.1f} min")
```

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean<br/>voir la valeur<br/>repérer les gaspillages"] --> K["Kaizen<br/>faire le premier pas<br/>puis tous les suivants"]
    K --> SS["Lean Six Sigma<br/>les pas qui demandent<br/>des statistiques"]
    K --> C["CMMI<br/>la même discipline<br/>à l'échelle d'un service"]
```

Le kaizen exécute le diagnostic. [Lean](lean.md) apprend à voir le gaspillage ; ici, le chantier l'a mesuré : 33 minutes de trop par changement, près de 7 % du temps d'ouverture. Le chantier kaizen le transforme en 12 minutes standardisées, mesurées et tenues.

Les deux forment un seul mouvement : sans carte, le kaizen tape au hasard ; sans kaizen, la carte reste affichée au mur.

Certains pas demandent plus qu'une semaine de chantier : une variabilité à comprendre, une cause à prouver. Le kaizen passe alors la main à [Lean Six Sigma](lean-six-sigma.md) et à sa démarche DMAIC (Define, Measure, Analyze, Improve, Control).

Quand la discipline « standardiser, mesurer, améliorer » quitte l'atelier pour régler la façon dont toute une organisation gère ses processus, elle prend un autre nom : [CMMI](cmmi.md).

# Exemple travaillé

**Le cas** : un atelier de montage change de série en 45 minutes environ, deux fois par jour. Un chantier kaizen de 5 jours affiche un objectif unique : **12 minutes**.

**Étape 1 — Mesurer avant (jour 2).** L'équipe chronomètre 10 changements : 43, 48, 46, 44, 47, 45, 49, 44, 46 et 45 minutes.

:::: calcul Moyenne et écart type avant chantier

- [3] La moyenne est la somme des mesures divisée par leur nombre :

  $$\bar{x} = \frac{43 + 48 + 46 + 44 + 47 + 45 + 49 + 44 + 46 + 45}{10}$$

- [4] La somme vaut 457 ; on divise par $n = 10$.

- [2] Moyenne :

  $$\bar{x} = \frac{457}{10} = 45{,}7$$

- [3] Les écarts à la moyenne $x_i - \bar{x}$ valent $-2{,}7$ ; $2{,}3$ ; $0{,}3$ ; $-1{,}7$ ; $1{,}3$ ; $-0{,}7$ ; $3{,}3$ ; $-1{,}7$ ; $0{,}3$ ; $-0{,}7$.

- [4] Leurs carrés valent 7,29 ; 5,29 ; 0,09 ; 2,89 ; 1,69 ; 0,49 ; 10,89 ; 2,89 ; 0,09 ; 0,49, de somme 32,1.

- [2] On divise par $n = 10$, puis on prend la racine carrée :

  $$\sigma = \sqrt{\frac{32{,}1}{10}} = \sqrt{3{,}21}$$

- [1] Résultat :

  $$\sigma \approx 1{,}79 \approx 1{,}8 \text{ min}$$

::::

Les limites de contrôle valent $45{,}7 - 3 \times 1{,}79 \approx 40{,}3$ et $45{,}7 + 3 \times 1{,}79 \approx 51{,}1$ min. Aucune mesure n'en sort : le processus est stable. Le gain devra donc venir d'un changement de méthode, pas d'un « effort ».

**Étape 2 — Séparer interne et externe (jour 3).** Le chronométrage poste par poste donne deux groupes :

- 32 minutes d'opérations internes : débridage 9, montage de l'outillage 14, réglages 6, essais 3 ;
- 13 minutes d'opérations externes faites machine arrêtée : recherche de l'outillage 8, préparation des pièces 5.

La somme $32 + 13 = 45$ min est cohérente avec la moyenne mesurée de 45,7 min.

**Étape 3 — Convertir et simplifier (jour 4).** Les contre-mesures, une par ligne :

- **Séparer.** Le régleur prépare l'outillage et les premières pièces machine en marche : 13 min sortent de l'arrêt.
- **Simplifier.** Des attaches rapides sur les 4 points de bridage : débridage de 9 à 4 min.
- **Convertir.** Un préréglage hors machine sur gabarit : montage de 14 à 8 min, réglages de 6 à 0 min.
- **Convertir.** Un gabarit de contrôle hors machine : essais de 3 à 0 min.

Le temps interne prévu vaut $4 + 8 + 0 + 0 = 12$ min.

**Étape 4 — Vérifier après (jours 4 et 5).** L'équipe chronomètre 10 changements suivant le nouveau standard : 12, 13, 12, 11, 12, 13, 12, 12, 11 et 12 minutes.

:::: calcul Moyenne et écart type après chantier

- [3] La somme des 10 mesures vaut 120 ; la moyenne est $\bar{x} = \dfrac{120}{10} = 12{,}0$.

- [3] Les écarts à la moyenne valent $0$, $+1$ ou $-1$ : quatre mesures s'écartent d'une minute, les six autres sont à 12.

- [4] Chaque écart de $\pm 1$ a pour carré 1, chaque écart nul a pour carré 0 : la somme des carrés vaut $4 \times 1 + 6 \times 0 = 4$.

- [2] On divise par $n = 10$, puis on prend la racine carrée :

  $$\sigma = \sqrt{\frac{4}{10}} = \sqrt{0{,}4}$$

- [1] Résultat :

  $$\sigma \approx 0{,}632 \approx 0{,}63 \text{ min}$$

::::

Les limites valent $12{,}0 - 3 \times 0{,}632 \approx 10{,}1$ et $12{,}0 + 3 \times 0{,}632 \approx 13{,}9$ min. Aucun point hors limites, aucune dérive au fil des 10 mesures : le standard tient.

![Dessin 4 : carte de contrôle des temps de changement ; 10 points avant chantier autour de 45,7 minutes, limites 40,3 et 51,1 ; 10 points après chantier autour de 12,0 minutes, limites 10,1 et 13,9 ; aucun point hors limites](img/kaizen-carte-controle.svg)

**Sur le graphe.**

- **Points rouges.** Les 10 changements avant chantier, entre 43 et 49 min, dans la bande de 40,3 à 51,1 min.
- **Points verts.** Les 10 changements après chantier, entre 11 et 13 min, dans la bande de 10,1 à 13,9 min.
- **Largeur des bandes.** Elle passe de $\pm 5{,}4$ à $\pm 1{,}9$ min : le nouveau processus est plus rapide et **plus prévisible**.
- **Interprétation.** Le pire changement d'après (13 min) reste très loin du meilleur d'avant (43 min) : deux processus distincts, pas un coup de chance.

**Ce que cela représente.**

- **Données.** Moyennes 45,7 et 12,0 min, 2 changements par jour, temps d'ouverture 960 min.
- **Méthode.** Gain par changement : $45{,}7 - 12{,}0 = 33{,}7$ min ; gain par jour : $2 \times 33{,}7 = 67{,}4$ min.
- **Résultat.** $\dfrac{67{,}4}{960} \approx 7{,}0\ \%$ du temps d'ouverture récupéré.
- **Interprétation.** On retrouve l'ordre de grandeur annoncé en tête de cours, près de 7 %.

La carte de contrôle, recalculée pas à pas :

```python run
import math

before = [43, 48, 46, 44, 47, 45, 49, 44, 46, 45]
after = [12, 13, 12, 11, 12, 13, 12, 12, 11, 12]
CHANGES_PER_DAY = 2
OPENING_TIME = 2 * 8 * 60  # deux équipes de 8 h, en minutes

def control_chart(series, name):
    mean = sum(series) / len(series)
    variance = sum((x - mean) ** 2 for x in series) / len(series)
    sigma = math.sqrt(variance)
    low = mean - 3 * sigma
    high = mean + 3 * sigma
    outside = [x for x in series if x < low or x > high]
    print(f"{name} : moyenne {mean:.1f} min, sigma {sigma:.2f} min, limites {low:.1f} à {high:.1f} min")
    print(f"  points hors limites : {len(outside)}")
    return mean

mean_before = control_chart(before, "Avant chantier")
mean_after = control_chart(after, "Après chantier")
gain = mean_before - mean_after
daily_gain = CHANGES_PER_DAY * gain
print(f"Gain par changement : {gain:.1f} min")
print(f"Gain par jour : {daily_gain:.1f} min, soit {daily_gain / OPENING_TIME:.1%} du temps d'ouverture")
```

Le programme retrouve les valeurs du texte : deux processus stables, l'un remplaçant l'autre. C'est la signature d'une amélioration vraie, et non d'un coup de chance.

Il reste un pas : 12 minutes, ce n'est pas encore le « single minute » du SMED, moins de 10 minutes. Le standard d'aujourd'hui sera le point de départ du prochain chantier.

# Pièges classiques

> **Piège classique** : le kaizen fait au bureau. Les méthodes écrivent la nouvelle gamme loin du poste et la transmettent au chef d'atelier : le chantier de 5 jours devient une note de service.
>
> Contre-exemple : le temps de changement passe de 45,7 à 42 minutes pendant quelques semaines, parce que l'atelier se sait observé (effet Hawthorne), puis il remonte.
>
> Détection : qui a chronométré le jour 2 et présenté le jour 5 ? Si ce n'est pas un opérateur, ce n'était pas un chantier kaizen.

> **Piège n°2** : standardiser sans mesurer la tenue. Le standard est affiché le jour 5, puis plus personne ne chronomètre ; trois mois plus tard, le changement est revenu à 30 minutes.
>
> Contre-exemple : le temps après chantier monte de 12,0 à 12,4 puis 13,1 min. C'est encore sous la limite de 13,9 min, mais la pente se voit sur la carte.
>
> Détection : un point par changement sur la carte de contrôle, affichée au poste.

> **Piège n°3** : chasser plusieurs gaspillages à la fois. L'équipe déploie 15 contre-mesures en même temps, et le jour 5 ne peut plus dire **ce qui a produit le gain**. Règle : un chantier, un objectif chiffré unique.
>
> Détection : la présentation nomme-t-elle la contre-mesure de chaque minute ? Ici, $13 + 5 + 6 + 6 + 3 = 33$ min attribuées, et $45 - 33 = 12$ min.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle étape du PDCA ?

**Difficulté : 1/5**

Une équipe veut réduire les erreurs d'étiquetage des cartons. Voici ses actions, dans le désordre :

- **a.** Elle essaie un support d'étiquettes incliné sur un seul poste, pendant un jour.
- **b.** Elle compte les erreurs de la semaine : 18 pour 900 cartons.
- **c.** Elle écrit la nouvelle façon de faire, la date et l'affiche aux quatre postes.
- **d.** Elle compare le poste d'essai aux autres : 1 erreur sur 180 cartons.
- **e.** Elle suppose que l'opérateur lit mal l'étiquette posée à plat.
- **f.** Elle forme les équipes du matin et du soir.

Donner l'étape de chaque action, puis l'ordre.

**Solution**

| Étape | Actions |
|---|---|
| Planifier | b, puis e |
| Faire | a |
| Vérifier | d |
| Agir | c, puis f |

Le taux d'erreur passe de $18/900 = 2$ % à $1/180 \approx 0{,}6$ % sur le poste d'essai.

**À retenir.** Une journée d'essai reste une petite mesure. L'équipe étend la solution, mais elle continue à compter les erreurs sur les quatre postes.

## Exercice 2 — Calculer un takt time et repérer la surcharge

**Difficulté : 2/5**

Une ligne de montage de bouchons dispose de 440 minutes par jour ; la demande client est de 800 pièces par jour. Les stations 1, 2 et 3 ont des temps de cycle de 31, 32 et 35 secondes.

1. Calculer le takt time en secondes.
2. Comparer au temps de cycle de chaque station.
3. Chiffrer le déficit journalier et proposer le pas de kaizen prioritaire.

**Solution**

1. $\text{Takt} = \dfrac{440 \times 60}{800} = \dfrac{26\,400}{800} = 33$ s par pièce.

2. Les stations 1 et 2 tiennent la cadence (31 et 32 s). La station 3 est en **surcharge** de $35 - 33 = 2$ s par pièce : la ligne ne tiendra pas la demande, quelle que soit la motivation de l'opérateur.

3. Il manque $800 \times 2 = 1\,600$ s, soit environ 26,7 min par jour. Le pas prioritaire : enlever 2 s à la station 3 (un geste, un emplacement d'outil), et non acheter une machine (dessin 5).

::: demonstration

**Données.** Temps disponible 440 min par jour, demande 800 pièces par jour, temps de cycle de la station 3 : 35 s.

**On cherche.** Le takt time, la surcharge de la station 3 et le déficit de temps par jour.

**Raisonnement.** Démonstration directe : on applique la définition du takt time, puis on compare.

On note $T_d$ le temps disponible, $d$ la demande et $c$ le temps de cycle de la station. Le takt, la surcharge $s$ par pièce et le déficit $F$ par jour valent :

$$\text{Takt} = \frac{T_d}{d} \qquad s = c - \text{Takt} \qquad F = d \times s$$

On remplace, avec $440 \times 60 = 26\,400$ s :

$$\text{Takt} = \frac{26\,400}{800} = 33\ \text{s} \qquad s = 35 - 33 = 2\ \text{s}$$

Sur une journée, la surcharge se répète 800 fois :

$$F = 800 \times 2 = 1\,600\ \text{s} \approx 26{,}7\ \text{min}$$

**Conclusion.** Le takt time vaut 33 s ; la station 3 dépasse de 2 s par pièce, soit environ 26,7 min de déficit par jour.

:::

```python run
AVAILABLE_MINUTES = 440
DEMAND = 800
cycle_times = {"station 1": 31, "station 2": 32, "station 3": 35}

takt = AVAILABLE_MINUTES * 60 / DEMAND
print(f"takt time : {takt:.0f} s par pièce")
for station, cycle in cycle_times.items():
    overload = cycle - takt
    status = "surcharge" if overload > 0 else "tient la cadence"
    print(f"{station} : {cycle} s, écart {overload:+.0f} s ({status})")
deficit_seconds = (cycle_times["station 3"] - takt) * DEMAND
print(f"déficit : {deficit_seconds:.0f} s, soit {deficit_seconds / 60:.1f} min par jour")
```

![Dessin 5 : takt time de l'exercice 2 ; 440 minutes pour 800 pièces donnent 33 secondes ; les stations 1 et 2 à 31 et 32 secondes restent sous la ligne, la station 3 à 35 secondes la dépasse de 2 secondes, soit 26,7 minutes de déficit par jour](img/kaizen-ex1-takt.svg)

**Sur le graphe.**

- **Ligne rouge.** Le takt, à 33 s ; l'axe vertical commence à 25 s.
- **Barres bleues.** Les stations 1 et 2, à 31 et 32 s, restent sous la ligne.
- **Barre orange.** La station 3, à 35 s, la dépasse de $35 - 33 = 2$ s.
- **Interprétation.** La station 3, et elle seule, limite le débit de la ligne : c'est là que porte le prochain chantier.

## Exercice 3 — Séparer interne et externe

**Difficulté : 2/5**

Un changement de série sur presse dure 38 minutes : débridage 8, recherche de l'outillage 6, montage de l'outillage 12, réglage 7, essais 5. L'outillage peut être cherché et préparé pendant que la presse finit la série en cours.

1. Classer les opérations en internes et externes.
2. Calculer le nouveau temps d'arrêt, sans investir.
3. Calculer les pièces récupérées si la presse produit 1 pièce par minute et change de série 2 fois par jour.

**Solution**

1. Internes, car elles exigent la presse arrêtée : débridage 8, montage 12, réglage 7 et essais 5 min, soit 32 min. Externe : la recherche de l'outillage, 6 min, faisable pendant la série en cours.

2. Le nouveau temps d'arrêt vaut $38 - 6 = 32$ min. Aller plus loin demande des attaches rapides ou un préréglage hors presse : ce sera le chantier suivant.

3. 6 minutes d'arrêt en moins, à 1 pièce par minute, donnent **6 pièces par changement**, soit 12 pièces par jour.

::: demonstration

**Données.** Opérations : débridage 8, recherche 6, montage 12, réglage 7, essais 5 min ; seule la recherche peut se faire presse en marche ; cadence 1 pièce par minute ; 2 changements par jour.

**On cherche.** Le temps d'arrêt après séparation et les pièces récupérées par jour.

**Raisonnement.** Démonstration directe : on additionne les opérations internes, puis on convertit le gain en pièces.

On note $I$ la somme des opérations internes, $E$ celle des opérations externes faites à l'arrêt, $v$ la cadence et $n$ le nombre de changements par jour. Avant, l'arrêt dure $I + E$. Après séparation, il dure $I$. Le gain et les pièces récupérées valent :

$$(I + E) - I = E \qquad P = E \times v \times n$$

On remplace :

$$I = 8 + 12 + 7 + 5 = 32\ \text{min} \qquad E = 6\ \text{min}$$

On vérifie que $32 + 6 = 38$ : rien ne s'est perdu. Les pièces récupérées par jour valent :

$$P = 6 \times 1 \times 2 = 12$$

**Conclusion.** Le changement passe de 38 à 32 min d'arrêt : 6 pièces récupérées par changement, 12 par jour.

:::

```python run
operations = {"débridage": 8, "recherche outillage": 6, "montage": 12, "réglage": 7, "essais": 5}
external = {"recherche outillage"}
PIECES_PER_MINUTE = 1
CHANGES_PER_DAY = 2

total = sum(operations.values())
internal_time = sum(t for name, t in operations.items() if name not in external)
saved = total - internal_time
print(f"avant : {total} min d'arrêt ; après séparation : {internal_time} min")
print(f"pièces récupérées : {saved * PIECES_PER_MINUTE} par changement, "
      f"{saved * PIECES_PER_MINUTE * CHANGES_PER_DAY} par jour")
```

![Dessin 6 : décomposition de l'exercice 3 ; barre de 38 minutes séparée en 32 minutes internes et 6 minutes externes, qui passent machine en marche ; le temps d'arrêt tombe à 32 minutes sans investissement](img/kaizen-ex2-sm.svg)

**Sur le graphe.**

- **Barre du haut.** 32 min internes (rouge) et 6 min de recherche faites presse arrêtée (gris).
- **Barre du bas.** Les 6 min passent en zone verte, presse en marche : l'arrêt dure 32 min.
- **Interprétation.** $32 + 6 = 38$ : le travail ne change pas, seule sa place change. C'est le premier temps du SMED, avant toute conversion.

## Exercice 4 — Réparer une chaîne de pourquoi

**Difficulté : 3/5**

Un chariot a heurté un rayonnage. Le responsable a écrit :

1. Pourquoi le choc ? Le cariste n'a pas vu le poteau.
2. Pourquoi ? Il roulait trop vite.
3. Pourquoi ? Il était en retard.
4. Pourquoi ? Il ne s'organise pas bien.
5. Contre-mesure : lui rappeler de faire attention.

On relève aussi trois faits sur le terrain. Le poteau n'est ni peint ni protégé. Les trois quarts des chocs de l'année ont eu lieu entre 16 h et 17 h. À cette heure, quatre camions arrivent ensemble.

1. Quels maillons parlent d'une personne et non du travail ?
2. Réécrire la chaîne à partir des faits.
3. Proposer deux contre-mesures, et dire comment on saura qu'elles marchent.

**Solution**

1. Les maillons 4 et 5. « Il ne s'organise pas bien » est un jugement, pas un fait. La contre-mesure demande de l'attention : rien ne change sur le terrain.

2. Une chaîne possible, où chaque réponse se vérifie :

   - Pourquoi le choc ? Le poteau se voit mal et n'est pas protégé, et le cariste allait vite.
   - Pourquoi allait-il vite ? Quatre camions attendaient à 16 h.
   - Pourquoi quatre à la fois ? Les transporteurs choisissent leur heure d'arrivée.
   - Pourquoi ? Personne ne leur donne de créneau de livraison.

3. Peindre et protéger les poteaux cette semaine. Donner ensuite un créneau à chaque transporteur. On suit deux nombres : les chocs par mois et le nombre de camions présents à 16 h.

**À retenir.** On relit la chaîne à l'envers, avec « donc ». « Pas de créneau, donc quatre camions ensemble, donc le cariste se presse » : la phrase tient. Si elle ne tient pas, il manque un maillon.

## Exercice 5 — Le gain tient-il toujours ?

**Difficulté : 4/5**

Trois semaines après le chantier, l'équipe chronomètre encore. Le processus de référence a pour moyenne 12,0 min et pour limites 10,1 et 13,9 min. Les onze derniers changements durent :

12 · 11 · 12 · 13 · 13 · 13 · 13 · 13 · 13 · 13 · 14 minutes.

1. Un point sort-il des limites ? Lequel ?
2. Une autre règle signale une dérive : sept points de suite du même côté de la moyenne. À quel changement sonne-t-elle ?
3. Faut-il recalculer les limites avec ces onze valeurs ?
4. Que fait l'équipe ?

**Solution**

1. Oui, le onzième : 14 dépasse 13,9 min.

2. Les valeurs de 13 min commencent au quatrième changement. Le septième point de suite est le **dixième** changement. La règle sonne donc un changement plus tôt, alors qu'aucun point n'est encore sorti.

3. Non. Les limites décrivent le processus quand il allait bien. Les recalculer avec la dérive rendrait la dérive normale.

4. Elle va voir sur place, au gemba. Les attaches rapides, par exemple, peuvent être usées. Elle corrige la cause, puis vérifie que les points reviennent autour de 12 min.

![Exercice 5 : onze changements ; les points montent à 13 minutes à partir du quatrième, la règle des sept points sonne au dixième et la limite de 13,9 est franchie au onzième](img/kaizen-ex-derive.svg)

**Sur le graphe.**

- **Points orange.** Sept valeurs de suite au-dessus de la moyenne : le hasard seul le fait rarement.
- **Point rouge.** Le premier hors limite, un changement plus tard.
- **Interprétation.** La série compte autant que chaque point. Une carte se regarde, elle ne se résume pas au dernier nombre. Le cours [MSP et capabilité](../../mathematiques/fil-4-statistiques/msp-capabilite.md) explique ces règles.

## Exercice 6 — Produire plus ou stocker moins ?

**Difficulté : 4/5**

Une ligne fabrique 8 références. Chacune se vend à 100 pièces par jour. Elle changeait de série 2 fois par jour, à 45 min le changement. Après le SMED, un changement dure 12 min.

On fabrique les références à tour de rôle. Un lot couvre la demande jusqu'au prochain passage. Le stock moyen d'une référence vaut environ un demi-lot.

1. Avec $n$ changements par jour, tous les combien une référence revient-elle ? En déduire la taille du lot $q$ et le stock moyen total $S$.
2. Calculer le stock pour $n = 2$, 4 et 7, et le temps passé à changer avec 12 min.
3. Avant le SMED, on passait 90 min par jour à changer. Combien de changements peut-on faire dans le même temps ?
4. Le client ne demande pas plus de pièces. Que faire du gain ?

**Solution**

1. Une référence revient tous les $8/n$ jours. Le lot vaut $q = 100 \times 8/n = 800/n$. Pour 8 références :

   $$S = 8 \times \frac{q}{2} = \frac{3\,200}{n}$$

2. Les trois choix donnent :

   | Changements par jour | Lot | Stock moyen | Temps de changement |
   |---|---|---|---|
   | 2 | 400 | 1 600 pièces | 24 min |
   | 4 | 200 | 800 pièces | 48 min |
   | 7 | 114 | 457 pièces | 84 min |

3. $90/12 = 7{,}5$ : on peut faire 7 changements.

4. Produire 66 min de plus ne sert à rien, puisque personne n'achète ces pièces. L'équipe change donc plus souvent. Avec 4 changements, elle divise le stock par deux. Elle garde encore $90 - 48 = 42$ min par jour pour l'entretien et les essais.

![Exercice 6 : le stock moyen baisse quand on change plus souvent, 1 600 pièces pour 2 changements par jour, 800 pour 4, 457 pour 7](img/kaizen-ex-stock.svg)

**Sur le graphe.**

- **Courbe.** Elle descend vite, puis s'aplatit : les premiers changements ajoutés rapportent le plus.
- **Trois points.** Les trois choix calculés, avec leur temps de changement.
- **Interprétation.** Le SMED permet de produire plus, et il rend aussi les petits lots possibles. Le [lot de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md) donne le meilleur compromis quand on connaît les coûts.

## Exercice 7 — Prioriser les pas suivants (exercice pivot : décision)

**Difficulté : 5/5**

Après le chantier SMED, l'équipe remonte trois problèmes ; une heure d'arrêt de la ligne coûte 45 €, et un mois compte 20 jours de production.

- **A** : un changement de gabarit sans gabarit de contrôle fait perdre 4 min par série, à 2 séries par jour ; correctif facile, 1 jour-homme (JH).
- **B** : une panne d'alimentation des pièces arrête la ligne 8 min, une fois par semaine ; cause inconnue, étude estimée à 2 JH, sans garantie.
- **C** : un défaut d'alignement rejette 1 pièce sur 200, à 3 € la pièce, sur 4 000 pièces par jour ; cause localisée, correction en 3 JH.

L'équipe dispose de 5 JH de méthodes sur le mois. Dans quel ordre lancer les pas de kaizen (dessin 7) ?

1. Chiffrer le coût mensuel de chaque problème.
2. Rapporter chaque coût aux jours-homme de résolution.
3. Décider l'ordre et justifier ce qu'on ne fait pas ce mois-ci.

**Rappel.** [Portefeuille de projets](../fil-4-pilotage/portefeuille.md) : quand la capacité manque, on classe les candidats par gain rapporté à l'effort.

**Solution**

1. A : 160 min par mois, soit 120 € ; B : 32 min par mois, soit 24 € ; C : 400 pièces rebutées par mois, soit 1 200 €.

2. Gain mensuel par jour-homme : C, $1\,200 / 3 = 400$ € ; A, $120 / 1 = 120$ € ; B, $24 / 2 = 12$ €, et encore sans garantie.

3. **C d'abord**, puis **A**. **B reste en observation** : un compteur d'arrêts (1 h de travail) fabrique les données d'un futur chantier. Tout traiter demanderait $3 + 1 + 2 = 6$ JH pour 5 disponibles : même l'amélioration continue arbitre une capacité rare, comme le [portefeuille de projets](../fil-4-pilotage/portefeuille.md).

::: demonstration

**Données.** Un arrêt coûte 45 € par heure. Un mois compte 20 jours, soit 4 semaines. La capacité est de 5 JH.

- **A.** 4 min par série, 2 séries par jour, 1 JH.
- **B.** 8 min par semaine, 2 JH.
- **C.** 4 000 pièces par jour, 1 rebut sur 200, 3 € la pièce, 3 JH.

**On cherche.** Le coût mensuel de chaque problème, son rapport aux jours-homme, et un plan qui tient dans 5 JH.

**Raisonnement.** Raisonnement par disjonction de cas : on chiffre chaque problème séparément, puis on compare.

Pour les arrêts, on note $m$ les minutes perdues par mois et $h$ le coût d'une heure. Pour les rebuts, on note $N$ les pièces du mois, $r$ la part rebutée et $p$ le prix d'une pièce. L'effort s'écrit $e$. Un arrêt, des rebuts et une priorité se chiffrent ainsi :

$$C_{\text{arrêt}} = \frac{m}{60} \times h \qquad C_{\text{rebuts}} = N \times r \times p \qquad \text{priorité} = \frac{C}{e}$$

Cas A : $m = 4 \times 2 \times 20 = 160$ min. Cas B : $m = 8 \times 4 = 32$ min. Leurs coûts valent :

$$\frac{160}{60} \times 45 = 120\ \text{€} \qquad \frac{32}{60} \times 45 = 24\ \text{€}$$

Cas C : on fabrique $4\,000 \times 20 = 80\,000$ pièces par mois.

$$80\,000 \times \frac{1}{200} \times 3 = 1\,200\ \text{€}$$

On divise chaque coût par son effort : C donne $1\,200/3 = 400$, A donne $120/1 = 120$ et B donne $24/2 = 12$. L'ordre est donc C, A, B.

Tout traiter demanderait $3 + 1 + 2 = 6$ JH, plus que les 5 disponibles. Le compteur de B prend 1 h, soit environ 0,14 JH pour une journée de 7 h. Le plan retenu demande :

$$3 + 1 + 0{,}14 = 4{,}14\ \text{JH}$$

**Conclusion.** C (1 200 € par mois, 400 € par JH) passe en premier, puis A (120 € par mois). B (24 € par mois) reste en observation. Le plan tient en 4,14 JH sur 5.

:::

```python run
COST_PER_HOUR = 45
DAYS_PER_MONTH = 20
WEEKS_PER_MONTH = 4
CAPACITY = 5
HOURS_PER_DAY = 7

monthly_cost = {
    "A": 4 * 2 * DAYS_PER_MONTH / 60 * COST_PER_HOUR,
    "B": 8 * WEEKS_PER_MONTH / 60 * COST_PER_HOUR,
    "C": 4000 * DAYS_PER_MONTH / 200 * 3,
}
effort = {"A": 1, "B": 2, "C": 3}
ranking = sorted(monthly_cost, key=lambda p: monthly_cost[p] / effort[p], reverse=True)
for problem in ranking:
    ratio = monthly_cost[problem] / effort[problem]
    print(f"{problem} : {monthly_cost[problem]:.0f} € par mois, {ratio:.0f} € par JH")
print(f"tout traiter : {sum(effort.values())} JH pour {CAPACITY} disponibles")
plan = effort["C"] + effort["A"] + 1 / HOURS_PER_DAY
print(f"plan C, A, compteur B : {plan:.2f} JH")
```

![Dessin 7 : matrice de décision de l'exercice 7 ; C en haut (1 200 euros par mois, 3 JH) lancé en premier, A (120 euros par mois, 1 JH) ensuite, B (24 euros par mois, 2 JH, cause inconnue) mis en observation](img/kaizen-ex3-matrice.svg)

**Sur le graphe.**

- **Point C.** Seul au-dessus du seuil de lancement de 500 € par mois : 1 200 € pour 3 JH.
- **Point A.** 120 € pour 1 JH : petit gain, mais rapide.
- **Point B.** 24 € pour 2 JH, cause inconnue : il ne reçoit qu'un compteur d'arrêts.
- **Interprétation.** Le plan du mois, $3 + 1 + 0{,}14 \approx 4{,}1$ JH, tient dans les 5 JH disponibles.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une équipe a essayé une solution et mesuré un gain. Le pas de kaizen est-il fini ?
2. Pendant un changement de série, on cherche un outil machine arrêtée. Que faire en premier ?
3. La chaîne des pourquoi finit par « l'opérateur n'a pas fait attention ». Que faire ?
4. Tous les points sont dans les limites, mais les huit derniers sont au-dessus de la moyenne. Tout va bien ?
5. Cette question vient du cours Lean. Une ligne a 480 min par jour pour 160 pièces. Quel est le takt ?

**Solution**

1. **Non.** Il reste à écrire le standard et à vérifier que le gain tient. À revoir : [Le PDCA](#le-pdca-la-boucle-d-un-pas-d-amelioration).
2. **Sortir cette recherche de l'arrêt.** On prépare l'outil pendant que la machine tourne encore. À revoir : [Le SMED](#le-smed-l-exemple-emblematique).
3. **Continuer.** On cherche ce qui, dans le matériel ou l'organisation, a permis l'erreur. À revoir : [Les 5 pourquoi](#les-5-pourquoi-remonter-a-la-cause-pas-au-coupable).
4. **Non.** Une telle série signale une dérive. À revoir : [l'exercice 5](#exercice-5-le-gain-tient-il-toujours).
5. **3 min.** $480/160 = 3$. À revoir : [Lean](lean.md).

## L'essentiel

- Un pas d'amélioration suit la boucle PDCA, et n'est fini que standardisé et mesuré.

  - $\boldsymbol{\text{Plan} \to \text{Do} \to \text{Check} \to \text{Act}}$

- Image mentale : une cale sous une roue en montée. Chaque pas fait avancer la roue, le standard écrit l'empêche de redescendre.

- Le temps de changement se réduit en séparant interne et externe, puis en convertissant et en simplifiant.

  - $\boldsymbol{T_{\text{arrêt}} = T_{\text{interne}} + T_{\text{externe mal placé}}}$

- La tenue du gain se vérifie sur une carte de contrôle, pas sur une impression.

  - $\boldsymbol{\text{limites} = \bar{x} \pm 3\sigma}$

- La cadence à tenir est imposée par le client, pas par la machine.

  - $\boldsymbol{\text{Takt} = \dfrac{\text{temps disponible}}{\text{demande client}}}$

- Les pas suivants se classent par gain rapporté à l'effort.

  - $\boldsymbol{\text{priorité} = \dfrac{\text{coût mensuel évité}}{\text{jours-homme}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Lancer un pas d'amélioration | Chantier kaizen de 5 jours, objectif chiffré unique | Ce que la méthode représente |
| Boucler un pas | PDCA : mesurer avant, essayer, vérifier, standardiser | Ce que la méthode représente |
| Réduire un temps de changement | SMED : séparer, convertir, simplifier | Ce que la méthode représente |
| Vérifier que le gain tient | Carte de contrôle $\bar{x} \pm 3\sigma$ : un point dehors, ou sept de suite du même côté | Exercice 5 |
| Profiter d'un changement plus court | Changer plus souvent : stock moyen d'un demi-lot par référence | Exercice 6 |
| Remonter à une cause réelle | 5 pourquoi, jusqu'à une contre-mesure matérielle | Les règles et les indicateurs |
| Cibler le poste à attaquer | Takt = temps disponible / demande client | Exercice 2 |
| Prioriser les pas suivants | Coût mensuel / jours-homme, l'incertain en observation | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Toyota, *Toyota Production System* (en anglais)](https://global.toyota/en/company/vision-and-philosophy/production-system/) : kaizen, arrêt au premier défaut, amélioration par ceux qui font.
- [Lean Enterprise Institute, *5 Whys* (en anglais)](https://www.lean.org/lexicon-terms/5-whys/) : les 5 pourquoi, avec l'exemple de Taiichi Ohno.
- [NIST, *Individuals Control Charts* (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc322.htm) : étendue mobile et constante 1,128.
- [ISO 7870-2:2023, *Cartes de contrôle de Shewhart* (fiche ISO)](https://www.iso.org/fr/standard/78859.html)

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
