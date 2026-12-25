---
id: Timmy-IND-ACQ-QMOY-001
titre: Qualifier un moyen de production
niveau: expert
classe: BAC+4
filiere: [ingénieur]
tags: [ingenieur, qualification, capabilite, reception, essais, qualite]
metiers: [Acquisition de moyens industriels, Qualité, Méthodes, Réglage machine, Chef de projet]
ordre: 17
resume: Une machine qui fait dix belles pièces devant le client n'a encore rien prouvé. Le cours apprend à écrire les critères avant les essais, à qualifier l'installation, puis les limites de réglage, puis la vraie production, à compter combien de pièces il faut pour conclure, et à savoir quand recommencer.
---

> **Fil rouge 3 (acquisition et intégration d'un moyen neuf)** · **Référentiel : guide international SG3/N99-10 sur la validation des procédés (2004) et annexe 15 du guide européen des bonnes pratiques de fabrication (2015), deux textes publics écrits pour la santé et utiles partout** · **Vient de** : [AMDEC du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md), [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md) · **Sert à** : [Maintenir un moyen neuf](maintenance-moyen-neuf.md), [Calculer la capacité d'une ligne](calculer-capacite-ligne.md)
>
> **Programme officiel** · Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · cours d'ouverture, proposé en complément du parcours : statistiques appliquées à la mise en service d'un moyen

**À la fin de ce cours, vous saurez :**

- ranger un essai dans la bonne étape de qualification (exercice 1) ;
- calculer et lire une capabilité de machine, puis de production (exercices 2 et 4) ;
- trouver une fenêtre de réglage et relire un rapport (exercices 3 et 5) ;
- séparer l'erreur du calibre de celle de la machine (exercice 6) ;
- dire combien de pièces il faut pour conclure (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** Les seuils de capabilité cités ici, 1,33 et 1,67, sont des usages. Ils changent d'un client à l'autre. Seul le contrat fait foi.

# Ce que la méthode représente

## Le four à pizza de l'association

L'association achète un four pour sa fête. Avant le grand soir, trois personnes posent trois questions :

1. « Est-il bien installé ? » Prise adaptée, sol stable, notice à portée de main.
2. « Fait-il ce qu'on lui demande ? » On règle 300 °C, on mesure. On ouvre la porte dix fois, on mesure encore.
3. « Tiendra-t-il samedi ? » Quarante pizzas, quatre bénévoles différents, la vraie pâte, la vraie salle.

Une seule pizza réussie le mardi ne répond à aucune des trois. **Qualifier** un moyen, c'est répondre aux trois questions, dans l'ordre, avec des preuves écrites.

![Trois marches : bien installé, avec prise, niveau et notice ; bien réglé, avec 300 degrés mesurés et porte ouverte ; prêt pour samedi, avec 40 pizzas et 4 bénévoles](img/qmo-four.svg)

**Sur le schéma.**

- **Marche 1.** On regarde et l'on vérifie, four froid.
- **Marche 2.** On pousse les réglages jusqu'aux limites.
- **Marche 3.** On travaille comme un vrai samedi.
- **Interprétation.** On ne saute pas de marche. Une pizza brûlée samedi peut venir d'une rallonge trop fine, vue dès la première.

::: facile
On vérifie d'abord l'installation.
On vérifie ensuite les réglages.
On essaie enfin avec le vrai travail.
On garde les résultats par écrit.
:::

## Recevoir et qualifier

La **réception** est un acte du contrat : le client accepte la machine, le paiement et la garantie suivent. La **qualification** est une preuve technique : ce moyen, avec ces réglages et ces personnes, fait des pièces bonnes et continuera.

Les deux partagent des essais. Une machine peut être reçue le vendredi et n'être qualifiée que trois semaines plus tard, quand la production aura parlé.

::: facile
La réception dit : la machine est à nous.
La qualification dit : la machine fait de bonnes pièces.
On a besoin des 2 réponses.
:::

## Quand la qualification aide, quand elle pèse

| Situation | Qualifier… | Quoi faire |
|---|---|---|
| Défaut invisible après coup : soudure, collage, traitement thermique | **est indispensable** | les trois étapes, complètes |
| Pièce mesurée à 100 % en ligne | **aide un peu** : le contrôle protège déjà | alléger la dernière étape |
| Machine déplacée dans l'atelier | **aide**, en partie | refaire ce que le déplacement a touché |
| Prototype unique | **pèse** pour rien | contrôler la pièce |

::: facile
Certains défauts sont cachés dans la pièce.
Il faut alors prouver que la machine travaille bien.
Si l'on mesure chaque pièce, on allège les essais.
:::

> **À retenir** : installer, régler, produire. On écrit le critère avant l'essai, jamais après avoir vu le résultat.

# Les règles et les outils

## Règle 1 : écrire le critère avant l'essai

Cette règle évite le seuil qui descend doucement jusqu'au résultat obtenu.

Le **plan de qualification** tient sur quelques pages, signées avant le premier essai :

| Rubrique | Exemple |
|---|---|
| Ce que l'on qualifie | la machine, le programme V3, l'outil T12, la pièce 4711 |
| Ce que l'on mesure | l'alésage, 5 pièces par heure |
| Avec quoi | la machine à mesurer du contrôle |
| Critère | indice d'au moins 1,33 |
| Nombre de pièces | 125, réparties sur 5 jours |
| Si le critère manque | arrêt, cause, correction, nouvel essai complet |
| Qui signe | production, qualité, maintenance |

La ligne que l'on oublie est l'avant-dernière. On décide à froid ce que l'on fera d'un échec.

## Règle 2 : suivre les étapes dans l'ordre

Cette règle évite de chercher dans les statistiques un tuyau branché à l'envers.

| Étape | Nom anglais | Question | Preuve |
|---|---|---|---|
| **QC**, conception | DQ | le projet répond-il au besoin ? | revue du dossier, avant l'achat |
| **QI**, installation | IQ | est-ce posé et raccordé comme prévu ? | relevés, étalonnages, notices, pièces de rechange |
| **QO**, opérationnelle | OQ | jusqu'où les réglages marchent-ils ? | essais aux limites |
| **QP**, performances | PQ | cela tient-il en vraie production ? | plusieurs jours, équipes et lots |

Un essai fait en usine, chez le fournisseur, peut compter pour l'étape suivante. Il faut montrer que le transport et le montage n'y ont rien changé.

![Quatre étapes de qualification reliées par des flèches : conception, installation, opérationnelle, performances ; une flèche de retour part de chaque échec vers l'étape qui en contient la cause](img/qmo-etapes.svg)

**Sur le schéma.**

- **Flèches bleues.** On avance quand le critère est tenu.
- **Flèche rouge.** Après un échec, on revient à l'étape où se trouve la cause.
- **Interprétation.** Un échec en production peut venir de l'installation. On corrige là, puis on refait ce qui en dépend.

## Règle 3 : qualifier d'abord l'instrument

Cette règle évite d'accuser la machine des erreurs du calibre.

La dispersion que l'on observe mélange deux choses, la pièce et la mesure. Les variances s'additionnent, si les deux sont indépendantes :

$$s_{\text{obs}}^2 = s_{\text{pièce}}^2 + s_{\text{mesure}}^2$$

- $s_{\text{obs}}$ : l'écart type des valeurs lues ;
- $s_{\text{pièce}}$ : l'écart type vrai des pièces ;
- $s_{\text{mesure}}$ : l'écart type de l'instrument, trouvé par une étude de répétabilité et de reproductibilité.

Le cours [Décision de conformité et capabilité de mesure](../../mathematiques/fil-7-dimensionnel/decision-conformite-capabilite-mesure.md) montre comment faire cette étude.

## Règle 4 : chercher les limites, puis s'en éloigner

Cette règle évite le réglage qui marche, posé à un degré du gouffre.

En QO, on ne fait pas la plus belle pièce. On cherche où cela cesse de marcher :

1. **Choisir** les deux ou trois réglages qui comptent : température, effort, vitesse.
2. **Essayer** les valeurs basses et hautes, y compris ensemble. C'est le **pire cas**.
3. **Tracer** la zone où toutes les pièces sont bonnes : la fenêtre de réglage.
4. **Se placer** au milieu, et fixer des alarmes avant les bords.

On ajoute les perturbations de la vraie vie : démarrage à froid, coupure d'air, bobine presque vide.

## Règle 5 : mesurer la machine seule

Cette règle évite de reprocher à la machine ce qui vient de la matière ou des équipes.

On fabrique environ 50 pièces **à la suite**, avec le même lot, le même outil et le même opérateur. On ne touche à aucun réglage. On calcule ensuite :

$$C_m = \frac{IT}{6\,s}$$

$$C_{mk} = \frac{\min(T_s - m \; ; \; m - T_i)}{3\,s}$$

- $IT$ : la largeur de la tolérance, égale à $T_s - T_i$ ;
- $T_s$ et $T_i$ : les limites haute et basse ;
- $m$ et $s$ : la moyenne et l'écart type des pièces.

Le premier indice parle de **dispersion**, le second ajoute le **centrage**. Si $C_m$ est bon et $C_{mk}$ mauvais, on règle. Si $C_m$ est mauvais, régler ne servira à rien.

Avant de calculer, on trace les 50 valeurs dans l'ordre. Une pente ou une marche se voit à l'œil, pas dans un indice.

## Règle 6 : mesurer la vraie production

Cette règle évite la machine parfaite tant que personne ne s'en sert.

En QP, on laisse vivre : plusieurs équipes, plusieurs lots de matière, des changements d'outil, un lundi matin. On prélève quelques pièces régulièrement, au moins 100 en tout. Les formules sont les mêmes, avec d'autres noms : $P_p$ et $P_{pk}$.

L'écart type grandit presque toujours. L'usage demande donc souvent 1,67 à la machine seule et 1,33 à la production.

| Ce que l'on compare | Ce que cela dit |
|---|---|
| $C_m$ et $P_p$ proches | la machine fait l'essentiel de la dispersion |
| $P_p$ très inférieur à $C_m$ | quelque chose bouge dans le temps : température, lots, réglages |
| $P_{pk}$ inférieur à $P_p$ | la production est décentrée |

Le cours [Maîtrise statistique des procédés](../../mathematiques/fil-4-statistiques/msp-capabilite.md) explique ces indices et les cartes de contrôle qui prennent la suite.

## Règle 7 : compter ce que l'essai peut prouver

Cette règle évite de conclure « zéro défaut » après dix pièces.

::: demonstration Ce que prouvent n pièces sans défaut

**Données.** Un moyen fabrique une proportion $p$ de pièces mauvaises. On prélève $n$ pièces, indépendantes les unes des autres.

**On cherche.** La probabilité $P_0$ de n'en voir aucune mauvaise.

**Raisonnement.** Démonstration directe. Une pièce est bonne avec la probabilité $1 - p$.

Les pièces sont indépendantes. La probabilité que les deux premières soient bonnes est donc le produit $(1 - p)(1 - p)$. Chaque pièce de plus multiplie encore par $1 - p$. Après $n$ pièces :

$$P_0 = (1 - p)^n$$

**Conclusion.** La probabilité de ne rien voir vaut $(1 - p)^n$, un nombre sans unité. Avec 2 % de défauts et 10 pièces, elle vaut $0{,}98^{10} \approx 0{,}82$ : l'essai passe huit fois sur dix.

**Source.** [STAT 414, loi binomiale (Pennsylvania State University, en anglais)](https://online.stat.psu.edu/stat414/lesson/10/10.1)

:::

Pour être sûr à 95 % que la proportion ne dépasse pas $p$, on demande $P_0 \leq 0{,}05$. Il faut alors :

$$n \geq \frac{\ln 0{,}05}{\ln(1 - p)}$$

Cela donne à peu près $3/p$ pièces, toutes bonnes. Pour 1 %, il en faut 299.

Un indice calculé sur peu de pièces est flou, lui aussi. Avec 50 pièces, un $C_m$ mesuré de 1,67 garantit seulement 1,39, à 95 % de confiance.

## Règle 8 : traiter les écarts au grand jour

Cette règle évite la pièce mauvaise « oubliée » dans le rapport.

- **Noter tout de suite.** Heure, pièce, réglages, ce que l'on a vu.
- **Chercher la cause** avant de relancer. « Erreur de l'opérateur » est rarement une cause complète.
- **Corriger, puis refaire** l'essai entier, et tout ce que la correction a touché.
- **Garder les deux résultats.** L'échec, la cause et le nouvel essai racontent une machine que l'on connaît.

On peut passer à l'étape suivante avec un écart ouvert, s'il est sans effet sur elle. On l'écrit, on nomme un responsable et une date.

## Règle 9 : figer, surveiller, recommencer

Cette règle évite la machine qualifiée une fois, puis modifiée vingt fois.

La qualification vaut pour une configuration : machine, programme, outil, matière, réglages. On la fige dans le rapport. Ensuite :

| Ce qui change | Ce que l'on refait |
|---|---|
| fusible, voyant | rien ; on note |
| capteur ou régulateur du même modèle | étalonnage, et une vérification courte |
| réglage hors de la fenêtre | QO et QP |
| nouveau programme ou nouvel outil | QO en partie, capabilité, QP allégée |
| déplacement de la machine | QI, capabilité, QP allégée |
| nouvelle pièce ou nouvelle matière | QO et QP |

Même sans changement, on regarde à date fixe si le moyen a dérivé. Dix petites modifications valent parfois une grande.

## Tableau des symboles et des termes

| Terme ou symbole | Signification | Exemple |
|---|---|---|
| QC, QI, QO, QP | qualification de conception, d'installation, opérationnelle, des performances | quatre étapes |
| $IT$ | intervalle de tolérance | 21 µm |
| $m$, $s$ | moyenne et écart type | 10,5 µm et 2 µm |
| $C_m$, $C_{mk}$ | capabilité de la machine seule, sans puis avec centrage | 1,75 |
| $P_p$, $P_{pk}$ | performance en production, sans puis avec centrage | 1,58 |
| $p$ | proportion de pièces mauvaises | 1 % |
| $P_0$ | probabilité de ne voir aucun défaut | 0,05 |
| Pire cas | réglages poussés ensemble vers la limite | froid et rapide |
| Fenêtre | zone de réglage où tout est bon | 170 à 190 °C |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Critères écrits<br/>au contrat"] --> B["Installation"]
    B --> C["Limites de<br/>réglage"]
    C --> D["Machine<br/>seule"]
    D --> E["Vraie<br/>production"]
    E --> F["Surveillance"]
    F -->|changement| B
```

Le cours [AMDEC du moyen neuf, chantier et réception](amdec-moyen-neuf-chantier-reception.md) mène la machine jusqu'à la signature. Celui-ci prouve qu'elle produit bien, puis passe la main à la maintenance.

Les critères se négocient bien avant. Un indice ajouté le jour des essais n'engage personne : il se place dans la [consultation](exigences-consultation-fournisseurs.md).

# Exemple travaillé

AeroRive qualifie un centre d'usinage. La cote critique est un alésage de 30 mm, avec une tolérance de 0 à +21 µm. Le contrat demande 1,67 à la machine seule, puis 1,33 en production. Les valeurs sont inventées. On note seulement l'écart à 30 mm, en µm.

**Étape 1, l'installation.** Niveau, air, lubrifiant, étalonnage des axes. Un filtre d'air manque : il est monté le jour même, et l'écart est fermé.

**Étape 2, l'instrument.** L'écart type de mesure vaut 0,4 µm. C'est peu devant les 2 µm attendus.

**Étape 3, les limites.** On usine à vitesse basse et haute, broche froide et chaude. Broche froide, les premières pièces sortent plus petites de 4 µm. On le note. Personne ne le relie encore à la suite.

**Étape 4, la machine seule.** Cinquante pièces à la suite, broche chaude : $m = 12{,}5$ µm et $s = 2{,}0$ µm.

$$C_m = \frac{21}{6 \times 2{,}0} = 1{,}75$$

$$C_{mk} = \frac{21 - 12{,}5}{3 \times 2{,}0} \approx 1{,}42$$

La dispersion convient, le centrage non. On corrige la jauge d'outil de 2 µm et l'on refait 50 pièces : $m = 10{,}5$ µm, donc $C_{mk} = 1{,}75$.

![Deux courbes en cloche dans une tolérance de 0 à 21 µm : la première, centrée sur 12,5 µm, passe trop près de la limite haute ; la seconde, centrée sur 10,5 µm, est au milieu](img/qmo-cloches.svg)

**Sur le graphe.**

- **Traits rouges.** Les limites de la tolérance.
- **Courbe orange.** Avant réglage, elle penche vers la droite.
- **Courbe verte.** Après réglage : même largeur, bonne place.
- **Interprétation.** Un réglage déplace la cloche. Il ne la rend pas plus étroite.

**Étape 5, la production.** Cinq jours, trois équipes, 125 pièces : $m = 10{,}8$ µm et $s = 2{,}7$ µm.

$$P_{pk} = \frac{21 - 10{,}8}{3 \times 2{,}7} \approx 1{,}26$$

Il manque 0,07. L'équipe pourrait discuter le seuil. Elle trace plutôt les valeurs dans l'ordre : chaque matin, les huit premières pièces sont petites. C'est la broche froide de l'étape 3.

**Étape 6, corriger et refaire.** Le programme ajoute 15 min de préchauffage automatique. Nouvel essai de cinq jours : $m = 10{,}6$ µm, $s = 2{,}2$ µm.

$$P_{pk} = \frac{21 - 10{,}6}{3 \times 2{,}2} \approx 1{,}58$$

Le critère est tenu. Le rapport garde les deux essais, la cause et le numéro du nouveau programme.

**Ce que cela représente.**

- **Données.** Deux essais de 125 pièces, avant et après le préchauffage.
- **Résultat.** On passe de $P_{pk} \approx 1{,}26$ à $P_{pk} \approx 1{,}58$.
- **Interprétation.** Quinze minutes de chauffe valent mieux qu'une machine plus précise. L'indice a signalé un problème, le tracé dans l'ordre a montré lequel.

Ce programme calcule ce que l'on peut vraiment affirmer, selon le nombre de pièces :

```python run
from math import ceil, log, sqrt

Z95 = 1.645  # borne basse, à 95 % de confiance


def proven_index(measured, parts):
    """Plus petite capabilité compatible avec la mesure."""
    freedom = parts - 1
    step = 2 / (9 * freedom)
    chi_square = freedom * (1 - step - Z95 * sqrt(step)) ** 3
    return measured * sqrt(chi_square / freedom)


def parts_without_defect(proportion):
    """Pièces bonnes à la suite pour conclure à 95 %."""
    return ceil(log(0.05) / log(1 - proportion))


for parts in (10, 30, 50, 125, 300):
    value = f"{proven_index(1.67, parts):.2f}".replace(".", ",")
    print(f"{parts} pièces, indice mesuré 1,67 : au moins {value}")
for proportion in (0.05, 0.01, 0.001):
    count = f"{parts_without_defect(proportion):,}".replace(",", " ")
    shown = f"{proportion * 100:g}".replace(".", ",")
    print(f"au plus {shown} % de défauts : {count} pièces bonnes")
```

# Pièges classiques

> **Piège classique** : choisir le critère après l'essai.
>
> **Copie fautive.** « On obtient 1,26. Pour cette cote, 1,25 suffira. »
>
> **Diagnostic.** Le seuil suit le résultat. L'essai ne peut plus échouer, donc il ne prouve rien.
>
> **Correction.** Le critère est signé avant. S'il était mal choisi, on le révise avec le client, puis on refait l'essai.

> **Piège n°2** : montrer les dix plus belles pièces.
>
> **Copie fautive.** « Dix pièces, dix bonnes : la machine est qualifiée. »
>
> **Diagnostic.** Avec 10 % de défauts, on verrait dix bonnes pièces une fois sur trois.
>
> **Correction.** On prélève selon le plan, et l'on mesure au lieu de compter bon ou mauvais.

> **Piège n°3** : confondre dispersion et centrage.
>
> **Copie fautive.** « $C_{mk}$ est faible : il faut une machine plus précise. »
>
> **Diagnostic.** Si $C_m$ est bon, la machine est assez précise. Elle vise à côté.
>
> **Correction.** On règle la moyenne, puis on refait les pièces.

> **Piège n°4** : essayer seulement au réglage nominal.
>
> **Copie fautive.** « À 180 °C, tout est parfait. »
>
> **Diagnostic.** Personne ne sait ce qui se passe à 172 °C, un matin d'hiver.
>
> **Correction.** On essaie les limites, ensemble, avant de fixer le milieu.

> **Piège n°5** : croire la qualification définitive.
>
> **Copie fautive.** « Elle a été qualifiée il y a six ans. »
>
> **Diagnostic.** Depuis, on a changé la broche, le programme et la nuance de matière.
>
> **Correction.** Chaque changement passe par le tableau de la règle 9.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Dans quelle étape ?

**Difficulté : 1/5**

Ranger chaque essai : QC, QI, QO ou QP.

- **a.** Vérifier que la pression d'air au raccordement vaut 6 bar.
- **b.** Souder au courant le plus faible permis, avec la tôle la plus épaisse.
- **c.** Relire les plans du fournisseur avant de signer la commande.
- **d.** Produire trois jours, avec deux équipes et trois lots de tôle.
- **e.** Ranger la notice et la liste des pièces de rechange.

**Solution**

| Essai | Étape | Indice |
|---|---|---|
| a | QI | on compare à ce qui était prévu |
| b | QO | on pousse vers le pire cas |
| c | QC | rien n'est encore construit |
| d | QP | conditions réelles, sur la durée |
| e | QI | documents livrés avec l'installation |

**À retenir.** QI : est-ce posé ? QO : jusqu'où ? QP : est-ce que cela dure ?

## Exercice 2 — Régler ou remplacer ?

**Difficulté : 2/5**

Une cote vaut 50 ± 0,10 mm. Cinquante pièces à la suite donnent $m = 50{,}02$ mm et $s = 0{,}02$ mm.

1. Calculer $C_m$ et $C_{mk}$.
2. Le contrat demande 1,67 pour $C_{mk}$. Que faire ?
3. Une seconde machine donne $m = 50{,}00$ et $s = 0{,}03$. Même question.

**Solution**

1. $C_m = 0{,}20/(6 \times 0{,}02) \approx 1{,}67$. La limite la plus proche est 50,10 : $C_{mk} = 0{,}08/(3 \times 0{,}02) \approx 1{,}33$.

2. La dispersion convient tout juste. On recentre de 0,02 mm, puis on refait 50 pièces. On atteindra 1,67 au mieux.

3. $C_m = 0{,}20/0{,}18 \approx 1{,}11$, et $C_{mk}$ est identique, puisque la moyenne est au milieu. Aucun réglage n'aidera. Il faut réduire la dispersion : outil, bridage, broche. Sinon, on revoit la tolérance avec le bureau d'études.

## Exercice 3 — Trouver la fenêtre

**Difficulté : 3/5**

Une machine soude des sachets. Il faut au moins 30 N pour ouvrir la soudure. Le film brûle s'il est trop chauffé. On soude 20 sachets par réglage et l'on note le plus faible.

| Température | 150 °C | 160 °C | 170 °C | 180 °C | 190 °C | 200 °C |
|---|---|---|---|---|---|---|
| Effort le plus faible | 24 N | 31 N | 38 N | 42 N | 41 N | 36 N |
| Aspect | bon | bon | bon | bon | bon | brûlé |

1. Quels réglages donnent des sachets bons ?
2. La température réelle varie de ± 4 °C autour de la consigne. Peut-on régler 160 °C ?
3. Proposer une consigne et deux alarmes.
4. L'essai a été fait à cadence lente. Que manque-t-il ?

**Solution**

1. De 160 à 190 °C. À 150, l'effort est trop faible ; à 200, le film brûle.

2. Non. À 156 °C, l'effort peut passer sous 30 N : entre 150 et 160 °C, il augmente d'environ 0,7 N par degré, soit près de 28 N à 156 °C.

3. Consigne de **180 °C**, là où la courbe est plate. Alarmes à 170 et 190 °C : les deux valeurs ont été essayées et sont bonnes.

![Exercice 3 : effort le plus faible selon la température ; la courbe passe au-dessus de 30 N à partir de 160 °C, culmine à 180 °C ; la bande verte de 170 à 190 °C est la fenêtre retenue](img/qmo-fenetre.svg)

**Sur le graphe.**

- **Trait rouge.** L'effort minimal exigé.
- **Bande verte.** La fenêtre retenue, avec la consigne au milieu.
- **Interprétation.** Au sommet, quelques degrés changent peu le résultat. À 160 °C, ils décident de tout.

4. La cadence haute. Le film reste alors moins longtemps sous la mâchoire. Le pire cas est « froid **et** rapide » : 170 °C, à la cadence maximale.

## Exercice 4 — La machine et les équipes

**Difficulté : 3/5**

Une cote a une tolérance de 40 µm, et la production est centrée. La machine seule a un écart type de 3 µm. D'une équipe à l'autre, le réglage varie avec un écart type de 4 µm.

1. Calculer l'écart type total, sachant que les variances s'additionnent.
2. Calculer $C_m$, puis $P_p$.
3. On hésite entre deux améliorations : une machine deux fois plus précise, ou un réglage deux fois plus régulier. Laquelle choisir ?

**Solution**

1. $s = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$ µm.

2. $C_m = 40/18 \approx 2{,}22$ et $P_p = 40/30 \approx 1{,}33$. La machine est excellente, la production tout juste acceptable.

3. On compare :

   - machine à 1,5 µm : $s = \sqrt{2{,}25 + 16} \approx 4{,}27$, donc $P_p \approx 1{,}56$ ;
   - réglage à 2 µm : $s = \sqrt{9 + 4} \approx 3{,}61$, donc $P_p \approx 1{,}85$.

   Le réglage l'emporte, et coûte souvent une cale étalon et une fiche.

**À retenir.** Les carrés s'additionnent. On attaque d'abord le plus grand.

## Exercice 5 — Un rapport à relire

**Difficulté : 3/5**

> **Rapport de qualification.** Essais réalisés le 12 par le fournisseur, avec sa matière. Trente pièces, dont deux écartées car le régleur s'était trompé. Indice obtenu : 1,41 ; critère retenu : 1,40. Réglages : ceux du jour. Le calibre sera étalonné le mois prochain. Machine qualifiée sans limite de durée.

1. Relever cinq défauts.
2. Que demander avant d'accepter une nouvelle version ?

**Solution**

1. La matière n'est pas celle de la production. Deux pièces mauvaises ont disparu du calcul. Le critère semble choisi après le résultat. Les réglages ne sont pas écrits. Le calibre n'est pas étalonné. La durée est illimitée. Cinq suffisent.

2. Un plan signé avant l'essai, un calibre étalonné, notre matière et nos opérateurs. Les 30 valeurs dans l'ordre, les deux écarts expliqués, et les réglages en chiffres. Avec 30 pièces, un indice de 1,41 ne garantit d'ailleurs que 1,10 environ.

## Exercice 6 — La machine ou le calibre ?

**Difficulté : 4/5**

Une tolérance vaut 0,08 mm. Sur 50 pièces centrées, on lit un écart type de 0,012 mm. L'instrument a un écart type de 0,008 mm.

1. Calculer le $C_m$ apparent.
2. Calculer l'écart type vrai des pièces, puis le vrai $C_m$.
3. Quelle part de la variance vient de l'instrument ?
4. On prend un instrument de 0,002 mm. Quel indice lira-t-on ?
5. Le contrat demande 1,33. Le fournisseur propose de garder le calibre et de corriger par le calcul. Accepter ?

**Solution**

1. $C_m = 0{,}08/(6 \times 0{,}012) \approx 1{,}11$ : refusé en apparence.

2. $s_{\text{pièce}} = \sqrt{0{,}012^2 - 0{,}008^2} = \sqrt{0{,}000080} \approx 0{,}0089$ mm. On trouve $C_m \approx 1{,}49$.

3. $0{,}008^2/0{,}012^2 = 64/144 \approx 44$ %.

4. On lit $\sqrt{0{,}000080 + 0{,}000004} \approx 0{,}0092$ mm, donc $C_m \approx 1{,}45$.

5. Non, pas comme preuve finale. Le calcul suppose un calibre bien connu et des erreurs indépendantes. Surtout, ce calibre servira tous les jours : il refusera de bonnes pièces et en acceptera de mauvaises. On change l'instrument, puis on refait l'essai.

## Exercice 7 — Combien de pièces sans défaut ? (exercice pivot : les probabilités)

**Difficulté : 5/5**

Un client accepte un moyen si 50 pièces à la suite sont bonnes.

**Rappel.** Pour résoudre $a^n = b$, on prend le logarithme : $n = \ln b/\ln a$. Voir le cours [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md).

1. Un moyen fait 2 % de défauts. Quelle est la probabilité qu'il soit accepté ?
2. Et avec 0,2 % de défauts ? L'essai sépare-t-il bien les deux moyens ?
3. Combien de pièces bonnes faut-il pour garantir au plus 1 % de défauts, à 95 % de confiance ?
4. Et pour 100 défauts par million ?
5. Quelle autre voie proposer ?

**Solution**

1. $0{,}98^{50} \approx 0{,}364$. Il passe plus d'une fois sur trois.

2. $0{,}998^{50} \approx 0{,}905$. Le bon moyen passe neuf fois sur dix, le mauvais une fois sur trois. Un seul essai réussi ne permet donc pas de les distinguer.

3. $n = \ln 0{,}05/\ln 0{,}99 \approx 298{,}1$, donc **299 pièces**.

4. $n = \ln 0{,}05/\ln 0{,}9999 \approx 29\,956$ pièces. Presque personne ne peut se l'offrir.

5. **Mesurer** au lieu de compter. Une cote mesurée dit à quelle distance on est de la limite. Cent pièces mesurées, une production stable et une forme en cloche permettent d'estimer des défauts que l'on n'a jamais vus.

![Exercice 7 : probabilité de ne voir aucun défaut selon le nombre de pièces, pour 2 % et 1 % de défauts ; les courbes descendent et croisent la ligne de 5 % à 149 et 299 pièces](img/qmo-ex-zero.svg)

**Sur le graphe.**

- **Courbe orange.** Un moyen à 2 % de défauts.
- **Courbe bleue.** Un moyen à 1 %.
- **Trait rouge.** Le risque de 5 % que l'on accepte.
- **Interprétation.** À 50 pièces, les deux courbes sont encore hautes. L'essai laisse passer beaucoup de mauvais moyens.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Yanis affirme : « $C_m$ = 2 et $C_{mk}$ = 0,9 : la machine n'est pas assez précise. » Vrai ou faux ? Justifiez.
2. Dans quelle étape essaie-t-on les réglages les plus défavorables ?
3. Combien de pièces bonnes pour garantir au plus 3 % de défauts, à peu près ?
4. On déplace la machine de 20 m. Que refaire ?
5. Cette question vient du cours sur les commandes de sécurité. Pourquoi provoquer des pannes à la réception ?

**Solution**

1. **Faux.** Sa dispersion est très bonne. Elle est mal centrée, on la règle. À revoir : [Règle 5](#regle-5-mesurer-la-machine-seule).
2. **En QO**, la qualification opérationnelle. À revoir : [Règle 4](#regle-4-chercher-les-limites-puis-s-en-eloigner).
3. **Environ 100** : $3/0{,}03 = 100$. À revoir : [Règle 7](#regle-7-compter-ce-que-l-essai-peut-prouver).
4. **L'installation, la capabilité et une production allégée.** À revoir : [Règle 9](#regle-9-figer-surveiller-recommencer).
5. **Un essai sur une machine saine ne montre pas ce qu'elle fait en panne.** À revoir : [Fiabilité des commandes de sécurité](fiabilite-commandes-securite.md).

## L'essentiel

- Installer, régler, produire : trois preuves, dans l'ordre.
- Le critère est signé avant l'essai.
- L'instrument passe en premier.
- La machine seule, sur 50 pièces à la suite :
  - $\boldsymbol{C_m = \dfrac{IT}{6\,s}}$
- Dispersion bonne et centrage mauvais : on règle.
- La production réelle ajoute les équipes, les lots et les matins froids.
- Zéro défaut sur $n$ pièces garantit à peu près :
  - $\boldsymbol{p \leq \dfrac{3}{n}}$
- Un écart se note, se comprend, puis l'essai se refait en entier.
- Un changement peut défaire la preuve.
- Image mentale : le four de l'association. Bien branché, bien réglé, puis quarante pizzas un vrai samedi.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Préparer | plan signé, critère, nombre de pièces | Règle 1 |
| Ordonner | conception, installation, limites, production | Règle 2 |
| Vérifier le calibre | variances qui s'additionnent | Règle 3 |
| Fixer les réglages | limites, pire cas, milieu de la fenêtre | Règle 4 |
| Juger la machine | 50 pièces à la suite, dispersion et centrage | Règle 5 |
| Juger la production | plusieurs jours, équipes et lots | Règle 6 |
| Savoir ce qui est prouvé | environ 3 ÷ nombre de pièces | Règle 7 |
| Traiter un échec | noter, comprendre, corriger, refaire | Règle 8 |
| Après un changement | tableau de ce que l'on refait | Règle 9 |

# Ressources et liens

## Sources du cours

- [Quality Management Systems, Process Validation Guidance, SG3/N99-10, édition 2 (Global Harmonization Task Force, 2004, en anglais)](https://gmp-compliance.org/files/guidemgr/ghtf-sg3-n99-10-2004-qms-process-guidance-04010.pdf) : les étapes, le pire cas, les raisons de recommencer.
- [Annex 15, Qualification and Validation (Commission européenne, 2015, en anglais)](https://health.ec.europa.eu/system/files/2016-11/2015-10_annex15_0.pdf) : contenu de chaque étape, écarts et requalification.
- [Process Capability, NIST/SEMATECH e-Handbook of Statistical Methods (en anglais)](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) : indices, taille d'échantillon et bornes de confiance.
- [STAT 414, loi binomiale (Pennsylvania State University, en anglais)](https://online.stat.psu.edu/stat414/lesson/10/10.1) : probabilité d'observer un nombre donné de défauts.

## Vidéos et liens

- [Vidéos : qualification QI, QO, QP (YouTube)](https://www.youtube.com/results?search_query=qualification+QI+QO+QP+%C3%A9quipement)
- [Vidéos : capabilité machine Cm et Cmk (YouTube)](https://www.youtube.com/results?search_query=capabilit%C3%A9+machine+Cm+Cmk)
- [Maîtrise statistique des procédés](../../mathematiques/fil-4-statistiques/msp-capabilite.md) : capabilité et cartes de contrôle.
- [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : ce qu'un échantillon permet d'affirmer.
