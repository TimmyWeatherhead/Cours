---
id: Timmy-NSI-3EM-ENC-002
titre: Encoder le texte, les images et les sons
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, encodage, ASCII, UTF-8, pixel, RGB, image, son, échantillonnage, taille fichier]
ordre: 2
resume: Un message, une photo, une chanson : le téléphone transforme tout en nombres. Ce cours montre comment une lettre reçoit un numéro, comment une photo se découpe en petits carrés de couleur, et comment un son devient une suite de mesures. On apprend à calculer la place que prend chaque fichier, et à comprendre pourquoi on les compresse.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [le binaire et l'octet](01-binaire-octet-conversions.md) · **Sert à** : [données et tableaux](06-donnees-structurees-csv-tableaux.md), [réseaux et objets communicants](09-reseaux-web-objets-communicants.md), [signaux et codage](../technologie-3eme/07-signaux-codage-information.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · représentation des données : mots (code ASCII étendu), taille d'un fichier image et d'un fichier son

**À la fin de ce cours, vous saurez :**

- coder et décoder un petit message (exercices 1 et 2) ;
- lire et choisir une couleur écrite avec trois nombres (exercice 3) ;
- calculer la taille d'une image et d'un son (exercices 4 et 5) ;
- dessiner avec des bits (exercice 6) ;
- choisir un réglage qui tient dans un débit ou une mémoire (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Chaque lettre a son numéro

Enfant, vous avez peut-être inventé un code secret : A = 1, B = 2, C = 3. Un ordinateur fait pareil. Il garde le **numéro** de chaque lettre, et tous les ordinateurs utilisent la même liste. Cette règle s'appelle un **encodage**.

La première liste célèbre s'appelle **ASCII** (code américain normalisé pour l'échange d'information). En voici un morceau.

| Caractère | A | B | Z | a | b | 0 | espace |
|---|---|---|---|---|---|---|---|
| Numéro | 65 | 66 | 90 | 97 | 98 | 48 | 32 |

Les numéros se suivent : C vaut 67, D vaut 68. Chaque caractère tient dans un octet.

Cette liste ne contient ni « é », ni « ç », ni « 😀 ». On utilise donc aujourd'hui **UTF-8**, une liste bien plus longue. Les lettres simples y gardent leur numéro et leur octet. Une lettre avec accent prend 2 octets, et la plupart des émojis en prennent 4.

::: facile
Chaque lettre a un **numéro**.
A porte le numéro 65.
1 lettre simple prend 1 octet.
1 lettre avec accent prend 2 octets.
:::

## Une image est une mosaïque

De près, une mosaïque montre de petits carrés d'une seule couleur. De loin, on voit un visage. Une image numérique est faite ainsi. Chaque petit carré s'appelle un **pixel**.

Pour chaque pixel, on garde trois nombres de 0 à 255 : la quantité de **rouge**, de **vert** et de **bleu**. On dit **RVB**, ou RGB en anglais. L'écran a trois minuscules lampes par pixel, et il les allume plus ou moins fort.

![Un cœur dessiné avec des carrés ; un pixel est agrandi et montre ses trois nombres : rouge 220, vert 38, bleu 38](img/encodage-pixels.svg)

**Sur le schéma.**

- **À gauche.** L'image entière : 10 pixels de large, 9 de haut.
- **À droite.** Un seul pixel : beaucoup de rouge, un peu de vert et de bleu.
- **Interprétation.** Trois nombres, donc trois octets, pour chaque pixel.

::: facile
Une photo est une grille de petits carrés.
1 carré s'appelle 1 **pixel**.
Chaque pixel a 3 nombres : rouge, vert, bleu.
1 pixel prend 3 octets.
:::

## Un son est une suite de mesures

Un son fait vibrer l'air. Le micro transforme cette vibration en courant électrique. L'ordinateur mesure ce courant très vite, à intervalles réguliers, et il note chaque mesure. Une mesure s'appelle un **échantillon**.

![Une courbe de son et des points placés à intervalles réguliers : seuls les points sont gardés](img/encodage-son.svg)

**Sur le graphique.**

- **Courbe bleue.** La vibration de l'air, sans interruption.
- **Points orange.** Les mesures : ce sont les seuls nombres gardés.
- **Interprétation.** Plus les points sont serrés, plus on retrouve la courbe, et plus le fichier est lourd.

Trois réglages comptent :

- **La fréquence d'échantillonnage.** C'est le nombre de mesures par seconde, en hertz (Hz). Un disque audio en prend 44 100.
- **La profondeur.** C'est le nombre de bits pour écrire une mesure : 8, 16 ou 24.
- **Les canaux.** Un seul pour un son **mono**, deux pour un son **stéréo** (gauche et droite).

::: facile
Le son est mesuré très souvent.
Chaque mesure est un nombre.
Beaucoup de mesures font un beau son.
Le fichier est alors plus lourd.
:::

## Compresser pour gagner de la place

Une photo de téléphone devrait peser plus de 30 Mo. Elle en pèse 3 environ. Le téléphone l'a **compressée** : il a trouvé une façon plus courte de l'écrire.

- **Sans perte.** On retrouve exactement l'original : le format PNG, une archive ZIP.
- **Avec perte.** On supprime des détails que l'œil ou l'oreille remarquent peu : JPEG pour les photos, MP3 pour la musique.

Les formules de ce cours donnent toujours la taille **avant** compression.

::: facile
Compresser, c'est écrire plus court.
Au lieu de « bleu bleu bleu bleu », on écrit « 4 fois bleu ».
Le fichier prend moins de place.
:::

# Les formules

## La taille d'un texte

On ajoute les octets de chaque caractère. Si le texte n'a que des caractères simples, sa taille $T$ en octets est le nombre $N$ de caractères :

$$T = N$$

Il faut compter aussi les espaces et la ponctuation.

## La taille d'une image

On note $L$ la largeur et $H$ la hauteur, en pixels. La taille $T$, en octets, est :

$$T = 3 \times L \times H$$

**Ce que cela représente.**

- **Données.** Un écran de $L = 800$ pixels sur $H = 600$.
- **Résultat.** $T = 3 \times 800 \times 600 = 1\,440\,000$ octets, soit 1,44 Mo.
- **Interprétation.** Cette seule image prend la place d'un roman de 700 pages.

::: demonstration La taille d'une image en couleur

**Données.** Une image de $L$ pixels de large et de $H$ pixels de haut. Chaque pixel a 3 nombres de 0 à 255.

**On cherche.** Le nombre $T$ d'octets.

**Raisonnement.** Démonstration directe : on compte les pixels, puis les octets.

**Étape 1, compter les pixels.** Il y a $H$ lignes de $L$ pixels, comme pour l'aire d'un rectangle :

$$P = L \times H$$

**Étape 2, compter les octets d'un pixel.** Un nombre de 0 à 255 tient dans un octet, car $2^8 = 256$. Trois nombres font donc 3 octets.

**Étape 3, multiplier.** Chaque pixel prend 3 octets :

$$T = 3 \times P = 3 \times L \times H$$

**Conclusion.** La taille se calcule sans regarder le dessin. Elle est en octets.

**Source.** [Institut de mathématiques de Toulouse, *Images*, cours de licence 3, p. 25 et 31](https://www.math.univ-toulouse.fr/~cbesse/mesassets/teaching/L3Mapi3/Signal/image2017.pdf) : 256 niveaux par couleur et trois valeurs par pixel.

:::

## La taille d'un son

On note $f$ la fréquence d'échantillonnage en hertz, $p$ la profondeur en bits, $c$ le nombre de canaux et $t$ la durée en secondes. La taille $T$, en octets, est :

$$T = \frac{f \times p \times c \times t}{8}$$

**Ce que cela représente.**

- **Données.** Une minute de disque audio : $f = 44\,100$ Hz, $p = 16$ bits, $c = 2$, $t = 60$ s.
- **Résultat.** $T = \dfrac{44\,100 \times 16 \times 2 \times 60}{8} = 10\,584\,000$ octets, soit 10,6 Mo.
- **Interprétation.** En MP3, la même minute pèse environ 1 Mo : dix fois moins.

::: demonstration La taille d'un son

**Données.** $f$ mesures par seconde, $p$ bits par mesure, $c$ canaux, une durée de $t$ secondes.

**On cherche.** Le nombre $T$ d'octets.

**Raisonnement.** Démonstration directe : on compte les mesures, puis les bits, puis les octets.

**Étape 1, compter les mesures.** Il y en a $f$ par seconde et par canal :

$$N = f \times c \times t$$

**Étape 2, compter les bits.** Chaque mesure prend $p$ bits :

$$B = N \times p = f \times p \times c \times t$$

**Étape 3, passer aux octets.** Un octet contient 8 bits :

$$T = \frac{B}{8} = \frac{f \times p \times c \times t}{8}$$

**Conclusion.** Si la durée double, la taille double aussi. Elle est en octets.

**Source.** [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux, p. 24 et 71 à 75](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : fréquence d'échantillonnage, nombre de bits par échantillon et débit.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    O["Octet<br/>chapitre 1"] --> T["Texte<br/>1 lettre, 1 octet"]
    O --> I["Image<br/>1 pixel, 3 octets"]
    O --> S["Son<br/>beaucoup de mesures"]
    T --> D["Tableaux de données<br/>chapitre 6"]
    I --> R["Réseaux<br/>chapitre 9"]
    S --> R
```

- **Avant.** Le [chapitre 1](01-binaire-octet-conversions.md) a donné l'octet et la durée d'un envoi.
- **Après.** Le [chapitre 6](06-donnees-structurees-csv-tableaux.md) range des textes dans des tableaux. Le [chapitre 9](09-reseaux-web-objets-communicants.md) envoie les fichiers sur un réseau.

# Exemple travaillé

**La situation.** Inès envoie à une amie le texte « Salut ! », une photo de 1 200 × 800 pixels et un message vocal de 10 secondes. Le vocal est enregistré à 8 000 Hz, sur 8 bits, en mono. Quelle place prend le tout, sans compression ?

**Étape 1, le texte.** Cinq lettres, une espace et un point d'exclamation : 7 caractères simples, donc **7 octets**.

**Étape 2, la photo.** On multiplie la largeur, la hauteur et 3 :

$$T = 3 \times 1\,200 \times 800 = 2\,880\,000 \text{ octets}$$

**Étape 3, le vocal.** On remplace dans la formule du son :

$$T = \frac{8\,000 \times 8 \times 1 \times 10}{8} = 80\,000 \text{ octets}$$

**Étape 4, le total.** $7 + 2\,880\,000 + 80\,000 = 2\,960\,007$ octets, soit environ 2,96 Mo.

![Place de chaque partie du message : le texte 7 octets, le vocal 80 000 octets, la photo 2 880 000 octets](img/encodage-message.svg)

**Sur le graphique.**

- **Barre bleue.** La photo prend presque toute la place.
- **Barre orange.** Le vocal est 36 fois plus léger que la photo.
- **Interprétation.** Le texte est si petit que sa barre est invisible. Pour alléger un message, on commence par les images.

Ce programme refait le calcul. Changez le texte ou les dimensions :

```python run
text = "Salut !"
width, height = 1200, 800
frequency, depth, channels, seconds = 8000, 8, 1, 10

text_size = len(text.encode("utf-8"))
image_size = 3 * width * height
sound_size = frequency * depth * channels * seconds // 8
total = text_size + image_size + sound_size

print("texte :", text_size, "octets")
print("photo :", image_size, "octets")
print("vocal :", sound_size, "octets")
print("total :", str(round(total / 1_000_000, 2)).replace(".", ","), "Mo")
```

# Pièges classiques

> **Piège classique** : oublier les trois couleurs.
>
> **Copie fautive.** « Une image de 100 × 100 pixels pèse 10 000 octets. »
>
> **Diagnostic.** On a compté les pixels, et non les octets.
>
> **Correction.** $3 \times 100 \times 100 = 30\,000$ octets.

> **Piège n°2** : oublier de diviser par 8 pour un son.
>
> **Copie fautive.** « $8\,000 \times 8 \times 10 = 640\,000$ octets. »
>
> **Diagnostic.** La profondeur est en bits : le produit donne des bits.
>
> **Correction.** $640\,000 \div 8 = 80\,000$ octets.

> **Piège n°3** : confondre la fréquence du son et la fréquence d'échantillonnage.
>
> **Copie fautive.** « 44 100 Hz, c'est un son très aigu. »
>
> **Diagnostic.** Ce nombre compte les mesures par seconde. La note la, elle, vibre à 440 Hz.
>
> **Correction.** On mesure 44 100 fois par seconde un son qui vibre 440 fois.

> **Piège n°4** : oublier les accents et les espaces.
>
> **Copie fautive.** « Été a 3 lettres, donc 3 octets. »
>
> **Diagnostic.** En UTF-8, « É » et « é » prennent 2 octets chacun.
>
> **Correction.** $2 + 1 + 2 = 5$ octets.

> **Piège n°5** : comparer une taille calculée à celle d'un fichier JPEG.
>
> **Copie fautive.** « Je trouve 36 Mo, le téléphone affiche 3 Mo : mon calcul est faux. »
>
> **Diagnostic.** Le téléphone a compressé la photo.
>
> **Correction.** Les deux nombres sont justes : 36 Mo avant, 3 Mo après.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le message secret

**Difficulté : 1/5**

**Énoncé.** On rappelle que A vaut 65, B vaut 66, et que les numéros se suivent.

1. Décodez le message 66 82 65 86 79.
2. Codez le mot « OK ».
3. Les minuscules commencent à 97 pour a. Combien faut-il ajouter au numéro d'une majuscule pour avoir sa minuscule ?

**Solution**

1. On retire 65 à chaque nombre pour trouver le rang : 1, 17, 0, 21, 14. Cela donne B, R, A, V, O : **BRAVO**.
2. O est 14 rangs après A : $65 + 14 = 79$. K est 10 rangs après A : $65 + 10 = 75$. Le mot s'écrit **79 75**.
3. $97 - 65 = 32$. On ajoute **32** : B vaut 66, donc b vaut 98.

## Exercice 2 — Compter les octets d'un message

**Difficulté : 2/5**

**Énoncé.** Les textes sont écrits en UTF-8. Un accent compte 2 octets, un émoji 4.

1. Combien d'octets pour « Bonjour » ?
2. Et pour « Où es-tu ? » ?
3. Et pour « Fête 😀 » ?
4. Un vieux téléphone lit chaque octet comme une lettre. Pourquoi affiche-t-il « FÃªte » au lieu de « Fête » ?

**Solution**

1. Sept lettres simples : **7 octets**.
2. Dix caractères, avec les espaces, le tiret et le point d'interrogation. Un seul porte un accent : $9 + 2 = 11$ octets.
3. « F », « t », « e » et l'espace font 4 octets. « ê » en fait 2, l'émoji 4 : $4 + 2 + 4 = 10$ octets.
4. **Il voit deux lettres au lieu d'une.** Les deux octets du « ê » sont lus séparément, et chacun a son dessin dans la vieille liste. L'émetteur et le lecteur n'utilisent pas le même encodage.

```python run
for message in ("Bonjour", "Où es-tu ?", "Fête 😀"):
    size = len(message.encode("utf-8"))
    print(message, ":", len(message), "caractères,", size, "octets")
print("Fête".encode("utf-8").decode("latin-1"))
```

## Exercice 3 — Mélanger les couleurs

**Difficulté : 2/5**

**Énoncé.** Une couleur s'écrit (rouge, vert, bleu). Sur un écran, rouge et vert donnent du jaune.

1. Associez chaque code à sa couleur : (0, 0, 0), (255, 255, 255), (255, 255, 0), (128, 128, 128). Les couleurs sont jaune, noir, gris et blanc.
2. Proposez un code pour un bleu foncé.
3. Combien de couleurs différentes peut-on écrire ?

**Solution**

1. (0, 0, 0) est **noir** : tout est éteint. (255, 255, 255) est **blanc** : tout est au maximum. (255, 255, 0) est **jaune**. (128, 128, 128) est **gris**, à mi-chemin entre noir et blanc.
2. Par exemple (0, 0, 100). Seul le bleu est allumé, et pas trop fort.
3. Il y a 256 choix pour chaque couleur : $256 \times 256 \times 256 = 16\,777\,216$. Plus de 16 millions.

## Exercice 4 — La photo du téléphone

**Difficulté : 3/5**

**Énoncé.** Un téléphone prend des photos de 4 000 × 3 000 pixels.

1. Combien de pixels y a-t-il ? Que veut dire « 12 mégapixels » dans la publicité ?
2. Calculez la taille de la photo sans compression, en Mo.
3. Le fichier JPEG pèse 3 Mo. Par combien la taille a-t-elle été divisée ?
4. On réduit la largeur et la hauteur de moitié. Que devient la taille ?

**Solution**

1. $4\,000 \times 3\,000 = 12\,000\,000$ pixels. « Mégapixel » veut dire million de pixels.
2. $T = 3 \times 12\,000\,000 = 36\,000\,000$ octets, soit **36 Mo**.
3. $36 \div 3 = 12$. La photo compressée prend **12 fois** moins de place.
4. La photo fait 2 000 × 1 500, donc 3 millions de pixels et 9 Mo. C'est **4 fois moins**, et non 2 : les deux côtés ont été divisés par 2.

## Exercice 5 — Message vocal ou qualité disque ?

**Difficulté : 3/5**

**Énoncé.** On enregistre 30 secondes de voix, avec deux réglages.

| Réglage | Fréquence | Profondeur | Canaux |
|---|---|---|---|
| Vocal | 8 000 Hz | 8 bits | 1 |
| Disque | 44 100 Hz | 16 bits | 2 |

1. Calculez la taille de chaque fichier.
2. Combien de fois le second est-il plus lourd ? Arrondissez à l'unité.
3. Quel réglage choisir pour dire « j'arrive dans dix minutes » ?

**Solution**

1. Vocal : $T = \dfrac{8\,000 \times 8 \times 1 \times 30}{8} = 240\,000$ octets, soit 0,24 Mo.

   Disque : $T = \dfrac{44\,100 \times 16 \times 2 \times 30}{8} = 5\,292\,000$ octets, soit environ 5,3 Mo.

2. $5\,292\,000 \div 240\,000 = 22{,}05$. Le fichier est environ **22 fois** plus lourd.

3. **Le réglage vocal.** On comprend très bien la voix, et l'envoi est 22 fois plus rapide. On garde la qualité disque pour la musique.

## Exercice 6 — Dessiner avec huit octets

**Difficulté : 4/5**

**Énoncé.** Une petite enseigne lumineuse a 8 lignes de 8 lampes. Une lampe est allumée (1) ou éteinte (0). Chaque ligne est donc un octet.

1. Combien d'octets faut-il pour un dessin ?
2. Voici les huit octets, de haut en bas : 0, 102, 255, 255, 126, 60, 24, 0. Écrivez 102 en binaire.
3. Dessinez les huit lignes. Que voit-on ?
4. En couleur RVB, combien d'octets faudrait-il pour la même grille ?

**Solution**

1. Une ligne prend un octet : **8 octets** en tout.
2. $102 = 64 + 32 + 4 + 2$, donc $102 = 01100110_2$. On écrit les 8 places, même le zéro de gauche.
3. **Un cœur.**

![Grille de 8 lignes sur 8 colonnes formant un cœur ; à droite de chaque ligne, son écriture binaire et son numéro](img/encodage-coeur.svg)

**Sur le schéma.**

- **Cases rouges.** Les bits à 1.
- **Colonne de droite.** Le nombre qui résume toute la ligne.
- **Interprétation.** Huit nombres suffisent pour un dessin. Les premiers jeux vidéo stockaient ainsi leurs personnages.

4. $3 \times 8 \times 8 = 192$ octets : 24 fois plus, car chaque pixel passe de 1 bit à 24 bits.

```python run
rows = [0, 102, 255, 255, 126, 60, 24, 0]
for row in rows:
    bits = format(row, "08b")     # huit places
    print(bits.replace("0", ". ").replace("1", "# "))
```

Changez les nombres pour créer votre propre dessin.

## Exercice 7 — L'œil du robot (exercice pivot : chaîne d'information)

**Difficulté : 5/5**

**Rappel.** La durée d'un envoi se calcule avec $t = \dfrac{8 \times T}{D}$, où $T$ est la taille en octets et $D$ le débit en bits par seconde. La formule vient du [chapitre 1](01-binaire-octet-conversions.md).

**Énoncé.** Dans une biscuiterie, un robot range des cartons. Une caméra le guide. Elle prend 30 images par seconde, de 640 × 480 pixels. Le câble transmet 100 Mbit/s.

1. En **niveaux de gris**, un pixel prend un seul octet. Calculez la taille d'une image.
2. Calculez le débit nécessaire, en Mbit/s. Le câble suffit-il ?
3. Même question en couleur.
4. On garde les images grises sur une carte de 32 Go. Au bout de combien de temps est-elle pleine ?
5. Le chef d'atelier veut la couleur, pour repérer les étiquettes rouges. Proposez deux solutions sans changer le câble.

**Solution**

1. $640 \times 480 = 307\,200$ octets.

2. En une seconde, la caméra produit $30 \times 307\,200 = 9\,216\,000$ octets. En bits : $9\,216\,000 \times 8 = 73\,728\,000$, soit environ **73,7 Mbit/s**. C'est moins que 100 : le câble suffit.

3. La couleur prend 3 octets par pixel, donc 3 fois plus : $73{,}7 \times 3 \approx 221$ Mbit/s. Le câble **ne suffit pas**.

4. La carte contient 32 000 Mo et reçoit 9,216 Mo par seconde : $32\,000 \div 9{,}216 \approx 3\,472$ secondes, soit environ **58 minutes**.

5. **Moins d'images.** Avec 10 images par seconde, on retrouve $221 \div 3 \approx 73{,}7$ Mbit/s. Le robot verra le carton un peu plus tard.

   **Des images plus petites.** Avec 320 × 240 pixels, il y a 4 fois moins de pixels : $221 \div 4 \approx 55$ Mbit/s. Les petites étiquettes seront plus difficiles à lire.

   On peut aussi compresser les images, si le robot a le temps de les décompresser.

![Débit nécessaire selon le réglage : gris 73,7, couleur 221,2, couleur à 10 images par seconde 73,7, couleur en petite image 55,3 ; la limite du câble est à 100](img/encodage-camera.svg)

**Sur le graphique.**

- **Barre rouge.** Le seul réglage qui dépasse la limite du câble.
- **Barres vertes.** Les réglages possibles.
- **Interprétation.** On ne peut pas tout avoir : couleur, vitesse et détail se partagent le même câble.

```python run
def megabits_per_second(width, height, bytes_per_pixel, images):
    return width * height * bytes_per_pixel * images * 8 / 1_000_000


settings = {
    "gris": (640, 480, 1, 30),
    "couleur": (640, 480, 3, 30),
    "couleur, 10 images": (640, 480, 3, 10),
    "couleur, petite image": (320, 240, 3, 30),
}
for name, values in settings.items():
    rate = megabits_per_second(*values)
    verdict = "possible" if rate <= 100 else "trop pour le câble"
    print(f"{name} : {rate:.1f}".replace(".", ","), "Mbit/s,", verdict)
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. A vaut 65. Que vaut E ?
2. Combien d'octets prend une image de 200 × 100 pixels en couleur ?
3. Un son est enregistré à 10 000 Hz, sur 8 bits, en mono. Combien d'octets pour 5 secondes ?
4. JPEG et PNG compressent tous les deux. Lequel permet de retrouver l'image exacte ?
5. Cette question vient du chapitre 1. Combien de temps faut-il pour envoyer 5 Mo avec un débit de 20 Mbit/s ?

**Solution**

1. **69.** On avance de 4 lettres. À revoir : [Chaque lettre a son numéro](#chaque-lettre-a-son-numero).
2. **60 000 octets**, car $3 \times 200 \times 100 = 60\,000$. À revoir : [La taille d'une image](#la-taille-d-une-image).
3. **50 000 octets.** Une mesure prend un octet, et il y en a 50 000. À revoir : [La taille d'un son](#la-taille-d-un-son).
4. **PNG**, car il compresse sans perte. À revoir : [Compresser pour gagner de la place](#compresser-pour-gagner-de-la-place).
5. **2 secondes**, car $8 \times 5 \div 20 = 2$. À revoir : [le binaire et l'octet](01-binaire-octet-conversions.md).

## L'essentiel

- Tout fichier est une suite de nombres, rangés dans des octets.
- Une lettre simple prend 1 octet, une lettre avec accent 2 octets en UTF-8.
- Une image est une grille de pixels, avec 3 octets par pixel :
  - $\boldsymbol{T = 3 \times L \times H}$
- Un son est une suite de mesures :
  - $\boldsymbol{T = \dfrac{f \times p \times c \times t}{8}}$
- Compresser, c'est écrire la même chose plus court, avec ou sans perte.
- Image mentale : une mosaïque. De près, des carrés de couleur ; de loin, un visage.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Coder une lettre | partir de A = 65 et compter | Exercice 1 |
| Trouver la taille d'un texte | 1 octet par caractère simple, 2 par accent | Exercice 2 |
| Écrire une couleur | trois nombres de 0 à 255 : rouge, vert, bleu | Exercice 3 |
| Trouver la taille d'une image | $T = 3 \times L \times H$ | Les formules, exercice 4 |
| Trouver la taille d'un son | $T = f \times p \times c \times t \div 8$ | Les formules, exercice 5 |
| Coder un dessin noir et blanc | 1 bit par pixel | Exercice 6 |
| Vérifier qu'un câble suffit | octets par seconde × 8, comparé au débit | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : mots, fichiers image et son.
- [IETF (groupe de travail de l'ingénierie d'Internet), RFC 3629, *UTF-8* (2003)](https://www.rfc-editor.org/rfc/rfc3629) : les caractères ASCII gardent un seul octet.
- [Institut de mathématiques de Toulouse, *Images*, cours de licence 3](https://www.math.univ-toulouse.fr/~cbesse/mesassets/teaching/L3Mapi3/Signal/image2017.pdf) : pixels, niveaux et couleurs.
- [Pierre Hanna, *Image et son, partie 2*, université de Bordeaux](https://dept-info.labri.fr/~hanna/ImageSon/cours1.pdf) : échantillons, profondeur et débit.

## Vidéos et liens

- [Vidéo — Les Bons Profs : le pixel et ses codages](https://youtu.be/AcKgDmTwYco)
- [Vidéo — Florence Raffin : numériser un son](https://youtu.be/6ZcPe66i5aI)
- [Vidéo — Inria : du réel aux pixels ?](https://youtu.be/UnNPNc-F9ks)
- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
