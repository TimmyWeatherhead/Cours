---
id: Timmy-NSI-3EM-ALG-003
titre: Algorithmes : séquence, condition et organigramme
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, algorithme, séquence, condition, si alors sinon, organigramme, pseudo-code]
ordre: 3
resume: Une recette, un itinéraire, la règle d'un jeu : on suit des étapes dans l'ordre, et parfois on choisit selon la situation. Une machine fait pareil, mais il faut tout lui dire. Ce cours apprend à écrire des instructions claires, à poser une question dont la réponse est oui ou non, et à dessiner le chemin suivi.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [algorithmique et programmation en mathématiques](../mathematiques-3eme/14-algorithmique-programmation.md) · **Sert à** : [boucles et variables](04-boucles-variables.md), [de Scratch à Python](05-scratch-vers-python.md), [objets programmables](08-objets-programmables-capteurs-actionneurs.md), [programmation et robotique](../technologie-3eme/09-programmation-robotique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : séquence d'instructions, condition « si … alors »

**À la fin de ce cours, vous saurez :**

- ranger des instructions dans l'ordre et les suivre pas à pas (exercices 1 et 2) ;
- prévoir ce que fait un « si … alors … sinon » (exercices 3 et 5) ;
- enchaîner plusieurs tests sans se tromper d'ordre (exercices 4 et 7) ;
- tester une règle pour trouver ses défauts (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une recette pour quelqu'un qui ne devine rien

Vous dites à un ami : « fais-toi une tartine ». Il comprend. Dites la même chose à un robot : il ne sait pas s'il faut ouvrir le pot, ni quel côté du couteau tenir. Il faut tout lui dire, dans l'ordre.

Un **algorithme** est une suite d'instructions précises qui mène à un résultat, et qui s'arrête. Une recette, un itinéraire et la notice d'un meuble sont des algorithmes.

Un **programme** est un algorithme écrit dans une langue que l'ordinateur comprend, comme Scratch ou Python.

::: facile
Un **algorithme** est une liste d'étapes.
On les suit dans l'ordre.
À la fin, on a un résultat.
Une recette est un algorithme.
:::

## La séquence : dans l'ordre, une par une

L'ordinateur lit les instructions de haut en bas. Il finit la première avant de commencer la deuxième. Cette suite s'appelle une **séquence**.

L'ordre compte. Mettre ses chaussettes puis ses chaussures donne un bon résultat. L'inverse, beaucoup moins.

::: facile
On fait l'étape 1, puis l'étape 2.
On change l'ordre : le résultat change.
:::

## La condition : choisir son chemin

« S'il pleut, je prends le bus, sinon je prends mon vélo. » Vous venez d'écrire une **condition**. Elle commence par un **test** : une question dont la réponse est oui ou non.

```text
si il pleut alors
    prendre le bus
sinon
    prendre le vélo
fin si
```

Un seul des deux chemins est suivi, jamais les deux. Quand il n'y a rien à faire dans le second cas, on enlève la partie « sinon ».

::: facile
On pose une question.
La réponse est oui ou non.
Oui : on fait une chose.
Non : on fait autre chose.
:::

## L'organigramme : dessiner le chemin

On peut dessiner un algorithme. Ce dessin s'appelle un **organigramme**. Chaque forme a un sens.

![Les trois formes d'un organigramme : un ovale pour le début et la fin, un rectangle pour une action, un losange pour un test avec deux sorties, oui et non](img/algo-formes.svg)

**Sur le schéma.**

- **Ovale.** Le début et la fin.
- **Rectangle.** Une action à faire.
- **Losange.** Un test : il a toujours deux sorties, oui et non.
- **Interprétation.** On pose le doigt sur le début et l'on suit les flèches. Au losange, on répond à la question pour savoir où aller.

::: facile
On suit les flèches avec le doigt.
Le losange pose une question.
On sort par « oui » ou par « non ».
:::

# Les formules

Un algorithme n'a pas de formule à apprendre, mais une petite langue à connaître. On l'appelle le **pseudo-code** : des mots français, écrits toujours de la même façon.

## Ranger une valeur

Une **variable** est une boîte avec un nom. La flèche range une valeur dedans :

```text
prix ← 12
prix ← prix + 3
afficher prix
```

La deuxième ligne se lit : « prix reçoit l'ancien prix plus 3 ». L'ordinateur calcule d'abord à droite, puis il range le résultat à gauche. L'écran affiche 15.

## Comparer

Un test compare deux valeurs. Voici les six comparaisons, avec leur écriture en Python.

| Question | En mathématiques | En Python |
|---|---|---|
| plus petit que ? | $a < b$ | `a < b` |
| plus grand que ? | $a > b$ | `a > b` |
| plus petit ou égal ? | $a \leq b$ | `a <= b` |
| plus grand ou égal ? | $a \geq b$ | `a >= b` |
| égal ? | $a = b$ | `a == b` |
| différent ? | $a \neq b$ | `a != b` |

En Python, un seul `=` range une valeur, et deux `==` posent une question.

## Combiner deux tests

- **« et »** : les deux réponses doivent être oui. « Il fait beau **et** j'ai fini mes devoirs. »
- **« ou »** : une seule suffit. « C'est samedi **ou** c'est dimanche. »

| Premier test | Second test | « et » | « ou » |
|---|---|---|---|
| oui | oui | oui | oui |
| oui | non | non | oui |
| non | oui | non | oui |
| non | non | non | non |

## Suivre pas à pas

Pour savoir ce que fait un algorithme, on remplit une **table de suivi** : une ligne par instruction, une colonne par variable. C'est la meilleure façon de trouver une erreur.

**Ce que cela représente.**

- **Données.** Les trois lignes vues plus haut : `prix ← 12`, `prix ← prix + 3`, `afficher prix`.
- **Résultat.** La boîte vaut 12, puis $12 + 3 = 15$. L'écran affiche 15.
- **Interprétation.** L'ancienne valeur, 12, est perdue : une boîte ne garde qu'une valeur à la fois.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Séquence et condition<br/>ce cours"] --> B["Boucles<br/>chapitre 4"]
    B --> P["Python<br/>chapitre 5"]
    P --> O["Objets programmables<br/>chapitre 8"]
```

- **Avant.** Le [chapitre 14 de mathématiques](../mathematiques-3eme/14-algorithmique-programmation.md) utilise les mêmes idées avec des nombres.
- **Après.** Le [chapitre 4](04-boucles-variables.md) apprend à répéter. Au [chapitre 8](08-objets-programmables-capteurs-actionneurs.md), un capteur répond à la place de l'élève : « y a-t-il un carton ? ».

# Exemple travaillé

**La situation.** Un distributeur vend une boisson à 1,50 €. On met des pièces, puis on appuie sur le bouton. Écrivons ce que la machine doit faire.

**Étape 1, chercher la question.** La machine doit choisir : servir, ou réclamer de l'argent. La question est : « y a-t-il assez d'argent ? ».

**Étape 2, écrire l'algorithme.** On compte en centimes, pour éviter les virgules.

```text
lire argent
si argent ≥ 150 alors
    servir la boisson
    monnaie ← argent - 150
    rendre monnaie
sinon
    manque ← 150 - argent
    afficher manque
fin si
```

**Étape 3, le dessiner.**

![Organigramme du distributeur : lire l'argent, tester si l'argent atteint 150 centimes ; oui, servir et rendre la monnaie ; non, afficher la somme qui manque](img/algo-distributeur.svg)

**Sur le schéma.**

- **Losange.** La seule question de l'algorithme.
- **Chemin de gauche.** Assez d'argent : on sert, puis on rend la monnaie.
- **Chemin de droite.** Pas assez : on dit combien il manque.
- **Interprétation.** Les deux chemins se rejoignent à la fin : la machine attend le client suivant.

**Étape 4, tester avec des valeurs bien choisies.** On prend un cas de chaque côté, et la valeur limite.

| Argent mis | $\text{argent} \geq 150$ ? | Ce que fait la machine |
|---|---|---|
| 200 | oui | sert, rend $200 - 150 = 50$ centimes |
| 100 | non | affiche qu'il manque $150 - 100 = 50$ centimes |
| 150 | oui | sert, rend 0 |

**Étape 5, conclure.** Le troisième test est le plus utile. Si l'on avait écrit « plus grand que » au lieu de « plus grand ou égal », le client avec 1,50 € exactement n'aurait rien reçu.

```python run
PRICE = 150     # centimes

for money in (200, 100, 150):
    if money >= PRICE:
        print(money, ": boisson servie, monnaie", money - PRICE)
    else:
        print(money, ": il manque", PRICE - money)
```

# Pièges classiques

> **Piège classique** : oublier la valeur limite.
>
> **Copie fautive.** « Il faut 10 pour être admis », puis `si note > 10`.
>
> **Diagnostic.** L'élève qui a exactement 10 est refusé.
>
> **Correction.** `si note ≥ 10`. On teste toujours la valeur limite.

> **Piège n°2** : donner un ordre trop vague.
>
> **Copie fautive.** « Attendre un peu, puis avancer. »
>
> **Diagnostic.** « Un peu » ne se mesure pas. Deux machines feraient deux choses différentes.
>
> **Correction.** « Attendre 3 secondes, puis avancer de 20 cm. »

> **Piège n°3** : confondre ranger et comparer.
>
> **Copie fautive.** En Python, `if note = 10:`.
>
> **Diagnostic.** Un seul signe égal range une valeur. Python signale une erreur.
>
> **Correction.** `if note == 10:`, avec deux signes égal.

> **Piège n°4** : mettre les tests dans le mauvais ordre.
>
> **Copie fautive.** « Si l'âge est inférieur à 18, 7 €. Sinon, si l'âge est inférieur à 12, 5 €. »
>
> **Diagnostic.** Un enfant de 8 ans a moins de 18 ans : il paie 7 €. Le second test ne sert jamais.
>
> **Correction.** On commence par le cas le plus étroit : moins de 12 ans.

> **Piège n°5** : échanger deux boîtes trop vite.
>
> **Copie fautive.** Pour échanger a et b : `a ← b`, puis `b ← a`.
>
> **Diagnostic.** Après la première ligne, l'ancienne valeur de a est perdue. Les deux boîtes ont la même valeur.
>
> **Correction.** On la met de côté : `c ← a`, puis `a ← b`, puis `b ← c`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le chocolat chaud

**Difficulté : 1/5**

**Énoncé.** Voici les étapes pour faire un chocolat chaud, dans le désordre.

- A. Mélanger.
- B. Verser le lait dans la tasse.
- C. Chauffer un peu.
- D. Prendre une tasse vide.
- E. Ajouter 2 cuillères de cacao.

1. Rangez les étapes. Y a-t-il une seule réponse ?
2. Quelle étape un robot ne pourrait-il pas suivre ? Corrigez-la.

**Solution**

1. **D, B, C, E, A** convient. On peut aussi mettre le cacao avant de chauffer : D, B, E, C, A. Mais D vient toujours en premier, et A toujours après B et E.
2. **C.** « Un peu » n'est pas précis. On écrit : « chauffer 90 secondes au four à micro-ondes, à 600 watts ».

## Exercice 2 — Suivre pas à pas

**Difficulté : 2/5**

**Énoncé.** On suit cet algorithme.

```text
x ← 5
x ← x + 2
y ← x × 3
x ← 1
afficher x
afficher y
```

1. Remplissez la table de suivi.
2. Qu'affiche l'écran ?
3. Pourquoi y ne change-t-il pas quand x devient 1 ?

**Solution**

| Instruction | x | y |
|---|---|---|
| `x ← 5` | 5 | vide |
| `x ← x + 2` | 7 | vide |
| `y ← x × 3` | 7 | 21 |
| `x ← 1` | 1 | 21 |

2. L'écran affiche **1**, puis **21**.
3. **Le calcul est déjà fait.** La boîte y a reçu le nombre 21, et non la phrase « x fois 3 ».

## Exercice 3 — Admis ou non

**Difficulté : 2/5**

**Énoncé.** On suit cet algorithme.

```text
lire note
si note ≥ 10 alors
    message ← "Admis"
sinon
    message ← "Rattrapage"
fin si
si note ≥ 16 alors
    message ← message + " avec félicitations"
fin si
afficher message
```

1. Qu'affiche-t-il pour 14, pour 8, pour 17 et pour 10 ?
2. Combien de tests sont faits pour chaque note ?

**Solution**

1. **14 :** Admis. **8 :** Rattrapage. **17 :** Admis avec félicitations. **10 :** Admis, car 10 est égal à 10.
2. **Deux, toujours.** Les deux « si » se suivent : après le premier, on passe au second, quelle que soit la réponse.

## Exercice 4 — Le prix du cinéma

**Difficulté : 3/5**

**Énoncé.** Une place coûte 5 € avant 12 ans, 7 € de 12 à 17 ans et 9 € à partir de 18 ans.

1. Écrivez l'algorithme avec deux tests.
2. Quelles valeurs choisir pour le tester ?
3. Une famille a 8, 12, 17 et 43 ans. Combien paie-t-elle ?

**Solution**

1. On teste du plus jeune au plus âgé :

```text
si âge < 12 alors
    prix ← 5
sinon
    si âge < 18 alors
        prix ← 7
    sinon
        prix ← 9
    fin si
fin si
```

Au second test, on sait déjà que la personne a au moins 12 ans. Inutile de le redemander.

2. **Les valeurs autour des limites :** 11, 12, 17 et 18. Elles doivent donner 5, 7, 7 et 9.
3. $5 + 7 + 7 + 9 = 28$ €.

```python run
def ticket_price(age):
    if age < 12:
        return 5
    elif age < 18:
        return 7
    else:
        return 9


for age in (11, 12, 17, 18):
    print(age, "ans :", ticket_price(age), "€")
print("famille :", sum(ticket_price(age) for age in (8, 12, 17, 43)), "€")
```

## Exercice 5 — Le bon voyant

**Difficulté : 3/5**

**Énoncé.** Un tapis roulant transporte des cartons. Un capteur donne 1 quand un carton est là, 0 sinon. Une porte de sécurité donne 1 quand elle est fermée.

Le tapis avance si un carton est présent **et** si la porte est fermée. Dans ce cas, le voyant est vert. Sinon le tapis s'arrête et le voyant est rouge.

1. Écrivez l'algorithme avec un seul test.
2. Donnez la couleur du voyant dans les quatre situations possibles.
3. Un élève a écrit « ou » à la place de « et ». Quel est le danger ?

**Solution**

1. Le test combine les deux capteurs :

```text
si carton = 1 et porte = 1 alors
    voyant ← vert
    tapis ← marche
sinon
    voyant ← rouge
    tapis ← arrêt
fin si
```

2. Une seule situation donne le vert.

| Carton | Porte | Voyant |
|---|---|---|
| 1 | 1 | vert |
| 1 | 0 | rouge |
| 0 | 1 | rouge |
| 0 | 0 | rouge |

3. **Le tapis avancerait porte ouverte**, dès qu'un carton est là. Quelqu'un pourrait se faire pincer la main. On teste donc les quatre situations avant d'allumer la machine.

## Exercice 6 — La promotion étrange

**Difficulté : 4/5**

**Énoncé.** Un magasin affiche : « 10 % de remise si votre panier dépasse 100 € ».

```text
si panier > 100 alors
    à payer ← panier × 0,90
sinon
    à payer ← panier
fin si
```

1. Calculez le prix payé pour des paniers de 80 €, 100 € et 110 €.
2. Léo a un panier de 98 €. Son amie a un panier de 102 €. Qui paie le moins ?
3. Léo veut ajouter un article pour payer moins de 98 €. Combien peut-il coûter ?
4. Proposez une règle plus juste.

**Solution**

1. 80 € : pas de remise, il paie **80 €**. 100 € : la valeur ne dépasse pas 100, il paie **100 €**. 110 € : $110 \times 0{,}90 = 99$ €.

2. Léo paie 98 €. Son amie paie $102 \times 0{,}90 = 91{,}80$ €. **Elle paie moins, pour un panier plus gros.**

3. Le nouveau panier P doit dépasser 100 €, et $0{,}90 \times P$ doit être inférieur à 98. On divise : $98 \div 0{,}90 \approx 108{,}88$. L'article coûte donc plus de 2 € et au plus 10,88 €.

4. **Appliquer la remise seulement à ce qui dépasse 100 €.** Pour 102 €, on paie $100 + 2 \times 0{,}90 = 101{,}80$ €. Plus on achète, plus on paie.

![Prix payé selon le panier : la droite monte jusqu'à 100 euros, tombe à 90, puis remonte ; la règle corrigée monte sans cassure](img/algo-remise.svg)

**Sur le graphique.**

- **Trait rouge.** La règle du magasin : à 100 €, le prix tombe d'un coup à 90 €.
- **Trait vert.** La règle corrigée : aucune chute.
- **Interprétation.** Un algorithme peut marcher sans erreur et donner un résultat injuste. On le voit en testant autour de la limite.

```python run
def store_rule(basket):
    return basket * 0.90 if basket > 100 else basket


def fair_rule(basket):
    if basket > 100:
        return 100 + (basket - 100) * 0.90
    return basket


for basket in (80, 98, 100, 102, 110):
    line = f"{basket} € : {store_rule(basket):.2f} €, "
    line += f"règle corrigée {fair_rule(basket):.2f} €"
    print(line.replace(".", ","))
```

## Exercice 7 — Commander au bon moment (exercice pivot : logistique)

**Difficulté : 5/5**

**Rappel.** Une [exigence](../technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) se vérifie avec une mesure. Ici, la mesure est le nombre de cartons vides en stock.

**Énoncé.** Une biscuiterie range ses biscuits dans des cartons. Le stock est compté chaque minute. Deux règles sont demandées :

- à moins de 20 cartons, commander 100 cartons ;
- à moins de 5 cartons, arrêter la machine.

Un stagiaire propose :

```text
si stock < 20 alors
    commander 100
sinon
    si stock < 5 alors
        arrêter la machine
    fin si
fin si
```

1. Testez avec 50, 20, 12 et 3 cartons. Où est l'erreur ?
2. Corrigez l'algorithme.
3. Le stock passe à 19, puis 18, puis 17, une minute après l'autre. Combien de cartons sont commandés ?
4. La livraison arrive le lendemain. Ajoutez une variable pour ne commander qu'une fois.

**Solution**

1. 50 : rien. 20 : rien, car 20 n'est pas plus petit que 20. 12 : on commande. 3 : on commande, **mais la machine ne s'arrête pas**. Comme 3 est plus petit que 20, on ne passe jamais par le « sinon ».

2. Les deux règles sont indépendantes. On écrit deux tests **l'un après l'autre** :

```text
si stock < 20 alors
    commander 100
fin si
si stock < 5 alors
    arrêter la machine
fin si
```

3. À chaque minute, le test répond oui : trois commandes, donc **300 cartons** au lieu de 100. Après une heure, ce serait bien pire.

4. On garde en mémoire qu'une commande est en route :

```text
si stock < 20 et en_route = non alors
    commander 100
    en_route ← oui
fin si
```

Quand le camion arrive, on remet `en_route ← non`.

```python run
waiting = False                      # aucune commande en route
ordered = 0
for stock in (21, 20, 19, 18, 17, 4):
    actions = []
    if stock < 20 and not waiting:
        ordered = ordered + 100
        waiting = True
        actions.append("commander 100")
    if stock < 5:
        actions.append("arrêter la machine")
    print(stock, "cartons :", ", ".join(actions) or "rien à faire")
print("total commandé :", ordered)
```

**La leçon.** L'algorithme du stagiaire ne contient aucune faute d'écriture. Seul un test avec 3 cartons montre l'erreur.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle forme dessine-t-on pour un test ?
2. `a ← 4`, puis `a ← a × 2`, puis `a ← a - 1`. Que vaut a ?
3. Une piscine est gratuite avant 6 ans. Quels âges tester en priorité ?
4. « Il pleut ou il fait froid. » Il fait froid et sec. La réponse est-elle oui ou non ?
5. Cette question vient du cours sur les pourcentages. Un pull à 40 € baisse de 25 %. Quel est son nouveau prix ?

**Solution**

1. **Un losange.** À revoir : [L'organigramme](#l-organigramme-dessiner-le-chemin).
2. **7**, car $4 \times 2 = 8$ et $8 - 1 = 7$. À revoir : [Ranger une valeur](#ranger-une-valeur).
3. **5 et 6**, de chaque côté de la limite. À revoir : l'[exemple travaillé](#exemple-travaille), étape 4.
4. **Oui**, car une seule des deux suffit. À revoir : [Combiner deux tests](#combiner-deux-tests).
5. **30 €**, car 25 % de 40 € font 10 €. À revoir : [proportionnalité et pourcentages](../mathematiques-3eme/01-proportionnalite-pourcentages-fonctions-lineaires.md).

## L'essentiel

- Un algorithme est une suite d'instructions précises, faites dans l'ordre.
- Une condition pose une question, et la réponse est oui ou non.
- « et » demande deux oui, « ou » en demande un seul.
- La flèche `←` range une valeur dans une boîte. L'ancienne valeur est perdue.
- On teste toujours la valeur limite, et une valeur de chaque côté.
- Image mentale : un chemin avec des carrefours. À chaque carrefour, un panneau pose une question, et l'on prend une seule route.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil | Section |
|---|---|---|
| Donner des ordres clairs | une action par ligne, avec des mesures | Exercice 1 |
| Savoir ce que fait un algorithme | table de suivi | Les formules, exercice 2 |
| Choisir entre deux actions | si … alors … sinon … fin si | Exercices 3 et 5 |
| Choisir entre trois actions | un test dans le « sinon » d'un autre | Exercice 4 |
| Appliquer deux règles indépendantes | deux tests l'un après l'autre | Exercice 7 |
| Exiger deux choses à la fois | « et » | Les formules, exercice 5 |
| Trouver une erreur | tester la limite et ses voisines | Exercices 4, 6 et 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Algorithmique et programmation*, ressource d'accompagnement du cycle 4, Éduscol, 2016](https://cache.media.eduscol.education.fr/file/Algorithmique_et_programmation/67/9/RA16_C4_MATH_algorithmique_et_programmation_N.D_551679.pdf) : tests vrai ou faux, p. 6 ; variables vues comme des boîtes, p. 7.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)

## Vidéos et liens

- [Vidéo — BosseTesMaths : l'instruction conditionnelle « si, alors, sinon »](https://youtu.be/-1EcVyQnOz4)
- [Vidéo — Techno Chauvet : algorithme et organigramme](https://youtu.be/v8ubjVbnDj8)
- [Vidéo — Alain Le Berre : l'algorigramme d'une barrière de parking](https://youtu.be/yUT14Uml4h4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
