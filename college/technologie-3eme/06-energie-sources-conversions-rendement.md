---
id: Timmy-TEC-3EM-ESOU-001
titre: Énergie — sources, conversions, rendement
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, énergie, kWh, MJ, rendement, pertes, conversion, coût]
ordre: 6
resume: Une box Internet allumée toute l'année, une douche trop longue, un moteur qui tourne à vide. Combien cela coûte-t-il, et que peut-on y changer ? Ce cours apprend à compter l'énergie en kilowattheures, à suivre ce qui se perd, à comparer des sources, et à trouver l'économie la plus efficace.
---

> **Fil rouge 1 (proportionnalité) et 2 (grandeurs et mesures)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [objets communicants](08-objets-communicants-iot.md), [projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · formes et conversions d'énergie, efficacité énergétique, choix d'une source d'énergie

**À la fin de ce cours, vous saurez :**

- calculer une énergie en kilowattheures, et la convertir (exercices 1 et 2) ;
- calculer un coût, même pour un petit appareil toujours allumé (exercices 3 et 4) ;
- comparer des sources d'énergie (exercice 5) ;
- vérifier qu'un panneau solaire suffit (exercice 6) ;
- choisir entre un meilleur moteur et un meilleur réglage (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le robinet et le seau

Un robinet coule plus ou moins fort : c'est la **puissance**, en watts. L'eau s'accumule dans un seau : c'est l'**énergie**, en wattheures. Un petit filet d'eau qui coule toute la nuit remplit plus de seaux qu'un gros jet de dix secondes.

De même, une petite box allumée toute l'année peut utiliser plus d'énergie qu'un four puissant allumé une heure par semaine.

![Un filet d'eau pendant longtemps remplit un grand seau ; un gros jet pendant un instant remplit un petit seau](img/source-seaux.svg)

**Sur le schéma.**

- **Largeur du jet.** La puissance.
- **Niveau du seau.** L'énergie.
- **Interprétation.** Pour connaître l'énergie, il faut deux informations : la puissance **et** la durée.

::: facile
La puissance : le robinet coule fort, ou non.
L'énergie : l'eau dans le seau.
Il faut aussi regarder la durée.
:::

## D'où vient l'énergie ?

Une source est **renouvelable** si la nature la reconstitue vite : le soleil, le vent, l'eau des rivières, le bois quand on replante. Elle est **non renouvelable** si elle met des millions d'années à se former, ou ne se reforme pas : le pétrole, le gaz, le charbon, l'uranium.

Ce n'est pas la seule question à se poser :

| Source | Renouvelable ? | Rejette du CO₂ en marchant ? | Disponible quand on veut ? |
|---|---|---|---|
| soleil | oui | non | non : la nuit, rien |
| vent | oui | non | non : il faut du vent |
| eau d'un barrage | oui | non | oui, s'il a plu |
| uranium | non | non | oui |
| gaz | non | oui | oui |
| charbon | non | oui, beaucoup | oui |

::: facile
Le soleil et le vent reviennent toujours.
Le pétrole et le gaz s'épuisent.
Brûler du gaz rejette du CO₂, un gaz qui réchauffe la Terre.
:::

## Convertir, c'est en perdre un peu

Une centrale, un chargeur, un moteur : à chaque conversion, une partie de l'énergie devient de la chaleur. L'énergie totale ne change pas, mais la part utile diminue. Moins il y a de conversions, moins on perd.

::: facile
Le chargeur du téléphone est tiède.
Cette chaleur vient de la prise.
On la paie, mais elle est perdue.
:::

# Les formules

## L'énergie

Une puissance $P$ pendant une durée $t$ donne l'énergie :

$$E = P \times t$$

| Si la puissance est en… | et la durée en… | l'énergie est en… |
|---|---|---|
| watts (W) | secondes (s) | joules (J) |
| watts (W) | heures (h) | wattheures (Wh) |
| kilowatts (kW) | heures (h) | kilowattheures (kWh) |

**Ce que cela représente.**

- **Données.** Un radiateur de 2 kW allumé 3 heures.
- **Résultat.** $E = 2 \times 3 = 6$ kWh.
- **Interprétation.** C'est l'unité de la facture. On se trompe souvent en gardant des watts : 2 000 W font 2 kW.

## Du kilowattheure au joule

$$1 \text{ kWh} = 3\,600\,000 \text{ J} = 3{,}6 \text{ MJ}$$

Un mégajoule (MJ) vaut un million de joules.

::: demonstration Un kilowattheure vaut 3,6 mégajoules

**Données.** Une puissance de 1 kW, soit 1 000 watts, pendant 1 heure. Un watt fournit un joule par seconde.

**On cherche.** Cette énergie en joules.

**Raisonnement.** Démonstration directe : on convertit la durée, puis on multiplie.

**Étape 1, la durée.** Une heure compte 60 minutes de 60 secondes : $60 \times 60 = 3\,600$ s.

**Étape 2, l'énergie.** À raison de 1 000 joules par seconde : $1\,000 \times 3\,600 = 3\,600\,000$ J.

**Étape 3, le préfixe.** Méga veut dire un million : $3\,600\,000 \text{ J} = 3{,}6$ MJ.

**Conclusion.** Un kilowattheure vaut 3,6 MJ. Le joule est une toute petite unité, c'est pourquoi la facture utilise le kilowattheure.

**Source.** [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : le watt est un joule par seconde ; une heure vaut 3 600 secondes.

:::

## Le rendement d'une chaîne

Le rendement est l'énergie utile divisée par l'énergie absorbée. Quand plusieurs étages se suivent, on **multiplie** leurs rendements :

$$\eta = \eta_1 \times \eta_2 \times \eta_3$$

Chaque étage ne reçoit que ce que le précédent lui laisse. Voir [la chaîne d'énergie](02-chaine-energie.md).

## Le coût

Le coût est l'énergie en kWh multipliée par le prix d'un kWh. Dans ce cours, on prend un prix de 0,25 € : c'est un exemple, il change avec le contrat.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>mathématiques"] --> E["Énergie et sources<br/>ce cours"]
    C["Chaîne d'énergie<br/>chapitre 2"] --> E
    E --> O["Objets communicants<br/>chapitre 8"]
    E --> T["Projet technique<br/>chapitre 10"]
```

- **Avant.** Le [chapitre 2](02-chaine-energie.md) calculait une puissance, à un instant donné.
- **Après.** Ici, le temps entre en jeu. Au [chapitre 8](08-objets-communicants-iot.md), un objet sur pile économise chaque milliampère. Au [chapitre 10](10-projet-technique-cdcf-maquettage.md), le coût devient un critère du projet.

# Exemple travaillé

**La situation.** Une machine absorbe 1,5 kW, 8 heures par jour. L'énergie traverse trois étages : le moteur (rendement 0,75), la transmission (0,9) et la pince (0,95). L'usine travaille 220 jours par an, et paie 0,25 € le kWh.

**Étape 1, l'énergie d'une journée.** $E = 1{,}5 \times 8 = 12$ kWh.

**Étape 2, le rendement total.**

$$\eta = 0{,}75 \times 0{,}9 \times 0{,}95 \approx 0{,}641$$

**Étape 3, la part utile.** $12 \times 0{,}641 \approx 7{,}7$ kWh. Le reste, 4,3 kWh, chauffe l'atelier.

![Douze kilowattheures entrent ; il en reste 9 après le moteur, 8,1 après la transmission et 7,7 après la pince](img/source-cascade.svg)

**Sur le graphique.**

- **Barres vertes.** L'énergie qui reste.
- **Parties rouges.** Ce que chaque étage perd.
- **Interprétation.** Le moteur perd 3 kWh, la pince 0,4. Améliorer la pince ne servirait presque à rien.

**Étape 4, le coût.** $12 \times 0{,}25 = 3$ € par jour, et $3 \times 220 = 660$ € par an.

**Étape 5, conclure.** On paie les 12 kWh, y compris ceux qui chauffent l'atelier. Les pertes coûtent environ $4{,}3 \times 0{,}25 \times 220 \approx 237$ € par an.

```python run
energy = 1.5 * 8
print(f"entrée : {energy:.1f} kWh".replace(".", ","))
for name, efficiency in (("moteur", 0.75), ("transmission", 0.9),
                         ("pince", 0.95)):
    energy = energy * efficiency
    print(f"après {name} : {energy:.1f} kWh".replace(".", ","))
print("coût par an :", round(1.5 * 8 * 0.25 * 220), "€")
```

# Pièges classiques

> **Piège classique** : confondre puissance et énergie.
>
> **Copie fautive.** « Le four consomme 2 kW par heure. »
>
> **Diagnostic.** 2 kW est déjà un débit. « Par heure » n'a pas sa place ici.
>
> **Correction.** Le four a une puissance de 2 kW. En une heure, il utilise 2 **kWh**.

> **Piège n°2** : garder des watts avec des heures.
>
> **Copie fautive.** « $2\,000 \times 3 = 6\,000$ kWh. »
>
> **Diagnostic.** Des watts et des heures donnent des wattheures.
>
> **Correction.** 6 000 Wh, soit 6 kWh.

> **Piège n°3** : additionner les rendements.
>
> **Copie fautive.** « $0{,}75 + 0{,}9 + 0{,}95 = 2{,}6$. »
>
> **Diagnostic.** Une machine qui donnerait 2,6 fois ce qu'elle reçoit n'existe pas.
>
> **Correction.** On multiplie. Le résultat est plus petit que le plus petit des trois.

> **Piège n°4** : croire que « renouvelable » veut dire « sans aucun effet ».
>
> **Copie fautive.** « Un panneau solaire ne pollue pas du tout. »
>
> **Diagnostic.** Il faut l'extraire de matières premières, le fabriquer, le transporter, puis le recycler.
>
> **Correction.** Il ne rejette pas de CO₂ **quand il marche**. On compare des vies entières.

> **Piège n°5** : négliger les petites puissances.
>
> **Copie fautive.** « 10 watts, ce n'est rien. »
>
> **Diagnostic.** Une année compte 8 760 heures.
>
> **Correction.** $0{,}01 \times 8\,760 = 87{,}6$ kWh, soit environ 22 €.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelques appareils

**Difficulté : 1/5**

**Énoncé.** Calculez l'énergie en kWh.

1. Un radiateur de 2,5 kW pendant 4 heures.
2. Une lampe de 10 W pendant 5 heures.
3. Un sèche-cheveux de 1 800 W pendant 10 minutes.

**Solution**

1. $2{,}5 \times 4 = 10$ kWh.
2. $0{,}01 \times 5 = 0{,}05$ kWh.
3. 10 minutes font $10 \div 60 = \dfrac{1}{6}$ d'heure. $1{,}8 \div 6 = 0{,}3$ kWh.

Le sèche-cheveux utilise en 10 minutes autant que la lampe en 30 heures.

## Exercice 2 — Changer d'unité

**Difficulté : 2/5**

**Énoncé.**

1. Convertissez 5 kWh en mégajoules.
2. Convertissez 72 MJ en kilowattheures.
3. Une barre de céréales apporte 0,5 MJ. Combien de temps ferait-elle briller une lampe de 10 W ?

**Solution**

1. $5 \times 3{,}6 = 18$ MJ.
2. $72 \div 3{,}6 = 20$ kWh.
3. $0{,}5 \text{ MJ} = 500\,000$ J. $500\,000 \div 10 = 50\,000$ secondes, soit presque **14 heures**.

## Exercice 3 — Le chargeur

**Difficulté : 2/5**

**Énoncé.** Un chargeur de voiture électrique a un rendement de 0,8. La batterie reçoit 8 kWh.

1. Combien d'énergie a-t-il pris au réseau ?
2. Combien en a-t-il perdu ?
3. Combien coûte cette recharge, à 0,25 € le kWh ?

**Solution**

1. $8 \div 0{,}8 = 10$ kWh.
2. $10 - 8 = 2$ kWh.
3. $10 \times 0{,}25 = 2{,}50$ €. On paie aussi les pertes.

## Exercice 4 — Toujours allumé

**Difficulté : 3/5**

**Énoncé.** Une famille possède :

- une box de 10 W, allumée toute l'année (8 760 heures) ;
- un four de 2 000 W, utilisé 1 heure par semaine (52 heures) ;
- une console qui reste en veille à 1 W, sauf 500 heures de jeu à 150 W.

1. Calculez l'énergie annuelle de chaque appareil.
2. Classez-les. Est-ce surprenant ?
3. On éteint la box de 23 h à 7 h. Combien économise-t-on, à 0,25 € le kWh ?

**Solution**

1. **Box :** $0{,}01 \times 8\,760 = 87{,}6$ kWh. **Four :** $2 \times 52 = 104$ kWh. **Console :** $0{,}15 \times 500 = 75$ kWh en jeu, plus $0{,}001 \times 8\,260 \approx 8{,}3$ kWh en veille, soit 83,3 kWh.

2. Four, box, console. La box, 200 fois moins puissante que le four, utilise presque autant d'énergie : elle ne s'arrête **jamais**.

3. Elle est éteinte 8 heures sur 24, donc un tiers du temps. $87{,}6 \div 3 = 29{,}2$ kWh, soit $29{,}2 \times 0{,}25 = 7{,}30$ € par an.

```python run
devices = {"box": [(10, 8760)], "four": [(2000, 52)],
           "console": [(150, 500), (1, 8260)]}
for name, uses in devices.items():
    energy = sum(power * hours for power, hours in uses) / 1000
    text = f"{name} : {energy:.1f} kWh, {energy * 0.25:.2f} €"
    print(text.replace(".", ","))
```

## Exercice 5 — Quelle source choisir ?

**Difficulté : 3/5**

**Énoncé.** Servez-vous du tableau des sources.

1. Quelles sources rejettent du CO₂ en marchant ?
2. « L'uranium ne rejette pas de CO₂ dans la centrale, donc il est renouvelable. » Où est l'erreur ?
3. Une île n'a que des panneaux solaires. Que lui manque-t-il pour éclairer ses rues la nuit ?
4. Pour un refuge de montagne isolé, proposez une solution et un secours.

**Solution**

1. Le **gaz** et le **charbon**.
2. Ce sont deux questions différentes. Renouvelable veut dire « qui se reconstitue vite ». L'uranium ne se reconstitue pas, il est **non renouvelable**.
3. Un moyen de **stocker** l'énergie du jour, comme des batteries, ou une seconde source.
4. Par exemple, des panneaux solaires avec des batteries, et un petit groupe électrogène en secours. S'il y a un torrent, une petite turbine marche aussi la nuit.

## Exercice 6 — Le portail solaire

**Difficulté : 4/5**

**Énoncé.** Un portail fonctionne avec un petit panneau solaire de 20 W et une batterie. En hiver, le panneau donne en moyenne l'équivalent de 3 heures à pleine puissance par jour. Le portail s'ouvre et se ferme 10 fois par jour. Chaque aller-retour demande 200 W pendant 30 secondes. Le reste du temps, l'électronique prend 5 W.

1. Quelle énergie le panneau fournit-il par jour ?
2. Quelle énergie les dix mouvements utilisent-ils ?
3. Quelle énergie l'électronique utilise-t-elle en 24 heures ?
4. Le panneau suffit-il ? Que faut-il améliorer ?
5. Avec une électronique de 1,5 W, refaites le bilan. Quelle énergie la batterie doit-elle garder pour 3 jours sans soleil ?

**Solution**

1. $20 \times 3 = 60$ Wh.

2. 30 secondes font $30 \div 3\,600$ heure. Un mouvement : $200 \times 30 \div 3\,600 \approx 1{,}67$ Wh. Dix mouvements : **16,7 Wh**.

3. $5 \times 24 = 120$ Wh.

4. **Non** : il faut 136,7 Wh, et l'on n'en a que 60. Il faut améliorer **l'électronique**, toujours allumée : elle vide la batterie sept fois plus que le moteur.

5. $1{,}5 \times 24 = 36$ Wh, plus 16,7 : **52,7 Wh** par jour. C'est moins que 60, le panneau suffit de peu. Pour 3 jours : $3 \times 52{,}7 \approx 158$ Wh.

![Énergie par jour : 60 wattheures fournis ; 136,7 utilisés au départ, 52,7 avec une électronique plus sobre](img/source-portail.svg)

**Sur le graphique.**

- **Parties bleues.** L'électronique. **Parties oranges.** Le moteur.
- **Trait vert.** Ce que le panneau fournit.
- **Interprétation.** Le moteur n'a pas changé. Seule la partie toujours allumée a diminué.

## Exercice 7 — Le meilleur investissement (exercice pivot : conception)

**Difficulté : 5/5**

**Rappel.** Pour trouver ce qui est absorbé, on divise ce qui est utile par le rendement. Voir [la chaîne d'énergie](02-chaine-energie.md).

**Énoncé.** Un tapis demande 1 500 W utiles, 4 000 heures par an. Le kWh coûte 0,20 €. Deux moteurs sont possibles :

| Moteur | Rendement | Prix |
|---|---|---|
| A | 0,70 | 180 € |
| B | 0,85 | 260 € |

De plus, on a remarqué que le tapis tourne à vide 30 % du temps.

1. Pour chaque moteur, calculez l'énergie et le coût d'une année.
2. En combien de temps le moteur B rembourse-t-il ses 80 € de plus ?
3. Avec un détecteur à 60 €, le tapis s'arrête quand il est vide. Quel est le coût annuel avec le moteur A ?
4. On n'a que 80 € à dépenser. Le moteur A est déjà en place : on peut le revendre 180 € pour acheter B, ou acheter le détecteur. Que choisir ?
5. Et si l'on fait les deux ?

**Solution**

1. **A :** $1{,}5 \div 0{,}7 \times 4\,000 \approx 8\,571$ kWh, soit **1 714 €**. **B :** $1{,}5 \div 0{,}85 \times 4\,000 \approx 7\,059$ kWh, soit **1 412 €**.

2. B économise $1\,714 - 1\,412 = 302$ € par an. $80 \div 302 \approx 0{,}26$ an : **environ 3 mois**.

3. Il tourne 70 % du temps : $1\,714 \times 0{,}7 = 1\,200$ €.

4. Le détecteur économise $1\,714 - 1\,200 = 514$ € par an, le moteur B 302 €. On choisit **le détecteur** : il coûte moins, et rapporte plus.

5. $1\,412 \times 0{,}7 \approx 988$ €. Les deux économies ne s'additionnent pas tout à fait : un tapis à l'arrêt ne profite pas d'un bon moteur.

![Coût annuel : 1 714 euros au départ, 1 412 avec le moteur B, 1 200 avec le détecteur, 988 avec les deux](img/source-couts.svg)

**Sur le graphique.**

- **Barre rouge.** La situation de départ.
- **Barre bleue la plus courte.** Le détecteur seul.
- **Interprétation.** Arrêter ce qui ne sert pas rapporte plus que d'améliorer ce qui tourne.

```python run
def yearly_cost(efficiency, share=1.0):
    return 1.5 / efficiency * 4000 * share * 0.20


print("moteur A              :", round(yearly_cost(0.70)), "€")
print("moteur B              :", round(yearly_cost(0.85)), "€")
print("moteur A et détecteur :", round(yearly_cost(0.70, 0.7)), "€")
print("moteur B et détecteur :", round(yearly_cost(0.85, 0.7)), "€")
```

**La leçon.** L'énergie la moins chère, et la moins polluante, est celle que l'on n'utilise pas.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un aspirateur de 800 W marche 30 minutes. Quelle énergie utilise-t-il ?
2. Combien de mégajoules y a-t-il dans 10 kWh ?
3. Deux étages ont des rendements de 0,5 et 0,8. Quel est le rendement total ?
4. Citez une source renouvelable qui n'est pas toujours disponible.
5. Cette question vient du chapitre 2. Quelle fonction assure un interrupteur ?

**Solution**

1. **0,4 kWh**, car $0{,}8 \times 0{,}5 = 0{,}4$. À revoir : [L'énergie](#l-energie).
2. **36 MJ.** À revoir : [Du kilowattheure au joule](#du-kilowattheure-au-joule).
3. **0,4**, car $0{,}5 \times 0{,}8 = 0{,}4$. À revoir : [Le rendement d'une chaîne](#le-rendement-d-une-chaine).
4. **Le soleil** ou **le vent**. À revoir : [D'où vient l'énergie ?](#d-ou-vient-l-energie).
5. **Distribuer.** À revoir : [la chaîne d'énergie](02-chaine-energie.md).

## L'essentiel

- La puissance est un débit, l'énergie est une quantité :
  - $\boldsymbol{E = P \times t}$
- Des kilowatts et des heures donnent des kilowattheures, l'unité de la facture :
  - $\boldsymbol{1 \text{ kWh} = 3{,}6 \text{ MJ}}$
- Les rendements d'une chaîne se multiplient.
- « Renouvelable », « sans CO₂ » et « toujours disponible » sont trois questions différentes.
- Pour économiser, on arrête d'abord ce qui ne sert pas.
- Image mentale : le robinet et le seau. Un filet d'eau oublié finit par remplir une baignoire.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une énergie | kW × heures | Exercice 1 |
| Passer de kWh à MJ | multiplier par 3,6 | Exercice 2 |
| Trouver l'énergie absorbée | utile ÷ rendement | Exercice 3 |
| Calculer un coût | kWh × prix | Exercice 4 |
| Comparer des sources | renouvelable, CO₂, disponibilité | Exercice 5 |
| Vérifier une installation solaire | énergie fournie ≥ énergie utilisée | Exercice 6 |
| Choisir une amélioration | économie par an ÷ prix | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : énergie, conversions et choix d'une source.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : joule, watt et heure.
- [Delphine Chareyron, Hélène Horsin Molinaro et Bernard Multon, *Comment définir le rendement d'un convertisseur d'énergie ?*, École normale supérieure Paris-Saclay, Éduscol, 2021](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/12858/12858-les-chiffres-de-lenergie-comment-definir-le-rendement-dun-convertisseur-denergie-ensps.pdf) : le rendement.

## Vidéos et liens

- [Vidéo — Paul Olivier : l'énergie électrique, calculs et unités](https://youtu.be/whcfTtK7SWM)
- [Vidéo — Paul Olivier : sources d'énergie renouvelables et non renouvelables](https://youtu.be/mv4OjeDs39c)
- [RTE, données sur l'électricité en France](https://www.rte-france.com/)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
