---
id: Timmy-IND-ACQ-CMAC-001
titre: Cybersécurité d'une machine connectée
niveau: avance
classe: BAC+3
filiere: [BUT, ingénieur]
tags: [but-gmp, cybersecurite, automatisme, reseau, sauvegarde, exigences]
metiers: [Automatisme, Acquisition de moyens industriels, Maintenance]
ordre: 7
resume: Une machine neuve arrive avec un câble réseau, un accès pour le fournisseur et un mot de passe écrit sur l'armoire. Le cours apprend à demander, avant l'achat, un réseau séparé, des comptes nommés, des mises à jour suivies et des sauvegardes que l'on sait recharger, puis à vérifier chaque point le jour de la réception.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : guide « La cybersécurité des systèmes industriels, mesures détaillées », deuxième version (Agence nationale de la sécurité des systèmes d'information (ANSSI), novembre 2025), et règlements (UE) 2023/1230 sur les machines et 2024/2847 sur la cyberrésilience** · **Vient de** : [Consulter les fournisseurs](exigences-consultation-fournisseurs.md), [Décrire un cas d'utilisation](../../informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md), [Sécurité des machines et marquage CE](securite-machine-marquage-ce.md) · **Sert à** : [Préparer la maintenance d'un moyen neuf](maintenance-moyen-neuf.md), [Risques](../../management-de-projet/fil-4-pilotage/risques.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétences « Produire » et « Intégrer » ; approfondissement : Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534), systèmes connectés et exploitation

**À la fin de ce cours, vous saurez :**

- repérer les entrées d'une machine et la liste de ce qui passe (exercices 1 et 5) ;
- juger la force d'un mot de passe (exercice 2) ;
- encadrer un accès à distance (exercice 3) ;
- écrire des exigences informatiques que l'on peut vérifier (exercices 4 et 6) ;
- choisir la fréquence des sauvegardes (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les textes cités ont été vérifiés en décembre 2026. Le service informatique de l'entreprise a le dernier mot sur les réglages.

# Ce que la méthode représente

## Une machine qui parle a des portes

Autrefois, une machine n'avait que deux arrivées : l'électricité et l'air. Aujourd'hui, elle envoie ses compteurs au bureau. Le fournisseur se connecte de chez lui. Le robot a un écran, une adresse, un mot de passe.

C'est pratique. C'est aussi une maison où l'on a percé quatre portes, sans toujours savoir qui a les clés.

![Une machine connectée au centre et quatre entrées : le câble réseau, par où passe un ordinateur infecté ; la clé USB qui a servi ailleurs ; l'accès à distance du fournisseur ; le compte partagé dont tout le monde connaît le mot de passe](img/cyber-portes.svg)

**Sur le schéma.**

- **Flèches de gauche.** Un programme malveillant entre par le réseau, ou par une clé USB prêtée.
- **Flèches de droite.** Une personne entre avec un accès normal, volé ou jamais fermé.
- **Interprétation.** Aucune de ces portes n'est inutile. On garde celles qui servent, et l'on sait qui les ouvre.

Souvent, personne ne visait l'usine. Un **rançongiciel** est un programme qui rend les fichiers illisibles et réclame de l'argent. Il se propage de poste en poste. S'il trouve l'ordinateur de la machine, il le bloque comme les autres.

::: facile
Une machine connectée a des portes.
Le câble, la clé de stockage, l'accès à distance, le mot de passe.
Certaines restent ouvertes.
On sait qui entre, par où, et quand.
:::

## Trois choses à protéger, dans cet ordre

Au bureau, on pense d'abord au secret des documents. Devant un robot de 200 kg, l'ordre change :

1. **La sécurité des personnes.** Personne ne doit pouvoir changer à distance une vitesse ou un arrêt de sécurité.
2. **La production.** La machine doit tourner, ou redémarrer vite.
3. **Les informations.** Recettes, plans et cadences restent dans l'entreprise.

Cet ordre explique des choix qui surprennent un informaticien. On ne verrouille pas l'écran d'un opérateur qui doit arrêter la machine. On n'installe pas une mise à jour à 10 h, en pleine production.

::: facile
D'abord, protéger les gens.
Ensuite, pouvoir produire.
Enfin, garder les secrets.
:::

## Quand ces exigences aident, quand elles gênent

| Situation | Les exigences… | Quoi faire |
|---|---|---|
| Machine reliée au réseau de l'usine | **aident** : tout se règle avant l'achat | les écrire dans la consultation |
| Machine sans aucune connexion | **aident un peu** | garder la règle des clés USB et des sauvegardes |
| Liste de 200 exigences copiées d'un guide | **gênent** : personne ne les vérifiera | en choisir dix, chacune avec son essai |
| Protection qui bloque l'arrêt ou le mode dégradé | **gênent**, et mettent en danger | essayer la machine réseau débranché |

::: facile
On demande avant d'acheter.
Peu d'exigences, mais toutes vérifiées.
La machine doit pouvoir s'arrêter sans le réseau.
:::

> **À retenir** : la cybersécurité d'une machine s'achète avec elle. Après la réception, chaque porte à fermer devient un supplément.

# Les règles et les outils

Le cas suivi est fictif. L'usine AeroRive achète une cellule de palettisation au constructeur Mécapont. Un arrêt y coûte 500 € par heure.

## Règle 1 : faire la liste de ce qui se connecte

Cette règle évite de découvrir, le jour d'une attaque, que la caméra avait sa propre carte de téléphone.

Le guide de l'ANSSI demande une **cartographie** : la carte des équipements et de leurs liaisons. Pour une machine, un tableau suffit :

| Équipement | Logiciel et version | Se connecte à | Pour quoi faire | Qui le suit |
|---|---|---|---|---|
| Automate | V4 | écran, robot, serveur de production | compter, commander | automatisme |
| Écran | V7 | automate | conduire | maintenance |
| Boîtier d'accès distant | V2 | internet | dépanner | informatique |

Le règlement européen sur les machines va dans le même sens. Il s'applique à partir du 20 janvier 2027. La machine devra indiquer les logiciels dont dépend sa sécurité, et garder la trace de leurs modifications (annexe III, point 1.1.9).

**À qui sont les données ?** Le règlement européen sur les données (*Data Act*) s'applique depuis le 12 septembre 2025. L'utilisateur d'une machine connectée a le droit d'accéder aux données qu'elle produit ([CNIL](https://www.cnil.fr/fr/reglement-donnees-data-act-nouveau-cadre-europeen-pour-partage-utilisation-donnees)). Le contrat dit lesquelles, sous quelle forme, et qui d'autre les reçoit.

## Règle 2 : séparer la machine du reste

Cette règle évite qu'une pièce jointe ouverte à la comptabilité arrête la palettisation.

On découpe le réseau en **zones**. Entre deux zones, un **pare-feu** laisse passer ce qui est écrit dans une liste, et bloque le reste.

![Trois zones : les bureaux avec la messagerie et le suivi de production ; un passage contrôlé avec le pare-feu et l'accès distant ouvert à la demande ; la machine avec automate, écran, robot et caméra ; seuls les compteurs sortent](img/cyber-zones.svg)

**Sur le schéma.**

- **Vert.** Les équipements de la machine se parlent entre eux.
- **Gris.** Le seul passage. Il se surveille, et se coupe d'un geste.
- **Interprétation.** Le bureau reçoit les compteurs. Il n'a aucune raison d'écrire dans l'automate.

La liste des passages s'appelle une **matrice de flux**. Chaque ligne dit qui parle à qui, dans quel sens, et pour quoi faire. Une ligne que personne ne sait justifier se supprime.

## Règle 3 : un compte par personne, un mot de passe solide

Cette règle évite « admin / 1234 », écrit au feutre dans l'armoire.

- Chaque mot de passe d'usine est changé avant la réception.
- Chaque personne a son compte, avec les droits de son métier.
- Le compte d'une personne qui part se ferme le jour même.
- Un compte de secours reste sous enveloppe. On change son mot de passe après chaque usage.

Quand l'opérateur doit agir vite, un compte commun à l'écran peut se défendre. Il donne alors peu de droits : démarrer, arrêter, choisir un format.

Un mot de passe résiste par sa **longueur**. Avec $c$ caractères possibles et une longueur $L$, le nombre d'essais à faire est au plus :

$$N = c^L$$

La durée d'une attaque qui essaie tout vaut alors $N/v$, où $v$ est le nombre d'essais par seconde.

**Ce que cela représente.**

- **Données.** Un code de 4 chiffres, donc $c = 10$ et $L = 4$, essayé une fois par seconde.
- **Résultat.** $N = 10^4 = 10\,000$ essais, soit $10\,000/3\,600 \approx 2{,}8$ h.
- **Interprétation.** Une nuit suffit. Bloquer le compte quelques minutes après cinq erreurs change tout.

Ce calcul suppose un mot de passe tiré au hasard. « Palettiseur2026 » est long, mais un attaquant l'essaiera dans les premiers.

## Règle 4 : ouvrir l'accès à distance à la demande

Cette règle évite un robot qui démarre parce qu'un technicien, à 400 km, a cliqué sur le mauvais site.

L'accès à distance rend service : une panne résolue en une heure, sans voyage. Pour ces opérations, l'ANSSI recommande une connexion ouverte à la demande et pour une durée définie, par exemple 4 h. En pratique :

1. le technicien du fournisseur **appelle** l'atelier ;
2. une personne présente vérifie que la machine est **arrêtée et dégagée** ;
3. elle ouvre l'accès, avec une clé ou un bouton ;
4. le technicien se connecte avec **son** compte, et une deuxième preuve, comme un code sur son téléphone ;
5. la connexion est **enregistrée**, puis se ferme seule ;
6. on note ce qui a été modifié, et l'on refait une sauvegarde.

**La consignation reste nécessaire.** Un accès informatique fermé ne protège pas celui qui entre dans la cellule. Le cours [Prévenir les risques d'un chantier](prevention-chantier.md) montre comment couper les énergies.

## Règle 5 : prévoir les mises à jour, et leur fin

Cette règle évite une machine prévue pour 20 ans, pilotée par un ordinateur que plus personne ne corrige au bout de 6.

Un logiciel a des défauts que l'on découvre après la vente : ce sont des **vulnérabilités**. Le fournisseur les corrige par une mise à jour. On lui demande donc :

- comment il prévient ses clients, et en combien de temps ;
- jusqu'à quelle **date** il corrige chaque logiciel ;
- comment revenir en arrière si la mise à jour échoue ;
- qui la pose, et pendant quel arrêt.

Une mise à jour s'essaie d'abord, puis se pose machine arrêtée, avec une sauvegarde sous la main. Si elle touche une fonction de sécurité, on refait les essais de sécurité.

Le règlement européen sur la **cyberrésilience** (2024/2847) impose ces réponses aux fabricants de produits numériques, en deux temps :

| Date | Ce qui s'applique |
|---|---|
| 11 septembre 2026 | le fabricant signale les vulnérabilités exploitées : première alerte en 24 h |
| 11 décembre 2027 | l'ensemble des exigences, dont une période de suivi annoncée, d'au moins 5 ans sauf usage prévu plus court |

Une machine livrée en 2027 mérite donc une question écrite : « ce produit sera-t-il conforme, et suivi jusqu'à quand ? »

**Votre entreprise aussi peut être concernée.** La directive européenne **NIS 2** impose des mesures de cybersécurité à des entreprises de nombreux secteurs, dont une partie de l'industrie. En France, c'est la [loi n° 2026-1234 du 23 décembre 2026](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055332485). Sa partie cybersécurité s'applique depuis le 25 décembre 2026 ([analyse d'un cabinet d'avocats](https://www.hlc.com/fr/publications/loi-resilience-ce-que-la-transposition-de-nis2-change-pour-15-000-entites)). Le détail des mesures attend encore des décrets.

On demande dès maintenant au service informatique si l'entreprise est visée.

**Quand la correction n'existe plus**, on isole l'équipement : aucune connexion, sauf celle dont on ne peut pas se passer. Puis on inscrit son remplacement au budget.

## Règle 6 : sauvegarder, et surtout recharger

Cette règle évite la clé USB étiquetée « sauvegarde », et vide.

On sauvegarde tout ce qu'il faut pour reconstruire la machine : programmes, réglages, recettes, configuration du réseau, logiciels internes des cartes.

![Trois copies : dans la machine, sur le serveur, et hors ligne sur un disque débranché rangé ailleurs ; seule la troisième reste intacte si la carte casse et si le virus passe ; un essai de rechargement complète le tout](img/cyber-sauvegarde.svg)

**Sur le schéma.**

- **Trois copies, deux supports.** Celle qui tourne, et deux sauvegardes.
- **Vert.** Une copie **hors ligne**. Un programme malveillant n'atteint pas un disque débranché.
- **Orange.** L'essai. Sans lui, on espère avoir une sauvegarde.
- **Interprétation.** L'ANSSI appelle cela la règle « 3 – 2 – 1 ». Elle conseille aussi de sauvegarder **avant et après** chaque modification.

Le coût d'un arrêt se chiffre simplement :

$$C = a \times d$$

- $C$ : le coût de l'arrêt, en € ;
- $a$ : le coût d'une heure d'arrêt ;
- $d$ : la durée pour remettre en marche, en heures de production.

**Ce que cela représente.**

- **Données.** $a = 500$ €. Avec une sauvegarde essayée, $d = 2$ h. Sans elle, il faut réécrire le programme : trois jours de 14 h.
- **Résultat.** $C = 1\,000$ € dans le premier cas, et $C = 500 \times 42 = 21\,000$ € dans le second.
- **Interprétation.** L'essai de rechargement prend deux heures, une fois. Il se fait pendant la réception, tant que le fournisseur est là.

## Règle 7 : écrire des exigences qui se vérifient

Cette règle évite « la machine sera sécurisée », phrase que tout le monde signe et que personne ne contrôle.

Une exigence dit **qui** fait **quoi**, avec une valeur, et l'essai qui la prouve. Le cours [Décrire un cas d'utilisation](../../informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md) donne la méthode : à chaque scénario, son essai.

| Exigence | Essai à la réception |
|---|---|
| Aucun mot de passe d'usine ne reste actif | essayer ceux de la notice : tous refusés |
| Après 5 erreurs, le compte se bloque 10 min | faire 5 erreurs, puis taper le bon mot de passe |
| L'accès distant se ferme seul après 4 h | ouvrir à 8 h, vérifier à 12 h |
| Réseau débranché, la machine finit son cycle et s'arrête en sécurité | débrancher en plein cycle |
| Le programme se recharge en 2 h au plus | le faire faire par un technicien de l'usine |
| Les ports USB et réseau inutilisés sont coupés | brancher un appareil d'essai |
| Chaque logiciel a une date de fin de suivi | lire la liste remise |

Ces essais entrent dans le programme de réception, avec les autres. Un écart se traite comme une cadence trop basse : on corrige avant de payer le solde.

## Règle 8 : préparer la mauvaise journée

Cette règle évite le réflexe de tout redémarrer, qui efface les traces et réveille parfois le problème.

Une page, affichée près de la machine, suffit :

1. **Mettre les personnes en sécurité**, puis arrêter la machine normalement.
2. **Couper le réseau** : débrancher le câble. Laisser l'ordinateur touché allumé, car sa mémoire contient des preuves.
3. **Débrancher les sauvegardes** encore reliées au réseau.
4. **Appeler** le service informatique, au numéro écrit sur la page.
5. **Ne pas payer** et ne rien effacer.
6. **Recharger** depuis la copie hors ligne, quand l'informatique donne son accord.

Ces conseils viennent du site public [Cybermalveillance](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/rancongiciels-ransomwares). On ajoute, pour l'atelier, la façon de produire sans réseau : quels formats, quelle feuille à remplir, combien de temps.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Unité ou exemple |
|---|---|---|
| $c$, $L$ | caractères possibles, longueur du mot de passe | 10 et 4 |
| $N$, $v$ | nombre d'essais, essais par seconde | 10 000 ; 1 par seconde |
| $C$, $a$, $d$ | coût d'un arrêt, coût d'une heure, durée | €, €/h, h |
| Zone | groupe d'équipements qui se font confiance | la machine |
| Pare-feu | filtre entre deux zones | laisse sortir les compteurs |
| Matrice de flux | liste de ce qui a le droit de passer | qui, vers qui, pour quoi |
| Vulnérabilité | défaut qu'un attaquant peut utiliser | corrigée par une mise à jour |
| Rançongiciel | programme qui bloque les fichiers contre de l'argent | se propage par le réseau |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Besoin : quelles<br/>données, pour qui ?"] --> E["Exigences<br/>informatiques"]
    E --> C["Consultation"]
    C --> R["Essais<br/>de réception"]
    R --> S["Sauvegardes<br/>et comptes"]
    S --> M["Maintenance"]
    M --> F["Retrait :<br/>données effacées"]
```

Le cours [Consulter les fournisseurs](exigences-consultation-fournisseurs.md) apprend à écrire une exigence. Celui-ci en ajoute une famille, que l'on oublie souvent, car l'atelier pense que l'informatique s'en occupe, et l'inverse.

Il complète aussi le [marquage CE](securite-machine-marquage-ce.md). Une barrière immatérielle ne protège plus personne si l'on peut la désactiver depuis un ordinateur portable.

# Exemple travaillé

La cellule d'AeroRive arrive dans trois mois. Mécapont écrit : « Notre boîtier reste connecté en permanence, c'est plus simple pour vous aider. »

**Étape 1, comprendre le besoin.** Deux besoins se cachent dans cette phrase. AeroRive veut un dépannage rapide. Mécapont veut éviter un voyage. Aucun des deux ne demande une connexion la nuit.

**Étape 2, lister les flux.** L'équipe remplit la matrice :

| De | Vers | Pour quoi faire | Décision |
|---|---|---|---|
| Automate | serveur de production | compteurs, toutes les minutes | autorisé |
| Serveur de production | automate | format à produire | refusé : l'opérateur le choisit à l'écran |
| Mécapont | automate | dépannage | à la demande, 4 h |
| Écran | internet | rien trouvé | coupé |

**Étape 3, écrire le scénario.** « Un technicien de Mécapont appelle. La cheffe d'équipe vérifie que la cellule est vide et arrêtée. Elle tourne la clé d'accès. Le technicien se connecte avec son compte. L'accès se ferme au bout de 4 h, ou quand elle retourne la clé. »

**Étape 4, en tirer les essais.** Trois scénarios, trois essais : la clé est tournée, l'accès marche ; la clé n'est pas tournée, l'accès est refusé ; 4 h passent, l'accès se coupe.

**Étape 5, comparer les coûts.** L'interrupteur à clé et son réglage coûtent 1 200 €. Un seul arrêt de 3 jours en coûte 21 000.

**Étape 6, la réception.** Cinq essais réussissent. Le sixième échoue : le mot de passe d'usine de la caméra fonctionne encore. Mécapont le change le jour même, et l'on refait l'essai.

**Ce que cela représente.**

- **Données.** Quatre flux proposés, six essais.
- **Résultat.** $1\,200 / 21\,000 \approx 6\ \%$ : la clé coûte une petite part d'un seul arrêt évité.
- **Interprétation.** L'aide à distance reste possible. Seule change la personne qui ouvre la porte.

Ce programme relit une matrice de flux et signale ce qui manque :

```python run
flows = [
    ("automate", "serveur", "compteurs", "toujours"),
    ("Mécapont", "automate", "dépannage", "à la demande"),
    ("écran", "internet", "", "toujours"),
    ("Mécapont", "robot", "réglages", "toujours"),
]
outside = {"Mécapont", "internet"}

for source, target, reason, opening in flows:
    remarks = []
    if not reason:
        remarks.append("aucune raison : à couper")
    if {source, target} & outside and opening == "toujours":
        remarks.append("ouvert en permanence vers l'extérieur")
    print(f"{source} vers {target} : {', '.join(remarks) or 'accepté'}")
```

# Pièges classiques

> **Piège classique** : croire qu'une petite usine n'intéresse personne.
>
> **Copie fautive.** « Qui voudrait attaquer notre palettiseur ? »
>
> **Diagnostic.** Un rançongiciel ne choisit pas toujours sa cible. Il prend les postes qu'il trouve.
>
> **Correction.** On part d'une autre question : « combien coûte un arrêt ? »

> **Piège n°2** : une sauvegarde jamais rechargée.
>
> **Copie fautive.** « Tout est sauvegardé chaque nuit. » Personne n'a essayé.
>
> **Diagnostic.** Le fichier peut être vide, trop ancien, ou exiger un logiciel que l'usine n'a pas.
>
> **Correction.** On recharge une fois pendant la réception, puis à date fixe.

> **Piège n°3** : mettre à jour sans prévenir l'atelier.
>
> **Copie fautive.** Une mise à jour automatique redémarre l'écran en plein cycle.
>
> **Diagnostic.** Une habitude de bureau appliquée à une machine.
>
> **Correction.** Pas de mise à jour automatique : un arrêt prévu, une sauvegarde, un essai.

> **Piège n°4** : compter sur la seule séparation des réseaux.
>
> **Copie fautive.** « La machine n'est pas reliée à internet, donc elle ne risque rien. »
>
> **Diagnostic.** L'ordinateur portable du dépanneur et sa clé USB passent la porte à pied.
>
> **Correction.** On fournit une clé réservée à la machine, contrôlée avant usage.

> **Piège n°5** : oublier l'ancien boîtier.
>
> **Copie fautive.** Le contrat du fournisseur est fini depuis un an. Son accès marche encore.
>
> **Diagnostic.** Personne n'était chargé de le fermer.
>
> **Correction.** Chaque accès a un responsable et une date de fin. On relit la liste deux fois par an.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trouver les portes

**Difficulté : 1/5**

Une étuve a un écran, un port USB en façade, un câble réseau vers le serveur qualité, et une boîte de connexion pour le fournisseur. Un mot de passe unique est collé sur l'écran.

1. Lister les entrées possibles.
2. Pour chacune, dire si elle sert, et proposer une action.
3. Laquelle traiter en premier ?

**Solution**

1. et 2.

| Entrée | Sert-elle ? | Action |
|---|---|---|
| Port USB | oui, pour les recettes | clé réservée, port fermé le reste du temps |
| Câble réseau | oui, pour la qualité | pare-feu : l'étuve envoie, rien n'entre |
| Boîte du fournisseur | oui, quelques fois par an | ouverture à la demande |
| Mot de passe collé | non | un compte par personne |

3. La boîte du fournisseur, reliée à internet jour et nuit. Un attaquant peut l'essayer sans venir sur place.

## Exercice 2 — Quatre chiffres ou douze caractères ?

**Difficulté : 2/5**

Un robot demande un code de 4 chiffres. Un attaquant fait un essai par seconde.

1. Combien de codes existe-t-il ? Combien de temps pour tous les essayer ?
2. On bloque l'accès 10 min après chaque série de 5 erreurs. Quelle durée faut-il maintenant ?
3. On passe à 12 caractères tirés au hasard parmi 62. Calculer le nombre de possibilités.
4. Un ordinateur en essaie un milliard par seconde sur un fichier volé. Combien d'années lui faudrait-il ?

**Solution**

1. $N = 10^4 = 10\,000$ codes, donc 10 000 s, soit environ 2,8 h.

2. Il faut $10\,000/5 = 2\,000$ séries. Les blocages durent $2\,000 \times 10 = 20\,000$ min, soit environ 14 jours. Quelqu'un aura le temps de s'en apercevoir.

3. $N = 62^{12} \approx 3{,}2 \times 10^{21}$.

4. $3{,}2 \times 10^{21}/10^9 = 3{,}2 \times 10^{12}$ s. Une année compte environ $3{,}15 \times 10^7$ s : il faudrait près de 100 000 ans.

**À retenir.** Ajouter des caractères multiplie la durée. Bloquer après quelques erreurs la multiplie aussi, sans rien demander à la mémoire.

## Exercice 3 — L'appel de 16 h

**Difficulté : 3/5**

À 16 h, un homme appelle l'atelier : « Bonjour, c'est la maintenance de Mécapont. Il y a une mise à jour urgente. Ouvrez l'accès et donnez-moi votre mot de passe, ça ira plus vite. »

1. Citer trois signes qui doivent alerter.
2. Comment vérifier que l'appel est vrai ?
3. L'appel est vrai et l'intervention utile. Que faire avant d'ouvrir ?
4. Quelle phrase ajouter au contrat pour que cela n'arrive plus ?

**Solution**

1. L'urgence, la demande du mot de passe, et un appel que personne n'attendait. Un vrai technicien a son propre compte.

2. Raccrocher, puis rappeler le numéro **du contrat**, pas celui qui s'affiche.

3. Vérifier que la mise à jour est prévue, que la cellule est vide et arrêtée, et qu'une sauvegarde récente existe. Ouvrir ensuite pour une durée limitée.

4. « Toute intervention à distance est annoncée par écrit la veille, avec le nom du technicien. Aucun mot de passe d'AeroRive n'est demandé. »

## Exercice 4 — Réécrire quatre exigences

**Difficulté : 3/5**

Un cahier des charges contient ces phrases :

- **a.** « La machine sera protégée contre les virus. »
- **b.** « Les mots de passe seront robustes. »
- **c.** « Le fournisseur assurera les mises à jour. »
- **d.** « Une sauvegarde sera fournie. »

1. Quel est leur défaut commun ?
2. Réécrire chacune avec une valeur et un essai.
3. Lequel de ces essais peut réussir alors que la machine est devenue dangereuse ?

**Solution**

1. Aucune ne dit comment vérifier. Le fournisseur et le client signeront en pensant à deux choses différentes.

2.

| Phrase | Exigence | Essai |
|---|---|---|
| a | seuls les flux de la liste passent ; les ports inutilisés sont coupés | brancher un appareil d'essai : refusé |
| b | 12 caractères au moins, aucun mot de passe d'usine actif | essayer ceux de la notice : refusés |
| c | corrections annoncées sous 30 jours, suivi écrit jusqu'en 2037 | lire l'engagement signé |
| d | programmes, réglages et réseau, rechargés en 2 h au plus | rechargement par un technicien de l'usine |

3. Le rechargement. Une sauvegarde peut rendre fidèlement un mauvais programme. Après le rechargement, on refait aussi les essais de sécurité.

## Exercice 5 — La matrice à corriger

**Difficulté : 4/5**

Voici la matrice de flux d'une ligne :

| De | Vers | Pour quoi faire | Ouverture |
|---|---|---|---|
| Automate | serveur de production | compteurs | toujours |
| Tous les bureaux | écran de la ligne | « voir » | toujours |
| Fournisseur du robot | robot | dépannage | toujours |
| Caméra | internet | inconnue | toujours |
| Ordinateur de maintenance | automate | programme | toujours |

1. Quels flux garder tels quels ?
2. Modifier ou supprimer les autres, avec une raison.
3. La direction veut suivre la production depuis un téléphone. Comment faire sans ouvrir la zone de la machine ?
4. On coupe la caméra d'internet. Le lendemain, elle ne contrôle plus rien. Que s'est-il passé, et que faire ?

**Solution**

1. Le premier : un sens unique, une raison claire.

2. Quatre corrections :

   - **Bureaux vers écran.** Supprimer. Les bureaux lisent le serveur, qui a déjà les compteurs.
   - **Fournisseur du robot.** À la demande, durée limitée, compte à son nom.
   - **Caméra vers internet.** Couper, après avoir demandé au fournisseur à quoi ce flux sert.
   - **Ordinateur de maintenance.** Ouvrir pendant les interventions seulement, depuis un poste réservé.

3. Le téléphone consulte le serveur de production, dans la zone des bureaux. La machine ne voit jamais le téléphone.

4. La caméra envoyait ses images chez son fabricant pour les analyser. Il faut soit un logiciel installé sur place, soit un flux écrit et limité à une seule adresse. Il fallait demander avant l'achat : « que se passe-t-il sans réseau ? ».

## Exercice 6 — Lundi, 6 h

**Difficulté : 4/5**

Lundi à 6 h, l'écran de la ligne affiche une demande de rançon. L'usine a une sauvegarde sur le serveur, faite dimanche, et une copie de 9 jours sur un disque débranché. Depuis cette copie, on a modifié deux recettes, notées dans le cahier. Un arrêt coûte 500 € par heure, sur 14 h par jour.

1. Un opérateur veut éteindre l'ordinateur. Que lui dire ?
2. Quelle sauvegarde utiliser, et pourquoi ?
3. Recharger prend 3 h, ressaisir les deux recettes 1 h, vérifier la sécurité 2 h. L'accord de l'informatique arrive à 10 h. Calculer le coût de l'arrêt.
4. Sans disque débranché, il aurait fallu 4 jours. Calculer l'écart.
5. Proposer deux améliorations.

**Solution**

1. De débrancher le câble réseau, et de laisser l'ordinateur allumé. Sa mémoire contient des traces utiles à l'enquête.

2. Le disque débranché. La copie de dimanche était reliée au réseau, et le programme malveillant a pu l'atteindre. L'informatique peut l'examiner plus tard.

3. De 6 h à 10 h : 4 h. Puis $3 + 1 + 2 = 6$ h. Au total 10 h, soit $500 \times 10 = 5\,000$ €.

4. $500 \times 4 \times 14 = 28\,000$ €. L'écart vaut 23 000 €, pour un disque et une étagère.

5. Refaire la copie hors ligne après chaque modification, ce qui supprime l'heure de ressaisie. Écrire à l'avance qui donne l'accord, ce qui réduit les 4 h d'attente.

## Exercice 7 — Tous les combien ? (exercice pivot : dérivée)

**Difficulté : 5/5**

Pendant la mise au point, le programme change chaque jour. Une sauvegarde complète prend 30 min à un technicien, soit $c = 25$ €. L'année de mise au point compte $J = 220$ jours. On craint en moyenne $\lambda = 0{,}5$ perte du programme par an. Refaire une journée de réglages coûte $h = 400$ €. On sauvegarde tous les $T$ jours.

**Rappel.** Le coût d'une période trop courte et celui d'une période trop longue se croisent, comme dans le [lot économique de Wilson](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md). La dérivée de $1/T$ est $-1/T^2$.

1. Exprimer le coût annuel des sauvegardes en fonction de $T$.
2. Une perte arrive n'importe quand entre deux sauvegardes. Combien de jours de travail perd-on en moyenne ? En déduire le coût annuel du travail perdu.
3. Trouver la période $T^*$ qui rend le coût total le plus petit.
4. Comparer avec 5 et 10 jours. Que choisir en pratique ?
5. Un an plus tard, le programme ne change plus que 12 fois par an. Que proposer ?

![Exercice 7 : le coût des sauvegardes baisse quand la période augmente, le travail perdu augmente ; leur somme passe par un minimum vers 7,4 jours, et reste presque plate entre 5 et 10 jours](img/cyber-ex-periode.svg)

**Sur le graphe.**

- **Courbe bleue.** Sauvegarder souvent coûte du temps.
- **Droite orange.** Attendre fait perdre plus de travail.
- **Interprétation.** Le minimum se trouve là où les deux coûts sont égaux.

**Solution**

1. On fait $J/T$ sauvegardes par an :

$$C_1(T) = \frac{c\,J}{T}$$

2. En moyenne, la perte tombe au milieu : on perd $T/2$ jours. D'où :

$$C_2(T) = \lambda\,h\,\frac{T}{2}$$

3. On dérive la somme :

$$C'(T) = -\frac{c\,J}{T^2} + \frac{\lambda\,h}{2}$$

   Cette dérivée est négative, puis positive. Elle s'annule au minimum :

$$T^* = \sqrt{\frac{2\,c\,J}{\lambda\,h}}$$

   En nombres, $T^* = \sqrt{2 \times 25 \times 220/(0{,}5 \times 400)} = \sqrt{55} \approx 7{,}4$ jours.

4. $C(5) = 1\,100 + 500 = 1\,600$ €, $C(10) = 550 + 1\,000 = 1\,550$ € et $C(7{,}4) \approx 1\,483$ €. Les trois se valent presque. On choisit **chaque vendredi**, tous les 5 jours de travail : une habitude simple s'oublie moins qu'un calcul exact.

5. Sauvegarder **après chaque modification** : $12 \times 25 = 300$ € par an, et presque aucun travail perdu. Le calendrier avait un sens tant que tout changeait chaque jour.

**À retenir.** La formule répond à la question posée. Ici, la meilleure réponse vient d'une autre question : « quand le programme change-t-il ? »

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Hugo affirme : « Notre machine n'est pas sur internet, donc elle n'a pas besoin de sauvegarde. » Vrai ou faux ? Justifiez.
2. Que veut dire la règle « 3 – 2 – 1 » ?
3. Combien de codes de 6 chiffres existe-t-il ?
4. Que fait-on en premier quand l'écran d'une machine affiche une demande de rançon ?
5. Cette question vient du cours sur les cas d'utilisation. À quoi sert un scénario où quelque chose se passe mal ?

**Solution**

1. **Faux.** Une clé USB, une carte qui casse ou une erreur suffisent à perdre le programme. À revoir : [Règle 6](#regle-6-sauvegarder-et-surtout-recharger).
2. **Trois copies, sur deux supports, dont une hors ligne.** À revoir : [Règle 6](#regle-6-sauvegarder-et-surtout-recharger).
3. **Un million.** $10^6$. À revoir : [Règle 3](#regle-3-un-compte-par-personne-un-mot-de-passe-solide).
4. **Mettre les personnes en sécurité, puis débrancher le réseau.** À revoir : [Règle 8](#regle-8-preparer-la-mauvaise-journee).
5. **À écrire ce que le système doit faire alors, et l'essai qui le vérifie.** À revoir : [Décrire un cas d'utilisation](../../informatique/analyse-du-besoin/diagramme-cas-utilisation-scenario.md).

## L'essentiel

- On protège les personnes, puis la production, puis les informations.
- On liste les équipements, leurs logiciels et leurs liaisons.
- La machine a sa zone. Entre deux zones, seul passe ce qui est écrit.
- Un compte par personne, aucun mot de passe d'usine :
  - $\boldsymbol{N = c^L}$
- L'accès à distance s'ouvre à la demande, par quelqu'un qui voit la machine.
- Trois copies, deux supports, une hors ligne, et un rechargement essayé.
- Chaque exigence a une valeur et un essai de réception.
- Image mentale : une maison. On ne mure pas les portes. On sait qui a une clé, on change la serrure quand quelqu'un part, et l'on garde un double chez un voisin.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir ce qui est connecté | tableau : équipement, version, liaison, raison, responsable | Règle 1 |
| Limiter la propagation | zones, pare-feu, matrice de flux | Règle 2 |
| Estimer la force d'un mot de passe | caractères possibles puissance longueur ÷ essais par seconde | Règle 3 |
| Autoriser un dépannage à distance | appel, machine dégagée, ouverture courte, trace | Règle 4 |
| Éviter un logiciel abandonné | date de fin de suivi écrite au contrat | Règle 5 |
| Pouvoir repartir | 3 copies, 2 supports, 1 hors ligne, essai | Règle 6 |
| Chiffrer un arrêt | coût d'une heure × durée de remise en marche | Règle 6 |
| Écrire une exigence | qui, quoi, valeur, essai | Règle 7 |
| Réagir à une attaque | personnes, réseau, sauvegardes, appel, rechargement | Règle 8 |
| Choisir une fréquence de sauvegarde | racine de (2 × coût × jours ÷ (pertes × coût d'un jour)) | Exercice 7 |

# Ressources et liens

## Sources du cours

- [La cybersécurité des systèmes industriels, mesures détaillées (ANSSI, novembre 2025)](https://messervices.cyber.gouv.fr/documents-guides/Guide_Systemes_industriels__Mesures_detaillees_v2.pdf) : sauvegardes (R8 à R11), cahier des charges (R27 à R31), fin de suivi (R58), accès à distance (R129).
- [Sauvegarde des systèmes d'information : les bases (ANSSI)](https://messervices.cyber.gouv.fr/guides/fondamentaux-sauvegarde-systemes-dinformation) : la règle « 3 – 2 – 1 ».
- [Règlement (UE) 2024/2847 sur la cyberrésilience (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2024/2847/oj) : période de suivi, signalement, dates d'application.
- [Règlement (UE) 2023/1230 sur les machines (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) : annexe III, points 1.1.9 et 1.2.1.
- [Rançongiciel : que faire ? (Cybermalveillance)](https://www.cybermalveillance.gouv.fr/tous-nos-contenus/fiches-reflexes/rancongiciels-ransomwares) : les premiers gestes.
- [Règlement sur les données, *Data Act* (CNIL)](https://www.cnil.fr/fr/reglement-donnees-data-act-nouveau-cadre-europeen-pour-partage-utilisation-donnees) : objets connectés, dates d'application.
- [Loi n° 2026-1234 du 23 décembre 2026 sur la résilience et la cybersécurité (Légifrance)](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055332485) : le texte qui transpose la directive NIS 2.
- [Loi Résilience, ce que change la transposition de NIS 2 (cabinet HLC)](https://www.hlc.com/fr/publications/loi-resilience-ce-que-la-transposition-de-nis2-change-pour-15-000-entites) : entreprises visées, application immédiate, décrets attendus.

## Vidéos et liens

- [Vidéos : cybersécurité des automates et des systèmes industriels (YouTube)](https://www.youtube.com/results?search_query=cybers%C3%A9curit%C3%A9+syst%C3%A8mes+industriels+ANSSI)
- [Vidéos : sauvegarder et recharger un programme d'automate (YouTube)](https://www.youtube.com/results?search_query=sauvegarde+programme+automate+industriel)
- [Risques](../../management-de-projet/fil-4-pilotage/risques.md) : classer une menace avec sa probabilité et sa gravité.
