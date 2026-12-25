---
id: Timmy-PHY-3EM-ELC-005
titre: Circuits électriques : loi d'Ohm, puissance et sécurité
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, physique-chimie, électricité, circuit, loi d'Ohm, U = R I, puissance, P = U I, watt, sécurité]
ordre: 5
resume: Une ampoule grille dans la cuisine, et le four continue de marcher. Dans certaines guirlandes, une seule ampoule grillée éteint tout. D'où vient la différence ? Ce cours explique comment le courant se partage, comment le calculer, et pourquoi une multiprise trop chargée ou une rallonge enroulée peut mettre le feu.
---

> **Fil rouge 1 (proportionnalité) et 2 (grandeurs et mesures)** · **Vient de** : [énergie, formes et transferts](04-energie-formes-transferts.md) · **Sert à** : [ondes et signaux](06-ondes-signaux-lumiere.md), [la chaîne d'énergie](../technologie-3eme/02-chaine-energie.md), [la chaîne d'information](../technologie-3eme/03-chaine-information.md)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · l'énergie et ses conversions : circuit électrique, générateur, récepteur, tension, intensité, loi d'Ohm, puissance, énergie, risques et sécurité

**À la fin de ce cours, vous saurez :**

- distinguer un circuit en série et un circuit en dérivation (exercice 1) ;
- utiliser la loi d'Ohm (exercices 2 et 4) ;
- calculer une intensité ou une tension manquante (exercice 3) ;
- vérifier qu'une multiprise n'est pas surchargée (exercice 5) ;
- choisir une résistance ou une rallonge (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

> **À retenir** · Au collège, on expérimente avec des **piles**, jamais avec une prise. La tension du secteur, 230 V, peut tuer.

# Ce que la notion représente

## Une boucle, sinon rien

Une lampe brille si le courant peut faire le tour complet : de la pile à la lampe, puis de la lampe à la pile. Si la boucle est coupée quelque part, tout s'arrête. Un interrupteur sert à ouvrir et à fermer cette boucle.

La pile est le **générateur** : elle fournit l'énergie. La lampe est un **récepteur** : elle la convertit.

![Un circuit fermé : une pile, un interrupteur et une lampe reliés en boucle, avec une flèche pour le sens du courant](img/courant-boucle.svg)

**Sur le schéma.**

- **Traits.** Les fils, dessinés droits.
- **Cercle avec une croix.** La lampe.
- **Interprétation.** Le courant sort par la borne + de la pile et revient par la borne −.

::: facile
Le courant fait une boucle.
On coupe la boucle : tout s'éteint.
La pile donne l'énergie, la lampe la reçoit.
:::

## Intensité et tension

Imaginons des skieurs sur une piste. Le nombre de skieurs qui passent chaque seconde ressemble à l'**intensité** du courant, en ampères (A). Le télésiège, qui les remonte, joue le rôle de la pile. La hauteur entre le haut et le bas de la piste ressemble à la **tension**, en volts (V).

- L'intensité se mesure avec un **ampèremètre**, placé **dans** la boucle, en série.
- La tension se mesure avec un **voltmètre**, branché **aux deux bornes** de l'appareil, en dérivation.

::: facile
L'intensité : combien il en passe.
La tension : la hauteur de la pente.
L'ampèremètre se met dans la boucle.
Le voltmètre se met sur les 2 bornes.
:::

## En série ou en dérivation ?

**En série**, les lampes sont sur la même boucle, l'une après l'autre. Si l'une grille, la boucle est coupée : toutes s'éteignent.

**En dérivation**, chaque lampe a sa propre boucle avec la pile. Si l'une grille, les autres continuent. Les prises d'une maison sont branchées ainsi.

![À gauche, deux lampes sur la même boucle ; à droite, deux lampes sur deux branches séparées](img/courant-montages.svg)

**Sur le schéma.**

- **À gauche, en série.** Un seul chemin.
- **À droite, en dérivation.** Le courant se partage entre deux chemins.
- **Interprétation.** On suit le trajet du doigt : s'il faut choisir entre deux chemins, c'est une dérivation.

::: facile
En série : 1 seul chemin.
En dérivation : plusieurs chemins.
La maison est en dérivation.
Ainsi, 1 lampe grillée laisse les autres allumées.
:::

# Les formules

## Partager le courant et la tension

| | En série | En dérivation |
|---|---|---|
| Intensité | la **même** partout | elle se **partage** : $I = I_1 + I_2$ |
| Tension | elle se **partage** : $U = U_1 + U_2$ | la **même** pour chaque branche |

## La loi d'Ohm

Certains composants, les **résistances**, freinent le courant. Pour elles, la tension est proportionnelle à l'intensité :

$$U = R \times I$$

$R$ est la valeur de la résistance, en ohms (Ω). $U$ est en volts et $I$ en **ampères**.

![Deux courbes : pour une résistance, les points sont alignés avec l'origine ; pour une lampe, la courbe se redresse](img/courant-ohm.svg)

**Sur le graphique.**

- **Droite bleue.** Une résistance de 50 Ω : tension et intensité sont proportionnelles.
- **Courbe orange.** Une lampe : en chauffant, elle freine de plus en plus.
- **Interprétation.** La loi d'Ohm ne marche que pour la droite. On ne l'applique pas à une lampe.

## La puissance

La puissance reçue par un appareil est :

$$P = U \times I$$

**Ce que cela représente.**

- **Données.** Un grille-pain branché sur 230 V, traversé par 4 A.
- **Résultat.** $P = 230 \times 4 = 920$ W.
- **Interprétation.** Plus un appareil est puissant, plus le courant est fort dans les fils. Et plus les fils chauffent.

::: demonstration En dérivation, les puissances s'ajoutent

**Données.** Deux appareils sont branchés en dérivation sous la même tension $U$. Ils sont traversés par $I_1$ et $I_2$. Le générateur débite l'intensité $I$.

**On cherche.** La puissance totale $P$ fournie par le générateur.

**Raisonnement.** Démonstration directe : on part de la puissance totale et l'on remplace $I$.

**Étape 1, écrire.** $P = U \times I$.

**Étape 2, remplacer.** Le courant se partage : $I = I_1 + I_2$, donc

$$P = U \times (I_1 + I_2)$$

**Étape 3, développer.** $P = U \times I_1 + U \times I_2$. On reconnaît $P_1$ et $P_2$.

**Conclusion.** $P = P_1 + P_2$, en watts. Chaque appareil que l'on ajoute sur une multiprise augmente donc la puissance totale.

**Source.** [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, Université catholique de Louvain, 2023-2024, page 22](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf) : le partage du courant entre les branches.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Énergie et puissance<br/>chapitre 4"] --> C["Circuits électriques<br/>ce cours"]
    P["Proportionnalité<br/>mathématiques"] --> C
    C --> O["Ondes et signaux<br/>chapitre 6"]
    C --> T["Chaîne d'énergie<br/>technologie, chapitre 2"]
```

- **Avant.** Le [chapitre 4](04-energie-formes-transferts.md) a relié énergie, puissance et durée. Ici, on trouve la puissance à partir de la tension et de l'intensité.
- **Après.** Les capteurs de la [chaîne d'information](../technologie-3eme/03-chaine-information.md) envoient une tension que l'on sait maintenant lire.

# Exemple travaillé

**La situation.** Une pile de 9 V alimente deux résistances en dérivation : 90 Ω et 45 Ω. Quel courant la pile fournit-elle ? Quelle puissance ?

**Étape 1, reconnaître le montage.** En dérivation, chaque résistance reçoit **9 V**.

**Étape 2, la loi d'Ohm dans chaque branche.**

$$I_1 = \frac{9}{90} = 0{,}1 \text{ A}$$

$I_2 = 9 \div 45 = 0{,}2$ A.

**Étape 3, additionner.** $I = 0{,}1 + 0{,}2 = 0{,}3$ A.

**Étape 4, la puissance.** $P = 9 \times 0{,}3 = 2{,}7$ W.

**Étape 5, vérifier.** $9 \times 0{,}1 + 9 \times 0{,}2 = 0{,}9 + 1{,}8 = 2{,}7$ W : les puissances s'ajoutent bien. La plus petite résistance laisse passer le plus de courant.

```python run
voltage = 9
total = 0
for resistance in (90, 45):
    current = voltage / resistance
    total = total + current
    print(resistance, "ohms :", f"{current:.1f} A".replace(".", ","))
print("total    :", f"{total:.1f} A".replace(".", ","))
print("puissance :", f"{voltage * total:.1f} W".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : garder des milliampères.
>
> **Copie fautive.** « $U = 100 \times 20 = 2\,000$ V. »
>
> **Diagnostic.** 20 est en milliampères. Deux mille volts avec une petite pile, c'est impossible.
>
> **Correction.** 20 mA = 0,02 A, donc $U = 100 \times 0{,}02 = 2$ V.

> **Piège n°2** : croire que le courant s'use.
>
> **Copie fautive.** « Après la première lampe, il reste moins de courant. »
>
> **Diagnostic.** En série, tout ce qui entre dans la lampe en ressort.
>
> **Correction.** L'intensité est la **même** partout. C'est l'énergie qui est convertie.

> **Piège n°3** : brancher l'ampèremètre comme un voltmètre.
>
> **Copie fautive.** L'ampèremètre est relié directement aux deux bornes de la pile.
>
> **Diagnostic.** Il laisse passer presque tout : c'est un court-circuit.
>
> **Correction.** L'ampèremètre se place **dans** la boucle, à la suite des autres appareils.

> **Piège n°4** : appliquer la loi d'Ohm à une lampe.
>
> **Copie fautive.** « La lampe laisse passer 0,1 A sous 3 V, donc 0,2 A sous 6 V. »
>
> **Diagnostic.** Le filament chauffe et freine davantage.
>
> **Correction.** Pour une lampe, on **mesure**. La loi d'Ohm est réservée aux résistances.

> **Piège n°5** : penser qu'un appareil éteint n'est pas dangereux.
>
> **Copie fautive.** « La lampe est éteinte, je peux changer l'ampoule. »
>
> **Diagnostic.** Un fil peut rester relié au secteur, même quand l'interrupteur est ouvert.
>
> **Correction.** On coupe au **disjoncteur** avant de toucher.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui s'éteint ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque situation, dites si le montage est en série ou en dérivation.

1. Une guirlande dont toutes les ampoules s'éteignent quand on en retire une.
2. Les lampes de deux pièces d'une maison.
3. Un interrupteur et la lampe qu'il commande.
4. Le phare avant et le feu arrière d'un vélo : quand l'un grille, l'autre continue.

**Solution**

1. **Série.**
2. **Dérivation.**
3. **Série** : l'interrupteur doit pouvoir couper la boucle.
4. **Dérivation.**

## Exercice 2 — Trois calculs

**Difficulté : 2/5**

**Énoncé.**

1. Une résistance de 100 Ω reçoit 12 V. Quelle intensité la traverse ?
2. Une résistance de 100 Ω est traversée par 200 mA. Quelle est la tension ?
3. Sous 9 V, une résistance laisse passer 0,3 A. Quelle est sa valeur ?

**Solution**

1. $I = 12 \div 100 = 0{,}12$ A, soit 120 mA.
2. 200 mA = 0,2 A. $U = 100 \times 0{,}2 = 20$ V.
3. $R = 9 \div 0{,}3 = 30$ Ω.

## Exercice 3 — La mesure manquante

**Difficulté : 2/5**

**Énoncé.**

1. Une pile de 9 V alimente deux lampes en série. La première a 5,5 V à ses bornes. Et la seconde ?
2. L'ampèremètre indique 0,25 A avant la première lampe. Qu'indique-t-il après la seconde ?
3. Une pile alimente deux lampes en dérivation. Elle débite 0,5 A, et la première branche reçoit 0,2 A. Et la seconde ?

**Solution**

1. En série, la tension se partage : $9 - 5{,}5 = 3{,}5$ V.
2. **0,25 A** : en série, l'intensité est la même partout.
3. En dérivation, l'intensité se partage : $0{,}5 - 0{,}2 = 0{,}3$ A.

## Exercice 4 — Mesurer une résistance

**Difficulté : 3/5**

**Énoncé.** On fait varier la tension aux bornes d'un composant.

| Tension (V) | 0 | 1,5 | 3 | 4,5 | 6 |
|---|---|---|---|---|---|
| Intensité (mA) | 0 | 30 | 60 | 90 | 120 |

1. L'intensité est-elle proportionnelle à la tension ?
2. S'agit-il d'une résistance ou d'une lampe ? Calculez $R$.
3. Quelle intensité prévoit-on sous 9 V ?
4. Le composant porte l'inscription « 1 W maximum ». Peut-on l'alimenter en 9 V ?

**Solution**

1. **Oui** : on gagne 30 mA chaque fois que l'on ajoute 1,5 V, en partant de 0.
2. Une **résistance**. $R = 6 \div 0{,}12 = 50$ Ω.
3. $9 \div 50 = 0{,}18$ A, soit 180 mA.
4. $P = 9 \times 0{,}18 = 1{,}62$ W : **non**, elle brûlerait.

## Exercice 5 — La multiprise

**Difficulté : 3/5**

**Énoncé.** Une multiprise supporte au plus 16 A, sous 230 V. On y branche une bouilloire de 2 000 W, un radiateur de 1 500 W et un four à micro-ondes de 1 000 W.

1. Quelle puissance maximale la multiprise supporte-t-elle ?
2. Quelle est la puissance totale des appareils ?
3. Quelle intensité la traverse si tout marche ensemble ?
4. Que se passe-t-il ? Que conseillez-vous ?
5. Un chargeur de téléphone de 10 W pose-t-il le même problème ?

**Solution**

1. $230 \times 16 = 3\,680$ W.
2. $2\,000 + 1\,500 + 1\,000 = 4\,500$ W.
3. $4\,500 \div 230 \approx 19{,}6$ A.
4. On dépasse 16 A : les fils chauffent, le plastique peut fondre, puis prendre feu. On branche le radiateur **seul**, sur une prise du mur.
5. **Non** : $10 \div 230 \approx 0{,}04$ A. Il en faudrait des centaines.

![Puissance totale sur la multiprise : bouilloire 2 000 watts, radiateur 1 500, micro-ondes 1 000 ; la limite est de 3 680 watts](img/courant-multiprise.svg)

**Sur le graphique.**

- **Morceaux de la barre.** Les appareils s'ajoutent.
- **Trait rouge.** La limite de la multiprise.
- **Interprétation.** Deux appareils passent, le troisième fait dépasser la limite.

## Exercice 6 — Protéger une DEL

**Difficulté : 4/5**

**Énoncé.** Une DEL est une petite lampe très économe. Celle-ci fonctionne sous 2 V, et ne supporte pas plus de 20 mA. On l'alimente avec une pile de 4,5 V. On ajoute une résistance en série.

1. Quelle tension la résistance doit-elle prendre ?
2. Quelle valeur faut-il pour obtenir exactement 20 mA ?
3. On dispose de 100, 150 et 220 Ω. Laquelle choisir pour protéger la DEL, tout en éclairant le mieux possible ?
4. La pile peut fournir 1 000 mAh, c'est-à-dire 1 000 mA pendant 1 heure. Combien de temps la DEL éclaire-t-elle ?

**Solution**

1. En série, la tension se partage : $4{,}5 - 2 = 2{,}5$ V.
2. $R = 2{,}5 \div 0{,}02 = 125$ Ω.
3. Avec 100 Ω : $2{,}5 \div 100 = 0{,}025$ A, soit 25 mA : trop. Avec 150 Ω : environ **16,7 mA**, c'est bon. Avec 220 Ω : 11,4 mA, elle éclaire moins. On choisit **150 Ω**.
4. $1\,000 \div 16{,}7 \approx 60$ heures.

## Exercice 7 — Choisir une rallonge (exercice pivot : sécurité)

**Difficulté : 5/5**

**Rappel.** L'énergie est la puissance multipliée par la durée, avec des watts et des secondes. Voir [énergie, formes et transferts](04-energie-formes-transferts.md).

**Énoncé.** On veut brancher un radiateur au bout d'une rallonge de 20 m. Il est traversé par 10 A. Les fils d'une rallonge ont eux-mêmes une petite résistance :

| Rallonge | Résistance des fils | Prix |
|---|---|---|
| A, fils fins | 0,9 Ω | 12 € |
| B, fils épais | 0,45 Ω | 25 € |

On demande que la rallonge prenne moins de 3 % des 230 V de la prise.

1. Quelle tension chaque rallonge prend-elle ? Laquelle convient ?
2. Quelle puissance chaque rallonge transforme-t-elle en chaleur ?
3. Combien de joules la rallonge A dégage-t-elle en une heure ? Comparez à l'exemple de la bouilloire : 360 000 J font bouillir un litre d'eau.
4. Pourquoi faut-il toujours **dérouler** entièrement une rallonge ?
5. On double l'intensité. Par combien la chaleur est-elle multipliée ?

**Solution**

1. Les fils sont en série avec le radiateur. **A :** $0{,}9 \times 10 = 9$ V. **B :** $0{,}45 \times 10 = 4{,}5$ V. La limite est $230 \times 0{,}03 = 6{,}9$ V : seule **B** convient.

2. **A :** $9 \times 10 = 90$ W. **B :** $4{,}5 \times 10 = 45$ W.

3. $90 \times 3\,600 = 324\,000$ J : presque de quoi faire bouillir un litre d'eau, chaque heure.

4. Déroulée sur 20 m, la chaleur se perd dans l'air. Enroulée, elle s'accumule au milieu : la gaine fond, et le feu peut prendre.

5. La tension prise par les fils double, et l'intensité aussi : la puissance est multipliée par **quatre**.

```python run
for name, resistance in (("A", 0.9), ("B", 0.45)):
    for current in (4, 10, 16):
        lost = resistance * current
        heat = lost * current
        text = f"{name}, {current} A : perd {lost:.1f} V, chauffe {heat:.0f} W"
        print(text.replace(".", ","))
```

**La leçon.** Un fil n'est jamais parfait. Plus le courant est fort, plus il faut un fil épais, court et bien aéré.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Comment branche-t-on un voltmètre ?
2. Une résistance de 200 Ω est traversée par 0,05 A. Quelle est la tension ?
3. Dans un circuit en dérivation, que vaut la tension de chaque branche ?
4. Un sèche-cheveux de 1 840 W est branché sur 230 V. Quelle intensité le traverse ?
5. Cette question vient du chapitre 4. Un objet roule deux fois plus vite. Par combien son énergie cinétique est-elle multipliée ?

**Solution**

1. **En dérivation**, sur les deux bornes de l'appareil. À revoir : [Intensité et tension](#intensite-et-tension).
2. **10 V**, car $200 \times 0{,}05 = 10$. À revoir : [La loi d'Ohm](#la-loi-d-ohm).
3. **La même que celle du générateur.** À revoir : [Partager le courant et la tension](#partager-le-courant-et-la-tension).
4. **8 A**, car $1\,840 \div 230 = 8$. À revoir : [La puissance](#la-puissance).
5. **Par quatre.** À revoir : [énergie, formes et transferts](04-energie-formes-transferts.md).

## L'essentiel

- Le courant circule dans une boucle fermée.
- En série, l'intensité est la même partout. En dérivation, c'est la tension.
- Pour une résistance, la tension est proportionnelle à l'intensité :
  - $\boldsymbol{U = R \times I}$
- La puissance relie la tension et l'intensité :
  - $\boldsymbol{P = U \times I}$
- Sur une multiprise, les puissances s'ajoutent : on compare toujours à la limite.
- Image mentale : des skieurs. Le télésiège les remonte, la pente les fait descendre, et personne ne disparaît en route.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Reconnaître le montage | un seul chemin, ou plusieurs ? | Exercice 1 |
| Appliquer la loi d'Ohm | intensité en ampères | Exercice 2 |
| Trouver une valeur manquante | soustraire | Exercice 3 |
| Contrôler une multiprise | somme des puissances ÷ 230 | Exercice 5 |
| Protéger une DEL | (tension pile − tension DEL) ÷ intensité | Exercice 6 |
| Choisir une rallonge | tension perdue, puis chaleur | Exercice 7 |

# Ressources et liens

## Sources du cours

- [L. Francis, *Circuits en courant continu et circuits RC*, cours LEPL1201, Université catholique de Louvain, 2023-2024](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours12-circuits.pdf) : lois des circuits et loi d'Ohm.
- [Ministère de l'Éducation nationale, *L'énergie et ses conversions*, ressource de physique-chimie du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4phchenergiemotond591909pdf-78144.pdf) : énergie et puissance électriques.

## Vidéos et liens

- [Vidéo — Paul Olivier : la loi d'Ohm](https://youtu.be/R6WpdF0BO60)
- [Vidéo — Paul Olivier : circuit électrique, intensité et tension](https://youtu.be/ty8KU1BSG6A)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
