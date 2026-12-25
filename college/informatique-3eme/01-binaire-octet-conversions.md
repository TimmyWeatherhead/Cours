---
id: Timmy-NSI-3EM-BIN-001
titre: Le binaire et l'octet : compter en 0 et 1
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, binaire, bit, octet, conversion, base 2, base 10, kilo méga giga]
ordre: 1
resume: Une photo, une chanson, un message : dans un téléphone, tout est écrit avec deux chiffres seulement, 0 et 1. Ce cours apprend à lire et à écrire un nombre de cette façon, à compter les octets d'un fichier, et à prévoir la durée d'un envoi. Il explique aussi pourquoi une clé de 64 Go semble en contenir moins.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [puissances et préfixes](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) · **Sert à** : [encoder un texte, une image, un son](02-encodage-texte-images-sons.md), [signaux et codage](../technologie-3eme/07-signaux-codage-information.md), [réseaux et objets communicants](09-reseaux-web-objets-communicants.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · structuration et traitement des données : le bit, représentation par 0 et 1, octet et ses multiples, nombres entiers naturels

**À la fin de ce cours, vous saurez :**

- lire et écrire un nombre en binaire (exercices 1, 2 et 3) ;
- calculer la taille d'un fichier et la durée d'un envoi (exercices 4 et 5) ;
- dire combien de choses on peut coder avec quelques bits (exercices 3 et 6) ;
- choisir le nombre de bits d'un capteur ou d'un compteur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des lampes allumées ou éteintes

Imaginez une rangée de lampes. Chaque lampe est allumée ou éteinte, rien d'autre. Un ordinateur est fait de milliards de minuscules interrupteurs qui marchent ainsi : le courant passe, ou il ne passe pas.

On écrit **1** quand c'est allumé et **0** quand c'est éteint. Ce chiffre, 0 ou 1, s'appelle un **bit**. Écrire les nombres avec ces deux chiffres seulement, c'est écrire en **binaire**.

::: facile
Une lampe est allumée ou éteinte.
On écrit 1 ou 0.
Ce chiffre s'appelle un **bit**.
L'ordinateur écrit tout avec des bits.
:::

## Chaque place a une valeur

Dans 352, le 3 vaut 300, le 5 vaut 50 et le 2 vaut 2. La place d'un chiffre lui donne sa valeur. En partant de la droite, les places valent 1, 10, 100 : on multiplie par 10 à chaque fois.

En binaire, c'est la même idée, mais on multiplie par **2** : les places valent 1, 2, 4, 8, 16, 32, 64, 128.

![Huit lampes de valeurs 128, 64, 32, 16, 8, 4, 2 et 1 ; les lampes 128, 64, 8, 4 et 1 sont allumées, ce qui fait 205](img/binaire-lampes.svg)

**Sur le schéma.**

- **Lampes jaunes.** Elles sont allumées : on compte leur valeur.
- **Lampes grises.** Elles sont éteintes : elles valent 0.
- **Interprétation.** $128 + 64 + 8 + 4 + 1 = 205$. Le nombre 205 s'écrit 11001101 en binaire.

Pour éviter les confusions, on ajoute un petit 2 en bas à droite : $101_2$ se lit « un, zéro, un en base 2 » et vaut 5.

::: facile
Chaque lampe a une valeur.
De droite à gauche : 1, 2, 4, 8, 16.
On double à chaque fois.
On ajoute les lampes allumées.
:::

## L'octet, un paquet de 8 bits

Les ordinateurs rangent les bits par paquets de 8. Un paquet s'appelle un **octet**, noté **o**. Avec 8 lampes, on peut faire 256 dessins différents, de 0 à 255. C'est assez pour toutes les lettres de l'alphabet, les chiffres et la ponctuation.

Un fichier contient beaucoup d'octets. On utilise les mêmes préfixes que pour les mètres et les grammes.

| Écriture | Nom | Valeur | Exemple |
|---|---|---|---|
| 1 ko | kilooctet | 1 000 octets | une demi-page de texte |
| 1 Mo | mégaoctet | 1 000 000 octets | une minute de musique |
| 1 Go | gigaoctet | 1 000 000 000 octets | environ 300 photos de 3 Mo |

**Et 1 024 ?** Vous lirez parfois « 1 ko = 1 024 octets ». C'est une vieille habitude, car $2^{10} = 1\,024$ est proche de 1 000. Le nom correct de 1 024 octets est le **kibioctet**, noté **Kio**. Dans ce cours, 1 ko vaut toujours 1 000 octets.

::: facile
8 bits font 1 **octet**.
1 octet peut écrire 1 lettre.
1 ko, c'est 1 000 octets.
1 Mo, c'est 1 000 000 d'octets.
:::

# Les formules

## Du binaire au décimal

On écrit la valeur de chaque place au-dessus du chiffre, puis on ajoute les valeurs des 1.

| Valeur de la place | 8 | 4 | 2 | 1 |
|---|---|---|---|---|
| Chiffre | 1 | 0 | 1 | 1 |

$$1011_2 = 1 \times 8 + 0 \times 4 + 1 \times 2 + 1 \times 1 = 11$$

Ces valeurs sont les **puissances de 2** : $2^0 = 1$, $2^1 = 2$, $2^2 = 4$, $2^3 = 8$, et ainsi de suite.

## Du décimal au binaire

On divise par 2, encore et encore, jusqu'à trouver 0. Les restes sont les bits. On les lit **du dernier au premier**.

| Division | Quotient | Reste |
|---|---|---|
| $13 \div 2$ | 6 | 1 |
| $6 \div 2$ | 3 | 0 |
| $3 \div 2$ | 1 | 1 |
| $1 \div 2$ | 0 | 1 |

On lit de bas en haut : $13 = 1101_2$. On vérifie : $8 + 4 + 1 = 13$.

::: demonstration Pourquoi les restes donnent les bits

**Données.** Un nombre entier $N$. On le divise par 2 : le quotient est $q$, le reste est $r$.

**On cherche.** Ce que représentent $r$ et $q$ dans l'écriture binaire de $N$.

**Raisonnement.** Démonstration directe : on regarde ce que vaut chaque place.

**Étape 1, la division.** Le reste vaut 0 ou 1, et :

$$N = 2 \times q + r$$

**Étape 2, le dernier bit.** Toutes les places valent un nombre pair, sauf la dernière, qui vaut 1. Le dernier bit dit donc si $N$ est impair. C'est exactement $r$.

**Étape 3, les autres bits.** En enlevant $r$ puis en divisant par 2, chaque place perd la moitié de sa valeur : 8 devient 4, 4 devient 2, 2 devient 1. Les bits de $q$ sont donc ceux de $N$, sans le dernier.

**Conclusion.** Chaque division donne un bit, en commençant par la droite. On recommence avec $q$ jusqu'à 0. Un bit est un chiffre, sans unité.

**Source.** [Exo7, *Algorithmes et mathématiques*, partie « Écriture des nombres en base 2 », p. 7](https://exo7.emath.fr/cours/ch_algo.pdf)

:::

## Combien de choses avec n bits ?

Chaque lampe ajoutée double le nombre de dessins possibles : 2, puis 4, puis 8. Avec $n$ bits, le nombre $V$ de valeurs est :

$$V = 2^n$$

On compte à partir de 0. Le plus grand nombre $M$ est donc :

$$M = 2^n - 1$$

**Ce que cela représente.**

- **Données.** Un octet, donc $n = 8$ bits.
- **Résultat.** $V = 2^8 = 256$ valeurs, et $M = 256 - 1 = 255$.
- **Interprétation.** C'est pour cela que tant de réglages d'ordinateur vont de 0 à 255.

::: demonstration Le plus grand nombre avec n bits

**Données.** $n$ lampes de valeurs 1, 2, 4, et ainsi de suite, toutes allumées.

**On cherche.** Leur total $M$.

**Raisonnement.** Démonstration directe : on ajoute 1, puis on regroupe.

**Étape 1, ajouter 1.** On calcule $M + 1$, avec les valeurs rangées de la plus petite à la plus grande :

$$M + 1 = 1 + 1 + 2 + 4 + 8 + \dots$$

**Étape 2, regrouper.** $1 + 1$ fait 2. Avec le 2 suivant, on a 4. Avec le 4 suivant, on a 8. À chaque lampe, le total double. Après les $n$ lampes, il vaut $2^n$.

**Étape 3, enlever 1.** Si $M + 1 = 2^n$, alors :

$$M = 2^n - 1$$

**Conclusion.** Avec 8 lampes, on compte jusqu'à 255 (nombre sans unité).

**Source.** [Exo7, *Algorithmes et mathématiques*, partie « Écriture des nombres en base 2 », p. 8](https://exo7.emath.fr/cours/ch_algo.pdf)

:::

## La durée d'un envoi

La vitesse d'une connexion s'appelle le **débit** $D$. Elle se donne en **bits** par seconde, alors que la taille $T$ d'un fichier se donne en **octets**. On multiplie donc par 8 avant de diviser :

$$t = \frac{8 \times T}{D}$$

**Ce que cela représente.**

- **Données.** Une photo de 3 Mo, un débit de 10 Mbit/s (10 millions de bits par seconde).
- **Résultat.** $t = \dfrac{8 \times 3}{10} = 2{,}4$ secondes.
- **Interprétation.** Les « méga » sont des deux côtés : on peut calculer avec 3 et 10, sans écrire les zéros.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Puissances<br/>mathématiques, chapitre 3"] --> B["Binaire et octet"]
    B --> E["Encoder<br/>texte, image, son"]
    B --> S["Signaux<br/>technologie, chapitre 7"]
    B --> R["Réseaux<br/>débit et durée"]
```

- **Avant.** Le cours sur les [puissances et les préfixes](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md) donne les outils : $2^8$, kilo, méga.
- **Après.** Le [chapitre 2](02-encodage-texte-images-sons.md) transforme les lettres, les couleurs et les sons en octets. Le [chapitre 9](09-reseaux-web-objets-communicants.md) les fait voyager.

# Exemple travaillé

**La situation.** Une biscuiterie range ses cartons avec un robot. Son compteur affiche 205 cartons. Comment ce nombre est-il écrit dans la mémoire ? Tient-il dans un octet ?

**Étape 1, diviser par 2 jusqu'à 0.**

![Chaîne des divisions de 205 par 2 : les quotients 102, 51, 25, 12, 6, 3, 1, 0 et les restes 1, 0, 1, 1, 0, 0, 1, 1](img/binaire-divisions.svg)

**Sur le schéma.**

- **Ligne du haut.** Chaque nombre est la moitié du précédent, arrondie en dessous.
- **Ligne du bas.** Le reste : 1 quand le nombre est impair, 0 quand il est pair.
- **Interprétation.** La flèche rouge donne le sens de lecture, de droite à gauche.

**Étape 2, lire les restes du dernier au premier.** On obtient $205 = 11001101_2$.

**Étape 3, vérifier dans l'autre sens.** $128 + 64 + 8 + 4 + 1 = 205$. C'est juste.

**Étape 4, conclure.** Il y a 8 bits : le nombre tient dans un octet. Le compteur pourra aller jusqu'à 255. Au 256e carton, il faudra un deuxième octet.

Ce programme fait la même chose. Changez la première ligne pour un autre nombre :

```python run
number = 205

rest = number
bits = ""
while rest > 0:
    bits = str(rest % 2) + bits   # le reste devient un bit
    rest = rest // 2              # on continue avec le quotient
print(number, "s'écrit", bits, "en binaire")

total = 0
value = 1
for bit in reversed(bits):        # de droite à gauche
    if bit == "1":
        total = total + value
    value = value * 2
print("Vérification :", total)
```

# Pièges classiques

> **Piège classique** : lire un nombre binaire comme un nombre habituel.
>
> **Copie fautive.** « $10_2$ vaut dix. »
>
> **Diagnostic.** La deuxième place vaut 2, et non 10. Le petit 2 en bas le rappelle.
>
> **Correction.** $10_2 = 2$. On dit « un, zéro ».

> **Piège n°2** : lire les restes dans le mauvais sens.
>
> **Copie fautive.** Pour 13, les restes sont 1, 0, 1, 1, donc « $13 = 1011_2$ ».
>
> **Diagnostic.** On vérifie : $8 + 2 + 1 = 11$, et non 13.
>
> **Correction.** On lit du dernier reste au premier : $13 = 1101_2$.

> **Piège n°3** : confondre le bit et l'octet.
>
> **Copie fautive.** « Ma box fait 100 Mbit/s, donc un film de 100 Mo arrive en 1 seconde. »
>
> **Diagnostic.** Le débit compte des bits, le film compte des octets. Un octet, c'est 8 bits.
>
> **Correction.** $8 \times 100 \div 100 = 8$ secondes.

> **Piège n°4** : oublier que l'on compte à partir de 0.
>
> **Copie fautive.** « Avec 8 bits, on compte jusqu'à 256. »
>
> **Diagnostic.** Il y a bien 256 valeurs, mais 0 est l'une d'elles.
>
> **Correction.** On va de 0 à 255.

> **Piège n°5** : mélanger ko et Kio.
>
> **Copie fautive.** « Ma clé de 64 Go n'affiche que 59,6 : on m'a volé. »
>
> **Diagnostic.** L'ordinateur affiche des **Gio**, plus gros que les Go. Il en faut donc moins.
>
> **Correction.** C'est la même quantité, écrite avec deux unités (exercice 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire des lampes

**Difficulté : 1/5**

**Énoncé.** Écrivez ces nombres en décimal : $101_2$, $1100_2$, $10001_2$ et $11111_2$.

**Solution**

- $101_2 = 4 + 1 = 5$
- $1100_2 = 8 + 4 = 12$
- $10001_2 = 16 + 1 = 17$
- $11111_2 = 16 + 8 + 4 + 2 + 1 = 31$

**Une vérification rapide.** Un nombre qui finit par 0 est pair, un nombre qui finit par 1 est impair. 12 est pair, les trois autres sont impairs.

## Exercice 2 — Écrire son âge en binaire

**Difficulté : 2/5**

**Énoncé.** Écrivez en binaire : 14, 64 et 200.

1. Utilisez les divisions pour 14.
2. Pour 64 et 200, cherchez quelles lampes allumer, en commençant par la plus grande.
3. Vérifiez chaque réponse.

**Solution**

1. $14 \div 2 = 7$ reste 0 ; $7 \div 2 = 3$ reste 1 ; $3 \div 2 = 1$ reste 1 ; $1 \div 2 = 0$ reste 1. Donc $14 = 1110_2$.
2. 64 est une seule lampe : $64 = 1000000_2$, un 1 suivi de six 0. Pour 200, on allume 128, il reste 72. On allume 64, il reste 8. On allume 8, il reste 0 : $200 = 11001000_2$.
3. $8 + 4 + 2 = 14$ ; $64 = 64$ ; $128 + 64 + 8 = 200$.

**Deux méthodes, un résultat.** Les divisions marchent toujours. Les lampes vont plus vite quand on connaît la liste 1, 2, 4, 8, 16, 32, 64, 128.

## Exercice 3 — Compter sur ses doigts

**Difficulté : 2/5**

**Énoncé.** D'habitude, on compte jusqu'à 10 sur ses doigts. En binaire, un doigt levé vaut 1 et un doigt baissé vaut 0. On commence par le pouce droit, qui vaut 1. Le doigt suivant vaut 2, et ainsi de suite.

1. Combien valent les cinq doigts d'une main ?
2. Jusqu'à combien compte-t-on avec une main ?
3. Et avec les deux mains ?
4. Quels doigts lever pour dire 19 ?

**Solution**

1. Pouce 1, index 2, majeur 4, annulaire 8, auriculaire 16.
2. $1 + 2 + 4 + 8 + 16 = 31$. On retrouve $2^5 - 1 = 31$.
3. Dix doigts : $2^{10} - 1 = 1\,023$. C'est cent fois plus que la méthode habituelle.
4. $19 = 16 + 2 + 1$ : l'auriculaire, l'index et le pouce.

## Exercice 4 — Envoyer une vidéo

**Difficulté : 3/5**

**Énoncé.** Lina a filmé son spectacle. La vidéo pèse 90 Mo. Elle veut l'envoyer à sa grand-mère.

1. Combien d'octets contient la vidéo ? Combien de bits ?
2. À la maison, le débit d'envoi est de 20 Mbit/s. Combien de temps faut-il ?
3. Dans le train, le débit tombe à 2 Mbit/s. Combien de temps faut-il, en minutes ?
4. L'application accepte 25 Mo au plus. Par combien faut-il diviser la taille, au minimum ?

**Solution**

1. $90 \times 1\,000\,000 = 90\,000\,000$ octets. On multiplie par 8 : 720 000 000 bits, soit 720 Mbit.
2. $t = \dfrac{8 \times 90}{20} = \dfrac{720}{20} = 36$ secondes.
3. $t = \dfrac{720}{2} = 360$ secondes, soit 6 minutes. Le débit est 10 fois plus petit, la durée 10 fois plus grande.
4. $90 \div 25 = 3{,}6$. Il faut une vidéo au moins 3,6 fois plus légère.

## Exercice 5 — La clé qui rétrécit

**Difficulté : 4/5**

**Énoncé.** Sami achète une clé de 64 Go. Il la branche : l'ordinateur affiche « 59,6 Go ». Il pense que la clé est défectueuse.

Certains ordinateurs comptent en Gio, mais écrivent « Go ». On donne $1 \text{ Gio} = 1\,024 \times 1\,024 \times 1\,024$ octets.

1. Combien d'octets dans 64 Go ? Et dans 1 Gio ?
2. Convertissez 64 Go en Gio. Arrondissez au dixième.
3. La clé est-elle défectueuse ?
4. Combien de photos de 3 Mo peut-elle contenir ?

**Solution**

1. 64 Go font 64 000 000 000 octets. 1 Gio fait $1\,024^3 = 1\,073\,741\,824$ octets.
2. $\dfrac{64\,000\,000\,000}{1\,073\,741\,824} \approx 59{,}6$ Gio.
3. **Non.** 64 Go et 59,6 Gio sont la même quantité. C'est comme une distance en kilomètres, puis en miles : le nombre change, la distance reste.
4. 64 Go font 64 000 Mo. $64\,000 \div 3 \approx 21\,333{,}3$ : la clé contient 21 333 photos, en comptant toute la place.

```python run
capacity = 64 * 1000**3     # octets
gib = 1024**3               # octets dans 1 Gio
photo = 3 * 1000**2         # octets

print("En Gio :", str(round(capacity / gib, 1)).replace(".", ","))
print("Photos :", capacity // photo)
```

## Exercice 6 — Les cartes magiques

**Difficulté : 4/5**

**Énoncé.** Votre ami pense à un nombre entre 1 et 15. Vous lui montrez quatre cartes. Il dit seulement « oui » ou « non » : mon nombre est sur la carte, ou il n'y est pas. Vous trouvez aussitôt le nombre.

![Quatre cartes magiques : la carte 1 porte 1, 3, 5, 7, 9, 11, 13, 15 ; la carte 2 porte 2, 3, 6, 7, 10, 11, 14, 15 ; la carte 4 porte 4, 5, 6, 7, 12, 13, 14, 15 ; la carte 8 porte 8 à 15](img/binaire-cartes.svg)

**Sur le schéma.**

- **Nombre en couleur.** Le premier de chaque carte : 1, 2, 4 ou 8.
- **Interprétation.** Chaque nombre de 1 à 15 est présent sur certaines cartes, et chaque combinaison de cartes est différente.

1. Votre ami dit oui, non, oui, oui, pour les cartes 1, 2, 4 et 8. Quel est son nombre ?
2. Expliquez le secret du tour.
3. Sur quelles cartes écrit-on le nombre 10 ?
4. Combien de cartes faut-il pour deviner un nombre jusqu'à 100 ?

**Solution**

1. **13.** On ajoute les premiers nombres des cartes « oui » : $1 + 4 + 8 = 13$.
2. **Chaque carte est un bit.** « Oui » vaut 1, « non » vaut 0. Les quatre réponses donnent l'écriture binaire du nombre : $13 = 1101_2$.
3. $10 = 8 + 2$. On l'écrit sur la carte 2 et sur la carte 8, et sur elles seulement.
4. Six cartes vont jusqu'à $2^6 - 1 = 63$, c'est trop peu. Sept cartes vont jusqu'à $2^7 - 1 = 127$. Il en faut **sept**.

**À essayer.** Recopiez les cartes et faites le tour à la maison. Il marche à tous les coups.

## Exercice 7 — Les bits du robot (exercice pivot : chaîne d'information)

**Difficulté : 5/5**

**Rappel.** Dans une [chaîne d'information](../technologie-3eme/03-chaine-information.md), les capteurs renseignent l'automate, le petit ordinateur qui commande la machine.

**Énoncé.** Le robot de la biscuiterie a 12 capteurs. Chacun répond par oui (1) ou par non (0). Les ventouses, les portes et les butées ont chacune le leur.

1. Combien de bits faut-il pour garder les 12 réponses ? Combien d'octets au minimum ?
2. Combien de situations différentes ces 12 capteurs peuvent-ils décrire ?
3. Le robot envoie chaque heure un fichier de 500 ko. Le câble transmet 100 kbit/s. Combien de temps dure l'envoi ?
4. Le compteur de cartons doit aller jusqu'à 1 000 000. Montrez que 19 bits ne suffisent pas, et que 20 bits suffisent. On donne $2^{19} = 524\,288$.
5. Un technicien propose 3 octets pour ce compteur. Est-ce un bon choix ?

**Solution**

1. **12 bits.** Chaque capteur a besoin de son propre bit, car ils peuvent tous dire oui en même temps. Un octet n'a que 8 places, il en faut donc **deux**. Il reste $16 - 12 = 4$ bits libres.

![Deux octets côte à côte : douze cases bleues numérotées pour les douze capteurs, et quatre cases vides en réserve](img/binaire-capteurs.svg)

**Sur le schéma.**

- **Cases bleues.** Une case par capteur.
- **Cases blanches.** Quatre places de réserve, pour de futurs capteurs.
- **Interprétation.** On achète des octets entiers : la place perdue sert de marge.

2. Chaque capteur double le nombre de situations : $2^{12} = 4\,096$.

3. Les « kilo » sont des deux côtés : $t = \dfrac{8 \times 500}{100} = 40$ secondes.

4. Avec 19 bits, on va jusqu'à $2^{19} - 1 = 524\,287$ : c'est trop peu. Avec un bit de plus, le nombre de valeurs double : $2^{20} = 1\,048\,576$. On va jusqu'à 1 048 575, plus que 1 000 000.

5. **Oui.** Trois octets font 24 bits : 20 suffisent, et 2 octets n'en ont que 16. Avec 24 bits, on va jusqu'à $2^{24} - 1 = 16\,777\,215$. Le compteur est tranquille pour longtemps.

```python run
sensors = 12
bits_needed = 0
while 2**bits_needed - 1 < 1_000_000:
    bits_needed = bits_needed + 1

print("Octets pour les capteurs :", -(-sensors // 8))
print("Situations possibles :", 2**sensors)
print("Durée de l'envoi :", 8 * 500 // 100, "s")
print("Bits pour le compteur :", bits_needed)
print("Maximum avec 3 octets :", 2**24 - 1)
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien vaut $1010_2$ ?
2. Écrivez 9 en binaire.
3. Combien de valeurs peut-on écrire avec 4 bits ? Quelle est la plus grande ?
4. Un jeu de 5 Go arrive avec un débit de 100 Mbit/s. Combien de secondes faut-il ?
5. Cette question vient du cours sur les puissances. Écrivez $2^3 \times 2^4$ comme une seule puissance de 2.

**Solution**

1. **10**, car $8 + 2 = 10$. À revoir : [Du binaire au décimal](#du-binaire-au-decimal).
2. **$1001_2$**, car $8 + 1 = 9$. À revoir : [Du décimal au binaire](#du-decimal-au-binaire).
3. **16 valeurs, de 0 à 15.** À revoir : [Combien de choses avec n bits ?](#combien-de-choses-avec-n-bits).
4. **400 secondes.** 5 Go font 5 000 Mo, et $8 \times 5\,000 \div 100 = 400$. À revoir : [La durée d'un envoi](#la-duree-d-un-envoi).
5. **$2^7$**, car on ajoute les exposants. À revoir : [puissances et préfixes](../mathematiques-3eme/03-puissances-prefixes-si-ecriture-scientifique.md).

## L'essentiel

- Un **bit** vaut 0 ou 1. Un **octet** est un paquet de 8 bits.
- Les places valent 1, 2, 4, 8, 16 : on double à chaque fois.
- Pour lire : on ajoute les places des 1. Pour écrire : on divise par 2 et on lit les restes à l'envers.
- Avec $n$ bits, on compte de 0 jusqu'à :
  - $\boldsymbol{M = 2^n - 1}$
- 1 ko = 1 000 octets ; 1 Mo = 1 000 000 octets.
- Les fichiers sont en octets, les débits en bits :
  - $\boldsymbol{t = \dfrac{8 \times T}{D}}$
- Image mentale : une rangée de lampes. Chacune vaut le double de sa voisine de droite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un nombre binaire | ajouter les places des 1 | Les formules, exercice 1 |
| Écrire un nombre en binaire | diviser par 2, lire les restes à l'envers | Les formules, exercice 2 |
| Compter les valeurs possibles | $V = 2^n$ | Les formules, exercices 6 et 7 |
| Trouver le plus grand nombre | $M = 2^n - 1$ | Les formules, exercice 3 |
| Passer des octets aux bits | multiplier par 8 | Exercice 4 |
| Calculer la durée d'un envoi | $t = 8T / D$ | Les formules, exercices 4 et 7 |
| Comprendre l'écart entre Go et Gio | 1 Gio = $1\,024^3$ octets | Exercice 5 |
| Choisir un nombre d'octets | diviser les bits par 8, arrondir au-dessus | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : bit, octet et ses multiples.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition, p. 32](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-FR.pdf) : kilo vaut toujours 1 000 ; kibi vaut $2^{10}$.
- [Exo7, *Algorithmes et mathématiques*, p. 5 à 9](https://exo7.emath.fr/cours/ch_algo.pdf) : écriture en base 10 et en base 2.

## Vidéos et liens

- [Vidéo — Rosa-Sciences : le langage binaire, cours et exercices](https://youtu.be/yfDUEW-VAcQ)
- [Vidéo — Technobriez : convertir en binaire, la méthode des poids](https://youtu.be/aMj8ssc9ev0)
- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
