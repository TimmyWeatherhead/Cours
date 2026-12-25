---
id: Timmy-MAT-3EM-ECAL-001
titre: Équations et calcul littéral : remonter une formule
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, équations, calcul littéral, inverser une formule, vitesse de coupe]
ordre: 6
resume: Une vieille énigme raconte la vie du mathématicien Diophante en morceaux, un sixième pour l'enfance, la moitié avec son fils, et demande à quel âge il est mort. Ce cours apprend à traduire une histoire en équation, à retrouver le nombre caché, puis à retourner une formule pour calculer ce que l'on veut.
---

> **Fil rouge 5 (calcul littéral et formules)** · **Vient de** : [développer et factoriser](05-developper-factoriser-identites-remarquables.md), [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md) · **Sert à** : [fonctions affines](07-fonctions-affines.md), [théorème de Thalès](10-theoreme-de-thales.md), [algorithmique](14-algorithmique-programmation.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · calcul littéral, équations du premier degré, formules littérales

**À la fin de ce cours, vous saurez :**

- tester si un nombre est solution (exercice 1) ;
- résoudre une équation du premier degré (exercices 2 et 3) ;
- retourner une formule (exercice 4) ;
- mettre un problème en équation (exercices 5, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une égalité avec un nombre caché

« J'ai acheté 3 cahiers au même prix et un stylo à 2 €. J'ai payé 14 €. Combien coûte un cahier ? » On appelle $x$ le prix d'un cahier et on écrit $3x + 2 = 14$.

C'est une **équation** : une égalité où un nombre est caché. La résoudre, c'est trouver tous les nombres qui rendent l'égalité vraie. Ici, $x = 4$, car $3 \times 4 + 2 = 14$.

::: facile
x est le prix d'un cahier.
3 cahiers et 2 euros font 14 euros.
Avec x = 4, cela marche : 12 + 2 = 14.
4 est la solution.
:::

## Une balance que l'on garde en équilibre

Imaginez une balance. À gauche, 3 sachets identiques et 2 kg. À droite, 14 kg. Elle est en équilibre. On peut :

- enlever la même masse des **deux** côtés ;
- partager les deux côtés en autant de parts égales.

L'équilibre est conservé à chaque fois.

![Une balance en équilibre : 3x + 2 d'un côté et 14 de l'autre, puis 3x et 12, puis x et 4](img/inconnue-balance.svg)

**Sur le schéma.**

- **Première balance.** $3x + 2 = 14$.
- **Deuxième balance.** On a enlevé 2 de chaque côté : $3x = 12$.
- **Troisième balance.** On a divisé par 3 : $x = 4$.
- **Interprétation.** Chaque étape simplifie la question, sans changer la réponse.

::: facile
On enlève 2 à gauche et 2 à droite.
Il reste 3x = 12.
On divise chaque côté par 3.
On trouve x = 4.
:::

## Retourner une formule

La formule « distance = vitesse × temps » donne la distance. Et si l'on cherche le temps ? On traite la formule comme une équation dont l'inconnue est le temps : temps = distance ÷ vitesse.

::: facile
Une formule se lit à l'endroit ou à l'envers.
120 km = 60 km/h × 2 h.
Donc 2 h = 120 km ÷ 60 km/h.
:::

# Les formules

## Les règles de l'équilibre

On ne change pas les solutions d'une équation si, **des deux côtés** :

- on ajoute ou on enlève le même nombre ;
- on multiplie ou on divise par le même nombre, **différent de zéro**.

## Une méthode en cinq gestes

1. Développer les parenthèses et réduire.
2. Regrouper les $x$ d'un côté.
3. Regrouper les nombres de l'autre.
4. Diviser par le nombre placé devant $x$.
5. **Vérifier** dans l'équation de départ.

::: demonstration Résoudre a x + b = c

**Données.** Trois nombres $a$, $b$ et $c$. Le nombre $a$ n'est pas nul.

**On cherche.** Tous les nombres $x$ qui vérifient $ax + b = c$.

**Raisonnement.** Démonstration directe : on applique les deux règles de l'équilibre, puis on vérifie.

**Étape 1, enlever $b$ des deux côtés.** L'égalité devient :

$$ax = c - b$$

**Étape 2, diviser par $a$.** C'est permis, car $a$ n'est pas nul :

$$x = \frac{c - b}{a}$$

**Étape 3, vérifier.** Si l'on multiplie ce nombre par $a$, on trouve $c - b$. Si l'on ajoute $b$, on trouve $c$. Ce nombre est bien solution.

**Conclusion.** L'équation a **une seule** solution. Si $a$ est un prix en euros par cahier et $c - b$ un prix en euros, la solution est un nombre de cahiers.

**Source.** [Ministère de l'Éducation nationale, *Utiliser le calcul littéral*, ressource de mathématiques du cycle 4, page 3](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathnombrescalculcalcullitteraldocmaitre548358pdf-77631.pdf) : la résolution des équations du premier degré.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Développer<br/>chapitre 5"] --> E["Équations<br/>ce cours"]
    E --> F["Fonctions affines<br/>chapitre 7"]
    E --> T["Thalès et cosinus<br/>chapitres 10 et 11"]
    E --> A["Algorithmique<br/>chapitre 14"]
```

- **Avant.** On sait [développer](05-developper-factoriser-identites-remarquables.md) pour ouvrir une parenthèse.
- **Après.** Chercher un antécédent par une [fonction affine](07-fonctions-affines.md), c'est résoudre une équation.

# Exemple travaillé

**La situation.** Deux salles de sport se font concurrence. La première demande 30 € d'inscription, puis 12 € par mois. La seconde demande 90 € d'inscription, puis 8 € par mois. Au bout de combien de mois les deux coûtent-elles autant ?

**Étape 1, choisir l'inconnue.** On appelle $x$ le nombre de mois.

**Étape 2, traduire.** La première coûte $30 + 12x$. La seconde coûte $90 + 8x$.

**Étape 3, écrire l'équation.** On cherche l'égalité :

$$30 + 12x = 90 + 8x$$

**Étape 4, regrouper les $x$.** On enlève $8x$ des deux côtés : $30 + 4x = 90$.

**Étape 5, finir.** On enlève 30 : $4x = 60$. On divise par 4 : $x = 15$.

**Étape 6, vérifier.** $30 + 12 \times 15 = 210$ et $90 + 8 \times 15 = 210$. C'est juste.

**Étape 7, interpréter.** À **15 mois**, les prix sont égaux. Pour un an, la première est moins chère. Pour deux ans, c'est la seconde. Encore faut-il être sûr d'y aller deux ans !

![Deux droites : la salle A part de 30 euros, la salle B de 90 euros ; elles se croisent à 15 mois et 210 euros](img/inconnue-salles.svg)

**Sur le graphique.**

- **Avant 15 mois.** La droite bleue est plus basse : la salle A coûte moins cher.
- **Après 15 mois.** C'est l'inverse.
- **Interprétation.** La solution de l'équation est l'endroit où les droites se croisent.

```python run
def price_a(months):
    return 30 + 12 * months


def price_b(months):
    return 90 + 8 * months


for months in (6, 12, 15, 24):
    a, b = price_a(months), price_b(months)
    best = "A" if a < b else "B" if b < a else "égalité"
    print(f"{months} mois : A {a} €, B {b} €, choix : {best}")
```

# Pièges classiques

> **Piège classique** : agir d'un seul côté.
>
> **Copie fautive.** « $3x + 2 = 14$, donc $3x = 14$. »
>
> **Diagnostic.** On a enlevé 2 à gauche seulement : la balance penche.
>
> **Correction.** $3x = 14 - 2 = 12$.

> **Piège n°2** : diviser avant d'avoir isolé.
>
> **Copie fautive.** « $4x + 8 = 20$, donc $x + 8 = 5$. »
>
> **Diagnostic.** Le 8 n'a pas été divisé par 4.
>
> **Correction.** On enlève d'abord 8 : $4x = 12$, puis $x = 3$.

> **Piège n°3** : se tromper d'opération à la fin.
>
> **Copie fautive.** « $5x = 20$, donc $x = 15$. »
>
> **Diagnostic.** On a soustrait 5. Or $5x$ est une multiplication.
>
> **Correction.** On divise : $x = 4$.

> **Piège n°4** : oublier de répondre à la question.
>
> **Copie fautive.** « $x = 15$. »
>
> **Diagnostic.** 15 quoi ? L'exercice parle de mois.
>
> **Correction.** On termine par une phrase, avec l'unité.

> **Piège n°5** : garder une solution impossible.
>
> **Copie fautive.** « Il faut 7,5 personnes. »
>
> **Diagnostic.** L'équation ignore que l'on compte des personnes.
>
> **Correction.** On revient à l'histoire, et l'on choisit 7 ou 8 selon la question.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Solution ou pas ?

**Difficulté : 1/5**

**Énoncé.** Le nombre 3 est-il solution de ces équations ?

1. $2x + 1 = 7$
2. $5x - 4 = 2x + 4$
3. $x^2 = 9$

**Solution**

1. $2 \times 3 + 1 = 7$ : **oui**.
2. À gauche, $15 - 4 = 11$. À droite, $6 + 4 = 10$ : **non**.
3. $3^2 = 9$ : **oui**. Mais ce n'est pas la seule solution : −3 convient aussi.

## Exercice 2 — Trois équations simples

**Difficulté : 2/5**

**Énoncé.** Résolvez, puis vérifiez.

1. $3x - 7 = 14$
2. $x \div 4 + 2 = 9$
3. $5(x + 3) = 40$

**Solution**

1. $3x = 21$, donc $x = 7$. Vérification : $21 - 7 = 14$.
2. $x \div 4 = 7$, donc $x = 28$. Vérification : $7 + 2 = 9$.
3. $x + 3 = 8$, donc $x = 5$. Vérification : $5 \times 8 = 40$.

## Exercice 3 — Des x des deux côtés

**Difficulté : 3/5**

**Énoncé.** Résolvez.

1. $7x - 3 = 2x + 12$
2. $3(x - 2) = 2(x + 1)$
3. $4x + 1 = 4x + 5$
4. $2(x + 3) = 2x + 6$

**Solution**

1. $5x = 15$, donc $x = 3$.
2. $3x - 6 = 2x + 2$, donc $x = 8$.
3. On enlève $4x$ : $1 = 5$, c'est impossible. **Aucune solution.**
4. En développant, on trouve la même chose des deux côtés. **Tous les nombres** sont solutions.

## Exercice 4 — Fahrenheit, Celsius et vitesse

**Difficulté : 3/5**

**Énoncé.** Aux États-Unis, la température se lit en degrés Fahrenheit : $F = 1{,}8\,C + 32$, où $C$ est en degrés Celsius.

1. Il fait 25 °C. Quelle est la température en °F ?
2. Une recette américaine demande un four à 350 °F. Réglez votre four en °C.
3. Écrivez $C$ en fonction de $F$.
4. Pour quelle température les deux thermomètres affichent-ils le même nombre ?
5. Avec la formule $v = d \div t$, exprimez $t$. Combien de temps faut-il pour faire 45 km à 18 km/h ?

**Solution**

1. $1{,}8 \times 25 + 32 = 77$ °F.
2. $1{,}8\,C = 350 - 32 = 318$, donc $C \approx 177$ °C. On règle le four vers 180 °C.
3. $C = (F - 32) \div 1{,}8$.
4. On cherche $x = 1{,}8x + 32$. On enlève $1{,}8x$ : $-0{,}8x = 32$, donc $x = -40$. À **−40 degrés**, les deux échelles sont d'accord.
5. $t = d \div v = 45 \div 18 = 2{,}5$ h, soit 2 h 30 min.

## Exercice 5 — Le budget de la fête

**Difficulté : 3/5**

**Énoncé.** Une classe loue une salle 90 €. Le repas coûte 7,50 € par personne. Elle dispose de 300 €.

1. Écrivez le prix total pour $x$ personnes.
2. Combien de personnes peut-on inviter au maximum ?
3. Le nombre d'invités passe à 32. Quel budget faut-il ?

**Solution**

1. $90 + 7{,}5x$.
2. $90 + 7{,}5x = 300$ donne $7{,}5x = 210$, donc $x = 28$. On peut inviter **28 personnes**.
3. $90 + 7{,}5 \times 32 = 330$ €.

## Exercice 6 — Le frère qui a oublié son sac

**Difficulté : 4/5**

**Énoncé.** Lina part au collège à pied, à 4 km/h. Six minutes plus tard, son frère voit qu'elle a oublié son sac. Il part à vélo, à 16 km/h, sur le même chemin. Le collège est à 1 km.

1. Quelle distance Lina a-t-elle parcourue quand son frère démarre ?
2. On appelle $x$ la durée du trajet du frère, en heures. Écrivez la distance parcourue par chacun depuis la maison.
3. Écrivez l'équation, puis résolvez-la. Donnez la durée en minutes.
4. À quelle distance de la maison la rattrape-t-il ? Est-ce avant le collège ?
5. Et s'il part 12 minutes après elle ?

**Solution**

1. Six minutes font 0,1 h : $4 \times 0{,}1 = 0{,}4$ km.
2. Lina : $0{,}4 + 4x$. Son frère : $16x$.
3. $16x = 0{,}4 + 4x$, donc $12x = 0{,}4$ et $x = 0{,}4 \div 12$, soit 1/30 d'heure. Cela fait **2 minutes**.
4. $16 \div 30 \approx 0{,}53$ km : **avant** le collège.
5. Lina a pris 0,8 km d'avance. $12x = 0{,}8$ donne 1/15 d'heure, soit 4 minutes. La rencontre aurait lieu à $16 \div 15 \approx 1{,}07$ km. C'est **trop loin** : Lina est déjà arrivée.

## Exercice 7 — L'âge de Diophante (exercice pivot : modéliser)

**Difficulté : 5/5**

**Rappel.** Pour additionner des fractions, on choisit un dénominateur commun. Voir [fractions](02-nombres-rationnels-calcul-fractionnaire.md).

**Énoncé.** Une énigme ancienne raconte la vie de Diophante, un mathématicien d'Alexandrie. Son enfance dura un sixième de sa vie. Un douzième plus tard, il eut de la barbe. Après encore un septième, il se maria. Cinq ans après naquit son fils, qui vécut la moitié de la vie de son père. Diophante mourut quatre ans après son fils.

1. On appelle $x$ son âge à sa mort. Traduisez chaque étape de sa vie par une expression.
2. Écrivez l'équation.
3. Quel dénominateur commun choisir pour 6, 12, 7 et 2 ? Calculez la somme des quatre fractions.
4. Résolvez l'équation. À quel âge est-il mort ?
5. Vérifiez en écrivant les dates de sa vie.
6. Une élève propose une astuce : « Son âge est un entier divisible par 12 et par 7. » Pourquoi ? Que peut-on en déduire sans équation ? Quelle est la limite de cette astuce ?

**Solution**

1. Un sixième, un douzième et un septième de $x$, puis 5 ans, puis la moitié de $x$, puis 4 ans.

2. La somme de tous les morceaux est sa vie entière :

$$\frac{x}{6} + \frac{x}{12} + \frac{x}{7} + 5 + \frac{x}{2} + 4 = x$$

3. Le nombre 84 est dans les tables de 6, 12, 7 et 2. La somme des fractions vaut 14/84 + 7/84 + 12/84 + 42/84 = 75/84.

4. Il reste 9/84 de sa vie, et cela correspond à $5 + 4 = 9$ ans. Un quatre-vingt-quatrième vaut donc 1 an. **Il est mort à 84 ans.**

5. Enfance jusqu'à 14 ans, barbe à 21 ans, mariage à 33 ans, fils à 38 ans. Le fils vit 42 ans : Diophante a alors 80 ans. Quatre ans plus tard, il a 84 ans.

6. Si les étapes durent un nombre entier d'années, son âge est dans les tables de 12 et de 7, donc dans celle de 84. Un homme ne vit pas 168 ans : il reste 84. L'astuce **suppose** des années entières, alors que l'énigme ne le dit pas. L'équation, elle, n'a pas besoin de cette supposition.

![La vie de Diophante en frise : 14 ans d'enfance, 7 ans, 12 ans, 5 ans, 42 ans avec son fils, puis 4 ans](img/inconnue-diophante.svg)

**Sur le schéma.**

- **En bleu.** Les quatre fractions de sa vie.
- **En orange.** Les 9 années données en nombre.
- **Interprétation.** Les morceaux orange permettent de trouver la valeur d'une part.

```python run
from fractions import Fraction

parts = [Fraction(1, 6), Fraction(1, 12), Fraction(1, 7), Fraction(1, 2)]
years = 5 + 4
rest = 1 - sum(parts)
life = years / rest
print("somme des fractions :", sum(parts))
print("reste :", rest, "de la vie, soit", years, "ans")
print("âge à sa mort :", life, "ans")
print("morceaux :", ", ".join(str(part * life) for part in parts))
```

L'ordinateur simplifie 75/84 en 25/28 et 9/84 en 3/28.

**La leçon.** Le plus difficile n'est pas de résoudre l'équation, c'est de l'**écrire**. On nomme l'inconnue, on traduit phrase par phrase, puis on vérifie avec l'histoire.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Le nombre 2 est-il solution de $5x - 3 = 7$ ?
2. Résolvez $4x + 5 = 21$.
3. Résolvez $6x = 2x + 20$.
4. Avec $P = 4c$, exprimez $c$.
5. Cette question vient du chapitre 5. Développez $3(x - 2)$.

**Solution**

1. **Oui**, car $10 - 3 = 7$. À revoir : [Une égalité avec un nombre caché](#une-egalite-avec-un-nombre-cache).
2. **$x = 4$.** À revoir : [Une balance que l'on garde en équilibre](#une-balance-que-l-on-garde-en-equilibre).
3. **$x = 5$.** À revoir : [Une méthode en cinq gestes](#une-methode-en-cinq-gestes).
4. **$c = P \div 4$.** À revoir : [Retourner une formule](#retourner-une-formule).
5. **$3x - 6$.** À revoir : [développer et factoriser](05-developper-factoriser-identites-remarquables.md).

## L'essentiel

- Une équation est une égalité avec un nombre caché. La résoudre, c'est trouver toutes ses solutions.
- On fait la même opération des deux côtés, sans jamais diviser par zéro.
- On regroupe les $x$ d'un côté, les nombres de l'autre, puis on divise.
- On vérifie toujours dans l'équation de départ.
- Pour un problème : nommer l'inconnue, traduire, résoudre, vérifier, répondre par une phrase.
- Une formule se retourne comme une équation.
- Image mentale : une balance. Ce que je fais à gauche, je le fais à droite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Tester une solution | remplacer x des deux côtés | Exercice 1 |
| Résoudre une équation simple | défaire les opérations | Exercice 2 |
| Avoir des x d'un seul côté | enlever la même quantité | Exercice 3 |
| Retourner une formule | la traiter comme une équation | Exercice 4 |
| Comparer deux tarifs | écrire l'égalité des prix | Exemple travaillé |
| Traduire une histoire | une phrase, une expression | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Utiliser le calcul littéral*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathnombrescalculcalcullitteraldocmaitre548358pdf-77631.pdf) : équations et mise en équation.

## Vidéos et liens

- [Vidéo — Yvan Monka : les équations, le cours](https://youtu.be/WoTpA2RyuVU)
- [Vidéo — Yvan Monka : résoudre une équation](https://youtu.be/quzC5C3a9jM)
- [Vidéo — Paul Olivier : résoudre une équation](https://youtu.be/ezGlju-nR6s)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
