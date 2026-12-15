---
id: Timmy-PHY-FLU-DCON-001
titre: Débit et continuité
niveau: intermediaire
classe: Terminale
tags: [terminale, fluides, débit volumique, vitesse moyenne, équation de continuité, conduite, pompe, temps de cycle]
ordre: 2
resume: Le débit est le volume de fluide qui traverse une section chaque seconde, Q = S × v. Un liquide se comprime très peu : ce qui entre d'un côté d'une conduite ressort de l'autre, S1 v1 = S2 v2. Ces deux relations fixent les diamètres des conduites et le temps de cycle d'un vérin.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression et statique des fluides](pression-statique-fluides.md) (1ère) et [vitesse instantanée](../fil-2-mouvement/mouvement-vitesse-instantanee.md) · outil maths : [intégrales](../../mathematiques/fil-1-linearite/integrales.md) · **Sert à** : [puissance hydraulique et vérins](puissance-hydraulique-verins.md) (BUT)

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Terminale (spécialité, 2019), partie « Modéliser l'écoulement d'un fluide », étudie l'écoulement d'un fluide en régime permanent, le débit volumique d'un fluide incompressible et la conservation de ce débit pour déterminer la vitesse du fluide, puis la relation de Bernoulli. Il ne parle ni de conduites qui se partagent en branches, ni de vérins, ni de cavitation : ce cours les ajoute pour les circuits hydrauliques de l'atelier. Le programme de spécialité de Première de cette voie ne traite que des fluides au repos ; celui de Première STI2D ne parle ni de pression ni de débit. En série STI2D, le programme de physique-chimie et mathématiques de Terminale étudie la pression dans un fluide incompressible en équilibre et renvoie la dynamique des fluides à l'enseignement supérieur ; sur ce site, le débit des circuits hydrauliques est repris dans le cours de BUT sur la [puissance hydraulique et les vérins](puissance-hydraulique-verins.md).

## Le débit : un volume par seconde

<!-- zone-niveau debit-volumique : Seconde → Terminale -->
::: niveau Seconde
Une pompe hydraulique pousse de l'huile dans un tuyau. Pour dire « combien » d'huile elle envoie, on compte le **volume** qui passe en un point du tuyau pendant une durée donnée : c'est le **débit**. Une pompe de 15 L/min envoie 15 litres d'huile chaque minute, soit $15 \div 60 = 0{,}25$ L, c'est-à-dire 250 cm³, chaque seconde. Comme 1 L = $10^{-3}$ m³, cela fait $2{,}5 \times 10^{-4}$ m³ par seconde, noté m³/s. Le débit n'est pas au programme de physique-chimie de Seconde : il est étudié en Terminale, dans la spécialité physique-chimie de la voie générale, sous le nom de débit volumique.

On peut relier ce débit à la **vitesse** de l'huile, vue en Seconde pour le mouvement d'un point. Exemple du cours : un tube de diamètre intérieur 12 mm, soit un rayon de 0,6 cm, a une section, l'aire du disque intérieur, de $\pi \times 0{,}6^2 \approx 1{,}131$ cm². L'huile y avance à ≈ 2,21 m/s : en une seconde, la « colonne » d'huile qui passe devant un repère fixé sur le tube est longue de ≈ 221 cm. Son volume est celui d'un cylindre, aire de la base fois longueur : $1{,}131 \times 221 \approx 250$ cm³. On retrouve les 250 cm³ par seconde de la pompe. Ainsi, le débit vaut la section du tube multipliée par la vitesse de l'huile. Cette vitesse est une moyenne : contre la paroi, l'huile va moins vite qu'au centre du tube.
:::

::: niveau Première
Le cours de Première sur la [pression et la statique des fluides](pression-statique-fluides.md) étudie un fluide **au repos** : masse volumique, pression, forces pressantes $F = P \times S$. Ici, le fluide **s'écoule** dans une conduite. Pour décrire cet écoulement, on compte le volume de fluide qui traverse une section de la conduite chaque seconde : c'est le **débit volumique** $Q$, en m³/s. Sur les catalogues de pompes, il est donné en L/min : 15 L/min valent $15 \times 10^{-3} \div 60 = 2{,}5 \times 10^{-4}$ m³/s, soit 250 cm³ par seconde. Le débit volumique n'est pas au programme de physique-chimie de Première : la spécialité de la voie générale ne traite que des fluides au repos, et le programme de Première STI2D ne parle ni de pression ni de débit. Il est étudié en Terminale, dans la spécialité physique-chimie de la voie générale.

Le débit se relie à la vitesse du fluide. En une seconde, la colonne de fluide qui franchit une section de surface $S$ avance d'une longueur égale à la valeur $v$ de la vitesse : son volume vaut $S \times v$. D'où $Q = S \times v$, où $v$ est la vitesse moyenne du fluide dans la section, car le fluide va plus vite au centre que contre la paroi. Exemple du cours : dans un tube de diamètre intérieur 12 mm, de section $S \approx 1{,}131 \times 10^{-4}$ m², les 15 L/min de la pompe avancent à $v = Q / S \approx 2{,}21$ m/s.
:::

::: niveau Terminale
Le **débit volumique** $Q$ est le volume de fluide qui traverse une section en une seconde. On l'exprime en m³/s dans les calculs, en L/min sur les catalogues de pompes : 15 L/min valent $2{,}5 \times 10^{-4}$ m³/s.

En une seconde, la colonne de fluide qui franchit une section de surface $S$ avance de la longueur $v$ : son volume vaut $S \times v$. D'où $Q = S \times v$, avec $v$ la vitesse moyenne du fluide dans la section.
:::

::: facile
Le débit dit combien de liquide passe chaque seconde.
On le mesure en litres par minute.
Une pompe de 15 litres par minute remplit un seau en moins d'une minute.
:::

## La continuité : ce qui entre ressort

<!-- zone-niveau conservation-debit : Seconde → Terminale -->
::: niveau Seconde
Un liquide se comprime très peu : un litre d'huile poussé dans un tuyau occupe toujours un litre. Dans un tuyau sans fuite, tout ce qui entre par un bout ressort donc par l'autre : chaque seconde, le **même volume** d'huile passe en chaque point du tuyau. On dit que le débit se conserve ; cette conservation n'est pas au programme de Seconde : elle est étudiée en Terminale, dans la spécialité physique-chimie de la voie générale.

Exemple du cours : un tube de diamètre 40 mm, soit un rayon de 2 cm, a une section de $\pi \times 2^2 \approx 12{,}57$ cm². L'huile y avance à 1 m/s, soit 100 cm par seconde : il passe chaque seconde $12{,}57 \times 100 \approx 1\,257$ cm³, soit ≈ 1,26 L. Le tube se raccorde ensuite à un tube de diamètre 20 mm, de rayon 1 cm, de section $\pi \times 1^2 \approx 3{,}14$ cm² : 4 fois plus petite, car le rayon est divisé par 2 et l'aire d'un disque varie comme le carré du rayon. Les mêmes ≈ 1 257 cm³ doivent y passer chaque seconde ; la colonne d'huile est alors longue de $1\,257 \div 3{,}14 \approx 400$ cm : l'huile va à 4 m/s. La vitesse est inversement proportionnelle à la section : une section divisée par 4 donne une vitesse multipliée par 4.
:::

::: niveau Première
En Première, dans la spécialité physique-chimie de la voie générale, la loi fondamentale de la statique des fluides s'applique à un fluide **incompressible** au repos : un liquide dont le volume ne change pas quand on le pousse. On garde ce modèle pour l'huile qui s'écoule. Dans une conduite sans fuite, tout ce qui entre par un bout ressort donc par l'autre : le débit volumique est le **même dans chaque section**. Cette conservation du débit n'est pas au programme de Première : elle est étudiée en Terminale, dans la spécialité physique-chimie de la voie générale.

Avec $Q = S \times v$, la conservation du débit entre deux sections s'écrit $S_1 \, v_1 = S_2 \, v_2$ : si la conduite se rétrécit, la valeur de la vitesse du fluide augmente. Exemple du cours : un tube de diamètre 40 mm, où l'huile avance à 1 m/s, se raccorde à un tube de diamètre 20 mm. Le diamètre est divisé par 2, donc la section, proportionnelle au carré du diamètre, est divisée par 4 : de ≈ 12,57 cm² à ≈ 3,14 cm². La vitesse est multipliée par 4 et passe à 4 m/s, et le débit vaut ≈ 1,26 L/s dans les deux tubes.
:::

::: niveau Terminale
Un liquide se comprime très peu. Dans une conduite sans fuite, tout ce qui entre par un bout ressort par l'autre : le débit est le **même dans chaque section**. Si la conduite se rétrécit, le fluide accélère. Une section divisée par 4 donne une vitesse multipliée par 4.
:::

![Continuité dans une conduite qui se rétrécit : dans le tube de diamètre 40 mm, l'huile avance à 1 m/s ; dans le tube de diamètre 20 mm, de section 4 fois plus petite, elle avance à 4 m/s ; le débit, ≈ 1,26 L/s, est le même partout](img/deb-tube.svg)

```mermaid
flowchart TB
    A["Tube Ø 40<br/>v = 1 m/s"] --> B["Même débit<br/>≈ 1,26 L/s"]
    B --> C["Tube Ø 20<br/>v = 4 m/s"]
```

> **À retenir** : rétrécir une conduite garde le débit et augmente la vitesse, donc les pertes et le bruit.

::: facile
Dans un tuyau, l'huile qui entre doit ressortir.
Si le tuyau devient étroit, l'huile va plus vite.
Le volume qui passe chaque seconde reste le même.
:::

## Série et parallèle

<!-- zone-niveau noeuds-serie-parallele : Seconde → Terminale -->
::: niveau Seconde
En Seconde, la **loi des nœuds** d'un circuit électrique dit que la somme des intensités des courants qui arrivent à un nœud est égale à la somme des intensités de ceux qui en partent. Un circuit hydraulique suit une règle de même forme, avec les débits à la place des intensités. Quand un tuyau se divise en deux branches, l'huile qui arrive se partage, sans se perdre : les débits des deux branches **s'ajoutent** pour redonner le débit d'arrivée. Exemple du cours : une ligne de 25 L/min se partage en une branche de 15 L/min et une branche de 10 L/min, car $15 + 10 = 25$. De même que des dipôles en série sont traversés par le même courant, des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit. Cette loi des nœuds appliquée aux débits n'est pas au programme de physique-chimie du lycée : elle découle de la conservation du débit, étudiée en Terminale.
:::

::: niveau Première
Quand une conduite se divise, l'huile qui arrive au point de partage se répartit entre les branches sans se perdre, puisque le liquide est incompressible : les débits des branches **s'ajoutent** pour redonner le débit d'arrivée, $Q = Q_1 + Q_2$. C'est la même forme que la loi des nœuds vue en Seconde pour les intensités des courants électriques. Exemple du cours : une ligne de 25 L/min se partage en une branche de 15 L/min et une branche de 10 L/min. Des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit, comme des dipôles en série par le même courant. Cette loi des nœuds appliquée aux débits n'est pas au programme de physique-chimie du lycée : elle découle de la conservation du débit, étudiée en Terminale.
:::

::: niveau Terminale
Quand une conduite se divise, les débits des branches **s'ajoutent** pour redonner le débit d'arrivée : c'est la loi des nœuds, la même qu'en électricité pour les intensités. Le programme de Terminale ne l'écrit pas pour les débits : elle découle de la conservation du débit. Des éléments placés en série, l'un derrière l'autre, sont traversés par le même débit.
:::

![Loi des nœuds hydraulique : au nœud, une ligne de 25 L/min se partage en deux branches parallèles de 15 L/min et de 10 L/min ; les débits des branches s'ajoutent, 25 = 15 + 10](img/deb-noeud.svg)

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

![Signification de Q = S v : en une seconde, la colonne d'huile qui franchit une section avance de la longueur v ; son volume vaut S × v ; dans un tube de diamètre 12 mm, S ≈ 1,131 cm², à ≈ 2,21 m/s, cela fait 250 cm³ par seconde, soit 15 L/min](img/deb-colonne.svg)

## La continuité et la loi des nœuds

$$S_1 \, v_1 = S_2 \, v_2 \qquad Q = Q_1 + Q_2$$

**Ce que cela représente.**

- **Données.** Un tube de 40 mm, où l'huile va à 1 m/s, se raccorde à un tube de 20 mm.
- **Méthode.** On écrit l'égalité des débits : $v_2 = v_1 \, S_1 / S_2 = v_1 \, (D_1 / D_2)^2$.
- **Résultat.** $v_2 = 1 \times (40 / 20)^2 = 4$ m/s ; le débit vaut $Q = S_1 \, v_1 \approx 12{,}57 \times 10^{-4} \times 1 \approx 1{,}26 \times 10^{-3}$ m³/s, soit ≈ 1,26 L/s.
- **Interprétation.** La continuité est un bilan de volume : rien ne se crée ni ne se perd entre deux sections.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $Q$ | débit volumique, en m³/s ; 1 L/min $\approx 1{,}667 \times 10^{-5}$ m³/s | pompe de 15 L/min |
| $S$ | section intérieure de la conduite, en m² | Ø 12 mm : ≈ 1,131 cm² |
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

$$S \geq S_{\min} = \frac{Q}{v_{\max}} = \frac{2{,}5 \times 10^{-4}}{4} = 6{,}25 \times 10^{-5} \text{ m}^2 = 0{,}625 \text{ cm}^2$$

**Étape 3, le diamètre minimal.** Comme $S = \pi D^2 / 4$ et $D > 0$, la condition $S \geq S_{\min}$ équivaut à $D \geq D_{\min}$, avec :

$$D_{\min} = \sqrt{\frac{4 \, S_{\min}}{\pi}} = \sqrt{\frac{4 \times 6{,}25 \times 10^{-5}}{\pi}} \approx 8{,}92 \times 10^{-3} \text{ m}$$

**Étape 4, le choix commercial.** On prend le tube de diamètre intérieur 12 mm, au-dessus de $D_{\min} \approx 8{,}92$ mm. On vérifie la vitesse :

$$v = \frac{Q}{S} = \frac{2{,}5 \times 10^{-4}}{1{,}131 \times 10^{-4}} \approx 2{,}21 \text{ m/s}$$

![Vitesse de l'huile en fonction du diamètre de la conduite pour 15 L/min : v = 4 Q / (π D²) ; la limite de 4 m/s impose un diamètre minimal D_min ≈ 8,9 mm ; avec le tube commercial de diamètre 12 mm, v ≈ 2,21 m/s](img/deb-graphe-ex.svg)

**Sur le graphe.**

- **La courbe bleue.** La vitesse chute vite quand le diamètre augmente.
- **Le point rouge.** La limite de 4 m/s est atteinte pour ≈ 8,9 mm.
- **Le point vert.** Le tube de 12 mm donne ≈ 2,21 m/s, bien sous la limite.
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

1. $S = \pi \times 0{,}025^2 / 4 \approx 4{,}91 \times 10^{-4}$ m² et $v = 2{,}5 \times 10^{-4} / (4{,}91 \times 10^{-4}) \approx 0{,}51$ m/s, bien sous 1,5 m/s.

2. $D_{\min} = \sqrt{4 \, Q / (\pi \, v_{\max})} \approx 14{,}6$ mm.

3. Avec 16 mm, $v \approx 1{,}24$ m/s : la limite est tenue, mais de peu. La ligne d'aspiration est plus grosse que la ligne de refoulement : c'est la règle d'atelier.

::: demonstration

**Données.** $Q = 2{,}5 \times 10^{-4}$ m³/s ; $v_{\max} = 1{,}5$ m/s ; diamètres 25 mm et 16 mm.

**Raisonnement.** Démonstration directe : des données au résultat, par la relation $Q = S \times v$ appliquée à la section d'un disque, $S = \pi D^2 / 4$.

:::: calcul Vitesse dans la conduite de 25 mm
- [3] La vitesse vaut le débit divisé par la section :

  $$v = \frac{Q}{S} = \frac{4 \, Q}{\pi \, D^2}$$

- [4] $v = 4 \times 2{,}5 \times 10^{-4} / (\pi \times 0{,}025^2) \approx 0{,}509$ m/s.
- [1] L'huile est aspirée à ≈ 0,51 m/s.

::::

:::: calcul Diamètre minimal
- [3] On isole $D$ dans $v_{\max} = 4 Q / (\pi D^2)$ :

  $$D_{\min} = \sqrt{\frac{4 \, Q}{\pi \, v_{\max}}}$$

- [4] $D_{\min} = \sqrt{4 \times 2{,}5 \times 10^{-4} / (\pi \times 1{,}5)} \approx 0{,}0146$ m ; avec 16 mm, $v = 4 \times 2{,}5 \times 10^{-4} / (\pi \times 0{,}016^2) \approx 1{,}24$ m/s.
- [1] Le diamètre minimal vaut ≈ 14,6 mm ; le tube de 16 mm donne ≈ 1,24 m/s.

::::

**Conclusion.** Dans le tube de 25 mm, l'huile va à ≈ 0,51 m/s ; le diamètre minimal vaut $D_{\min} \approx 14{,}6$ mm, et le tube de 16 mm, à ≈ 1,24 m/s, tiendrait la limite de justesse.

:::

```python run
from math import pi, sqrt

LITRES_PER_CUBIC_METRE = 1000
SECONDS_PER_MINUTE = 60
MILLIMETRES_PER_METRE = 1000

flow_rate = 15 / LITRES_PER_CUBIC_METRE / SECONDS_PER_MINUTE  # m³/s
max_speed = 1.5                                               # m/s

for diameter in (0.025, 0.016):                               # m
    section = pi * diameter**2 / 4                            # m²
    speed = flow_rate / section                               # m/s
    diameter_mm = diameter * MILLIMETRES_PER_METRE
    print(f"Ø {diameter_mm:.0f} mm : v = {speed:.2f} m/s")

min_diameter = sqrt(4 * flow_rate / (pi * max_speed))         # m
min_diameter_mm = min_diameter * MILLIMETRES_PER_METRE
print(f"diamètre minimal : {min_diameter_mm:.1f} mm")
```

![Aspiration d'une pompe de 15 L/min : la vitesse doit rester sous 1,5 m/s ; dans la conduite de diamètre 25 mm, v ≈ 0,51 m/s ; le diamètre minimal vaut ≈ 14,6 mm ; un tube de diamètre 16 mm donnerait ≈ 1,24 m/s](img/deb-graphe-ex1.svg)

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

1. $Q_A = \pi \times 0{,}01^2 / 4 \times 2{,}5 \approx 1{,}963 \times 10^{-4}$ m³/s, soit ≈ 11,78 L/min.

2. $Q_B = Q - Q_A \approx 20 - 11{,}78 = 8{,}22$ L/min.

3. $v_B = Q_B / S_B \approx 1{,}370 \times 10^{-4} / (5{,}027 \times 10^{-5}) \approx 2{,}73$ m/s.

::: demonstration

**Données.** $Q = 20$ L/min ; $D_A = 10$ mm, $v_A = 2{,}5$ m/s ; $D_B = 8$ mm.

**Raisonnement.** Démonstration directe : l'huile est incompressible et l'écoulement permanent, donc par la relation $Q = S \times v$ puis la conservation du débit au nœud, $Q = Q_A + Q_B$.

:::: calcul Débit de la branche A
- [3] Le débit vaut la section fois la vitesse :

  $$Q_A = \frac{\pi \, D_A^2}{4} \, v_A$$

- [4] $Q_A \approx 7{,}854 \times 10^{-5} \times 2{,}5 \approx 1{,}963 \times 10^{-4}$ m³/s, soit $1{,}963 \times 10^{-4} \times 60\,000 \approx 11{,}78$ L/min.
- [1] La branche A reçoit ≈ 11,78 L/min.

::::

:::: calcul Branche B
- [3] La loi des nœuds, puis la vitesse :

  $$Q_B = Q - Q_A \qquad v_B = \frac{4 \, Q_B}{\pi \, D_B^2}$$

- [4] $Q_B \approx 20 - 11{,}78 = 8{,}22$ L/min, soit $Q_B \approx 1{,}370 \times 10^{-4}$ m³/s ; $v_B \approx 1{,}370 \times 10^{-4} / (5{,}027 \times 10^{-5}) \approx 2{,}73$ m/s.
- [1] La branche B reçoit ≈ 8,22 L/min à ≈ 2,73 m/s.

::::

**Conclusion.** Les 20 L/min se partagent en ≈ 11,78 L/min dans A et ≈ 8,22 L/min dans B, où l'huile circule à ≈ 2,73 m/s.

:::

```python run
from math import pi

LITRES_PER_CUBIC_METRE = 1000
SECONDS_PER_MINUTE = 60
M3_PER_S_TO_L_PER_MIN = LITRES_PER_CUBIC_METRE * SECONDS_PER_MINUTE

total_flow = 20                              # L/min
diameter_a, speed_a = 0.010, 2.5             # m, m/s
diameter_b = 0.008                           # m

section_a = pi * diameter_a**2 / 4           # m²
flow_a = section_a * speed_a                 # m³/s
flow_a_lpm = flow_a * M3_PER_S_TO_L_PER_MIN  # L/min
flow_b_lpm = total_flow - flow_a_lpm         # L/min, junction rule
flow_b = flow_b_lpm / M3_PER_S_TO_L_PER_MIN  # m³/s
section_b = pi * diameter_b**2 / 4           # m²
speed_b = flow_b / section_b                 # m/s
print(f"Q A = {flow_a_lpm:.2f} L/min ; Q B = {flow_b_lpm:.2f} L/min ; "
      f"v B = {speed_b:.2f} m/s")
```

![Ligne de 20 L/min partagée en deux branches : la branche A, de diamètre 10 mm, où l'huile va à 2,5 m/s, reçoit ≈ 11,78 L/min ; la branche B, de diamètre 8 mm, reçoit le reste, ≈ 8,22 L/min, à ≈ 2,73 m/s](img/deb-graphe-ex2.svg)

**Sur le schéma.**

- **La branche A.** La mesure de vitesse donne son débit, ≈ 11,78 L/min.
- **La branche B.** Elle reçoit le reste, ≈ 8,22 L/min.
- **Interprétation.** La loi des nœuds sert aussi de contrôle : une vitesse mesurée qui donnerait plus de 20 L/min dans A révélerait une erreur de mesure ou une fuite.

## Exercice 3 — Le cycle de la presse (exercice pivot : le débit fixe le temps de cycle)

La presse du cours de Première a un vérin de diamètre 100 mm, tige 56 mm, course 200 mm. Chaque cycle comprend la sortie de la tige, 3 s de travail, puis la rentrée. On veut un cycle de 10 s au plus. La ligne de refoulement a un diamètre de 12 mm.

![Circuit de la presse : une pompe aspire l'huile du réservoir et la refoule dans une ligne de diamètre 12 mm vers un distributeur, qui alimente le vérin de diamètre 100 mm, tige 56 mm, course 200 mm ; l'huile chassée du vérin retourne au réservoir](img/deb-montage.svg)

1. Avec une pompe de 15 L/min, calculer les durées de sortie et de rentrée, puis la durée du cycle.
2. Quel débit minimal faut-il pour 10 s ? On choisit une pompe de 25 L/min : durée du cycle et vitesse dans la ligne ?
3. Pendant la rentrée, quel débit sort de la chambre arrière du vérin ?

**Solution**

1. Volumes : ≈ 1 571 cm³ en sortie, ≈ 1 078 cm³ en rentrée ; à 250 cm³/s, ≈ 6,28 s et ≈ 4,31 s. Le cycle dure $6{,}28 + 3 + 4{,}31 \approx 13{,}6$ s : trop long.

2. Les deux courses doivent tenir en 7 s : $Q \geq 2\,649 / 7 \approx 378$ cm³/s, soit ≈ 22,7 L/min. Avec 25 L/min, ≈ 416,7 cm³/s : ≈ 3,77 s et ≈ 2,59 s, cycle de ≈ 9,36 s. Dans la ligne, $v = 416{,}7 / 1{,}131 \approx 368$ cm/s, soit ≈ 3,68 m/s.

3. La tige rentre à $416{,}7 / 53{,}91 \approx 7{,}73$ cm/s ; la face pleine chasse $78{,}54 \times 7{,}73 \approx 607$ cm³/s, soit ≈ 36,4 L/min, plus que la pompe ne débite.

::: demonstration

**Données.** $S \approx 78{,}54$ cm² ; $S_{\text{ann}} \approx 53{,}91$ cm² ; course 20 cm ; travail 3 s ; 15 L/min = 250 cm³/s ; 25 L/min ≈ 416,7 cm³/s ; ligne de ≈ 1,131 cm².

**Raisonnement.** Démonstration directe : l'huile est incompressible, donc le volume balayé par le piston est celui que la pompe fournit, $V = S \times d = Q \times t$ ; puis la conservation du débit dans chaque chambre.

:::: calcul Cycle avec 15 L/min
- [3] Une course dure le volume balayé divisé par le débit :

  $$t = \frac{S \times d}{Q}$$

- [4] $t_{\text{sortie}} = 1\,571 / 250 \approx 6{,}28$ s ; $t_{\text{rentrée}} = 1\,078 / 250 \approx 4{,}31$ s ; cycle $6{,}28 + 3 + 4{,}31 \approx 13{,}6$ s.
- [1] Avec 15 L/min, le cycle dure ≈ 13,6 s.

::::

:::: calcul Débit pour 10 s
- [3] Les deux courses doivent tenir dans le temps restant :

  $$Q_{\min} = \frac{V_{\text{sortie}} + V_{\text{rentrée}}}{10 - 3}$$

- [4] $Q_{\min} = (1\,571 + 1\,078) / 7 \approx 378$ cm³/s $\approx 22{,}7$ L/min ; avec 416,7 cm³/s : $1\,571 / 416{,}7 \approx 3{,}77$ s et $1\,078 / 416{,}7 \approx 2{,}59$ s, cycle ≈ 9,36 s ; $v = 416{,}7 / 1{,}131 \approx 368$ cm/s.
- [1] Il faut au moins ≈ 22,7 L/min ; avec 25 L/min, le cycle dure ≈ 9,36 s et l'huile va à ≈ 3,68 m/s dans la ligne.

::::

:::: calcul Débit chassé en rentrée
- [3] La continuité dans chaque chambre donne :

  $$v_{\text{tige}} = \frac{Q}{S_{\text{ann}}} \qquad Q_{\text{retour}} = S \times v_{\text{tige}}$$

- [4] $v_{\text{tige}} = 416{,}7 / 53{,}91 \approx 7{,}73$ cm/s ; $Q_{\text{retour}} = 78{,}54 \times 7{,}73 \approx 607$ cm³/s $\approx 36{,}4$ L/min.
- [1] En rentrée, la chambre arrière rejette ≈ 36,4 L/min.

::::

**Conclusion.** Avec 15 L/min, le cycle dure ≈ 13,6 s ; il faut au moins ≈ 22,7 L/min, et la pompe de 25 L/min donne ≈ 9,36 s. En rentrée, ≈ 36,4 L/min reviennent au réservoir : la ligne de retour se dimensionne pour ce débit.

:::

```python run
from math import pi

CUBIC_CENTIMETRES_PER_LITRE = 1000
SECONDS_PER_MINUTE = 60
L_PER_MIN_TO_CM3_PER_S = CUBIC_CENTIMETRES_PER_LITRE / SECONDS_PER_MINUTE

bore = 10                  # cm, piston diameter
rod = 5.6                  # cm, rod diameter
stroke = 20                # cm
work_time = 3              # s
target_cycle_time = 10     # s
chosen_pump_lpm = 25       # L/min

full_area = pi * bore**2 / 4                  # cm²
annular_area = pi * (bore**2 - rod**2) / 4    # cm²
extend_volume = full_area * stroke            # cm³
retract_volume = annular_area * stroke        # cm³

for pump_lpm in (15, chosen_pump_lpm):        # L/min
    pump_flow = pump_lpm * L_PER_MIN_TO_CM3_PER_S    # cm³/s
    extend_time = extend_volume / pump_flow          # s
    retract_time = retract_volume / pump_flow        # s
    cycle_time = extend_time + work_time + retract_time
    print(f"{pump_lpm} L/min : sortie {extend_time:.2f} s, "
          f"rentrée {retract_time:.2f} s, cycle {cycle_time:.2f} s")

stroke_volumes = extend_volume + retract_volume                # cm³
min_flow = stroke_volumes / (target_cycle_time - work_time)    # cm³/s
chosen_flow = chosen_pump_lpm * L_PER_MIN_TO_CM3_PER_S         # cm³/s
rod_speed = chosen_flow / annular_area                         # cm/s
return_flow = full_area * rod_speed                            # cm³/s
min_flow_lpm = min_flow / L_PER_MIN_TO_CM3_PER_S
return_flow_lpm = return_flow / L_PER_MIN_TO_CM3_PER_S
print(f"débit minimal : {min_flow_lpm:.1f} L/min ; "
      f"retour en rentrée : {return_flow_lpm:.1f} L/min")
```

![Chronogramme du cycle de la presse : avec la pompe de 15 L/min, extension ≈ 6,28 s, usinage 3 s, rentrée ≈ 4,31 s, cycle ≈ 13,6 s, au-delà des 10 s demandés ; avec 25 L/min, extension ≈ 3,77 s, usinage 3 s, rentrée ≈ 2,59 s, cycle ≈ 9,36 s](img/deb-graphe-ex3.svg)

**Sur le graphe.**

- **La première ligne.** Avec 15 L/min, la sortie seule prend ≈ 6,28 s ; le cycle dépasse l'objectif.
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
| Convertir un débit | 1 L/min $\approx 1{,}667 \times 10^{-5}$ m³/s | Les formules |
| Calculer une vitesse | $v = 4 Q / (\pi D^2)$ | Exercice 1 |
| Choisir un diamètre | $D = \sqrt{4 Q / (\pi v_{\max})}$ | Exemple travaillé |
| Partager un débit | $Q = Q_1 + Q_2$ | Exercice 2 |
| Calculer un temps de cycle | $t = S \, d / Q$ | Exercice 3 |

# Ressources et liens

- [Vidéos : débit volumique Q = S v (YouTube)](https://www.youtube.com/results?search_query=d%C3%A9bit+volumique+Q+%3D+S+v+cours)
- [Vidéos : équation de continuité, conservation du débit (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quation+de+continuit%C3%A9+conservation+du+d%C3%A9bit+fluide)
- [Vidéos : cavitation d'une pompe (YouTube)](https://www.youtube.com/results?search_query=cavitation+pompe+hydraulique+explication)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
