---
id: Timmy-MAT-3EM-FAFF-001
titre: Fonctions et fonctions affines
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, fonction, fonction affine, image, antécédent, coefficient directeur, grandeurs SI, kWh]
ordre: 7
resume: Le record du 100 mètres baisse depuis plus d'un siècle. Si l'on trace une droite et que l'on la prolonge, un sprinteur courra un jour en zéro seconde. Où est l'erreur ? Ce cours apprend à décrire une grandeur qui change régulièrement, à lire une pente, à prévoir, et à savoir quand s'arrêter de prévoir.
---

> **Fil rouge 1 (linéarité et proportionnalité)** · **Vient de** : [proportionnalité](01-proportionnalite-pourcentages-fonctions-lineaires.md), [équations](06-equations-calcul-litteral.md) · **Sert à** : [statistiques](08-statistiques.md), [cosinus](11-trigonometrie-cosinus.md), [mouvements et vitesse](../physique-chimie-3eme/02-mouvement-vitesse-referentiel.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · notion de fonction, image et antécédent, fonctions linéaires et affines, représentation graphique, coefficient de proportionnalité des accroissements

**À la fin de ce cours, vous saurez :**

- calculer une image et un antécédent (exercices 1 et 2) ;
- retrouver une fonction affine avec deux points (exercice 3) ;
- lire et tracer une droite (exercices 4 et 5) ;
- comparer des tarifs (exercice 6) ;
- critiquer une prévision (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une machine à une seule réponse

On tape un nombre, la machine en rend **un seul**. C'est une **fonction**. Par exemple, la machine « multiplie par 2, puis ajoute 3 » transforme 5 en 13.

On écrit $f(5) = 13$, et on lit « $f$ de 5 égale 13 ».

- 13 est l'**image** de 5 : ce qui sort.
- 5 est un **antécédent** de 13 : ce qui est entré.

L'heure et la température forment aussi une fonction : à chaque heure, le thermomètre affiche une seule température. En revanche, une même température peut revenir plusieurs fois dans la journée.

::: facile
On entre 5 dans la machine.
Elle rend 13.
13 est l'image de 5.
5 est l'antécédent de 13.
:::

## Un départ, puis des pas réguliers

Une bougie mesure 20 cm. Elle perd 2,5 cm par heure. Au bout de $t$ heures, il reste $20 - 2{,}5\,t$ centimètres.

- **20** est la valeur de départ.
- **−2,5** est le pas : ce qui change à chaque heure.

Une fonction **affine** est exactement cela : un départ, puis un changement régulier.

![La hauteur d'une bougie : 20 cm au départ, 15 cm après 2 heures, 0 après 8 heures ; les points sont alignés](img/affine-bougie.svg)

**Sur le graphique.**

- **Point de départ.** La droite coupe l'axe vertical à 20.
- **Chaque heure.** On descend de 2,5 cm.
- **Interprétation.** La droite descend, car le pas est négatif. Après 8 heures, la bougie est éteinte : la droite n'a plus de sens.

::: facile
Départ : 20 cm.
À chaque heure, la bougie perd 2,5 cm.
Après 2 heures, il reste 15 cm.
Après 8 heures, il reste 0 cm.
:::

## La pente se lit en marchant

Sur une droite, avancez de 1 vers la droite. Le nombre de carreaux dont vous montez, ou descendez, s'appelle le **coefficient directeur**. S'il est positif, la droite monte. S'il est négatif, elle descend. S'il est nul, elle est horizontale.

::: facile
J'avance de 1.
Je monte de 3 : la pente est 3.
Je descends de 2 : la pente est moins 2.
:::

# Les formules

## Affine, linéaire, constante

$$f(x) = ax + b$$

- **Le nombre $a$.** C'est le coefficient directeur, le pas.
- **Le nombre $b$.** C'est l'ordonnée à l'origine, la valeur de départ : $f(0) = b$.
- **Cas $b = 0$.** La fonction est **linéaire** : c'est une situation de proportionnalité.
- **Cas $a = 0$.** La fonction est constante.

La représentation graphique d'une fonction affine est une droite.

## Trouver le pas avec deux points

Si l'on connaît les images de deux nombres $u$ et $v$ différents :

$$a = \frac{f(v) - f(u)}{v - u}$$

**Ce que cela représente.**

- **Données.** Un taxi coûte 9 € pour 2 km et 15 € pour 5 km.
- **Résultat.** $a = (15 - 9) \div (5 - 2) = 2$ € par km.
- **Interprétation.** Les 3 km de plus ont coûté 6 € de plus. Le départ vaut $9 - 2 \times 2 = 5$ €.

::: demonstration Les accroissements sont proportionnels

**Données.** La règle $y = ax + b$ transforme $u$ en $p$, et $v$ en $q$. Les nombres $u$ et $v$ sont différents.

**On cherche.** Le lien entre l'écart des résultats et l'écart des nombres de départ.

**Raisonnement.** Démonstration directe : on calcule l'écart entre les deux résultats.

**Étape 1, soustraire.** Le nombre $b$ apparaît deux fois et disparaît :

$$q - p = (av + b) - (au + b) = av - au$$

**Étape 2, factoriser.** Le facteur commun est $a$ :

$$q - p = a(v - u)$$

**Étape 3, diviser.** Les nombres $u$ et $v$ sont différents, donc $v - u$ n'est pas nul. On peut diviser par $v - u$ : on obtient $a$.

**Conclusion.** L'écart des résultats est proportionnel à l'écart de départ, et le coefficient est $a$. Si $x$ est en kilomètres et $y$ en euros, $a$ est en euros par kilomètre.

**Source.** [Ministère de l'Éducation nationale, *Résoudre des problèmes de proportionnalité*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathresoupropo555092pdf-77649.pdf) : le coefficient de proportionnalité entre deux grandeurs, appliqué ici aux écarts.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Proportionnalité<br/>chapitre 1"] --> A["Fonctions affines<br/>ce cours"]
    E["Équations<br/>chapitre 6"] --> A
    A --> S["Statistiques<br/>chapitre 8"]
    A --> V["Vitesse<br/>physique-chimie, chapitre 2"]
```

- **Avant.** Une fonction [linéaire](01-proportionnalite-pourcentages-fonctions-lineaires.md) est une fonction affine qui part de zéro.
- **Après.** Un objet qui avance à [vitesse constante](../physique-chimie-3eme/02-mouvement-vitesse-referentiel.md) suit une fonction affine : la vitesse est la pente.

# Exemple travaillé

**La situation.** Vous téléchargez un jeu. À 18 h 00, il est déjà téléchargé à 12 Go. À 18 h 10, on en est à 20 Go. Le jeu pèse 50 Go. À quelle heure pourrez-vous jouer, si le débit reste le même ?

**Étape 1, choisir les variables.** On appelle $x$ le nombre de minutes depuis 18 h 00, et $f(x)$ le nombre de gigaoctets reçus.

**Étape 2, le départ.** $f(0) = 12$.

**Étape 3, le pas.** En 10 minutes, on a reçu $20 - 12 = 8$ Go, soit 0,8 Go par minute.

**Étape 4, la formule.** $f(x) = 0{,}8x + 12$.

**Étape 5, chercher l'antécédent de 50.** On résout $0{,}8x + 12 = 50$. On trouve $0{,}8x = 38$, puis $x = 47{,}5$.

**Étape 6, répondre.** Le téléchargement finira vers **18 h 47 min 30 s**.

**Étape 7, critiquer.** Si quelqu'un lance une vidéo dans la maison, le débit baissera. La formule n'est valable que si le pas reste le même. C'est pour cela que le temps restant affiché change sans arrêt.

```python run
def downloaded(minutes):
    return 0.8 * minutes + 12


for minutes in (0, 10, 30, 47.5):
    size = downloaded(minutes)
    print(f"{minutes:g} min : {size:.0f} Go".replace(".", ","))
if_slower = (50 - downloaded(10)) / 0.4
print(f"débit divisé par 2 après 10 min : fin à {10 + if_slower:.0f} min")
```

# Pièges classiques

> **Piège classique** : confondre image et antécédent.
>
> **Copie fautive.** « L'image de 13 est 5. »
>
> **Diagnostic.** On a pris la sortie pour l'entrée.
>
> **Correction.** $f(5) = 13$ : l'**image** est 13, à l'extérieur des parenthèses.

> **Piège n°2** : croire que tout est proportionnel.
>
> **Copie fautive.** « 2 km coûtent 9 €, donc 4 km coûtent 18 €. »
>
> **Diagnostic.** On a doublé aussi la prise en charge.
>
> **Correction.** $2 \times 4 + 5 = 13$ €.

> **Piège n°3** : lire $f(x)$ comme une multiplication.
>
> **Copie fautive.** « $f(4) = f \times 4$. »
>
> **Diagnostic.** $f$ est le nom de la machine, pas un nombre.
>
> **Correction.** On remplace $x$ par 4 dans l'expression.

> **Piège n°4** : inverser le quotient de la pente.
>
> **Copie fautive.** « $a = (5 - 2) \div (15 - 9) = 0{,}5$. »
>
> **Diagnostic.** On a trouvé des kilomètres par euro.
>
> **Correction.** On divise ce qui sort par ce qui entre : $6 \div 3 = 2$.

> **Piège n°5** : prolonger la droite trop loin.
>
> **Copie fautive.** « Après 10 heures, la bougie mesure −5 cm. »
>
> **Diagnostic.** La formule continue, mais la bougie s'est arrêtée.
>
> **Correction.** On précise jusqu'où la formule est valable : ici, de 0 à 8 heures.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Faire tourner la machine

**Difficulté : 1/5**

**Énoncé.** On donne $f(x) = 3x + 5$.

1. Calculez l'image de 4, puis $f(0)$ et $f(-2)$.
2. Trouvez l'antécédent de 20.

**Solution**

1. $f(4) = 12 + 5 = 17$ ; $f(0) = 5$ ; $f(-2) = -6 + 5 = -1$.
2. $3x + 5 = 20$ donne $3x = 15$, donc $x = 5$.

## Exercice 2 — Le livre photo

**Difficulté : 2/5**

**Énoncé.** Un site imprime un livre photo : 4 € de couverture, plus 0,15 € par page.

1. Écrivez le prix $p(x)$ pour $x$ pages.
2. Quel est le prix pour 20 pages ?
3. Combien de pages peut-on avoir pour 10 € ?
4. La fonction est-elle linéaire ?

**Solution**

1. $p(x) = 0{,}15x + 4$.
2. $0{,}15 \times 20 + 4 = 7$ €.
3. $0{,}15x = 6$, donc $x = 40$ pages.
4. **Non** : $p(0) = 4$. Le prix de départ n'est pas nul.

## Exercice 3 — Retrouver la formule

**Difficulté : 3/5**

**Énoncé.** Une fonction affine vérifie $g(2) = 9$ et $g(5) = 15$.

1. Calculez $a$, puis $b$.
2. Calculez $g(10)$ et l'antécédent de 27.
3. Le point de coordonnées (7 ; 20) est-il sur la droite ?

**Solution**

1. $a = 6 \div 3 = 2$. Puis $9 = 2 \times 2 + b$, donc $b = 5$. On a $g(x) = 2x + 5$.
2. $g(10) = 25$. Et $2x + 5 = 27$ donne $x = 11$.
3. $g(7) = 19$, et non 20 : **non**.

## Exercice 4 — Reconnaître une droite

**Difficulté : 3/5**

**Énoncé.** Associez chaque fonction à sa description : $f(x) = 2x$ ; $g(x) = -x + 3$ ; $h(x) = 4$ ; $k(x) = 2x - 1$.

1. Une droite horizontale.
2. Une droite qui passe par l'origine.
3. Une droite qui descend.
4. Une droite parallèle à celle de la question 2.

**Solution**

1. $h$ : la valeur est toujours 4.
2. $f$ : elle est linéaire.
3. $g$ : son coefficient est −1.
4. $k$ : elle a la même pente que $f$, mais elle part de −1.

![Quatre droites : 2x par l'origine, 2x moins 1 parallèle, 4 horizontale, et moins x plus 3 qui descend](img/affine-droites.svg)

**Sur le graphique.**

- **Bleue et orange.** Même pente, départs différents.
- **Violette.** Elle descend de 1 à chaque pas.
- **Interprétation.** Le nombre $a$ règle l'inclinaison, le nombre $b$ règle la hauteur.

## Exercice 5 — La piscine qui se vide

**Difficulté : 3/5**

**Énoncé.** Une petite piscine contient 900 L. On ouvre la bonde : elle perd 150 L par minute.

1. Écrivez le volume $V(t)$ après $t$ minutes.
2. Calculez $V(2)$.
3. Quand la piscine sera-t-elle vide ?
4. Que donne la formule pour $t = 7$ ? Commentez.
5. En réalité, l'eau sort moins vite quand la hauteur baisse. La vraie durée est-elle plus longue ou plus courte ?

**Solution**

1. $V(t) = 900 - 150t$.
2. 600 L.
3. $150t = 900$, donc après **6 minutes**.
4. −150 L : c'est impossible. La formule n'est valable que de 0 à 6 minutes.
5. **Plus longue** : le débit de la fin est plus faible que prévu.

## Exercice 6 — Trois tarifs de location

**Difficulté : 4/5**

**Énoncé.** Un loueur propose un vélo à trois tarifs. Tarif A : 3 € par heure. Tarif B : 8 €, puis 1 € par heure. Tarif C : 20 € pour toute la journée.

1. Écrivez les trois prix en fonction du nombre d'heures $x$.
2. Quel tarif choisir pour 2 heures ? pour 6 heures ?
3. Pour quelle durée A et B coûtent-ils autant ? Et B et C ?
4. Écrivez une règle simple à afficher sur la vitrine.
5. Le loueur veut supprimer un tarif. Un client dit : « Supprimez le C, personne n'en a besoin. » Votre avis, si la location dure au plus 10 heures ?

**Solution**

1. $A(x) = 3x$ ; $B(x) = x + 8$ ; $C(x) = 20$.
2. Pour 2 h : 6 €, 10 € et 20 €, donc **A**. Pour 6 h : 18 €, 14 € et 20 €, donc **B**.
3. $3x = x + 8$ donne $x = 4$ h. $x + 8 = 20$ donne $x = 12$ h.
4. « Moins de 4 h : tarif A. De 4 h à 12 h : tarif B. Au-delà : tarif C. »
5. **Il a raison** : jusqu'à 10 heures, le tarif B coûte au plus 18 €, moins que les 20 € du tarif C.

![Trois droites de prix : A monte vite, B monte doucement depuis 8 euros, C reste à 20 euros ; croisements à 4 et 12 heures](img/affine-tarifs.svg)

**Sur le graphique.**

- **Trait épais.** Le prix le plus bas pour chaque durée.
- **Points violets.** Les durées où l'on change de tarif.
- **Interprétation.** Le meilleur choix suit toujours la ligne la plus basse.

## Exercice 7 — Le 100 mètres en zéro seconde (exercice pivot : prévoir)

**Difficulté : 5/5**

**Rappel.** Pour trouver un antécédent, on résout une [équation](06-equations-calcul-litteral.md) : on isole l'inconnue, puis on vérifie.

**Énoncé.** Le record du monde masculin du 100 m était de 9,95 s en 1968. Il est passé à 9,58 s en 2009. Un journaliste trace une droite entre ces deux points et la prolonge.

1. On appelle $x$ le nombre d'années depuis 1968. Calculez le pas $a$, arrondi au millième, puis écrivez $f(x)$.
2. Que prévoit cette droite pour 1991 ? Le record était alors de 9,86 s. Commentez.
3. Que prévoit-elle pour 2025 ? Le record était toujours de 9,58 s.
4. Selon elle, en quelle année courra-t-on le 100 m en 0 s ?
5. Où est l'erreur du journaliste ? A-t-il mal calculé ?
6. Proposez une forme de courbe plus raisonnable.

**Solution**

1. $a = (9{,}58 - 9{,}95) \div (2009 - 1968) = -0{,}37 \div 41 \approx -0{,}009$. Le record baisse d'environ 9 millièmes de seconde par an :

$$f(x) = 9{,}95 - 0{,}009x$$

2. $x = 23$ : $f(23) = 9{,}95 - 0{,}207 \approx 9{,}74$ s. Le vrai record était moins bon, de plus d'un dixième. **Entre** les deux points, la droite se trompe déjà.

3. $x = 57$ : $f(57) \approx 9{,}44$ s. La droite annonçait un nouveau record, qui n'est pas venu.

4. $0{,}009x = 9{,}95$ donne $x \approx 1\,106$, donc vers l'an **3074**.

5. Ses calculs sont justes. Il a supposé, sans le dire, que la baisse serait **régulière pour toujours**. Deux points suffisent à tracer une droite, pas à prouver que le phénomène en suit une.

6. Une courbe qui descend de moins en moins vite et qui s'approche d'une limite, sans l'atteindre. Le corps humain a des limites, même si personne ne les connaît exactement.

![Les records du 100 mètres et la droite du journaliste : les vrais points s'en écartent](img/affine-record.svg)

**Sur le graphique.**

- **Points bleus.** Des records réels : 1968, 1991, 1999 et 2009.
- **Droite orange.** Elle passe par le premier et le dernier.
- **Interprétation.** Les records tombent par à-coups, pas à pas régulier.

```python run
records = {1968: 9.95, 1991: 9.86, 1999: 9.79, 2009: 9.58}
slope = (records[2009] - records[1968]) / (2009 - 1968)


def forecast(year):
    return records[1968] + slope * (year - 1968)


for year, real in records.items():
    line = f"{year} : droite {forecast(year):.2f} s, réel {real:.2f} s"
    print(line.replace(".", ","))
for year in (2100, 2500, 3000):
    print(f"{year} : droite {forecast(year):.2f} s".replace(".", ","))
print("zéro seconde vers", round(1968 - records[1968] / slope))
```

L'ordinateur garde un pas plus précis, et trouve 3071 au lieu de 3074.

**La leçon.** Une droite décrit bien ce qui change **régulièrement**. Avant de la prolonger, on se demande si la cause du changement va durer.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Avec $f(x) = 2x + 1$, quelle est l'image de 6 ?
2. Avec la même fonction, quel est l'antécédent de 9 ?
3. Que vaut $f(0)$ pour $f(x) = -3x + 7$ ? La droite monte-t-elle ?
4. On a $f(1) = 4$ et $f(3) = 10$. Quel est le pas ?
5. Cette question vient du chapitre 6. Résolvez $5x - 2 = 3x + 8$.

**Solution**

1. **13.** À revoir : [Une machine à une seule réponse](#une-machine-a-une-seule-reponse).
2. **4**, car $2 \times 4 + 1 = 9$. À revoir : [Une machine à une seule réponse](#une-machine-a-une-seule-reponse).
3. **7.** Elle descend, car −3 est négatif. À revoir : [Affine, linéaire, constante](#affine-lineaire-constante).
4. **3**, car $6 \div 2 = 3$. À revoir : [Trouver le pas avec deux points](#trouver-le-pas-avec-deux-points).
5. **$x = 5$.** À revoir : [équations](06-equations-calcul-litteral.md).

## L'essentiel

- Une fonction associe à chaque nombre une seule image.
- L'antécédent est ce qui entre, l'image est ce qui sort.
- Une fonction affine a un départ et un pas régulier :
  - $\boldsymbol{f(x) = ax + b}$
- Sa représentation graphique est une droite. Elle monte si le pas est positif.
- Le pas est l'écart des images divisé par l'écart des nombres.
- Avant de prolonger une droite, on se demande jusqu'où elle a un sens.
- Image mentale : une bougie. Sa taille au départ, puis ce qu'elle perd chaque heure.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une image | remplacer x par le nombre | Exercice 1 |
| Trouver un antécédent | résoudre une équation | Exercice 2 |
| Trouver le pas | écart des images ÷ écart des nombres | Exercice 3 |
| Reconnaître une droite | pente et hauteur au départ | Exercice 4 |
| Comparer des tarifs | chercher les croisements | Exercice 6 |
| Critiquer une prévision | comparer aux valeurs réelles | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Comprendre et utiliser la notion de fonction*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathdocmaitrecomprendreetutiliserfonctionsnd551033pdf-77655.pdf) : image, antécédent, fonctions linéaires et affines.
- [Ministère de l'Éducation nationale, *Résoudre des problèmes de proportionnalité*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathresoupropo555092pdf-77649.pdf) : coefficient de proportionnalité.

## Vidéos et liens

- [Vidéo — Yvan Monka : les fonctions affines, le cours](https://youtu.be/n5_pRx4ozIg)
- [Vidéo — Yvan Monka : trouver une fonction affine avec deux nombres et leurs images](https://youtu.be/cXl6snfEJbg)
- [Vidéo — Hedacademy : les fonctions affines, définition et exercice](https://youtu.be/0Hj7XbNhNI4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
