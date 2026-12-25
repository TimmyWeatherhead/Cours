---
id: Timmy-IND-ACQ-AGRA-001
titre: Automatismes d'une machine, Grafcet et modes de marche
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, automatisme, grafcet, automate, gemma, modes-de-marche]
metiers: [Acquisition de moyens industriels, Automatisme, Maintenance, Méthodes, Chef de projet]
ordre: 15
resume: Une machine automatique passe son temps à attendre un signal, puis à faire le geste suivant. Le cours apprend à lire et à écrire un Grafcet, à comprendre le cycle d'un automate et ses quelques millisecondes de retard, puis à prévoir ce que fait la machine quand on l'arrête, qu'on la règle ou qu'elle tombe en panne.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : norme IEC 60848 (langage de spécification Grafcet) et guide d'étude des modes de marches et d'arrêts (GEMMA)** · **Vient de** : [Le diagramme de blocs](../fil-2-analyse-technique/diagramme-de-blocs.md), [Implanter un atelier](implanter-un-atelier.md) · **Sert à** : [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md), [AMDEC du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.08 « Ingénierie des systèmes cyberphysiques » (systèmes automatisés industriels, spécification Grafcet, mise en œuvre d'un système de commande)

**À la fin de ce cours, vous saurez :**

- reconnaître les éléments d'un Grafcet et le faire évoluer (exercices 1 et 2) ;
- écrire un Grafcet, avec des tâches en parallèle (exercices 3 et 4) ;
- corriger une spécification (exercice 5) ;
- prévoir les modes de marche et d'arrêt (exercice 6) ;
- calculer le retard d'un automate (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Ce cours sert à spécifier et à réceptionner un automatisme. Les parties qui protègent les personnes suivent d'autres règles, vues dans le cours [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md).

# Ce que la méthode représente

## Le lave-linge ne réfléchit pas, il attend

Vous fermez le hublot et vous appuyez sur Départ. Le lave-linge se remplit. Quand l'eau atteint le bon niveau, il lave. Au bout de 40 minutes, il vidange. Quand la cuve est vide, il essore. Puis il attend le prochain linge.

À chaque moment, il fait **une chose** et il guette **un signal**. Le signal arrive, il passe à la suite.

Un **Grafcet** dessine exactement cela. Les carrés sont les **étapes** : ce que la machine fait. Les petits traits sont les **transitions** : le signal qui permet d'avancer.

![Grafcet du lave-linge : étape 1 attendre, puis hublot fermé et départ ; étape 2 remplir, puis niveau atteint ; étape 3 laver, puis 40 minutes ; étape 4 vidanger, puis cuve vide ; étape 5 essorer, puis 8 minutes et retour à l'étape 1](img/aut-lave-linge.svg)

**Sur le schéma.**

- **Carré double.** L'étape de départ, active à la mise sous tension.
- **Rectangle à droite.** L'action faite pendant l'étape.
- **Trait horizontal.** La transition, avec la condition écrite à côté.
- **Interprétation.** Si le niveau n'est jamais atteint, la machine reste en étape 2. On sait donc où chercher la panne : robinet fermé ou capteur en défaut.

::: facile
La machine fait une chose à la fois.
Elle attend un signal.
Le signal arrive : elle fait la chose suivante.
Un Grafcet est le dessin de cette suite.
:::

## Ce qui commande, ce qui agit

Un système automatisé a deux moitiés. La **partie opérative** bouge : moteurs, vérins, pinces. La **partie commande** décide : c'est souvent un **automate programmable industriel** (API), un ordinateur robuste logé dans l'armoire.

Entre les deux passent des fils. Les **entrées** apportent les nouvelles : capteurs et boutons. Les **sorties** portent les ordres : moteurs, vannes et voyants.

::: facile
Les capteurs disent ce qui se passe.
L'automate décide.
Les moteurs et les vérins font le travail.
:::

## Quand le dessin aide, quand il gêne

| Situation | Le Grafcet… | Quoi faire |
|---|---|---|
| Machine à cycle : presse, palettiseur | **aide beaucoup** | un Grafcet par sous-ensemble |
| Panne sur une ligne | **aide** : l'étape active dit ce qui est attendu | l'afficher sur l'écran de la machine |
| Température à tenir constante | **gêne** : rien ne s'enchaîne | cours sur les [asservissements](../../physique/fil-5-electricite-signaux/asservissements.md) |
| Arrêt d'urgence | **ne suffit pas** : une protection ne dépend pas du programme normal | circuit de sécurité séparé |

::: facile
Le Grafcet sert pour une suite de gestes.
Il aide aussi à trouver une panne.
La protection des personnes a son propre circuit.
:::

> **À retenir** : une étape fait, une transition attend. On écrit ce que la machine doit faire avant de choisir l'automate, et l'on prévoit aussi l'arrêt.

# Les règles et les outils

## Règle 1 : lister les entrées et les sorties

Cette règle évite le programme où « capteur 7 » vaut 1 quand il ne voit rien.

Chaque ligne donne un nom, un sens et l'état au repos :

| Repère | Rôle | Vaut 1 quand… |
|---|---|---|
| `dcy` | bouton de départ du cycle | on appuie |
| `cp` | capteur de présence | une pièce est là |
| `s0` | capteur du vérin | la pince est ouverte |
| `s1` | capteur du vérin | la pince est serrée |
| `SERRER` | sortie, vérin de la pince | ordre de serrer |

On note aussi ce qui se passe **si le fil est coupé**. Un capteur débranché vaut 0. Pour une fin de course de protection, ce 0 doit donc vouloir dire « danger ».

## Règle 2 : alterner étape et transition

Cette règle évite les dessins qui ressemblent à un Grafcet, mais que personne ne lit de la même façon.

- **Étape.** Un carré numéroté. Elle est active ou inactive.
- **Étape initiale.** Un carré double. Elle est active au départ.
- **Action.** Un rectangle collé à l'étape. L'ordre dure tant que l'étape est active.
- **Transition.** Un trait qui coupe la liaison entre deux étapes.
- **Réceptivité.** La condition écrite à droite de la transition. Elle est vraie ou fausse.

Deux étapes ne se suivent jamais directement, deux transitions non plus. On note `X3` l'état de l'étape 3 : 1 si elle est active, 0 sinon.

Dans une réceptivité, le point veut dire **et**, le plus veut dire **ou**, la barre au-dessus veut dire **non**. Ainsi `dcy · cp` demande le bouton **et** la pièce.

## Règle 3 : appliquer les cinq règles d'évolution

Cette règle évite les discussions du type « à mon avis, elle repart ».

1. **Départ.** Au début, seules les étapes initiales sont actives.
2. **Franchissement.** Une transition est franchie si toutes les étapes juste avant sont actives **et** si sa réceptivité est vraie. Elle est alors franchie obligatoirement.
3. **Évolution.** Le franchissement active toutes les étapes juste après et désactive toutes celles juste avant, en même temps.
4. **Simultanéité.** Plusieurs transitions franchissables sont franchies ensemble.
5. **Priorité.** Une étape activée et désactivée au même instant reste active.

La règle 2 contient le piège le plus fréquent. Un capteur peut bien passer à 1 : si l'étape d'avant n'est pas active, il ne se passe rien.

## Règle 4 : choisir, ou faire en même temps

Cette règle évite deux branches qui partent ensemble alors qu'une seule était voulue.

| Structure | Dessin | Sens | Précaution |
|---|---|---|---|
| **choix** (divergence en OU) | un trait simple, puis une transition par branche | on prend une branche | conditions exclusives |
| **parallèle** (divergence en ET) | une transition, puis un double trait | toutes les branches partent | on les attend toutes à la fin |

Pour rendre deux conditions exclusives, on ajoute « et pas l'autre ». Si une pièce peut être grande ou petite, on écrit `grande` d'un côté et `non grande` de l'autre.

En parallèle, la durée est celle de la branche **la plus longue**, puisqu'on attend tout le monde.

## Règle 5 : donner une durée

Cette règle évite la colle qui n'a pas eu le temps de prendre.

La condition `3 s / X3` devient vraie 3 secondes après l'activation de l'étape 3. Si l'étape s'arrête avant, le compte repart de zéro.

Un temps ne remplace pas un capteur. « Attendre 2 s, la pince sera fermée » marche le jour de l'essai. Le jour où l'air manque, la machine perce une pièce qui n'est pas tenue.

On utilise aussi une durée pour surveiller : si `s1` n'arrive pas en 2 s, un défaut s'affiche.

## Règle 6 : compter avec le cycle de l'automate

Cette règle évite de s'étonner qu'une pièce rapide passe sans être vue.

L'automate répète sans fin trois tâches : **lire** toutes les entrées, **calculer** le programme, **écrire** toutes les sorties. Un tour dure quelques millisecondes : c'est le **temps de cycle automate** $t_a$.

Entre deux lectures, il ne regarde pas. Un signal plus court qu'un tour peut lui échapper.

![Chronogramme de trois tours d'automate de 20 ms : une entrée qui change juste avant une lecture donne une sortie 21 ms plus tard ; une entrée qui change juste après une lecture donne une sortie 39 ms plus tard](img/aut-retard.svg)

**Sur le schéma.**

- **Traits verticaux.** L'automate lit ses entrées, une fois par tour.
- **Cas vert.** Le signal arrive juste avant une lecture : 21 ms.
- **Cas rouge.** Il arrive juste après : il attend presque un tour de plus, soit 39 ms.
- **Interprétation.** Le même capteur et le même programme donnent deux retards. On ne peut pas régler ce hasard, on peut seulement le borner.

::: demonstration Le retard d'un automate est compris entre un et deux cycles

**Données.** Un automate répète un cycle de durée constante $t_a$, en ms. Il lit les entrées au début du cycle et écrit les sorties à la fin. Le temps de lecture et d'écriture est négligé.

**On cherche.** Le temps $r$ qui sépare le changement d'une entrée et la réaction de la sortie.

**Raisonnement.** Démonstration directe. L'entrée change un temps $u$ après une lecture, avec $0 < u \leq t_a$.

La lecture suivante a lieu $t_a - u$ plus tard. C'est l'attente. Cette lecture ouvre un cycle, et la sortie est écrite à la fin de celui-ci, donc $t_a$ plus tard.

On additionne l'attente et le cycle :

$$r = (t_a - u) + t_a = 2\,t_a - u$$

Comme $u$ va de 0 exclu à $t_a$, le retard $r$ va de $t_a$ à $2\,t_a$ exclu.

**Conclusion.** On a $t_a \leq r < 2\,t_a$, en ms. Pour un calcul prudent, on compte deux cycles.

**Source.** [Vérification d'un système temporisé avec UPPAAL, temps de réaction d'un automate (ENS Paris-Saclay)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf)

:::

On ajoute le filtre du capteur et le temps du relais ou de la vanne. Un **chien de garde** arrête l'automate si un tour dure trop longtemps.

## Règle 7 : prévoir les modes de marche et d'arrêt

Cette règle évite la machine parfaite en production, et impossible à dégager quand une pièce se coince.

Le **GEMMA** est une grille d'états possibles, classés en trois familles. On garde ceux dont la machine a besoin :

| Famille | États courants | Ce que fait la machine |
|---|---|---|
| **F**, fonctionnement | F1 production normale | le cycle automatique |
| | F2 préparation, F3 clôture | chauffer avant, vider après |
| | F4 vérification dans le désordre | commandes une par une, en manuel |
| **A**, arrêt | A1 arrêt dans l'état initial | elle attend, prête |
| | A2 arrêt demandé en fin de cycle | elle finit la pièce, puis s'arrête |
| | A5 préparation après défaillance, A6 retour à l'état initial | on dégage, puis elle revient au départ |
| **D**, défaillance | D1 arrêt d'urgence | elle se met en sécurité |
| | D2 diagnostic | on cherche la cause |

![Six états du GEMMA reliés par des flèches : A1 attente vers F1 production, F1 vers A2 fin de cycle puis A1 ; F1 vers D1 arrêt d'urgence, puis A5 dégager, A6 retour au départ et A1](img/aut-gemma.svg)

**Sur le schéma.**

- **Boucle verte.** La journée normale : A1, F1, A2, A1.
- **Boucle rouge.** Après un arrêt d'urgence : D1, A5, A6, A1. On peut arriver en D1 depuis **tous** les états.
- **Interprétation.** Aucune flèche ne va de D1 à F1. On ne reprend jamais la production directement.

## Règle 8 : séparer l'arrêt d'urgence du programme

Cette règle évite de confier la main d'une personne à une ligne de code modifiée la veille.

- **Le circuit de sécurité coupe l'énergie dangereuse** sans attendre le Grafcet. Le programme en est seulement informé.
- **Déverrouiller le bouton ne relance rien.** Il faut ensuite un ordre de départ volontaire.
- **Couper n'est pas toujours protéger.** Une pince qui s'ouvre sans air lâche sa pièce. On choisit ce qui reste tenu.

Le [règlement (UE) 2023/1230](https://eur-lex.europa.eu/eli/reg/2023/1230/oj), à l'annexe III, fixe ces exigences pour les machines neuves. Le niveau de fiabilité du circuit se calcule dans le [cours suivant](fiabilite-commandes-securite.md).

## Règle 9 : écrire ce que l'on veut recevoir

Cette règle évite l'armoire livrée avec un programme verrouillé, sans commentaire ni copie.

| À demander | À vérifier à la réception |
|---|---|
| liste des entrées et des sorties | dix points tirés au hasard, testés un par un |
| Grafcets à jour | faire un cycle en suivant le dessin du doigt |
| tableau des modes | essayer chaque état, et chaque passage |
| messages de défaut | débrancher un capteur, lire l'écran |
| programme source, commenté, avec ses droits | l'ouvrir sur le poste de la maintenance |
| copie de sauvegarde | la recharger une fois, pour de vrai |

Le cours [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md) ajoute les comptes et les accès à distance.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Étape, `X3` | ce que fait la machine ; état de l'étape 3 | 1 si active |
| Transition | passage d'une étape à la suivante | trait horizontal |
| Réceptivité | condition de la transition | `dcy · cp` |
| Situation | ensemble des étapes actives | étapes 4 et 6 |
| API | automate programmable industriel | dans l'armoire |
| $t_a$ | temps de cycle de l'automate (ms) | 20 ms |
| $r$ | retard entre l'entrée et la sortie (ms) | de 20 à 40 ms |
| `3 s / X3` | vrai 3 s après l'activation de l'étape 3 | marquage |
| GEMMA | guide d'étude des modes de marches et d'arrêts | A1, F1, D1 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Diagramme<br/>de blocs"] --> B["Entrées<br/>et sorties"]
    B --> C["Grafcet et<br/>modes"]
    C --> D["Commandes<br/>de sécurité"]
    C --> E["Consultation"]
    D --> E
    E --> F["Essais de<br/>réception"]
```

Le [diagramme de blocs](../fil-2-analyse-technique/diagramme-de-blocs.md) montre ce qui circule entre les organes. Le Grafcet ajoute l'ordre et les conditions.

La durée d'un tour de Grafcet donne le temps de cycle, dont le cours [Calculer la capacité d'une ligne](calculer-capacite-ligne.md) a besoin.

# Exemple travaillé

AeroRive achète un poste qui grave un numéro sur chaque carter. L'opérateur pose la pièce et appuie sur Départ. La machine serre, grave, desserre, puis évacue la pièce sur un convoyeur. Les valeurs sont inventées.

**Étape 1, lister les entrées et les sorties.**

| Entrées | Sorties |
|---|---|
| `dcy` : départ · `cp` : pièce présente | `SERRER` : pince fermée tant que l'ordre dure |
| `s1` : pince serrée · `s0` : pince ouverte | `DESCENDRE`, `MONTER` : tête de gravure |
| `bas`, `haut` : position de la tête | `GRAVER` · `ÉVACUER` : convoyeur |

**Étape 2, dessiner.** On raconte le cycle à voix haute, une étape par phrase.

![Grafcet du poste de gravure en sept étapes : attendre, serrer, descendre, graver 3 secondes, monter, desserrer, évacuer ; l'ordre de serrage est maintenu de l'étape 2 à l'étape 5](img/aut-gravure.svg)

**Sur le schéma.**

- **Étape 1.** Il faut le bouton **et** la pièce : `dcy · cp`.
- **Étapes 2 à 5.** `SERRER` est répété. S'il manquait à l'étape 4, la pince s'ouvrirait en pleine gravure.
- **Étape 7.** On attend que la pièce soit partie. Sans cette condition, un second appui graverait la même pièce deux fois.
- **Interprétation.** Chaque geste se termine par un capteur, sauf la gravure, qui dure 3 s.

**Étape 3, compter le temps.** Mesures sur une machine semblable :

| Serrer | Descendre | Graver | Monter | Desserrer | Évacuer | Total |
|---|---|---|---|---|---|---|
| 0,5 s | 0,8 s | 3 s | 0,8 s | 0,5 s | 2 s | 7,6 s |

L'opérateur met 5 s pour poser la pièce. Un carter sort donc toutes les 12,6 s.

**Étape 4, gagner sans accélérer.** Desserrer peut commencer pendant que la tête remonte, une fois l'outil dégagé. On gagne 0,5 s. L'opérateur peut aussi préparer la pièce suivante pendant la gravure, avec un second posage. Là, on gagne presque 5 s.

**Étape 5, prévoir les ennuis.**

| Ce qui arrive | Ce que fait la machine | Repère |
|---|---|---|
| fin d'équipe | elle finit la pièce, puis attend | A2, puis A1 |
| `s1` absent après 2 s | elle desserre et affiche « pince non serrée » | D2 |
| arrêt d'urgence en pleine gravure | la tête et l'outil s'arrêtent, la pince **reste serrée** | D1 |
| reprise | l'opérateur dégage, demande le retour au départ, puis appuie | A5, A6, A1 |
| nouveau numéro à régler | chaque mouvement à la main, vitesse lente | F4 |

**Étape 6, essayer.** Pendant la recette, on débranche `s1`. La machine affiche bien le défaut. On débranche ensuite `cp` : elle attend sans rien dire. L'équipe fait ajouter un message après 30 s.

**Ce que cela représente.**

- **Données.** 7,6 s de machine et 5 s de pose, sans second posage.
- **Résultat.** On sort $3\,600/12{,}6 \approx 285$ carters par heure. Sept étapes et cinq situations anormales tiennent sur une page.
- **Interprétation.** Le message manquant a coûté une ligne de programme. Trouvé six mois plus tard, il aurait coûté des appels à la maintenance.

Ce programme applique les règles d'évolution à la liste des signaux reçus :

```python run
STEPS = [  # étape avant, signaux attendus, étape après, action après
    (1, {"dcy", "cp"}, 2, "serrer"),
    (2, {"s1"}, 3, "descendre"),
    (3, {"bas"}, 4, "graver"),
    (4, {"3 s"}, 5, "monter"),
    (5, {"haut"}, 6, "desserrer"),
    (6, {"s0"}, 7, "évacuer"),
    (7, {"cp absent"}, 1, "attendre"),
]


def evolve(active, signals):
    """Applique une fois les règles de franchissement."""
    for before, expected, after, action in STEPS:
        if before == active and expected <= signals:
            return after, action
    return active, None


HISTORY = [
    {"dcy"},          # le bouton, sans la pièce
    {"dcy", "cp"},
    {"cp", "bas"},    # signal arrivé trop tôt
    {"cp", "s1"},
    {"cp", "bas"},
    {"cp", "3 s"},
    {"cp", "haut"},
    {"cp", "s0"},
    {"cp absent"},
]
step = 1
for signals in HISTORY:
    new_step, action = evolve(step, signals)
    seen = " + ".join(sorted(signals))
    if action is None:
        print(f"{seen} : reste en étape {step}")
    else:
        print(f"{seen} : étape {step} vers {new_step}, {action}")
    step = new_step
```

# Pièges classiques

> **Piège classique** : croire qu'un capteur fait avancer la machine à tout moment.
>
> **Copie fautive.** « `bas` vaut 1, donc on passe à l'étape 4. »
>
> **Diagnostic.** L'étape 3 n'est pas active. La transition n'est pas validée.
>
> **Correction.** On vérifie deux choses : l'étape d'avant est active, et la condition est vraie.

> **Piège n°2** : oublier de maintenir un ordre.
>
> **Copie fautive.** « `SERRER` à l'étape 2 : la pièce est tenue pour la suite. »
>
> **Diagnostic.** L'ordre s'arrête avec l'étape 2. La pince s'ouvre à l'étape 3.
>
> **Correction.** On répète l'ordre à chaque étape où la pièce doit être tenue.

> **Piège n°3** : remplacer un capteur par une durée.
>
> **Copie fautive.** « On attend 2 s : la pince sera serrée. »
>
> **Diagnostic.** Avec un air trop faible, elle ne le sera pas.
>
> **Correction.** On attend le capteur `s1`. La durée sert à signaler qu'il tarde.

> **Piège n°4** : dessiner seulement la journée où tout va bien.
>
> **Copie fautive.** « Le Grafcet de production est fini, l'automatisme est spécifié. »
>
> **Diagnostic.** Personne ne sait comment dégager une pièce coincée.
>
> **Correction.** On passe la grille du GEMMA en revue, état par état.

> **Piège n°5** : repartir dès que l'arrêt d'urgence est déverrouillé.
>
> **Copie fautive.** « On tire le bouton, et le cycle reprend où il en était. »
>
> **Diagnostic.** Quelqu'un a peut-être encore les mains dans la machine.
>
> **Correction.** Dégager, revenir au départ, puis donner un ordre de marche volontaire.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Étape ou transition ?

**Difficulté : 1/5**

Un portail automatique s'ouvre avec une télécommande. Classer chaque phrase : étape (il fait quelque chose) ou réceptivité (il attend quelque chose).

- **a.** Le moteur ouvre le portail.
- **b.** Le portail est ouvert en grand.
- **c.** 20 secondes sont passées.
- **d.** Le moteur ferme le portail.
- **e.** Quelqu'un appuie sur la télécommande.

**Solution**

| Phrase | Nature | Indice |
|---|---|---|
| a | étape | un verbe d'action, cela dure |
| b | réceptivité | un capteur le dit |
| c | réceptivité | une horloge le dit |
| d | étape | cela dure |
| e | réceptivité | un bouton le dit |

L'ordre du cycle est : attendre, e, a, b, attendre ouvert, c, d. Il manque une condition à la fin : « le portail est fermé ».

**À retenir.** Une étape dure. Une réceptivité est vraie ou fausse.

## Exercice 2 — Faire évoluer un Grafcet

**Difficulté : 2/5**

On reprend le poste de gravure. L'étape 5 est active : la tête monte. Les signaux arrivent dans cet ordre : `s0`, puis `haut`, puis `bas`, puis `s0`, puis `dcy`.

1. Donner l'étape active après chaque signal. Un signal ne dure qu'un instant.
2. La machine s'arrête de bouger après le dernier signal. Est-elle en panne ?

**Solution**

| Signal | Étape avant | Attendu | Étape après |
|---|---|---|---|
| `s0` | 5 | `haut` | 5 |
| `haut` | 5 | `haut` | 6 |
| `bas` | 6 | `s0` | 6 |
| `s0` | 6 | `s0` | 7 |
| `dcy` | 7 | pièce partie | 7 |

2. Non. Elle est en étape 7, et le convoyeur tourne. Elle attend que `cp` retombe à 0. Si rien ne vient, on regarde la pièce, puis le capteur `cp`.

## Exercice 3 — Écrire un Grafcet

**Difficulté : 3/5**

Une perceuse doit faire ceci : quand une pièce est présente et que l'opérateur appuie, la broche tourne et descend. En bas, elle tourne encore 1 s sans descendre. Puis elle remonte en tournant. En haut, tout s'arrête.

1. Écrire les étapes, les actions et les réceptivités.
2. Le Grafcet permet-il de percer deux fois la même pièce ? Corriger.

**Solution**

1. Quatre étapes suffisent :

| Étape | Actions | Réceptivité pour en sortir |
|---|---|---|
| 1, initiale | aucune | `dcy · cp` |
| 2 | `TOURNER`, `DESCENDRE` | `bas` |
| 3 | `TOURNER` | `1 s / X3` |
| 4 | `TOURNER`, `MONTER` | `haut` |

2. Oui : la pièce est toujours là, un second appui la reperce. On ajoute une étape 5, sans action, avec la réceptivité « `cp` vaut 0 ». Il faut retirer la pièce avant de recommencer.

## Exercice 4 — Un plateau tournant

**Difficulté : 3/5**

Un plateau porte trois postes : chargement (4 s), perçage (6 s), contrôle (5 s). Les trois travaillent en même temps. Quand tous ont fini, le plateau tourne en 2 s.

1. Choix ou parallèle ? Dessiner la structure.
2. Quelle est la durée d'un tour de Grafcet ? Combien de pièces par heure ?
3. Et si l'on faisait tout à la suite, y compris la rotation ?
4. On propose de réduire le chargement à 3 s. Qu'y gagne-t-on ?

**Solution**

1. Parallèle : les trois branches partent ensemble. Chaque branche finit par une étape d'attente.

![Exercice 4 : une transition active trois branches en parallèle, charger 4 s, percer 6 s et contrôler 5 s, chacune suivie d'une étape d'attente ; un double trait les réunit avant l'étape tourner 2 s](img/aut-ex-parallele.svg)

**Sur le schéma.**

- **Doubles traits.** Départ commun en haut, rendez-vous en bas.
- **Étapes 12, 22 et 32.** Chaque poste y attend les autres.
- **Interprétation.** Le chargement attend 2 s à chaque tour, et le contrôle 1 s. Le perçage n'attend jamais : c'est lui le goulot.

2. Le perçage est le plus long : $6 + 2 = 8$ s. On sort $3\,600/8 = 450$ pièces par heure.

3. À la suite : $4 + 6 + 5 + 2 = 17$ s, soit environ 211 pièces par heure.

4. Rien. Le chargement attendra 3 s au lieu de 2. Il faut raccourcir le perçage, et l'on gagne 1 s au plus : après, le contrôle devient le plus long.

## Exercice 5 — Une spécification à corriger

**Difficulté : 3/5**

> **Fonctionnement attendu de la presse.** Départ par bouton. Le vérin descend, on attend 2 s, puis il remonte. En cas de problème, appuyer sur l'arrêt d'urgence ; au déverrouillage, le cycle continue. L'automate gère la sécurité. Le mode manuel sera vu avec le fournisseur. Le programme reste sa propriété et n'est pas livré.

1. Relever cinq défauts.
2. Récrire la deuxième phrase.
3. Quels états du GEMMA manquent ?

**Solution**

1. Le départ ne vérifie pas qu'une pièce est là. Une durée remplace le capteur de position basse. Le cycle reprend tout seul après un arrêt d'urgence. La protection dépend du programme normal. Le mode manuel n'est pas spécifié. Le programme n'est pas livré : la maintenance ne pourra rien corriger. Cinq suffisent.

2. « Le vérin descend jusqu'au capteur bas. S'il n'est pas atteint en 2 s, le vérin remonte et un défaut s'affiche. Sinon, l'effort est tenu 0,5 s, puis le vérin remonte jusqu'au capteur haut. »

3. Au moins A1 (attente), A2 (fin de cycle), F4 (manuel), D2 (diagnostic), A5 et A6 (dégager et revenir au départ).

## Exercice 6 — Quel état, quel chemin ?

**Difficulté : 4/5**

Une ligne de thermoformage doit chauffer 20 min avant de produire.

1. Donner l'état du GEMMA pour chaque situation :
   - **a.** lundi, 6 h : les fours chauffent ;
   - **b.** 14 h : l'opérateur demande l'arrêt, la dernière barquette se termine ;
   - **c.** un film se déchire, quelqu'un appuie sur l'arrêt d'urgence ;
   - **d.** la maintenance ouvre une vanne toute seule, machine vide ;
   - **e.** le film est retiré, la machine revient à sa position de départ.
2. Écrire le chemin complet, de l'arrêt d'urgence à la reprise de la production.
3. Un arrêt d'urgence coupe aussi les fours. Discuter ce choix.

**Solution**

1. **a** : F2, préparation. **b** : A2, arrêt demandé en fin de cycle. **c** : D1. **d** : F4, vérification dans le désordre. **e** : A6, retour à l'état initial.

2. D1, puis A5 (retirer le film), A6 (revenir au départ), A1 (attendre). Ensuite F2 si les fours ont refroidi, et enfin F1.

3. Tout dépend du risque. Si quelqu'un peut toucher une résistance, on coupe. Mais couper fige le film chaud dans la machine et ajoute 20 min à chaque arrêt. La tentation viendra alors de ne plus appuyer. L'analyse de risques tranche, et l'on peut protéger les fours par un carter pour les garder en chauffe.

## Exercice 7 — Où tombera l'étiquette ? (exercice pivot : la distance parcourue)

**Difficulté : 5/5**

Un convoyeur avance à 0,5 m/s. Un capteur voit l'avant du carton, puis l'automate commande la pose d'une étiquette. Son temps de cycle est de 20 ms. Le capteur ajoute 5 ms et la vanne 10 ms, toujours les mêmes.

**Rappel.** À vitesse constante, la distance est la vitesse multipliée par le temps. Voir le cours [Vitesse moyenne](../../physique/fil-2-mouvement/mouvements-vitesse-moyenne.md).

1. Entre quelles valeurs se trouve le retard total ?
2. De combien le carton avance-t-il pendant ce retard ?
3. On décale l'étiqueteuse pour compenser. Quelle erreur reste-t-il ?
4. Le client accepte ± 2 mm. Quel temps de cycle faut-il ?
5. Un sachet de 8 mm de long passe devant le capteur. Sera-t-il toujours vu ?

**Solution**

1. L'automate prend de 20 à 40 ms. On ajoute 15 ms : de **35 à 55 ms**.

2. On a $0{,}5$ m/s $= 0{,}5$ mm/ms. Le carton avance de $0{,}5 \times 35 = 17{,}5$ mm à $0{,}5 \times 55 = 27{,}5$ mm.

3. On décale de la valeur du milieu, 22,5 mm. Il reste **± 5 mm**. Les 15 ms fixes se compensent, le hasard du cycle ne se compense pas.

4. L'écart total vaut la vitesse multipliée par le temps de cycle. Il doit rester sous 4 mm : $t_a \leq 4/0{,}5 = 8$ ms.

5. Non. Le sachet reste $8/0{,}5 = 16$ ms devant le capteur, moins qu'un cycle de 20 ms. Il peut passer entre deux lectures. Avec un cycle de 8 ms, il est toujours vu.

**À retenir.** Un retard fixe se règle, un retard qui varie se réduit. On peut aussi utiliser une entrée rapide, que l'automate traite sans attendre son tour.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Sofia affirme : « Dès que la réceptivité est vraie, on change d'étape. » Vrai ou faux ? Justifiez.
2. Trois branches parallèles durent 3 s, 9 s et 5 s. Combien de temps avant le rendez-vous ?
3. Un automate a un cycle de 15 ms. Quel retard maximal compter ?
4. Après un arrêt d'urgence, par quels états passe-t-on avant de produire ?
5. Cette question vient du cours sur l'implantation. Pourquoi essayer un plan à l'échelle 1 ?

**Solution**

1. **Faux.** Il faut aussi que toutes les étapes juste avant soient actives. À revoir : [Règle 3](#regle-3-appliquer-les-cinq-regles-d-evolution).
2. **9 s**, la plus longue. À revoir : [Règle 4](#regle-4-choisir-ou-faire-en-meme-temps).
3. **30 ms**, soit deux cycles. À revoir : [Règle 6](#regle-6-compter-avec-le-cycle-de-l-automate).
4. **A5, A6, puis A1** : dégager, revenir au départ, attendre l'ordre. À revoir : [Règle 7](#regle-7-prevoir-les-modes-de-marche-et-d-arret).
5. **Pour voir ce que le plan cache** : un virage trop serré, une porte qui bute. À revoir : [Implanter un atelier](implanter-un-atelier.md).

## L'essentiel

- Une étape fait, une transition attend.
- On franchit si l'étape d'avant est active **et** si la condition est vraie.
- Choix : une seule branche. Parallèle : toutes, et l'on attend la plus longue.
- Un ordre dure autant que son étape.
- Un capteur prouve, une durée surveille.
- Le retard de l'automate se borne :
  - $\boldsymbol{t_a \leq r < 2\,t_a}$
- Après un arrêt d'urgence : dégager, revenir au départ, redonner l'ordre.
- La protection des personnes ne dépend pas du programme normal.
- Image mentale : le lave-linge. Il fait une chose, il attend un signal, il passe à la suite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Préparer | liste des entrées et sorties, sens du 1 | Règle 1 |
| Dessiner | étape, transition, étape | Règle 2 |
| Savoir si l'on avance | étape active et condition vraie | Règle 3 |
| Séparer ou réunir | choix exclusif, ou double trait | Règle 4 |
| Attendre une durée | `3 s / X3` | Règle 5 |
| Borner un retard | de un à deux cycles | Règle 6 |
| Prévoir les arrêts | états F, A et D du GEMMA | Règle 7 |
| Protéger | circuit séparé, reprise volontaire | Règle 8 |
| Réceptionner | dessins, essais, programme source | Règle 9 |

# Ressources et liens

## Sources du cours

- [Grafcet selon la norme IEC 60848 (Université de Lorraine)](https://arche.univ-lorraine.fr/mod/resource/view.php?id=668423) : définitions et cinq règles d'évolution.
- [Grafcet, cours de troisième année de licence (LIRMM, Université de Montpellier)](https://www.lirmm.fr/~virazel/COURS/L3%20-%20HAE504E/HAE504E%20-%20GRAFCET.pdf) : choix, parallélisme et boucle de l'automate.
- [Le GEMMA, cours d'Olivier Company (IUT de Nîmes, Université de Montpellier)](https://moodle.umontpellier.fr/mod/resource/view.php?id=38393) : états F, A et D, boucles de marche.
- [Vérification d'un système temporisé avec UPPAAL (ENS Paris-Saclay, en anglais)](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/ETFA05-FV.pdf) : cycle d'un automate et temps de réaction entre un et deux cycles.
- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : annexe III, commandes et arrêt d'urgence.

## Vidéos et liens

- [Vidéos : comprendre le Grafcet (YouTube)](https://www.youtube.com/results?search_query=grafcet+cours+%C3%A9tape+transition)
- [Vidéos : le GEMMA, modes de marche et d'arrêt (YouTube)](https://www.youtube.com/results?search_query=GEMMA+modes+de+marche+et+d%27arr%C3%AAt)
- [La chaîne d'information](../../college/technologie-3eme/03-chaine-information.md) : acquérir, traiter, communiquer.
- [Capteurs et mesure](../../physique/fil-5-electricite-signaux/capteurs-mesure.md) : ce que vaut le signal d'un capteur.
- [Asservissements](../../physique/fil-5-electricite-signaux/asservissements.md) : tenir une valeur constante.
