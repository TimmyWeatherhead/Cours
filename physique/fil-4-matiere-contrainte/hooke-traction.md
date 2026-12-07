---
titre: Loi de Hooke, essai de traction et allongement
niveau: intermediaire
classe: Première
tags: [premiere, loi de Hooke, ressort, raideur, contrainte, déformation, module d'Young, essai de traction, limite élastique]
ordre: 3
resume: Un ressort s'allonge proportionnellement à la force, F = k × ΔL. Une barre tendue suit la même loi : la contrainte σ = F / S est proportionnelle à la déformation ε = ΔL / L0, σ = E × ε, tant qu'elle reste sous la limite élastique Re. L'essai de traction donne E, Re et Rm ; on en déduit l'allongement d'une tige et le diamètre à choisir.
---

> **Fil rouge 4 (matière sous contrainte)** · **Vient de** : [pression d'un gaz et force d'un vérin](pression-fluides.md) (2nde) · outil maths : [proportionnalité et fonctions linéaires](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [contrainte, déformation et essai de traction](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) puis [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) en résistance des matériaux (BUT)

# Ce que la notion représente

## Le ressort et la loi de Hooke

On accroche des masses à un ressort. Avec 2 kg, il s'allonge de 40 mm ; avec 3 kg, de 60 mm. La force est multipliée par 1,5, l'allongement aussi : l'allongement est **proportionnel** à la force. C'est la **loi de Hooke**, du nom du physicien anglais Robert Hooke qui l'a énoncée en 1678.

Le coefficient de proportionnalité s'appelle la **raideur** du ressort, notée $k$. Un ressort raide demande une grande force pour un petit allongement ; un ressort souple s'allonge beaucoup sous une petite force.

![Ressort à vide, puis avec 2 kg (allongement 40 mm) et 3 kg (allongement 60 mm) ; à droite, la droite F en fonction de ΔL passe par l'origine](img/hk-ressort.svg)

::: facile
On accroche une masse à un ressort.
Le ressort s'allonge.
Avec une masse 2 fois plus lourde, il s'allonge 2 fois plus.
L'allongement suit la force : c'est la **loi de Hooke**.
La **raideur** dit si le ressort est dur ou souple.
:::

## Une barre d'acier est un ressort très raide

Une tige d'acier tirée par une force s'allonge, elle aussi, et revient à sa longueur quand on la relâche. Elle se comporte comme un ressort très raide : l'allongement se compte en dixièmes de millimètre.

Pour comparer des barres de tailles différentes, on ne parle plus de force et d'allongement, mais de deux grandeurs rapportées aux dimensions :

- la **contrainte** $\sigma$ (lettre grecque sigma) : la force divisée par l'aire de la section. C'est la pression vue en 3ème, mais à l'intérieur de la matière ;
- la **déformation** $\varepsilon$ (lettre grecque epsilon) : l'allongement divisé par la longueur initiale. Elle n'a pas d'unité.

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

La courbe obtenue raconte la vie du matériau :

- la **zone élastique** : une droite. La contrainte est proportionnelle à la déformation, et la pièce revient à sa longueur quand on la décharge ;
- la **limite élastique** $R_e$ : au-delà, la pièce reste allongée après décharge. C'est la **plasticité** ;
- la **résistance à la traction** $R_m$ : la contrainte maximale ;
- la **striction** puis la **rupture** : l'éprouvette s'amincit à un endroit et casse.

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
- **Méthode.** On divise la force par l'allongement.
- **Résultat.** La raideur vaut environ 0,49 N/mm : chaque newton de plus allonge le ressort d'environ 2 mm.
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
- **Résultat.** La déformation vaut $4{,}76 \times 10^{-4}$ pour l'acier et $1{,}43 \times 10^{-3}$ pour l'aluminium.
- **Interprétation.** Le module d'Young est la pente de la droite élastique : plus il est grand, plus le matériau est raide. L'acier est 3 fois plus raide que l'aluminium.

![Droites de Hooke de l'acier (E = 210 000 MPa) et de l'aluminium (E = 70 000 MPa) : la droite de l'acier est 3 fois plus raide](img/hk-hooke.svg)

## L'allongement d'une tige

En combinant les trois relations, on obtient directement l'allongement :

$$\Delta L = \frac{F \times L_0}{E \times S}$$

**Ce que cela représente.**

- **Données.** La force, la longueur, le matériau et la section de la tige.
- **Méthode.** On remplace $\varepsilon$ par $\Delta L / L_0$ et $\sigma$ par $F / S$ dans la loi de Hooke, puis on isole $\Delta L$.
- **Résultat.** L'allongement est proportionnel à la force et à la longueur ; il est inversement proportionnel au module d'Young et à la section.
- **Interprétation.** Pour qu'une tige s'allonge moins, on la raccourcit, on augmente sa section ou on choisit un matériau plus raide.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $k$ | raideur d'un ressort, en N/mm | ressort d'éjecteur : 0,49 N/mm |
| $\sigma$ | contrainte normale, en MPa | 152,8 MPa dans une tige de rappel |
| $\varepsilon$ | déformation, sans unité | $7{,}28 \times 10^{-4}$ |
| $E$ | module d'Young, en MPa | acier : 210 000 MPa ; aluminium : 70 000 MPa |
| $R_e$ | limite élastique, en MPa | acier S235 : 235 MPa |
| $R_m$ | résistance à la traction, en MPa | acier S235 : 360 MPa |
| $L_0$, $\Delta L$ | longueur initiale et allongement, en mm | tirant de 1 200 mm, allongement de 0,51 mm |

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

En Seconde, la [force d'un vérin](pression-fluides.md) venait d'une pression multipliée par une surface. Ici, le chemin s'inverse : une force divisée par une section donne la contrainte, la pression intérieure de la matière. La loi de Hooke est une [fonction linéaire](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) : sa droite passe par l'origine, et sa pente est le module d'Young.

Au BUT, la [résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) reprend ces notions avec le torseur de cohésion. Le cours de [traction et compression](../../resistance-des-materiaux/fil-1-bases/traction-compression.md) dimensionne les pièces tendues avec un coefficient de sécurité, comme le tirant de l'exercice 3.

# Exemple travaillé

**Une tige de rappel en acier S235, de diamètre 10 mm et de longueur 300 mm, est tirée par une force de 12 kN.** La fiche du matériau donne $R_e = 235$ MPa et $E = 210\,000$ MPa. On cherche la contrainte, puis l'allongement de la tige.

**Étape 1, calculer la section.** Le rayon vaut 5 mm :

$$S = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

**Étape 2, calculer la contrainte.** La force vaut 12 000 N :

$$\sigma = \frac{12\,000}{78{,}54} \approx 152{,}8 \text{ MPa}$$

**Étape 3, comparer à la limite élastique.** $152{,}8 \div 235 \approx 0{,}65$ : la tige travaille à 65 % de $R_e$. Elle reste dans la zone élastique, et la loi de Hooke s'applique.

**Étape 4, calculer la déformation, puis l'allongement.**

$$\varepsilon = \frac{152{,}8}{210\,000} \approx 7{,}28 \times 10^{-4}$$

$$\Delta L = \varepsilon \times L_0 = 7{,}28 \times 10^{-4} \times 300 \approx 0{,}22 \text{ mm}$$

La tige s'allonge d'environ 0,22 mm et revient à sa longueur quand on la relâche.

![Point de fonctionnement de la tige sur la droite de Hooke de l'acier : σ ≈ 152,8 MPa, à 65 % de Re = 235 MPa ; ε ≈ 7,28 × 10⁻⁴ et ΔL ≈ 0,22 mm](img/hk-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** C'est la zone élastique de l'acier : sa pente vaut $E = 210\,000$ MPa.
- **La ligne verte.** C'est la limite élastique, 235 MPa : la droite s'arrête là.
- **Le point orange.** C'est la tige : 152,8 MPa, bien sous la ligne verte.
- **Interprétation.** Tant que le point reste sous $R_e$, la pièce se comporte comme un ressort : elle s'allonge un peu et revient.

# Pièges classiques

> **Piège classique** : comparer une force à la limite élastique. $R_e$ est une contrainte, en MPa. On compare toujours $\sigma = F / S$ à $R_e$, jamais $F$. Deux tiges sous la même force n'ont pas la même contrainte : doubler le diamètre multiplie la section par 4 et divise la contrainte par 4.

> **Piège n°2** : oublier de convertir les GPa. Les fiches donnent souvent $E = 210$ GPa, c'est-à-dire 210 000 MPa. Avec 210 au lieu de 210 000, on trouve une déformation mille fois trop grande. Repère : dans la zone élastique, $\varepsilon$ reste de l'ordre de $10^{-4}$ à $10^{-3}$.

> **Piège n°3** : appliquer la loi de Hooke au-delà de $R_e$. La relation $\sigma = E \times \varepsilon$ n'est vraie que sur la droite élastique. On vérifie toujours que la contrainte reste sous la limite élastique avant de calculer un allongement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le ressort d'un éjecteur

Pour étalonner le ressort d'un éjecteur de pièces, on le suspend et on y accroche une masse de 2 kg : il s'allonge de 40 mm. On prend $g = 9{,}81$ N/kg.

1. Calculer le poids de la masse.
2. Calculer la raideur $k$ du ressort.
3. Quel allongement obtient-on avec une masse de 3 kg ?

**Solution**

1. Le poids vaut $P = 2 \times 9{,}81 = 19{,}62$ N.

2. On isole la raideur dans $F = k \times \Delta L$ :

   $$k = \frac{19{,}62}{40} \approx 0{,}49 \text{ N/mm}$$

3. Le poids vaut $3 \times 9{,}81 = 29{,}43$ N, et :

   $$\Delta L = \frac{29{,}43}{0{,}4905} = 60 \text{ mm}$$

   La masse est multipliée par 1,5, l'allongement aussi : 40 mm devient 60 mm.

::: demonstration

**Données.** $m_1 = 2$ kg ; $\Delta L_1 = 40$ mm ; $m_2 = 3$ kg ; $g = 9{,}81$ N/kg.

**Raideur.**

:::: calcul Raideur du ressort
- [3] On part de la loi de Hooke du ressort :

  $$F = k \times \Delta L$$

- [4] On divise les deux membres par $\Delta L$ : $k = F / \Delta L$.
- [4] La force est le poids de la masse : $F_1 = 2 \times 9{,}81 = 19{,}62$ N.
- [1] Application numérique :

  $$k = \frac{19{,}62}{40} = 0{,}4905 \text{ N/mm}$$

::::

**Allongement avec 3 kg.**

:::: calcul Allongement avec 3 kg
- [3] On isole l'allongement :

  $$\Delta L = \frac{F}{k}$$

- [4] Le nouveau poids vaut $F_2 = 3 \times 9{,}81 = 29{,}43$ N.
- [1] Application numérique :

  $$\Delta L_2 = \frac{29{,}43}{0{,}4905} = 60 \text{ mm}$$

::::

**Vérification.** Par proportionnalité : $40 \times 3 \div 2 = 60$ mm ✓

**Conclusion.** Le ressort a une raideur d'environ 0,49 N/mm ; avec 3 kg, il s'allonge de 60 mm.

:::

```python run
g = 9.81          # intensité de la pesanteur, en N/kg
m1 = 2            # première masse, en kg
dl1 = 40          # allongement mesuré, en mm
m2 = 3            # deuxième masse, en kg
k = m1 * g / dl1
dl2 = m2 * g / k
print(f"raideur : k = {k:.4f} N/mm")
print(f"allongement avec {m2} kg : {dl2:.1f} mm")
```

![Droite F = 0,49 × ΔL du ressort d'éjecteur : 19,62 N pour 40 mm, 29,43 N pour 60 mm](img/hk-graphe-ex1.svg)

**Sur le graphe.**

- **La droite violette.** Elle passe par l'origine : la force est proportionnelle à l'allongement.
- **Les deux points bleus.** Ce sont les deux mesures : 19,62 N pour 40 mm, 29,43 N pour 60 mm.
- **Interprétation.** La pente de la droite est la raideur $k$. Un ressort plus raide aurait une droite plus pentue.

## Exercice 2 — Acier ou aluminium

Une tige de section 50 mm² et de longueur 200 mm est tirée par une force de 5 kN. On la fabrique en acier ($E = 210\,000$ MPa), puis en aluminium ($E = 70\,000$ MPa). Les deux matériaux restent dans leur zone élastique.

1. Calculer la contrainte dans la tige. Dépend-elle du matériau ?
2. Calculer la déformation et l'allongement de la tige en acier.
3. Même question pour la tige en aluminium. Comparer.

**Solution**

1. La contrainte vaut $\sigma = 5\,000 \div 50 = 100$ MPa. Elle ne dépend que de la force et de la section : elle est la même pour les deux matériaux.

2. Pour l'acier :

   $$\varepsilon = \frac{100}{210\,000} \approx 4{,}76 \times 10^{-4}$$

   $$\Delta L = 4{,}76 \times 10^{-4} \times 200 \approx 0{,}095 \text{ mm}$$

3. Pour l'aluminium :

   $$\varepsilon = \frac{100}{70\,000} \approx 1{,}43 \times 10^{-3}$$

   $$\Delta L = 1{,}43 \times 10^{-3} \times 200 \approx 0{,}29 \text{ mm}$$

   L'aluminium s'allonge 3 fois plus, car son module d'Young est 3 fois plus petit : $210\,000 \div 70\,000 = 3$.

::: demonstration

**Données.** $F = 5\,000$ N ; $S = 50$ mm² ; $L_0 = 200$ mm ; $E_{\text{acier}} = 210\,000$ MPa ; $E_{\text{alu}} = 70\,000$ MPa.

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
modules = {"acier": 210000, "aluminium": 70000}   # module d'Young, en MPa
sigma = force / section
print(f"contrainte : {sigma:.0f} MPa")
for nom, E in modules.items():
    eps = sigma / E
    print(f"{nom} : ε = {eps:.2e}, ΔL = {eps * L0:.3f} mm")
```

![Contrainte de 100 MPa sur les droites de l'acier et de l'aluminium : déformation 4,76 × 10⁻⁴ pour l'acier, 1,43 × 10⁻³ pour l'aluminium ; allongements 0,095 mm et 0,29 mm](img/hk-graphe-ex2.svg)

**Sur le graphe.**

- **La ligne violette.** C'est la contrainte commune, 100 MPa.
- **Les deux points.** Elle coupe la droite raide de l'acier à $4{,}76 \times 10^{-4}$, et la droite de l'aluminium à $1{,}43 \times 10^{-3}$.
- **Interprétation.** À contrainte égale, le matériau le moins raide se déforme le plus. Pour une pièce de précision, on regarde la raideur autant que la résistance.

## Exercice 3 — Le tirant de la potence (exercice pivot : dimensionner une tige tendue)

Le bras d'une potence d'atelier est tenu par un tirant en acier S235 ($R_e = 235$ MPa, $E = 210\,000$ MPa), de longueur 1 200 mm. Quand le palan soulève sa charge maximale, le tirant est tendu par une force de 10 kN.

![Potence d'atelier : le tirant en acier relie le bout du bras au mât et travaille en traction sous 10 kN](img/hk-montage.svg)

1. Le tirant actuel a un diamètre de 8 mm. Calculer la contrainte et la comparer à $R_e$.
2. Calculer son allongement.
3. Le bureau d'études impose une contrainte au plus égale à $R_e / 2$. Calculer la section minimale, puis le diamètre minimal.
4. Les ronds disponibles ont des diamètres de 8, 10, 12 et 14 mm. Choisir le tirant, puis calculer sa contrainte, son allongement et le rapport $R_e / \sigma$.

**Solution**

1. La section vaut $S = \pi \times 4^2 \approx 50{,}27$ mm², et :

   $$\sigma = \frac{10\,000}{50{,}27} \approx 198{,}9 \text{ MPa}$$

   C'est sous $R_e = 235$ MPa : le tirant ne se déforme pas pour de bon. Mais il travaille à 85 % de sa limite élastique, sans réserve pour un choc ou une surcharge.

2. L'allongement vaut :

   $$\Delta L = \frac{198{,}9 \times 1\,200}{210\,000} \approx 1{,}14 \text{ mm}$$

3. La contrainte admise vaut $235 \div 2 = 117{,}5$ MPa. La section minimale vaut :

   $$S_{\text{min}} = \frac{10\,000}{117{,}5} \approx 85{,}1 \text{ mm}^2$$

   Le diamètre minimal vaut :

   $$d_{\text{min}} = \sqrt{\frac{4 \times 85{,}1}{\pi}} \approx 10{,}4 \text{ mm}$$

4. Le rond de 10 mm est trop petit : sa contrainte, 127,3 MPa, dépasse 117,5 MPa. On choisit le rond de 12 mm : $S = \pi \times 6^2 \approx 113{,}1$ mm².

   $$\sigma = \frac{10\,000}{113{,}1} \approx 88{,}4 \text{ MPa}$$

   $$\Delta L = \frac{88{,}4 \times 1\,200}{210\,000} \approx 0{,}51 \text{ mm}$$

   Le rapport $R_e / \sigma = 235 \div 88{,}4 \approx 2{,}66$ : la limite élastique est 2,66 fois plus grande que la contrainte. Au BUT, ce rapport s'appelle le **coefficient de sécurité**.

::: demonstration

**Données.** $F = 10\,000$ N ; $L_0 = 1\,200$ mm ; $R_e = 235$ MPa ; $E = 210\,000$ MPa ; contrainte admise $R_e / 2$.

**Tirant de 8 mm.**

:::: calcul Contrainte et allongement du tirant de 8 mm
- [3] On écrit la contrainte et l'allongement :

  $$\sigma = \frac{F}{S} \qquad \Delta L = \frac{\sigma \times L_0}{E}$$

- [4] Section : $S = \pi \times 4^2 = 16 \, \pi \approx 50{,}27$ mm².
- [4] Contrainte : $\sigma = 10\,000 \div 50{,}27 \approx 198{,}9$ MPa, et $198{,}9 \div 235 \approx 0{,}85$.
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
- [4] Section : $S = \pi \times 6^2 = 36 \, \pi \approx 113{,}1$ mm².
- [4] Contrainte : $\sigma = 10\,000 \div 113{,}1 \approx 88{,}4$ MPa, sous 117,5 MPa.
- [4] Allongement : $\Delta L = 88{,}4 \times 1\,200 \div 210\,000 \approx 0{,}51$ mm.
- [1] Rapport à la limite élastique :

  $$\frac{R_e}{\sigma} = \frac{235}{88{,}4} \approx 2{,}66$$

::::

**Conclusion.** Le tirant de 8 mm travaille à 198,9 MPa, trop près de $R_e$ ; il faut au moins 10,4 mm de diamètre, et le rond de 12 mm donne 88,4 MPa, un allongement de 0,51 mm et un rapport $R_e / \sigma$ de 2,66.

:::

```python run
import math

force = 10000        # effort dans le tirant, en N
L0 = 1200            # longueur du tirant, en mm
Re = 235             # limite élastique de l'acier S235, en MPa
E = 210000           # module d'Young de l'acier, en MPa
sigma_adm = Re / 2
for d in (8, 10, 12, 14):
    section = math.pi * d ** 2 / 4
    sigma = force / section
    allongement = sigma * L0 / E
    verdict = "accepté" if sigma <= sigma_adm else "refusé"
    print(f"Ø {d} : σ = {sigma:.1f} MPa, ΔL = {allongement:.2f} mm, {verdict}")
d_min = math.sqrt(4 * force / sigma_adm / math.pi)
print(f"diamètre minimal : {d_min:.1f} mm")
```

![Contrainte dans le tirant sous 10 kN : 198,9 MPa pour 8 mm et 127,3 MPa pour 10 mm, au-dessus de Re / 2 = 117,5 MPa ; 88,4 MPa pour 12 mm, accepté](img/hk-graphe-ex3.svg)

**Sur le schéma.**

- **La ligne noire.** C'est la limite élastique, 235 MPa ; la ligne violette est la contrainte admise, 117,5 MPa.
- **La barre rouge.** Le tirant de 8 mm reste sous $R_e$, mais bien au-dessus de la contrainte admise.
- **La barre verte.** Le tirant de 12 mm, à 88,4 MPa, passe sous la ligne violette : c'est lui qu'on monte.
- **Interprétation.** On ne dimensionne pas une pièce au ras de sa limite élastique : on garde une réserve, ici un facteur 2 au moins.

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
| Trouver la raideur d'un ressort | $k = F / \Delta L$ | Exercice 1 |
| Calculer une contrainte | $\sigma = F / S$, en N et mm², résultat en MPa | Les formules |
| Vérifier la zone élastique | comparer $\sigma$ à $R_e$ | Exemple travaillé |
| Calculer une déformation | $\varepsilon = \sigma / E$, avec $E$ en MPa | Exemple travaillé |
| Calculer un allongement | $\Delta L = \varepsilon \times L_0$ | Exercice 2 |
| Comparer deux matériaux | rapport des modules d'Young | Exercice 2 |
| Choisir un diamètre | $S \ge F / \sigma_{\text{admise}}$, puis $d = \sqrt{4 \times S / \pi}$ | Exercice 3 |

# Ressources et liens

- [Vidéos : la loi de Hooke et la raideur d'un ressort (YouTube)](https://www.youtube.com/results?search_query=loi+de+Hooke+ressort+raideur)
- [Vidéos : l'essai de traction et sa courbe (YouTube)](https://www.youtube.com/results?search_query=essai+de+traction+courbe+limite+%C3%A9lastique)
- [Vidéos : contrainte, déformation et module d'Young (YouTube)](https://www.youtube.com/results?search_query=contrainte+d%C3%A9formation+module+d%27Young)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
