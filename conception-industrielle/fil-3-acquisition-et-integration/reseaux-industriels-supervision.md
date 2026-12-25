---
id: Timmy-IND-ACQ-RES-001
titre: Réseaux industriels et supervision
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, automatisme, reseau-industriel, supervision, modbus, mqtt, opc-ua]
metiers: [Acquisition de moyens industriels, Automatisme, Maintenance, Méthodes]
ordre: 19
resume: Un écran de supervision montre toujours le passé, d'un dixième de seconde ou d'une minute selon le réseau. Le cours apprend à lire une table d'échange, à calculer la durée d'un tour de questions, à choisir entre interroger et publier, à prévoir une coupure et à résumer des mesures sans effacer l'alarme.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : protocole Modbus, normes MQTT (OASIS) et OPC UA (IEC 62541)** · **Vient de** : [Programmer un automate](programmer-automate-langages.md), [Objets communicants](../../college/technologie-3eme/08-objets-communicants-iot.md) · **Sert à** : [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md), [Préparer la maintenance d'un moyen neuf](maintenance-moyen-neuf.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.08 « Ingénierie des systèmes cyberphysiques » (systèmes automatisés industriels, mise en œuvre d'un système de commande)

**À la fin de ce cours, vous saurez :**

- dire qui interroge, qui répond et qui publie (exercice 1) ;
- calculer la durée d'un échange et d'un tour complet (exercices 2 et 7) ;
- lire une table d'échange sans se tromper d'échelle (exercice 3) ;
- dimensionner un envoi de données et prévoir une coupure (exercice 4) ;
- choisir ce que l'on envoie, sans perdre un carton ni une alarme (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Ce cours parle de vitesse et de fiabilité des données. Qui a le droit de se connecter, et comment on sépare la machine des bureaux, se trouve dans [Cybersécurité d'une machine connectée](cybersecurite-machine-connectee.md).

# Ce que la méthode représente

## Le serveur et ses huit tables

Dans un restaurant, un serveur passe de table en table : « Tout va bien ? » Il écoute la réponse, puis va à la table suivante. À huit tables, il lui faut un certain temps pour revenir.

Un client qui renverse son verre juste après son passage attend le tour complet. Et si une table met une minute à répondre, **toutes** les autres attendent aussi.

Beaucoup de réseaux d'atelier fonctionnent ainsi. Un appareil pose les questions, les autres répondent chacun à leur tour. Poser la question en boucle s'appelle la **scrutation**.

![Un maître interroge huit variateurs l'un après l'autre ; chaque échange dure 18,75 millisecondes et le tour complet 150 millisecondes](img/res-tour.svg)

**Sur le schéma.**

- **Au centre.** Celui qui pose les questions : le **maître**, aussi appelé *client*.
- **Autour.** Ceux qui répondent : les **esclaves**, aussi appelés *serveurs*. Ils ne parlent que si on les interroge.
- **Interprétation.** Un défaut né juste après la question attend presque un tour entier, ici 150 ms.

::: facile
Un appareil pose les questions.
Les autres répondent chacun leur tour.
Plus ils sont nombreux, plus le tour est long.
L'écran montre donc un passé récent.
:::

## Du capteur au bureau

Plus on s'éloigne de la machine, plus on regarde de haut, et moins on est pressé.

| Étage | Qui s'y trouve | Question posée | Délai acceptable |
|---|---|---|---|
| Machine | capteurs, variateurs | « le carton est-il là ? » | quelques millisecondes |
| Commande | automate | « que faire maintenant ? » | un tour de programme |
| Ligne | écran et **supervision** | « tout va-t-il bien ? » | environ 1 seconde |
| Usine | suivi de production, bureaux | « combien ce matin ? » | une minute, une heure |

La **supervision** rassemble les mesures de plusieurs machines, les affiche, garde l'historique et signale les défauts. Elle informe. Elle ne décide pas à la place de l'automate.

::: facile
La machine a besoin de réponses très rapides.
Le bureau peut attendre une minute.
L'automate décide sur place.
L'écran raconte.
:::

## Interroger ou s'abonner

Il existe une autre façon de faire : le tableau d'affichage. Chacun y épingle ses nouvelles, et ceux que cela intéresse les reçoivent. Personne ne fait le tour des tables.

![À gauche, le maître interroge chaque appareil ; à droite, les appareils publient vers un courtier, qui transmet à la supervision, à la maintenance et à l'historique](img/res-publier.svg)

**Sur le schéma.**

- **À gauche, interroger.** Simple et prévisible : on sait quand la réponse arrive.
- **À droite, publier.** Le **courtier** (*broker*) reçoit chaque message et le transmet aux abonnés.
- **Interprétation.** Ajouter un abonné ne change rien pour la machine. À gauche, chaque nouvel appareil allonge le tour.

::: facile
On peut poser la question.
On peut aussi s'abonner aux nouvelles.
Interroger convient à une petite ligne.
S'abonner convient à beaucoup d'appareils.
:::

> **À retenir** : un écran montre une valeur passée. Avant de choisir un réseau, on demande quel âge cette valeur peut avoir.

# Les règles et les outils

## Règle 1 : écrire la table d'échange avant de tirer le câble

Cette règle évite l'écran qui affiche 652 °C pour un four à 65,2 °C.

Le protocole **Modbus** range les valeurs dans des **registres** : des cases numérotées de 16 bits. Une case contient un nombre entier de 0 à 65 535, et rien d'autre. Ni nom, ni unité, ni virgule.

Tout cela s'écrit donc à part :

| Registre | Grandeur | Unité | Échelle | Signe | Sens |
|---|---|---|---|---|---|
| 100 | température du four | °C | 0,1 | avec signe | lecture |
| 101 | courant du moteur | A | 0,01 | sans signe | lecture |
| 102 et 103 | cartons depuis la mise en service | carton | 1, fort puis faible | sans signe | lecture |
| 110 | vitesse demandée | tr/min | 1 | sans signe | lecture et écriture |

- **Échelle.** Le registre 100 contient 652 : on lit $652 \times 0{,}1 = 65{,}2$ °C.
- **Signe.** Les nombres négatifs sont codés en haut de l'échelle : au-dessus de 32 767, on retire 65 536.
- **Deux cases.** Un grand nombre occupe deux registres. On écrit lequel porte le **poids fort**.

Certains documents numérotent à partir de 0, d'autres à partir de 1. On vérifie avec une valeur connue avant tout le reste.

## Règle 2 : compter les caractères, puis la durée

Cette règle évite de promettre « du temps réel » sur une ligne lente.

Sur une ligne série, chaque octet voyage avec 3 bits de service : départ, contrôle et arrêt. Cela fait **11 bits** par octet, et non 8.

Pour lire $n$ registres, en Modbus RTU (la version série), on compte :

| Partie | Octets |
|---|---|
| question : adresse, fonction, premier registre, nombre, contrôle | $1 + 1 + 2 + 2 + 2 = 8$ |
| réponse : adresse, fonction, taille, données, contrôle | $1 + 1 + 1 + 2n + 2 = 5 + 2n$ |
| deux silences, un après chaque message | $2 \times 3{,}5 = 7$ |

La durée d'un échange vaut donc :

$$t_e = \frac{11\,(20 + 2n)}{D} + t_r$$

- $t_e$ : durée d'un échange, en secondes ;
- $n$ : nombre de registres lus ;
- $D$ : débit de la ligne, en bit/s ;
- $t_r$ : temps que l'appareil met à répondre, en secondes (documentation ou mesure).

![Déroulé d'un échange à 19 200 bit/s : question de 8 octets en 4,6 ms, silence 2 ms, réponse de l'appareil 5 ms, réponse de 9 octets en 5,2 ms, silence 2 ms ; total 18,75 ms](img/res-echange.svg)

**Ce que cela représente.**

- **Données.** Deux registres, 19 200 bit/s, un appareil qui répond en 5 ms.
- **Résultat.** $t_e = \dfrac{11 \times 24}{19\,200} + 0{,}005 = 0{,}01875$ s, soit 18,75 ms.
- **Interprétation.** Les 4 octets utiles prennent 2,3 ms. Le reste sert à demander, à attendre et à vérifier.

::: demonstration Durée d'un échange sur une ligne série

**Données.** Un octet occupe 11 bits. Le débit vaut $D$ bit/s. La question compte 8 octets et la réponse $5 + 2n$. Un silence d'au moins 3,5 caractères suit chaque message.

**On cherche.** La durée $t_e$ entre le début d'une question et le moment où la suivante peut partir.

**Raisonnement.** Démonstration directe, par addition de durées qui se suivent.

**Étape 1, un caractère.** Envoyer 11 bits à $D$ bits par seconde dure $\dfrac{11}{D}$.

**Étape 2, compter.** On additionne les messages et les silences : $8 + (5 + 2n) + 7 = 20 + 2n$ caractères.

**Étape 3, ajouter l'appareil.** Entre la question et la réponse, l'appareil prend $t_r$ de plus.

**Conclusion.** $t_e = \dfrac{11\,(20 + 2n)}{D} + t_r$, en secondes. C'est une durée minimale, car les silences peuvent être plus longs.

**Source.** [*MODBUS over Serial Line, Specification and Implementation Guide*, chapitre sur le mode RTU, copie de l'université de Chicago (en anglais)](https://cars.uchicago.edu/software/epics/Modbus_over_serial_line_V1_02.pdf)

:::

Au-dessus de 19 200 bit/s, le guide Modbus conseille un silence fixe de 1,75 ms. L'exercice 7 montre l'effet de ce plancher.

Sur **Ethernet**, avec Modbus TCP, les mêmes registres voyagent en quelques millionièmes de seconde. Le temps qui compte devient $t_r$, celui de l'appareil.

## Règle 3 : calculer le tour, puis l'âge de la valeur

Cette règle évite l'alarme qui arrive après la casse.

Le maître interroge $N$ appareils l'un après l'autre. Le tour dure :

$$T = N \times t_e$$

Un événement peut survenir juste après la lecture. Il attend alors tout le tour, puis le retour de la réponse. Son retard $r$ vérifie donc :

$$r < T + t_e$$

- $T$ : durée d'un tour, en secondes ;
- $r$ : retard entre l'événement et son arrivée chez le maître.

::: demonstration Le retard ne dépasse pas un tour plus un échange

**Données.** Un appareil est lu à intervalles réguliers, tous les $T$. Entre la lecture dans l'appareil et l'arrivée chez le maître, il s'écoule une durée $\tau$, plus courte qu'un échange : $\tau < t_e$.

**On cherche.** Le retard maximal $r$ entre un événement et son arrivée chez le maître.

**Raisonnement.** Démonstration directe, sur le pire instant.

**Étape 1, l'attente.** L'événement arrive entre deux lectures. La lecture suivante vient au bout d'une durée $w$, avec $0 \leq w \leq T$.

**Étape 2, le voyage.** La valeur lue met encore $\tau$ pour arriver. Le retard vaut $r = w + \tau$.

**Étape 3, la borne.** Comme $w \leq T$ et $\tau < t_e$, on obtient $r < T + t_e$.

**Conclusion.** Le retard reste sous un tour plus un échange, en secondes, tant que chaque appareil répond du premier coup.

**Source.** [*Systèmes communicants*, université Grenoble Alpes, réseaux maître-esclave et temps de cycle](https://chamilo.univ-grenoble-alpes.fr/courses/R6EME03MICROGRID/document/cours/systeme-communiquant.pdf)

:::

Un événement plus court qu'un tour peut n'être **jamais vu**. L'automate le garde alors en mémoire jusqu'à ce qu'il ait été lu.

## Règle 4 : prévoir l'appareil qui ne répond pas

Cette règle évite qu'un variateur éteint ralentisse tous les autres.

Le maître attend une réponse pendant un temps réglé, le **délai de garde**. S'il vaut 1 s, un seul appareil éteint ajoute 1 s à **chaque** tour.

- **Régler.** Un délai un peu plus long que la réponse normale la plus lente.
- **Écarter.** Après trois échecs, on n'interroge l'absent qu'une fois par minute.
- **Afficher.** La valeur passe en gris, avec son heure. Une vieille valeur affichée comme neuve trompe plus qu'une case vide.

## Règle 5 : choisir la façon de parler

Cette règle évite de choisir un protocole parce qu'il est à la mode.

| | **Modbus** | **MQTT** | **OPC UA** |
|---|---|---|---|
| Façon de parler | question, réponse | publier, s'abonner | les deux |
| Une donnée est… | un numéro de case | un sujet, comme `ligne2/four/temperature` | un objet avec nom, type et unité |
| Point fort | simple, présent partout | léger, beaucoup d'appareils | se décrit tout seul |
| Point faible | tout le sens est sur papier | le contenu du message reste à définir | plus lourd à mettre en place |
| Protection | aucune à l'origine | à ajouter : chiffrement et comptes | prévue : certificats et droits |

Un même atelier emploie souvent les trois. L'automate interroge ses variateurs en Modbus. Il présente ses données en OPC UA à la supervision. Une **passerelle** publie un résumé en MQTT vers l'usine.

## Règle 6 : régler la garantie de livraison

Cette règle évite le compteur de production faux de trois cartons, sans que personne sache pourquoi.

MQTT propose trois niveaux de garantie, appelés **QoS** (qualité de service) :

| Niveau | Promesse | Ce qui peut arriver | Usage |
|---|---|---|---|
| 0 | au plus une fois | un message perdu | mesure répétée chaque seconde |
| 1 | au moins une fois | un message en double | alarme, total |
| 2 | exactement une fois | plus d'échanges, donc plus lent | ordre à ne pas répéter |

La garantie vaut entre l'appareil et le courtier, puis entre le courtier et l'abonné. Elle ne dit pas que quelqu'un a **lu** le message.

Le courtier peut aussi garder un message d'adieu, envoyé à la place de l'appareil si sa liaison tombe. La supervision apprend ainsi une absence, au lieu de la deviner.

## Règle 7 : résumer sans effacer l'alarme

Cette règle évite la moyenne rassurante pendant que le four surchauffe.

Le débit nécessaire se calcule avant d'acheter :

$$D = 8\,N f m$$

- $D$ : débit utile, en bit/s ;
- $N$ : nombre de capteurs ;
- $f$ : nombre de messages par seconde et par capteur ;
- $m$ : taille d'un message, en octets.

Envoyer moins souvent fait baisser $f$. Mais une moyenne efface les pointes. On envoie donc, pour chaque période, la **moyenne**, le **minimum** et le **maximum**.

Pendant une coupure de durée $C$, la passerelle garde les messages. Il lui faut une mémoire de $N f m\,C$ octets. Au retour de la liaison, elle renvoie tout, avec l'**heure de la mesure**, et non celle de l'envoi.

## Règle 8 : décider sur place, informer à distance

Cette règle évite la machine qui s'arrête parce qu'Internet est coupé.

- Les cycles, les réglages rapides et les alarmes restent dans l'automate.
- La machine continue de produire, réseau débranché. On l'**essaie** à la réception.
- L'arrêt d'urgence ne passe jamais par ce réseau. Il existe des réseaux de sécurité, avec leur propre matériel et leurs propres preuves : voir [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md).

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| Maître, esclave | celui qui interroge, celui qui répond | automate, variateur |
| Registre | case numérotée de 16 bits | 100 : température |
| $n$, $N$ | registres lus, nombre d'appareils | 2 et 8 |
| $D$ | débit (bit/s) | 19 200 bit/s |
| $t_r$, $t_e$ | temps de réponse, durée d'un échange | 5 ms ; 18,75 ms |
| $T$ | durée d'un tour | 150 ms |
| Courtier | reçoit les messages et les transmet aux abonnés | MQTT |
| QoS | niveau de garantie de livraison | 0, 1 ou 2 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Programme<br/>de l'automate"] --> B["Réseau et<br/>supervision"]
    C["Objets<br/>communicants"] --> B
    B --> D["Suivi de<br/>production"]
    B --> E["Maintenance"]
    F["Cybersécurité"] -.-> B
```

L'automate fabrique les données, et le réseau les transporte. La production et la maintenance s'en servent. Le trait en pointillé rappelle que chaque liaison ajoutée est aussi une porte à surveiller.

# Exemple travaillé

AeroRive relie huit variateurs à l'automate d'une ligne d'emballage. La ligne est en Modbus RTU, à 19 200 bit/s. On lit deux registres par appareil : le courant et le code de défaut. Chaque variateur répond en 5 ms. Le chef d'équipe veut voir un défaut en moins de 0,5 s.

**Étape 1, un échange.** On applique la règle 2 avec $n = 2$ :

$$t_e = \frac{11\,(20 + 2n)}{D} + t_r = \frac{11 \times 24}{19\,200} + 0{,}005 = 0{,}01875 \text{ s}$$

**Étape 2, un tour.** $T = N \times t_e = 8 \times 18{,}75 = 150$ ms.

**Étape 3, le pire retard.** $T + t_e = 150 + 18{,}75 \approx 169$ ms. L'exigence de 500 ms est tenue.

**Étape 4, un variateur éteint.** Le délai de garde est réglé d'usine à 1 s. L'absent coûte 1 000 ms au lieu de 18,75 ms :

- le tour passe à $7 \times 18{,}75 + 1\,000 = 1\,131$ ms ;
- le défaut d'un **autre** variateur peut alors attendre plus d'une seconde. L'exigence n'est plus tenue.

**Étape 5, corriger.** Avec un délai de garde de 50 ms, le tour devient $131{,}25 + 50 \approx 181$ ms. Après trois échecs, on n'interroge l'absent qu'une fois par minute.

**Étape 6, écrire l'essai de réception.** « On débranche un variateur. Le défaut provoqué sur un autre s'affiche en moins de 0,5 s. L'appareil absent est signalé. »

**Ce que cela représente.**

- **Données.** Huit appareils, un seul éteint.
- **Résultat.** $T = 7 \times 18{,}75 + 1\,000 \approx 1\,131$ ms, soit 7,5 fois 150 ms.
- **Interprétation.** Le réglage d'usine convenait tant que tout marchait. C'est la panne qui montre la qualité d'un réseau.

Ce programme provoque un défaut à chaque milliseconde et mesure le retard :

```python run
RATE = 19200                      # bit/s
REPLY = 5.0                       # ms


def exchange(registers):
    """Durée d'un échange, en ms."""
    return 11 * (20 + 2 * registers) / RATE * 1000 + REPLY


def worst_delay(devices, dead_time=None):
    """Pire retard pour un défaut sur le premier appareil."""
    one = exchange(2)
    lap = devices * one
    if dead_time is not None:     # un appareil ne répond pas
        lap += dead_time - one
    worst = 0
    for event in range(5000):
        # la valeur est lue au plus tôt au début d'un échange
        waiting = -event % lap
        worst = max(worst, waiting + one)
    return lap, worst


for title, dead in (("tous présents", None),
                    ("un absent, garde 1 s", 1000),
                    ("un absent, garde 50 ms", 50)):
    lap, worst = worst_delay(8, dead)
    print(f"{title} : tour {lap:.0f} ms, retard {worst:.0f} ms")
```

Le programme trouve 168 ms avec tous les appareils : c'est juste sous la borne de 169 ms calculée à l'étape 3.

# Pièges classiques

> **Piège classique** : diviser les octets par le débit, sans plus.
>
> **Copie fautive.** « 4 octets font 32 bits. À 19 200 bit/s, la lecture dure 1,7 ms. »
>
> **Diagnostic.** Il manque la question, les bits de service, les silences et le temps de réponse.
>
> **Correction.** L'échange complet dure 18,75 ms, onze fois plus.

> **Piège n°2** : croire que l'écran montre le présent.
>
> **Copie fautive.** « L'écran indique 0 A, donc je peux ouvrir le capot. »
>
> **Diagnostic.** La valeur est ancienne, et la liaison est peut-être coupée.
>
> **Correction.** Un écran informe. On coupe et l'on verrouille l'énergie avant d'intervenir.

> **Piège n°3** : relier un capteur « parce que l'on verra bien ».
>
> **Copie fautive.** « On enregistre les 400 registres, on triera plus tard. »
>
> **Diagnostic.** Le tour s'allonge pour tous, et personne ne sait ce que veut dire le registre 317.
>
> **Correction.** Chaque donnée a une unité, un usage et une personne qui la regarde.

> **Piège n°4** : dater les mesures à l'arrivée.
>
> **Copie fautive.** « Après la coupure, toutes les températures datent de 14 h 05. »
>
> **Diagnostic.** C'est l'heure de l'envoi groupé, pas celle des mesures.
>
> **Correction.** L'heure est écrite par la machine, et toutes les horloges sont réglées ensemble.

> **Piège n°5** : faire dépendre le cycle du réseau de l'usine.
>
> **Copie fautive.** « L'automate demande au serveur la vitesse du prochain carton. »
>
> **Diagnostic.** Le serveur redémarre, et la ligne s'arrête.
>
> **Correction.** Les réglages descendent en début de lot. La machine les garde.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Question ou annonce ?

**Difficulté : 1/5**

Pour chaque situation, dire si l'on interroge ou si l'on publie. Dire aussi qui commence.

- **a.** L'infirmière passe dans chaque chambre toutes les heures.
- **b.** Un site de météo envoie une alerte à ses abonnés.
- **c.** L'automate lit le courant de chaque variateur.
- **d.** Une passerelle envoie la température du four à trois services.

**Solution**

| Situation | Façon | Qui commence |
|---|---|---|
| a | interroger | l'infirmière |
| b | publier | le site |
| c | interroger | l'automate |
| d | publier | la passerelle, une seule fois pour les trois |

**À retenir.** Dans la situation **a**, un malaise peut attendre une heure. C'est pour cela qu'il existe aussi une sonnette.

## Exercice 2 — Une ligne ancienne

**Difficulté : 2/5**

Un régulateur est lu à 9 600 bit/s, en Modbus RTU. On lit 4 registres, et il répond en 5 ms.

1. Combien d'octets la question compte-t-elle ? Et la réponse ?
2. Calculer la durée de l'échange.
3. Un collègue trouve 17,5 ms avec « 21 octets de 8 bits ». Que lui manque-t-il ?
4. Combien de régulateurs lire en moins de 0,5 s ?

**Solution**

1. La question compte **8** octets, la réponse $5 + 2 \times 4 = 13$ octets.

2. $t_e = \dfrac{11 \times 28}{9\,600} + 0{,}005 \approx 0{,}0371$ s, soit **37,1 ms**.

3. Il lui manque 3 bits de service par octet, deux silences et les 5 ms de l'appareil. Il annonce moins de la moitié de la vraie durée.

4. $500/37{,}1 \approx 13{,}5$ : on en lit **13**.

**À retenir.** On compte tout ce qui occupe la ligne, y compris les silences.

## Exercice 3 — Lire la table d'échange

**Difficulté : 2/5**

On utilise la table de la [règle 1](#regle-1-ecrire-la-table-d-echange-avant-de-tirer-le-cable).

1. Le registre 100 contient 65 511. Quelle est la température ?
2. Le registre 101 contient 742. Quel est le courant ?
3. Les registres 102 et 103 contiennent 2 et 5 000. Combien de cartons ?
4. Le fournisseur a inversé les deux cases. Qu'affiche l'écran ?
5. Avec un seul registre, au bout de combien de temps le compteur repartirait-il de zéro, à 20 cartons par minute ?

**Solution**

1. $65\,511 - 65\,536 = -25$, puis $-25 \times 0{,}1 = -2{,}5$ °C. Le four est éteint, en hiver.

2. $742 \times 0{,}01 = 7{,}42$ A.

3. $2 \times 65\,536 + 5\,000 = 136\,072$ cartons.

4. $5\,000 \times 65\,536 + 2 = 327\,680\,002$ cartons. L'erreur saute aux yeux : on la trouve dès le premier essai.

5. $65\,536/20 \approx 3\,277$ minutes, soit environ **55 heures**. Il repartirait de zéro au milieu de la semaine.

**À retenir.** Un registre est un nombre sans étiquette. La table d'échange fait partie de la livraison.

## Exercice 4 — Douze capteurs et une coupure

**Difficulté : 3/5**

Douze capteurs envoient chacun 10 messages par seconde, de 80 octets.

1. Quel débit faut-il ?
2. La passerelle envoie maintenant un résumé toutes les 10 s, de même taille. Que devient le débit ?
3. La liaison est coupée 24 h. Quelle mémoire faut-il dans les deux cas ?
4. Au retour, la passerelle envoie 10 fois plus vite que d'habitude. Combien de temps pour rattraper une journée de résumés, sans cesser d'envoyer les nouveaux ?

**Solution**

1. $D = 8\,N f m = 8 \times 12 \times 10 \times 80 = 76\,800$ bit/s.

2. $f$ passe de 10 à 0,1 : le débit est divisé par 100, soit **768 bit/s**.

3. Sur 86 400 s : $12 \times 0{,}1 \times 80 \times 86\,400 \approx 8{,}3$ Mo pour les résumés, et **829 Mo** pour toutes les mesures.

4. Sur 10 parts de débit, une sert aux nouveaux messages. Il en reste 9 pour le retard : $24/9 \approx 2{,}7$ h, soit **2 h 40**.

**À retenir.** Une coupure se paie deux fois : en mémoire, puis en temps de rattrapage.

## Exercice 5 — Mille cartons, trois réponses

**Difficulté : 3/5**

Une machine emballe 1 000 cartons. À chaque carton, elle publie « + 1 ». Le bureau additionne.

1. En QoS 0, trois messages se perdent. Que lit-on au bureau ?
2. En QoS 1, tous arrivent, mais deux arrivent en double. Que lit-on ?
3. La machine publie maintenant son **total** : 1, 2, 3… Refaire les deux cas.
4. L'automate est remplacé, et son total repart de zéro. Comment le bureau doit-il réagir ?

**Solution**

1. **997** cartons.

2. **1 002** cartons.

3. **1 000** dans les deux cas, dès que le dernier message est arrivé. Un total perdu est corrigé par le suivant. Un total reçu deux fois donne deux fois la même valeur.

4. Le total **baisse**, ce qui n'arrive jamais en marche normale. Le bureau garde l'ancien total, ajoute le nouveau, et note l'heure du remplacement.

**À retenir.** On publie un état plutôt qu'un changement. L'état répare tout seul les messages perdus.

## Exercice 6 — La moyenne qui rassure

**Difficulté : 4/5**

Un moteur chauffe. On relève une mesure par seconde. L'alarme est à 80 °C.

| Seconde | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Température (°C) | 60 | 60 | 61 | 60 | 95 | 60 | 59 | 60 | 60 | 60 |

1. Calculer la moyenne. L'alarme est-elle visible ?
2. Quelles valeurs envoyer pour ne rien perdre d'important ?
3. À la seconde 5, la mesure est-elle crédible ? Que vérifier ?
4. Un capteur de vibration donne $+3$, $-3$, $+3$, $-3$ mm/s. Que vaut la moyenne ? Que faut-il envoyer ?
5. Où placer l'alarme : dans l'automate ou au bureau ?

**Solution**

1. La somme vaut 635, la moyenne **63,5 °C**. L'alarme est invisible.

2. Moyenne 63,5, minimum 59, **maximum 95**. Trois nombres au lieu de dix, et la pointe est conservée.

3. Un moteur ne gagne pas 35 °C en une seconde pour les reperdre aussitôt. On soupçonne le capteur ou son câble. Le maximum montre un **défaut de mesure**, ce que la moyenne cachait aussi.

4. La moyenne vaut **0**, comme pour un moteur arrêté. On envoie la valeur efficace, qui vaut ici 3 mm/s, ou l'écart entre maximum et minimum.

5. Dans l'**automate**, qui voit chaque mesure. Il demande par exemple trois mesures de suite au-dessus du seuil. Le bureau reçoit l'alarme et son heure.

![Exercice 6 : dix températures autour de 60 degrés avec une pointe à 95 degrés à la cinquième seconde ; la moyenne de 63,5 degrés reste sous le seuil de 80 degrés](img/res-ex-moyenne.svg)

**À retenir.** Avant de résumer, on se demande ce que l'on cherche. Une moyenne répond à « d'habitude », jamais à « au pire ».

## Exercice 7 — Faut-il un réseau plus rapide ? (exercice pivot : la limite d'une fonction)

**Difficulté : 5/5**

Une supervision lit 10 registres par appareil, en Modbus RTU. Chaque appareil répond en 5 ms. On veut un tour de 250 ms au plus. On hésite entre 19 200 et 115 200 bit/s.

Au-dessus de 19 200 bit/s, le guide conseille un silence fixe de 1,75 ms après chaque message. À 115 200 bit/s, on compte donc $13 + 2n$ caractères, plus deux silences de 1,75 ms.

**Rappel.** Quand $D$ devient très grand, $\dfrac{a}{D}$ tend vers 0. Voir le cours [Suites et limites](../../mathematiques/fil-1-linearite/suites-limites.md).

1. Calculer $t_e$ à 19 200 bit/s avec la formule du cours. Combien d'appareils au plus ?
2. Calculer $t_e$ à 115 200 bit/s avec les silences fixes. Combien d'appareils ?
3. Le débit est multiplié par 6. Par combien $t_e$ est-il divisé ?
4. Vers quelle valeur $t_e$ tend-il quand $D$ devient très grand ? Combien d'appareils au mieux ?
5. Il faut lire 40 appareils. Que proposer ?

**Solution**

1. $t_e = \dfrac{11 \times 40}{19\,200} + 0{,}005 \approx 27{,}9$ ms. Comme $250/27{,}9 \approx 8{,}95$, on lit **8** appareils.

2. $t_e = \dfrac{11 \times 33}{115\,200} + 2 \times 0{,}00175 + 0{,}005 \approx 11{,}7$ ms. Comme $250/11{,}65 \approx 21{,}5$, on en lit **21**.

3. $27{,}92/11{,}65 \approx$ **2,4 fois** seulement.

4. Le terme en $1/D$ tend vers 0. Il reste $3{,}5 + 5 = 8{,}5$ ms. Comme $250/8{,}5 \approx 29{,}4$, on ne dépassera jamais **29** appareils, même sur une ligne infiniment rapide.

5. La vitesse ne suffit pas. On peut séparer les appareils sur **deux lignes** de 20, interrogées en même temps. On peut aussi lire souvent les défauts et rarement le reste, ou passer à des appareils sur Ethernet.

![Exercice 7 : durée d'un échange en fonction du débit ; 27,9 ms à 19 200 bit/s, 11,7 ms à 115 200 bit/s, et un plancher à 8,5 ms que la courbe ne franchit pas](img/res-ex-debit.svg)

**À retenir.** Accélérer une partie ne réduit que cette partie. Avant d'acheter du débit, on regarde ce qui reste quand il est infini.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Nora affirme : « L'écran est relié à la machine, il montre donc l'instant présent. » Vrai ou faux ? Justifiez.
2. Dix appareils, 20 ms par échange. Quel est le tour ? Quel est le pire retard ?
3. Un registre contient 235, l'échelle est de 0,1 bar. Quelle est la pression ?
4. Pourquoi publier un total plutôt que « + 1 » ?
5. Cette question vient du cours sur l'automate. Comment repère-t-on un fil coupé sur un capteur de 4 à 20 mA ?

**Solution**

1. **Faux.** La valeur a l'âge du tour, ou davantage si la liaison est coupée. À revoir : [Le serveur et ses huit tables](#le-serveur-et-ses-huit-tables).
2. **200 ms**, et moins de **220 ms** de retard. À revoir : [Règle 3](#regle-3-calculer-le-tour-puis-l-age-de-la-valeur).
3. **23,5 bar.** À revoir : [Règle 1](#regle-1-ecrire-la-table-d-echange-avant-de-tirer-le-cable).
4. **Le message suivant répare une perte ou un double.** À revoir : [Exercice 5](#exercice-5-mille-cartons-trois-reponses).
5. **Le courant tombe sous 4 mA.** À revoir : [Programmer un automate](programmer-automate-langages.md).

## L'essentiel

- Un écran montre le passé. On calcule son âge.
- Durée d'un échange sur une ligne série :
  - $\boldsymbol{t_e = \dfrac{11\,(20 + 2n)}{D} + t_r}$
- Durée d'un tour, et retard au pire :
  - $\boldsymbol{T = N \times t_e}$
  - $\boldsymbol{r < T + t_e}$
- Un appareil absent ralentit tous les autres : on règle le délai de garde.
- Débit d'un envoi : $\boldsymbol{D = 8\,N f m}$
- On publie un total, avec l'heure de la mesure.
- Une moyenne s'envoie avec son minimum et son maximum.
- La machine produit même réseau débranché.
- Image mentale : le serveur qui fait le tour de ses tables.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Comprendre une valeur | table : unité, échelle, signe, ordre des cases | Règle 1 |
| Calculer un échange | $11\,(20 + 2n)/D + t_r$ | Règle 2 |
| Connaître l'âge d'une valeur | un tour plus un échange | Règle 3 |
| Supporter une panne | délai de garde court, absent écarté | Règle 4 |
| Choisir un protocole | interroger, publier, décrire | Règle 5 |
| Ne rien perdre | QoS 1 et un total | Règle 6 |
| Dimensionner un envoi | $8\,N f m$, puis mémoire $N f m\,C$ | Règle 7 |
| Résister à la coupure | décision dans l'automate | Règle 8 |

# Ressources et liens

## Sources du cours

- [*MODBUS over Serial Line*, V1.02, copie de l'université de Chicago (en anglais)](https://cars.uchicago.edu/software/epics/Modbus_over_serial_line_V1_02.pdf) : 11 bits par octet, silences, taille des messages, délai de garde.
- [Spécifications Modbus (site officiel, en anglais)](https://www.modbus.org/modbus-specifications) : registres, codes de fonction, Modbus TCP.
- [*Systèmes communicants*, université Grenoble Alpes](https://chamilo.univ-grenoble-alpes.fr/courses/R6EME03MICROGRID/document/cours/systeme-communiquant.pdf) : réseaux maître-esclave, avantages et inconvénients.
- [Norme MQTT, version 5 (OASIS, en anglais)](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html) : niveaux de garantie, message d'adieu.
- [OPC UA, partie 1 : vue d'ensemble (OPC Foundation, en anglais)](https://reference.opcfoundation.org/Core/Part1/v105/docs/5) : objets, types, certificats.

## Vidéos et liens

- [Vidéos : protocole Modbus RTU (YouTube)](https://www.youtube.com/results?search_query=protocole+modbus+rtu+cours)
- [Vidéos : MQTT, publier et s'abonner (YouTube)](https://www.youtube.com/results?search_query=mqtt+publish+subscribe+cours+francais)
- [Capteurs et mesure](../../physique/fil-5-electricite-signaux/capteurs-mesure.md) : d'où viennent les nombres.
- [Qualifier un moyen de production](qualifier-moyen-production.md) : les essais avant de signer.
