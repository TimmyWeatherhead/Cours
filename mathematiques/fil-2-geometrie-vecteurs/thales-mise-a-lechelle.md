---
titre: Théorème de Thalès : proportions et mises à l'échelle
niveau: debutant
tags: [3eme, thalès, triangles semblables, réduction, agrandissement]
ordre: 2
resume: Les triangles emboîtés et les rapports égaux — mesurer l'inaccessible, réduire et agrandir les mécanismes — l'outil des projections et des semblables.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : repères et vecteurs → produit scalaire (1ère) → projections et torseurs (BUT)

# Ce que la notion représente

Deux droites parallèles découpent deux triangles **emboîtés** : le petit est une **réduction exacte** du grand, tous les rapports sont égaux.

```mermaid
flowchart TB
    A["Sommet A"] --- B["B"] --- C["C (base)"]
    A --- M["M"] --- N["N"]
    D1["(MN) ∥ (BC)"] --> F["Thalès : AM/AB = AN/AC = MN/BC<br/>le petit triangle est une réduction du grand"]
```

> **À retenir** : quand deux droites sont parallèles, **un seul rapport suffit** pour tout calculer — le facteur de réduction entre les deux triangles.

# La formule

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC} = k \qquad (\text{avec } (MN) \parallel (BC))$$

| Symbole | Signification | Remarque |
|---|---|---|
| $k$ | facteur de réduction ($k < 1$) ou d'agrandissement ($k > 1$) | le même pour les trois rapports |
| $AM/AB$ | rapport sur le premier côté | se mesure le long du même côté |
| $MN/BC$ | rapport des côtés parallèles | même $k$ |

Agrandir de $k$ multiplie les **longueurs** par $k$ mais les **aires** par $k^2$ (et les volumes par $k^3$) — c'est le piège classique des maquettes.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Pythagore : le triangle<br/>rectangle"] --> N["Thalès : les triangles<br/>semblables"] --> E1["Repères et vecteurs<br/>(2nde)"]
    N --> E2["Projections orthogonales<br/>(1ère, fil 2)"]
    E1 --> E3["Torseurs et changements<br/>d'échelle (BUT)"]
```

Pythagore contrôlait un **angle droit** ; Thalès transpose des **proportions** d'un triangle à l'autre. Ensemble, ils constituent la boîte à outils géométrique du collège : Pythagore pour les longueurs et les angles droits, Thalès pour mesurer l'inaccessible et changer d'échelle. La projection orthogonale du produit scalaire (1ère) est une application directe des triangles semblables.

# Exemple travaillé

Le mur pignon d'un atelier a une hauteur inconnue $h$. À midi, il projette une ombre de 4,5 m ; une règle de 1 m posée verticalement projette une ombre de 0,75 m.

1. Les rayons du soleil sont parallèles : les deux triangles (objet, ombre) sont semblables.
2. Thalès : $\dfrac{h}{1} = \dfrac{4{,}5}{0{,}75} = 6$, donc $h = 6$ m.

La règle sert d'**étalon** : on ramène une longueur inaccessible à une mesure au sol.

# Pièges classiques

> **Piège classique** : écrire les rapports "en croix" entre côtés qui ne se correspondent pas. Les rapports se prennent **le long du même triangle** : $AM/AB$ et $AN/AC$, jamais $AM/AN$ contre $AB/BC$ sans vérifier que les sommets se correspondent.

> **Piège n°2** : croire que l'aire se réduit comme les longueurs. Facteur $k$ sur les longueurs, $k^2$ sur les aires, $k^3$ sur les volumes : une maquette au 1:10 de boîtier pèse (en volume matière) 1000 fois moins.

> **Piège n°3** : appliquer Thalès sans parallélisme. Le théorème exige $(MN) \parallel (BC)$ ; sans cette hypothèse (ou sans sa réciproque pour la démontrer), rien n'est établi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Longueur inaccessible

Un chariot se déplace sur un rail horizontal. Un câble part du sommet du portique (hauteur 4 m) et s'attache au chariot à 6 m du pied du portique. À mi-chemin du chariot (3 m du pied), à quelle hauteur passe le câble ?

**Solution**

Le câble descend du sommet du portique (4 m) jusqu'au chariot (0 m). Le petit triangle, entre le point du câble à 3 m du pied et le chariot, est une réduction du grand : il reste $6 - 3 = 3$ m jusqu'au chariot, donc $\dfrac{h}{4} = \dfrac{3}{6} = 0{,}5$ et $h = 2$ m. Le câble passe à 2 m de hauteur à mi-course — le rapport du triangle donne toute la géométrie du mouvement.

## Exercice 2 — Réduction de maquette et volume de matière (exercice pivot : prototypage)

**Énoncé.** Un carter de réduction est prototypé en maquette à l'échelle 1:4 avant l'usinage définitif.

1. Une nervure mesure 18 mm sur la maquette : longueur réelle ?
2. La maquette pèse 60 g en résine. Quelle masse de matière pour le carter définitif, à densité égale ?
3. Le prototypage sert à vérifier les **proportions**. Quelles grandeurs ne peut-il PAS valider pour la pièce définitive ? Pourquoi ?

**Solution**

1. Réel = maquette × 4 : 72 mm.
2. Facteur de volume : $4^3 = 64$. Masse ≈ $60 \times 64 = 3840$ g ≈ 3,84 kg.
3. Ni les masses (facteur $k^3$), ni les rigidités et contraintes (qui dépendent des sections en $k^2$ et des moments quadratiques en $k^4$), ni les comportements thermiques. **La maquette valide la géométrie et l'assemblage, jamais le dimensionnement** : la RDM se calcule sur les dimensions réelles de la pièce (avec les intégrales du fil 1).

# Ce qu'il faut retenir

- $(MN) \parallel (BC) \Rightarrow \frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC} = k$ : un seul rapport, trois longueurs.
- Facteur $k$ sur les longueurs, $k^2$ sur les aires, $k^3$ sur les volumes.
- Image mentale : deux triangles emboîtés, le petit est la copie réduite du grand.
- En GMP : mesurer l'inaccessible (étalon), maquettes, projections.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mesurer une hauteur inaccessible | étalon + rapport d'ombres | Exemple travaillé |
| Trouver une longueur par similitude | $\frac{AM}{AB} = \frac{AN}{AC}$ | La formule |
| Passer de maquette au réel | longueurs × k, volumes × k³ | Exercice 2 |
| Prouver le parallélisme | réciproque de Thalès (rapports égaux) | Pièges classiques |

# Ressources et liens

- [Yvan Monka — Théorème de Thalès (3ème)](https://www.youtube.com/results?search_query=yvan+monka+thales+3%C3%A8me)
- [Ilemaths — exercices sur Thalès](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
