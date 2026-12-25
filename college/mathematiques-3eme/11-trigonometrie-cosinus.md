---
id: Timmy-MAT-3EM-TCOS-001
titre: "Trigonométrie : cosinus d'un angle aigu"
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, trigonométrie, cosinus, triangle rectangle, pente, échelle, queue d'aronde]
ordre: 11
resume: Il y a mille ans, un savant est monté sur une montagne, a mesuré un seul angle vers l'horizon et en a déduit la taille de la Terre. Son outil est au programme de 3e. Ce cours apprend à passer d'un angle à une longueur, et d'une longueur à un angle, dans un triangle rectangle.
---

> **Fil rouge 3 (géométrie)** · **Vient de** : [théorème de Thalès](10-theoreme-de-thales.md), [racines carrées](04-racines-carrees.md) · **Sert à** : [géométrie dans l'espace](12-geometrie-dans-l-espace.md), [transformations](13-transformations-rotation.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · lignes trigonométriques dans le triangle rectangle (cosinus, sinus, tangente) ; ce chapitre traite le cosinus

**À la fin de ce cours, vous saurez :**

- nommer les côtés d'un triangle rectangle et calculer un cosinus (exercice 1) ;
- trouver un angle (exercices 2 et 4) ;
- trouver une longueur (exercices 3 et 5) ;
- utiliser aussi le sinus et la tangente (exercices 3 et 6) ;
- mesurer la Terre avec un angle (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois côtés, trois noms

Dans un triangle **rectangle**, on choisit un des deux angles aigus. Les côtés portent alors un nom :

- l'**hypoténuse** : le plus long, en face de l'angle droit ;
- le côté **adjacent** : il touche l'angle choisi, sans être l'hypoténuse ;
- le côté **opposé** : il est en face de l'angle choisi.

Si l'on change d'angle, l'adjacent et l'opposé échangent leurs noms.

![Un triangle rectangle avec un angle marqué : hypoténuse, côté adjacent et côté opposé](img/angle-cotes.svg)

**Sur le schéma.**

- **Angle orange.** C'est lui qui décide des noms.
- **Petit carré.** Il marque l'angle droit.
- **Interprétation.** On se place à l'angle : ce que l'on touche est adjacent, ce que l'on voit en face est opposé.

::: facile
Je me place dans l'angle choisi.
Le côté que je touche est adjacent.
Le côté en face est opposé.
Le plus long s'appelle l'hypoténuse.
:::

## Le cosinus : quelle part reste au sol ?

Posez une règle de 1 m sur une table, puis relevez-la peu à peu, avec une lampe juste au-dessus. Son ombre sur la table raccourcit. Règle couchée : ombre de 1 m. Règle inclinée à 60° : ombre de 0,5 m. Règle debout : plus d'ombre.

Le **cosinus** de l'angle est la longueur de cette ombre, pour une règle de 1 m. Avec une règle de 3 m, l'ombre est 3 fois plus longue : le quotient reste le même.

::: facile
La règle mesure 1 m.
Elle est inclinée de 60 degrés.
Son ombre mesure 0,5 m.
Le cosinus de 60 degrés est 0,5.
:::

## La touche qui fait le retour

La touche `cos` donne le cosinus d'un angle. La touche `arccos`, ou `cos⁻¹`, fait le chemin inverse : elle rend l'angle. Vérifiez d'abord que la calculatrice est en **degrés** : `cos(60)` doit afficher 0,5.

::: facile
La touche cos part de l'angle.
La touche arccos retrouve l'angle.
cos(60) affiche 0,5.
arccos(0,5) affiche 60.
:::

# Les formules

## Le cosinus

$$\cos(\text{angle}) = \frac{\text{côté adjacent}}{\text{hypoténuse}}$$

L'adjacent est toujours plus court que l'hypoténuse. Le cosinus d'un angle aigu est donc entre 0 et 1.

**Ce que cela représente.**

- **Données.** Une planche de 2 m est inclinée de 35°.
- **Résultat.** Au sol, elle couvre $2 \times \cos(35°) \approx 1{,}64$ m.
- **Interprétation.** Elle garde environ 82 % de sa longueur.

## Le sinus et la tangente

Deux autres quotients complètent la famille :

$$\sin(\text{angle}) = \frac{\text{côté opposé}}{\text{hypoténuse}}$$

La **tangente** est le quotient du côté opposé par le côté adjacent. C'est la pente : on la lit sur les panneaux routiers, en pourcentage.

Pour choisir, écrivez ce que vous **avez** et ce que vous **cherchez** : une seule formule contient les deux.

::: demonstration Le cosinus ne dépend pas de la taille du triangle

**Données.** Deux triangles sont rectangles et ont un même angle aigu. On les superpose : ils ont le sommet $A$ en commun. Le petit a pour côtés $AB$, adjacent, et $AC$, hypoténuse. Le grand a pour côtés $AD$ et $AE$.

**On cherche.** À comparer les deux quotients « adjacent sur hypoténuse ».

**Raisonnement.** Démonstration directe : on trouve deux droites parallèles, puis on applique Thalès.

**Étape 1, les parallèles.** Les droites $(BC)$ et $(DE)$ sont toutes les deux perpendiculaires à $(AD)$. Elles sont donc parallèles.

**Étape 2, Thalès.** Les triangles sont emboîtés :

$$\frac{AB}{AD} = \frac{AC}{AE}$$

**Étape 3, réorganiser.** On multiplie les deux membres par $AD$, puis on les divise par $AC$ :

$$\frac{AB}{AC} = \frac{AD}{AE}$$

**Conclusion.** Les deux quotients sont égaux : le cosinus ne dépend que de l'angle. C'est un nombre sans unité, car on divise des mètres par des mètres.

**Source.** [Ministère de l'Éducation nationale, *Utiliser les notions de géométrie plane pour démontrer*, ressource de mathématiques du cycle 4, page 2](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoplanedocmaitre574312pdf-77673.pdf) : les rapports trigonométriques et le théorème de Thalès.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Thalès<br/>chapitre 10"] --> C["Cosinus<br/>ce cours"]
    R["Racines carrées<br/>chapitre 4"] --> C
    C --> G["Espace<br/>chapitre 12"]
    C --> O["Rotation<br/>chapitre 13"]
```

- **Avant.** [Thalès](10-theoreme-de-thales.md) assure que deux triangles de même angle ont les mêmes rapports.
- **Après.** On retrouve des triangles rectangles cachés dans les [solides](12-geometrie-dans-l-espace.md).

# Exemple travaillé

**La situation.** Un cerf-volant est au bout d'un fil bien tendu de 50 m. Le fil fait un angle de 40° avec le sol. À quelle hauteur vole-t-il ? Jusqu'où faut-il marcher pour être juste en dessous ?

**Étape 1, dessiner.** Le fil est l'hypoténuse. La distance au sol est le côté adjacent. La hauteur est le côté opposé.

**Étape 2, choisir la formule pour la distance.** On a l'hypoténuse, on cherche l'adjacent : c'est le cosinus.

$$\cos(40°) = \frac{\text{distance}}{50}$$

**Étape 3, calculer.** Distance : $50 \times \cos(40°) \approx 38{,}3$ m.

**Étape 4, la hauteur.** On a l'hypoténuse, on cherche l'opposé : c'est le sinus. Hauteur : $50 \times \sin(40°) \approx 32{,}1$ m.

**Étape 5, vérifier.** Avec Pythagore, on doit retrouver le fil : $38{,}3^2 + 32{,}1^2 \approx 2\,497$, et $50^2 = 2\,500$. La petite différence vient des arrondis.

**Étape 6, interpréter.** Il vole à la hauteur d'un immeuble de dix étages. En vrai, le fil se courbe sous son poids : le cerf-volant est un peu plus bas.

![Un cerf-volant au bout d'un fil de 50 m, angle de 40 degrés, distance au sol 38,3 m et hauteur 32,1 m](img/angle-cerf-volant.svg)

**Sur le schéma.**

- **En bleu.** Le fil, l'hypoténuse.
- **En vert.** La distance au sol, liée au cosinus.
- **En rouge.** La hauteur, liée au sinus.
- **Interprétation.** Plus l'angle est grand, plus le rouge gagne et plus le vert diminue.

```python run
from math import cos, radians, sin

string = 50
for angle in (0, 20, 40, 60, 80, 90):
    ground = string * cos(radians(angle))
    height = string * sin(radians(angle))
    text = f"{angle:2}° : sol {ground:.1f} m, hauteur {height:.1f} m"
    print(text.replace(".", ","))
```

L'ordinateur compte les angles dans une autre unité : `radians` fait la conversion.

# Pièges classiques

> **Piège classique** : utiliser le cosinus sans angle droit.
>
> **Copie fautive.** « Dans un triangle quelconque, $\cos(A) = AB \div AC$. »
>
> **Diagnostic.** Les mots « adjacent » et « hypoténuse » n'ont de sens que dans un triangle rectangle.
>
> **Correction.** On vérifie d'abord qu'il y a un angle droit.

> **Piège n°2** : prendre l'hypoténuse pour l'adjacent.
>
> **Copie fautive.** « L'adjacent est l'hypoténuse, car elle touche l'angle. »
>
> **Diagnostic.** Deux côtés touchent l'angle.
>
> **Correction.** On repère d'abord l'hypoténuse, en face de l'angle droit. L'adjacent est l'**autre**.

> **Piège n°3** : une calculatrice en radians.
>
> **Copie fautive.** « $\cos(60°) = -0{,}95$. »
>
> **Diagnostic.** Le cosinus d'un angle aigu n'est jamais négatif.
>
> **Correction.** On passe en degrés, puis on teste : $\cos(60°) = 0{,}5$.

> **Piège n°4** : multiplier au lieu de diviser.
>
> **Copie fautive.** « L'adjacent vaut 4, l'angle 30° : l'hypoténuse vaut $4 \times \cos(30°) \approx 3{,}5$. »
>
> **Diagnostic.** L'hypoténuse serait plus courte que l'adjacent.
>
> **Correction.** $4 \div \cos(30°) \approx 4{,}6$.

> **Piège n°5** : croire que le cosinus est proportionnel à l'angle.
>
> **Copie fautive.** « $\cos(60°) = 0{,}5$, donc $\cos(30°) = 1$. »
>
> **Diagnostic.** Un angle deux fois plus petit ne donne pas un cosinus deux fois plus grand.
>
> **Correction.** $\cos(30°) \approx 0{,}87$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les bons noms

**Difficulté : 1/5**

**Énoncé.** Le triangle $ABC$ est rectangle en $B$. On donne $AB = 6$ cm, $BC = 8$ cm et $AC = 10$ cm.

1. Quelle est l'hypoténuse ?
2. Pour l'angle en $A$, quel est le côté adjacent ? Et pour l'angle en $C$ ?
3. Calculez $\cos(A)$ et $\cos(C)$.

**Solution**

1. $[AC]$ : il est en face de l'angle droit.
2. $[AB]$ pour l'angle en $A$, $[BC]$ pour l'angle en $C$.
3. $\cos(A) = 6 \div 10 = 0{,}6$ et $\cos(C) = 8 \div 10 = 0{,}8$.

## Exercice 2 — De la longueur à l'angle

**Difficulté : 2/5**

**Énoncé.** Avec la calculatrice :

1. calculez $\cos(0°)$, $\cos(25°)$ et $\cos(90°)$ ;
2. trouvez l'angle dont le cosinus vaut 0,8 ;
3. trouvez les deux angles aigus du triangle de l'exercice 1. Vérifiez leur somme.

**Solution**

1. 1, puis environ 0,91, puis 0.
2. `arccos(0,8)` donne environ **36,9°**.
3. $\arccos(0{,}6) \approx 53{,}1°$ et $\arccos(0{,}8) \approx 36{,}9°$. Leur somme est **90°** : avec l'angle droit, on trouve bien 180°.

## Exercice 3 — L'échelle contre le mur

**Difficulté : 3/5**

**Énoncé.** Une échelle de 5 m est appuyée contre un mur vertical. Elle fait un angle de 60° avec le sol.

1. À quelle distance du mur se trouve son pied ?
2. À quelle hauteur arrive-t-elle ?
3. Pour plus de sécurité, on conseille un angle d'environ 75°. Où faut-il placer le pied ?

**Solution**

1. $5 \times \cos(60°) = 2{,}5$ m.
2. $5 \times \sin(60°) \approx 4{,}33$ m. On peut aussi utiliser Pythagore : $\sqrt{25 - 6{,}25} \approx 4{,}33$.
3. $5 \times \cos(75°) \approx 1{,}29$ m du mur.

## Exercice 4 — La pente du toit

**Difficulté : 3/5**

**Énoncé.** Un côté de toit mesure 6 m de long. Vu du dessus, il couvre 5,20 m.

1. Calculez l'angle du toit avec l'horizontale, au degré près.
2. Quelle hauteur gagne-t-on entre le bas et le haut du toit ?
3. En France, un panneau solaire produit bien quand il est incliné d'environ 30 à 35°. Ce toit convient-il ?

**Solution**

1. $\cos(\text{angle}) = 5{,}2 \div 6 \approx 0{,}867$. L'angle est d'environ **30°**.
2. Avec Pythagore : $\sqrt{36 - 27{,}04} \approx 2{,}99$ m.
3. **Oui**, tout juste.

## Exercice 5 — Traverser en biais

**Difficulté : 3/5**

**Énoncé.** Une nageuse veut traverser un lac large de 80 m. Elle nage tout droit, mais elle a dévié de 25° par rapport au chemin le plus court.

1. Faites un dessin. Quel côté mesure 80 m : l'adjacent ou l'hypoténuse ?
2. Quelle distance a-t-elle parcourue ?
3. De combien son trajet est-il plus long, en pourcentage ?

**Solution**

1. Le chemin le plus court touche l'angle de 25° et l'angle droit : c'est l'**adjacent**.
2. $\cos(25°) = 80 \div d$, donc $d = 80 \div \cos(25°) \approx 88{,}3$ m.
3. $88{,}3 \div 80 \approx 1{,}10$ : environ **10 %** de plus.

## Exercice 6 — La rampe et le panneau

**Difficulté : 4/5**

**Énoncé.** Une rampe pour fauteuil roulant doit monter de 60 cm avec une pente de 5 % : on monte de 5 cm quand on avance de 100 cm à l'horizontale.

1. Quelle longueur horizontale faut-il ?
2. Calculez l'angle de la rampe avec la touche `arctan`.
3. Calculez la longueur de la rampe elle-même. Comparez-la à la longueur horizontale.
4. Sur un panneau de montagne, on lit « 12 % ». Quel est l'angle ? Et pour une pente de 100 % ?
5. Un ami dit : « 100 %, c'est vertical. » Répondez-lui.

**Solution**

1. $60 \div 0{,}05 = 1\,200$ cm, soit **12 m**.
2. La tangente vaut 0,05. $\arctan(0{,}05) \approx 2{,}9°$.
3. $12 \div \cos(2{,}9°) \approx 12{,}01$ m : à peine 1 cm de plus. Pour une pente faible, les deux longueurs se confondent.
4. $\arctan(0{,}12) \approx 6{,}8°$. Pour 100 %, la tangente vaut 1 et l'angle est de **45°**.
5. Avec 100 %, on monte de 1 m quand on avance de 1 m : c'est une diagonale de carré. Un mur vertical aurait une pente infinie.

## Exercice 7 — Mesurer la Terre depuis une montagne (exercice pivot : mesurer)

**Difficulté : 5/5**

**Rappel.** Quand l'inconnue est des deux côtés d'une égalité, on regroupe les termes, puis on divise. Voir [équations](06-equations-calcul-litteral.md).

**Énoncé.** Vers l'an 1000, le savant Al-Biruni imagine une méthode pour mesurer la Terre. On monte sur une montagne de hauteur $h$, au bord d'une plaine ou de la mer. On vise l'horizon. Le regard descend d'un petit angle sous l'horizontale. On note $R$ le rayon de la Terre.

1. Sur le dessin, le rayon qui arrive à l'horizon est perpendiculaire au regard. Quel triangle est rectangle ? Quelle est son hypoténuse ?
2. L'angle au centre de la Terre est égal à l'angle mesuré. Écrivez son cosinus avec $R$ et $h$.
3. Montrez que $R \times (1 - \cos(\text{angle})) = h \times \cos(\text{angle})$.
4. Avec $h = 1$ km et un angle de 1°, calculez $R$. On donne $\cos(1°) \approx 0{,}999\,848$.
5. Comparez au rayon réel, 6 370 km.
6. Un autre observateur mesure 1,1° au lieu de 1°. Que trouve-t-il ? On donne $\cos(1{,}1°) \approx 0{,}999\,816$. Qu'est-ce qui était difficile dans cette expérience ?

**Solution**

1. Le triangle formé par le centre de la Terre, l'horizon et l'observateur. L'angle droit est à l'horizon. L'hypoténuse va du centre à l'observateur : elle mesure $R + h$.

2. Le côté adjacent est le rayon :

$$\cos(\text{angle}) = \frac{R}{R + h}$$

3. On multiplie par $R + h$, puis on développe : $R\cos(\text{angle}) + h\cos(\text{angle}) = R$. On regroupe les $R$ : $h\cos(\text{angle}) = R - R\cos(\text{angle})$. On factorise, et l'on trouve l'égalité demandée.

4. $1 - 0{,}999\,848 = 0{,}000\,152$. Donc $R \approx 0{,}999\,848 \div 0{,}000\,152 \approx 6\,580$ km.

5. L'écart est d'environ 200 km, soit **3 %**. Pour une seule montagne et un seul angle, c'est remarquable.

6. $0{,}999\,816 \div 0{,}000\,184 \approx 5\,430$ km : l'erreur atteint 15 %. Un dixième de degré suffit à tout changer. Le calcul était simple, c'est la **mesure de l'angle** qui demandait un grand instrument et beaucoup de soin.

![Le triangle d'Al-Biruni : le centre de la Terre, l'horizon où se trouve l'angle droit, et l'observateur en haut de la montagne](img/angle-horizon.svg)

**Sur le schéma.**

- **En bleu.** Le rayon de la Terre, qui arrive à l'horizon.
- **En vert.** Le regard, qui touche la Terre sans la couper.
- **Montagne.** Elle est très exagérée : à la bonne échelle, on ne la verrait pas.
- **Interprétation.** Plus la planète est petite, plus l'horizon descend vite.

```python run
from math import cos, radians


def planet_radius(height, angle):
    cosine = cos(radians(angle))
    return height * cosine / (1 - cosine)


for angle in (0.9, 1.0, 1.015, 1.1):
    radius = planet_radius(1, angle)
    print(f"angle {angle}° : rayon".replace(".", ","), round(radius), "km")
```

L'ordinateur trouve 6565 km pour 1° : il garde plus de décimales que nous. L'angle exact serait 1,015°.

**La leçon.** Un angle bien mesuré remplace un voyage. Mais plus le calcul amplifie les erreurs, plus la mesure doit être fine.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Où se trouve l'hypoténuse ?
2. Quels côtés utilise le cosinus ?
3. Une planche de 4 m est inclinée de 60°. Quelle longueur couvre-t-elle au sol ?
4. L'adjacent mesure 3 cm et l'hypoténuse 5 cm. Quel est l'angle ?
5. Cette question vient du chapitre 10. On double les longueurs d'un triangle. Par combien son aire est-elle multipliée ?

**Solution**

1. **En face de l'angle droit.** À revoir : [Trois côtés, trois noms](#trois-cotes-trois-noms).
2. **L'adjacent et l'hypoténuse.** À revoir : [Le cosinus](#le-cosinus).
3. **2 m**, car $4 \times 0{,}5 = 2$. À revoir : [Le cosinus : quelle part reste au sol ?](#le-cosinus-quelle-part-reste-au-sol)
4. **Environ 53°**, avec `arccos(0,6)`. À revoir : [La touche qui fait le retour](#la-touche-qui-fait-le-retour).
5. **4.** À revoir : [théorème de Thalès](10-theoreme-de-thales.md).

## L'essentiel

- La trigonométrie du collège vit dans les triangles **rectangles**.
- On repère d'abord l'hypoténuse, puis l'adjacent et l'opposé.
- Le cosinus est le quotient de l'adjacent par l'hypoténuse. Il est entre 0 et 1.
- Le sinus utilise l'opposé et l'hypoténuse. La tangente utilise l'opposé et l'adjacent.
- `cos` part de l'angle, `arccos` y revient.
- On vérifie la calculatrice : `cos(60)` affiche 0,5.
- Image mentale : l'ombre d'une règle inclinée. Plus elle se redresse, plus l'ombre raccourcit.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Nommer les côtés | se placer dans l'angle | Exercice 1 |
| Trouver un angle | `arccos(adjacent ÷ hypoténuse)` | Exercice 2 |
| Trouver l'adjacent | hypoténuse × cosinus | Exercice 3 |
| Trouver l'hypoténuse | adjacent ÷ cosinus | Exercice 5 |
| Passer d'une pente à un angle | `arctan` | Exercice 6 |
| Contrôler un résultat | Pythagore | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Utiliser les notions de géométrie plane pour démontrer*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoplanedocmaitre574312pdf-77673.pdf) : rapports trigonométriques.

## Vidéos et liens

- [Vidéo — Yvan Monka : la trigonométrie, le cours de 3e](https://youtu.be/DfgUYXB5_jg)
- [Vidéo — Yvan Monka : calculer une longueur](https://youtu.be/BscM5Iti3zI)
- [Vidéo — Yvan Monka : calculer un angle](https://youtu.be/md7hgVVKVI0)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
