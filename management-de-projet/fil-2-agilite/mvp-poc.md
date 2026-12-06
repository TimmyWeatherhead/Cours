---
titre: MVP et PoC : prouver la valeur avant d'investir
niveau: intermediaire
tags: [informatique, mvp, poc]
ordre: 1
resume: Distinguer PoC, prototype, MVP et produit, chiffrer le coût d'un apprentissage en jours-homme et fixer un seuil de valeur avant d'investir : le premier maillon du fil agilité, qui prépare Scrum.
---

> **Fil rouge 2 (agilité)** · **Référentiel : Lean Startup (Eric Ries, 2011)** · **Vient de** : aucun maillon — premier du fil, la pratique vient du *test and learn* et du Lean Startup · **Sert à** : [Scrum](scrum.md)

# Ce que la méthode représente

## Le problème : investir avant de savoir

Une équipe produit travaille sur une application métier de gestion des interventions pour des techniciens de maintenance. Le backlog candidat contient deux fonctionnalités : d'un côté un algorithme de suggestion qui priorise les interventions (incertitude **technique** : est-ce seulement faisable ?), de l'autre un socle minimal de saisie et de clôture (incertitude **d'usage** : les techniciens l'utiliseront-ils vraiment ?). Construire les deux représente 75 jours-homme. Le risque n'est pas de construire mal : c'est de construire **avant de savoir**, puis de découvrir au déploiement que l'algorithme ne tient pas ou que personne n'ouvre l'application.

Le *test and learn*, popularisé par le Lean Startup d'Eric Ries, retourne le problème : chaque investissement devient une **hypothèse mesurable**, et on paie le prix le plus bas possible pour la tester. La PoC et le MVP sont les deux instruments de ce test : la PoC achète une réponse technique à petit prix, le MVP achète une réponse d'usage sur un vrai produit réduit.

::: facile
Une équipe a beaucoup d'idées.
Elle ignore lesquelles plaisent aux utilisateurs.
Chaque idée devient une **hypothèse** à tester.
On teste vite et à petit prix.
Puis on apprend du résultat.
:::

## Quatre objets à ne pas confondre

Quatre mots circulent et se confondent sans arrêt, alors qu'ils ne posent pas la même question et ne coûtent pas le même prix (dessin 1) :

- la **PoC** (*proof of concept*) répond à une question de **faisabilité** : « l'algorithme de suggestion classe-t-il mieux que le tri par date ? » Son code est jetable, personne ne l'utilise ;
- le **prototype** est une maquette, souvent cliquable : il répond à « l'écran se comprend-il ? » mais ne mesure **aucun usage réel** ;
- le **MVP** (*minimum viable product*) est un **vrai produit**, réduit au strict minimum : de vrais utilisateurs l'utilisent (et parfois le paient) pendant plusieurs semaines. Il répond à « cette chose crée-t-elle de la valeur ? » ;
- le **produit** est maintenu, supporté, évolué : on y entre seulement quand une hypothèse de valeur a survécu.

![Entonnoir de la preuve : PoC (12 jours-homme), prototype (8 jours-homme), MVP (30 jours-homme), produit (120 jours-homme), avec coûts cumulés de 12 à 170 jours-homme et une porte de sortie « arrêter ou pivoter » à chaque étage](img/mvp-entonnoir.svg)

L'entonnoir du dessin 1 se lit avec les coûts cumulés : 12 jours-homme pour la PoC, 20 au stade prototype, 50 après le MVP, 170 si l'on entre dans le produit. Chaque étage franchi **multiplie** le prix du prochain tour de boucle — c'est pourquoi on teste toujours l'hypothèse la plus risquée à l'étage le moins cher.

```mermaid
flowchart TB
    H["Hypothèse<br/>la plus risquée"] --> P["PoC<br/>faisabilité technique<br/>12 jours-homme"]
    P --> G1{"Réponse<br/>franche ?"}
    G1 -->|"non"| S["Arrêter<br/>ou pivoter"]
    G1 -->|"oui"| M["MVP<br/>version minimale réelle<br/>30 jours-homme"]
    M --> G2{"Seuil de valeur<br/>atteint ?"}
    G2 -->|"non"| S
    G2 -->|"oui"| PR["Produit<br/>120 jours-homme"]
```

> **À retenir** : une PoC achète une réponse technique, un MVP achète une réponse d'usage ; l'un et l'autre ne valent que par le seuil chiffré fixé **avant** le lancement, et chaque étage de l'entonnoir coûte plusieurs fois le précédent.

::: facile
Il existe 4 objets différents.
La **preuve de concept** vérifie qu'une idée marche techniquement.
Le **prototype** est une maquette pour voir si on comprend l'écran.
Le **produit minimum viable** est un vrai produit, très simple, testé par de vrais utilisateurs.
Le **produit** complet vient après.
:::

# Les règles et les indicateurs

## Un cycle apprend, il ne produit pas

Le cercle *construire – mesurer – apprendre* est le moteur du test and learn : on construit le plus petit objet qui teste l'hypothèse, on observe des **faits d'usage**, on décide de pivoter ou de persévérer, puis on repart avec l'hypothèse suivante (dessin 2). La règle prévient l'échec le plus banal des projets internes : six mois de construction, puis la découverte que l'hypothèse de départ était fausse. Dans ce cadre, un livrable qui ne rapporte **aucun apprentissage** est un gaspillage, même s'il est beau et dans les temps.

![Cercle construire–mesurer–apprendre : construire le produit minimal, mesurer sur des faits d'usage, apprendre en pivotant ou persévérant ; chaque tour de boucle coûte 12 à 30 jours-homme](img/mvp-cycle-apprentissage.svg)

Ce que cela représente. Le dessin 2 place l'hypothèse au centre du raisonnement : « 60 % des 20 pilotes utiliseront la version minimale chaque semaine ». On ne construit pas pour livrer, on construit pour **faire tourner la boucle** une fois de plus, au prix le plus bas. Un tour de boucle coûte ici 12 jours-homme (PoC) à 30 jours-homme (MVP) : si un tour coûte 120 jours-homme, ce n'est plus un test, c'est un pari.

## La PoC répond à une seule question, puis se jette

Une PoC qui traîne devient un socle : l'équipe a passé 12 jours-homme dessus, alors on la « termine », on la sécurise, on l'intègre — et l'objet jetable devient le cœur du système, sans avoir jamais été conçu pour l'être. La règle existe pour couper court : une PoC porte **une question**, un **critère de réussite chiffré**, et une **date de mort**. Le coût se chiffre en jours-homme avant de commencer :

$$\text{Coût de la PoC} = \sum \text{jours-homme} \times \text{taux journalier}$$

Ordre de grandeur de terrain : une PoC coûte 10 à 15 jours-homme, soit un développeur pendant deux à trois semaines. Au-delà de 20 jours-homme, la « PoC » est déjà un produit qui s'ignore. Ce que cela représente. Le dessin 1 place la PoC à l'étage le moins cher de l'entonnoir : c'est l'endroit où une réponse « non » ne coûte presque rien. Une PoC qui échoue n'est pas un échec de projet — c'est 12 jours-homme qui évitent 45 jours-homme de construction perdue, et c'est exactement son travail.

## La valeur minimale se chiffre avant le lancement

« Minimal » ne veut pas dire « à l'aveugle » : la version minimale se définit par **trois nombres** fixés avant le lancement — un seuil d'adoption, une population de pilotes, une durée d'observation. Sans eux, n'importe quel résultat se raconte en succès. Le seuil s'écrit :

$$\text{Adoption} = \frac{\text{utilisateurs actifs dans la semaine}}{\text{nombre de pilotes}} \geq \text{seuil}$$

Pour l'application Interventions : 20 pilotes, seuil de 0,60 pendant 4 semaines, soit **12 utilisateurs actifs par semaine au minimum**. Le budget MVP est chiffré de la même façon : 30 jours-homme, au-delà desquels on n'a plus le droit de « compléter » l'écran qui manque. Ce que cela représente. Un seuil est une **ligne de décision**, pas un objectif de communication : il transforme la question « ça a plu ? » en « 13 ≥ 12 la première semaine, puis 11, 9, 8 — non ». L'exemple travaillé (dessin 5) montre la courbe et la décision qui en sort.

## Apprendre n'est pas vendre

Un MVP ne sert pas à convaincre un sponsor, il sert à produire un apprentissage. Les deux familles de mesures n'ont rien en commun (dessin 3) : les **métriques de vanité** (téléchargements, visites, applaudissements en réunion) montent toujours et ne décident jamais ; les **métriques d'apprentissage** (adoption hebdomadaire, temps avant la première action utile, remarques structurées des pilotes) sont comparées au seuil et déclenchent pivot ou persévérance. La règle prévient le piège du pilote transformé en vitrine : on choisit des pilotes **représentatifs**, on publie la courbe, pas le total.

![Deux colonnes : à gauche les métriques de vanité (1 200 téléchargements, « les pilotes adorent », un total sans tendance, aucune décision possible) ; à droite les métriques d'apprentissage (13 actifs sur 20, temps avant première action utile, tendance par semaine, seuil décidé avant lancement)](img/mvp-metriques.svg)

Ce que cela représente. La même donnée appartient aux deux colonnes : « 1 200 téléchargements » flatte, mais « 13 puis 11 puis 9 puis 8 actifs sur 20 » décide. Si une réunion de pilotage cite des totaux et jamais de tendance, le MVP est déjà devenu un objet de vente.

## Le MVP n'est pas le produit : prévoir la sortie

Le risque le plus coûteux du MVP est son succès : l'objet jetable devient, faute de refonte financée, **le produit définitif**. Trois ans plus tard, il faut le reprendre — sur l'application Interventions, la reprise du socle MVP est estimée à 180 jours-homme, six mois d'un développeur. La courbe des coûts explique pourquoi on apprend tôt (dessin 4) : un tour de boucle coûte 12 jours-homme au stade PoC, 30 au stade MVP, 120 pour la version 1.0, et environ 400 jours-homme une fois le produit déployé chez tous les utilisateurs — une erreur tardive coûte $400 \div 12 \approx 33$ fois le prix d'une PoC.

![Deux panneaux : 1. courbe du coût d'un cycle d'apprentissage selon le stade (PoC 12, MVP 30, V1 120, exploitation 400 jours-homme) ; 2. le MVP livré en 30 jours-homme qui, sans refonte financée, devient le produit de facto, avec une reprise estimée à 180 jours-homme](img/mvp-cout-iteration.svg)

Ce que cela représente. La courbe est **convexe** : chaque étage franchi multiplie le coût du prochain apprentissage. D'où deux règles de sortie : une ligne budgétaire de refonte inscrite **dès le MVP**, et un critère de passage en produit (le seuil tient sur la durée) plutôt qu'une habitude silencieuse — on ne passe pas au produit parce que « ça tourne », mais parce que l'hypothèse de valeur a été confirmée.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| PoC | Test de faisabilité technique, code jetable | Algorithme de suggestion : 12 JH, précision 0,78 attendue ≥ 0,70 |
| Prototype | Maquette cliquable, sans usage réel | 8 JH, sert aux entretiens, ne mesure rien |
| MVP | Vrai produit minimal, mesuré sur la durée | 3 écrans, 30 JH, 20 pilotes, 4 semaines |
| Produit | Maintenu, supporté, évolué | +120 JH, engagement de service |
| Hypothèse risquée | Celle qui, si elle tombe, invalide l'investissement | « l'algorithme bat le tri par date » |
| Seuil d'adoption | Part de pilotes actifs décidée avant lancement | 12 actifs sur 20, soit 0,60 |
| Pivot | Changement de cap décidé par la mesure | Garder la clôture, retirer la saisie |
| JH | Jour-homme, unité de coût de charge | PoC = 12 JH ≈ 2,5 semaines d'un développeur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    TL["Test and learn<br/>Lean Startup<br/>pratique de terrain,<br/>pas encore de cours"] --> MVP["MVP et PoC<br/>prouver la valeur<br/>avant d'investir"]
    MVP --> SC["Scrum<br/>un incrément<br/>toutes les 2 semaines"]
    SC --> KB["Kanban"]
    KB --> SB2["Scrumban"]
    SB2 --> SA["SAFe<br/>à l'échelle"]
```

MVP et PoC est le **premier maillon** du fil 2 : il n'a pas de cours en amont, il vient du terrain et des pratiques de *test and learn* décrites par le Lean Startup. Il apporte au fil son socle : **toute méthode agile est une machine à raccourcir la boucle construire–mesurer–apprendre**. Tant que la boucle ne tourne pas, le reste est de la cérémonie.

[Scrum](scrum.md) transforme cette intuition en rythme permanent : au lieu d'un grand test de valeur par projet, on livre un incrément Terminé toutes les deux semaines et on re-priorise le backlog à chaque cycle — la Review de sprint est le « mesurer » du cercle, la rétrospective en est le « apprendre ». En aval, [Kanban](kanban.md) et SAFe industrialisent la même boucle à l'échelle du flux et de l'organisation.

# Exemple travaillé

L'équipe Interventions (4 développeurs) doit trancher entre F1 (algorithme de suggestion, 45 jours-homme si on le construit) et F2 (socle minimal de saisie et clôture). Elle refuse de parier 75 jours-homme d'un coup et déroule la séquence PoC puis MVP.

**Étape 1 — Formuler les hypothèses et choisir la plus risquée.** H1 (faisabilité) : l'algorithme de suggestion classe les interventions urgentes avec une précision d'au moins 0,70, contre 0,55 pour le tri par date. H2 (valeur) : au moins 0,60 des 20 pilotes utilisent l'application chaque semaine pendant 4 semaines. Si H1 tombe, F1 entière est perdue : c'est l'hypothèse la plus risquée, elle part en premier.

**Étape 2 — La PoC (12 jours-homme, 2 semaines).** Un développeur travaille sur 4 800 interventions historiques. Résultat : précision 0,78 sur les données de test. ✓ H1 est validée — mais rien ne dit que les techniciens utiliseront l'outil : la décision d'investir les 45 jours-homme attend la preuve d'usage.

**Étape 3 — Le MVP (30 jours-homme, 5 semaines).** Trois écrans seulement : saisie, liste, clôture. Lancement en semaine 1 auprès de 20 pilotes, seuil fixé **avant** : adoption hebdomadaire ≥ 0,60, soit 12 utilisateurs actifs par semaine.

**Étape 4 — Mesurer semaine par semaine.** S1 : 13 actifs ($13 \div 20 = 0{,}65$ ✓). S2 : 11 ($0{,}55$ ✗). S3 : 9 ($0{,}45$). S4 : 8 ($0{,}40$). Le seuil est franchi une semaine puis perdu.

**Étape 5 — Apprendre et décider.** L'analyse des traces montre que 14 pilotes sur 20 n'ont touché qu'à l'écran de clôture (temps médian 40 secondes) : l'écran de saisie fait double emploi avec l'outil existant. Décision : **pivoter le périmètre** — garder la clôture mobile avec notification par courriel, retirer la saisie, re-tester 4 semaines. Le coût total de l'apprentissage : $12 + 30 = 42$ jours-homme, là où un déploiement complet raté de F1 et F2 (75 jours-homme plus le support) aurait coûté plusieurs fois plus (dessin 4).

```python run
pilotes = 20
seuil = 0.60
for s, actifs in {"S1": 13, "S2": 11, "S3": 9, "S4": 8}.items():
    taux = actifs / pilotes
    print(s, actifs, "actifs, taux =", round(taux, 2),
          "OK" if taux >= seuil else "SOUS LE SEUIL")
print("coût des apprentissages :", 12 + 30, "JH")
print("erreur détectée après déploiement :", round(400 / 12), "fois le prix d'une PoC")
```

Le script affiche : S1 0,65 OK, puis S2 0,55, S3 0,45 et S4 0,40 sous le seuil ; coût des apprentissages 42 JH ; une erreur détectée après déploiement coûte environ 33 fois le prix d'une PoC.

![Situation et mesures : à gauche les deux options F1 (algorithme, 45 JH, PoC à 12 JH) et F2 (socle minimal, MVP à 30 JH, seuil 12 actifs par semaine) ; à droite la courbe d'adoption hebdomadaire des 20 pilotes — 13, 11, 9, 8 — avec la ligne de seuil à 12 (0,60) franchie en S1 puis perdue](img/mvp-cas-adoption.svg)

**Sur le graphe.** Le seuil se trace à $0{,}60 \times 20 = 12$ utilisateurs actifs (ligne pointillée verte). Le point S1 vaut $13 \div 20 = 0{,}65$, au-dessus de la ligne ; S2 vaut $11 \div 20 = 0{,}55$ et passe dessous, suivi de S3 ($0{,}45$) et S4 ($0{,}40$). L'écart S1–S4 vaut $0{,}65 - 0{,}40 = 0{,}25$, soit 5 pilotes perdus : c'est cette pente, et non le total d'utilisateurs, qui déclenche le pivot du périmètre.

# Pièges classiques

> **Piège classique** : confondre prototype et MVP. L'équipe montre une maquette cliquable de 8 jours-homme en réunion, entend « très bien, on adore », et lance la construction complète. Conséquence : aucune donnée d'usage n'existe, la décision repose sur des impressions. Détection : si la seule « mesure » est un compte rendu de réunion et non une courbe d'adoption hebdomadaire, on a testé l'enthousiasme, pas la valeur.

> **Piège n°2** : fixer le seuil de valeur après le lancement — ou ne pas le fixer. Le MVP sort, 9 pilotes sur 20 sont actifs ($0{,}45$), et le sponsor proclame le succès « presque un sur deux, bon démarrage ». Conséquence : impossible de distinguer $0{,}45$ de $0{,}90$, le projet continue six mois de plus avant d'être arrêté, pour 60 jours-homme perdus. Détection : demander le seuil chiffré écrit **daté avant** la mise à disposition ; s'il n'existe pas, arrêter les frais ou en fixer un rétroactivement honnête.

> **Piège n°3** : laisser le MVP devenir le produit définitif. Le socle de 30 jours-homme tourne, aucune refonte n'est budgétée, l'objet jetable devient le système de référence ; à 3 ans, la reprise est estimée à 180 jours-homme et chaque évolution coûte le double du prévu. Détection : un produit dont le code date du MVP et qui n'a reçu que 0 jour-homme d'évolution structurelle en 24 mois — la ligne « refonte » doit exister au budget dès le premier jour.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Chiffrer le coût d'une PoC avant de la lancer

Une équipe envisage une PoC sur un moteur de classement automatique des demandes. Un développeur senior y consacrera 10 jours, un alternant 8 jours (taux : 640 €/JH pour le senior, 320 €/JH pour l'alternant). Si la PoC est concluante, la fonctionnalité complète demanderait 90 jours-homme au tarif senior.

1. Quel est le coût de la PoC en jours-homme ?
2. Quel est son coût en euros ?
3. Quelle part ce coût représente-t-il du coût de la construction directe (90 JH × 640 €) ?
4. Si la probabilité que l'approche échoue vaut 0,25, la PoC est-elle rentable en espérance ?

**Solution.**

1. La charge s'additionne quel que soit le profil : $10 + 8 = 18 \text{ JH}$.
2. On calcule le coût par profil puis la somme :
   $$\text{Coût senior} = 10 \times 640 = 6\,400 \ \text{€}$$

   $$\text{Coût alternant} = 8 \times 320 = 2\,560 \ \text{€}$$

   $$\text{Coût de la PoC} = 6\,400 + 2\,560 = 8\,960 \ \text{€}$$
3. La construction directe coûte $90 \times 640 = 57\,600 \ \text{€}$. On divise :
   $$\frac{8\,960}{57\,600} \approx 0{,}16$$

   ✓ La PoC vaut environ 16 % de la construction directe — ordre de grandeur cohérent avec la règle « 10 à 15 JH contre 90 JH ».
4. En espérance, une construction directe qui échoue perd :
   $$0{,}25 \times 57\,600 = 14\,400 \ \text{€}$$

   La PoC coûte $8\,960 \ \text{€} < 14\,400 \ \text{€}$ : elle est rentable en espérance. ✓ Et son pire cas est borné : au maximum, on perd 8 960 € au lieu de 57 600 €.

![Comparaison des coûts : la PoC à 18 jours-homme coûte 8 960 €, la construction directe à 90 jours-homme coûte 57 600 €, soit un ratio d'environ 0,16](img/mvp-ex1-couts.svg)

**Sur le graphe.** La barre de la PoC mesure $\frac{8\,960}{57\,600} \times 100 \approx 16\ \%$ de la longueur de la barre de construction directe : le rapport lu sur le dessin, $57\,600 \div 8\,960 \approx 6{,}4$, signifie qu'on peut se permettre d'échouer six fois en PoC pour le prix d'une construction directe ratée.

## Exercice 2 — Poser le seuil d'adoption et lire les résultats

Un portail interne de gestion des absences part en pilote avec 40 utilisateurs. Le seuil, décidé avant le lancement : adoption hebdomadaire d'au moins 0,70 pendant 4 semaines. Adoption mesurée : S1 = 24, S2 = 29, S3 = 31, S4 = 28.

1. Combien d'utilisateurs actifs le seuil représente-t-il ?
2. Quel est le taux de la semaine 1 ?
3. Quel est le taux moyen sur les 4 semaines ?
4. Le seuil est-il atteint durablement ? Que décidez-vous ?

**Solution.**

1. Le seuil en effectif vaut $0{,}70 \times 40 = 28$ utilisateurs actifs par semaine.
2. $\frac{24}{40} = 0{,}60$ : la semaine 1 passe **sous** le seuil.
3. La moyenne s'écrit :
   $$\text{Adoption moyenne} = \frac{24 + 29 + 31 + 28}{4} = \frac{112}{4} = 28 \text{ actifs}$$

   soit $\frac{28}{40} = 0{,}70$ — exactement le seuil.
4. Non : le seuil exige 0,70 **chaque** semaine, et S1 vaut 0,60 ; une moyenne pile au seuil n'est pas une marge. ✓ Décision : prolonger l'observation de 4 semaines en creusant la semaine 1 (montée en charge ? formation manquée ?), et ne déclarer le seuil atteint que si toutes les semaines à venir restent ≥ 28 actifs.

![Adoption hebdomadaire du portail absences : 24, 29, 31 et 28 pilotes actifs sur 40, avec la ligne de seuil à 28 (0,70) ; la moyenne tombe exactement sur le seuil mais la semaine 1 passe dessous](img/mvp-ex2-adoption.svg)

**Sur le graphe.** Les points S2 à S4 valent $29 \div 40 = 0{,}725$, $31 \div 40 = 0{,}775$ et $28 \div 40 = 0{,}70$, tous au-dessus ou sur la ligne verte ; le point S1, à $24 \div 40 = 0{,}60$, est le seul sous la ligne. L'écart S1–seuil vaut $28 - 24 = 4$ utilisateurs : c'est lui qui empêche de valider l'hypothèse, malgré une moyenne de 28.

## Exercice 3 — PoC d'abord ou tout construire ? (exercice pivot : décision)

Le socle MVP contient un module d'aide à la décision dont la faisabilité est incertaine, avec une probabilité de succès estimée à 0,5. **Option A** : tout construire d'un coup (60 JH) ; si le module échoue, il faut reprendre le parcours utilisateur pour +25 JH. **Option B** : une PoC de 10 JH d'abord ; si elle réussit, le MVP complet coûte 60 JH ; si elle échoue, on bascule sur une variante simple qui coûte 45 JH.

1. Quel est le coût moyen de l'option A ?
2. Quel est le coût moyen de l'option B ?
3. Quels sont les pires cas de chaque option ?
4. Quelle option retenir, et pourquoi ?

**Solution.**

1. On pondère le surcoût par sa probabilité :
   $$\text{Coût moyen}_A = 60 + 0{,}5 \times 25 = 72{,}5 \text{ JH}$$
2. On moyenne les deux issues de la PoC :
   $$\text{Coût moyen}_B = 0{,}5 \times 70 + 0{,}5 \times 55 = 62{,}5 \text{ JH}$$
3. Pire cas A : $60 + 25 = 85 \text{ JH}$ (on a tout construit pour rien). Pire cas B : $10 + 60 = 70 \text{ JH}$. ✓
4. ✓ L'option B coûte $72{,}5 - 62{,}5 = 10$ JH **de moins en moyenne**, et son pire cas (70 JH) reste sous le pire cas de A (85 JH). Son seul désavantage : dans le scénario favorable, elle coûte 10 JH de plus que A (70 contre 60). C'est le prix de l'information — et il est payé uniquement quand elle sert. On retient l'option B.

![Arbre de décision : option A tout construire (60 JH, échec à 0,5 donnant 85 JH, moyenne 72,5 JH) contre option B PoC d'abord (10 JH, réussite 70 JH ou échec 55 JH à 0,5 chacun, moyenne 62,5 JH) ; verdict : option B, 10 JH d'économie en moyenne et un pire cas à 70 contre 85](img/mvp-ex3-decision.svg)

**Sur le graphe.** Les deux moyennes se lisent sur l'arbre : à droite de l'option A, $60 + 0{,}5 \times 25 = 72{,}5$ JH ; à droite de l'option B, $\frac{70 + 55}{2} = 62{,}5$ JH. L'écart de $10$ JH entre les moyennes est exactement l'écart entre les pires cas ($85 - 70$) : la PoC ne change rien au scénario favorable, elle **plafonne le scénario défavorable**, ce qui est le rôle de tout test préalable.

# Ce qu'il faut retenir

- Une PoC achète une réponse technique, un MVP achète une réponse d'usage ; ni l'un ni l'autre ne vend.

  - $\boldsymbol{\text{PoC} \rightarrow \text{faisabilité} \quad \text{MVP} \rightarrow \text{valeur d'usage}}$
- La valeur minimale se définit par un seuil chiffré, une population et une durée, fixés avant le lancement.

  - $\boldsymbol{\text{Adoption} = \dfrac{\text{actifs}}{\text{pilotes}} \geq \text{seuil}}$
- Le coût d'un apprentissage croît avec le stade : apprendre tôt coûte des jours, apprendre tard coûte des mois.

  - $\boldsymbol{12 \text{ JH (PoC)} \ll 400 \text{ JH (après déploiement)} \approx 33 \text{ PoC}}$
- Une décision sous incertitude se chiffre en espérance, et le test préalable plafonne le pire cas.

  - $\boldsymbol{\text{Coût moyen} = \sum p_i \times \text{coût}_i}$
- Le MVP n'est pas le produit : sans refonte budgétée, l'objet jetable devient le système définitif.

  - $\boldsymbol{\text{refonte MVP Interventions} = 180 \text{ JH} = 6 \text{ mois d'un développeur}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer PoC, prototype, MVP, produit | Entonnoir de la preuve, coûts cumulés 12 → 170 JH | Ce que la méthode représente |
| Choisir quoi tester en premier | L'hypothèse la plus risquée, au stade le moins cher | Règle 1 et 2 |
| Budgéter une PoC | $\sum \text{JH} \times \text{taux}$ ; 10 à 15 JH, code jetable | Règle 2 |
| Fixer un seuil de valeur | Adoption = actifs ÷ pilotes ≥ seuil, avant lancement | Règle 3 |
| Reconnaître une fausse mesure | Métriques de vanité contre métriques d'apprentissage | Règle 4 |
| Décider construire ou tester d'abord | Coût moyen = somme de $p_i \times \text{coût}_i$, pire cas plafonné | Exercice 3 |
| Éviter le MVP définitif | Ligne de refonte dès le MVP (180 JH ici) | Règle 5, piège n° 3 |

# Ressources et liens

- [Le cycle construire–mesurer–apprendre du Lean Startup (Eric Ries)](https://www.youtube.com/results?search_query=lean+startup+eric+ries+construire+mesurer+apprendre)
- [MVP : exemples et contre-exemples de produits minimum viables](https://www.youtube.com/results?search_query=mvp+minimum+viable+product+exemples+fran%C3%A7ais)
- [PoC, prototype, MVP : les différences expliquées](https://www.youtube.com/results?search_query=proof+of+concept+vs+prototype+vs+mvp+diff%C3%A9rence)
- [Le test and learn en gestion de produit](https://www.youtube.com/results?search_query=test+and+learn+m%C3%A9thode+produit)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
