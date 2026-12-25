---
id: Timmy-NSI-3EM-BOU-004
titre: Boucles et variables
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, boucle, tant que, répéter, pour, variable, accumulateur, initialisation]
ordre: 4
resume: Une machine ne se fatigue jamais de recommencer. Ce cours apprend à lui faire répéter une action, un nombre de fois connu ou jusqu'à un événement. Il montre aussi comment une variable compte les tours et additionne des nombres. On s'en sert pour plier une feuille, remplir une tirelire, dessiner des figures et préparer des palettes.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [séquence et condition](03-algorithmes-sequence-condition.md) · **Sert à** : [de Scratch à Python](05-scratch-vers-python.md), [recherche et tri](07-recherche-tri-algorithmes.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md), [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : variables, boucles « répéter … fois » et « répéter jusqu'à … »

**À la fin de ce cours, vous saurez :**

- suivre une boucle tour par tour (exercice 1) ;
- choisir entre « répéter 10 fois » et « tant que » (exercices 2 et 3) ;
- compter et additionner avec une variable (exercices 4 et 6) ;
- trouver pourquoi une boucle ne marche pas (exercice 5) ;
- régler un seuil pour qu'une machine ne s'arrête pas (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Répéter sans recopier

Le professeur de sport dit : « faites dix pompes ». Il ne dit pas dix fois « faites une pompe ». Il donne l'action une seule fois, avec le nombre de répétitions. C'est une **boucle**.

```text
répéter 10 fois
    faire une pompe
fin répéter
```

Chaque passage s'appelle un **tour**. Les lignes décalées vers la droite sont celles que l'on répète.

::: facile
Une **boucle** répète une action.
On écrit l'action 1 seule fois.
On dit combien de fois la faire.
1 passage s'appelle 1 tour.
:::

## Répéter tant qu'il le faut

« Mélange la pâte tant qu'il reste des grumeaux. » Combien de tours de cuillère ? On ne le sait pas d'avance. On regarde la pâte avant chaque tour, et l'on décide.

```text
tant que il reste des grumeaux
    mélanger
fin tant que
```

L'ordinateur pose la question **avant** chaque tour. Oui : il fait un tour, puis il revient à la question. Non : il sort de la boucle.

Scratch pose la question dans l'autre sens : « répéter jusqu'à ce que la pâte soit lisse ». Le résultat est le même.

![Une boucle : on pose la question ; si la réponse est oui, on fait l'action et l'on revient à la question ; si c'est non, on sort](img/boucles-schema.svg)

**Sur le schéma.**

- **Flèche verte.** La réponse est oui : on fait un tour de plus.
- **Flèche rouge.** La réponse est non : on sort.
- **Interprétation.** L'action doit finir par changer la réponse. Sinon, on tourne sans fin.

::: facile
On pose une question avant chaque tour.
Oui : on fait 1 tour de plus.
Non : on s'arrête.
:::

## Une variable qui compte

Vous comptez les voitures qui passent. Au début, vous avez 0 en tête. À chaque voiture, vous ajoutez 1. Votre tête joue le rôle d'une **variable** : une boîte avec un nom et une valeur.

```text
compteur ← 0
répéter 4 fois
    compteur ← compteur + 1
fin répéter
```

La première ligne donne la valeur de départ. On dit qu'elle **initialise** la variable. Elle se place avant la boucle.

::: facile
Au début, le compteur vaut 0.
À chaque tour, on ajoute 1.
À la fin, il donne le nombre de tours.
:::

## Une variable qui additionne

Une tirelire garde le total des pièces. À chaque pièce, le total augmente. En programmation, cette variable s'appelle un **accumulateur**.

| Tour | Pièce ajoutée | Total |
|---|---|---|
| départ | | 0 € |
| 1 | 2 € | 2 € |
| 2 | 1 € | 3 € |
| 3 | 2 € | 5 € |

::: facile
La variable est comme une tirelire.
À chaque tour, on ajoute une pièce.
La tirelire garde le total.
:::

# Les formules

## Trois façons d'écrire une boucle

| Je connais le nombre de tours | Je veux aussi le numéro du tour | J'attends un événement |
|---|---|---|
| répéter 5 fois | pour i allant de 1 à 5 | tant que stock > 0 |

Dans la deuxième forme, la variable i change toute seule : elle vaut 1 au premier tour, 2 au deuxième, puis 3, 4 et 5.

## Ajouter toujours le même nombre

Une variable part de la valeur $d$. À chaque tour, on lui ajoute $p$. Après $n$ tours, sa valeur $V$ est :

$$V = d + n \times p$$

**Ce que cela représente.**

- **Données.** Une tirelire contient $d = 20$ €. On ajoute $p = 5$ € par semaine pendant $n = 8$ semaines.
- **Résultat.** $V = 20 + 8 \times 5 = 60$ €.
- **Interprétation.** La formule donne la réponse d'un coup. La boucle montre aussi chaque étape.

::: demonstration Ajouter le même nombre à chaque tour

**Données.** Une variable vaut $d$ au départ. Chaque tour fait `valeur ← valeur + p`.

**On cherche.** Sa valeur $V$ après $n$ tours.

**Raisonnement.** Démonstration directe : on suit la boucle tour par tour.

**Étape 1, les premiers tours.** Après 1 tour, la variable vaut $d + p$. Après 2 tours, elle vaut $d + p + p$. Après 3 tours, $d + p + p + p$.

**Étape 2, compter les p.** Chaque tour en ajoute un seul. Après $n$ tours, il y en a $n$, et $n$ fois $p$ s'écrit $n \times p$ :

$$V = d + n \times p$$

**Conclusion.** La valeur s'obtient sans dérouler la boucle. Elle a la même unité que $d$ et $p$, par exemple l'euro.

**Source.** [Ministère de l'Éducation nationale, *Algorithmique et programmation*, cycle 4, p. 7](https://cache.media.eduscol.education.fr/file/Algorithmique_et_programmation/67/9/RA16_C4_MATH_algorithmique_et_programmation_N.D_551679.pdf) : sens de l'instruction « x reçoit la valeur x + 1 ».

:::

## Une boucle dans une boucle

Une boucle peut en contenir une autre. À chaque tour de la grande, la petite fait **tous** ses tours :

$$\text{actions} = \text{tours de la grande} \times \text{tours de la petite}$$

Une aiguille de montre donne l'image : pour chaque heure, l'aiguille des minutes fait ses 60 pas. En 3 heures, elle en fait $3 \times 60 = 180$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Condition<br/>chapitre 3"] --> B["Boucles et variables<br/>ce cours"]
    B --> P["Python<br/>chapitre 5"]
    B --> T["Recherche et tri<br/>chapitre 7"]
    B --> O["Objets programmables<br/>chapitre 8"]
```

- **Avant.** Le [chapitre 3](03-algorithmes-sequence-condition.md) a posé des questions à réponse oui ou non. La boucle « tant que » en pose une à chaque tour.
- **Après.** Le [chapitre 7](07-recherche-tri-algorithmes.md) parcourt une liste avec une boucle. Au [chapitre 8](08-objets-programmables-capteurs-actionneurs.md), une machine répète son travail toute la journée.

# Exemple travaillé

**La situation.** Une feuille de papier mesure 0,1 mm d'épaisseur. On la plie en deux : l'épaisseur double. Imaginons que l'on puisse continuer. Combien de plis pour dépasser la tour Eiffel, haute de 330 m ?

**Étape 1, choisir la boucle.** On ne connaît pas le nombre de tours : on le cherche. Il faut un « tant que ».

**Étape 2, choisir les variables.** Il en faut deux : l'épaisseur, et le nombre de plis.

**Étape 3, mettre la même unité partout.** $330 \text{ m} = 330\,000 \text{ mm}$.

**Étape 4, écrire l'algorithme.**

```text
épaisseur ← 0,1
plis ← 0
tant que épaisseur < 330 000
    épaisseur ← épaisseur × 2
    plis ← plis + 1
fin tant que
afficher plis
```

**Étape 5, suivre les premiers et les derniers tours.**

| Plis | Épaisseur |
|---|---|
| 0 | 0,1 mm |
| 1 | 0,2 mm |
| 2 | 0,4 mm |
| 10 | 10,24 cm |
| 21 | environ 210 m |
| 22 | environ 419 m |

**Étape 6, conclure.** Il suffit de **22 plis**. En vrai, on dépasse rarement 7 plis : la feuille devient trop petite et trop raide.

![Épaisseur selon le nombre de plis, de 17 à 22 ; seule la dernière barre, à 419 mètres, dépasse la ligne des 330 mètres](img/boucles-plis.svg)

**Sur le graphique.**

- **Barres.** Chacune est deux fois plus haute que la précédente.
- **Ligne orange.** La hauteur de la tour Eiffel.
- **Interprétation.** À 21 plis, on est encore loin. Un seul pli de plus suffit à la dépasser.

```python run
thickness = 0.1            # millimètres
folds = 0
while thickness < 330_000:
    thickness = thickness * 2
    folds = folds + 1
print("plis :", folds)
print("épaisseur :", round(thickness / 1000), "m")
```

Remplacez 330_000 par 8_849_000 pour dépasser l'Everest.

# Pièges classiques

> **Piège classique** : la boucle sans fin.
>
> **Copie fautive.** `n ← 10`, puis « tant que n > 0, afficher n ».
>
> **Diagnostic.** La variable n garde la valeur 10. La réponse est toujours oui, et l'écran se remplit de 10.
>
> **Correction.** Dans la boucle, ajouter `n ← n - 1`.

> **Piège n°2** : initialiser dans la boucle.
>
> **Copie fautive.** « Répéter 5 fois : `total ← 0`, puis `total ← total + 2`. »
>
> **Diagnostic.** On vide la tirelire à chaque tour. Le total final est 2.
>
> **Correction.** `total ← 0` se place avant la boucle. Le total devient 10.

> **Piège n°3** : se tromper d'un tour.
>
> **Copie fautive.** « Pour i allant de 0 à 10, cela fait 10 tours. »
>
> **Diagnostic.** On a oublié le 0. Les valeurs sont 0, 1, 2, … 10.
>
> **Correction.** Il y a 11 tours. On compte sur ses doigts avec un petit exemple : de 0 à 2, il y en a 3.

> **Piège n°4** : confondre « tant que » et « jusqu'à ce que ».
>
> **Copie fautive.** « Tant que la valise est pleine, ajouter un vêtement. »
>
> **Diagnostic.** La question est à l'envers. La valise est vide au départ : on ne commence jamais.
>
> **Correction.** « Tant que la valise n'est pas pleine », ou « jusqu'à ce que la valise soit pleine ».

> **Piège n°5** : afficher au mauvais endroit.
>
> **Copie fautive.** L'instruction `afficher total` est décalée à droite, dans la boucle.
>
> **Diagnostic.** Elle est répétée à chaque tour. On voit tous les totaux intermédiaires.
>
> **Correction.** On la place après « fin répéter », sans décalage.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tour par tour

**Difficulté : 1/5**

**Énoncé.** On suit cet algorithme.

```text
x ← 1
répéter 3 fois
    x ← x × 2
fin répéter
afficher x
```

1. Donnez la valeur de x après chaque tour.
2. Qu'affiche l'écran ?
3. Et avec 5 tours ?

**Solution**

1. Départ : 1. Tour 1 : 2. Tour 2 : 4. Tour 3 : 8.
2. **8.** L'affichage vient après la boucle : il se fait une seule fois.
3. On continue : 16, puis 32. L'écran affiche **32**.

## Exercice 2 — Quelle boucle choisir ?

**Difficulté : 2/5**

**Énoncé.** Pour chaque situation, choisissez « répéter … fois » ou « tant que ». Écrivez la première ligne de la boucle.

1. Poser une assiette devant chacun des 6 invités.
2. Remplir une bouteille au robinet.
3. Relire un mot de passe jusqu'à ce qu'il soit juste.
4. Faire sonner 8 coups à une horloge.

**Solution**

1. **répéter 6 fois.** Le nombre est connu.
2. **tant que la bouteille n'est pas pleine.** On surveille le niveau.
3. **tant que le mot de passe est faux.** On ne sait pas combien d'essais il faudra.
4. **répéter 8 fois.**

## Exercice 3 — Le robot dessinateur

**Difficulté : 2/5**

**Énoncé.** Un robot tient un feutre. Il sait avancer et tourner sur place.

```text
répéter 4 fois
    avancer de 10 cm
    tourner de 90 degrés à droite
fin répéter
```

1. Quelle figure dessine-t-il ? Quelle longueur de trait ?
2. Que changer pour dessiner un triangle équilatéral ?
3. Et pour une figure à 6 côtés égaux ?

**Solution**

1. **Un carré**, avec $4 \times 10 = 40$ cm de trait.
2. À la fin, le robot regarde dans la même direction qu'au départ : il a fait un tour complet, soit 360 degrés. Avec 3 côtés, il tourne à chaque fois de $360 \div 3 = 120$ degrés. On écrit donc « répéter **3** fois » et « tourner de **120** degrés ».
3. $360 \div 6 = 60$ degrés, avec 6 tours de boucle.

![Trois figures tracées par le robot : triangle avec des virages de 120 degrés, carré avec 90 degrés, hexagone avec 60 degrés](img/boucles-robot.svg)

**Sur le schéma.**

- **Point orange.** Le départ, qui est aussi l'arrivée.
- **Trait pointillé.** La direction du robot avant le virage.
- **Interprétation.** Le robot tourne de l'angle **extérieur**. Au triangle, il tourne de 120 degrés, alors que le coin mesure 60 degrés.

## Exercice 4 — La tirelire

**Difficulté : 3/5**

**Énoncé.** Nora a 15 €. Elle met 4 € de côté chaque semaine. Elle veut un jeu à 80 €.

1. Combien a-t-elle après 10 semaines ?
2. Écrivez l'algorithme qui compte les semaines nécessaires.
3. Combien de semaines faut-il ? Combien lui reste-t-il après l'achat ?

**Solution**

1. On utilise la formule : $V = 15 + 10 \times 4 = 55$ €.

2. On s'arrête dès qu'elle a assez :

```text
argent ← 15
semaines ← 0
tant que argent < 80
    argent ← argent + 4
    semaines ← semaines + 1
fin tant que
afficher semaines
```

3. Il lui manque $80 - 15 = 65$ €. On divise : $65 \div 4 = 16{,}25$. Après 16 semaines, elle a $15 + 64 = 79$ € : il manque 1 €. Il faut donc **17 semaines**. Elle a alors 83 €, et il lui reste **3 €**.

```python run
money = 15
weeks = 0
while money < 80:
    money = money + 4
    weeks = weeks + 1
print("semaines :", weeks)
print("reste après l'achat :", money - 80, "€")
```

## Exercice 5 — Trois boucles en panne

**Difficulté : 3/5**

**Énoncé.** Ces trois algorithmes devraient afficher la somme de 5 billets de 10 €, donc 50. Dites ce que chacun fait vraiment, puis réparez-le.

```text
Algorithme A            Algorithme B            Algorithme C
répéter 5 fois          total ← 0               total ← 0
    total ← 0           n ← 0                   répéter 5 fois
    total ← total + 10  tant que n < 5              total ← total + 10
fin répéter                 total ← total + 10      afficher total
afficher total          fin tant que            fin répéter
                        afficher total
```

**Solution**

- **A affiche 10.** La tirelire est vidée à chaque tour. On sort `total ← 0` de la boucle, et on le place avant.
- **B ne s'arrête jamais.** La variable n reste à 0. On ajoute `n ← n + 1` dans la boucle.
- **C affiche 10, 20, 30, 40, 50.** Le résultat final est juste, mais l'affichage est répété. On le place après « fin répéter ».

## Exercice 6 — De 1 à 100

**Difficulté : 4/5**

**Énoncé.** On veut calculer $1 + 2 + 3 + \dots + 100$.

1. Écrivez l'algorithme avec « pour i allant de 1 à 100 ».
2. Donnez le total après 1, 2, 3 et 4 tours.
3. On raconte que le jeune Gauss a trouvé la réponse sans faire toutes les additions. Il a formé des paires : 1 avec 100, 2 avec 99, 3 avec 98. Que vaut chaque paire ? Combien y en a-t-il ?
4. Donnez la réponse.

**Solution**

1. La variable i sert à la fois de numéro et de nombre à ajouter :

```text
total ← 0
pour i allant de 1 à 100
    total ← total + i
fin pour
afficher total
```

2. $1$, puis $1 + 2 = 3$, puis $3 + 3 = 6$, puis $6 + 4 = 10$.
3. Chaque paire vaut $1 + 100 = 101$. Avec 100 nombres, on forme **50 paires**.
4. $50 \times 101 = 5\,050$. La boucle trouve le même résultat.

```python run
total = 0
for number in range(1, 101):    # de 1 à 100
    total = total + number
print("avec la boucle :", total)
print("avec les paires :", 50 * 101)
```

## Exercice 7 — La machine ne doit pas s'arrêter (exercice pivot : logistique)

**Difficulté : 5/5**

**Rappel.** Pour savoir quand une [inégalité](../mathematiques-3eme/06-equations-calcul-litteral.md) devient vraie, on peut résoudre l'équation, puis tester les nombres entiers voisins.

**Énoncé.** Un robot empile des cartons sur une palette. Il pose 12 cartons par couche, et 5 couches par palette. Chaque couche prend 4 minutes.

1. Écrivez deux boucles, l'une dans l'autre, pour remplir une palette. Combien de cartons le robot pose-t-il ?
2. Le stock est de 100 cartons. Le robot travaille « tant que stock ≥ 20 », puis il demande une livraison. Combien de couches fait-il ? Combien reste-t-il de cartons ?
3. Un collègue propose « tant que stock > 0 ». Que se passe-t-il ?
4. La livraison met 10 minutes à arriver. Le robot continue pendant ce temps. Avec le seuil de 20, a-t-il assez de cartons ?
5. Quel seuil choisir pour qu'il ne s'arrête jamais, quel que soit le stock de départ ?

**Solution**

1. La grande boucle compte les couches, la petite les cartons :

```text
répéter 5 fois
    répéter 12 fois
        poser un carton
    fin répéter
fin répéter
```

Le robot pose $5 \times 12 = 60$ cartons.

2. Le stock passe par 100, 88, 76, 64, 52, 40, 28, 16. À 16, la réponse devient non. Il a fait **7 couches**, et il reste **16 cartons**.

3. À 4 cartons, la réponse est encore oui. Le robot commence une couche avec 4 cartons au lieu de 12, et le calcul donne $4 - 12 = -8$. **Un stock négatif est impossible** : le robot s'arrête au milieu d'une couche.

4. En 10 minutes, il commence trois couches : au début, à 4 minutes et à 8 minutes. Il lui faut $3 \times 12 = 36$ cartons. Il en a 16. **Non**, il s'arrête après une seule couche.

5. Au pire, le stock est juste égal au seuil S : le robot fait encore une couche, et il en reste $S - 12$. On veut au moins 36 cartons à ce moment :

$$S = 36 + 12 = 48$$

Avec « tant que stock ≥ **48** », il reste toujours 36 cartons ou plus au moment de la demande.

![Stock après chaque couche : 100, 88, 76, 64, 52, 40, 28, 16 ; avec le seuil 48 la demande part à 40 cartons, avec le seuil 20 elle part à 16](img/boucles-stock.svg)

**Sur le graphique.**

- **Barres vertes.** Il reste au moins 36 cartons : assez pour attendre la livraison.
- **Barres rouges.** Il en reste moins : le robot s'arrêtera.
- **Interprétation.** Avec le seuil de 48, la demande part à 40 cartons. Avec celui de 20, elle part trop tard.

```python run
def stock_when_ordering(stock, threshold):
    layers = 0
    while stock >= threshold:
        stock = stock - 12
        layers = layers + 1
    return stock, layers


for threshold in (20, 48):
    left, layers = stock_when_ordering(100, threshold)
    verdict = "assez" if left >= 36 else "trop peu"
    print(f"seuil {threshold} : {layers} couches, reste {left}, {verdict}")

lowest = min(stock_when_ordering(start, 48)[0] for start in range(48, 500))
print("pire cas avec le seuil 48 :", lowest, "cartons")
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle boucle choisir pour « frapper 3 fois à la porte » ?
2. Une variable vaut 7. On répète 6 fois « ajouter 2 ». Combien vaut-elle ?
3. Où place-t-on `total ← 0` ?
4. Une boucle de 4 tours contient une boucle de 5 tours. Combien de fois l'action est-elle faite ?
5. Cette question vient du chapitre 3. Un manège est interdit aux moins de 120 cm. Écrivez le test qui autorise l'entrée.

**Solution**

1. **répéter 3 fois**, car le nombre est connu. À revoir : [Répéter sans recopier](#repeter-sans-recopier).
2. **19**, car $7 + 6 \times 2 = 19$. À revoir : [Ajouter toujours le même nombre](#ajouter-toujours-le-meme-nombre).
3. **Avant la boucle.** À revoir : [Une variable qui compte](#une-variable-qui-compte).
4. **20 fois**, car $4 \times 5 = 20$. À revoir : [Une boucle dans une boucle](#une-boucle-dans-une-boucle).
5. **si taille ≥ 120**, car une personne de 120 cm peut entrer. À revoir : [séquence et condition](03-algorithmes-sequence-condition.md).

## L'essentiel

- Une boucle répète des instructions. Chaque passage est un tour.
- « Répéter … fois » quand le nombre est connu, « tant que » quand on attend un événement.
- Une variable se prépare avant la boucle, change dedans, et s'affiche après.
- Ajouter $p$ à chaque tour, $n$ fois, en partant de $d$ :
  - $\boldsymbol{V = d + n \times p}$
- Dans un « tant que », quelque chose doit changer à chaque tour. Sinon, la boucle est sans fin.
- Image mentale : un manège. Avant chaque tour, on demande : « encore un ? ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Répéter un nombre connu de fois | répéter … fois | Exercices 1 à 3 |
| Attendre un événement | tant que … | Exercices 2 et 4 |
| Compter les tours | `compteur ← compteur + 1` | Ce que la notion représente |
| Additionner des nombres | `total ← total + valeur` | Exercice 6 |
| Trouver la valeur finale sans dérouler | $V = d + n \times p$ | Les formules |
| Dessiner une figure à $n$ côtés égaux | tourner de $360 \div n$ degrés | Exercice 3 |
| Réparer une boucle | suivre deux ou trois tours à la main | Exercice 5 |
| Choisir un seuil | étudier le pire cas | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Algorithmique et programmation*, ressource d'accompagnement du cycle 4, Éduscol, 2016](https://cache.media.eduscol.education.fr/file/Algorithmique_et_programmation/67/9/RA16_C4_MATH_algorithmique_et_programmation_N.D_551679.pdf) : la notion de variable, p. 7 et 8.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)

## Vidéos et liens

- [Vidéo — Doyan Ulgar : variables, boucles et conditions avec Scratch, 3e](https://youtu.be/ivz29CEijwM)
- [Vidéo — Les Bons Profs : la boucle « tant que »](https://youtu.be/g-BR50BYT8I)
- [Vidéo — jaicompris Maths : plier une feuille jusqu'à la tour Eiffel](https://youtu.be/Mp6Yb25hImQ)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
