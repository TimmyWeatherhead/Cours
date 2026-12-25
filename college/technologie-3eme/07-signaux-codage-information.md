---
id: Timmy-TEC-3EM-SCOD-001
titre: Signaux et codage de l'information — binaire, octet, débit
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, signal, codage binaire, bit, octet, débit, CAN, quantification]
ordre: 7
resume: Un thermomètre affiche 22 degrés. Entre l'air tiède et ce nombre, il s'est passé beaucoup de choses. La chaleur est devenue une tension, puis un nombre, puis une suite de 0 et de 1. Ce cours suit ce chemin. On y apprend à choisir combien de fois mesurer, avec quelle finesse, et comment repérer une erreur de transmission.
---

> **Fil rouge 5 (logique et algorithmique) et 2 (grandeurs)** · **Vient de** : [la chaîne d'information](03-chaine-information.md) · **Sert à** : [objets communicants](08-objets-communicants-iot.md), [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · associer des grandeurs analogiques à des données exploitables ; bit, octet, débit

> **Au-delà du programme** · Le calcul du pas d'un convertisseur prépare le lycée. En 3e, on associe une grandeur analogique à une donnée.

**À la fin de ce cours, vous saurez :**

- distinguer un signal analogique d'un signal numérique (exercice 1) ;
- choisir un nombre de bits et un rythme de mesure (exercices 2 et 3) ;
- passer d'une tension à un nombre, et revenir (exercice 4) ;
- calculer la taille et le débit d'un message, et repérer une erreur (exercices 5 et 6) ;
- choisir entre tout envoyer et résumer (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La rampe et l'escalier

Sur une rampe, on peut s'arrêter à n'importe quelle hauteur. Dans un escalier, on est sur une marche ou sur une autre, jamais entre les deux.

Un signal **analogique** ressemble à la rampe : la température de l'air peut prendre toutes les valeurs. Un signal **numérique** ressemble à l'escalier : l'ordinateur ne connaît que des nombres écrits avec des 0 et des 1, et il y en a un nombre limité.

::: facile
La rampe : on peut s'arrêter partout. C'est l'**analogique**.
L'escalier : on va de marche en marche. C'est le **numérique**.
:::

## De la chaleur au nombre

Trois étapes séparent l'air tiède de l'écran :

1. **Le capteur** transforme la température en tension électrique.
2. **Le convertisseur analogique-numérique**, ou CAN, transforme la tension en nombre entier.
3. **Le programme** transforme ce nombre en degrés, puis l'affiche.

![L'air à 22 degrés donne une tension de 4,4 volts, puis le nombre 112, puis l'affichage 21,9 degrés](img/signal-chaine.svg)

**Sur le schéma.**

- **Avant le convertisseur.** Le signal est analogique.
- **Après le convertisseur.** Le signal est numérique.
- **Interprétation.** On part de 22 et l'on affiche 21,9. Le passage par l'escalier fait perdre un petit peu de précision.

::: facile
Le capteur donne une tension.
Le convertisseur donne un nombre.
Le programme affiche le résultat.
:::

## Deux réglages : la finesse et le rythme

- **La finesse** dépend du nombre de bits. Avec 3 bits, l'escalier a 8 marches. Avec 10 bits, il en a 1 024 : elles sont si petites qu'on croirait une rampe.
- **Le rythme** est le nombre de mesures par seconde. Une photo toutes les heures suffit pour voir pousser une plante. Pour filmer un sprint, il en faut des dizaines par seconde.

Plus de finesse et plus de rythme donnent un meilleur résultat, mais aussi plus de données à envoyer et à garder.

::: facile
Plus de bits : des marches plus petites.
Plus de mesures : on rate moins de choses.
Mais il y a plus de données à garder.
:::

## Emballer le message

Le nombre seul ne suffit pas. Vers qui part-il ? Est-il arrivé intact ? On ajoute donc une adresse avant, et un contrôle après. L'ensemble s'appelle une **trame**. C'est comme un colis : une étiquette, le contenu, et un cachet qui montre si le colis a été abîmé.

::: facile
Une **trame** contient 3 parties.
L'adresse dit où aller.
Les données sont le message.
Le contrôle sert à repérer une erreur.
:::

# Les formules

## Le nombre de marches

Avec $k$ bits, on écrit $2^k$ nombres différents, de 0 à $2^k - 1$. Voir [le binaire et l'octet](../informatique-3eme/01-binaire-octet-conversions.md).

| Bits | 3 | 4 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| Marches | 8 | 16 | 256 | 1 024 | 4 096 |

## La hauteur d'une marche

Le convertisseur accepte des tensions de 0 à $U_{max}$. La hauteur d'une marche, ou **pas**, se note $q$ :

$$q = \frac{U_{max}}{2^k}$$

**Ce que cela représente.**

- **Données.** Un convertisseur de 3 bits, de 0 à 10 volts.
- **Résultat.** $q = \dfrac{10}{8} = 1{,}25$ V.
- **Interprétation.** Pour 6 volts, on calcule $6 \div 1{,}25 = 4{,}8$. On est sur la marche numéro **4** : on garde la partie entière.

![Escalier à huit marches de 1,25 volt, de 0 à 10 volts ; la tension de 6 volts tombe sur la marche 4](img/signal-escalier.svg)

**Sur le graphique.**

- **Ligne grise.** La rampe, c'est-à-dire la vraie tension.
- **Marches bleues.** Le nombre donné par le convertisseur.
- **Interprétation.** Toutes les tensions entre 5 et 6,25 volts donnent le même nombre, 4. On ne peut plus les distinguer.

::: demonstration La hauteur d'une marche

**Données.** Un convertisseur de $k$ bits accepte des tensions de 0 à $U_{max}$. Ses marches ont toutes la même hauteur $q$.

**On cherche.** La hauteur $q$.

**Raisonnement.** Démonstration directe : on compte les marches, puis on partage.

**Étape 1, compter.** Chaque marche porte un nombre. Avec $k$ bits, il y a $2^k$ nombres, donc $2^k$ marches.

**Étape 2, empiler.** Les $2^k$ marches empilées ont la hauteur totale : $2^k \times q = U_{max}$.

**Étape 3, partager.** On divise par $2^k$ :

$$q = \frac{U_{max}}{2^k}$$

**Conclusion.** Le pas est en volts, comme $U_{max}$. Un bit de plus double le nombre de marches, et divise leur hauteur par 2.

**Source.** [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux, p. 60](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : nombre de paliers et largeur d'un palier.

:::

## Le débit

Le débit $D$ est le nombre de bits envoyés divisé par la durée $t$ en secondes :

$$D = \frac{\text{nombre de bits}}{t}$$

Il se mesure en bits par seconde (bit/s). On n'oublie pas de multiplier les octets par 8.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Chaîne d'information<br/>chapitre 3"] --> S["Signaux et codage<br/>ce cours"]
    B["Binaire et octet<br/>informatique"] --> S
    S --> O["Objets communicants<br/>chapitre 8"]
    S --> P["Programmation<br/>chapitre 9"]
```

- **Avant.** Le [chapitre 3](03-chaine-information.md) a montré qui mesure, qui décide et qui communique.
- **Après.** Ici, la mesure devient un message. Au [chapitre 8](08-objets-communicants-iot.md), ce message voyage.

# Exemple travaillé

**La situation.** Un capteur surveille une serre. Il donne 0 volt à 0 degré et 10 volts à 50 degrés, de façon proportionnelle. Un convertisseur de 8 bits lit cette tension. Il fait 22 degrés. Qu'affiche l'écran ?

**Étape 1, de la température à la tension.** 50 degrés donnent 10 volts, donc 1 degré donne 0,2 volt :

$$U = 22 \times 0{,}2 = 4{,}4 \text{ V}$$

**Étape 2, de la tension au nombre.** Le pas vaut $10 \div 256 \approx 0{,}039$ V. On calcule :

$$4{,}4 \div 10 \times 256 = 112{,}64$$

On garde la partie entière : **112**.

**Étape 3, du nombre aux bits.** $112 = 64 + 32 + 16$. En binaire sur 8 bits : `0111 0000`.

**Étape 4, revenir aux degrés.** Le programme fait le chemin inverse :

$$112 \div 256 \times 50 = 21{,}875 \text{ °C}$$

**Étape 5, conclure.** L'écran affiche 21,9 degrés au lieu de 22. Une marche représente $50 \div 256 \approx 0{,}2$ degré : l'erreur reste toujours plus petite que cela. Pour une serre, c'est très bien.

```python run
STEPS = 2 ** 8
for real in (22, 22.1, 22.3, 35):
    voltage = real * 0.2
    number = int(voltage / 10 * STEPS)
    shown = number / STEPS * 50
    line = f"{real} °C : nombre {number} = {number:08b}, affiché {shown:.1f} °C"
    print(line.replace(".", ","))
```

# Pièges classiques

> **Piège classique** : confondre bit et octet.
>
> **Copie fautive.** « 4 octets en 1 seconde : 4 bit/s. »
>
> **Diagnostic.** Un octet contient 8 bits.
>
> **Correction.** $4 \times 8 = 32$ bit/s.

> **Piège n°2** : croire que 8 bits donnent 8 valeurs.
>
> **Copie fautive.** « Un convertisseur de 10 bits a 10 marches. »
>
> **Diagnostic.** Chaque bit ajouté **double** le nombre de marches.
>
> **Correction.** $2^{10} = 1\,024$ marches.

> **Piège n°3** : oublier de convertir les millisecondes.
>
> **Copie fautive.** « 32 bits en 10 ms : 3,2 bit/s. »
>
> **Diagnostic.** Le débit se calcule avec des secondes. 10 ms font 0,01 s.
>
> **Correction.** $32 \div 0{,}01 = 3\,200$ bit/s.

> **Piège n°4** : arrondir un nombre d'octets vers le bas.
>
> **Copie fautive.** « 11 bits, cela fait 1 octet et un peu, donc 1 octet. »
>
> **Diagnostic.** Trois bits resteraient dehors.
>
> **Correction.** Il faut **2** octets, comme il faut 2 minibus de 8 places pour 11 personnes.

> **Piège n°5** : croire tous les chiffres affichés.
>
> **Copie fautive.** « L'écran indique 21,875 degrés, donc je connais la température au millième. »
>
> **Diagnostic.** Le pas est de 0,2 degré. Les derniers chiffres viennent du calcul, et non de la mesure.
>
> **Correction.** On affiche 21,9 degrés.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rampe ou escalier ?

**Difficulté : 1/5**

**Énoncé.** Analogique ou numérique ?

1. La hauteur du mercure dans un vieux thermomètre.
2. Le score affiché d'un match.
3. Le son d'une guitare dans l'air.
4. Une chanson enregistrée dans un téléphone.
5. Un interrupteur : allumé ou éteint.

**Solution**

1. **Analogique** : le liquide s'arrête à n'importe quelle hauteur.
2. **Numérique** : on passe de 1 à 2, sans rien entre les deux.
3. **Analogique.**
4. **Numérique** : elle est faite de nombres.
5. **Numérique**, avec deux valeurs seulement.

## Exercice 2 — Combien de bits ?

**Difficulté : 2/5**

**Énoncé.** Combien de bits faut-il au minimum pour :

1. les 7 jours de la semaine ;
2. les 12 cartons d'une couche ;
3. les 100 positions d'un store ;
4. les 360 degrés d'une girouette ?

**Solution**

On double jusqu'à dépasser le nombre voulu : 2, 4, 8, 16, 32, 64, 128, 256, 512.

1. $2^3 = 8 \geq 7$ : **3 bits**.
2. $2^4 = 16 \geq 12$ : **4 bits**.
3. $2^6 = 64$ ne suffit pas, $2^7 = 128$ suffit : **7 bits**.
4. $2^8 = 256$ ne suffit pas, $2^9 = 512$ suffit : **9 bits**.

```python run
for count in (7, 12, 100, 360):
    bits = 0
    while 2 ** bits < count:
        bits = bits + 1
    print(count, "valeurs :", bits, "bits")
```

## Exercice 3 — Le réfrigérateur mal surveillé

**Difficulté : 2/5**

**Énoncé.** Un réfrigérateur ne doit pas dépasser 7 degrés. Voici sa température, heure par heure :

| Heure | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Degrés | 4 | 4 | 5 | 4 | 4 | 9 | 8 | 6 | 5 | 4 | 4 | 4 | 4 |

1. Un appareil mesure toutes les 4 heures, à partir de 0 h. Que voit-il ? Donne-t-il l'alerte ?
2. Et un appareil qui mesure toutes les 2 heures ?
3. Quelle est la vraie température la plus haute du tableau ? Lequel des deux la trouve ?
4. Quelle règle simple peut-on en tirer ?

**Solution**

1. Il lit 4, 4, 5 et 4 degrés. **Aucune alerte** : il a raté l'incident.
2. Il lit 4, 5, 4, **8**, 5, 4 et 4. Il donne l'alerte.
3. **9 degrés**, à 5 heures. Aucun des deux ne l'a vue : le second annonce 8.
4. Il faut mesurer nettement plus vite que ce que l'on veut voir. Un incident de 2 heures se surveille au moins toutes les heures.

![Température d'un réfrigérateur sur 12 heures : les mesures toutes les 4 heures passent à côté du pic de 9 degrés](img/signal-mesures.svg)

**Sur le graphique.**

- **Ligne bleue.** La température heure par heure.
- **Points rouges.** Les mesures toutes les 4 heures.
- **Interprétation.** Si l'on relie les points rouges, on obtient une courbe presque plate. Elle est fausse, et rien ne le signale.

## Exercice 4 — Un convertisseur de 10 bits

**Difficulté : 3/5**

**Énoncé.** Un convertisseur de 10 bits accepte des tensions de 0 à 10 volts.

1. Calculez le pas en millivolts.
2. Quel nombre donne-t-il pour 5,5 volts ?
3. Il donne le nombre 700. Entre quelles tensions se trouve-t-on ?
4. On passe à 11 bits. Que devient le pas ?

**Solution**

1. $q = 10 \div 1\,024 \approx 0{,}00977$ V, soit **9,77 mV**.
2. $5{,}5 \div 10 \times 1\,024 = 563{,}2$, donc **563**.
3. La marche 700 commence à $700 \times 10 \div 1\,024 \approx 6{,}836$ V. La suivante commence à $701 \times 10 \div 1\,024 \approx 6{,}846$ V. On est **entre les deux**.
4. Il est **divisé par 2** : environ 4,88 mV.

## Exercice 5 — La trame de l'automate

**Difficulté : 3/5**

**Énoncé.** Un automate envoie l'état d'une machine : 7 capteurs qui répondent par oui ou non, et un compteur de cartons sur 4 bits. La trame contient une adresse (1 octet), les données, puis un contrôle (1 octet). Elle part en 10 millisecondes.

1. Combien de bits de données ? Combien d'octets faut-il réserver ?
2. Quelle est la taille de la trame, en octets puis en bits ?
3. Calculez le débit.
4. On envoie une trame toutes les 20 millisecondes. Quelle part du temps la liaison est-elle occupée ?

**Solution**

1. $7 + 4 = 11$ bits. Un octet ne suffit pas : **2 octets**.
2. $1 + 2 + 1 = 4$ octets, soit $4 \times 8 = 32$ bits.
3. $D = 32 \div 0{,}01 = 3\,200$ bit/s, ou 3,2 kbit/s.
4. 10 ms sur 20 : **la moitié** du temps. Il reste de la place pour un autre message.

![Trame de quatre octets : adresse, deux octets de données dont 5 bits libres, contrôle](img/signal-trame.svg)

**Sur le schéma.**

- **Au milieu.** 7 bits pour les capteurs, 4 pour le compteur.
- **Cases grises.** 5 bits libres.
- **Interprétation.** Un huitième capteur ne rendrait pas la trame plus longue : il prendrait une case libre.

## Exercice 6 — Le bit qui surveille

**Difficulté : 4/5**

**Énoncé.** Pour repérer une erreur, on ajoute un **bit de parité**. On le choisit pour que le nombre total de 1 soit **pair**.

1. On veut envoyer `1011001`. Quel bit ajoute-t-on ?
2. Même question pour `1000011`.
3. On reçoit `10010010`. Y a-t-il une erreur ? Sait-on où ?
4. Deux bits changent pendant le voyage. Que se passe-t-il ?
5. Que faire quand une erreur est repérée ?

**Solution**

1. Il y a quatre 1, un nombre déjà pair. On ajoute **0** : `10110010`.
2. Il y a trois 1. On ajoute **1** : `10000111`.
3. Il y a trois 1, un nombre impair : **erreur**. On ne sait pas quel bit a changé.
4. Le nombre de 1 redevient pair. **L'erreur passe inaperçue.** C'est la limite de cette méthode.
5. On demande de renvoyer le message. Les vraies trames utilisent des contrôles plus solides, sur un ou plusieurs octets.

```python run
def is_valid(message):
    return "oui" if message.count("1") % 2 == 0 else "non"


sent = "1011001"
sent = sent + ("0" if is_valid(sent) == "oui" else "1")
print("envoyé    :", sent, "valable :", is_valid(sent))
print("1 erreur  :", "10010010", "valable :", is_valid("10010010"))
print("2 erreurs :", "10010011", "valable :", is_valid("10010011"))
```

## Exercice 7 — Écouter un moteur (exercice pivot : surveiller une machine)

**Difficulté : 5/5**

**Rappel.** 1 ko vaut 1 000 octets, 1 Mo vaut 1 000 ko, 1 Go vaut 1 000 Mo. Voir [le binaire et l'octet](../informatique-3eme/01-binaire-octet-conversions.md).

**Énoncé.** On surveille un moteur avec deux capteurs.

- **Température**, de 0 à 100 degrés. On veut des marches de 0,5 degré au plus. Une mesure par seconde.
- **Vibrations.** 20 000 mesures par seconde, de 2 octets chacune.

La liaison sans fil offre 250 kbit/s.

1. Combien de bits faut-il pour la température ? Quelle est alors la hauteur d'une marche ?
2. Combien pèsent les températures d'une journée, à 1 octet par mesure ?
3. Calculez le débit des vibrations. La liaison suffit-elle ?
4. Combien pèseraient les vibrations d'une journée ?
5. Un élève propose : « Une petite carte près du moteur analyse les vibrations, et envoie chaque seconde seulement la plus forte. » Calculez le nouveau débit. Que gagne-t-on, et que perd-on ?

**Solution**

1. Il faut au moins $100 \div 0{,}5 = 200$ marches. $2^7 = 128$ ne suffit pas, $2^8 = 256$ suffit : **8 bits**. Une marche vaut $100 \div 256 \approx 0{,}39$ degré.

2. Une journée compte $24 \times 3\,600 = 86\,400$ secondes : 86 400 octets, soit **86,4 ko**.

3. $20\,000 \times 2 \times 8 = 320\,000$ bit/s, soit 320 kbit/s. C'est plus que 250 : **la liaison ne suffit pas**.

4. $40\,000 \times 86\,400 = 3\,456\,000\,000$ octets, soit environ **3,5 Go** par jour.

5. Le débit devient $2 \times 8 = 16$ bit/s, **20 000 fois moins**. On repère encore un choc ou une vibration trop forte. On perd le détail du signal, qui aide à trouver quelle pièce est usée.

   **Un bon compromis :** envoyer le résumé tout le temps, et garder sur la carte les dix dernières secondes complètes ($40\,000 \times 10 = 400$ ko). On les récupère seulement après une alerte.

```python run
DAY = 24 * 3600
temperature = 1            # octets par seconde
vibration = 20_000 * 2
summary = 2
for name, rate in (("température", temperature), ("vibrations", vibration),
                   ("résumé", summary)):
    megabytes = f"{rate * DAY / 1_000_000:.2f}".replace(".", ",")
    verdict = "passe" if rate * 8 <= 250_000 else "ne passe pas"
    print(f"{name} : {rate * 8} bit/s, {megabytes} Mo par jour, {verdict}")
```

**La leçon.** Avant d'acheter une liaison plus rapide, on se demande quelle information est vraiment utile.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. À quoi sert un convertisseur analogique-numérique ?
2. Combien de marches a un convertisseur de 4 bits ? Quelle hauteur, de 0 à 8 volts ?
3. Pourquoi ne pas mesurer toutes les 4 heures un incident qui dure 2 heures ?
4. On reçoit `1101`, avec un bit de parité pair. Le message est-il valable ?
5. Cette question vient du chapitre 3. Dans une chaîne d'information, quelle est la première étape ?

**Solution**

1. **À transformer une tension en nombre.** À revoir : [De la chaleur au nombre](#de-la-chaleur-au-nombre).
2. **16 marches de 0,5 volt**, car $8 \div 16 = 0{,}5$. À revoir : [La hauteur d'une marche](#la-hauteur-d-une-marche).
3. **L'incident peut tomber entre deux mesures.** À revoir : l'exercice 3.
4. **Non** : il y a trois 1, un nombre impair. À revoir : l'exercice 6.
5. **Acquérir**, c'est-à-dire mesurer avec un capteur. À revoir : [la chaîne d'information](03-chaine-information.md).

## L'essentiel

- Un signal analogique prend toutes les valeurs, un signal numérique avance par marches.
- Le nombre de bits règle la finesse :
  - $\boldsymbol{q = \dfrac{U_{max}}{2^k}}$
- Le rythme des mesures doit être plus rapide que ce que l'on veut voir.
- Une trame contient une adresse, des données et un contrôle.
- Le débit est le nombre de bits envoyés chaque seconde.
- Image mentale : la rampe devient un escalier. Plus les marches sont petites, plus il ressemble à la rampe.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Choisir un nombre de bits | doubler jusqu'à dépasser | Exercice 2 |
| Choisir un rythme | mesurer plus vite que l'incident | Exercice 3 |
| Trouver le pas | $q = U_{max} \div 2^k$ | Exercice 4 |
| Passer d'une tension à un nombre | $U \div q$, partie entière | Exercice 4 |
| Calculer un débit | octets × 8 ÷ secondes | Exercice 5 |
| Repérer une erreur | compter les 1 | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : grandeurs analogiques, données, débit.
- [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : rythme des mesures p. 51, escalier p. 59, pas p. 60 (niveau supérieur).
- [Bureau international des poids et mesures, *Préfixes du Système international*](https://www.bipm.org/fr/measurement-units/si-prefixes) : kilo, méga, giga.

## Vidéos et liens

- [Vidéo — C'est pas sorcier : qu'est-ce qu'un signal numérique ?](https://youtu.be/vmRoXLXB7xc)
- [Vidéo — Unisciel : la conversion analogique-numérique](https://youtu.be/Ko1zlzKzLL4)
- [Vidéo — Aurélie Lagoutte, université Clermont Auvergne : le bit de parité](https://youtu.be/zcaj6IGS3Hs)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
