---
titre: Files d'attente : dimensionner un poste de contrôle
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, files d'attente, M/M/1, taux d'occupation, loi de Little, goulot, dimensionnement]
ordre: 10
resume: Les pièces arrivent au hasard et chaque contrôle dure un temps au hasard. Tant que le poste est peu chargé, tout va bien ; près de 100 % de charge, la file explose. La file M/M/1 chiffre cette attente et dit quand ajouter un poste ou accélérer le goulot.
---

> **Fil rouge 6 (graphes & réseaux), clôture du fil** · **Vient de** : [gestion des stocks et lot de Wilson](gestion-stocks-wilson.md) (un compromis entre deux coûts) · [la loi exponentielle](../fil-4-statistiques/fiabilite.md) (fil 4, les durées au hasard) · [programmation linéaire](programmation-lineaire.md) · **Sert à** : dimensionner un poste de contrôle, une machine partagée, une flotte d'outillages ; trouver le goulot d'une ligne ; [le Lean et la loi de Little](../../management-de-projet/fil-3-qualite-lean/lean.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel » (flux, goulot, dimensionnement des postes) ; outils de probabilités des ressources de mathématiques (loi exponentielle, moyenne) · la théorie des files d'attente est un approfondissement de ces ressources

# Ce que la notion représente

## Le hasard fabrique des files

Au poste de contrôle qualité, il arrive en moyenne 8 pièces par heure, et le contrôleur sait en contrôler 10 par heure. Sur le papier, il a de la marge : il est occupé 80 % du temps. Pourtant, il y a souvent 3 ou 4 pièces qui attendent devant lui.

La raison est le **hasard**. Les pièces n'arrivent pas toutes les 7,5 minutes pile : parfois trois arrivent coup sur coup, puis plus rien pendant un quart d'heure. Le contrôle ne dure pas exactement 6 minutes : une pièce douteuse demande un second mesurage.

Quand une rafale d'arrivées tombe sur un contrôle long, une file se forme. Le contrôleur ne peut pas rattraper plus tard le temps qu'il a perdu à attendre quand il n'y avait rien.

![Le poste de contrôle : à gauche, les pièces arrivent au hasard, 8 par heure en moyenne ; au milieu, elles attendent dans la file ; à droite, le contrôleur en traite 10 par heure en moyenne ; son occupation vaut ρ = 8 / 10 = 0,8](img/fa-poste.svg)

::: facile
8 pièces arrivent par heure au contrôle.
Le contrôleur peut en contrôler 10 par heure.
Pourtant, une **file d'attente** se forme parfois.
La raison est le **hasard**.
Parfois, plusieurs pièces arrivent en même temps.
:::

## Un tirage de quatre heures

Le dessin suivant montre quatre heures tirées au hasard avec ces cadences moyennes. Le nombre de pièces au poste monte et descend sans cesse : il atteint 7 pièces vers la deuxième heure, puis le poste se vide plusieurs fois.

Sur ce tirage, 33 pièces sont arrivées et le contrôleur a été occupé 79 % du temps, très près des 80 % prévus.

![Quatre heures tirées au hasard, 8 arrivées et 10 contrôles par heure en moyenne : le nombre de pièces au poste monte jusqu'à 7 puis redescend ; la bande du bas montre le contrôleur occupé (violet) 79 % du temps ; 33 pièces sont arrivées](img/fa-simulation.svg)

::: facile
Le dessin montre 4 heures tirées au hasard.
Le nombre de pièces monte et descend.
Le contrôleur travaille environ 80 % du temps.
:::

## Le modèle M/M/1

Le modèle le plus simple s'appelle **M/M/1** :

- le premier M dit que les arrivées sont au hasard : le temps entre deux arrivées suit la [loi exponentielle](../fil-4-statistiques/fiabilite.md) de paramètre $\lambda$, comme la durée de vie d'un composant en vie utile ;
- le second M dit que la durée d'un contrôle suit aussi une loi exponentielle, de paramètre $\mu$ ;
- le 1 dit qu'il y a un seul serveur (un contrôleur, une machine).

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

> **À retenir** : tout dépend de l'occupation $\rho = \lambda / \mu$. Il faut $\rho < 1$, sinon la file grandit sans fin. Et même avant 1, l'attente ne grandit pas en proportion de la charge : elle explose quand $\rho$ s'approche de 1.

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
- **Interprétation.** Dans le tirage de quatre heures, la bande violette couvre 79 % de la durée ; les trous blancs sont ces moments libres.

## Le nombre de pièces en attente

On admet que, pour une file M/M/1, le nombre $n$ de pièces au poste suit une loi géométrique :

$$P(n) = (1 - \rho) \, \rho^n$$

La probabilité que le poste soit vide est $P(0) = 1 - \rho$ : c'est bien la part du temps où le serveur est libre. On en déduit le nombre moyen de pièces au poste, $L$, puis la file seule, $L_q$ :

$$L = \frac{\rho}{1 - \rho}$$

$$L_q = L - \rho = \frac{\rho^2}{1 - \rho}$$

::: demonstration De L à Lq

**Données.** $P(n) = (1 - \rho) \rho^n$ pour $n = 0, 1, 2, \dots$, avec $0 < \rho < 1$.

**Raisonnement.** Démonstration directe : la moyenne de la loi géométrique donne $L$, puis on retire la pièce en cours de service.

La moyenne d'une loi géométrique de ce type vaut :

$$L = \sum_{n \geq 0} n \, (1 - \rho) \, \rho^n = \frac{\rho}{1 - \rho}$$

Le serveur contient une pièce quand il travaille, donc $\rho$ pièce en moyenne. La file seule contient le reste :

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
- **Résultat.** $L_q = 0{,}5$ ; $3{,}2$ ; $8{,}1$ ; $18$ pièces.
- **Interprétation.** L'occupation est multipliée par $0{,}95 / 0{,}5 = 1{,}9$, mais la file par $18 / 0{,}5 = 36$.

![Nombre moyen de pièces en attente Lq selon l'occupation ρ : 0,5 pièce à ρ = 0,5 ; 3,2 à 0,8 ; 8,1 à 0,9 ; 18 à 0,95 ; la courbe monte à l'infini quand ρ approche 1 ; au-delà de 0,9, la zone rouge](img/fa-rho.svg)

## Le temps d'attente et la loi de Little

La **loi de Little** relie un nombre de pièces et un temps : le nombre moyen de pièces dans un système est la cadence d'arrivée fois le temps moyen qu'elles y passent. On l'applique à la file seule, puis au poste entier :

$$L_q = \lambda \, W_q$$

$$L = \lambda \, W$$

On en tire les temps :

$$W_q = \frac{L_q}{\lambda} = \frac{\rho}{\mu - \lambda}$$

$$W = \frac{L}{\lambda} = \frac{1}{\mu - \lambda}$$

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

$$W_q = \frac{0{,}889}{9 - 8} \approx 0{,}889 \text{ h} \approx 53 \text{ min}$$

$$L_q = \frac{0{,}889^2}{1 - 0{,}889} \approx \frac{0{,}790}{0{,}111} \approx 7{,}1 \text{ pièces}$$

La cadence n'a baissé que de 10 %, mais l'attente a plus que doublé : la tâche en plus est refusée.

**Étape 3, deux bornes et une file commune.** Avec deux serveurs, chacun reçoit la moitié du flux : son occupation est $\rho = \lambda / (2\mu)$. Pour cette file à deux serveurs (M/M/2), on admet la formule :

$$\rho = \frac{8}{2 \times 10} = 0{,}4$$

$$L_q = \frac{2 \rho^3}{1 - \rho^2} = \frac{2 \times 0{,}064}{1 - 0{,}16} = \frac{0{,}128}{0{,}84} \approx 0{,}15 \text{ pièce}$$

$$W_q = \frac{L_q}{\lambda} = \frac{0{,}152}{8} \approx 0{,}019 \text{ h} \approx 1{,}1 \text{ min}$$

**Étape 4, décider.** La seconde borne fait presque disparaître la file, mais chaque borne n'est occupée que 40 % du temps. Il reste à comparer le prix de la borne au prix de l'attente gagnée : c'est le même arbitrage que pour le lot de Wilson.

![Exemple : attente moyenne Wq pour les trois choix, 24 minutes pour le poste actuel (μ = 10), 53 minutes pour le contrôleur ralenti (μ = 9), 1,1 minute avec deux bornes ; pièces en attente Lq : 3,2, 7,1 et 0,15](img/fa-graphe-ex.svg)

**Sur le graphe.**

- **Barre violette.** Le poste actuel : 24 minutes.
- **Barre rouge.** 53 minutes, pour une baisse de cadence de 10 % seulement.
- **Barre verte.** 1,1 minute : avec deux bornes, une pièce n'attend presque jamais.
- **Interprétation.** Le cadre de droite redit les trois situations en pièces en attente : 3,2, 7,1 et 0,15.

# Pièges classiques

> **Piège classique** : croire qu'un poste chargé à 90 % « passe encore ». De 0,8 à 0,9, la file passe de 3,2 à 8,1 pièces, 2,5 fois plus ; de 0,9 à 0,95, elle est encore multipliée par 2,2, jusqu'à 18 pièces. Au-delà de 90 %, un aléa de quelques minutes devient des heures de file.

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

$$W_q = \frac{0{,}917}{12 - 11} \text{ h} \approx 55 \text{ min}$$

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

**Conclusion.** L'attente vaut 5, 15 et 55 minutes : une charge 1,8 fois plus grande donne une attente 11 fois plus longue.

:::

```python run
mu = 12
for lam in (6, 9, 11):
    rho = lam / mu
    w_q = rho / (mu - lam) * 60
    l_q = rho ** 2 / (1 - rho)
    print(f"λ = {lam:2} : ρ = {rho:.3f}, Wq = {w_q:.0f} min, Lq = {l_q:.2f}")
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

$$L_q = \frac{0{,}444}{0{,}333} \approx 1{,}33 \text{ pièce}$$

$$25 \times 1{,}33 \approx 33 \text{ € par heure}$$

Le gain est de $80 - 33 = 47$ € par heure, pour 5 € par heure de formation : elle est largement rentable.

3. Sans formation, $\rho = 9{,}5 / 10 = 0{,}95$ :

$$W_q = \frac{0{,}95}{10 - 9{,}5} = 1{,}9 \text{ h} = 114 \text{ min}$$

$$L_q = \frac{0{,}9025}{0{,}05} \approx 18 \text{ pièces, soit } 451 \text{ € par heure}$$

Avec formation, $\rho = 9{,}5 / 12 \approx 0{,}792$ :

$$W_q = \frac{0{,}792}{12 - 9{,}5} \approx 0{,}317 \text{ h} \approx 19 \text{ min}$$

$$L_q \approx \frac{0{,}627}{0{,}208} \approx 3{,}0 \text{ pièces, soit } 75 \text{ € par heure}$$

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

$$80 - 33 = 47 > 5$$

À $\lambda = 9{,}5$ sans formation, $\rho = 0{,}95$ :

$$K = 25 \times \frac{0{,}9025}{0{,}05} \approx 451$$

À $\lambda = 9{,}5$ avec formation, $\rho = 9{,}5 / 12$ :

$$K = 25 \times \frac{0{,}627}{0{,}208} \approx 75$$

**Conclusion.** La formation fait gagner 47 € par heure aujourd'hui et 376 € par heure après la hausse de cadence : elle est rentable, et doit précéder la hausse.

:::

```python run
def cout_attente(lam, mu, prix=25):
    rho = lam / mu
    return prix * rho ** 2 / (1 - rho)


for lam in (8, 9.5):
    sans, avec = cout_attente(lam, 10), cout_attente(lam, 12)
    print(f"λ = {lam} : sans formation {sans:.0f} €/h, avec {avec:.0f} €/h, écart {sans - avec:.0f} €/h")
```

![Exercice 2 : coût horaire de l'attente, 25 € par pièce en file et par heure, selon la cadence d'arrivée ; sans formation (μ = 10) 80 € à 8 par heure et 451 € à 9,5 ; avec formation (μ = 12) 33 € à 8 et 75 € à 9,5](img/fa-graphe-ex2.svg)

**Sur le graphe.**

- **À $\lambda = 8$.** Les deux courbes sont encore proches : 80 € en rouge, 33 € en vert.
- **À $\lambda = 9{,}5$.** La courbe rouge, presque verticale, est à 451 € ; la verte n'est qu'à 75 €.
- **Interprétation.** L'écart passe de 47 € à 376 € par heure : la formation vaut d'autant plus que la charge monte.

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

Le perçage prend à lui seul 30 de ces 54 minutes.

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

**Conclusion.** Le perçage est le goulot ; le porter à 12 pièces par heure fait passer la traversée de 54 à 39 minutes.

:::

```python run
lam = 8                                  # pièces par heure
postes = {"détourage": 15, "perçage": 10, "contrôle": 12}


def traversee(cadences):
    """Temps passé dans la ligne, en minutes."""
    return 60 * sum(1 / (mu - lam) for mu in cadences.values())


for nom, mu in postes.items():
    print(f"{nom} : rho = {lam / mu:.2f}")
print(f"traversée : {traversee(postes):.0f} min")
postes["perçage"] = 12
print(f"perçage à 12/h : {traversee(postes):.0f} min")
```

![Exercice 3 : à gauche, occupation de chaque poste, détourage 0,53, perçage 0,8, contrôle 0,67 ; à droite, pièces en attente, 0,6, 3,2 et 1,3 ; tirets verts : le perçage passé à 12 par heure descend à ρ = 0,67 et Lq = 1,3 ; traversée de la ligne : 54 minutes, puis 39 minutes](img/fa-graphe-ex3.svg)

**Sur le graphe.**

- **Barre rouge.** Le perçage est le plus haut dans les deux dessins : 0,8 d'occupation, 3,2 pièces en attente.
- **Tirets verts.** Le perçage amélioré descend au niveau du contrôle : 0,67 et 1,3 pièce.
- **Interprétation.** La ligne ne compte plus un poste nettement au-dessus des autres.

Le programme suivant simule 100 000 pièces au poste de contrôle ($\lambda = 8$, $\mu = 10$) et compare l'attente moyenne obtenue à la formule.

```python run
import random

lam, mu = 8, 10          # arrivées et contrôles par heure
rng = random.Random(1)
t, libre, attentes = 0.0, 0.0, []
for _ in range(100_000):
    t += rng.expovariate(lam)          # prochaine arrivée
    debut = max(t, libre)              # le contrôleur est-il libre ?
    attentes.append(debut - t)         # temps passé dans la file
    libre = debut + rng.expovariate(mu)

rho = lam / mu
print("attente simulée :", round(60 * sum(attentes) / len(attentes), 1), "min")
print("attente théorique :", round(60 * rho / (mu - lam), 1), "min")
```

La simulation donne 23,5 minutes, la formule 24 minutes : sur un grand nombre de pièces, le hasard se moyenne et retrouve la théorie.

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
