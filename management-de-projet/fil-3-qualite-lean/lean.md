---
titre: Lean : voir la valeur, éliminer le reste
niveau: intermediaire
tags: [industrie, lean, valeur]
ordre: 1
resume: Le Lean vu depuis un atelier d'usinage aux délais trop longs : définir la valeur côté client, cartographier le flux avec une VSM chiffrée (12 jours dont 40 minutes de VA), reconnaître les 8 gaspillages, calculer le takt time, tirer le flux au kanban et comparer gros lots et one-piece flow.
---

> **Fil rouge 3 (Qualité & Lean)** · **Référentiel : Toyota Production System (TPS), Lean Thinking** · **Vient de** : aucun cours — c'est le premier maillon du fil ; le Lean vient du Toyota Production System, mis au point chez Toyota dans les années 1950 · **Sert à** : [Kaizen](kaizen.md), [Lean Six Sigma](lean-six-sigma.md)

# Ce que la méthode représente

## Le problème de terrain : un atelier rapide, des délais interminables

Un atelier d'usinage produit des carters pour un client du secteur automobile. Les machines tournent bien, les opérateurs ne chôment pas, et pourtant le client attend **12 jours** entre sa commande et la réception. Quand il se plaint, la direction répond qu'il faut acheter des machines plus rapides. Le Lean commence par réfuter cette réponse : une pièce ne passe que **40 minutes** sur les machines. Les 12 jours ne sont pas du temps d'usinage, ce sont des stocks, des files d'attente et des transports entre les postes.

Le Lean est né du Toyota Production System (TPS), construit après-guerre par Taiichi Ohno et Eiji Toyoda dans une usine japonaise sans capital, sans place et sans stocks de sécurité. Là où l'industrie américaine produisait par gros lots pour « rentabiliser les machines », Ohno a posé la question inverse : que paie le client, et pourquoi tout le reste existe-t-il encore ? Deux mots résument le système : **muda** (le gaspillage, à éliminer) et **flux** (la pièce doit traverser l'usine sans s'arrêter).

::: facile
Les machines tournent bien.
Pourtant, le client attend longtemps ses pièces.
Les pièces attendent beaucoup entre les machines.
Le **Lean** cherche à réduire ces attentes.
:::

## La valeur : ce pour quoi le client paie

Le Lean définit la valeur du point de vue du client, pas de l'usine. Une activité crée de la valeur si trois conditions sont réunies : le client est prêt à la payer, elle transforme physiquement la pièce, et elle est faite du premier coup. Usiner le carter : oui. Déplacer le carter entre deux bâtiments, le stocker trois jours, le contrôler deux fois parce que le premier contrôle n'est pas fiable : non. C'est de la valeur aux yeux de l'usine, pas aux yeux du client.

Ce qui ne crée pas de valeur mais est inévitable aujourd'hui (le contrôle réglementaire, par exemple) doit être réduit au minimum. Tout le reste est du gaspillage à éliminer. La première question du Lean n'est donc pas « comment produire plus vite ? » mais « que faut-il encore produire du tout ? ».

::: facile
La **valeur** est ce pour quoi le client paie.
Une action qui change la pièce crée de la valeur.
Attendre ou déplacer la pièce crée peu de valeur.
Ce sont des **gaspillages**.
:::

## La carte de flux de valeur : voir pour croire

La carte de flux de valeur (VSM, *Value Stream Mapping*) dessine tout le chemin de la pièce : les postes de transformation, leurs temps de cycle, et surtout les stocks entre eux. On la relève sur le terrain, à la seconde et à la pièce, pas depuis le bureau. Voici celle de l'atelier à carters, demande client 30 pièces par jour :

![VSM simplifiée de l'atelier : stock matière 4 jours, puis découpe (4 min), stock 2 jours, tournage (12 min), stock 3 jours, fraisage (15 min), stock 1 jour, contrôle (9 min), stock 2 jours, client à 30 pièces par jour ; traversée 12 jours, VA 40 min](img/lean-vsm.svg)

On additionne les couvertures des stocks : $4 + 2 + 3 + 1 + 2 = 12$ jours de traversée. Puis on additionne les temps de cycle : $4 + 12 + 15 + 9 = 40$ minutes à valeur ajoutée. Le ratio de valeur ajoutée compare les deux :

$$\text{Ratio VA} = \frac{40\ \text{min}}{12 \times 24 \times 60\ \text{min}} = \frac{40}{17\,280} = 0{,}0023 \approx 0{,}23\ \%$$

Douze jours, c'est 17 280 minutes de temps-calendrier. La pièce n'est transformée que 0,23 % du temps qu'elle passe dans l'usine. ✓ (Ordre de grandeur : 0,1 % à 1 % est courant dans l'industrie du détail ; un ratio proche de 100 % n'existe qu'en flux continu.) Ce nombre est le point de départ de tout chantier Lean : il dit combien il reste à récupérer.

![Barre des 17 280 minutes de traversée, presque entièrement grise, avec un segment bleu de 40 minutes à valeur ajoutée ; un zoom décompose les 40 min : découpe 4, tournage 12, fraisage 15, contrôle 9](img/lean-va-barre.svg)

::: facile
On dessine tout le chemin de la pièce.
On note le temps de travail.
On note aussi le temps d'attente.
La pièce attend presque tout le temps.
:::

## La logique du Lean en une image

Le Lean se déroule toujours dans le même ordre : le client définit la valeur, la VSM montre où le flux s'arrête, les gaspillages nomment ce qui ne crée rien, le flux tiré remplace le flux poussé, et le one-piece flow réduit les lots. L'amélioration continue, objet du prochain maillon, prend ensuite le relais.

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

La règle la plus contre-intuitive du Lean est celle-ci : le délai de livraison ne dépend pas de la vitesse des machines, mais du travail en cours (WIP). La loi de Little relie les trois grandeurs :

$$\text{WIP} = \text{débit} \times \text{traversée}$$

Dans l'atelier, le débit demandé est de 30 pièces par jour et la traversée de 12 jours, donc le WIP vaut $30 \times 12 = 360$ pièces. Vérifions par le comptage des stocks : $120 + 60 + 90 + 30 + 60 = 360$ pièces. ✓ Chaque stock supprimé raccourcit le délai d'autant, sans toucher à une seule machine. C'est pourquoi le Lean traite un problème de délai comme un problème de stock, jamais comme un problème de puissance.

**Ce que cela représente.** La traversée d'une pièce est la somme des couvertures des stocks qu'elle traverse. Sur le dessin 1, chaque triangle orange pèse des jours pleins alors que les postes bleus pèsent des minutes : le délai est stocké, pas usiné.

## Les huit gaspillages : le vocabulaire du terrain

Taichi Ohno a classé les pertes en sept muda ; le Lean moderne en a ajouté un huitième, le plus grave parce qu'il empêche les sept autres d'être éliminés. Le tableau mérite d'être appris par cœur, car il donne à l'équipe un langage commun pour décrire ce qu'elle voit :

| # | Gaspillage | Exemple dans l'atelier à carters |
|---|---|---|
| 1 | **Surproduction** | Usiner des lots de 50 quand le client commande par 30 |
| 2 | **Attente** | Les carters attendent 12 jours en file devant les postes |
| 3 | **Transport** | Traverser l'atelier en chariot entre tournage et fraisage |
| 4 | **Surtraitement** | Polir une surface que le client n'a jamais spécifiée |
| 5 | **Stocks** | 360 pièces en cours qui dorment entre les machines |
| 6 | **Mouvements** | L'opérateur marche 6 m à chaque pièce chercher son outillage |
| 7 | **Défauts** | Un lot entier retoourné parce que le réglage avait dérivé |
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

**Ce que cela représente.** Sur les 17 280 minutes de traversée, les familles « produire trop, trop tôt » (surproduction, stocks, attente) en absorbent la quasi-totalité. C'est la cible prioritaire : réduire les lots et plafonner les stocks.

## Le takt time : la cadence imposée par le client

Le takt time (de l'allemand *Taktakt*, le battement de chef d'orchestre) est le rythme auquel il faut produire une pièce pour exactement satisfaire la demande. On divise le temps de travail réellement disponible par la demande du client :

$$\text{Takt} = \frac{\text{temps disponible}}{\text{demande client}} = \frac{450\ \text{min}}{30\ \text{pièces}} = 15\ \text{min/pièce}$$

Les 450 minutes correspondent à 8 heures de présence moins 30 minutes de pauses et de réglages. Le sens de l'indicateur : si un poste dépasse le takt, il ne pourra jamais suivre la demande, quelle que soit la qualité de son organisation. Ici, le fraisage est exactement à 15 minutes : l'atelier tient la cadence, mais sans aucune marge.

![Temps de cycle des quatre postes en barres (4, 12, 15 et 9 min) face à la ligne de takt à 15 min : seul le fraisage touche la limite](img/lean-takt.svg)

**Ce que cela représente.** Le takt est une ligne de vaguelettes que chaque barre de temps de cycle doit rester sous. Un poste au-dessus de la ligne est un goulot qui plafonne le débit de tout l'atelier ; un poste très en dessous (la découpe, 4 min) est une surcapacité qu'on peut réduire sans toucher au délai.

## Le flux tiré et le kanban d'atelier

Dans le flux **poussé**, un planning ordonne à chaque poste de produire ce que la prévision annonce : chaque poste produit le plus vite possible, les stocks gonflent entre les postes, et la prévision fausse fabrique des pièces que personne n'a commandées. Dans le flux **tiré**, on ne produit que ce qui vient d'être consommé : quand le poste aval prend une pièce dans son tampon, il libère une carte **kanban** qui autorise le poste amont à en produire une. Sans carte, pas de production. Le stock entre deux postes est ainsi plafonné par le nombre de cartes en circulation.

```mermaid
flowchart TB
    CL["Client aval<br/>prend 1 pièce"]
    K["Carte kanban libérée<br/>tampon plafonné à 30 pièces"]
    AM["Poste amont<br/>produit 1 pièce"]
    ST["Tampon recomplété<br/>jamais au-delà du plafond"]
    CL --> K --> AM --> ST --> CL
```

Le kanban transforme le stock tampon en signal, plus en tiroir : si le tampon déborde, c'est que l'amont produit sans carte, et la traversée repart à la hausse. Dans l'atelier, on fixera chaque tampon à une journée de demande, soit 30 pièces.

**Ce que cela représente.** Le circuit fermé du dessin est une boucle de régulation : le client tire, la carte transmet l'information à contre-courant, l'amont ne produit que tiré. La limite du système : il faut que les temps de cycle tiennent dans le takt (règle précédente), sinon le tampon se vide plus vite qu'il ne se remplit.

## One-piece flow contre gros lots

Pourquoi les lots de 50 ralentissent-ils tant la première pièce ? Parce qu'un lot doit finir intégralement chaque opération avant de passer à la suivante. Le lot de 50 traverse les quatre postes en :

$$N \times \sum \text{TC} = 50 \times 40 = 2\,000\ \text{min} \approx 33{,}3\ \text{heures}$$

En flux pièce à pièce, chaque pièce avance dès qu'elle le peut ; la première sort après la somme des temps de cycle, et les suivantes sortent au rythme du goulot :

$$\sum \text{TC} + (N-1) \times \text{TC}_{\text{goulot}} = 40 + 49 \times 15 = 775\ \text{min} \approx 12{,}9\ \text{heures}$$

![Lot de 50 en transfert en bloc : 2 000 min avant la première pièce, WIP de 50 ; flux pièce à pièce : première pièce à 40 min, 50e à 775 min, WIP de 4](img/lean-lots-vs-flow.svg)

Le lot de 50 livre sa première pièce après 2 000 minutes ; le flux pièce à pièce la livre après 40 minutes, et il produit 2,6 fois plus vite ($2\,000 / 775 \approx 2{,}6$). ✓ La condition du one-piece flow : chaque poste doit tenir dans le takt et les changements de réglage doivent être courts — sinon on réinvente les lots par nécessité. On y revient dans l'exemple travaillé.

**Ce que cela représente.** Le dessin 4 oppose deux façons de traverser la même usine : en haut, la pile orange de 50 pièces qui attend derrière chaque machine ; en bas, la même pièce unique qui avance de poste en poste. Le WIP passe de 50 à 4, et avec lui tout le délai caché.

## Les termes de l'atelier

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Valeur ajoutée (VA) | Ce pour quoi le client paie | Les 40 minutes d'usinage du carter |
| VSM | Carte du flux avec temps de cycle et stocks | La carte des 12 jours de l'atelier |
| Muda | Gaspillage : activité qui ne crée pas de valeur | Les 12 jours d'attente en file |
| Takt time | Rythme imposé par la demande | 450 / 30 = 15 min par pièce |
| WIP | Travail en cours entre le début et la fin | 360 carters entre les postes |
| Traversée (*lead time*) | Temps calendrier d'une pièce de l'entrée à la sortie | 12 jours dans l'atelier actuel |
| Kanban | Carte qui autorise le poste amont à produire | Tampon plafonné à 30 pièces |
| Flux tiré | On ne produit que ce qui est consommé | Le fraisage attend la carte du contrôle |
| Goulot | Poste dont le TC est le plus proche du takt | Le fraisage, 15 min |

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

Ce cours est le premier maillon du fil Qualité & Lean : il n'a pas de prérequis dans les autres fils, il vient directement du Toyota Production System. Il installe le socle que tout le reste du fil réutilise : la définition de la valeur par le client, la lecture d'un flux chiffré, le vocabulaire des gaspillages et la règle du flux tiré. Sans ces réflexes, un chantier d'amélioration n'a ni point de départ mesuré ni cible chiffrée.

Le maillon suivant, [Kaizen](kaizen.md), donne le moteur : une fois le flux vu et les gaspillages nommés, il faut un rythme d'équipe pour les éliminer sans cesse, poste par poste, semaine après semaine. Le maillon d'après, [Lean Six Sigma](lean-six-sigma.md), ajoute la rigueur statistique quand le problème n'est plus un délai mais une dispersion — la VSM de ce cours y resservira comme carte de départ de la phase Measure, et [CMMI](cmmi.md) viendra enfin mesurer si l'organisation a réellement institutionnalisé ces pratiques.

# Exemple travaillé : faire passer les carters de 12 jours à 5 jours

Le nouveau directeur industriel fixe l'objectif : livrer les carters en moins de 6 jours. Voici la démarche, étape par étape.

**Étape 1 — Cartographier le flux existant.** Une semaine est passée sur le terrain à relever les temps de cycle à la montre et les stocks à la pièce. Résultat : 4 postes (4, 12, 15 et 9 min), 5 tampons de stock (4, 2, 3, 1 et 2 jours), demande ferme de 30 pièces par jour. C'est la VSM du dessin 1.

**Étape 2 — Chiffrer la traversée et le WIP.** La traversée vaut $4 + 2 + 3 + 1 + 2 = 12$ jours, et la loi de Little donne le WIP : $30 \times 12 = 360$ pièces. Le comptage physique retrouve exactement 360 pièces réparties en 120, 60, 90, 30 et 60. ✓

![Graphe exact de la traversée : 5 segments de stock (4, 2, 3, 1 et 2 jours) suivis de 2 px de valeur ajoutée ; zoom sur les 40 minutes de VA](img/lean-exemple-traversee.svg)

**Sur le graphe.** Les cinq segments gris totalisent 800 px pour 12 jours, soit 66,7 px par jour ; le segment bleu de VA, 40 minutes, mesure $40 \times \frac{800}{17\,280} \approx 2$ px, à peine visible : c'est exactement le message du ratio de 0,23 % calculé plus haut. Les effectifs de pièces affichés sur chaque segment (120, 60, 90, 30, 60) valent la couverture en jours multipliée par le débit de 30 pièces/jour, et leur somme retombe sur le WIP de Little (360). ✓

**Étape 3 — Fixer le takt et vérifier la faisabilité.** Takt = $450 / 30 = 15$ min. Le poste le plus lent (fraisage, 15 min) est exactement au takt : le débit actuel ne peut pas être augmenté sans doubler le fraisage, mais l'objectif de délai n'exige pas plus de débit, seulement moins de stock.

**Étape 4 — Comparer le flux lot et le flux pièce à pièce.** La simulation suivante refait le calcul des deux traversées sur un lot de 50 :

```python run
TC = [4, 12, 15, 9]         # temps de cycle des 4 postes (minutes)
N = 50                       # taille du lot actuel

# --- Cas 1 : lot de 50, transfert en bloc (flux poussé) ---
t = 0.0
for tc in TC:
    t += tc * N              # le lot entier attend la fin du poste
print("Lot de 50    : 1re piece finie a", int(t), "min =", round(t/60, 1), "h")
print("Lot de 50    : 50e piece finie a", int(t), "min ; WIP =", N, "pieces")

# --- Cas 2 : piece a piece (flux tire) ---
fin = [0.0, 0.0, 0.0, 0.0]   # fin de la derniere piece passee a chaque poste
premiere = None
for piece in range(1, N + 1):
    dispo = 0.0
    for j, tc in enumerate(TC):
        debut = max(fin[j], dispo)
        fin[j] = debut + tc
        dispo = fin[j]
    if piece == 1:
        premiere = fin[3]
print("Piece a piece: 1re piece finie a", int(premiere), "min")
print("Piece a piece: 50e piece finie a", int(fin[3]), "min =", round(fin[3]/60, 1), "h")
print("Piece a piece: WIP =", len(TC), "pieces (une par poste)")
print("Gain 1re piece:", int(t - premiere), "min ; gain sur les 50 :", int(t - fin[3]), "min")
```

La simulation retrouve les formules : le lot de 50 finit tout à 2 000 min (33,3 h), alors qu'en flux pièce à pièce la première pièce sort à 40 min et la 50ᵉ à 775 min (12,9 h), avec 4 pièces de WIP au lieu de 50. ✓

**Étape 5 — Tirer le flux : kanban sur chaque tampon.** Chaque tampon est plafonné à une journée de demande, soit 30 pièces et une carte par pièce. La traversée devient la somme des cinq plafonds : $5 \times 1 = 5$ jours, plus les 40 minutes de VA. L'objectif des 6 jours est atteint sans aucune machine neuve.

**Étape 6 — Verrouiller.** Les cartes kanban sont physiques, comptées chaque semaine, et le ratio VA est recalculé à chaque revue de flux. Le passage en cellule one-piece flow (définitivement au-dessus des 5 jours) sera traité dans le prochain maillon, [Kaizen](kaizen.md), car il exige des changements de réglage raccourcis — un chantier d'équipe, pas une décision de direction.

# Pièges classiques

> **Piège classique** : acheter une machine plus rapide pour réduire le délai. Les 40 minutes de VA pèsent 0,23 % des 17 280 minutes de traversée : même en divisant les temps d'usinage par deux, la traversée passe de 12 jours à 11 jours et 23 h 56. On le détecte en calculant le ratio VA avant tout investissement : si la VA est inférieure à 1 %, le délai est dans les stocks, pas dans les machines.

> **Piège n°2** : imposer le one-piece flow partout, tout de suite, sans vérifier le takt. Si le fraisage passe à 15 min pendant que la demande monte à 36 pièces/jour (takt $= 450 / 36 = 12{,}5$ min), la file devant le fraisage croît de 1 pièce toutes les 2,5 min environ : le WIP et le délai explosent au lieu de baisser. On le détecte en comparant chaque temps de cycle au takt avant de réduire les lots, et en surveillant le WIP hebdomadaire.

> **Piège n°3** : poser des cartes kanban puis laisser les tampons dériver. Un tampon plafonné à 1 jour qui dérive à 2,4 jours en moyenne fait repasser la traversée de 5 à $5 \times 2{,}4 = 12$ jours, exactement le point de départ — le Lean devient un affichage de plus. On le détecte par un comptage physique hebdomadaire des tampons : plus de 30 pièces dans un tampon à 30 cartes signifie que la discipline a lâché.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La demande monte : le takt casse-t-il l'atelier ?

Le client annonce une demande de 36 pièces par jour. Le temps disponible reste 450 min/jour. Les temps de cycle sont : découpe 4 min, tournage 12 min, fraisage 15 min, contrôle 9 min.

1. Calculer le nouveau takt time.
2. Comparer chaque temps de cycle au takt : quels postes tiennent la cadence ?
3. Combien de machines de fraisage faut-il pour suivre la demande ?

**Solution.** Takt $= 450 / 36 = 12{,}5$ min/pièce. La découpe (4), le tournage (12, avec 0,5 min de marge) et le contrôle (9) restent sous la ligne ; le fraisage (15) dépasse : c'est lui qui plafonnerait le débit. Il faut $15 / 12{,}5 = 1{,}2$ machine, donc 2 machines de fraisage, qui ramènent le poste à $15 / 2 = 7{,}5$ min effectives, largement sous le takt. ✓

![Exercice 1 : barres des temps de cycle (4, 12, 15, 9 min) face au takt de 12,5 min ; le fraisage dépasse la ligne](img/lean-ex1-takt.svg)

**Sur le graphe.** La ligne orange du takt se situe à $12{,}5 \times 16 = 200$ px au-dessus de la base (16 px par minute). Seule la barre du fraisage la franchit : $15 - 12{,}5 = 2{,}5$ min de dépassement, soit le déficit de capacité que la deuxième machine absorbe.

## Exercice 2 — Comptage réel : que dit la loi de Little ?

Le comptage physique d'une semaine donne 480 pièces de matière, 60 entre découpe et tournage, 90 entre tournage et fraisage, 60 entre fraisage et contrôle, 30 de produits finis. La demande reste 30 pièces/jour.

1. Calculer la traversée réelle.
2. Calculer le ratio VA (VA = 40 min).
3. Les stocks sont divisés par 4 : nouvelles traversée et ratio VA ?

**Solution.** Stock total $= 480 + 60 + 90 + 60 + 30 = 720$ pièces. Little : traversée $= 720 / 30 = 24$ jours — pire que la VSM de référence : la carte était optimiste. Ratio VA $= 40 / (24 \times 24 \times 60) = 40 / 34\,560 = 0{,}12\ \%$. Stocks divisés par 4 : $720 / 4 = 180$ pièces, traversée $= 180 / 30 = 6$ jours, ratio $= 40 / (6 \times 24 \times 60) = 40 / 8\,640 = 0{,}46\ \%$. ✓ La traversée est divisée par 4 exactement parce que le stock l'est : Little ne fait aucun cadeau.

![Exercice 2 : barres de traversée avant (24 jours, 720 pièces) et après (6 jours, 180 pièces) avec les ratios VA 0,12 % et 0,46 %](img/lean-ex2-ratio.svg)

**Sur le graphe.** À 30 px par jour, la barre avant mesure $24 \times 30 = 720$ px et la barre après $6 \times 30 = 180$ px : le quart exact, bien visible à l'œil. Les ratios affichés dans les barres confirment que réduire le stock a plus d'effet sur la VA que n'importe quel réglage machine.

## Exercice 3 — Choisir entre une machine et un kanban (exercice pivot : décision)

Le client exige une livraison en moins de 6 jours (traversée actuelle : 12 jours). Deux options sont sur la table :

- **Option A** : acheter une deuxième machine de fraisage, environ 120 k€.
- **Option B** : mettre en place le kanban d'atelier — chaque tampon plafonné à 1 jour de demande, cellule pilotée en flux tiré.

![Exercice 3 : de l'atelier actuel (12 jours), deux flèches vers l'option A (2e machine de fraisage, 120 k€) et l'option B (kanban, tampons à 1 jour)](img/lean-ex3-decision.svg)

1. Calculer la traversée après l'option A seule.
2. Calculer la traversée après l'option B seule.
3. Quelle option choisit-on, et dans quel cas l'autre redevient-elle nécessaire ?

**Solution.** Option A : les 5 tampons de stock ne bougent pas ; le temps de VA, 40 min, ne pèse que 0,23 % de la traversée. La traversée reste $\approx 12$ jours : l'objectif est raté. Option B : cinq tampons à 1 jour chacun donnent $5 \times 1 + \frac{40}{1440} \approx 5$ jours de traversée. L'objectif (moins de 6 jours) est atteint pour le prix de cartes plastifiées et d'un chantier d'organisation. On choisit B ; l'option A redevient nécessaire si la demande monte à 36 pièces/jour (takt $= 12{,}5$ min, cf. exercice 1), car alors le fraisage ne suit plus la cadence — la machine achète du débit, le kanban achète du délai.

![Corrigé exercice 3 : trois barres de traversée — aujourd'hui 12 jours, option A 12 jours, option B 5 jours](img/lean-ex3-corrige.svg)

**Sur le graphe.** À 55 px par jour, la barre A est aussi longue que celle d'aujourd'hui ($12 \times 55 = 660$ px) : visuellement, la machine n'a rien changé. La barre B mesure $5 \times 55 = 275$ px, moins de la moitié, sous la ligne d'objectif des 6 jours ($6 \times 55 = 330$ px). La lecture du graphe et le calcul disent la même chose : le délai vit dans les stocks.

# Ce qu'il faut retenir

- La valeur se définit côté client : une activité ne compte que si le client la paie, qu'elle transforme la pièce et qu'elle est faite du premier coup.

  - $\boldsymbol{\text{Ratio VA} = \dfrac{\text{temps de valeur ajoutée}}{\text{traversée}} = \dfrac{40}{17\,280} \approx 0{,}23\ \%}$

- Le délai de livraison vient des stocks, pas des machines : la VSM les chiffre poste par poste.

  - $\boldsymbol{\text{Traversée} \approx \sum \text{couvertures des stocks}}$

- Le WIP et la traversée sont deux faces du même objet : réduire l'un réduit l'autre.

  - $\boldsymbol{\text{WIP} = \text{débit} \times \text{traversée}}$

- Le takt time est la cadence minimale que chaque poste doit tenir : un poste au-dessus du takt plafonne tout l'atelier.

  - $\boldsymbol{\text{Takt} = \dfrac{\text{temps disponible}}{\text{demande client}} = \dfrac{450}{30} = 15\ \text{min/pièce}}$

- On ne produit que ce qui est consommé : le kanban plafonne le stock et fait du tampon un signal.

  - $\boldsymbol{\text{sans carte kanban, pas de production}}$

- Le lot est la première cause de délai : la dernière pièce d'un lot de N attend N fois la somme des temps de cycle.

  - $\boldsymbol{N \times \sum \text{TC} = 50 \times 40 = 2\,000\ \text{min}}$ contre $\boldsymbol{40 + 49 \times 15 = 775\ \text{min}}$ en pièce à pièce

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir ce qui crée de la valeur | Test des 3 conditions (paie, transformation, du premier coup) | Valeur |
| Mesurer le délai caché | VSM + ratio VA = temps de VA / traversée | VSM |
| Relier stock et délai | Loi de Little : WIP = débit × traversée | Little |
| Nommer les pertes en réunion | Les 8 gaspillages (muda), exemple par exemple | Gaspillages |
| Fixer la cadence de production | Takt = disponible / demande client | Takt time |
| Arrêter la surproduction | Flux tiré + kanban, tampon plafonné | Flux tiré |
| Réduire le délai d'un facteur 2,6 | One-piece flow : 40 min contre 2 000 min pour la 1re pièce | Lots vs flux |
| Décider machine ou organisation | Comparer l'effet sur les stocks, pas sur les machines | Exercice 3 |

# Ressources et liens

- [VSM value stream mapping expliqué (recherche YouTube)](https://www.youtube.com/results?search_query=value+stream+mapping+VSM+explic%C3%A9+atelier)
- [Les 8 gaspillages muda du Lean (recherche YouTube)](https://www.youtube.com/results?search_query=lean+8+gaspillages+muda)
- [Calculer un takt time (recherche YouTube)](https://www.youtube.com/results?search_query=takt+time+calcul+production)
- [Kanban d'atelier et flux tiré (recherche YouTube)](https://www.youtube.com/results?search_query=kanban+atelier+flux+tir%C3%A9+manufacturing)
- [One-piece flow contre production par lots (recherche YouTube)](https://www.youtube.com/results?search_query=one+piece+flow+vs+batch+production)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
