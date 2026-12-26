---
id: Timmy-INF-IAR-NEUR-002
titre: Réseaux de neurones, apprendre en corrigeant ses erreurs
niveau: expert
classe: BAC+3
filiere: [BUT]
tags: [but-informatique, réseau de neurones, descente de gradient, rétropropagation, convolution, transfert d'apprentissage]
metiers: [Développement avec l'IA, Applications métier]
ordre: 2
resume: Un neurone artificiel ne sait faire qu'une addition et une comparaison. Mis bout à bout, des milliers de ces calculs reconnaissent un visage ou une fissure. Ce cours construit un réseau à la main, le fait apprendre en Python sans bibliothèque, puis explique pourquoi il faut plusieurs couches, comment régler la vitesse d'apprentissage et que faire avec peu d'images.
---

> **Fil rouge Intelligence artificielle** · **Vient de** : [apprendre par l'exemple](apprendre-par-l-exemple.md), [dérivées](../../mathematiques/fil-1-linearite/derivees-differentielles.md) et [fonctions de plusieurs variables](../../mathematiques/fil-1-linearite/fonctions-plusieurs-variables.md) (mathématiques) · **Sert à** : [suivre un modèle en service](suivre-un-modele-en-service.md), [modèle de langage local](../architecture/modele-de-langage-local.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · ressource R5.Admin.08 « Techniques d'intelligence artificielle » : « Techniques d'apprentissage automatique (machine learning), analyse et prédiction », complément sur les réseaux de neurones, qui ne sont pas nommés dans ce programme

**À la fin de ce cours, vous saurez :**

- calculer la sortie d'un neurone (exercice 1) ;
- compter les paramètres d'un réseau (exercice 2) ;
- régler la vitesse d'apprentissage et savoir s'arrêter (exercices 3 et 4) ;
- expliquer ce que voit un filtre, et partir d'un réseau déjà entraîné (exercices 5 et 6) ;
- démontrer pourquoi une seule couche ne suffit pas (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un jury qui pèse les avis

Faut-il prendre un parapluie ? Vous écoutez la météo, le ciel et votre voisin. Vous faites confiance à la météo, moins au voisin. Vous additionnez, et si le total dépasse un certain niveau, vous prenez le parapluie.

Un **neurone artificiel** fait ce calcul.

- Chaque entrée a un **poids** : la confiance qu'on lui accorde.
- On additionne les avis pesés.
- Une fonction d'**activation** transforme le total en réponse.

::: facile
Chaque avis a un poids.
On additionne les avis pesés.
Au-dessus d'un niveau, on dit oui.
:::

## Des couches qui se passent le relais

![Un réseau à trois entrées, une couche cachée de quatre neurones et une sortie](img/neur-reseau.svg)

**Sur le schéma.**

- **Entrées.** Les nombres que l'on connaît.
- **Couche cachée.** Chaque neurone cherche un petit indice.
- **Sortie.** Elle combine ces indices.
- **Interprétation.** Pour une photo, les premières couches voient des bords, les suivantes des formes, les dernières des objets.

::: facile
La 1re couche voit des détails.
La suivante les assemble.
La sortie donne la réponse.
:::

## Descendre une montagne dans le brouillard

Au début, les poids sont pris au hasard. Le réseau se trompe beaucoup. L'erreur est une montagne, et l'on veut rejoindre la vallée, sans rien voir.

On tâte le sol avec le pied, on repère la pente, et l'on fait un pas vers le bas. Puis on recommence. Cette méthode s'appelle la **descente de gradient**. Trop petits, les pas prennent la nuit. Trop grands, ils font sauter par-dessus la vallée.

::: facile
L'erreur est une montagne.
On sent la pente sous ses pieds.
On fait un pas vers le bas.
On recommence.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Poids, biais | les nombres que le réseau apprend | $w = 0{,}9$ et $b = 0{,}2$ |
| Activation | fonction appliquée au total | garder le total s'il est positif |
| Perte | mesure de l'erreur | écart au carré |
| Taux d'apprentissage $\eta$ | taille d'un pas | 0,05 |
| Époque | un passage sur tous les exemples | on en fait des dizaines |
| Rétropropagation | calcul de la pente, de la sortie vers l'entrée | voir l'exemple |

::: facile
Poids : ce que le réseau apprend.
Perte : combien il se trompe.
Époque : un tour de tous les exemples.
:::

# Les règles et les outils

## Le calcul d'un neurone

$$z = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b \qquad a = g(z)$$

Les activations les plus courantes :

- $g(z) = \max(0, z)$, appelée ReLU, pour les couches cachées ;
- la **sigmoïde**, $g(z) = \dfrac{1}{1 + e^{-z}}$, qui donne un nombre entre 0 et 1, lu comme une probabilité.

Sans activation, dix couches n'en feraient qu'une : des additions pesées restent des additions pesées.

## Apprendre : un pas contre la pente

Pour chaque poids, on calcule la dérivée de la perte $L$, puis on corrige :

$$w \leftarrow w - \eta\,\frac{\partial L}{\partial w}$$

La dérivée s'obtient **en chaîne**. Pour une perte $(z - y)^2$ et un neurone $z = w x + b$ :

- la perte dépend de $z$ : pente $2\,(z - y)$ ;
- $z$ dépend de $w$ : pente $x$ ;
- on multiplie : $\dfrac{\partial L}{\partial w} = 2\,(z - y)\,x$.

Avec plusieurs couches, on répète ce produit en remontant, de la sortie vers l'entrée.

## Éviter le par cœur

Un grand réseau peut réciter tous ses exemples. Quatre remèdes :

- **plus d'exemples**, ou des exemples modifiés : photo tournée, plus sombre ;
- **s'arrêter tôt**, quand l'erreur de validation remonte ;
- **éteindre au hasard** une partie des neurones pendant l'apprentissage ;
- **punir les grands poids**, en ajoutant leur carré à la perte.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Apprendre par l'exemple<br/>(BAC+3)"] --> C["Réseaux de neurones<br/>(BAC+3)"]
    B["Dérivées<br/>(BAC+1)"] --> C
    C --> D["Suivre un modèle<br/>en service (BAC+3)"]
    C --> E["Modèle de langage<br/>local (BAC+3)"]
```

# Exemple travaillé

**Un seul neurone, un seul exemple.** L'entrée est $x = 2$, la bonne réponse $y = 3$. On part de $w = 0{,}5$ et $b = 0$, sans activation, avec $\eta = 0{,}05$.

**Étape 1, l'aller.** $z = 0{,}5 \times 2 + 0 = 1$. L'erreur au carré vaut $(1 - 3)^2 = 4$.

**Étape 2, le retour.** La pente selon $z$ est $2 \times (1 - 3) = -4$. Selon $w$ : $-4 \times 2 = -8$. Selon $b$ : $-4$.

**Étape 3, corriger.** $w = 0{,}5 + 0{,}4 = 0{,}9$ et $b = 0 + 0{,}2 = 0{,}2$.

**Étape 4, recommencer.** $z = 0{,}9 \times 2 + 0{,}2 = 2$. L'erreur tombe à 1. À chaque tour, l'écart est divisé par deux.

**Étape 5, un vrai réseau.** Le programme suivant apprend une règle à deux entrées : répondre 1 si **une seule** des deux vaut 1. On l'appelle le « ou exclusif ». Un neurone seul n'y arrive pas, et l'exercice 7 dit pourquoi. Trois neurones cachés suffisent.

```python run
import math
import random

random.seed(1)
CASES = [((0, 0), 0), ((0, 1), 1), ((1, 0), 1), ((1, 1), 0)]
HIDDEN, RATE = 3, 2.0


def squash(z):
    return 1 / (1 + math.exp(-z))


w = [[random.uniform(-1, 1) for _ in range(3)]
     for _ in range(HIDDEN)]
v = [random.uniform(-1, 1) for _ in range(HIDDEN + 1)]


def forward(x):
    h = [squash(a * x[0] + b * x[1] + c) for a, b, c in w]
    total = sum(p * q for p, q in zip(v, h)) + v[-1]
    return h, squash(total)


def loss():
    return sum((forward(x)[1] - y) ** 2 for x, y in CASES)


for epoch in range(4001):
    if epoch in (0, 100, 1000, 4000):
        print(f"époque {epoch} : perte {loss():.3f}"
              .replace(".", ","))
    for x, y in CASES:
        h, out = forward(x)
        slope = 2 * (out - y) * out * (1 - out)
        for i in range(HIDDEN):
            back = slope * v[i] * h[i] * (1 - h[i])
            v[i] -= RATE * slope * h[i]
            for j, value in enumerate((x[0], x[1], 1)):
                w[i][j] -= RATE * back * value
        v[-1] -= RATE * slope
for x, y in CASES:
    print(f"{x} : attendu {y}, réponse {forward(x)[1]:.2f}"
          .replace(".", ","))
```

# Pièges classiques

> **Piège classique** : croire que le réseau « comprend ». **Copie fautive :** « Il sait ce qu'est une fissure. » **Diagnostic :** il a trouvé un motif, peut-être l'ombre de la lampe. **Correction :** tester avec d'autres lampes, d'autres fonds, d'autres jours.

> **Piège n°2** : donner des entrées d'échelles très différentes. **Copie fautive :** « Température 800, épaisseur 0,002. » **Diagnostic :** la montagne devient un ravin étroit, et la descente zigzague. **Correction :** ramener chaque entrée autour de zéro, avec un écart type de 1.

> **Piège n°3** : choisir un grand réseau d'emblée. **Copie fautive :** « 600 photos, 50 couches, à partir de zéro. » **Diagnostic :** il récitera. **Correction :** partir d'un réseau déjà entraîné.

> **Piège n°4** : lire la sortie comme une certitude. **Copie fautive :** « Il a dit 0,99, donc c'est sûr. » **Diagnostic :** devant une photo de chat, un détecteur de fissures répond aussi 0,99. **Correction :** calibrer, et prévoir une réponse « je ne sais pas ».

> **Piège n°5** : prendre un réseau quand un tableau suffit. **Copie fautive :** « Vingt colonnes, mille lignes, un réseau profond. » **Diagnostic :** un modèle simple fait souvent aussi bien, et s'explique. **Correction :** essayer le simple d'abord.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le neurone du parapluie

**Difficulté : 1/5**

**Énoncé.** Un neurone a pour poids 0,6 (météo), 0,3 (ciel) et 0,1 (voisin), et un biais de −0,5. Chaque avis vaut 0 ou 1. On sort le parapluie si $z > 0$.

1. La météo dit oui, les deux autres non. Que fait-on ?
2. Le ciel et le voisin disent oui, la météo non. Que fait-on ?
3. Que change un biais de −0,2 ?

**Solution**

1. **On le prend.** $0{,}6 - 0{,}5 = 0{,}1$.
2. **On le laisse.** $0{,}4 - 0{,}5 = -0{,}1$.
3. **On devient prudent.** Le ciel seul suffit alors : $0{,}3 - 0{,}2 > 0$. Le biais règle la facilité à dire oui.

## Exercice 2 — Compter les poids

**Difficulté : 2/5**

**Énoncé.** Dans une couche dense, chaque neurone reçoit toutes les entrées, et possède un biais.

1. Combien de paramètres a un réseau de 10 entrées, 20 neurones cachés et une sortie ?
2. On branche une image de 100 × 100 points sur 100 neurones. Combien ?
3. On utilise plutôt 16 petits filtres de 3 × 3, avec un biais chacun, promenés sur toute l'image. Combien ?

**Solution**

1. **241.** $20 \times (10 + 1) + 1 \times (20 + 1)$.
2. **1 000 100.** $100 \times (10\,000 + 1)$. Il faudrait énormément d'images.
3. **160.** $16 \times (9 + 1)$. Le même filtre sert partout : une fissure reste une fissure, en haut comme en bas.

## Exercice 3 — La taille du pas

**Difficulté : 3/5**

**Énoncé.** On cherche le minimum de $L(w) = w^2$, en partant de $w = 1$. La pente vaut $2w$.

1. Montrez que chaque pas multiplie $w$ par $1 - 2\eta$.
2. Calculez les quatre premières valeurs pour $\eta = 0{,}1$, puis 0,5, puis 1, puis 1,1.
3. Que conclure ?

**Solution**

1. **$w - \eta \times 2w = (1 - 2\eta)\,w$.**
2. **Voici les valeurs.**

   | $\eta$ | Facteur | Suite |
   |---|---|---|
   | 0,1 | 0,8 | 0,8 ; 0,64 ; 0,51 ; 0,41 |
   | 0,5 | 0 | 0 ; 0 ; 0 ; 0 |
   | 1 | −1 | −1 ; 1 ; −1 ; 1 |
   | 1,1 | −1,2 | −1,2 ; 1,44 ; −1,73 ; 2,07 |

3. **Trop petit : lent. Trop grand : l'erreur monte.** Une perte qui augmente à chaque époque est le signe d'un pas trop long. On le divise par dix.

![Quatre descentes sur une même vallée selon la taille du pas](img/neur-ex-pas.svg)

**Sur le graphe.**

- **Points bleus.** Un petit pas : on descend sagement.
- **Points rouges.** Un pas trop grand : on remonte de l'autre côté, chaque fois plus haut.
- **Interprétation.** Le réglage le plus important d'un réseau tient en un seul nombre.

## Exercice 4 — S'arrêter à temps

**Difficulté : 3/5**

**Énoncé.** Voici les erreurs pendant l'apprentissage.

| Époque | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|
| Entraînement | 0,40 | 0,25 | 0,16 | 0,10 | 0,06 | 0,03 |
| Validation | 0,42 | 0,30 | 0,24 | 0,23 | 0,27 | 0,33 |

1. À quelle époque faut-il s'arrêter ?
2. Que se passe-t-il ensuite ?
3. Pourquoi attendre quand même quelques époques de plus avant de couper ?

**Solution**

1. **Vers la 20e.** L'erreur de validation y est la plus basse.
2. **Le réseau récite.** L'erreur d'entraînement baisse encore, et l'autre remonte.
3. **La courbe tremble.** Une petite remontée peut être un hasard. On garde une copie des meilleurs poids, on attend cinq époques, puis on revient à cette copie.

## Exercice 5 — Ce que voit un filtre

**Difficulté : 4/5**

**Énoncé.** Une ligne d'image contient les gris 10, 10, 10, 50, 50. Le filtre $(-1 ; 1)$ se promène : à chaque place, il calcule « voisin de droite moins point ».

1. Calculez les quatre résultats.
2. Que détecte-t-il ?
3. On éclaire davantage : tous les gris augmentent de 30. Que devient le résultat ?
4. Que répond-il à une ligne 10, 20, 30, 40, 50 ?

**Solution**

1. **0, 0, 40, 0.**
2. **Un bord**, et sa place.
3. **Il ne change pas.** Le filtre regarde des différences. Il résiste à un éclairage plus fort et uniforme.
4. **10 partout.** Un dégradé, donc aucun bord net. Dans un réseau, personne n'écrit ces filtres : l'apprentissage les trouve.

## Exercice 6 — Six cents photos

**Difficulté : 4/5**

**Énoncé.** On a 600 photos de pièces, dont 60 avec un défaut. Un réseau déjà entraîné sur des millions d'images résume chaque photo en 2 048 nombres. On ne réapprend que la dernière couche, à deux sorties.

1. Combien de paramètres faut-il apprendre ?
2. Pourquoi cela marche-t-il, alors que ce réseau n'a jamais vu ces pièces ?
3. Comment répartir les photos ?
4. Le réseau répond toujours « bonne pièce ». D'où cela vient-il ? Que faire ?

**Solution**

1. **4 098.** $2 \times (2\,048 + 1)$, au lieu de plusieurs millions.
2. **Les bords et les textures existent partout.** Ces premières couches resservent telles quelles.
3. **Par exemple 420, 90 et 90, avec 10 % de défauts dans chaque paquet.** Et toutes les photos d'une même pièce ensemble.
4. **Du déséquilibre : 90 % de bonnes pièces.** On donne plus de poids aux erreurs sur les défauts, on ajoute des photos de défauts, puis on choisit le seuil avec les coûts.

## Exercice 7 — Le mur du neurone seul (exercice pivot : inéquations)

**Difficulté : 5/5**

**Énoncé.** On veut un neurone qui répond « oui » ($z > 0$) pour $(0 ; 1)$ et $(1 ; 0)$, et « non » ($z \leq 0$) pour $(0 ; 0)$ et $(1 ; 1)$. Il calcule $z = w_1 x_1 + w_2 x_2 + b$.

**Rappel.** Le cours [équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) montre que l'on peut additionner deux inégalités de même sens.

1. Démontrez que c'est impossible.
2. Donnez l'image de cette impossibilité sur un dessin.
3. On ajoute deux neurones cachés : $h_1 = \max(0, x_1 + x_2)$ et $h_2 = \max(0, x_1 + x_2 - 1)$. La sortie est $h_1 - 2 h_2$. Vérifiez les quatre cas.
4. Pourquoi l'activation est-elle indispensable ici ?

**Solution**

1. **On suppose qu'un tel neurone existe, et l'on aboutit à une contradiction.**

::: demonstration

**Données.** Les quatre réponses voulues.

**On cherche.** À montrer qu'aucun choix de $w_1$, $w_2$ et $b$ ne convient.

**Raisonnement.** Démonstration par l'absurde : on suppose que ces trois nombres existent.

:::: calcul Additionner les inégalités
- [3] Les deux « oui » donnent $w_2 + b > 0$ et $w_1 + b > 0$. On additionne : $w_1 + w_2 + 2b > 0$.
- [3] Les deux « non » donnent $b \leq 0$ et $w_1 + w_2 + b \leq 0$. On additionne : $w_1 + w_2 + 2b \leq 0$.
- [4] Le même nombre serait à la fois strictement positif, et négatif ou nul.
- [1] On aurait :

  $$0 < w_1 + w_2 + 2b \leq 0$$

::::

**Conclusion.** C'est impossible : aucun neurone seul ne réussit. Les nombres sont ici sans unité.

:::

2. **Un neurone trace une droite.** D'un côté il dit oui, de l'autre non. Les deux « oui » sont dans des coins opposés du carré. Aucune droite ne les sépare des deux « non ».

3. **0, 1, 1 et 0.** Pour $(1 ; 1)$ : $h_1 = 2$, $h_2 = 1$, et $2 - 2 = 0$.

4. **Sans elle, la sortie redevient une addition pesée.** On retomberait sur le cas impossible. C'est la cassure de $\max(0, z)$ qui plie l'espace.

![Quatre coins d'un carré, deux oui et deux non en diagonale ; aucune droite ne les sépare, deux droites y arrivent](img/neur-ex-xor.svg)

**Sur le graphe.**

- **Points verts.** Les « oui ».
- **Points rouges.** Les « non ».
- **Bande bleue.** Ce que deux neurones cachés découpent ensemble.
- **Interprétation.** Chaque neurone donne un coup de ciseaux droit. Avec assez de coups, on découpe n'importe quelle forme.

```python run
from itertools import product

CASES = {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}


def one_neuron(w1, w2, b, x):
    return int(w1 * x[0] + w2 * x[1] + b > 0)


grid = [i / 4 for i in range(-12, 13)]
best = max(sum(one_neuron(w1, w2, b, x) == y
               for x, y in CASES.items())
           for w1, w2, b in product(grid, repeat=3))
print(f"{len(grid) ** 3} neurones essayés,",
      f"au mieux {best} bonnes réponses sur 4")

for x, y in CASES.items():
    h1 = max(0, x[0] + x[1])
    h2 = max(0, x[0] + x[1] - 1)
    print(f"{x} : deux couches {h1 - 2 * h2}, attendu {y}")
```

**Ce que cela représente.**

- **Données.** Quatre points et deux réponses.
- **Méthode.** On additionne les inégalités : $w_1 + w_2 + 2b > 0$, puis l'inverse.
- **Résultat.** $0 < 0$ : une contradiction, donc aucun neurone.
- **Interprétation.** Cette petite preuve a freiné les réseaux de neurones pendant des années. La réponse tenait en une couche de plus.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que calcule un neurone ?
2. Dans quel sens corrige-t-on un poids ?
3. L'erreur augmente à chaque époque. Que change-t-on d'abord ?
4. On a peu de photos. Quelle solution choisir ?
5. Le réseau est prêt. Comment choisir son seuil de décision ?

**Solution**

1. **Une somme pesée, plus un biais, puis une activation.** À revoir : [Le calcul d'un neurone](#le-calcul-d-un-neurone).
2. **Contre la pente de la perte.** À revoir : [Apprendre : un pas contre la pente](#apprendre-un-pas-contre-la-pente).
3. **Le taux d'apprentissage, à réduire.** À revoir : [Exercice 3](#exercice-3-la-taille-du-pas).
4. **Partir d'un réseau déjà entraîné.** À revoir : [Exercice 6](#exercice-6-six-cents-photos).
5. **Avec le coût de chaque erreur.** À revoir : [apprendre par l'exemple](apprendre-par-l-exemple.md).

## L'essentiel

- Un neurone pèse, additionne, puis décide.
- Les couches assemblent des détails en formes.
- Apprendre, c'est descendre la pente de l'erreur, pas à pas.
- Sans activation, les couches ne servent à rien.
- Peu de données : on réutilise un réseau existant.
- Trois formules :
  - $\boldsymbol{a = g(w_1 x_1 + \dots + w_n x_n + b)}$ pour le neurone
  - $\boldsymbol{w \leftarrow w - \eta\,\dfrac{\partial L}{\partial w}}$ pour apprendre
  - $\boldsymbol{n\,(e + 1)}$ paramètres pour $n$ neurones et $e$ entrées
- Image mentale : la descente dans le brouillard.

# Récapitulatif / antisèche

| Ce que j'observe | Cause probable | Ce que je fais |
|---|---|---|
| L'erreur monte | pas trop grand | diviser $\eta$ par dix |
| L'erreur baisse très lentement | pas trop petit, entrées mal réglées | ramener les entrées à la même échelle |
| Bon à l'entraînement, mauvais ailleurs | par cœur | s'arrêter tôt, ajouter des exemples |
| Mauvais partout | réseau trop simple, ou données muettes | ajouter des neurones, revoir les variables |
| Toujours la même réponse | classes déséquilibrées | peser les erreurs rares |
| Bon au laboratoire, mauvais en atelier | les photos ne se ressemblent pas | récolter sur place |

# Ressources et liens

## Sources du cours

- [Ministère de l'Enseignement supérieur, programme national du BUT Informatique (2023)](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2023-12/informatique-30855.pdf) : ressource R5.Admin.08.
- [I. Goodfellow, Y. Bengio et A. Courville, *Deep Learning*](https://www.deeplearningbook.org/) : le livre de référence, lisible en ligne, en anglais.
- [Université Stanford, cours CS231n](https://cs231n.github.io/) : réseaux, rétropropagation et convolutions, avec des dessins, en anglais.

## Vidéos et liens

- [Vidéos : comprendre un réseau de neurones et la descente de gradient (YouTube)](https://www.youtube.com/results?search_query=reseau+de+neurones+descente+de+gradient+retropropagation+explication+francais)
- [Recherche par le sens](../bases-de-donnees/recherche-par-le-sens.md) : utiliser les nombres produits par un réseau pour comparer des textes.
