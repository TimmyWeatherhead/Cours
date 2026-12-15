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
print(f"conformes : {p_ok:.4%}")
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

## Exercice 1 — Standardiser et lire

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
print("P(X ≤ 108) =", round(X.cdf(108), 3))
print("P(96 ≤ X ≤ 104) =", round(X.cdf(104) - X.cdf(96), 3))
```

![1. Cloche N(100 ; 4²), aire à gauche de 108 : ≈ 0,977 (z = 2). 2. Même cloche, aire entre 96 et 104 : ≈ 0,683 (z = ±1)](img/norm-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** L'aire bleue s'arrête à 108, deux écarts types au-dessus de 100 ; il ne reste que la petite queue de droite, ≈ 2,3 %.
- **À droite.** L'aire entre 96 et 104 est la bande centrale $\pm\sigma$ : ≈ 68,3 %.
- **Interprétation.** Toute probabilité normale se lit comme une aire sous la cloche.

## Exercice 2 — Surveiller une machine par des moyennes de 4 pièces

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
print("σ de la moyenne :", sigma_mean)
print("fausse alerte :", round(1 - NormalDist(20.00, sigma_mean).cdf(20.03), 5))
print("alerte si μ = 20,04 :", round(1 - NormalDist(20.04, sigma_mean).cdf(20.03), 3))
print("avec une pièce isolée :", round(1 - NormalDist(20.04, 0.02).cdf(20.03), 3))
```

![Deux cloches de moyennes de 4 pièces (σ = 0,01) : centrée en 20,00 (bleu) et en 20,04 (violet) ; limite d'alerte à 20,03 ; aire violette au-delà de la limite, ≈ 84,1 % ; aire bleue au-delà, ≈ 0,135 %, invisible](img/norm-graphe-ex2.svg)

**Sur le graphe.**

- **Limite rouge.** Elle est à $3\sigma_{\bar{X}}$ au-dessus de 20,00.
- **Cloche bleue.** La machine bien réglée ne la dépasse presque jamais.
- **Cloche violette.** La machine décalée à 20,04 a son sommet au-delà de la limite : ≈ 84,1 % de son aire est à droite du trait.
- **Interprétation.** Un décalage de la machine se voit très vite sur la moyenne d'un échantillon.

## Exercice 3 — Un décalage de réglage (exercice pivot : réglage et rebuts)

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
    print(f"μ = {mu:.2f} : conformes {p_ok:.4f}, rebuts par semaine {5000 * (1 - p_ok):.1f}")
delta = 0.06 - 0.02 * Z.inv_cdf(0.99)
print(f"décalage pour 1 % de rebut : {delta:.3f} mm")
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
    print(f"μ = {mu:.2f} : conformes {p_ok:.4f}, rebuts {5000 * (1 - p_ok):.1f}")
print("δ =", round(0.06 - 0.02 * NormalDist().inv_cdf(0.99), 3), "mm")
```

![Deux cloches N(20 ; 0,02²) en bleu et N(20,04 ; 0,02²) en violet, limites de tolérance 19,94 et 20,06 en rouge ; la cloche décalée déborde au-dessus de 20,06 avec une aire rouge de ≈ 15,9 %](img/norm-graphe-ex3.svg)

**Sur le graphe.**

- **Cloche bleue.** Centrée, elle tient entre les deux traits rouges ; ses queues au-delà sont invisibles (≈ 0,27 %).
- **Cloche violette.** Elle a glissé de 0,04 mm vers la droite : la limite haute n'est plus qu'à un écart type de son sommet.
- **Interprétation.** L'aire rouge au-delà de 20,06 représente alors ≈ 15,9 % des arbres : il faut recentrer.

**Décision : on recentre immédiatement la machine sur 20,00 mm, et on la surveille par la moyenne de 4 arbres toutes les heures (limites 20,00 ± 0,03 mm, exercice 2), parce qu'un décalage d'environ 0,013 mm suffit à atteindre 1 % de rebut, et qu'à 0,04 mm on perd environ 793 arbres par semaine.**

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
| Passer à la loi standard | $Z = \frac{X - \mu}{\sigma}$ | Les formules |
| Proportion de pièces conformes | placer les limites en nombre de $\sigma$ | Exemple travaillé |
| Lire une probabilité | aire sous la cloche, table ou Python | Exercice 1 |
| Surveiller par des moyennes | $\sigma_{\bar{X}} = \sigma/\sqrt{n}$, limites $\pm 3\sigma/\sqrt{n}$ | Exercice 2 |
| Chiffrer un décalage de réglage | recalculer les $z$ des limites | Exercice 3 |
| Approcher une binomiale | $\mu = np$, $\sigma = \sqrt{np(1-p)}$ | Les formules |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Intervalle de fluctuation asymptotique](https://youtu.be/k_Q2FN07jQ0)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Prendre une décision avec un intervalle de fluctuation](https://youtu.be/QZ0YFthGI0Y)
- [YouTube — loi normale, cours](https://www.youtube.com/results?search_query=loi+normale+cours+BUT+statistiques)
- [YouTube — loi normale centrée réduite et standardisation](https://www.youtube.com/results?search_query=loi+normale+centr%C3%A9e+r%C3%A9duite+standardisation)
- [YouTube — échantillonnage et moyenne d'un échantillon](https://www.youtube.com/results?search_query=%C3%A9chantillonnage+moyenne+%C3%A9chantillon+sigma+racine+n)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
