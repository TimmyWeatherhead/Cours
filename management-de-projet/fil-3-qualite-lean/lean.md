---
id: Timmy-MGT-QLE-LEAN-001
titre: Lean : voir la valeur, éliminer le reste
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, lean, valeur]
ordre: 1
resume: Le Lean vu depuis un atelier d'usinage aux délais trop longs : définir la valeur côté client, cartographier le flux avec une VSM chiffrée (12 jours dont 40 minutes de VA), reconnaître les 8 gaspillages, calculer le takt time, tirer le flux au kanban et comparer gros lots et one-piece flow.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : Toyota Production System (TPS), *Lean Thinking* (J. P. Womack et D. T. Jones), ISO 22468:2020 (Value stream management)** · **Vient de** : aucun cours, c'est le premier maillon du fil ; le Lean vient du Toyota Production System, mis au point chez Toyota dans les années 1950 · **Sert à** : [Kaizen](kaizen.md), [Lean Six Sigma](lean-six-sigma.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.06 « Production - Méthodes » et R3.08 « Organisation et pilotage industriel » (flux de production, amélioration continue) ; référentiel du métier : *Lean Thinking* (J. P. Womack et D. T. Jones, 1996) et norme ISO 22468:2020 « Value stream management (VSM) », confirmée en 2025

# Ce que la méthode représente

## Le problème de terrain : un atelier rapide, des délais interminables

Un atelier d'usinage produit des carters pour un client de l'automobile. Les machines tournent bien, les opérateurs ne chôment pas. Pourtant, le client attend **12 jours** entre sa commande et la livraison.

La direction propose d'acheter des machines plus rapides. Le Lean commence par vérifier cette idée : une pièce ne passe que **40 minutes** sur les machines.

Les 12 jours ne sont donc pas du temps d'usinage. Ce sont des stocks, des files d'attente et des transports entre les postes.

Le Lean est né du Toyota Production System (TPS), construit après-guerre par Taiichi Ohno et Eiji Toyoda. L'usine japonaise manquait de capital, de place et de stocks de sécurité.

L'industrie américaine produisait alors par gros lots pour « rentabiliser les machines ». Ohno a posé la question inverse : que paie le client, et pourquoi tout le reste existe-t-il encore ?

Le vocabulaire japonais du TPS nomme trois pertes et deux pratiques :

- **muda** : le gaspillage, toute activité que le client ne paie pas ;
- **mura** : l'irrégularité de la charge, qui alterne creux et pics ;
- **muri** : la surcharge des personnes ou des machines ;
- **gemba** : le terrain, là où l'on va observer le flux ;
- **jidoka** : l'arrêt automatique au premier défaut, pour ne jamais transmettre une pièce mauvaise.

Le nom « Lean » (« maigre », « sans gras ») vient des chercheurs du MIT. J. P. Womack et D. T. Jones en ont tiré cinq principes dans *Lean Thinking* (1996) : la valeur, la chaîne de valeur, le flux, le flux tiré, la perfection. Le cours les suit dans cet ordre.

::: facile
Les machines tournent bien.
Pourtant, le client attend 12 jours ses pièces.
Les pièces attendent beaucoup entre les machines.
Le **Lean** cherche à réduire ces attentes.
:::

## La valeur : ce pour quoi le client paie

Le Lean définit la valeur du point de vue du client, pas de l'usine. Une activité crée de la **valeur ajoutée (VA)** si trois conditions sont réunies :

- le client est prêt à la payer ;
- elle transforme physiquement la pièce ;
- elle est faite bien du premier coup.

Usiner le carter crée de la valeur. Le déplacer entre deux bâtiments, le stocker trois jours, le contrôler deux fois parce que le premier contrôle n'est pas fiable : non.

Certaines activités ne créent pas de valeur mais restent obligatoires aujourd'hui, comme un contrôle réglementaire. On les réduit au minimum. Tout le reste est du gaspillage à éliminer.

La première question du Lean n'est donc pas « comment produire plus vite ? » mais « que faut-il encore faire du tout ? ».

::: facile
La **valeur** est ce pour quoi le client paie.
Une action qui change la pièce crée de la valeur.
Attendre ou déplacer la pièce est inutile pour le client.
Ce sont des **gaspillages**.
:::

## La carte de la chaîne de valeur : voir pour croire

La cartographie de la chaîne de valeur (VSM, *Value Stream Mapping*) dessine tout le chemin de la pièce : les postes, leurs temps de cycle (TC) et surtout les stocks entre eux. La norme ISO 22468:2020 en fixe la méthode et les indicateurs.

On la relève sur le terrain, à la montre et à la pièce, pas depuis le bureau. Voici celle de l'atelier à carters, pour une demande client de 30 pièces par jour (dessin 1).

![Dessin 1 : VSM simplifiée de l'atelier : stock matière 4 jours, puis découpe (4 min), stock 2 jours, tournage (12 min), stock 3 jours, fraisage (15 min), stock 1 jour, contrôle (9 min), stock 2 jours, client à 30 pièces par jour ; traversée 12 jours, VA 40 min](img/lean-vsm.svg)

Le **délai de traversée** $T$ (*lead time*) est la somme des couvertures des stocks, en jours de demande. Le **temps de valeur ajoutée** est la somme des temps de cycle. Le **ratio de valeur ajoutée** les compare :

$$\text{Ratio VA} = \frac{\text{temps de VA}}{\text{délai de traversée}}$$

On compte la traversée en temps calendaire, à 24 h par jour, comme sur une VSM.

:::: calcul Le ratio de valeur ajoutée de l'atelier

- [3] La traversée additionne les cinq couvertures de stock :

  $$T = 4 + 2 + 3 + 1 + 2 = 12\ \text{jours}$$

- [3] Le temps de VA additionne les quatre temps de cycle :

  $$\text{VA} = 4 + 12 + 15 + 9 = 40\ \text{min}$$

- [4] On convertit la traversée en minutes, avec 24 h de 60 min par jour :

  $$12 \times 24 \times 60 = 17\,280\ \text{min}$$

- [2] On divise le temps de VA par la traversée, dans la même unité :

  $$\text{Ratio VA} = \frac{40}{17\,280}$$

- [1] Résultat :

  $$\text{Ratio VA} \approx 0{,}0023 \approx 0{,}23\ \%$$

::::

**Ce que cela représente.**

- **Données.** Cinq stocks de 4, 2, 3, 1 et 2 jours ; quatre postes de 4, 12, 15 et 9 min.
- **Méthode.** On divise le temps de VA par la traversée en minutes : $\text{Ratio VA} = \dfrac{40}{17\,280}$.
- **Résultat.** $\text{Ratio VA} \approx 0{,}23\ \%$ : la pièce n'est transformée que 0,23 % du temps qu'elle passe dans l'usine.
- **Interprétation.** Un ratio de 0,1 % à 1 % est courant en production par lots. Ce nombre dit combien il reste à gagner.

![Dessin 2 : barre des 17 280 minutes de traversée, presque entièrement grise, avec un segment bleu de 40 minutes à valeur ajoutée ; un zoom décompose les 40 min : découpe 4, tournage 12, fraisage 15, contrôle 9](img/lean-va-barre.svg)

**Sur le graphe.**

- **Barre grise.** Elle représente $17\,280 - 40 = 17\,240$ min de stocks et de files d'attente.
- **Zoom bleu.** Les 40 min de VA : découpe 4, tournage 12, fraisage 15, contrôle 9.
- **Interprétation.** Le segment de VA est presque invisible à l'échelle de la traversée : le délai est stocké, pas usiné.

::: facile
On dessine tout le chemin de la pièce.
On note le temps de travail : 40 minutes.
On note aussi le temps d'attente : 12 jours.
La pièce attend presque tout le temps.
:::

## La logique du Lean en une image

Le Lean se déroule toujours dans le même ordre :

- le client définit la valeur ;
- la VSM montre où le flux s'arrête ;
- les gaspillages nomment ce qui ne crée rien ;
- le flux tiré remplace le flux poussé ;
- le one-piece flow (flux pièce à pièce) réduit les lots.

L'amélioration continue, objet du maillon suivant, prend ensuite le relais : c'est le cinquième principe, la perfection.

```mermaid
flowchart TB
    C["Client<br/>définit la valeur"]
    V["VSM<br/>voir le flux et les stocks"]
    G["8 gaspillages<br/>nommer le muda"]
    T["Flux tiré<br/>kanban d'atelier"]
    F["One-piece flow<br/>réduire les lots"]
    C --> V --> G --> T --> F
    F -->|"améliorer en continu<br/>→ Kaizen"| C
```

> **À retenir** : le Lean ne rend pas les machines plus rapides ; il rend la pièce plus rapide en supprimant tout ce qui n'est pas la valeur que le client paie.

::: facile
Le client dit ce qui a de la valeur.
La carte montre où la pièce attend.
On supprime les gaspillages.
Puis on recommence.
:::

# Les règles et les indicateurs

## La loi de Little : les stocks, c'est du délai

La règle la plus surprenante du Lean : le délai ne dépend pas de la vitesse des machines, mais du **travail en cours** (WIP, *work in progress*). La loi de Little relie le WIP, le débit $D$ et la traversée $T$ :

$$\text{WIP} = D \times T$$

:::: calcul Le WIP de l'atelier par la loi de Little

- [3] Le débit est la demande, $D = 30$ pièces par jour ; la traversée vaut $T = 12$ jours.
- [4] Les unités se simplifient : des pièces par jour multipliées par des jours donnent des pièces.
- [2] On remplace dans la loi de Little :

  $$\text{WIP} = 30 \times 12$$

- [4] On vérifie par le comptage des stocks, couverture par couverture :

  $$30 \times (4 + 2 + 3 + 1 + 2) = 120 + 60 + 90 + 30 + 60$$

- [1] Résultat :

  $$\text{WIP} = 360\ \text{pièces}$$

::::

**Ce que cela représente.**

- **Données.** Débit $D = 30$ pièces par jour, traversée $T = 12$ jours.
- **Méthode.** Loi de Little : $\text{WIP} = D \times T = 30 \times 12$.
- **Résultat.** $\text{WIP} = 360$ pièces, soit $120 + 60 + 90 + 30 + 60 = 360$ au comptage.
- **Interprétation.** Chaque stock supprimé raccourcit le délai d'autant, sans toucher une machine : un problème de délai est un problème de stock.

## Les huit gaspillages : le vocabulaire du terrain

Taiichi Ohno a classé les pertes en sept muda. Le Lean occidental en a ajouté un huitième, les talents inutilisés (J. Liker, *The Toyota Way*, 2004) : sans les idées des opérateurs, les sept autres restent en place.

Le tableau donne à l'équipe un langage commun pour décrire ce qu'elle voit au gemba.

| # | Gaspillage | Exemple dans l'atelier à carters |
|---|---|---|
| 1 | **Surproduction** | Usiner des lots de 50 quand le client commande par 30 |
| 2 | **Attente** | Les carters attendent 12 jours en file devant les postes |
| 3 | **Transport** | Traverser l'atelier en chariot entre tournage et fraisage |
| 4 | **Surtraitement** | Polir une surface que le client n'a jamais spécifiée |
| 5 | **Stocks** | 360 pièces en cours qui dorment entre les machines |
| 6 | **Mouvements** | L'opérateur marche 6 m à chaque pièce pour chercher son outillage |
| 7 | **Défauts** | Un lot entier retouché parce que le réglage avait dérivé |
| 8 | **Talents inutilisés** | Les idées d'amélioration du régleur jamais recueillies |

```mermaid
flowchart TB
    R["Regarder une pièce<br/>pendant 12 jours"]
    VA["Valeur ajoutée<br/>40 min : le client paie"]
    P["Produire trop, trop tôt<br/>surproduction · stocks · attente"]
    D["Déplacer inutilement<br/>transport · mouvements"]
    M["Mal faire<br/>surtraitement · défauts"]
    T["Ne pas écouter<br/>talents inutilisés"]
    R --> VA
    R --> P
    R --> D
    R --> M
    R --> T
```

**Ce que cela représente.**

- **Données.** Traversée de 17 280 min, dont 40 min de VA.
- **Méthode.** Le temps sans valeur ajoutée vaut $17\,280 - 40 = 17\,240$ min.
- **Résultat.** La part sans VA vaut $\dfrac{17\,240}{17\,280} \approx 99{,}8\ \%$, presque toute en stocks et en attente.
- **Interprétation.** La famille « produire trop, trop tôt » est la cible prioritaire : réduire les lots et plafonner les stocks.

## Le takt time : la cadence imposée par le client

Le **takt time** (de l'allemand *Takt*, la mesure en musique) est le rythme auquel il faut produire une pièce pour satisfaire exactement la demande. On divise le temps d'ouverture disponible par la demande du client :

$$\text{Takt} = \frac{\text{temps disponible}}{\text{demande client}}$$

:::: calcul Le takt time de l'atelier

- [3] Le temps disponible est la présence moins les pauses et réglages, ici 30 min.
- [4] On convertit 8 h en minutes : $8 \times 60 = 480$ min.
- [4] On retire les 30 min d'arrêts : $480 - 30 = 450$ min.
- [2] On divise par la demande de 30 pièces :

  $$\text{Takt} = \frac{450}{30}$$

- [1] Résultat :

  $$\text{Takt} = 15\ \text{min par pièce}$$

::::

Un poste dont le temps de cycle dépasse le takt ne peut pas suivre la demande, quelle que soit son organisation : c'est un **goulot**.

![Dessin 3 : temps de cycle des quatre postes en barres (4, 12, 15 et 9 min) face à la ligne de takt à 15 min : seul le fraisage touche la limite](img/lean-takt.svg)

**Sur le graphe.**

- **Barres bleues.** Découpe 4 min, tournage 12 min, contrôle 9 min : sous la ligne.
- **Barre orange.** Le fraisage, 15 min, touche exactement la ligne pointillée du takt.
- **Interprétation.** L'atelier tient la cadence sans aucune marge ; la découpe, très en dessous, est une surcapacité.

## Le flux tiré et le kanban d'atelier

Dans le **flux poussé**, un planning ordonne à chaque poste de produire ce que la prévision annonce. Chaque poste produit au plus vite, les stocks gonflent, et une prévision fausse fabrique des pièces que personne n'a commandées.

Dans le **flux tiré**, on ne produit que ce qui vient d'être consommé :

- le poste aval prend une pièce dans son tampon ;
- il libère une carte **kanban**, qui autorise le poste amont à en produire une ;
- sans carte, pas de production.

Le stock entre deux postes est ainsi plafonné par le nombre de cartes en circulation.

```mermaid
flowchart TB
    CL["Client aval<br/>prend 1 pièce"]
    K["Carte kanban libérée<br/>tampon plafonné à 30 pièces"]
    AM["Poste amont<br/>produit 1 pièce"]
    ST["Tampon recomplété<br/>jamais au-delà du plafond"]
    CL --> K --> AM --> ST --> CL
```

Le kanban fait du stock tampon un signal, et non plus un tiroir : si le tampon déborde, l'amont produit sans carte, et la traversée repart à la hausse.

**Ce que cela représente.**

- **Données.** Un tampon plafonné à une journée de demande, avec une carte par pièce.
- **Méthode.** Nombre de cartes : $K = D \times 1\ \text{jour} = 30 \times 1$.
- **Résultat.** $K = 30$ cartes, donc au plus 30 pièces dans le tampon, soit 1 jour de traversée.
- **Interprétation.** La boucle ne tient que si chaque temps de cycle reste sous le takt ; sinon le tampon se vide plus vite qu'il ne se remplit.

## One-piece flow contre gros lots

En **transfert par lot**, un lot de 50 finit entièrement chaque opération avant de passer à la suivante, et il est livré en bloc. Il occupe chaque poste $N \times \text{TC}$ minutes.

En **flux pièce à pièce**, une pièce est lancée à chaque takt, 15 min, et avance dès qu'elle le peut. La première sort après la somme des temps de cycle ; les suivantes sortent au rythme du goulot.

:::: calcul La durée de fabrication de 50 pièces dans les deux cas

- [3] Par lot, chaque poste traite les $N = 50$ pièces avant de passer la main : la durée vaut $N \times \sum \text{TC}$.
- [4] La somme des temps de cycle vaut $4 + 12 + 15 + 9 = 40$ min.
- [2] On remplace :

  $$N \times \sum \text{TC} = 50 \times 40 = 2\,000\ \text{min}$$

- [3] Pièce à pièce, la première sort à $\sum \text{TC} = 40$ min, puis une pièce sort tous les $\text{TC}_{\text{goulot}} = 15$ min.
- [4] Après la première, il reste $N - 1 = 49$ pièces.
- [2] On remplace :

  $$\sum \text{TC} + (N - 1) \times \text{TC}_{\text{goulot}} = 40 + 49 \times 15 = 775\ \text{min}$$

- [4] On compare les deux durées :

  $$\frac{2\,000}{775} \approx 2{,}58$$

- [1] Résultat : 2 000 min (33 h 20) par lot, 775 min (12 h 55) pièce à pièce, soit environ 2,6 fois moins.

::::

Par lot, la première pièce est contrôlée à $50 \times (4 + 12 + 15) + 9 = 1\,559$ min, puis attend ses 49 voisines jusqu'à 2 000 min.

Pièce à pièce, chaque pièce reste 40 min dans l'atelier et une entre toutes les 15 min. La loi de Little donne le WIP moyen :

$$\text{WIP} = \frac{1}{15} \times 40 \approx 2{,}7\ \text{pièces}$$

![Dessin 4 : lot de 50 en transfert en bloc, première pièce contrôlée à 1 559 min et livrée avec le lot à 2 000 min, WIP de 50 ; flux pièce à pièce : première pièce à 40 min, 50e à 775 min, WIP de 3 pièces au plus](img/lean-lots-vs-flow.svg)

**Sur le schéma.**

- **Couloir du haut.** Les piles orange de 50 pièces attendent derrière chaque machine ; la frise mesure 2 000 min.
- **Couloir du bas.** Trois pièces isolées avancent de poste en poste ; la frise s'arrête à 775 min.
- **Interprétation.** Le WIP passe de 50 à 3 pièces au plus, et avec lui tout le délai caché dans les lots.

La condition du one-piece flow : chaque poste tient dans le takt et les changements de série sont courts. Sinon, on réinvente les lots par nécessité.

## Les termes de l'atelier

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Valeur ajoutée (VA) | Ce pour quoi le client paie | Les 40 minutes d'usinage du carter |
| VSM | Carte de la chaîne de valeur, avec temps de cycle et stocks | La carte des 12 jours de l'atelier |
| Muda | Gaspillage : activité qui ne crée pas de valeur | Les 12 jours d'attente en file |
| Mura, muri | Irrégularité de la charge, surcharge | Pics de commandes en fin de mois |
| Takt time | Rythme imposé par la demande | $450 / 30 = 15$ min par pièce |
| WIP | Travail en cours entre l'entrée et la sortie | 360 carters entre les postes |
| Délai de traversée (*lead time*) | Temps calendaire d'une pièce de l'entrée à la sortie | 12 jours dans l'atelier actuel |
| Kanban | Carte qui autorise le poste amont à produire | Tampon plafonné à 30 pièces |
| Flux tiré | On ne produit que ce qui est consommé | Le fraisage attend la carte du contrôle |
| Goulot | Poste dont le TC est le plus long, le plus proche du takt | Le fraisage, 15 min |
| Gemba | Le terrain, où l'on observe le flux | L'allée entre tournage et fraisage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    TPS["Toyota Production System<br/>TPS, années 1950"]
    L["Lean<br/>valeur, VSM, gaspillages, flux tiré"]
    KZ["Kaizen<br/>amélioration continue"]
    LSS["Lean Six Sigma<br/>DMAIC, capabilité"]
    CM["CMMI<br/>maturité des processus"]
    TPS --> L --> KZ --> LSS --> CM
```

Ce cours est le premier maillon du fil Qualité & Lean : il vient directement du Toyota Production System. Il pose le socle du fil : la valeur définie par le client, la lecture d'un flux chiffré, le vocabulaire des gaspillages et la règle du flux tiré.

Le maillon suivant, [Kaizen](kaizen.md), donne le moteur : un rythme d'équipe pour éliminer les gaspillages poste par poste, semaine après semaine.

[Lean Six Sigma](lean-six-sigma.md) ajoute la rigueur statistique quand le problème n'est plus un délai mais une dispersion ; la VSM y sert de carte de départ de la phase Measure. [CMMI](cmmi.md) mesure enfin si l'organisation a institutionnalisé ces pratiques.

# Exemple travaillé : faire passer les carters de 12 jours à 5 jours

Le nouveau directeur industriel fixe l'objectif : livrer les carters en moins de 6 jours. Voici la démarche, étape par étape.

**Étape 1 — Cartographier le flux existant.** Une semaine sur le terrain pour relever les temps de cycle à la montre et les stocks à la pièce :

- 4 postes de 4, 12, 15 et 9 min ;
- 5 tampons de stock de 4, 2, 3, 1 et 2 jours ;
- une demande ferme de 30 pièces par jour.

C'est la VSM du dessin 1.

**Étape 2 — Chiffrer la traversée et le WIP.** La traversée vaut $4 + 2 + 3 + 1 + 2 = 12$ jours. La loi de Little donne $\text{WIP} = 30 \times 12 = 360$ pièces, et le comptage physique retrouve 120, 60, 90, 30 et 60 pièces.

![Dessin 5 : graphe exact de la traversée, 5 segments de stock (4, 2, 3, 1 et 2 jours) suivis de 2 px de valeur ajoutée ; zoom sur les 40 minutes de VA](img/lean-exemple-traversee.svg)

**Sur le graphe.**

- **Échelle.** 800 px pour 12 jours, soit $\dfrac{800}{12} \approx 66{,}7$ px par jour.
- **Segment bleu.** Les 40 min de VA mesurent $40 \times \dfrac{800}{17\,280} \approx 1{,}9$ px, arrondis à 2 px.
- **Effectifs.** Chaque segment affiche sa couverture multipliée par 30 pièces par jour : 120, 60, 90, 30 et 60, de somme 360.
- **Interprétation.** Le segment de VA est à peine visible : c'est le ratio de 0,23 % mis en image.

**Étape 3 — Fixer le takt et vérifier la faisabilité.** Le takt vaut $450 / 30 = 15$ min. Le fraisage, 15 min, est exactement au takt.

Le débit ne peut pas augmenter sans un second fraisage. Mais l'objectif de délai n'exige pas plus de débit : seulement moins de stock.

**Étape 4 — Comparer le flux par lot et le flux pièce à pièce.** La simulation refait les deux traversées pour un lot de 50 pièces, avec un lancement toutes les 15 min en flux pièce à pièce.

```python run
CYCLE_TIMES = [4, 12, 15, 9]  # temps de cycle des 4 postes (min)
BATCH_SIZE = 50
TAKT = 15  # lancement d'une pièce toutes les 15 min

# Cas 1 : transfert par lot, livré en bloc
batch_end = BATCH_SIZE * sum(CYCLE_TIMES)
first_checked = BATCH_SIZE * sum(CYCLE_TIMES[:-1]) + CYCLE_TIMES[-1]
print(f"Lot de 50 : 1re pièce contrôlée à {first_checked} min")
print(f"Lot de 50 : livré à {batch_end} min ({batch_end / 60:.1f} h)")

# Cas 2 : pièce à pièce, une pièce lancée à chaque takt
station_free = [0] * len(CYCLE_TIMES)
stays = []
for piece in range(BATCH_SIZE):
    start = piece * TAKT
    ready = start
    for station, cycle_time in enumerate(CYCLE_TIMES):
        ready = max(station_free[station], ready) + cycle_time
        station_free[station] = ready
    stays.append((start, ready))
first_out = stays[0][1]
last_out = stays[-1][1]
max_wip = max(sum(1 for a, b in stays if a <= t < b) for t in range(last_out))
print(f"Pièce à pièce : 1re pièce à {first_out} min, 50e à {last_out} min ({last_out / 60:.1f} h)")
print(f"Pièce à pièce : WIP de {max_wip} pièces au plus")
print(f"Rapport des durées : {batch_end / last_out:.2f}")
```

La simulation retrouve les formules : 2 000 min (33,3 h) par lot, 775 min (12,9 h) pièce à pièce, avec 3 pièces en cours au plus au lieu de 50.

**Étape 5 — Tirer le flux : kanban sur chaque tampon.** Chaque tampon est plafonné à une journée de demande, soit 30 cartes. La traversée devient la somme des cinq plafonds :

$$T = 5 \times 1 + \frac{40}{1\,440} \approx 5{,}03\ \text{jours}$$

L'objectif de moins de 6 jours est atteint sans aucune machine neuve.

**Étape 6 — Verrouiller.** Les cartes kanban sont physiques et comptées chaque semaine ; le ratio VA est recalculé à chaque revue de flux.

Pour descendre sous les 5 jours, il faut passer en cellule pièce à pièce : c'est l'objet du maillon suivant, [Kaizen](kaizen.md), car il exige des changements de série raccourcis.

# Pièges classiques

> **Piège classique** : acheter une machine plus rapide pour réduire le délai.
>
> Contre-exemple : diviser les temps d'usinage par deux fait gagner $40 / 2 = 20$ min sur 17 280 : la traversée passe de 12 jours à 11 jours 23 h 40 min.
>
> Détection : calculer le ratio VA avant tout investissement. S'il est inférieur à 1 %, le délai est dans les stocks.

> **Piège n°2** : imposer le one-piece flow sans vérifier le takt.
>
> Contre-exemple : la demande monte à 36 pièces par jour, le takt tombe à $450 / 36 = 12{,}5$ min. Le fraisage, à 15 min, ne fait que $450 / 15 = 30$ pièces : la file devant lui croît de $36 - 30 = 6$ pièces par jour.
>
> Détection : comparer chaque temps de cycle au takt avant de réduire les lots, et suivre le WIP chaque semaine.

> **Piège n°3** : poser des cartes kanban puis laisser les tampons dériver.
>
> Contre-exemple : des tampons plafonnés à 1 jour qui dérivent à 2,4 jours en moyenne font repasser la traversée à $5 \times 2{,}4 = 12$ jours, le point de départ.
>
> Détection : un comptage physique hebdomadaire. Plus de 30 pièces dans un tampon à 30 cartes signifie que la discipline a lâché.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La demande monte : le takt casse-t-il l'atelier ?

Le client annonce une demande de 36 pièces par jour. Le temps disponible reste 450 min par jour. Les temps de cycle sont : découpe 4 min, tournage 12 min, fraisage 15 min, contrôle 9 min.

1. Calculer le nouveau takt time.
2. Comparer chaque temps de cycle au takt : quels postes tiennent la cadence ?
3. Combien de machines de fraisage faut-il pour suivre la demande ?

**Solution.**

1. Le takt vaut $450 / 36 = 12{,}5$ min par pièce.

2. La découpe (4 min), le tournage (12 min, avec 0,5 min de marge) et le contrôle (9 min) restent sous le takt. Le fraisage (15 min) le dépasse de 2,5 min : il plafonnerait le débit.

3. Il faut $15 / 12{,}5 = 1{,}2$ machine, donc 2 machines de fraisage. Le poste passe à $15 / 2 = 7{,}5$ min effectives, sous le takt.

::: demonstration

**Données.** Temps disponible 450 min, demande 36 pièces par jour, temps de cycle 4, 12, 15 et 9 min.

**On cherche.** Le takt, les postes qui le dépassent et le nombre de machines de fraisage.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le takt, puis on compare chaque poste au takt.

**Étape 1, le takt.** On divise le temps disponible par la demande :

$$\text{Takt} = \frac{450}{36} = 12{,}5\ \text{min}$$

**Étape 2, les postes sous le takt.** Cas de la découpe, du tournage et du contrôle : leurs temps de cycle sont inférieurs au takt.

$$4 < 12{,}5 \qquad 12 < 12{,}5 \qquad 9 < 12{,}5$$

**Étape 3, le poste au-dessus du takt.** Cas du fraisage : son temps de cycle dépasse le takt.

$$15 - 12{,}5 = 2{,}5\ \text{min} > 0$$

**Étape 4, le nombre de machines.** On divise le temps de cycle par le takt :

$$\frac{15}{12{,}5} = 1{,}2$$

Un nombre de machines est entier : on arrondit à l'entier supérieur, 2 machines. Le temps de cycle effectif devient alors :

$$\frac{15}{2} = 7{,}5\ \text{min} < 12{,}5\ \text{min}$$

**Conclusion.** Le takt vaut 12,5 min ; seul le fraisage le dépasse, de 2,5 min. Il faut 2 machines de fraisage, qui ramènent le poste à 7,5 min.

:::

```python run
import math

AVAILABLE_TIME = 450  # min par jour
DEMAND = 36  # pièces par jour
CYCLE_TIMES = {"découpe": 4, "tournage": 12, "fraisage": 15, "contrôle": 9}

takt = AVAILABLE_TIME / DEMAND
print(f"takt : {takt:.1f} min")
for station, cycle_time in CYCLE_TIMES.items():
    status = "tient la cadence" if cycle_time <= takt else f"dépasse de {cycle_time - takt:.1f} min"
    print(f"{station} ({cycle_time} min) : {status}")
needed = CYCLE_TIMES["fraisage"] / takt
machines = math.ceil(needed)
print(f"machines de fraisage : {needed:.1f} -> {machines}")
print(f"temps effectif : {CYCLE_TIMES['fraisage'] / machines:.1f} min")
```

![Dessin 6 : exercice 1, barres des temps de cycle (4, 12, 15, 9 min) face au takt de 12,5 min ; le fraisage dépasse la ligne](img/lean-ex1-takt.svg)

**Sur le graphe.**

- **Échelle.** 11 px par minute : la ligne du takt est à $12{,}5 \times 11 = 137{,}5$ px au-dessus de la base.
- **Barre orange.** Le fraisage, $15 \times 11 = 165$ px, franchit la ligne de $2{,}5 \times 11 = 27{,}5$ px.
- **Interprétation.** Ce dépassement de 2,5 min est le déficit de capacité que la deuxième machine absorbe.

## Exercice 2 — Comptage réel : que dit la loi de Little ?

Le comptage physique d'une semaine donne 480 pièces de matière, 60 entre découpe et tournage, 90 entre tournage et fraisage, 60 entre fraisage et contrôle, 30 de produits finis. La demande reste 30 pièces par jour.

1. Calculer la traversée réelle.
2. Calculer le ratio VA (VA = 40 min).
3. Les stocks sont divisés par 4 : nouvelles traversée et ratio VA ?

**Solution.**

1. Le stock total vaut 720 pièces. La loi de Little donne une traversée de 24 jours : le double de la VSM de référence, qui était optimiste.

2. Le ratio VA vaut $40 / 34\,560 \approx 0{,}12\ \%$.

3. Le stock tombe à 180 pièces, la traversée à 6 jours et le ratio VA monte à $40 / 8\,640 \approx 0{,}46\ \%$. La traversée est divisée par 4 parce que le stock l'est.

::: demonstration

**Données.** Stocks de 480, 60, 90, 60 et 30 pièces ; débit $D = 30$ pièces par jour ; VA de 40 min.

**On cherche.** La traversée $T$ et le ratio VA, avant et après division des stocks par 4.

**Raisonnement.** Démonstration directe : on applique la loi de Little, puis la définition du ratio VA.

**Étape 1, le WIP.** On additionne les stocks comptés :

$$\text{WIP} = 480 + 60 + 90 + 60 + 30 = 720\ \text{pièces}$$

**Étape 2, la traversée.** On divise les deux membres de $\text{WIP} = D \times T$ par $D$, qui est non nul :

$$T = \frac{\text{WIP}}{D} = \frac{720}{30} = 24\ \text{jours}$$

**Étape 3, le ratio VA.** On convertit la traversée en minutes, puis on divise :

$$\text{Ratio VA} = \frac{40}{24 \times 1\,440} = \frac{40}{34\,560} \approx 0{,}12\ \%$$

**Étape 4, après division par 4.** Le stock vaut $720 / 4 = 180$ pièces, donc :

$$T = \frac{180}{30} = 6\ \text{jours}$$

Le ratio VA se calcule de la même façon :

$$\text{Ratio VA} = \frac{40}{6 \times 1\,440} = \frac{40}{8\,640} \approx 0{,}46\ \%$$

**Conclusion.** La traversée réelle est de 24 jours, avec un ratio VA de 0,12 % ; après division des stocks par 4, elle tombe à 6 jours et le ratio monte à 0,46 %.

:::

```python run
STOCKS = [480, 60, 90, 60, 30]  # pièces
THROUGHPUT = 30  # pièces par jour
VALUE_ADDED = 40  # min
MINUTES_PER_DAY = 24 * 60
REDUCTION = 4

for label, wip in (("avant", sum(STOCKS)), ("après", sum(STOCKS) // REDUCTION)):
    lead_time = wip / THROUGHPUT
    ratio = VALUE_ADDED / (lead_time * MINUTES_PER_DAY)
    print(f"{label} : WIP {wip} pièces, traversée {lead_time:.0f} jours, ratio VA {ratio:.2%}")
```

![Dessin 7 : exercice 2, barres de traversée avant (24 jours, 720 pièces) et après (6 jours, 180 pièces) avec les ratios VA 0,12 % et 0,46 %](img/lean-ex2-ratio.svg)

**Sur le graphe.**

- **Échelle.** 30 px par jour : la barre avant mesure $24 \times 30 = 720$ px.
- **Barre verte.** La barre après mesure $6 \times 30 = 180$ px, le quart exact.
- **Interprétation.** Le ratio VA quadruple sans toucher une machine : seul le stock a changé.

## Exercice 3 — Choisir entre une machine et un kanban (exercice pivot : décision)

Le client exige une livraison en moins de 6 jours ; la traversée actuelle est de 12 jours. Deux options sont sur la table :

- **Option A** : acheter une deuxième machine de fraisage, environ 120 k€.
- **Option B** : installer le kanban d'atelier, avec chaque tampon plafonné à 1 jour de demande, en flux tiré.

![Dessin 8 : exercice 3, de l'atelier actuel (12 jours), deux flèches vers l'option A (2e machine de fraisage, 120 k€) et l'option B (kanban, tampons à 1 jour)](img/lean-ex3-decision.svg)

1. Calculer la traversée après l'option A seule.
2. Calculer la traversée après l'option B seule.
3. Quelle option choisit-on, et dans quel cas l'autre redevient-elle nécessaire ?

**Solution.**

1. Option A : les 5 tampons ne bougent pas. La traversée reste d'environ 12 jours : l'objectif est raté.

2. Option B : cinq tampons de 1 jour donnent $5 + 40 / 1\,440 \approx 5{,}03$ jours. L'objectif est atteint pour le prix de cartes et d'un chantier d'organisation.

3. On choisit B. L'option A redevient nécessaire si la demande monte à 36 pièces par jour (exercice 1) : le fraisage ne suit plus le takt. La machine achète du débit, le kanban achète du délai.

::: demonstration

**Données.** Tampons de 4, 2, 3, 1 et 2 jours ; VA de 40 min ; objectif $T < 6$ jours.

**On cherche.** La traversée après chaque option et l'option qui atteint l'objectif.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule la traversée dans le cas A, puis dans le cas B.

**Étape 1, cas A.** Une machine de plus ne change aucun stock ; la traversée reste la somme des couvertures, plus la VA :

$$T_A = 12 + \frac{40}{1\,440} \approx 12{,}03\ \text{jours}$$

L'objectif n'est pas atteint :

$$12{,}03 > 6$$

**Étape 2, cas B.** Chacun des 5 tampons est plafonné à 1 jour :

$$T_B = 5 \times 1 + \frac{40}{1\,440} \approx 5{,}03\ \text{jours}$$

L'objectif est atteint :

$$5{,}03 < 6$$

**Conclusion.** L'option A laisse la traversée à 12 jours ; l'option B la ramène à 5,03 jours, sous l'objectif de 6 jours : on choisit le kanban.

:::

```python run
BUFFERS_NOW = [4, 2, 3, 1, 2]  # jours
VALUE_ADDED_DAYS = 40 / 1440
TARGET = 6  # jours
KANBAN_CAP = 1  # jour par tampon

options = {
    "A (2e machine)": sum(BUFFERS_NOW) + VALUE_ADDED_DAYS,
    "B (kanban)": KANBAN_CAP * len(BUFFERS_NOW) + VALUE_ADDED_DAYS,
}
for name, lead_time in options.items():
    verdict = "objectif atteint" if lead_time < TARGET else "objectif raté"
    print(f"option {name} : {lead_time:.2f} jours, {verdict}")
```

![Dessin 9 : corrigé de l'exercice 3, trois barres de traversée : aujourd'hui 12 jours, option A 12 jours, option B 5 jours](img/lean-ex3-corrige.svg)

**Sur le graphe.**

- **Échelle.** 55 px par jour : les barres d'aujourd'hui et de l'option A mesurent $12 \times 55 = 660$ px.
- **Barre verte.** L'option B mesure $5 \times 55 = 275$ px, à gauche de la ligne d'objectif placée à $6 \times 55 = 330$ px.
- **Interprétation.** La machine ne raccourcit pas la barre : le délai vit dans les stocks.

# Ce qu'il faut retenir

- La valeur se définit côté client : payée, transformant la pièce, faite du premier coup. Le ratio VA mesure sa part.

  - $\boldsymbol{\text{Ratio VA} = \dfrac{\text{temps de VA}}{\text{traversée}} = \dfrac{40}{17\,280} \approx 0{,}23\ \%}$

- Le délai vient des stocks, pas des machines : la VSM les chiffre poste par poste.

  - $\boldsymbol{T = \sum \text{couvertures des stocks} + \text{temps de VA}}$

- Le WIP et la traversée sont deux faces du même objet : réduire l'un réduit l'autre.

  - $\boldsymbol{\text{WIP} = D \times T}$

- Le takt time est la cadence que chaque poste doit tenir : un poste au-dessus plafonne tout l'atelier.

  - $\boldsymbol{\text{Takt} = \dfrac{\text{temps disponible}}{\text{demande client}} = \dfrac{450}{30} = 15\ \text{min}}$

- On ne produit que ce qui est consommé : le nombre de cartes kanban plafonne le stock.

  - $\boldsymbol{K = D \times \text{couverture du tampon}}$

- Le lot est une cause majeure de délai : 50 pièces par lot contre 50 pièces une à une.

  - $\boldsymbol{N \times \sum \text{TC} = 50 \times 40 = 2\,000\ \text{min}}$

  - $\boldsymbol{\sum \text{TC} + (N - 1) \times \text{TC}_{\text{goulot}} = 40 + 49 \times 15 = 775\ \text{min}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir ce qui crée de la valeur | Test des 3 conditions (payée, transformation, du premier coup) | La valeur |
| Mesurer le délai caché | VSM et ratio VA = temps de VA / traversée | La carte de la chaîne de valeur |
| Relier stock et délai | Loi de Little : WIP = D × T | La loi de Little |
| Nommer les pertes en réunion | Les 8 gaspillages (muda), plus mura et muri | Les huit gaspillages |
| Fixer la cadence de production | Takt = temps disponible / demande client | Le takt time |
| Arrêter la surproduction | Flux tiré et kanban, tampon plafonné | Le flux tiré |
| Réduire le délai d'un lot de 50 | One-piece flow : 775 min contre 2 000 min | One-piece flow contre gros lots |
| Décider machine ou organisation | Comparer l'effet sur les stocks, pas sur les machines | Exercice 3 |

# Ressources et liens

- [ISO 22468:2020, Value stream management (VSM) — fiche ISO](https://www.iso.org/standard/73292.html)
- [VSM value stream mapping expliqué (recherche YouTube)](https://www.youtube.com/results?search_query=value+stream+mapping+VSM+explic%C3%A9+atelier)
- [Les 8 gaspillages muda du Lean (recherche YouTube)](https://www.youtube.com/results?search_query=lean+8+gaspillages+muda)
- [Calculer un takt time (recherche YouTube)](https://www.youtube.com/results?search_query=takt+time+calcul+production)
- [Kanban d'atelier et flux tiré (recherche YouTube)](https://www.youtube.com/results?search_query=kanban+atelier+flux+tir%C3%A9+manufacturing)
- [One-piece flow contre production par lots (recherche YouTube)](https://www.youtube.com/results?search_query=one+piece+flow+vs+batch+production)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
