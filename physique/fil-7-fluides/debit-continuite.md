---
titre: Débit et continuité
niveau: intermediaire
classe: Terminale
tags: [terminale, fluides, débit volumique, vitesse moyenne, équation de continuité, conduite, pompe, temps de cycle]
ordre: 2
resume: Le débit est le volume de fluide qui traverse une section chaque seconde, Q = S × v. Un liquide se comprime très peu : ce qui entre d'un côté d'une conduite ressort de l'autre, S1 v1 = S2 v2. Ces deux relations fixent les diamètres des conduites et le temps de cycle d'un vérin.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression et statique des fluides](pression-statique-fluides.md) (1ère) et [vitesse instantanée](../fil-2-mouvement/mouvement-vitesse-instantanee.md) · outil maths : [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : [puissance hydraulique et vérins](puissance-hydraulique-verins.md) (BUT)

# Ce que la notion représente

## Le débit : un volume par seconde

Le **débit volumique** $Q$ est le volume de fluide qui traverse une section en une seconde. On l'exprime en m³/s dans les calculs, en L/min sur les catalogues de pompes : 15 L/min valent $2{,}5 \times 10^{-4}$ m³/s.

En une seconde, la colonne de fluide qui franchit une section de surface $S$ avance de la longueur $v$ : son volume vaut $S \times v$. D'où $Q = S \times v$, avec $v$ la vitesse moyenne du fluide dans la section.

::: facile
Le débit dit combien de liquide passe chaque seconde.
On le mesure en litres par minute.
Une pompe de 15 litres par minute remplit un seau en moins d'une minute.
:::

## La continuité : ce qui entre ressort

Un liquide se comprime très peu. Dans une conduite sans fuite, tout ce qui entre par un bout ressort par l'autre : le débit est le **même dans chaque section**. Si la conduite se rétrécit, le fluide accélère. Une section divisée par 4 donne une vitesse multipliée par 4.

![Continuité dans une conduite qui se rétrécit : dans le tube de diamètre 40 mm, l'huile avance à 1 m/s ; dans le tube de diamètre 20 mm, de section 4 fois plus petite, elle avance à 4 m/s ; le débit, 1,26 L/s, est le même partout](img/deb-tube.svg)

```mermaid
flowchart TB
    A["Tube Ø 40<br/>v = 1 m/s"] --> B["Même débit<br/>1,26 L/s"]
    B --> C["Tube Ø 20<br/>v = 4 m/s"]
```

> **À retenir** : rétrécir une conduite garde le débit et augmente la vitesse, donc les pertes et le bruit.

::: facile
Dans un tuyau, l'huile qui entre doit ressortir.
Si le tuyau devient étroit, l'huile va plus vite.
Le volume qui passe chaque seconde reste le même.
:::

## Série et parallèle

Quand une conduite se divise, les débits des branches **s'ajoutent** pour redonner le débit d'arrivée : c'est la loi des nœuds, la même qu'en électricité pour les intensités. Des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit.

![Lois des nœuds hydrauliques : en parallèle, une ligne de 25 L/min se partage en deux branches de 15 L/min et de 10 L/min, sous la même pression ; en série, le même débit traverse chaque élément](img/deb-noeud.svg)

::: facile
Un tuyau se partage en 2 tuyaux.
Les 2 débits ensemble font le débit du départ.
:::

# Les formules

## Débit et vitesse

$$Q = S \times v \qquad S = \frac{\pi \, D^2}{4}$$

**Ce que cela représente.**

- **Données.** Une pompe de 15 L/min, soit $2{,}5 \times 10^{-4}$ m³/s, refoule dans un tube de diamètre intérieur 12 mm.
- **Méthode.** On calcule la section, en m², puis $v = Q / S$.
- **Résultat.** $S = \pi \times 0{,}012^2 / 4 \approx 1{,}131 \times 10^{-4}$ m² et $v \approx 2{,}21$ m/s.
- **Interprétation.** À débit donné, la vitesse varie comme l'inverse du carré du diamètre : un diamètre divisé par 2 donne une vitesse multipliée par 4.

![Signification de Q = S v : en une seconde, la colonne d'huile qui franchit une section avance de la longueur v ; son volume vaut S × v ; dans un tube de diamètre 12 mm, S = 1,131 cm², à 2,21 m/s, cela fait 250 cm³ par seconde, soit 15 L/min](img/deb-colonne.svg)

## La continuité et la loi des nœuds

$$S_1 \, v_1 = S_2 \, v_2 \qquad Q = Q_1 + Q_2$$

**Ce que cela représente.**

- **Données.** Un tube de 40 mm, où l'huile va à 1 m/s, se raccorde à un tube de 20 mm.
- **Méthode.** On écrit l'égalité des débits : $v_2 = v_1 \, S_1 / S_2 = v_1 \, (D_1 / D_2)^2$.
- **Résultat.** $v_2 = 1 \times (40 / 20)^2 = 4$ m/s ; le débit vaut $12{,}57 \times 10^{-4} \times 1 \approx 1{,}26 \times 10^{-3}$ m³/s, soit 1,26 L/s.
- **Interprétation.** La continuité est un bilan de volume : rien ne se crée ni ne se perd entre deux sections.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $Q$ | débit volumique, en m³/s ; 1 L/min = $1{,}667 \times 10^{-5}$ m³/s | pompe de 15 L/min |
| $S$ | section intérieure de la conduite, en m² | Ø 12 mm : 1,131 cm² |
| $v$ | vitesse moyenne du fluide, en m/s | aspiration : 1,5 m/s au plus ; refoulement : 3 à 6 m/s |
| $D$ | diamètre intérieur, en m | tube Ø 12 ou Ø 16 |
| $t$ | durée d'une course de vérin, en s | $t = S \, d / Q$ |

**Les vitesses d'usage.** À l'aspiration, on garde $v$ sous 1,5 m/s, sinon la pompe aspire mal et des bulles de vapeur apparaissent : c'est la **cavitation**. Au refoulement, 3 à 6 m/s sont un bon compromis entre les pertes et l'encombrement. Croisées avec $Q = S v$, ces bornes fixent les diamètres de toute la ligne.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Débit et<br/>continuité (Tle)"]
    V["Vitesse<br/>instantanée (fil 2)"] --> N
    I["Intégrales<br/>(maths)"] --> N
    N --> H["Puissance hydraulique<br/>et vérins (BUT)"]
    N --> E["Bilans de<br/>puissance (fil 3)"]
    click S href "pression-statique-fluides.md"
    click V href "../fil-2-mouvement/mouvement-vitesse-instantanee.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click H href "puissance-hydraulique-verins.md"
    click E href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
```

La [statique](pression-statique-fluides.md) donnait la force d'un vérin ; le débit donne sa vitesse. La vitesse du fluide est une [vitesse moyenne](../fil-2-mouvement/mouvement-vitesse-instantanee.md) sur la section : au centre d'un tube, le fluide va plus vite que contre la paroi, et le débit exact est l'[intégrale](../../mathematiques/fil-1-linearite/integrales.md) de la vitesse sur la section.

La continuité est un bilan, comme les [bilans de puissance](../fil-3-energie-puissance/energetique-bilans-puissance.md). Au BUT, le débit multiplié par la pression donne la [puissance hydraulique](puissance-hydraulique-verins.md).

# Exemple travaillé

**Une pompe de 15 L/min refoule vers un vérin.** On veut une vitesse de 4 m/s au plus dans la conduite. Quel diamètre choisir ?

**Étape 1, le débit en m³/s.**

$$Q = \frac{15 \times 10^{-3}}{60} = 2{,}5 \times 10^{-4} \text{ m}^3/\text{s}$$

**Étape 2, la section minimale.**

$$S \geq \frac{Q}{v_{\max}} = \frac{2{,}5 \times 10^{-4}}{4} = 6{,}25 \times 10^{-5} \text{ m}^2 = 0{,}625 \text{ cm}^2$$

**Étape 3, le diamètre minimal.**

$$D \geq \sqrt{\frac{4 \, S}{\pi}} = \sqrt{\frac{4 \times 6{,}25 \times 10^{-5}}{\pi}} \approx 8{,}9 \times 10^{-3} \text{ m}$$

**Étape 4, le choix commercial.** On prend le tube de diamètre intérieur 12 mm, au-dessus de 8,9 mm. On vérifie la vitesse :

$$v = \frac{2{,}5 \times 10^{-4}}{1{,}131 \times 10^{-4}} \approx 2{,}21 \text{ m/s}$$

![Vitesse de l'huile en fonction du diamètre de la conduite pour 15 L/min : v = 4 Q / (π D²) ; la limite de 4 m/s impose D ≥ 8,9 mm ; avec le tube commercial de diamètre 12 mm, v = 2,21 m/s](img/deb-graphe-ex.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse chute vite quand le diamètre augmente.
- **Le point rouge.** La limite de 4 m/s est atteinte pour 8,9 mm.
- **Le point vert.** Le tube de 12 mm donne 2,21 m/s, bien sous la limite.
- **Interprétation.** Un diamètre un peu plus grand réduit beaucoup la vitesse, donc les pertes.

# Pièges classiques

> **Piège classique** : croire qu'une pompe crée de la pression. Une pompe crée un débit ; la pression naît de ce qui résiste en aval, la charge du vérin, les conduites, un étrangleur. Conduite bouchée, la pression monterait sans limite : c'est le rôle du **limiteur de pression**.

> **Piège n°2** : confondre série et parallèle. En parallèle, les débits s'ajoutent sous la même pression ; en série, le débit est commun et les chutes de pression s'ajoutent.

> **Piège n°3** : oublier la tige du vérin. En rentrée, l'huile pousse sur la face annulaire, plus petite : à même débit, la tige rentre plus vite. Et la chambre arrière rejette alors plus d'huile que la pompe n'en fournit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'aspiration de la pompe

Une pompe aspire 15 L/min dans une conduite de diamètre 25 mm. La vitesse d'aspiration doit rester sous 1,5 m/s.

1. Calculer la vitesse d'aspiration.
2. Quel diamètre minimal respecte la limite ?
3. Le tube de 16 mm conviendrait-il ?

**Solution**

1. $S = \pi \times 0{,}025^2 / 4 \approx 4{,}91 \times 10^{-4}$ m² et $v = 2{,}5 \times 10^{-4} / 4{,}91 \times 10^{-4} \approx 0{,}51$ m/s, bien sous 1,5 m/s.

2. $D_{\min} = \sqrt{4 \, Q / (\pi \, v_{\max})} \approx 14{,}6$ mm.

3. Avec 16 mm, $v \approx 1{,}24$ m/s : la limite est tenue, mais de peu. La ligne d'aspiration est plus grosse que la ligne de refoulement : c'est la règle d'atelier.

::: demonstration

**Données.** $Q = 2{,}5 \times 10^{-4}$ m³/s ; $v_{\max} = 1{,}5$ m/s ; diamètres 25 mm et 16 mm.

:::: calcul Vitesse dans la conduite de 25 mm
- [3] La vitesse vaut le débit divisé par la section :

  $$v = \frac{Q}{S} = \frac{4 \, Q}{\pi \, D^2}$$

- [4] $v = 4 \times 2{,}5 \times 10^{-4} / (\pi \times 0{,}025^2) \approx 0{,}509$ m/s.
- [1] L'huile est aspirée à 0,51 m/s.

::::

:::: calcul Diamètre minimal
- [3] On isole $D$ dans $v_{\max} = 4 Q / (\pi D^2)$ :

  $$D_{\min} = \sqrt{\frac{4 \, Q}{\pi \, v_{\max}}}$$

- [4] $D_{\min} = \sqrt{4 \times 2{,}5 \times 10^{-4} / (\pi \times 1{,}5)} \approx 0{,}0146$ m ; avec 16 mm, $v = 4 \times 2{,}5 \times 10^{-4} / (\pi \times 0{,}016^2) \approx 1{,}24$ m/s.
- [1] Le diamètre minimal vaut 14,6 mm ; le tube de 16 mm donne 1,24 m/s.

::::

**Conclusion.** Dans le tube de 25 mm, l'huile va à 0,51 m/s ; il faut au moins 14,6 mm, et le tube de 16 mm, à 1,24 m/s, tiendrait la limite de justesse.

:::

```python run
from math import pi, sqrt

debit = 15e-3 / 60          # en m³/s
v_max = 1.5                 # en m/s

for diametre in (0.025, 0.016):
    print(f"Ø {diametre * 1000:.0f} mm : v = {4 * debit / (pi * diametre**2):.2f} m/s")
print(f"diamètre minimal : {1000 * sqrt(4 * debit / (pi * v_max)):.1f} mm")
```

![Aspiration d'une pompe de 15 L/min : la vitesse doit rester sous 1,5 m/s ; dans la conduite de diamètre 25 mm, v = 0,51 m/s ; le diamètre minimal vaut 14,6 mm ; un tube de diamètre 16 mm donnerait 1,24 m/s](img/deb-graphe-ex1.svg)

**Sur le graphe.**

- **La droite rouge.** La limite d'aspiration, 1,5 m/s.
- **Le point vert.** Le tube de 25 mm est loin sous la limite.
- **Le point orange.** Le tube de 16 mm est juste sous la limite.
- **Interprétation.** À l'aspiration, on préfère la marge : une pompe qui cavite s'use vite et fait du bruit.

## Exercice 2 — La branche qui se partage

Une ligne de 20 L/min se divise en deux branches. Dans la branche A, de diamètre 10 mm, on mesure une vitesse de 2,5 m/s. La branche B a un diamètre de 8 mm.

1. Quel débit passe dans la branche A ?
2. Quel débit passe dans la branche B ?
3. À quelle vitesse l'huile circule-t-elle dans la branche B ?

**Solution**

1. $Q_A = \pi \times 0{,}01^2 / 4 \times 2{,}5 \approx 1{,}963 \times 10^{-4}$ m³/s, soit 11,78 L/min.

2. $Q_B = 20 - 11{,}78 = 8{,}22$ L/min.

3. $v_B = Q_B / S_B \approx 1{,}370 \times 10^{-4} / 5{,}03 \times 10^{-5} \approx 2{,}73$ m/s.

::: demonstration

**Données.** $Q = 20$ L/min ; $D_A = 10$ mm, $v_A = 2{,}5$ m/s ; $D_B = 8$ mm.

:::: calcul Débit de la branche A
- [3] Le débit vaut la section fois la vitesse :

  $$Q_A = \frac{\pi \, D_A^2}{4} \, v_A$$

- [4] $Q_A = 7{,}854 \times 10^{-5} \times 2{,}5 \approx 1{,}963 \times 10^{-4}$ m³/s, soit $1{,}963 \times 10^{-4} \times 60\,000 \approx 11{,}78$ L/min.
- [1] La branche A reçoit 11,78 L/min.

::::

:::: calcul Branche B
- [3] La loi des nœuds, puis la vitesse :

  $$Q_B = Q - Q_A \qquad v_B = \frac{4 \, Q_B}{\pi \, D_B^2}$$

- [4] $Q_B = 20 - 11{,}78 = 8{,}22$ L/min, soit $1{,}370 \times 10^{-4}$ m³/s ; $v_B = 1{,}370 \times 10^{-4} / 5{,}027 \times 10^{-5} \approx 2{,}73$ m/s.
- [1] La branche B reçoit 8,22 L/min à 2,73 m/s.

::::

**Conclusion.** Les 20 L/min se partagent en 11,78 L/min dans A et 8,22 L/min dans B, où l'huile circule à 2,73 m/s.

:::

```python run
from math import pi

debit_total = 20                 # en L/min
d_a, v_a, d_b = 0.010, 2.5, 0.008

q_a = pi * d_a**2 / 4 * v_a * 60000
q_b = debit_total - q_a
v_b = q_b / 60000 / (pi * d_b**2 / 4)
print(f"Q A = {q_a:.2f} L/min ; Q B = {q_b:.2f} L/min ; v B = {v_b:.2f} m/s")
```

![Ligne de 20 L/min partagée en deux branches : la branche A, de diamètre 10 mm, où l'huile va à 2,5 m/s, reçoit 11,78 L/min ; la branche B, de diamètre 8 mm, reçoit le reste, 8,22 L/min, à 2,73 m/s](img/deb-graphe-ex2.svg)

**Sur le schéma.**

- **La branche A.** La mesure de vitesse donne son débit, 11,78 L/min.
- **La branche B.** Elle reçoit le reste, 8,22 L/min.
- **Interprétation.** La loi des nœuds sert aussi de contrôle : une vitesse mesurée qui donnerait plus de 20 L/min dans A révélerait une erreur de mesure ou une fuite.

## Exercice 3 — Le cycle de la presse (exercice pivot : le débit fixe le temps de cycle)

La presse du cours de Première a un vérin de diamètre 100 mm, tige 56 mm, course 200 mm. Chaque cycle comprend la sortie de la tige, 3 s de travail, puis la rentrée. On veut un cycle de 10 s au plus. La ligne de refoulement a un diamètre de 12 mm.

![Circuit de la presse : une pompe aspire l'huile du réservoir et la refoule dans une ligne de diamètre 12 mm vers un distributeur, qui alimente le vérin de diamètre 100 mm, tige 56 mm, course 200 mm ; l'huile chassée du vérin retourne au réservoir](img/deb-montage.svg)

1. Avec une pompe de 15 L/min, calculer les durées de sortie et de rentrée, puis la durée du cycle.
2. Quel débit minimal faut-il pour 10 s ? On choisit une pompe de 25 L/min : durée du cycle et vitesse dans la ligne ?
3. Pendant la rentrée, quel débit sort de la chambre arrière du vérin ?

**Solution**

1. Volumes : 1 571 cm³ en sortie, 1 078 cm³ en rentrée ; à 250 cm³/s, 6,28 s et 4,31 s. Le cycle dure $6{,}28 + 3 + 4{,}31 \approx 13{,}6$ s : trop long.

2. Les deux courses doivent tenir en 7 s : $Q \geq 2\,649 / 7 \approx 378$ cm³/s, soit 22,7 L/min. Avec 25 L/min, 416,7 cm³/s : 3,77 s et 2,59 s, cycle de 9,36 s. Dans la ligne, $v = 416{,}7 / 1{,}131 \approx 368$ cm/s, soit 3,68 m/s.

3. La tige rentre à $416{,}7 / 53{,}91 \approx 7{,}73$ cm/s ; la face pleine chasse $78{,}54 \times 7{,}73 \approx 607$ cm³/s, soit 36,4 L/min, plus que la pompe ne débite.

::: demonstration

**Données.** $S = 78{,}54$ cm² ; $S_{\text{ann}} = 53{,}91$ cm² ; course 20 cm ; travail 3 s ; 15 L/min = 250 cm³/s ; 25 L/min = 416,7 cm³/s ; ligne de 1,131 cm².

:::: calcul Cycle avec 15 L/min
- [3] Une course dure le volume balayé divisé par le débit :

  $$t = \frac{S \times d}{Q}$$

- [4] $t_{\text{sortie}} = 1\,571 / 250 \approx 6{,}28$ s ; $t_{\text{rentrée}} = 1\,078 / 250 \approx 4{,}31$ s ; cycle $6{,}28 + 3 + 4{,}31 \approx 13{,}6$ s.
- [1] Avec 15 L/min, le cycle dure 13,6 s.

::::

:::: calcul Débit pour 10 s
- [3] Les deux courses doivent tenir dans le temps restant :

  $$Q_{\min} = \frac{V_{\text{sortie}} + V_{\text{rentrée}}}{10 - 3}$$

- [4] $Q_{\min} = (1\,571 + 1\,078) / 7 \approx 378$ cm³/s $\approx 22{,}7$ L/min ; avec 416,7 cm³/s : $1\,571 / 416{,}7 \approx 3{,}77$ s et $1\,078 / 416{,}7 \approx 2{,}59$ s, cycle 9,36 s ; $v = 416{,}7 / 1{,}131 \approx 368$ cm/s.
- [1] Il faut au moins 22,7 L/min ; avec 25 L/min, le cycle dure 9,36 s et l'huile va à 3,68 m/s dans la ligne.

::::

:::: calcul Débit chassé en rentrée
- [3] La continuité dans chaque chambre donne :

  $$v_{\text{tige}} = \frac{Q}{S_{\text{ann}}} \qquad Q_{\text{retour}} = S \times v_{\text{tige}}$$

- [4] $v_{\text{tige}} = 416{,}7 / 53{,}91 \approx 7{,}73$ cm/s ; $Q_{\text{retour}} = 78{,}54 \times 7{,}73 \approx 607$ cm³/s $\approx 36{,}4$ L/min.
- [1] En rentrée, la chambre arrière rejette 36,4 L/min.

::::

**Conclusion.** Avec 15 L/min, le cycle dure 13,6 s ; il faut au moins 22,7 L/min, et la pompe de 25 L/min donne 9,36 s. En rentrée, 36,4 L/min reviennent au réservoir : la ligne de retour se dimensionne pour ce débit.

:::

```python run
from math import pi

s_pleine = pi * 10**2 / 4                  # en cm²
s_annulaire = pi * (10**2 - 5.6**2) / 4    # en cm²
course, travail = 20, 3                    # cm, s

for debit_lmin in (15, 25):
    debit = debit_lmin * 1000 / 60         # en cm³/s
    sortie = s_pleine * course / debit
    rentree = s_annulaire * course / debit
    print(f"{debit_lmin} L/min : sortie {sortie:.2f} s, rentrée {rentree:.2f} s, cycle {sortie + travail + rentree:.2f} s")

debit_min = (s_pleine + s_annulaire) * course / (10 - travail)
retour = s_pleine * (25000 / 60) / s_annulaire
print(f"débit minimal : {debit_min * 60 / 1000:.1f} L/min ; retour en rentrée : {retour * 60 / 1000:.1f} L/min")
```

![Chronogramme du cycle de la presse : avec la pompe de 15 L/min, extension 6,28 s, usinage 3 s, rentrée 4,31 s, cycle 13,6 s, au-delà des 10 s demandés ; avec 25 L/min, extension 3,77 s, usinage 3 s, rentrée 2,59 s, cycle 9,36 s](img/deb-graphe-ex3.svg)

**Sur le graphe.**

- **La première ligne.** Avec 15 L/min, la sortie seule prend 6,28 s ; le cycle dépasse l'objectif.
- **La seconde ligne.** Avec 25 L/min, les deux courses raccourcissent et le cycle passe sous 10 s.
- **La barre orange.** La rentrée est plus courte que la sortie : la face annulaire est plus petite.
- **Interprétation.** La force se règle par la pression et le diamètre ; le temps de cycle se règle par le débit de la pompe.

# Ce qu'il faut retenir

- Le débit est un volume par seconde ; il vaut la section fois la vitesse moyenne.
  - $\boldsymbol{Q = S \times v}$
- Dans une conduite sans fuite, le débit se conserve : la vitesse s'ajuste à la section.
  - $\boldsymbol{S_1 \, v_1 = S_2 \, v_2}$
- En parallèle, les débits des branches s'ajoutent.
  - $\boldsymbol{Q = Q_1 + Q_2}$
- La durée d'une course de vérin dépend du débit, pas de la pression.
  - $\boldsymbol{t = \dfrac{S \times d}{Q}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir un débit | 1 L/min = $1{,}667 \times 10^{-5}$ m³/s | Les formules |
| Calculer une vitesse | $v = 4 Q / (\pi D^2)$ | Exercice 1 |
| Choisir un diamètre | $D = \sqrt{4 Q / (\pi v_{\max})}$ | Exemple travaillé |
| Partager un débit | $Q = Q_1 + Q_2$ | Exercice 2 |
| Calculer un temps de cycle | $t = S \, d / Q$ | Exercice 3 |

# Ressources et liens

- [Vidéos : débit volumique Q = S v (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9bit+volumique+Q+%3D+S+v+cours)
- [Vidéos : équation de continuité, conservation du débit (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quation+de+continuit%C3%A9+conservation+du+d%C3%A9bit+fluide)
- [Vidéos : cavitation d'une pompe (YouTube)](https://www.youtube.com/results?search_query=cavitation+pompe+hydraulique+explication)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
