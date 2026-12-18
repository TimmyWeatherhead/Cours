---
id: Timmy-PHY-MAC-PAPP-001
titre: Pression, appuis et écrasement
niveau: debutant
classe: 3ème
tags: [3eme, pression, surface, force pressante, appui, bridage, pascal, MPa]
ordre: 1
resume: La pression relie une force à la surface sur laquelle elle appuie, p = F / S. À force égale, une petite surface concentre l'effort et marque la matière, une grande surface le répartit. À l'atelier, une force en newtons sur une surface en mm² donne directement des MPa.
---

> **Fil rouge 4 (matière sous contrainte)** · **Point de départ du fil** · **Vient de** : [forces, poids et équilibre](../fil-1-forces-equilibre/forces-poids-equilibre.md) (fil 1) · outil maths : [proportionnalité et produit en croix](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [pression dans les fluides](pression-fluides.md) (2nde), [loi de Hooke et traction](hooke-traction.md) (1ère), puis la [contrainte en résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) (BUT)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « Mouvement et interactions » : actions de contact modélisées par des forces ; la relation p = F / S n'est pas au programme de 3e, ce cours la présente en avance sur la première

# Ce que la notion représente

## Une même force, deux effets

On appuie avec la même force de 200 N sur un clou et sur une semelle large posés sur une planche. Le clou s'enfonce dans le bois. La semelle reste en surface : le bois tient.

La force est la même dans les deux cas. Ce qui change, c'est la **surface de contact** : la pointe du clou touche le bois sur environ 1 mm², la semelle sur 5 000 mm². Sur la pointe, toute la force se concentre sur un tout petit morceau de bois ; sous la semelle, elle se répartit sur une grande surface.

![Même force de 200 N sur une pointe de clou de 1 mm² et sur une semelle de 5 000 mm² posées sur du bois : la pointe s'enfonce (200 MPa), la semelle tient (0,04 MPa)](img/prs-clou.svg)

::: facile
On pousse un clou et une semelle avec la même force.
Le clou entre dans le bois.
La semelle reste posée sur le bois.
La pointe du clou est toute petite.
La semelle est large.
Une petite surface **concentre** la force.
:::

## La force pressante et la pression

Une force qui appuie sur une surface, perpendiculairement à elle, s'appelle une **force pressante**. Le poids d'une pièce posée sur un établi est une force pressante : il appuie sur le plateau.

Pour décrire l'effet d'une force pressante sur la matière, on calcule la **pression** : c'est la force qui s'exerce sur chaque unité de surface. Plus la surface est petite, plus la pression est grande, et plus la matière risque d'être marquée, enfoncée ou écrasée.

Le schéma suivant résume les deux situations.

```mermaid
flowchart TB
    F["Même force<br/>F = 200 N"] --> A["Pointe de clou<br/>S = 1 mm²"]
    F --> B["Semelle large<br/>S = 5 000 mm²"]
    A --> C["Pression très grande :<br/>la pointe s'enfonce"]
    B --> D["Pression faible :<br/>le bois tient"]
```

> **À retenir** : la pression dit comment une force se répartit sur une surface. Réduire la surface, c'est concentrer la force.

::: facile
Une force qui appuie sur une surface est une **force pressante**.
La **pression** dit comment cette force se partage sur la surface.
Petite surface : grande pression.
Grande surface : petite pression.
Une grande pression peut marquer la pièce.
:::

## Les unités de pression

L'unité de pression du système international est le **pascal** (symbole Pa) : 1 Pa correspond à une force de 1 N sur une surface de 1 m². C'est une toute petite pression, et on utilise souvent des multiples :

- le **bar** : 1 bar = 100 000 Pa. C'est l'unité des manomètres de l'atelier, par exemple pour le réseau d'air comprimé à 6 bar ;
- le **mégapascal** (MPa) : 1 MPa = 1 000 000 Pa. C'est l'unité des pressions de contact et de la résistance des matériaux.

À l'atelier, on mesure les surfaces en mm². Comme 1 m² = 1 000 000 mm², une force de 1 N sur 1 mm² donne 1 000 000 Pa, c'est-à-dire **1 MPa = 1 N/mm²**. Une force en newtons divisée par une surface en mm² donne donc directement des MPa.

![Les trois unités de pression à l'atelier : 1 Pa = 1 N/m², 1 bar = 100 000 Pa, 1 MPa = 1 000 000 Pa = 1 N/mm²](img/prs-unites.svg)

::: facile
La pression se mesure en **pascals**, avec le symbole Pa.
1 bar vaut 100 000 Pa.
1 MPa vaut 1 000 000 Pa.
À l'atelier, la force est en newtons et la surface en mm².
Newtons divisés par mm² : le résultat est en MPa.
:::

# Les formules

## La pression

La pression $p$ exercée par une force pressante $F$ sur une surface d'aire $S$ vaut :

$$p = \frac{F}{S}$$

Avec $F$ en newtons (N) et $S$ en m², la pression est en pascals (Pa). Avec $S$ en mm², elle est en MPa.

**Ce que cela représente.**

- **Données.** La même force $F = 200$ N appuie sur des surfaces de 100 mm², 200 mm² et 400 mm².
- **Méthode.** On divise la force par chaque surface. À force fixée, la pression est **inversement proportionnelle** à la surface.
- **Résultat.** On obtient 2 MPa sur 100 mm², 1 MPa sur 200 mm², puis 0,5 MPa sur 400 mm².
- **Interprétation.** Quand la surface est divisée par 2, la pression est multipliée par 2. C'est pour cela qu'une pointe s'enfonce et qu'une semelle large protège la pièce.

![Courbe p = 200 / S : 2 MPa pour 100 mm², 1 MPa pour 200 mm², 0,5 MPa pour 400 mm²](img/prs-hyperbole.svg)

## Les deux autres écritures

Par produit en croix, la même relation donne la force ou la surface :

$$F = p \times S$$

$$S = \frac{F}{p}$$

**Ce que cela représente.**

- **Données.** Une pression admissible $p$, connue pour un matériau, et une force $F$ ou une surface $S$.
- **Méthode.** On choisit l'écriture qui isole la grandeur cherchée.
- **Résultat.** $F = p \times S$ donne la force maximale qu'un appui peut porter ; $S = F / p$ donne la surface d'appui minimale.
- **Interprétation.** C'est l'outil du technicien : pour ne pas marquer une pièce, il agrandit la surface d'appui ou il réduit la force de serrage.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa, en bar ou en MPa | pression de contact d'une bride, en MPa |
| $F$ | force pressante, perpendiculaire à la surface, en N | poids d'un carter posé sur l'établi |
| $S$ | aire de la surface de contact, en m² ou en mm² | pastille de bride de diamètre 10 mm |
| 1 bar | 100 000 Pa | réseau d'air comprimé à 6 bar |
| 1 MPa | 1 N/mm² | limite de contact sur l'aluminium : 5 MPa |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Forces, poids<br/>et équilibre (3ème)"] --> N["Pression<br/>p = F / S (3ème)"]
    M["Proportionnalité<br/>(maths, 3ème)"] --> N
    N --> E["Pression dans<br/>les fluides (2nde)"]
    N --> H["Loi de Hooke<br/>et traction (1ère)"]
    H --> R["Contrainte et<br/>RDM (BUT)"]
    click P href "../fil-1-forces-equilibre/forces-poids-equilibre.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click E href "pression-fluides.md"
    click H href "hooke-traction.md"
    click R href "../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md"
```

Ce cours est le premier maillon du fil 4. Le [poids](../fil-1-forces-equilibre/forces-poids-equilibre.md) vu dans le fil 1 devient une force pressante, et la pression n'est qu'une [division et un produit en croix](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

En Seconde, la même relation décrit la [pression dans les fluides](pression-fluides.md) : l'air et l'huile poussent sur les parois et sur le piston d'un vérin. En Première, la [loi de Hooke](hooke-traction.md) relie la force à l'allongement d'une barre. Au BUT, la pression devient la **contrainte** $\sigma$ de la [résistance des matériaux](../../resistance-des-materiaux/fil-1-bases/contrainte-deformation-essai-traction.md) : même division d'une force par une surface, mais à l'intérieur de la pièce.

# Exemple travaillé

**Un carter de 20 kg est posé sur l'établi.** C'est un pavé de 200 mm × 100 mm × 50 mm. On le pose d'abord à plat, sur sa face de 200 mm × 100 mm, puis sur son petit côté, sur sa face de 100 mm × 50 mm. On prend $g = 9{,}81$ N/kg. On cherche la pression exercée sur l'établi dans chaque cas.

**Étape 1, calculer la force pressante.** C'est le poids du carter :

$$P = m \times g = 20 \times 9{,}81 = 196{,}2 \text{ N}$$

**Étape 2, calculer les deux surfaces.** À plat : $200 \times 100 = 20\,000$ mm². Sur le côté : $100 \times 50 = 5\,000$ mm².

**Étape 3, calculer les deux pressions.** À plat :

$$p_1 = \frac{196{,}2}{20\,000} \approx 0{,}0098 \text{ MPa}$$

Sur le côté :

$$p_2 = \frac{196{,}2}{5\,000} \approx 0{,}039 \text{ MPa}$$

**Étape 4, comparer.** La surface est 4 fois plus petite sur le côté, et la pression 4 fois plus grande : $0{,}0098 \times 4 \approx 0{,}039$ ✓. Le poids, lui, n'a pas changé.

![Carter de 20 kg posé à plat sur 20 000 mm² (0,0098 MPa) puis sur le côté sur 5 000 mm² (0,039 MPa, soit 4 fois plus)](img/prs-graphe-ex.svg)

**Sur le schéma.**

- **Les deux flèches violettes.** Elles représentent le même poids, 196,2 N, appliqué au centre de gravité du carter.
- **Les deux faces d'appui.** La face du dessous est 4 fois plus petite quand le carter est posé sur le côté.
- **Interprétation.** Le carter ne pèse pas plus lourd sur le côté, mais il appuie 4 fois plus fort sur chaque mm² de l'établi.

# Pièges classiques

> **Piège classique** : diviser une masse par une surface. La pression se calcule avec une force en newtons, jamais avec des kilogrammes. Une pièce de 5 kg exerce une force $P = 5 \times 9{,}81 \approx 49$ N : c'est ce nombre qu'on divise par la surface.

> **Piège n°2** : mélanger les mm² et les m². Une surface de 5 000 mm² vaut 0,005 m², pas 5 m². Le plus sûr à l'atelier : garder la force en N et la surface en mm², ce qui donne directement des MPa.

> **Piège n°3** : croire que la pression dépend seulement de la force. À force égale, la pression change avec la surface : c'est tout l'intérêt de la notion. Pour protéger une pièce, on agrandit la surface d'appui.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Debout sur une seule chaussure de sécurité

**Difficulté : 1/5**

**Énoncé.** Un technicien de 75 kg se tient un instant sur un seul pied, sur le plancher d'une mezzanine. La semelle de sa chaussure de sécurité touche le plancher sur une surface de 25 000 mm². On prend $g = 9{,}81$ N/kg.

1. Calculer la force pressante, c'est-à-dire le poids du technicien.
2. Calculer la pression exercée sur le plancher, en MPa.
3. Convertir cette pression en bar.

**Solution**

1. **Poids.** $P = 75 \times 9{,}81 = 735{,}75$ N.
2. **Pression.** $p = 735{,}75 / 25\,000 \approx 0{,}029$ MPa.
3. **En bar.** 1 MPa = 10 bar, donc $p \approx 0{,}29$ bar.

::: demonstration

**Données.** $m = 75$ kg ; $g = 9{,}81$ N/kg ; $S = 25\,000$ mm².

**On cherche.** La force pressante $F$ et la pression $p$, en MPa puis en bar.

**Raisonnement.** Démonstration directe : la force pressante est le poids ; on applique $p = F / S$ avec la force en newtons et la surface en mm², ce qui donne des MPa.

**Étape 1, force pressante.** Le technicien est immobile : le plancher porte tout son poids.

$$F = P = m \times g = 75 \times 9{,}81 = 735{,}75 \text{ N}$$

**Étape 2, pression.**

$$p = \frac{F}{S} = \frac{735{,}75}{25\,000} \approx 0{,}029 \text{ MPa}$$

**Étape 3, conversion.** Comme 1 MPa = 10 bar, on multiplie par 10 : $p \approx 0{,}29$ bar.

**Conclusion.** Debout sur un pied, le technicien exerce sur le plancher une pression d'environ 0,029 MPa, soit 0,29 bar.

:::

```python run
MASS_KG = 75
GRAVITY = 9.81            # N/kg
SOLE_AREA_MM2 = 25_000
BAR_PER_MPA = 10


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


force = MASS_KG * GRAVITY
pressure = force / SOLE_AREA_MM2
print(f"force pressante : {fr(force, 2)} N")
print(f"pression : {fr(pressure)} MPa, soit {fr(pressure * BAR_PER_MPA, 2)} bar")
```

![Exercice 1 : technicien de 75 kg debout sur un pied ; poids 735,75 N réparti sur la semelle de 25 000 mm² ; pression ≈ 0,029 MPa, soit ≈ 0,29 bar](img/prs-semelle.svg)

**Sur le schéma.**

- **La flèche violette.** Elle représente le poids, 735,75 N, qui appuie sur le plancher.
- **La bande orange.** C'est la surface de la semelle, 25 000 mm², sur laquelle le poids se répartit.
- **Interprétation.** Une grande semelle répartit le poids : la pression reste faible, environ 0,29 bar.

## Exercice 2 — Une pièce sur quatre tampons

**Difficulté : 2/5**

Une pièce de 12 kg repose sur 4 tampons en caoutchouc identiques, de diamètre 20 mm. Le poids se répartit également sur les 4 tampons. On prend $g = 9{,}81$ N/kg.

1. Calculer le poids de la pièce, puis la force qui appuie sur chaque tampon.
2. Calculer la surface de contact d'un tampon.
3. Calculer la pression sous un tampon, en MPa, puis en bar.

**Solution**

1. Le poids vaut $P = 12 \times 9{,}81 = 117{,}72$ N. Chaque tampon porte le quart du poids : $117{,}72 \div 4 = 29{,}43$ N.

2. Le contact est un disque de diamètre 20 mm, donc de rayon 10 mm :

   $$S = \pi \times 10^2 \approx 314{,}2 \text{ mm}^2$$

3. La pression sous un tampon vaut :

   $$p = \frac{29{,}43}{314{,}2} \approx 0{,}094 \text{ MPa}$$

   Comme 1 MPa = 10 bar, cela fait environ 0,94 bar : moins que la pression d'un pneu de vélo.

::: demonstration

**Données.** $m = 12$ kg ; $g = 9{,}81$ N/kg ; 4 tampons de diamètre $d = 20$ mm.

**Force sur un tampon.**

$$P = m \times g = 12 \times 9{,}81 = 117{,}72 \text{ N}$$

$$F = \frac{P}{4} = \frac{117{,}72}{4} = 29{,}43 \text{ N}$$

**Surface d'un tampon.**

:::: calcul Aire du disque de contact
- [3] L'aire d'un disque de rayon $r$ vaut :

  $$S = \pi \times r^2$$

- [4] Le rayon est la moitié du diamètre : $r = 20 \div 2 = 10$ mm, et $r^2 = 100$ mm².
- [1] L'aire du contact vaut :

  $$S = \pi \times 100 \approx 314{,}2 \text{ mm}^2$$

::::

**Pression.**

:::: calcul Pression sous un tampon
- [3] On écrit la relation de la pression :

  $$p = \frac{F}{S}$$

- [4] La force est en N et la surface en mm² : le résultat sera en MPa.
- [1] Application numérique :

  $$p = \frac{29{,}43}{314{,}2} \approx 0{,}094 \text{ MPa}$$

::::

**Conversion.** 1 MPa = 1 000 000 Pa et 1 bar = 100 000 Pa, donc 1 MPa = 10 bar :

$$0{,}094 \times 10 = 0{,}94 \text{ bar}$$

**Conclusion.** Chaque tampon porte 29,43 N sur 314,2 mm², soit environ 0,094 MPa, c'est-à-dire 0,94 bar.

:::

```python run
import math

masse = 12          # masse de la pièce, en kg
g = 9.81            # intensité de la pesanteur, en N/kg
nb_tampons = 4
diametre = 20       # diamètre d'un tampon, en mm
poids = masse * g
force_tampon = poids / nb_tampons
surface = math.pi * (diametre / 2) ** 2
pression = force_tampon / surface
print(f"force sur un tampon : {force_tampon:.2f} N")
print(f"surface : {surface:.1f} mm²")
print(f"pression : {pression:.3f} MPa, soit {pression * 10:.2f} bar")
```

![Pièce de 12 kg posée sur 4 tampons de diamètre 20 mm : chaque tampon porte 29,43 N sur 314,2 mm², la pression vaut environ 0,094 MPa](img/prs-graphe-ex1.svg)

**Sur le schéma.**

- **La flèche violette.** C'est le poids de la pièce, 117,7 N, au centre de la pièce.
- **Les quatre flèches orange.** Ce sont les actions des tampons sur la pièce : 29,43 N chacune, et leur somme compense le poids.
- **Interprétation.** Chaque tampon ne porte que le quart du poids : multiplier les appuis, c'est diviser la force sur chacun.

## Exercice 3 — Les pieds d'un banc en bois

**Difficulté : 3/5**

On veut poser une machine de 800 N sur un banc en bois. Le bois du plateau supporte au plus 0,5 MPa sans être marqué. La machine repose sur 4 pieds carrés identiques.

1. Calculer la surface d'appui totale minimale.
2. Des pieds de 20 mm × 20 mm conviennent-ils ?
3. On choisit des pieds de 25 mm × 25 mm. Calculer la pression sur le bois.

**Solution**

1. On isole la surface dans la relation de la pression :

   $$S = \frac{F}{p} = \frac{800}{0{,}5} = 1\,600 \text{ mm}^2$$

2. Quatre pieds de 20 mm × 20 mm donnent $4 \times 400 = 1\,600$ mm². La pression vaut alors exactement 0,5 MPa : on est à la limite, sans aucune marge. Au moindre choc, le bois sera marqué.

3. Quatre pieds de 25 mm × 25 mm donnent $4 \times 625 = 2\,500$ mm² :

   $$p = \frac{800}{2\,500} = 0{,}32 \text{ MPa}$$

   La pression est sous la limite de 0,5 MPa : le bois tient avec une marge.

::: demonstration

**Données.** $F = 800$ N ; pression admissible $p_{\text{adm}} = 0{,}5$ MPa ; 4 pieds carrés.

**Surface minimale.**

:::: calcul Surface d'appui minimale
- [3] On part de la relation de la pression :

  $$p = \frac{F}{S}$$

- [4] Par produit en croix, on isole la surface : $S = F / p$.
- [1] Avec la pression admissible :

  $$S_{\text{min}} = \frac{800}{0{,}5} = 1\,600 \text{ mm}^2$$

::::

**Pieds de 20 mm × 20 mm.**

$$S = 4 \times 20 \times 20 = 1\,600 \text{ mm}^2 = S_{\text{min}}$$

La pression vaut exactement la limite : ce choix ne laisse aucune marge.

**Pieds de 25 mm × 25 mm.**

:::: calcul Pression avec des pieds de 25 mm
- [3] On calcule la surface totale :

  $$S = 4 \times 25 \times 25 = 2\,500 \text{ mm}^2$$

- [4] Un pied mesure $25 \times 25 = 625$ mm², et $4 \times 625 = 2\,500$ mm².
- [1] On applique la relation de la pression :

  $$p = \frac{800}{2\,500} = 0{,}32 \text{ MPa}$$

::::

**Conclusion.** Il faut au moins 1 600 mm² d'appui ; les pieds de 25 mm × 25 mm donnent 0,32 MPa, sous la limite de 0,5 MPa.

:::

```python run
force = 800          # poids de la machine, en N
p_adm = 0.5          # pression admissible du bois, en MPa
nb_pieds = 4
surface_min = force / p_adm
print(f"surface minimale : {surface_min:.0f} mm²")
for cote in (20, 25):
    surface = nb_pieds * cote ** 2
    pression = force / surface
    print(f"pieds de {cote} mm : S = {surface} mm², p = {pression:.2f} MPa")
```

![Courbe p = 800 / S : la limite de 0,5 MPa est atteinte pour 1 600 mm² ; avec 4 pieds de 25 mm × 25 mm, S = 2 500 mm² et p = 0,32 MPa](img/prs-graphe-ex2.svg)

**Sur le graphe.**

- **La courbe violette.** Elle donne la pression sur le bois pour chaque surface d'appui, avec $F = 800$ N.
- **La ligne rouge.** C'est la limite du bois, 0,5 MPa ; elle coupe la courbe à 1 600 mm².
- **Le point vert.** Il correspond aux pieds de 25 mm × 25 mm : 2 500 mm² et 0,32 MPa, dans la zone sûre.
- **Interprétation.** À droite de 1 600 mm², la courbe passe sous la ligne rouge : toute surface plus grande protège le bois.

## Exercice 4 — Une plaque sous le pied d'une machine

**Difficulté : 3/5**

**Énoncé.** Une machine de 4 000 N repose sur 4 pieds ronds de diamètre 30 mm ; son poids se répartit également. Le revêtement en résine du sol de l'atelier supporte au plus 0,5 MPa.

1. Calculer la force sur un pied et la surface d'un pied.
2. Calculer la pression sous un pied. Le revêtement est-il abîmé ?
3. On glisse sous chaque pied une plaque carrée en acier. Quelle aire minimale doit-elle avoir ? Quel côté minimal ?
4. On choisit des plaques de 50 mm × 50 mm. Calculer la nouvelle pression sur la résine.

**Solution**

1. **Un pied.** $F = 4\,000 \div 4 = 1\,000$ N ; $S = \pi \times 15^2 \approx 706{,}9$ mm².
2. **Pression.** $p = 1\,000 / 706{,}9 \approx 1{,}41$ MPa : c'est plus que 0,5 MPa, la résine est marquée.
3. **Plaque.** $S = 1\,000 / 0{,}5 = 2\,000$ mm² ; le côté doit dépasser $\sqrt{2\,000} \approx 44{,}7$ mm.
4. **Avec 50 mm.** $S = 2\,500$ mm² et $p = 1\,000 / 2\,500 = 0{,}4$ MPa, sous la limite.

::: demonstration

**Données.** Poids $P = 4\,000$ N sur 4 pieds ; diamètre d'un pied 30 mm ; limite du revêtement $p_{\max} = 0{,}5$ MPa.

**On cherche.** La pression sous un pied nu, puis la plaque qui ramène la pression sous la limite.

**Raisonnement.** Démonstration directe : on calcule la pression avec $p = F / S$, puis on isole la surface, $S = F / p$, pour trouver la plaque.

**Étape 1, force et surface.** Chaque pied porte le quart du poids, soit 1 000 N. Le contact est un disque de rayon 15 mm :

$$S = \pi \times 15^2 \approx 706{,}9 \text{ mm}^2$$

**Étape 2, pression sous un pied nu.**

$$p = \frac{F}{S} = \frac{1\,000}{706{,}9} \approx 1{,}41 \text{ MPa}$$

C'est près de 3 fois la limite de 0,5 MPa.

**Étape 3, aire minimale.** On isole $S$ :

$$S_{\min} = \frac{F}{p_{\max}} = \frac{1\,000}{0{,}5} = 2\,000 \text{ mm}^2$$

L'aire d'un carré de côté $c$ vaut $c^2$ : il faut $c^2 \geq 2\,000$, donc $c \geq \sqrt{2\,000} \approx 44{,}7$ mm.

**Étape 4, plaque de 50 mm.** $S = 50 \times 50 = 2\,500$ mm² :

$$p = \frac{1\,000}{2\,500} = 0{,}4 \text{ MPa}$$

**Conclusion.** Sans plaque, la pression atteint 1,41 MPa et marque la résine ; une plaque de 50 mm × 50 mm la ramène à 0,4 MPa.

:::

```python run
from math import pi, sqrt

MACHINE_WEIGHT_N = 4000
FEET = 4
FOOT_DIAMETER_MM = 30
FLOOR_LIMIT_MPA = 0.5
PLATE_SIDE_MM = 50


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


force = MACHINE_WEIGHT_N / FEET
foot_area = pi * (FOOT_DIAMETER_MM / 2) ** 2
print(f"force sur un pied : {fr(force, 0)} N ; surface : {fr(foot_area, 1)} mm²")
print(f"pression sous un pied nu : {fr(force / foot_area)} MPa")
minimum_area = force / FLOOR_LIMIT_MPA
print(f"aire minimale : {fr(minimum_area, 0)} mm² ; côté minimal : {fr(sqrt(minimum_area), 1)} mm")
print(f"avec une plaque de {PLATE_SIDE_MM} mm : {fr(force / PLATE_SIDE_MM ** 2)} MPa")
```

![Exercice 4 : pied de machine de diamètre 30 mm chargé de 1000 N ; pression ≈ 1,41 MPa sur la résine sans plaque ; avec une plaque de 50 mm × 50 mm, 2500 mm², la pression tombe à 0,4 MPa, sous la limite de 0,5 MPa](img/prs-plaque.svg)

**Sur le schéma.**

- **À gauche.** Le pied nu concentre 1 000 N sur 706,9 mm² : 1,41 MPa.
- **À droite.** La plaque étale la même force sur 2 500 mm² : 0,4 MPa.
- **Interprétation.** La force n'a pas changé ; seule la surface a grandi, et la pression a été divisée par environ 3,5.

## Exercice 5 — Le patin d'un vérin de bridage

**Difficulté : 4/5**

**Énoncé.** Sur un montage, un vérin pneumatique bride une pièce en aluminium. L'air comprimé, à 6 bar, pousse un piston de diamètre 50 mm. La tige du vérin appuie sur la pièce par un patin carré. L'aluminium ne doit pas subir plus de 5 MPa.

1. Convertir 6 bar en MPa, puis calculer la surface du piston.
2. Calculer la force pressante que l'air exerce sur le piston. On admet que la tige transmet toute cette force au patin.
3. Avec un patin de 15 mm × 15 mm, la pièce est-elle marquée ?
4. Quelle aire minimale le patin doit-il avoir ? Un patin de 20 mm × 20 mm convient-il ?

**Solution**

1. **Conversion.** 1 MPa = 10 bar, donc 6 bar = 0,6 MPa ; $S = \pi \times 25^2 \approx 1\,963{,}5$ mm².
2. **Force.** $F = 0{,}6 \times 1\,963{,}5 \approx 1\,178$ N.
3. **Patin de 15 mm.** $p = 1\,178 / 225 \approx 5{,}24$ MPa : plus de 5 MPa, la pièce est marquée.
4. **Aire minimale.** $S = 1\,178 / 5 \approx 235{,}6$ mm². Le patin de 20 mm offre 400 mm² : $p \approx 2{,}95$ MPa, il convient.

::: demonstration

**Données.** Pression de l'air 6 bar ; piston de diamètre 50 mm ; patin carré de 15 mm puis de 20 mm de côté ; limite de l'aluminium 5 MPa.

**On cherche.** La force du vérin et la pression sous chaque patin.

**Raisonnement.** Démonstration directe : on utilise deux fois la même relation. Côté air, on connaît $p$ et $S$ et l'on calcule $F = p \times S$. Côté pièce, on connaît $F$ et $S$ et l'on calcule $p = F / S$.

**Étape 1, conversion et surface du piston.** 6 bar = 0,6 MPa. Le piston est un disque de rayon 25 mm :

$$S_{\text{piston}} = \pi \times 25^2 \approx 1\,963{,}5 \text{ mm}^2$$

**Étape 2, force du vérin.** Avec des MPa et des mm², la force sort en newtons :

$$F = p \times S = 0{,}6 \times 1\,963{,}5 \approx 1\,178 \text{ N}$$

**Étape 3, patin de 15 mm.** Sa surface vaut $15 \times 15 = 225$ mm² :

$$p = \frac{1\,178}{225} \approx 5{,}24 \text{ MPa}$$

C'est plus que 5 MPa : l'aluminium est marqué.

**Étape 4, aire minimale.** On isole la surface :

$$S_{\min} = \frac{F}{p_{\max}} = \frac{1\,178}{5} \approx 235{,}6 \text{ mm}^2$$

Le patin de 20 mm offre $20 \times 20 = 400$ mm², et la pression tombe à $1\,178 / 400 \approx 2{,}95$ MPa.

**Conclusion.** Le vérin pousse avec environ 1 178 N ; le patin de 15 mm marque la pièce, celui de 20 mm la protège.

:::

```python run
from math import pi

AIR_PRESSURE_BAR = 6
BAR_PER_MPA = 10
PISTON_DIAMETER_MM = 50
ALUMINIUM_LIMIT_MPA = 5
PAD_SIDES_MM = (15, 20)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


air_pressure = AIR_PRESSURE_BAR / BAR_PER_MPA
piston_area = pi * (PISTON_DIAMETER_MM / 2) ** 2
force = air_pressure * piston_area
print(f"pression de l'air : {fr(air_pressure, 1)} MPa ; surface du piston : {fr(piston_area, 1)} mm²")
print(f"force du vérin : {fr(force, 0)} N")
print(f"aire minimale du patin : {fr(force / ALUMINIUM_LIMIT_MPA, 1)} mm²")
for side in PAD_SIDES_MM:
    contact = force / side ** 2
    verdict = "pièce marquée" if contact > ALUMINIUM_LIMIT_MPA else "pièce protégée"
    print(f"patin de {side} mm : {fr(contact)} MPa → {verdict}")
```

![Exercice 5 : vérin à 6 bar (0,6 MPa) sur un piston de 1963,5 mm², force ≈ 1178 N ; pression sous le patin de 15 mm ≈ 5,24 MPa, au-dessus de la limite de 5 MPa ; sous le patin de 20 mm ≈ 2,95 MPa](img/prs-patin.svg)

**Sur le graphe.**

- **La barre rouge.** Le patin de 15 mm dépasse de peu la limite de 5 MPa.
- **La barre verte.** Le patin de 20 mm reste bien en dessous, à 2,95 MPa.
- **Interprétation.** Une même force de 1 178 N peut marquer ou non la pièce : tout dépend de la surface du patin.

## Exercice 6 — Le bridage d'une pièce

**Difficulté : 4/5**

Sur un montage d'usinage, une bride serre une pièce en aluminium avec une force de 200 N. Elle appuie sur la pièce par une pastille de contact de diamètre 10 mm. Pour ne pas marquer l'aluminium, la pression de contact ne doit pas dépasser 5 MPa.

![Bride de serrage sur un montage d'usinage : la vis serre la bride, qui appuie sur la pièce en aluminium par une pastille de diamètre 10 mm avec une force de 200 N](img/prs-montage.svg)

1. Calculer la surface de contact de la pastille.
2. Calculer la pression de contact. Le bridage marque-t-il la pièce ?
3. Un opérateur remplace la pastille par une vis à bout pointu, dont le contact mesure 2 mm de diamètre. Calculer la nouvelle pression et conclure.
4. Avec la pastille, quelle force de serrage maximale peut-on appliquer ?

**Solution**

1. La pastille touche la pièce sur un disque de rayon 5 mm :

   $$S = \pi \times 5^2 \approx 78{,}54 \text{ mm}^2$$

2. La pression de contact vaut :

   $$p = \frac{200}{78{,}54} \approx 2{,}55 \text{ MPa}$$

   C'est moins que 5 MPa : le bridage ne marque pas la pièce.

3. Le bout pointu touche sur un disque de rayon 1 mm, soit $S = \pi \times 1^2 \approx 3{,}14$ mm² :

   $$p = \frac{200}{3{,}14} \approx 63{,}7 \text{ MPa}$$

   C'est plus de 12 fois la limite : la vis poinçonne l'aluminium. La surface est 25 fois plus petite, la pression 25 fois plus grande.

4. On isole la force, avec la pression admissible :

   $$F_{\text{max}} = p \times S = 5 \times 78{,}54 \approx 392{,}7 \text{ N}$$

::: demonstration

**Données.** $F = 200$ N ; pastille de diamètre 10 mm ; bout pointu de diamètre 2 mm ; $p_{\text{adm}} = 5$ MPa.

**Pression avec la pastille.**

:::: calcul Pression de contact de la pastille
- [3] On écrit l'aire du contact puis la relation de la pression :

  $$S = \pi \times r^2 \qquad p = \frac{F}{S}$$

- [4] Le rayon vaut $10 \div 2 = 5$ mm, donc $S = \pi \times 25 \approx 78{,}54$ mm².
- [1] Application numérique :

  $$p = \frac{200}{78{,}54} \approx 2{,}55 \text{ MPa}$$

::::

On compare : $2{,}55 < 5$, la pièce n'est pas marquée.

**Pression avec le bout pointu.**

:::: calcul Pression de contact du bout pointu
- [4] Le rayon vaut $2 \div 2 = 1$ mm, donc $S = \pi \times 1 \approx 3{,}14$ mm².
- [1] Application numérique :

  $$p = \frac{200}{3{,}14} \approx 63{,}7 \text{ MPa}$$

- [4] Comparaison avec la limite : $63{,}7 \div 5 \approx 12{,}7$, la limite est dépassée plus de 12 fois.
- [2] Le diamètre est divisé par 5, donc l'aire est divisée par $5^2 = 25$ et la pression multipliée par 25.
- [1] La pression de contact du bout pointu vaut environ 63,7 MPa, plus de 12 fois la limite.

::::

**Force maximale avec la pastille.**

:::: calcul Force de serrage maximale
- [3] On part de la relation de la pression et on isole la force :

  $$F = p \times S$$

- [4] La pression est en MPa, donc en N/mm², et l'aire en mm² : la force sera en N.
- [1] Avec la pression admissible et l'aire de la pastille :

  $$F_{\text{max}} = 5 \times 78{,}54 \approx 392{,}7 \text{ N}$$

::::

**Conclusion.** Avec la pastille, la pression vaut 2,55 MPa, sous la limite de 5 MPa ; avec le bout pointu, 63,7 MPa, et la pièce est marquée. La pastille accepte jusqu'à environ 392,7 N de serrage.

:::

```python run
import math

force = 200      # force de serrage, en N
p_adm = 5        # pression admissible de l'aluminium, en MPa
for nom, diametre in (("pastille", 10), ("bout pointu", 2)):
    surface = math.pi * (diametre / 2) ** 2
    pression = force / surface
    print(f"{nom} : S = {surface:.2f} mm², p = {pression:.2f} MPa")
surface_pastille = math.pi * 5 ** 2
print(f"force maximale avec la pastille : {p_adm * surface_pastille:.1f} N")
```

![Pression de contact sous la bride : 2,55 MPa avec la pastille de diamètre 10 mm, sous la limite de 5 MPa ; 63,7 MPa avec le bout pointu de diamètre 2 mm ; force maximale admissible avec la pastille : 392,7 N](img/prs-graphe-ex3.svg)

**Sur le schéma.**

- **La barre verte.** Avec la pastille, la pression de 2,55 MPa reste sous la ligne orange de 5 MPa.
- **La barre rouge.** Avec le bout pointu, la pression de 63,7 MPa crève le haut du graphique : elle est coupée par le zigzag.
- **Le cadre de droite.** Il donne la force maximale admissible avec la pastille : 392,7 N.
- **Interprétation.** Pour serrer fort sans marquer, on ne change pas la force : on agrandit la surface de contact.

## Exercice 7 — Les patins d'un tour posé sur une résine (exercice pivot : protéger le sol)

**Difficulté : 5/5**

**Énoncé.** On installe un tour de 1 200 kg sur 4 pieds réglables, sur un sol en résine qui supporte au plus 1 MPa. Le tour n'est pas équilibré : chacun des 2 pieds côté poupée porte 2 fois plus que chacun des 2 pieds côté contre-pointe. Le fournisseur propose des patins ronds de diamètre 60 mm, 80 mm ou 100 mm. On prend $g = 9{,}81$ N/kg.

![Exercice 7 : tour de 1200 kg sur 4 pieds ; côté poupée, 2 pieds portant chacun 2x ; côté contre-pointe, 2 pieds portant chacun x ; sol en résine limité à 1 MPa](img/prs-tour.svg)

**Rappel.** [Résoudre une équation du premier degré](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : on regroupe les termes en $x$, puis on divise les deux membres par le nombre qui multiplie $x$.

**Rappel.** [Deux grandeurs proportionnelles](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) varient dans le même rapport : à surface égale, une force 2 fois plus grande donne une pression 2 fois plus grande.

1. Calculer le poids du tour. On note $x$ la force sur un pied côté contre-pointe : écrire et résoudre l'équation qui traduit l'équilibre.
2. Avec les patins de 60 mm, calculer la pression sous chaque pied. Le sol tient-il ?
3. Calculer le diamètre minimal d'un patin côté poupée.
4. Choisir les patins.

**Solution**

1. **Forces.** $P = 1\,200 \times 9{,}81 = 11\,772$ N. Les 4 pieds portent tout le poids : $2x + 2x + x + x = 6x = 11\,772$, donc $x = 1\,962$ N et $2x = 3\,924$ N.
2. **Patins de 60 mm.** $S \approx 2\,827$ mm². Côté poupée, $p \approx 1{,}39$ MPa : le sol est marqué. Côté contre-pointe, $p \approx 0{,}69$ MPa : il tient.
3. **Diamètre minimal.** $S \geq 3\,924$ mm², donc $r^2 \geq 3\,924 / \pi \approx 1\,249$, $r \geq 35{,}3$ mm et un diamètre d'au moins 70,7 mm.
4. **Choix.** Le patin de 80 mm donne 0,78 MPa côté poupée et 0,39 MPa côté contre-pointe.

**Décision : poser le tour sur 4 patins de 80 mm ; ceux de 60 mm marqueraient la résine sous la poupée, à 1,39 MPa.**

::: demonstration

**Données.** $m = 1\,200$ kg ; $g = 9{,}81$ N/kg ; 2 pieds portant $2x$ et 2 pieds portant $x$ ; limite du sol 1 MPa ; patins de diamètre 60 mm, 80 mm ou 100 mm.

**On cherche.** La force sur chaque pied, la pression sous chaque patin, puis le plus petit patin qui protège le sol.

**Raisonnement.** Démonstration directe : l'équilibre du tour donne une équation en $x$ ; on calcule ensuite les pressions avec $p = F / S$, puis on isole la surface et le rayon.

**Étape 1, équilibre.** Le tour est immobile : la somme des forces des 4 pieds compense son poids, $P = 1\,200 \times 9{,}81 = 11\,772$ N.

$$2x + 2x + x + x = 11\,772 \quad \text{donc} \quad 6x = 11\,772$$

On divise par 6 : $x = 1\,962$ N côté contre-pointe et $2x = 3\,924$ N côté poupée.

**Étape 2, patins de 60 mm.** La surface vaut $\pi \times 30^2 \approx 2\,827{,}4$ mm² :

$$p_{\text{poupée}} = \frac{3\,924}{2\,827{,}4} \approx 1{,}39 \text{ MPa}$$

À surface égale, la pression est proportionnelle à la force : côté contre-pointe, elle est 2 fois plus petite, environ 0,69 MPa.

**Étape 3, diamètre minimal.** Il faut $S \geq 3\,924 / 1 = 3\,924$ mm², soit $\pi \times r^2 \geq 3\,924$ :

$$r^2 \geq \frac{3\,924}{\pi} \approx 1\,249{,}1 \qquad r \geq \sqrt{1\,249{,}1} \approx 35{,}3 \text{ mm}$$

Le diamètre doit atteindre 70,7 mm au moins : 60 mm ne suffit pas, 80 mm convient.

**Étape 4, patins de 80 mm.** $S = \pi \times 40^2 \approx 5\,026{,}5$ mm², d'où $3\,924 / 5\,026{,}5 \approx 0{,}78$ MPa côté poupée et 0,39 MPa côté contre-pointe.

**Conclusion.** Des patins de 80 mm gardent toutes les pressions sous 1 MPa ; on les pose aux 4 pieds pour garder un réglage identique.

:::

```python run
from math import pi, sqrt

LATHE_MASS_KG = 1200
GRAVITY = 9.81            # N/kg
FLOOR_LIMIT_MPA = 1.0
PAD_DIAMETERS_MM = (60, 80, 100)
HEAVY_TO_LIGHT_RATIO = 2


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


weight = LATHE_MASS_KG * GRAVITY
light = weight / (2 * HEAVY_TO_LIGHT_RATIO + 2)
heavy = HEAVY_TO_LIGHT_RATIO * light
print(f"poids : {fr(weight, 0)} N ; pied côté contre-pointe : {fr(light, 0)} N ; côté poupée : {fr(heavy, 0)} N")
minimum_radius = sqrt(heavy / FLOOR_LIMIT_MPA / pi)
print(f"diamètre minimal côté poupée : {fr(2 * minimum_radius, 1)} mm")
for diameter in PAD_DIAMETERS_MM:
    area = pi * (diameter / 2) ** 2
    heavy_pressure = heavy / area
    verdict = "sol protégé" if heavy_pressure <= FLOOR_LIMIT_MPA else "sol marqué"
    print(f"patin de {diameter} mm : poupée {fr(heavy_pressure)} MPa, "
          f"contre-pointe {fr(light / area)} MPa → {verdict}")
```

![Exercice 7 : pression sous les pieds du tour selon le diamètre du patin ; 60 mm : 1,39 MPa côté poupée, au-dessus de la limite de 1 MPa ; 80 mm : 0,78 MPa ; 100 mm : 0,5 MPa ; côté contre-pointe, la moitié](img/prs-tour-graphe.svg)

**Sur le graphe.**

- **Les barres orange.** Côté poupée, seul le patin de 60 mm dépasse la limite de 1 MPa.
- **Les barres bleues.** Côté contre-pointe, la pression vaut chaque fois la moitié : 0,69, 0,39 et 0,25 MPa.
- **Interprétation.** Le patin de 80 mm est le plus petit qui protège le sol partout ; celui de 100 mm n'apporterait qu'une marge inutile.

# Ce qu'il faut retenir

- Une force qui appuie perpendiculairement sur une surface est une force pressante.
- La pression décrit comment cette force se répartit sur la surface.
  - $\boldsymbol{p = \dfrac{F}{S}}$
- À force égale, la pression est inversement proportionnelle à la surface : surface divisée par 2, pression multipliée par 2.
- Le produit en croix donne la force maximale ou la surface minimale.
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{S = \dfrac{F}{p}}$
- L'unité légale est le pascal ; à l'atelier on utilise le bar et le MPa.
  - $\boldsymbol{1 \text{ bar} = 100\,000 \text{ Pa}}$
  - $\boldsymbol{1 \text{ MPa} = 1 \text{ N/mm}^2}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une pression | $p = F / S$ | Les formules |
| Trouver la force pressante d'une pièce posée | son poids, $P = m \times g$ | Exemple travaillé |
| Calculer l'aire d'un contact rond | $S = \pi \times r^2$, avec $r$ = diamètre ÷ 2 | Exercices 2 et 4 |
| Choisir une surface d'appui | $S = F / p$ | Exercices 3, 4 et 5 |
| Trouver une force maximale | $F = p \times S$ | Exercice 6 |
| Calculer la force d'un vérin | $F = p \times S$, avec $p$ en MPa et $S$ en mm² | Exercice 5 |
| Répartir un poids sur des appuis inégaux | équation d'équilibre, puis $p = F / S$ pour chaque appui | Exercice 7 |
| Obtenir directement des MPa | force en N, surface en mm² | Les unités de pression |
| Convertir | 1 bar = 100 000 Pa ; 1 MPa = 10 bar | Les unités de pression |

# Ressources et liens

- [Vidéos : la pression, force pressante et surface, collège (YouTube)](https://www.youtube.com/results?search_query=pression+force+pressante+surface+coll%C3%A8ge)
- [Vidéos : convertir les unités de pression, pascal, bar (YouTube)](https://www.youtube.com/results?search_query=unit%C3%A9s+de+pression+pascal+bar+conversion)
- [Vidéos : pourquoi un clou s'enfonce, la pression expliquée (YouTube)](https://www.youtube.com/results?search_query=pression+clou+surface+exp%C3%A9rience)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
