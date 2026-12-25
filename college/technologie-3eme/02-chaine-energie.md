---
id: Timmy-TEC-3EM-CENE-001
titre: La chaîne d'énergie — alimenter, distribuer, convertir, transmettre
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, chaîne d'énergie, travail, puissance, rendement, palettiseur]
ordre: 2
resume: Vous appuyez sur les pédales d'un vélo électrique, et il s'élance. L'énergie part de la batterie, passe par le moteur, puis par la chaîne, et arrive à la roue. Ce cours suit ce trajet, étape par étape. On y apprend à trouver où l'énergie se perd, et à choisir un moteur et des engrenages.
---

> **Fil rouge 2 (grandeurs et mesures)** · **Vient de** : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · **Sert à** : [la chaîne d'information](03-chaine-information.md), [énergie, sources et rendement](06-energie-sources-conversions-rendement.md), [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · fonctions, solutions et constituants de la chaîne d'énergie

> **Au-delà du programme** · Les formules avec une force et le calcul du rendement préparent le lycée. En 3e, on attend surtout les quatre fonctions et leurs constituants.

**À la fin de ce cours, vous saurez :**

- nommer les quatre fonctions de la chaîne d'énergie (exercice 1) ;
- calculer une puissance utile, une perte et un rendement (exercices 2 et 5) ;
- prévoir la vitesse donnée par des engrenages (exercice 3) ;
- vérifier qu'une ventouse ou un treuil est assez fort (exercices 4 et 6) ;
- choisir un moteur et un réducteur (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Quatre fonctions, dans l'ordre

Dans un vélo électrique, l'énergie suit un trajet :

1. **Alimenter** : la batterie apporte l'énergie.
2. **Distribuer** : un circuit électronique laisse passer plus ou moins de courant.
3. **Convertir** : le moteur change l'électricité en mouvement.
4. **Transmettre** : la chaîne et les pignons conduisent ce mouvement à la roue.

On retrouve ces quatre fonctions dans un ascenseur, une perceuse ou un robot. Seuls les **constituants** changent.

![Le trajet de l'énergie dans un vélo électrique : batterie, circuit de commande, moteur, chaîne, puis roue](img/energie-chaine.svg)

**Sur le schéma.**

- **Au-dessus.** La fonction : à quoi cela sert.
- **Au-dessous.** Le constituant : ce qui le fait.
- **Interprétation.** Si un seul maillon casse, la roue ne tourne plus. On cherche une panne en suivant le trajet.

::: facile
Alimenter : la batterie donne l'énergie.
Distribuer : le circuit règle la quantité.
Convertir : le moteur la change en mouvement.
Transmettre : la chaîne l'amène à la roue.
:::

## Distribuer, c'est ouvrir un robinet

La fonction « distribuer » reçoit ses ordres de la [chaîne d'information](03-chaine-information.md). Un interrupteur ouvre ou ferme. Un **variateur** règle aussi la quantité, comme un robinet que l'on ouvre plus ou moins.

::: facile
Un ordre arrive.
Le robinet s'ouvre un peu, ou beaucoup.
Le moteur va plus ou moins vite.
:::

## Tout n'arrive pas au bout

Touchez une perceuse qui vient de travailler : elle est chaude. Une partie de l'électricité a chauffé le moteur au lieu de tourner la mèche. Cette énergie n'a pas disparu, mais elle ne sert à rien ici. On l'appelle une **perte**.

Le **rendement** est la part qui sert vraiment. Un rendement de 0,7 veut dire que 70 % de l'énergie est utile.

::: facile
Un moteur chauffe toujours un peu.
Cette chaleur est une perte.
Le rendement est la part utile.
Il reste plus petit que 1.
:::

## Changer de vitesse

Un moteur tourne vite, mais avec peu de force. Une roue de tapis doit tourner lentement, avec beaucoup de force. Des **engrenages** font l'échange, comme les vitesses d'un vélo dans une côte.

::: facile
Une petite roue dentée entraîne une grande.
La grande tourne moins vite.
Elle pousse plus fort.
:::

# Les formules

## Le rendement

On note $P_a$ la puissance absorbée, prise à la source, et $P_u$ la puissance utile, celle qui sert. Le rendement se note $\eta$ (une lettre grecque, « êta ») :

$$\eta = \frac{P_u}{P_a}$$

Les pertes valent $P_a - P_u$. Toutes ces puissances sont en watts (W).

## La puissance d'une poussée

Quand une force $F$, en newtons, pousse à la vitesse $v$, en mètres par seconde, sa puissance est :

$$P = F \times v$$

**Ce que cela représente.**

- **Données.** Un tapis pousse un carton avec 120 N, à 0,3 m/s.
- **Résultat.** $P = 120 \times 0{,}3 = 36$ W.
- **Interprétation.** Pousser deux fois plus fort, ou deux fois plus vite, demande deux fois plus de puissance.

## Les engrenages

Une roue de $Z_1$ dents tourne à la vitesse $n_1$. Elle entraîne une roue de $Z_2$ dents, qui tourne à la vitesse :

$$n_2 = n_1 \times \frac{Z_1}{Z_2}$$

Les vitesses s'écrivent en tours par minute (tr/min).

![Une roue de 15 dents entraîne une roue de 60 dents : quand la petite fait quatre tours, la grande en fait un](img/energie-engrenage.svg)

**Sur le schéma.**

- **Petite roue.** 15 dents, elle vient du moteur.
- **Grande roue.** 60 dents, quatre fois plus.
- **Interprétation.** La petite doit faire quatre tours pour que la grande en fasse un. Les deux tournent en sens contraire.

::: demonstration La vitesse d'une roue dentée

**Données.** Une roue de $Z_1$ dents fait $n_1$ tours par minute. Elle entraîne une roue de $Z_2$ dents. Aucune dent ne saute.

**On cherche.** Le nombre $n_2$ de tours par minute de la seconde roue.

**Raisonnement.** Démonstration directe : on compte les dents qui passent au point de contact en une minute.

**Étape 1, la première roue.** À chaque tour, $Z_1$ dents passent. En une minute, il en passe $n_1 \times Z_1$.

**Étape 2, la seconde roue.** De même, il en passe $n_2 \times Z_2$.

**Étape 3, égaler.** Les dents s'emboîtent une par une, donc les deux nombres sont égaux : $n_1 \times Z_1 = n_2 \times Z_2$.

**Étape 4, isoler.** On divise par $Z_2$ :

$$n_2 = n_1 \times \frac{Z_1}{Z_2}$$

**Conclusion.** La vitesse est en tours par minute, comme $n_1$. Plus la seconde roue a de dents, plus elle est lente.

**Source.** [D. Rowell, *Linear Graph Modeling: Two-Port Energy Transducing Elements*, département de génie mécanique, MIT (en anglais), « The Gear Train », équations 14 à 16](https://web.mit.edu/2.151/www/Handouts/TwoPorts.pdf).

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Besoin et objet technique<br/>chapitre 1"] --> E["Chaîne d'énergie<br/>ce cours"]
    E --> I["Chaîne d'information<br/>chapitre 3"]
    E --> S["Énergie et coût<br/>chapitre 6"]
    E --> R["Robotique<br/>chapitre 9"]
```

- **Avant.** Le [chapitre 1](01-objet-technique-besoin-bete-a-cornes.md) a dit à quoi l'objet doit servir.
- **Après.** Le [chapitre 3](03-chaine-information.md) ajoute le cerveau. Le [chapitre 6](06-energie-sources-conversions-rendement.md) calcule ce que l'énergie coûte.

# Exemple travaillé

**La situation.** Un moteur fait avancer un tapis. Le tapis pousse un carton avec une force de 120 N, à 0,3 m/s. Le rendement de l'ensemble est de 0,75. Quelle puissance le moteur prend-il à la prise ?

**Étape 1, nommer les fonctions.** La prise **alimente**, le variateur **distribue**, le moteur **convertit**, la courroie **transmet**.

**Étape 2, calculer la puissance utile.**

$$P_u = 120 \times 0{,}3 = 36 \text{ W}$$

**Étape 3, remonter à la puissance absorbée.** Les 36 W ne sont que 75 % du total. On divise donc par 0,75 :

$$P_a = \frac{36}{0{,}75} = 48 \text{ W}$$

**Étape 4, calculer les pertes.** $48 - 36 = 12$ W.

**Étape 5, vérifier.** $36 \div 48 = 0{,}75$ : on retrouve le rendement. Et l'absorbé est bien plus grand que l'utile.

![48 watts entrent dans le moteur : 36 watts poussent le carton, 12 watts deviennent de la chaleur](img/energie-pertes.svg)

**Sur le schéma.**

- **Largeur des flèches.** Elle est proportionnelle à la puissance.
- **Flèche rouge.** Les pertes : un quart du total.
- **Interprétation.** Pour améliorer la machine, on cherche d'abord ce qui chauffe.

```python run
force, speed, efficiency = 120, 0.3, 0.75
useful = force * speed
absorbed = useful / efficiency
print("puissance utile    :", round(useful), "W")
print("puissance absorbée :", round(absorbed), "W")
print("pertes             :", round(absorbed - useful), "W")
```

# Pièges classiques

> **Piège classique** : multiplier par le rendement dans le mauvais sens.
>
> **Copie fautive.** « $P_a = 36 \times 0{,}75 = 27$ W. »
>
> **Diagnostic.** Le moteur prendrait moins qu'il ne donne : c'est impossible.
>
> **Correction.** On divise : $36 \div 0{,}75 = 48$ W. L'absorbé est toujours le plus grand.

> **Piège n°2** : dire que l'énergie perdue disparaît.
>
> **Copie fautive.** « 12 W ont disparu. »
>
> **Diagnostic.** L'énergie change de forme, elle ne s'efface pas.
>
> **Correction.** Ces 12 W **chauffent** le moteur et l'air autour.

> **Piège n°3** : confondre convertir et transmettre.
>
> **Copie fautive.** « La courroie convertit l'énergie. »
>
> **Diagnostic.** Le mouvement entre dans la courroie, et le mouvement en sort.
>
> **Correction.** Elle **transmet**. Le moteur convertit : l'électricité y entre, le mouvement en sort.

> **Piège n°4** : inverser les dents.
>
> **Copie fautive.** « La grande roue a quatre fois plus de dents, elle tourne quatre fois plus vite. »
>
> **Diagnostic.** À chaque dent de la petite roue, la grande n'avance que d'une dent.
>
> **Correction.** Elle tourne quatre fois **moins** vite.

> **Piège n°5** : confondre masse et poids.
>
> **Copie fautive.** « Le carton fait 12 kg, il faut 12 N pour le porter. »
>
> **Diagnostic.** Une force se mesure en newtons. La Terre attire chaque kilogramme avec environ 9,8 N.
>
> **Correction.** $12 \times 9{,}8 \approx 118$ N.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Retrouver les fonctions

**Difficulté : 1/5**

**Énoncé.** Complétez le tableau avec : moteur, variateur, vis, batterie, hélice, gâchette électronique.

| Objet | Alimenter | Distribuer | Convertir | Transmettre ou agir |
|---|---|---|---|---|
| perceuse sans fil | ? | ? | moteur | mandrin |
| store électrique | prise de courant | relais | ? | ? |
| drone | batterie | ? | moteur | ? |

**Solution**

| Objet | Alimenter | Distribuer | Convertir | Transmettre ou agir |
|---|---|---|---|---|
| perceuse sans fil | **batterie** | **gâchette électronique** | moteur | mandrin |
| store électrique | prise de courant | relais | **moteur** | **vis** |
| drone | batterie | **variateur** | moteur | **hélice** |

## Exercice 2 — La perceuse

**Difficulté : 2/5**

**Énoncé.** Une perceuse absorbe 600 W. La mèche reçoit 420 W.

1. Calculez les pertes.
2. Calculez le rendement.
3. Que deviennent les pertes ? Comment les sent-on ?

**Solution**

1. $600 - 420 = 180$ W.
2. $\eta = 420 \div 600 = 0{,}7$, soit 70 %.
3. Elles deviennent surtout de la **chaleur**, et un peu de **bruit**. La poignée chauffe, et le moteur souffle de l'air tiède.

## Exercice 3 — Le tapis trop rapide

**Difficulté : 2/5**

**Énoncé.** Un moteur tourne à 1 500 tr/min. Une roue de 15 dents entraîne une roue de 60 dents.

1. À quelle vitesse tourne la grande roue ?
2. On veut 300 tr/min. Combien de dents faut-il à la grande roue ?
3. Les deux roues tournent-elles dans le même sens ?

**Solution**

1. $n_2 = 1\,500 \times 15 \div 60 = 375$ tr/min.
2. Il faut diviser la vitesse par $1\,500 \div 300 = 5$. La grande roue doit avoir $5 \times 15 = 75$ dents.
3. **Non**, en sens contraire. Avec une chaîne, comme sur un vélo, elles tourneraient dans le même sens.

## Exercice 4 — Une ventouse suffit-elle ?

**Difficulté : 3/5**

**Énoncé.** Une ventouse a une surface de 20 cm². La dépression est de 60 000 pascals. Un pascal est une force de 1 newton sur 1 m². On veut porter un carton de 12 kg.

1. Convertissez la surface en m².
2. Calculez la force de la ventouse.
3. Calculez le poids du carton, avec 9,8 N par kilogramme.
4. Une ventouse suffit-elle ? Par sécurité, on veut une force au moins **deux fois** plus grande que le poids.

**Solution**

1. Un mètre carré contient 10 000 cm². $20 \div 10\,000 = 0{,}002$ m².
2. $60\,000 \times 0{,}002 = 120$ N.
3. $12 \times 9{,}8 = 117{,}6$ N.
4. **Non.** Elle porte le carton de justesse : au moindre mouvement, il tombe. Il faut $2 \times 117{,}6 = 235{,}2$ N. **Deux ventouses** donnent 240 N : cela suffit.

## Exercice 5 — L'autonomie du vélo

**Difficulté : 3/5**

**Énoncé.** La batterie d'un vélo électrique contient 400 wattheures (Wh) : elle peut fournir 400 W pendant 1 heure. L'énergie traverse trois étages : le circuit (rendement 0,95), le moteur (0,8) et la chaîne (0,9).

1. Quelle part de l'énergie arrive à la roue ?
2. Combien de wattheures arrivent à la roue ?
3. La roue a besoin de 100 W pour rouler à 20 km/h. Combien de temps, et quelle distance ?
4. Quel étage améliorer en premier ?

**Solution**

1. Chaque étage prend une part de ce qui reste : $0{,}95 \times 0{,}8 \times 0{,}9 = 0{,}684$, soit 68,4 %.
2. $400 \times 0{,}684 = 273{,}6$ Wh.
3. $273{,}6 \div 100 \approx 2{,}7$ heures, donc $2{,}7 \times 20 \approx 55$ km. En pédalant aussi, on va plus loin.
4. **Le moteur** : c'est lui qui a le plus petit rendement.

```python run
energy = 400
for name, efficiency in (("circuit", 0.95), ("moteur", 0.8), ("chaîne", 0.9)):
    lost = energy * (1 - efficiency)
    energy = energy - lost
    text = f"{name} : perd {lost:.1f} Wh, il reste {energy:.1f} Wh"
    print(text.replace(".", ","))
```

## Exercice 6 — Monter une charge

**Difficulté : 4/5**

**Énoncé.** Un treuil monte une charge de 50 kg sur 6 m, en 10 secondes. Son moteur absorbe au plus 370 W, et le rendement de l'ensemble est de 0,75.

1. Quelle force faut-il pour porter la charge ?
2. À quelle vitesse monte-t-elle ?
3. Quelle puissance utile faut-il ?
4. Le moteur suffit-il ?
5. On ne veut pas changer de moteur. Que proposez-vous ?

**Solution**

1. $50 \times 9{,}8 = 490$ N.
2. $6 \div 10 = 0{,}6$ m/s.
3. $P = 490 \times 0{,}6 = 294$ W.
4. Il donne au plus $370 \times 0{,}75 = 277{,}5$ W : **non**, il manque un peu de puissance.
5. **Monter plus lentement.** En 12 secondes, la vitesse est de 0,5 m/s, et il suffit de $490 \times 0{,}5 = 245$ W. On obtient cette vitesse en changeant les engrenages.

## Exercice 7 — Choisir le moteur du tapis (exercice pivot : conception)

**Difficulté : 5/5**

**Rappel.** À chaque tour, une roue avance de $\pi$ fois son diamètre. Voir l'exercice 3 du cours [programmation et robotique](09-programmation-robotique.md).

**Énoncé.** Un tapis doit porter trois cartons à la fois. Chacun demande une poussée de 120 N. La vitesse doit rester entre 0,28 et 0,35 m/s. Le tapis est entraîné par un rouleau de 10 cm de diamètre. Le moteur tourne à 1 430 tr/min. Le réducteur, une boîte d'engrenages, a un rendement de 0,8.

- **Réducteurs disponibles :** ils divisent la vitesse par 20, 25 ou 30.
- **Moteurs disponibles :** 90, 120 ou 180 W.

1. De combien le tapis avance-t-il à chaque tour du rouleau ?
2. Pour chaque réducteur, calculez la vitesse du tapis. Lequel choisir ?
3. Quelle puissance utile faut-il à 0,3 m/s ?
4. Quelle puissance le moteur doit-il fournir au réducteur ? Lequel choisir ?
5. Un collègue propose le moteur de 120 W, « car 108 est plus petit que 120 ». Que répondre ?

**Solution**

1. $\pi \times 0{,}1 \approx 0{,}314$ m.

2. On divise la vitesse du moteur, puis on convertit les minutes en secondes :

| Réducteur | Rouleau (tr/min) | Tapis (m/s) | Dans les limites ? |
|---|---|---|---|
| 20 | 71,5 | 0,37 | non, trop rapide |
| 25 | 57,2 | 0,30 | **oui** |
| 30 | 47,7 | 0,25 | non, trop lent |

   On choisit **25**.

3. Trois cartons : $3 \times 120 = 360$ N. $P = 360 \times 0{,}3 = 108$ W.

4. $108 \div 0{,}8 = 135$ W. On choisit le moteur de **180 W**.

5. Il a oublié les pertes du réducteur. Le moteur de 120 W ne donnerait au tapis que $120 \times 0{,}8 = 96$ W. Avec trois cartons, il ralentirait, chaufferait, puis se couperait.

```python run
from math import pi

for ratio in (20, 25, 30):
    speed = 1430 / ratio / 60 * pi * 0.10
    verdict = "convient" if 0.28 <= speed <= 0.35 else "hors limites"
    print("réducteur", ratio, ":", f"{speed:.2f} m/s".replace(".", ","), verdict)

needed = 3 * 120 * 0.3 / 0.8
for motor in (90, 120, 180):
    verdict = "suffit" if motor >= needed else "trop faible"
    print("moteur", motor, "W :", verdict, f"(il faut {needed:.0f} W)")
```

**La leçon.** On part de ce que l'on veut au bout de la chaîne, puis on remonte vers la source, sans oublier une seule perte.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Citez les quatre fonctions de la chaîne d'énergie, dans l'ordre.
2. Un appareil absorbe 200 W et en utilise 150. Quel est son rendement ?
3. Une roue de 20 dents tourne à 600 tr/min et entraîne une roue de 40 dents. À quelle vitesse ?
4. Une force de 50 N pousse à 2 m/s. Quelle est sa puissance ?
5. Cette question vient du chapitre 1. À quoi sert la bête à cornes ?

**Solution**

1. **Alimenter, distribuer, convertir, transmettre.** À revoir : [Quatre fonctions, dans l'ordre](#quatre-fonctions-dans-l-ordre).
2. **0,75**, car $150 \div 200 = 0{,}75$. À revoir : [Le rendement](#le-rendement).
3. **300 tr/min**, car $600 \times 20 \div 40 = 300$. À revoir : [Les engrenages](#les-engrenages).
4. **100 W.** À revoir : [La puissance d'une poussée](#la-puissance-d-une-poussee).
5. **À exprimer le besoin** : à qui l'objet rend service, sur quoi il agit, et dans quel but. À revoir : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md).

## L'essentiel

- L'énergie est alimentée, distribuée, convertie, puis transmise.
- Une partie devient de la chaleur, et le rendement mesure la part utile :
  - $\boldsymbol{\eta = \dfrac{P_u}{P_a}}$
- La puissance d'une poussée dépend de la force et de la vitesse :
  - $\boldsymbol{P = F \times v}$
- Les engrenages échangent de la vitesse contre de la force :
  - $\boldsymbol{n_2 = n_1 \times \dfrac{Z_1}{Z_2}}$
- On calcule en remontant du résultat voulu vers la source.
- Image mentale : un seau percé que l'on se passe de main en main. Pour qu'il en arrive assez, il faut en verser un peu plus au départ.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Nommer une fonction | qu'est-ce qui entre, qu'est-ce qui sort ? | Exercice 1 |
| Calculer un rendement | utile ÷ absorbé | Exercice 2 |
| Prévoir une vitesse | $n_1 \times Z_1 \div Z_2$ | Exercice 3 |
| Vérifier une ventouse | pression × surface, comparée à deux fois le poids | Exercice 4 |
| Combiner des étages | multiplier les rendements | Exercice 5 |
| Choisir un moteur | puissance utile ÷ rendement | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : fonctions et constituants de la chaîne d'énergie.
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, Éduscol, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : le rendement.
- [D. Rowell, *Linear Graph Modeling*, MIT (en anglais)](https://web.mit.edu/2.151/www/Handouts/TwoPorts.pdf) : la vitesse des roues dentées.

## Vidéos et liens

- [Vidéo — Technologie au collège : chaîne d'énergie et transmission](https://youtu.be/8wsUz6OB4TE)
- [Vidéo — Sciences et Techno de Monsieur B : la chaîne d'énergie au brevet](https://youtu.be/o1GYJP_RS4E)
- [Vidéo — Papotechno : comprendre les engrenages](https://youtu.be/oi1g6w8ZqyE)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
