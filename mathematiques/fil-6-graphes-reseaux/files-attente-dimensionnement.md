---
id: Timmy-MAT-GRA-FATT-001
titre: Files d'attente : dimensionner un poste de contrôle
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, files d'attente, M/M/1, taux d'occupation, loi de Little, goulot, dimensionnement]
ordre: 10
resume: Les pièces arrivent au hasard et chaque contrôle dure un temps au hasard. Tant que le poste est peu chargé, tout va bien ; près de 100 % de charge, la file explose. La file M/M/1 chiffre cette attente et dit quand ajouter un poste ou accélérer le goulot.
---

> **Fil rouge 6 (graphes & réseaux), clôture du fil** · **Vient de** : [gestion des stocks et lot de Wilson](gestion-stocks-wilson.md) (un compromis entre deux coûts) · [la loi exponentielle](../fil-4-statistiques/fiabilite.md) (fil 4, les durées au hasard) · [programmation linéaire](programmation-lineaire.md) · **Sert à** : dimensionner un poste de contrôle, une machine partagée, une flotte d'outillages ; trouver le goulot d'une ligne ; [le Lean et la loi de Little](../../management-de-projet/fil-3-qualite-lean/lean.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (semestres 3 et 4, 2e année), à la suite de R2.09 (semestre 2) ; compétence « Exploiter », critère CE4.01 « En assurant la gestion et la traçabilité des flux physiques et de données » ; situation professionnelle « gérer une ligne de production (planification et ordonnancement) » · la théorie des files d'attente (file M/M/1, loi de Little, goulot) est un approfondissement de ces ressources ; la loi exponentielle vient du cours de fiabilité (fil 4)

# Ce que la notion représente

## Le hasard fabrique des files

<!-- zone-niveau hasard-files : Terminale → BAC+2 -->
::: niveau Terminale
Au poste de contrôle qualité, il arrive en moyenne 8 pièces par heure, et le contrôleur sait en contrôler 10 par heure, soit un contrôle de $60 / 10 = 6$ minutes en moyenne.

Sur le papier, il a de la marge : il travaille $8 \times 6 = 48$ minutes par heure, c'est-à-dire $48 / 60 = 0{,}8$, soit 80 % du temps. Pourtant, il y a souvent 3 ou 4 pièces qui attendent devant lui.

La raison est le **hasard**, et le mot clé est « en moyenne ». Le nombre de pièces qui arrivent en une heure est une **variable aléatoire** : il change d'une heure à l'autre, et son **espérance** vaut 8.

- **Arrivées.** Les pièces n'arrivent pas toutes les $60 / 8 = 7{,}5$ minutes pile : parfois trois arrivent coup sur coup, puis plus rien pendant un quart d'heure.
- **Contrôles.** Le contrôle ne dure pas exactement 6 minutes : une pièce douteuse demande un second mesurage.

Quand une rafale d'arrivées tombe sur un contrôle long, une file se forme. Le contrôleur ne peut pas rattraper plus tard le temps qu'il a perdu à attendre quand il n'y avait rien. Raisonner seulement sur les moyennes (« 8 est plus petit que 10, donc pas de file ») est donc faux.
:::

::: niveau BAC+1
Au poste de contrôle qualité, la **cadence d'arrivée** moyenne vaut 8 pièces par heure et la **cadence de contrôle** moyenne 10 pièces par heure.

Sur le papier, le contrôleur a de la marge : chaque contrôle dure en moyenne $1/10$ h $= 6$ min, il travaille donc $8 \times 6 = 48$ min par heure, soit 80 % du temps. Pourtant, il y a souvent 3 ou 4 pièces qui attendent devant lui.

La raison est le **hasard**. Le temps entre deux arrivées et la durée d'un contrôle sont des **variables aléatoires** ; ce sont seulement leurs espérances qui valent $1/8$ h $= 7{,}5$ min et $1/10$ h $= 6$ min.

- **Arrivées.** Les pièces n'arrivent pas toutes les 7,5 minutes pile : parfois trois arrivent coup sur coup, puis plus rien pendant un quart d'heure.
- **Contrôles.** Le contrôle ne dure pas exactement 6 minutes : une pièce douteuse demande un second mesurage.

Quand une rafale d'arrivées tombe sur un contrôle long, une file se forme. Le contrôleur ne peut pas rattraper plus tard le temps qu'il a perdu à attendre quand il n'y avait rien : comparer seulement les moyennes ne suffit pas.
:::

::: niveau BAC+2
Au poste de contrôle qualité, il arrive en moyenne 8 pièces par heure, et le contrôleur sait en contrôler 10 par heure. Sur le papier, il a de la marge : il est occupé 80 % du temps. Pourtant, il y a souvent 3 ou 4 pièces qui attendent devant lui.

La raison est le **hasard**. Les pièces n'arrivent pas toutes les 7,5 minutes pile : parfois trois arrivent coup sur coup, puis plus rien pendant un quart d'heure. Le contrôle ne dure pas exactement 6 minutes : une pièce douteuse demande un second mesurage.

Quand une rafale d'arrivées tombe sur un contrôle long, une file se forme. Le contrôleur ne peut pas rattraper plus tard le temps qu'il a perdu à attendre quand il n'y avait rien.
:::

![Le poste de contrôle : à gauche, les pièces arrivent au hasard, 8 par heure en moyenne ; au milieu, elles attendent dans la file ; à droite, le contrôleur en traite 10 par heure en moyenne ; son occupation vaut ρ = 8 / 10 = 0,8](img/fa-poste.svg)

::: facile
8 pièces arrivent par heure au contrôle.
Le contrôleur peut en contrôler 10 par heure.
Pourtant, une **file d'attente** se forme parfois.
La raison est le **hasard**.
Parfois, plusieurs pièces arrivent en même temps.
:::

## Un tirage de quatre heures

<!-- zone-niveau tirage-quatre-heures : Terminale → BAC+2 -->
::: niveau Terminale
Le dessin suivant est une **simulation** : un programme a tiré au hasard quatre heures de fonctionnement du poste, avec 8 arrivées et 10 contrôles par heure en moyenne. Le nombre de pièces au poste monte et descend sans cesse : il atteint 7 pièces vers la deuxième heure, puis le poste se vide plusieurs fois.

Sur ce tirage, 33 pièces sont arrivées, pour une espérance de $4 \times 8 = 32$. Le contrôleur a été occupé ≈ 79 % du temps : c'est une **fréquence** observée, très près de la probabilité 0,8 prévue.

D'après la **loi des grands nombres**, vue en spécialité de Terminale, cette fréquence se rapproche de 0,8 quand on simule une durée de plus en plus longue. La simulation de 100 000 pièces, à la fin des exercices, le confirme pour l'attente.
:::

::: niveau BAC+1
Le dessin suivant montre une simulation de quatre heures, tirées au hasard avec ces cadences moyennes. Le nombre de pièces au poste monte et descend sans cesse : il atteint 7 pièces vers la deuxième heure, puis le poste se vide plusieurs fois.

Sur ce tirage, 33 pièces sont arrivées (on en attendait $4 \times 8 = 32$ en moyenne) et le contrôleur a été occupé ≈ 79 % du temps. Cette fréquence observée **estime** l'occupation théorique de 80 % ; l'estimation s'améliore quand la durée simulée s'allonge.
:::

::: niveau BAC+2
Le dessin suivant montre quatre heures tirées au hasard avec ces cadences moyennes. Le nombre de pièces au poste monte et descend sans cesse : il atteint 7 pièces vers la deuxième heure, puis le poste se vide plusieurs fois.

Sur ce tirage, 33 pièces sont arrivées et le contrôleur a été occupé ≈ 79 % du temps, très près des 80 % prévus.
:::

![Quatre heures tirées au hasard, 8 arrivées et 10 contrôles par heure en moyenne : le nombre de pièces au poste monte jusqu'à 7 puis redescend ; la bande du bas montre le contrôleur occupé (violet) ≈ 79 % du temps ; 33 pièces sont arrivées](img/fa-simulation.svg)

::: facile
Le dessin montre 4 heures tirées au hasard.
Le nombre de pièces monte et descend.
Le contrôleur travaille environ 80 % du temps.
:::

## Le modèle M/M/1

<!-- zone-niveau modele-mm1 : Terminale → BAC+2 -->
::: niveau Terminale
Le modèle le plus simple s'appelle **M/M/1**. Il repose sur la **loi exponentielle**, au programme de Terminale dans l'option mathématiques complémentaires (thème « Temps d'attente »), mais pas en spécialité.

Pour un élève de spécialité seule : une durée $T$ (en heures) suit la loi exponentielle de paramètre $\lambda > 0$ quand $P(T \leqslant t) = 1 - e^{-\lambda t}$ pour tout $t \geqslant 0$ ; sa durée moyenne (son espérance) vaut $1/\lambda$. Cette loi est reprise dans le supérieur, par exemple dans le cours de [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4).

- **Le premier M.** Les arrivées sont au hasard : le temps entre deux arrivées suit la loi exponentielle de paramètre $\lambda = 8$, de moyenne $1/8$ h $= 7{,}5$ min.
- **Les rafales.** La probabilité que la pièce suivante arrive moins de 3 minutes ($0{,}05$ h) après la précédente vaut $1 - e^{-8 \times 0{,}05} = 1 - e^{-0{,}4} \approx 0{,}33$ : une fois sur trois, bien plus vite que 7,5 min. Ce sont ces rafales qui créent la file.
- **Le second M.** La durée d'un contrôle suit aussi une loi exponentielle, de paramètre $\mu = 10$, de moyenne $1/10$ h $= 6$ min.
- **Le 1.** Il y a un seul serveur (un contrôleur, une machine).
:::

::: niveau BAC+1
Le modèle le plus simple s'appelle **M/M/1** :

- **Le premier M.** Les arrivées sont au hasard : le temps $T$ entre deux arrivées suit la [loi exponentielle](../fil-4-statistiques/fiabilite.md) de paramètre $\lambda$, de densité $t \mapsto \lambda e^{-\lambda t}$ sur $[0 ; +\infty[$ et d'espérance $E(T) = 1/\lambda$. Avec $\lambda = 8$ par heure, $E(T) = 7{,}5$ min.
- **Sans mémoire.** Comme la durée de vie d'un composant en vie utile, cette loi est sans mémoire : que la dernière pièce soit arrivée il y a 1 minute ou 10 minutes, la probabilité que la suivante arrive dans les 3 minutes reste $1 - e^{-0{,}4} \approx 0{,}33$.
- **Le second M.** La durée d'un contrôle suit aussi une loi exponentielle, de paramètre $\mu = 10$ par heure, d'espérance 6 min.
- **Le 1.** Il y a un seul serveur (un contrôleur, une machine).
:::

::: niveau BAC+2
Le modèle le plus simple s'appelle **M/M/1** :

- le premier M dit que les arrivées sont au hasard : le temps entre deux arrivées suit la [loi exponentielle](../fil-4-statistiques/fiabilite.md) de paramètre $\lambda$, comme la durée de vie d'un composant en vie utile ;
- le second M dit que la durée d'un contrôle suit aussi une loi exponentielle, de paramètre $\mu$ ;
- le 1 dit qu'il y a un seul serveur (un contrôleur, une machine).
:::

```mermaid
flowchart TB
    A["Arrivées au hasard :<br/>λ pièces par heure"] --> F["File d'attente"]
    F --> S["Un contrôleur :<br/>μ pièces par heure"]
    S --> O["Sortie"]
    A --> R["Occupation :<br/>ρ = λ / μ"]
    S --> R
    R --> W["Attente :<br/>Lq et Wq"]
```

::: facile
On utilise un modèle simple.
Les pièces arrivent au hasard.
La durée du contrôle change au hasard.
Il y a 1 seul contrôleur.
:::

## Le vocabulaire

| Terme | Signification | À l'atelier |
|---|---|---|
| cadence d'arrivée $\lambda$ | pièces qui arrivent par heure, en moyenne | 8 pièces par heure |
| cadence de service $\mu$ | pièces qu'un serveur traite par heure, en moyenne | 10 contrôles par heure |
| occupation $\rho$ | part du temps où le serveur travaille | 0,8, soit 80 % |
| $L_q$ | nombre moyen de pièces qui attendent dans la file | 3,2 pièces |
| $W_q$ | temps moyen passé dans la file par une pièce | 24 minutes |
| $L$, $W$ | les mêmes, en comptant la pièce en cours de contrôle | 4 pièces, 30 minutes |
| goulot | poste qui limite le débit de toute la ligne | le poste au $\rho$ le plus grand |

<!-- zone-niveau occupation-explosion : Terminale → BAC+2 -->
::: niveau Terminale
**À retenir.** Tout dépend de l'occupation $\rho = \lambda / \mu$, ici $\rho = 8 / 10 = 0{,}8$. Il faut $\rho < 1$ : sinon il arrive plus de travail que le poste ne peut en faire, et la file grandit sans fin.

Même avant 1, l'attente n'est pas proportionnelle à la charge. Le nombre moyen de pièces en attente est $L_q = f(\rho)$ avec $f(\rho) = \dfrac{\rho^2}{1 - \rho}$ (formule admise, voir « Les formules »).

- **Variations.** La fonction $f$ est croissante sur $[0 ; 1[$ et $\lim\limits_{\rho \to 1,\, \rho < 1} f(\rho) = +\infty$.
- **Valeurs.** $f(0{,}5) = 0{,}5$, $f(0{,}8) = 3{,}2$, $f(0{,}9) = 8{,}1$ et $f(0{,}95) \approx 18$ : la file **explose** quand $\rho$ s'approche de 1.
:::

::: niveau BAC+1
**À retenir.** Tout dépend de l'occupation $\rho = \lambda / \mu$ (ici 0,8). Il faut $\rho < 1$, sinon la file grandit sans fin.

Même avant 1, l'attente ne grandit pas en proportion de la charge : le nombre moyen de pièces en attente, $L_q = \rho^2 / (1 - \rho)$, vaut 3,2 à $\rho = 0{,}8$, 8,1 à $\rho = 0{,}9$, environ 18 à $\rho = 0{,}95$. Il tend vers $+\infty$ quand $\rho$ tend vers 1 par valeurs inférieures.
:::

::: niveau BAC+2
> **À retenir** : tout dépend de l'occupation $\rho = \lambda / \mu$. Il faut $\rho < 1$, sinon la file grandit sans fin. Et même avant 1, l'attente ne grandit pas en proportion de la charge : elle explose quand $\rho$ s'approche de 1.
:::

# Les formules

## L'occupation du serveur

En une heure, il arrive en moyenne $\lambda$ pièces et chacune occupe le serveur en moyenne $1/\mu$ heure. Le serveur travaille donc, par heure :

$$\rho = \lambda \times \frac{1}{\mu} = \frac{\lambda}{\mu}$$

$$\rho < 1 \quad \text{(condition de stabilité)}$$

Si $\rho \geq 1$, il arrive plus de travail que le poste ne peut en faire : la file grandit d'heure en heure et ne se vide jamais.

**Ce que cela représente.**

- **Données.** Au poste de contrôle, $\lambda = 8$ et $\mu = 10$ pièces par heure.
- **Méthode.** $\rho = 8 / 10 = 0{,}8$, soit $0{,}8 \times 60 = 48$ minutes de travail par heure.
- **Résultat.** Le contrôleur est libre $60 - 48 = 12$ minutes par heure en moyenne.
- **Interprétation.** Dans le tirage de quatre heures, la bande violette couvre ≈ 79 % de la durée ; les trous blancs sont ces moments libres.

## Le nombre de pièces en attente

On admet que, pour une file M/M/1, le nombre $n$ de pièces au poste suit une loi géométrique :

$$P(n) = (1 - \rho) \, \rho^n$$

La probabilité que le poste soit vide est $P(0) = 1 - \rho$ : c'est bien la part du temps où le serveur est libre. On en déduit le nombre moyen de pièces au poste, $L$, puis la file seule, $L_q$ :

$$L = \frac{\rho}{1 - \rho}$$

$$L_q = L - \rho = \frac{\rho^2}{1 - \rho}$$

::: demonstration De L à Lq

**Données.** $P(n) = (1 - \rho) \rho^n$ pour $n = 0, 1, 2, \dots$, avec $0 < \rho < 1$.

**Raisonnement.** Démonstration directe : la moyenne de la loi géométrique donne $L$, puis on retire la pièce en cours de service.

Le nombre moyen de pièces au poste est l'espérance de $n$ :

$$L = \sum_{n \geq 0} n \, (1 - \rho) \, \rho^n$$

Pour $0 < \rho < 1$, la dérivée de la série géométrique $\sum_{n \geq 0} \rho^n = \dfrac{1}{1 - \rho}$ donne $\sum_{n \geq 1} n \, \rho^{n-1} = \dfrac{1}{(1 - \rho)^2}$, donc :

$$L = (1 - \rho) \, \rho \times \frac{1}{(1 - \rho)^2} = \frac{\rho}{1 - \rho}$$

Le serveur contient une pièce quand il travaille, ce qui arrive avec la probabilité $P(n \geq 1) = 1 - P(0) = \rho$ : il contient donc $\rho$ pièce en moyenne. La file seule contient le reste :

$$L_q = L - \rho$$

On remplace $L$ :

$$L_q = \frac{\rho}{1 - \rho} - \rho$$

On réduit au même dénominateur :

$$L_q = \frac{\rho - \rho (1 - \rho)}{1 - \rho}$$

On développe le numérateur :

$$L_q = \frac{\rho^2}{1 - \rho}$$

**Conclusion.** Le nombre moyen de pièces en attente vaut $L_q = \rho^2 / (1 - \rho)$.

:::

**Ce que cela représente.**

- **Données.** Le dénominateur $1 - \rho$ est la marge du poste.
- **Méthode.** On calcule $L_q = \rho^2 / (1 - \rho)$ pour $\rho = 0{,}5$ ; $0{,}8$ ; $0{,}9$ ; $0{,}95$.
- **Résultat.** $L_q = 0{,}5$ ; $3{,}2$ ; $8{,}1$ ; $\approx 18$ pièces.
- **Interprétation.** L'occupation est multipliée par $0{,}95 / 0{,}5 = 1{,}9$, mais la file par $18{,}05 / 0{,}5 \approx 36$.

![Nombre moyen de pièces en attente Lq selon l'occupation ρ : 0,5 pièce à ρ = 0,5 ; 3,2 à 0,8 ; 8,1 à 0,9 ; ≈ 18 à 0,95 ; la courbe monte à l'infini quand ρ approche 1 ; au-delà de 0,9, la zone rouge](img/fa-rho.svg)

## Le temps d'attente et la loi de Little

La **loi de Little** relie un nombre de pièces et un temps : le nombre moyen de pièces dans un système est la cadence d'arrivée fois le temps moyen qu'elles y passent. On l'applique à la file seule, puis au poste entier :

$$L_q = \lambda \, W_q$$

$$L = \lambda \, W$$

On en tire les temps, en utilisant $\lambda = \rho \mu$, d'où $\lambda (1 - \rho) = \lambda - \rho \lambda = \rho \mu - \rho \lambda = \rho (\mu - \lambda)$ :

$$W_q = \frac{L_q}{\lambda} = \frac{\rho^2}{\lambda (1 - \rho)} = \frac{\rho}{\mu - \lambda}$$

$$W = \frac{L}{\lambda} = \frac{\rho}{\lambda (1 - \rho)} = \frac{1}{\mu - \lambda}$$

**Ce que cela représente.**

- **Données.** Le dénominateur $\mu - \lambda$ est l'avance du poste sur les arrivées ; $\mu = 10$ par heure.
- **Méthode.** $W_q = \rho / (\mu - \lambda)$ : $0{,}8 / 2 = 0{,}4$ h à $\lambda = 8$, $0{,}9 / 1 = 0{,}9$ h à $\lambda = 9$.
- **Résultat.** $W_q = 24$ min, puis $W_q = 54$ min : une pièce de plus par heure, et l'attente fait plus que doubler.
- **Interprétation.** La loi de Little est celle du [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md) : les pièces en stock, c'est du délai.

![Attente moyenne Wq selon la cadence d'arrivée λ pour un contrôleur à 10 pièces par heure : 24 minutes à λ = 8, 54 minutes à λ = 9, et l'attente devient infinie quand λ atteint μ = 10 ; à droite, la loi de Little Lq = λ × Wq = 8 × 0,4 = 3,2](img/fa-little.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\lambda$ | cadence d'arrivée | 8 pièces par heure |
| $\mu$ | cadence de service d'un serveur | 10 pièces par heure |
| $1/\mu$ | durée moyenne d'un service | 6 minutes |
| $\rho = \lambda / \mu$ | occupation du serveur | 0,8 |
| $L_q = \rho^2 / (1 - \rho)$ | pièces en attente, en moyenne | 3,2 pièces |
| $W_q = \rho / (\mu - \lambda)$ | temps dans la file | 0,4 h = 24 min |
| $W = 1 / (\mu - \lambda)$ | temps au poste, contrôle compris | 0,5 h = 30 min |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    G["Graphes, PERT<br/>(BUT) : ordonner"] --> P["Programmation<br/>linéaire : répartir"]
    P --> W["Lot de Wilson :<br/>approvisionner"]
    E["Loi exponentielle<br/>(fil 4)"] --> F["Files d'attente :<br/>dimensionner"]
    W --> F
    F --> L["Lean, goulot<br/>(management)"]
```

La [fiabilité](../fil-4-statistiques/fiabilite.md) avait introduit la loi exponentielle pour la durée de vie d'un composant sans usure. Ici, elle décrit le temps entre deux arrivées et la durée d'un contrôle.

Comme pour le [lot de Wilson](gestion-stocks-wilson.md), il s'agit d'un compromis entre deux coûts : celui du moyen (un contrôleur plus rapide, une seconde borne) et celui de l'attente (pièces immobilisées, livraisons en retard).

Ce cours ferme le fil 6. Les graphes **ordonnent** les tâches ([PERT](graphes-ordonnancement-pert.md)), la [programmation linéaire](programmation-lineaire.md) **répartit** les ressources, Wilson **approvisionne** et les files d'attente **dimensionnent** les postes : quatre outils pour piloter un atelier.

# Exemple travaillé

**Trois choix pour le poste de contrôle.** Les pièces arrivent à $\lambda = 8$ par heure et le contrôleur en traite $\mu = 10$ par heure. Le chef d'atelier hésite entre trois situations :

- garder le poste tel quel ;
- confier au contrôleur une tâche en plus, ce qui le ralentirait à $\mu = 9$ par heure ;
- installer une seconde borne de contrôle, avec une file commune.

**Étape 1, le poste actuel.**

$$\rho = \frac{8}{10} = 0{,}8$$

$$W_q = \frac{0{,}8}{10 - 8} = 0{,}4 \text{ h} = 24 \text{ min}$$

$$L_q = \frac{0{,}8^2}{1 - 0{,}8} = \frac{0{,}64}{0{,}2} = 3{,}2 \text{ pièces}$$

**Étape 2, le contrôleur ralenti.**

$$\rho = \frac{8}{9} \approx 0{,}889$$

$$W_q \approx \frac{0{,}889}{9 - 8} \approx 0{,}889 \text{ h} \approx 53 \text{ min}$$

$$L_q \approx \frac{0{,}889^2}{1 - 0{,}889} \approx \frac{0{,}790}{0{,}111} \approx 7{,}1 \text{ pièces}$$

La cadence n'a baissé que de 10 %, mais l'attente a plus que doublé : la tâche en plus est refusée.

**Étape 3, deux bornes et une file commune.** Avec deux serveurs, chacun reçoit la moitié du flux : son occupation est :

$$\rho = \frac{\lambda}{2\mu} = \frac{8}{2 \times 10} = 0{,}4$$

Pour cette file à deux serveurs (M/M/2), on admet la formule :

$$L_q = \frac{2 \rho^3}{1 - \rho^2} = \frac{2 \times 0{,}064}{1 - 0{,}16} = \frac{0{,}128}{0{,}84} \approx 0{,}15 \text{ pièce}$$

$$W_q = \frac{L_q}{\lambda} \approx \frac{0{,}152}{8} \approx 0{,}019 \text{ h} \approx 1{,}1 \text{ min}$$

**Étape 4, décider.** La seconde borne fait presque disparaître la file, mais chaque borne n'est occupée que 40 % du temps. Il reste à comparer le prix de la borne au prix de l'attente gagnée : c'est le même arbitrage que pour le lot de Wilson.

![Exemple : attente moyenne Wq pour les trois choix, 24 minutes pour le poste actuel (μ = 10), ≈ 53 minutes pour le contrôleur ralenti (μ = 9), ≈ 1,1 minute avec deux bornes ; pièces en attente Lq : 3,2, ≈ 7,1 et ≈ 0,15](img/fa-graphe-ex.svg)

**Sur le graphe.**

- **Barre violette.** Le poste actuel : 24 minutes.
- **Barre rouge.** ≈ 53 minutes, pour une baisse de cadence de 10 % seulement.
- **Barre verte.** ≈ 1,1 minute : avec deux bornes, une pièce n'attend presque jamais.
- **Interprétation.** Le cadre de droite redit les trois situations en pièces en attente : 3,2, ≈ 7,1 et ≈ 0,15.

# Pièges classiques

> **Piège classique** : croire qu'un poste chargé à 90 % « passe encore ». De 0,8 à 0,9, la file passe de 3,2 à 8,1 pièces, ≈ 2,5 fois plus ; de 0,9 à 0,95, elle est encore multipliée par ≈ 2,2, jusqu'à ≈ 18 pièces. Au-delà de 90 %, un aléa de quelques minutes devient des heures de file.

> **Piège n°2** : mélanger une cadence et une durée. $\lambda$ et $\mu$ sont des cadences, en pièces **par heure**. Un contrôle de 6 minutes donne $\mu = 60 / 6 = 10$ par heure. Écrire $\mu = 6$ (la durée) donne $\rho = 8/6 > 1$ : on conclurait à tort que la file explose.

> **Piège n°3** : appliquer M/M/1 à une ligne cadencée. Le modèle suppose des arrivées au hasard. Si une ligne synchronisée envoie une pièce toutes les 7,5 minutes pile et que le contrôle dure toujours 6 minutes, il n'y a jamais de file. Les formules chiffrent le hasard ; elles surestiment l'attente quand les arrivées et les services sont réguliers.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les trois zones de charge

Un poste traite $\mu = 12$ pièces par heure. Les arrivées valent $\lambda = 6$, puis 9, puis 11 pièces par heure. Calculer $\rho$, $W_q$ et $L_q$ dans les trois cas, puis comparer.

**Solution**

Pour $\lambda = 6$ :

$$\rho = \frac{6}{12} = 0{,}5$$

$$W_q = \frac{0{,}5}{12 - 6} \text{ h} = 5 \text{ min}$$

$$L_q = \frac{0{,}25}{0{,}5} = 0{,}5$$

Pour $\lambda = 9$ :

$$\rho = \frac{9}{12} = 0{,}75$$

$$W_q = \frac{0{,}75}{12 - 9} \text{ h} = 15 \text{ min}$$

$$L_q = \frac{0{,}5625}{0{,}25} = 2{,}25$$

Pour $\lambda = 11$ :

$$\rho = \frac{11}{12} \approx 0{,}917$$

$$W_q \approx \frac{0{,}917}{12 - 11} \text{ h} \approx 55 \text{ min}$$

$$L_q \approx \frac{0{,}840}{0{,}083} \approx 10{,}1$$

La charge a été multipliée par $11 / 6 \approx 1{,}8$, et l'attente par $55 / 5 = 11$.

::: demonstration

**Données.** $\mu = 12$ pièces par heure ; $\lambda = 6$, puis $9$, puis $11$.

**Raisonnement.** Raisonnement par disjonction de cas : on applique la formule de l'attente pour chacune des trois cadences.

Pour chaque $\lambda$, on calcule l'occupation :

$$\rho = \frac{\lambda}{12}$$

L'attente se lit sur l'avance du poste :

$$W_q = \frac{\rho}{12 - \lambda}$$

Pour $\lambda = 11$, on remplace :

$$W_q = \frac{11 / 12}{1} \approx 0{,}917 \text{ h}$$

On convertit en minutes :

$$0{,}917 \times 60 \approx 55$$

On compare au cas $\lambda = 6$, où $W_q = 0{,}5 / 6$ h $= 5$ min :

$$\frac{55}{5} = 11$$

**Conclusion.** L'attente vaut 5, 15 et 55 minutes : une charge ≈ 1,8 fois plus grande donne une attente 11 fois plus longue.

:::

```python run
MINUTES_PER_HOUR = 60
service_rate = 12                    # pièces par heure

for arrival_rate in (6, 9, 11):
    rho = arrival_rate / service_rate
    wait_hours = rho / (service_rate - arrival_rate)
    wait_minutes = wait_hours * MINUTES_PER_HOUR
    queue_length = rho ** 2 / (1 - rho)
    print(f"λ = {arrival_rate:2} : ρ = {rho:.3f}, "
          f"Wq = {wait_minutes:.0f} min, Lq = {queue_length:.2f}")
```

![Exercice 1 : attente Wq selon λ pour un poste à 12 pièces par heure ; 5 minutes à λ = 6, 15 minutes à λ = 9, 55 minutes à λ = 11, la courbe part à l'infini à λ = 12](img/fa-graphe-ex1.svg)

**Sur le graphe.**

- **Points vert et orange.** 5 et 15 minutes, dans la partie presque plate de la courbe.
- **Point rouge.** 55 minutes, déjà sur la paroi.
- **Droite rouge en tirets.** $\lambda = \mu = 12$ : l'attente y devient infinie.
- **Interprétation.** Plus on s'approche de la droite, plus chaque pièce de plus coûte cher en attente.

## Exercice 2 — Former le contrôleur, et quand

Reprendre le poste actuel : $\lambda = 8$ et $\mu = 10$ pièces par heure. Une pièce qui attend retarde l'assemblage ; on estime ce retard à 25 € par pièce en file et par heure. Une formation porterait $\mu$ à 12 par heure, pour un coût de 5 € par heure de travail.

1. Quel est le coût horaire de l'attente aujourd'hui ?
2. Que devient-il avec la formation ? La formation est-elle rentable ?
3. La production va passer à $\lambda = 9{,}5$ pièces par heure. Comparer les attentes avec et sans formation.

**Solution**

1. Il y a en moyenne $L_q = 3{,}2$ pièces en file, donc :

$$25 \times 3{,}2 = 80 \text{ € par heure}$$

2. Avec $\mu = 12$ :

$$\rho = \frac{8}{12} \approx 0{,}667$$

$$L_q \approx \frac{0{,}444}{0{,}333} \approx 1{,}33 \text{ pièce}$$

$$25 \times 1{,}33 \approx 33 \text{ € par heure}$$

Le gain est de $80 - 33{,}3 \approx 47$ € par heure, pour 5 € par heure de formation : elle est largement rentable.

3. Sans formation, $\rho = 9{,}5 / 10 = 0{,}95$ :

$$W_q = \frac{0{,}95}{10 - 9{,}5} = 1{,}9 \text{ h} = 114 \text{ min}$$

$$L_q = \frac{0{,}9025}{0{,}05} \approx 18 \text{ pièces, soit} \approx 451 \text{ € par heure}$$

Avec formation, $\rho = 9{,}5 / 12 \approx 0{,}792$ :

$$W_q \approx \frac{0{,}792}{12 - 9{,}5} \approx 0{,}317 \text{ h} \approx 19 \text{ min}$$

$$L_q \approx \frac{0{,}627}{0{,}208} \approx 3{,}0 \text{ pièces, soit} \approx 75 \text{ € par heure}$$

Sans formation, l'atelier s'enfonce ; avec elle, la montée en cadence passe. La formation doit être faite **avant** la hausse de cadence.

::: demonstration

**Données.** $\lambda = 8$ puis $9{,}5$ ; $\mu = 10$ sans formation, $12$ avec ; 25 € par pièce en file et par heure.

**Raisonnement.** Raisonnement par disjonction de cas : sans puis avec formation, à la cadence actuelle puis à la cadence augmentée.

Le coût horaire de l'attente est le coût unitaire fois la file :

$$K = 25 \, L_q = 25 \, \frac{\rho^2}{1 - \rho}$$

À $\lambda = 8$ sans formation, $\rho = 0{,}8$ :

$$K = 25 \times 3{,}2 = 80$$

À $\lambda = 8$ avec formation, $\rho = 2/3$ :

$$K = 25 \times \frac{4/9}{1/3} = 25 \times \frac{4}{3} \approx 33$$

Le gain horaire est comparé au coût de la formation :

$$80 - 33{,}3 \approx 47 > 5$$

À $\lambda = 9{,}5$ sans formation, $\rho = 0{,}95$ :

$$K = 25 \times \frac{0{,}9025}{0{,}05} \approx 451$$

À $\lambda = 9{,}5$ avec formation, $\rho = 9{,}5 / 12$ :

$$K \approx 25 \times \frac{0{,}627}{0{,}208} \approx 75$$

**Conclusion.** La formation fait gagner ≈ 47 € par heure aujourd'hui et ≈ 376 € par heure après la hausse de cadence : elle est rentable, et doit précéder la hausse.

:::

```python run
COST_PER_PIECE_HOUR = 25             # € par pièce en file et par heure
RATE_WITHOUT_TRAINING = 10           # contrôles par heure
RATE_WITH_TRAINING = 12


def waiting_cost(arrival_rate, service_rate):
    """Coût horaire de l'attente, en euros par heure."""
    rho = arrival_rate / service_rate
    if rho >= 1:
        return float("inf")          # la file grandit sans fin
    queue_length = rho ** 2 / (1 - rho)
    return COST_PER_PIECE_HOUR * queue_length


for arrival_rate in (8, 9.5):
    cost_without = waiting_cost(arrival_rate, RATE_WITHOUT_TRAINING)
    cost_with = waiting_cost(arrival_rate, RATE_WITH_TRAINING)
    saving = cost_without - cost_with
    print(f"λ = {arrival_rate} : sans formation {cost_without:.0f} €/h, "
          f"avec {cost_with:.0f} €/h, écart {saving:.0f} €/h")
```

![Exercice 2 : coût horaire de l'attente, 25 € par pièce en file et par heure, selon la cadence d'arrivée ; sans formation (μ = 10) 80 € à 8 par heure et ≈ 451 € à 9,5 ; avec formation (μ = 12) ≈ 33 € à 8 et ≈ 75 € à 9,5](img/fa-graphe-ex2.svg)

**Sur le graphe.**

- **À $\lambda = 8$.** Les deux courbes sont encore proches : 80 € en rouge, ≈ 33 € en vert.
- **À $\lambda = 9{,}5$.** La courbe rouge, presque verticale, est à ≈ 451 € ; la verte n'est qu'à ≈ 75 €.
- **Interprétation.** L'écart passe de ≈ 47 € à ≈ 376 € par heure : la formation vaut d'autant plus que la charge monte.

## Exercice 3 — Le goulot de la ligne (exercice pivot : gestion de production)

Une ligne enchaîne trois postes : détourage ($\mu = 15$ pièces par heure), perçage ($\mu = 10$) et contrôle ($\mu = 12$). Il entre $\lambda = 8$ pièces par heure. On admet que chaque poste se comporte comme une file M/M/1 qui reçoit les mêmes 8 pièces par heure.

![La ligne : les pièces entrent à 8 par heure, passent au détourage (15 par heure), attendent devant le perçage (10 par heure), puis au contrôle (12 par heure) avant de sortir ; quel poste freine la ligne ?](img/fa-ligne.svg)

1. Calculer l'occupation et la file de chaque poste. Où est le goulot ?
2. Combien de temps une pièce met-elle en moyenne pour traverser la ligne ?
3. Un outillage porte le perçage à 12 pièces par heure. Que deviennent sa file et le temps de traversée ?

**Solution**

1. Les occupations :

$$\rho_{\text{dét}} = \frac{8}{15} \approx 0{,}53$$

$$\rho_{\text{per}} = \frac{8}{10} = 0{,}8$$

$$\rho_{\text{con}} = \frac{8}{12} \approx 0{,}67$$

Les files :

$$L_q \approx \frac{0{,}284}{0{,}467} \approx 0{,}6$$

$$L_q = \frac{0{,}64}{0{,}2} = 3{,}2$$

$$L_q \approx \frac{0{,}444}{0{,}333} \approx 1{,}3$$

Le goulot est le perçage : son $\rho$ est le plus grand, et c'est devant lui que la file est la plus longue. Sur le terrain, on confirme en comptant les pièces qui attendent devant chaque poste.

2. Le temps passé à chaque poste, file et travail compris, est $W = 1 / (\mu - \lambda)$ :

$$W = \frac{1}{15 - 8} + \frac{1}{10 - 8} + \frac{1}{12 - 8} = \frac{1}{7} + \frac{1}{2} + \frac{1}{4} \approx 0{,}893 \text{ h} \approx 54 \text{ min}$$

Le perçage prend à lui seul 30 de ces ≈ 54 minutes.

3. Avec $\mu = 12$ au perçage, il ressemble au contrôle :

$$\rho = \frac{8}{12} \approx 0{,}67$$

$$L_q \approx 1{,}3$$

$$W = \frac{1}{7} + \frac{1}{4} + \frac{1}{4} \approx 0{,}643 \text{ h} \approx 39 \text{ min}$$

Le temps de traversée baisse de 15 minutes. Accélérer le détourage, déjà peu chargé, n'aurait presque rien changé : c'est le goulot qu'il faut améliorer en premier.

::: demonstration

**Données.** $\lambda = 8$ ; détourage $\mu = 15$, perçage $\mu = 10$ puis $12$, contrôle $\mu = 12$.

**Raisonnement.** Démonstration directe : le plus grand taux d'occupation désigne le goulot, puis on additionne les temps passés aux trois postes.

Le goulot est le poste au $\rho$ le plus grand. On compare les trois occupations :

$$\frac{8}{15} < \frac{8}{12} < \frac{8}{10}$$

Le temps passé à un poste est $W = 1 / (\mu - \lambda)$. La traversée est la somme des trois :

$$W_{\text{ligne}} = \frac{1}{15 - 8} + \frac{1}{10 - 8} + \frac{1}{12 - 8}$$

On calcule chaque terme :

$$W_{\text{ligne}} = \frac{1}{7} + \frac{1}{2} + \frac{1}{4} \approx 0{,}893 \text{ h}$$

Avec le perçage à 12 par heure, le deuxième terme devient $1/4$ :

$$W_{\text{ligne}} = \frac{1}{7} + \frac{1}{4} + \frac{1}{4} \approx 0{,}643 \text{ h}$$

On convertit l'écart en minutes :

$$(0{,}893 - 0{,}643) \times 60 \approx 15$$

**Conclusion.** Le perçage est le goulot ; le porter à 12 pièces par heure fait passer la traversée de ≈ 54 à ≈ 39 minutes.

:::

```python run
MINUTES_PER_HOUR = 60
arrival_rate = 8                     # pièces par heure
service_rates = {"détourage": 15, "perçage": 10, "contrôle": 12}


def crossing_time(rates):
    """Temps passé dans la ligne, file et travail compris, en minutes."""
    if any(rate <= arrival_rate for rate in rates.values()):
        return float("inf")          # un poste ne suit pas les arrivées
    hours = sum(1 / (rate - arrival_rate) for rate in rates.values())
    return MINUTES_PER_HOUR * hours


for station, rate in service_rates.items():
    print(f"{station} : rho = {arrival_rate / rate:.2f}")
print(f"traversée : {crossing_time(service_rates):.0f} min")
service_rates["perçage"] = 12
print(f"perçage à 12/h : {crossing_time(service_rates):.0f} min")
```

![Exercice 3 : à gauche, occupation de chaque poste, détourage ≈ 0,53, perçage 0,8, contrôle ≈ 0,67 ; à droite, pièces en attente, ≈ 0,6, 3,2 et ≈ 1,3 ; tirets verts : le perçage passé à 12 par heure descend à ρ ≈ 0,67 et Lq ≈ 1,3 ; traversée de la ligne : ≈ 54 minutes, puis ≈ 39 minutes](img/fa-graphe-ex3.svg)

**Sur le graphe.**

- **Barre rouge.** Le perçage est le plus haut dans les deux dessins : 0,8 d'occupation, 3,2 pièces en attente.
- **Tirets verts.** Le perçage amélioré descend au niveau du contrôle : ≈ 0,67 et ≈ 1,3 pièce.
- **Interprétation.** La ligne ne compte plus un poste nettement au-dessus des autres.

Le programme suivant simule 100 000 pièces au poste de contrôle ($\lambda = 8$, $\mu = 10$) et compare l'attente moyenne obtenue à la formule.

```python run
import random

MINUTES_PER_HOUR = 60
PIECE_COUNT = 100_000
SEED = 1                             # le même tirage à chaque exécution
arrival_rate = 8                     # arrivées par heure
service_rate = 10                    # contrôles par heure

rng = random.Random(SEED)
arrival_time = 0.0
server_free_at = 0.0
waits = []
for _ in range(PIECE_COUNT):
    arrival_time += rng.expovariate(arrival_rate)    # prochaine arrivée
    start = max(arrival_time, server_free_at)        # contrôleur libre ?
    waits.append(start - arrival_time)               # temps dans la file
    server_free_at = start + rng.expovariate(service_rate)

simulated_wait = MINUTES_PER_HOUR * sum(waits) / len(waits)
rho = arrival_rate / service_rate
theoretical_wait = MINUTES_PER_HOUR * rho / (service_rate - arrival_rate)
print("attente simulée :", round(simulated_wait, 1), "min")
print("attente théorique :", round(theoretical_wait, 1), "min")
```

La simulation donne ≈ 23,5 minutes, la formule 24 minutes : sur un grand nombre de pièces, le hasard se moyenne et retrouve la théorie.

# Ce qu'il faut retenir

- L'occupation du serveur décide de tout ; elle doit rester sous 1.
  - $\boldsymbol{\rho = \dfrac{\lambda}{\mu} < 1}$
- Le nombre moyen de pièces en attente explose quand $\rho$ approche 1.
  - $\boldsymbol{L_q = \dfrac{\rho^2}{1 - \rho}}$
- Le temps d'attente se déduit par la loi de Little.
  - $\boldsymbol{L_q = \lambda \, W_q}$
  - $\boldsymbol{W_q = \dfrac{\rho}{\mu - \lambda}}$
- Le temps passé à un poste, contrôle compris, est l'inverse de l'avance du poste.
  - $\boldsymbol{W = \dfrac{1}{\mu - \lambda}}$
- $\lambda$ et $\mu$ sont des cadences dans la même unité. Le goulot d'une ligne est le poste au $\rho$ le plus grand : c'est lui qu'on améliore en premier.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si un poste tient | $\rho = \lambda / \mu < 1$ | Les formules |
| Prévoir la longueur de la file | $L_q = \rho^2 / (1 - \rho)$ | Les formules |
| Prévoir l'attente | $W_q = \rho / (\mu - \lambda)$, ou $W_q = L_q / \lambda$ | Les formules |
| Comparer un ou deux serveurs | M/M/2 : $L_q = 2\rho^3 / (1 - \rho^2)$ avec $\rho = \lambda / (2\mu)$ | Exemple travaillé |
| Décider d'investir | coût de l'attente contre coût du moyen | Exercice 2 |
| Trouver le goulot d'une ligne | le poste au $\rho$ maximal ; traversée $\sum 1 / (\mu_i - \lambda)$ | Exercice 3 |

# Ressources et liens

- [Vidéos : files d'attente M/M/1, temps d'attente (YouTube)](https://www.youtube.com/results?search_query=file+d%27attente+M%2FM%2F1+temps+d%27attente)
- [Vidéos : loi de Little, explication (YouTube)](https://www.youtube.com/results?search_query=loi+de+Little+file+d%27attente)
- [Vidéos : goulot d'étranglement, théorie des contraintes (YouTube)](https://www.youtube.com/results?search_query=goulot+d%27%C3%A9tranglement+th%C3%A9orie+des+contraintes)
- [Wikipédia, théorie des files d'attente](https://fr.wikipedia.org/wiki/Th%C3%A9orie_des_files_d%27attente)
- [Wikipédia, file M/M/1](https://fr.wikipedia.org/wiki/File_M/M/1)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
