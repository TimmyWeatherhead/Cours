---
id: Timmy-TEC-1RE-ICON-001
titre: Du besoin aux exigences — système, cas d'utilisation et cycle en V
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, technologie, sti2d, ingenierie-systeme, exigences, cas-d-utilisation, cycle-en-v]
ordre: 1
resume: Avant de dessiner une machine, on dit ce qu'elle doit faire, pour qui et dans quelles conditions. Ce chapitre situe le système étudié, liste ses parties prenantes et ses cas d'utilisation, puis écrit des exigences vérifiables. Il les répartit ensuite entre les sous-systèmes, et place chaque essai sur le cycle en V, de la vérification à la qualification.
---

> **Fil rouge 2 (grandeurs & mesures SI)** · **Vient de** : [l'objet technique et le besoin](../../college/technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) (technologie 3e) · [le projet technique](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md) (technologie 3e) · **Sert à** : [le cahier des charges fonctionnel](../../conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) (BUT) · [le cycle en V d'un projet](../../management-de-projet/fil-1-predictif/cycle-en-v.md) (BUT)

> **Programme officiel** · Programme d'innovation technologique et d'ingénierie et développement durable de première STI2D (BO spécial n° 1 du 22 janvier 2019) · outils de l'ingénierie système : typologie des systèmes (système à faire, système pour faire, sur-systèmes et sous-systèmes) ; approche système (environnement, frontières, système d'intérêt, points de vue) ; approche processus ; approche temporelle, cycle en V ; analyse du besoin (besoin initial, mission principale, contexte, cas d'utilisation, scénarios d'utilisation, besoins des parties prenantes) ; intégration, vérification, validation, qualification (IVVQ) ; décoder le cahier des charges d'un produit

**À la fin de ce cours, vous saurez :**

- situer un système : ce qu'on fabrique, ce qui sert à le fabriquer, sa frontière et ses sous-systèmes (exercices 1 et 2) ;
- lire un diagramme des cas d'utilisation et en tirer les parties prenantes (exercice 3) ;
- écrire une exigence vérifiable et calculer sa marge (exercice 4) ;
- placer chaque essai sur le cycle en V (exercice 5) ;
- répartir une exigence de cadence entre les étapes d'un cycle (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Pour un devoir, les trois premières parties suffisent.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le système à faire et le système pour faire

Une usine d'eau minérale veut une **cellule de palettisation** : un robot qui pose les cartons de la ligne sur des palettes. Vous l'avez rencontrée en 3e. En première, on la regarde comme un **système** : un ensemble de parties qui travaillent ensemble pour rendre un service.

Deux systèmes vivent côte à côte dans un projet :

| Système | Ce que c'est | Pour la cellule |
|---|---|---|
| **Système à faire** | ce que le projet doit livrer | la cellule elle-même |
| **Système pour faire** | ce qui sert à le concevoir, le fabriquer ou l'essayer | le bureau d'études, l'atelier de montage, le banc d'essai du préhenseur |

Le système qu'on étudie s'appelle le **système d'intérêt**. Il est rangé dans un **sur-système**, plus grand : ici, la ligne de conditionnement de l'usine. Il se découpe en **sous-systèmes** : le robot, le préhenseur, le convoyeur, l'automate et la clôture de sécurité. Le **préhenseur** est l'outil qui saisit le carton, au bout du bras.

::: facile
Le système à faire est ce que le projet livre.
Le système pour faire sert à le fabriquer.
Ici, on livre la cellule.
L'atelier qui la monte est un système pour faire.
La cellule est rangée dans la ligne de l'usine.
Elle se découpe en 5 parties : robot, préhenseur, convoyeur, automate, clôture.
:::

## La frontière, l'environnement et les points de vue

La **frontière** sépare ce que le projet livre de ce qu'il ne livre pas. Tout ce qui est dehors, mais agit sur le système, forme son **environnement** : l'opérateur, les palettes vides, le chariot élévateur, le réseau électrique, l'air comprimé, la poussière de l'entrepôt.

![Le système d'intérêt, la cellule, entouré d'une frontière en pointillé : à l'intérieur, cinq sous-systèmes ; à l'extérieur, l'environnement ; autour, la ligne de conditionnement qui forme le sur-système ; à part, l'atelier de montage, un système pour faire](img/01-systeme-frontiere.svg)

**Sur le dessin.**

- **Cadre gris.** Le sur-système : la ligne de conditionnement de l'usine.
- **Pointillé bleu.** La frontière de la cellule. Les cinq sous-systèmes sont dedans.
- **Éléments orange.** L'environnement : il ne fait pas partie de la livraison, mais il agit sur la cellule.
- **Boîte verte.** Le système pour faire : il sert au projet, puis il reste à l'atelier.

Un **point de vue** est la question qu'une personne pose au même système. L'opérateur demande : « est-ce facile à relancer ? ». Le technicien de maintenance demande : « peut-on changer une ventouse en 5 minutes ? ». L'acheteur demande : « combien coûte-t-elle ? ». Chaque point de vue fait apparaître d'autres exigences.

::: facile
La frontière dit ce que le projet livre.
Ce qui est dehors et agit sur la cellule est l'environnement.
L'opérateur et le chariot sont dans l'environnement.
Chaque personne pose sa question à la cellule.
Chaque question donne d'autres exigences.
:::

## Le processus : ce que le système transforme

L'**approche processus** décrit le travail du système avec cinq mots : contraintes, produits, ressources, entrées, transformation (CPRET).

| Lettre | Mot | Pour la cellule |
|---|---|---|
| C | **Contraintes** | 6 cartons par minute au moins ; sécurité des personnes ; 6 m² au sol au plus |
| P | **Produits** | des palettes de 4 couches de 12 cartons |
| R | **Ressources** | énergie électrique, air comprimé, opérateur qui surveille |
| E | **Entrées** | des cartons isolés et des palettes vides |
| T | **Transformation** | empiler les cartons sur la palette |

Les entrées deviennent des produits par la transformation. Les ressources sont consommées ou utilisées, sans finir dans le produit. Les contraintes limitent la façon de faire.

::: facile
On retient 5 mots : contraintes, produits, ressources, entrées, transformation (CPRET).
Les cartons isolés entrent.
Les palettes pleines sortent.
L'électricité aide, mais ne sort pas dans la palette.
Les contraintes limitent le travail : vitesse, sécurité, place.
:::

## Le besoin, les parties prenantes et les cas d'utilisation

Le **besoin initial** est la phrase du client, telle qu'il la dit : « Mes opérateurs portent plus de 4 tonnes de cartons par poste ; il faut que ça s'arrête. »

On en tire la **mission principale**, en une phrase, sans solution : « empiler sur palette les cartons de la ligne, sans port de charge par une personne ».

Le **contexte** dit où et quand le système travaille : un entrepôt entre 5 et 35 °C, deux postes de 8 heures par jour. Les **parties prenantes** sont toutes les personnes ou organisations concernées par le système : l'opérateur, le responsable logistique, le technicien de maintenance, le responsable sécurité, l'acheteur.

Un **cas d'utilisation** est un service que le système rend à un **acteur**. Un acteur agit sur le système : une personne, ou un autre système. Le **diagramme des cas d'utilisation** du langage SysML (langage de modélisation des systèmes, en anglais *Systems Modeling Language*) les dessine.

![Diagramme des cas d'utilisation de la cellule : un cadre pour la frontière, quatre cas en ovales (palettiser une production, changer de format de carton, dégager un carton coincé, faire la maintenance préventive) ; à gauche l'opérateur et le technicien, à droite l'automate de la ligne, acteur non humain](img/01-cas-utilisation.svg)

**Sur le dessin.**

- **Cadre.** La frontière du système. Les ovales sont dedans, les acteurs dehors.
- **Ovales.** Les cas d'utilisation, écrits avec un verbe : ce que le système fait, pas comment.
- **Bonshommes.** Les acteurs humains. Le rectangle à droite est un acteur non humain : l'automate de la ligne, qui annonce les cartons.
- **Traits.** Un acteur participe à un cas.

Un **scénario** raconte un cas pas à pas. Pour « dégager un carton coincé » : l'automate arrête le robot ; l'opérateur ouvre la porte ; il retire le carton ; il ferme la porte ; il réarme ; la cellule repart.

::: facile
Le besoin initial est la phrase du client.
La mission principale dit le but, sans solution.
Les parties prenantes sont tous les gens concernés.
Un acteur agit sur la cellule.
Un cas d'utilisation est un service rendu à un acteur.
Un scénario raconte ce service, étape par étape.
:::

## Le cahier des charges et le diagramme des exigences

Le **cahier des charges** rassemble les exigences du client. Une **exigence** est une capacité ou une contrainte que le système doit satisfaire. Elle porte un identifiant, un texte, une valeur avec son unité, et la façon de la vérifier.

Une exigence large se découpe en **exigences unitaires**, assez petites pour être vérifiées une par une. Le **diagramme des exigences** de SysML montre ce découpage. Une flèche marquée « verify » relie une exigence au **cas de test** qui la contrôle.

![Diagramme des exigences de la cellule : l'exigence 1, palettiser sans port de charge, se découpe en quatre exigences unitaires (cadence, charge, surface, bruit) ; deux cas de test sont reliés par une flèche « verify » à la cadence et à la charge](img/01-exigences.svg)

**Sur le dessin.**

- **Boîte du haut.** L'exigence large, qui vient de la mission principale.
- **Lien avec un cercle et une croix.** Il signifie « se découpe en ».
- **Quatre boîtes bleues.** Les exigences unitaires : chacune a une valeur chiffrée.
- **Boîtes vertes.** Les cas de test. La flèche « verify » dit quelle exigence chacun contrôle.

À la lecture d'un cahier des charges, on cherche d'abord la mission, puis les exigences chiffrées, puis les conditions de mesure. Une phrase sans valeur, comme « la cellule doit être fiable », n'est pas encore une exigence.

::: facile
Une exigence dit ce que la cellule doit faire.
Elle a un numéro, une phrase, une valeur et une unité.
Elle dit aussi comment on la vérifiera.
Une grosse exigence se coupe en petites.
Chaque petite exigence a son essai.
:::

## Le cycle en V : descendre en exigences, remonter en essais

Le **cycle en V** range les étapes du projet sur deux branches. La branche de gauche descend : on précise les exigences. La branche de droite remonte : on vérifie ce qu'on a fait. Chaque étape de droite contrôle l'étape de gauche qui est en face.

![Le cycle en V : à gauche, de haut en bas, analyse du besoin, spécification technique, conception ; en bas, réalisation ; à droite, de bas en haut, intégration et vérification, validation, qualification ; des flèches pointillées relient chaque étape de droite à l'étape de gauche en face](img/01-cycle-en-v.svg)

**Sur le dessin.**

- **Branche bleue.** Les trois processus techniques : analyse du besoin, spécification technique, conception.
- **Branche verte.** L'IVVQ, c'est-à-dire intégration, vérification, validation, qualification.
- **Pointillés.** Chaque essai de droite répond à un document de gauche.

Les quatre mots de l'IVVQ ne veulent pas dire la même chose :

| Étape | La question posée | Pour la cellule |
|---|---|---|
| **Intégration** | les parties montées ensemble marchent-elles ? | robot, préhenseur et automate branchés ensemble |
| **Vérification** | chaque partie tient-elle ses exigences ? | le préhenseur tient un carton de 12 kg |
| **Validation** | le système répond-il au besoin, en vrai ? | une journée de production avec les opérateurs |
| **Qualification** | peut-on le mettre en service ? | dossier de sécurité accepté, cellule déclarée apte |

La vérification demande : « a-t-on bien fait le système ? ». La validation demande : « a-t-on fait le bon système ? ». Une cellule peut tenir toutes ses exigences et rester inutile, si le cahier des charges avait oublié un besoin.

Le V ne se parcourt pas d'un seul trait. Un essai raté renvoie à gauche : on reprend la conception, parfois même une exigence. Le programme parle de **non-séquentialité** : les étapes se répètent.

::: facile
À gauche, on écrit ce que la cellule doit faire.
En bas, on la fabrique.
À droite, on vérifie.
Vérifier : chaque partie tient-elle son chiffre ?
Valider : la cellule rend-elle le bon service ?
Qualifier : a-t-on le droit de la mettre en service ?
Un essai raté renvoie en arrière.
:::

Ce chapitre ne refait pas la bête à cornes ni la pieuvre de 3e : elles ont leur cours, [l'objet technique et le besoin](../../college/technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) et [la représentation fonctionnelle](../../college/technologie-3eme/04-representation-fonctionnelle.md). Les états, les séquences et la structure physique des chaînes d'énergie et d'information viennent dans les chapitres suivants de l'année.

# Les formules

## Écrire une exigence vérifiable

Une exigence vérifiable répond à cinq questions. Il en manque une : on ne pourra pas dire si elle est tenue.

| Question | Exemple pour la cellule |
|---|---|
| Quelle grandeur ? | la cadence de palettisation |
| Quel sens ? | au moins |
| Quelle valeur et quelle unité ? | 6 cartons par minute |
| Dans quelles conditions ? | cartons de 12 kg, pendant 1 heure sans arrêt |
| Quel essai ? | compter les cartons posés pendant 1 heure |

On l'écrit en une phrase, avec un repère EX (exigence) suivi d'un numéro : « EX-2. La cellule palettise au moins 6 cartons de 12 kg par minute, mesurés sur 1 heure sans arrêt. »

## Cadence et temps de cycle

La **cadence** $c$ est le nombre de cartons traités par minute. Le **temps de cycle** $T$ est la durée qui sépare deux cartons, en secondes. Une minute dure 60 secondes, donc :

$$T = \frac{60}{c}$$

**Ce que cela représente.**

- **Données.** Une cadence exigée de 6 cartons par minute.
- **Résultat.** $T = 60 / 6 = 10$ s.
- **Interprétation.** Le robot doit finir un carton en 10 secondes au plus, retour compris. Une exigence sur le système devient une exigence sur le temps.

::: demonstration Passer de la cadence au temps de cycle

**Données.** Une cadence $c$ en cartons par minute, avec $c > 0$ ; les cartons arrivent régulièrement, un toutes les $T$ secondes.

**On cherche.** À écrire $T$ en fonction de $c$.

**Raisonnement.** Démonstration directe : on compte les cartons d'une minute de deux façons.

:::: calcul Isoler le temps de cycle

- [3] En 60 secondes, il passe $60 / T$ cartons. Par définition, il en passe aussi $c$ :

  $$\frac{60}{T} = c$$

- [4] On multiplie les deux membres par $T$ : $60 = c \, T$.
- [4] On divise les deux membres par $c$, qui n'est pas nul.
- [1] Résultat :

  $$T = \frac{60}{c}$$

::::

**Conclusion.** Le temps de cycle est l'inverse de la cadence, à l'unité près : $T$ est en secondes quand $c$ est en cartons par minute.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol, partie « Grandeurs quotient »](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf)

:::

## Répartir le temps de cycle entre les étapes

Le robot enchaîne des étapes **en série** : l'une après l'autre. Leurs durées $t_1, t_2, \dots, t_n$ s'additionnent. L'exigence de cadence est tenue si leur somme ne dépasse pas le temps de cycle :

$$t_1 + t_2 + \dots + t_n \leq T$$

Répartir ainsi une exigence entre les sous-systèmes s'appelle l'**allouer**. Chaque sous-système reçoit sa part, et elle devient son exigence à lui.

**Ce que cela représente.**

- **Données.** Prise 2,5 s, transfert 3,0 s, dépose 1,5 s, retour à vide 2,0 s ; $T = 10$ s.
- **Résultat.** $2{,}5 + 3{,}0 + 1{,}5 + 2{,}0 = 9{,}0$ s, et $9{,}0 \leq 10$.
- **Interprétation.** L'exigence est tenue. Il reste 1,0 s pour un imprévu, par exemple un carton mal placé.

::: demonstration Pourquoi la somme des étapes doit rester sous le temps de cycle

**Données.** Un cycle fait de $n$ étapes successives de durées $t_1, \dots, t_n$, en secondes. Il traite un carton. L'exigence demande au moins $c$ cartons par minute, et $T = 60 / c$.

**On cherche.** Une condition sur les durées pour que l'exigence soit tenue.

**Raisonnement.** Démonstration directe : les durées d'étapes successives s'ajoutent, puis on résout une inéquation.

:::: calcul Comparer la durée du cycle au temps alloué

- [2] Les étapes se suivent sans se chevaucher : le cycle dure $S = t_1 + t_2 + \dots + t_n$.
- [3] La cadence obtenue est $60 / S$. L'exigence s'écrit :

  $$\frac{60}{S} \geq c$$

- [4] On multiplie les deux membres par $S$, puis on les divise par $c$ ; ces deux nombres sont positifs, le sens ne change pas.
- [1] Résultat :

  $$S \leq \frac{60}{c} = T$$

::::

**Conclusion.** L'exigence est tenue si la somme des durées, en secondes, ne dépasse pas le temps de cycle. La marge vaut $T - S$, en secondes.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol, partie « Grandeurs quotient »](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf)

:::

## Plusieurs cartons à la fois

Un préhenseur double prend $k$ cartons à chaque cycle, ou bien $k$ robots travaillent côte à côte. Si un cycle dure $t$ secondes, la cadence devient :

$$c = \frac{60 \, k}{t}$$

L'exigence « au moins $c$ cartons par minute » se traduit alors par une durée de cycle allouée :

$$t \leq \frac{60 \, k}{c}$$

::: demonstration La durée de cycle allouée quand on traite k cartons à la fois

**Données.** Un cycle de durée $t$, en secondes, traite $k$ cartons ; $k$ est un entier au moins égal à 1. L'exigence demande au moins $c$ cartons par minute, avec $c > 0$.

**On cherche.** La plus grande durée de cycle qui tient l'exigence.

**Raisonnement.** Démonstration directe : on écrit la cadence obtenue, puis on résout l'inéquation en $t$.

:::: calcul Isoler la durée du cycle

- [2] En 60 secondes, on fait $60 / t$ cycles, de $k$ cartons chacun. La cadence obtenue est :

  $$\frac{60 \, k}{t}$$

- [3] L'exigence s'écrit :

  $$\frac{60 \, k}{t} \geq c$$

- [4] On multiplie les deux membres par $t$, qui est positif : le sens de l'inégalité ne change pas.

  $$60 \, k \geq c \, t$$

- [4] On divise les deux membres par $c$, positif lui aussi.
- [1] Résultat :

  $$t \leq \frac{60 \, k}{c}$$

::::

**Conclusion.** Traiter $k$ cartons à la fois multiplie par $k$ le temps alloué à un cycle. La durée $t$ est en secondes quand $c$ est en cartons par minute. Pour $k = 1$, on retrouve $T = 60/c$.

**Source.** [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol, partie « Grandeurs quotient »](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf)

:::

**Ce que cela représente.**

- **Données.** Le client demande 8 cartons par minute ; un préhenseur double prend 2 cartons.
- **Résultat.** $t \leq 60 \times 2 / 8 = 15$ s, au lieu de $60 / 8 = 7{,}5$ s pour un seul carton.
- **Interprétation.** Le robot peut garder sa vitesse : c'est l'outil qui change.

## La marge et la marge relative

La **marge** $m$ dit de combien une mesure $M$ respecte une limite $L$. On la calcule pour qu'elle soit **positive quand l'exigence est tenue** :

| Exigence | Marge |
|---|---|
| « au plus » $L$ | $m = L - M$ |
| « au moins » $L$ | $m = M - L$ |

La **marge relative** $m_r = m / L$ compare la marge à la limite. C'est une définition : elle n'a pas d'unité et s'écrit souvent en pourcentage.

**Ce que cela représente.**

- **Données.** Temps de cycle « au plus 10 s », mesuré à 9,0 s.
- **Résultat.** $m = 10 - 9{,}0 = 1{,}0$ s et $m_r = 1{,}0 / 10 = 0{,}10$, soit 10 %.
- **Interprétation.** Une marge de 10 % permet de comparer des exigences d'unités différentes : secondes, kilogrammes, euros.

## Le taux de couverture des essais

Chaque exigence unitaire doit avoir au moins un essai qui la vérifie. Sur $n$ exigences, si $n_v$ ont un essai prévu, le **taux de couverture** est défini par $\tau = n_v / n$.

Le plan d'essais est complet quand $\tau = 1$, c'est-à-dire 100 %. Une exigence sans essai ne sera jamais vérifiée.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Besoin et bête à cornes<br/>technologie 3e"] --> B["Système, CPRET,<br/>cas d'utilisation"]
    B --> C["Exigences vérifiables<br/>et marges"]
    C --> D["Allocation aux<br/>sous-systèmes"]
    D --> E["Essais placés<br/>sur le cycle en V"]
    C --> F["Cahier des charges<br/>fonctionnel, BUT"]
    E --> G["Cycle en V d'un projet<br/>gestion de projet"]
```

- **Avant.** En 3e, le chapitre sur [l'objet technique et le besoin](../../college/technologie-3eme/01-objet-technique-besoin-bete-a-cornes.md) calculait déjà une cadence. Le [projet technique](../../college/technologie-3eme/10-projet-technique-cdcf-maquettage.md) testait une maquette contre un cahier des charges.
- **Après.** Le [cahier des charges fonctionnel](../../conception-industrielle/fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) ajoute la flexibilité des niveaux. Le [cycle en V d'un projet](../../management-de-projet/fil-1-predictif/cycle-en-v.md) relie chaque essai à son jalon et à son budget.

# Exemple travaillé

**La situation.** Le responsable logistique envoie un message : « Mes opérateurs portent plus de 4 tonnes de cartons par poste ; il faut que ça s'arrête. La ligne sort 6 cartons de 12 kg par minute. » On prépare les premières pages du cahier des charges.

**Étape 1, vérifier le chiffre du client.** Un poste dure 8 heures, soit 480 minutes. La masse portée vaut :

$$6 \times 12 \times 480 = 34\,560 \text{ kg}$$

Le chiffre du message est confirmé, et largement : près de 35 tonnes par poste.

**Étape 2, écrire la mission principale.** « Empiler sur palette les cartons de la ligne, sans port de charge par une personne. » La phrase ne cite ni robot ni convoyeur : c'est encore le besoin.

**Étape 3, situer le système.** Système d'intérêt : la cellule. Sur-système : la ligne de conditionnement. Sous-systèmes : robot, préhenseur, convoyeur, automate, clôture. Système pour faire : l'atelier du fournisseur et son banc d'essai.

**Étape 4, écrire trois exigences unitaires.**

| Repère | Exigence | Essai |
|---|---|---|
| EX-2 | au moins 6 cartons de 12 kg par minute, sur 1 heure sans arrêt | compter les cartons posés |
| EX-3 | charge saisie : au moins 12 kg, sans glissement | peser, puis tenir 10 minutes |
| EX-4 | surface au sol : au plus 6,0 m² | mesurer l'emprise |

**Étape 5, allouer le temps de cycle.** On calcule $T = 60/6 = 10$ s. Le fournisseur annonce 2,5 s de prise, 3,0 s de transfert, 1,5 s de dépose et 2,0 s de retour, soit 9,0 s. La marge vaut 1,0 s, et la marge relative 10 %.

![Les quatre étapes du cycle en barres empilées : 9,0 s au total, sous la limite de 10 s pour 6 cartons par minute ; une deuxième limite, à 7,5 s pour 8 cartons par minute, passe sous le total](img/01-allocation-temps.svg)

**Sur le graphe.**

- **Barre empilée.** Les quatre étapes, dans l'ordre du cycle.
- **Trait vert.** La limite de 10 s : la barre passe dessous, avec 1,0 s de marge.
- **Trait orange.** La limite de 7,5 s, si le client passe à 8 cartons par minute : la barre la dépasse de 1,5 s.
- **Interprétation.** Avec 8 cartons par minute, il faudrait gagner environ 17 % sur chaque étape. Un préhenseur double est une autre voie : il porte la limite à 15 s.

**Étape 6, placer les essais sur le V.** L'essai de tenue du préhenseur vérifie EX-3 : il est en face de la conception. Le comptage sur 1 heure vérifie EX-2 : il est en face de la spécification. Une journée de production avec les opérateurs valide la mission : elle est en face de l'analyse du besoin.

**Conclusion.** Le besoin du client est devenu trois exigences chiffrées, un temps de cycle alloué et un plan d'essais. Chaque exigence a son essai : le taux de couverture vaut 3/3, soit 100 %.

Ce programme fait l'allocation. Changez les durées ou la cadence exigée :

```python run
STEPS = {"prise": 2.5, "transfert": 3.0, "dépose": 1.5, "retour": 2.0}
RATE = 6        # cartons par minute, au moins
PER_CYCLE = 1   # cartons pris à chaque cycle


def fr(value):
    return f"{value:.1f}".replace(".", ",")


limit = 60 * PER_CYCLE / RATE
total = sum(STEPS.values())
margin = limit - total
print("temps alloué :", fr(limit), "s ; cycle :", fr(total), "s")
print("marge :", fr(margin), "s, soit", fr(100 * margin / limit), "%")
print("exigence tenue" if margin >= 0 else "exigence ratée")
```

# Pièges classiques

> **Piège classique** : écrire une solution à la place du besoin.
>
> **Copie fautive.** « Mission principale : installer un robot six axes avec des ventouses. »
>
> **Diagnostic.** La phrase choisit déjà la machine. Une table élévatrice avec un bras d'aide pourrait aussi supprimer le port de charge, pour moins cher.
>
> **Correction.** « Empiler sur palette les cartons de la ligne, sans port de charge par une personne. » Le robot arrive plus tard, comme une réponse possible.

> **Piège n°2** : confondre vérification et validation.
>
> **Copie fautive.** « Le préhenseur a tenu 12 kg pendant 10 minutes : la cellule est validée. »
>
> **Diagnostic.** L'essai contrôle une exigence d'un sous-système. Il ne dit pas si la cellule rend le service attendu, en vraie production, avec les vrais opérateurs.
>
> **Correction.** « EX-3 est vérifiée. » La validation viendra d'une journée de production réelle.

> **Piège n°3** : garder une exigence sans valeur.
>
> **Copie fautive.** « EX-5. La cellule doit être silencieuse. »
>
> **Diagnostic.** Personne ne peut dire si elle est tenue : silencieuse pour qui, à quelle distance, mesurée comment ?
>
> **Correction.** « EX-5. Niveau sonore au plus 75 dB(A) à 1 m de la clôture, en production. » Le décibel pondéré A, noté dB(A), mesure le bruit tel que l'oreille l'entend.

> **Piège n°4** : oublier une étape dans la somme des temps.
>
> **Copie fautive.** « Prise 2,5 s, transfert 3,0 s, dépose 1,5 s : 7,0 s. Le robot tient donc 8 cartons par minute. »
>
> **Diagnostic.** Le robot doit revenir au-dessus du convoyeur avant le carton suivant : le retour à vide dure 2,0 s. Le vrai cycle fait 9,0 s, au-dessus des 7,5 s exigées.
>
> **Correction.** Lister les étapes en suivant le bras, depuis sa position de départ jusqu'à son retour au même endroit.

> **Piège n°5** : croire que les acteurs sont toutes les parties prenantes.
>
> **Copie fautive.** « Parties prenantes : l'opérateur, le technicien et l'automate de la ligne, puisque ce sont les acteurs du diagramme. »
>
> **Diagnostic.** L'acheteur et le responsable sécurité n'agissent pas sur la cellule. Ils sont pourtant concernés : l'un fixe le budget, l'autre peut refuser la mise en service.
>
> **Correction.** Lister d'abord toutes les parties prenantes, puis garder comme acteurs celles qui agissent sur le système.

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 — Le projet de vélo cargo

**Difficulté : 1/5**

Une jeune entreprise conçoit un vélo cargo électrique pour livrer des colis en ville. Ranger chaque élément dans une colonne : système d'intérêt, sous-système, système pour faire, environnement.

1. Le vélo cargo.
2. Le moteur placé dans le moyeu de la roue arrière.
3. Le banc d'essai qui mesure la distance de freinage.
4. Le livreur qui pédale.
5. La batterie.
6. Le logiciel de dessin en trois dimensions du bureau d'études.
7. Les pistes cyclables et la pluie.

**Solution**

| Système d'intérêt | Sous-système | Système pour faire | Environnement |
|---|---|---|---|
| 1, le vélo | 2, le moteur ; 5, la batterie | 3, le banc d'essai ; 6, le logiciel | 4, le livreur ; 7, les pistes et la pluie |

Le banc et le logiciel servent au projet, mais ils ne sont pas livrés avec le vélo. Le livreur agit sur le vélo sans en faire partie.

**À retenir.** On se demande : est-ce livré au client ? Si non, c'est un système pour faire ou l'environnement.

## Exercice 2 — Le processus d'une station de lavage

**Difficulté : 2/5**

Une station lave des bacs plastiques sales venant d'un atelier de découpe. Elle utilise de l'eau chaude, un détergent et de l'électricité. Un opérateur charge les bacs. Elle doit laver 120 bacs par heure, et ses eaux usées doivent passer par un bac de décantation.

1. Remplir le tableau CPRET de la station.
2. Un élève a écrit : « Entrées : bacs sales et eau chaude. Produits : bacs propres et eau sale. » Corriger sa copie.

**Solution**

1. Le tableau :

   | Lettre | Pour la station |
   |---|---|
   | Contraintes | 120 bacs par heure ; eaux usées décantées |
   | Produits | bacs propres |
   | Ressources | eau chaude, détergent, électricité, opérateur |
   | Entrées | bacs sales |
   | Transformation | laver les bacs |

2. L'eau chaude n'est pas transformée en bac propre : c'est une **ressource**, consommée par la station. L'eau sale est un rejet : elle relève des contraintes, à cause de la décantation exigée. Le produit est le seul bac propre.

**À retenir.** L'entrée devient le produit. Ce qui aide sans devenir le produit est une ressource.

## Exercice 3 — Le diagramme d'un casier à colis

**Difficulté : 3/5**

Un magasin installe un casier à colis automatique. Un élève propose ce diagramme des cas d'utilisation.

![Diagramme des cas d'utilisation proposé pour un casier à colis : acteurs client, livreur, technicien et serveur du transporteur ; cas retirer un colis, déposer un colis, scanner un QR code (code-barres carré, lu par une caméra) et assurer la maintenance](img/01-ex-casier.svg)

1. Lister les acteurs. Lequel n'est pas humain ?
2. Un ovale décrit une solution, pas un service. Lequel ? Par quoi le remplacer ?
3. Écrire un scénario de « retirer un colis », en 5 étapes au plus.
4. Le gérant du magasin et la mairie ne sont pas sur le dessin. Sont-ils des parties prenantes ? Pourquoi ne sont-ils pas des acteurs ?

**Solution**

1. Le client, le livreur, le technicien et le serveur du transporteur. Le **serveur** n'est pas humain : c'est un ordinateur qui envoie le code de retrait.
2. « Scanner un QR code » dit comment on s'identifie. Le service est « **s'identifier** » : un code à taper ou une carte pourraient aussi convenir.
3. Le client reçoit un code et le présente au casier. Le casier ouvre la bonne porte. Le client prend son colis, puis ferme la porte. Le casier signale le retrait.
4. Oui : le gérant prête la place et l'électricité, la mairie autorise une installation sur le trottoir. Ils sont concernés, mais ils n'agissent pas sur le casier pendant son usage.

**À retenir.** Un cas d'utilisation commence par un verbe de service. Un objet technique dans l'ovale signale une solution.

## Exercice 4 — Rendre les exigences vérifiables

**Difficulté : 3/5**

Le premier cahier des charges contient trois phrases : « La cellule doit soulever des cartons lourds. Elle doit consommer peu. Elle doit être compacte. » Après discussion, le client donne ses chiffres : 12 kg au moins, 2,5 kW au plus, 6,0 m² au plus.

1. Réécrire les trois exigences, avec grandeur, sens, valeur, conditions et essai.
2. À la réception, on mesure : 15 kg tenus sans glissement, 2,2 kW en production, une emprise de 2,4 m sur 2,6 m. Calculer chaque marge et chaque marge relative.
3. Quelle exigence faut-il traiter en premier ? Proposer une piste.

**Solution**

1. Une écriture possible :
   - **EX-3.** Charge saisie au moins 12 kg, sans glissement pendant 10 minutes ; essai : tenue d'un carton pesé.
   - **EX-8.** Puissance électrique au plus 2,5 kW en production normale ; essai : wattmètre pendant 1 heure.
   - **EX-4.** Surface au sol au plus 6,0 m², clôture comprise ; essai : mesure de l'emprise.

2. Les marges :

   | Exigence | Calcul | Marge | Marge relative |
   |---|---|---|---|
   | EX-3, au moins 12 kg | $15 - 12$ | 3 kg | $3 / 12 = 25$ % |
   | EX-8, au plus 2,5 kW | $2{,}5 - 2{,}2$ | 0,3 kW | $0{,}3 / 2{,}5 = 12$ % |
   | EX-4, au plus 6,0 m² | $6{,}0 - 2{,}4 \times 2{,}6 = 6{,}0 - 6{,}24$ | −0,24 m² | $-0{,}24 / 6{,}0 = -4$ % |

3. **EX-4**, la seule marge négative. Il manque 0,24 m². Rapprocher la clôture de 10 cm sur le grand côté donne $2{,}4 \times 2{,}5 = 6{,}0$ m², marge nulle. Il faut alors vérifier que le bras ne touche plus la clôture.

**À retenir.** La marge relative range des exigences d'unités différentes. Une seule marge négative suffit à refuser la réception.

## Exercice 5 — Placer les essais sur le V

**Difficulté : 4/5**

Le cahier des charges compte 8 exigences :

- **EX-2** cadence, **EX-3** charge, **EX-4** surface, **EX-5** bruit ;
- **EX-6** arrêt du bras en moins de 0,5 s à l'ouverture de la porte ;
- **EX-7** changement de format en moins de 15 minutes ;
- **EX-8** puissance électrique, **EX-9** fonctionnement entre 5 et 35 °C.

Le plan d'essais prévoit :

- **a.** Le préhenseur seul tient 12 kg pendant 10 minutes, sur le banc du fournisseur.
- **b.** On mesure l'emprise au mètre ruban.
- **c.** Cellule en marche, on ouvre la porte et on chronomètre l'arrêt du bras.
- **d.** On compte les cartons posés pendant 1 heure, avec un wattmètre branché.
- **e.** On mesure le bruit au sonomètre, à 1 m de la clôture.
- **f.** La cellule tourne une journée entière avec les opérateurs de l'usine.
- **g.** Le responsable sécurité examine le dossier de conformité avant la mise en service.

1. Pour chaque essai, dire s'il s'agit de vérification, de validation ou de qualification. Donner les exigences vérifiées.
2. Calculer le taux de couverture des 8 exigences.
3. Proposer un essai pour chaque exigence oubliée.

**Solution**

1. Le classement :

   | Essai | Étape | Exigences |
   |---|---|---|
   | a | vérification d'un sous-système | EX-3 |
   | b | vérification | EX-4 |
   | c | vérification, après intégration | EX-6 |
   | d | vérification | EX-2 et EX-8 |
   | e | vérification | EX-5 |
   | f | validation | la mission principale |
   | g | qualification | la mise en service |

2. Six exigences sont couvertes : EX-2, EX-3, EX-4, EX-5, EX-6, EX-8. Le taux vaut $\tau = 6 / 8 = 0{,}75$, soit 75 %.

3. **EX-7** : chronométrer un opérateur qui change de format, avec la notice. **EX-9** : on ne peut pas attendre l'hiver. On demande au fournisseur la preuve d'un essai en salle froide et chaude, ou une analyse de ses composants. Une vérification peut se faire par essai, par analyse ou par démonstration.

**À retenir.** La validation ne remplace aucune vérification : une journée réussie en été ne dit rien du fonctionnement à 5 °C.

## Exercice 6 — Passer à 8 cartons par minute

**Difficulté : 4/5**

Le client veut passer à 8 cartons par minute. Le cycle actuel dure 9,0 s : prise 2,5 s, transfert 3,0 s, dépose 1,5 s, retour 2,0 s. Le robot porte 30 kg au plus, outil compris. Deux propositions arrivent :

- **A.** Un réglage plus rapide du bras : transfert et retour durent 20 % de moins.
- **B.** Un préhenseur double, de 4 kg, qui prend 2 cartons : prise 4,0 s, transfert 3,0 s, dépose 2,5 s, retour 2,0 s.

1. Calculer le temps de cycle alloué pour un carton, puis pour deux cartons.
2. Calculer la durée du cycle et la marge de chaque proposition.
3. Vérifier la charge portée par le robot dans la proposition B.
4. Choisir, puis calculer la cadence obtenue.

**Solution**

1. Pour un carton, $T = 60 / 8 = 7{,}5$ s. Pour deux cartons, $t \leq 60 \times 2 / 8 = 15$ s.

2. **A.** Le transfert passe à $3{,}0 \times 0{,}8 = 2{,}4$ s, le retour à $2{,}0 \times 0{,}8 = 1{,}6$ s. Le cycle dure $2{,}5 + 2{,}4 + 1{,}5 + 1{,}6 = 8{,}0$ s. Marge : $7{,}5 - 8{,}0 = -0{,}5$ s. **B.** Le cycle dure $4{,}0 + 3{,}0 + 2{,}5 + 2{,}0 = 11{,}5$ s. Marge : $15 - 11{,}5 = 3{,}5$ s, soit 23 %.

3. Le robot porte $2 \times 12 + 4 = 28$ kg, pour 30 kg au plus : marge de 2 kg.

4. On choisit **B**, seule proposition aux deux marges positives. La cadence vaut $60 \times 2 / 11{,}5 \approx 10{,}4$ cartons par minute.

**À retenir.** Accélérer chaque étape a une limite. Traiter plusieurs objets par cycle change le calcul.

## Exercice 7 — Combien de cartons par prise ? (exercice pivot : inéquation)

**Difficulté : 5/5**

**Rappel.** Pour [résoudre une inéquation du premier degré](../../college/mathematiques-3eme/06-equations-calcul-litteral.md), on peut ajouter un même nombre aux deux membres. On peut aussi les multiplier par un même nombre positif sans changer le sens de l'inégalité.

Le fournisseur du préhenseur mesure la durée d'un cycle selon le nombre $k$ de cartons pris à la fois : $t(k) = 6{,}5 + 2{,}5 \, k$, en secondes. Les cartons pèsent 12 kg, le préhenseur 4 kg, et le robot porte 30 kg au plus.

1. Calculer $t(1)$ et $t(2)$. Les comparer à l'exercice 6.
2. Montrer que la cadence vaut $c(k) = \dfrac{60 \, k}{6{,}5 + 2{,}5 \, k}$, puis résoudre $c(k) \geq 8$.
3. Traduire la charge du robot par une inéquation en $k$, puis la résoudre.
4. Quelles valeurs de $k$ tiennent les deux exigences ? Calculer la marge relative de cadence.
5. Le client parle de 12 cartons par minute. Ce robot peut-il suivre ? Que proposer ?

**Solution**

1. $t(1) = 6{,}5 + 2{,}5 = 9{,}0$ s et $t(2) = 6{,}5 + 5{,}0 = 11{,}5$ s. Ce sont les cycles de l'exercice 6, avec un et deux cartons.

2. Un cycle de $t(k)$ secondes pose $k$ cartons : en 60 secondes, cela fait $60 \, k / t(k)$ cartons. Comme $6{,}5 + 2{,}5 \, k > 0$, on multiplie par ce nombre :

   $$60 \, k \geq 8 \, (6{,}5 + 2{,}5 \, k) = 52 + 20 \, k$$

   On retire $20 \, k$ aux deux membres : $40 \, k \geq 52$, donc $k \geq 1{,}3$.

3. La charge vaut $12 \, k + 4$. On écrit $12 \, k + 4 \leq 30$, donc $12 \, k \leq 26$ et $k \leq 26/12 \approx 2{,}17$.

4. $k$ est un entier, compris entre 1,3 et 2,17 : seule la valeur $k = 2$ convient. Alors $c(2) = 120 / 11{,}5 \approx 10{,}43$ cartons par minute. La marge relative vaut $(10{,}43 - 8) / 8 \approx 0{,}30$, soit 30 %.

5. On résout $60 \, k \geq 12 \, (6{,}5 + 2{,}5 \, k) = 78 + 30 \, k$, d'où $30 \, k \geq 78$ et $k \geq 2{,}6$. Il faudrait $k = 3$, soit 40 kg portés : le robot ne suit pas. Deux robots avec $k = 2$ donnent environ $2 \times 10{,}43 = 20{,}9$ cartons par minute.

Ce programme parcourt les valeurs de $k$. Changez la cadence exigée ou la charge du robot :

```python run
RATE = 8          # cartons par minute, au moins
PAYLOAD = 30      # kg, au plus, outil compris
BOX, TOOL = 12, 4  # kg


def fr(value):
    return f"{value:.2f}".replace(".", ",")


for k in range(1, 5):
    cycle = 6.5 + 2.5 * k
    rate = 60 * k / cycle
    load = BOX * k + TOOL
    ok = rate >= RATE and load <= PAYLOAD
    print(f"k = {k} : {fr(rate)} cartons/min, {load} kg :",
          "retenu" if ok else "écarté")
```

**À retenir.** Deux exigences donnent deux inéquations. La solution est l'entier qui tient les deux à la fois.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Pour un projet de trottinette, le banc qui teste la tenue des freins est-il un système à faire ou un système pour faire ? Justifiez.
2. Une ligne doit sortir au moins 4 cartons par minute. Quel temps de cycle faut-il allouer au robot ?
3. Réécrivez « La cellule doit être rapide à régler » sous forme d'exigence vérifiable.
4. Une journée de production réelle avec les opérateurs : vérification, validation ou qualification ?
5. Cette question vient de la 3e. Une lampe doit éclairer au moins 8 heures ; on mesure 7,5 heures. Calculez la marge et concluez.

**Solution**

1. **Système pour faire.** Le banc sert à essayer la trottinette, il n'est pas livré au client. À revoir : [Le système à faire et le système pour faire](#le-systeme-a-faire-et-le-systeme-pour-faire).
2. **15 secondes.** $T = 60 / 4 = 15$ s, retour du bras compris. À revoir : [Cadence et temps de cycle](#cadence-et-temps-de-cycle).
3. **Par exemple** : « Changement de format en 15 minutes au plus, par un opérateur formé, avec la notice ; essai chronométré. » À revoir : [Écrire une exigence vérifiable](#ecrire-une-exigence-verifiable).
4. **Validation.** On contrôle que la cellule rend le service attendu, en situation réelle. À revoir : [Le cycle en V](#le-cycle-en-v-descendre-en-exigences-remonter-en-essais).
5. **Marge de −0,5 heure, exigence ratée.** La limite est « au moins » : $7{,}5 - 8 = -0{,}5$. À revoir : [la représentation fonctionnelle](../../college/technologie-3eme/04-representation-fonctionnelle.md), en 3e.

## L'essentiel

- **Système à faire** : ce que le projet livre. **Système pour faire** : ce qui sert à le fabriquer.
- La **frontière** sépare le système de son **environnement** ; chaque **point de vue** apporte ses exigences.
- **CPRET** : les entrées deviennent des produits par la transformation, avec des ressources, sous des contraintes.
- **Besoin initial**, puis **mission principale** sans solution, puis **cas d'utilisation** avec leurs acteurs.
- Une **exigence** porte une grandeur, un sens, une valeur, des conditions et un essai.
- Temps de cycle : $T = 60/c$ ; avec $k$ objets par cycle, $t \leq 60 k / c$.
- Marge positive quand l'exigence est tenue ; marge relative $m / L$.
- **Vérifier** : a-t-on bien fait le système ? **Valider** : a-t-on fait le bon système ?
- Image mentale : le V est un escalier. On descend en précisant les exigences, on remonte en les vérifiant marche par marche.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si un élément est livré | système à faire ou système pour faire | Ce que la notion représente, exercice 1 |
| Décrire ce que fait un système | tableau CPRET | Le processus, exercice 2 |
| Trouver les services rendus | diagramme des cas d'utilisation, verbe de service | Exercice 3 |
| Rendre une exigence contrôlable | grandeur, sens, valeur, conditions, essai | Les formules, exercice 4 |
| Comparer des exigences d'unités différentes | marge relative $m / L$ | Les formules, exercice 4 |
| Savoir si le plan d'essais est complet | taux de couverture $n_v / n$ | Les formules, exercice 5 |
| Transformer une cadence en durée | $T = 60 / c$, puis somme des étapes | Les formules, exemple travaillé |
| Traiter plusieurs objets par cycle | $t \leq 60 k / c$ | Les formules, exercices 6 et 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme d'innovation technologique de première STI2D*, BO spécial n° 1 du 22 janvier 2019](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) : partie « Outils de l'ingénierie système ».
- [Didier Fagnon et Stéphane Gaston, *SysML : les diagrammes*, revue Technologie n° 179, 2012, site des sciences et techniques industrielles (STI) d'éduscol](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/979/979-179-p100.pdf) : diagramme des exigences, relation « verify », diagramme des cas d'utilisation.
- [Ministère de l'Éducation nationale, *Grandeurs et mesures au cycle 4*, Éduscol, partie « Grandeurs quotient »](https://eduscol.education.gouv.fr/sites/default/files/document/ra16mathc4docmaitregrandmesu610527pdf-77661.pdf) : cadence et durée.

## Vidéos et liens

- [La série STI2D présentée par éduscol](https://eduscol.education.fr/document/24925/download)
- [Annuaire des ressources de mathématiques](../../mathematiques/parcours/ressources.md)
