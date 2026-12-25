---
id: Timmy-MAT-3EM-TTHA-001
titre: Le théorème de Thalès
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, théorème de Thalès, agrandissement réduction, réciproque, échelles, mesure indirecte]
ordre: 10
resume: Tendez le bras et fermez un œil. Une pièce de monnaie suffit à cacher la Lune, et parfois la Lune suffit à cacher le Soleil, pourtant 400 fois plus large. Le même calcul explique les deux. Ce cours apprend à mesurer un arbre, une rivière ou une planète sans jamais les toucher.
---

> **Fil rouge 3 (géométrie)** · **Vient de** : [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md), [équations](06-equations-calcul-litteral.md) · **Sert à** : [cosinus](11-trigonometrie-cosinus.md), [géométrie dans l'espace](12-geometrie-dans-l-espace.md), [transformations](13-transformations-rotation.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · théorème de Thalès et sa réciproque, agrandissement et réduction, effets sur les aires et les volumes

**À la fin de ce cours, vous saurez :**

- reconnaître une configuration de Thalès et calculer une longueur (exercices 1, 4 et 5) ;
- prouver que deux droites sont parallèles, ou non (exercice 2) ;
- agrandir des longueurs, des aires et des volumes (exercices 3 et 6) ;
- mesurer ce qui est hors d'atteinte (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux triangles, la même forme

Prenez une photo et agrandissez-la. Les longueurs changent, la forme reste la même. Si la largeur est multipliée par 2, la hauteur l'est aussi.

Dans un triangle, une droite **parallèle** à un côté découpe un petit triangle qui a la même forme que le grand. Ses trois côtés sont donc proportionnels à ceux du grand.

![Deux configurations : un petit triangle emboîté dans un grand, et deux triangles en papillon](img/ombre-configurations.svg)

**Sur le schéma.**

- **À gauche.** Les triangles sont emboîtés.
- **À droite.** Ils se touchent par un sommet, comme un papillon.
- **Interprétation.** Dans les deux cas, les droites (BC) et (DE) sont parallèles. C'est la condition indispensable.

::: facile
On agrandit une photo 2 fois.
La largeur double. La hauteur double.
La forme reste la même.
Pour les triangles, c'est pareil.
:::

## L'ombre qui mesure les arbres

Le Soleil est si loin que ses rayons arrivent parallèles. À la même heure, l'ombre d'un arbre et celle d'un bâton sont donc proportionnelles à leurs hauteurs. Un bâton suffit pour mesurer un arbre.

::: facile
Un bâton de 1 m fait une ombre de 2 m.
L'arbre fait une ombre de 10 m.
L'arbre mesure donc 5 m.
:::

## Agrandir : l'aire grandit plus vite

Doublez le côté d'un carré : il en contient **quatre** petits. Doublez l'arête d'un cube : il en contient **huit** petits. Les longueurs, les aires et les volumes ne grandissent pas à la même vitesse.

::: facile
On double le côté d'un carré.
On peut y ranger 4 petits carrés.
On double l'arête d'un cube.
On peut y ranger 8 petits cubes.
:::

# Les formules

## Le théorème

Les points $A$, $B$, $D$ sont alignés, les points $A$, $C$, $E$ aussi. Si les droites $(BC)$ et $(DE)$ sont **parallèles**, alors :

$$\frac{AB}{AD} = \frac{AC}{AE} = \frac{BC}{DE}$$

Les longueurs d'un même triangle sont toutes en haut, celles de l'autre toutes en bas.

## La réciproque

Elle sert à **prouver** que deux droites sont parallèles. Les points sont alignés dans le même ordre. On calcule séparément $AB \div AD$ et $AC \div AE$ :

- les résultats sont égaux : les droites sont parallèles ;
- ils sont différents : les droites ne sont pas parallèles.

## Agrandissement et réduction

On multiplie toutes les longueurs par $k$. Alors les aires sont multipliées par $k^2$, et les volumes par $k^3$.

::: demonstration L'aire d'un triangle agrandi

**Données.** Un triangle a une base $b$ et une hauteur $h$. On multiplie toutes ses longueurs par $k$.

**On cherche.** Par combien l'aire est multipliée.

**Raisonnement.** Démonstration directe : on calcule la nouvelle aire et on la compare à l'ancienne.

**Étape 1, l'ancienne aire.** C'est la moitié de la base fois la hauteur :

$$S = \frac{b \times h}{2}$$

**Étape 2, la nouvelle aire.** La base devient $kb$, la hauteur devient $kh$ :

$$S' = \frac{kb \times kh}{2} = k^2 \times \frac{b \times h}{2}$$

**Étape 3, comparer.** On reconnaît l'ancienne aire, multipliée par $k^2$.

**Conclusion.** L'aire est multipliée par $k^2$. Si $k = 3$, une aire de 2 m² devient 18 m². Comme on peut découper un polygone en triangles, le résultat vaut pour tous les polygones.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures*, ressource de mathématiques du cycle 4, page 2](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : l'effet d'un agrandissement sur les longueurs, les aires et les volumes.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>chapitre 1"] --> T["Thalès<br/>ce cours"]
    E["Équations<br/>chapitre 6"] --> T
    T --> C["Cosinus<br/>chapitre 11"]
    T --> G["Espace<br/>chapitre 12"]
    T --> H["Homothétie<br/>chapitre 13"]
```

- **Avant.** Le théorème donne une [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md). On finit le calcul avec une [équation](06-equations-calcul-litteral.md).
- **Après.** Le [cosinus](11-trigonometrie-cosinus.md) existe grâce à Thalès : il ne dépend pas de la taille du triangle.

# Exemple travaillé

**La situation.** Vous voulez connaître la hauteur d'un arbre. Vous plantez un bâton de 1,50 m bien droit, à 16 m du pied de l'arbre. Son ombre mesure 2 m. Elle finit exactement au même endroit que l'ombre de l'arbre.

**Étape 1, faire un dessin.** Le bout des ombres est le point $A$. L'ombre du bâton va de $A$ à $B$ : $AB = 2$ m. L'ombre de l'arbre va de $A$ à $D$.

**Étape 2, calculer la longueur de l'ombre.** $AD = 2 + 16 = 18$ m.

**Étape 3, vérifier la condition.** Le bâton et l'arbre sont tous les deux verticaux : ils sont parallèles. On peut appliquer Thalès.

**Étape 4, écrire l'égalité.** On appelle $x$ la hauteur de l'arbre :

$$\frac{2}{18} = \frac{1{,}5}{x}$$

**Étape 5, résoudre.** L'ombre de l'arbre est 9 fois plus longue. L'arbre est donc 9 fois plus haut : $x = 9 \times 1{,}5 = 13{,}5$ m.

**Étape 6, interpréter.** Un immeuble de quatre étages a une hauteur voisine : le résultat est vraisemblable. Si l'arbre penche ou si le sol est en pente, la condition n'est plus vraie et le calcul non plus.

![Un bâton de 1,50 m et un arbre, leurs ombres finissent au même point ; l'ombre du bâton mesure 2 m et celle de l'arbre 18 m](img/ombre-arbre.svg)

**Sur le schéma.**

- **Triangle orange.** Le bâton et son ombre.
- **Grand triangle.** L'arbre et son ombre.
- **Interprétation.** Le même rayon de Soleil passe au sommet du bâton et à la cime.

```python run
stick, stick_shadow, gap = 1.5, 2.0, 16.0
tree_shadow = stick_shadow + gap
height = stick * tree_shadow / stick_shadow
print(f"hauteur : {height:.2f} m".replace(".", ","))
for error in (-0.05, 0.05):
    shadow = stick_shadow + error
    value = stick * (shadow + gap) / shadow
    text = f"ombre mesurée {shadow:.2f} m : hauteur {value:.2f} m"
    print(text.replace(".", ","))
```

Une erreur de 5 cm sur l'ombre du bâton donne 13,81 m ou 13,21 m, au lieu de 13,50 m.

# Pièges classiques

> **Piège classique** : prendre un morceau au lieu de tout le côté.
>
> **Copie fautive.** « $AB = 2$ et $BD = 16$, donc le rapport est 2/16. »
>
> **Diagnostic.** Le grand côté va de $A$ à $D$, pas de $B$ à $D$.
>
> **Correction.** $AD = 18$ : le rapport est 2/18.

> **Piège n°2** : oublier de vérifier le parallélisme.
>
> **Copie fautive.** « D'après Thalès… », sans parler des droites.
>
> **Diagnostic.** Sans droites parallèles, l'égalité est fausse.
>
> **Correction.** On commence toujours par dire pourquoi elles sont parallèles.

> **Piège n°3** : mélanger les triangles.
>
> **Copie fautive.** « AB sur AD égale AE sur AC. »
>
> **Diagnostic.** Le petit triangle est en haut à gauche, puis en bas à droite.
>
> **Correction.** On garde le même triangle en haut partout.

> **Piège n°4** : utiliser le théorème pour prouver le parallélisme.
>
> **Copie fautive.** « Les droites sont parallèles d'après le théorème de Thalès. »
>
> **Diagnostic.** Le théorème **part** du parallélisme. C'est la réciproque qui y **arrive**.
>
> **Correction.** On écrit : « d'après la réciproque du théorème de Thalès ».

> **Piège n°5** : multiplier l'aire par $k$.
>
> **Copie fautive.** « On double les longueurs, donc l'aire double. »
>
> **Diagnostic.** Le carré agrandi contient quatre petits carrés.
>
> **Correction.** L'aire est multipliée par $2^2 = 4$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Appliquer la formule

**Difficulté : 1/5**

**Énoncé.** Les triangles sont emboîtés et les droites $(BC)$ et $(DE)$ sont parallèles. On donne $AB = 3$ cm, $AD = 7$ cm, $AC = 4{,}5$ cm et $BC = 6$ cm.

1. Calculez $AE$.
2. Calculez $DE$.

**Solution**

1. Le grand triangle est 7/3 fois plus grand. $AE = 4{,}5 \times 7 \div 3 = 10{,}5$ cm.
2. $DE = 6 \times 7 \div 3 = 14$ cm.

## Exercice 2 — Parallèles ou pas ?

**Difficulté : 2/5**

**Énoncé.** Les points sont alignés dans le même ordre.

1. $AB = 4$, $AD = 10$, $AC = 6$, $AE = 15$. Les droites $(BC)$ et $(DE)$ sont-elles parallèles ?
2. Même question avec $AB = 5$, $AD = 8$, $AC = 7$ et $AE = 11$.

**Solution**

1. $4 \div 10 = 0{,}4$ et $6 \div 15 = 0{,}4$ : **oui**, d'après la réciproque du théorème de Thalès.
2. $5 \div 8 = 0{,}625$ et $7 \div 11 \approx 0{,}636$ : les résultats sont proches, mais différents. **Non**, elles ne sont pas parallèles.

## Exercice 3 — Agrandir un triangle

**Difficulté : 2/5**

**Énoncé.** Un logo triangulaire a une base de 3,6 cm et une aire de 6 cm². On l'agrandit : toutes ses longueurs sont multipliées par 2,5.

1. Quelle est la nouvelle base ?
2. Quelle est la nouvelle aire ?
3. Quel coefficient faudrait-il pour que l'aire soit multipliée par 9 ?

**Solution**

1. $3{,}6 \times 2{,}5 = 9$ cm.
2. $6 \times 2{,}5^2 = 37{,}5$ cm².
3. $k^2 = 9$, donc $k = 3$.

## Exercice 4 — La planche à repasser

**Difficulté : 3/5**

**Énoncé.** Les deux pieds d'une planche à repasser se croisent au point $O$. Le premier va du sol, en $A$, à la planche, en $B$ : $OA = 60$ cm et $OB = 40$ cm. Le second va de $C$, au sol, à $D$, sous la planche : $OC = 54$ cm et $OD = 36$ cm.

1. La planche est-elle parallèle au sol ?
2. Au sol, les pieds sont écartés de 75 cm. Quel est l'écart $BD$ sous la planche ?
3. On règle $OD$ à 38 cm, sans changer le reste. Que se passe-t-il ?

**Solution**

1. $40 \div 60 = 2/3$ et $36 \div 54 = 2/3$. Les points sont alignés dans le même ordre : d'après la réciproque de Thalès, **oui**.
2. Le triangle du haut est une réduction de rapport 2/3 : $BD = 75 \times 2 \div 3 = 50$ cm.
3. $38 \div 54 \approx 0{,}70$ : les rapports ne sont plus égaux. La planche **penche**.

## Exercice 5 — La largeur de la rivière

**Difficulté : 3/5**

**Énoncé.** Un arbre $T$ se trouve juste en face de vous, sur l'autre rive. Vous partez du point $P$, au bord de l'eau. Vous marchez 20 m le long de la rive et vous plantez un bâton $B$. Vous continuez encore 5 m, jusqu'au point $C$.

Là, vous tournez le dos à la rivière et vous avancez tout droit. Au bout de 6 m, vous voyez le bâton et l'arbre alignés.

1. Faites un dessin. Quelle configuration reconnaissez-vous ?
2. Pourquoi y a-t-il deux droites parallèles ?
3. Calculez la largeur $PT$ de la rivière.
4. Pourquoi est-il utile de marcher 20 m plutôt que 2 m ?

**Solution**

1. Un **papillon**, dont le centre est le bâton $B$.
2. La direction $(PT)$ et votre marche finale sont toutes les deux perpendiculaires à la rive.
3. Le grand triangle est $20 \div 5 = 4$ fois plus grand. $PT = 4 \times 6 = 24$ m.
4. Avec de petites longueurs, une erreur de quelques centimètres change beaucoup le rapport.

![Une rivière vue de dessus : 20 m puis 5 m le long de la rive, puis 6 m vers l'intérieur ; la largeur est la longueur cherchée](img/ombre-riviere.svg)

**Sur le schéma.**

- **En bleu.** La rivière.
- **En vert.** La ligne de visée : elle passe par le bâton et l'arbre.
- **Interprétation.** On mesure tout sur une seule rive, sans se mouiller.

## Exercice 6 — Petite ou grande pizza ?

**Difficulté : 4/5**

**Énoncé.** Une pizza de 26 cm de diamètre coûte 9 €. Celle de 33 cm coûte 12 €. Elles ont la même épaisseur.

1. Par combien le diamètre est-il multiplié ?
2. Par combien l'aire est-elle multipliée ?
3. Par combien le prix est-il multiplié ? Quelle pizza est la plus avantageuse ?
4. Deux amis hésitent entre deux pizzas de 26 cm, pour 18 €, et une seule de 36 cm, pour 16 €. Comparez les quantités.
5. Une boule de glace de 4 cm de diamètre pèse 30 g. Combien pèserait une boule de 6 cm ?

**Solution**

1. $33 \div 26 \approx 1{,}27$.
2. $1{,}27^2 \approx 1{,}61$ : il y a 61 % de pizza en plus.
3. $12 \div 9 \approx 1{,}33$. On paie 33 % de plus pour 61 % de plus : la **grande** est plus avantageuse.
4. $(36 \div 26)^2 \approx 1{,}92$. Une pizza de 36 cm vaut presque **deux** pizzas de 26 cm, pour 2 € de moins.
5. $k = 1{,}5$ et $k^3 = 3{,}375$ : environ **101 g**, plus de trois fois plus !

## Exercice 7 — Une pièce, la Lune et le Soleil (exercice pivot : mesurer)

**Difficulté : 5/5**

**Rappel.** L'écriture scientifique permet de comparer de très grands nombres. Voir [puissances](03-puissances-prefixes-si-ecriture-scientifique.md).

**Énoncé.** Vous fermez un œil. Une pièce de 1 euro, de diamètre 2,3 cm, cache exactement la pleine Lune quand elle est à 2,55 m de votre œil. Ne faites jamais cette expérience avec le Soleil : il brûle les yeux.

1. Faites un dessin avec l'œil, la pièce et la Lune. Pourquoi peut-on utiliser Thalès ?
2. Calculez le quotient « distance ÷ diamètre » pour la pièce.
3. La Lune est à 384 000 km en moyenne. Estimez son diamètre.
4. Le Soleil a un diamètre de $1{,}39 \times 10^6$ km. Il est à $1{,}50 \times 10^8$ km. Calculez son quotient « distance ÷ diamètre ». Que remarquez-vous ?
5. La distance de la Lune varie, d'environ 357 000 km à 406 000 km. Son vrai diamètre est 3 474 km. Calculez les deux quotients extrêmes.
6. Lors d'une éclipse, la Lune passe devant le Soleil. Expliquez pourquoi elle le cache parfois entièrement, et pourquoi il reste parfois un anneau brillant.

**Solution**

1. L'œil est le sommet commun. La pièce et la Lune sont vues de face : leurs diamètres sont **parallèles**. Les triangles sont emboîtés.

2. $255 \div 2{,}3 \approx 111$. La pièce est 111 fois plus loin que son diamètre.

3. La Lune a le même quotient : $384\,000 \div 111 \approx 3\,460$ km. La vraie valeur est 3 474 km.

4. $1{,}50 \times 10^8 \div (1{,}39 \times 10^6) \approx 108$. C'est presque le même que pour la Lune. Vus de la Terre, les deux paraissent donc **de la même taille**.

5. Au plus près : $357\,000 \div 3\,474 \approx 103$. Au plus loin : $406\,000 \div 3\,474 \approx 117$.

6. Plus le quotient est petit, plus l'objet paraît grand. Avec 103, la Lune paraît plus grande que le Soleil, qui est à 108 : l'éclipse est **totale**. Avec 117, elle paraît plus petite : un **anneau** de Soleil dépasse.

![L'œil, une pièce à 2,55 m et la Lune bien plus loin : les mêmes lignes de visée touchent les bords des deux](img/ombre-lune.svg)

**Sur le schéma.**

- **Lignes de visée.** Elles partent de l'œil et touchent les bords de la pièce et de la Lune.
- **Distances.** Elles ne sont pas à l'échelle : la Lune serait à des milliers de kilomètres de la page.
- **Interprétation.** La taille **apparente** dépend du quotient, pas de la vraie taille.

```python run
def ratio(distance, diameter):
    return distance / diameter


sun = ratio(1.50e8, 1.39e6)
print(f"Soleil : {sun:.0f}")
for distance in (357000, 370000, 384000, 406000):
    moon = ratio(distance, 3474)
    kind = "totale" if moon < sun else "en anneau"
    print(f"Lune à {distance} km : {moon:.0f}, éclipse {kind}")
print(f"pièce contre la Lune : {2.3 * ratio(384000, 3474) / 100:.2f} m"
      .replace(".", ","))
```

**La leçon.** Une longueur que l'on ne peut pas atteindre se calcule avec une longueur que l'on tient dans la main, à condition de trouver deux triangles de même forme.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle condition faut-il vérifier avant d'utiliser le théorème de Thalès ?
2. Un bâton de 1 m a une ombre de 1,5 m. Un mur a une ombre de 6 m. Quelle est sa hauteur ?
3. Avec quoi prouve-t-on que deux droites sont parallèles ?
4. On multiplie les longueurs par 3. Par combien l'aire est-elle multipliée ? Et le volume ?
5. Cette question vient du chapitre 9. Quelle est la probabilité de ne pas faire 1 avec un dé ?

**Solution**

1. **Deux droites parallèles.** À revoir : [Le théorème](#le-theoreme).
2. **4 m**, car $6 \div 1{,}5 = 4$. À revoir : [L'ombre qui mesure les arbres](#l-ombre-qui-mesure-les-arbres).
3. **La réciproque.** À revoir : [La réciproque](#la-reciproque).
4. **9 et 27.** À revoir : [Agrandissement et réduction](#agrandissement-et-reduction).
5. **5/6.** À revoir : [probabilités](09-probabilites-fluctuation.md).

## L'essentiel

- Une parallèle à un côté d'un triangle crée un triangle de même forme.
- Les longueurs des deux triangles sont alors proportionnelles.
- Le théorème donne des longueurs. La réciproque donne un parallélisme.
- On mesure toujours à partir du sommet commun.
- Dans un agrandissement de rapport $k$ :
  - $\boldsymbol{S' = k^2 \times S}$
  - $\boldsymbol{V' = k^3 \times V}$
- Image mentale : l'ombre d'un bâton et l'ombre d'un arbre qui finissent au même point.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une longueur | rapports égaux, puis équation | Exercice 1 |
| Prouver un parallélisme | comparer deux quotients | Exercice 2 |
| Agrandir une aire | multiplier par $k^2$ | Exercice 3 |
| Utiliser un papillon | rapport des longueurs depuis le centre | Exercice 4 |
| Mesurer à distance | ombre ou alignement | Exercice 5 |
| Comparer des tailles apparentes | distance ÷ diamètre | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Utiliser les notions de géométrie plane pour démontrer*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoplanedocmaitre574312pdf-77673.pdf) : le théorème de Thalès et sa réciproque.
- [Ministère de l'Éducation nationale, *Grandeurs et mesures*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : agrandissement et réduction.

## Vidéos et liens

- [Vidéo — Yvan Monka : le théorème de Thalès, le cours](https://youtu.be/puuHhlf0jAQ)
- [Vidéo — Yvan Monka : appliquer le théorème de Thalès](https://youtu.be/GwGQD2BdZ3s)
- [Vidéo — Yvan Monka : appliquer la réciproque](https://youtu.be/uaPicwUSQz0)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
