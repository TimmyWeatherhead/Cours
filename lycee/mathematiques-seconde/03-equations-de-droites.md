---
id: Timmy-MAT-2DE-DROI-003
titre: Équations de droites, croiser deux trajets
niveau: intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, droite, équation cartésienne, vecteur directeur, système, pente]
ordre: 3
resume: Où deux trains se croisent-ils ? Quel taxi est le moins cher ? Une droite répond, si l'on sait l'écrire avec une équation. Ce cours apprend à trouver cette équation à partir de deux points, à reconnaître deux droites parallèles, et à calculer leur point commun.
---

> **Fil rouge 2 (géométrie et vecteurs)** · **Vient de** : [repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md), [fonctions affines](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md), [programmation linéaire](../../mathematiques/fil-6-graphes-reseaux/programmation-lineaire.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · domaine « Géométrie repérée » : vecteur directeur, équation cartésienne et équation réduite d'une droite, droites parallèles ou sécantes, systèmes de deux équations

**À la fin de ce cours, vous saurez :**

- dire si un point est sur une droite (exercice 1) ;
- écrire l'équation d'une droite à partir de deux points (exercices 2 et 5) ;
- reconnaître des droites parallèles (exercice 3) ;
- résoudre un système (exercices 4 et 5) ;
- utiliser une symétrie (exercice 6), et organiser un croisement de trains (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un filtre à points

Une feuille contient une infinité de points. L'équation $y = 2x + 1$ est un **filtre** : elle laisse passer les points dont les coordonnées la vérifient, et elle arrête les autres.

- $(3 \,; 7)$ passe, car $7 = 2 \times 3 + 1$.
- $(3 \,; 8)$ est arrêté.

Tous les points qui passent dessinent une droite.

::: facile
Je prends un point.
Je mets ses nombres dans l'équation.
C'est juste : il est sur la droite.
C'est faux : il est ailleurs.
:::

## Une direction et un point

Pour décrire une rue, il suffit d'un **point** de départ et d'une **direction**. La direction est un vecteur, par exemple « 1 pas à droite, 2 pas vers le haut ». On l'appelle **vecteur directeur**.

La **pente** dit la même chose avec un seul nombre : de combien on monte quand on avance de 1.

![Droite passant par A, de vecteur directeur (1 ; 2), et ses marches d'escalier](img/droi-pente.svg)

**Sur le schéma.**

- **Marches orange.** Avancer de 1, monter de 2 : la pente vaut 2.
- **Point rouge.** Le départ à la hauteur 1, l'**ordonnée à l'origine**.
- **Interprétation.** Toutes les marches sont pareilles : c'est ce qui fait une ligne droite.

::: facile
J'avance de 1.
Je monte de 2.
La pente est 2.
Je recommence : j'obtiens une droite.
:::

## Deux droites, trois cas

Deux droites se croisent en **un** point, ou elles sont parallèles et n'en ont **aucun**, ou elles sont confondues et les ont **tous**. Un système de deux équations pose la même question avec des nombres.

::: facile
Elles se croisent : 1 point commun.
Elles sont parallèles : 0 point commun.
Elles sont l'une sur l'autre : tous les points sont communs.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Équation réduite | $y = mx + p$ | $y = 2x + 1$ |
| Équation cartésienne | $ax + by + c = 0$ | $2x - y + 1 = 0$ |
| Pente $m$ | montée pour un pas de 1 | 2 |
| Ordonnée à l'origine $p$ | hauteur en $x = 0$ | 1 |
| Vecteur directeur | un vecteur qui donne la direction | $\vec{u}\,(1 \,; 2)$ |
| Sécantes | qui se coupent en un point | deux rues à un carrefour |

::: facile
Pente : je monte ou je descends ?
Sécantes : elles se croisent.
:::

# Les formules

## À partir de deux points

Soient $A(x_A \,; y_A)$ et $B(x_B \,; y_B)$, deux points différents.

- Si $x_A = x_B$, la droite est **verticale**. Son équation est $x = x_A$.
- Sinon, sa pente est $m = \dfrac{y_B - y_A}{x_B - x_A}$. On trouve ensuite $p = y_A - m\,x_A$.

## L'équation cartésienne

La droite passe par $A(x_A \,; y_A)$, et a pour vecteur directeur $\vec{u}\,(u \,; v)$. Un point $M(x \,; y)$ est dessus exactement quand :

$$v\,(x - x_A) - u\,(y - y_A) = 0$$

::: demonstration L'équation d'une droite

**Données.** Un point $A$, un vecteur non nul $\vec{u}\,(u \,; v)$, et un point $M(x \,; y)$ quelconque.

**On cherche.** Une condition sur $x$ et $y$ pour que $M$ soit sur la droite.

**Raisonnement.** Démonstration directe : on traduit « même direction » avec le déterminant de deux vecteurs.

:::: calcul Deux vecteurs colinéaires
- [3] $M$ est sur la droite quand $\overrightarrow{AM}$ et $\vec{u}$ sont colinéaires.
- [3] Les coordonnées de $\overrightarrow{AM}$ sont $(x - x_A \,; y - y_A)$.
- [4] Deux vecteurs sont colinéaires quand leur déterminant est nul.
- [1] On écrit ce déterminant :

  $$v\,(x - x_A) - u\,(y - y_A) = 0$$

::::

**Conclusion.** En développant, on trouve $ax + by + c = 0$, avec $a = v$ et $b = -u$. Les coordonnées ont l'unité du repère.

**Source.** [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A)

:::

Dans l'autre sens, $ax + by + c = 0$ a pour vecteur directeur $\vec{u}\,(-b \,; a)$.

## Parallèles ou sécantes

- Avec des équations réduites : parallèles quand $m = m'$.
- Avec des équations cartésiennes : parallèles quand $ab' - a'b = 0$.

## Trouver le point commun

- **Substitution.** On exprime une inconnue avec l'autre, puis on remplace.
- **Combinaison.** On multiplie les lignes, puis on les ajoute pour faire disparaître une inconnue.

On vérifie toujours la réponse dans les **deux** équations.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fonctions affines<br/>(3e et Seconde)"] --> C["Équations de<br/>droites (Seconde)"]
    B["Vecteurs<br/>(Seconde)"] --> C
    C --> D["Produit scalaire<br/>(Première)"]
    C --> E["Programmation<br/>linéaire"]
```

# Exemple travaillé

**Deux taxis.** Le taxi Bleu demande 3 € au départ, puis 2 € par kilomètre. Le taxi Orange demande 8 €, puis 1 € par kilomètre. Lequel choisir ?

**Étape 1, écrire deux droites.** $y = 2x + 3$ et $y = x + 8$.

**Étape 2, comparer les pentes.** $2 \neq 1$ : elles se coupent en un seul point.

**Étape 3, égaler.** $2x + 3 = x + 8$, donc $x = 5$.

**Étape 4, trouver la hauteur.** $y = 5 + 8 = 13$. On vérifie : $2 \times 5 + 3 = 13$.

**Étape 5, interpréter.** À 5 km, les deux coûtent 13 €. Avant, le Bleu est moins cher. Après, c'est l'Orange.

**Étape 6, donner un conseil.** Pour une gare à 12 km : 27 € avec le Bleu, 20 € avec l'Orange.

![Prix de deux taxis : les droites se croisent à 5 kilomètres et 13 euros](img/droi-taxis.svg)

**Sur le graphe.**

- **Droite bleue.** Elle part bas, et monte vite.
- **Droite orange.** Elle part haut, et monte doucement.
- **Interprétation.** Le croisement est l'endroit où le bon choix change.

```python run
def crossing(slope1, start1, slope2, start2):
    if slope1 == slope2:
        return None
    x = (start2 - start1) / (slope1 - slope2)
    return x, slope1 * x + start1


x, y = crossing(2, 3, 1, 8)
print(f"même prix à {x:.0f} km : {y:.0f} €")
for distance in (2, 5, 12):
    blue = 2 * distance + 3
    orange = distance + 8
    print(f"{distance:2} km : Bleu {blue} €,"
          f" Orange {orange} €")
print("tarifs parallèles :", crossing(2, 3, 2, 8))
```

# Pièges classiques

> **Piège classique** : inverser la pente. **Copie fautive :** « $m = \dfrac{x_B - x_A}{y_B - y_A}$. » **Diagnostic :** la pente est une montée divisée par une avancée. **Correction :** les $y$ en haut.

> **Piège n°2** : mélanger l'ordre des points. **Copie fautive :** « $m = \dfrac{y_B - y_A}{x_A - x_B}$. » **Diagnostic :** le signe est faux. **Correction :** commencer par le même point en haut et en bas.

> **Piège n°3** : chercher la pente d'une droite verticale. **Copie fautive :** « $A(2 \,; 1)$, $B(2 \,; 5)$ : $m = \dfrac{4}{0} = 0$. » **Diagnostic :** on ne divise pas par 0. **Correction :** $x = 2$.

> **Piège n°4** : lire la pente dans l'équation cartésienne. **Copie fautive :** « $2x - y + 1 = 0$ : pente −1. » **Diagnostic :** il faut isoler $y$ d'abord. **Correction :** $y = 2x + 1$, pente 2.

> **Piège n°5** : juger des parallèles à l'œil. **Copie fautive :** « Sur ma feuille, elles ne se croisent pas. » **Diagnostic :** elles se croisent peut-être hors de la feuille. **Correction :** comparer les pentes.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Passer le filtre

**Difficulté : 1/5**

**Énoncé.** La droite $d$ a pour équation $y = 2x - 3$.

1. Les points $A(4 \,; 5)$ et $B(-1 \,; -4)$ sont-ils sur $d$ ?
2. Trouvez le point de $d$ d'abscisse 10.
3. Où $d$ coupe-t-elle l'axe horizontal ?

**Solution**

1. **$A$ oui, $B$ non.** $2 \times 4 - 3 = 5$, et $2 \times (-1) - 3 = -5$.
2. **$(10 \,; 17)$.**
3. **En $(1{,}5 \,; 0)$.** On résout $2x - 3 = 0$.

## Exercice 2 — Deux points suffisent

**Difficulté : 2/5**

**Énoncé.** Trouvez l'équation de la droite $(AB)$.

1. $A(0 \,; 4)$ et $B(3 \,; -2)$.
2. $A(2 \,; 1)$ et $B(2 \,; 5)$.
3. $A(1 \,; 3)$ et $B(4 \,; 9)$. Le point $C(10 \,; 21)$ est-il aligné avec eux ?

**Solution**

1. **$y = -2x + 4$.** $m = \dfrac{-6}{3} = -2$.
2. **$x = 2$.** Les abscisses sont égales : elle est verticale.
3. **$y = 2x + 1$, et $C$ est aligné.** $2 \times 10 + 1 = 21$.

## Exercice 3 — Parallèles ?

**Difficulté : 3/5**

**Énoncé.** Les droites sont-elles parallèles ? Sinon, trouvez leur point commun.

1. $2x - y + 1 = 0$ et $-4x + 2y + 7 = 0$.
2. $x + 3y - 6 = 0$ et $2x - y - 5 = 0$.

**Solution**

1. **Parallèles, et différentes.** $2 \times 2 - (-4) \times (-1) = 0$. En multipliant la première par −2, on trouve $-4x + 2y - 2 = 0$ : ce n'est pas la seconde.
2. **Sécantes en $(3 \,; 1)$.** $1 \times (-1) - 2 \times 3 = -7$. De la seconde, $y = 2x - 5$. On remplace : $x + 6x - 15 - 6 = 0$, soit $x = 3$.

## Exercice 4 — Au cinéma

**Difficulté : 3/5**

**Énoncé.** Deux adultes et trois enfants paient 36 €. Un adulte et quatre enfants paient 33 €.

1. Écrivez un système.
2. Trouvez les deux tarifs.
3. Que signifie géométriquement cette solution ?

**Solution**

1. **$2a + 3e = 36$ et $a + 4e = 33$.**
2. **9 € par adulte, 6 € par enfant.** $a = 33 - 4e$, donc $66 - 8e + 3e = 36$, soit $e = 6$. Vérification : $18 + 18 = 36$ et $9 + 24 = 33$.
3. **C'est le point commun de deux droites**, celles des tarifs possibles pour chaque famille.

## Exercice 5 — Le point d'équilibre

**Difficulté : 4/5**

**Énoncé.** Un triangle en carton a pour sommets $A(0 \,; 0)$, $B(6 \,; 0)$ et $C(0 \,; 9)$. Une **médiane** relie un sommet au milieu du côté opposé.

1. Trouvez l'équation de la médiane issue de $A$.
2. Trouvez celle de la médiane issue de $B$.
3. Où se croisent-elles ?
4. La troisième médiane passe-t-elle par ce point ? À quoi sert-il ?

**Solution**

1. **$y = 1{,}5x$.** Le milieu de $[BC]$ est $(3 \,; 4{,}5)$.
2. **$y = -0{,}75x + 4{,}5$.** Le milieu de $[AC]$ est $(0 \,; 4{,}5)$.
3. **En $(2 \,; 3)$.** $1{,}5x = -0{,}75x + 4{,}5$, donc $x = 2$.
4. **Oui.** Elle va de $(0 \,; 9)$ à $(3 \,; 0)$ : $y = -3x + 9$, et $-3 \times 2 + 9 = 3$. Le carton tient en équilibre sur une pointe placée là.

## Exercice 6 — Le rebond

**Difficulté : 4/5**

**Énoncé.** Sur un billard, la boule est en $A(1 \,; 2)$. Elle doit rebondir sur la bande du bas, d'équation $y = 0$, puis toucher $B(7 \,; 4)$. Elle repart avec le même angle.

1. Donnez le symétrique $B'$ de $B$ par rapport à la bande.
2. Trouvez l'équation de la droite $(AB')$.
3. Où faut-il viser ?
4. Pourquoi ce chemin est-il aussi le plus court ?

![Rebond sur la bande : on vise le symétrique du point d'arrivée](img/droi-ex-billard.svg)

**Sur le schéma.**

- **Trait bleu.** Le vrai trajet, avec un rebond.
- **Pointillé.** La même distance, dépliée sous la bande.
- **Interprétation.** Viser le reflet de $B$ donne le bon angle.

**Solution**

1. **$B'(7 \,; -4)$.**
2. **$y = -x + 3$.** $m = \dfrac{-4 - 2}{7 - 1} = -1$.
3. **Le point $(3 \,; 0)$.**
4. **Après le rebond, aller vers $B$ ou vers $B'$ fait la même distance.** Or le plus court chemin de $A$ à $B'$ est la ligne droite.

## Exercice 7 — Croiser deux trains (exercice pivot : vitesse et graphique)

**Difficulté : 5/5**

**Énoncé.** Deux gares, A et B, sont à 300 km. Un train de marchandises quitte A à 8 h 00, à 80 km/h. Un train de voyageurs quitte B à 8 h 30, à 120 km/h, vers A. La ligne n'a qu'une voie. Les trains peuvent se croiser à la gare C, à 120 km de A.

**Rappel.** Le cours [proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) montre qu'à vitesse constante, la distance est une fonction affine du temps. La pente de la droite est la vitesse, comptée négative quand le train se rapproche de A.

1. Soit $t$ le temps en heures depuis 8 h 00. Écrivez la distance à la gare A de chaque train.
2. Dans quel cas deux droites $y = mx + p$ et $y = m'x + p'$ se coupent-elles une seule fois ? Où ?
3. Où et quand les trains se rencontreraient-ils sur une ligne à deux voies ?
4. Le train de marchandises attend à la gare C. Combien de temps ?

**Solution**

1. **$y = 80t$ et $y = 360 - 120t$.** Le second est à 300 km quand $t = 0{,}5$ : $300 - 120(t - 0{,}5) = 360 - 120t$.

2. **Quand les pentes sont différentes.**

::: demonstration

**Données.** Deux droites $y = mx + p$ et $y = m'x + p'$, avec $m \neq m'$.

**On cherche.** Leurs points communs.

**Raisonnement.** Démonstration directe : en un point commun, les deux hauteurs sont égales.

:::: calcul Égaler les deux hauteurs
- [3] On écrit $mx + p = m'x + p'$.
- [3] On regroupe : $(m - m')\,x = p' - p$.
- [4] Le nombre $m - m'$ n'est pas nul : on peut diviser.
- [1] Il y a une seule abscisse possible :

  $$x = \frac{p' - p}{m - m'}$$

::::

**Conclusion.** Les droites se coupent en un seul point. Son abscisse est ici un temps, en heures.

:::

3. **À 144 km de A, à 9 h 48.** $t = \dfrac{360 - 0}{80 + 120} = 1{,}8$ h, soit 1 h 48 min. Et $80 \times 1{,}8 = 144$.

4. **30 minutes.** Il arrive à C quand $80t = 120$, soit $t = 1{,}5$ : 9 h 30. L'autre y passe quand $360 - 120t = 120$, soit $t = 2$ : 10 h 00.

![Graphique de circulation : deux trains, la rencontre et l'attente en gare C](img/droi-ex-trains.svg)

**Sur le graphe.**

- **Traits bleus.** Le train de marchandises. Le palier horizontal est son attente en gare C.
- **Trait orange.** Le train de voyageurs descend vers A.
- **Interprétation.** Les cheminots organisent vraiment la circulation avec ce type de dessin.

```python run
def clock(hours, start=8):
    minutes = round((start + hours) * 60)
    return f"{minutes // 60} h {minutes % 60:02}"


LINE = 300
freight, express, delay = 80, 120, 0.5
origin = LINE + express * delay
meeting = origin / (freight + express)
print("rencontre à", clock(meeting),
      f"au km {freight * meeting:.0f}")

for station in (100, 120, 144, 180):
    first = station / freight
    second = (origin - station) / express
    wait = round((second - first) * 60)
    who = "marchandises" if wait > 0 else "voyageurs"
    print(f"gare au km {station} : {abs(wait)} min"
          f" d'attente ({who})" if wait else
          f"gare au km {station} : aucune attente")
```

**Ce que cela représente.**

- **Données.** Deux vitesses, deux départs, une gare.
- **Méthode.** On égale les hauteurs : $80t = 360 - 120t$.
- **Résultat.** $t = 1{,}8$ h, au kilomètre 144.
- **Interprétation.** Une gare placée au kilomètre 144 supprimerait l'attente. Le programme en essaie quatre.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Comment savoir si un point est sur une droite ?
2. Comment calculer une pente ?
3. Quel est un vecteur directeur de $ax + by + c = 0$ ?
4. Quand deux droites sont-elles parallèles ?
5. Comment savoir si deux droites sont perpendiculaires ? Quel cours lire ?

**Solution**

1. **On met ses coordonnées dans l'équation.** À revoir : [Un filtre à points](#un-filtre-a-points).
2. **Montée divisée par avancée.** À revoir : [À partir de deux points](#a-partir-de-deux-points).
3. **$(-b \,; a)$.** À revoir : [L'équation cartésienne](#l-equation-cartesienne).
4. **Quand elles ont la même pente, ou sont toutes deux verticales.** À revoir : [Parallèles ou sécantes](#paralleles-ou-secantes).
5. **Avec le produit scalaire.** À revoir : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md).

## L'essentiel

- Une équation de droite est un filtre à points.
- Un point et une direction suffisent.
- Même pente : parallèles. Sinon : un seul point commun.
- On vérifie la solution dans les deux équations.
- Deux résultats à connaître :
  - $\boldsymbol{m = \dfrac{y_B - y_A}{x_B - x_A}}$
  - $\boldsymbol{\vec{u}\,(-b \,; a)}$ dirige $ax + by + c = 0$
- Image mentale : les marches toutes pareilles d'un escalier.

# Récapitulatif / antisèche

| Je veux | Je fais |
|---|---|
| Tester un point | je remplace $x$ et $y$ |
| Une équation, avec deux points | la pente, puis $p = y_A - m\,x_A$ |
| Une droite verticale | $x = x_A$ |
| Une parallèle | je garde la pente, je change $p$ |
| Un point commun | j'égale, ou je substitue |
| Vérifier | je remplace dans les deux équations |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de mathématiques de seconde générale et technologique*, BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14/MENE2602914A) : les contenus attendus.

## Vidéos et liens

- [Vidéos : équations de droites (YouTube)](https://www.youtube.com/results?search_query=equation+de+droite+cartesienne+seconde+cours)
- [Repères et vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) : le déterminant de deux vecteurs.
