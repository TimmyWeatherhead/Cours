---
id: Timmy-MGT-PRE-SGAT-001
titre: Stage-Gate : décider go, kill ou recycle aux portes du développement produit
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, stage-gate, innovation, portefeuille]
ordre: 5
resume: Stage-Gate découpe le développement d'un produit en étapes de travail séparées par des portes de décision. Le cours apprend à fixer des critères chiffrés, à mesurer ce que le filtre laisse passer et à choisir entre continuer, compléter le dossier ou arrêter.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Vient de** : [Cycle en V](cycle-en-v.md), [PRINCE2](prince2.md) · **Sert à** : [Portefeuille de projets](../fil-4-pilotage/portefeuille.md), [Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » ; méthode du métier : Stage-Gate, de Robert G. Cooper, marque déposée et pratique d'entreprise, sans norme officielle

**À la fin de ce cours, vous saurez :**

- calculer ce qu'un portefeuille de projets laisse passer à chaque porte (exercice 1) ;
- dire combien coûte un arrêt tardif, et où être le plus exigeant (exercices 2 et 4) ;
- noter un dossier avec un score pondéré et le comparer à un seuil (exercice 3) ;
- choisir entre go et kill sans compter l'argent déjà dépensé (exercice 5) ;
- répartir un budget entre plusieurs projets, et chiffrer l'intérêt d'un test (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Travailler, puis décider

Une entreprise a trente idées de produits et de l'argent pour en développer trois. Le [cycle en V](cycle-en-v.md) dit comment construire un produit. Il ne dit pas lesquels abandonner, ni quand.

La méthode **Stage-Gate** de Robert G. Cooper découpe le développement en deux sortes de moments :

- **le stage** (étape) : l'équipe travaille et produit un dossier ;
- **la gate** (porte) : la direction lit ce dossier et décide.

À chaque porte, trois décisions sont possibles :

- **go** : le projet continue, et on paie l'étape suivante ;
- **recycle** : il manque quelque chose, le dossier revient à une date fixée ;
- **kill** : le projet s'arrête, et l'argent sert à un autre.

Un jalon ordinaire demande : « le travail prévu est-il fait ? » Une porte demande aussi : « **cela vaut-il encore la peine de continuer ?** » Un projet à l'heure peut être arrêté, parce qu'un concurrent est passé devant.

::: facile
Le **stage** est une étape où l'équipe travaille.
La **gate** est une porte où la direction décide.
**Go** : on continue.
**Recycle** : on complète le dossier.
**Kill** : on arrête.
:::

## Un entonnoir

Beaucoup d'idées entrent, peu de produits sortent. C'est voulu : les premières étapes coûtent peu, donc on peut étudier beaucoup d'idées, puis garder les meilleures avant les grosses dépenses.

Voici l'entonnoir qui sert dans le cours, pour un an :

```mermaid
flowchart TB
    S0["Stage 0 · Découverte<br/>60 idées"] --> G1{"Porte G1<br/>idée retenue ?"}
    G1 -->|"go : 24"| S1["Stage 1 · Sélection<br/>24 projets"]
    S1 --> G2{"Porte G2<br/>dossier rentable ?"}
    G2 -->|"go : 12"| S2["Stage 2 · Développement<br/>12 projets"]
    S2 --> G3{"Porte G3<br/>prêt à fabriquer ?"}
    G3 -->|"go : 6"| S3["Stage 3 · Tests et industrialisation<br/>6 projets"]
    S3 --> G4{"Porte G4<br/>prêt à vendre ?"}
    G4 -->|"go : 3"| S4["Stage 4 · Lancement<br/>3 projets"]
    S4 --> G5["Porte G5<br/>bilan après lancement"]
```

![L'entonnoir Stage-Gate : 60 idées en découverte, 24 projets en sélection, 12 en développement, 6 en tests, 3 lancements ; les portes G1 à G4 arrêtent 36, 12, 6 puis 3 dossiers](img/stage-gate-entonnoir.svg)

**Sur le schéma.**

- **Bandes.** Leur largeur diminue avec le nombre de projets.
- **À droite.** Les dossiers arrêtés ou renvoyés à chaque porte.
- **Interprétation.** Arrêter un projet n'est pas un échec de la méthode : c'est son travail.

La version de Robert G. Cooper compte une étape de plus, entre la sélection et le développement. Chaque entreprise adapte le nombre d'étapes, pas le principe.

> **À retenir** : une porte ne mesure pas l'avancement, elle décide si le projet mérite encore de l'argent.
>
> La réponse est go, recycle ou kill, avec des critères écrits à l'avance.

::: facile
Beaucoup d'idées entrent au début.
Chaque porte en arrête une partie.
Peu de produits arrivent au bout.
Le dessin a la forme d'un **entonnoir**.
:::

## Quand Stage-Gate aide, quand il gêne

| Situation | Stage-Gate… | Quoi faire |
|---|---|---|
| Plusieurs produits en même temps, argent limité | **aide** : on compare les dossiers avec les mêmes critères | appliquer les portes |
| Fabriquer coûte beaucoup plus cher qu'étudier (moules, lignes) | **aide** : on arrête avant la grosse dépense | porte sévère juste avant |
| Un seul projet, déjà commandé par un client | **gêne** : il n'y a rien à choisir | des jalons suffisent, avec [PRINCE2](prince2.md) |
| Produit numérique, facile à modifier | **gêne** : on attend la porte au lieu d'apprendre du client | livrer une première version avec [le MVP](../fil-2-agilite/mvp-poc.md) |
| Idée très nouvelle, marché inconnu | **gêne** : aucun chiffre n'est fiable au début | payer un petit test avant de décider (exercice 7) |

::: facile
Stage-Gate sert quand on a plusieurs projets.
Il sert quand fabriquer coûte très cher.
Il sert moins quand on n'a qu'un seul projet.
Il faut des chiffres pour décider.
:::

# Les règles et les indicateurs

## Règle 1 : les critères sont écrits avant la réunion

Cette règle évite la porte où tout le monde passe. Sans critère chiffré, chacun présente son projet, personne ne veut être celui qui arrête, et la réponse est toujours go.

On écrit deux listes :

- **les critères d'entrée** : ce qu'il faut pour se présenter, par exemple un prototype et une étude de marché ;
- **les critères de sortie** : les seuils à atteindre pour obtenir le go.

![La porte G3 : critères d'entrée à gauche, critères de sortie chiffrés en bas (coût cumulé ≤ 240 k€, score ≥ 3,5, marge ≥ 35 %) et trois issues à droite : go, recycle, kill](img/stage-gate-porte.svg)

**Sur le schéma.**

- **À gauche.** Sans ces documents, la réunion n'a pas lieu.
- **En bas.** Trois seuils, connus de l'équipe dès le début de l'étape.
- **Interprétation.** La réunion est courte : on compare des nombres à des seuils, puis on choisit une des trois issues.

## Règle 2 : la porte la plus sévère vient avant l'étape la plus chère

Cette règle évite le projet « trop avancé pour être arrêté ». Le coût des étapes augmente vite : quelques enquêtes au début, des moules et des lignes de fabrication à la fin.

Notons $c_i$ le coût de l'étape $i$ et $B$ le budget total. À la porte qui ferme l'étape $k$, le coût cumulé vaut :

$$C_k = c_0 + c_1 + \dots + c_k$$

La part du budget déjà dépensée est :

$$p_k = \frac{C_k}{B}$$

![Coût par étape en k€ : découverte 20, sélection 40, développement 180, industrialisation 450, lancement 310 ; cumuls 20, 60, 240, 690 et 1 000 k€ ; le développement vaut neuf fois la découverte](img/stage-gate-couts.svg)

**Ce que cela représente.**

- **Données.** Les cinq étapes coûtent 20, 40, 180, 450 et 310 k€, soit $B = 1\,000$ k€.
- **Résultat.** À G3, on a dépensé $20 + 40 + 180 = 240$ k€, soit 24 % du budget. À G4, $240 + 450 = 690$ k€, soit 69 %.
- **Interprétation.** Entre G3 et G4, la dépense presque triple. G3 est donc la dernière porte où arrêter coûte encore peu.

## Règle 3 : le taux de survie montre si les portes filtrent

Cette règle évite de croire que l'on choisit alors que l'on accepte tout. Notons $N_e$ le nombre de dossiers présentés à une porte et $N_s$ le nombre de ceux qui obtiennent un go. Le **taux de survie** de la porte est :

$$S = \frac{N_s}{N_e}$$

**Ce que cela représente.**

- **Données.** Dans l'entonnoir du cours, 60 idées se présentent à G1 et 24 passent.
- **Résultat.** $S = 24/60 = 0{,}4$. C'est une proportion, sans unité.
- **Interprétation.** Un taux de 1 pendant un an veut dire que la porte ne sert à rien. Un taux proche de 0 veut dire que l'on présente des dossiers mal préparés.

La part des idées qui arrivent au bout est le produit des taux : $0{,}4 \times 0{,}5 \times 0{,}5 \times 0{,}5 = 0{,}05$, soit 3 idées sur 60.

## Règle 4 : le score pondéré compare des dossiers différents

Cette règle évite de choisir le projet de celui qui parle le mieux. On note chaque critère de 1 à 5, et on donne à chacun un **poids** qui dit son importance. La somme des poids vaut 1. Avec $w_i$ le poids du critère $i$ et $n_i$ sa note :

$$s = \sum_i w_i \times n_i$$

**Ce que cela représente.**

- **Données.** Le marché pèse 0,6 et reçoit 4. La technique pèse 0,4 et reçoit 3.
- **Résultat.** $s = 0{,}6 \times 4 + 0{,}4 \times 3 = 3{,}6$ sur 5.
- **Interprétation.** Le score est une moyenne où les critères importants comptent plus. Il se compare à un seuil fixé avant la réunion.

Un bon score peut cacher une note éliminatoire. Si un critère touche à la sécurité, on fixe aussi une note minimale.

## Règle 5 : seul l'argent à venir compte

Cette règle évite de continuer un projet « parce qu'on a déjà tant dépensé ». L'argent déjà dépensé est perdu dans les deux cas, go ou kill : c'est un **coût irrécupérable**. Il ne doit pas entrer dans la comparaison.

On calcule la **valeur espérée du go**, à partir de maintenant. Notons $I$ la dépense de l'étape suivante, $p$ la probabilité de succès, $V$ ce que rapporte un succès et $L$ le coût du lancement. On ne lance que si l'étape réussit :

$$E = -I + p\,(V - L)$$

**Ce que cela représente.**

- **Données.** On doit payer $I = 100$ k€ d'essais. Avec une chance sur deux, on lance pour $L = 50$ k€ et on gagne $V = 350$ k€.
- **Résultat.** $E = -100 + 0{,}5 \times (350 - 50) = 50$ k€.
- **Interprétation.** Arrêter vaut 0 à partir de maintenant. Le go vaut 50 k€ en moyenne : on continue.

Pour comparer plusieurs projets, on regarde aussi ce que rapporte chaque euro. Le **ratio valeur sur coût** divise la valeur attendue $V$ par le coût de l'étape $c$ :

$$R = \frac{V}{c}$$

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| Stage | étape de travail entre deux portes | stage 2 : développement du prototype |
| Gate, ou porte | réunion où l'on décide go, recycle ou kill | G3, avant l'industrialisation |
| Industrialisation | préparation de la fabrication en série | moules, lignes, réglages |
| Go conditionnel | go avec une condition écrite et datée | « refroidissement mesuré avant G4 » |
| Coût irrécupérable | argent dépensé que l'arrêt ne rend pas | 267 k€ à G3 |
| $c_i$, $C_k$ | coût d'une étape, coût cumulé, en k€ | $C_2 = 240$ k€ à G3 |
| $p_k$ | part du budget déjà dépensée, sans unité | 0,24 à G3 |
| $S$ | taux de survie d'une porte, sans unité | 0,4 à G1 |
| $s$ | score pondéré, sur 5 | 3,8 |
| $E$ | valeur espérée du go, en k€ | exercice 5 |
| $R$ | valeur attendue ÷ coût de l'étape, sans unité | exercice 6 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Cycle en V<br/>des preuves par niveau"] --> SG["Stage-Gate<br/>go, recycle ou kill"]
    P["PRINCE2<br/>autoriser chaque étape"] --> SG
    SG --> PORT["Portefeuille<br/>choisir entre projets"]
    SG --> LSS["Lean Six Sigma<br/>améliorer après le lancement"]
```

Stage-Gate réunit deux maillons du fil :

- **[Cycle en V](cycle-en-v.md).** Il fournit les preuves que l'on apporte à la porte.
- **[PRINCE2](prince2.md).** Il fournit l'idée d'autoriser une étape à la fois, avec des décideurs nommés.

Il prépare ensuite deux cours :

- **[Portefeuille de projets](../fil-4-pilotage/portefeuille.md).** Le choix entre plusieurs projets devient un calcul complet.
- **[Lean Six Sigma](../fil-3-qualite-lean/lean-six-sigma.md).** Si le bilan de G5 montre trop de défauts, il donne la méthode pour les réduire.

# Exemple travaillé

Une entreprise inventée développe un chargeur rapide pour machines mobiles. Le plan est celui de la règle 2 : 1 000 k€ en cinq étapes. Voici ses trois premières portes.

**Étape 1, poser les coûts de référence.** Les cumuls prévus sont 20 k€ à G1, 60 à G2, 240 à G3, 690 à G4 et 1 000 à G5. À chaque porte, on leur compare la dépense réelle.

**Étape 2, passer G2.** Le dossier annonce une marge de 38 % et un score de 3,8. Les seuils sont 30 % et 3,5. La dépense réelle est de 62 k€ au lieu de 60, soit $2/60 \approx 3{,}3$ % de trop. Le comité dit go.

**Étape 3, mesurer l'écart à G3.** Le développement a coûté 205 k€ au lieu de 180. Le cumul réel vaut $62 + 205 = 267$ k€. L'écart relatif compare le dépassement au cumul prévu :

$$e = \frac{267 - 240}{240} = \frac{27}{240} \approx 0{,}113$$

Le projet a dépensé 11,3 % de plus que prévu, à cause de deux campagnes d'essais sur le refroidissement. La marge attendue passe de 38 à 36 %, pour un seuil de 35 %. Le score reste à 3,8.

**Étape 4, décider.** Un critère sur trois n'est pas tenu : le coût. Les deux autres le sont. Le comité prononce un **go conditionnel** :

- les 27 k€ sont pris sur la réserve de l'étape suivante ;
- une mesure du refroidissement devient un critère de sortie de G4.

![Coûts cumulés prévus (bleu) et réalisés (orange) aux portes G1 à G4, de 20 à 690 k€ prévus, et zoom sur G3 montrant 240 k€ prévus contre 267 k€ réels, écart de 27 k€ soit 11,3 %](img/stage-gate-exemple-couts.svg)

**Sur le graphe.**

- **Courbes.** Le prévu et le réel se suivent jusqu'à G2, puis s'écartent.
- **Zoom.** À G3, 267 k€ contre 240.
- **Interprétation.** Juste après G3, la courbe prévue monte de 450 k€. C'est pour cela que l'on discute 27 k€ ici, et pas plus tard.

# Pièges classiques

> **Piège classique** : laisser passer tout le monde.
>
> **Copie fautive.** « 30 projets présentés à G2 cette année, 30 go. »
>
> **Diagnostic.** 12 d'entre eux sont arrêtés à G3, après un développement à 180 k€ chacun. On a dépensé $12 \times 180 = 2\,160$ k€ pour apprendre ce que G2 pouvait voir.
>
> **Correction.** On calcule le taux de survie chaque année. S'il vaut 1, on relève les seuils.

> **Piège n°2** : noter avec des mots vagues.
>
> **Copie fautive.** « Marché porteur : 4 sur 5 » pour un marché de 2 M€, et la même note pour un marché de 40 M€.
>
> **Diagnostic.** Le critère donne la même réponse à deux situations vingt fois différentes : il ne mesure rien.
>
> **Correction.** On écrit l'échelle à l'avance : 3 pour plus de 5 M€, 4 pour plus de 15 M€, 5 pour plus de 30 M€.

> **Piège n°3** : oublier le recycle.
>
> **Copie fautive.** « L'étude de marché est trop optimiste : kill. »
>
> **Diagnostic.** Refaire l'étude coûte 6 k€. Arrêter fait perdre un projet qui valait peut-être 950 k€.
>
> **Correction.** On renvoie le dossier avec une liste de manques et une date. Un second recycle sur le même manque devient un kill.

> **Piège n°4** : continuer parce que l'on a déjà payé.
>
> **Copie fautive.** « Nous avons dépensé 267 k€, nous ne pouvons pas arrêter maintenant. »
>
> **Diagnostic.** Les 267 k€ sont perdus dans les deux cas. Ils ne disent rien de ce que le projet rapportera.
>
> **Correction.** On calcule la valeur espérée à partir d'aujourd'hui, et on la compare à 0.

> **Piège n°5** : croire que le meilleur score suffit.
>
> **Copie fautive.** « Score de 4,1 : go », alors que la note de sécurité est de 1.
>
> **Diagnostic.** Une moyenne laisse une bonne note cacher une mauvaise.
>
> **Correction.** On fixe une note minimale pour les critères que l'on ne peut pas compenser.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire les taux de survie d'un portefeuille

**Difficulté : 1/5**

En un an, un équipementier présente 80 idées à la porte G1. 28 passent G1, 14 passent G2, 9 passent G3 et 6 passent G4, puis sont lancées.

1. Calculer le taux de survie de chaque porte.
2. Quelle porte filtre le plus ?
3. Calculer la part des idées de départ qui sont lancées, en pourcentage.

**Solution**

1. On divise à chaque porte les dossiers qui passent par les dossiers présentés :

| Porte | G1 | G2 | G3 | G4 |
|---|---|---|---|---|
| Présentés | 80 | 28 | 14 | 9 |
| Passés | 28 | 14 | 9 | 6 |
| Taux de survie | 0,35 | 0,50 | 0,64 | 0,67 |

2. G1 : son taux est le plus petit. Elle arrête $80 - 28 = 52$ idées.

3. $6/80 = 0{,}075$, soit 7,5 %.

![Exercice 1, barres exactes de l'entonnoir de l'équipementier : 80 idées présentées à G1, 28 à G2, 14 à G3, 9 à G4 et 6 lancements ; taux de survie 0,35, 0,50, 0,64 et 0,67 ; 7,5 % des idées lancées](img/stage-gate-taux-survie.svg)

**Sur le graphe.**

- **Barres.** La plus grande chute est entre G1 et G2.
- **Taux.** Ils augmentent de porte en porte.
- **Interprétation.** C'est la forme attendue : on filtre fort au début, quand un dossier coûte peu, et les dossiers qui restent sont meilleurs.

## Exercice 2 — Le prix d'un arrêt tardif

**Difficulté : 2/5**

Un projet suit le plan de la règle 2 : des étapes de 20, 40, 180, 450 et 310 k€. Dès G1, l'étude montre un marché deux fois plus petit que prévu. Le projet est pourtant arrêté à G4 seulement.

1. Calculer le coût cumulé à chacune des portes G1 à G5.
2. Calculer la part du budget dépensée à chaque porte, en pourcentage.
3. Combien aurait-on économisé en arrêtant le projet à G1 ?
4. Quelle étape a coûté le plus cher dans cette somme perdue ?

**Solution**

1. et 2. On ajoute une étape à chaque porte, puis on divise par 1 000 k€ :

| Porte | G1 | G2 | G3 | G4 | G5 |
|---|---|---|---|---|---|
| Coût cumulé (k€) | 20 | 60 | 240 | 690 | 1 000 |
| Part du budget | 2 % | 6 % | 24 % | 69 % | 100 % |

3. $690 - 20 = 670$ k€.

4. L'industrialisation, avec 450 k€ : les deux tiers de la perte viennent de la porte G3, qui a laissé passer le projet.

![Part du budget déjà dépensée à chaque porte, 2 %, 6 %, 24 %, 69 % et 100 %, avec en vert la zone où arrêter coûte peu, jusqu'à G3](img/stage-gate-kill-couts.svg)

**Sur le graphe.**

- **Zone verte.** Jusqu'à G3, un arrêt coûte au plus 24 % du budget.
- **Saut de G3 à G4.** De 24 à 69 % en une seule étape.
- **Interprétation.** Un signal faible vu à G1 doit devenir un critère écrit de G2. Sinon, il revient quand il n'est plus temps.

## Exercice 3 — Le score pondéré de la porte G2

**Difficulté : 3/5**

À la porte G2, un projet est noté de 1 à 5 sur cinq critères. Le go demande un score d'au moins 3,50.

| Critère | Poids | Note |
|---|---|---|
| Marché | 0,30 | 4 |
| Avantage technique | 0,25 | 3 |
| Fabrication avec les machines existantes | 0,15 | 4 |
| Risque | 0,15 | 2 |
| Rentabilité | 0,15 | 3 |

1. Calculer le score pondéré.
2. Le projet obtient-il le go ?
3. L'équipe peut gagner un point sur un seul critère. Lesquels suffisent pour atteindre 3,50 ?
4. Quelle décision prononcer, et avec quelle condition ?

**Solution**

1. On multiplie chaque note par son poids, puis on additionne :

$$s = 1{,}20 + 0{,}75 + 0{,}60 + 0{,}30 + 0{,}45 = 3{,}30$$

2. Non : il manque $3{,}50 - 3{,}30 = 0{,}20$ point.

3. Un point de plus sur un critère ajoute son poids au score. Il faut donc un poids d'au moins 0,20 : le marché, qui donne $3{,}30 + 0{,}30 = 3{,}60$, ou l'avantage technique, qui donne 3,55. Les trois autres n'ajoutent que 0,15.

4. **Recycle.** L'équipe revient à une date fixée avec une étude de marché plus précise, ou avec un essai qui prouve l'avantage technique.

![Barre empilée des contributions 1,20, 0,75, 0,60, 0,30 et 0,45 donnant un total de 3,30, sous la ligne de seuil go à 3,50, avec l'action recycle qui mène à 3,60](img/stage-gate-score-poids.svg)

**Sur le graphe.**

- **Barre empilée.** Chaque couleur est la contribution d'un critère.
- **Ligne orange.** Le seuil de 3,50, juste au-dessus de la barre.
- **Interprétation.** Le poids dit où travailler. Améliorer le risque, la plus mauvaise note, ne suffirait pas.

## Exercice 4 — Le vrai coût d'un produit lancé

**Difficulté : 3/5**

Le portefeuille du cours fait entrer 60 idées au stage 0, puis 24, 12, 6 et 3 projets aux stages 1 à 4. Les trois derniers sont lancés. Chaque projet coûte 20, 40, 180, 450 et 310 k€ dans ces cinq étapes.

1. Calculer la dépense de chaque étape pour tout le portefeuille, en k€.
2. Calculer la dépense totale.
3. Calculer la dépense totale par produit lancé, et la comparer aux 1 000 k€ d'un projet mené jusqu'au bout.
4. Avec une porte G3 plus sévère, 4 projets au lieu de 6 entrent au stage 3, et on garde les trois lancements. Que devient la dépense par produit lancé ?

**Solution**

1. On multiplie le nombre de projets par le coût unitaire :

| Étape | Projets | Coût unitaire (k€) | Dépense (k€) |
|---|---|---|---|
| 0, découverte | 60 | 20 | 1 200 |
| 1, sélection | 24 | 40 | 960 |
| 2, développement | 12 | 180 | 2 160 |
| 3, industrialisation | 6 | 450 | 2 700 |
| 4, lancement | 3 | 310 | 930 |

2. $1\,200 + 960 + 2\,160 + 2\,700 + 930 = 7\,950$ k€.

3. $7\,950/3 = 2\,650$ k€ par produit lancé. C'est 2,65 fois plus que 1 000 k€ : chaque produit lancé doit aussi payer les projets arrêtés.

4. On évite $2 \times 450 = 900$ k€ : $(7\,950 - 900)/3 = 2\,350$ k€, soit 300 k€ de moins par produit.

![Exercice 4, barres exactes de la dépense du portefeuille par étape, en k€ : 1 200, 960, 2 160, 2 700 et 930, total 7 950 k€ pour 3 lancements, soit 2 650 k€ par produit lancé ; avec une porte G3 plus sévère, l'étape 3 passe de 2 700 à 1 800 k€ et le coût par lancement à 2 350 k€](img/stage-gate-cout-portefeuille.svg)

**Sur le graphe.**

- **Étape 3.** La plus haute barre, avec seulement 6 projets.
- **Partie hachurée.** Les 900 k€ évités par une porte G3 plus sévère.
- **Interprétation.** Le prix de vente doit couvrir 2 650 k€ par produit, et non 1 000. L'oublier fait croire qu'un produit est rentable.

## Exercice 5 — Oublier l'argent déjà dépensé

**Difficulté : 4/5**

À la porte G3, le chargeur rapide a déjà coûté 267 k€. Si le comité dit go, l'industrialisation coûte 450 k€. À G4, on saura si le marché est là :

- avec la probabilité $p = 0{,}6$, il est là : on lance pour 310 k€ et le produit rapporte 2 000 k€ ;
- sinon, on arrête, sans rien récupérer.

1. Calculer la valeur espérée du go à partir de G3. Faut-il dire go ?
2. Un membre du comité retire les 267 k€ de la valeur du go et conclut : « il ne reste que 297 k€ ». A-t-il raison de les retirer ? Justifier en comparant go et kill.
3. À partir de quelle probabilité de succès le go vaut-il mieux que le kill ?

**Solution**

1. $E = -450 + 0{,}6 \times (2\,000 - 310) = -450 + 1\,014 = 564$ k€. Le kill vaut 0 : on dit **go**.

2. Non, car il les retire d'un seul côté. Avec un kill, les 267 k€ sont perdus aussi : le kill vaudrait $-267$ k€. L'écart entre les deux ne change pas : $297 - (-267) = 564$ k€.

3. On cherche $p$ tel que $-450 + 1\,690\,p = 0$. On ajoute 450 aux deux membres, puis on divise par 1 690 : $p = 450/1\,690 \approx 0{,}27$. Au-dessus, on dit go.

![Exercice 5, graphe exact de la valeur espérée du go à G3 en fonction de la probabilité de succès p, droite −450 + 1 690 p de 0 à 1 : elle coupe l'axe à p ≈ 0,27 et vaut 564 k€ pour p = 0,6 ; la valeur du kill est 0](img/stage-gate-go-kill.svg)

**Sur le graphe.**

- **Droite bleue.** La valeur du go monte de 1 690 k€ quand $p$ passe de 0 à 1.
- **Point rouge.** À $p \approx 0{,}27$, go et kill se valent.
- **Interprétation.** L'estimation de 0,6 est loin du seuil : même très optimiste, elle mènerait à la même décision. Le comité peut donc décider sans attendre.

## Exercice 6 — Répartir 500 k€ entre trois projets

**Difficulté : 4/5**

À la porte G2, trois projets demandent de l'argent pour leur développement. Le comité dispose de 500 k€.

| Projet | Coût de l'étape (k€) | Valeur attendue (k€) | Score |
|---|---|---|---|
| A, joint d'étanchéité | 180 | 950 | 4,1 |
| B, variante pour l'export | 180 | 400 | 3,2 |
| C, plateforme modulaire | 240 | 1 400 | 4,6 |

Le seuil du score est 3,5. Le projet C a un risque technique élevé.

1. Calculer le ratio valeur sur coût de chaque projet.
2. Les trois projets tiennent-ils dans le budget ?
3. Pour chaque paire de projets, calculer le coût et la valeur. Quelle paire a la plus grande valeur ?
4. Prononcer une décision pour chaque projet.

![Trois cartes de projets A, B et C devant la porte G2 avec des coûts de 180, 180 et 240 k€, des valeurs de 950, 400 et 1 400 k€, des scores de 4,1, 3,2 et 4,6, sous un budget de 500 k€](img/stage-gate-portefeuille.svg)

**Solution**

1. $R_A = 950/180 \approx 5{,}28$, $R_B = 400/180 \approx 2{,}22$ et $R_C = 1\,400/240 \approx 5{,}83$.

2. Non : $180 + 180 + 240 = 600$ k€.

3. Les trois paires tiennent dans le budget :

| Paire | Coût (k€) | Valeur (k€) |
|---|---|---|
| A et B | 360 | 1 350 |
| A et C | 420 | 2 350 |
| B et C | 420 | 1 800 |

   A et C ont la plus grande valeur.

4. Les décisions :

   - **A : go.** Son score dépasse le seuil et chaque euro en rapporte 5,28.
   - **C : go conditionnel.** C'est le meilleur dossier, mais le risque technique doit être levé par un essai avant G3.
   - **B : kill.** Son score est sous le seuil et il n'y a plus assez d'argent. Il reste $500 - 420 = 80$ k€ de réserve.

Avec plus de projets, les combinaisons deviennent longues à écrire. Ce programme les essaie toutes : ajoutez un projet dans la liste.

```python run
from itertools import combinations

BUDGET = 500                       # k€
projects = {"A": (180, 950), "B": (180, 400), "C": (240, 1400)}

best_value, best_group = 0, ()
for size in range(1, len(projects) + 1):
    for group in combinations(projects, size):
        cost = sum(projects[name][0] for name in group)
        value = sum(projects[name][1] for name in group)
        if cost <= BUDGET and value > best_value:
            best_value, best_group = value, group
print(f"choix : {' et '.join(best_group)}, valeur {best_value} k€")
```

![Barres de coût (bleu) et de valeur (vert) par projet, ratios 5,28, 2,22 et 5,83, et la combinaison retenue A et C à 420 k€ pour 2 350 k€](img/stage-gate-arbitrage.svg)

**Sur le graphe.**

- **Projets A et C.** La barre verte fait plus de cinq fois la barre bleue.
- **Projet B.** Elle ne fait que 2,2 fois la bleue.
- **Interprétation.** Le ratio classe bien les projets ici. Quand les coûts sont très différents, il peut laisser de l'argent inutilisé : on vérifie alors toutes les combinaisons.

## Exercice 7 — Payer un test avant la porte (exercice pivot : probabilités)

**Difficulté : 5/5**

À la porte G3, le comité étudie un accessoire de recharge. Le go coûte $C = 760$ k€, industrialisation et lancement compris. Un succès rapporte $V = 2\,000$ k€, un échec rien. La probabilité de succès est estimée à 0,5.

Le comité peut aussi prononcer un recycle et payer un test de marché à 30 k€. Ce test se trompe parfois :

- si le produit doit réussir, le test est positif dans 80 % des cas ;
- si le produit doit échouer, il est quand même positif dans 30 % des cas.

1. Calculer la valeur espérée d'un go immédiat.
2. Calculer la probabilité que le test soit positif.
3. Calculer la probabilité de succès sachant que le test est positif, puis sachant qu'il est négatif.
4. Quelle décision prendre après un test positif ? Après un test négatif ?
5. Calculer la valeur espérée de la stratégie avec test, une fois le test payé.
6. Jusqu'à quel prix le test vaut-il la peine ?

![Exercice 7 : arbre pondéré du test de marché ; succès S (0,5) puis test positif (0,8) ou négatif (0,2), échec (0,5) puis test positif (0,3) ou négatif (0,7) ; feuilles 0,40, 0,10, 0,15 et 0,35 ; test positif 0,55, test négatif 0,45](img/stage-gate-arbre-test.svg)

**Rappel.** [Probabilités conditionnelles et loi binomiale](../../mathematiques/fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : on multiplie les probabilités le long d'une branche de l'arbre. La probabilité du test positif est la somme des branches qui y mènent. Notons $S$ le succès et $T$ le test positif. La probabilité de $S$ sachant $T$ vaut :

$$P_T(S) = \frac{P(S \cap T)}{P(T)}$$

**Solution**

1. $E_0 = 0{,}5 \times 2\,000 - 760 = 240$ k€.

2. Deux branches mènent à un test positif : $0{,}5 \times 0{,}8 = 0{,}40$ et $0{,}5 \times 0{,}3 = 0{,}15$. Donc $P(T) = 0{,}55$.

3. Sachant le test positif : $0{,}40/0{,}55 \approx 0{,}727$. Sachant le test négatif : $0{,}10/0{,}45 \approx 0{,}222$.

4. Après un test positif, le go vaut $0{,}727 \times 2\,000 - 760 \approx 695$ k€ : **go**. Après un test négatif, il vaut $0{,}222 \times 2\,000 - 760 \approx -316$ k€ : **kill**.

5. On ne paie les 760 k€ que si le test est positif. La stratégie vaut $0{,}40 \times 2\,000 - 0{,}55 \times 760 = 800 - 418 = 382$ k€, puis $382 - 30 = 352$ k€ une fois le test payé.

6. Le test fait gagner $382 - 240 = 142$ k€. Il vaut la peine tant qu'il coûte moins de 142 k€.

**Décision.** Le comité prononce un recycle et paie le test. La stratégie vaut 352 k€, contre 240 k€ pour un go immédiat.

::: demonstration

**Données.** Le go coûte $C$, un succès rapporte $V$. On note $S$ le succès, $\overline{S}$ l'échec, $T$ le test positif, $\overline{T}$ le test négatif. Avec le test, on dit go seulement s'il est positif.

**On cherche.** Le gain $G$ apporté par le test, avant de le payer.

**Raisonnement.** Démonstration directe. On écrit la valeur des deux stratégies, puis leur différence.

**Étape 1, la valeur avec le test.** On gagne $V$ quand le succès et le test positif arrivent ensemble, et on paie $C$ à chaque test positif :

$$E_T = P(S \cap T)\,V - P(T)\,C$$

**Étape 2, la valeur sans test.** On gagne $V$ à chaque succès, et on paie toujours $C$ :

$$E_0 = P(S)\,V - C$$

**Étape 3, la différence.** Le succès se partage en deux branches : $P(S) = P(S \cap T) + P(S \cap \overline{T})$. De plus, $1 - P(T) = P(\overline{T})$. On soustrait :

$$G = E_T - E_0 = P(\overline{T})\,C - P(S \cap \overline{T})\,V$$

**Étape 4, séparer les tests négatifs.** Un test négatif arrive avec un succès ou avec un échec : $P(\overline{T}) = P(\overline{S} \cap \overline{T}) + P(S \cap \overline{T})$. On remplace et on regroupe :

$$G = P(\overline{S} \cap \overline{T})\,C - P(S \cap \overline{T})\,(V - C)$$

**Étape 5, remplacer par les valeurs.** Ici, $P(\overline{S} \cap \overline{T}) = 0{,}35$ et $P(S \cap \overline{T}) = 0{,}10$ :

$$G = 0{,}35 \times 760 - 0{,}10 \times 1\,240 = 266 - 124 = 142$$

**Conclusion.** Le test vaut 142 k€ : les échecs qu'il évite (266 k€), moins les succès qu'il fait manquer (124 k€).

:::

Ce programme refait le calcul. Essayez un test moins bon, positif dans 60 % des succès :

```python run
P_SUCCESS = 0.5
POSITIVE_IF_SUCCESS, POSITIVE_IF_FAILURE = 0.8, 0.3
COST, VALUE, TEST_PRICE = 760, 2000, 30        # k€

no_test = P_SUCCESS * VALUE - COST
both = P_SUCCESS * POSITIVE_IF_SUCCESS         # succès et test positif
positive = both + (1 - P_SUCCESS) * POSITIVE_IF_FAILURE
with_test = both * VALUE - positive * COST
print(f"go immédiat : {no_test:.0f} k€")
print(f"test puis décision : {with_test - TEST_PRICE:.0f} k€")
print(f"prix maximal du test : {with_test - no_test:.0f} k€")
```

![Exercice 7, barres exactes des valeurs espérées des trois stratégies à la porte G3, en k€ : kill 0, go immédiat 240, test puis décision 382 avant le prix du test et 352 après ; l'écart de 142 k€ est le prix maximal du test](img/stage-gate-valeur-test.svg)

**Sur le graphe.**

- **Barre orange.** Le go immédiat : 240 k€.
- **Barre verte.** La stratégie avec test : 382 k€, puis 352 k€ une fois le test payé.
- **Interprétation.** Le recycle n'est pas une hésitation. Il achète une information, et cette information a un prix maximal que l'on sait calculer.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Le projet est à l'heure et dans son budget, donc la porte doit dire go. » Vrai ou faux ? Justifiez par une phrase.
2. Une porte reçoit 25 dossiers et 10 passent. Calculez son taux de survie.
3. Un projet a deux critères : le marché, de poids 0,7 et noté 3, et la technique, de poids 0,3 et notée 5. Calculez son score pondéré.
4. Une étape coûte 200 k€. Avec une probabilité de 0,5, on lance ensuite pour 100 k€ et on gagne 700 k€. On a déjà dépensé 150 k€. Calculez la valeur espérée du go à partir de maintenant.
5. Entre la porte G2 et la porte G3, laquelle doit être la plus sévère si l'étape qui suit G3 coûte dix fois plus que les autres ?

**Solution**

1. **Faux : une porte juge si le projet vaut encore la peine.** Un projet à l'heure peut avoir perdu son marché. À revoir : [Travailler, puis décider](#travailler-puis-decider).
2. **0,4.** $10/25 = 0{,}4$, soit 40 %. À revoir : [Règle 3](#regle-3-le-taux-de-survie-montre-si-les-portes-filtrent).
3. **3,6.** $0{,}7 \times 3 + 0{,}3 \times 5 = 2{,}1 + 1{,}5 = 3{,}6$. À revoir : [Règle 4](#regle-4-le-score-pondere-compare-des-dossiers-differents).
4. **100 k€.** $-200 + 0{,}5 \times (700 - 100) = 100$. Les 150 k€ déjà dépensés ne comptent pas. À revoir : [Règle 5](#regle-5-seul-l-argent-a-venir-compte).
5. **G3.** C'est la dernière porte avant la grosse dépense. À revoir : [Règle 2](#regle-2-la-porte-la-plus-severe-vient-avant-l-etape-la-plus-chere).

## L'essentiel

- Une étape produit un dossier, une porte décide : go, recycle ou kill.
- Les critères sont chiffrés et écrits avant la réunion.
- On est le plus sévère juste avant l'étape la plus chère. La part déjà dépensée le montre :
  - $\boldsymbol{p_k = \dfrac{C_k}{B}}$
- Le taux de survie dit si une porte filtre vraiment :
  - $\boldsymbol{S = \dfrac{N_s}{N_e}}$
- Le score pondéré compare des dossiers différents avec les mêmes poids :
  - $\boldsymbol{s = \sum_i w_i \times n_i}$
- On décide avec l'argent à venir, jamais avec l'argent déjà dépensé :
  - $\boldsymbol{E = -I + p\,(V - L)}$
- Un produit lancé doit aussi payer les projets arrêtés.
- Image mentale : au poker, on ne reste pas dans la partie à cause de ce qu'on a déjà misé. On regarde ce que la suite coûte et ce qu'elle peut rapporter.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Préparer une porte | critères d'entrée (documents) et critères de sortie (seuils), écrits avant | Règle 1 |
| Choisir la porte la plus sévère | celle qui précède l'étape la plus chère | Règle 2 |
| Savoir si les portes filtrent | dossiers passés ÷ dossiers présentés, porte par porte | Règle 3 |
| Noter un dossier | additionner poids × note, puis comparer au seuil ; note minimale pour la sécurité | Règle 4 |
| Savoir quel critère améliorer | un point de plus ajoute le poids du critère : choisir un poids au moins égal au manque | Exercice 3 |
| Chiffrer un produit lancé | dépense de tous les projets, arrêtés compris ÷ nombre de lancements | Exercice 4 |
| Décider go ou kill | − dépense à venir + probabilité × (gain − lancement), comparé à 0 | Règle 5 |
| Tester une estimation | chercher la probabilité qui annule la valeur du go | Exercice 5 |
| Répartir un budget | comparer la valeur totale de chaque combinaison qui tient dans le budget | Exercice 6 |
| Connaître le prix maximal d'un test | valeur avec le test − valeur sans le test | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Robert G. Cooper, *The Stage-Gate Model: An Overview*, Stage-Gate International (en anglais)](https://www.stage-gate.com/blog/the-stage-gate-model-an-overview/) : description de la méthode par son auteur.
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : probabilités conditionnelles et probabilités totales de l'exercice 7.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : la méthode Stage-Gate et le développement de produit (YouTube)](https://www.youtube.com/results?search_query=stage+gate+new+product+development+francais)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
