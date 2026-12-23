---
id: Timmy-TEC-3EM-RFON-001
titre: Représenter la fonction d'un objet — pieuvre, FAST, SADT
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, technologie, cycle-4, représentation fonctionnelle, interacteurs, croquis, schéma, diagramme pieuvre, FAST, SADT, CdCF]
ordre: 4
resume: Un bon dessin remplace une page de texte, à condition de choisir le bon. Ce chapitre compare cinq façons de représenter un objet, liste ce qui l'entoure et décrit ce que vit son utilisateur. Il présente ensuite trois dessins de l'analyse fonctionnelle, utiles pour un projet (la pieuvre, le FAST et l'actigramme SADT).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md) · **Sert à** : [le projet technique](10-projet-technique-cdcf-maquettage.md) · [la pieuvre en BUT](../../conception-industrielle/fil-1-analyse-besoin/milieu-exterieur-pieuvre.md) · [le FAST en BUT](../../conception-industrielle/fil-2-analyse-technique/diagramme-fast.md) · [le SADT en BUT](../../conception-industrielle/fil-2-analyse-technique/sadt-idef0.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · décrire l'expérience de l'utilisateur d'un objet ou d'un système technique à l'aide de modes de représentation choisis ; interacteurs extérieurs ; croquis, schéma, graphique, algorithme, modélisation ; exigences issues d'un cahier des charges

> **Au-delà du programme** · La pieuvre, le FAST et le SADT. Le programme de 3e ne les nomme pas. Les exercices 1 à 5 se font sans eux ; l'exercice 6 les utilise.

**À la fin de ce cours, vous saurez :**

- choisir entre croquis, schéma, graphique, algorithme et modélisation (exercice 1) ;
- lister ce qui entoure un objet, et décrire ce que vit son utilisateur (exercices 2 et 3) ;
- vérifier une exigence avec une marge, et un budget avec un devis (exercices 4 et 5) ;
- comparer deux solutions avec un tableau d'exigences (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Pour le brevet, les trois premières parties suffisent.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Cinq façons de montrer un objet

Vous voulez expliquer votre vélo à quelqu'un qui n'en a jamais vu. Un dessin rapide montre sa forme. Il ne montre pas comment la chaîne entraîne la roue, ni à quelle vitesse vous roulez. Chaque question demande sa représentation.

| Représentation | Ce qu'elle montre | Exemple avec un vélo |
|---|---|---|
| **Croquis** | la forme, dessinée à main levée | le vélo vu de côté |
| **Schéma** | les liens entre les parties, avec des symboles | pédalier, chaîne, roue |
| **Graphique** | une grandeur qui dépend d'une autre | la distance selon le temps |
| **Algorithme** | une suite d'actions et de conditions | que faire si le pneu est à plat |
| **Modélisation** | l'objet en trois dimensions, ou une simulation | le vélo tourné à l'écran |

Avant de dessiner, on écrit la question à laquelle le dessin doit répondre. Un dessin qui répond à deux questions à la fois devient vite illisible.

::: facile
Un **croquis** montre la forme.
Un **schéma** montre les liens.
Un **graphique** montre une grandeur qui change.
Un **algorithme** montre les actions, une par une.
Une **modélisation** montre l'objet sur un écran.
:::

## Les interacteurs : ce qui entoure l'objet

Un objet n'est jamais seul. Une trottinette touche son conducteur, la route, la pluie et le chargeur. Tout ce qui agit sur l'objet, ou qui subit son action, s'appelle un **interacteur extérieur**. Le programme en donne quatre familles :

- **les usagers** : toutes les personnes qui touchent l'objet ;
- **les données** : ce que l'objet reçoit ou envoie comme information ;
- **les autres objets** : ceux qui sont branchés, posés ou reliés ;
- **l'environnement** : l'air, l'eau, le sol, le bruit, la lumière.

Pour la cellule de palettisation du [chapitre 1](01-objet-technique-besoin-bete-a-cornes.md), on trouve huit interacteurs.

![Interacteurs de la cellule de palettisation : les employés et le conducteur du chariot (usagers), les cartons, la palette, le réseau électrique et l'air comprimé (autres objets), le nombre de cartons demandé (donnée), le sol de l'atelier (environnement)](img/04-interacteurs.svg)

**Sur le schéma.**

- **Couleurs.** Une couleur par famille : bleu pour les usagers, orange pour les objets, violet pour la donnée, vert pour l'environnement.
- **Traits sans flèche.** Ils disent seulement « il y a un contact ».
- **Interprétation.** Le conducteur du chariot est facile à oublier. Sans lui, la palette pleine pourrait sortir du mauvais côté.

::: facile
Un **interacteur** est ce qui touche l'objet.
Il y a 4 familles : personnes, données, objets, environnement.
On met l'objet au centre du dessin.
On met les interacteurs autour.
Un oubli coûte cher plus tard.
:::

## L'expérience de l'utilisateur

Un objet peut marcher et rester pénible à utiliser. Décrire l'**expérience de l'utilisateur**, c'est raconter ce qu'il fait, ce qu'il voit et ce qu'il ressent, étape par étape. On choisit la représentation qui montre le mieux le problème.

Voici ce que vit un employé quand la cellule s'arrête.

| Étape | Ce qu'il voit | Ce qu'il ressent |
|---|---|---|
| La machine s'arrête | un voyant rouge, sans texte | il ne sait pas pourquoi |
| Il cherche la cause | quatre capteurs, tous pareils | il perd du temps |
| Il enlève un carton mal posé | rien ne change sur l'écran | il hésite à relancer |
| Il appuie sur « marche » | la machine repart | il est soulagé, mais en retard |

Ce tableau montre où améliorer l'objet : un message « carton mal posé, capteur 2 » supprimerait deux étapes. Un algorithme montre ensuite la solution :

```mermaid
flowchart TB
    A["La machine s'arrête"] --> B{"Un carton est<br/>mal posé ?"}
    B -->|"oui"| C["Afficher le numéro<br/>du capteur"]
    B -->|"non"| D["Afficher<br/>« appeler la maintenance »"]
    C --> E["L'employé enlève le carton<br/>et appuie sur marche"]
```

::: facile
On raconte ce que fait l'utilisateur.
On note ce qu'il voit, à chaque étape.
On note aussi ce qu'il ressent.
Les étapes pénibles se repèrent vite.
On améliore l'objet à ces endroits.
:::

## Pour aller plus loin : la pieuvre

La **pieuvre** reprend le dessin des interacteurs et ajoute ce que l'objet fait pour eux. Elle a deux sortes de traits :

- une **fonction principale (FP)** relie **deux** interacteurs en passant par l'objet. C'est la raison d'être de l'objet ;
- une **fonction contrainte (FC)** relie l'objet à **un seul** interacteur. L'objet doit s'y adapter.

![Pieuvre de la cellule : FP1 relie les cartons à la palette en passant par la cellule ; FC1 vers les employés, FC2 vers le réseau électrique, FC3 vers le sol de l'atelier, FC4 vers le conducteur du chariot](img/04-pieuvre.svg)

**Sur le schéma.**

- **FP1, en bleu.** Ranger les **cartons** sur la **palette** : le trait traverse la cellule et relie les deux.
- **FC1.** Ne pas blesser les employés.
- **FC2.** Fonctionner avec la prise de l'atelier, en 230 volts (V).
- **FC3.** Tenir sur 3,0 m² de sol au plus.
- **FC4.** Laisser le conducteur du chariot prendre la palette pleine.
- **Interprétation.** Chaque fonction commence par un verbe. Aucune ne cite le robot.

::: facile
La **pieuvre** place l'objet au centre.
1 fonction principale relie 2 interacteurs.
Exemple : ranger les cartons sur la palette.
1 fonction contrainte touche 1 seul interacteur.
Exemple : ne pas blesser les employés.
:::

## Pour aller plus loin : le FAST

Le **FAST** explique comment l'objet réalise sa fonction. C'est un arbre couché. Son nom vient de l'anglais *Function Analysis System Technique*, une technique d'analyse des fonctions. On le lit dans les deux sens :

- vers la droite, on demande **comment ?** ;
- vers la gauche, on demande **pourquoi ?**.

![FAST de la cellule : la fonction « ranger les cartons sur la palette » se réalise en amenant le carton (convoyeur), en le saisissant (ventouses), en le déplaçant (robot) et en commandant les mouvements (automate)](img/04-fast.svg)

**Sur le schéma.**

- **Case de gauche.** La fonction principale de la pieuvre.
- **Colonne du milieu.** Les **fonctions techniques** : des verbes qui disent ce que la machine fait à l'intérieur.
- **Colonne de droite.** Les **solutions** : des noms d'objets que l'on peut acheter.
- **Interprétation.** Comment saisir le carton ? Avec des ventouses. Pourquoi des ventouses ? Pour saisir le carton. Les deux lectures sont d'accord.

::: facile
On dessine un arbre couché.
Vers la droite : comment ?
Vers la gauche : pourquoi ?
Un verbe dit une **fonction**.
Un nom dit une **solution**.
:::

## Pour aller plus loin : l'actigramme SADT

L'**actigramme SADT** montre ce qui entre dans une activité et ce qui en sort. Son nom vient de l'anglais *Structured Analysis and Design Technique*, une technique d'analyse et de conception. On dessine une boîte. Chaque côté a un rôle fixé.

![Actigramme de l'activité « palettiser les cartons » : à gauche entrent les cartons et la palette vide ; en haut arrivent l'énergie, les réglages et l'ordre de marche ; à droite sort la palette pleine ; en bas, la cellule réalise l'activité](img/04-sadt.svg)

**Sur le schéma.**

- **À gauche.** Ce que l'activité transforme : les cartons et la palette vide.
- **À droite.** Le résultat : la palette pleine.
- **En haut.** Ce qui commande ou alimente l'activité, sans être transformé : l'énergie, les réglages, l'ordre de marche.
- **En bas.** Ce qui réalise l'activité : la cellule.
- **Interprétation.** La boîte contient un verbe. Le nom de la machine reste en dessous, car une autre machine pourrait faire le même travail.

::: facile
On dessine 1 boîte avec un verbe.
À gauche : ce qui entre.
À droite : ce qui sort.
En haut : les ordres et l'énergie.
En bas : la machine qui fait le travail.
:::

# Les formules

## Choisir la bonne représentation

On part de la question posée :

| Ma question | La représentation |
|---|---|
| À quoi l'objet ressemble-t-il ? | croquis, ou modélisation |
| Qui et quoi touchent l'objet ? | schéma des interacteurs, pieuvre |
| Dans quel ordre agir ? | algorithme |
| Comment une grandeur change-t-elle ? | graphique |
| Comment l'objet fait-il son travail ? | FAST |
| Qu'est-ce qui entre, qu'est-ce qui sort ? | actigramme SADT |

## La marge d'une exigence

La **marge** dit de combien l'objet respecte une exigence. On la calcule toujours pour qu'elle soit **positive quand l'exigence est respectée**. Le calcul dépend donc du sens de la limite.

| Exigence | Marge | Exemple |
|---|---|---|
| « au plus » une limite | limite − mesure | coût de 14 700 € pour 15 000 € au plus : marge de 300 € |
| « au moins » une limite | mesure − limite | 13,5 kg soulevés pour 12 kg au moins : marge de 1,5 kg |

- **Marge positive.** L'exigence est respectée, avec de la réserve.
- **Marge nulle.** L'exigence est respectée, sans aucune réserve.
- **Marge négative.** L'exigence n'est pas respectée.

La marge garde l'unité de l'exigence : des euros, des kilogrammes, des secondes.

## Le coût et la surface

- **Coût total.** On additionne les **postes** du devis, c'est-à-dire ses lignes. La part d'un poste est son prix divisé par le total.
- **Surface au sol.** Pour un rectangle, on multiplie la longueur par la largeur, dans la même unité.
- **Des mètres carrés aux centimètres carrés.** Un carré de 1 m de côté contient 100 rangées de 100 petits carrés de 1 cm. Donc 1 m² vaut 10 000 cm².

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et exigences<br/>chapitre 1"] --> B["Interacteurs et pieuvre<br/>ce que l'objet fait pour eux"]
    B --> C["FAST<br/>comment il le fait"]
    B --> D["Actigramme SADT<br/>ce qui entre et sort"]
    C --> E["Projet technique<br/>chapitre 10"]
    D --> E
```

- **En 3e.** Le [chapitre 1](01-objet-technique-besoin-bete-a-cornes.md) pose le besoin. Les chapitres sur la [chaîne d'énergie](02-chaine-energie.md) et la [chaîne d'information](03-chaine-information.md) sont aussi des schémas : ils montrent l'intérieur de l'objet. Le [chapitre 10](10-projet-technique-cdcf-maquettage.md) réunit tout dans un projet.
- **Après la 3e.** La [pieuvre](../../conception-industrielle/fil-1-analyse-besoin/milieu-exterieur-pieuvre.md), le [FAST](../../conception-industrielle/fil-2-analyse-technique/diagramme-fast.md) et le [SADT](../../conception-industrielle/fil-2-analyse-technique/sadt-idef0.md) ont chacun leur cours en BUT, sur une machine plus grande.

# Exemple travaillé

**La situation.** Le projet de cellule arrive en réunion. Il faut présenter l'objet, son devis et sa place dans l'atelier en trois images au plus. Le budget est de 15 000 €, et la surface de 3,0 m² au plus.

**Étape 1, choisir les représentations.** Qui touche la machine ? On montre le schéma des interacteurs. Où va l'argent ? On montre un graphique en barres. Quelle place prend-elle ? Un croquis coté suffit.

**Étape 2, additionner les postes du devis.** Le robot coûte 8 000 €, le convoyeur 3 500 €, l'automate et les capteurs 2 500 €, la structure 1 000 € :

$$8\,000 + 3\,500 + 2\,500 + 1\,000 = 15\,000 \text{ €}$$

**Étape 3, calculer la marge du coût.** La limite est « au plus 15 000 € », donc on calcule limite moins mesure :

$$15\,000 - 15\,000 = 0 \text{ €}$$

L'exigence est respectée, sans réserve.

**Étape 4, calculer la part du robot.** On divise par le total :

$$\frac{8\,000}{15\,000} \approx 0{,}53$$

Le robot représente environ 53 % du prix.

**Étape 5, calculer la surface.** Le croquis donne 2,0 m sur 1,5 m :

$$2{,}0 \times 1{,}5 = 3{,}0 \text{ m}^2$$

La marge est nulle, là aussi.

**Étape 6, conclure.** Les deux exigences sont respectées, mais le moindre imprévu les ferait rater. On cherche une économie de quelques centaines d'euros avant de commander, en commençant par le poste le plus lourd.

![Les quatre postes du devis en barres : robot 8 000 €, convoyeur 3 500 €, automate et capteurs 2 500 €, structure 1 000 € ; le total atteint 15 000 €](img/04-cout-cdcf.svg)

**Sur le graphe.**

- **Hauteurs.** Elles sont proportionnelles aux prix.
- **Barre orange.** Le robot coûte plus que les trois autres postes réunis.
- **Interprétation.** Gagner 5 % sur le robot rapporte 400 €. Gagner 5 % sur la structure rapporte 50 €.

Ce programme calcule le total, la marge et les parts. Remplacez les postes par ceux de votre projet :

```python run
ITEMS = {"robot": 8000, "convoyeur": 3500,
         "automate et capteurs": 2500, "structure": 1000}
BUDGET = 15000     # euros, au plus

total = sum(ITEMS.values())
print("total :", total, "euros ; marge :", BUDGET - total, "euros")
for name, price in ITEMS.items():
    share = f"{100 * price / total:.1f}".replace(".", ",")
    print(f"{name} : {share} %")
```

# Pièges classiques

> **Piège classique** : choisir le dessin avant la question.
>
> **Copie fautive.** Pour expliquer comment relancer la machine, l'élève rend un beau croquis de la machine.
>
> **Diagnostic.** Le croquis montre la forme. Il ne dit ni par quoi commencer, ni que faire si cela rate.
>
> **Correction.** La question est « dans quel ordre agir ? » : on dessine un algorithme.

> **Piège n°2** : calculer toutes les marges dans le même sens.
>
> **Copie fautive.** « Cadence : au moins 6 cartons par minute, mesure 7. Marge = 6 − 7 = −1 : refusé. »
>
> **Diagnostic.** La machine va plus vite que demandé. Elle devrait être acceptée.
>
> **Correction.** Pour « au moins », la marge est mesure moins limite : $7 - 6 = 1$ carton par minute. L'exigence est respectée.

> **Piège n°3** : oublier des interacteurs.
>
> **Copie fautive.** Autour d'une trottinette, l'élève place seulement le conducteur et la route.
>
> **Diagnostic.** Parcourez les quatre familles. Il manque les piétons, le chargeur, la pluie et l'information de vitesse.
>
> **Correction.** On fait une ligne par famille avant de dessiner.

> **Piège n°4** : convertir des mètres carrés comme des mètres.
>
> **Copie fautive.** « 3 m² = 300 cm², car 1 m = 100 cm. »
>
> **Diagnostic.** 300 cm², c'est la moitié d'une feuille de cahier. La machine n'y tient pas.
>
> **Correction.** On multiplie par 100 pour la longueur **et** par 100 pour la largeur : 3 m² font 30 000 cm².

> **Piège n°5** : mettre une machine dans la boîte du SADT.
>
> **Copie fautive.** La boîte contient « robot de palettisation ».
>
> **Diagnostic.** Un robot est un objet, pas une activité. La boîte doit contenir un verbe.
>
> **Correction.** On écrit « palettiser les cartons » dans la boîte, et le robot passe en dessous.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Quelle représentation choisir ?

**Difficulté : 1/5**

Pour chaque situation, choisir entre croquis, schéma, graphique, algorithme et modélisation. Justifier en quelques mots.

1. Expliquer à un ami comment réinitialiser sa montre connectée.
2. Montrer comment la batterie d'un téléphone se vide pendant la journée.
3. Proposer rapidement la forme d'une coque de protection, pendant une réunion.
4. Vérifier que deux pièces s'emboîtent, avant de les imprimer en 3D.
5. Montrer comment la lampe, la pile et l'interrupteur d'une lampe de poche sont reliés.

**Solution**

1. **Algorithme.** Il faut un ordre d'actions, avec un « si cela ne marche pas ».
2. **Graphique.** Une grandeur, la charge, dépend d'une autre, l'heure.
3. **Croquis.** On cherche une forme, vite, à main levée.
4. **Modélisation.** On peut tourner les pièces et les rapprocher à l'écran.
5. **Schéma.** On veut voir les liens, pas la forme.

## Exercice 2 — Autour d'un aspirateur robot

**Difficulté : 2/5**

Un aspirateur robot nettoie un appartement. On le commande avec un téléphone. Il revient seul sur son chargeur.

1. Donner un interacteur extérieur pour chacune des quatre familles.
2. La famille a un chat et un escalier. Ces deux interacteurs étaient-ils dans votre liste ? Que risque-t-on à les oublier ?
3. La brosse du robot est-elle un interacteur extérieur ?

**Solution**

1. **Usagers** : les habitants. **Données** : les horaires de nettoyage envoyés par le téléphone. **Autres objets** : le chargeur, les meubles. **Environnement** : la poussière, le sol.

2. Le chat peut bloquer le robot, ou avoir peur. L'escalier peut le faire tomber. Si on les oublie, on n'ajoute ni capteur de vide, ni arrêt en cas d'obstacle.

3. Non. La brosse est une partie du robot. Un interacteur **extérieur** existe même quand le robot n'est pas là.

## Exercice 3 — L'expérience d'un retrait de colis

**Difficulté : 3/5**

Une consigne automatique garde des colis dans des casiers. L'utilisateur tape un code, puis un casier s'ouvre. Voici ce que raconte Inès :

« J'ai tapé mon code, rien ne s'est passé pendant dix secondes. Je l'ai retapé. L'écran a dit que le code était déjà utilisé. Un casier était ouvert derrière moi, je ne l'avais pas vu. »

1. Faire un tableau en trois étapes : ce qu'elle fait, ce qu'elle voit, ce qu'elle ressent.
2. Repérer les deux défauts de la consigne.
3. Écrire un algorithme qui les corrige.

**Solution**

1. Les trois étapes sont :

   | Ce qu'elle fait | Ce qu'elle voit | Ce qu'elle ressent |
   |---|---|---|
   | elle tape son code | un écran qui ne change pas | elle doute |
   | elle retape le code | « code déjà utilisé » | elle s'inquiète pour son colis |
   | elle se retourne | un casier ouvert | elle est soulagée, puis agacée |

2. L'écran ne dit pas que le code est reçu. Rien ne montre quel casier s'ouvre.

3. Un algorithme possible :

   - Attendre un code.
   - Afficher « code reçu, un instant ».
   - Si le code est juste : ouvrir le casier, allumer sa lampe et afficher « votre colis est dans le casier 12 ».
   - Sinon : afficher « code inconnu, essayez encore ».

**À retenir.** Le tableau montre le problème, l'algorithme montre la solution. Les deux représentations se complètent.

## Exercice 4 — Les marges d'un vélo électrique

**Difficulté : 3/5**

Un club veut acheter un vélo électrique. Voici ses exigences et les mesures faites sur un modèle.

| Exigence | Limite | Mesure |
|---|---|---|
| Autonomie | au moins 50 km | 62 km |
| Masse | au plus 24 kg | 24 kg |
| Prix | au plus 1 800 € | 1 890 € |
| Charge transportée | au moins 110 kg | 120 kg |

1. Calculer les quatre marges, avec leur unité.
2. Quelles exigences sont respectées ?
3. Le vendeur accorde 8 % de remise. Le vélo convient-il maintenant ?

**Solution**

1. Les marges se calculent dans le sens de chaque limite :

   - autonomie, « au moins » : $62 - 50 = 12$ km ;
   - masse, « au plus » : $24 - 24 = 0$ kg ;
   - prix, « au plus » : $1\,800 - 1\,890 = -90$ € ;
   - charge, « au moins » : $120 - 110 = 10$ kg.

2. L'autonomie, la masse et la charge sont respectées. Le prix ne l'est pas, car sa marge est négative.

3. La remise vaut $0{,}08 \times 1\,890 = 151{,}20$ €. Le prix devient $1\,890 - 151{,}20 = 1\,738{,}80$ €. La marge vaut alors $1\,800 - 1\,738{,}80 = 61{,}20$ € : le vélo convient.

## Exercice 5 — Le devis d'un convoyeur

**Difficulté : 4/5**

Un convoyeur se compose d'un châssis à 1 200 €, d'un moteur à 2 800 €, d'un variateur à 900 € et de capteurs à 300 €. Le **variateur** règle la vitesse du moteur. Le budget est de 5 000 € au plus.

1. Calculer le coût total et la marge.
2. Quelle part du total représente le moteur ? Arrondir au dixième de pour cent.
3. Le fabricant du moteur propose 10 % de remise. Le budget est-il tenu ? Quelle est la nouvelle marge ?
4. Le convoyeur mesure 2,4 m sur 0,6 m. Calculer sa surface au sol en m², puis en cm².

**Solution**

1. $1\,200 + 2\,800 + 900 + 300 = 5\,200$ €. La marge vaut $5\,000 - 5\,200 = -200$ € : le budget est dépassé.

2. $\dfrac{2\,800}{5\,200} \approx 0{,}538$, soit 53,8 %.

3. La remise vaut $0{,}10 \times 2\,800 = 280$ €. Le total devient $5\,200 - 280 = 4\,920$ €. La marge vaut $5\,000 - 4\,920 = 80$ € : le budget est tenu.

4. $2{,}4 \times 0{,}6 = 1{,}44$ m². On multiplie par 10 000 : 14 400 cm². On vérifie avec les longueurs en centimètres : $240 \times 60 = 14\,400$ cm².

**À retenir.** Négocier le poste le plus lourd a suffi. La même remise sur les capteurs n'aurait fait gagner que 30 €.

## Exercice 6 — Corriger les dessins d'un portail

**Difficulté : 4/5**

Cet exercice utilise la pieuvre, le FAST et le SADT. Un élève décrit un portail à moteur :

- **Pieuvre.** FP1 : « utiliser la prise de 230 V ». FC1 : « permettre aux habitants de franchir le passage ».
- **FAST.** « Comment ouvrir le portail ? En appuyant sur la télécommande. Comment appuyer sur la télécommande ? Avec un moteur. »
- **SADT.** Dans la boîte : « moteur ». À gauche : « ordre d'ouverture ». À droite : « portail ouvert ».

1. Corriger la pieuvre.
2. Corriger le FAST, avec trois fonctions techniques et leur solution.
3. Corriger l'actigramme SADT.

**Solution**

1. Les deux fonctions sont échangées. « Permettre aux habitants de franchir le passage » relie deux interacteurs, les habitants et le passage : c'est FP1. « Utiliser la prise de 230 V » ne touche que le réseau électrique : c'est FC1.

2. On demande « comment ouvrir le portail ? » :

   | Fonction technique | Solution |
   |---|---|
   | recevoir l'ordre | télécommande et récepteur |
   | transformer l'énergie électrique en mouvement | moteur |
   | pousser le portail | roue dentée et crémaillère |

   On vérifie vers la gauche : pourquoi un moteur ? Pour transformer l'énergie en mouvement. Pourquoi ? Pour ouvrir le portail.

3. La boîte contient un verbe : « ouvrir le passage ». À gauche entre le passage fermé, à droite sort le passage ouvert. L'ordre d'ouverture et l'énergie arrivent en haut. Le portail à moteur se place en bas.

**À retenir.** Une **crémaillère** est une barre à dents : la roue tourne, la barre avance.

## Exercice 7 — Ventouses ou pince ? (exercice pivot : décision)

**Difficulté : 5/5**

**Rappel.** Le [poids](../physique-chimie-3eme/03-forces-poids-equilibre.md) d'un objet de masse $m$ vaut $P = m \times g$, avec $g \approx 9{,}8$ N/kg. La force d'une [pression](../physique-chimie-3eme/07-changements-etat-pression.md) $p$ sur une surface $S$ vaut $F = p \times S$, avec $S$ en m².

Le robot doit saisir des cartons de 12 kg. Les cartons se touchent sur la palette : il reste 1 cm au plus entre deux cartons. Le budget de cette partie est de 1 000 € au plus. Par sécurité, la force disponible doit valoir au moins deux fois le poids.

- **Quatre ventouses, 900 €.** Elles prennent le carton par le dessus. Chaque ventouse a une surface de 10 cm². La pompe crée une différence de pression de 60 000 Pa.
- **Une pince, 750 €.** Elle serre avec 500 N. Ses doigts demandent 8 cm de chaque côté du carton.

1. Calculer la force exigée.
2. Calculer la force des quatre ventouses.
3. Faire le tableau des marges des deux solutions, puis choisir.
4. Les cartons passent à 14 kg. Une ventouse de plus coûte 60 €. Combien de ventouses faut-il ? Le budget est-il tenu ?

**Solution**

1. Le poids vaut $12 \times 9{,}8 = 117{,}6$ N. On exige le double : $2 \times 117{,}6 = 235{,}2$ N au moins.

2. On convertit la surface : 10 cm² font 0,001 m². Une ventouse donne $60\,000 \times 0{,}001 = 60$ N. Quatre ventouses donnent $4 \times 60 = 240$ N.

3. Les marges sont :

   | Exigence | Limite | Ventouses | Pince |
   |---|---|---|---|
   | Force | au moins 235,2 N | $240 - 235{,}2 = 4{,}8$ N | $500 - 235{,}2 = 264{,}8$ N |
   | Place entre les cartons | au plus 1 cm | $1 - 0 = 1$ cm | $1 - 8 = -7$ cm |
   | Prix | au plus 1 000 € | $1\,000 - 900 = 100$ € | $1\,000 - 750 = 250$ € |

   La pince a deux belles marges, mais elle rate la place. On choisit les **ventouses**.

4. Le poids vaut $14 \times 9{,}8 = 137{,}2$ N, donc la force exigée est 274,4 N. On divise par 60 : $274{,}4 \div 60 \approx 4{,}6$. Il faut **5 ventouses**. Elles donnent 300 N, avec une marge de 25,6 N. Le prix devient $900 + 60 = 960$ € : le budget est tenu, avec 40 € de marge.

**À retenir.** Une seule marge négative élimine une solution. Deux grandes marges ne la rattrapent pas.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Vous devez expliquer dans quel ordre évacuer le collège en cas d'incendie. Croquis, graphique ou algorithme ? Justifiez.
2. Donnez quatre interacteurs extérieurs d'une trousse, un par famille si possible. Quelle famille reste vide ?
3. Un sac doit peser 1 200 g au plus. On mesure 1 150 g. Calculez la marge. L'exigence est-elle respectée ?
4. Une lampe doit éclairer pendant au moins 8 heures. On mesure 7,5 heures. Calculez la marge et concluez.
5. Cette question vient du chapitre 1. Un élève écrit : « Le besoin est d'avoir une pince ». Que lui répondez-vous ?

**Solution**

1. **Un algorithme.** La question porte sur l'ordre des actions, avec une condition : « si le couloir est enfumé, prendre l'autre escalier ». À revoir : [Cinq façons de montrer un objet](#cinq-facons-de-montrer-un-objet).
2. **L'élève, les stylos, le sac, la pluie.** La famille des données reste vide : une trousse n'échange pas d'information. À revoir : [Les interacteurs](#les-interacteurs-ce-qui-entoure-l-objet).
3. **50 g, exigence respectée.** La limite est « au plus » : 1 200 moins 1 150. À revoir : [La marge d'une exigence](#la-marge-d-une-exigence).
4. **Une demi-heure de trop peu, exigence ratée.** La limite est « au moins » : 7,5 moins 8 donne un nombre négatif. À revoir : [La marge d'une exigence](#la-marge-d-une-exigence).
5. **Une pince est une solution.** Le besoin est de saisir le carton, et des ventouses y répondent aussi. À revoir : [l'objet technique et le besoin](01-objet-technique-besoin-bete-a-cornes.md).

## L'essentiel

- On choisit une représentation en partant de la **question** posée.
- Les interacteurs extérieurs : usagers, données, autres objets, environnement.
- L'expérience de l'utilisateur : ce qu'il fait, ce qu'il voit, ce qu'il ressent.
- La marge est positive quand l'exigence est respectée :
  - « au plus » : **limite − mesure**
  - « au moins » : **mesure − limite**
- Pour aller plus loin : la pieuvre dit pour qui, le FAST dit comment, le SADT dit ce qui entre et ce qui sort.
- Image mentale : l'objet est une maison. Le croquis montre la façade, la liste des interacteurs montre le quartier, l'algorithme montre le chemin pour y entrer.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Choisir un dessin | écrire la question, puis lire le tableau | Les formules, exercice 1 |
| Ne rien oublier autour d'un objet | quatre familles d'interacteurs | Exercice 2 |
| Trouver ce qu'il faut améliorer | tableau : ce qu'il fait, voit, ressent | Exercice 3 |
| Vérifier une exigence | marge positive ou nulle, dans le bon sens | Les formules, exercice 4 |
| Vérifier un devis | total des postes, puis marge | Exemple travaillé, exercice 5 |
| Passer des m² aux cm² | multiplier par 10 000 | Les formules, exercice 5 |
| Séparer FP et FC | compter les interacteurs reliés : deux ou un | Exercice 6 |
| Comparer deux solutions | tableau des marges, une négative élimine | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de technologie du cycle 4*, BO n° 9 du 29 février 2024](https://www.education.gouv.fr/bo/2024/Hebdo9/MENE2402802A) : interacteurs extérieurs, modes de représentation, expérience de l'utilisateur.
- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : fonctions principales, fonctions contraintes, lecture du FAST.
- [Éduscol STI, *Cahier des charges et contraintes*, fiche de connaissances du cycle 4](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/pedagogiques/18030/18030-cahier-des-charges-contraintes.pdf) : contraintes et exigences.

## Vidéos et liens

Pour vous entraîner sur la pieuvre, le FAST et le SADT, chaque cours de BUT a sept exercices corrigés, du plus simple au plus difficile. Commencez par les deux premiers.

- [Exercices sur la pieuvre](../../conception-industrielle/fil-1-analyse-besoin/milieu-exterieur-pieuvre.md#exercices-corriges) : la machine à café, puis le poste de vissage
- [Exercices sur le FAST](../../conception-industrielle/fil-2-analyse-technique/diagramme-fast.md#exercices-corriges) : fonction ou solution, puis la case mal placée
- [Exercices sur le SADT](../../conception-industrielle/fil-2-analyse-technique/sadt-idef0.md#exercices-corriges) : le lave-linge, puis les cartons perdus
- [Programme de technologie du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
