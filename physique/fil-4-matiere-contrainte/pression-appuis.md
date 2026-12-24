---
id: Timmy-PHY-MAC-PAPP-001
titre: Pression, appuis et écrasement
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, pression, surface, force pressante, appui, bridage, pascal, MPa]
metiers: [Outillage, Réglage machine]
ordre: 1
resume: La pression relie une force à la surface sur laquelle elle appuie, p = F / S. À force égale, une petite surface concentre l'effort et marque la matière, une grande surface le répartit. À l'atelier, une force en newtons sur une surface en mm² donne directement des MPa.
---

> **Fil rouge 4 (matière sous contrainte)** · **Point de départ du fil** · **Vient de** : [forces, poids et équilibre](../fil-1-forces-equilibre/forces-poids-equilibre.md) (fil 1) · outil mathématique : [proportionnalité et produit en croix](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [pression dans les fluides](pression-fluides.md) (2nde), [loi de Hooke et traction](hooke-traction.md) (1ère), puis la [contrainte en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) (BUT)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « Mouvement et interactions » : actions de contact modélisées par des forces ; la relation p = F / S n'est pas au programme de 3e, ce cours la présente en avance sur la première

**À la fin de ce cours, vous saurez :**

- calculer une pression à partir d'une force et d'une surface (exercices 1, 2 et 6) ;
- choisir une surface d'appui assez grande pour ne rien abîmer (exercices 3, 4 et 7) ;
- trouver la force qu'un appui peut supporter ou qu'un gaz peut fournir (exercices 5 et 6) ;
- passer du pascal au bar et au mégapascal (exercices 1, 2 et 5).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une même force, deux effets

Vous marchez dans la neige avec des chaussures : vos pieds s'enfoncent. Avec des raquettes, vous restez en surface. Pourtant, votre poids n'a pas changé.

Voici la même expérience à l'atelier. On appuie avec une force de 200 N sur un clou, puis sur une semelle large, posés sur une planche. Le clou s'enfonce dans le bois. La semelle reste en surface : le bois tient.

La force est la même dans les deux cas. Ce qui change, c'est la **surface de contact** : environ 1 mm² pour la pointe du clou, 5 000 mm² pour la semelle.

Sous la pointe, toute la force se concentre sur un tout petit morceau de bois. Sous la semelle, elle se répartit sur une grande surface.

![Même force de 200 N sur une pointe de clou de 1 mm² et sur une semelle de 5 000 mm² posées sur du bois : la pointe s'enfonce (200 MPa), la semelle tient (0,04 MPa)](img/prs-clou.svg)

::: facile
On pousse un clou et une semelle avec la même force.
Le clou entre dans le bois.
La semelle reste posée sur le bois.
La pointe du clou est toute petite.
La semelle est large.
Une petite surface **concentre** la force.
:::

## La force pressante et la pression

Une force qui appuie sur une surface, perpendiculairement à elle, s'appelle une **force pressante**. Le poids d'une pièce posée sur un établi est une force pressante : il appuie sur le plateau.

Pour décrire l'effet d'une force pressante sur la matière, on calcule la **pression** : c'est la force qui s'exerce sur chaque unité de surface. Plus la surface est petite, plus la pression est grande, et plus la matière risque d'être marquée, enfoncée ou écrasée.

Le schéma suivant résume les deux situations.

```mermaid
flowchart TB
    F["Même force<br/>F = 200 N"] --> A["Pointe de clou<br/>S = 1 mm²"]
    F --> B["Semelle large<br/>S = 5 000 mm²"]
    A --> C["Pression très grande :<br/>la pointe s'enfonce"]
    B --> D["Pression faible :<br/>le bois tient"]
```

> **À retenir** : la pression dit comment une force se répartit sur une surface. Réduire la surface, c'est concentrer la force.

::: facile
Une force qui appuie sur une surface est une **force pressante**.
La **pression** dit comment cette force se partage sur la surface.
Petite surface : grande pression.
Grande surface : petite pression.
Une grande pression peut marquer la pièce.
:::

## Les unités de pression

L'unité de pression du système international est le **pascal** (symbole Pa) : 1 Pa correspond à une force de 1 N sur une surface de 1 m². C'est une toute petite pression, et on utilise souvent des multiples :

- le **bar** : 1 bar = 100 000 Pa. C'est l'unité des manomètres de l'atelier, par exemple pour le réseau d'air comprimé à 6 bar ;
- le **mégapascal** (MPa) : 1 MPa = 1 000 000 Pa. C'est l'unité des pressions de contact et de la résistance des matériaux.

À l'atelier, on mesure les surfaces en mm². Comme 1 m² = 1 000 000 mm², une force de 1 N sur 1 mm² donne 1 000 000 Pa, c'est-à-dire **1 MPa = 1 N/mm²**. Une force en newtons divisée par une surface en mm² donne donc directement des MPa.

![Les trois unités de pression à l'atelier : 1 Pa = 1 N/m², 1 bar = 100 000 Pa, 1 MPa = 1 000 000 Pa = 1 N/mm²](img/prs-unites.svg)

::: facile
La pression se mesure en **pascals**, avec le symbole Pa.
1 bar vaut 100 000 Pa.
1 MPa vaut 1 000 000 Pa.
À l'atelier, la force est en newtons et la surface en mm².
Newtons divisés par mm² : le résultat est en MPa.
:::

# Les formules

## La pression

La **pression** est la force reçue par chaque unité de surface. On partage donc la force $F$ entre toutes les unités de la surface $S$, et partager, c'est diviser :

$$p = \frac{F}{S}$$

- $F$ est la force pressante, en newtons (N) ;
- $S$ est l'aire de la surface de contact, en m² ou en mm² ;
- $p$ est la pression, en pascals (Pa) si $S$ est en m², en mégapascals (MPa) si $S$ est en mm².

Par exemple, une force de 200 N répartie sur 100 mm² donne :

$$p = \frac{200}{100} = 2 \text{ MPa}$$

On vérifie : 2 N sur chaque mm², pour 100 mm², redonnent bien 200 N.

**Ce que cela représente.**

- **Données.** La même force $F = 200$ N appuie sur des surfaces de 100 mm², 200 mm² et 400 mm².
- **Méthode.** On calcule $p = F / S$ pour chaque surface.
- **Résultat.** $p = 2$ MPa sur 100 mm², $p = 1$ MPa sur 200 mm², puis $p = 0{,}5$ MPa sur 400 mm².
- **Interprétation.** Quand la surface est divisée par 2, la pression est multipliée par 2 : la pression est **inversement proportionnelle** à la surface. C'est pour cela qu'une pointe s'enfonce et qu'une semelle large protège la pièce.

![Courbe p = 200 / S : 2 MPa pour 100 mm², 1 MPa pour 200 mm², 0,5 MPa pour 400 mm²](img/prs-hyperbole.svg)

::: demonstration Surface divisée par k, pression multipliée par k

**Données.** Une force pressante $F$ appuie sur une surface d'aire $S$. La pression vaut $p = F / S$ : c'est sa définition. On garde la même force, mais on divise l'aire par un nombre $k$ strictement positif.

**On cherche.** La nouvelle pression, notée $p'$.

**Raisonnement.** Démonstration directe : on applique la définition à la nouvelle surface, puis on transforme le quotient.

**Étape 1, écrire la nouvelle pression.** L'aire vaut maintenant $S / k$ :

$$p' = \frac{F}{\dfrac{S}{k}}$$

**Étape 2, transformer la division.** Diviser par un quotient, c'est multiplier par son inverse :

$$p' = F \times \frac{k}{S}$$

**Étape 3, reconnaître la première pression.** L'ordre des facteurs ne change pas le produit :

$$p' = k \times \frac{F}{S} = k \times p$$

**Conclusion.** À force égale, diviser l'aire par $k$ multiplie la pression, en pascals, par $k$.

**Source.** [Manon Leconte, *Description d'un fluide au repos*, École normale supérieure de Lyon, 2020, « Force pressante et pression », pour la définition](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/description_fluide_repos.pdf)

:::

## Les deux autres écritures

La même relation donne aussi la force ou la surface.

Pour trouver la **force** que l'appui supporte ou transmet, on multiplie :

$$F = p \times S$$

Pour trouver la **surface** nécessaire, on divise la force par la pression :

$$S = \frac{F}{p}$$

Par exemple, un matériau supporte 5 MPa au plus, donc 5 N sur chaque mm². Pour une force de 200 N, il faut une surface d'au moins :

$$S = \frac{200}{5} = 40 \text{ mm}^2$$

On vérifie : 5 N sur chacun des 40 mm² font bien 200 N.

**Ce que cela représente.**

- **Données.** Une **pression admissible** $p$, c'est-à-dire la plus grande pression que le matériau supporte sans être marqué, et une force $F$ ou une surface $S$.
- **Méthode.** On choisit l'écriture qui donne la grandeur cherchée : $F = p \times S$ ou $S = F / p$.
- **Résultat.** $F = p \times S$ donne la force maximale qu'un appui peut porter ; $S = F / p$ donne la surface d'appui minimale.
- **Interprétation.** Pour ne pas marquer une pièce, on agrandit la surface d'appui ou on réduit la force de serrage.

::: demonstration De p = F / S aux deux autres écritures

**Données.** La pression vaut $p = F / S$. L'aire $S$ et la pression $p$ ne sont pas nulles.

**On cherche.** L'expression de $F$, puis celle de $S$.

**Raisonnement.** Démonstration directe : on fait la même opération sur les deux membres de l'égalité.

**Étape 1, isoler la force.** On multiplie les deux membres par $S$ :

$$p \times S = F$$

**Étape 2, isoler la surface.** On divise les deux membres de cette égalité par $p$ :

$$S = \frac{F}{p}$$

**Conclusion.** La force vaut $F = p \times S$, en newtons, et la surface vaut $S = F / p$, en m² ou en mm² selon l'unité de la pression.

**Source.** [Manon Leconte, *Description d'un fluide au repos*, École normale supérieure de Lyon, 2020, « Force pressante et pression », relation (2)](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/description_fluide_repos.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa, en bar ou en MPa | pression de contact d'une bride, en MPa |
| $F$ | force pressante, perpendiculaire à la surface, en N | poids d'un carter posé sur l'établi |
| $S$ | aire de la surface de contact, en m² ou en mm² | pastille de bride de diamètre 10 mm |
| 1 bar | 100 000 Pa | réseau d'air comprimé à 6 bar |
| 1 MPa | 1 N/mm² | pression admissible sur l'aluminium des exercices : 5 MPa |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Forces, poids<br/>et équilibre (3ème)"] --> N["Pression<br/>p = F / S (3ème)"]
    M["Proportionnalité<br/>(maths, 3ème)"] --> N
    N --> E["Pression dans<br/>les fluides (2nde)"]
    N --> H["Loi de Hooke<br/>et traction (1ère)"]
    H --> R["Contrainte et<br/>RDM (BUT)"]
    click P href "../fil-1-forces-equilibre/forces-poids-equilibre.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click E href "pression-fluides.md"
    click H href "hooke-traction.md"
    click R href "../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md"
```

Ce cours est le premier maillon du fil 4. Le [poids](../fil-1-forces-equilibre/forces-poids-equilibre.md) vu dans le fil 1 devient une force pressante, et la pression n'est qu'une [division et un produit en croix](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

La suite du fil garde cette division d'une force par une surface :

- **En Seconde**, la [pression dans les fluides](pression-fluides.md) : l'air et l'huile poussent sur les parois et sur le piston d'un vérin.
- **En Première**, la [loi de Hooke](hooke-traction.md) relie la force à l'allongement d'une barre.
- **Au BUT**, la [contrainte](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) est la même division, mais à l'intérieur de la pièce.

# Exemple travaillé

**Un carter de 20 kg est posé sur l'établi.** Un carter est la boîte en métal qui protège un mécanisme. Celui-ci est un pavé de 200 mm × 100 mm × 50 mm.

On le pose d'abord à plat, sur sa face de 200 mm × 100 mm, puis sur sa petite face de 100 mm × 50 mm. On prend $g = 9{,}81$ N/kg. On cherche la pression exercée sur l'établi dans chaque cas.

**Étape 1, calculer la force pressante.** C'est le poids du carter :

$$P = m \times g = 20 \times 9{,}81 = 196{,}2 \text{ N}$$

**Étape 2, calculer les deux surfaces.** À plat : $200 \times 100 = 20\,000$ mm². Sur le côté : $100 \times 50 = 5\,000$ mm².

**Étape 3, calculer les deux pressions.** La force est en newtons et la surface en mm² : le résultat est en MPa. À plat :

$$p_1 = \frac{P}{S_1} = \frac{196{,}2}{20\,000} \approx 0{,}0098 \text{ MPa}$$

Sur le côté :

$$p_2 = \frac{P}{S_2} = \frac{196{,}2}{5\,000} \approx 0{,}039 \text{ MPa}$$

**Étape 4, contrôler.** La surface est 4 fois plus petite sur le côté. La pression doit donc être 4 fois plus grande : $0{,}0098 \times 4 = 0{,}0392$, c'est bien le second résultat. Le poids, lui, n'a pas changé.

![Carter de 20 kg posé à plat sur 20 000 mm² (0,0098 MPa) puis sur le côté sur 5 000 mm² (0,039 MPa, soit 4 fois plus)](img/prs-graphe-ex.svg)

**Sur le schéma.**

- **Les deux flèches violettes.** Elles représentent le même poids, 196,2 N, appliqué au centre de gravité du carter.
- **Les deux faces d'appui.** La face du dessous est 4 fois plus petite quand le carter est posé sur le côté.
- **Interprétation.** Le carter ne pèse pas plus lourd sur le côté, mais il appuie 4 fois plus fort sur chaque mm² de l'établi.

# Pièges classiques

> **Piège classique** : diviser une masse par une surface. **Copie fautive :** « 5 kg sur 100 mm², donc $p = 5 / 100 = 0{,}05$ MPa ». **Diagnostic :** les kilogrammes ne sont pas des newtons. **Correction :** on calcule d'abord le poids, $5 \times 9{,}81 = 49{,}05$ N, puis $49{,}05 / 100 \approx 0{,}49$ MPa.

> **Piège n°2** : convertir les mm² comme des mm. **Copie fautive :** « 5 000 mm² = 5 m² ». **Diagnostic :** 5 m², c'est la surface d'une salle de bains. **Correction :** 1 m² vaut 1 000 000 mm², donc 5 000 mm² = 0,005 m². Le plus sûr : garder les mm² et lire le résultat en MPa.

> **Piège n°3** : croire que la même force donne toujours la même pression. **Copie fautive :** « le carter pèse 196,2 N dans les deux cas, donc il appuie pareil ». **Diagnostic :** on a oublié la surface. **Correction :** on calcule $F / S$ dans chaque position ; sur la petite face, la pression est 4 fois plus grande.

> **Piège n°4** : prendre le diamètre pour le rayon. **Copie fautive :** « contact rond de diamètre 10 mm : $\pi \times 10^2 \approx 314$ mm² ». **Diagnostic :** ce disque ne tient pas dans un carré de 10 mm de côté, qui mesure 100 mm². **Correction :** le rayon vaut 5 mm, et l'aire $\pi \times 5^2 \approx 78{,}5$ mm².

> **Piège n°5** : oublier de compter les appuis. **Copie fautive :** « machine de 800 N sur 4 pieds de 625 mm² : $p = 800 / 625 = 1{,}28$ MPa ». **Diagnostic :** tout le poids a été mis sur un seul pied. **Correction :** la surface totale vaut $4 \times 625 = 2\,500$ mm², et $p = 800 / 2\,500 = 0{,}32$ MPa.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

**Les mots de l'atelier.**

- **Brider** une pièce, c'est la serrer pour qu'elle ne bouge pas pendant l'usinage. La **bride** est la barre qui serre.
- Un **patin** ou une **pastille** est la petite plaque qui touche la pièce ou le sol.
- Un **vérin** est un tube où l'air comprimé pousse un disque, le **piston**.
- Une **résine** de sol est une couche de plastique dur qui recouvre le béton.

## Exercice 1 — Debout sur une seule chaussure de sécurité

**Difficulté : 1/5**

Un technicien de 75 kg se tient un instant sur un seul pied, sur le plancher d'une mezzanine. La semelle de sa chaussure de sécurité touche le plancher sur une surface de 25 000 mm². On prend $g = 9{,}81$ N/kg.

1. Calculer le poids du technicien, en newtons.
2. Calculer la pression exercée sur le plancher, en MPa.
3. Convertir cette pression en bar.

**Solution**

1. **Poids.** Le technicien est immobile : le plancher porte tout son poids.

   $$P = m \times g = 75 \times 9{,}81 = 735{,}75 \text{ N}$$

2. **Pression.** La force pressante est le poids. Des newtons divisés par des mm² donnent des MPa :

   $$p = \frac{P}{S} = \frac{735{,}75}{25\,000} \approx 0{,}029 \text{ MPa}$$

3. **Conversion.** 1 MPa vaut 1 000 000 Pa et 1 bar vaut 100 000 Pa, donc 1 MPa = 10 bar. On multiplie par 10 : la pression vaut environ 0,29 bar.

![Exercice 1 : technicien de 75 kg debout sur un pied ; poids 735,75 N réparti sur la semelle de 25 000 mm² ; pression ≈ 0,029 MPa, soit ≈ 0,29 bar](img/prs-semelle.svg)

**Sur le schéma.**

- **La flèche violette.** Elle représente le poids, 735,75 N, qui appuie sur le plancher.
- **La bande orange.** C'est la surface de la semelle, 25 000 mm², sur laquelle le poids se répartit.
- **Interprétation.** Une grande semelle répartit le poids : la pression reste faible, environ 0,29 bar.

## Exercice 2 — Une pièce sur quatre tampons

**Difficulté : 2/5**

Une pièce de 12 kg repose sur 4 tampons en caoutchouc identiques, de diamètre 20 mm. Le poids se répartit également sur les 4 tampons. On prend $g = 9{,}81$ N/kg.

1. Calculer le poids de la pièce.
2. Calculer la force qui appuie sur chaque tampon.
3. Calculer l'aire de contact d'un tampon, en mm².
4. Calculer la pression sous un tampon, en MPa.
5. Convertir cette pression en bar.

**Solution**

1. **Poids.** $P = m \times g = 12 \times 9{,}81 = 117{,}72$ N.

2. **Force sur un tampon.** Chaque tampon porte le quart du poids :

   $$F = \frac{P}{4} = \frac{117{,}72}{4} = 29{,}43 \text{ N}$$

3. **Aire.** Le contact est un disque. Son rayon est la moitié du diamètre, soit 10 mm :

   $$S = \pi \times r^2 = \pi \times 10^2 \approx 314{,}2 \text{ mm}^2$$

4. **Pression.** On divise la force d'un seul tampon par l'aire d'un seul tampon :

   $$p = \frac{F}{S} = \frac{29{,}43}{314{,}2} \approx 0{,}094 \text{ MPa}$$

5. **Conversion.** 1 MPa = 10 bar, donc la pression vaut environ 0,94 bar.

**Contrôle.** Le poids total sur l'aire totale doit donner la même pression : $4 \times 314{,}2 = 1\,256{,}8$ mm² et $117{,}72 / 1\,256{,}8 \approx 0{,}094$ MPa.

![Pièce de 12 kg posée sur 4 tampons de diamètre 20 mm : chaque tampon porte 29,43 N sur 314,2 mm², la pression vaut environ 0,094 MPa](img/prs-graphe-ex1.svg)

**Sur le schéma.**

- **La flèche violette.** C'est le poids de la pièce, 117,7 N, au centre de la pièce.
- **Les quatre flèches orange.** Ce sont les actions des tampons sur la pièce : 29,43 N chacune, et leur somme compense le poids.
- **Interprétation.** Chaque tampon ne porte que le quart du poids : multiplier les appuis, c'est diviser la force sur chacun.

## Exercice 3 — Les pieds d'un banc en bois

**Difficulté : 3/5**

On veut poser une machine dont le poids vaut 800 N sur un banc en bois. Le bois du plateau supporte au plus 0,5 MPa sans être marqué. La machine repose sur 4 pieds carrés identiques, et son poids se répartit également.

1. Calculer la surface d'appui totale minimale, en mm².
2. Des pieds de 20 mm × 20 mm suffisent-ils ? Justifier par un calcul.
3. On choisit des pieds de 25 mm × 25 mm. Calculer la pression sur le bois, en MPa.

**Solution**

1. **Surface minimale.** On connaît la force et la pression admissible, on cherche la surface :

   $$S = \frac{F}{p} = \frac{800}{0{,}5} = 1\,600 \text{ mm}^2$$

2. **Pieds de 20 mm.** Un pied mesure $20 \times 20 = 400$ mm², et les quatre $4 \times 400 = 1\,600$ mm². La pression vaut exactement 0,5 MPa : ils suffisent tout juste, sans aucune marge. Au moindre choc, le bois sera marqué.

3. **Pieds de 25 mm.** Un pied mesure $25 \times 25 = 625$ mm², et les quatre $4 \times 625 = 2\,500$ mm² :

   $$p = \frac{F}{S} = \frac{800}{2\,500} = 0{,}32 \text{ MPa}$$

   La pression est sous la limite de 0,5 MPa : le bois tient, avec une marge.

Le programme refait le calcul pour plusieurs pieds. Changez le poids ou la liste des côtés pour étudier une autre machine.

```python run
weight = 800            # poids de la machine, en N
allowed_pressure = 0.5  # pression admissible du bois, en MPa
feet = 4

for side in [20, 25, 30]:
    area = feet * side * side
    pressure = weight / area
    shown = f"{pressure:.2f}".replace(".", ",")
    if pressure < allowed_pressure:
        print(f"pieds de {side} mm : {shown} MPa, le bois tient avec une marge")
    else:
        print(f"pieds de {side} mm : {shown} MPa, aucune marge")
```

![Courbe p = 800 / S : la limite de 0,5 MPa est atteinte pour 1 600 mm² ; avec 4 pieds de 25 mm × 25 mm, S = 2 500 mm² et p = 0,32 MPa](img/prs-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** Elle donne la pression sur le bois pour chaque surface d'appui, avec $F = 800$ N.
- **La ligne rouge.** C'est la limite du bois, 0,5 MPa ; elle coupe la courbe à 1 600 mm².
- **Le point vert.** Il correspond aux pieds de 25 mm × 25 mm : 2 500 mm² et 0,32 MPa, dans la zone sûre.
- **Interprétation.** À droite de 1 600 mm², la courbe passe sous la ligne rouge : toute surface plus grande protège le bois.

## Exercice 4 — Une plaque sous le pied d'une machine

**Difficulté : 3/5**

Le poids d'une machine vaut 4 000 N. Il se répartit également sur 4 pieds ronds de diamètre 30 mm. La résine du sol de l'atelier supporte au plus 0,5 MPa.

1. Calculer la force sur un pied.
2. Calculer l'aire de contact d'un pied, en mm².
3. Le sol est-il marqué ? Justifier en calculant la pression sous un pied.
4. On glisse sous chaque pied une plaque carrée en acier. Calculer l'aire minimale de cette plaque.
5. En déduire le côté minimal de la plaque, en mm.
6. On choisit des plaques de 50 mm × 50 mm. Calculer la nouvelle pression sur la résine.

**Solution**

1. **Force.** Chaque pied porte le quart du poids : $F = 4\,000 / 4 = 1\,000$ N.

2. **Aire d'un pied.** Le rayon vaut 15 mm :

   $$S = \pi \times r^2 = \pi \times 15^2 \approx 706{,}9 \text{ mm}^2$$

3. **Pression sous un pied nu.**

   $$p = \frac{F}{S} = \frac{1\,000}{706{,}9} \approx 1{,}41 \text{ MPa}$$

   C'est plus que 0,5 MPa : la résine est marquée.

4. **Aire minimale.** On garde la force et on impose la pression admissible :

   $$S = \frac{F}{p} = \frac{1\,000}{0{,}5} = 2\,000 \text{ mm}^2$$

5. **Côté minimal.** L'aire d'un carré de côté $c$ vaut $c^2$. On cherche le nombre positif dont le carré vaut 2 000 :

   $$c = \sqrt{2\,000} \approx 44{,}7 \text{ mm}$$

6. **Plaque de 50 mm.** Son aire vaut $50 \times 50 = 2\,500$ mm² :

   $$p = \frac{F}{S} = \frac{1\,000}{2\,500} = 0{,}4 \text{ MPa}$$

   La pression est passée sous la limite de 0,5 MPa.

![Exercice 4 : pied de machine de diamètre 30 mm chargé de 1000 N ; pression ≈ 1,41 MPa sur la résine sans plaque ; avec une plaque de 50 mm × 50 mm, 2500 mm², la pression tombe à 0,4 MPa, sous la limite de 0,5 MPa](img/prs-plaque.svg)

**Sur le schéma.**

- **À gauche.** Le pied nu concentre 1 000 N sur 706,9 mm² : 1,41 MPa.
- **À droite.** La plaque étale la même force sur 2 500 mm² : 0,4 MPa.
- **Interprétation.** La force n'a pas changé ; seule la surface a grandi, et la pression a été divisée par environ 3,5.

## Exercice 5 — Le patin d'un vérin de bridage

**Difficulté : 4/5**

Un vérin serre une pièce en aluminium. L'air comprimé, à 6 bar, pousse un piston de diamètre 50 mm. Le piston transmet toute sa force à la pièce par un patin carré. L'aluminium ne doit pas subir plus de 5 MPa.

1. Convertir 6 bar en MPa.
2. Calculer l'aire du piston, en mm².
3. Calculer la force de l'air sur le piston.
4. Avec un patin de 15 mm × 15 mm, la pièce est-elle marquée ? Justifier par un calcul.
5. Calculer l'aire minimale du patin.
6. Un patin de 20 mm × 20 mm convient-il ? Justifier par un calcul.

**Solution**

1. **Conversion.** 10 bar valent 1 MPa. On divise par 10 : 6 bar = 0,6 MPa.

2. **Aire du piston.** C'est un disque de rayon 25 mm :

   $$S = \pi \times r^2 = \pi \times 25^2 \approx 1\,963{,}5 \text{ mm}^2$$

3. **Force.** On connaît la pression et la surface, on cherche la force :

   $$F = p \times S = 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

4. **Patin de 15 mm.** Son aire vaut $15 \times 15 = 225$ mm². La même force appuie maintenant sur cette petite surface :

   $$p = \frac{F}{S} = \frac{1\,178}{225} \approx 5{,}24 \text{ MPa}$$

   C'est plus que 5 MPa : la pièce est marquée.

5. **Aire minimale.** $S = F / p = 1\,178 / 5 \approx 235{,}6$ mm².

6. **Patin de 20 mm.** Son aire vaut $20 \times 20 = 400$ mm², plus que le minimum. La pression tombe à $1\,178 / 400 \approx 2{,}95$ MPa : il convient.

::: demonstration

**Données.** L'air, à la pression $p_{\text{air}}$, pousse un piston d'aire $S_{\text{piston}}$. Un patin d'aire $S_{\text{patin}}$ transmet toute la force à la pièce.

**On cherche.** La pression sur la pièce, notée $p_{\text{pièce}}$, sans calculer la force.

**Raisonnement.** Démonstration directe : la force est la même des deux côtés, on l'écrit avec les grandeurs de l'air, puis on la remplace.

**Étape 1, écrire la force de l'air.** Elle vaut $F = p_{\text{air}} \times S_{\text{piston}}$.

**Étape 2, écrire la pression sur la pièce.** On remplace $F$ dans la définition de la pression :

$$p_{\text{pièce}} = \frac{F}{S_{\text{patin}}} = p_{\text{air}} \times \frac{S_{\text{piston}}}{S_{\text{patin}}}$$

**Étape 3, remplacer par les valeurs.** Avec le patin de 15 mm :

$$p_{\text{pièce}} = 0{,}6 \times \frac{1\,963{,}5}{225} \approx 5{,}24 \text{ MPa}$$

**Conclusion.** Le vérin multiplie la pression de l'air par le quotient des deux aires, ici environ 8,7. La pièce reçoit bien 5,24 MPa.

:::

![Exercice 5 : vérin à 6 bar (0,6 MPa) sur un piston de 1963,5 mm², force ≈ 1178 N ; pression sous le patin de 15 mm ≈ 5,24 MPa, au-dessus de la limite de 5 MPa ; sous le patin de 20 mm ≈ 2,95 MPa](img/prs-patin.svg)

**Sur le graphe.**

- **La barre rouge.** Le patin de 15 mm dépasse de peu la limite de 5 MPa.
- **La barre verte.** Le patin de 20 mm reste bien en dessous, à 2,95 MPa.
- **Interprétation.** Une même force de 1 178 N peut marquer ou non la pièce : tout dépend de la surface du patin.

## Exercice 6 — Le bridage d'une pièce

**Difficulté : 4/5**

Pendant un usinage, une bride serre une pièce en aluminium avec une force de 200 N. Elle appuie sur la pièce par une pastille ronde de diamètre 10 mm. L'aluminium ne doit pas subir plus de 5 MPa.

![Bride de serrage sur un montage d'usinage : la vis serre la bride, qui appuie sur la pièce en aluminium par une pastille de diamètre 10 mm avec une force de 200 N](img/prs-montage.svg)

1. Calculer l'aire de contact de la pastille, en mm².
2. La pastille marque-t-elle la pièce ? Justifier par un calcul.
3. Un opérateur remplace la pastille par une vis à bout pointu. Le contact ne mesure plus que 2 mm de diamètre. Calculer la nouvelle pression.
4. Par combien l'aire de contact a-t-elle été divisée ?
5. Avec la pastille, calculer la plus grande force de serrage permise.

**Solution**

1. **Aire de la pastille.** Le rayon vaut 5 mm :

   $$S = \pi \times r^2 = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

2. **Pression avec la pastille.**

   $$p = \frac{F}{S} = \frac{200}{78{,}54} \approx 2{,}55 \text{ MPa}$$

   C'est moins que 5 MPa : la pièce n'est pas marquée.

3. **Pression avec le bout pointu.** Le rayon vaut 1 mm, donc l'aire vaut $\pi \times 1^2 \approx 3{,}14$ mm² :

   $$p = \frac{F}{S} = \frac{200}{\pi} \approx 63{,}7 \text{ MPa}$$

   C'est plus de 12 fois la limite : la vis creuse l'aluminium.

4. **Comparaison des aires.** $78{,}54 / 3{,}14 \approx 25$ : l'aire est divisée par 25. La pression est donc multipliée par 25, et $2{,}55 \times 25 \approx 63{,}7$ MPa.

5. **Force maximale.** On impose la pression admissible à la pastille :

   $$F = p \times S = 5 \times 78{,}54 \approx 392{,}7 \text{ N}$$

::: demonstration

**Données.** Un contact rond de rayon $r$ reçoit la force $F$. On garde la force et on divise le rayon par un nombre $k$ strictement positif.

**On cherche.** Le nombre par lequel la pression est multipliée.

**Raisonnement.** Démonstration directe : on cherche d'abord comment change l'aire, puis comment change la pression.

**Étape 1, écrire la nouvelle aire.** Le rayon vaut maintenant $r / k$. Le carré d'un quotient est le quotient des carrés :

$$S' = \pi \times \left(\frac{r}{k}\right)^2 = \frac{\pi \times r^2}{k^2} = \frac{S}{k^2}$$

**Étape 2, écrire la nouvelle pression.** L'aire est divisée par $k^2$. À force égale, la pression est donc multipliée par $k^2$ :

$$p' = k^2 \times p$$

**Étape 3, remplacer par les valeurs.** Le diamètre passe de 10 mm à 2 mm, donc $k = 5$ et $k^2 = 25$.

**Conclusion.** Un contact 5 fois moins large donne une pression 25 fois plus grande, pas 5 fois. Le résultat est en MPa.

:::

![Pression de contact sous la bride : 2,55 MPa avec la pastille de diamètre 10 mm, sous la limite de 5 MPa ; 63,7 MPa avec le bout pointu de diamètre 2 mm ; force maximale admissible avec la pastille : 392,7 N](img/prs-graphe-ex3.svg)

**Sur le schéma.**

- **La barre verte.** Avec la pastille, la pression de 2,55 MPa reste sous la ligne orange de 5 MPa.
- **La barre rouge.** Avec le bout pointu, la pression de 63,7 MPa dépasse très largement cette ligne. Les deux barres sont à la même échelle.
- **Le cadre de droite.** Il donne la force maximale admissible avec la pastille : 392,7 N.
- **Interprétation.** Pour serrer fort sans marquer, on ne change pas la force : on agrandit la surface de contact.

## Exercice 7 — Les patins d'un tour posé sur une résine (exercice pivot : protéger le sol)

**Difficulté : 5/5**

On installe un tour de 1 200 kg sur un sol en résine qui supporte au plus 1 MPa. Un tour est une machine qui fait tourner la pièce pour la tailler. Son moteur est d'un seul côté, celui de la **poupée**. L'autre côté s'appelle la **contre-pointe**.

Le tour repose sur 4 pieds. Chacun des 2 pieds côté poupée porte 2 fois plus que chacun des 2 pieds côté contre-pointe. Le fournisseur propose des patins ronds de diamètre 60 mm, 80 mm ou 100 mm. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : tour de 1200 kg sur 4 pieds ; côté poupée, 2 pieds portant chacun 2x ; côté contre-pointe, 2 pieds portant chacun x ; sol en résine limité à 1 MPa](img/prs-tour.svg)

**Rappel.** [Résoudre une équation du premier degré](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : on regroupe les termes en $x$, puis on divise les deux membres par le nombre qui multiplie $x$.

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) varient dans le même rapport : à surface égale, une force 2 fois plus grande donne une pression 2 fois plus grande.

1. Calculer le poids du tour.
2. On note $x$ la force sur un pied côté contre-pointe. Écrire l'équation qui dit que les 4 pieds portent tout le poids.
3. Résoudre cette équation, puis donner la force sur un pied de chaque côté.
4. Avec les patins de 60 mm, calculer la pression sous un pied de chaque côté.
5. Calculer le diamètre minimal d'un patin côté poupée.
6. Le même patin est monté sous les 4 pieds. Choisir le plus petit patin qui protège le sol.

**Solution**

1. **Poids.** $P = m \times g = 1\,200 \times 9{,}81 = 11\,772$ N.

2. **Équation.** Un pied côté poupée porte $2x$. Le tour est immobile, donc les 4 forces des pieds compensent le poids :

   $$2x + 2x + x + x = 11\,772$$

3. **Résolution.** On regroupe les termes en $x$ :

   $$6x = 11\,772$$

   On divise les deux membres par 6 :

   $$x = \frac{11\,772}{6} = 1\,962 \text{ N}$$

   Un pied côté contre-pointe porte 1 962 N. Un pied côté poupée porte $2 \times 1\,962 = 3\,924$ N.

   **Contrôle.** $2 \times 3\,924 + 2 \times 1\,962 = 11\,772$ N : c'est bien le poids.

4. **Patins de 60 mm.** Le rayon vaut 30 mm, et l'aire $\pi \times 30^2 \approx 2\,827{,}4$ mm². Côté poupée :

   $$p = \frac{F}{S} = \frac{3\,924}{2\,827{,}4} \approx 1{,}39 \text{ MPa}$$

   Côté contre-pointe, la force est 2 fois plus petite, donc la pression aussi : environ 0,69 MPa. Le sol est marqué du côté de la poupée.

5. **Diamètre minimal.** Côté poupée, il faut une aire d'au moins :

   $$S = \frac{F}{p} = \frac{3\,924}{1} = 3\,924 \text{ mm}^2$$

   Or $S = \pi \times r^2$. On divise par $\pi$ : $r^2 = 3\,924 / \pi \approx 1\,249$. On prend la racine carrée : $r \approx 35{,}3$ mm. Le diamètre est le double, environ 70,7 mm.

6. **Choix.** 60 mm est trop petit, 80 mm convient. L'aire vaut $\pi \times 40^2 \approx 5\,026{,}5$ mm². La pression vaut $3\,924 / 5\,026{,}5 \approx 0{,}78$ MPa côté poupée et 0,39 MPa côté contre-pointe.

**Décision : poser le tour sur 4 patins de 80 mm ; ceux de 60 mm marqueraient la résine sous la poupée, à 1,39 MPa.**

Le programme compare les trois patins. Changez la masse ou la limite du sol pour préparer l'installation d'une autre machine.

```python run
from math import pi

mass = 1200         # masse du tour, en kg
gravity = 9.81      # intensité de la pesanteur, en N/kg
floor_limit = 1     # pression admissible du sol, en MPa

light_force = mass * gravity / 6
heavy_force = 2 * light_force
print(f"contre-pointe : {light_force:.0f} N par pied")
print(f"poupée : {heavy_force:.0f} N par pied")

for diameter in [60, 80, 100]:
    area = pi * (diameter / 2) ** 2
    pressure = heavy_force / area
    shown = f"{pressure:.2f}".replace(".", ",")
    if pressure <= floor_limit:
        print(f"patin de {diameter} mm : {shown} MPa, sol protégé")
    else:
        print(f"patin de {diameter} mm : {shown} MPa, sol marqué")
```

![Exercice 7 : pression sous les pieds du tour selon le diamètre du patin ; 60 mm : 1,39 MPa côté poupée, au-dessus de la limite de 1 MPa ; 80 mm : 0,78 MPa ; 100 mm : 0,5 MPa ; côté contre-pointe, la moitié](img/prs-tour-graphe.svg)

**Sur le graphe.**

- **Les barres orange.** Côté poupée, seul le patin de 60 mm dépasse la limite de 1 MPa.
- **Les barres bleues.** Côté contre-pointe, la pression vaut chaque fois la moitié : 0,69, 0,39 et 0,25 MPa.
- **Interprétation.** Le patin de 80 mm est le plus petit qui protège le sol partout ; celui de 100 mm n'apporterait qu'une marge inutile.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. La valeur de g est 9,81 N/kg.

1. Une force de 300 N appuie sur une surface de 150 mm². Calculez la pression, en MPa.
2. Karim affirme : « Un sac posé debout ou couché appuie avec la même pression, puisque son poids ne change pas. » Vrai ou faux ? Justifiez par une phrase.
3. Le manomètre d'un compresseur affiche 8 bar. Donnez cette pression en MPa.
4. Un plateau supporte 2 MPa au plus. On y pose un objet dont le poids vaut 500 N. Calculez la surface d'appui minimale, en mm².
5. Cette question vient du cours sur les forces. Une caisse de 10 kg est posée, immobile, sur le sol. Calculez la force avec laquelle elle appuie sur le sol.

**Solution**

1. **2 MPa.** On divise 300 N par 150 mm² ; des newtons sur des mm² donnent des MPa. À revoir : [La pression](#la-pression).
2. **Faux : la pression change.** Le poids est le même, mais la surface de contact est différente. À revoir : [Une même force, deux effets](#une-meme-force-deux-effets).
3. **0,8 MPa.** 10 bar valent 1 MPa, donc on divise par 10. À revoir : [Les unités de pression](#les-unites-de-pression).
4. **250 mm².** On divise la force par la pression admissible : 500 divisé par 2. À revoir : [Les deux autres écritures](#les-deux-autres-ecritures).
5. **98,1 N.** La force pressante est le poids : 10 fois 9,81. À revoir : [forces, poids et équilibre](../fil-1-forces-equilibre/forces-poids-equilibre.md).

## L'essentiel

- Une force qui appuie perpendiculairement sur une surface est une force pressante.
- La pression est la force reçue par chaque unité de surface :
  - $\boldsymbol{p = \dfrac{F}{S}}$
- À force égale, une surface 2 fois plus petite donne une pression 2 fois plus grande.
- La même relation donne la force maximale ou la surface minimale :
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{S = \dfrac{F}{p}}$
- L'unité légale est le pascal ; à l'atelier, on utilise le bar et le MPa :
  - $\boldsymbol{1 \text{ bar} = 100\,000 \text{ Pa}}$
  - $\boldsymbol{1 \text{ MPa} = 1 \text{ N/mm}^2 = 10 \text{ bar}}$
- Image mentale : les raquettes dans la neige. Même poids, plus de surface, on ne s'enfonce plus.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une pression | $p = F / S$, force ÷ surface de contact | Les formules |
| Obtenir directement des MPa | force en N, surface en mm² | Les unités de pression |
| Trouver la force pressante d'un objet posé | son poids, $P = m \times g$ | Exemple travaillé |
| Calculer l'aire d'un contact rond | $S = \pi \times r^2$, avec $r$ la moitié du diamètre | Exercices 2 et 4 |
| Choisir une surface d'appui | $S = F / p$, avec $p$ la pression admissible | Exercices 3, 4 et 5 |
| Trouver une force maximale | $F = p \times S$, avec $p$ la pression admissible | Exercice 6 |
| Calculer la force de l'air sur un piston | $F = p \times S$, avec $p$ en MPa et $S$ en mm² | Exercice 5 |
| Répartir un poids sur des appuis inégaux | noter $x$ la plus petite force, écrire que la somme des forces vaut le poids | Exercice 7 |
| Convertir | 1 bar = 100 000 Pa ; 1 MPa = 10 bar | Les unités de pression |

# Ressources et liens

## Sources du cours

- [Manon Leconte, *Description d'un fluide au repos*, École normale supérieure de Lyon, 2020](https://perso.ens-lyon.fr/manon.leconte/pedago/fichiers/LP/description_fluide_repos.pdf) : preuves « Surface divisée par k, pression multipliée par k » et « De p = F / S aux deux autres écritures ».

## Vidéos et liens

- [Vidéos : la pression, force pressante et surface, collège (YouTube)](https://www.youtube.com/results?search_query=pression+force+pressante+surface+coll%C3%A8ge)
- [Vidéos : convertir les unités de pression, pascal, bar (YouTube)](https://www.youtube.com/results?search_query=unit%C3%A9s+de+pression+pascal+bar+conversion)
- [Vidéos : pourquoi un clou s'enfonce, la pression expliquée (YouTube)](https://www.youtube.com/results?search_query=pression+clou+surface+exp%C3%A9rience)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
