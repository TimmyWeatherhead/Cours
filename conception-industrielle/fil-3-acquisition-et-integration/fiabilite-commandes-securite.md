---
id: Timmy-IND-ACQ-FCOS-001
titre: Fiabilité des commandes de sécurité, niveaux PL et SIL
niveau: expert
classe: BAC+4
filiere: [ingénieur]
tags: [ingenieur, securite-machine, niveau-de-performance, pl, sil, fiabilite, arret-d-urgence]
metiers: [Acquisition de moyens industriels, Automatisme, Électricité, Maintenance, Chef de projet]
ordre: 16
resume: Une porte de machine s'ouvre et le robot doit s'arrêter, même le jour où un contact reste collé. Le cours apprend à décrire une fonction de sécurité, à fixer le niveau exigé avec le graphe de risque, à vérifier la chaîne du capteur au moteur, puis à lire la note de calcul d'un fournisseur sans se laisser impressionner par un certificat.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : guide ED 6310 de l'Institut national de recherche et de sécurité (INRS), fondé sur la norme NF EN ISO 13849-1 ; règlement (UE) 2023/1230, annexe III, point 1.2.1** · **Vient de** : [Sécurité d'une machine et marquage CE](securite-machine-marquage-ce.md), [Automatismes d'une machine](automatismes-grafcet-modes-marche.md) · **Sert à** : [Qualifier un moyen de production](qualifier-moyen-production.md), [Mettre en conformité une machine en service](mise-en-conformite-machine-en-service.md)
>
> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · cours d'ouverture, proposé en complément du parcours : fiabilité appliquée à la sécurité des machines

**À la fin de ce cours, vous saurez :**

- reconnaître une fonction de sécurité et fixer son niveau (exercices 1 et 2) ;
- vérifier le niveau d'une chaîne complète (exercices 3 et 5) ;
- calculer l'usure d'un contacteur (exercice 4) ;
- placer une barrière immatérielle (exercice 6) ;
- comparer un canal, deux canaux et des tests (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Ce cours apprend à spécifier et à relire. Il ne remplace pas la norme. Le guide de l'INRS date de 2019 et suit l'édition 2015. L'édition 2023 est aujourd'hui la référence européenne : demandez au fournisseur laquelle il applique.

# Ce que la méthode représente

## Pourquoi un vélo a deux freins

Vous descendez une côte. Le câble du frein avant casse. Vous serrez l'arrière, et vous vous arrêtez. Le vélo a **deux chemins** pour la même action.

Trois détails comptent pourtant :

- **Le test.** Si l'arrière est cassé depuis un mois sans que vous le sachiez, vous n'aviez plus qu'un frein.
- **La cause commune.** Sous la pluie, les deux patins glissent en même temps.
- **L'usure.** Un patin a une durée de vie, qui dépend du nombre de freinages.

Une machine se protège avec les mêmes idées. Le capteur de la porte, l'automate et le contacteur du moteur forment une chaîne. On se demande ce qui arrive le jour où un maillon lâche.

![Deux chemins de freinage d'un vélo : levier, câble et patin avant ; levier, câble et patin arrière. Le câble avant est cassé, le chemin arrière arrête quand même la roue](img/pls-velo.svg)

**Sur le schéma.**

- **Ligne rouge.** Le câble est cassé, ce chemin ne freine plus.
- **Ligne verte.** Le second chemin fait le travail.
- **Interprétation.** La panne est supportée une fois. Il faut la voir et réparer avant la suivante.

::: facile
Un vélo a 2 freins.
Un frein casse : l'autre arrête le vélo.
On teste les 2 freins avant de partir.
On fait pareil avec une machine dangereuse.
:::

## Une fonction de sécurité, un niveau

Une **fonction de sécurité** est une action de la machine dont la panne augmente aussitôt le risque. « La porte s'ouvre, donc le robot s'arrête » en est une. « Le robot compte les pièces » n'en est pas une.

Plus le risque est grand, plus la fonction doit être sûre. On la note de deux façons :

- **PL**, pour *performance level* : cinq niveaux, de **a** (le plus faible) à **e** (le plus fort).
- **SIL**, pour *safety integrity level* : des niveaux de 1 à 3 pour les machines.

Le niveau **exigé** s'appelle $PL_r$, avec un r comme *required*. Le niveau **obtenu** doit être au moins égal.

::: facile
Le robot s'arrête quand la porte s'ouvre.
C'est une fonction de sécurité.
On lui donne une note, de a à e.
La note e est la plus sûre.
:::

## Quand le calcul aide, quand il trompe

| Situation | Le niveau PL… | Quoi faire |
|---|---|---|
| Porte, barrière, arrêt d'urgence | **aide** : il fixe une exigence vérifiable | l'écrire dans la consultation |
| Danger que l'on peut supprimer | **arrive trop tôt** | supprimer d'abord, protéger ensuite |
| Capot fixe vissé | **sans objet** : aucune commande n'intervient | vérifier les vis et les distances |
| Composant « certifié PL e » | **trompe** : la chaîne entière compte | demander le calcul du capteur au moteur |

::: facile
On supprime d'abord le danger.
On calcule ensuite la fiabilité.
Toute la chaîne compte, du capteur au moteur.
:::

> **À retenir** : on note une fonction entière, jamais un composant seul. Une chaîne vaut au mieux son maillon le plus faible, et parfois moins.

# Les règles et les outils

## Règle 1 : décrire la fonction avant de la calculer

Cette règle évite un calcul exact, pour une fonction que personne n'a comprise.

Le guide [ED 6310 de l'INRS](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf) demande de préciser, pour chaque fonction :

| Question | Exemple |
|---|---|
| Quel déclencheur ? | la porte avant s'ouvre |
| Quel danger ? | le bras du robot |
| Quelle action ? | arrêter le robot et le garder à l'arrêt |
| Dans quels modes ? | production et réglage |
| En combien de temps ? | 0,4 s au plus |
| Combien d'ouvertures ? | 30 par heure |
| Et en cas de panne ? | arrêt, défaut affiché, pas de redémarrage |
| Comment repartir ? | porte fermée, réarmement volontaire hors de la zone |

Une machine a souvent cinq à quinze fonctions. On les numérote : FS1, FS2, FS3.

## Règle 2 : fixer le niveau exigé avec le graphe

Cette règle évite deux erreurs opposées : tout exiger en e, ou se contenter de ce que propose le catalogue.

On répond à trois questions, **comme si la protection n'existait pas** :

1. **S, gravité.** S1 : blessure légère, qui guérit. S2 : blessure grave, irréversible, ou mort.
2. **F, exposition.** F1 : rare ou courte. F2 : fréquente ou longue.
3. **P, évitement.** P1 : on peut parfois s'écarter. P2 : presque jamais.

![Graphe de risque à trois questions : S1 F1 P1 donne a, S1 F1 P2 et S1 F2 P1 donnent b, S1 F2 P2 et S2 F1 P1 donnent c, S2 F1 P2 et S2 F2 P1 donnent d, S2 F2 P2 donne e](img/pls-graphe.svg)

**Sur le graphe.**

- **Départ à gauche.** Chaque réponse choisit une branche.
- **Arrivée à droite.** Le niveau exigé, de a à e.
- **Interprétation.** La gravité pèse le plus : dès que la blessure est irréversible, on part de c au moins.

La probabilité de l'événement dangereux se discute à part. Ce choix se fait à plusieurs, et l'on écrit pourquoi. « P1, car le mouvement est lent et l'issue dégagée » se vérifie. « P1 » tout seul ne se vérifie pas.

## Règle 3 : lire les niveaux

Cette règle évite de comparer un PL et un SIL au hasard.

Chaque niveau correspond à une probabilité moyenne de panne dangereuse par heure, notée $PFH_D$ :

| PL | $PFH_D$ par heure | SIL voisin |
|---|---|---|
| a | de $10^{-5}$ à $10^{-4}$ | aucun |
| b | de $3 \times 10^{-6}$ à $10^{-5}$ | 1 |
| c | de $10^{-6}$ à $3 \times 10^{-6}$ | 1 |
| d | de $10^{-7}$ à $10^{-6}$ | 2 |
| e | de $10^{-8}$ à $10^{-7}$ | 3 |

**Ce que cela représente.**

- **Données.** Une fonction de niveau d, à $5 \times 10^{-7}$ par heure. La machine tourne 4 000 h par an.
- **Résultat.** On obtient $5 \times 10^{-7} \times 4\,000 = 2 \times 10^{-3}$ par an.
- **Interprétation.** Sur 1 000 machines semblables, environ deux perdent cette protection chaque année. Il faut encore que quelqu'un soit exposé à ce moment-là pour qu'il y ait un accident.

Une bonne valeur ne suffit pas. Le guide de l'INRS le rappelle : un PL ne se résume pas à une $PFH_D$.

**À savoir.** L'édition 2023 de la norme écrit $PFH$, sans le D, pour la même grandeur. Elle demande aussi au moins un essai de chaque fonction de sécurité, quelle que soit la catégorie ([DGUV, en allemand](https://publikationen.dguv.de/widgets/pdf/download/article/4755)). Un calcul seul ne suffit donc pas.

## Règle 4 : découper la chaîne en trois

Cette règle évite d'oublier le contacteur, qui est souvent le maillon faible.

| Partie | Rôle | Exemples |
|---|---|---|
| **Entrée** | détecter | interrupteur de porte, barrière immatérielle, bouton d'arrêt d'urgence |
| **Logique** | décider | relais ou automate de sécurité |
| **Sortie** | couper | contacteurs, vanne, variateur avec arrêt sûr du couple |

L'automate ordinaire de la machine n'entre pas dans cette chaîne. Il est seulement informé.

## Règle 5 : calculer le niveau de l'ensemble

Cette règle évite l'addition magique : trois composants « d », donc une chaîne « d ».

On applique deux critères, et l'on garde **le plus mauvais** :

1. **Le maillon faible.** L'ensemble ne dépasse pas le PL de sa partie la plus faible.
2. **La somme.** On additionne les $PFH_D$ de toutes les parties, puis on relit le tableau de la règle 3.

$$PFH_D = PFH_{D1} + PFH_{D2} + PFH_{D3} + \dots$$

::: demonstration Les probabilités de panne des parties s'additionnent

**Données.** Une chaîne de sécurité a deux parties. Pendant une heure, la première a une panne dangereuse avec la probabilité $p_1$, la seconde avec la probabilité $p_2$. Une seule panne suffit à perdre la protection.

**On cherche.** La probabilité $p$ de perdre la protection pendant cette heure.

**Raisonnement.** Démonstration directe. La protection est perdue si la première partie tombe en panne, **ou** la seconde, ou les deux.

En additionnant $p_1$ et $p_2$, on compte deux fois le cas où les deux tombent en panne. On note $p_{12}$ la probabilité de ce cas, et on la retire une fois :

$$p = p_1 + p_2 - p_{12}$$

Comme $p_{12}$ est positive ou nulle, $p$ ne dépasse jamais $p_1 + p_2$. Prendre la somme est donc prudent.

L'erreur est minuscule. Si les pannes sont indépendantes, avec $p_1 = p_2 = 10^{-6}$, on retire $10^{-12}$, soit un millionième de moins. Pour une troisième partie, on recommence avec $p$ et $p_3$.

**Conclusion.** On a $p \leq p_1 + p_2 + p_3$, en probabilité par heure. La somme donne une valeur prudente et presque exacte.

**Source.** [Principes de conception des systèmes de commande, ED 6310, paragraphe 6.4.1 (INRS)](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf)

:::

Si une partie n'a pas de $PFH_D$ connue, la norme propose un tableau de repli. Il compte les parties qui ont le PL le plus faible :

| PL le plus faible | Jusqu'à… parties | Au-delà |
|---|---|---|
| a | 3 parties : a | non autorisé |
| b | 2 parties : b | a |
| c | 2 parties : c | b |
| d | 3 parties : d | c |
| e | 3 parties : e | d |

## Règle 6 : regarder ce qui fait un niveau

Cette règle évite de croire que doubler un composant règle tout.

- **L'architecture.** Un seul canal, un canal testé, ou deux canaux. La norme parle de **catégories** : B, 1, 2, 3 et 4.
- **La durée avant panne dangereuse.** Elle se note $MTTF_D$, en années, pour chaque canal.
- **Le diagnostic.** C'est la part des pannes que le système détecte seul, notée DC.
- **Les causes communes.** Surtension, chaleur, copeaux : ce qui abîme les deux canaux à la fois. On les note CCF.
- **Les erreurs systématiques.** Mauvaise spécification, faute de programme, schéma non suivi. Aucun calcul de probabilité ne les attrape.

![Deux architectures : en haut un seul canal, capteur, logique, contacteur ; en bas deux canaux en parallèle qui se surveillent, chacun pouvant arrêter le moteur](img/pls-canaux.svg)

**Sur le schéma.**

- **En haut.** Un contact collé, et l'arrêt n'a plus lieu.
- **En bas.** Chaque canal peut arrêter le moteur. La flèche orange est la surveillance.
- **Interprétation.** Le second canal sauve la première panne. La surveillance empêche d'attendre la deuxième.

## Règle 7 : compter les manœuvres

Cette règle évite de garder dix ans un contacteur prévu pour six.

Un contacteur s'use à chaque manœuvre. Le fabricant donne $B_{10D}$ : le nombre de manœuvres au bout duquel 10 % des composants ont eu une panne dangereuse. On en tire :

$$T_{10D} = \frac{B_{10D}}{n_{op}}$$

$$MTTF_D = \frac{B_{10D}}{0{,}1 \times n_{op}}$$

- $n_{op}$ : le nombre de manœuvres par an ;
- $T_{10D}$ : la durée d'emploi, en années, après laquelle on **remplace** le composant ;
- $MTTF_D$ : la durée moyenne avant une panne dangereuse, en années.

La seconde vaut dix fois la première. Ce n'est pas une durée de vie : à $T_{10D}$, un composant sur dix a déjà eu sa panne dangereuse.

Pour un canal unique, sans diagnostic, l'ordre de grandeur de la $PFH_D$ est l'inverse du $MTTF_D$ exprimé en heures :

$$PFH_D \approx \frac{1}{8\,760 \times MTTF_D}$$

## Règle 8 : vérifier que l'arrêt arrive à temps

Cette règle évite la commande parfaite, placée trop près du danger.

Un PL dit que l'arrêt aura lieu. Il ne dit pas quand. Pour une barrière immatérielle qui détecte une main, le guide [ED 6122 de l'INRS](https://inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6122.pdf) donne la distance au danger :

$$S = K \times (t_1 + t_2) + 8 \times (d - 14)$$

- $S$ : la distance minimale, en mm, jamais sous 100 mm ;
- $K$ : la vitesse d'approche, 2 000 mm/s ;
- $t_1$ : le temps de réponse de la barrière et de la commande, en s ;
- $t_2$ : le temps d'arrêt de la machine, en s ;
- $d$ : la capacité de détection, en mm, au plus 40 mm ; le terme $8 \times (d - 14)$ ne descend pas sous 0.

Le cours [Sécurité d'une machine](securite-machine-marquage-ce.md) l'applique à une cellule. Si le résultat dépasse 500 mm, on peut refaire le calcul avec 1 600 mm/s, sans descendre sous 500 mm.

Ce résultat est un minimum. L'édition 2024 de la norme ISO 13855 ajoute des marges, par exemple pour l'incertitude de mesure. Pour un vrai poste, on demande au fabricant de la barrière un calcul fait avec l'édition en vigueur.

![Barrière immatérielle vue de côté : la main traverse le faisceau, puis avance pendant le temps de réponse et le temps d'arrêt ; la distance entre la barrière et l'outil doit rester supérieure](img/pls-distance.svg)

**Sur le schéma.**

- **Trait orange.** Les faisceaux de la barrière.
- **Flèche bleue.** Le chemin de la main pendant que la machine s'arrête.
- **Interprétation.** Un frein usé allonge $t_2$, donc la flèche. La barrière, elle, n'a pas bougé. On mesure le temps d'arrêt régulièrement.

## Règle 9 : demander des preuves, puis essayer

Cette règle évite le classeur de certificats que personne n'a relié à la machine.

| À demander | À vérifier |
|---|---|
| liste des fonctions, avec leur $PL_r$ | une ligne par porte, barrière et arrêt d'urgence |
| calcul du PL de chaque chaîne | capteur, logique **et** sortie |
| nombre de manœuvres supposé | comparé à la cadence réelle |
| dates de remplacement | reprises dans le plan de maintenance |
| programme de sécurité | version, somme de contrôle, mot de passe |
| rapport d'essais | pannes simulées : fil coupé, court-circuit, contact collé |

À la réception, on provoque les pannes une par une, avec le fournisseur. Un essai de porte sur une machine saine prouve seulement que la machine est saine.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| PL, $PL_r$ | niveau de performance, obtenu et exigé | d |
| SIL | niveau d'intégrité de sécurité | 2 |
| $PFH_D$ | probabilité de panne dangereuse par heure | $2 \times 10^{-7}$ |
| $MTTF_D$ | durée moyenne avant panne dangereuse (ans) | 66 ans |
| $B_{10D}$ | manœuvres pour 10 % de pannes dangereuses | 700 000 |
| $n_{op}$ | manœuvres par an | 105 600 |
| $T_{10D}$ | durée d'emploi avant remplacement (ans) | 6,6 ans |
| DC | part des pannes détectées | 90 % |
| CCF | défaillance de cause commune | surtension |
| $S$ | distance de la barrière au danger (mm) | 500 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Analyse<br/>des risques"] --> B["Fonctions<br/>de sécurité"]
    B --> C["Niveau<br/>exigé"]
    C --> D["Chaîne et<br/>calcul"]
    D --> E["Pannes<br/>simulées"]
    E --> F["Remplacements<br/>planifiés"]
```

L'analyse des risques du cours [Sécurité d'une machine et marquage CE](securite-machine-marquage-ce.md) dit de quoi se protéger. Ce cours dit à quel point la protection doit être sûre.

Le [règlement (UE) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) pose le principe, à l'annexe III : une défaillance de la commande ne doit pas créer de situation dangereuse. Les normes donnent la méthode.

# Exemple travaillé

AeroRive reçoit une cellule robotisée d'ébavurage. L'opérateur ouvre une porte à chaque pièce, toutes les 2 min, pour charger le posage. La cellule tourne 16 h par jour, 220 jours par an. Les valeurs sont inventées.

**Étape 1, décrire.** FS1 : « Quand la porte avant s'ouvre, le robot s'arrête en 0,4 s au plus. Il reste arrêté tant que la porte est ouverte et que l'opérateur n'a pas réarmé. »

**Étape 2, fixer le niveau.** L'équipe répond aux trois questions :

- **Gravité.** Le bras peut écraser un thorax : S2.
- **Exposition.** Trente ouvertures par heure : F2.
- **Évitement.** Près de la porte, le bras est limité à une vitesse lente et l'issue est libre : P1.

Le graphe donne $PL_r$ = **d**. La limitation de vitesse devient à son tour une fonction de sécurité, sinon la réponse P1 ne tient plus.

**Étape 3, compter les manœuvres.** On a $n_{op} = 30 \times 16 \times 220 = 105\,600$ par an.

**Étape 4, vérifier la première offre.** Le fournisseur A coupe le robot avec un seul contacteur, de $B_{10D} = 700\,000$ manœuvres.

$$MTTF_D = \frac{700\,000}{0{,}1 \times 105\,600} \approx 66{,}3 \text{ ans}$$

$$PFH_D \approx \frac{1}{8\,760 \times 66{,}3} \approx 1{,}722 \times 10^{-6}$$

| Partie | $PFH_D$ | PL |
|---|---|---|
| interrupteur de porte codé | $0{,}02 \times 10^{-6}$ | e |
| automate de sécurité | $0{,}015 \times 10^{-6}$ | e |
| un contacteur | $1{,}722 \times 10^{-6}$ | c |
| **ensemble** | $1{,}757 \times 10^{-6}$ | **c** |

Les deux certificats « PL e » n'y changent rien. L'offre A n'atteint pas d.

**Étape 5, vérifier la seconde offre.** Le fournisseur B utilise l'arrêt sûr du couple, intégré au variateur : $0{,}15 \times 10^{-6}$, PL d. La somme vaut $0{,}185 \times 10^{-6}$ par heure. L'ensemble est **d**.

![Deux barres empilées de probabilité de panne dangereuse par heure : l'offre A atteint 1,757 millionième et dépasse la limite d'un millionième du niveau d ; l'offre B atteint 0,185 millionième](img/pls-budget.svg)

**Sur le graphe.**

- **Trait rouge.** La limite du niveau d : un millionième par heure.
- **Barre du haut.** Le contacteur occupe presque tout.
- **Interprétation.** Dans l'offre A, changer l'automate pour un modèle plus cher ne servirait à rien. On agit sur le plus gros morceau.

**Étape 6, provoquer les pannes.** À la réception, on coupe un fil de l'interrupteur : arrêt et défaut affiché. On court-circuite un canal : la porte s'ouvre, le robot s'arrête, et refuse de repartir. On mesure le temps d'arrêt dix fois : 0,31 à 0,34 s.

**Ce que cela représente.**

- **Données.** Trois parties par chaîne, une limite à $10^{-6}$ par heure.
- **Résultat.** On obtient $1{,}757 \times 10^{-6} > 10^{-6}$ pour A, et $0{,}185 \times 10^{-6} < 10^{-6}$ pour B.
- **Interprétation.** B est presque dix fois plus sûre. L'écart ne se voit ni sur la photo ni dans le prix, seulement dans la note de calcul.

Ce programme applique les deux critères aux deux offres :

```python run
LIMITS = [("e", 1e-7), ("d", 1e-6), ("c", 3e-6), ("b", 1e-5), ("a", 1e-4)]
ORDER = "abcde"


def level(pfh):
    """Niveau PL qui correspond à une probabilité par heure."""
    for name, limit in LIMITS:
        if pfh < limit:
            return name
    return "aucun"


def contactor_pfh(b10d, operations_per_year):
    """Un seul canal, sans diagnostic."""
    mttfd_years = b10d / (0.1 * operations_per_year)
    return 1 / (8760 * mttfd_years)


operations = 30 * 16 * 220
offers = {
    "A": [2.0e-8, 1.5e-8, contactor_pfh(700_000, operations)],
    "B": [2.0e-8, 1.5e-8, 1.5e-7],
}
for name, parts in offers.items():
    total = sum(parts)
    weakest = min((level(pfh) for pfh in parts), key=ORDER.index)
    final = min(weakest, level(total), key=ORDER.index)
    shown = f"{total * 1e6:.3f}".replace(".", ",")
    verdict = "convient" if ORDER.index(final) >= 3 else "à revoir"
    print(f"offre {name} : {shown} millionième par heure, PL {final}, {verdict}")
```

# Pièges classiques

> **Piège classique** : noter un composant au lieu d'une chaîne.
>
> **Copie fautive.** « L'automate est PL e, donc l'arrêt du robot est PL e. »
>
> **Diagnostic.** Le contacteur, en bout de chaîne, n'a pas été compté.
>
> **Correction.** On additionne toutes les parties, du capteur à l'organe qui coupe l'énergie.

> **Piège n°2** : lire le $MTTF_D$ comme une durée de vie.
>
> **Copie fautive.** « 66 ans : on ne le changera jamais. »
>
> **Diagnostic.** Un composant sur dix a sa panne dangereuse avant 6,6 ans.
>
> **Correction.** On remplace à $T_{10D}$, dix fois plus tôt que le $MTTF_D$.

> **Piège n°3** : répondre au graphe en comptant déjà la protection.
>
> **Copie fautive.** « Il y a une porte, donc l'opérateur n'est jamais exposé : F1. »
>
> **Diagnostic.** On juge justement ce qui arrive si la porte ne protège plus.
>
> **Correction.** On imagine la machine sans cette protection, puis on répond.

> **Piège n°4** : doubler sans surveiller.
>
> **Copie fautive.** « Deux contacteurs en série : l'affaire est réglée. »
>
> **Diagnostic.** Le premier se colle, personne ne le voit, et il n'en reste qu'un.
>
> **Correction.** On relit l'état des deux contacteurs à chaque cycle, et l'on interdit le redémarrage si l'un reste collé.

> **Piège n°5** : oublier le temps d'arrêt.
>
> **Copie fautive.** « Barrière PL e à 200 mm de l'outil : conforme. »
>
> **Diagnostic.** À 2 000 mm/s, la main parcourt 200 mm en 0,1 s. La machine met plus longtemps à s'arrêter.
>
> **Correction.** On mesure le temps d'arrêt, puis on calcule la distance.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fonction de sécurité ou non ?

**Difficulté : 1/5**

Dire si la panne de cette action augmente aussitôt le risque pour une personne.

- **a.** Le capot de la scie s'ouvre, la lame freine.
- **b.** L'écran affiche le nombre de pièces.
- **c.** En réglage, le bras est limité à une vitesse lente.
- **d.** Le convoyeur s'arrête quand le bac est plein.
- **e.** Un appui sur l'arrêt d'urgence coupe la presse.

**Solution**

| Cas | Fonction de sécurité ? | Pourquoi |
|---|---|---|
| a | oui | sinon, la main atteint une lame qui tourne |
| b | non | une erreur de compte ne blesse pas |
| c | oui | le régleur est près du bras |
| d | en général non | les pièces tombent ; à revoir si elles sont lourdes et si quelqu'un passe dessous |
| e | oui | elle complète les autres protections |

**À retenir.** On pose toujours la même question : « Si cela ne marche plus, qui est en danger ? »

## Exercice 2 — Lire le graphe

**Difficulté : 2/5**

Donner $PL_r$ et le SIL voisin.

- **a.** Pince de table : coincement léger, à chaque pièce, mouvement lent et visible.
- **b.** Presse : écrasement de la main, à chaque pièce, fermeture en 0,1 s.
- **c.** Trappe de graissage : entraînement par une chaîne, ouverte deux fois par an, départ possible sans prévenir et sans recul.
- **d.** Porte de cellule : heurt grave, une entrée par semaine de quelques secondes, bras lent, issue libre.

**Solution**

| Cas | S, F, P | $PL_r$ | SIL |
|---|---|---|---|
| a | S1, F2, P1 | b | 1 |
| b | S2, F2, P2 | e | 3 |
| c | S2, F1, P2 | d | 2 |
| d | S2, F1, P1 | c | 1 |

Pour c, deux ouvertures par an donnent F1. Le niveau reste élevé, car la blessure est grave et l'on ne peut pas s'écarter.

## Exercice 3 — Un organe de plus

**Difficulté : 3/5**

La cellule de l'offre B reçoit une vanne hydraulique. L'ouverture de la porte doit aussi couper cette vanne, qui porte un second mouvement dangereux. L'intégrateur ajoute la vanne à la même chaîne : $0{,}9 \times 10^{-6}$ par heure, PL d.

1. Quel est le PL de sa partie la plus faible ?
2. Calculer la somme. Quel PL obtient-on ?
3. L'intégrateur propose de traiter deux chaînes : « porte et robot », « porte et vanne ». Calculer chaque PL. Est-ce de la triche ?

**Solution**

1. **d** : toutes les parties sont en d ou en e.

2. $0{,}185 + 0{,}9 = 1{,}085$ millionième par heure. On dépasse 1 : l'ensemble tombe à **c**. Aucun maillon n'est pourtant sous d.

3. Porte et robot : 0,185, donc d. Porte et vanne : $0{,}02 + 0{,}015 + 0{,}9 = 0{,}935$, donc d, de justesse. C'est légitime si les deux dangers sont distincts, à des endroits différents. Si une même personne est exposée aux deux en même temps, on les juge ensemble. On l'écrit dans l'analyse des risques.

**À retenir.** À 6 % de la limite, une petite hausse de cadence change la réponse. On demande une vanne plus sûre.

## Exercice 4 — Quand remplacer ?

**Difficulté : 3/5**

Un contacteur a $B_{10D} = 2\,000\,000$ manœuvres. Il en fait 2 par minute, 16 h par jour, 220 jours par an.

1. Calculer $n_{op}$, puis $T_{10D}$ et $MTTF_D$.
2. Estimer la $PFH_D$ d'un canal unique, puis le PL.
3. L'atelier passe à une seule équipe de 8 h. Que deviennent ces durées ?
4. « Chez le voisin, il tient depuis 8 ans. » Que répondre ?

**Solution**

1. On a $n_{op} = 2 \times 60 \times 16 \times 220 = 422\,400$ par an. Puis $T_{10D} = 2\,000\,000/422\,400 \approx 4{,}7$ ans, et $MTTF_D \approx 47$ ans.

2. $PFH_D \approx 1/(8\,760 \times 47{,}3) \approx 2{,}4 \times 10^{-6}$ par heure : PL **c**, si le reste de la chaîne suit.

3. Deux fois moins de manœuvres, donc deux fois plus de temps : 9,5 ans et 95 ans.

4. « Combien de manœuvres par jour, chez lui ? » Un cas qui tient ne dit rien des autres. Et un contact à moitié collé fonctionne très bien, jusqu'au jour où il faut couper.

## Exercice 5 — Une note de calcul à relire

**Difficulté : 3/5**

> **Note du fournisseur.** Tous les composants sont PL e : la machine est donc PL e. Le niveau a été choisi en tenant compte de la porte, d'où F1. Le contacteur a un $MTTF_D$ de 80 ans : garanti à vie. Les essais seront faits machine neuve, en ouvrant la porte. Le programme de sécurité n'est pas protégé.

1. Relever cinq défauts.
2. Récrire la première phrase.
3. Proposer deux essais utiles.

**Solution**

1. Une machine n'a pas de PL : chaque fonction a le sien. Des composants « e » ne font pas une chaîne « e ». Le graphe a été lu avec la protection déjà en place. Le $MTTF_D$ est pris pour une durée de vie, sans nombre de manœuvres. Aucune panne n'est simulée. Le programme est ouvert à tous.

2. « FS1, arrêt du robot à l'ouverture de la porte : $PL_r$ = d. Somme des trois parties : … par heure. PL obtenu : d. Hypothèse : 105 600 manœuvres par an. »

3. Couper un fil du capteur de porte. Bloquer un contacteur en position fermée, puis demander l'arrêt. Chaque fois, on attend trois choses : l'arrêt, le défaut affiché, le refus de repartir.

## Exercice 6 — La barrière et le frein

**Difficulté : 4/5**

Une barrière immatérielle détecte à partir de $d = 30$ mm. Elle répond en 0,03 s avec sa commande. La presse s'arrête en 0,19 s.

1. Calculer $S$ avec $K = 2\,000$ mm/s.
2. A-t-on le droit de refaire le calcul avec 1 600 mm/s ? Quelle distance retenir ?
3. On installe la barrière à 500 mm. Trois ans plus tard, la presse s'arrête en 0,32 s. Quelle distance faudrait-il ?
4. Le PL de la fonction a-t-il changé ? Que mettre en place ?

**Solution**

1. $S = 2\,000 \times 0{,}22 + 8 \times (30 - 14) = 440 + 128 = 568$ mm.

2. Oui, car 568 dépasse 500. On trouve $1\,600 \times 0{,}22 + 128 = 480$ mm. Mais on ne descend pas sous 500 : on retient **500 mm**.

3. Avec 2 000 mm/s : $2\,000 \times 0{,}35 + 128 = 828$ mm. Avec 1 600 mm/s : $1\,600 \times 0{,}35 + 128 = 688$ mm. Il manque **188 mm**.

4. Le calcul de $PFH_D$ n'a pas bougé d'un chiffre, et la main arrive pourtant avant l'arrêt. On mesure le temps d'arrêt périodiquement, avec une limite écrite. À 500 mm, elle vaut $(500 - 128)/1\,600 - 0{,}03 \approx 0{,}20$ s.

## Exercice 7 — Deux freins, et si on les teste ? (exercice pivot : les probabilités)

**Difficulté : 5/5**

Un contacteur a 1 chance sur 100 de se coller dans l'année. On veut arrêter un moteur, sur un parc d'un million de machines.

**Rappel.** Si deux événements sont indépendants, la probabilité qu'ils arrivent tous les deux est le produit des deux probabilités. Voir le cours [Probabilités conditionnelles](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md).

1. Avec un seul contacteur, combien de machines perdent la protection dans l'année ?
2. Avec deux contacteurs, jamais testés, combien ?
3. On teste chaque mois, et l'on répare aussitôt. La protection est perdue si les deux se collent le même mois. Combien de machines ?
4. Dans 2 % des cas, la cause du collage touche les deux à la fois. Combien de machines cela ajoute-t-il ?
5. Quelqu'un propose un test chaque jour. Qu'en penser ?

**Solution**

1. $0{,}01 \times 1\,000\,000 = 10\,000$ machines.

2. Il faut que les deux se collent : $0{,}01 \times 0{,}01 = 10^{-4}$, soit 100 machines.

3. La probabilité de collage en un mois vaut environ $0{,}01/12$. Pour les deux, le même mois : $(0{,}01/12)^2$. L'année compte 12 mois :

   $$12 \times \left(\frac{0{,}01}{12}\right)^2 = \frac{0{,}01^2}{12} \approx 8{,}3 \times 10^{-6}$$

   Cela fait environ 8 machines. Le test mensuel divise le risque par 12.

4. $0{,}02 \times 0{,}01 = 2 \times 10^{-4}$, soit **200 machines**. Le total passe à 208.

5. Le test quotidien ramènerait 8 machines à moins d'une. Il en resterait 200. On travaille maintenant sur la cause commune : deux marques différentes, une protection contre les surtensions, une armoire plus fraîche.

![Exercice 7 : machines qui perdent la protection par an, sur un million, en échelle logarithmique : 10 000 avec un canal, 100 avec deux canaux, 8 avec un test mensuel, 208 quand on ajoute 2 % de causes communes](img/pls-ex-canaux.svg)

**Sur le graphe.**

- **Échelle.** Chaque graduation vaut dix fois la précédente.
- **Trois premiers points.** Doubler, puis tester, fait descendre le risque.
- **Dernier point.** La cause commune le fait remonter.
- **Interprétation.** À partir d'un certain soin, le hasard ne domine plus. C'est la raison d'être de la rubrique CCF dans la norme.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Inès affirme : « Trois composants PL d donnent toujours une chaîne PL d. » Vrai ou faux ? Justifiez.
2. Blessure grave, exposition rare, évitement possible. Quel niveau exiger ?
3. Un contacteur a $B_{10D} = 1\,000\,000$ et fait 200 000 manœuvres par an. Quand le remplacer ?
4. Une machine s'arrête en 0,1 s, la commande répond en 0,05 s, la barrière détecte 14 mm. Quelle distance ?
5. Cette question vient du cours sur les automatismes. Pourquoi l'arrêt d'urgence ne dépend-il pas du programme normal ?

**Solution**

1. **Faux.** La somme peut dépasser $10^{-6}$ par heure, par exemple avec trois fois $0{,}4 \times 10^{-6}$. À revoir : [Règle 5](#regle-5-calculer-le-niveau-de-l-ensemble).
2. **c** : S2, F1, P1. À revoir : [Règle 2](#regle-2-fixer-le-niveau-exige-avec-le-graphe).
3. **Au bout de 5 ans** au plus tard : $1\,000\,000/200\,000 = 5$. À revoir : [Règle 7](#regle-7-compter-les-man-uvres).
4. **300 mm** : $2\,000 \times 0{,}15 + 0 = 300$. À revoir : [Règle 8](#regle-8-verifier-que-l-arret-arrive-a-temps).
5. **Une erreur ou un blocage du programme ne doit pas empêcher l'arrêt.** À revoir : [Automatismes d'une machine](automatismes-grafcet-modes-marche.md).

## L'essentiel

- On note une fonction entière, du capteur à la coupure.
- Le graphe pose trois questions : gravité, exposition, évitement, sans compter la protection.
- L'ensemble vaut le plus mauvais des deux critères : maillon faible, ou somme.
- Les probabilités s'additionnent le long de la chaîne :
  - $\boldsymbol{PFH_D = PFH_{D1} + PFH_{D2} + PFH_{D3}}$
- On remplace un contacteur à :
  - $\boldsymbol{T_{10D} = \dfrac{B_{10D}}{n_{op}}}$
- Deux canaux ne servent que si l'on détecte la première panne.
- Un PL ne dit rien du temps d'arrêt : on le mesure.
- À la réception, on provoque les pannes.
- Image mentale : le vélo. Deux freins, un essai avant la descente, et de la prudence sous la pluie.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Décrire une fonction | déclencheur, danger, action, délai, reprise | Règle 1 |
| Fixer le niveau exigé | graphe S, F, P | Règle 2 |
| Passer de PL à SIL | b et c : 1 ; d : 2 ; e : 3 | Règle 3 |
| Découper | entrée, logique, sortie | Règle 4 |
| Vérifier la chaîne | maillon faible, puis somme | Règle 5 |
| Juger une architecture | canaux, durée, diagnostic, causes communes | Règle 6 |
| Planifier un remplacement | manœuvres prévues ÷ manœuvres par an | Règle 7 |
| Placer une barrière | vitesse × temps total + supplément | Règle 8 |
| Réceptionner | calcul relu et pannes simulées | Règle 9 |

# Ressources et liens

## Sources du cours

- [Sécurité des machines, principes de conception des systèmes de commande, ED 6310 (INRS)](https://inrs.fr/dam/jcr:8a0b454f-146f-4bfb-b56e-b5479f90f081/ed6310.pdf) : graphe de risque, niveaux PL et SIL, calcul du niveau d'ensemble.
- [Sécurité des équipements de travail, prévention des risques mécaniques, ED 6122 (INRS)](https://inrs.fr/dam/inrs/CataloguePapier/ED/TI-ED-6122.pdf) : distance d'une barrière immatérielle.
- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : annexe III, point 1.2.1, sécurité et fiabilité des systèmes de commande.
- [Décision d'exécution (UE) 2024/1329 (EUR-Lex)](https://eur-lex.europa.eu/eli/dec_impl/2024/1329/oj) : l'édition 2023 de la norme EN ISO 13849-1 remplace celle de 2015.
- [Quatrième édition de la norme EN ISO 13849-1 (assurance sociale allemande des accidents, DGUV, en anglais)](https://publikationen.dguv.de/widgets/pdf/download/article/4894) : ce qui change, et les valeurs B10D et T10D.
- [Calcul du MTTFD à partir du B10D (APEM, en anglais)](https://apem.com/faq/b10d-definition-calculation-and-applications) : formule donnée par un fabricant de boutons.

## Vidéos et liens

- [Vidéos : niveau de performance PL et norme ISO 13849 (YouTube)](https://www.youtube.com/results?search_query=niveau+de+performance+PL+ISO+13849+s%C3%A9curit%C3%A9+machine)
- [Vidéos : barrière immatérielle et distance de sécurité (YouTube)](https://www.youtube.com/results?search_query=barri%C3%A8re+immat%C3%A9rielle+distance+de+s%C3%A9curit%C3%A9)
- [Fiabilité](../../mathematiques/fil-4-statistiques/fiabilite.md) : taux de défaillance, durée moyenne, systèmes en série.
- [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md) : protéger aussi le programme de sécurité.
