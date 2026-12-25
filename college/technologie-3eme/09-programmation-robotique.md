---
id: Timmy-TEC-3EM-PROB-001
titre: Programmation et robotique — capteurs, actionneurs, boucles ouvertes et fermées
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, programmation, robotique, capteur, actionneur, boucle ouverte, boucle fermée, régulation, Grafcet]
ordre: 9
resume: Un robot ne sait rien faire tout seul. Il faut lui dire quel geste faire, quand passer au suivant, et comment savoir s'il a réussi. Ce cours apprend à découper un travail en étapes, à corriger un écart, à choisir une vitesse sûre, et à calculer si le robot ira assez vite.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [la chaîne d'information](03-chaine-information.md), [signaux et codage](07-signaux-codage-information.md), [objets communicants](08-objets-communicants-iot.md) · **Sert à** : [le projet technique](10-projet-technique-cdcf-maquettage.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · programmer une nouvelle fonctionnalité d'un objet technique : séquences, conditions, boucles, capteurs et actionneurs

**À la fin de ce cours, vous saurez :**

- découper un travail en étapes et en conditions (exercices 1 et 4) ;
- calculer un écart et décider s'il faut corriger (exercice 2) ;
- transformer une distance en tours de roue (exercice 3) ;
- programmer un robot qui suit une ligne et s'arrête à temps (exercices 5 et 6) ;
- calculer une cadence et choisir une amélioration (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un geste, puis une vérification

Vous versez du lait dans un verre. Vous attrapez la bouteille, vous vérifiez que vous la tenez, vous versez, vous vous arrêtez quand le verre est plein. Entre deux gestes, il y a toujours une petite vérification, si naturelle que vous l'oubliez.

Un robot n'a pas ce réflexe. Son programme doit écrire **chaque geste** et **chaque vérification**. Les gestes sont confiés aux actionneurs, les vérifications aux capteurs. Voir [capteurs et actionneurs](../informatique-3eme/08-objets-programmables-capteurs-actionneurs.md).

::: facile
Un geste : le robot ferme sa pince.
Une vérification : le capteur sent l'objet.
Ensuite seulement, le robot lève le bras.
:::

## Des étapes et des passages

Pour un travail long, on dessine d'abord les **étapes**. À chaque instant, le robot se trouve dans une seule étape. Il en sort quand une **condition** devient vraie. En usine, ce dessin a une forme normalisée : le **Grafcet**.

![Les quatre étapes d'un aspirateur robot : nettoyer, contourner, rentrer, charger, avec les conditions de passage](img/robot-etapes.svg)

**Sur le schéma.**

- **Rectangles.** Les étapes : ce que fait le robot.
- **Flèches.** Les conditions : ce qui le fait changer d'étape.
- **Interprétation.** Chaque étape doit avoir une sortie. Sinon, le robot y resterait pour toujours.

::: facile
Le robot fait 1 chose à la fois.
Une condition le fait changer d'étape.
On dessine d'abord, on programme ensuite.
:::

## L'écart, boussole du robot

Le robot compare ce qu'on lui demande, la **consigne**, avec ce qu'il mesure, la **mesure**. La différence s'appelle l'**écart**.

- Un écart nul : tout va bien.
- Un petit écart : on le laisse, sinon le robot corrigerait sans arrêt.
- Un grand écart : il faut corriger.

C'est ainsi que l'on conduit un vélo : on ne corrige pas chaque millimètre, mais on ne laisse pas la roue partir dans le fossé.

::: facile
La consigne : ce que l'on veut.
La mesure : ce que l'on a.
L'écart : ce qui manque.
Si l'écart est grand, le robot corrige.
:::

# Les formules

## L'écart

On note $c$ la consigne, $m$ la mesure et $e$ l'écart :

$$e = c - m$$

On fixe une limite $s$, le **seuil**. On corrige si l'écart dépasse $s$, dans un sens ou dans l'autre.

![Une droite graduée : la consigne au centre, une zone calme de part et d'autre, et deux zones de correction](img/robot-ecart.svg)

**Sur le schéma.**

- **Zone verte.** L'écart est petit, on ne fait rien.
- **Zones orange.** L'écart est trop grand, dans un sens ou dans l'autre.
- **Interprétation.** Avec un seuil trop petit, le robot tremble. Avec un seuil trop grand, il travaille mal.

## Le temps d'un trajet

À la vitesse $v$, un trajet de longueur $d$ dure :

$$t = \frac{d}{v}$$

**Ce que cela représente.**

- **Données.** Un bras parcourt $d = 1{,}2$ m à $v = 0{,}5$ m/s.
- **Résultat.** $t = \dfrac{1{,}2}{0{,}5} = 2{,}4$ s.
- **Interprétation.** Des mètres divisés par des mètres par seconde donnent des secondes. Aux départs et aux arrêts, un vrai robot va moins vite : la durée réelle est un peu plus longue.

## Le temps d'un cycle

Un **cycle** est l'ensemble des gestes qui se répètent. Sa durée est la somme des durées de ses étapes. Pour faire $n$ fois le même cycle de durée $T$, il faut $n \times T$ secondes.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    I["Chaîne d'information<br/>chapitre 3"] --> R["Programmation et robotique<br/>ce cours"]
    C["Objets communicants<br/>chapitre 8"] --> R
    E["Chaîne d'énergie<br/>chapitre 2"] --> R
    R --> P["Projet technique<br/>chapitre 10"]
```

- **Avant.** Le [chapitre 2](02-chaine-energie.md) a donné des muscles au robot, et le [chapitre 3](03-chaine-information.md) lui a donné des sens.
- **Après.** Le programme fait travailler les deux ensemble. Au [chapitre 10](10-projet-technique-cdcf-maquettage.md), on vérifie que le tout répond au besoin.

# Exemple travaillé

**La situation.** Un robot attrape des cartons avec des ventouses, et les pose sur une palette. Les ventouses tiennent grâce à une dépression : on demande 60 000 pascals, avec un seuil de 2 000. Une palette compte 60 cartons, et elle doit être finie en 10 minutes.

**Étape 1, écrire les étapes d'un carton.**

| Étape | Geste | On passe à la suite quand… |
|---|---|---|
| 1 | aller au-dessus du carton | la position est atteinte |
| 2 | aspirer | la dépression est bonne |
| 3 | porter le carton | la position est atteinte |
| 4 | souffler et poser | la dépression est nulle |

**Étape 2, vérifier la prise.** Le capteur mesure 55 000 pascals.

$$e = 60\,000 - 55\,000 = 5\,000 \text{ Pa}$$

C'est plus que 2 000 : le robot **ne lève pas** le carton. Il continue d'aspirer. À 59 000 pascals, l'écart n'est plus que de 1 000 : il peut lever.

**Étape 3, calculer un cycle.** L'aller et le retour font 1,2 m en tout, à 0,5 m/s : 2,4 s. La prise dure 0,8 s, la dépose aussi.

$$T = 2{,}4 + 0{,}8 + 0{,}8 = 4 \text{ s}$$

**Étape 4, calculer la palette.** $60 \times 4 = 240$ s, soit 4 minutes.

**Étape 5, conclure.** Il reste 6 minutes sur les 10. Cette **marge** servira aux changements de palette et aux petits incidents.

```python run
TARGET, LIMIT = 60000, 2000
for pressure in (30000, 55000, 59000, 60500):
    gap = TARGET - pressure
    action = "lever" if abs(gap) <= LIMIT else "attendre"
    print(f"mesure {pressure} Pa, écart {gap} Pa : {action}")

cycle = 1.2 / 0.5 + 0.8 + 0.8
print("palette :", round(60 * cycle), "s ; marge :", round(600 - 60 * cycle), "s")
```

# Pièges classiques

> **Piège classique** : enchaîner les gestes sans vérifier.
>
> **Copie fautive.** « Aspirer 0,8 seconde, puis lever. »
>
> **Diagnostic.** Si une ventouse est percée, le carton reste en bas, ou tombe en route.
>
> **Correction.** « Aspirer **jusqu'à** la bonne dépression, puis lever. »

> **Piège n°2** : oublier les écarts négatifs.
>
> **Copie fautive.** « $e = -5\,000$, c'est plus petit que 2 000, donc rien à faire. »
>
> **Diagnostic.** La mesure dépasse la consigne de 5 000. L'écart est grand, dans l'autre sens.
>
> **Correction.** On compare 5 000, sans le signe, avec le seuil.

> **Piège n°3** : mélanger les unités.
>
> **Copie fautive.** « Écart 0,05, seuil 2 000 : tout va bien. »
>
> **Diagnostic.** L'écart est en bars, le seuil en pascals.
>
> **Correction.** 0,05 bar vaut 5 000 pascals : il faut corriger.

> **Piège n°4** : oublier une sortie d'étape.
>
> **Copie fautive.** « Étape : chercher la base. Fin quand la base est trouvée. »
>
> **Diagnostic.** Si la base est débranchée, le robot cherche jusqu'à vider sa batterie.
>
> **Correction.** On ajoute une seconde sortie : « après 5 minutes, s'arrêter et sonner ».

> **Piège n°5** : croire le robot arrêté dès qu'il voit l'obstacle.
>
> **Copie fautive.** « Le capteur voit à 30 cm, donc le robot s'arrête à 30 cm. »
>
> **Diagnostic.** Il avance encore pendant qu'il décide, puis pendant qu'il freine.
>
> **Correction.** On additionne ces deux distances. C'est l'exercice 6.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Remettre dans l'ordre

**Difficulté : 1/5**

**Énoncé.** Une machine à café suit ces six actions, données dans le désordre. Remettez-les dans l'ordre. Lesquelles sont des vérifications ?

- verser le café ;
- vérifier que l'eau est chaude ;
- chauffer l'eau ;
- vérifier qu'une tasse est là ;
- afficher « prêt » ;
- vérifier que la tasse est pleine.

**Solution**

1. **vérifier** qu'une tasse est là ;
2. chauffer l'eau ;
3. **vérifier** que l'eau est chaude ;
4. verser le café ;
5. **vérifier** que la tasse est pleine ;
6. afficher « prêt ».

On peut aussi chauffer l'eau avant de vérifier la tasse. Mais on ne verse **jamais** avant les deux premières vérifications.

## Exercice 2 — Corriger ou laisser ?

**Difficulté : 2/5**

**Énoncé.** La consigne est de 60 000 pascals, le seuil de 2 000. Complétez.

| Mesure (Pa) | 55 000 | 59 000 | 60 000 | 63 000 |
|---|---|---|---|---|
| Écart (Pa) | | | | |
| Corriger ? | | | | |

**Solution**

| Mesure (Pa) | 55 000 | 59 000 | 60 000 | 63 000 |
|---|---|---|---|---|
| Écart (Pa) | 5 000 | 1 000 | 0 | −3 000 |
| Corriger ? | oui | non | non | oui |

Dans le premier cas, il faut aspirer davantage. Dans le dernier, il faut aspirer moins : on gaspille de l'énergie.

## Exercice 3 — Avancer d'un mètre

**Difficulté : 2/5**

**Énoncé.** Les roues d'un robot ont un diamètre de 6,5 cm. À chaque tour complet, il avance de la longueur du tour de la roue. Un capteur compte 20 repères par tour.

1. De combien avance-t-il en un tour ?
2. Combien de tours pour avancer d'un mètre ?
3. Combien de repères le programme doit-il compter ?
4. En réalité, le robot avance de 97 cm. Donnez une explication.

**Solution**

1. Le tour d'un cercle mesure $\pi \times D = \pi \times 6{,}5 \approx 20{,}4$ cm.
2. $100 \div 20{,}4 \approx 4{,}9$ tours.
3. $4{,}9 \times 20 = 98$ repères.
4. Les roues ont un peu **glissé**, ou leur diamètre est un peu plus petit que prévu. Compter les tours ne dit pas où est vraiment le robot. Un capteur de distance le dirait mieux.

## Exercice 4 — L'aspirateur robot

**Difficulté : 3/5**

**Énoncé.** Reprenez le schéma des étapes. La batterie est faible en dessous de 15 %, et pleine à 100 %.

1. Le robot nettoie, et rencontre un pied de chaise. Que fait-il ? Et après ?
2. Il nettoie, et sa batterie passe à 14 %. Que fait-il ?
3. Les deux arrivent en même temps. Quelle condition faut-il tester en premier ?
4. Pourquoi repartir à 100 % et non à 16 % ?

**Solution**

1. Il passe à l'étape **contourner**, puis revient à **nettoyer** quand la voie est libre.
2. Il passe à l'étape **rentrer**.
3. **L'obstacle.** Un robot qui rentre sans contourner la chaise fonce dedans. On évite d'abord, puis on teste la batterie.
4. À 16 %, il repartirait, tomberait à 14 % en quelques minutes, et rentrerait aussitôt. C'est la même idée que les deux seuils du thermostat.

```python run
def next_step(step, obstacle, battery, at_base):
    if step == "nettoyer" and obstacle:
        return "contourner"
    if step == "contourner" and not obstacle:
        return "nettoyer"
    if step == "nettoyer" and battery < 15:
        return "rentrer"
    if step == "rentrer" and at_base:
        return "charger"
    if step == "charger" and battery == 100:
        return "nettoyer"
    return step


step = "nettoyer"
for event in ((False, 60, False), (True, 14, False), (False, 14, False),
              (False, 14, False), (False, 13, True), (False, 100, True)):
    step = next_step(step, *event)
    way = "obstacle" if event[0] else "voie libre"
    print(f"{way}, batterie {event[1]} % : {step}")
```

## Exercice 5 — Suivre une ligne

**Difficulté : 3/5**

**Énoncé.** Un robot suit une ligne noire. Il a deux capteurs dirigés vers le sol, un de chaque côté de la ligne. Chacun donne 1 quand il voit du noir.

![Un robot vu de dessus : la ligne noire passe entre ses deux capteurs, puis dévie vers la gauche](img/robot-ligne.svg)

1. Que signifie « gauche = 0, droite = 0 » ? Que doit faire le robot ?
2. Le capteur gauche voit du noir. De quel côté tourner ?
3. Complétez le tableau des quatre cas.
4. Le robot arrive trop vite dans un virage, et perd la ligne. Que lisent ses capteurs ? Quel est le problème ?

**Solution**

1. La ligne passe **entre** les capteurs. Il va tout droit.
2. **À gauche** : la ligne est partie de ce côté.
3. Quatre cas, car $2 \times 2 = 4$ :

| Gauche | Droite | Action |
|---|---|---|
| 0 | 0 | tout droit |
| 1 | 0 | tourner à gauche |
| 0 | 1 | tourner à droite |
| 1 | 1 | croisement : s'arrêter |

4. Il lit 0 et 0, comme si tout allait bien, et part **tout droit**. On peut ralentir, ou ajouter un troisième capteur au centre : il doit toujours voir la ligne.

## Exercice 6 — S'arrêter à temps

**Difficulté : 4/5**

**Énoncé.** Un capteur voit les obstacles à 30 cm. Le programme le lit tous les dixièmes de seconde. On a mesuré la distance de freinage :

| Vitesse (m/s) | 0,5 | 0,75 | 1 |
|---|---|---|---|
| Freinage (cm) | 10 | 22,5 | 40 |

1. Au pire, l'obstacle apparaît juste après une lecture. Quelle distance le robot parcourt-il avant la lecture suivante, à 0,5 m/s ?
2. Calculez la distance totale d'arrêt pour chaque vitesse.
3. Quelle vitesse choisir ?
4. La vitesse double de 0,5 à 1 m/s. La distance de freinage double-t-elle ?

**Solution**

1. $0{,}5 \times 0{,}1 = 0{,}05$ m, soit **5 cm**.

2. On ajoute la distance parcourue avant la lecture et le freinage :

| Vitesse (m/s) | 0,5 | 0,75 | 1 |
|---|---|---|---|
| Avant la lecture (cm) | 5 | 7,5 | 10 |
| Freinage (cm) | 10 | 22,5 | 40 |
| Total (cm) | 15 | 30 | 50 |

3. **0,5 m/s.** À 0,75, le robot s'arrête exactement à 30 cm : il touche l'obstacle. Au moindre retard, il le heurte.

4. **Non, elle est multipliée par 4.** C'est pareil en voiture : rouler deux fois plus vite demande quatre fois plus de place pour freiner.

## Exercice 7 — Un robot pour trois lignes (exercice pivot : projet technique)

**Difficulté : 5/5**

**Rappel.** Une part en pourcentage se calcule en divisant par le total, puis en multipliant par 100. Voir [proportionnalité et pourcentages](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md).

**Énoncé.** Le robot de l'exemple met 4 s par carton, et une palette compte 60 cartons. Un client veut qu'il serve **trois lignes** à la fois. Chaque ligne demande une palette toutes les 10 minutes. Changer de palette prend 30 s, pendant lesquelles le robot attend.

1. Le robot actuel suffit-il ?
2. **Idée A.** On le fait aller à 0,8 m/s au lieu de 0,5. Calculez le nouveau cycle, puis le temps total.
3. **Idée B.** On garde 0,8 m/s, et une pince prend **deux cartons à la fois**. Chaque cycle dure alors 0,4 s de plus. Calculez le temps total.
4. On veut garder au moins 20 % de marge. Que conseillez-vous ?
5. Que faut-il encore vérifier avant d'acheter ?

**Solution**

1. Une palette : $60 \times 4 + 30 = 270$ s. Trois palettes : $3 \times 270 = 810$ s, pour 600 s disponibles. **Non.**

2. Trajet : $1{,}2 \div 0{,}8 = 1{,}5$ s. Cycle : $1{,}5 + 0{,}8 + 0{,}8 = 3{,}1$ s. Palette : $60 \times 3{,}1 + 30 = 216$ s. Trois palettes : $3 \times 216 = 648$ s. **Encore trop long.**

3. Cycle : $3{,}1 + 0{,}4 = 3{,}5$ s pour deux cartons, donc 30 cycles. Palette : $30 \times 3{,}5 + 30 = 135$ s. Trois palettes : $3 \times 135 = 405$ s.

4. Marge de l'idée B : $600 - 405 = 195$ s, soit $195 \div 600 = 32{,}5$ %. C'est plus que 20 % : **on conseille B**.

5. Les ventouses portent-elles deux cartons ? Le bras supporte-t-il ce poids à cette vitesse ? La distance d'arrêt reste-t-elle sûre pour les personnes ? L'exercice 6 rappelle qu'elle grandit vite avec la vitesse.

![Temps pour trois palettes : 810 secondes au départ, 648 avec l'idée A, 405 avec l'idée B ; la limite est de 600 secondes](img/robot-cadence.svg)

**Sur le graphique.**

- **Trait orange.** Les 600 secondes disponibles.
- **Barres.** Seule la troisième passe.
- **Interprétation.** Faire moins de voyages rapporte plus que voyager plus vite.

```python run
def total_time(speed, boxes_per_trip, extra=0):
    cycle = 1.2 / speed + 0.8 + 0.8 + extra
    return 3 * (60 / boxes_per_trip * cycle + 30)


for name, seconds in (("départ", total_time(0.5, 1)),
                      ("idée A", total_time(0.8, 1)),
                      ("idée B", total_time(0.8, 2, extra=0.4))):
    margin = f"{100 * (600 - seconds) / 600:.1f}".replace(".", ",")
    print(f"{name} : {seconds:.0f} s, marge {margin} %")
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que faut-il écrire entre deux gestes d'un robot ?
2. Consigne 20 degrés, mesure 23 degrés, seuil 2 degrés. Faut-il corriger ?
3. Un bras parcourt 0,9 m à 0,3 m/s. Combien de temps met-il ?
4. Pourquoi un robot ne s'arrête-t-il pas dès qu'il voit un obstacle ?
5. Cette question vient du chapitre 8. Une pile de 1 000 mAh alimente un objet qui utilise 0,1 mAh par heure. Combien de temps dure-t-elle ?

**Solution**

1. **Une vérification.** À revoir : [Un geste, puis une vérification](#un-geste-puis-une-verification).
2. **Oui** : l'écart est de −3 degrés, et 3 dépasse 2. À revoir : [L'écart](#l-ecart).
3. **3 secondes.** À revoir : [Le temps d'un trajet](#le-temps-d-un-trajet).
4. **Il avance encore** en attendant la lecture, puis en freinant. À revoir : l'exercice 6.
5. **10 000 heures**, soit un peu plus d'un an. À revoir : [objets communicants](08-objets-communicants-iot.md).

## L'essentiel

- Un programme de robot alterne un geste et une vérification.
- On dessine les étapes et les conditions de passage avant de programmer.
- L'écart guide la correction, et le seuil évite de corriger sans arrêt :
  - $\boldsymbol{e = c - m}$
- La durée d'un trajet entre dans le temps de cycle :
  - $\boldsymbol{t = \dfrac{d}{v}}$
- La distance d'arrêt grandit beaucoup plus vite que la vitesse.
- Image mentale : conduire un vélo. On regarde la route, on corrige un peu, et l'on freine avant le mur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire un programme de robot | étapes et conditions de passage | Exercice 4 |
| Décider de corriger | écart sans son signe, comparé au seuil | Exercice 2 |
| Compter des tours de roue | distance ÷ (π × diamètre) | Exercice 3 |
| Vérifier un arrêt | distance avant lecture + freinage | Exercice 6 |
| Calculer une cadence | nombre de cycles × durée d'un cycle | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : programmation d'un objet technique.
- [Éduscol, *Algorithmique et programmation au cycle 4*](https://cache.media.eduscol.education.fr/file/Algorithmique_et_programmation/67/9/RA16_C4_MATH_algorithmique_et_programmation_N.D_551679.pdf) : séquences, conditions et boucles.
- [Éduscol, sciences et techniques industrielles, *Corrections des asservissements*, p. 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/3327/3327-2-document-ressource-les-systemes-asservis-lineraires-rnr-sti.pdf) : surveiller et corriger la sortie (niveau supérieur).

## Vidéos et liens

- [Vidéo — Hanane Noreddine : la détection dans un robot suiveur de ligne](https://youtu.be/gAhbudE9QM4)
- [Vidéo — CY Robotique : comment fonctionne un aspirateur robot ?](https://youtu.be/kWERhB0OZIE)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
