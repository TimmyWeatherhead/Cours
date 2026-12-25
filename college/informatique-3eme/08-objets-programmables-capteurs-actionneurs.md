---
id: Timmy-NSI-3EM-OBJ-008
titre: Programmer un objet : capteurs et actionneurs
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, objet programmable, capteur, actionneur, boucle ouverte, boucle fermée, automate, M221, robot]
ordre: 8
resume: Une porte qui s'ouvre devant vous, un radiateur qui s'arrête quand il fait bon, un robot qui empile des cartons. Tous ces objets font la même chose, des centaines de fois par seconde. Ils regardent, ils décident, ils agissent. Ce cours apprend à écrire leur programme, et à prévoir ce qui peut mal tourner.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [de Scratch à Python](05-scratch-vers-python.md), [recherche et tri](07-recherche-tri-algorithmes.md) · **Sert à** : [réseaux et objets communicants](09-reseaux-web-objets-communicants.md), [chaîne d'information](../technologie-3eme/03-chaine-information.md), [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · chaîne d'information et programmation : capteurs, microcontrôleur, actionneurs, entrées et sorties d'un programme

**À la fin de ce cours, vous saurez :**

- distinguer un capteur d'un actionneur (exercice 1) ;
- reconnaître un objet qui vérifie son résultat (exercice 2) ;
- écrire le programme d'une veilleuse et d'un thermostat (exercices 3 et 4) ;
- compter des objets sans en compter un deux fois (exercice 5) ;
- prévoir une panne et calculer une cadence (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Regarder, décider, agir

Vous traversez une rue. Vos yeux regardent, votre cerveau décide, vos jambes agissent. Un objet programmable fait pareil.

- **Le capteur** regarde. Il transforme ce qu'il mesure en signal électrique : une lumière, une chaleur, une présence.
- **Le programme** décide. Il tourne dans une petite puce, le **microcontrôleur**, ou dans un **automate** en usine.
- **L'actionneur** agit : un moteur, une lampe, un haut-parleur.

![Une boucle : le capteur envoie un signal au programme, le programme commande l'actionneur, l'actionneur change le monde, et le capteur le voit](img/objets-boucle.svg)

**Sur le schéma.**

- **Flèches bleues.** L'information entre dans le programme.
- **Flèches orange.** L'ordre sort du programme.
- **Interprétation.** L'action change le monde, et le capteur voit ce changement. L'objet recommence sans arrêt.

::: facile
Le **capteur** regarde.
Le **programme** décide.
L'**actionneur** agit.
Puis tout recommence.
:::

## Oui ou non, ou bien combien

Certains capteurs répondent seulement par oui ou par non : un bouton est appuyé ou non. On dit **tout ou rien**. Le programme lit 1 ou 0.

D'autres donnent une valeur : une température, une luminosité, une distance. On dit **analogique**. Le programme lit un nombre, par exemple entre 0 et 1 023.

::: facile
Un bouton répond par oui ou par non.
Un thermomètre donne un nombre.
Il y a donc 2 sortes de capteurs.
:::

## Vérifier, ou ne pas vérifier

Un grille-pain chauffe deux minutes, puis il s'arrête. Il ne regarde jamais le pain. Si l'appareil est déjà chaud, le pain brûle. On dit que l'objet travaille en **boucle ouverte**.

Un radiateur avec thermostat mesure la température de la pièce. S'il fait assez chaud, il s'arrête. Si quelqu'un ouvre la fenêtre, il repart. C'est une **boucle fermée** : le résultat revient au programme.

![En haut, le grille-pain agit sans regarder le résultat ; en bas, le radiateur mesure la température et cette mesure revient au programme](img/objets-boucles.svg)

**Sur le schéma.**

- **En haut.** L'ordre part, et personne ne regarde le pain.
- **En bas.** La flèche verte ramène la mesure au programme.
- **Interprétation.** Cette flèche de retour permet de corriger. Elle coûte un capteur de plus.

::: facile
Boucle ouverte : on agit, sans regarder le résultat.
Boucle fermée : on agit, on regarde, on corrige.
:::

# Les formules

## Le programme type

Presque tous les objets programmables suivent le même plan :

```text
préparer : tout éteindre
répéter indéfiniment
    lire les capteurs
    décider
    commander les actionneurs
fin répéter
```

C'est l'un des rares cas où une boucle sans fin est voulue. L'objet s'arrête quand on coupe le courant.

## Lire un capteur analogique

Une petite carte comme la `micro:bit` mesure une tension entre 0 et 3,3 volts. Elle la transforme en un nombre $N$ entre 0 et 1 023. Il y a proportionnalité. Le pourcentage $P$ vaut :

$$P = \frac{N \times 100}{1\,023}$$

**Ce que cela représente.**

- **Données.** Un capteur de lumière donne $N = 300$.
- **Résultat.** $P = \dfrac{300 \times 100}{1\,023} \approx 29$ %.
- **Interprétation.** La pièce est plutôt sombre. Pourquoi 1 023 ? La carte écrit le nombre avec 10 bits, et $2^{10} = 1\,024$ valeurs vont de 0 à 1 023.

## Compter les passages

Quand un carton passe devant un capteur, le programme le lit des dizaines de fois : 1, 1, 1, 1… Il faut compter **un seul** carton. On compte donc les changements de 0 à 1, et non les 1. Ce changement s'appelle un **front montant**.

![Signal d'un capteur : 0, puis trois 1, deux 0, deux 1, un 0, un 1, un 0 ; trois flèches marquent les passages de 0 à 1](img/objets-fronts.svg)

**Sur le graphique.**

- **Ligne bleue.** Ce que lit le capteur au fil du temps.
- **Flèches orange.** Les fronts montants.
- **Interprétation.** Il y a six lectures à 1, mais seulement trois cartons.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Python<br/>chapitre 5"] --> O["Objets programmables<br/>ce cours"]
    T["Chaîne d'information<br/>technologie"] --> O
    O --> R["Réseaux<br/>chapitre 9"]
    O --> B["Robotique<br/>technologie"]
```

- **Avant.** Les conditions et les boucles des chapitres [3](03-algorithmes-sequence-condition.md) et [4](04-boucles-variables.md) deviennent ici des gestes réels.
- **Après.** Au [chapitre 9](09-reseaux-web-objets-communicants.md), les objets se parlent entre eux.

# Exemple travaillé

**La situation.** Une barrière ferme l'entrée d'un parking. Un capteur se trouve **devant** la barrière, un autre **dessous**. Écrivons le programme.

**Étape 1, lister les entrées et les sorties.**

| Élément | Rôle | Valeurs |
|---|---|---|
| capteur devant | entrée | 1 si une voiture est là, 0 sinon |
| capteur dessous | entrée | 1 si une voiture est là, 0 sinon |
| barrière | sortie | haute ou basse |

**Étape 2, écrire une première version.** « Si une voiture est devant, lever la barrière. Sinon, la baisser. »

**Étape 3, l'essayer dans sa tête.** La voiture avance. Elle quitte le premier capteur alors qu'elle est encore **sous** la barrière. Le programme baisse la barrière sur le toit de la voiture !

**Étape 4, corriger.** Il faut garder la barrière haute tant que l'un des deux capteurs voit la voiture.

```text
répéter indéfiniment
    si devant = 1 ou dessous = 1 alors
        barrière ← haute
    sinon
        barrière ← basse
    fin si
fin répéter
```

**Étape 5, comparer les deux versions.** Le programme rejoue le passage d'une voiture, instant par instant.

```python run
moments = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]   # (devant, dessous)
for front, under in moments:
    first = "haute" if front == 1 else "basse"
    second = "haute" if front == 1 or under == 1 else "basse"
    danger = "DANGER" if under == 1 and first == "basse" else ""
    print(front, under, ": version 1", first, "; version 2", second, danger)
```

**Étape 6, conclure.** La version 2 est sûre dans ce cas. Avant de l'installer, il faut encore se demander : « et si un capteur tombe en panne ? ». C'est le sujet de l'exercice 6.

# Pièges classiques

> **Piège classique** : confondre capteur et actionneur.
>
> **Copie fautive.** « Le bouton est un actionneur, car on agit dessus. »
>
> **Diagnostic.** On regarde du côté de l'objet, et non du nôtre. Le bouton informe l'objet.
>
> **Correction.** Le bouton est un **capteur**. La sonnette qu'il déclenche est l'actionneur.

> **Piège n°2** : compter les lectures au lieu des objets.
>
> **Copie fautive.** « Si capteur = 1, ajouter 1 au compteur. »
>
> **Diagnostic.** Un carton qui reste une seconde devant le capteur est compté des dizaines de fois.
>
> **Correction.** On compte seulement quand le capteur **passe** de 0 à 1.

> **Piège n°3** : attendre pour toujours.
>
> **Copie fautive.** « Tant que capteur = 0, attendre. »
>
> **Diagnostic.** Si le capteur est cassé, le programme reste bloqué, sans prévenir personne.
>
> **Correction.** On ajoute une durée maximale, puis une alarme.

> **Piège n°4** : utiliser un seul seuil.
>
> **Copie fautive.** « En dessous de 19 degrés, chauffer. Sinon, arrêter. »
>
> **Diagnostic.** À 19 degrés environ, le chauffage s'allume et s'éteint sans cesse. Il s'use.
>
> **Correction.** Deux seuils : allumer sous 19, éteindre à 20.

> **Piège n°5** : oublier l'état de départ.
>
> **Copie fautive.** Le programme commence tout de suite par la boucle.
>
> **Diagnostic.** Après une coupure de courant, un moteur peut repartir alors que quelqu'un est à côté.
>
> **Correction.** La première action est : tout éteindre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Capteur ou actionneur ?

**Difficulté : 1/5**

**Énoncé.** Classez ces éléments d'un téléphone : micro, haut-parleur, écran qui affiche, dalle tactile, vibreur, capteur de lumière, appareil photo.

**Solution**

- **Capteurs :** micro, dalle tactile, capteur de lumière, appareil photo. Ils informent le téléphone.
- **Actionneurs :** haut-parleur, écran qui affiche, vibreur. Ils agissent vers l'extérieur.

L'écran d'un téléphone réunit donc les deux : il montre, et il sent le doigt.

## Exercice 2 — Est-ce que l'objet vérifie ?

**Difficulté : 2/5**

**Énoncé.** Pour chaque objet, dites s'il travaille en boucle ouverte ou fermée.

1. Un arrosage qui se lance chaque jour à 7 heures pendant 10 minutes.
2. Un four qui garde 180 degrés.
3. Un feu rouge qui change toutes les 40 secondes.
4. Un robinet automatique qui coule tant que les mains sont dessous.

Comment améliorer le premier ?

**Solution**

1. **Ouverte.** Il arrose même quand il pleut.
2. **Fermée.** Un thermomètre mesure la température du four.
3. **Ouverte.** Il ne regarde pas s'il y a des voitures.
4. **Fermée.** Un capteur regarde en permanence si les mains sont là.

Pour améliorer l'arrosage, on ajoute un capteur d'humidité dans le sol. On arrose tant que la terre est sèche.

## Exercice 3 — La veilleuse

**Difficulté : 2/5**

**Énoncé.** Une veilleuse doit s'allumer quand il fait sombre. Son capteur de lumière donne un nombre de 0 (noir) à 1 023 (plein soleil). On choisit le seuil de 300.

1. Écrivez l'algorithme.
2. Que fait la veilleuse pour 120, 299, 300 et 800 ?
3. Un enfant trouve qu'elle s'allume trop tôt le soir. Faut-il augmenter ou diminuer le seuil ?

**Solution**

1. Un test, dans une boucle sans fin :

```text
répéter indéfiniment
    si lumière < 300 alors
        allumer
    sinon
        éteindre
    fin si
fin répéter
```

2. 120 : **allumée**. 299 : **allumée**. 300 : **éteinte**, car 300 n'est pas plus petit que 300. 800 : **éteinte**.
3. **Le diminuer.** Avec un seuil de 200, il doit faire plus sombre pour qu'elle s'allume.

## Exercice 4 — Le thermostat à deux seuils

**Difficulté : 3/5**

**Énoncé.** Quand le chauffage est éteint, une pièce perd 0,1 degré par minute. Quand il est allumé, elle gagne 0,2 degré par minute. On compare deux programmes pendant une heure, en partant de 19,5 degrés.

- **Programme A.** Allumer en dessous de 19 degrés, éteindre sinon.
- **Programme B.** Allumer en dessous de 19 degrés, éteindre à partir de 20 degrés. Entre les deux, ne rien changer.

1. Pourquoi le programme A s'allume-t-il sans arrêt ?
2. Écrivez le test du programme B.
3. Lancez la simulation. Combien de fois chaque programme allume-t-il le chauffage ?

**Solution**

1. À 18,9 degrés, il allume. Une minute plus tard, il fait 19,1 : il éteint. Deux minutes plus tard, il fait de nouveau 18,9.

2. Deux tests, et rien entre les deux :

```text
si température < 19 alors
    chauffage ← allumé
fin si
si température ≥ 20 alors
    chauffage ← éteint
fin si
```

3. Le programme A allume **18 fois**, le programme B **3 fois**.

```python run
def count_starts(stop_at):
    temperature = 195          # en dixièmes de degré
    heating = False
    starts = 0
    for minute in range(60):
        if temperature < 190 and not heating:
            heating = True
            starts = starts + 1
        elif temperature >= stop_at:
            heating = False
        temperature = temperature + (2 if heating else -1)
    return starts


print("programme A :", count_starts(190), "allumages")
print("programme B :", count_starts(200), "allumages")
```

![Température pendant une heure avec le programme B : elle descend jusqu'à 18,9, remonte à 20,1, et recommence trois fois](img/objets-thermostat.svg)

**Sur le graphique.**

- **Traits rouges.** Le chauffage est allumé. **Traits bleus.** Il est éteint.
- **Lignes pointillées.** Les deux seuils.
- **Interprétation.** La température varie un peu plus, mais le chauffage travaille tranquillement.

## Exercice 5 — Compter sans se tromper

**Difficulté : 3/5**

**Énoncé.** Un capteur regarde un tapis. Il donne : 0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0.

1. Combien de cartons compte un programme qui ajoute 1 à chaque lecture égale à 1 ?
2. Combien de cartons sont vraiment passés ?
3. Quelle variable faut-il ajouter ? Écrivez le test.
4. Deux cartons passent collés l'un à l'autre. Que voit le capteur ?

**Solution**

1. **6**, car il y a six lectures à 1.
2. **3**, car il y a trois groupes de 1.
3. Il faut retenir la **lecture précédente** :

```text
si capteur = 1 et précédent = 0 alors
    compteur ← compteur + 1
fin si
précédent ← capteur
```

4. Il voit un seul long carton, et n'en compte **qu'un**. Le programme n'y peut rien : il faut écarter les cartons, par exemple avec un second tapis plus rapide.

```python run
readings = [0, 1, 1, 1, 0, 0, 1, 1, 0, 1, 0]
previous = 0
boxes = 0
for reading in readings:
    if reading == 1 and previous == 0:
        boxes = boxes + 1
    previous = reading
print("lectures à 1 :", sum(readings))
print("cartons :", boxes)
```

## Exercice 6 — Ne pas attendre pour toujours

**Difficulté : 4/5**

**Énoncé.** Un robot attrape un carton avec une ventouse. Un capteur donne 1 quand le carton est bien collé. Le programme le lit tous les dixièmes de seconde. Il attend au plus 5 secondes, puis il sonne l'alarme.

1. Combien de lectures le programme fait-il au maximum ?
2. Écrivez l'algorithme. Il faut deux raisons de sortir de la boucle.
3. Comment sait-on, après la boucle, laquelle des deux a joué ?
4. Citez deux pannes qui déclenchent l'alarme.

**Solution**

1. $5 \div 0{,}1 = 50$ lectures.

2. On continue tant que le carton n'est pas collé **et** qu'il reste du temps :

```text
lectures ← 0
tant que collé = 0 et lectures < 50
    attendre 0,1 seconde
    lectures ← lectures + 1
fin tant que
si collé = 1 alors
    soulever
sinon
    sonner l'alarme
fin si
```

3. On regarde le capteur une dernière fois, avec le « si ». On ne soulève **jamais** sans cette vérification.

4. Une ventouse percée, un carton absent, un fil du capteur coupé, une pompe arrêtée.

```python run
def grab(sticks_after):
    """Nombre de lectures avant que le carton colle ; None = jamais."""
    count = 0
    stuck = False
    while not stuck and count < 50:
        count = count + 1
        stuck = sticks_after is not None and count >= sticks_after
    seconds = str(count / 10).replace(".", ",")
    return f"{'soulever' if stuck else 'ALARME'} après {seconds} s"


print("cas normal :", grab(8))
print("cas lent   :", grab(35))
print("panne      :", grab(None))
```

## Exercice 7 — Régler la cellule de palettisation (exercice pivot : robotique)

**Difficulté : 5/5**

**Rappel.** Une boucle dans une boucle multiplie les tours. Voir l'exercice 7 du cours [boucles et variables](04-boucles-variables.md).

**Énoncé.** Un robot remplit une palette de 5 couches de 12 cartons. Il met 2,5 secondes par carton. Entre deux couches, il pose une feuille de carton : 10 secondes. Il travaille 8 heures par jour.

1. Combien de feuilles pose-t-il entre les couches ? Combien de temps prend une palette ?
2. Combien de palettes complètes fait-il en une journée ?
3. On peut acheter une seule amélioration. **A** : 2 secondes par carton. **B** : 5 secondes par feuille. Laquelle choisir ?
4. Avec l'amélioration A, environ 5 cartons tombent chaque jour, et chaque chute arrête le robot 10 minutes. On peut ajouter un capteur qui vérifie la ventouse : plus aucune chute, mais 0,2 seconde de plus par carton. Est-ce rentable ?

**Solution**

1. Entre 5 couches, il y a **4 feuilles**, comme il y a 4 espaces entre 5 doigts. Durée :

$$T = 5 \times 12 \times 2{,}5 + 4 \times 10 = 150 + 40 = 190 \text{ s}$$

2. Huit heures font $8 \times 3\,600 = 28\,800$ secondes. $28\,800 \div 190 \approx 151{,}6$ : **151 palettes** complètes.

3. **A** : $60 \times 2 + 40 = 160$ s, soit 180 palettes. **B** : $150 + 4 \times 5 = 170$ s, soit 169 palettes. On choisit **A** : le temps des cartons pèse bien plus que celui des feuilles.

4. **Sans capteur.** On perd $5 \times 600 = 3\,000$ secondes. Il reste $28\,800 - 3\,000 = 25\,800$ secondes, et $25\,800 \div 160 \approx 161{,}3$ : 161 palettes.

   **Avec capteur.** Une palette dure $60 \times 2{,}2 + 40 = 172$ s, et $28\,800 \div 172 \approx 167{,}4$ : 167 palettes.

   **Oui, le capteur est rentable** : 6 palettes de plus par jour, et personne n'est sous un carton qui tombe.

```python run
DAY = 8 * 3600       # secondes


def pallets(per_box, per_sheet, lost=0):
    duration = 5 * 12 * per_box + 4 * per_sheet
    return int((DAY - lost) // duration)


print("au départ        :", pallets(2.5, 10))
print("amélioration A   :", pallets(2, 10))
print("amélioration B   :", pallets(2.5, 5))
print("A avec 5 chutes  :", pallets(2, 10, lost=5 * 600))
print("A avec capteur   :", pallets(2.2, 10))
```

**La leçon.** Vérifier prend un peu de temps à chaque carton. Ne pas vérifier en fait perdre beaucoup, d'un seul coup.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un détecteur de fumée contient un capteur et un actionneur. Lesquels ?
2. Une machine à laver rince pendant 6 minutes, quoi qu'il arrive. Boucle ouverte ou fermée ?
3. Un capteur donne 0, 1, 1, 0, 1, 1, 1. Combien d'objets sont passés ?
4. Pourquoi prévoir une durée maximale quand on attend un capteur ?
5. Cette question vient du chapitre 7. On cherche dans une liste triée de 100 valeurs, en coupant en deux. Combien de questions au pire ?

**Solution**

1. **Capteur :** la cellule qui détecte la fumée. **Actionneur :** la sirène. À revoir : [Regarder, décider, agir](#regarder-decider-agir).
2. **Ouverte** : elle ne vérifie pas s'il reste du savon. À revoir : [Vérifier, ou ne pas vérifier](#verifier-ou-ne-pas-verifier).
3. **Deux.** À revoir : [Compter les passages](#compter-les-passages).
4. **Pour ne pas rester bloqué** si le capteur est en panne. À revoir : l'exercice 6.
5. **7 questions**, car $2^7 - 1 = 127$. À revoir : [recherche et tri](07-recherche-tri-algorithmes.md).

## L'essentiel

- Un objet programmable regarde avec ses capteurs, décide avec son programme, agit avec ses actionneurs.
- Un capteur tout ou rien donne 0 ou 1, un capteur analogique donne un nombre.
- En boucle fermée, le résultat est mesuré, et le programme corrige.
- Pour compter des objets, on compte les passages de 0 à 1.
- Toute attente a une durée maximale.
- Image mentale : les yeux, le cerveau, les jambes. Et l'on regarde encore pendant que l'on traverse.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Classer un élément | il informe l'objet : capteur ; il agit : actionneur | Exercice 1 |
| Savoir si l'objet peut corriger | chercher la mesure du résultat | Exercice 2 |
| Convertir une lecture en pourcentage | $P = N \times 100 \div 1\,023$ | Les formules |
| Éviter les allumages répétés | deux seuils | Exercice 4 |
| Compter des objets | capteur à 1 et lecture précédente à 0 | Exercice 5 |
| Survivre à une panne | durée maximale, puis alarme | Exercice 6 |
| Calculer une cadence | temps de travail ÷ durée d'un cycle | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : capteurs, actionneurs et programmation.
- [Éduscol, sciences et techniques industrielles, *Corrections des asservissements*, p. 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/3327/3327-2-document-ressource-les-systemes-asservis-lineraires-rnr-sti.pdf) : pourquoi surveiller et corriger la sortie (niveau supérieur).
- [Documentation de la carte `micro:bit`, *Entrées et sorties*, en anglais](https://microbit-micropython.readthedocs.io/en/v2-docs/pin.html) : lecture de 0 à 1 023 pour 0 à 3,3 volts.

## Vidéos et liens

- [Vidéo — Le Techno Show : capteurs et actionneurs](https://youtu.be/ZI7ZLVOlhR8)
- [Vidéo — Alain Le Berre : l'algorigramme d'une barrière de parking](https://youtu.be/yUT14Uml4h4)
- [Vidéo — NDM Automation : comment fonctionne une chaîne d'information ?](https://youtu.be/oYq2eejXFw8)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
