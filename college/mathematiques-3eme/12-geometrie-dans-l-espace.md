---
id: Timmy-MAT-3EM-GESP-001
titre: "Géométrie dans l'espace : solides usuels, volumes et sections"
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, géométrie dans l'espace, volume, cylindre, cône, pyramide, boule, section plane, litres]
ordre: 12
resume: Une boule de glace est posée sur son cornet, et le soleil tape. Si elle fond entièrement, est-ce que tout tient dans le cornet ? Et un verre conique rempli à mi-hauteur, est-il à moitié plein ? Ce cours apprend à calculer des volumes, à couper des solides et à se repérer sur la Terre.
---

> **Fil rouge 3 (géométrie)** · **Vient de** : [théorème de Thalès](10-theoreme-de-thales.md), [cosinus](11-trigonometrie-cosinus.md) · **Sert à** : [transformations](13-transformations-rotation.md), [masse volumique](../physique-chimie-3eme/01-constitution-matiere-masse-volumique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · volumes et aires de solides usuels (pavé, cylindre, pyramide, cône, boule) ; sections planes de solides usuels

**À la fin de ce cours, vous saurez :**

- calculer un volume et le convertir en litres (exercices 1 et 2) ;
- utiliser les formules de la pyramide, du cône et de la boule (exercices 2, 3 et 4) ;
- comparer des solides emboîtés (exercice 5) ;
- couper un solide parallèlement à sa base (exercice 6) ;
- mesurer et se repérer sur une sphère (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Empiler des couches

Une pile de feuilles forme un **pavé**. Une pile de CD forme un **cylindre**. Toutes les couches sont identiques. Le volume est donc l'aire d'une couche, multipliée par la hauteur de la pile.

::: facile
Une couche a une aire de 10 cm².
La pile a une hauteur de 5 cm.
Le volume est 10 × 5 = 50 cm³.
:::

## Les solides pointus : un tiers

Une **pyramide** et un **cône** finissent en pointe. Remplissez d'eau un cône en papier, puis versez-le dans un cylindre de même base et de même hauteur. Il faut **trois** cônes pour remplir le cylindre.

![Un cylindre et trois cônes de même base et de même hauteur : les trois cônes remplissent le cylindre](img/volume-tiers.svg)

**Sur le schéma.**

- **Même base, même hauteur.** C'est la condition de la comparaison.
- **Trois cônes.** Ils remplissent exactement un cylindre.
- **Interprétation.** Le cône vaut un tiers du cylindre, et non la moitié.

::: facile
Le cône et le cylindre ont la même base.
Ils ont la même hauteur.
3 cônes remplissent 1 cylindre.
Le cône vaut 1 tiers.
:::

## La boule et la sphère

Une balle de ping-pong est creuse : c'est une **sphère**, une surface. Une bille est pleine : c'est une **boule**. On calcule l'aire d'une sphère, et le volume d'une boule.

::: facile
La sphère, c'est la peau de l'orange.
La boule, c'est l'orange entière.
On peint une sphère.
On remplit une boule.
:::

## Couper un solide

Coupez un concombre bien droit : la **section** est un disque. Coupez un solide pointu parallèlement à sa base : la section a la même forme que la base, en plus petit. Coupez une boule n'importe comment : la section est toujours un disque.

::: facile
La section, c'est la forme de la coupe.
Un concombre coupé droit donne un disque.
Une orange coupée donne aussi un disque.
:::

# Les formules

## Les volumes

- **Pavé et cylindre.** Aire de la base × hauteur.
- **Pyramide et cône.** Aire de la base × hauteur ÷ 3.

Pour un cylindre de rayon $r$ et de hauteur $h$ :

$$V = \pi r^2 h$$

Pour un cône :

$$V = \frac{1}{3}\,\pi r^2 h$$

Pour une boule :

$$V = \frac{4}{3}\,\pi r^3$$

L'aire d'une sphère vaut $4\pi r^2$ : exactement quatre disques de même rayon.

**Les litres.** Un litre est le volume d'un cube de 10 cm de côté : $1 \text{ L} = 1\,000 \text{ cm}^3$. Donc 1 cm³ fait 1 mL, et 1 m³ fait 1 000 L.

## Section parallèle à la base

Si l'on coupe une pyramide ou un cône parallèlement à la base, le petit solide du haut est une **réduction** du grand. Son rapport est $k$ = petite hauteur ÷ grande hauteur. Son volume est celui du grand, multiplié par $k^3$.

::: demonstration Le petit cône vaut k au cube fois le grand

**Données.** Un cône a pour rayon $r$ et pour hauteur $h$. On le coupe parallèlement à la base. Le petit cône du haut a une hauteur $kh$.

**On cherche.** Le volume du petit cône.

**Raisonnement.** Démonstration directe : on trouve le petit rayon, puis on applique la formule du cône.

**Étape 1, le rayon.** On regarde le cône de profil. Le petit rayon et le grand sont parallèles. D'après le théorème de Thalès, le petit rayon vaut $kr$.

**Étape 2, le volume.**

$$V' = \frac{1}{3}\,\pi (kr)^2 (kh)$$

**Étape 3, sortir les $k$.** Il y en a deux avec le rayon et un avec la hauteur :

$$V' = k^3 \times \frac{1}{3}\,\pi r^2 h$$

**Conclusion.** Le petit volume est $k^3$ fois le grand. Avec $k = 0{,}5$, un cône de 80 cm³ donne un petit cône de 10 cm³.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures*, ressource de mathématiques du cycle 4, page 2](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : l'effet d'une réduction sur les longueurs, les aires et les volumes.

:::

## Se repérer sur la Terre

Deux angles suffisent à placer un point sur le globe :

- la **latitude**, de 0° à 90°, au nord ou au sud de l'équateur ;
- la **longitude**, de 0° à 180°, à l'est ou à l'ouest du méridien de Greenwich.

Paris se trouve à environ 49° nord et 2° est.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Thalès<br/>chapitre 10"] --> V["Espace<br/>ce cours"]
    C["Cosinus<br/>chapitre 11"] --> V
    V --> M["Masse volumique<br/>physique-chimie, chapitre 1"]
    V --> R["Transformations<br/>chapitre 13"]
```

- **Avant.** [Thalès](10-theoreme-de-thales.md) explique les sections, et l'effet d'une réduction sur un volume.
- **Après.** Avec le volume et la [masse volumique](../physique-chimie-3eme/01-constitution-matiere-masse-volumique.md), on calcule la masse d'un objet sans balance.

# Exemple travaillé

**La situation.** Un cornet a la forme d'un cône de rayon 3 cm et de hauteur 12 cm. On pose dessus une boule de glace de rayon 3 cm. Il fait très chaud, et la boule fond entièrement dans le cornet vide. Est-ce que ça déborde ?

**Étape 1, le volume du cornet.**

$$V = \frac{1}{3} \times \pi \times 3^2 \times 12 = 36\pi$$

Cela fait environ 113 cm³.

**Étape 2, le volume de la boule.**

$$V = \frac{4}{3} \times \pi \times 3^3 = 36\pi$$

C'est exactement la même chose !

**Étape 3, conclure.** La glace fondue remplit le cornet **à ras bord**, sans déborder.

**Étape 4, généraliser.** Ce n'est pas un hasard : la hauteur du cornet est 4 fois le rayon. Avec un cornet plus court, cela déborderait.

**Étape 5, critiquer.** Une vraie glace contient beaucoup d'air. En fondant, elle prend moins de place. Il resterait donc un peu de marge.

![Une boule de rayon 3 cm sur un cornet de hauteur 12 cm : les deux volumes sont égaux à 113 cm³](img/volume-cornet.svg)

**Sur le schéma.**

- **En rose.** La boule entière, même la partie cachée dans le cornet.
- **En orange.** Le cornet vide.
- **Interprétation.** Les deux volumes sont égaux, alors que leurs formes n'ont rien à voir.

```python run
from math import pi


def cone(radius, height):
    return pi * radius**2 * height / 3


def ball(radius):
    return 4 * pi * radius**3 / 3


print(f"boule : {ball(3):.0f} cm³")
for height in (9, 12, 15):
    space = cone(3, height) - ball(3)
    print(f"cornet de {height} cm : {cone(3, height):.0f} cm³,",
          f"place restante {space:.0f} cm³")
```

Un nombre négatif signifie que la glace déborde : de 28 cm³ avec le cornet de 9 cm.

# Pièges classiques

> **Piège classique** : oublier de diviser par 3.
>
> **Copie fautive.** « Le cône : $\pi \times 3^2 \times 12 \approx 339$ cm³. »
>
> **Diagnostic.** C'est le volume du **cylindre**.
>
> **Correction.** $339 \div 3 = 113$ cm³.

> **Piège n°2** : prendre le diamètre pour le rayon.
>
> **Copie fautive.** « Diamètre 6 cm, donc $r = 6$. »
>
> **Diagnostic.** Le volume de la boule serait 8 fois trop grand.
>
> **Correction.** On divise d'abord le diamètre par 2.

> **Piège n°3** : convertir les volumes comme des longueurs.
>
> **Copie fautive.** « 1 m³ = 100 cm³. »
>
> **Diagnostic.** Il faut multiplier par 100 dans les **trois** directions.
>
> **Correction.** 1 m³ = 1 000 000 cm³ = 1 000 L.

> **Piège n°4** : croire que la mi-hauteur donne la moitié.
>
> **Copie fautive.** « Le verre conique est rempli à mi-hauteur : il est à moitié plein. »
>
> **Diagnostic.** Le bas du cône est étroit.
>
> **Correction.** $0{,}5^3 = 0{,}125$ : il contient un **huitième** du total.

> **Piège n°5** : confondre $r^2$ et $r^3$.
>
> **Copie fautive.** « Volume de la boule : $4\pi r^2$. »
>
> **Diagnostic.** Avec $r$ en cm, on obtient des cm² : c'est une aire.
>
> **Correction.** Un volume contient toujours **trois** longueurs multipliées.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'aquarium

**Difficulté : 1/5**

**Énoncé.** Un aquarium mesure 60 cm sur 30 cm, et 40 cm de haut.

1. Calculez son volume en cm³, puis en litres.
2. On le remplit jusqu'à 5 cm du bord. Combien de litres d'eau faut-il ?

**Solution**

1. $60 \times 30 \times 40 = 72\,000$ cm³, soit **72 L**.
2. $60 \times 30 \times 35 = 63\,000$ cm³, soit **63 L**.

## Exercice 2 — Cylindre et cône

**Difficulté : 2/5**

**Énoncé.**

1. Un ballon d'eau chaude est un cylindre de rayon 0,25 m et de hauteur 1,02 m. Combien de litres contient-il ?
2. Un tas de sable forme un cône de rayon 0,3 m et de hauteur 0,9 m. Calculez son volume en litres.
3. Quel serait le volume d'un cylindre de même base et de même hauteur que le tas ?

**Solution**

1. $\pi \times 0{,}25^2 \times 1{,}02 \approx 0{,}200$ m³, soit **200 L**.
2. $\pi \times 0{,}3^2 \times 0{,}9 \div 3 \approx 0{,}085$ m³, soit **85 L**.
3. Trois fois plus : environ **254 L**. On garde les décimales jusqu'à la fin.

## Exercice 3 — Le ballon de foot

**Difficulté : 3/5**

**Énoncé.** Un ballon de football a un rayon de 11 cm.

1. Calculez l'aire de sa surface.
2. Calculez le volume d'air qu'il contient, en litres.
3. Un ballon pour enfants a un rayon deux fois plus petit. Par combien l'aire est-elle divisée ? Et le volume ?

**Solution**

1. $4 \times \pi \times 11^2 \approx 1\,521$ cm².
2. $4 \div 3 \times \pi \times 11^3 \approx 5\,575$ cm³, soit environ **5,6 L**.
3. L'aire est divisée par **4**, le volume par **8**.

## Exercice 4 — La pyramide de verre

**Difficulté : 3/5**

**Énoncé.** Une grande pyramide de verre a une base carrée de 35 m de côté et une hauteur de 21 m.

1. Calculez son volume.
2. On compare avec un appartement de 60 m², haut de 2,50 m. Combien d'appartements rempliraient la pyramide ?
3. En vrai, pourrait-on y loger autant d'appartements ?

**Solution**

1. $35^2 \times 21 \div 3 = 8\,575$ m³.
2. Un appartement occupe $60 \times 2{,}5 = 150$ m³. $8\,575 \div 150 \approx 57$.
3. **Non** : les murs penchés laissent des coins trop bas, et il faut des couloirs. Le calcul donne une limite, pas un plan.

## Exercice 5 — Les balles dans le tube

**Difficulté : 4/5**

**Énoncé.** Trois balles de tennis de rayon $r$ sont rangées dans un tube cylindrique. Elles touchent les bords, le fond et le couvercle.

1. Exprimez le rayon et la hauteur du tube avec $r$.
2. Calculez le volume du tube et celui des trois balles, avec $r$ et $\pi$.
3. Quelle part du tube est occupée par les balles ?
4. Avec $r = 3{,}3$ cm, combien de mL d'eau peut-on verser dans le tube, balles comprises ?
5. Le tube est-il plus haut que son tour ? Devinez, puis calculez.

**Solution**

1. Rayon $r$, hauteur $6r$.
2. Tube : $\pi r^2 \times 6r = 6\pi r^3$. Balles : $3 \times 4 \div 3 \times \pi r^3 = 4\pi r^3$.
3. $4 \div 6 = 2/3$. Archimède a découvert ce rapport, il y a plus de 2 000 ans.
4. Il reste $2\pi r^3 = 2 \times \pi \times 3{,}3^3 \approx 226$ mL.
5. Hauteur : $6r$. Tour : $2\pi r \approx 6{,}28r$. Le tour est **plus long** que la hauteur, contrairement à ce que l'œil croit.

## Exercice 6 — Le verre à moitié plein

**Difficulté : 4/5**

**Énoncé.** Un verre a la forme d'un cône, la pointe en bas. Il mesure 10 cm de haut et 4 cm de rayon en haut.

1. Calculez son volume.
2. On verse du jus jusqu'à 5 cm de hauteur. Quel est le rapport de réduction ? Quel est le volume de jus ?
3. On verse jusqu'à 8 cm. Quelle part du verre est remplie ?
4. À quelle hauteur le verre est-il vraiment à moitié plein ? Cherchez par essais, au millimètre près.

**Solution**

1. $\pi \times 4^2 \times 10 \div 3 \approx 168$ cm³.
2. $k = 5 \div 10 = 0{,}5$ et $k^3 = 0{,}125$. $168 \times 0{,}125 \approx 21$ cm³.
3. $0{,}8^3 = 0{,}512$ : un peu plus de la **moitié**.
4. On cherche $k$ avec $k^3 = 0{,}5$. $0{,}79^3 \approx 0{,}493$ et $0{,}80^3 = 0{,}512$. La hauteur est d'environ **7,9 cm** : le verre paraît presque plein.

![Le même verre conique rempli à 5 cm puis à 7,9 cm : un huitième, puis la moitié du volume](img/volume-verre.svg)

**Sur le schéma.**

- **À gauche.** Mi-hauteur : un huitième du volume.
- **À droite.** Moitié du volume : le niveau est tout près du bord.
- **Interprétation.** Dans un cône, presque tout se trouve en haut.

## Exercice 7 — Le tour de la Terre avec un puits (exercice pivot : mesurer)

**Difficulté : 5/5**

**Rappel.** Si deux grandeurs sont proportionnelles, on peut passer par l'unité ou utiliser un coefficient. Voir [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Énoncé.** Il y a plus de 2 200 ans, Ératosthène compare deux villes d'Égypte. À Syène, le jour du solstice d'été à midi, le Soleil éclaire le fond d'un puits : il est juste au-dessus.

Au même moment, à Alexandrie, un bâton vertical a une ombre. Les rayons du Soleil y font un angle de 7,2° avec le bâton. Les deux villes sont à environ 800 km l'une de l'autre, et Alexandrie est au nord.

1. Les rayons du Soleil arrivent parallèles. Pourquoi la même observation est-elle impossible sur une Terre plate ?
2. L'angle au centre de la Terre, entre les deux villes, est aussi de 7,2°. Quelle part du tour complet cela représente-t-il ?
3. Calculez le tour de la Terre, puis son rayon.
4. Syène est à 24° de latitude nord. Quelle est la latitude d'Alexandrie, d'après ces mesures ?
5. Calculez l'aire de la Terre. Les océans en couvrent 71 %. Quelle surface de terres émergées reste-t-il ?
6. À quelle distance de l'équateur se trouve Paris, à 49° nord ?

**Solution**

1. Sur une Terre plate, des rayons parallèles feraient le même angle partout. Les deux bâtons auraient la même ombre.

2. $7{,}2 \div 360 = 0{,}02$, soit **un cinquantième**.

3. $800 \times 50 = 40\,000$ km. Le rayon vaut $40\,000 \div (2\pi) \approx 6\,366$ km. La valeur admise est 6 371 km.

4. $24 + 7{,}2 = 31{,}2°$ nord. C'est bien la latitude d'Alexandrie.

5. $4\pi \times 6\,366^2 \approx 5{,}1 \times 10^8$ km². Il reste 29 % : environ $1{,}5 \times 10^8$ km², soit 150 millions de km².

6. Un degré de latitude représente $40\,000 \div 360 \approx 111$ km. $49 \times 111 \approx 5\,440$ km.

![La Terre coupée par un plan : les rayons du Soleil arrivent parallèles, l'angle de 7,2 degrés se retrouve au centre](img/volume-eratosthene.svg)

**Sur le schéma.**

- **Flèches jaunes.** Les rayons du Soleil, tous parallèles.
- **Angle orange.** Il est le même à Alexandrie et au centre : ce sont deux angles entre parallèles.
- **Interprétation.** L'angle est dessiné plus grand que 7,2° pour rester lisible.

```python run
from math import pi

angle, distance = 7.2, 800
tour = distance * 360 / angle
radius = tour / (2 * pi)
area = 4 * pi * radius**2
print("tour :", round(tour), "km")
print("rayon :", round(radius), "km")
print("aire :", round(area / 1e6), "millions de km²")
print("terres émergées :", round(area * 0.29 / 1e6), "millions de km²")
print("Paris - équateur :", round(49 * tour / 360), "km")
```

**La leçon.** Un puits, un bâton et une proportion ont suffi pour mesurer une planète. L'instrument le plus puissant était le **raisonnement**.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de litres font 3 m³ ?
2. Un cylindre a un volume de 60 cm³. Quel est le volume du cône de même base et de même hauteur ?
3. Quelle est la section d'une boule par un plan ?
4. On coupe une pyramide au tiers de sa hauteur, en partant du sommet. Quelle part du volume se trouve dans le petit morceau ?
5. Cette question vient du chapitre 11. L'hypoténuse mesure 10 cm et l'angle 60°. Combien mesure le côté adjacent ?

**Solution**

1. **3 000 L.** À revoir : [Les volumes](#les-volumes).
2. **20 cm³.** À revoir : [Les solides pointus : un tiers](#les-solides-pointus-un-tiers).
3. **Un disque.** À revoir : [Couper un solide](#couper-un-solide).
4. **1/27.** À revoir : [Section parallèle à la base](#section-parallele-a-la-base).
5. **5 cm.** À revoir : [cosinus](11-trigonometrie-cosinus.md).

## L'essentiel

- Pavé et cylindre : aire de la base fois hauteur.
- Pyramide et cône : la même chose, divisée par 3.
- Pour une boule :
  - $\boldsymbol{V = \frac{4}{3}\,\pi r^3}$
- 1 L vaut 1 000 cm³, et 1 m³ vaut 1 000 L.
- Une section parallèle à la base donne une réduction : le volume est multiplié par $k^3$.
- Latitude et longitude repèrent un point sur la Terre.
- Image mentale : un cornet de glace. Trois cornets remplissent un cylindre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir en litres | diviser les cm³ par 1 000 | Exercice 1 |
| Volume d'un cône | cylindre ÷ 3 | Exercice 2 |
| Aire et volume d'un ballon | $4\pi r^2$, puis $\frac{4}{3}\pi r^3$ | Exercice 3 |
| Volume d'une pyramide | base × hauteur ÷ 3 | Exercice 4 |
| Volume après une coupe | multiplier par $k^3$ | Exercice 6 |
| Distance sur un méridien | 111 km par degré | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Représenter l'espace*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoespacedocmaitre567469pdf-77667.pdf) : solides, sections, repérage sur la sphère.
- [Ministère de l'Éducation nationale, *Grandeurs et mesures*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : volumes et changements d'unité.

## Vidéos et liens

- [Vidéo — Yvan Monka : l'espace, le cours de 3e](https://youtu.be/Wsv2pp5Ytx8)
- [Vidéo — Yvan Monka : se repérer sur la sphère](https://youtu.be/cNi_4U6tFWQ)
- [Vidéo — Mathlab : calculer le volume d'une boule](https://youtu.be/aGMCLDvRXyw)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
