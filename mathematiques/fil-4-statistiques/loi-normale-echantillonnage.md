---
id: Timmy-MAT-STA-LNOR-001
titre: Loi normale et échantillonnage
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F115, loi normale, échantillonnage, standardisation, tolérance]
ordre: 4
resume: La courbe en cloche de la loi normale, modèle des cotes d'un processus stable ; la standardisation, qui ramène tout à la loi N(0 ; 1) ; et l'échantillonnage, où la moyenne de n pièces varie √n fois moins qu'une pièce.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md), [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [estimation et tests](estimation-tests-hypothese.md), [MSP et capabilité](msp-capabilite.md), [fiabilité](fiabilite.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (probabilités, statistiques) ; repère : fiche F115 (probabilités : loi normale, approximation de la loi binomiale, distribution d'échantillonnage de la moyenne) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## La cloche des cotes usinées

<!-- zone-niveau cloche-des-cotes : Première → BAC+1 -->
::: niveau Première
Une machine bien réglée ne donne pas deux fois la même cote. On mesure des centaines de pièces et on range les cotes en classes de même largeur : l'histogramme des effectifs a la forme d'une **cloche**. Beaucoup de pièces sont près du réglage, de moins en moins en s'éloignant, presque aucune très loin.

Cette forme vient de nombreuses petites causes qui s'ajoutent : vibrations, température, usure de l'outil. Le modèle de cette cloche s'appelle la **loi normale** ; on l'étudie en première année d'études supérieures (BUT).
:::

::: niveau Terminale
Une machine bien réglée ne donne pas deux fois la même cote. L'histogramme de centaines de cotes a la forme d'une **cloche** : beaucoup de pièces près du réglage, presque aucune très loin.

L'écart au réglage est une **somme de variables aléatoires** indépendantes : vibrations, température, usure de l'outil, jeu des glissières. Une telle somme suit presque toujours la même cloche, la **loi normale**. Cette loi n'est pas au programme de terminale : elle est étudiée en BUT.
:::

::: niveau BAC+1
Une machine bien réglée ne donne pas deux fois la même cote. On mesure des centaines de pièces et on trace leur histogramme :

- **Forme.** Une cloche : beaucoup de pièces près du réglage, de moins en moins en s'éloignant, presque aucune très loin.
- **Cause.** La variation est la somme de nombreuses petites causes indépendantes : vibrations, température, usure de l'outil, jeu des glissières.
- **Nom.** C'est la **loi normale**, ou « courbe de Gauss ».
:::

**Programme.** La loi normale n'est plus au programme de la spécialité mathématiques de terminale générale (programme de 2019) : ce cours est donc un cours de première année de BUT (fiche F115), qui s'appuie sur la loi binomiale et l'intégrale vues au lycée.

::: facile
Une machine fait des pièces un peu différentes.
On dessine les mesures de beaucoup de pièces.
Le dessin a la forme d'une **cloche**.
Beaucoup de pièces sont près du réglage.
Cette loi s'appelle la **loi normale**.
:::

## Deux paramètres : μ et σ

<!-- zone-niveau deux-parametres : Première → BAC+1 -->
::: niveau Première
La cloche est décrite par deux nombres, ceux d'une variable aléatoire : l'**espérance** $\mu$, qui place le sommet (le réglage de la machine), et l'**écart type** $\sigma$, racine carrée de la variance, qui règle la largeur (la dispersion, comme en [statistiques descriptives](statistiques-descriptives.md)).

Quels que soient $\mu$ et $\sigma$, environ 68 % des pièces sont à moins d'un $\sigma$ du réglage, 95 % à moins de $2\sigma$ et 99,7 % à moins de $3\sigma$.
:::

::: niveau Terminale
La cloche est décrite par l'**espérance** $\mu$ de la cote, qui place le sommet (le réglage), et par son **écart type** $\sigma$, qui règle la largeur (la dispersion, comme en [statistiques descriptives](statistiques-descriptives.md)).

L'inégalité de Bienaymé-Tchebychev garantit pour toute loi au moins 75 % des pièces à moins de $2\sigma$ du réglage. Pour la cloche, c'est bien plus : environ 68 % à moins d'un $\sigma$, 95 % à moins de $2\sigma$, 99,7 % à moins de $3\sigma$.
:::

::: niveau BAC+1
La cloche est entièrement décrite par deux nombres :

- **Moyenne $\mu$.** Elle place le sommet : c'est le réglage de la machine.
- **Écart type $\sigma$.** Il règle la largeur : c'est la dispersion naturelle du processus, comme en [statistiques descriptives](statistiques-descriptives.md).
- **Proportions.** Quels que soient $\mu$ et $\sigma$ : environ 68 % des pièces à moins d'un $\sigma$ du réglage, 95 % à moins de $2\sigma$, 99,7 % à moins de $3\sigma$.
:::

::: facile
La cloche dépend de 2 nombres.
La **moyenne** $\mu$ place le sommet.
L'**écart type** $\sigma$ donne la largeur.
Presque toutes les pièces sont entre $\mu - 3\sigma$ et $\mu + 3\sigma$.
:::

## Une probabilité est une aire

<!-- zone-niveau probabilite-aire : Première → BAC+1 -->
::: niveau Première
Une variable aléatoire vue en Première prend un nombre fini de valeurs, comme le nombre de pièces défectueuses. La cote, elle, peut prendre n'importe quelle valeur d'un intervalle : elle est **continue**.

Dessinons un histogramme où l'aire de chaque rectangle est la proportion de pièces de sa classe : l'aire totale vaut 1. En resserrant les classes, les rectangles épousent une courbe : la probabilité d'être entre deux valeurs devient l'**aire** sous la courbe.
:::

::: niveau Terminale
La cote est une grandeur **continue** : elle peut prendre n'importe quelle valeur, pas seulement des entiers comme le nombre de défectueuses de la [loi binomiale](probabilites-conditionnelles-binomiale.md).

La probabilité qu'elle tombe entre deux valeurs $a$ et $b$ est l'**aire** sous la courbe entre $a$ et $b$, c'est-à-dire une **intégrale** de $a$ à $b$, comme en terminale. L'aire totale sous la courbe vaut 1.
:::

::: niveau BAC+1
La cote est une grandeur **continue** : elle peut prendre n'importe quelle valeur, pas seulement des entiers comme le nombre de défectueuses de la [loi binomiale](probabilites-conditionnelles-binomiale.md). La probabilité qu'elle tombe entre deux valeurs est l'**aire** sous la courbe entre ces deux valeurs. L'aire totale vaut 1.
:::

::: facile
Une mesure peut prendre beaucoup de valeurs.
On cherche la probabilité d'être entre 2 valeurs.
Cette probabilité est une **aire** sous la cloche.
:::

## La moyenne d'un échantillon varie moins qu'une pièce

<!-- zone-niveau moyenne-echantillon : Première → BAC+1 -->
::: niveau Première
Si l'on prélève 4 pièces et qu'on fait leur moyenne, les écarts des pièces se compensent en partie : une pièce trop longue est souvent rattrapée par une pièce trop courte.

Cette moyenne reste centrée sur $\mu$, mais son écart type est deux fois plus petit que celui d'une pièce ; pour 16 pièces, quatre fois plus petit. C'est pour cela qu'on surveille une machine par des **moyennes d'échantillons**.
:::

::: niveau Terminale
Prélevons 4 pièces de cotes $X_1, \dots, X_4$ indépendantes, d'espérance $\mu$ et d'écart type $\sigma$. Leur moyenne $M_4$ a pour espérance $\mu$ et, par additivité de la variance, pour variance $\frac{\sigma^2}{4}$ : son écart type vaut $\frac{\sigma}{2}$.

La moyenne varie donc deux fois moins qu'une pièce ; pour 16 pièces, quatre fois moins ($\frac{\sigma}{4}$). C'est la concentration de la moyenne vue en terminale : on surveille une machine par des **moyennes d'échantillons**.
:::

::: niveau BAC+1
Si l'on prélève 4 pièces et qu'on fait leur moyenne, les écarts des pièces se compensent en partie. Cette moyenne varie autour de $\mu$, mais deux fois moins qu'une pièce isolée ; pour 16 pièces, quatre fois moins. C'est pour cela qu'on surveille une machine par des **moyennes d'échantillons**.
:::

```mermaid
flowchart TB
    C["Cotes d'un<br/>processus stable"] --> N["Cloche N(μ ; σ²)"]
    N --> A["Probabilité<br/>= aire"]
    N --> Z["Standardiser :<br/>Z = (X − μ)/σ"]
    Z --> R["Repères : 68 %,<br/>95 %, 99,7 %"]
    N --> M["Moyenne de n pièces :<br/>σ/√n"]
```

> **À retenir** : $\mu$ dit **où** la machine est réglée, $\sigma$ dit **à quel point** elle varie. Les repères $\pm\sigma$, $\pm 2\sigma$, $\pm 3\sigma$ (68 %, 95 %, 99,7 %) sont à connaître par cœur.

::: facile
On prend 4 pièces et on fait leur moyenne.
Les écarts des pièces se compensent un peu.
La moyenne de 4 pièces varie 2 fois moins qu'une pièce.
Plus on prend de pièces, plus la moyenne est stable.
:::

# Les formules

## La loi normale et ses repères

On note $X \sim \mathcal{N}(\mu \,; \sigma^2)$ : $X$ suit la loi normale de moyenne $\mu$ et d'écart type $\sigma$. Sa courbe, la **densité**, a pour équation

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}$$

et une probabilité est une aire sous cette courbe :

$$P(a \leq X \leq b) = \int_a^b f(x)\,dx$$

Les trois repères :

$$P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}683$$

$$P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}954$$

$$P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}997$$

**Ce que cela représente.**

- **Données.** La cloche et trois bandes emboîtées, de largeurs $\pm\sigma$, $\pm 2\sigma$ et $\pm 3\sigma$.
- **Méthode.** L'aire de chaque bande est une probabilité, et l'aire totale vaut $P(X \in \mathbb{R}) = 1$.
- **Résultat.** On lit les trois aires :

  $$P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}6827$$

  $$P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}9545$$

  $$P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}9973$$

- **Interprétation.** Il ne reste que ≈ 0,27 % des pièces au-delà de $\pm 3\sigma$, partagé entre les deux queues.

![La courbe en cloche avec trois bandes emboîtées autour de μ : de μ − σ à μ + σ, ≈ 68,27 % de l'aire ; de μ − 2σ à μ + 2σ, ≈ 95,45 % ; de μ − 3σ à μ + 3σ, ≈ 99,73 %](img/norm-cloche.svg)

## La standardisation

Toute loi normale se ramène à la loi normale **centrée réduite** $\mathcal{N}(0 \,; 1)$ :

$$Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0 \,; 1)$$

$$P(X \leq a) = P\left(Z \leq \frac{a - \mu}{\sigma}\right)$$

$Z$ mesure l'écart à la moyenne **en nombre d'écarts types**. Les probabilités de $Z$ se lisent dans une table, sur une calculatrice ou avec Python.

**Ce que cela représente.**

- **Données.** La cote $X \sim \mathcal{N}(25 \,; 0{,}01^2)$ et la valeur 25,015 (trait rouge).
- **Méthode.** On compte en nombre d'écarts types :

  $$z = \frac{25{,}015 - 25}{0{,}01} = 1{,}5$$

- **Résultat.** L'aire bleue à gauche du trait est la même sur les deux dessins : $P(X \leq 25{,}015) = P(Z \leq 1{,}5) \approx 0{,}9332$.
- **Interprétation.** Les deux courbes ont la même forme ; seule l'échelle de l'axe change. Une seule table suffit donc pour toutes les cloches.

![1. La cloche de X ~ N(25 ; 0,01²) en mm, aire à gauche de 25,015. 2. La cloche de Z ~ N(0 ; 1), aire à gauche de 1,5 ; les deux aires valent ≈ 0,9332](img/norm-standard.svg)

## Approfondissement : d'où vient la cloche (la binomiale quand n est grand)

Quand $n$ est grand, la loi binomiale $\mathcal{B}(n \,; p)$ est très proche de la loi normale de même moyenne et de même écart type :

$$\mu = np \qquad \sigma = \sqrt{np(1-p)}$$

**Ce que cela représente.**

- **Données.** Les bâtons de $\mathcal{B}(100 \,; 0{,}2)$ et la cloche orange $\mathcal{N}(20 \,; 4^2)$.
- **Méthode.** Mêmes paramètres : $\mu = 100 \times 0{,}2 = 20$ et $\sigma = \sqrt{100 \times 0{,}2 \times 0{,}8} = 4$.
- **Résultat.** En $k = 20$, le bâton vaut $\approx 0{,}0993$ et la cloche $\approx 0{,}0997$.
- **Interprétation.** La cloche passe presque au sommet de chaque bâton : pour $n$ grand, on peut calculer avec la loi normale.

![Les bâtons de la loi B(100 ; 0,2), de k = 4 à 36, et la cloche N(20 ; 4²) qui passe par leurs sommets ; en 20, bâton ≈ 0,0993 et cloche ≈ 0,0997](img/norm-binomiale.svg)

## L'échantillonnage

La moyenne $\bar{X}$ de $n$ pièces indépendantes d'un processus $\mathcal{N}(\mu \,; \sigma^2)$ suit la loi

$$\bar{X} \sim \mathcal{N}\left(\mu \,;\, \frac{\sigma^2}{n}\right)$$

donc son écart type est

$$\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}$$

**Ce que cela représente.**

- **Données.** Trois cloches de même centre 20,00 mm : une pièce ($\sigma = 0{,}02$ mm), la moyenne de 4 pièces, la moyenne de 16 pièces.
- **Méthode.** L'écart type de la moyenne de $n$ pièces est $\sigma / \sqrt{n}$ :

  $$\frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm} \qquad \frac{0{,}02}{\sqrt{16}} = 0{,}005 \text{ mm}$$

- **Résultat.** Chaque aire vaut $1$ : si l'écart type est divisé par $2$, la hauteur est multipliée par $2$, soit environ $20 \to 40 \to 80$.
- **Interprétation.** Une moyenne de plusieurs pièces varie beaucoup moins qu'une pièce seule.

![Trois cloches centrées en 20,00 mm : une pièce (σ = 0,02, hauteur ≈ 20), moyenne de 4 pièces (σ = 0,01, hauteur ≈ 40), moyenne de 16 pièces (σ = 0,005, hauteur ≈ 80)](img/norm-moyennes.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\mu$ | moyenne du processus | le réglage de la machine |
| $\sigma$ | écart type du processus | la dispersion naturelle |
| $f(x)$ | densité (hauteur de la cloche) | pas une probabilité : seule l'aire en est une |
| $Z$ | écart à $\mu$ en nombre de $\sigma$ | $Z = 3$ : à $3\sigma$ au-dessus du réglage |
| $\bar{X}$ | moyenne d'un échantillon de $n$ pièces | point d'une carte de contrôle |
| $\sigma / \sqrt{n}$ | écart type de $\bar{X}$ | largeur des limites de la carte |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Binomiale :<br/>compter"] --> N["Loi normale :<br/>mesurer"]
    D["Écart type σ<br/>(statistiques)"] --> N
    N --> E["Estimation, tests<br/>(BUT)"]
    N --> M["Cartes de contrôle,<br/>capabilité (BUT)"]
    N --> F["Fiabilité<br/>(BUT)"]
```

La [binomiale](probabilites-conditionnelles-binomiale.md) **comptait** des défectueuses ; la loi normale **mesure** une cote. Le pont entre les deux est la cloche que dessinent les bâtons quand $n$ est grand.

- **Statistiques.** L'écart type des [statistiques descriptives](statistiques-descriptives.md) devient le paramètre $\sigma$.
- **Estimation.** [L'estimation](estimation-tests-hypothese.md) utilise $\sigma/\sqrt{n}$ pour encadrer le réglage d'une machine.
- **MSP.** La [MSP](msp-capabilite.md) place les limites de ses cartes à $\pm 3\sigma/\sqrt{n}$ et compare $6\sigma$ à la tolérance.

# Exemple travaillé

**Une cote usinée suit $X \sim \mathcal{N}(25{,}00 \,; 0{,}01^2)$, en mm. La tolérance est de 24,97 à 25,03 mm. Quelle proportion de pièces est conforme ? Combien de pièces hors tolérance sur 10 000 ?**

**Étape 1, placer les limites en nombre d'écarts types.**

$$z_{\text{haut}} = \frac{25{,}03 - 25{,}00}{0{,}01} = 3 \qquad z_{\text{bas}} = \frac{24{,}97 - 25{,}00}{0{,}01} = -3$$

**Étape 2, lire la probabilité.** Les limites sont à $\pm 3\sigma$ :

$$P(24{,}97 \leq X \leq 25{,}03) = P(-3 \leq Z \leq 3) \approx 0{,}9973$$

**Étape 3, les pièces hors tolérance.** Il reste $1 - 0{,}9973 = 0{,}0027$, soit 0,135 % de chaque côté. Sur 10 000 pièces :

$$10\,000 \times 0{,}0027 = 27 \text{ pièces hors tolérance}$$

**Étape 4, interpréter.** Une machine centrée dont la dispersion $\pm 3\sigma$ remplit exactement la tolérance produit encore 27 rebuts pour 10 000 pièces. C'est la limite basse de ce qu'on appellera un processus **capable** au BUT.

```python run
from statistics import NormalDist
X = NormalDist(mu=25.00, sigma=0.01)
p_ok = X.cdf(25.03) - X.cdf(24.97)
print(f"conformes : {p_ok:.4%}".replace(".", ","))
print(f"hors tolérance sur 10 000 : {10000 * (1 - p_ok):.0f}")
```

![1. La cloche N(25 ; 0,01²) entre 24,955 et 25,045 mm, aire verte de ≈ 99,73 % entre les limites 24,97 et 25,03 (μ ± 3σ). 2. Zoom sur la queue droite de 25,025 à 25,045 : l'aire rouge au-delà de 25,03 vaut ≈ 0,135 %](img/norm-graphe-ex.svg)

**Sur le graphe.**

- **Aire verte.** Entre les deux traits rouges : les pièces conformes, ≈ 99,73 %.
- **Zoom.** Les queues sont invisibles à l'échelle normale ; le zoom agrandit la queue droite (densité jusqu'à 2 au lieu de 40).
- **Interprétation.** L'aire rouge apparaît alors : ≈ 0,135 % des pièces au-dessus de 25,03.

# Pièges classiques

> **Piège classique** : oublier de standardiser. On ne lit pas $P(X \leq 25{,}03)$ dans une table de $\mathcal{N}(0 \,; 1)$ : il faut d'abord calculer $z = \frac{25{,}03 - \mu}{\sigma}$. Confondre $X$ et $Z$ est l'erreur la plus fréquente du chapitre.

> **Piège n°2** : utiliser $\sigma$ là où il faut $\sigma/\sqrt{n}$. La dispersion **des pièces** est $\sigma$ ; celle de **la moyenne d'un échantillon** est $\sigma/\sqrt{n}$. Sur une carte de contrôle des moyennes, on trace les limites $\mu \pm 3\sigma/\sqrt{n}$, pas $\mu \pm 3\sigma$.

> **Piège n°3** : lire la hauteur de la courbe comme une probabilité. La densité peut valoir ≈ 40 (pour $\sigma = 0{,}01$ mm) : ce n'est pas une probabilité. Seule l'**aire** en est une.
>
> Et la loi normale suppose un processus **stable** : une machine qui dérive ne suit pas une cloche fixe. C'est justement ce que la MSP cherche à détecter.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le poids des sachets de vis

**Difficulté : 1/5**

**Énoncé.** Une ensacheuse remplit des sachets de vis. La masse $X$ d'un sachet, en grammes, suit la loi normale $\mathcal{N}(500 \,; 4^2)$.

1. Quelle proportion de sachets pèse entre 492 g et 508 g ?
2. Quelle proportion de sachets pèse plus de 512 g ?

**Solution**

1. **Entre 492 et 508 g.** Ce sont les bornes $500 \pm 2 \times 4$, soit $\mu \pm 2\sigma$ : environ 95,4 % des sachets.
2. **Plus de 512 g.** $512 = 500 + 3 \times 4 = \mu + 3\sigma$. Il reste $1 - 0{,}9973 = 0{,}0027$ hors de $\mu \pm 3\sigma$, partagé entre les deux queues : environ 0,13 % des sachets.

::: demonstration

**Données.** $X \sim \mathcal{N}(500 \,; 4^2)$, en grammes.

**On cherche.** $P(492 \leq X \leq 508)$ et $P(X > 512)$.

**Raisonnement.** Démonstration directe : on écrit les bornes en nombre d'écarts types, puis on utilise les repères de la loi normale et sa symétrie.

**Étape 1, les bornes en écarts types.** On standardise :

$$z = \frac{492 - 500}{4} = -2 \qquad z = \frac{508 - 500}{4} = 2 \qquad z = \frac{512 - 500}{4} = 3$$

**Étape 2, entre 492 et 508 g.** C'est le repère à deux écarts types :

$$P(492 \leq X \leq 508) = P(-2 \leq Z \leq 2) \approx 0{,}954$$

**Étape 3, plus de 512 g.** La cloche est symétrique : les deux queues au-delà de $\pm 3\sigma$ ont la même aire.

$$P(X > 512) = \frac{1 - P(-3 \leq Z \leq 3)}{2} \approx \frac{1 - 0{,}9973}{2} \approx 0{,}0013$$

**Conclusion.** Environ 95,4 % des sachets pèsent entre 492 et 508 g, et environ 0,13 % pèsent plus de 512 g.

:::

```python run
from statistics import NormalDist

MEAN, SD = 500, 4  # g
mass = NormalDist(MEAN, SD)


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

print(f"P(492 ≤ X ≤ 508) ≈ {fr(mass.cdf(508) - mass.cdf(492))}")
print(f"P(X > 512) ≈ {fr(1 - mass.cdf(512))}")
```

![Exercice 1 : masse X d'un sachet, loi normale de moyenne 500 g et d'écart type 4 g ; l'aire bleue, de 492 à 508 g (μ ± 2σ), vaut ≈ 0,954 ; au-delà de 512 g (μ + 3σ), l'aire orange vaut ≈ 0,0013](img/norm-sachets.svg)

**Sur le graphe.**

- **Aire bleue.** La bande de $\mu - 2\sigma$ à $\mu + 2\sigma$ porte environ 95,4 % de l'aire totale.
- **Queue orange.** Au-delà de 512 g, l'aire est si fine qu'on la devine à peine : 13 sachets sur 10 000.
- **Interprétation.** Il suffit de compter en écarts types pour lire ces proportions, sans table.

## Exercice 2 — Standardiser et lire

**Difficulté : 2/5**

$X \sim \mathcal{N}(100 \,; 4^2)$. Calculer $P(X \leq 108)$ et $P(96 \leq X \leq 104)$.

**Solution**

1. **$P(X \leq 108)$.**

   $$z = \frac{108 - 100}{4} = 2$$

   $$P(X \leq 108) = P(Z \leq 2) \approx 0{,}977$$

2. **$P(96 \leq X \leq 104)$.** Les bornes sont à

   $$z = \frac{96 - 100}{4} = -1$$

   et

   $$z = \frac{104 - 100}{4} = 1$$

   c'est la bande $\pm\sigma$.

   $$P(96 \leq X \leq 104) = P(-1 \leq Z \leq 1) \approx 0{,}683$$

::: demonstration

**Données.** $X \sim \mathcal{N}(100 \,; 4^2)$.

**On cherche.** $P(X \leq 108)$ et $P(96 \leq X \leq 104)$.

**Raisonnement.** Démonstration directe : on centre et on réduit, puis la symétrie de la loi normale centrée réduite donne l'intervalle.

**Étape 1.** On pose $Z = \frac{X - 100}{4}$, qui suit $\mathcal{N}(0 \,; 1)$. Pour $x = 108$ :

$$z = \frac{108 - 100}{4} = 2$$

donc $P(X \leq 108) = P(Z \leq 2) = \Phi(2) \approx 0{,}977$, où $\Phi$ est la fonction de répartition de $\mathcal{N}(0 \,; 1)$.

**Étape 2.** Les bornes 96 et 104 donnent $z = -1$ et $z = 1$. Par symétrie de la loi, $\Phi(-1) = 1 - \Phi(1)$, d'où :

$$P(-1 \leq Z \leq 1) = 2\,\Phi(1) - 1$$

La table (ou la calculatrice) donne $\Phi(1) \approx 0{,}8413$ :

$$P(-1 \leq Z \leq 1) \approx 2 \times 0{,}8413 - 1 \approx 0{,}683$$

**Conclusion.** $P(X \leq 108) \approx 0{,}977$ et $P(96 \leq X \leq 104) \approx 0{,}683$.

:::

```python run
from statistics import NormalDist
X = NormalDist(100, 4)
print(f"P(X ≤ 108) = {round(X.cdf(108), 3)}".replace(".", ","))
print(f"P(96 ≤ X ≤ 104) = {round(X.cdf(104) - X.cdf(96), 3)}".replace(".", ","))
```

![1. Cloche N(100 ; 4²), aire à gauche de 108 : ≈ 0,977 (z = 2). 2. Même cloche, aire entre 96 et 104 : ≈ 0,683 (z = ±1)](img/norm-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** L'aire bleue s'arrête à 108, deux écarts types au-dessus de 100 ; il ne reste que la petite queue de droite, ≈ 2,3 %.
- **À droite.** L'aire entre 96 et 104 est la bande centrale $\pm\sigma$ : ≈ 68,3 %.
- **Interprétation.** Toute probabilité normale se lit comme une aire sous la cloche.

## Exercice 3 — Surveiller une machine par des moyennes de 4 pièces

**Difficulté : 3/5**

Une machine produit des arbres $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$. Toutes les heures, on mesure 4 arbres et on calcule leur moyenne $\bar{X}$. On déclenche une alerte si $\bar{X}$ dépasse 20,03 mm.

1. Quel est l'écart type de $\bar{X}$ ? À combien d'écarts types de 20,00 se trouve la limite 20,03 ?
2. Si la machine est bien réglée, quelle est la probabilité d'une fausse alerte ?
3. Le réglage passe à 20,04 mm. Quelle est la probabilité que l'alerte se déclenche à la prochaine mesure ?

**Solution**

1. **Écart type de la moyenne.**

   $$\sigma_{\bar{X}} = \frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm} \qquad z = \frac{20{,}03 - 20{,}00}{0{,}01} = 3$$

2. **Fausse alerte.**

   $$P(\bar{X} > 20{,}03) = P(Z > 3) \approx 0{,}00135$$

   Environ une fausse alerte toutes les 740 mesures.

3. **Machine décalée.** Maintenant $\bar{X} \sim \mathcal{N}(20{,}04 \,; 0{,}01^2)$ :

   $$z = \frac{20{,}03 - 20{,}04}{0{,}01} = -1 \qquad P(\bar{X} > 20{,}03) = P(Z > -1) \approx 0{,}841$$

   Le décalage est détecté dès la première mesure dans ≈ 84 % des cas. Avec des pièces isolées ($\sigma = 0{,}02$), la même limite serait à $z = -0{,}5$, et l'alerte ne se déclencherait que dans ≈ 69 % des cas, avec bien plus de fausses alertes.

::: demonstration

**Données.** $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$ ; $\bar{X}$ est la moyenne de 4 arbres indépendants ; alerte si $\bar{X} > 20{,}03$.

**On cherche.** $\sigma_{\bar{X}}$, la probabilité de fausse alerte, puis la probabilité d'alerte quand $\mu = 20{,}04$.

**Raisonnement.** Démonstration directe, menée pour chacun des deux réglages : machine centrée, puis machine réglée à 20,04 mm.

**Étape 1.** La moyenne de $n$ variables indépendantes de même loi normale suit $\mathcal{N}\left(\mu \,; \frac{\sigma^2}{n}\right)$ :

$$\sigma_{\bar{X}} = \frac{0{,}02}{\sqrt{4}} = 0{,}01 \text{ mm}$$

**Étape 2.** Machine centrée :

$$z = \frac{20{,}03 - 20{,}00}{0{,}01} = 3$$

donc $P(\bar{X} > 20{,}03) = 1 - \Phi(3) \approx 0{,}00135$.

**Étape 3.** Machine réglée à 20,04 mm :

$$z = \frac{20{,}03 - 20{,}04}{0{,}01} = -1$$

donc $P(\bar{X} > 20{,}03) = 1 - \Phi(-1) = \Phi(1) \approx 0{,}841$.

**Conclusion.** $\sigma_{\bar{X}} = 0{,}01$ mm, la limite est à $3\sigma_{\bar{X}}$, la probabilité de fausse alerte vaut environ 0,00135, et un décalage à 20,04 mm est détecté avec une probabilité $\approx 0{,}841$.

:::

```python run
from statistics import NormalDist
sigma_mean = 0.02 / 4 ** 0.5
print(f"σ de la moyenne : {sigma_mean}".replace(".", ","))
print(f"fausse alerte : {round(1 - NormalDist(20.00, sigma_mean).cdf(20.03), 5)}".replace(".", ","))
print(f"alerte si μ = 20,04 : {round(1 - NormalDist(20.04, sigma_mean).cdf(20.03), 3)}".replace(".", ","))
print(f"avec une pièce isolée : {round(1 - NormalDist(20.04, 0.02).cdf(20.03), 3)}".replace(".", ","))
```

![Deux cloches de moyennes de 4 pièces (σ = 0,01) : centrée en 20,00 (bleu) et en 20,04 (violet) ; limite d'alerte à 20,03 ; aire violette au-delà de la limite, ≈ 84,1 % ; aire bleue au-delà, ≈ 0,135 %, invisible](img/norm-graphe-ex2.svg)

**Sur le graphe.**

- **Limite rouge.** Elle est à $3\sigma_{\bar{X}}$ au-dessus de 20,00.
- **Cloche bleue.** La machine bien réglée ne la dépasse presque jamais.
- **Cloche violette.** La machine décalée à 20,04 a son sommet au-delà de la limite : ≈ 84,1 % de son aire est à droite du trait.
- **Interprétation.** Un décalage de la machine se voit très vite sur la moyenne d'un échantillon.

## Exercice 4 — Quelle dispersion pour 99 % de pièces conformes ?

**Difficulté : 3/5**

**Énoncé.** Une cote doit valoir $50 \pm 0{,}03$ mm. La machine est centrée en 50,00 mm, et la cote suit une loi normale d'écart type $\sigma$. Le client exige au moins 99 % de pièces conformes.

1. Écrire la condition sur $\sigma$ à l'aide de la variable $Z = (X - 50) / \sigma$.
2. Trouver le réel $u$ tel que $P(-u \leq Z \leq u) = 0{,}99$, puis l'écart type maximal.
3. La machine a un écart type de 0,013 mm. Atteint-elle l'objectif ?

**Solution**

1. **Condition.** Les limites 49,97 et 50,03 correspondent à $z = \pm 0{,}03 / \sigma$ : il faut $P(-0{,}03 / \sigma \leq Z \leq 0{,}03 / \sigma) \geq 0{,}99$.
2. **Seuil.** Chaque queue doit valoir au plus 0,005, donc $u$ vérifie $P(Z \leq u) = 0{,}995$ : $u \approx 2{,}576$. D'où $\sigma \leq 0{,}03 / 2{,}576 \approx 0{,}0116$ mm.
3. **Machine réelle.** $0{,}013 > 0{,}0116$ : non. Les limites ne sont qu'à $0{,}03 / 0{,}013 \approx 2{,}31$ écarts types, et la machine ne fait qu'environ 97,9 % de pièces conformes.

::: demonstration

**Données.** Cote $50 \pm 0{,}03$ mm ; $X \sim \mathcal{N}(50 \,; \sigma^2)$ ; objectif : au moins 99 % de pièces conformes ; machine réelle : $\sigma = 0{,}013$ mm.

**On cherche.** L'écart type maximal $\sigma_{\max}$, puis la proportion conforme de la machine réelle.

**Raisonnement.** Démonstration directe : on standardise, on utilise la symétrie de la cloche, puis on inverse la fonction de répartition de $Z$.

**Étape 1, la standardisation.** Les limites deviennent :

$$z = \frac{49{,}97 - 50}{\sigma} = -\frac{0{,}03}{\sigma} \qquad z = \frac{50{,}03 - 50}{\sigma} = \frac{0{,}03}{\sigma}$$

**Étape 2, le seuil $u$.** Par symétrie, $P(-u \leq Z \leq u) = 2\,P(Z \leq u) - 1$. On veut cette probabilité égale à 0,99 :

$$2\,P(Z \leq u) - 1 = 0{,}99$$

On ajoute 1 aux deux membres, puis on divise par 2 :

$$P(Z \leq u) = 0{,}995 \quad \text{d'où} \quad u \approx 2{,}576$$

**Étape 3, l'écart type maximal.** La proportion conforme croît avec $0{,}03 / \sigma$ ; il faut donc $0{,}03 / \sigma \geq 2{,}576$ :

$$\sigma \leq \frac{0{,}03}{2{,}576} \approx 0{,}0116 \text{ mm}$$

**Étape 4, la machine réelle.** Avec $\sigma = 0{,}013$ mm, les limites sont à $0{,}03 / 0{,}013 \approx 2{,}31$ écarts types :

$$P(-2{,}31 \leq Z \leq 2{,}31) = 2\,P(Z \leq 2{,}31) - 1 \approx 0{,}979$$

**Conclusion.** Il faut $\sigma \leq 0{,}0116$ mm ; avec $\sigma = 0{,}013$ mm, la machine ne fait qu'environ 97,9 % de pièces conformes : l'objectif n'est pas atteint.

:::

```python run
from statistics import NormalDist

HALF_TOLERANCE = 0.03   # mm
TARGET = 0.99
REAL_SD = 0.013         # mm


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

z = NormalDist()
u = z.inv_cdf((1 + TARGET) / 2)
sd_max = HALF_TOLERANCE / u
k = HALF_TOLERANCE / REAL_SD
conforming = 2 * z.cdf(k) - 1
print(f"u ≈ {fr(u, 3)} ; σ maximal ≈ {fr(sd_max)} mm")
print(f"machine réelle : limites à {fr(k, 2)} σ, conformes ≈ {fr(conforming, 3)}")
print(f"objectif atteint : {'oui' if conforming >= TARGET else 'non'}")
```

![Exercice 4 : cote de 50 ± 0,03 mm, machine centrée en 50,00 ; pour 99 % de pièces conformes, les limites 49,97 et 50,03 doivent être à 2,576 σ de la moyenne, d'où σ ≈ 0,0116 mm au plus ; l'aire bleue vaut 0,99, chaque queue orange 0,005](img/norm-sigma-max.svg)

**Sur le graphe.**

- **Limites rouges.** Les cotes 49,97 et 50,03 mm, fixées par le client.
- **Aire bleue.** Avec $\sigma \approx 0{,}0116$ mm, elle vaut exactement 0,99 ; les deux queues orange se partagent le 1 % restant.
- **Interprétation.** Une machine plus dispersée élargit la cloche : les queues grossissent au-delà des limites rouges.

## Exercice 5 — Combien de pièces mesurer ?

**Difficulté : 4/5**

**Énoncé.** Une machine produit des arbres de diamètre $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$, en mm ; $\mu$ est inconnu. Pour vérifier le réglage, on mesure $n$ arbres et on calcule leur moyenne $\bar{X}$. On veut que $\bar{X}$ tombe à moins de 0,005 mm de $\mu$ avec une probabilité d'au moins 95 %.

1. Quelle est la loi de $\bar{X}$ ?
2. On admet que $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$ pour $Z \sim \mathcal{N}(0 \,; 1)$. Montrer que la condition s'écrit $1{,}96 \times 0{,}02 / \sqrt{n} \leq 0{,}005$.
3. En déduire le nombre minimal d'arbres à mesurer.
4. Le régleur mesure seulement 4 arbres. Quelle précision obtient-il, au même niveau de 95 % ?

**Solution**

1. **Loi de la moyenne.** $\bar{X} \sim \mathcal{N}(\mu \,; 0{,}02^2 / n)$, d'écart type $0{,}02 / \sqrt{n}$.
2. **Condition.** 95 % des moyennes tombent à moins de $1{,}96$ écart type de $\mu$, soit à moins de $1{,}96 \times 0{,}02 / \sqrt{n}$. Cette distance doit être d'au plus 0,005 mm.
3. **Nombre minimal.** $\sqrt{n} \geq 1{,}96 \times 0{,}02 / 0{,}005 = 7{,}84$, donc $n \geq 61{,}47$ : il faut mesurer 62 arbres.
4. **Avec 4 arbres.** $1{,}96 \times 0{,}02 / 2 = 0{,}0196$ mm : une précision environ quatre fois moins bonne.

::: demonstration

**Données.** $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; précision voulue : 0,005 mm ; niveau : 95 % ; $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$.

**On cherche.** Le nombre minimal $n$ d'arbres, puis la précision obtenue avec 4 arbres.

**Raisonnement.** Démonstration directe : loi de la moyenne d'un échantillon, standardisation, puis résolution d'une inéquation.

**Étape 1, la loi de $\bar{X}$.** La moyenne de $n$ pièces indépendantes d'un processus normal suit :

$$\bar{X} \sim \mathcal{N}\left(\mu \,;\, \frac{0{,}02^2}{n}\right) \qquad \sigma_{\bar{X}} = \frac{0{,}02}{\sqrt{n}}$$

**Étape 2, la condition.** On standardise : $Z = (\bar{X} - \mu) / \sigma_{\bar{X}}$. L'événement $|\bar{X} - \mu| \leq 1{,}96\,\sigma_{\bar{X}}$ a pour probabilité 0,95. Il faut donc :

$$1{,}96 \times \frac{0{,}02}{\sqrt{n}} \leq 0{,}005$$

**Étape 3, la résolution.** On multiplie les deux membres par $\sqrt{n} / 0{,}005$, qui est positif :

$$\sqrt{n} \geq \frac{1{,}96 \times 0{,}02}{0{,}005} = 7{,}84$$

On élève au carré, les deux membres étant positifs :

$$n \geq 7{,}84^2 = 61{,}4656$$

**Étape 4, avec 4 arbres.** On remplace $n$ par 4 :

$$1{,}96 \times \frac{0{,}02}{\sqrt{4}} = 0{,}0196 \text{ mm}$$

**Conclusion.** Il faut mesurer au moins 62 arbres ; avec 4 arbres, la moyenne n'est sûre qu'à 0,0196 mm près, au niveau de 95 %.

:::

```python run
from math import sqrt, ceil

SD = 0.02          # mm, one shaft
PRECISION = 0.005  # mm
Z_95 = 1.96
SMALL_SAMPLE = 4


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")

n_min = (Z_95 * SD / PRECISION) ** 2
n = ceil(n_min)
print(f"n ≥ {fr(n_min)} : il faut {n} arbres")
print(f"demi-largeur avec {n} arbres : {fr(Z_95 * SD / sqrt(n), 5)} mm")
print(f"avec {SMALL_SAMPLE} arbres : {fr(Z_95 * SD / sqrt(SMALL_SAMPLE))} mm")
```

![Exercice 5 : demi-largeur 1,96 × 0,02 / √n de l'intervalle où tombent 95 % des moyennes de n pièces, en mm, pour n de 4 à 100 ; n = 4 : 0,0196 ; elle passe sous l'objectif 0,005 mm à partir de n ≈ 61,5 : il faut n = 62 pièces](img/norm-echantillon.svg)

**Sur le graphe.**

- **Courbe bleue.** La demi-largeur décroît comme $1 / \sqrt{n}$ : vite au début, puis de plus en plus lentement.
- **Point vert.** Elle croise l'objectif de 0,005 mm vers $n = 61{,}5$ : on arrondit à 62 arbres.
- **Interprétation.** Pour diviser l'incertitude par 2, il faut 4 fois plus de mesures.

## Exercice 6 — Un décalage de réglage

**Difficulté : 4/5**

**Énoncé.** Un arbre doit être usiné à $\varnothing 20 \pm 0{,}06$ mm. Le processus produit $X \sim \mathcal{N}(20{,}00 \,; 0{,}02^2)$, et l'atelier fabrique 5 000 arbres par semaine.

1. Quelle proportion d'arbres est conforme ? Combien de rebuts par semaine ?
2. Le réglage dérive à $\mu = 20{,}04$ mm, $\sigma$ restant 0,02 mm. Recalculer la proportion conforme et le nombre de rebuts.
3. Quel décalage de réglage fait passer le rebut au-dessus de 1 % ?

![Un arbre de diamètre 20 ± 0,06 mm, soit de 19,94 à 20,06 mm, contrôlé au calibre à mâchoires ENTRE 20,06 / N'ENTRE PAS 19,94. La machine est réglée à 20,00 mm avec σ = 0,02 mm, puis le réglage dérive à 20,04 mm ; 5 000 arbres par semaine](img/norm-pivot.svg)

**Solution**

1. **Machine centrée.** Les limites $20 \pm 0{,}06$ sont à $\pm 3\sigma$ :

   $$P(\text{conforme}) = P(-3 \leq Z \leq 3) \approx 0{,}9973$$

   $$5\,000 \times 0{,}0027 = 13{,}5 \text{ rebuts par semaine}$$

   soit 13 à 14 rebuts par semaine.

2. **Machine décalée.** Les limites sont maintenant à

   $$z_{\text{haut}} = \frac{20{,}06 - 20{,}04}{0{,}02} = 1 \qquad z_{\text{bas}} = \frac{19{,}94 - 20{,}04}{0{,}02} = -5$$

   $$P(\text{conforme}) = P(-5 \leq Z \leq 1) \approx 0{,}841$$

   $$5\,000 \times 0{,}15866 \approx 793 \text{ rebuts par semaine}$$

   La dispersion n'a pas changé : un simple décalage du réglage multiplie les rebuts par plus de 50.

3. **Décalage critique.** Pour un décalage $\delta$ vers le haut, presque tout le rebut est au-dessus de 20,06. On veut

   $$P\left(Z > \frac{0{,}06 - \delta}{0{,}02}\right) = 0{,}01$$

   soit

   $$\frac{0{,}06 - \delta}{0{,}02} \approx 2{,}326 \qquad \delta \approx 0{,}06 - 0{,}0465 \approx 0{,}013 \text{ mm}$$

```python run
from statistics import NormalDist
Z = NormalDist()
for mu in (20.00, 20.04):
    X = NormalDist(mu, 0.02)
    p_ok = X.cdf(20.06) - X.cdf(19.94)
    print(f"μ = {mu:.2f} : conformes {p_ok:.4f}, rebuts par semaine {5000 * (1 - p_ok):.1f}".replace(".", ","))
delta = 0.06 - 0.02 * Z.inv_cdf(0.99)
print(f"décalage pour 1 % de rebut : {delta:.3f} mm".replace(".", ","))
```

::: demonstration

**Données.** Tolérance $[19{,}94 \,; 20{,}06]$ mm ; $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; 5 000 arbres par semaine.

**On cherche.** La proportion conforme pour $\mu = 20{,}00$ et $\mu = 20{,}04$, et le décalage $\delta$ qui donne 1 % de rebut.

**Raisonnement.** Démonstration directe, menée pour chaque réglage : réglage centré, réglage à 20,04 mm, puis décalage cherché par le quantile de $\mathcal{N}(0 \,; 1)$.

**Étape 1.** Pour $\mu = 20{,}00$, les limites sont à $z = \pm 3$ :

$$P(-3 \leq Z \leq 3) = 2\,\Phi(3) - 1 \approx 0{,}9973$$

soit $5\,000 \times 0{,}0027 = 13{,}5$ rebuts par semaine en moyenne.

**Étape 2.** Pour $\mu = 20{,}04$, les limites sont à $z = -5$ et $z = 1$ :

$$P(-5 \leq Z \leq 1) = \Phi(1) - \Phi(-5) \approx 0{,}841$$

soit $5\,000 \times 0{,}15866 \approx 793$ rebuts par semaine.

**Étape 3.** Pour un décalage $\delta > 0$, la queue basse est négligeable ; on cherche $\delta$ tel que la limite haute soit au quantile 0,99 de $\mathcal{N}(0 \,; 1)$, c'est-à-dire $\Phi^{-1}(0{,}99) \approx 2{,}326$ écarts types au-dessus du réglage :

$$\delta = 0{,}06 - 0{,}02 \times 2{,}326 \approx 0{,}013 \text{ mm}$$

**Conclusion.** Centrée, la machine donne ≈ 99,73 % de conformes (≈ 13,5 rebuts par semaine en moyenne) ; décalée à 20,04 mm, ≈ 84,1 % (≈ 793 rebuts par semaine) ; un décalage d'environ 0,013 mm suffit pour atteindre 1 % de rebut.

:::

```python run
from statistics import NormalDist
for mu in (20.00, 20.04):
    X = NormalDist(mu, 0.02)
    p_ok = X.cdf(20.06) - X.cdf(19.94)
    print(f"μ = {mu:.2f} : conformes {p_ok:.4f}, rebuts {5000 * (1 - p_ok):.1f}".replace(".", ","))
print(f"δ = {round(0.06 - 0.02 * NormalDist().inv_cdf(0.99), 3)} mm".replace(".", ","))
```

![Deux cloches N(20 ; 0,02²) en bleu et N(20,04 ; 0,02²) en violet, limites de tolérance 19,94 et 20,06 en rouge ; la cloche décalée déborde au-dessus de 20,06 avec une aire rouge de ≈ 15,9 %](img/norm-graphe-ex3.svg)

**Sur le graphe.**

- **Cloche bleue.** Centrée, elle tient entre les deux traits rouges ; ses queues au-delà sont invisibles (≈ 0,27 %).
- **Cloche violette.** Elle a glissé de 0,04 mm vers la droite : la limite haute n'est plus qu'à un écart type de son sommet.
- **Interprétation.** L'aire rouge au-delà de 20,06 représente alors ≈ 15,9 % des arbres : il faut recentrer.

**Décision : on recentre immédiatement la machine sur 20,00 mm, et on la surveille par la moyenne de 4 arbres toutes les heures (limites 20,00 ± 0,03 mm, exercice 3), parce qu'un décalage d'environ 0,013 mm suffit à atteindre 1 % de rebut, et qu'à 0,04 mm on perd environ 793 arbres par semaine.**

## Exercice 7 — Régler un alésage quand les erreurs n'ont pas le même prix (exercice pivot : réglage)

**Difficulté : 5/5**

**Énoncé.** Un centre d'usinage réalise des alésages de cote 30,00 à 30,10 mm. Le diamètre $X$ suit la loi $\mathcal{N}(\mu \,; 0{,}02^2)$, où $\mu$ est le réglage choisi par l'opérateur.

Un alésage trop petit se reprend à l'alésoir pour 2 € ; un alésage trop grand part au rebut, pour 20 €. L'atelier fait 10 000 alésages par semaine, et il règle aujourd'hui la machine au milieu de la tolérance, à 30,05 mm.

![Exercice 7, l'alésage : cote de 30,00 à 30,10 mm, σ = 0,02 mm ; réglage μ = 30,05 ; un alésage trop petit (sous 30,00) : retouche : 2 € ; un alésage trop grand (au-dessus de 30,10) : rebut : 20 €](img/norm-alesage.svg)

**Rappel.** Les [intégrales](../fil-1-linearite/integrales.md) : si $f$ est continue, $F(x) = \int_a^x f(t)\,dt$ est dérivable et $F' = f$. Ici, la fonction de répartition $\Phi$ de $\mathcal{N}(0 \,; 1)$ a pour dérivée la densité $\varphi(z) = e^{-z^2/2} / \sqrt{2\pi}$.

**Rappel.** Le [logarithme népérien](../fil-1-linearite/exponentielle-logarithme.md) : pour $a > 0$, $e^{x} = a$ équivaut à $x = \ln a$.

1. Calculer le coût moyen de non-qualité d'un alésage au réglage centré, $\mu = 30{,}05$ mm.
2. On note $z_1 = (30 - \mu) / 0{,}02$ et $z_2 = (30{,}10 - \mu) / 0{,}02$. Montrer que le coût moyen vaut $C(\mu) = 2\,\Phi(z_1) + 20\,\big(1 - \Phi(z_2)\big)$, puis que $C'(\mu) = 50\,\big(20\,\varphi(z_2) - 2\,\varphi(z_1)\big)$.
3. Résoudre $C'(\mu) = 0$. On remarquera que $z_2 = z_1 + 5$.
4. Calculer le coût au réglage optimal et l'économie par semaine.

**Solution**

1. **Réglage centré.** Les limites sont à $\pm 2{,}5$ écarts types : chaque queue vaut $\Phi(-2{,}5) \approx 0{,}0062$. Donc $C(30{,}05) = 22 \times 0{,}0062 \approx 0{,}1366$ €.
2. **Coût et dérivée.** $P(X < 30) = \Phi(z_1)$ et $P(X > 30{,}10) = 1 - \Phi(z_2)$. On dérive : $z_1$ et $z_2$ ont pour dérivée $-1 / 0{,}02 = -50$, d'où $C'(\mu) = -100\,\varphi(z_1) + 1\,000\,\varphi(z_2)$.
3. **Réglage optimal.** $C'(\mu) = 0$ donne $\varphi(z_1) / \varphi(z_2) = 10$, soit $(z_2^2 - z_1^2) / 2 = \ln 10$. Avec $z_2 = z_1 + 5$ : $z_1 \approx -2{,}039$, donc $\mu \approx 30{,}041$ mm.
4. **Économie.** $C(30{,}041) \approx 0{,}0721$ € par alésage, contre 0,1366 € : l'atelier économise environ 645 € par semaine.

::: demonstration

**Données.** $X \sim \mathcal{N}(\mu \,; 0{,}02^2)$ ; tolérance de 30,00 à 30,10 mm ; retouche : 2 € ; rebut : 20 € ; 10 000 alésages par semaine.

**On cherche.** $C(30{,}05)$, l'expression de $C(\mu)$ et de $C'(\mu)$, le réglage qui annule $C'$, puis l'économie hebdomadaire.

**Raisonnement.** Démonstration directe : espérance d'un coût à trois valeurs, dérivation d'une composée, puis résolution d'une équation grâce au logarithme.

**Étape 1, le coût moyen.** Le coût vaut 2 € avec la probabilité $P(X < 30)$, 20 € avec $P(X > 30{,}10)$, et 0 € sinon. On standardise les deux limites :

$$C(\mu) = 2\,\Phi(z_1) + 20\,\big(1 - \Phi(z_2)\big)$$

Au réglage centré, $z_1 = -2{,}5$ et $z_2 = 2{,}5$. Par symétrie, $1 - \Phi(2{,}5) = \Phi(-2{,}5) \approx 0{,}00621$ :

$$C(30{,}05) = 22 \times 0{,}00621 \approx 0{,}1366 \text{ €}$$

**Étape 2, la dérivée.** $\Phi' = \varphi$, et $z_1$, $z_2$ sont des fonctions affines de $\mu$ de coefficient $-50$. La dérivée de $\Phi(z_1)$ est donc $-50\,\varphi(z_1)$ :

$$C'(\mu) = -100\,\varphi(z_1) + 1\,000\,\varphi(z_2) = 50\,\big(20\,\varphi(z_2) - 2\,\varphi(z_1)\big)$$

**Étape 3, l'équation.** $C'(\mu) = 0$ équivaut à $20\,\varphi(z_2) = 2\,\varphi(z_1)$. On écrit le quotient des densités :

$$\frac{\varphi(z_1)}{\varphi(z_2)} = e^{(z_2^2 - z_1^2)/2} = 10$$

On passe au logarithme, puis on factorise $z_2^2 - z_1^2 = (z_2 - z_1)(z_2 + z_1)$, avec $z_2 - z_1 = 5$ :

$$5\,(2 z_1 + 5) = 2 \ln 10$$

On isole $z_1$ :

$$z_1 = \frac{1}{2}\left(\frac{2 \ln 10}{5} - 5\right) \approx -2{,}0395$$

Donc $\mu = 30 - 0{,}02\,z_1 \approx 30{,}0408$ mm. Pour $\mu$ plus petit, $C' < 0$ ; pour $\mu$ plus grand, $C' > 0$ : c'est un minimum.

**Étape 4, le coût optimal.** Avec $z_1 \approx -2{,}0395$ et $z_2 \approx 2{,}9605$ :

$$C(30{,}0408) \approx 2 \times 0{,}0207 + 20 \times 0{,}00154 \approx 0{,}0721 \text{ €}$$

L'économie vaut $(0{,}1366 - 0{,}0721) \times 10\,000 \approx 645$ € par semaine.

**Conclusion.** Le réglage optimal est $\mu \approx 30{,}041$ mm, sous le milieu de la tolérance ; le coût moyen passe de 0,1366 € à 0,0721 € par alésage, soit environ 645 € d'économie par semaine.

:::

```python run
from math import log
from statistics import NormalDist

LOWER, UPPER = 30.00, 30.10   # mm
SD = 0.02                     # mm
REWORK, SCRAP = 2, 20         # €
PER_WEEK = 10_000
CENTRED = 30.05               # mm

z = NormalDist()


def fr(value, digits=4):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def cost(mu):
    return REWORK * z.cdf((LOWER - mu) / SD) + SCRAP * (1 - z.cdf((UPPER - mu) / SD))

gap = (UPPER - LOWER) / SD
z_1 = (2 * log(SCRAP / REWORK) / gap - gap) / 2
best = LOWER - SD * z_1
print(f"réglage centré : C ≈ {fr(cost(CENTRED))} €")
print(f"z1 ≈ {fr(z_1)} ; réglage optimal μ ≈ {fr(best)} mm ; C ≈ {fr(cost(best))} €")
print(f"contrôle : C un peu plus haut de part et d'autre : {'oui' if cost(best - 0.001) > cost(best) < cost(best + 0.001) else 'non'}")
print(f"économie ≈ {fr((cost(CENTRED) - cost(best)) * PER_WEEK, 0)} € par semaine")
```

![Exercice 7 : coût moyen de non-qualité C(μ) par alésage, en euros, en fonction du réglage μ de 30,00 à 30,10 mm ; minimum : 0,0721 € en μ ≈ 30,041 mm ; au réglage centré 30,05 mm, C ≈ 0,1366 € ; courbe tracée tant que C ≤ 1 €](img/norm-alesage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le coût moyen, tracé à partir de $C(\mu)$ : il vaut environ 1 € à $\mu = 30{,}00$, où la moitié des alésages est trop petite, et s'envole vers la droite, où les rebuts coûtent cher.
- **Point vert.** Le minimum, en $\mu \approx 30{,}041$ mm : 0,0721 € par alésage.
- **Point orange.** Le réglage centré, 30,05 mm, coûte presque deux fois plus.
- **Interprétation.** Quand un rebut coûte dix fois plus qu'une retouche, on règle un peu du côté de la retouche.

**Décision : on règle la machine à 30,04 mm, au plus près de l'optimum 30,041 mm, au lieu de 30,05 mm ; le coût de non-qualité baisse d'environ 640 € par semaine.**

# Ce qu'il faut retenir

- Loi normale $\mathcal{N}(\mu \,; \sigma^2)$ : une probabilité est une aire sous la cloche.
  - $\boldsymbol{P(\mu - \sigma \leq X \leq \mu + \sigma) \approx 0{,}683}$
  - $\boldsymbol{P(\mu - 2\sigma \leq X \leq \mu + 2\sigma) \approx 0{,}954}$
  - $\boldsymbol{P(\mu - 3\sigma \leq X \leq \mu + 3\sigma) \approx 0{,}997}$
- Standardiser :
  - $\boldsymbol{Z = \frac{X - \mu}{\sigma} \sim \mathcal{N}(0 \,; 1)}$
- Échantillonnage :
  - $\boldsymbol{\sigma_{\bar{X}} = \frac{\sigma}{\sqrt{n}}}$
- Image mentale : la cloche dont le sommet est le réglage et la largeur la dispersion.
- En GMP : proportion de pièces conformes, coût d'un décalage de réglage, limites des cartes de contrôle.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire une proportion sans table | repères $\mu \pm \sigma$, $\pm 2\sigma$, $\pm 3\sigma$ | Les formules, exercice 1 |
| Passer à la loi standard | $Z = \frac{X - \mu}{\sigma}$ | Les formules |
| Proportion de pièces conformes | placer les limites en nombre de $\sigma$ | Exemple travaillé |
| Lire une probabilité | aire sous la cloche, table ou Python | Exercice 2 |
| Trouver l'écart type maximal | $P(Z \leq u) = 0{,}995$, puis $\sigma \leq$ demi-tolérance $/ u$ | Exercice 4 |
| Surveiller par des moyennes | $\sigma_{\bar{X}} = \sigma/\sqrt{n}$, limites $\pm 3\sigma/\sqrt{n}$ | Exercice 3 |
| Choisir la taille d'un échantillon | $1{,}96\,\sigma / \sqrt{n} \leq$ précision | Exercice 5 |
| Chiffrer un décalage de réglage | recalculer les $z$ des limites | Exercice 6 |
| Régler au moindre coût | dériver $C(\mu)$, avec $\Phi' = \varphi$ | Exercice 7 |
| Approcher une binomiale | $\mu = np$, $\sigma = \sqrt{np(1-p)}$ | Les formules |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Intervalle de fluctuation asymptotique](https://youtu.be/k_Q2FN07jQ0)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Prendre une décision avec un intervalle de fluctuation](https://youtu.be/QZ0YFthGI0Y)
- [YouTube — loi normale, cours](https://www.youtube.com/results?search_query=loi+normale+cours+BUT+statistiques)
- [YouTube — loi normale centrée réduite et standardisation](https://www.youtube.com/results?search_query=loi+normale+centr%C3%A9e+r%C3%A9duite+standardisation)
- [YouTube — échantillonnage et moyenne d'un échantillon](https://www.youtube.com/results?search_query=%C3%A9chantillonnage+moyenne+%C3%A9chantillon+sigma+racine+n)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
