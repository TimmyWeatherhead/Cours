---
titre: Contrats et achats : partager le risque avec le prestataire
niveau: avance
classe: BAC+2
tags: [transversal, contrats, achats]
ordre: 8
resume: Forfait, régie ou forfait plafonné : le contrat décide qui paie l'imprévu, et chaque transfert de risque se paie en prime. Ce dernier maillon du fil 1 outille la négociation (clauses, jalons de paiement, avenants) et referme le fil prédictif sur la gouvernance des engagements.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK Guide (PMI) — domaine « ressources », achats** · **Vient de** : [Parties prenantes](parties-prenantes.md), [PMBOK et domaines de pratique](pmbok.md), [Estimation](../fil-4-pilotage/estimation.md) · **Sert à** : dernier maillon du fil 1 — le fil se referme ici et ouvre sur le pilotage par la valeur (fil 4)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 17 juin 2021), 2e et 3e années au BO spécial n° 4 du 26 mai 2022 · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (relations clients et fournisseurs) ; textes officiels : Code de la commande publique (2019) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025)

# Ce que la méthode représente

## Le contrat tranche la question que l'EMV a posée : qui paie l'imprévu ?

Les maillons précédents ont chiffré l'incertitude : [l'estimation](../fil-4-pilotage/estimation.md) a posé la ligne de base, le [PMBOK](pmbok.md) a séparé la réserve pour imprévus de la réserve de gestion, chaque risque identifié portant sa valeur monétaire espérée :

$$\text{EMV}_i = p_i \times \text{impact}_i$$

Tant que le risque reste interne, la chaîne a une conséquence simple : l'EMV est de l'argent du client, posé à côté du projet « au cas où ». Externaliser une partie du projet change la question : plutôt que de garder le risque et de financer sa réserve, on peut le **vendre au prestataire**. Il accepte — mais il se fait payer pour ça. Un risque transféré n'est pas un risque supprimé : il ressort dans le prix, sous forme de prime de risque.

Le cas filé de ce chapitre : l'externalisation du développement d'un module de vision industrielle, enveloppe de 300 k€ sur 9 mois, trois offres en concurrence — une régie estimée à 260 k€, un forfait à 320 k€, un forfait plafonné à 330 k€. Le prestataire est ici la partie prenante dont dépend la livraison entière : il se traite comme tel, en « gérer de près », comme l'a appris le maillon [Parties prenantes](parties-prenantes.md).

::: facile
Un projet a des risques.
Un risque peut coûter de l'argent.
On confie une partie du travail à une autre entreprise.
Le **contrat** dit qui paie si un problème arrive.
:::

## Trois façons de partager le risque

Tous les contrats de prestation se ramènent à trois réponses à la même question : entre le jour où le périmètre est signé et le jour où le module est reçu, **qui paie les imprévus** ?

- **Le forfait** : le prestataire s'engage sur un périmètre, un prix et un délai. Il porte l'estimation et les risques de réalisation ; il les a intégrés dans son prix.
- **La régie** : le client paie les jours réellement passés. Il garde la main sur le périmètre, le planning et les équipes — et il porte tous les risques, les siens et ceux du prestataire.
- **Le forfait plafonné** (T&M plafonné) : paiement au jour passé, mais avec un plafond. En dessous, le client paie ce qui est consommé ; au-dessus, le prestataire porte la dérive.

```mermaid
flowchart TB
    R["Risque de périmètre<br/>EMV chiffré au départ"] --> F["Forfait<br/>le prestataire porte tout<br/>prix fixe 320 k€"]
    R --> G["Régie<br/>le client porte tout<br/>estimé 260 k€, dérive 380"]
    R --> H["Forfait plafonné<br/>client jusqu'au plafond<br/>prestataire au-delà : 330 k€"]
```

![Dessin 1 — Barres comparatives des trois modes : en régie le client porte toute la zone d'incertitude 260–380 k€ ; en plafonné il s'arrête au plafond 330 k€ et le prestataire porte 330–380 ; en forfait le prestataire porte tout, prix fixe 320 k€](img/contrats-modes-risque.svg)

La zone dessinée est l'incertitude entre le périmètre initial (260 k€) et la dérive observée sur un projet comparable (380 k€). Les trois modes ne changent pas la taille de la zone : ils changent **qui en porte chaque centimètre** — et c'est exactement le partage que le dessin 1 montre.

> **À retenir** : un contrat ne supprime pas un risque, il le déplace — et chaque déplacement ressort dans le prix sous forme de prime de risque.

::: facile
Il existe 3 types de contrats.
Le **forfait** : un prix fixe. L'entreprise prend le risque.
La **régie** : le client paie chaque jour de travail. Le client prend le risque.
Le **forfait plafonné** : on paie les jours, avec un maximum.
:::

## Ce que le contrat ne transfère jamais

Même en forfait, certains risques restent chez le client, et il faut le savoir avant de signer. Le transfert est d'abord borné par les **pénalités** : plafonnées à 10 % du contrat, elles valent au plus 0,10 × 320 = 32 k€, alors qu'une semaine d'arrêt de la ligne de contrôle que le module doit équiper coûte 18 k€ par jour de marge perdue, soit 126 k€ par semaine. Le transfert est ensuite borné par le **délai** : aucun prestataire ne peut rendre au client les trois mois de retard de mise en service. Enfin il est borné par la **relation** : un prestataire en perte sèche livre mal, quel que soit le contrat. La conclusion de gouvernance : le contrat choisit qui porte le risque financier, il ne remplace ni la gestion du risque ni le pilotage — il les encadre.

::: facile
Certains risques restent toujours chez le client.
Les pénalités ont un maximum.
Il faut le savoir avant de signer.
:::

# Les règles et les indicateurs

## Le prix d'un forfait se décompose : la prime de risque n'est pas de la marge

La première réaction face au forfait est toujours la même : « 320 contre 260, le prestataire se goinfre de 60 k€ ». La règle existe pour prévenir ce malentendu, qui mène soit à un forfait refusé à tort, soit à un forfait arraché au rabais — donc sous-prime, donc fragile. Le prix d'un forfait honnête se décompose en quatre couches :

$$\text{prix}_{\text{forfait}} = \text{travail} + \text{gestion} + \sum_i \text{EMV}_i + \text{marge}$$

Sur le module de vision : travail 260, gestion du contrat 14, prime de risque 39, marge 7 — soit 260 + 14 + 39 + 7 = 320 k€ ✓. La prime de 39 k€ n'est pas un enrichissement : c'est l'EMV des risques que le prestataire reprend. Deux risques dominent : extension de périmètre exigée par le client (40 k€ à 60 %, EMV 0,60 × 40 = 24) et reprise du modèle de détection si la robustesse n'est pas au rendez-vous (30 k€ à 50 %, EMV 0,50 × 30 = 15), d'où 24 + 15 = 39 k€ ✓. Vérification d'ordre de grandeur : la prime représente 39 / 320 = 12,2 % du prix, valeur usuelle pour un développement à périmètre mi-stable.

Ce que cela représente. La prime de risque est de l'argent du client payé **d'avance** pour que l'EMV change de poche. Si les risques ne se réalisent pas, elle reste chez le prestataire : c'est sa récompense de porteur de risque, exactement comme une prime d'assurance non sinistrée. Comparer 320 et 260 sans cette décomposition, c'est comparer deux portefeuilles de risque différents, pas deux prix du même objet.

## La régie : le client garde la flexibilité, et reçoit la dérive

La régie existe pour un vrai motif : quand le périmètre est exploratoire, figer un forfait revient à payer très cher les changements, ou à en interdire. Mais elle a un coût mécanique que l'estimation de départ (260 k€) ne montre pas : chaque extension demande seulement une signature, jamais un nouveau marché. Sur le projet comparable mené en régie, la dérive s'est faite par extensions successives — recalibrage des caméras +18, robustesse à l'éclairage +24, variantes produit +21, intégration MES +30, reprise des tests +27, soit 18 + 24 + 21 + 30 + 27 = 120 k€ d'avenants — et le contrat est passé de 260 à 380 k€ :

$$\text{dérive} = \frac{120}{260} = 46{,}2\ \%$$

![Dessin 2 — Dérive de la régie mois par mois : consommation mensuelle de 24, 28, 36, 44, 52, 56, 56, 52 puis 32 k€, dont les avenants (18, 24, 21, 30, 27 k€) empilés en orange ; total 260 + 120 = 380 k€](img/contrats-derive-regie.svg)

Ce que cela représente. Le dessin 2 montre pourquoi la dérive de la régie est invisible mois par mois : chaque barre orange est un avenant entre 18 et 30 k€, jamais assez gros pour déclencher une alerte sur un contrat « de 260 ». Leur somme vaut 120 k€, soit 46,2 % du contrat initial — la dérive n'apparaît que dans le cumul, jamais dans la décision qui la crée.

## Le forfait plafonné : partager le risque au lieu du tout-ou-rien

Le forfait plafonné répond au cas intermédiaire, fréquent en vision industrielle : le cœur du besoin est spécifiable (précision de détection ≥ 99,2 %, critères de réception chiffrés hérités du [cycle en V](cycle-en-v.md)), mais la robustesse aux variantes produit et à l'éclairage reste inconnue. Le contrat paie les jours passés à un taux majoré de 4 % — c'est le prix du partage — mais fixe un plafond : ici 330 k€. Le coût supporté par le client vaut :

$$\text{coût client}_{\text{plafonné}} = \min(\text{jours} \times \text{taux},\ \text{plafond})$$

Ce que cela représente. Le plafond déplace la **queue** de la distribution des coûts — tout ce qui dépasse 330 k€ — vers le prestataire, qui est le mieux placé pour la maîtriser : il possède la méthodologie et les frameworks réutilisables. Le client garde la souplesse de la régie sous le plafond, le prestataire reprend le risque au-delà. Le taux majoré de 4 % paie exactement ce service, comme le montre la simulation de l'exemple travaillé : en espérance, le plafonné coûte entre la régie et le forfait — ni l'un ni l'autre ne domine, c'est le partage qui décide.

## Les clauses qui changent la vie du projet

Le prix se négocie une semaine ; les clauses se vivent neuf mois. Cinq d'entre elles décident réellement de l'issue du projet.

**Pénalités de retard.** Elles donnent au client un levier financier, mais un levier borné : au taux usuel de 1 % par semaine, plafonné à 10 % du contrat :

$$\text{pénalité} = \min(\text{taux} \times \text{semaines},\ \text{plafond}) \times \text{prix}$$

Six semaines de retard valent min(0,06 ; 0,10) × 320 = 19,2 k€ ; à partir de dix semaines le plafond s'applique et la pénalité gèle à 0,10 × 320 = 32 k€ ✓. Le levier existe, il ne compense pas une ligne arrêtée.

**Anti-requalification.** Un forfait où le client nomme les profils, impose le planning hebdomadaire et dirige les équipes au quotidien est une régie déguisée : le juge peut le requalifier, et le prestataire réclamer la régularisation des heures, des congés, des cotisations. La clause interdit explicitement ces pratiques au client comme au prestataire.

**Propriété intellectuelle.** Sans clause, le code appartient à celui qui l'a écrit : le prestataire. La clause équilibre : le prestataire garde son framework générique (il le réutilisera), le client reçoit le code du projet avec licence perpétuelle — sans elle, chaque maintenance devient une dépendance.

**Clause de sortie.** Elle fixe à l'avance les conditions de la passation : rachat du code à un prix et une formule définis, transfert de connaissances forfaitaire (ici 15 jours). Négociée à froid, elle coûte une réunion ; négociée en pleine crise de fin de projet, elle coûte une rançon.

**Critères de réception chiffrés.** La réception déclenche le paiement final : elle doit être une mesure, pas une impression. Chaque exigence du cycle en V a son test ; la réception est prononcée si 95 % des cas passent, aucun bloquant, et précision mesurée ≥ 99,2 % sur une série d'essais de 5 000 pièces.

![Dessin 3 — Les cinq clauses qui changent la vie du projet, autour du contrat de forfait 320 k€ : pénalités plafonnées à 32 k€, réception chiffrée (95 %, 99,2 % sur 5 000 pièces), propriété intellectuelle partagée, sortie forfaitaire à 15 jours, interdiction de requalification](img/contrats-clauses.svg)

Ce que cela représente. Le dessin 3 montre le contrat comme un objet à cinq ceintures : chacune protège contre un échec précis — la lenteur (pénalités), la recette interminable (réception chiffrée), la dépendance (PI), la rançon de sortie (clause de sortie), la régie déguisée (anti-requalification). Un contrat qui n'en a que deux ou trois n'est pas « plus simple » : il a enlevé des ceintures.

## Payer des livrables validés, pas des jours passés

Le tableau de bord contractuel découle d'un principe : l'argent suit la preuve. Un jalon de paiement est calculé sur le contrat, et il ne se déclenche que sur un livrable **validé** selon les critères du dessin 3 — jamais sur des jours passés :

$$\text{jalon}_k = \text{taux}_k \times \text{contrat}$$

Sur le forfait de 320 k€, la cascade est la suivante : commande 10 % (0,10 × 320 = 32), spécifications validées 15 % (48), prototype démontré 25 % (80), qualification 30 % (96), recette 15 % (48), garantie levée 5 % (16). Vérification : 32 + 48 + 80 + 96 + 48 + 16 = 320 k€ ✓. La part d'acompte à la commande (10 %) couvre le démarrage ; tout le reste attend une preuve.

![Dessin 4 — Cascade des paiements du forfait : 32 k€ à la commande, +48 aux spécifications, +80 au prototype, +96 à la qualification, +48 à la recette, +16 à la levée de garantie, en escalier jusqu'à 320 k€ ; chaque marche est un livrable validé](img/contrats-cascade-paiements.svg)

Ce que cela représente. Le dessin 4 montre l'escalier des paiements : chaque marche est un livrable validé, et la hauteur de la marche est le montant débloqué. Les 16 k€ (5 %) de la dernière marche restent bloqués pendant les 12 mois de garantie : c'est le seul levier financier qui survit à la recette, et c'est pourquoi on ne le cède jamais « pour simplifier ».

## La gouvernance du contrat : un comité, une règle d'avenant

La gouvernance du contrat reprend la mécanique des étapes de [PRINCE2](prince2.md) : un **comité mensuel** client-prestataire, avec les mêmes ordre du jour que le comité projet — avancement contre jalons, registre des risques partagé, consommation du plafond, et revue des avenants. La règle d'avenant est le cœur du dispositif, car c'est là que les budgets se percent. Deux seuils, calculés sur le contrat :

$$\text{seuil de matérialité} = 0{,}02 \times 320 = 6{,}4 \text{ k€} \qquad \text{seuil d'alerte} = 0{,}10 \times 320 = 32 \text{ k€}$$

Tout avenant au-delà de 6,4 k€ passe au comité avec son impact sur la ligne de base ; le cumul des avenants au-delà de 32 k€ déclenche une alerte au sponsor et un recalcul du budget. Le contre-exemple qui justifie la règle : douze avenants de 5 k€, chacun sous le seuil, font :

$$\text{dérive invisible} = \frac{12 \times 5}{320} = \frac{60}{320} = 18{,}75\ \%$$

Soixante k€ sortis du budget initial sans qu'aucune décision ne les ait jamais vus ensemble — 18,75 % du contrat. Le cumul des avenants est donc une ligne permanente du tableau de bord contractuel, à côté du plafond consommé et des pénalités encourues.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Forfait | Prix fixe contre périmètre figé ; prestataire porte le risque | 320 k€ pour le module de vision |
| Régie | Paiement des jours passés ; client porte le risque | Estimée 260 k€, dérive à 380 |
| Forfait plafonné (T&M plafonné) | Jours payés jusqu'à un plafond, prestataire au-delà | Plafond 330 k€, taux +4 % |
| Prime de risque | EMV des risques transférés, intégrée au prix | 24 + 15 = 39 k€ dans le forfait |
| Pénalité de retard | min(taux × semaines ; plafond) × prix | 1 %/semaine, plafond 10 % : 32 k€ |
| Requalification | Juge transforme un forfait dirigé en régie | Profils nommés + ordres quotidiens |
| Clause de sortie | Passation et rachat fixés à l'avance | 15 jours de transfert, prix du code fixé |
| Jalon de paiement | Taux × contrat, déclenché par un livrable validé | Qualification : 0,30 × 320 = 96 k€ |
| Seuil d'alerte avenants | Cumul au-delà duquel le sponsor est saisi | 10 % du contrat : 32 k€ |
| Moins-disant | Offre basse par périmètre amputé, pas par efficacité | 240 k€ = 320 − 80 k€ de non-dits |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    PP["Parties prenantes<br/>le prestataire à gérer de près"] --> CA["Contrats et achats<br/>partager le risque"]
    PMB["PMBOK<br/>ressources, risques, finances"] --> CA
    EST["Estimation<br/>EMV et réserves"] --> CA
    CA --> EVM["Fil 4 : EVM<br/>suivre le contrat en valeur"]
    CA --> PORT["Fil 4 : portefeuille<br/>consolider les engagements"]
```

**Vient des maillons précédents.** Le contrat est l'endroit où tout le fil 1 se matérialise. [L'estimation](../fil-4-pilotage/estimation.md) a fourni les EMV : le contrat les fait changer de poche, du client vers le prestataire, contre une prime. Le [PMBOK](pmbok.md) a fourni les domaines : « travail du projet » (les achats), « incertitude » (les risques transférés), « mesure » (les jalons vérifiés). [Les parties prenantes](parties-prenantes.md) ont fourni la posture : un prestataire qui porte 320 k€ du budget est en « gérer de près », avec ses intérêts propres — la clause de PI et le seuil d'alerte avenants existent pour ça. Le cycle en V, le chemin critique et PRINCE2 fournissent le contenu : les critères de réception descendent du V, les pénalités s'appliquent au chemin critique, le comité mensuel est une étape PRINCE2 appliquée au binôme client-prestataire.

**Sert à refermer le fil, et à ouvrir le suivant.** C'est le dernier maillon du fil 1 : après lui, il n'y a plus de méthode prédictive à ajouter — il y a à piloter. Le fil 4 reprend le relais : l'[EVM](../fil-4-pilotage/evm.md) mesure un contrat exactement comme un projet interne, le PV de la ligne de base devenant la cascade des jalons de paiement ; le [portefeuille de projets](../fil-4-pilotage/portefeuille.md) consolide les engagements — ce qui est promis, à qui, contre quoi — et les approches hybrides assument le choix du mode par lot : forfait sur le spécifiable, régie sur l'exploratoire. Un chef de projet qui sait lire les trois modes n'achète pas « le moins cher » : il achète la répartition de risque qui correspond à son périmètre.

# Exemple travaillé

**Le cas** : externaliser le développement d'un module de vision industrielle — détection de défauts sur ligne d'emballage, enveloppe de 300 k€, 9 mois. Trois offres : régie estimée à 260 k€, forfait à 320 k€, forfait plafonné à 330 k€ avec taux majoré de 4 %. Un projet comparable, mené en régie l'an passé, a coûté 380 k€ au lieu des 260 estimés : ses données servent d'étalon.

**Étape 1 — Décomposer le forfait.** Le prestataire détaille son prix : travail 260, gestion du contrat 14, prime de risque 39 (EMV des risques transférés : 0,60 × 40 + 0,50 × 30 = 24 + 15), marge 7. Vérification : 260 + 14 + 39 + 7 = 320 ✓. L'écart avec la régie n'est donc pas un luxe : 39 k€ paient le transfert des risques, 14 k€ paient l'encadrement contractuel.

**Étape 2 — Simuler le coût espéré des trois modes.** L'expérience des trois derniers projets comparables donne la loi du périmètre : 20 % de chances de périmètre tenu (facteur 1,00), 40 % d'extensions légères (1,10), 30 % d'extensions sensibles (1,20), 10 % de reprise (1,30). Le facteur espéré vaut 1,00 × 0,20 + 1,10 × 0,40 + 1,20 × 0,30 + 1,30 × 0,10 = 1,13.

```python run
# Coût total espéré des 3 modes — module de vision industrielle
base = 260.0        # k€ : estimation régie du périmètre initial
plafond = 330.0     # k€ : plafond du forfait plafonné (T&M)
taux = 1.04         # taux majoré du T&M plafonné (+4 %)
forfait = 320.0     # k€ : prix fixe de l'offre forfait

# facteur d'extension du périmètre, tiré des 3 derniers projets comparables
scenarios = [(1.00, 0.20), (1.10, 0.40), (1.20, 0.30), (1.30, 0.10)]
f_esp = sum(f * p for f, p in scenarios)

regie = base * f_esp
plaf = sum(min(base * taux * f, plafond) * p for f, p in scenarios)

print(f"Facteur de périmètre espéré : {f_esp:.2f}")
print(f"{'Mode':<18}{'min':>8}{'espéré':>9}{'max':>8}")
print(f"{'Régie':<18}{base:>8.1f}{regie:>9.1f}{base * 1.30:>8.1f}")
print(f"{'Forfait plafonné':<18}{base * taux:>8.1f}{plaf:>9.1f}{plafond:>8.1f}")
print(f"{'Forfait':<18}{forfait:>8.1f}{forfait:>9.1f}{forfait:>8.1f}")
```

Le script affiche : facteur espéré 1,13 ; régie 260 / 293,8 / 338 k€ ; forfait plafonné 270,4 / 303,4 / 330 k€ ; forfait 320 k€ partout. En espérance, la régie paraît la moins chère (293,8 k€) — mais c'est le client qui porte 100 % de la variabilité, sans plafond. Et l'étalon du projet précédent (380 k€) dépasse même le pire scénario modélisé (338) : la loi des scénarios sous-estime le saupoudrage des avenants, précisément ce que montre le dessin 2.

**Étape 3 — Vérifier ce que la régie a réellement coûté.** Le graphe exact trace le cumul dépensé en régie, mois par mois : 24, 52, 88, 132, 184, 240, 296, 348 puis 380 k€, contre les deux seuils du marché — l'enveloppe forfait à 320 et le plafond du T&M à 330.

![Dessin 5 — Graphe exact : cumul dépensé en régie sur 9 mois (24, 52, 88, 132, 184, 240, 296, 348, 380 k€) contre les seuils forfait 320 k€ et plafond 330 k€ ; la régie franchit 320 vers 7,5 mois et termine à 380 k€](img/contrats-graphe-cumul.svg)

**Sur le graphe.** La courbe bleue franchit la ligne forfait (320 k€) entre M7 (296) et M8 (348) : il manque 320 − 296 = 24 k€ sur un pas de 52, soit M7 + 24 / 52 ≈ 7,5 mois — cinq semaines avant la fin, on avait déjà dépensé le prix du forfait. Le plafond de 330 est franchi à M7 + (330 − 296) / 52 ≈ 7,7 mois. Le cumul final vaut 260 + 120 = 380 k€, soit 60 / 320 = 18,75 % au-dessus du forfait, et 380 − 300 = 80 k€ au-dessus de l'enveloppe du client. Chaque lecture du graphe est un calcul, pas une impression.

**Étape 4 — Choisir le mode et verrouiller le contrat.** Le périmètre a deux vitesses : le cœur de détection est spécifiable (critères du cycle en V), la robustesse est exploratoire. Ni le forfait sec (il facturerait cher chaque retour opérateur), ni la régie (l'étalon montre où elle mène) : le forfait plafonné à 330 k€, taux +4 %, espéré 303,4 k€. On y ajoute les cinq clauses du dessin 3, la cascade de paiements du dessin 4, le comité mensuel et les seuils d'avenant (6,4 et 32 k€). Vérification de cohérence : le pire cas client (330) reste sous le coût observé de la régie (380) ✓.

# Pièges classiques

> **Piège classique** : le moins-disant. Une offre à 240 k€ paraît économiser 320 − 240 = 80 k€. La matrice de conformité ligne à ligne raconte autre chose : banc d'essais automatisé absent (−35), qualification complète ramenée à un échantillonnage (−20), documentation d'exploitation absente (−15), garantie de robustesse non couverte (−10), soit 80 k€ de périmètre en moins. L'offre « complète » coûterait 240 + 80 = 320 k€ — le même prix, sans la couverture, et les manques se rachètent en cours de projet au prix fort, en régie. Détection : chiffrer chaque écart de conformité et l'ajouter à l'offre ; comparer des prix complets, jamais des prix affichés.

> **Piège n°2** : les avenants saupoudrés. Douze avenants de 5 k€ passés un à un, chacun « mineur », représentent 12 × 5 = 60 k€, soit 18,75 % du contrat initial — sortis du budget sans qu'aucun comité ne les ait vus ensemble. Le prestataire n'a pas besoin de forcer : il suffit que chacun soit sous le seuil de matérialité. Détection : une ligne « cumul des avenants » dans le tableau de bord mensuel, seuil d'alerte 10 % (32 k€ ici), franchissement = saisine du sponsor et recalcul de la ligne de base.

> **Piège n°3** : la clause de réception floue. « Le livrable sera satisfaisant selon les usages d'un bon professionnel » : personne ne peut trancher, la recette s'éternise, le dernier jalon (15 % du contrat, soit 48 k€) n'est jamais déclenché, et le prestataire, qui a fini de payer ses équipes, réduit les effectifs — le projet finit dans l'impasse contractuelle. Détection : parcourir les critères de réception et demander, pour chacun, le test qui le mesure et la série qui le valide ; une exigence sans test chiffré du cycle en V n'est pas une exigence, c'est une dispute en attente.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Décomposer le prix d'un forfait et vérifier sa prime de risque

Un prestataire propose 250 k€ en forfait pour la refonte d'un pupitre de commande. L'estimation régie du même périmètre vaut 210 k€. Le détail du forfait : gestion du contrat 12 k€, marge 9 k€. Deux risques sont transférés au prestataire : retard de composants électroniques (25 k€ à 40 %) et reprise du logiciel de supervision (30 k€ à 30 %).

1. Calculer l'EMV de chaque risque transféré, puis la prime de risque totale.
2. Recomposer le prix du forfait et vérifier sa cohérence.
3. Que faut-il négocier : le niveau de la prime, ou autre chose ?

**Solution.**

1. Les EMV valent 0,40 × 25 = 10 et 0,30 × 30 = 9 k€, d'où une prime de risque de :

$$\text{prime} = 10 + 9 = 19 \text{ k€}$$

2. Recomposition : 210 + 12 + 19 + 9 = 250 k€ ✓ — le prix proposé est exactement la somme des quatre couches, sans couche cachée. Vérification d'ordre de grandeur : la prime vaut 19 / 250 = 7,6 % du prix, plausible pour un périmètre bien spécifié.

3. Ni le niveau de la prime, ni la marge : un forfait sans prime n'existe pas, il signifie que le prestataire cache son estimation ailleurs. Ce qui se négocie, c'est la **transparence** (le détail des EMV, comme ci-dessus) et la **frontière** : quels risques restent au client (fourniture par le client, retards de validation client) et à quel plafond s'arrête la couverture du prestataire. La prime se discute en modifiant les probabilités — par exemple en fournissant le banc de test, qui fait tomber le risque logiciel — pas en rognant le total.

![Graphe — Exercice 1 : le prix forfait de 250 k€ empile travail 210, gestion 12, prime de risque 19 et marge 9 k€ ; la prime (orange) est l'EMV des risques transférés](img/contrats-exo1-graphe.svg)

**Sur le graphe.** La barre est à l'échelle : 700 px pour 250 k€, soit 2,8 px par k€ — on vérifie chaque couche : 210 × 2,8 = 588 px, 12 × 2,8 = 34, 19 × 2,8 = 53, 9 × 2,8 = 25, et 588 + 34 + 53 + 25 = 700 ✓. La couche orange (19 k€) paraît mince face au travail : c'est l'image fidèle d'un transfert de risque qui ne coûte que 19 / 250 = 7,6 % du prix — le moins cher des transferts de risque qui existe, tant que les probabilités sont honnêtes.

## Exercice 2 — Les pénalités de retard, du premier jour au plafond

Un contrat de 500 k€ prévoit des pénalités de retard de 0,5 % par semaine de retard, plafonnées à 5 % du contrat. Le livrable accuse 14 semaines de retard. Pendant l'arrêt qui en résulte, la ligne du client perd 12 k€ de marge par jour ouvré, soit 70 jours ouvrés de perte.

1. Calculer la pénalité hebdomadaire et le cumul semaine par semaine.
2. À quelle semaine le plafond est-il atteint, et quelle est la pénalité totale ?
3. Que couvre la pénalité, que ne couvre-t-elle pas, et quelle clause complète le dispositif ?

**Solution.**

1. La pénalité hebdomadaire vaut 0,5 % × 500 = 2,5 k€. Le cumul monte de 2,5 en 2,5 k€ par semaine : 2,5 ; 5,0 ; 7,5 ; … jusqu'au plafond.

2. Le plafond vaut 5 % × 500 = 25 k€, atteint après 25 / 2,5 = 10 semaines. Les semaines 11 à 14 ne rapportent rien de plus : pénalité totale = 25 k€, gelée ✓.

3. La pénalité couvre 25 / 840 = 3,0 % du préjudice (70 jours × 12 k€ = 840 k€). Elle n'est pas une assurance du client : c'est un levier de pression, borné par construction. Deux clauses complètent le dispositif : une **clause de contenu** (pénalités distinctes par livrable manquant, indépendantes du retard) et un **droit de résiliation pour cause de retard** avec reprise en régie de secours — car au-delà d'un certain délai, la question n'est plus combien le prestataire paie, mais qui finit le travail.

![Graphe — Exercice 2 : cumul des pénalités en escalier, 2,5 k€ par semaine jusqu'à 25 k€ à la semaine 10, gelé ensuite (barres grises) ; le plafond couvre 3 % des 840 k€ de préjudice](img/contrats-exo2-graphe.svg)

**Sur le graphe.** L'escalier monte de 2,5 k€ par semaine (8 px par k€ : 2,5 × 8 = 20 px de haut par marche ✓) et s'aplatit exactement à la semaine 10, où 10 × 2,5 = 25 k€ = plafond. Les quatre barres grises qui suivent ont la même hauteur : c'est le message du graphe — passé le plafond, chaque semaine de retard supplémentaire ne coûte **zéro** k€ au prestataire et 5 × 12 = 60 k€ par semaine au client. L'écart entre les deux courbes de coûts est tout l'argument des clauses de contenu et de résiliation.

## Exercice 3 — Choisir le mode contractuel d'un pupitre (exercice pivot : décision)

La refonte du pupitre de l'exercice 1 part en contrat. Estimation régie : 210 k€. Offres en concurrence : forfait 250 k€ ; forfait plafonné à 240 k€ avec taux majoré de 3 %. La loi du périmètre, tirée des derniers projets : 20 % de périmètre tenu (×1,00), 40 % d'extensions légères (×1,10), 30 % d'extensions sensibles (×1,20), 10 % de reprise d'architecture (×1,30). Le périmètre est mouvant : les retours des opérateurs pendant les essais modifieront l'ergonomie, c'est quasi certain.

1. Calculer le facteur espéré, puis le coût espéré de la régie et du plafonné.
2. Pour chaque mode, chiffrer le pire cas supporté par le client et dire qui porte le risque au-delà.
3. Quel mode retenir, et quelles clauses y ajouter ?

![Dessin — Exercice 3 : trois cartes de décision — régie (espéré 237,3 k€, pire cas 273 k€, tout chez le client), forfait (250 k€ fixe mais flexibilité facturée), plafonné à 240 k€ (espéré 234,4 k€, pire cas borné) — la carte C est retenue](img/contrats-exo3-decision.svg)

**Solution.**

1. Le facteur espéré vaut 1,00 × 0,20 + 1,10 × 0,40 + 1,20 × 0,30 + 1,30 × 0,10 = 1,13. Coût espéré de la régie : 210 × 1,13 = 237,3 k€. Coût espéré du plafonné : base majorée 210 × 1,03 = 216,3 k€, puis espérance des min(216,3 × f ; 240) — soit 216,3 ; 237,9 ; 240 ; 240 pour f = 1,00 à 1,30 :

$$E_{\text{plafonné}} = 0{,}20 \times 216{,}3 + 0{,}40 \times 237{,}9 + 0{,}30 \times 240 + 0{,}10 \times 240 = 234{,}4 \text{ k€}$$

2. Régie : pire cas client 210 × 1,30 = 273 k€, sans plafond — le client porte tout, y compris la reprise d'architecture. Forfait : 250 k€ dans tous les cas, le prestataire porte tout — mais chaque retour opérateur devient un avenant négocié en position de force. Plafonné : pire cas client 240 k€, et au-delà c'est le prestataire qui paie la dérive (216,3 × 1,30 = 281,2 k€ de travail espéré au pire cas, dont 281,2 − 240 = 41,2 k€ à sa charge).

3. **Le forfait plafonné.** L'espérance est la plus basse (234,4 contre 237,3 et 250) et, surtout, le pire cas est borné à 240 k€ contre 273 en régie — l'écart de 2,9 k€ d'espérance compte moins que la queue de distribution que le plafond tranche. Le forfait sec est exclu par la nature du périmètre : des retours opérateurs quasi certains transformés en avenants, c'est la dérive du dessin 2 avec un taux horaire plus cher. Clauses à ajouter : critères de réception chiffrés par écran du pupitre (test d'usage chronométré sur la tâche de référence), seuil d'alerte avenants à 10 %, clause de sortie (rachat du code, passation de 10 jours) et pénalités de retard à 1 %/semaine plafonnées à 10 %. Vérification de gouvernance : au pire scénario modélisé, le client paie 240 et le prestataire 41,2 k€ — chacun porte exactement le risque qu'il maîtrise le mieux ✓.

**Sur le graphe.** Les trois cartes se lisent sur deux axes à la fois : l'espérance (237,3 ; 250 ; 234,4 k€) et le pire cas client (273 ; 250 ; 240 k€). La carte C gagne sur les deux — d'un souffle sur l'espérance, de 33 k€ sur le pire cas face à la régie — et son badge vert rappelle la vraie raison : un périmètre mouvant interdit le forfait sec, et un client qui porte 273 k€ au pire cas sans plafond n'a pas acheté de la flexibilité, il a acheté tous les risques du projet.

# Ce qu'il faut retenir

- Un contrat ne supprime pas un risque : il le déplace entre client et prestataire, et le déplacement se paie.

  - $\boldsymbol{\text{EMV}_i = p_i \times \text{impact}_i}$
- Le prix d'un forfait honnête se décompose en quatre couches ; la prime de risque est l'EMV transféré, pas de la marge.

  - $\boldsymbol{\text{prix}_{\text{forfait}} = \text{travail} + \text{gestion} + \sum_i \text{EMV}_i + \text{marge}}$
- La régie donne la flexibilité au client, qui reçoit aussi toute la dérive : la surveiller dans le cumul, jamais avenant par avenant.

  - $\boldsymbol{\text{dérive} = \frac{\sum \text{avenants}}{\text{contrat initial}} = \frac{120}{260} = 46{,}2\ \%}$
- Le forfait plafonné partage le risque : le client paie les jours jusqu'au plafond, le prestataire porte la queue au-delà.

  - $\boldsymbol{\text{coût client}_{\text{plafonné}} = \min(\text{jours} \times \text{taux},\ \text{plafond})}$
- Les pénalités de retard sont un levier borné, pas une assurance du client.

  - $\boldsymbol{\text{pénalité} = \min(\text{taux} \times \text{semaines},\ \text{plafond}) \times \text{prix}}$
- L'argent suit la preuve : chaque jalon de paiement se déclenche sur un livrable validé, jamais sur des jours passés.

  - $\boldsymbol{\text{jalon}_k = \text{taux}_k \times \text{contrat}}$
- Les petits avenants se combinent en grande dérive : le cumul se pilote au tableau de bord, avec un seuil d'alerte.

  - $\boldsymbol{\text{dérive invisible} = \frac{12 \times 5}{320} = 18{,}75\ \%}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir qui paie l'imprévu | EMV transféré contre prime de risque | Ce que la méthode représente |
| Comparer trois offres | Forfait 320 / régie 260 / plafonné 330 : qui porte la zone 260–380 ? | Dessin 1 |
| Décomposer un prix forfait | Travail + gestion + Σ EMV + marge | Le prix d'un forfait |
| Anticiper la dérive d'une régie | Cumul des avenants ; 120/260 = 46,2 % | La régie |
| Partager le risque sans tout-ou-rien | T&M plafonné : min(jours × taux ; plafond) | Le forfait plafonné |
| Protéger la vie du projet | Pénalités, anti-requalification, PI, sortie, réception chiffrée | Les clauses |
| Organiser les paiements | Cascade aux livrables validés : 10/15/25/30/15/5 % | Tableau de bord contractuel |
| Éviter les avenants invisibles | Seuil 2 %, alerte 10 %, cumul au tableau de bord | Gouvernance du contrat |
| Comparer les coûts espérés | Facteur de périmètre espéré × base, min() pour le plafonné | Exemple travaillé |
| Résister au moins-disant | Matrice de conformité chiffrée : 240 + 80 = 320 | Pièges classiques |

# Ressources et liens

- [Rechercher : fixed price vs time and materials contracts](https://www.youtube.com/results?search_query=fixed+price+vs+time+and+materials+contract+project+management)
- [Rechercher : clauses de pénalité de retard dans un contrat de prestation](https://www.youtube.com/results?search_query=clause+penalite+retard+contrat+prestation+informatique)
- [Rechercher : gestion contractuelle et avenants (change control)](https://www.youtube.com/results?search_query=contract+management+change+control+avenants+projet)
- [Rechercher : exit management et passation de prestation](https://www.youtube.com/results?search_query=exit+management+passation+contrat+prestataire)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
