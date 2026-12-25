---
id: Timmy-MAT-3EM-PPOU-001
titre: Proportionnalité, pourcentages et fonctions linéaires
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, proportionnalité, pourcentages, fonction linéaire, grandeurs SI, vitesse de coupe]
ordre: 1
resume: Un paquet de céréales garde presque le même prix, mais il pèse un peu moins lourd qu'avant. De combien a-t-il vraiment augmenté ? Une remise de 20 % vaut-elle mieux que 20 % de produit gratuit ? Une seule idée suffit pour répondre. On cherche le nombre par lequel il faut multiplier.
---

> **Fil rouge 1 (proportionnalité)** · **Point de départ du fil** · **Sert à** : [équations et calcul littéral](06-equations-calcul-litteral.md), [fonctions affines](07-fonctions-affines.md), [théorème de Thalès](10-theoreme-de-thales.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · propriétés de proportionnalité, pourcentages, grandeurs quotient du SI, fonction linéaire et représentation graphique

**À la fin de ce cours, vous saurez :**

- reconnaître une situation de proportionnalité (exercice 1) ;
- calculer une valeur manquante ou une vitesse (exercices 2 et 5) ;
- appliquer et retrouver un pourcentage (exercice 3) ;
- utiliser une fonction linéaire (exercice 4) ;
- déjouer une étiquette trompeuse ou une échelle (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Toujours le même multiplicateur

Des pommes coûtent 3 € le kilogramme. Pour trouver le prix, on multiplie la masse par 3, quelle que soit la quantité. Le prix est **proportionnel** à la masse, et 3 est le **coefficient de proportionnalité**.

| Masse (kg) | 1 | 2 | 5 |
|---|---|---|---|
| Prix (€) | 3 | 6 | 15 |

Un taxi, lui, demande 4 € au départ, puis 2 € par kilomètre. Pour 1 km, on paie 6 € ; pour 2 km, 8 €. La distance double, mais pas le prix : ce n'est **pas** proportionnel.

![Prix des pommes : une droite qui part de zéro ; prix du taxi : une droite qui part de 4 euros](img/lineaire-taxi.svg)

**Sur le graphique.**

- **Droite bleue.** Les pommes : 0 kg coûte 0 €.
- **Droite orange.** Le taxi : 0 km coûte déjà 4 €.
- **Interprétation.** Une situation est proportionnelle si ses points sont alignés **avec l'origine**.

::: facile
On multiplie toujours par le même nombre.
2 fois plus de pommes : 2 fois plus cher.
Sur le dessin, la droite part de 0.
:::

## Un pourcentage est un multiplicateur

« 15 % » veut dire « 15 pour 100 ». Prendre 15 % d'un nombre, c'est donc le multiplier par 0,15.

Quand un prix **baisse** de 30 %, il en reste 70 %. On passe directement de l'ancien au nouveau prix en multipliant par 0,70. Quand il **augmente** de 5 %, on garde 100 % et on ajoute 5 % : on multiplie par 1,05. Ce nombre s'appelle le **coefficient multiplicateur**.

::: facile
Baisse de 30 % : il reste 70 %.
On multiplie par 0,70.
Hausse de 5 % : on a 105 %.
On multiplie par 1,05.
:::

## Une machine qui multiplie

Imaginons une machine : on y met un nombre, elle le multiplie par 1,5 et rend le résultat. En mathématiques, c'est une **fonction linéaire**. On la note $f(x) = 1{,}5 \times x$.

- Si l'on entre 8, il sort 12 : 12 est l'**image** de 8.
- Pour obtenir 21, il fallait entrer 14 : 14 est l'**antécédent** de 21.

![La droite de la fonction qui multiplie par 1,5 : on monte de 8 vers 12, ou on revient de 21 vers 14](img/lineaire-machine.svg)

**Sur le graphique.**

- **Trajet vert.** On part de 8, on lit l'image, 12.
- **Trajet violet.** On part de 21, on lit l'antécédent, 14.
- **Interprétation.** Dans un sens on multiplie, dans l'autre on divise.

::: facile
La machine multiplie par 1,5.
On entre 8, il sort 12.
Pour revenir en arrière, on divise par 1,5.
:::

# Les formules

## Le coefficient et la valeur manquante

Si la grandeur $y$ est proportionnelle à la grandeur $x$, alors $y = k \times x$, et le coefficient vaut :

$$k = \frac{y}{x}$$

Pour une valeur manquante, trois chemins donnent le même résultat :

- passer par **1** : le prix d'un kilogramme, puis le bon nombre ;
- utiliser le **coefficient** ;
- faire un **produit en croix**.

**Ce que cela représente.**

- **Données.** 4 kg de peinture couvrent 30 m². On veut couvrir 45 m².
- **Résultat.** $4 \div 30 \times 45 = 6$ kg.
- **Interprétation.** 45 est une fois et demie 30, et 6 est une fois et demie 4.

## Les évolutions en pourcentage

| Évolution | On multiplie par |
|---|---|
| hausse de $t$ % | $1 + t \div 100$ |
| baisse de $t$ % | $1 - t \div 100$ |

Pour **deux évolutions de suite**, on multiplie les deux coefficients. Pour **revenir** au prix de départ, on divise par le coefficient.

::: demonstration Augmenter de t %, c'est multiplier une seule fois

**Données.** Un prix $P$ augmente de $t$ %.

**On cherche.** Le nombre qui permet de passer directement de l'ancien prix au nouveau.

**Raisonnement.** Démonstration directe : on écrit la hausse, on l'ajoute, puis on met $P$ en facteur.

**Étape 1, la hausse.** Prendre $t$ % de $P$ donne $P \times t \div 100$.

**Étape 2, le nouveau prix.** On ajoute la hausse au prix de départ :

$$P + P \times \frac{t}{100}$$

**Étape 3, factoriser.** $P$ apparaît deux fois :

$$P \times \left(1 + \frac{t}{100}\right)$$

**Conclusion.** Le nouveau prix, en euros, est l'ancien multiplié par $1 + t \div 100$. Pour une baisse, on retire au lieu d'ajouter.

**Source.** [Ministère de l'Éducation nationale, *Résoudre des problèmes de proportionnalité*, ressource de mathématiques du cycle 4, page 3](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathresoupropo555092pdf-77649.pdf) : pourcentages, évolutions et coefficient de proportionnalité.

:::

## La fonction linéaire

Une fonction linéaire s'écrit $f(x) = k \times x$. Sa courbe est une **droite qui passe par l'origine**. Le nombre $k$ est son **coefficient directeur** : quand on avance de 1, on monte de $k$.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité et pourcentages<br/>ce cours"] --> E["Équations<br/>chapitre 6"]
    P --> A["Fonctions affines<br/>chapitre 7"]
    P --> T["Thalès<br/>chapitre 10"]
    P --> V["Vitesse, loi d'Ohm<br/>physique-chimie"]
```

- **Avant.** Vous connaissez déjà les tableaux de proportionnalité, depuis la fin de l'école primaire.
- **Après.** Le taxi du début est une [fonction affine](07-fonctions-affines.md). En physique, [vitesse, distance et durée](../physique-chimie-3eme/02-mouvement-vitesse-referentiel.md) suivent la même règle.

# Exemple travaillé

**La situation.** Pendant les soldes, un manteau est affiché 42 €, « après une remise de 30 % ». À la caisse, on retire encore 20 %. Quel était le prix de départ ? Combien paie-t-on ? Quelle est la remise totale ?

**Étape 1, le premier coefficient.** Une baisse de 30 % revient à multiplier par 0,70.

**Étape 2, revenir en arrière.** Pour défaire une multiplication, on **divise** :

$$\frac{42}{0{,}70} = 60 \text{ €}$$

**Étape 3, la caisse.** Une baisse de 20 % revient à multiplier par 0,80 : $42 \times 0{,}80 = 33{,}60$ €.

**Étape 4, la remise totale.** $0{,}70 \times 0{,}80 = 0{,}56$ : il reste 56 %, donc la remise est de **44 %**, et non de 50 %.

**Étape 5, vérifier.** $60 \times 0{,}56 = 33{,}60$ €. C'est bien le prix payé.

![Le prix du manteau : 60 euros, puis 42, puis 33,60 ; chaque flèche porte son multiplicateur](img/lineaire-soldes.svg)

**Sur le schéma.**

- **Flèches du haut.** Chaque remise multiplie le prix **du moment**.
- **Flèche du bas.** Le trajet complet.
- **Interprétation.** La seconde remise porte sur 42 €, pas sur 60 € : elle vaut donc moins.

```python run
price = 42 / 0.70
print(f"prix de départ : {price:.2f} €".replace(".", ","))
for discount in (30, 20):
    price = price * (1 - discount / 100)
    print(f"après -{discount} % : {price:.2f} €".replace(".", ","))
print("remise totale :", round(100 * (1 - 0.70 * 0.80)), "%")
```

# Pièges classiques

> **Piège classique** : additionner deux pourcentages.
>
> **Copie fautive.** « −30 % puis −20 %, cela fait −50 %. »
>
> **Diagnostic.** Le second pourcentage s'applique à un prix déjà réduit.
>
> **Correction.** On multiplie : $0{,}70 \times 0{,}80 = 0{,}56$, soit −44 %.

> **Piège n°2** : revenir en arrière avec le même pourcentage.
>
> **Copie fautive.** « Après une hausse de 25 %, une baisse de 25 % ramène au départ. »
>
> **Diagnostic.** 100 devient 125, puis $125 \times 0{,}75 = 93{,}75$.
>
> **Correction.** On **divise** par 1,25. Cela correspond à une baisse de 20 %.

> **Piège n°3** : croire que « ça augmente ensemble » suffit.
>
> **Copie fautive.** « Un enfant de 10 ans mesure 1,40 m, donc à 20 ans il mesure 2,80 m. »
>
> **Diagnostic.** L'âge et la taille augmentent, mais sans multiplicateur fixe.
>
> **Correction.** On vérifie que le **quotient** reste le même.

> **Piège n°4** : confondre 5 % et 0,5.
>
> **Copie fautive.** « Une hausse de 5 %, c'est multiplier par 1,5. »
>
> **Diagnostic.** Multiplier par 1,5, c'est ajouter la moitié.
>
> **Correction.** $5 \div 100 = 0{,}05$, donc on multiplie par **1,05**.

> **Piège n°5** : oublier de convertir.
>
> **Copie fautive.** « À 60 km/h pendant 15 min, on parcourt 900 km. »
>
> **Diagnostic.** La vitesse est par **heure**, la durée en minutes.
>
> **Correction.** 15 min = 0,25 h, donc $60 \times 0{,}25 = 15$ km.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Proportionnel ou non ?

**Difficulté : 1/5**

**Énoncé.** Dans chaque cas, les deux grandeurs sont-elles proportionnelles ?

1. Le volume d'essence et le prix payé à la pompe.
2. Le côté d'un carré et son périmètre.
3. Le côté d'un carré et son aire.
4. Un forfait à 10 € par mois, plus 0,05 € par message.

**Solution**

1. **Oui** : le prix au litre est fixe.
2. **Oui** : on multiplie le côté par 4.
3. **Non** : un côté de 1 donne 1, un côté de 2 donne 4.
4. **Non** : on paie 10 € même sans aucun message.

## Exercice 2 — Le câble au mètre

**Difficulté : 2/5**

**Énoncé.** Un câble coûte 3,20 € le mètre.

1. Quel est le prix de 2,5 m ?
2. Quelle longueur obtient-on pour 12 € ?
3. Un autre magasin vend 8 m pour 24 €. Lequel est le moins cher ?

**Solution**

1. $3{,}20 \times 2{,}5 = 8$ €.
2. $12 \div 3{,}20 = 3{,}75$ m.
3. $24 \div 8 = 3$ € le mètre : le **second**.

## Exercice 3 — Quatre pourcentages

**Difficulté : 2/5**

**Énoncé.**

1. Calculez 15 % de 260.
2. Un abonnement de 80 € augmente de 25 %. Quel est le nouveau prix ?
3. Un prix passe de 45 € à 54 €. De combien de pour cent a-t-il augmenté ?
4. Un club de 250 personnes gagne 10 % de membres, puis en perd 10 %. Combien en reste-t-il, environ ?

**Solution**

1. $260 \times 0{,}15 = 39$.
2. $80 \times 1{,}25 = 100$ €.
3. $54 \div 45 = 1{,}20$ : hausse de **20 %**.
4. $250 \times 1{,}10 \times 0{,}90 = 247{,}5$ : environ **247** personnes. On ne revient pas à 250.

## Exercice 4 — La machine

**Difficulté : 3/5**

**Énoncé.** On considère la fonction linéaire $f(x) = 2{,}5 \times x$.

1. Calculez l'image de 6, puis celle de −4.
2. Quel est l'antécédent de 20 ?
3. Une autre fonction linéaire $g$ vérifie $g(8) = 6$. Trouvez son coefficient, puis $g(12)$.
4. Le point de coordonnées (4 ; 9) est-il sur la droite de $f$ ?

**Solution**

1. $2{,}5 \times 6 = 15$ et $2{,}5 \times (-4) = -10$.
2. $20 \div 2{,}5 = 8$.
3. $6 \div 8 = 0{,}75$. Puis $g(12) = 0{,}75 \times 12 = 9$.
4. $2{,}5 \times 4 = 10$, et non 9 : **non**.

## Exercice 5 — Deux secondes d'inattention

**Difficulté : 3/5**

**Énoncé.** Une voiture roule à 90 km/h. Le conducteur regarde son téléphone pendant 2 secondes.

1. Combien de mètres la voiture parcourt-elle en une heure ? en une seconde ?
2. Quelle distance parcourt-elle pendant ces 2 secondes ?
3. Et à 50 km/h ?
4. Expliquez pourquoi on divise par 3,6 pour passer des km/h aux m/s.

**Solution**

1. 90 000 m en une heure. $90\,000 \div 3\,600 = 25$ m/s.
2. $25 \times 2 = 50$ m, la longueur d'une piscine olympique.
3. $50\,000 \div 3\,600 \approx 13{,}9$ m/s, donc environ **28 m**.
4. On multiplie par 1 000 (des kilomètres aux mètres), puis on divise par 3 600 (des heures aux secondes). Cela revient à diviser par 3,6.

## Exercice 6 — La carte de randonnée

**Difficulté : 4/5**

**Énoncé.** Une carte est à l'échelle 1/25 000 : 1 cm sur la carte représente 25 000 cm sur le terrain.

1. Combien de mètres 1 cm représente-t-il ?
2. Un sentier mesure 18 cm sur la carte. Quelle est sa longueur réelle, en kilomètres ?
3. On marche à 4 km/h. Combien de temps faut-il ?
4. Un lac occupe 6 cm² sur la carte. Quelle est son aire réelle, en m² ? Attention au piège.

**Solution**

1. $25\,000 \div 100 = 250$ m.
2. $18 \times 250 = 4\,500$ m, soit **4,5 km**.
3. $4{,}5 \div 4 = 1{,}125$ h, soit 1 h et $0{,}125 \times 60 = 7{,}5$ min.
4. Un carré de 1 cm de côté représente un carré de 250 m de côté : $250 \times 250 = 62\,500$ m². Le lac fait $6 \times 62\,500 = 375\,000$ m². Multiplier 6 par 250 serait faux : l'aire n'est pas proportionnelle au côté.

## Exercice 7 — Le paquet qui rétrécit (exercice pivot : consommation)

**Difficulté : 5/5**

**Rappel.** Un prix au kilogramme est une grandeur quotient, comme une vitesse : on divise le prix par la masse. Voir [mouvement et vitesse](../physique-chimie-3eme/02-mouvement-vitesse-referentiel.md).

**Énoncé.** Un paquet de céréales pesait 200 g et coûtait 2,50 €. Le nouveau paquet pèse 180 g et coûte 2,60 €.

1. De combien de pour cent la masse a-t-elle baissé ? Et le prix du paquet, de combien a-t-il augmenté ?
2. Calculez le prix au kilogramme, avant et après.
3. De combien de pour cent le prix au kilogramme a-t-il augmenté ?
4. Quel prix faudrait-il afficher pour que rien n'ait changé ?
5. Le magasin propose deux offres sur le nouveau paquet : « −20 % sur le prix » ou « 20 % de produit gratuit ». Laquelle est la meilleure ?

**Solution**

1. Masse : $180 \div 200 = 0{,}90$, soit **−10 %**. Prix : $2{,}60 \div 2{,}50 = 1{,}04$, soit **+4 %**.

2. Avant : $2{,}50 \div 0{,}2 = 12{,}50$ €/kg. Après : $2{,}60 \div 0{,}18 \approx 14{,}44$ €/kg.

3. $14{,}44 \div 12{,}50 \approx 1{,}156$ : hausse d'environ **15,6 %**. On retrouve $1{,}04 \div 0{,}90$.

4. $12{,}50 \times 0{,}18 = 2{,}25$ €.

5. Avec −20 % sur le prix, le prix au kilogramme est multiplié par 0,80. Avec 20 % de produit en plus, il est **divisé** par 1,20, soit multiplié par environ 0,83 : cela ne fait que −17 %. La **remise de 20 %** est meilleure.

![Prix au kilogramme : 12,50 euros avant, 14,44 après, 11,56 avec la remise, 12,04 avec le produit gratuit](img/lineaire-paquet.svg)

**Sur le graphique.**

- **Barres grise et rouge.** L'ancien et le nouveau prix au kilogramme.
- **Barres bleue et orange.** Les deux offres.
- **Interprétation.** Même avec une offre, on revient à peine au-dessous de l'ancien prix.

```python run
offers = [("ancien", 2.50, 0.200), ("nouveau", 2.60, 0.180),
          ("remise de 20 %", 2.60 * 0.80, 0.180),
          ("20 % gratuit", 2.60, 0.180 * 1.20)]
for name, price, mass in offers:
    per_kilo = price / mass
    change = 100 * (per_kilo / 12.50 - 1)
    print(f"{name} : {per_kilo:.2f} €/kg, {change:+.1f} %".replace(".", ","))
```

**La leçon.** Pour comparer deux prix, on ramène tout à la même quantité. L'étiquette du rayon indique le prix au kilogramme : c'est elle qu'il faut lire.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Sur un graphique, comment reconnaît-on une situation de proportionnalité ?
2. Par quel nombre multiplie-t-on pour une baisse de 12 % ?
3. Trois places de cinéma coûtent 25,50 €. Combien coûtent cinq places ?
4. Soit $f(x) = 4 \times x$. Quel est l'antécédent de 10 ?
5. Cette question vient de la classe de 4e. Un triangle rectangle a deux côtés de l'angle droit de 6 cm et 8 cm. Quelle est la longueur du troisième côté ?

**Solution**

1. **Les points sont alignés avec l'origine.** À revoir : [Toujours le même multiplicateur](#toujours-le-meme-multiplicateur).
2. **0,88.** À revoir : [Un pourcentage est un multiplicateur](#un-pourcentage-est-un-multiplicateur).
3. **42,50 €**, car $25{,}50 \div 3 \times 5 = 42{,}50$. À revoir : [Le coefficient et la valeur manquante](#le-coefficient-et-la-valeur-manquante).
4. **2,5**, car $10 \div 4 = 2{,}5$. À revoir : [Une machine qui multiplie](#une-machine-qui-multiplie).
5. **10 cm**, car $36 + 64 = 100$, et $10 \times 10 = 100$. À revoir : [racines carrées](04-racines-carrees.md).

## L'essentiel

- Deux grandeurs sont proportionnelles si l'on multiplie toujours par le même nombre.
- Ce nombre se trouve par une division :
  - $\boldsymbol{k = \dfrac{y}{x}}$
- Une hausse de 5 % revient à multiplier par 1,05, une baisse de 30 % par 0,70.
- Pour deux évolutions de suite, on multiplie les coefficients. Pour revenir en arrière, on divise.
- Une fonction linéaire a pour courbe une droite qui passe par l'origine.
- Image mentale : une machine avec un seul bouton, « multiplier par ». Pour revenir, on appuie sur « diviser ».

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Tester la proportionnalité | le quotient reste-t-il le même ? | Exercice 1 |
| Trouver une valeur manquante | passer par 1 | Exercice 2 |
| Trouver un pourcentage d'évolution | nouveau ÷ ancien | Exercice 3 |
| Trouver un antécédent | diviser par le coefficient | Exercice 4 |
| Passer des km/h aux m/s | ÷ 3,6 | Exercice 5 |
| Comparer deux offres | prix ÷ masse | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Résoudre des problèmes de proportionnalité*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathresoupropo555092pdf-77649.pdf) : les méthodes et les pourcentages.
- [Ministère de l'Éducation nationale, *Comprendre et utiliser la notion de fonction*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitrecomprendreetutiliserfonctionsnd551033pdf-77655.pdf) : la fonction linéaire.

## Vidéos et liens

- [Vidéo — Yvan Monka : les pourcentages, le cours](https://youtu.be/1UV378tA_Hg)
- [Vidéo — Yvan Monka : résoudre un problème de proportionnalité](https://youtu.be/Qd6FDygCqDI)
- [Vidéo — Hedacademy : qu'est-ce qu'une fonction linéaire ?](https://youtu.be/87FgV4ZIBfU)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
