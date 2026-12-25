---
id: Timmy-IND-ACQ-CLIG-001
titre: Calculer la capacité d'une ligne
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, capacite, goulot, taux-de-rendement-synthetique, cadence, temps-de-cycle]
metiers: [Acquisition de moyens industriels, Méthodes, Chef de projet]
ordre: 13
resume: Le catalogue promet cent pièces par heure, l'atelier en compte soixante-dix, et tout le monde a raison. Le cours apprend à découper le temps d'une machine, à calculer son taux de rendement synthétique, à trouver le poste qui limite la ligne, puis à dire combien de machines acheter, ou pourquoi ne rien acheter.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme NF E60-182 (moyens de production, indicateurs de performance)** · **Vient de** : [Réceptionner une demande de moyen](reception-demande-moyen.md), [Files d'attente et dimensionnement](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) · **Sert à** : [Implanter un atelier](implanter-un-atelier.md), [Consulter les fournisseurs](exigences-consultation-fournisseurs.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.08 « Organisation et pilotage industriel » (calcul des charges, analyse de flux) et ressource R6.05 du même nom (taux de rendement synthétique) ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534)

**À la fin de ce cours, vous saurez :**

- ranger chaque perte de temps dans sa case (exercices 1 et 3) ;
- comparer une cadence au besoin du client (exercice 2) ;
- trouver le goulot d'une ligne (exercice 4) ;
- corriger une offre et calculer un nombre de machines (exercices 5 et 6) ;
- expliquer pourquoi une ligne sans stock s'arrête souvent (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les entreprises et les valeurs des exemples sont inventées. Les noms des temps suivent la norme NF E60-182, telle que la reprennent les documents cités à la fin.

# Ce que la méthode représente

## La soirée crêpes et la poêle unique

Quatre personnes préparent des crêpes. La première verse la pâte en 20 secondes. La deuxième tient la poêle, 2 minutes par crêpe. La troisième met le sucre, la quatrième plie.

Combien de crêpes par heure ? Trente. Une crêpe sort toutes les 2 minutes, quoi que fassent les trois autres. Si celui qui sucre va deux fois plus vite, il attend deux fois plus longtemps.

La poêle est le **goulot** : le poste le plus lent, celui qui fixe le débit de toute la ligne.

![Quatre postes de la soirée crêpes et leur débit : verser 180 par heure, cuire 30 par heure, sucrer 240 par heure, plier 360 par heure ; la barre de la cuisson, la plus courte, fixe le débit de la soirée](img/cap-crepes.svg)

**Sur le schéma.**

- **Barres vertes.** Ce que chaque poste pourrait faire, s'il était seul.
- **Barre rouge.** La cuisson, à 30 crêpes par heure.
- **Interprétation.** Une seconde poêle double le débit. Un second sucrier ne change rien.

::: facile
Une ligne avance au rythme du poste le plus lent.
Ce poste s'appelle le goulot.
On gagne du temps en aidant le goulot.
Les autres postes attendent déjà.
:::

## Ce que la cadence du catalogue oublie

La poêle fait 30 crêpes par heure sur le papier. Puis quelqu'un cherche le beurre, une crêpe colle, une autre brûle. À la fin, on en compte 22 dans l'assiette.

Une machine perd du temps de la même façon. Elle tombe en panne, on la règle, elle ralentit, elle sort des pièces mauvaises. La **capacité** est le nombre de bonnes pièces qu'elle fournit **vraiment** dans un temps donné.

Le **taux de rendement synthétique** (TRS) mesure cet écart. C'est la part du temps prévu pour produire qui a servi à faire de bonnes pièces, à la vitesse normale.

::: facile
Une machine perd du temps chaque jour.
Elle tombe en panne ou ralentit.
Elle fait aussi des pièces mauvaises.
Le taux de rendement dit ce qui reste.
Un taux de 70 % veut dire : 30 % du temps est perdu.
:::

## Quand le calcul aide, quand il gêne

| Situation | Le calcul de capacité… | Quoi faire |
|---|---|---|
| « Il nous faut une machine de plus » | **aide** : il dit si c'est vrai | chercher le goulot avant de consulter |
| Ligne neuve, encore sur plan | **aide** : on règle le nombre de postes | prendre un TRS mesuré sur une machine proche |
| Atelier de pièces uniques | **aide peu** : chaque pièce change tout | raisonner en heures de charge |
| Arrivées très irrégulières | **ne suffit pas** : la moyenne cache les files | cours sur les [files d'attente](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) |

::: facile
On calcule avant d'acheter une machine.
Le calcul montre où la ligne est bloquée.
Parfois, une machine de plus ne sert à rien.
:::

> **À retenir** : on cherche le goulot, on mesure son TRS, et l'on achète seulement ce qui manque encore.

# Les règles et les outils

## Règle 1 : traduire la demande en secondes

Cette règle évite de comparer des pièces par jour à des pièces par heure.

Le **temps requis** $T_r$ est le temps où l'on a prévu de produire : l'ouverture de l'atelier, moins les arrêts décidés à l'avance (pauses, réunion, entretien prévu, absence de commande).

Le **temps par pièce demandé**, ou *takt time*, est le rythme du client :

$$t_k = \frac{T_r}{D}$$

- $t_k$ : le temps disponible pour chaque bonne pièce, en s ;
- $T_r$ : le temps requis par jour, en s ;
- $D$ : la demande, en bonnes pièces par jour.

**Ce que cela représente.**

- **Données.** L'atelier ouvre 16 h par jour, dont 1 h d'arrêts prévus. Le client veut 1 000 pièces par jour.
- **Résultat.** $t_k = 15 \times 3\,600/1\,000 = 54$ s.
- **Interprétation.** Il faut une bonne pièce toutes les 54 secondes, pannes comprises.

## Règle 2 : mesurer le cycle complet, puis le ramener à une pièce

Cette règle évite de noter 60 s d'usinage quand la porte met 15 s à s'ouvrir et à se fermer.

Le **temps de cycle** $t_c$ sépare deux pièces qui sortent, la machine tournant à sa vitesse normale. Il contient le chargement, le serrage, l'opération et le déchargement.

| Cas | Temps par pièce | Exemple |
|---|---|---|
| une machine, une pièce | temps de cycle | 40 s |
| machine qui traite un lot | durée du lot ÷ taille du lot | 480 s pour 12 pièces : 40 s |
| $m$ machines identiques | temps de cycle ÷ $m$ | 90 s sur 2 machines : 45 s |

On chronomètre une vingtaine de cycles, avec un opérateur habitué, et l'on garde la médiane. La fiche du fournisseur sert à vérifier, pas à remplacer la mesure.

## Règle 3 : découper le temps en cinq étages

Cette règle évite la dispute entre la maintenance (« la machine marche ») et la production (« elle ne sort rien »).

On part du temps d'ouverture. À chaque étage, on retire une famille de pertes :

![Cinq barres emboîtées : ouverture 480 min, requis 450 min, brut 405 min, net 360 min, utile 342 min ; les parts retirées sont les arrêts prévus 30, les pannes et réglages 45, les ralentissements 45, les rebuts 18](img/cap-temps.svg)

**Sur le schéma.**

- **Temps requis.** Pour $T_r$, on a retiré ce qui était décidé d'avance.
- **Temps brut.** Pour $T_b$, on a retiré les pannes, les réglages et les changements de série.
- **Temps net.** Pour $T_n$, on a retiré les ralentissements et les arrêts de quelques secondes.
- **Temps utile.** Pour $T_u$, on a retiré le temps passé sur les mauvaises pièces.
- **Interprétation.** Ici, 342 minutes sur 450 ont servi. Personne n'a volé les 108 autres : chacune a un nom.

Les deux derniers étages se calculent, on ne les chronomètre pas :

$$T_n = N_p\,t_c \qquad T_u = N_b\,t_c$$

- $N_p$ : le nombre de pièces produites, bonnes ou mauvaises ;
- $N_b$ : le nombre de bonnes pièces.

## Règle 4 : calculer le TRS, puis ses trois taux

Cette règle évite de fêter un bon chiffre sans savoir ce qu'il cache.

$$\text{TRS} = \frac{T_u}{T_r} = \frac{N_b\,t_c}{T_r}$$

Il suffit de compter les bonnes pièces. Pour savoir où agir, on le découpe en trois :

| Taux | Formule | Ce qu'il montre |
|---|---|---|
| disponibilité $d$ | $T_b/T_r$ | pannes, réglages, changements de série |
| performance $p$ | $T_n/T_b$ | lenteurs, petits arrêts |
| qualité $q$ | $T_u/T_n = N_b/N_p$ | rebuts, retouches |

**À savoir.** Ici, un changement de série est une perte. Si un fournisseur le retire du temps requis, son TRS monte sans une pièce de plus. On lui demande donc où il le range.

La disponibilité a aussi deux autres définitions : par les [pannes et les réparations](maintenance-moyen-neuf.md#regle-4-verifier-que-le-plan-laisse-la-machine-produire), ou par le [temps d'ouverture](../fil-1-analyse-besoin/criteres-niveaux-flexibilite.md#regle-3-classer-la-flexibilite-de-f0-a-f3). La formule choisie s'écrit au contrat.

::: demonstration Le TRS est le produit des trois taux

**Données.** Les temps requis $T_r$, brut $T_b$, net $T_n$ et utile $T_u$ d'une même période, en minutes. Les trois premiers ne sont pas nuls.

**On cherche.** Le lien entre le TRS et les taux $d$, $p$ et $q$.

**Raisonnement.** Démonstration directe. On écrit le produit des trois taux avec leurs définitions :

$$d\,p\,q = \frac{T_b}{T_r} \times \frac{T_n}{T_b} \times \frac{T_u}{T_n}$$

Le temps $T_b$ est au numérateur du premier taux et au dénominateur du deuxième. Il se simplifie, car il n'est pas nul. Le temps $T_n$ se simplifie de la même façon. Il reste :

$$d\,p\,q = \frac{T_u}{T_r} = \text{TRS}$$

**Conclusion.** Le TRS est le produit $d\,p\,q$, un nombre sans unité, souvent donné en pourcentage. Chaque taux est au plus égal à 1, donc le TRS est toujours inférieur ou égal au plus petit des trois.

**Source.** [Calcul du TRS d'après la norme NF E60-182, dossier technique de concours (Éduscol STI)](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/11322/11322-7757-dossier-technique-copie.docx)

:::

Deux cousins changent seulement le temps du bas. Le **taux de rendement global** (TRG) divise par le temps d'ouverture. Le **taux de rendement économique** (TRE) divise par le temps total, soit 24 heures par jour. Un TRE bas dit qu'une équipe de plus est possible.

## Règle 5 : trouver le goulot

Cette règle évite d'acheter une machine rapide pour un poste qui attendait déjà.

La **capacité** d'un poste, en bonnes pièces, vaut :

$$C = \frac{m\,T_r \times \text{TRS}}{t_c}$$

- $C$ : la capacité, en bonnes pièces par jour ;
- $m$ : le nombre de machines identiques du poste.

On calcule $C$ pour chaque poste, avec **son** TRS. Le goulot est le poste où $C$ est le plus petit. Ce minimum est aussi la capacité de la ligne, si les stocks entre les postes absorbent les pannes.

Si un poste d'aval jette des pièces, l'amont doit en faire plus. Pour 1 000 pièces livrées et 4 % de rebuts au contrôle final, les postes précédents en préparent $1\,000/0{,}96 \approx 1\,042$.

**Sur le terrain.** Le goulot se voit : les pièces s'entassent devant lui, et le poste d'après attend.

## Règle 6 : calculer le nombre de machines

Cette règle évite les « 3,6 machines » arrondies à 3 parce que le budget est de 3.

$$n = \frac{D\,t_c}{T_r \times \text{TRS}}$$

On arrondit toujours **au-dessus**. Le **taux de charge** est alors le besoin divisé par le nombre installé.

**Ce que cela représente.**

- **Données.** $D = 1\,000$ pièces par jour, $t_c = 90$ s, $T_r = 54\,000$ s, un TRS de 72 %.
- **Résultat.** $n = 90\,000/38\,880 \approx 2{,}31$, donc 3 machines, chargées à 77 %.
- **Interprétation.** La marge de 23 % n'est pas du gaspillage. Elle absorbe les jours sans.

Un poste chargé à 98 % a l'air rentable. Au moindre retard, sa file grandit et ne se vide plus. La marge se décide et s'écrit dans le dossier.

## Règle 7 : regarder ce qui relie les postes

Cette règle évite la ligne flambant neuve qui s'arrête tout entière pour une étiquette coincée.

Sans stock entre deux postes, l'arrêt de l'un arrête l'autre. Les disponibilités se multiplient, si les pannes sont indépendantes. Avec trois postes à 95 % :

$$0{,}95^3 \approx 0{,}857$$

Un **stock tampon** sépare les postes pendant un petit arrêt. Pour couvrir un arrêt de durée $t_a$ devant un goulot qui prend une pièce toutes les $t_g$ secondes, il faut environ $t_a/t_g$ pièces.

On le place d'abord **avant** le goulot, pour qu'il ne manque jamais de pièces. Un stock après le goulot évite aussi qu'il soit bloqué par l'aval. Partout ailleurs, il coûte de la place et du temps de traversée, comme le montre le cours sur le [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md).

## Règle 8 : gagner du temps avant d'acheter

Cette règle évite 180 000 € de machine pour un réglage qui dure deux heures de trop.

1. **Ne pas laisser attendre le goulot** : pauses décalées, pièces contrôlées avant lui.
2. **Raccourcir ses changements de série** : préparer le suivant pendant que la machine tourne.
3. **Traiter ses petits arrêts** : les noter une semaine suffit souvent à trouver les deux plus fréquents.
4. **Réduire ses rebuts** : une pièce ratée au goulot est perdue pour toute la ligne.
5. **Ouvrir plus longtemps**, au goulot seulement.
6. **Acheter**, puis recalculer : un autre poste est devenu le goulot.

## Règle 9 : écrire une exigence de capacité

Cette règle évite la recette réussie avec la pièce la plus simple, pendant dix minutes.

Une exigence de capacité précise cinq choses :

| Élément | Exemple |
|---|---|
| pièce et version | carter C2, le plus long à usiner |
| nombre de **bonnes** pièces | 264 |
| temps requis de l'essai | 8 h, un changement de série compris |
| temps de cycle de référence | 90 s, chargement compris |
| ce qui ne compte pas | arrêts causés par le client, notés et signés |

Le TRS attendu s'en déduit : $264 \times 90/28\,800 = 82{,}5$ %. Le cours [Consulter les fournisseurs](exigences-consultation-fournisseurs.md) apprend à placer cette ligne dans le cahier des charges.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Goulot | poste qui limite toute la ligne | la poêle |
| $t_c$ | temps de cycle d'une pièce (s) | 90 s |
| $t_k$ | temps par pièce demandé par le client (s) | 54 s |
| $T_r$, $T_b$ | temps requis, temps brut | 450 min ; 405 min |
| $T_n$, $T_u$ | temps net, temps utile | 360 min ; 342 min |
| $d$, $p$, $q$ | taux de disponibilité, de performance, de qualité | 0,90 ; 0,89 ; 0,95 |
| TRS | taux de rendement synthétique, $T_u/T_r$ | 76 % |
| TRG, TRE | taux de rendement global, économique | 71 % ; 24 % |
| $C$ | capacité, en bonnes pièces par jour | 864 |
| $D$ | demande, en bonnes pièces par jour | 1 000 |
| $m$, $n$ | machines installées, machines nécessaires | 2 ; 2,31 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Demande :<br/>une machine de plus"] --> B["Trouver<br/>le goulot"]
    B --> C["Gagner du temps<br/>sur le goulot"]
    C --> D["Nombre de<br/>machines"]
    D --> E["Implantation<br/>et consultation"]
    E --> F["Essai de<br/>capacité"]
```

Le cours [Réceptionner une demande](reception-demande-moyen.md) apprend à vérifier la cause d'une demande. Pour « on manque de capacité », la cause a un nom et une adresse : le goulot, et sa plus grosse perte.

Le nombre de machines passe ensuite dans le cours [Implanter un atelier](implanter-un-atelier.md), qui cherche où les mettre.

# Exemple travaillé

AeroRive fabrique des carters. La ligne a quatre postes : usinage, ébavurage, lavage, contrôle. Le client passe à 1 000 pièces par jour. Le responsable demande une troisième machine d'usinage. Les valeurs sont inventées.

**Étape 1, la demande en secondes.** L'atelier ouvre 16 h, dont 1 h d'arrêts prévus. $T_r = 54\,000$ s et $t_k = 54$ s.

**Étape 2, les postes.**

| Poste | Temps de cycle | Machines | TRS mesuré | Capacité par jour |
|---|---|---|---|---|
| Usinage | 90 s | 2 | 72 % | **864** |
| Ébavurage | 40 s | 1 | 84 % | 1 134 |
| Lavage | 480 s pour 12 pièces | 1 | 90 % | 1 215 |
| Contrôle | 44 s | 1 | 88 % | 1 080 |

L'usinage est bien le goulot. Il manque 136 pièces par jour.

![Capacité des quatre postes en bonnes pièces par jour : usinage 864, ébavurage 1 134, lavage 1 215, contrôle 1 080 ; le trait de la demande est à 1 000 ; en tirets, l'usinage avec trois machines monterait à 1 296](img/cap-postes.svg)

**Sur le graphe.**

- **Trait orange.** La demande, 1 000 pièces par jour. Un seul poste reste en dessous.
- **Contour en tirets.** L'usinage avec trois machines : 1 296 pièces.
- **Interprétation.** Avec la troisième machine, la ligne ne passe pas à 1 296. Elle s'arrête à 1 080, la capacité du contrôle.

**Étape 3, où part le temps de l'usinage ?** Le relevé d'une journée, pour les deux machines ensemble :

| Étage | Calcul | Durée |
|---|---|---|
| requis | 2 × 900 | 1 800 min |
| brut | moins 120 de pannes et 150 de réglages | 1 530 min |
| net | 918 pièces produites × 1,5 | 1 377 min |
| utile | 864 bonnes pièces × 1,5 | 1 296 min |

Les taux valent $d = 0{,}85$, $p = 0{,}90$ et $q \approx 0{,}941$. Leur produit redonne 72 %.

**Étape 4, gagner du temps d'abord.** Les réglages coûtent le plus cher. On calcule la suite, chantier après chantier :

| Chantier | $d$ | $p$ | $q$ | TRS | Pièces par jour |
|---|---|---|---|---|---|
| aujourd'hui | 0,85 | 0,90 | 0,941 | 72,0 % | 864 |
| réglages ramenés à 60 min | 0,90 | 0,90 | 0,941 | 76,2 % | 914 |
| rebuts divisés par deux | 0,90 | 0,90 | 0,97 | 78,6 % | 942 |
| petits arrêts traités | 0,90 | 0,95 | 0,97 | 82,9 % | 995 |

**Étape 5, décider.** Même avec les trois chantiers, il manque cinq pièces, et il ne reste aucune marge. AeroRive achète donc la troisième machine. Les réglages courts et le suivi des rebuts entrent dans le cahier des charges, et les deux chantiers démarrent sans attendre la livraison.

**Étape 6, recalculer.** Avec trois machines à 72 %, l'usinage est chargé à 77 %. Le contrôle devient le goulot, chargé à $1\,000/1\,080 \approx 93$ %. C'est le prochain poste à surveiller.

**Ce que cela représente.**

- **Données.** Une demande de 1 000, une ligne à 864.
- **Résultat.** $n \approx 2{,}31$ machines, donc 3, et une ligne qui monte à 1 080.
- **Interprétation.** Le responsable avait raison sur la machine. Il promettait pourtant 1 296 pièces, et le contrôle n'aurait pas suivi.

Ce programme calcule les capacités, désigne le goulot et donne le nombre de machines :

```python run
from math import ceil

REQUIRED = 15 * 3600  # temps requis par jour (s)
DEMAND = 1000  # bonnes pièces par jour
# poste : temps de cycle par pièce (s), machines, TRS
STATIONS = {
    "usinage": (90, 2, 0.72),
    "ébavurage": (40, 1, 0.84),
    "lavage": (480 / 12, 1, 0.90),
    "contrôle": (44, 1, 0.88),
}


def capacity(cycle, machines, oee):
    """Bonnes pièces par jour."""
    return machines * REQUIRED * oee / cycle


def machines_needed(cycle, oee):
    return DEMAND * cycle / (REQUIRED * oee)


results = {}
for name, (cycle, machines, oee) in STATIONS.items():
    results[name] = capacity(cycle, machines, oee)
    need = machines_needed(cycle, oee)
    text = f"{need:.2f}".replace(".", ",")
    print(
        f"{name} : {results[name]:.0f} pièces par jour, "
        f"besoin {text}, soit {ceil(need)}"
    )
slowest = min(results, key=results.get)
print("goulot :", slowest)
```

# Pièges classiques

> **Piège classique** : prendre la cadence du catalogue pour une capacité.
>
> **Copie fautive.** « 40 pièces par heure pendant 16 h, donc 640 pièces par jour. »
>
> **Diagnostic.** Il manque les arrêts prévus, les pannes, les réglages et les rebuts.
>
> **Correction.** On part du temps requis et du TRS : $15 \times 40 \times 0{,}72 = 432$ pièces par machine.

> **Piège n°2** : accélérer un poste qui n'est pas le goulot.
>
> **Copie fautive.** « Le lavage gagne 10 s, donc la ligne gagne 10 s par pièce. »
>
> **Diagnostic.** Le lavage attendait déjà des pièces. Il attendra un peu plus.
>
> **Correction.** On refait le tableau des capacités. Si le minimum ne bouge pas, la ligne non plus.

> **Piège n°3** : compter deux fois les pertes.
>
> **Copie fautive.** « Je garde 80 % pour les pannes, puis je multiplie par le TRS de 72 %. »
>
> **Diagnostic.** Le TRS contient déjà les pannes.
>
> **Correction.** On utilise soit le TRS, soit les trois taux, jamais un mélange.

> **Piège n°4** : gonfler le TRS en changeant de cycle de référence.
>
> **Copie fautive.** « Avec 110 s de cycle au lieu de 90, notre TRS passe à 88 %. »
>
> **Diagnostic.** La machine sort autant de pièces qu'hier. Seule la règle a changé.
>
> **Correction.** On fige $t_c$ par écrit, pièce par pièce, et on le garde d'une année à l'autre.

> **Piège n°5** : arrondir le nombre de machines au plus près.
>
> **Copie fautive.** « $n = 2{,}31$, donc 2 machines. »
>
> **Diagnostic.** Deux machines font 864 pièces. Il en faut 1 000, tous les jours.
>
> **Correction.** On arrondit au-dessus, ou l'on montre par le calcul comment gagner les 0,31.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dans quelle case ?

**Difficulté : 1/5**

Ranger chaque perte : arrêt prévu, disponibilité, performance ou qualité.

- **a.** Une panne de pompe, 40 minutes.
- **b.** La pause de l'équipe.
- **c.** Une pièce coincée, dégagée en 10 secondes.
- **d.** Douze pièces jetées au contrôle.
- **e.** Le montage de l'outillage de la série suivante.
- **f.** Une vitesse baissée parce que l'outil est usé.

**Solution**

| Perte | Case |
|---|---|
| a | disponibilité |
| b | arrêt prévu |
| c | performance |
| d | qualité |
| e | disponibilité |
| f | performance |

**À retenir.** Une pause ne baisse pas le TRS : elle est retirée avant. Une panne le baisse.

## Exercice 2 — La machine va-t-elle assez vite ?

**Difficulté : 2/5**

Un client veut 600 pièces par jour. Le temps requis est de 7 h 30. Le catalogue annonce 100 pièces par heure, et des machines semblables ont un TRS de 70 %.

1. Calculer le temps par pièce demandé.
2. Calculer le temps de cycle du catalogue. Que conclurait un lecteur pressé ?
3. Calculer la capacité réelle par jour.
4. Quel TRS faudrait-il pour livrer le client ?

**Solution**

1. $t_k = 7{,}5 \times 3\,600/600 = 45$ s.

2. $t_c = 3\,600/100 = 36$ s. C'est moins que 45 s, donc le lecteur pressé signe.

3. $C = 27\,000 \times 0{,}70/36 = 525$ pièces. Il en manque 75 chaque jour.

4. $\text{TRS} = 600 \times 36/27\,000 = 80$ %. C'est aussi le rapport $t_c/t_k = 36/45$.

**À retenir.** Le rapport $t_c/t_k$ donne tout de suite le TRS minimal. Si personne dans l'atelier ne l'atteint, la discussion commence là.

## Exercice 3 — Une journée au tour

**Difficulté : 3/5**

| Relevé du jour | Valeur |
|---|---|
| ouverture | 480 min |
| pauses et réunion | 30 min |
| pannes | 25 min |
| changement de série | 20 min |
| temps de cycle | 0,5 min |
| pièces produites | 720, dont 36 mauvaises |

1. Calculer les temps requis, brut, net et utile.
2. En déduire les trois taux et le TRS, de deux façons.
3. Calculer le TRG et le TRE.
4. Le chef d'équipe dit : « Avec 45 minutes d'arrêt, on devrait être à 90 %. » Que lui manque-t-il ?

**Solution**

1. $T_r = 450$ min, $T_b = 450 - 45 = 405$ min, $T_n = 720 \times 0{,}5 = 360$ min, $T_u = 684 \times 0{,}5 = 342$ min.

2. Les taux valent $d = 405/450 = 0{,}90$, $p = 360/405 \approx 0{,}889$ et $q = 342/360 = 0{,}95$. Leur produit donne 0,76. Directement : $342/450 = 0{,}76$. Le TRS est de **76 %**.

3. Le TRG vaut $342/480 \approx 71$ %. Le TRE vaut $342/1\,440 \approx 24$ %.

4. Il lui manque 45 autres minutes, que personne n'a notées : la différence entre le brut et le net. La machine tournait, mais elle ralentissait ou s'arrêtait quelques secondes. Et 18 minutes ont servi à faire des rebuts.

## Exercice 4 — Où est le goulot ?

**Difficulté : 3/5**

Le temps requis est de 27 000 s par jour.

| Poste | Temps mesuré | TRS |
|---|---|---|
| Perçage | 50 s par pièce, une machine | 90 % |
| Four | 28 min pour un lot de 40 | 95 % |
| Vissage | 96 s par pièce, deux postes | 90 % |
| Emballage | 35 s par pièce, une machine | 90 % |

1. Ramener chaque temps à une pièce.
2. Calculer les quatre capacités et désigner le goulot.
3. On descend le perçage à 40 s. Combien de pièces la ligne gagne-t-elle ?
4. Un collègue avait désigné le four, « parce qu'il dure 28 minutes ». Que lui répondre ?

**Solution**

1. Perçage 50 s. Four $1\,680/40 = 42$ s. Vissage $96/2 = 48$ s. Emballage 35 s.

2. On applique $C = 27\,000 \times \text{TRS}/t_c$ :

| Poste | Capacité par jour |
|---|---|
| Perçage | **486** |
| Four | 610 |
| Vissage | 506 |
| Emballage | 694 |

   Le goulot est le perçage.

3. Le perçage monte à $27\,000 \times 0{,}90/40 = 607$ pièces. Le vissage devient le goulot, à 506. La ligne gagne **20 pièces**, et non 121.

4. Vingt-huit minutes, c'est long pour une pièce. Pour quarante, c'est 42 secondes. On compare toujours des temps par pièce.

## Exercice 5 — Une offre à corriger

**Difficulté : 3/5**

AeroRive a besoin de 800 bonnes pièces par jour. L'atelier ouvre 8 h, avec 40 minutes d'arrêts prévus. Un fournisseur écrit :

> **Offre.** Cadence : 120 pièces par heure. Production garantie : 120 × 8 = 960 pièces par jour. TRS de 95 % constaté chez nos clients. Vous ne verrez plus de goulot.

1. Relever quatre défauts.
2. Calculer la capacité avec le TRS annoncé, puis avec 75 %, le TRS habituel de l'atelier.
3. Quel TRS minimal faut-il ?
4. Réécrire la garantie en une phrase vérifiable.

**Solution**

1. La pièce n'est pas nommée. Le calcul prend l'ouverture au lieu du temps requis. La « garantie » suppose zéro perte et contredit les 95 %. Le TRS vient de clients et de pièces inconnus. La phrase sur le goulot ne se vérifie pas : elle dépend des autres postes. Quatre suffisent.

2. Le temps requis est de $440 \times 60 = 26\,400$ s et $t_c = 30$ s. Avec 95 % : $26\,400 \times 0{,}95/30 = 836$ pièces. Avec 75 % : 660 pièces.

3. $800 \times 30/26\,400 \approx 91$ %. C'est très haut pour cet atelier.

4. Par exemple : « Sur la pièce C2, la machine produit au moins 400 bonnes pièces en 3 h 40 de temps requis, un changement de série compris, sur le site d'AeroRive, avec ses opérateurs. »

**À retenir.** Une garantie sans pièce, sans durée et sans lieu ne garantit rien.

## Exercice 6 — Acheter ou gagner du temps ?

**Difficulté : 4/5**

Un atelier a trois machines. La demande est de 1 500 pièces par jour, avec $t_c = 84$ s, $T_r = 50\,400$ s et un TRS de 70 %. Deux solutions sont proposées :

- **X** : une quatrième machine, 150 000 € ;
- **Y** : des changements de série plus courts, 40 000 €, pour un TRS de 80 %.

1. Combien de machines faut-il aujourd'hui ? Quel serait leur taux de charge ?
2. Quel TRS permettrait de garder trois machines ?
3. Calculer la capacité avec Y. Combien de minutes d'ouverture faut-il ajouter par machine et par jour ?
4. La demande peut monter de 10 %. Comparer X et Y dans ce cas.
5. Que recommander ?

**Solution**

1. $n = 1\,500 \times 84/(50\,400 \times 0{,}70) \approx 3{,}57$, donc **4 machines**, chargées à 89 %.

2. $\text{TRS} = 1\,500 \times 84/(3 \times 50\,400) \approx 83$ %.

3. $C = 3 \times 50\,400 \times 0{,}80/84 = 1\,440$ pièces. Il en manque 60. Chaque machine doit fournir 20 pièces de plus, soit $20 \times 84/0{,}80 = 2\,100$ s, ou **35 minutes** de temps requis.

4. Pour 1 650 pièces, X donne $4 \times 50\,400 \times 0{,}70/84 = 1\,680$ : cela passe, sans marge. Y en donne 1 440 : il faudrait ajouter 210 pièces, donc 70 par machine, soit environ 2 h par jour.

5. Si la demande est stable, **Y** avec 35 minutes de plus. Si la hausse est probable, on commence quand même par Y : une quatrième machine à 80 % porterait la capacité à 1 920. X seul achète une machine qui perdra, elle aussi, 30 % de son temps.

## Exercice 7 — La ligne qui s'arrête pour un rien (exercice pivot : probabilités indépendantes)

**Difficulté : 5/5**

Des machines sont reliées sans stock : si l'une s'arrête, toute la ligne s'arrête. Chaque machine est disponible 95 % du temps, et les pannes sont indépendantes. Le goulot prend une pièce toutes les 54 s.

**Rappel.** Si des événements sont indépendants, la probabilité qu'ils se produisent tous est le produit de leurs probabilités. Voir le cours [Fiabilité et loi exponentielle](../../mathematiques/fil-4-statistiques/fiabilite.md).

1. Calculer la disponibilité d'une ligne de 3, de 5, puis de 8 machines.
2. On veut 90 % pour une ligne de 5 machines. Quelle disponibilité exiger de chacune ?
3. On coupe la ligne de 8 machines en deux moitiés, avec un grand stock au milieu. Quelle est la disponibilité de chaque moitié ?
4. Quel stock placer avant le goulot pour couvrir un arrêt de 20 minutes ?
5. Un fournisseur propose une ligne de 8 machines « à 95 % de disponibilité ». Quelle question poser ?

**Solution**

1. La ligne marche si toutes les machines marchent. On multiplie :

   - 3 machines : $0{,}95^3 \approx 0{,}857$ ;
   - 5 machines : $0{,}95^5 \approx 0{,}774$ ;
   - 8 machines : $0{,}95^8 \approx 0{,}663$.

2. On cherche $a$ tel que $a^5 = 0{,}90$, donc $a = 0{,}90^{1/5} \approx 0{,}979$. Chaque machine doit passer de 5 % à 2,1 % d'arrêts.

3. Chaque moitié a 4 machines : $0{,}95^4 \approx 0{,}815$. Si le stock ne se vide ni ne déborde, la ligne suit la moitié la plus faible. Elle passe d'environ 66 % à près de 81 %.

4. $20 \times 60/54 \approx 22{,}2$, donc **23 pièces**. Il faut aussi que l'amont puisse aller plus vite que le goulot, sinon le stock ne se refait jamais.

5. « 95 %, pour une machine ou pour la ligne entière ? » Dans le premier cas, la ligne est à 66 %. La phrase est vraie, et la ligne s'arrête un tiers du temps.

![Exercice 7 : disponibilité d'une ligne sans stock selon le nombre de machines, chacune à 95 % ; les points descendent de 0,95 pour une machine à 0,857 pour trois, 0,774 pour cinq et 0,663 pour huit](img/cap-ex-chaine.svg)

**Sur le graphe.**

- **Points bleus.** La disponibilité de la ligne. Chaque machine ajoutée retire 5 % de ce qui restait.
- **Croix orange.** Huit machines coupées en deux moitiés par un stock : environ 0,815.
- **Interprétation.** Huit bonnes machines font une ligne médiocre si rien ne les sépare.

Ce modèle est un peu sévère. Une machine arrêtée par sa voisine ne tombe pas en panne pendant ce temps, donc la vraie disponibilité est légèrement plus haute.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Inès affirme : « Mon poste va deux fois plus vite, donc la ligne produit deux fois plus. » Vrai ou faux ? Justifiez.
2. Quels sont les trois taux dont le produit donne le TRS ?
3. Une machine a produit 500 bonnes pièces en 400 min de temps requis, avec un cycle de 0,6 min. Quel est son TRS ?
4. Un calcul donne $n = 4{,}1$ machines. Que faire ?
5. Cette question vient du cours sur l'ergonomie d'un poste. Quelle grandeur calcule-t-on en plus de la masse d'un bac ?

**Solution**

1. **Faux**, sauf si son poste était le goulot, et seulement jusqu'au goulot suivant. À revoir : [Règle 5](#regle-5-trouver-le-goulot).
2. **Disponibilité, performance, qualité.** À revoir : [Règle 4](#regle-4-calculer-le-trs-puis-ses-trois-taux).
3. **75 %** : $500 \times 0{,}6/400$. À revoir : [Règle 4](#regle-4-calculer-le-trs-puis-ses-trois-taux).
4. **Prévoir 5 machines, ou chercher le 0,1 dans les pertes.** À revoir : [Règle 6](#regle-6-calculer-le-nombre-de-machines) et [Règle 8](#regle-8-gagner-du-temps-avant-d-acheter).
5. **Le tonnage**, la masse déplacée par heure. À revoir : [Ergonomie d'un poste de travail](ergonomie-poste-travail.md).

## L'essentiel

- La ligne avance au rythme de son goulot.
- On compare des temps par pièce, lots et machines en parallèle compris.
- Le TRS compte les bonnes pièces à la vitesse normale :
  - $\boldsymbol{\text{TRS} = \dfrac{N_b\,t_c}{T_r}}$
- Il se découpe en disponibilité, performance et qualité.
- Capacité d'un poste :
  - $\boldsymbol{C = \dfrac{m\,T_r \times \text{TRS}}{t_c}}$
- Nombre de machines, arrondi au-dessus :
  - $\boldsymbol{n = \dfrac{D\,t_c}{T_r \times \text{TRS}}}$
- Sans stock entre les machines, les disponibilités se multiplient.
- On gagne du temps au goulot avant d'acheter, puis on cherche le nouveau goulot.
- Image mentale : la soirée crêpes. Une seule poêle, et trois personnes qui attendent.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Traduire la demande | temps requis ÷ pièces demandées | Règle 1 |
| Comparer des postes | temps ramené à une pièce | Règle 2 |
| Classer les pertes | ouverture, requis, brut, net, utile | Règle 3 |
| Calculer le TRS | bonnes pièces × cycle ÷ temps requis | Règle 4 |
| Trouver le goulot | la plus petite capacité | Règle 5 |
| Compter les machines | arrondir au-dessus, donner la charge | Règle 6 |
| Relier des machines | produit des disponibilités, stock tampon | Règle 7 |
| Gagner du temps | six actions dans l'ordre | Règle 8 |
| Écrire l'exigence | pièce, nombre, durée, cycle, exclusions | Règle 9 |

# Ressources et liens

## Sources du cours

- [Norme NF E60-182, moyens de production, indicateurs de performance (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-e60182/moyens-de-production-indicateurs-de-performances-taux-de-rendement-synthetique/fa120534/513) : la norme de référence, payante. Le cours s'appuie sur sa reprise ci-dessous.
- [Calcul du TRS d'après la norme NF E60-182, dossier technique de concours (Éduscol STI)](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/11322/11322-7757-dossier-technique-copie.docx) : découpage des temps et trois taux.
- [Ligne de conditionnement de capsules, corrigé de BTS (Éduscol STI)](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/11870/11870-u41-nc2019-dossier-corrige-copie.pdf) : un calcul de TRS complet sur une ligne réelle.

## Vidéos et liens

- [Vidéos : calculer le taux de rendement synthétique (YouTube)](https://www.youtube.com/results?search_query=calcul+TRS+taux+de+rendement+synth%C3%A9tique+exercice+corrig%C3%A9)
- [Vidéos : goulot d'étranglement et théorie des contraintes (YouTube)](https://www.youtube.com/results?search_query=goulot+d%27%C3%A9tranglement+th%C3%A9orie+des+contraintes+production)
- [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md) : délai de traversée, stocks et loi de Little.
- [Files d'attente et dimensionnement](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) : ce qui se passe quand les pièces arrivent au hasard.
