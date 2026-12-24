---
id: Timmy-PHY-MAC-HTRA-001
titre: Loi de Hooke, essai de traction et allongement
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, loi de Hooke, ressort, raideur, contrainte, déformation, module d'Young, essai de traction, limite élastique]
metiers: [Conception mécanique et calcul, Qualité]
ordre: 3
resume: Un ressort s'allonge proportionnellement à la force, F = k × ΔL. Une barre tendue suit la même loi : la contrainte σ = F / S est proportionnelle à la déformation ε = ΔL / L0, σ = E × ε, tant qu'elle reste sous la limite élastique Re. L'essai de traction donne E, Re et Rm ; on en déduit l'allongement d'une tige et le diamètre à choisir.
---

> **Fil rouge 4 (matière sous contrainte)** · **Vient de** : [pression d'un gaz et force d'un vérin](pression-fluides.md) (2nde) · outil mathématique : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [contrainte, déformation et essai de traction](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) puis [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) en résistance des matériaux (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Description d'un fluide au repos » : relation F = P × S ; la loi de Hooke, la contrainte et la déformation ne sont pas dans ce programme, ce cours les présente en plus

**À la fin de ce cours, vous saurez :**

- utiliser la loi de Hooke d'un ressort et trouver sa raideur (exercices 1, 2 et 5) ;
- calculer la contrainte, la déformation et l'allongement d'une tige (exercices 3, 6 et 7) ;
- lire un essai de traction et reconnaître un acier (exercice 4) ;
- choisir le diamètre d'un tirant avec une réserve de sécurité (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Tirez sur un élastique : il s'allonge, puis reprend sa forme. Une barre d'acier fait la même chose, mais l'allongement est si petit que l'œil ne le voit pas.

**Place dans les programmes.** La loi de Hooke et la contrainte ne sont pas au programme de physique-chimie de Première générale. Elles sont étudiées dans la série technologique STI2D (sciences et technologies de l'industrie et du développement durable), puis au BUT.

## Le ressort et la loi de Hooke

<!-- zone-niveau loi-de-hooke : 3ème → Première -->
::: niveau 3ème
On suspend un ressort et on y accroche des masses. Le **poids** de chaque masse tire le ressort : $P = m \times g$, avec $g = 9{,}81$ N/kg. L'**allongement** est la longueur avec la masse, moins la longueur à vide.

| Masse accrochée | 2 kg | 3 kg |
|---|---|---|
| Poids (force qui tire le ressort) | $2 \times 9{,}81 = 19{,}62$ N | $3 \times 9{,}81 = 29{,}43$ N |
| Allongement du ressort | 40 mm | 60 mm |

Le poids est multiplié par 1,5, et l'allongement aussi. C'est un tableau de proportionnalité : l'allongement est **proportionnel** à la force. Cette loi porte le nom du physicien anglais Robert Hooke : la **loi de Hooke**.

Le coefficient de proportionnalité s'appelle la **raideur** du ressort, notée $k$. On divise la force par l'allongement : $19{,}62 / 40 \approx 0{,}49$ N par millimètre. Un ressort raide demande une grande force ; un ressort souple s'allonge facilement.
:::

::: niveau Seconde
Des masses accrochées à un ressort suspendu l'étirent. La masse est immobile : d'après le principe d'inertie, la force du ressort compense son poids $P = m \times g$.

Avec 2 kg (19,62 N), le ressort s'allonge de 40 mm ; avec 3 kg (29,43 N), de 60 mm. La force est multipliée par 1,5, l'allongement aussi : il est **proportionnel** à la force. C'est la **loi de Hooke**.

Le coefficient s'appelle la **raideur**, notée $k$ : $F = k \times \Delta L$, où $\Delta L$ (« delta L ») est l'allongement. La force est une fonction linéaire de l'allongement : sa courbe est une droite qui passe par l'origine, de coefficient directeur $k$.
:::

::: niveau Première
On accroche des masses à un ressort. Avec 2 kg, il s'allonge de 40 mm ; avec 3 kg, de 60 mm. La force est multipliée par 1,5, l'allongement aussi : l'allongement est **proportionnel** à la force. C'est la **loi de Hooke**, du nom du physicien anglais Robert Hooke.

Le coefficient de proportionnalité s'appelle la **raideur** du ressort, notée $k$. Un ressort raide demande une grande force pour un petit allongement ; un ressort souple s'allonge beaucoup sous une petite force.
:::

![Ressort à vide, puis avec 2 kg (allongement 40 mm) et 3 kg (allongement 60 mm) ; à droite, la droite F en fonction de ΔL passe par l'origine](img/hk-ressort.svg)

::: facile
On accroche une masse à un ressort.
Le ressort s'allonge.
Avec une masse 2 fois plus lourde, il s'allonge 2 fois plus.
L'allongement suit la force : c'est la **loi de Hooke**.
La **raideur** dit si le ressort est dur ou souple.
:::

## Une barre d'acier est un ressort très raide

<!-- zone-niveau contrainte-deformation : 3ème → Première -->
::: niveau 3ème
Une tige d'acier tirée s'allonge, elle aussi, et reprend sa longueur quand on la relâche. Mais c'est un ressort très raide. Une tige de 10 mm de diamètre et de 300 mm de long, tirée avec 12 000 N, ne s'allonge que de 0,22 mm environ.

Une tige épaisse s'allonge moins qu'une fine ; une tige longue s'allonge plus qu'une courte. Pour comparer des barres de tailles différentes, on calcule donc deux nombres :

- la **contrainte**, notée $\sigma$ (la lettre grecque sigma) : la force divisée par l'aire de la **section**, la surface que l'on verrait en coupant la tige. C'est le même calcul que la pression, mais à l'intérieur de la matière ;
- la **déformation**, notée $\varepsilon$ (la lettre grecque epsilon) : l'allongement divisé par la longueur de départ. Elle n'a pas d'unité.

Pour cette tige, la section mesure $\pi \times 5^2 \approx 78{,}54$ mm². La contrainte vaut $12\,000 / 78{,}54 \approx 152{,}8$ MPa. La déformation vaut $0{,}2183 / 300 \approx 0{,}00073$ : chaque mètre de tige s'allonge d'environ 0,73 mm.
:::

::: niveau Seconde
Une tige d'acier tirée s'allonge et reprend sa longueur quand on la relâche : c'est un ressort très raide. Une tige de diamètre 10 mm et de longueur 300 mm, tirée avec 12 000 N, s'allonge d'environ 0,22 mm.

Une tige épaisse s'allonge moins qu'une fine, une tige longue plus qu'une courte. Pour comparer des barres de tailles différentes, on utilise deux grandeurs quotients :

- la **contrainte** $\sigma$ (sigma) : la force divisée par l'aire de la section, $\sigma = F / S$. C'est le quotient d'une pression, mais à l'intérieur de la matière. Ici, $\sigma = 12\,000 / 78{,}54 \approx 152{,}8$ MPa ;
- la **déformation** $\varepsilon$ (epsilon) : l'allongement divisé par la longueur initiale, $\varepsilon = \Delta L / L_0$. Ici, $0{,}2183 / 300 \approx 7{,}28 \times 10^{-4}$, sans unité.
:::

::: niveau Première
Une tige d'acier tirée par une force s'allonge, elle aussi, et revient à sa longueur quand on la relâche. Elle se comporte comme un ressort très raide : l'allongement se compte en dixièmes de millimètre.

Pour comparer des barres de tailles différentes, on ne parle plus de force et d'allongement, mais de deux grandeurs rapportées aux dimensions :

- la **contrainte** $\sigma$ (lettre grecque sigma) : la force divisée par l'aire de la section. C'est le même quotient qu'une pression, $P = F / S$, mais à l'intérieur de la matière ;
- la **déformation** $\varepsilon$ (lettre grecque epsilon) : l'allongement divisé par la longueur initiale. Elle n'a pas d'unité.
:::

::: facile
Une tige d'acier tirée s'allonge un peu.
Lâchée, elle reprend sa longueur.
Elle fait comme un ressort très dur.
La **contrainte** est la force sur chaque mm² de la tige.
La **déformation** dit de combien la tige s'allonge, par rapport à sa longueur.
:::

## L'essai de traction

Pour connaître un matériau, on fait un **essai de traction**. Une machine tire lentement sur une **éprouvette**, une barre aux dimensions normalisées, jusqu'à la casser. Elle enregistre la force et l'allongement.

![Essai de traction : l'éprouvette de longueur initiale L0, tenue dans les mors de la machine, s'allonge de ΔL sous la force F](img/hk-essai.svg)

<!-- zone-niveau courbe-traction : 3ème → Première -->
::: niveau 3ème
On trace la contrainte en fonction de la déformation. Pour un acier courant, nommé S235, la courbe raconte la vie du matériau :

- la **zone élastique** : les points sont alignés avec l'origine. La contrainte est proportionnelle à la déformation, et la pièce reprend sa longueur quand on la relâche ;
- la **limite élastique**, notée $R_e$, vaut 235 MPa pour cet acier. Au-delà, la pièce reste allongée, comme un trombone trop tordu. C'est la **plasticité** ;
- la **résistance à la traction**, notée $R_m$, vaut 360 MPa : c'est la plus grande contrainte que l'acier supporte ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit, comme un chewing-gum qu'on étire, puis casse.

La tige précédente, à 152,8 MPa, reste sous 235 MPa : elle reprendra sa longueur.
:::

::: niveau Seconde
La courbe de la contrainte en fonction de la déformation raconte la vie du matériau. Pour l'acier de construction S235 :

- la **zone élastique** : une droite qui passe par l'origine. La pièce revient à sa longueur quand on la décharge ;
- la **limite élastique** $R_e = 235$ MPa : au-delà, la pièce reste allongée après décharge. C'est la **plasticité** ;
- la **résistance à la traction** $R_m = 360$ MPa : la contrainte maximale ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit et casse, après un allongement d'environ 26 % de sa longueur initiale.
:::

::: niveau Première
La courbe obtenue raconte la vie du matériau :

- la **zone élastique** : une droite. La contrainte est proportionnelle à la déformation, et la pièce revient à sa longueur quand on la décharge ;
- la **limite élastique** $R_e$ : au-delà, la pièce reste allongée après décharge. C'est la **plasticité** ;
- la **résistance à la traction** $R_m$ : la contrainte maximale ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit et casse.
:::

![Courbe de traction d'un acier S235 : droite élastique jusqu'à Re = 235 MPa, plasticité, maximum Rm = 360 MPa, striction et rupture vers 26 % d'allongement](img/hk-courbe.svg)

Le schéma suivant résume les étapes de l'essai.

```mermaid
flowchart TB
    A["Zone élastique<br/>σ proportionnelle à ε"] --> B["Limite élastique Re<br/>fin du retour à la forme"]
    B --> C["Plasticité<br/>allongement permanent"]
    C --> D["Maximum Rm<br/>contrainte la plus grande"]
    D --> E["Striction<br/>puis rupture"]
```

> **À retenir** : sous la limite élastique $R_e$, la matière se comporte comme un ressort ; au-delà, elle reste déformée. Une pièce de machine travaille toujours dans la zone élastique.

::: facile
Une machine tire sur une barre jusqu'à la casser.
D'abord, la barre s'allonge comme un ressort.
Puis elle reste allongée : elle est abîmée.
Ensuite, elle s'amincit et elle casse.
Une pièce de machine doit rester dans la première zone.
:::

# Les formules

## Le ressort

La force $F$ qui allonge un ressort est proportionnelle à son allongement :

$$F = k \times \Delta L$$

- $F$ est la force qui tire sur le ressort, en newtons (N) ;
- $\Delta L$ est l'allongement, longueur tendue moins longueur à vide, en mm ;
- $k$ est la raideur du ressort, en N/mm.

Cette loi vient de l'expérience : on l'**admet**. Elle est vraie tant que le ressort n'est pas trop étiré.

Par exemple, un ressort de raideur 2 N/mm allongé de 5 mm tire avec $2 \times 5 = 10$ N.

**Ce que cela représente.**

- **Données.** Une masse de 2 kg, soit un poids de 19,62 N, allonge le ressort de 40 mm.
- **Méthode.** On divise la force par l'allongement : $k = F / \Delta L$.
- **Résultat.** $k = 19{,}62 / 40 \approx 0{,}49$ N/mm : chaque newton de plus allonge le ressort d'environ 2 mm.
- **Interprétation.** La courbe de $F$ en fonction de $\Delta L$ est une droite qui passe par l'origine : c'est une fonction linéaire, de coefficient $k$.

::: demonstration Trouver la raideur sans connaître la longueur à vide

**Données.** Un ressort suit la loi de Hooke. Sa longueur à vide $L_0$ n'est pas connue. Sous la force $F_1$, il mesure $L_1$ ; sous une force différente $F_2$, il mesure $L_2$.

**On cherche.** La raideur $k$, avec ces quatre mesures.

**Raisonnement.** Démonstration directe : on écrit la loi de Hooke pour chaque mesure, puis on retranche pour faire disparaître $L_0$.

**Étape 1, écrire les deux mesures.** L'allongement est la longueur moins la longueur à vide :

$$F_1 = k \times (L_1 - L_0) \qquad F_2 = k \times (L_2 - L_0)$$

**Étape 2, retrancher.** On met $k$ en facteur, et les deux $L_0$ se compensent :

$$F_2 - F_1 = k \times (L_2 - L_1)$$

**Étape 3, isoler la raideur.** Les deux forces sont différentes, donc les deux longueurs aussi. On divise par $L_2 - L_1$ :

$$k = \frac{F_2 - F_1}{L_2 - L_1}$$

**Conclusion.** La raideur, en N/mm, est le coefficient directeur de la droite : deux mesures suffisent.

**Source.** [Laboratoire d'automatique, *Systèmes dynamiques, solution de la série 2*, École polytechnique fédérale de Lausanne, exercice 1, pour la force d'un ressort](https://www.epfl.ch/labs/la/wp-content/uploads/2018/08/Srie-2.pdf)

:::

## Contrainte, déformation et loi de Hooke

Pour une barre de section $S$ et de longueur initiale $L_0$, on rapporte la force à la section, puis l'allongement à la longueur :

$$\sigma = \frac{F}{S}$$

La déformation s'écrit :

$$\varepsilon = \frac{\Delta L}{L_0}$$

- $\sigma$ est la contrainte, en MPa quand $F$ est en N et $S$ en mm² ;
- $\varepsilon$ est la déformation, sans unité, car on divise des mm par des mm.

Dans la zone élastique, ces deux grandeurs sont proportionnelles. C'est la loi de Hooke du matériau, que l'essai de traction montre et que l'on **admet** :

$$\sigma = E \times \varepsilon$$

$E$ est le **module d'Young** du matériau, en MPa : environ 210 000 MPa pour l'acier, 70 000 MPa pour l'aluminium.

Par exemple, une tige d'acier déformée de 0,001 (1 mm par mètre) subit $210\,000 \times 0{,}001 = 210$ MPa.

**Ce que cela représente.**

- **Données.** Une contrainte de 100 MPa dans une tige d'acier, puis dans une tige d'aluminium.
- **Méthode.** On divise la contrainte par le module d'Young : $\varepsilon = \sigma / E$.
- **Résultat.** La déformation vaut $\varepsilon \approx 4{,}76 \times 10^{-4}$ pour l'acier et $\varepsilon \approx 1{,}43 \times 10^{-3}$ pour l'aluminium.
- **Interprétation.** Le module d'Young est la pente de la droite élastique : plus il est grand, plus le matériau est raide. L'acier est 3 fois plus raide que l'aluminium.

![Droites de Hooke de l'acier (E = 210 000 MPa) et de l'aluminium (E = 70 000 MPa) : la droite de l'acier est 3 fois plus raide](img/hk-hooke.svg)

::: demonstration Pourquoi diviser par la section et par la longueur

**Données.** Une petite barre, de section $s$ et de longueur $\ell$, s'allonge de $e$ sous la force $f$. On assemble des barres identiques : $n$ bout à bout pour faire une ligne, puis $m$ lignes côte à côte. On néglige leur poids.

**On cherche.** La contrainte et la déformation de la grande barre, tirée assez fort pour que chaque petite barre reçoive $f$.

**Raisonnement.** Démonstration directe : on exprime la force, la section, la longueur et l'allongement de la grande barre, puis on forme les deux quotients.

**Étape 1, la contrainte.** Bout à bout, les petites barres se transmettent la même force $f$. Les $m$ lignes portent donc ensemble $m \times f$, sur une section $m \times s$ :

$$\sigma = \frac{m \times f}{m \times s} = \frac{f}{s}$$

**Étape 2, la déformation.** Dans une ligne, les $n$ longueurs s'ajoutent, et les $n$ allongements aussi :

$$\varepsilon = \frac{n \times e}{n \times \ell} = \frac{e}{\ell}$$

**Conclusion.** Les nombres $m$ et $n$ ont disparu. La contrainte, en MPa, et la déformation, sans unité, ne dépendent pas de la taille de la barre : elles décrivent le matériau.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Traction ou compression », relations (4) et (5), pour les deux définitions](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

## L'allongement d'une tige

Les trois relations réunies donnent directement l'allongement :

$$\Delta L = \frac{F \times L_0}{E \times S}$$

- $F$ est la force de traction, en N ;
- $L_0$ est la longueur initiale, en mm ;
- $E$ est le module d'Young, en MPa, et $S$ la section, en mm² ;
- $\Delta L$ est alors en mm.

Par exemple, un fil d'acier de 1 mm² et de 1 000 mm, tiré par 21 N, s'allonge de $21 \times 1\,000 / (210\,000 \times 1) = 0{,}1$ mm.

**Ce que cela représente.**

- **Données.** La force, la longueur, le matériau et la section de la tige.
- **Méthode.** On remplace $\varepsilon$ par $\Delta L / L_0$ et $\sigma$ par $F / S$ dans $\sigma = E \times \varepsilon$, puis on isole $\Delta L$.
- **Résultat.** $\Delta L = F \times L_0 / (E \times S)$ : l'allongement est proportionnel à la force et à la longueur, inversement proportionnel au module d'Young et à la section.
- **Interprétation.** Pour qu'une tige s'allonge moins, on la raccourcit, on augmente sa section ou on choisit un matériau plus raide.

::: demonstration Allongement et raideur d'une tige

**Données.** Une tige de section $S$ et de longueur initiale $L_0$ est tirée par une force $F$. Elle reste dans la zone élastique : $\sigma = E \times \varepsilon$.

**On cherche.** Son allongement $\Delta L$, puis sa raideur $k$.

**Raisonnement.** Démonstration directe : on remplace la contrainte et la déformation par leurs définitions, puis on isole l'allongement.

**Étape 1, remplacer.** On sait que $\sigma = F / S$ et $\varepsilon = \Delta L / L_0$ :

$$\frac{F}{S} = E \times \frac{\Delta L}{L_0}$$

**Étape 2, isoler l'allongement.** On multiplie les deux membres par $L_0$, puis on les divise par $E$ :

$$\Delta L = \frac{F \times L_0}{E \times S}$$

**Étape 3, reconnaître un ressort.** On isole maintenant la force dans la même égalité :

$$F = \frac{E \times S}{L_0} \times \Delta L$$

**Conclusion.** La tige est bien un ressort. Sa raideur vaut $k = E \times S / L_0$, en N/mm.

**Source.** [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Allongement de la poutre », relation (7)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $k$ | raideur d'un ressort, en N/mm | ressort d'éjecteur : environ 0,49 N/mm |
| $\sigma$ | contrainte normale, en MPa | environ 152,8 MPa dans une tige de rappel |
| $\varepsilon$ | déformation, sans unité | $\approx 7{,}28 \times 10^{-4}$ |
| $E$ | module d'Young, en MPa | acier : 210 000 MPa ; aluminium : 70 000 MPa |
| $R_e$ | limite élastique, en MPa | acier S235 : 235 MPa |
| $R_m$ | résistance à la traction, en MPa | acier S235 : 360 MPa |
| $L_0$, $\Delta L$ | longueur initiale et allongement, en mm | tirant de 1 200 mm, allongement d'environ 0,51 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pression d'un gaz<br/>F = p × S (2nde)"] --> N["Loi de Hooke<br/>σ = E × ε (1ère)"]
    M["Fonctions linéaires<br/>(mathématiques)"] --> N
    N --> C["Contrainte et essai<br/>de traction (BUT)"]
    C --> T["Traction et<br/>compression (BUT)"]
    click P href "pression-fluides.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click C href "../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md"
    click T href "../../resistance-des-materiaux/fil-1-bases/traction-compression.md"
```

En Seconde, la [force d'un vérin](pression-fluides.md) venait d'une pression multipliée par une surface. Ici, une force divisée par une section donne la contrainte, à l'intérieur de la matière. La loi de Hooke est une [fonction linéaire](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : sa droite passe par l'origine, et sa pente est le module d'Young.

Au BUT, la [résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) reprend ces notions. Le cours de [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) dimensionne les pièces tendues avec un coefficient de sécurité, comme le tirant de l'exercice 6.

# Exemple travaillé

**Une tige de rappel en acier S235, de diamètre 10 mm et de longueur 300 mm, est tirée par une force de 12 kN.** La fiche du matériau donne $R_e = 235$ MPa et $E = 210\,000$ MPa. On cherche la contrainte, puis l'allongement de la tige.

**Étape 1, calculer la section.** Le rayon vaut 5 mm :

$$S = \pi \times r^2 = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

**Étape 2, calculer la contrainte.** La force vaut 12 000 N :

$$\sigma = \frac{F}{S} = \frac{12\,000}{78{,}54} \approx 152{,}8 \text{ MPa}$$

**Étape 3, comparer à la limite élastique.** $\sigma / R_e = 152{,}8 / 235 \approx 0{,}65$ : la tige travaille à 65 % de $R_e$. Elle reste dans la zone élastique, et la loi de Hooke s'applique.

**Étape 4, calculer la déformation.** On isole $\varepsilon$ dans $\sigma = E \times \varepsilon$ :

$$\varepsilon = \frac{\sigma}{E} = \frac{152{,}8}{210\,000} \approx 7{,}28 \times 10^{-4}$$

**Étape 5, en déduire l'allongement.** On multiplie par la longueur initiale :

$$\Delta L = \varepsilon \times L_0 = 7{,}28 \times 10^{-4} \times 300 \approx 0{,}22 \text{ mm}$$

**Étape 6, contrôler.** La formule directe doit donner le même résultat :

$$\Delta L = \frac{F \times L_0}{E \times S} = \frac{12\,000 \times 300}{210\,000 \times 78{,}54} \approx 0{,}22 \text{ mm}$$

La tige s'allonge d'environ 0,22 mm et revient à sa longueur quand on la relâche.

![Point de fonctionnement de la tige sur la droite de Hooke de l'acier : σ ≈ 152,8 MPa, à ≈ 65 % de Re = 235 MPa ; ε ≈ 7,28 × 10⁻⁴ et ΔL ≈ 0,22 mm](img/hk-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la zone élastique de l'acier : sa pente vaut $E = 210\,000$ MPa.
- **La ligne verte.** C'est la limite élastique, 235 MPa : la droite s'arrête là.
- **Le point orange.** C'est la tige : ≈ 152,8 MPa, bien sous la ligne verte.
- **Interprétation.** Tant que le point reste sous $R_e$, la pièce se comporte comme un ressort : elle s'allonge un peu et revient.

# Pièges classiques

> **Piège classique** : comparer une force à la limite élastique. **Copie fautive :** « $F = 10\,000$, c'est plus que $R_e = 235$, donc la tige casse ». **Diagnostic :** on compare des newtons à des mégapascals. **Correction :** on calcule d'abord $\sigma = F / S$, puis on compare $\sigma$ à $R_e$.

> **Piège n°2** : oublier de convertir les GPa. **Copie fautive :** « $E = 210$ GPa, donc $\varepsilon = 100 / 210 \approx 0{,}48$ ». **Diagnostic :** la tige s'allongerait de la moitié de sa longueur. **Correction :** 210 GPa = 210 000 MPa, et $\varepsilon \approx 4{,}8 \times 10^{-4}$. Dans la zone élastique d'un métal, $\varepsilon$ reste de l'ordre du millième.

> **Piège n°3** : appliquer la loi de Hooke au-delà de $R_e$. **Copie fautive :** « acier S235 à 300 MPa : $\varepsilon = 300 / 210\,000$ ». **Diagnostic :** 300 MPa dépasse 235 MPa, on a quitté la droite. **Correction :** on vérifie $\sigma < R_e$ avant tout calcul d'allongement ; au-delà, on lit la courbe d'essai.

> **Piège n°4** : confondre raide et résistant. **Copie fautive :** « cet acier a une limite élastique 2 fois plus grande, donc la tige s'allongera 2 fois moins ». **Diagnostic :** $R_e$ n'apparaît pas dans la formule de l'allongement. **Correction :** l'allongement dépend de $E$, presque le même pour tous les aciers ; $R_e$ dit seulement jusqu'où l'on peut tirer.

> **Piège n°5** : croire que doubler le diamètre divise la contrainte par 2. **Copie fautive :** « tirant de 8 mm à 198,9 MPa, donc 99,5 MPa en 16 mm ». **Diagnostic :** la section dépend du carré du diamètre. **Correction :** la section est multipliée par 4, et la contrainte tombe à environ 49,7 MPa.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le ressort d'une pédale

**Difficulté : 1/5**

Le ressort de rappel d'une pédale de presse a une raideur $k = 1{,}5$ N/mm.

1. Quelle force faut-il pour l'allonger de 30 mm ?
2. De combien s'allonge-t-il sous une force de 60 N ?
3. Que devient la force si l'on double l'allongement ? Justifier.

**Solution**

1. **Force.** On applique la loi de Hooke :

   $$F = k \times \Delta L = 1{,}5 \times 30 = 45 \text{ N}$$

2. **Allongement.** On divise les deux membres par $k$ :

   $$\Delta L = \frac{F}{k} = \frac{60}{1{,}5} = 40 \text{ mm}$$

3. **Double allongement.** La force double, car elle est proportionnelle à l'allongement. On vérifie : $1{,}5 \times 60 = 90$ N, le double de 45 N.

![Exercice 1 : droite de Hooke d'un ressort de raideur 1,5 N/mm ; 30 mm pour 45 N, 40 mm pour 60 N, 60 mm pour 90 N](img/hk-pedale.svg)

**Sur le graphe.**

- **La droite bleue.** Elle passe par l'origine : la force est proportionnelle à l'allongement, de pente 1,5 N/mm.
- **Les trois points.** 45 N à 30 mm, 60 N à 40 mm, 90 N à 60 mm.
- **Interprétation.** Lire la droite dans un sens donne la force, dans l'autre l'allongement.

## Exercice 2 — Le ressort d'un éjecteur

**Difficulté : 2/5**

Pour étalonner le ressort d'un éjecteur de pièces, on le suspend et on y accroche une masse de 2 kg : il s'allonge de 40 mm. On prend $g = 9{,}81$ N/kg.

1. Calculer le poids de la masse.
2. Calculer la raideur $k$ du ressort.
3. Quel allongement obtient-on avec une masse de 3 kg ?

**Solution**

1. **Poids.** $P = m \times g = 2 \times 9{,}81 = 19{,}62$ N.

2. **Raideur.** La masse est immobile : la force du ressort compense le poids. On isole $k$ dans $F = k \times \Delta L$ :

   $$k = \frac{P}{\Delta L} = \frac{19{,}62}{40} = 0{,}4905 \approx 0{,}49 \text{ N/mm}$$

3. **Allongement.** Le poids vaut $3 \times 9{,}81 = 29{,}43$ N :

   $$\Delta L = \frac{P}{k} = \frac{29{,}43}{0{,}4905} = 60 \text{ mm}$$

   **Contrôle.** La masse est multipliée par 1,5, l'allongement aussi : 40 mm devient 60 mm.

![Droite F ≈ 0,49 × ΔL du ressort d'éjecteur : 19,62 N pour 40 mm, 29,43 N pour 60 mm](img/hk-graphe-ex1.svg)

**Sur le graphe.**

- **La droite violette.** Elle passe par l'origine : la force est proportionnelle à l'allongement.
- **Les deux points bleus.** Ce sont les deux mesures : 19,62 N pour 40 mm, 29,43 N pour 60 mm.
- **Interprétation.** La pente de la droite est la raideur $k$. Un ressort plus raide aurait une droite plus pentue.

## Exercice 3 — Acier ou aluminium

**Difficulté : 3/5**

Une tige de section 50 mm² et de longueur 200 mm est tirée par une force de 5 kN. On la fabrique en acier ($E = 210\,000$ MPa), puis en aluminium ($E = 70\,000$ MPa). Les deux matériaux restent dans leur zone élastique.

1. Calculer la contrainte dans la tige. Dépend-elle du matériau ?
2. Calculer la déformation, puis l'allongement de la tige en acier.
3. Faire de même pour la tige en aluminium.
4. Comparer les deux allongements.

**Solution**

1. **Contrainte.** 5 kN valent 5 000 N :

   $$\sigma = \frac{F}{S} = \frac{5\,000}{50} = 100 \text{ MPa}$$

   Elle ne dépend que de la force et de la section : elle est la même pour les deux matériaux.

2. **Acier.** On calcule la déformation :

   $$\varepsilon = \frac{\sigma}{E} = \frac{100}{210\,000} \approx 4{,}76 \times 10^{-4}$$

   On multiplie par la longueur :

   $$\Delta L = \varepsilon \times L_0 = 4{,}76 \times 10^{-4} \times 200 \approx 0{,}095 \text{ mm}$$

3. **Aluminium.** Le calcul est le même :

   $$\varepsilon = \frac{\sigma}{E} = \frac{100}{70\,000} \approx 1{,}43 \times 10^{-3}$$

   L'allongement vaut :

   $$\Delta L = \varepsilon \times L_0 = 1{,}43 \times 10^{-3} \times 200 \approx 0{,}29 \text{ mm}$$

4. **Comparaison.** L'aluminium s'allonge 3 fois plus, car son module d'Young est 3 fois plus petit : $210\,000 / 70\,000 = 3$.

![Contrainte de 100 MPa sur les droites de l'acier et de l'aluminium : déformation ≈ 4,76 × 10⁻⁴ pour l'acier, ≈ 1,43 × 10⁻³ pour l'aluminium ; allongements ≈ 0,095 mm et ≈ 0,29 mm](img/hk-graphe-ex2.svg)

**Sur le graphe.**

- **La ligne violette.** C'est la contrainte commune, 100 MPa.
- **Les deux points.** Elle coupe la droite raide de l'acier à $\varepsilon \approx 4{,}76 \times 10^{-4}$, et la droite de l'aluminium à $\varepsilon \approx 1{,}43 \times 10^{-3}$.
- **Interprétation.** À contrainte égale, le matériau le moins raide se déforme le plus. Pour une pièce de précision, on regarde la raideur autant que la résistance.

## Exercice 4 — Dépouiller un essai de traction

**Difficulté : 3/5**

On tire une éprouvette d'acier de diamètre 10 mm, avec une longueur de mesure $L_0 = 50$ mm. Sous 15 kN, l'appareil mesure un allongement de 0,0455 mm. La courbe montre la limite élastique à 18,5 kN et la force maximale à 28,3 kN.

1. Calculer la section initiale $S_0$.
2. Calculer la contrainte sous 15 kN.
3. Calculer la déformation sous 15 kN.
4. En déduire le module d'Young $E$.
5. Calculer $R_e$ et $R_m$.
6. Quel acier du cours reconnaît-on ?

**Solution**

1. **Section.** Le rayon vaut 5 mm : $S_0 = \pi \times 5^2 \approx 78{,}54$ mm².

2. **Contrainte.**

   $$\sigma = \frac{F}{S_0} = \frac{15\,000}{78{,}54} \approx 191{,}0 \text{ MPa}$$

3. **Déformation.**

   $$\varepsilon = \frac{\Delta L}{L_0} = \frac{0{,}0455}{50} = 9{,}1 \times 10^{-4}$$

4. **Module d'Young.** 15 kN est au-dessous des 18,5 kN de la limite élastique : la loi de Hooke s'applique.

   $$E = \frac{\sigma}{\varepsilon} = \frac{191{,}0}{9{,}1 \times 10^{-4}} \approx 209\,900 \text{ MPa}$$

5. **Limites.** On divise chaque force par la section initiale. $R_e = 18\,500 / 78{,}54 \approx 235{,}5$ MPa et $R_m = 28\,300 / 78{,}54 \approx 360{,}3$ MPa.

6. **Matériau.** $E$ est proche de 210 000 MPa, $R_e$ de 235 MPa et $R_m$ de 360 MPa : c'est un acier S235.

![Exercice 4 : début de la courbe de traction d'une éprouvette de 78,54 mm² ; point mesuré à 191 MPa pour ε = 9,1 × 10⁻⁴, d'où E ≈ 209 900 MPa ; Re ≈ 235,5 MPa ; Rm ≈ 360,3 MPa](img/hk-depouillement.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la zone élastique ; le point mesuré donne sa pente, $E$.
- **Les deux lignes.** $R_e$ marque la fin de la droite, $R_m$ le sommet de la courbe.
- **Interprétation.** Trois lectures de la machine d'essai suffisent à identifier l'acier, à condition de tout ramener à la section et à la longueur initiales.

## Exercice 5 — Deux ressorts en série ou côte à côte

**Difficulté : 4/5**

On dispose de deux ressorts de raideurs $k_1 = 2$ N/mm et $k_2 = 3$ N/mm, de masses négligeables. On tire avec une force de 30 N.

**En série.** Les ressorts sont accrochés bout à bout. Chacun transmet la même force de 30 N.

1. Calculer l'allongement de chaque ressort.
2. Calculer l'allongement total, puis la raideur du montage.

**Côte à côte.** Les ressorts sont accrochés à une même barre, qui reste horizontale. Ils ont le même allongement, et leurs forces s'additionnent.

3. Calculer l'allongement commun.
4. Calculer la force portée par chaque ressort.
5. Calculer la raideur du montage, puis comparer les deux montages.

**Solution**

1. **Série, chaque ressort.** $\Delta L_1 = F / k_1 = 30 / 2 = 15$ mm et $\Delta L_2 = F / k_2 = 30 / 3 = 10$ mm.

2. **Série, montage.** Les allongements s'ajoutent : $15 + 10 = 25$ mm. La raideur vaut $k = 30 / 25 = 1{,}2$ N/mm.

3. **Côte à côte, allongement.** Les forces s'ajoutent :

   $$k_1 \times \Delta L + k_2 \times \Delta L = F$$

   On met $\Delta L$ en facteur, puis on divise :

   $$\Delta L = \frac{F}{k_1 + k_2} = \frac{30}{2 + 3} = 6 \text{ mm}$$

4. **Côte à côte, forces.** Le premier porte $2 \times 6 = 12$ N, le second $3 \times 6 = 18$ N. On vérifie : $12 + 18 = 30$ N.

5. **Comparaison.** La raideur vaut $k = 30 / 6 = 5$ N/mm. Côte à côte, le montage est plus raide que chaque ressort ; en série, il est plus souple.

::: demonstration

**Données.** Deux ressorts de raideurs $k_1$ et $k_2$ sont remplacés par un seul ressort de raideur $k$, qui s'allonge autant sous la même force $F$.

**On cherche.** La raideur $k$ en série, puis côte à côte.

**Raisonnement.** Raisonnement par disjonction de cas : en série, les allongements s'ajoutent ; côte à côte, ce sont les forces.

**Cas 1, en série.** Chaque ressort porte $F$, et l'allongement total est la somme des deux :

$$\frac{F}{k} = \frac{F}{k_1} + \frac{F}{k_2}$$

On divise tous les termes par $F$ :

$$\frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}$$

**Cas 2, côte à côte.** Chaque ressort s'allonge de $\Delta L$, et la force totale est la somme des deux :

$$k \times \Delta L = k_1 \times \Delta L + k_2 \times \Delta L$$

On divise tous les termes par $\Delta L$ :

$$k = k_1 + k_2$$

**Conclusion.** Les raideurs, en N/mm, s'ajoutent côte à côte ; en série, ce sont leurs inverses. Avec les valeurs : $1 / 2 + 1 / 3 = 5 / 6$, donc $k = 6 / 5 = 1{,}2$ N/mm, et $2 + 3 = 5$ N/mm.

**Source.** [Laboratoire d'automatique, *Systèmes dynamiques, solution de la série 2*, École polytechnique fédérale de Lausanne, exercice 1](https://www.epfl.ch/labs/la/wp-content/uploads/2018/08/Srie-2.pdf)

:::

![Exercice 5 : droites de Hooke de quatre montages ; côte à côte 5 N/mm (6 mm pour 30 N), k₂ = 3 N/mm (10 mm), k₁ = 2 N/mm (15 mm), en série 1,2 N/mm (25 mm)](img/hk-association.svg)

**Sur le graphe.**

- **Les deux droites du milieu.** Ce sont les ressorts seuls, 2 N/mm et 3 N/mm.
- **La droite la plus raide.** Le montage côte à côte atteint 30 N après 6 mm seulement.
- **Interprétation.** La droite la plus couchée, celle du montage en série, s'allonge de 25 mm : on monte des ressorts en série pour assouplir, côte à côte pour raidir.

## Exercice 6 — Le tirant de la potence

**Difficulté : 4/5**

Le bras d'une potence d'atelier est tenu par un tirant en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), de longueur 1 200 mm. Quand le palan soulève sa charge maximale, le tirant est tendu par une force de 10 kN.

![Potence d'atelier : le tirant en acier relie le bout du bras au mât et travaille en traction sous 10 kN](img/hk-montage.svg)

1. Le tirant actuel a un diamètre de 8 mm. Calculer sa contrainte et la comparer à $R_e$.
2. Calculer son allongement.
3. Le bureau d'études impose une contrainte au plus égale à $R_e / 2$. Calculer la section minimale.
4. En déduire le diamètre minimal, puis choisir un rond parmi 8, 10, 12 et 14 mm.
5. Calculer la contrainte et l'allongement du tirant choisi.
6. Calculer le rapport $R_e / \sigma$ et expliquer ce qu'il signifie.

**Solution**

1. **Contrainte.** La section vaut $S = \pi \times 4^2 \approx 50{,}27$ mm² :

   $$\sigma = \frac{F}{S} = \frac{10\,000}{50{,}27} \approx 198{,}9 \text{ MPa}$$

   C'est sous 235 MPa, mais à 85 % de la limite élastique : il n'y a presque pas de réserve pour un choc.

2. **Allongement.** On est dans la zone élastique :

   $$\Delta L = \frac{\sigma \times L_0}{E} = \frac{198{,}9 \times 1\,200}{210\,000} \approx 1{,}14 \text{ mm}$$

3. **Section minimale.** La contrainte admise vaut $235 / 2 = 117{,}5$ MPa :

   $$S = \frac{F}{\sigma} = \frac{10\,000}{117{,}5} \approx 85{,}1 \text{ mm}^2$$

4. **Diamètre.** On isole $d$ dans $S = \pi \times d^2 / 4$ :

   $$d = \sqrt{\frac{4 \times S}{\pi}} = \sqrt{\frac{4 \times 85{,}1}{\pi}} \approx 10{,}4 \text{ mm}$$

   Le rond de 10 mm est trop petit : on prend 12 mm.

5. **Tirant de 12 mm.** Sa section vaut $\pi \times 6^2 \approx 113{,}1$ mm² :

   $$\sigma = \frac{F}{S} = \frac{10\,000}{113{,}1} \approx 88{,}4 \text{ MPa}$$

   Son allongement vaut :

   $$\Delta L = \frac{\sigma \times L_0}{E} = \frac{88{,}4 \times 1\,200}{210\,000} \approx 0{,}51 \text{ mm}$$

6. **Rapport.** $R_e / \sigma = 235 / 88{,}4 \approx 2{,}66$. Il faudrait une force 2,66 fois plus grande pour atteindre la limite élastique. Au BUT, ce rapport s'appelle le **coefficient de sécurité**.

::: demonstration

**Données.** Un tirant rond de diamètre $d$ est tiré par une force $F$. On veut que la contrainte ne dépasse pas $R_e / s$, où $s$ est la réserve demandée. Toutes ces grandeurs sont positives.

**On cherche.** Le diamètre minimal, en une seule formule.

**Raisonnement.** Démonstration directe : on écrit la condition sur la contrainte, on remplace la section, puis on isole le diamètre.

:::: calcul Isoler le diamètre dans la condition
- [3] On écrit la condition imposée :

  $$\frac{F}{S} \leq \frac{R_e}{s}$$

- [4] Tout est positif, donc on peut isoler la section :

  $$S \geq \frac{s \times F}{R_e}$$

- [4] On remplace $S$ par $\pi \times d^2 / 4$, puis on isole $d^2$ :

  $$d^2 \geq \frac{4 \times s \times F}{\pi \times R_e}$$

- [1] La fonction racine carrée est croissante, elle garde le sens de l'inégalité :

  $$d \geq \sqrt{\frac{4 \times s \times F}{\pi \times R_e}}$$

::::

**Conclusion.** Avec $s = 2$, $F = 10\,000$ N et $R_e = 235$ MPa, on retrouve environ 10,4 mm.

:::

Le programme compare les ronds. Changez la force, la longueur ou la réserve demandée pour dimensionner un autre tirant.

```python run
from math import pi

force = 10_000          # force dans le tirant, en N
length = 1200           # longueur du tirant, en mm
yield_strength = 235    # limite élastique de l'acier, en MPa
young_modulus = 210_000  # module d'Young de l'acier, en MPa
wanted_reserve = 2

for diameter in [8, 10, 12, 14]:
    area = pi * diameter ** 2 / 4
    stress = force / area
    stretch = stress * length / young_modulus
    reserve = yield_strength / stress
    verdict = "accepté" if reserve >= wanted_reserve else "refusé"
    line = f"{diameter} mm : {stress:.1f} MPa, {stretch:.2f} mm, {verdict}"
    print(line.replace(".", ","))
```

![Contrainte dans le tirant sous 10 kN : ≈ 198,9 MPa pour 8 mm et ≈ 127,3 MPa pour 10 mm, au-dessus de Re / 2 = 117,5 MPa ; ≈ 88,4 MPa pour 12 mm, accepté](img/hk-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne noire.** C'est la limite élastique, 235 MPa ; la ligne violette est la contrainte admise, 117,5 MPa.
- **La barre rouge.** Le tirant de 8 mm reste sous $R_e$, mais bien au-dessus de la contrainte admise.
- **La barre verte.** Le tirant de 12 mm, à ≈ 88,4 MPa, passe sous la ligne violette : c'est lui qu'on monte.
- **Interprétation.** On ne dimensionne pas une pièce au ras de sa limite élastique : on garde une réserve, ici un facteur 2 au moins.

## Exercice 7 — Les deux tirants d'une charge suspendue (exercice pivot : l'angle change tout)

**Difficulté : 5/5**

Un bac de 500 kg est suspendu à une poutre par deux tirants symétriques en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), de longueur 800 mm. Chaque tirant fait un angle $\alpha$ avec la verticale.

Le bureau d'études hésite entre $\alpha = 30°$ et $\alpha = 60°$, qui demande moins de hauteur. Il impose $\sigma \leq R_e / 3$. Les ronds disponibles ont un diamètre de 8, 10 ou 12 mm. On néglige le poids des tirants. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : bac de 500 kg suspendu par deux tirants symétriques faisant l'angle α avec la verticale ; chaque tirant tire avec la tension T ; poids P = 4905 N](img/hk-tirants.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), le cosinus d'un angle aigu est le côté adjacent divisé par l'hypoténuse. La composante verticale d'une tension $T$, inclinée de $\alpha$ sur la verticale, vaut donc $T \cos \alpha$.

**Rappel.** [La somme de vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) se calcule coordonnée par coordonnée : le bac est en équilibre quand la somme des vecteurs forces est le vecteur nul.

1. Calculer le poids du bac.
2. Écrire l'équilibre vertical du bac et montrer que $T = P / (2 \cos \alpha)$.
3. Calculer la tension $T$ pour chacun des deux angles.
4. Calculer la contrainte admissible, puis la section minimale pour chaque angle.
5. Calculer le diamètre minimal et choisir le rond pour chaque angle.
6. Calculer la contrainte et l'allongement de chaque tirant choisi.
7. Quel montage recommander ?

**Solution**

1. **Poids.** $P = m \times g = 500 \times 9{,}81 = 4\,905$ N.

2. **Équilibre.** Les composantes horizontales des deux tensions sont opposées et se compensent. Les deux composantes verticales compensent le poids :

   $$2 \times T \cos \alpha = P$$

   On divise les deux membres par $2 \cos \alpha$, qui n'est pas nul :

   $$T = \frac{P}{2 \cos \alpha}$$

3. **Tensions.** À 30°, $T = 4\,905 / (2 \times 0{,}866) \approx 2\,832$ N. À 60°, $\cos 60° = 0{,}5$, donc $T = 4\,905$ N.

4. **Sections minimales.** La contrainte admissible vaut $235 / 3 \approx 78{,}33$ MPa. Avec $S = T / \sigma$, il faut $2\,832 / 78{,}33 \approx 36{,}2$ mm² à 30° et $4\,905 / 78{,}33 \approx 62{,}6$ mm² à 60°.

5. **Diamètres.** Avec $d = \sqrt{4 \times S / \pi}$, il faut 6,8 mm à 30°, donc un rond de 8 mm. Il faut 8,9 mm à 60°, donc un rond de 10 mm.

6. **Vérification.** À 30°, le rond de 8 mm mesure 50,27 mm² :

   $$\sigma = \frac{T}{S} = \frac{2\,832}{50{,}27} \approx 56{,}3 \text{ MPa}$$

   Il s'allonge de :

   $$\Delta L = \frac{\sigma \times L_0}{E} = \frac{56{,}3 \times 800}{210\,000} \approx 0{,}21 \text{ mm}$$

   À 60°, le rond de 10 mm mesure 78,54 mm². On trouve $\sigma \approx 62{,}5$ MPa et $\Delta L \approx 0{,}24$ mm.

7. **Choix.** Passer de 30° à 60° multiplie la tension par $4\,905 / 2\,832 \approx 1{,}73$. À 60°, chaque tirant porte autant que tout le bac.

**Décision : monter les tirants à 30° en rond de 8 mm ; si la hauteur manque et qu'il faut 60°, passer en rond de 10 mm.**

![Exercice 7 : tension d'un tirant en fonction de l'angle α avec la verticale, T = 4905 / (2 cos α) ; ≈ 2832 N à 30°, 4905 N à 60° ; seuils de 3937 N pour un rond de 8 mm et 6152 N pour un rond de 10 mm à σ = 78,3 MPa](img/hk-tirants-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La tension grandit de plus en plus vite quand les tirants se couchent.
- **Les deux droites.** Un rond de 8 mm supporte 3 937 N à 78,3 MPa, un rond de 10 mm 6 152 N.
- **Interprétation.** Au-delà d'environ 51°, le rond de 8 mm ne suffit plus : à 60°, il faut le rond de 10 mm.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un ressort de raideur 4 N/mm s'allonge de 25 mm. Calculez la force qui le tire.
2. Une tige de section 40 mm² est tirée par 6 000 N. Calculez la contrainte, en MPa.
3. Hugo affirme : « Une pièce chargée au-delà de sa limite élastique casse tout de suite. » Vrai ou faux ? Justifiez par une phrase.
4. Une tige d'acier s'allonge de 0,2 mm. On garde la force, mais on double la longueur de la tige. Quel est le nouvel allongement ?
5. Cette question vient du cours de Seconde sur le vérin. De l'air à 6 bar pousse sur un piston de 1 000 mm². Calculez la force.

**Solution**

1. **100 N.** On multiplie la raideur par l'allongement : 4 fois 25. À revoir : [Le ressort](#le-ressort).
2. **150 MPa.** On divise 6 000 N par 40 mm² ; des newtons sur des mm² donnent des MPa. À revoir : [Contrainte, déformation et loi de Hooke](#contrainte-deformation-et-loi-de-hooke).
3. **Faux : elle reste d'abord allongée.** Un acier passe par la plasticité et la striction avant la rupture. À revoir : [L'essai de traction](#l-essai-de-traction).
4. **0,4 mm.** L'allongement est proportionnel à la longueur initiale : il double. À revoir : [L'allongement d'une tige](#l-allongement-d-une-tige).
5. **600 N.** 6 bar valent 0,6 N/mm², et 0,6 fois 1 000 donne 600. À revoir : [pression d'un gaz et force d'un vérin](pression-fluides.md).

## L'essentiel

- Loi de Hooke : l'allongement d'un ressort est proportionnel à la force.
  - $\boldsymbol{F = k \times \Delta L}$
- Pour une barre, on rapporte la force à la section et l'allongement à la longueur.
  - $\boldsymbol{\sigma = \dfrac{F}{S}}$
  - $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$
- Dans la zone élastique, la contrainte est proportionnelle à la déformation ; le module d'Young mesure la raideur du matériau.
  - $\boldsymbol{\sigma = E \times \varepsilon}$
  - $\boldsymbol{\Delta L = \dfrac{F \times L_0}{E \times S}}$
- L'essai de traction donne $E$, la limite élastique $R_e$ et la résistance $R_m$. Une pièce doit travailler sous $R_e$, avec une réserve.
- Image mentale : un trombone. Un peu plié, il revient ; trop plié, il garde la marque.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Utiliser la loi de Hooke d'un ressort | $F = k \times \Delta L$ | Exercice 1 |
| Trouver la raideur d'un ressort | $k = F / \Delta L$ | Exercice 2 |
| Associer deux ressorts | série : $1 / k = 1 / k_1 + 1 / k_2$ ; côte à côte : $k = k_1 + k_2$ | Exercice 5 |
| Calculer une contrainte | $\sigma = F / S$, en N et mm², résultat en MPa | Les formules |
| Vérifier la zone élastique | comparer $\sigma$ à $R_e$ | Exemple travaillé |
| Calculer une déformation | $\varepsilon = \sigma / E$, avec $E$ en MPa | Exemple travaillé |
| Dépouiller un essai de traction | $E = \sigma / \varepsilon$ ; $R_e = F_e / S_0$ ; $R_m = F_m / S_0$ | Exercice 4 |
| Calculer un allongement | $\Delta L = \varepsilon \times L_0$ | Exercice 3 |
| Comparer deux matériaux | rapport des modules d'Young | Exercice 3 |
| Remplacer une tige par un ressort | $k = E \times S / L_0$ | Les formules |
| Choisir un diamètre | $S \ge F / \sigma_{\text{admise}}$, puis $d = \sqrt{4 \times S / \pi}$ | Exercices 6 et 7 |
| Tirant incliné | $T = P / (2 \cos \alpha)$ pour deux tirants symétriques | Exercice 7 |

# Ressources et liens

## Sources du cours

- [F. Golay, *Résistance des matériaux*, SeaTech, université de Toulon](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : preuves « Pourquoi diviser par la section et par la longueur » et « Allongement et raideur d'une tige ».
- [Laboratoire d'automatique, *Systèmes dynamiques, solution de la série 2*, École polytechnique fédérale de Lausanne](https://www.epfl.ch/labs/la/wp-content/uploads/2018/08/Srie-2.pdf) : preuve « Trouver la raideur sans connaître la longueur à vide » et preuve de l'exercice 5, ressorts en série et côte à côte.

## Vidéos et liens

- [Vidéos : la loi de Hooke et la raideur d'un ressort (YouTube)](https://www.youtube.com/results?search_query=loi+de+Hooke+ressort+raideur)
- [Vidéos : l'essai de traction et sa courbe (YouTube)](https://www.youtube.com/results?search_query=essai+de+traction+courbe+limite+%C3%A9lastique)
- [Vidéos : contrainte, déformation et module d'Young (YouTube)](https://www.youtube.com/results?search_query=contrainte+d%C3%A9formation+module+d%27Young)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
