---
id: Timmy-TEC-3EM-MESS-001
titre: Matériaux et essais mécaniques — traction, dureté, masse volumique
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, matériaux, essai de traction, contrainte, module de Young, dureté Brinell, masse volumique]
ordre: 5
resume: Pourquoi une casserole est-elle en métal, et son manche en plastique ? Pourquoi un vélo de course n'est-il pas en plomb ? Ce cours apprend à poser les bonnes questions à un matériau, à le tester honnêtement, à lire les résultats, et à choisir. Le plus léger au kilo ne donne pas toujours la pièce la plus légère.
---

> **Fil rouge 2 (grandeurs et mesures)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [le projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · matériaux et procédés : caractéristiques des matériaux, choix d'un matériau, tenue mécanique

> **Au-delà du programme** · Le calcul d'une contrainte et la courbe de traction préparent le lycée. Le programme de 3e cite la flexion, la torsion et les conductibilités électrique et thermique.

**À la fin de ce cours, vous saurez :**

- choisir la propriété qui compte pour un objet (exercice 1) ;
- reconnaître comment une pièce est sollicitée (exercice 2) ;
- lire un essai et repérer un matériau (exercices 3 à 5) ;
- calculer la section d'une pièce avec une sécurité (exercice 6) ;
- choisir un matériau avec plusieurs critères (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les questions à poser

Une casserole est en métal, car le métal conduit bien la chaleur. Son manche est en plastique, car le plastique la conduit mal. Le même objet demande deux matériaux, parce qu'il pose deux questions différentes.

| Question | Propriété |
|---|---|
| Laisse-t-il passer la chaleur ? | conductibilité thermique |
| Laisse-t-il passer l'électricité ? | conductibilité électrique |
| Est-il lourd pour sa taille ? | masse volumique |
| Quelle force faut-il pour le casser ? | résistance |
| Se laisse-t-il rayer ? | dureté |
| Peut-on le recycler ? | recyclabilité |

::: facile
Le métal chauffe vite : c'est bien pour le fond.
Le plastique chauffe lentement : c'est bien pour le manche.
On choisit selon l'usage.
:::

## Résistant, rigide, dur : trois mots différents

- **Résistant** : il faut une grande force pour le casser.
- **Rigide** : il se déforme peu.
- **Dur** : il se laisse mal rayer ou marquer.

Une corde de nylon est résistante, mais pas rigide. Le verre est rigide et dur, mais il casse au moindre choc : on dit qu'il est **fragile**. L'acier s'étire avant de casser : il est **ductile**, et il prévient avant l'accident.

::: facile
La corde est solide et souple.
Le verre est dur, mais il casse d'un coup.
L'acier plie d'abord : il prévient.
:::

## Tirer, pousser, plier, tordre, couper

Une même barre peut résister quand on tire dessus, et céder quand on la plie. Il faut donc savoir **comment** la pièce travaille.

![Cinq dessins : une barre que l'on tire, que l'on écrase, que l'on plie, que l'on tord, que l'on coupe](img/materiau-efforts.svg)

**Sur le schéma.**

- **Traction et compression.** La force suit la longueur de la barre.
- **Flexion et torsion.** La barre se courbe, ou se vrille.
- **Interprétation.** Essayez avec une craie : elle résiste bien quand on l'écrase, et casse aussitôt quand on la plie.

::: facile
On tire : traction.
On écrase : compression.
On plie : flexion.
On tord : torsion.
On coupe : cisaillement.
:::

## Un essai honnête

Pour comparer deux coureurs, on les fait partir de la même ligne. Pour comparer deux matériaux, on prend des échantillons de **même forme**, et l'on ne change qu'une chose à la fois. L'échantillon s'appelle une **éprouvette**.

::: facile
Même longueur, même épaisseur.
On change 1 seule chose : le matériau.
Ainsi, la comparaison est juste.
:::

# Les formules

## La contrainte

Une grosse barre résiste mieux qu'une fine, même si elles sont en même matériau. Pour comparer les **matériaux**, et non les pièces, on divise la force $F$ par la surface coupée $S$. C'est la **contrainte**, notée $\sigma$ (« sigma ») :

$$\sigma = \frac{F}{S}$$

Avec des newtons et des millimètres carrés, le résultat est en **mégapascals** (MPa). La plus grande contrainte supportée avant la rupture se note $R_m$ : c'est la **résistance à la traction**.

::: demonstration Un newton par millimètre carré vaut un mégapascal

**Données.** Un pascal est une force de 1 newton répartie sur 1 mètre carré. Un mégapascal vaut un million de pascals.

**On cherche.** La valeur en pascals de 1 newton sur 1 millimètre carré.

**Raisonnement.** Démonstration directe : on compte les millimètres carrés d'un mètre carré.

**Étape 1, compter.** Un mètre fait 1 000 mm. Un mètre carré contient $1\,000 \times 1\,000 = 1\,000\,000$ mm².

**Étape 2, répartir.** Si chaque millimètre carré reçoit 1 newton, le mètre carré en reçoit 1 000 000.

**Étape 3, conclure.** Un million de newtons sur 1 m² font un million de pascals.

**Conclusion.** 1 N/mm² = 1 MPa. On divise donc des newtons par des mm², et l'on obtient directement des MPa.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : le pascal est un newton par mètre carré, méga veut dire un million.

:::

## L'allongement à la rupture

On mesure de combien l'éprouvette s'est allongée, puis on divise par sa longueur de départ :

$$A = \frac{\text{allongement}}{\text{longueur de départ}} \times 100$$

Le résultat est un pourcentage. Un grand $A$ annonce un matériau ductile, un $A$ proche de 0 un matériau fragile.

## La masse volumique

C'est la masse de 1 cm³ de matière :

$$\rho = \frac{m}{V}$$

La lettre $\rho$ se lit « rô ». Voici quelques valeurs arrondies :

| Matériau | Masse volumique (g/cm³) | Résistance $R_m$ (MPa) | Conduit l'électricité ? |
|---|---|---|---|
| acier | 7,85 | 400 à 800 | oui |
| aluminium (alliage) | 2,7 | 200 à 350 | oui |
| PVC (un plastique) | 1,4 | 50 | non |

Ces valeurs changent d'une nuance à l'autre. Pour un vrai projet, on lit la fiche du fournisseur.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Masse volumique<br/>physique-chimie"] --> M["Matériaux et essais<br/>ce cours"]
    E["Forces et puissance<br/>chapitre 2"] --> M
    M --> T["Projet technique<br/>chapitre 10"]
```

- **Avant.** Le [chapitre 2](02-chaine-energie.md) a calculé des forces : la pièce doit les supporter.
- **Après.** Au [chapitre 10](10-projet-technique-cdcf-maquettage.md), le choix du matériau devient une ligne du cahier des charges. Au lycée et après, on étudie en détail [contrainte et déformation](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md).

# Exemple travaillé

**La situation.** On tire sur une éprouvette d'acier. Sa section est de 20 mm², et sa partie utile mesure 50 mm. La force monte jusqu'à 12 600 N, puis l'éprouvette casse. Elle s'est allongée de 6,5 mm. On veut utiliser cet acier pour une barre d'attelage qui tire 3 000 N.

**Étape 1, la résistance.**

$$R_m = \frac{12\,600}{20} = 630 \text{ MPa}$$

**Étape 2, l'allongement.** $6{,}5 \div 50 \times 100 = 13$ %. L'acier s'étire nettement avant de casser : il est ductile.

![Courbe de l'essai : la contrainte monte très vite jusqu'à 400 mégapascals, puis lentement jusqu'à 630, et l'éprouvette casse à 13 pour cent](img/materiau-traction.svg)

**Sur le graphique.**

- **Début presque vertical.** L'acier s'allonge très peu. Si l'on relâche, il reprend sa longueur.
- **Suite de la courbe.** Il s'étire pour de bon : la déformation reste.
- **Interprétation.** Une pièce doit travailler dans la première partie, loin du sommet.

**Étape 3, prévoir une sécurité.** On veut une barre cinq fois plus solide que nécessaire, à cause des secousses. La contrainte autorisée est donc $630 \div 5 = 126$ MPa.

**Étape 4, trouver la section.** $S = 3\,000 \div 126 \approx 23{,}8$ mm².

**Étape 5, conclure.** Une barre de 6 mm sur 4 mm, soit 24 mm², suffirait. On choisira plutôt une taille courante du commerce, un peu plus grande.

```python run
strength = 12600 / 20
stretch = 6.5 / 50 * 100
allowed = strength / 5
print("résistance        :", round(strength), "MPa")
print("allongement       :", round(stretch), "%")
print("contrainte permise :", round(allowed), "MPa")
print("section           :", str(round(3000 / allowed, 1)).replace(".", ","), "mm²")
```

# Pièges classiques

> **Piège classique** : confondre la pièce et le matériau.
>
> **Copie fautive.** « Le câble d'acier a cassé à 1 000 N, la poutre en bois à 5 000 N : le bois est plus résistant. »
>
> **Diagnostic.** La poutre est beaucoup plus grosse que le câble.
>
> **Correction.** On compare des **contraintes** : la force divisée par la surface.

> **Piège n°2** : confondre dur et résistant.
>
> **Copie fautive.** « Le verre est dur, donc il ne casse pas. »
>
> **Diagnostic.** Dur veut dire difficile à rayer.
>
> **Correction.** Le verre est dur **et** fragile.

> **Piège n°3** : mélanger millimètres carrés et mètres carrés.
>
> **Copie fautive.** « $12\,600 \div 20 = 630$ pascals. »
>
> **Diagnostic.** La section est en mm², donc le résultat est en MPa.
>
> **Correction.** 630 **mégapascals**, un million de fois plus.

> **Piège n°4** : calculer sans sécurité.
>
> **Copie fautive.** « La barre casse à 3 000 N, je tire 3 000 N, c'est bon. »
>
> **Diagnostic.** Une secousse, une rayure ou un peu de rouille suffisent pour la casser.
>
> **Correction.** On divise la résistance par un coefficient de sécurité, avant tout calcul.

> **Piège n°5** : croire que le matériau le plus léger donne la pièce la plus légère.
>
> **Copie fautive.** « Le PVC est plus léger que l'acier, donc la pièce en PVC sera plus légère. »
>
> **Diagnostic.** Il est aussi bien moins résistant : il en faut beaucoup plus.
>
> **Correction.** On calcule la section, **puis** la masse. C'est l'exercice 7.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La propriété qui compte

**Difficulté : 1/5**

**Énoncé.** Pour chaque objet, quelle propriété compte le plus ?

1. le manche d'une poêle ;
2. le cœur d'un câble électrique ;
3. la gaine autour de ce câble ;
4. la pointe d'un foret ;
5. l'aile d'un avion.

**Solution**

1. Il doit **mal conduire la chaleur**.
2. Il doit **bien conduire l'électricité** : on prend du cuivre.
3. Elle doit **ne pas conduire l'électricité**, et rester souple.
4. Elle doit être **dure**, plus que le matériau percé.
5. Elle doit être **légère et résistante** à la fois.

## Exercice 2 — Comment la pièce travaille-t-elle ?

**Difficulté : 2/5**

**Énoncé.** Associez chaque objet à une sollicitation : traction, compression, flexion, torsion, cisaillement.

1. le câble d'une grue ;
2. le pied d'une table ;
3. une étagère chargée de livres ;
4. la tige d'un tournevis ;
5. une feuille entre les lames de ciseaux.

**Solution**

1. **Traction** : la charge tire.
2. **Compression** : la table appuie.
3. **Flexion** : la planche se courbe.
4. **Torsion** : on tourne le manche, la vis résiste.
5. **Cisaillement** : deux lames glissent l'une contre l'autre.

## Exercice 3 — Deux essais de traction

**Difficulté : 2/5**

**Énoncé.** On teste deux métaux avec la même éprouvette : 25 mm² de section, 80 mm de long.

| Métal | Force à la rupture | Allongement |
|---|---|---|
| X | 10 000 N | 12 mm |
| Y | 12 500 N | 1,6 mm |

1. Calculez la résistance de chacun.
2. Calculez l'allongement en pourcentage.
3. Lequel choisir pour un crochet de levage ?

**Solution**

1. **X :** $10\,000 \div 25 = 400$ MPa. **Y :** $12\,500 \div 25 = 500$ MPa.
2. **X :** $12 \div 80 = 15$ %. **Y :** $1{,}6 \div 80 = 2$ %.
3. **X**, bien qu'il soit moins résistant. S'il est trop chargé, il s'ouvre lentement, et on le voit. Y casserait d'un coup, sans prévenir.

## Exercice 4 — Quel est ce métal ?

**Difficulté : 3/5**

**Énoncé.** Deux petites pièces grises ont le même volume : 3 cm³. La première pèse 23,55 g, la seconde 8,1 g.

1. Calculez leurs masses volumiques. De quels métaux s'agit-il sans doute ?
2. Comment mesurer le volume d'une pièce de forme compliquée ?
3. Un capot demande 400 cm³ de métal. Combien pèse-t-il dans chaque métal ?
4. Donnez un essai simple qui permet aussi de les distinguer.

**Solution**

1. $23{,}55 \div 3 = 7{,}85$ g/cm³ : **acier**. $8{,}1 \div 3 = 2{,}7$ g/cm³ : **aluminium**.
2. On la plonge dans une éprouvette graduée remplie d'eau : l'eau monte d'autant.
3. Acier : $400 \times 7{,}85 = 3\,140$ g. Aluminium : $400 \times 2{,}7 = 1\,080$ g, presque **trois fois moins**.
4. **Un aimant** : il attire la plupart des aciers, jamais l'aluminium.

## Exercice 5 — La règle qui plie

**Difficulté : 3/5**

**Énoncé.** Une règle est posée sur deux appuis. On accroche des masses au milieu, et l'on mesure de combien elle descend.

| Force (N) | 1 | 2 | 3 | 4 | 8 |
|---|---|---|---|---|---|
| Descente (mm) | 2 | 4 | 6 | 8 | 23 |

1. Les quatre premières mesures sont-elles proportionnelles ? Quelle descente attend-on pour 5 N ?
2. Quelle descente attendait-on pour 8 N ? Que s'est-il passé ?
3. On retire tout. La règle reprend-elle sa forme ?
4. Un camarade teste une règle en métal, mais deux fois plus épaisse, et conclut : « le métal est plus rigide ». Que lui répondre ?

**Solution**

1. **Oui** : 2 mm par newton. Pour 5 N, on attend **10 mm**.
2. On attendait 16 mm, on mesure 23. La règle a dépassé sa limite : elle s'est déformée pour de bon, ou commence à se fendre.
3. **Pas tout à fait** : elle reste un peu courbée.
4. Il a changé **deux choses** à la fois, le matériau et l'épaisseur. On ne sait pas laquelle explique le résultat. Il faut recommencer avec la même épaisseur.

![Descente de la règle selon la force : quatre points alignés, puis un cinquième bien au-dessus de la droite](img/materiau-flexion.svg)

**Sur le graphique.**

- **Droite bleue.** La proportionnalité : 2 mm par newton.
- **Point rouge.** La mesure à 8 N sort de la droite.
- **Interprétation.** Quand les points quittent la droite, la pièce est en danger.

## Exercice 6 — Suspendre un lustre

**Difficulté : 4/5**

**Énoncé.** Une tige suspend un lustre de 40 kg. On prend 9,8 N par kilogramme. Comme des personnes passent dessous, on veut une sécurité de 10.

- **Acier :** 400 MPa, 7,85 g/cm³.
- **Nylon :** 60 MPa, 1,15 g/cm³.

1. Quel est le poids du lustre ?
2. Quelle contrainte est permise dans chaque matériau ?
3. Quelle section faut-il ?
4. Combien pèse une tige de 1 m dans chaque matériau ?
5. Lequel choisir ?

**Solution**

1. $40 \times 9{,}8 = 392$ N.
2. **Acier :** $400 \div 10 = 40$ MPa. **Nylon :** $60 \div 10 = 6$ MPa.
3. **Acier :** $392 \div 40 = 9{,}8$ mm². **Nylon :** $392 \div 6 \approx 65{,}3$ mm².
4. Une section de 1 mm² sur 1 m fait 1 cm³. **Acier :** $9{,}8 \times 7{,}85 \approx 77$ g. **Nylon :** $65{,}3 \times 1{,}15 \approx 75$ g. C'est presque pareil !
5. **L'acier.** Près des lampes, il fait chaud, et le nylon ramollit. Il s'allonge aussi peu à peu sous une charge permanente.

## Exercice 7 — Le bras du robot (exercice pivot : choix d'un matériau)

**Difficulté : 5/5**

**Rappel.** Un robot plus léger s'arrête plus court et use moins d'énergie. Voir [programmation et robotique](09-programmation-robotique.md).

**Énoncé.** Une tige de 500 mm, dans le bras d'un robot, subit une traction de 12 000 N. On veut une sécurité de 4.

| Matériau | $R_m$ (MPa) | Masse volumique (g/cm³) | Prix (€/kg) | Recyclage |
|---|---|---|---|---|
| acier | 400 | 7,85 | 1,5 | facile |
| aluminium | 270 | 2,7 | 4 | facile |
| PVC | 50 | 1,4 | 2 | possible |
| fibre de carbone | 1 000 | 1,6 | 40 | difficile |

Le cahier des charges demande : moins de 300 g, une section de moins de 400 mm², et une pièce facile à recycler.

1. Calculez la section nécessaire pour chaque matériau.
2. Calculez la masse et le prix de matière de chaque tige.
3. Classez les tiges de la plus légère à la plus lourde. Qu'est-ce qui surprend ?
4. Quel matériau respecte tout le cahier des charges ?
5. Dans quel cas choisirait-on la fibre de carbone ?

**Solution**

1. La contrainte permise est $R_m \div 4$. Pour l'acier : $400 \div 4 = 100$ MPa, donc $S = 12\,000 \div 100 = 120$ mm².

2. Pour l'acier, le volume est $120 \times 500 = 60\,000$ mm³, soit 60 cm³. La masse est $60 \times 7{,}85 = 471$ g. On fait de même pour les autres :

| Matériau | Section (mm²) | Masse (g) | Prix (€) |
|---|---|---|---|
| acier | 120 | 471 | 0,71 |
| aluminium | 178 | 240 | 0,96 |
| PVC | 960 | 672 | 1,34 |
| fibre de carbone | 48 | 38 | 1,54 |

3. Carbone, aluminium, acier, PVC. Le PVC, l'un des plus légers au centimètre cube, donne la tige **la plus lourde** : il en faut huit fois plus que d'acier.

4. **L'aluminium.** L'acier et le PVC sont trop lourds, la fibre de carbone se recycle mal.

5. Quand chaque gramme compte plus que le recyclage et le prix de fabrication : un drone de course ou un satellite. Façonner cette fibre coûte aussi bien plus que la matière seule.

![Masse de la tige : fibre de carbone 38 grammes, aluminium 240, acier 471, PVC 672 ; la limite est de 300 grammes](img/materiau-masses.svg)

**Sur le graphique.**

- **Trait orange.** La limite de 300 g.
- **Barres vertes.** Les deux tiges assez légères.
- **Interprétation.** Pour une pièce tirée, on cherche un matériau à la fois résistant **et** léger, et non l'un des deux seulement.

```python run
materials = {"acier": (400, 7.85, 1.5), "aluminium": (270, 2.7, 4),
             "PVC": (50, 1.4, 2), "carbone": (1000, 1.6, 40)}
for name, (strength, density, price) in materials.items():
    section = 12000 / (strength / 4)          # mm²
    mass = section * 500 / 1000 * density     # g
    cost = f"{mass / 1000 * price:.2f}".replace(".", ",")
    print(f"{name} : {section:.0f} mm², {mass:.0f} g, {cost} €")
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle différence y a-t-il entre dur et résistant ?
2. Une barre de 10 mm² casse à 3 000 N. Quelle est la résistance du matériau ?
3. Une poutre porte un plancher. Quelle sollicitation subit-elle ?
4. Un objet de 50 cm³ pèse 135 g. Quelle est sa masse volumique ?
5. Cette question vient du chapitre 2. Un moteur absorbe 500 W et fournit 400 W. Quel est son rendement ?

**Solution**

1. **Dur** : difficile à rayer. **Résistant** : difficile à casser. À revoir : [Résistant, rigide, dur](#resistant-rigide-dur-trois-mots-differents).
2. **300 MPa**, car $3\,000 \div 10 = 300$. À revoir : [La contrainte](#la-contrainte).
3. **La flexion.** À revoir : [Tirer, pousser, plier](#tirer-pousser-plier-tordre-couper).
4. **2,7 g/cm³** : c'est sans doute de l'aluminium. À revoir : [La masse volumique](#la-masse-volumique).
5. **0,8**, car $400 \div 500 = 0{,}8$. À revoir : [la chaîne d'énergie](02-chaine-energie.md).

## L'essentiel

- On choisit un matériau d'après l'usage : chaleur, électricité, masse, résistance, dureté, recyclage.
- Une pièce peut être tirée, écrasée, pliée, tordue ou cisaillée.
- La contrainte permet de comparer des matériaux, quelle que soit la taille des pièces :
  - $\boldsymbol{\sigma = \dfrac{F}{S}}$
- La masse volumique est la masse de 1 cm³ de matière :
  - $\boldsymbol{\rho = \dfrac{m}{V}}$
- On ne change qu'une chose à la fois dans un essai, et l'on calcule toujours avec une sécurité.
- Image mentale : une casserole. Deux matériaux, deux questions, un seul bon objet.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Choisir une propriété | se demander ce que l'objet doit supporter | Exercice 1 |
| Trouver une résistance | force ÷ section, en N et mm² | Exercice 3 |
| Reconnaître un métal | masse ÷ volume | Exercice 4 |
| Repérer un danger | les points quittent la droite | Exercice 5 |
| Trouver une section | force ÷ (résistance ÷ sécurité) | Exercice 6 |
| Comparer des matériaux | section, puis masse, puis prix | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : propriétés et choix des matériaux.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : le pascal et ses multiples.

## Vidéos et liens

- [Vidéo — CEA : les différentes familles de matériaux](https://youtu.be/VevQyq3kzGQ)
- [Vidéo — Qu'est-ce qu'on fabrique ? : les propriétés mécaniques](https://youtu.be/0jpM9z2ROxU)
- [Vidéo — Sciences et Techno de Monsieur B : quels matériaux choisir ?](https://youtu.be/pQtqo7MGcJY)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
