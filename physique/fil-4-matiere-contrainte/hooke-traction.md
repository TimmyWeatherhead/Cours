---
id: Timmy-PHY-MAC-HTRA-001
titre: Loi de Hooke, essai de traction et allongement
niveau: intermediaire
classe: Première
tags: [premiere, loi de Hooke, ressort, raideur, contrainte, déformation, module d'Young, essai de traction, limite élastique]
ordre: 3
resume: Un ressort s'allonge proportionnellement à la force, F = k × ΔL. Une barre tendue suit la même loi : la contrainte σ = F / S est proportionnelle à la déformation ε = ΔL / L0, σ = E × ε, tant qu'elle reste sous la limite élastique Re. L'essai de traction donne E, Re et Rm ; on en déduit l'allongement d'une tige et le diamètre à choisir.
---

> **Fil rouge 4 (matière sous contrainte)** · **Vient de** : [pression d'un gaz et force d'un vérin](pression-fluides.md) (2nde) · outil maths : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [contrainte, déformation et essai de traction](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) puis [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) en résistance des matériaux (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Description d'un fluide au repos » : relation F = P × S ; la loi de Hooke, la contrainte et la déformation ne sont pas dans ce programme, ce cours les présente en plus

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Première étudie la pression et les forces pressantes, $P = F / S$, mais ni la loi de Hooke, ni la contrainte, ni la déformation, ni l'essai de traction. Ces notions figurent dans l'enseignement technologique de la série STI2D : contrainte normale, déformation et loi de Hooke en traction simple, module d'Young, limite élastique. Ce cours les présente en avance pour la voie générale ; la résistance des matériaux du BUT les reprend.

## Le ressort et la loi de Hooke

<!-- zone-niveau loi-de-hooke : 3ème → Première -->
::: niveau 3ème
On suspend un ressort et on y accroche des masses. Chaque masse est attirée par la Terre : son **poids** vaut $P = m \times g$, avec $g = 9{,}81$ N/kg. On mesure l'**allongement** du ressort, c'est-à-dire sa longueur avec la masse moins sa longueur à vide.

| Masse accrochée | 2 kg | 3 kg |
|---|---|---|
| Poids (force qui tire le ressort) | $2 \times 9{,}81 = 19{,}62$ N | $3 \times 9{,}81 = 29{,}43$ N |
| Allongement du ressort | 40 mm | 60 mm |

Le poids passe de 19,62 N à 29,43 N : il est multiplié par 1,5. L'allongement passe de 40 mm à 60 mm : il est multiplié par 1,5, lui aussi. Ce tableau est un tableau de proportionnalité, comme en mathématiques : l'allongement est **proportionnel** à la force. C'est la **loi de Hooke**, du nom du physicien anglais Robert Hooke qui l'a énoncée en 1678. Au collège, le ressort sert à étudier des situations d'équilibre, mais cette loi n'est pas au programme de 3e : elle est présentée dans ce cours de Première.

Le coefficient de proportionnalité s'appelle la **raideur** du ressort, notée $k$. On l'obtient en divisant la force par l'allongement : $19{,}62 \div 40 \approx 0{,}49$ N par millimètre. La force est donc une fonction linéaire de l'allongement, $F = k \times \Delta L$, comme $f(x) = a \times x$ en mathématiques ; $\Delta L$ se lit « delta L » et désigne l'allongement. Un ressort raide demande une grande force pour un petit allongement ; un ressort souple s'allonge beaucoup sous une petite force.
:::

::: niveau Seconde
En Seconde, on modélise l'action d'un système extérieur par une force. Ici, des masses accrochées à un ressort suspendu l'étirent. À l'équilibre, la masse est immobile : d'après le principe d'inertie, la force exercée par le ressort compense son poids $P = m \times g$, avec $g = 9{,}81$ N/kg. Avec 2 kg (poids de 19,62 N), le ressort s'allonge de 40 mm ; avec 3 kg (poids de 29,43 N), de 60 mm. La force est multipliée par 1,5, l'allongement aussi : l'allongement est **proportionnel** à la force. C'est la **loi de Hooke**, du nom du physicien anglais Robert Hooke qui l'a énoncée en 1678. Elle n'est pas au programme de physique-chimie de Seconde : elle est présentée dans ce cours de Première.

Le coefficient de proportionnalité s'appelle la **raideur** du ressort, notée $k$ : $F = k \times \Delta L$, où $\Delta L$ est l'allongement. Ici, $k = 19{,}62 \div 40 \approx 0{,}49$ N/mm. La force est une fonction linéaire de l'allongement : sa courbe représentative est une droite qui passe par l'origine, de coefficient directeur $k$. Un ressort raide demande une grande force pour un petit allongement ; un ressort souple s'allonge beaucoup sous une petite force.
:::

::: niveau Première
On accroche des masses à un ressort. Avec 2 kg, il s'allonge de 40 mm ; avec 3 kg, de 60 mm. La force est multipliée par 1,5, l'allongement aussi : l'allongement est **proportionnel** à la force. C'est la **loi de Hooke**, du nom du physicien anglais Robert Hooke qui l'a énoncée en 1678.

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
Une tige d'acier tirée par une force s'allonge, elle aussi, et revient à sa longueur quand on la relâche : elle se comporte comme un ressort très raide. Exemple du cours : une tige d'acier de diamètre 10 mm et de longueur 300 mm est tirée par une force de 12 000 N, le poids d'une masse d'environ 1 220 kg. Elle ne s'allonge que de ≈ 0,22 mm, à peine plus de deux dixièmes de millimètre.

Une tige épaisse s'allonge moins qu'une tige fine sous la même force, et une tige longue s'allonge plus qu'une tige courte. Pour comparer des barres de tailles différentes, on ne parle donc plus de force et d'allongement, mais de deux nombres rapportés aux dimensions de la barre :

- la **contrainte**, notée $\sigma$ (la lettre grecque sigma) : la force divisée par l'aire de la section, c'est-à-dire de la surface qu'on verrait en coupant la tige. Pour la tige de 10 mm, la section est un disque de rayon 5 mm, d'aire $\pi \times 5^2 \approx 78{,}54$ mm² ; la contrainte vaut $12\,000 \div 78{,}54 \approx 152{,}8$ newtons sur chaque mm², ce que l'on écrit ≈ 152,8 MPa (mégapascals). C'est le même calcul que la pression du cours de 3e « Pression, appuis et écrasement », mais à l'intérieur de la matière ;
- la **déformation**, notée $\varepsilon$ (la lettre grecque epsilon) : l'allongement divisé par la longueur de départ. Pour la tige, $0{,}2183 \div 300 \approx 0{,}000\,728$, soit $\approx 7{,}28 \times 10^{-4}$ en notation scientifique : chaque mètre de tige s'allonge d'environ 0,73 mm. C'est le quotient de deux longueurs en millimètres : la déformation n'a pas d'unité.

La contrainte et la déformation ne sont pas au programme de 3e. Au lycée, on les étudie dans l'enseignement technologique de la série STI2D, puis en résistance des matériaux après le bac (au BUT) ; ce cours de Première les présente en avance.
:::

::: niveau Seconde
Une tige d'acier tirée par une force s'allonge, elle aussi, et revient à sa longueur quand on la relâche : elle se comporte comme un ressort très raide. Exemple du cours : une tige d'acier de diamètre 10 mm et de longueur 300 mm, tirée par une force de 12 000 N, s'allonge de ≈ 0,22 mm seulement.

Sous la même force, une tige épaisse s'allonge moins qu'une tige fine, et une tige longue plus qu'une tige courte. Pour comparer des barres de tailles différentes, on utilise deux grandeurs quotients, rapportées aux dimensions de la barre :

- la **contrainte** $\sigma$ (lettre grecque sigma) : la force divisée par l'aire $S$ de la section, $\sigma = F / S$. Pour la tige, $S = \pi \times 5^2 \approx 78{,}54$ mm² et $\sigma = 12\,000 \div 78{,}54 \approx 152{,}8$ N/mm², c'est-à-dire ≈ 152,8 MPa. C'est le même quotient qu'une pression, mais à l'intérieur de la matière. Le cours de Seconde sur le vérin utilise déjà cette relation, écrite $F = p \times S$ ; au lycée, elle est au programme de physique-chimie de Première ;
- la **déformation** $\varepsilon$ (lettre grecque epsilon) : l'allongement divisé par la longueur initiale, $\varepsilon = \Delta L / L_0$. Pour la tige, $0{,}2183 \div 300 \approx 7{,}28 \times 10^{-4}$. Quotient de deux longueurs, elle n'a pas d'unité.

La contrainte et la déformation ne sont pas au programme de physique-chimie du lycée. On les étudie dans l'enseignement technologique de la série STI2D, puis en résistance des matériaux au BUT ; ce cours de Première les présente en avance.
:::

::: niveau Première
Une tige d'acier tirée par une force s'allonge, elle aussi, et revient à sa longueur quand on la relâche. Elle se comporte comme un ressort très raide : l'allongement se compte en dixièmes de millimètre.

Pour comparer des barres de tailles différentes, on ne parle plus de force et d'allongement, mais de deux grandeurs rapportées aux dimensions :

- la **contrainte** $\sigma$ (lettre grecque sigma) : la force divisée par l'aire de la section. C'est le même quotient qu'une pression, $P = F / S$ (forces pressantes, au programme de physique-chimie de Première générale), mais à l'intérieur de la matière ;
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

Pour connaître un matériau, on fait un **essai de traction** : une machine tire lentement sur une éprouvette normalisée et enregistre la force et l'allongement jusqu'à la rupture.

![Essai de traction : l'éprouvette de longueur initiale L0, tenue dans les mors de la machine, s'allonge de ΔL sous la force F](img/hk-essai.svg)

<!-- zone-niveau courbe-traction : 3ème → Première -->
::: niveau 3ème
On trace la contrainte (en MPa) en fonction de la déformation. Pour un acier courant de construction, nommé S235, la courbe raconte la vie du matériau en quatre étapes :

- la **zone élastique** : les points sont alignés sur une droite qui passe par l'origine. La contrainte est proportionnelle à la déformation, comme la force et l'allongement du ressort, et la pièce revient à sa longueur quand on arrête de tirer ;
- la **limite élastique**, notée $R_e$, vaut 235 MPa pour cet acier. Si l'on tire plus fort, la pièce reste allongée quand on la relâche, comme un trombone qu'on a trop tordu et qui ne reprend pas sa forme. C'est la **plasticité** ;
- la **résistance à la traction**, notée $R_m$, vaut 360 MPa : c'est la plus grande contrainte que l'acier supporte ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit, comme un chewing-gum qu'on étire, puis casse, après s'être allongée d'environ 26 % de sa longueur, un peu plus d'un quart.

La tige de l'exemple du cours, à ≈ 152,8 MPa, reste sous 235 MPa : elle travaille à ≈ 65 % de sa limite élastique et revient à sa longueur. Ces mots ne sont pas au programme de 3e : ils sont présentés dans ce cours de Première, puis repris en résistance des matériaux au BUT.
:::

::: niveau Seconde
La courbe de la contrainte en fonction de la déformation raconte la vie du matériau. Pour l'acier de construction S235 :

- la **zone élastique** : la courbe est une droite qui passe par l'origine. La contrainte est proportionnelle à la déformation, et la pièce revient à sa longueur quand on la décharge ;
- la **limite élastique** $R_e = 235$ MPa : au-delà, la pièce reste allongée après décharge. C'est la **plasticité** ;
- la **résistance à la traction** $R_m = 360$ MPa : la contrainte maximale ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit et casse, après un allongement d'environ 26 % de sa longueur initiale.

La tige de l'exemple du cours travaille à ≈ 152,8 MPa, soit ≈ 65 % de $R_e$ : elle reste dans la zone élastique. Ces notions ne sont pas au programme de physique-chimie de Seconde : ce cours de Première les présente, et la résistance des matériaux du BUT les reprend.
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

La force $F$ qui allonge un ressort de raideur $k$ vaut :

$$F = k \times \Delta L$$

Avec $F$ en N et $\Delta L$ en mm, la raideur $k$ est en N/mm.

**Ce que cela représente.**

- **Données.** Une masse de 2 kg, soit un poids de 19,62 N, allonge le ressort de 40 mm.
- **Méthode.** On divise la force par l'allongement : $k = F / \Delta L$.
- **Résultat.** $k = 19{,}62 / 40 \approx 0{,}49$ N/mm : chaque newton de plus allonge le ressort d'environ 2 mm.
- **Interprétation.** La courbe de $F$ en fonction de $\Delta L$ est une droite qui passe par l'origine : c'est une fonction linéaire, de coefficient $k$.

## Contrainte, déformation et loi de Hooke

Pour une barre de section $S$ et de longueur initiale $L_0$, tirée par une force $F$ :

$$\sigma = \frac{F}{S}$$

$$\varepsilon = \frac{\Delta L}{L_0}$$

Dans la zone élastique, la loi de Hooke s'écrit :

$$\sigma = E \times \varepsilon$$

$E$ est le **module d'Young** du matériau : environ 210 000 MPa pour l'acier, 70 000 MPa pour l'aluminium.

**Ce que cela représente.**

- **Données.** Une contrainte de 100 MPa dans une tige d'acier, puis dans une tige d'aluminium.
- **Méthode.** On divise la contrainte par le module d'Young : $\varepsilon = \sigma / E$.
- **Résultat.** La déformation vaut $\varepsilon \approx 4{,}76 \times 10^{-4}$ pour l'acier et $\varepsilon \approx 1{,}43 \times 10^{-3}$ pour l'aluminium.
- **Interprétation.** Le module d'Young est la pente de la droite élastique : plus il est grand, plus le matériau est raide. L'acier est 3 fois plus raide que l'aluminium.

![Droites de Hooke de l'acier (E = 210 000 MPa) et de l'aluminium (E = 70 000 MPa) : la droite de l'acier est 3 fois plus raide](img/hk-hooke.svg)

## L'allongement d'une tige

En combinant les trois relations, on obtient directement l'allongement :

$$\Delta L = \frac{F \times L_0}{E \times S}$$

**Ce que cela représente.**

- **Données.** La force, la longueur, le matériau et la section de la tige.
- **Méthode.** On remplace $\varepsilon$ par $\Delta L / L_0$ et $\sigma$ par $F / S$ dans la loi de Hooke, $F / S = E \times \Delta L / L_0$, puis on isole $\Delta L$.
- **Résultat.** L'allongement est proportionnel à la force et à la longueur ; il est inversement proportionnel au module d'Young et à la section.
- **Interprétation.** Pour qu'une tige s'allonge moins, on la raccourcit, on augmente sa section ou on choisit un matériau plus raide.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $k$ | raideur d'un ressort, en N/mm | ressort d'éjecteur : ≈ 0,49 N/mm |
| $\sigma$ | contrainte normale, en MPa | ≈ 152,8 MPa dans une tige de rappel |
| $\varepsilon$ | déformation, sans unité | $\approx 7{,}28 \times 10^{-4}$ |
| $E$ | module d'Young, en MPa | acier : 210 000 MPa ; aluminium : 70 000 MPa |
| $R_e$ | limite élastique, en MPa | acier S235 : 235 MPa |
| $R_m$ | résistance à la traction, en MPa | acier S235 : 360 MPa |
| $L_0$, $\Delta L$ | longueur initiale et allongement, en mm | tirant de 1 200 mm, allongement de ≈ 0,51 mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pression d'un gaz<br/>F = p × S (2nde)"] --> N["Loi de Hooke<br/>σ = E × ε (1ère)"]
    M["Fonctions linéaires<br/>(maths)"] --> N
    N --> C["Contrainte et essai<br/>de traction (BUT)"]
    C --> T["Traction et<br/>compression (BUT)"]
    click P href "pression-fluides.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click C href "../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md"
    click T href "../../resistance-des-materiaux/fil-1-bases/traction-compression.md"
```

Dans le cours de Seconde, la [force d'un vérin](pression-fluides.md) venait d'une pression multipliée par une surface. Ici, le chemin s'inverse : une force divisée par une section donne la contrainte, la pression intérieure de la matière. La loi de Hooke est une [fonction linéaire](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : sa droite passe par l'origine, et sa pente est le module d'Young.

Au BUT, la [résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) reprend ces notions avec le torseur de cohésion. Le cours de [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) dimensionne les pièces tendues avec un coefficient de sécurité, comme le tirant de l'exercice 3.

# Exemple travaillé

**Une tige de rappel en acier S235, de diamètre 10 mm et de longueur 300 mm, est tirée par une force de 12 kN.** La fiche du matériau donne $R_e = 235$ MPa et $E = 210\,000$ MPa. On cherche la contrainte, puis l'allongement de la tige.

**Étape 1, calculer la section.** Le rayon vaut 5 mm :

$$S = \pi \times r^2 = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

**Étape 2, calculer la contrainte.** La force vaut 12 000 N :

$$\sigma = \frac{F}{S} = \frac{12\,000}{78{,}54} \approx 152{,}8 \text{ MPa}$$

**Étape 3, comparer à la limite élastique.** $\sigma / R_e = 152{,}8 \div 235 \approx 0{,}65$ : la tige travaille à ≈ 65 % de $R_e$. Elle reste dans la zone élastique, et la loi de Hooke s'applique.

**Étape 4, calculer la déformation, puis l'allongement.**

$$\varepsilon = \frac{\sigma}{E} = \frac{152{,}8}{210\,000} \approx 7{,}28 \times 10^{-4}$$

$$\Delta L = \varepsilon \times L_0 = 7{,}28 \times 10^{-4} \times 300 \approx 0{,}22 \text{ mm}$$

La tige s'allonge d'environ 0,22 mm et revient à sa longueur quand on la relâche.

![Point de fonctionnement de la tige sur la droite de Hooke de l'acier : σ ≈ 152,8 MPa, à ≈ 65 % de Re = 235 MPa ; ε ≈ 7,28 × 10⁻⁴ et ΔL ≈ 0,22 mm](img/hk-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la zone élastique de l'acier : sa pente vaut $E = 210\,000$ MPa.
- **La ligne verte.** C'est la limite élastique, 235 MPa : la droite s'arrête là.
- **Le point orange.** C'est la tige : ≈ 152,8 MPa, bien sous la ligne verte.
- **Interprétation.** Tant que le point reste sous $R_e$, la pièce se comporte comme un ressort : elle s'allonge un peu et revient.

# Pièges classiques

> **Piège classique** : comparer une force à la limite élastique. $R_e$ est une contrainte, en MPa. On compare toujours $\sigma = F / S$ à $R_e$, jamais $F$. Deux tiges sous la même force n'ont pas la même contrainte : doubler le diamètre multiplie la section par 4 et divise la contrainte par 4.

> **Piège n°2** : oublier de convertir les GPa. Les fiches donnent souvent $E = 210$ GPa, c'est-à-dire 210 000 MPa. Avec 210 au lieu de 210 000, on trouve une déformation mille fois trop grande. Repère : dans la zone élastique, $\varepsilon$ reste de l'ordre de $10^{-4}$ à $10^{-3}$.

> **Piège n°3** : appliquer la loi de Hooke au-delà de $R_e$. La relation $\sigma = E \times \varepsilon$ n'est vraie que sur la droite élastique. On vérifie toujours que la contrainte reste sous la limite élastique avant de calculer un allongement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le ressort d'une pédale

**Difficulté : 1/5**

**Énoncé.** Le ressort de rappel d'une pédale de presse a une raideur $k = 1{,}5$ N/mm.

1. Quelle force faut-il pour l'allonger de 30 mm ?
2. De combien s'allonge-t-il sous une force de 60 N ?
3. Que devient la force si l'on double l'allongement ?

**Solution**

1. **Force.** $F = k \times \Delta L = 1{,}5 \times 30 = 45$ N.
2. **Allongement.** $\Delta L = F / k = 60 / 1{,}5 = 40$ mm.
3. **Double allongement.** La force double : la loi de Hooke est une relation de proportionnalité.

::: demonstration

**Données.** $k = 1{,}5$ N/mm ; $\Delta L_1 = 30$ mm ; $F_2 = 60$ N.

**On cherche.** La force $F_1$, l'allongement $\Delta L_2$ et l'effet d'un allongement doublé.

**Raisonnement.** Démonstration directe : on applique la loi de Hooke $F = k \times \Delta L$, puis on l'inverse.

**Étape 1, force.**

$$F_1 = k \times \Delta L_1 = 1{,}5 \times 30 = 45 \text{ N}$$

**Étape 2, allongement.** On divise les deux membres par $k$ :

$$\Delta L_2 = \frac{F_2}{k} = \frac{60}{1{,}5} = 40 \text{ mm}$$

**Étape 3, proportionnalité.** $F = k \times \Delta L$ est une fonction linéaire de $\Delta L$ : pour $2 \, \Delta L$, la force vaut $k \times 2 \, \Delta L = 2 \, F$.

**Conclusion.** Il faut 45 N pour 30 mm ; 60 N allongent le ressort de 40 mm ; doubler l'allongement double la force.

:::

```python run
STIFFNESS_N_PER_MM = 1.5
STRETCH_MM = 30
LOAD_N = 60


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


force = STIFFNESS_N_PER_MM * STRETCH_MM
print(f"force pour {STRETCH_MM} mm : {fr(force)} N")
print(f"allongement sous {LOAD_N} N : {fr(LOAD_N / STIFFNESS_N_PER_MM)} mm")
print(f"force pour {2 * STRETCH_MM} mm : {fr(STIFFNESS_N_PER_MM * 2 * STRETCH_MM)} N")
```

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

1. Le poids vaut $P = 2 \times 9{,}81 = 19{,}62$ N.

2. On isole la raideur dans $F = k \times \Delta L$ :

   $$k = \frac{P}{\Delta L} = \frac{19{,}62}{40} = 0{,}4905 \approx 0{,}49 \text{ N/mm}$$

3. Le poids vaut $3 \times 9{,}81 = 29{,}43$ N, et :

   $$\Delta L = \frac{P}{k} = \frac{29{,}43}{0{,}4905} = 60 \text{ mm}$$

   La masse est multipliée par 1,5, l'allongement aussi : 40 mm devient 60 mm.

::: demonstration

**Données.** $m_1 = 2$ kg ; $\Delta L_1 = 40$ mm ; $m_2 = 3$ kg ; $g = 9{,}81$ N/kg.

**On cherche.** La raideur $k$ du ressort, puis son allongement $\Delta L_2$ avec la masse $m_2$.

**Raisonnement.** Démonstration directe : à l'équilibre, la force du ressort compense le poids ; on isole $k$, puis $\Delta L$, dans la loi de Hooke $F = k \times \Delta L$.

**Raideur.**

:::: calcul Raideur du ressort
- [3] On part de la loi de Hooke du ressort :

  $$F = k \times \Delta L$$

- [4] On divise les deux membres par $\Delta L$ : $k = F / \Delta L$.
- [4] À l'équilibre, la force du ressort compense le poids de la masse : $F_1 = m_1 \times g = 2 \times 9{,}81 = 19{,}62$ N.
- [1] Application numérique :

  $$k = \frac{19{,}62}{40} = 0{,}4905 \text{ N/mm}$$

::::

**Allongement avec 3 kg.**

:::: calcul Allongement avec 3 kg
- [3] On isole l'allongement :

  $$\Delta L = \frac{F}{k}$$

- [4] Le nouveau poids vaut $F_2 = m_2 \times g = 3 \times 9{,}81 = 29{,}43$ N.
- [1] Application numérique :

  $$\Delta L_2 = \frac{29{,}43}{0{,}4905} = 60 \text{ mm}$$

::::

**Vérification.** Par proportionnalité : $40 \times 3 \div 2 = 60$ mm ✓

**Conclusion.** Le ressort a une raideur d'environ 0,49 N/mm ; avec 3 kg, il s'allonge de 60 mm.

:::

```python run
g = 9.81             # intensité de la pesanteur, en N/kg
m1 = 2               # première masse, en kg
elongation_1 = 40    # allongement mesuré avec m1, en mm
m2 = 3               # deuxième masse, en kg
weight_1 = m1 * g
k = weight_1 / elongation_1
weight_2 = m2 * g
elongation_2 = weight_2 / k
print(f"raideur : k = {k:.4f} N/mm")
print(f"allongement avec {m2} kg : {elongation_2:.1f} mm")
```

![Droite F ≈ 0,49 × ΔL du ressort d'éjecteur : 19,62 N pour 40 mm, 29,43 N pour 60 mm](img/hk-graphe-ex1.svg)

**Sur le graphe.**

- **La droite violette.** Elle passe par l'origine : la force est proportionnelle à l'allongement.
- **Les deux points bleus.** Ce sont les deux mesures : 19,62 N pour 40 mm, 29,43 N pour 60 mm.
- **Interprétation.** La pente de la droite est la raideur $k$. Un ressort plus raide aurait une droite plus pentue.

## Exercice 3 — Acier ou aluminium

**Difficulté : 3/5**

Une tige de section 50 mm² et de longueur 200 mm est tirée par une force de 5 kN. On la fabrique en acier ($E = 210\,000$ MPa), puis en aluminium ($E = 70\,000$ MPa). Les deux matériaux restent dans leur zone élastique.

1. Calculer la contrainte dans la tige. Dépend-elle du matériau ?
2. Calculer la déformation et l'allongement de la tige en acier.
3. Même question pour la tige en aluminium. Comparer.

**Solution**

1. La contrainte vaut $\sigma = F / S = 5\,000 \div 50 = 100$ MPa. Elle ne dépend que de la force et de la section : elle est la même pour les deux matériaux.

2. Pour l'acier :

   $$\varepsilon = \frac{\sigma}{E} = \frac{100}{210\,000} \approx 4{,}76 \times 10^{-4}$$

   $$\Delta L = \varepsilon \times L_0 = 4{,}76 \times 10^{-4} \times 200 \approx 0{,}095 \text{ mm}$$

3. Pour l'aluminium :

   $$\varepsilon = \frac{\sigma}{E} = \frac{100}{70\,000} \approx 1{,}43 \times 10^{-3}$$

   $$\Delta L = \varepsilon \times L_0 = 1{,}43 \times 10^{-3} \times 200 \approx 0{,}29 \text{ mm}$$

   L'aluminium s'allonge 3 fois plus, car son module d'Young est 3 fois plus petit : $210\,000 \div 70\,000 = 3$.

::: demonstration

**Données.** $F = 5\,000$ N ; $S = 50$ mm² ; $L_0 = 200$ mm ; $E_{\text{acier}} = 210\,000$ MPa ; $E_{\text{alu}} = 70\,000$ MPa ; les deux tiges restent dans leur zone élastique.

**On cherche.** La contrainte $\sigma$, puis l'allongement $\Delta L$ de chaque tige.

**Raisonnement.** Démonstration directe : définition de la contrainte, puis loi de Hooke, valable dans la zone élastique, et définition de la déformation.

**Contrainte.** $\sigma = F / S = 5\,000 \div 50 = 100$ MPa, pour les deux tiges.

**Allongement.**

:::: calcul Allongement d'une tige
- [3] On part de la loi de Hooke et de la définition de la déformation :

  $$\sigma = E \times \varepsilon \qquad \varepsilon = \frac{\Delta L}{L_0}$$

- [4] On isole la déformation : $\varepsilon = \sigma / E$.
- [2] On multiplie par la longueur initiale :

  $$\Delta L = \frac{\sigma \times L_0}{E}$$

- [4] Acier : $\Delta L = 100 \times 200 \div 210\,000 = 20\,000 \div 210\,000 \approx 0{,}095$ mm.
- [4] Aluminium : $\Delta L = 20\,000 \div 70\,000 \approx 0{,}29$ mm.
- [1] Rapport des allongements :

  $$\frac{\Delta L_{\text{alu}}}{\Delta L_{\text{acier}}} = \frac{E_{\text{acier}}}{E_{\text{alu}}} = \frac{210\,000}{70\,000} = 3$$

::::

**Conclusion.** Même contrainte de 100 MPa dans les deux tiges ; la tige en acier s'allonge d'environ 0,095 mm, celle en aluminium d'environ 0,29 mm, 3 fois plus.

:::

```python run
force = 5000          # force de traction, en N
section = 50          # section de la tige, en mm²
L0 = 200              # longueur initiale, en mm
young_moduli = {"acier": 210000, "aluminium": 70000}   # module d'Young, en MPa
sigma = force / section
print(f"contrainte : {sigma:.0f} MPa")
for material, E in young_moduli.items():
    eps = sigma / E
    elongation = eps * L0
    print(f"{material} : ε = {eps:.2e}, ΔL = {elongation:.3f} mm")
```

![Contrainte de 100 MPa sur les droites de l'acier et de l'aluminium : déformation ≈ 4,76 × 10⁻⁴ pour l'acier, ≈ 1,43 × 10⁻³ pour l'aluminium ; allongements ≈ 0,095 mm et ≈ 0,29 mm](img/hk-graphe-ex2.svg)

**Sur le graphe.**

- **La ligne violette.** C'est la contrainte commune, 100 MPa.
- **Les deux points.** Elle coupe la droite raide de l'acier à $\varepsilon \approx 4{,}76 \times 10^{-4}$, et la droite de l'aluminium à $\varepsilon \approx 1{,}43 \times 10^{-3}$.
- **Interprétation.** À contrainte égale, le matériau le moins raide se déforme le plus. Pour une pièce de précision, on regarde la raideur autant que la résistance.

## Exercice 4 — Dépouiller un essai de traction

**Difficulté : 3/5**

**Énoncé.** On tire une éprouvette d'acier de diamètre 10 mm, avec une longueur de mesure $L_0 = 50$ mm. Sous 15 kN, l'extensomètre mesure un allongement de 0,0455 mm. La courbe montre la limite élastique à 18,5 kN et la force maximale à 28,3 kN.

1. Calculer la section initiale $S_0$.
2. Calculer la contrainte et la déformation sous 15 kN, puis le module d'Young $E$.
3. Calculer $R_e$ et $R_m$.
4. Quel acier de la fiche du cours reconnaît-on ?

**Solution**

1. **Section.** $S_0 = \pi \times 5^2 \approx 78{,}54$ mm².
2. **Module.** $\sigma = 15\,000 / 78{,}54 \approx 191$ MPa ; $\varepsilon = 0{,}0455 / 50 = 9{,}1 \times 10^{-4}$ ; $E = \sigma / \varepsilon \approx 209\,900$ MPa.
3. **Limites.** $R_e = 18\,500 / 78{,}54 \approx 235{,}5$ MPa ; $R_m = 28\,300 / 78{,}54 \approx 360{,}3$ MPa.
4. **Matériau.** $E$ proche de 210 000 MPa, $R_e$ proche de 235 MPa et $R_m$ de 360 MPa : c'est un acier S235.

::: demonstration

**Données.** $d = 10$ mm ; $L_0 = 50$ mm ; $F = 15$ kN donne $\Delta L = 0{,}0455$ mm ; $F_e = 18{,}5$ kN ; $F_m = 28{,}3$ kN.

**On cherche.** Le module d'Young, la limite élastique et la résistance à la traction.

**Raisonnement.** Démonstration directe : on ramène les forces à des contraintes, $\sigma = F / S_0$, et l'allongement à une déformation, $\varepsilon = \Delta L / L_0$ ; dans la zone élastique, $E = \sigma / \varepsilon$.

**Étape 1, section.**

$$S_0 = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

**Étape 2, point élastique.** Sous 15 000 N :

$$\sigma = \frac{15\,000}{78{,}54} \approx 191{,}0 \text{ MPa} \qquad \varepsilon = \frac{0{,}0455}{50} = 9{,}1 \times 10^{-4}$$

Ce point est sous la limite élastique : la loi de Hooke s'applique.

$$E = \frac{\sigma}{\varepsilon} = \frac{191{,}0}{9{,}1 \times 10^{-4}} \approx 209\,900 \text{ MPa}$$

**Étape 3, limites.** On divise chaque force caractéristique par la section initiale :

$$R_e = \frac{18\,500}{78{,}54} \approx 235{,}5 \text{ MPa} \qquad R_m = \frac{28\,300}{78{,}54} \approx 360{,}3 \text{ MPa}$$

**Conclusion.** L'éprouvette a $E \approx 210\,000$ MPa, $R_e \approx 235$ MPa et $R_m \approx 360$ MPa : les valeurs d'un acier S235.

:::

```python run
from math import pi

DIAMETER_MM = 10
GAUGE_LENGTH_MM = 50
ELASTIC_FORCE_N = 15_000
ELASTIC_STRETCH_MM = 0.0455
YIELD_FORCE_N = 18_500
MAX_FORCE_N = 28_300


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


area = pi * (DIAMETER_MM / 2) ** 2
stress = ELASTIC_FORCE_N / area
strain = ELASTIC_STRETCH_MM / GAUGE_LENGTH_MM
print(f"section : {fr(area, 2)} mm²")
print(f"contrainte : {fr(stress)} MPa ; déformation : {fr(strain * 1e4, 2)} × 10⁻⁴")
print(f"module d'Young : {fr(round(stress / strain, -2), 0)} MPa (arrondi à la centaine)")
print(f"Re : {fr(YIELD_FORCE_N / area)} MPa ; Rm : {fr(MAX_FORCE_N / area)} MPa")
```

![Exercice 4 : début de la courbe de traction d'une éprouvette de 78,54 mm² ; point mesuré à 191 MPa pour ε = 9,1 × 10⁻⁴, d'où E ≈ 209 900 MPa ; Re ≈ 235,5 MPa ; Rm ≈ 360,3 MPa](img/hk-depouillement.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la zone élastique ; le point mesuré donne sa pente, $E$.
- **Les deux lignes.** $R_e$ marque la fin de la droite, $R_m$ le sommet de la courbe.
- **Interprétation.** Trois lectures de la machine d'essai suffisent à identifier l'acier, à condition de tout ramener à la section et à la longueur initiales.

## Exercice 5 — Deux ressorts en série ou côte à côte

**Difficulté : 4/5**

**Énoncé.** On dispose de deux ressorts de raideurs $k_1 = 2$ N/mm et $k_2 = 3$ N/mm, de masses négligeables. On tire avec une force de 30 N.

1. **En série.** Les ressorts sont accrochés bout à bout et l'on tire sur le bout libre. Chaque ressort transmet la même force de 30 N. Calculer l'allongement de chacun, l'allongement total et la raideur équivalente.
2. **Côte à côte.** Les ressorts sont accrochés à une même barre rigide, qui reste horizontale : ils ont le même allongement et les forces s'additionnent. Calculer l'allongement commun, la force portée par chacun et la raideur équivalente.
3. Montrer qu'en série $1 / k = 1 / k_1 + 1 / k_2$ et que côte à côte $k = k_1 + k_2$.

**Solution**

1. **Série.** $\Delta L_1 = 30 / 2 = 15$ mm, $\Delta L_2 = 30 / 3 = 10$ mm, total 25 mm ; $k = 30 / 25 = 1{,}2$ N/mm.
2. **Côte à côte.** $(2 + 3) \times \Delta L = 30$, donc $\Delta L = 6$ mm ; forces $2 \times 6 = 12$ N et $3 \times 6 = 18$ N ; $k = 30 / 6 = 5$ N/mm.
3. **Formules.** En série, les allongements s'ajoutent ; côte à côte, ce sont les forces.

::: demonstration

**Données.** $k_1 = 2$ N/mm ; $k_2 = 3$ N/mm ; $F = 30$ N.

**On cherche.** Les allongements et la raideur équivalente des deux montages, puis les formules générales.

**Raisonnement.** Démonstration directe : on applique la loi de Hooke à chaque ressort, puis on additionne ce qui s'additionne, les allongements en série, les forces côte à côte.

**Étape 1, en série.** Chaque ressort porte $F$ :

$$\Delta L_1 = \frac{F}{k_1} = \frac{30}{2} = 15 \text{ mm} \qquad \Delta L_2 = \frac{F}{k_2} = \frac{30}{3} = 10 \text{ mm}$$

L'allongement total vaut 25 mm, d'où $k = 30 / 25 = 1{,}2$ N/mm.

**Étape 2, côte à côte.** Les deux ressorts ont le même allongement $\Delta L$ et leurs forces s'additionnent :

$$k_1 \, \Delta L + k_2 \, \Delta L = F \quad \text{donc} \quad \Delta L = \frac{30}{2 + 3} = 6 \text{ mm}$$

Le premier porte $2 \times 6 = 12$ N, le second $3 \times 6 = 18$ N, et $k = 30 / 6 = 5$ N/mm.

**Étape 3, formules.** En série, $\Delta L = F / k_1 + F / k_2$ ; on divise par $F$ :

$$\frac{\Delta L}{F} = \frac{1}{k} = \frac{1}{k_1} + \frac{1}{k_2}$$

Côte à côte, $F = (k_1 + k_2) \, \Delta L$, donc $k = k_1 + k_2$. Contrôle : $1 / 2 + 1 / 3 = 5 / 6$ et $6 / 5 = 1{,}2$ ✓.

**Conclusion.** En série, le montage est plus souple que chaque ressort, 1,2 N/mm ; côte à côte, il est plus raide, 5 N/mm.

:::

```python run
STIFFNESS_1 = 2.0     # N/mm
STIFFNESS_2 = 3.0     # N/mm
FORCE_N = 30


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


stretch_1 = FORCE_N / STIFFNESS_1
stretch_2 = FORCE_N / STIFFNESS_2
series_total = stretch_1 + stretch_2
print(f"série : {fr(stretch_1)} mm + {fr(stretch_2)} mm = {fr(series_total)} mm ; k = {fr(FORCE_N / series_total, 2)} N/mm")
print(f"contrôle : 1 / (1/k1 + 1/k2) = {fr(1 / (1 / STIFFNESS_1 + 1 / STIFFNESS_2), 2)} N/mm")
common = FORCE_N / (STIFFNESS_1 + STIFFNESS_2)
print(f"côte à côte : {fr(common)} mm ; forces {fr(STIFFNESS_1 * common)} N et {fr(STIFFNESS_2 * common)} N ; "
      f"k = {fr(FORCE_N / common)} N/mm")
```

![Exercice 5 : droites de Hooke de quatre montages ; côte à côte 5 N/mm (6 mm pour 30 N), k₂ = 3 N/mm (10 mm), k₁ = 2 N/mm (15 mm), en série 1,2 N/mm (25 mm)](img/hk-association.svg)

**Sur le graphe.**

- **Les deux droites du milieu.** Ce sont les ressorts seuls, 2 N/mm et 3 N/mm.
- **La droite la plus raide.** Le montage côte à côte atteint 30 N après 6 mm seulement.
- **Interprétation.** La droite la plus couchée, celle du montage en série, s'allonge de 25 mm : on monte des ressorts en série pour assouplir, côte à côte pour raidir.

## Exercice 6 — Le tirant de la potence

**Difficulté : 4/5**

Le bras d'une potence d'atelier est tenu par un tirant en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), de longueur 1 200 mm. Quand le palan soulève sa charge maximale, le tirant est tendu par une force de 10 kN.

![Potence d'atelier : le tirant en acier relie le bout du bras au mât et travaille en traction sous 10 kN](img/hk-montage.svg)

1. Le tirant actuel a un diamètre de 8 mm. Calculer la contrainte et la comparer à $R_e$.
2. Calculer son allongement.
3. Le bureau d'études impose une contrainte au plus égale à $R_e / 2$. Calculer la section minimale, puis le diamètre minimal.
4. Les ronds disponibles ont des diamètres de 8, 10, 12 et 14 mm. Choisir le tirant, puis calculer sa contrainte, son allongement et le rapport $R_e / \sigma$.

**Solution**

1. La section vaut $S = \pi \times 4^2 \approx 50{,}27$ mm², et :

   $$\sigma = \frac{F}{S} = \frac{10\,000}{50{,}27} \approx 198{,}9 \text{ MPa}$$

   C'est sous $R_e = 235$ MPa : le tirant ne se déforme pas pour de bon. Mais il travaille à ≈ 85 % de sa limite élastique, sans réserve pour un choc ou une surcharge.

2. L'allongement vaut :

   $$\Delta L = \frac{\sigma \times L_0}{E} = \frac{198{,}9 \times 1\,200}{210\,000} \approx 1{,}14 \text{ mm}$$

3. La contrainte admise vaut $235 \div 2 = 117{,}5$ MPa. La section minimale vaut :

   $$S_{\text{min}} = \frac{F}{R_e / 2} = \frac{10\,000}{117{,}5} \approx 85{,}1 \text{ mm}^2$$

   Le diamètre minimal vaut :

   $$d_{\text{min}} = \sqrt{\frac{4 \times S_{\text{min}}}{\pi}} = \sqrt{\frac{4 \times 85{,}1}{\pi}} \approx 10{,}4 \text{ mm}$$

4. Le rond de 10 mm est trop petit : sa contrainte, ≈ 127,3 MPa, dépasse 117,5 MPa. On choisit le rond de 12 mm : $S = \pi \times 6^2 \approx 113{,}1$ mm².

   $$\sigma = \frac{F}{S} = \frac{10\,000}{113{,}1} \approx 88{,}4 \text{ MPa}$$

   $$\Delta L = \frac{\sigma \times L_0}{E} = \frac{88{,}4 \times 1\,200}{210\,000} \approx 0{,}51 \text{ mm}$$

   Le rapport $R_e / \sigma = 235 \div 88{,}4 \approx 2{,}66$ : la limite élastique est ≈ 2,66 fois plus grande que la contrainte. Au BUT, ce rapport s'appelle le **coefficient de sécurité**.

::: demonstration

**Données.** $F = 10\,000$ N ; $L_0 = 1\,200$ mm ; $R_e = 235$ MPa ; $E = 210\,000$ MPa ; contrainte admise $R_e / 2$ ; ronds de 8, 10, 12 et 14 mm.

**On cherche.** La contrainte et l'allongement du tirant de 8 mm, le diamètre minimal $d_{\text{min}}$, puis le rond à monter et son rapport $R_e / \sigma$.

**Raisonnement.** Démonstration directe : définition de la contrainte, loi de Hooke (valable sous $R_e$), puis résolution de l'inéquation $F / S \le R_e / 2$.

**Tirant de 8 mm.**

:::: calcul Contrainte et allongement du tirant de 8 mm
- [3] On écrit la contrainte et l'allongement :

  $$\sigma = \frac{F}{S} \qquad \Delta L = \frac{\sigma \times L_0}{E}$$

- [4] Section : $S = \pi \times 4^2 = 16 \, \pi \approx 50{,}27$ mm².
- [4] Contrainte : $\sigma = 10\,000 \div 50{,}27 \approx 198{,}9$ MPa, et $\sigma / R_e = 198{,}9 \div 235 \approx 0{,}85 < 1$ : le tirant reste dans la zone élastique, la loi de Hooke s'applique.
- [1] Allongement :

  $$\Delta L = \frac{198{,}9 \times 1\,200}{210\,000} \approx 1{,}14 \text{ mm}$$

::::

**Diamètre minimal.**

:::: calcul Diamètre minimal du tirant
- [3] La condition imposée s'écrit :

  $$\frac{F}{S} \le \frac{R_e}{2}$$

- [4] On isole la section : $S \ge 2 \times F / R_e = 20\,000 \div 235 \approx 85{,}1$ mm².
- [4] Avec $S = \pi \times d^2 / 4$, on isole le diamètre : $d = \sqrt{4 \times S / \pi}$.
- [1] Application numérique :

  $$d_{\text{min}} = \sqrt{\frac{4 \times 85{,}1}{\pi}} \approx \sqrt{108{,}4} \approx 10{,}4 \text{ mm}$$

::::

**Tirant de 12 mm.**

:::: calcul Contrainte et allongement du tirant de 12 mm
- [4] Choix : les ronds de 8 et 10 mm ont un diamètre inférieur à $d_{\text{min}} \approx 10{,}4$ mm ; le plus petit rond qui convient est $d = 12$ mm.
- [4] Section : $S = \pi \times 6^2 = 36 \, \pi \approx 113{,}1$ mm².
- [4] Contrainte : $\sigma = 10\,000 \div 113{,}1 \approx 88{,}4$ MPa, sous 117,5 MPa.
- [4] Allongement : $\Delta L = 88{,}4 \times 1\,200 \div 210\,000 \approx 0{,}51$ mm.
- [1] Rapport à la limite élastique :

  $$\frac{R_e}{\sigma} = \frac{235}{88{,}4} \approx 2{,}66$$

::::

**Conclusion.** Le tirant de 8 mm travaille à ≈ 198,9 MPa, trop près de $R_e$ ; il faut au moins ≈ 10,4 mm de diamètre, et le rond de 12 mm donne ≈ 88,4 MPa, un allongement de ≈ 0,51 mm et un rapport $R_e / \sigma$ de ≈ 2,66.

:::

```python run
import math

force = 10000        # effort dans le tirant, en N
L0 = 1200            # longueur du tirant, en mm
Re = 235             # limite élastique de l'acier S235, en MPa
E = 210000           # module d'Young de l'acier, en MPa
MIN_SAFETY_FACTOR = 2    # contrainte admise = Re / 2, imposée par le bureau d'études
sigma_adm = Re / MIN_SAFETY_FACTOR
for d in (8, 10, 12, 14):
    section = math.pi * d ** 2 / 4
    sigma = force / section
    elongation = sigma * L0 / E
    verdict = "accepté" if sigma <= sigma_adm else "refusé"
    print(f"Ø {d} : σ = {sigma:.1f} MPa, ΔL = {elongation:.2f} mm, {verdict}")
section_min = force / sigma_adm
d_min = math.sqrt(4 * section_min / math.pi)
print(f"section minimale : {section_min:.1f} mm²")
print(f"diamètre minimal : {d_min:.1f} mm")
```

![Contrainte dans le tirant sous 10 kN : ≈ 198,9 MPa pour 8 mm et ≈ 127,3 MPa pour 10 mm, au-dessus de Re / 2 = 117,5 MPa ; ≈ 88,4 MPa pour 12 mm, accepté](img/hk-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne noire.** C'est la limite élastique, 235 MPa ; la ligne violette est la contrainte admise, 117,5 MPa.
- **La barre rouge.** Le tirant de 8 mm reste sous $R_e$, mais bien au-dessus de la contrainte admise.
- **La barre verte.** Le tirant de 12 mm, à ≈ 88,4 MPa, passe sous la ligne violette : c'est lui qu'on monte.
- **Interprétation.** On ne dimensionne pas une pièce au ras de sa limite élastique : on garde une réserve, ici un facteur 2 au moins.

## Exercice 7 — Les deux tirants d'une charge suspendue (exercice pivot : l'angle change tout)

**Difficulté : 5/5**

**Énoncé.** Un bac de 500 kg est suspendu à une poutre par deux tirants en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), de longueur 800 mm, symétriques. Chaque tirant fait un angle $\alpha$ avec la verticale. Le bureau d'études hésite entre $\alpha = 30°$ et $\alpha = 60°$, qui demande moins de hauteur. Il impose $\sigma \leq R_e / 3$. Ronds disponibles : 8, 10 et 12 mm de diamètre. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : bac de 500 kg suspendu par deux tirants symétriques faisant l'angle α avec la verticale ; chaque tirant tire avec la tension T ; poids P = 4905 N](img/hk-tirants.svg)

**Rappel.** [Dans un triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), le cosinus d'un angle aigu est le côté adjacent divisé par l'hypoténuse : la composante verticale d'une tension $T$ inclinée de $\alpha$ sur la verticale vaut $T \cos \alpha$.

**Rappel.** [La somme de vecteurs](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) se calcule coordonnée par coordonnée : le bac est en équilibre quand la somme des vecteurs forces est le vecteur nul.

1. Écrire l'équilibre vertical du bac et montrer que $T = P / (2 \cos \alpha)$. Calculer $T$ pour les deux angles.
2. Calculer la contrainte admissible, puis le diamètre minimal pour chaque angle.
3. Choisir le rond pour chaque angle, puis calculer sa contrainte et son allongement.
4. Conclure.

**Solution**

1. **Tension.** $2 \, T \cos \alpha = P = 4\,905$ N. À 30°, $T \approx 2\,832$ N ; à 60°, $T = 4\,905$ N.
2. **Diamètre minimal.** $\sigma_{\text{adm}} = 235 / 3 \approx 78{,}3$ MPa. À 30°, $S \geq 36{,}2$ mm² et $d \geq 6{,}8$ mm ; à 60°, $S \geq 62{,}6$ mm² et $d \geq 8{,}9$ mm.
3. **Choix.** À 30°, rond de 8 mm : $\sigma \approx 56{,}3$ MPa, $\Delta L \approx 0{,}21$ mm. À 60°, rond de 10 mm : $\sigma \approx 62{,}5$ MPa, $\Delta L \approx 0{,}24$ mm.
4. **Conclusion.** Passer de 30° à 60° multiplie la tension par $\cos 30° / \cos 60° \approx 1{,}73$ et impose le diamètre supérieur.

**Décision : monter les tirants à 30° en rond de 8 mm ; si la hauteur manque et qu'il faut 60°, passer en rond de 10 mm.**

::: demonstration

**Données.** $m = 500$ kg ; $g = 9{,}81$ N/kg ; deux tirants symétriques inclinés de $\alpha$ sur la verticale ; $L_0 = 800$ mm ; $R_e = 235$ MPa ; $E = 210\,000$ MPa ; $\sigma \leq R_e / 3$ ; ronds de 8, 10 et 12 mm.

**On cherche.** La tension de chaque tirant, puis le plus petit rond qui respecte la contrainte admissible, pour chaque angle.

**Raisonnement.** Démonstration directe : l'équilibre du bac donne la tension ; on en déduit la section minimale, puis le diamètre ; la loi de Hooke donne l'allongement.

**Étape 1, équilibre.** Le bac reçoit son poids $P = 500 \times 9{,}81 = 4\,905$ N et les deux tensions. Les composantes horizontales, opposées, se compensent ; les composantes verticales, $T \cos \alpha$ chacune, compensent le poids :

$$2 \, T \cos \alpha = P \quad \text{donc} \quad T = \frac{P}{2 \cos \alpha}$$

À 30°, $T = 4\,905 / (2 \times 0{,}866) \approx 2\,832$ N. À 60°, $\cos 60° = 0{,}5$ et $T = 4\,905$ N.

**Étape 2, diamètre minimal.** $\sigma_{\text{adm}} = 235 / 3 \approx 78{,}33$ MPa :

$$S_{30} \geq \frac{2\,832}{78{,}33} \approx 36{,}2 \text{ mm}^2 \qquad S_{60} \geq \frac{4\,905}{78{,}33} \approx 62{,}6 \text{ mm}^2$$

Avec $d = \sqrt{4 \, S / \pi}$, on trouve $d \geq 6{,}8$ mm à 30° et $d \geq 8{,}9$ mm à 60°.

**Étape 3, ronds choisis.** À 30°, le rond de 8 mm a $S \approx 50{,}27$ mm² :

$$\sigma = \frac{2\,832}{50{,}27} \approx 56{,}3 \text{ MPa} \qquad \Delta L = \frac{56{,}3}{210\,000} \times 800 \approx 0{,}21 \text{ mm}$$

À 60°, le rond de 8 mm donnerait 97,6 MPa, trop ; le rond de 10 mm a $S \approx 78{,}54$ mm², d'où $\sigma \approx 62{,}5$ MPa et $\Delta L \approx 0{,}24$ mm.

**Conclusion.** L'angle des tirants pèse plus lourd que la charge elle-même : à 60°, chaque tirant porte autant que tout le bac.

:::

```python run
from math import cos, pi, radians, sqrt

LOAD_KG = 500
GRAVITY = 9.81              # N/kg
LENGTH_MM = 800
YIELD_MPA = 235
YOUNG_MPA = 210_000
SAFETY_FACTOR = 3
ANGLES_DEG = (30, 60)
DIAMETERS_MM = (8, 10, 12)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LOAD_KG * GRAVITY
allowed = YIELD_MPA / SAFETY_FACTOR
print(f"poids : {fr(weight, 0)} N ; contrainte admissible : {fr(allowed, 2)} MPa")
for angle in ANGLES_DEG:
    tension = weight / (2 * cos(radians(angle)))
    minimum = sqrt(4 * tension / allowed / pi)
    chosen = min(d for d in DIAMETERS_MM if d >= minimum)
    stress = tension / (pi * chosen ** 2 / 4)
    stretch = stress / YOUNG_MPA * LENGTH_MM
    print(f"{angle}° : T = {fr(tension, 0)} N ; d min = {fr(minimum)} mm ; rond de {chosen} mm : "
          f"σ = {fr(stress)} MPa, ΔL = {fr(stretch, 2)} mm")
```

![Exercice 7 : tension d'un tirant en fonction de l'angle α avec la verticale, T = 4905 / (2 cos α) ; ≈ 2832 N à 30°, 4905 N à 60° ; seuils de 3937 N pour un rond de 8 mm et 6152 N pour un rond de 10 mm à σ = 78,3 MPa](img/hk-tirants-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** La tension grandit de plus en plus vite quand les tirants se couchent.
- **Les deux droites.** Un rond de 8 mm supporte 3 937 N à 78,3 MPa, un rond de 10 mm 6 152 N.
- **Interprétation.** Au-delà d'environ 51°, le rond de 8 mm ne suffit plus : à 60°, il faut le rond de 10 mm.

# Ce qu'il faut retenir

- Loi de Hooke : l'allongement d'un ressort est proportionnel à la force.
  - $\boldsymbol{F = k \times \Delta L}$
- Pour une barre, on rapporte la force à la section et l'allongement à la longueur.
  - $\boldsymbol{\sigma = \dfrac{F}{S}}$
  - $\boldsymbol{\varepsilon = \dfrac{\Delta L}{L_0}}$
- Dans la zone élastique, la contrainte est proportionnelle à la déformation ; le module d'Young mesure la raideur du matériau.
  - $\boldsymbol{\sigma = E \times \varepsilon}$
  - $\boldsymbol{\Delta L = \dfrac{F \times L_0}{E \times S}}$
- L'essai de traction donne $E$, la limite élastique $R_e$ et la résistance $R_m$. Une pièce doit travailler sous $R_e$, avec une réserve.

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
| Choisir un diamètre | $S \ge F / \sigma_{\text{admise}}$, puis $d = \sqrt{4 \times S / \pi}$ | Exercices 6 et 7 |
| Tirant incliné | $T = P / (2 \cos \alpha)$ pour deux tirants symétriques | Exercice 7 |

# Ressources et liens

- [Vidéos : la loi de Hooke et la raideur d'un ressort (YouTube)](https://www.youtube.com/results?search_query=loi+de+Hooke+ressort+raideur)
- [Vidéos : l'essai de traction et sa courbe (YouTube)](https://www.youtube.com/results?search_query=essai+de+traction+courbe+limite+%C3%A9lastique)
- [Vidéos : contrainte, déformation et module d'Young (YouTube)](https://www.youtube.com/results?search_query=contrainte+d%C3%A9formation+module+d%27Young)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
