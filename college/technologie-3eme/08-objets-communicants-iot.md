---
id: Timmy-TEC-3EM-OCOM-001
titre: Objets communicants, réseaux et internet des objets (IoT)
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, objets communicants, réseau, adresse IP, masque, IoT, Modbus, MQTT, débit]
ordre: 8
resume: Une ruche qui prévient quand elle est pleine, une montre qui compte les pas, une machine qui appelle avant de tomber en panne. Ces objets mesurent, puis racontent. Ce cours apprend à choisir leur liaison, à faire durer leur pile, à calculer les limites d'une réponse à distance, et à se demander ce qu'ils disent de nous.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [signaux et codage de l'information](07-signaux-codage-information.md) · **Sert à** : [programmation et robotique](09-programmation-robotique.md), [projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · objets communicants et circulation de l'information dans un réseau informatique

**À la fin de ce cours, vous saurez :**

- reconnaître un objet communicant et choisir sa liaison (exercices 1 et 2) ;
- lire un message et gérer des adresses (exercices 3 et 4) ;
- calculer une distance maximale à partir d'un temps de réponse (exercice 5) ;
- repérer ce que des données révèlent d'une personne (exercice 6) ;
- calculer l'autonomie d'une pile et régler un parc d'objets (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un objet qui raconte

Une balance ordinaire affiche un poids. Une balance **communicante** l'envoie aussi à un téléphone. L'objet ne se contente plus de mesurer : il raconte.

Le voyage d'une mesure a quatre étapes :

1. **L'objet** mesure, puis envoie un petit message.
2. **La passerelle**, souvent une box, transmet ce message à Internet.
3. **Le serveur** range la mesure et la compare aux précédentes.
4. **La personne** la lit, ou reçoit une alerte.

Tous ces objets forment l'**Internet des objets**, ou IoT en anglais.

![Une ruche envoie son poids à une passerelle, qui le transmet à un serveur, qui prévient le téléphone de l'apicultrice](img/iot-chaine.svg)

**Sur le schéma.**

- **Flèches bleues.** La mesure va vers le serveur.
- **Flèche orange.** L'alerte va vers la personne.
- **Interprétation.** Si une seule étape s'arrête, l'apicultrice ne reçoit rien. Elle doit pouvoir le savoir.

::: facile
L'objet mesure et envoie.
La box transmet.
Le serveur range.
La personne lit le résultat.
:::

## Choisir sa liaison

On ne crie pas pour parler à son voisin de table. Pour un objet aussi, on choisit la liaison selon la distance et la taille du message.

| Liaison | Distance | Débit | Énergie | Exemple |
|---|---|---|---|---|
| Bluetooth | quelques mètres | moyen | faible | écouteurs |
| Wi-Fi | une maison | fort | forte | caméra |
| réseau mobile | tout le pays couvert | fort | forte | voiture |
| radio à longue portée | plusieurs kilomètres | très faible | très faible | ruche, compteur d'eau |
| câble | un bâtiment | très fort | sans batterie | machine d'usine |

Aucune ligne ne gagne partout. Aller loin, vite, et sans consommer : on obtient souvent deux de ces trois qualités, rarement les trois.

::: facile
Loin et petit message : radio à longue portée.
Près et gros message : Wi-Fi.
Machine fixe : câble.
:::

## Dormir pour durer

Envoyer un message par radio demande beaucoup d'énergie. Un objet sur pile dort donc presque tout le temps. Il se réveille, mesure, envoie, puis se rendort. L'exemple travaillé montre que ce simple choix fait passer l'autonomie de moins d'un jour à plus de trois ans.

::: facile
Envoyer un message use la pile.
L'objet dort entre 2 messages.
Ainsi, la pile dure des années.
:::

## Des données qui parlent de vous

Un compteur d'électricité ne connaît pas votre nom. Mais ses mesures disent à quelle heure vous vous levez, et quand la maison est vide. Des données banales deviennent **personnelles** dès qu'elles décrivent la vie de quelqu'un.

La CNIL (Commission nationale de l'informatique et des libertés) protège nos données. Elle conseille de changer le mot de passe donné à l'achat, et de sécuriser le téléphone et le Wi-Fi reliés à l'objet.

::: facile
Un objet peut en dire long sur vous.
Changez le mot de passe donné à l'achat.
Donnez seulement les informations utiles.
:::

# Les formules

## L'autonomie d'une pile

Une pile contient une **charge**, écrite dessus en milliampères-heures (mAh). Une pile de 2 400 mAh peut fournir 1 milliampère pendant 2 400 heures, ou 2 milliampères pendant 1 200 heures. Si l'objet utilise $u$ mAh par heure, une pile de charge $Q$ dure :

$$t = \frac{Q}{u}$$

**Ce que cela représente.**

- **Données.** Une pile de 2 400 mAh, un objet qui utilise 0,1 mAh par heure.
- **Résultat.** $t = \dfrac{2\,400}{0{,}1} = 24\,000$ heures.
- **Interprétation.** Cela fait 1 000 jours. En réalité, le froid et l'âge usent la pile un peu plus vite.

## La distance maximale

Un message fait l'aller et le retour en une durée $t$. Il ne peut pas aller plus vite que la lumière, $c = 300\,000$ km/s environ. Le serveur se trouve donc **au plus** à la distance :

$$d = \frac{c \times t}{2}$$

::: demonstration La distance maximale

**Données.** Un message part, atteint un serveur, et la réponse revient. L'ensemble dure $t$ secondes. Rien ne dépasse la vitesse $c$ de la lumière.

**On cherche.** La plus grande distance $d$ possible entre l'objet et le serveur.

**Raisonnement.** Démonstration directe : on écrit la longueur du trajet, puis on partage en deux.

**Étape 1, le trajet le plus long.** En $t$ secondes, à la vitesse $c$, on parcourt au plus $c \times t$.

**Étape 2, l'aller et le retour.** Ce trajet compte deux fois la distance : $2 \times d = c \times t$ au plus.

**Étape 3, partager.** On divise par 2 :

$$d = \frac{c \times t}{2}$$

**Conclusion.** Avec $c$ en km/s et $t$ en secondes, $d$ est en kilomètres. Le serveur peut être plus près, jamais plus loin.

**Source.** [Bureau international des poids et mesures, *Le mètre*](https://www.bipm.org/fr/si-base-units/metre) : la vitesse de la lumière dans le vide vaut exactement 299 792 458 m/s.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Signaux et codage<br/>chapitre 7"] --> O["Objets communicants<br/>ce cours"]
    R["Réseaux et Web<br/>informatique"] --> O
    O --> P["Programmation et robotique<br/>chapitre 9"]
    O --> T["Projet technique<br/>chapitre 10"]
```

- **Avant.** Le [chapitre 7](07-signaux-codage-information.md) a transformé une mesure en message. Le cours [réseaux et Web](../informatique-3eme/09-reseaux-web-objets-communicants.md) explique comment il voyage.
- **Après.** Au [chapitre 9](09-programmation-robotique.md), on programme l'objet. Au [chapitre 10](10-projet-technique-cdcf-maquettage.md), on le construit.

# Exemple travaillé

**La situation.** Un capteur mesure l'humidité d'un potager. Il fonctionne avec une pile de 2 400 mAh. Réveillé, il utilise 120 milliampères. Endormi, il utilise 0,01 milliampère. À chaque réveil, il lui faut 2 secondes pour mesurer et envoyer.

**Étape 1, s'il ne dort jamais.** Il utilise 120 mAh par heure :

$$2\,400 \div 120 = 20 \text{ heures}$$

La pile est vide le lendemain matin.

**Étape 2, s'il se réveille une fois par heure.** Deux secondes représentent $2 \div 3\,600$ heure. Le réveil coûte donc :

$$120 \times \frac{2}{3\,600} \approx 0{,}067 \text{ mAh}$$

**Étape 3, ajouter le sommeil.** Pendant le reste de l'heure, il utilise environ 0,01 mAh. Total : $0{,}067 + 0{,}01 = 0{,}077$ mAh par heure.

**Étape 4, calculer l'autonomie.** $2\,400 \div 0{,}077 \approx 31\,000$ heures, soit environ 1 300 jours : plus de 3 ans et demi.

**Étape 5, comparer.** Le programme essaie d'autres rythmes.

```python run
BATTERY = 2400       # mAh
WAKE = 120 * 2 / 3600
SLEEP = 0.01
for name, wakes in (("chaque minute", 60), ("chaque quart d'heure", 4),
                    ("chaque heure", 1)):
    hours = BATTERY / (wakes * WAKE + SLEEP)
    print(f"{name} : environ {hours / 24:.0f} jours")
```

![Autonomie de la pile selon le rythme : moins d'un jour sans sommeil, 25 jours chaque minute, 361 jours chaque quart d'heure, 1 304 jours chaque heure](img/iot-autonomie.svg)

**Sur le graphique.**

- **Chaque barre.** L'autonomie pour un rythme de mesure.
- **Première barre.** On ne la voit presque pas : 20 heures.
- **Interprétation.** L'humidité d'un potager change lentement. Une mesure par heure suffit largement, et la pile dure des années.

# Pièges classiques

> **Piège classique** : confondre programmable et communicant.
>
> **Copie fautive.** « Mon grille-pain a une minuterie, c'est un objet communicant. »
>
> **Diagnostic.** Il suit un réglage, mais il n'envoie rien à personne.
>
> **Correction.** Un objet communicant échange des informations avec un autre appareil.

> **Piège n°2** : oublier le retour.
>
> **Copie fautive.** « Réponse en 20 ms : le serveur est à 6 000 km au plus. »
>
> **Diagnostic.** Le message a fait l'aller **et** le retour.
>
> **Correction.** On divise par 2 : 3 000 km au plus.

> **Piège n°3** : prendre la distance maximale pour la vraie distance.
>
> **Copie fautive.** « Le serveur est à 3 000 km. »
>
> **Diagnostic.** Les appareils prennent du temps pour répondre, et les câbles ne vont pas tout droit.
>
> **Correction.** Il est à 3 000 km **au plus**, souvent bien plus près.

> **Piège n°4** : mesurer « au cas où ».
>
> **Copie fautive.** « Une mesure par seconde, comme cela on ne rate rien. »
>
> **Diagnostic.** La pile se vide en quelques jours, et personne ne lit ces milliers de nombres.
>
> **Correction.** On choisit le rythme selon ce que l'on veut voir.

> **Piège n°5** : croire que le silence veut dire « tout va bien ».
>
> **Copie fautive.** « Pas d'alerte, donc la ruche va bien. »
>
> **Diagnostic.** La pile est peut-être vide.
>
> **Correction.** L'objet envoie un message régulier. S'il manque, c'est une alerte aussi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Communicant ou non ?

**Difficulté : 1/5**

**Énoncé.** Ces objets sont-ils communicants ?

1. Une montre qui envoie le nombre de pas au téléphone.
2. Une calculatrice.
3. Un compteur d'eau lu à distance.
4. Un réveil à piles.
5. Un vélo en libre-service qui signale sa position.

**Solution**

1. **Oui.**
2. **Non** : elle calcule, mais n'échange avec personne.
3. **Oui.**
4. **Non.** S'il se met à l'heure tout seul par radio, il devient communicant.
5. **Oui.**

## Exercice 2 — Quelle liaison ?

**Difficulté : 2/5**

**Énoncé.** Choisissez une liaison dans le tableau du cours. Justifiez en une phrase.

1. Une caméra qui surveille l'entrée d'une maison.
2. Un capteur de niveau dans une rivière, à 6 km du village, sans électricité.
3. Un casque de musique.
4. Un robot fixe d'usine, qui ne doit jamais perdre la liaison.

**Solution**

1. **Wi-Fi** : les images sont lourdes, la distance est courte, et une prise est proche.
2. **Radio à longue portée** : le message est petit, le trajet est long, et la pile doit durer.
3. **Bluetooth** : quelques mètres suffisent, avec peu d'énergie.
4. **Câble** : le robot ne bouge pas de place, et un câble ne subit pas les perturbations de la radio.

## Exercice 3 — Lire un message

**Difficulté : 2/5**

**Énoncé.** Une serre envoie ce message toutes les 5 minutes :

```text
SERRE2;T=22,5;H=61;PILE=80
```

1. Que signifie sans doute chaque partie ?
2. Combien d'octets compte ce message, à un octet par caractère ?
3. Combien d'octets partent en une journée ?
4. On pourrait envoyer seulement 4 octets : un par information. Que gagne-t-on ? Que perd-on ?

**Solution**

1. Le nom de l'objet, la température (22,5 degrés), l'humidité (61 %), la charge de la pile (80 %).
2. On compte les caractères, points-virgules et virgule compris : **26 octets**.
3. $24 \times 60 \div 5 = 288$ messages, donc $288 \times 26 = 7\,488$ octets, environ 7,5 ko.
4. On envoie **6,5 fois moins** d'octets, et la pile dure plus longtemps. Mais une personne ne peut plus lire le message directement : il faut connaître la règle.

```python run
message = "SERRE2;T=22,5;H=61;PILE=80"
parts = message.split(";")
print("objet :", parts[0])
for part in parts[1:]:
    name, value = part.split("=")
    print(name, ":", value)
print(len(message), "octets,", 288 * len(message), "octets par jour")
```

## Exercice 4 — Des adresses pour l'atelier

**Difficulté : 3/5**

**Énoncé.** Dans un atelier, toutes les adresses commencent par `192.168.1`. Le dernier nombre va de 0 à 255, mais le 0 et le 255 sont réservés.

1. Combien d'appareils peut-on relier ?
2. L'atelier a 1 box, 12 ordinateurs et 35 capteurs. Combien d'adresses reste-t-il ?
3. On veut ajouter 220 capteurs. Est-ce possible ?
4. Par erreur, deux capteurs ont l'adresse `192.168.1.40`. Que peut-il se passer ?

**Solution**

1. $256 - 2 = 254$ appareils.
2. $254 - (1 + 12 + 35) = 254 - 48 = 206$ adresses.
3. **Non** : il en manque 14. On crée un second réseau, relié au premier par un routeur.
4. Comme deux maisons avec le même numéro dans une rue : les messages arrivent tantôt chez l'un, tantôt chez l'autre. Les mesures se mélangent ou disparaissent.

## Exercice 5 — Répondre à temps

**Difficulté : 3/5**

**Énoncé.** On prend 300 000 km/s pour la vitesse de la lumière.

1. Un serveur répond en 20 millisecondes. À quelle distance est-il, au plus ?
2. Certains satellites sont à 36 000 km d'altitude. Un message monte au satellite, redescend vers le serveur, puis la réponse fait le même chemin. Quelle distance parcourt-il ?
3. Quelle est la durée minimale de la réponse ?
4. Ce satellite convient-il pour regarder un film ? Pour commander un robot à distance ?

**Solution**

1. $20 \text{ ms} = 0{,}02$ s. $d = 300\,000 \times 0{,}02 \div 2 = 3\,000$ km **au plus**.
2. Quatre fois l'altitude : $4 \times 36\,000 = 144\,000$ km.
3. $144\,000 \div 300\,000 = 0{,}48$ s.
4. **Pour un film, oui** : une demi-seconde d'attente au début ne gêne pas. **Pour le robot, non** : il continuerait d'avancer pendant une demi-seconde après l'ordre d'arrêt. L'arrêt d'urgence se place toujours **sur** le robot.

## Exercice 6 — Ce que dit le compteur

**Difficulté : 4/5**

**Énoncé.** Voici la puissance électrique utilisée par une maison pendant un jour de semaine.

![Puissance heure par heure : 0,1 kilowatt la nuit, 1,5 à 7 heures, 0,1 de 9 à 17 heures, 2 à 19 heures, puis 0,1 à partir de 23 heures](img/iot-compteur.svg)

1. À quelle heure les habitants se lèvent-ils ? Quand la maison est-elle vide ?
2. À qui ces informations pourraient-elles servir, en bien et en mal ?
3. Pour établir une facture mensuelle, a-t-on besoin d'une mesure par heure ?
4. Donnez trois précautions pour un objet connecté à la maison.

**Solution**

1. Ils se lèvent **vers 6 ou 7 heures**. La maison semble vide **de 9 à 17 heures**.
2. **En bien :** aux habitants, pour repérer un appareil qui consomme trop. **En mal :** à un cambrioleur, ou à une entreprise qui voudrait connaître leurs habitudes.
3. **Non** : pour une facture au prix unique, une mesure par mois suffit. On ne demande que les données utiles.
4. Changer le mot de passe donné à l'achat, faire les mises à jour, et refuser les partages inutiles. On peut ajouter : effacer ses données avant de vendre l'objet.

## Exercice 7 — Vingt ruches bien gardées (exercice pivot : projet technique)

**Difficulté : 5/5**

**Rappel.** Un bon rythme de mesure dépend de la durée de ce que l'on veut voir. Voir l'exercice 3 du cours [signaux et codage](07-signaux-codage-information.md).

**Énoncé.** Une apicultrice équipe 20 ruches. Chacune a une pile de 3 000 mAh. Dormir coûte 0,02 mAh par heure. Un envoi coûte 0,05 mAh. Peser sans envoyer coûte 0,005 mAh. Un message occupe la radio pendant 1,5 seconde, et la passerelle n'écoute qu'un message à la fois.

1. **Réglage A.** Un envoi toutes les 15 minutes. Quelle est l'autonomie, en jours ?
2. **Réglage B.** Un envoi par heure. Même question.
3. Avec le réglage A, combien de temps par jour la radio est-elle occupée ? Est-ce gênant ? Et avec 500 ruches ?
4. L'apicultrice craint les vols. Avec le réglage B, combien de temps après un vol le sait-elle, au pire ?
5. **Réglage C.** La ruche se pèse toutes les 15 minutes, et n'envoie qu'une fois par heure. Mais elle envoie tout de suite si son poids chute de 5 kg. Calculez l'autonomie. Quel réglage conseillez-vous ?

**Solution**

1. Par heure : $4 \times 0{,}05 + 0{,}02 = 0{,}22$ mAh. $3\,000 \div 0{,}22 \approx 13\,636$ heures, soit **568 jours**.

2. Par heure : $0{,}05 + 0{,}02 = 0{,}07$ mAh. $3\,000 \div 0{,}07 \approx 42\,857$ heures, soit **1 786 jours**, presque 5 ans.

3. $20 \times 96 = 1\,920$ messages par jour. $1\,920 \times 1{,}5 = 2\,880$ secondes, sur 86 400 : **3,3 %** du temps. Peu de messages se heurtent. Avec 500 ruches, on arrive à **83 %** : beaucoup de messages partiraient en même temps et se perdraient.

4. **Une heure** au pire, si le vol a lieu juste après un envoi.

5. On compte un envoi et trois pesées sans envoi : $0{,}05 + 3 \times 0{,}005 + 0{,}02 = 0{,}085$ mAh par heure. $3\,000 \div 0{,}085 \approx 35\,294$ heures, soit **1 471 jours**, environ 4 ans.

   **On conseille C** : l'alerte arrive en 15 minutes au plus, comme avec A, et la pile dure 2,6 fois plus longtemps.

```python run
def days(sendings, weighings):
    per_hour = sendings * 0.05 + weighings * 0.005 + 0.02
    return 3000 / per_hour / 24


for name, sendings, weighings, delay in (("A", 4, 0, 15), ("B", 1, 0, 60),
                                         ("C", 1, 3, 15)):
    print(f"{name} : {days(sendings, weighings):.0f} jours,",
          f"alerte en {delay} min au plus")
for hives in (20, 500):
    share = 100 * hives * 96 * 1.5 / 86400
    text = f"{share:.1f}".replace(".", ",")
    print(hives, "ruches : radio occupée", text, "% du temps")
```

**La leçon.** Un objet bien programmé réfléchit avant de parler. Il parle peu quand tout va bien, et tout de suite quand cela compte.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Citez les quatre étapes du voyage d'une mesure.
2. Quelle liaison choisir pour un capteur sur pile placé à 5 km ?
3. Une pile de 1 200 mAh alimente un objet qui utilise 0,5 mAh par heure. Combien de temps dure-t-elle ?
4. Un serveur répond en 10 ms. À quelle distance est-il, au plus ?
5. Cette question vient du chapitre 7. Combien de marches a un convertisseur de 8 bits ?

**Solution**

1. **Objet, passerelle, serveur, personne.** À revoir : [Un objet qui raconte](#un-objet-qui-raconte).
2. **Une radio à longue portée.** À revoir : [Choisir sa liaison](#choisir-sa-liaison).
3. **2 400 heures**, soit 100 jours. À revoir : [L'autonomie d'une pile](#l-autonomie-d-une-pile).
4. **1 500 km**, car $300\,000 \times 0{,}01 \div 2 = 1\,500$. À revoir : [La distance maximale](#la-distance-maximale).
5. **256.** À revoir : [signaux et codage](07-signaux-codage-information.md).

## L'essentiel

- Un objet communicant mesure, puis échange avec d'autres appareils.
- La liaison se choisit selon la distance, la taille des messages et l'énergie.
- Un objet sur pile dort presque tout le temps :
  - $\boldsymbol{t = \dfrac{Q}{u}}$
- Un temps de réponse donne une distance maximale :
  - $\boldsymbol{d = \dfrac{c \times t}{2}}$
- Des mesures banales peuvent révéler la vie d'une personne : on ne demande que l'utile.
- Image mentale : un bon guetteur. Il dort peu, parle peu, et crie tout de suite en cas de danger.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Choisir une liaison | distance, taille du message, énergie | Exercice 2 |
| Compter les adresses libres | 254 moins les appareils reliés | Exercice 4 |
| Borner une distance | $300\,000 \times t \div 2$, en km | Exercice 5 |
| Protéger la vie privée | données utiles, mot de passe, mises à jour | Exercice 6 |
| Calculer une autonomie | charge ÷ consommation par heure | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : objets communicants et réseaux.
- [Bureau international des poids et mesures, *Le mètre*](https://www.bipm.org/fr/si-base-units/metre) : vitesse de la lumière.
- [CNIL, *Objets connectés : n'oubliez pas de les sécuriser*](https://www.cnil.fr/fr/objets-connectes-noubliez-pas-de-les-securiser) : mot de passe, réglages et précautions.

## Vidéos et liens

- [Vidéo — Collège Les Marronniers : objets connectés, qu'est-ce que c'est ?](https://youtu.be/33qh219H73Y)
- [Vidéo — Inria : objets connectés, des robots dans nos maisons ?](https://youtu.be/DOECi_ZKaYI)
- [Vidéo — Knowzoo : pourquoi la distance ajoute du délai](https://youtu.be/TdfNxpjqHZQ)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
