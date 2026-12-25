---
id: Timmy-TEC-3EM-CINF-001
titre: La chaîne d'information — acquérir, traiter, communiquer
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, chaîne d'information, capteur TOR, automate, M221, temps de réponse]
ordre: 3
resume: Un portail s'ouvre quand vous appuyez sur la télécommande, et s'arrête si un enfant passe. Qui l'a vu ? Qui a décidé ? Combien de temps cela a-t-il pris ? Ce cours suit l'information dans un objet, du capteur jusqu'à l'ordre. On y apprend à compter les entrées et les sorties, et à calculer un temps de réponse.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [la chaîne d'énergie](02-chaine-energie.md) · **Sert à** : [signaux et codage de l'information](07-signaux-codage-information.md), [objets communicants](08-objets-communicants-iot.md), [programmation et robotique](09-programmation-robotique.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · fonctions, solutions et constituants de la chaîne d'information

**À la fin de ce cours, vous saurez :**

- nommer les trois fonctions de la chaîne d'information (exercices 1 et 2) ;
- lire un signal qui dit oui ou non (exercice 3) ;
- compter les entrées et les sorties d'un automate (exercice 4) ;
- calculer un temps de réponse et ses conséquences (exercices 5 et 6) ;
- concevoir une chaîne d'information sûre (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois fonctions

Un gardien de but voit le ballon, choisit un côté, et crie à ses défenseurs. Un objet automatique fait les trois mêmes choses :

1. **Acquérir** : les capteurs et les boutons recueillent les informations.
2. **Traiter** : une carte électronique, ou un automate en usine, applique le programme.
3. **Communiquer** : l'objet envoie des ordres, allume un voyant, affiche un message.

Ces trois fonctions forment la **chaîne d'information**.

::: facile
Acquérir : l'objet reçoit une information.
Traiter : le programme décide.
Communiquer : l'objet donne un ordre ou un message.
:::

## Deux chaînes qui travaillent ensemble

La chaîne d'information ne bouge rien. Un ordre ne pèse rien, et ne pousse rien. C'est la [chaîne d'énergie](02-chaine-energie.md) qui agit, avec ses moteurs. La première est le cerveau, la seconde les muscles.

![En haut, la chaîne d'information : acquérir, traiter, communiquer ; un ordre descend vers la chaîne d'énergie, en bas ; les capteurs observent le résultat](img/info-deux-chaines.svg)

**Sur le schéma.**

- **Flèche orange.** L'ordre descend du cerveau vers les muscles.
- **Flèche verte.** Les capteurs regardent ce qui s'est passé.
- **Interprétation.** Un objet en panne se dépanne chaîne par chaîne. L'ordre est-il parti ? Si oui, on cherche du côté de l'énergie.

::: facile
La chaîne d'information décide.
La chaîne d'énergie agit.
Un ordre passe de l'une à l'autre.
:::

## Oui ou non, en volts

Beaucoup de capteurs ne disent que oui ou non. On les appelle **tout ou rien**, ou TOR. Dans une usine, « non » vaut souvent 0 volt, et « oui » 24 volts.

En pratique, la tension n'est jamais exacte. L'automate accepte donc deux zones : une basse pour 0, une haute pour 1. Entre les deux, il ne promet rien.

![Trois zones de tension : de 0 à 5 volts, l'automate lit 0 ; de 15 à 24 volts, il lit 1 ; entre les deux, la lecture est incertaine](img/info-seuils.svg)

**Sur le schéma.**

- **Zones verte et bleue.** La lecture est sûre.
- **Zone orange.** Un fil abîmé peut donner une telle tension.
- **Interprétation.** Ces limites de 5 et 15 volts sont courantes, mais on vérifie toujours la notice de l'automate.

::: facile
Près de 0 volt : c'est non.
Près de 24 volts : c'est oui.
Au milieu : la réponse est incertaine.
:::

## Le temps de réponse

Vous touchez un plat brûlant, et vous retirez la main. Entre les deux, il s'est passé une fraction de seconde. Un objet aussi a besoin de temps : le capteur réagit, l'automate lit, calcule, puis envoie l'ordre. La somme de ces durées est le **temps de réponse**.

::: facile
Le capteur prend du temps.
Le programme prend du temps.
L'ordre prend du temps.
On additionne les 3 durées.
:::

# Les formules

## Additionner les durées

Si la chaîne compte trois maillons, de durées $t_1$, $t_2$ et $t_3$, le temps de réponse $T$ est :

$$T = t_1 + t_2 + t_3$$

On écrit toutes les durées dans la même unité. Une milliseconde (ms) est un millième de seconde : 20 ms font 0,02 s.

## Combien de fois par seconde

Si une action se répète toutes les $T$ secondes, elle a lieu $f$ fois par seconde. Ce nombre est la **fréquence**, en hertz (Hz) :

$$f = \frac{1}{T}$$

**Ce que cela représente.**

- **Données.** Un automate relit ses capteurs toutes les 10 ms, soit $T = 0{,}01$ s.
- **Résultat.** $f = \dfrac{1}{0{,}01} = 100$ Hz.
- **Interprétation.** Il regarde le monde 100 fois par seconde. Entre deux regards, il est aveugle.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Chaîne d'énergie<br/>chapitre 2"] --> I["Chaîne d'information<br/>ce cours"]
    I --> S["Signaux et codage<br/>chapitre 7"]
    I --> O["Objets communicants<br/>chapitre 8"]
    I --> R["Programmation<br/>chapitre 9"]
```

- **Avant.** Le [chapitre 2](02-chaine-energie.md) a décrit ce qui bouge.
- **Après.** Le [chapitre 7](07-signaux-codage-information.md) dira comment une mesure devient un nombre. Le [chapitre 9](09-programmation-robotique.md) écrira le programme.

# Exemple travaillé

**La situation.** Des cartons avancent sur un tapis à 0,5 m/s. Un capteur détecte leur arrivée, et un automate commande aussitôt les ventouses d'un robot. Le capteur réagit en 5 ms, l'automate lit ses entrées en 10 ms au plus, le programme prend 3 ms, et la sortie 2 ms.

**Étape 1, additionner.**

$$T = 5 + 10 + 3 + 2 = 20 \text{ ms}$$

**Étape 2, convertir.** $20 \div 1\,000 = 0{,}02$ s.

**Étape 3, traduire en distance.** Pendant ce temps, le carton continue d'avancer :

$$d = 0{,}5 \times 0{,}02 = 0{,}01 \text{ m}$$

Il a avancé de **1 cm**.

![Quatre durées bout à bout : capteur 5 ms, lecture 10 ms, programme 3 ms, sortie 2 ms, soit 20 ms en tout](img/info-reponse.svg)

**Sur le graphique.**

- **Chaque bloc.** La durée d'un maillon.
- **Bloc le plus long.** La lecture des entrées prend la moitié du temps.
- **Interprétation.** Pour aller plus vite, on améliore d'abord le maillon le plus lent. Un programme deux fois plus rapide ne ferait gagner que 1,5 ms.

**Étape 4, conclure.** Les ventouses se posent 1 cm trop loin. Si le carton mesure 40 cm, ce n'est pas grave. On peut aussi placer le capteur 1 cm plus tôt.

```python run
delays = {"capteur": 5, "lecture": 10, "programme": 3, "sortie": 2}   # ms
total = sum(delays.values())
print("temps de réponse :", total, "ms")
for speed in (0.5, 1, 2):                                             # m/s
    shift = speed * total / 1000 * 100
    print(f"{speed} m/s : {shift:.0f} cm parcourus".replace(".", ","))
```

# Pièges classiques

> **Piège classique** : confondre l'ordre et l'action.
>
> **Copie fautive.** « L'automate ouvre le portail. »
>
> **Diagnostic.** L'automate envoie un petit signal. C'est le moteur qui pousse.
>
> **Correction.** L'automate **commande** l'ouverture, le moteur **ouvre**.

> **Piège n°2** : additionner des unités différentes.
>
> **Copie fautive.** « 5 ms + 0,01 s = 5,01. »
>
> **Diagnostic.** On a mélangé des millisecondes et des secondes.
>
> **Correction.** 0,01 s = 10 ms, donc 5 + 10 = 15 ms.

> **Piège n°3** : compter les entrées et les sorties ensemble.
>
> **Copie fautive.** « Il faut 9 entrées et 6 sorties, donc un automate de 15 bornes suffit. »
>
> **Diagnostic.** Une borne de sortie ne sait pas lire un capteur.
>
> **Correction.** On vérifie les entrées, **puis** les sorties.

> **Piège n°4** : croire que l'automate voit tout.
>
> **Copie fautive.** « Le capteur a détecté l'objet, donc l'automate le sait. »
>
> **Diagnostic.** Il ne regarde qu'à certains moments.
>
> **Correction.** Un signal doit durer plus longtemps que l'intervalle entre deux lectures. C'est l'exercice 6.

> **Piège n°5** : oublier la panne du fil.
>
> **Copie fautive.** « Pas de signal, donc pas d'obstacle. »
>
> **Diagnostic.** Un fil coupé ne donne pas de signal non plus.
>
> **Correction.** Pour la sécurité, le capteur envoie 1 quand **tout va bien**. Un fil coupé donne 0, et la machine s'arrête.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois familles

**Difficulté : 1/5**

**Énoncé.** Classez les éléments d'un distributeur de boissons : clavier, écran, carte électronique, capteur de pièces, voyant « vide », capteur de gobelet.

**Solution**

- **Acquérir :** clavier, capteur de pièces, capteur de gobelet.
- **Traiter :** carte électronique.
- **Communiquer :** écran, voyant « vide ».

## Exercice 2 — Information ou énergie ?

**Difficulté : 2/5**

**Énoncé.** Dans une trottinette électrique, à quelle chaîne appartient chaque élément ?

1. la batterie ;
2. la gâchette d'accélération ;
3. le moteur ;
4. l'afficheur de vitesse ;
5. le contrôleur qui calcule la puissance à donner ;
6. la roue.

La trottinette ne démarre pas, mais l'afficheur réagit à la gâchette. De quel côté chercher la panne ?

**Solution**

- **Chaîne d'information :** gâchette, contrôleur, afficheur.
- **Chaîne d'énergie :** batterie, moteur, roue.

L'information circule, puisque l'afficheur réagit. On cherche d'abord **du côté de l'énergie** : le moteur, ou le câble qui l'alimente.

## Exercice 3 — Lire une tension

**Difficulté : 2/5**

**Énoncé.** Un automate lit 0 sous 5 volts, et 1 au-dessus de 15 volts. On mesure sur quatre entrées : 0,4 V, 23,6 V, 11 V et 18 V.

1. Que lit-il sur chacune ?
2. Une entrée donne 11 volts. Que faut-il vérifier ?

**Solution**

1. 0,4 V : **0**. 23,6 V : **1**. 11 V : **incertain**. 18 V : **1**.
2. Le câble, les branchements et le capteur. Une tension au milieu n'est pas une information, c'est un signe de panne.

## Exercice 4 — Assez de bornes ?

**Difficulté : 3/5**

**Énoncé.** Une machine a 7 capteurs et 5 sorties. On lui ajoute deux capteurs (température et niveau d'huile) et un voyant de défaut. On propose deux automates :

| Automate | Entrées | Sorties |
|---|---|---|
| A | 9 | 7 |
| B | 14 | 10 |

1. De combien d'entrées et de sorties a-t-on besoin ?
2. L'automate A convient-il ?
3. On veut garder 20 % de bornes en réserve pour plus tard. Refaites le calcul.
4. Pourquoi prévoir une réserve ?

**Solution**

1. $7 + 2 = 9$ entrées et $5 + 1 = 6$ sorties.
2. **Oui, tout juste** : il n'a plus une seule entrée libre.
3. Entrées : $9 \times 1{,}2 = 10{,}8$, donc 11. Sorties : $6 \times 1{,}2 = 7{,}2$, donc 8. Il faut **l'automate B**.
4. Une machine évolue toujours. Changer d'automate oblige à refaire le câblage et à arrêter la production.

## Exercice 5 — Le carton qui avance

**Difficulté : 3/5**

**Énoncé.** On reprend l'exemple, avec un temps de réponse de 20 ms. Le tapis passe à 1,5 m/s. Les ventouses supportent un décalage de 2 cm au plus.

1. De combien le carton avance-t-il pendant le temps de réponse ?
2. Est-ce acceptable ?
3. Quelle est la vitesse maximale du tapis ?
4. On garde 1,5 m/s. Quel temps de réponse faut-il ?
5. Proposez une solution qui ne coûte rien.

**Solution**

1. $1{,}5 \times 0{,}02 = 0{,}03$ m, soit **3 cm**.
2. **Non** : c'est plus que 2 cm.
3. $0{,}02 \text{ m} \div 0{,}02 \text{ s} = 1$ m/s.
4. $0{,}02 \div 1{,}5 \approx 0{,}0133$ s, soit **13 ms** environ.
5. Placer le capteur **3 cm plus tôt**. Le retard existe toujours, mais il est prévu.

## Exercice 6 — L'objet invisible

**Difficulté : 4/5**

**Énoncé.** L'automate regarde ses entrées toutes les 10 ms. Entre deux regards, il ne voit rien. Une petite pièce de 4 mm passe devant un capteur à 0,5 m/s.

1. Combien de temps le signal reste-t-il à 1 ?
2. L'automate le voit-il toujours ?
3. Dans quelle proportion des cas le voit-il ?
4. Quelle longueur minimale est toujours vue ?
5. Donnez deux solutions.

**Solution**

1. $0{,}004 \div 0{,}5 = 0{,}008$ s, soit **8 ms**.

2. **Non.** Le signal peut commencer juste après un regard, et finir avant le suivant.

3. Sur 10 ms, il est là 8 ms : il est vu dans **80 %** des cas, soit 8 pièces sur 10.

4. Il faut au moins 10 ms de signal : $0{,}5 \times 0{,}01 = 0{,}005$ m, soit **5 mm**.

5. Ralentir le tapis, ou choisir un capteur qui garde son signal plus longtemps. Certains automates ont aussi des entrées rapides.

![Deux pièces passent devant le capteur ; la première tombe sur une lecture, la seconde passe entre deux lectures](img/info-lecture.svg)

**Sur le graphique.**

- **Traits orange.** Les instants où l'automate regarde.
- **Créneaux bleus.** La présence des pièces.
- **Interprétation.** La seconde pièce est passée, le capteur l'a vue, mais l'automate ne le saura jamais.

```python run
def is_seen(start, length, period=10):
    return any(start <= look < start + length
               for look in range(0, 100, period))


for length in (4, 8, 10):
    seen = sum(is_seen(start, length) for start in range(1, 11))
    print(f"signal de {length} ms : vu {seen} fois sur 10")
```

## Exercice 7 — Le portail de l'école (exercice pivot : sécurité)

**Difficulté : 5/5**

**Rappel.** Pendant un temps de réponse, un objet continue d'avancer, puis il freine. Une vitesse doublée quadruple la distance de freinage. Voir l'exercice 6 du cours [programmation et robotique](09-programmation-robotique.md).

**Énoncé.** Un portail coulissant ferme un passage de 4 m. Il a : un bouton, une télécommande, deux détecteurs d'obstacle, un capteur « ouvert », un capteur « fermé », un arrêt d'urgence, un moteur à deux sens et un feu clignotant.

![Un portail coulissant avec son moteur, un détecteur à faisceau, son feu et son arrêt d'urgence](img/info-portail.svg)

1. Comptez les entrées et les sorties. Le moteur demande un ordre par sens.
2. Le portail ferme à 0,2 m/s. Le temps de réponse est de 0,12 s, et le freinage prend 3 cm. Quelle distance parcourt-il après la détection d'un enfant ?
3. On veut fermer plus vite, à 0,4 m/s. Refaites le calcul. La limite est de 10 cm.
4. Le portail doit-il s'arrêter ou se rouvrir quand il détecte quelqu'un ?
5. Un câble de détecteur est coupé par une tondeuse. Comment être sûr que le portail ne ferme plus ?

**Solution**

1. **7 entrées** : bouton, télécommande, 2 détecteurs, « ouvert », « fermé », arrêt d'urgence. **3 sorties** : ouvrir, fermer, feu.

2. $0{,}2 \times 0{,}12 = 0{,}024$ m, soit 2,4 cm. Avec le freinage : $2{,}4 + 3 = 5{,}4$ cm.

3. Avant de freiner : $0{,}4 \times 0{,}12 = 0{,}048$ m, soit 4,8 cm. Freinage : $4 \times 3 = 12$ cm. Total : **16,8 cm**, plus que 10. On refuse. On gagnait seulement 10 secondes sur 20.

4. **S'arrêter, puis se rouvrir.** S'il s'arrêtait seulement, une personne coincée le resterait.

5. On choisit un détecteur qui envoie **1 quand la voie est libre**. Un câble coupé donne 0, comme un obstacle : le portail refuse de fermer. La panne devient gênante, mais jamais dangereuse.

```python run
def stopping_distance(speed):
    braking = 3 * (speed / 0.2) ** 2          # cm
    return speed * 0.12 * 100 + braking


for speed in (0.2, 0.3, 0.4):
    distance = stopping_distance(speed)
    verdict = "accepté" if distance <= 10 else "refusé"
    text = f"{speed} m/s : arrêt en {distance:.1f} cm, "
    print((text + f"fermeture en {4 / speed:.0f} s :").replace(".", ","), verdict)
```

**La leçon.** Une chaîne d'information sûre ne se contente pas de marcher quand tout va bien. Elle choisit d'avance ce qui arrive en cas de panne.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois fonctions de la chaîne d'information ?
2. Dans un ascenseur, le bouton d'étage est-il une entrée ou une sortie ?
3. Une chaîne a trois maillons de 8 ms, 20 ms et 0,012 s. Quel est son temps de réponse ?
4. Une action se répète toutes les 0,05 s. Quelle est sa fréquence ?
5. Cette question vient du chapitre 2. Quelle fonction de la chaîne d'énergie est assurée par un moteur ?

**Solution**

1. **Acquérir, traiter, communiquer.** À revoir : [Trois fonctions](#trois-fonctions).
2. **Une entrée** : il informe l'ascenseur. À revoir : l'exercice 1.
3. **40 ms**, car 0,012 s = 12 ms, et $8 + 20 + 12 = 40$. À revoir : [Additionner les durées](#additionner-les-durees).
4. **20 Hz**, car $1 \div 0{,}05 = 20$. À revoir : [Combien de fois par seconde](#combien-de-fois-par-seconde).
5. **Convertir** : il transforme l'électricité en mouvement. À revoir : [la chaîne d'énergie](02-chaine-energie.md).

## L'essentiel

- La chaîne d'information acquiert, traite et communique. La chaîne d'énergie agit.
- Un capteur tout ou rien donne 0 ou 1, avec une zone incertaine entre les deux.
- On compte les entrées et les sorties séparément, avec une réserve.
- Les durées des maillons s'additionnent, et la fréquence se calcule ainsi :
  - $\boldsymbol{f = \dfrac{1}{T}}$
- Pour la sécurité, le signal 1 veut dire « tout va bien ».
- Image mentale : un gardien de but. Il voit, il choisit, il crie ; les jambes font le reste.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Classer un élément | il recueille, il décide, ou il annonce | Exercice 1 |
| Trouver une panne | l'ordre est-il parti ? | Exercice 2 |
| Choisir un automate | entrées, sorties, puis 20 % de réserve | Exercice 4 |
| Calculer un décalage | vitesse × temps de réponse | Exercice 5 |
| Savoir si un signal est vu | durée du signal ≥ intervalle entre deux lectures | Exercice 6 |
| Rendre un capteur sûr | 1 quand tout va bien | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : fonctions de la chaîne d'information.
- [Bureau international des poids et mesures, *Préfixes du Système international*](https://www.bipm.org/fr/measurement-units/si-prefixes) : la milliseconde est un millième de seconde.

## Vidéos et liens

- [Vidéo — Technologie collège Raoul Dufy : chaîne d'information et chaîne d'énergie](https://youtu.be/uBcx25yGnKA)
- [Vidéo — Prof Tarek Cherif : acquérir, traiter, communiquer au brevet](https://youtu.be/dfpRvhiWxyo)
- [Vidéo — Techno Midiazot : information logique ou analogique ?](https://youtu.be/3MNaxb9wlhU)
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
