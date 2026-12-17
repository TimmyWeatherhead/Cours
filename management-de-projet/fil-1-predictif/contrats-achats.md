---
id: Timmy-MGT-PRE-CACH-001
titre: Contrats et achats : partager le risque avec le prestataire
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [transversal, contrats, achats]
ordre: 8
resume: Forfait, régie ou forfait plafonné : le contrat décide qui paie l'imprévu, et chaque transfert de risque se paie en prime. Ce dernier maillon du fil 1 outille la négociation (clauses, jalons de paiement, avenants) et referme le fil prédictif sur la gouvernance des engagements.
---

> **Fil rouge 1 (prédictif & gouvernance)** · **Référentiel : PMBOK Guide (PMI) — domaine « ressources », achats** · **Vient de** : [Parties prenantes](parties-prenantes.md), [PMBOK et domaines de pratique](pmbok.md), [Estimation](../fil-4-pilotage/estimation.md) · **Sert à** : dernier maillon du fil 1 — le fil se referme ici et ouvre sur le pilotage par la valeur (fil 4)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (relations clients et fournisseurs) ; textes officiels : Code de la commande publique (2019) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025)

# Ce que la méthode représente

## Le contrat tranche la question que l'EMV a posée : qui paie l'imprévu ?

Les maillons précédents ont chiffré l'incertitude. [L'estimation](../fil-4-pilotage/estimation.md) a posé la ligne de base ; le [PMBOK](pmbok.md) a séparé la réserve pour imprévus de la réserve de gestion, chaque risque identifié portant sa valeur monétaire espérée :

$$\text{EMV}_i = p_i \times I_i$$

Tant que le risque reste interne, l'EMV est de l'argent du client, mis de côté « au cas où ».

Confier une partie du projet à un prestataire change la question. Au lieu de garder le risque et de financer sa réserve, on peut le **transférer au prestataire**. Il accepte, mais il se fait payer : un risque transféré n'est pas supprimé, il ressort dans le prix sous forme de **prime de risque**.

Le cas suivi dans ce chapitre : faire développer un module de vision industrielle, avec une enveloppe de 300 k€ sur 9 mois. Trois offres sont en concurrence :

- une régie estimée à 260 k€ ;
- un forfait à 320 k€ ;
- un forfait plafonné à 330 k€.

Le prestataire est ici la partie prenante dont dépend toute la livraison : il se place en « gérer de près », comme l'a montré le maillon [Parties prenantes](parties-prenantes.md).

::: facile
Un projet a des risques.
Un risque peut coûter de l'argent.
On confie une partie du travail à une autre entreprise.
Le **contrat** dit qui paie si un problème arrive.
:::

## Trois façons de partager le risque

Tous les contrats de prestation répondent à la même question : entre la signature et la réception du module, **qui paie les imprévus** ?

- **Le forfait** : le prestataire s'engage sur un périmètre, un prix et un délai. Il porte les risques de réalisation, qu'il a intégrés à son prix.
- **La régie** : le client paie les jours réellement passés. Il garde la main sur le périmètre et le planning, et il porte tous les risques.
- **Le forfait plafonné** (une régie avec plafond) : on paie les jours passés, jusqu'à un plafond. En dessous, le client paie ce qui est consommé ; au-dessus, le prestataire porte la dérive.

```mermaid
flowchart TB
    R["Risque de périmètre<br/>EMV chiffré au départ"] --> F["Forfait<br/>le prestataire porte tout<br/>prix fixe 320 k€"]
    R --> G["Régie<br/>le client porte tout<br/>estimé 260 k€, dérive 380"]
    R --> H["Forfait plafonné<br/>client jusqu'au plafond<br/>prestataire au-delà : 330 k€"]
```

![Dessin 1 — Barres comparatives des trois modes : en régie le client porte toute la zone d'incertitude 260–380 k€ ; en plafonné il s'arrête au plafond 330 k€ et le prestataire porte 330–380 ; en forfait le prestataire porte tout, prix fixe 320 k€](img/contrats-modes-risque.svg)

**Sur le schéma.**

- **Zone d'incertitude.** De 260 k€ (périmètre initial) à 380 k€ (dérive observée sur un projet comparable).
- **Trois barres.** En régie, le client porte toute la zone ; en plafonné, il s'arrête à 330 k€ ; en forfait, le prestataire porte tout pour 320 k€.
- **Interprétation.** Les trois modes ne changent pas la taille de la zone : ils changent **qui en porte chaque euro**.

> **À retenir** : un contrat ne supprime pas un risque, il le déplace, et chaque déplacement ressort dans le prix sous forme de prime de risque.

::: facile
Il existe 3 types de contrats.
Le **forfait** : un prix fixe. L'entreprise prend le risque.
La **régie** : le client paie chaque jour de travail. Le client prend le risque.
Le **forfait plafonné** : on paie les jours, avec un maximum.
:::

## Ce que le contrat ne transfère jamais

Même en forfait, certains risques restent chez le client, et il faut le savoir avant de signer.

- **Les pénalités sont bornées.** Plafonnées à 10 % du contrat, elles valent au plus $0{,}10 \times 320 = 32$ k€. Or un arrêt de la ligne que le module doit équiper coûte 18 k€ par jour ouvré, soit 90 k€ par semaine.
- **Le délai ne se rembourse pas.** Aucun prestataire ne rend au client trois mois de retard de mise en service.
- **La relation compte.** Un prestataire qui perd de l'argent sur le contrat livre mal, quel que soit le contrat.

Le contrat choisit qui porte le risque financier. Il ne remplace ni la gestion du risque ni le pilotage : il les encadre.

::: facile
Certains risques restent toujours chez le client.
Les pénalités ont un maximum.
Il faut le savoir avant de signer.
:::

# Les règles et les indicateurs

## Le prix d'un forfait se décompose : la prime de risque n'est pas de la marge

Face au forfait, la première réaction est toujours la même : « 320 contre 260, le prestataire prend 60 k€ de trop ». Ce malentendu mène soit à refuser un forfait à tort, soit à l'arracher au rabais, donc sans prime suffisante, donc fragile.

Le prix d'un forfait honnête se décompose en quatre couches :

$$P = T + G + \sum_i \text{EMV}_i + M$$

où $T$ est le travail, $G$ la gestion du contrat et $M$ la marge.

**Ce que cela représente.**

- **Données.** Travail 260 k€, gestion 14 k€, marge 7 k€ ; deux risques transférés : extension du périmètre (40 k€ à 60 %) et reprise du modèle de détection (30 k€ à 50 %).
- **Méthode.** $\sum \text{EMV}_i = 0{,}60 \times 40 + 0{,}50 \times 30$, puis $P = 260 + 14 + \sum \text{EMV}_i + 7$.
- **Résultat.** $\sum \text{EMV}_i = 24 + 15 = 39$ k€ et $P = 320$ k€, soit une prime de $39 / 320 \approx 12{,}2\ \%$ du prix.
- **Interprétation.** La prime est payée **d'avance** pour que l'EMV change de poche. Si les risques ne surviennent pas, elle reste au prestataire, comme une prime d'assurance sans sinistre.

Comparer 320 et 260 sans cette décomposition, c'est comparer deux répartitions du risque, pas deux prix du même objet.

## La régie : le client garde la souplesse, et reçoit la dérive

La régie a une vraie raison d'être : quand le périmètre est exploratoire, figer un forfait revient à payer très cher chaque changement, ou à les interdire.

Mais elle a un coût que l'estimation de départ ne montre pas : chaque extension ne demande qu'une signature. Sur le projet comparable mené en régie, cinq avenants se sont succédé :

- recalibrage des caméras : 18 k€ ;
- robustesse à l'éclairage : 24 k€ ;
- variantes de produits : 21 k€ ;
- intégration au système de gestion de la production : 30 k€ ;
- reprise des essais : 27 k€.

**Ce que cela représente.**

- **Données.** Contrat initial 260 k€ et les cinq avenants ci-dessus.
- **Méthode.** $A = 18 + 24 + 21 + 30 + 27$, puis la dérive relative $\dfrac{A}{260}$.
- **Résultat.** $A = 120$ k€, contrat final $260 + 120 = 380$ k€, dérive $\dfrac{120}{260} \approx 46{,}2\ \%$.
- **Interprétation.** Aucun avenant, entre 18 et 30 k€, n'était assez gros pour déclencher une alerte : la dérive n'apparaît que dans le cumul.

![Dessin 2 — Dérive de la régie mois par mois : consommation mensuelle de 24, 28, 36, 44, 52, 56, 56, 52 puis 32 k€, dont les avenants (18, 24, 21, 30, 27 k€) empilés en orange ; total 260 + 120 = 380 k€](img/contrats-derive-regie.svg)

**Sur le graphe.**

- **Barres bleues.** Le travail au périmètre initial, mois par mois : 260 k€ en tout.
- **Parties orange.** Les avenants des mois 3, 5, 6, 7 et 8 : 120 k€ en tout.
- **Interprétation.** Chaque mois paraît raisonnable ; seule la somme, 380 k€, révèle la dérive.

## Le forfait plafonné : partager le risque au lieu du tout ou rien

Le forfait plafonné répond au cas intermédiaire, fréquent en vision industrielle. Le cœur du besoin est spécifiable : précision de détection d'au moins 99,2 %, critères de réception hérités du [cycle en V](cycle-en-v.md). La robustesse aux variantes de produits et à l'éclairage reste inconnue.

Le contrat paie les jours passés à un taux majoré de 4 %, prix du partage, mais fixe un plafond $L = 330$ k€. Pour un coût de travail $W$, le client paie :

$$C = \min(1{,}04 \times W,\ L)$$

Le plafond transfère au prestataire la **queue** de la distribution des coûts, tout ce qui dépasse 330 k€. Il est le mieux placé pour la maîtriser : il possède la méthode et ses outils réutilisables.

Le client garde la souplesse de la régie sous le plafond. L'exemple travaillé montre qu'en espérance, le plafonné coûte entre la régie et le forfait : aucun des deux ne domine, c'est la nature du périmètre qui décide.

## Les clauses qui changent la vie du projet

Le prix se négocie en une semaine ; les clauses se vivent pendant neuf mois. Cinq d'entre elles décident de l'issue du projet (dessin 3).

**Pénalités de retard.** Elles donnent au client un levier financier, mais borné. Avec un taux $r$ par semaine, un plafond $q$ et un prix $P$, la pénalité après $s$ semaines de retard vaut :

$$\text{pénalité} = \min(r \times s,\ q) \times P$$

**Ce que cela représente.**

- **Données.** $r = 1\ \%$ par semaine, $q = 10\ \%$, $P = 320$ k€.
- **Méthode.** $\text{pénalité} = \min(r \times n\,;\,q) \times P$, avec $n$ le nombre de semaines de retard.
- **Résultat.** $\min(0{,}06\,;\,0{,}10) \times 320 = 19{,}2$ k€ pour 6 semaines ; dès 10 semaines, $0{,}10 \times 320 = 32$ k€.
- **Interprétation.** Le levier existe, mais il ne compense jamais une ligne arrêtée.

**Interdiction de la régie déguisée.** Un forfait où le client choisit les personnes, impose le planning de chaque semaine et dirige les équipes au quotidien est une régie déguisée.

Le juge peut y voir un prêt de main-d'œuvre illicite ou un délit de marchandage (Code du travail, articles L8241-1 et L8231-1). La clause interdit ces pratiques, au client comme au prestataire.

**Propriété intellectuelle.** Sans clause, les droits sur le code restent au prestataire. La clause partage : le prestataire garde ses outils génériques, qu'il réutilisera ; le client reçoit le code du projet avec une licence perpétuelle. Sans elle, chaque maintenance devient une dépendance.

**Clause de sortie.** Elle fixe à l'avance les conditions de la passation : rachat du code à un prix défini, transfert de connaissances forfaitaire (ici 15 jours). Négociée à froid, elle coûte une réunion ; en pleine crise, une rançon.

**Critères de réception chiffrés.** La réception déclenche le paiement final : elle doit être une mesure, pas une impression. Chaque exigence du cycle en V a son essai, et la réception est prononcée si :

- 95 % des cas d'essai passent ;
- aucun défaut bloquant ne subsiste ;
- la précision mesurée atteint 99,2 % sur une série de 5 000 pièces.

![Dessin 3 — Les cinq clauses qui changent la vie du projet, autour du contrat de forfait 320 k€ : pénalités plafonnées à 32 k€, réception chiffrée (95 %, 99,2 % sur 5 000 pièces), propriété intellectuelle partagée, sortie forfaitaire à 15 jours, interdiction de requalification](img/contrats-clauses.svg)

**Sur le schéma.**

- **Cinq protections.** Contre la lenteur (pénalités), la réception sans fin (critères chiffrés), la dépendance (propriété intellectuelle), la rançon de sortie (clause de sortie) et la régie déguisée.
- **Interprétation.** Un contrat qui n'en a que deux ou trois n'est pas plus simple : il a retiré des protections.

## Payer des livrables validés, pas des jours passés

Le tableau de bord du contrat découle d'un principe : l'argent suit la preuve. Le jalon $k$ vaut une part $t_k$ du contrat, et il ne se déclenche que sur un livrable **validé** :

$$J_k = t_k \times P$$

**Ce que cela représente.**

- **Données.** Forfait de 320 k€ ; parts de 10 % à la commande, 15 % aux spécifications validées, 25 % au prototype, 30 % à la qualification, 15 % à la réception, 5 % à la fin de la garantie.
- **Méthode.** $J_k = t_k \times 320$, par exemple $J_{\text{qualification}} = 0{,}30 \times 320$.
- **Résultat.** $32 + 48 + 80 + 96 + 48 + 16 = 320$ k€.
- **Interprétation.** Seul l'acompte de 10 % ne demande pas de preuve ; tout le reste attend un livrable validé.

![Dessin 4 — Cascade des paiements du forfait : 32 k€ à la commande, +48 aux spécifications, +80 au prototype, +96 à la qualification, +48 à la recette, +16 à la levée de garantie, en escalier jusqu'à 320 k€ ; chaque marche est un livrable validé](img/contrats-cascade-paiements.svg)

**Sur le graphe.**

- **Marches.** Chaque marche est un livrable validé, sa hauteur le montant débloqué.
- **Dernière marche.** Les 16 k€ (5 %) restent bloqués pendant les 12 mois de garantie.
- **Interprétation.** C'est le seul levier financier qui survit à la réception : on ne le cède jamais « pour simplifier ».

## La gouvernance du contrat : un comité, une règle d'avenant

La gouvernance du contrat reprend la mécanique des étapes de [PRINCE2](prince2.md) : un **comité mensuel** client-prestataire suit l'avancement par rapport aux jalons, le registre des risques partagé, la consommation du plafond et les avenants.

La règle d'avenant est le cœur du dispositif, car c'est là que les budgets fuient. Deux seuils se calculent sur le contrat :

$$S_m = 0{,}02 \times 320 = 6{,}4\ \text{k€} \qquad S_a = 0{,}10 \times 320 = 32\ \text{k€}$$

Tout avenant de plus de 6,4 k€ (seuil de matérialité $S_m$) passe au comité avec son effet sur la ligne de base. Quand le cumul des avenants dépasse 32 k€ (seuil d'alerte $S_a$), le sponsor est saisi et le budget recalculé.

**Ce que cela représente.**

- **Données.** Douze avenants de 5 k€ chacun, tous sous le seuil de 6,4 k€.
- **Méthode.** $\text{dérive} = \dfrac{12 \times 5}{320}$, le cumul des avenants rapporté au contrat.
- **Résultat.** $60$ k€, soit $\dfrac{60}{320} = 18{,}75\ \%$ du contrat.
- **Interprétation.** Aucune décision n'a jamais vu ces 60 k€ ensemble : le cumul des avenants est une ligne permanente du tableau de bord.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Forfait | Prix fixe contre périmètre figé ; le prestataire porte le risque | 320 k€ pour le module de vision |
| Régie | Paiement des jours passés ; le client porte le risque | Estimée à 260 k€, finie à 380 k€ |
| Forfait plafonné | Jours payés jusqu'à un plafond, prestataire au-delà | Plafond 330 k€, taux +4 % |
| Prime de risque | EMV des risques transférés, intégrée au prix | $24 + 15 = 39$ k€ dans le forfait |
| Pénalité de retard | $\min(r \times s\,;\,q) \times P$ | 1 % par semaine, plafond 10 % : 32 k€ |
| Régie déguisée | Forfait où le client dirige les personnes | Prêt de main-d'œuvre illicite |
| Clause de sortie | Passation et rachat fixés à l'avance | 15 jours de transfert, prix du code fixé |
| Jalon de paiement | Part du contrat, versée sur livrable validé | Qualification : $0{,}30 \times 320 = 96$ k€ |
| Seuil d'alerte des avenants | Cumul au-delà duquel le sponsor est saisi | 10 % du contrat : 32 k€ |
| Moins-disant | Offre basse par périmètre amputé, pas par efficacité | 240 k€ = 320 − 80 k€ de manques |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    PP["Parties prenantes<br/>le prestataire à gérer de près"] --> CA["Contrats et achats<br/>partager le risque"]
    PMB["PMBOK<br/>ressources, risques, finances"] --> CA
    EST["Estimation<br/>EMV et réserves"] --> CA
    CA --> EVM["Fil 4 : EVM<br/>suivre le contrat en valeur"]
    CA --> PORT["Fil 4 : portefeuille<br/>consolider les engagements"]
```

**Vient des maillons précédents.** Tout le fil 1 se retrouve dans le contrat :

- [l'estimation](../fil-4-pilotage/estimation.md) a fourni les EMV, que le contrat fait changer de poche contre une prime ;
- le [PMBOK](pmbok.md) a fourni les domaines « ressources » (les achats), « risques » (les risques transférés) et « finances » (les jalons payés) ;
- [les parties prenantes](parties-prenantes.md) ont fourni la posture : un prestataire qui porte 320 k€ du budget se gère de près ;
- le cycle en V, le chemin critique et PRINCE2 fournissent le contenu : critères de réception, pénalités sur le chemin critique, comité mensuel.

**Sert à refermer le fil et à ouvrir le suivant.** C'est le dernier maillon du fil 1 : il n'y a plus de méthode prédictive à ajouter, il y a à piloter.

Le fil 4 prend le relais. L'[EVM](../fil-4-pilotage/evm.md) suit un contrat comme un projet interne, la cascade des jalons de paiement servant de valeur prévue. Le [portefeuille de projets](../fil-4-pilotage/portefeuille.md) consolide les engagements. Les approches hybrides choisissent le mode lot par lot : forfait pour le spécifiable, régie pour l'exploratoire.

# Exemple travaillé

**Le cas** : faire développer un module de vision industrielle, qui détecte les défauts sur une ligne d'emballage. Enveloppe 300 k€, 9 mois.

Trois offres : régie estimée à 260 k€, forfait à 320 k€, forfait plafonné à 330 k€ avec un taux majoré de 4 %. Un projet comparable, mené en régie l'an passé, a coûté 380 k€ au lieu de 260 : il sert de référence.

**Étape 1 — Décomposer le forfait.** Le prestataire détaille son prix : travail 260, gestion 14, prime de risque 39, marge 7, soit 320 k€. L'écart avec la régie n'est pas un luxe : 39 k€ paient le transfert des risques, 14 k€ l'encadrement du contrat.

**Étape 2 — Calculer le coût espéré des trois modes.** Les trois derniers projets comparables donnent la loi du facteur de périmètre $f$ :

- 20 % de chances que le périmètre tienne ($f = 1{,}00$) ;
- 40 % d'extensions légères ($f = 1{,}10$) ;
- 30 % d'extensions sensibles ($f = 1{,}20$) ;
- 10 % de reprise ($f = 1{,}30$).

:::: calcul Le facteur de périmètre espéré

- [3] L'espérance pondère chaque facteur par sa probabilité :

  $$E(f) = \sum_j p_j\, f_j$$

- [4] On calcule les quatre produits : $0{,}20 \times 1{,}00 = 0{,}20$ ; $0{,}40 \times 1{,}10 = 0{,}44$ ; $0{,}30 \times 1{,}20 = 0{,}36$ ; $0{,}10 \times 1{,}30 = 0{,}13$.

- [3] On les additionne : $0{,}20 + 0{,}44 + 0{,}36 + 0{,}13$.

- [1] Résultat :

  $$E(f) = 1{,}13$$

::::

```python run
# Coût total espéré des 3 modes — module de vision industrielle
base, ceiling, uplift, fixed_price = 260.0, 330.0, 1.04, 320.0   # k€
scenarios = [(1.00, 0.20), (1.10, 0.40), (1.20, 0.30), (1.30, 0.10)]   # (facteur, probabilité)

expected_factor = sum(f * p for f, p in scenarios)
time_and_materials = base * expected_factor
capped = sum(min(base * uplift * f, ceiling) * p for f, p in scenarios)

print(f"facteur de périmètre espéré : {expected_factor:.2f}")
print(f"régie            : min {base:.1f}, espéré {time_and_materials:.1f}, max {base * 1.30:.1f} k€")
print(f"forfait plafonné : min {base * uplift:.1f}, espéré {capped:.1f}, max {ceiling:.1f} k€")
print(f"forfait          : {fixed_price:.1f} k€ dans tous les cas")
```

En espérance, la régie paraît la moins chère (293,8 k€), mais le client y porte toute la variabilité, sans plafond. Le forfait plafonné vaut 303,4 k€ en espérance, et au plus 330 k€.

Surtout, la référence de l'an passé (380 k€) dépasse le pire scénario du modèle (338 k€) : la loi des scénarios sous-estime l'accumulation des petits avenants.

**Étape 3 — Vérifier ce que la régie a réellement coûté.** Le cumul dépensé en régie, mois par mois, vaut 24, 52, 88, 132, 184, 240, 296, 348 puis 380 k€ (dessin 5).

![Dessin 5 — Graphe exact : cumul dépensé en régie sur 9 mois (24, 52, 88, 132, 184, 240, 296, 348, 380 k€) contre les seuils forfait 320 k€ et plafond 330 k€ ; la régie franchit 320 vers 7,5 mois et termine à 380 k€](img/contrats-graphe-cumul.svg)

**Sur le graphe.**

- **Ligne du forfait (320 k€).** Entre les mois 7 (296) et 8 (348), il manque 24 k€ sur un pas de 52 : $7 + 24 / 52 \approx 7{,}5$ mois.
- **Ligne du plafond (330 k€).** Franchie à $7 + (330 - 296) / 52 \approx 7{,}7$ mois.
- **Point final.** $260 + 120 = 380$ k€, soit 80 k€ au-dessus de l'enveloppe du client.
- **Interprétation.** Six semaines avant la fin, la régie avait déjà coûté le prix du forfait.

**Étape 4 — Choisir le mode et verrouiller le contrat.** Le périmètre a deux vitesses : le cœur de la détection est spécifiable, la robustesse est exploratoire.

Le forfait sec facturerait cher chaque retour des opérateurs ; la régie mène à la dérive de la référence. On retient le **forfait plafonné** à 330 k€, espéré à 303,4 k€, et l'on y ajoute :

- les cinq clauses du dessin 3 ;
- la cascade de paiements du dessin 4 ;
- le comité mensuel et les seuils d'avenant de 6,4 et 32 k€.

Au pire, le client paie 330 k€, bien moins que les 380 k€ de la régie de référence.

# Pièges classiques

> **Piège classique** : le moins-disant. Une offre à 240 k€ paraît économiser $320 - 240 = 80$ k€.
>
> La comparaison ligne à ligne avec le cahier des charges dit autre chose : banc d'essais automatisé absent (35 k€), qualification réduite à un échantillon (20 k€), documentation d'exploitation absente (15 k€), garantie de robustesse non couverte (10 k€).
>
> Soit 80 k€ de périmètre en moins : l'offre complète coûterait 320 k€, et les manques se rachètent ensuite au prix fort, en régie.
>
> Détection : chiffrer chaque écart au cahier des charges et l'ajouter à l'offre ; comparer des prix complets, jamais des prix affichés.

> **Piège n°2** : les avenants saupoudrés. Douze avenants de 5 k€, chacun « mineur », font $12 \times 5 = 60$ k€, soit 18,75 % du contrat, sans qu'aucun comité ne les ait vus ensemble.
>
> Le prestataire n'a pas besoin de forcer : il suffit que chacun reste sous le seuil de matérialité.
>
> Détection : une ligne « cumul des avenants » au tableau de bord mensuel, avec un seuil d'alerte à 10 % (32 k€ ici).

> **Piège n°3** : la clause de réception floue. « Le livrable sera satisfaisant selon les usages d'un bon professionnel » : personne ne peut trancher, la réception s'éternise, et le dernier jalon (15 %, soit 48 k€) n'est jamais déclenché.
>
> Le prestataire, qui a fini de payer ses équipes, réduit les effectifs : le projet finit dans une impasse contractuelle.
>
> Détection : pour chaque critère de réception, demander l'essai qui le mesure et la série qui le valide.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Échelonner les paiements d'un forfait

**Difficulté : 1/5**

Un forfait de 200 k€ pour un banc de test suit la cascade du cours : 10 % à la commande, 15 % aux spécifications validées, 25 % au prototype, 30 % à la qualification, 15 % à la réception et 5 % à la fin de la garantie.

1. Calculer le montant de chaque jalon.
2. Combien le client a-t-il payé une fois la qualification validée ? Quelle part du contrat cela représente-t-il ?
3. Quel montant reste bloqué pendant la garantie ?

**Solution.**

1. **Jalons.** $0{,}10 \times 200 = 20$ ; $0{,}15 \times 200 = 30$ ; $0{,}25 \times 200 = 50$ ; $0{,}30 \times 200 = 60$ ; $0{,}15 \times 200 = 30$ ; $0{,}05 \times 200 = 10$ k€.

2. **Après la qualification.** $20 + 30 + 50 + 60 = 160$ k€, soit 80 % du contrat.

3. **Garantie.** 10 k€ restent bloqués jusqu'à la fin de la garantie.

::: demonstration

**Données.** Prix $P = 200$ k€ ; parts $t = (0{,}10\,;\,0{,}15\,;\,0{,}25\,;\,0{,}30\,;\,0{,}15\,;\,0{,}05)$.

**On cherche.** Les montants $J_k = t_k \times P$, le cumul après la qualification et le dernier jalon.

**Raisonnement.** Démonstration directe : on applique $J_k = t_k \times P$ à chaque jalon, puis on additionne les quatre premiers.

Le jalon de qualification, par exemple, vaut :

$$J_4 = 0{,}30 \times 200 = 60$$

Le cumul des quatre premiers jalons vaut :

$$20 + 30 + 50 + 60 = 160 = 0{,}80 \times 200$$

**Conclusion.** Après la qualification, 160 k€ sont payés, soit 80 % du contrat ; 10 k€ restent bloqués pendant la garantie.

:::

```python run
PRICE = 200   # k€
SHARES = {"commande": 0.10, "spécifications": 0.15, "prototype": 0.25,
          "qualification": 0.30, "réception": 0.15, "garantie": 0.05}

paid = 0
for milestone, share in SHARES.items():
    amount = share * PRICE
    paid += amount
    print(f"{milestone} : {amount:.0f} k€, cumul {paid:.0f} k€")
    if milestone == "qualification":
        after_qualification = paid
print(f"après la qualification : {after_qualification:.0f} k€, soit {100 * after_qualification / PRICE:.0f} %")
```

![Exercice 1, escalier exact des paiements cumulés du forfait de 200 k€ : 20 k€ à la commande, 50 aux spécifications, 100 au prototype, 160 à la qualification (80 %), 190 à la réception et 200 à la fin de la garantie ; les 10 k€ de la dernière marche restent bloqués pendant la garantie](img/contrats-cascade-banc.svg)

**Sur le graphe.**

- **Marches.** Chacune correspond à un livrable validé : la plus haute, 60 k€, est celle de la qualification.
- **Après la qualification.** Le cumul atteint 160 k€, soit 80 % du prix.
- **Interprétation.** Le client garde 40 k€ de levier pour la réception et la garantie : c'est ce qui rend ces deux jalons crédibles.

## Exercice 2 — Décomposer le prix d'un forfait et vérifier sa prime de risque

**Difficulté : 2/5**

Un prestataire propose un forfait de 250 k€ pour la refonte d'un pupitre de commande. Le même périmètre est estimé à 210 k€ en régie. Le forfait comprend 12 k€ de gestion et 9 k€ de marge. Deux risques sont transférés au prestataire :

- retard des composants électroniques : 25 k€ à 40 % ;
- reprise du logiciel de supervision : 30 k€ à 30 %.

1. Calculer l'EMV de chaque risque, puis la prime de risque.
2. Recomposer le prix du forfait et vérifier sa cohérence.
3. Que faut-il négocier : le niveau de la prime, ou autre chose ?

**Solution.**

1. Les EMV valent 10 et 9 k€ ; la prime de risque vaut 19 k€.

2. $210 + 12 + 19 + 9 = 250$ k€ : le prix proposé est exactement la somme des quatre couches. La prime représente 7,6 % du prix, ce qui est plausible pour un périmètre bien spécifié.

3. Ni la prime ni la marge : un forfait sans prime n'existe pas, il cache son estimation ailleurs. On négocie la **transparence** (le détail des EMV) et la **frontière** : quels risques restent au client, et jusqu'où va la couverture du prestataire.

On fait baisser la prime en changeant les probabilités, par exemple en fournissant le banc d'essais, qui réduit le risque logiciel, pas en rognant le total.

::: demonstration

**Données.** $T = 210$, $G = 12$, $M = 9$ (k€) ; risques $(p, I) = (0{,}40\,;\,25)$ et $(0{,}30\,;\,30)$ ; prix proposé 250 k€.

**On cherche.** La prime $\sum \text{EMV}_i$ et la vérification $P = T + G + \sum \text{EMV}_i + M$.

**Raisonnement.** Démonstration directe : on calcule les EMV, puis on recompose le prix.

L'EMV du retard des composants vaut :

$$0{,}40 \times 25 = 10$$

L'EMV de la reprise du logiciel vaut :

$$0{,}30 \times 30 = 9$$

La prime de risque est leur somme :

$$10 + 9 = 19$$

On recompose le prix :

$$210 + 12 + 19 + 9 = 250$$

La part de la prime dans le prix vaut :

$$\frac{19}{250} = 0{,}076$$

**Conclusion.** La prime vaut 19 k€, soit 7,6 % du prix, et la somme des quatre couches retrouve exactement les 250 k€ proposés.

:::

```python run
work, management, margin, offer = 210, 12, 9, 250
risks = [(0.40, 25), (0.30, 30)]
premium = sum(p * impact for p, impact in risks)
print(f"EMV : {[round(p * impact) for p, impact in risks]} ; prime = {premium:.0f} k€")
print(f"recomposition : {work + management + premium + margin:.0f} k€ pour une offre de {offer} k€")
print(f"part de la prime : {premium / offer:.1%}")
```

![Graphe — Exercice 2 : le prix forfait de 250 k€ empile travail 210, gestion 12, prime de risque 19 et marge 9 k€ ; la prime (orange) est l'EMV des risques transférés](img/contrats-exo1-graphe.svg)

**Sur le graphe.**

- **Barre empilée.** Travail 210, gestion 12, prime 19 et marge 9 k€, à l'échelle, jusqu'à 250 k€.
- **Couche orange.** La prime paraît mince face au travail : 7,6 % du prix.
- **Interprétation.** Tant que les probabilités sont honnêtes, transférer ces risques coûte peu.

## Exercice 3 — Les pénalités de retard, du premier jour au plafond

**Difficulté : 3/5**

Un contrat de 500 k€ prévoit des pénalités de 0,5 % par semaine de retard, plafonnées à 5 % du contrat. Le livrable arrive avec 14 semaines de retard. Pendant l'arrêt qui en résulte, la ligne du client perd 12 k€ de marge par jour ouvré, sur 70 jours ouvrés.

1. Calculer la pénalité hebdomadaire et le cumul semaine après semaine.
2. À quelle semaine le plafond est-il atteint, et quelle est la pénalité totale ?
3. Que couvre la pénalité, que ne couvre-t-elle pas, et quelles clauses complètent le dispositif ?

**Solution.**

1. La pénalité vaut 2,5 k€ par semaine ; le cumul monte de 2,5 en 2,5 k€ : 2,5 ; 5 ; 7,5…

2. Le plafond de 25 k€ est atteint à la semaine 10. Les semaines 11 à 14 n'ajoutent rien : la pénalité totale vaut 25 k€.

3. Le préjudice vaut 840 k€ : la pénalité n'en couvre que 3 %. Ce n'est pas une assurance, c'est un levier de pression, borné par construction.

Deux clauses complètent le dispositif : des **pénalités par livrable manquant**, indépendantes du retard, et un **droit de résiliation pour retard**, avec reprise du travail par un autre prestataire. Au-delà d'un certain délai, la question n'est plus combien le prestataire paie, mais qui finit le travail.

::: demonstration

**Données.** $P = 500$ k€, $r = 0{,}005$ par semaine, $q = 0{,}05$, $s = 14$ semaines ; préjudice : 70 jours à 12 k€.

**On cherche.** La pénalité totale, la semaine où le plafond est atteint, et la part du préjudice couverte.

**Raisonnement.** Démonstration directe : on applique la formule de la pénalité plafonnée.

La pénalité hebdomadaire vaut :

$$r \times P = 0{,}005 \times 500 = 2{,}5$$

Le plafond vaut :

$$q \times P = 0{,}05 \times 500 = 25$$

Il est atteint au bout de :

$$\frac{25}{2{,}5} = 10 \text{ semaines}$$

Pour 14 semaines, la formule donne donc :

$$\min(0{,}005 \times 14\,;\,0{,}05) \times 500 = 0{,}05 \times 500 = 25$$

Le préjudice du client vaut :

$$70 \times 12 = 840$$

La part couverte est :

$$\frac{25}{840} \approx 0{,}030$$

**Conclusion.** La pénalité atteint son plafond de 25 k€ à la semaine 10 et n'augmente plus ; elle ne couvre que 3 % des 840 k€ de préjudice.

:::

```python run
price, weekly_rate, cap_rate, weeks = 500, 0.005, 0.05, 14
damage = 70 * 12
cumulative = [min(weekly_rate * s, cap_rate) * price for s in range(1, weeks + 1)]
print("cumul par semaine :", ", ".join(f"{c:g}" for c in cumulative))
print(f"plafond atteint à la semaine {cap_rate / weekly_rate:.0f}")
print(f"pénalité totale : {cumulative[-1]:g} k€ pour {damage} k€ de préjudice ({cumulative[-1] / damage:.1%})")
```

![Graphe — Exercice 3 : cumul des pénalités en escalier, 2,5 k€ par semaine jusqu'à 25 k€ à la semaine 10, gelé ensuite (barres grises) ; le plafond couvre 3 % des 840 k€ de préjudice](img/contrats-exo2-graphe.svg)

**Sur le graphe.**

- **Escalier.** Il monte de 2,5 k€ par semaine et s'aplatit à la semaine 10, où $10 \times 2{,}5 = 25$ k€.
- **Barres grises.** Les semaines 11 à 14 ont la même hauteur : elles ne coûtent rien de plus au prestataire.
- **Interprétation.** Ces mêmes semaines coûtent $5 \times 12 = 60$ k€ chacune au client : c'est tout l'argument des clauses complémentaires.

## Exercice 4 — Les petits avenants qui s'additionnent

**Difficulté : 3/5**

Un contrat de 450 k€ applique la règle d'avenant du cours : tout avenant de plus de 2 % du contrat passe au comité, et le sponsor est saisi quand le cumul des avenants dépasse 10 % du contrat. Au fil des mois, sept avenants sont signés : 6, 8, 12, 7, 5, 4 et 6 k€.

1. Calculer les deux seuils. Quels avenants passent au comité ?
2. Calculer le cumul après chaque avenant. Lequel déclenche l'alerte du sponsor ?
3. Quelle part du cumul final le comité a-t-il examinée ?

**Solution.**

1. **Seuils.** Matérialité $0{,}02 \times 450 = 9$ k€ ; alerte $0{,}10 \times 450 = 45$ k€. Seul l'avenant de 12 k€ dépasse 9 k€ : il est le seul à passer au comité.

2. **Cumul.** 6 ; 14 ; 26 ; 33 ; 38 ; 42 ; 48 k€. Le septième avenant porte le cumul de 42 à 48 k€, au-delà de 45 : c'est lui qui déclenche l'alerte.

3. **Part examinée.** $12 / 48 = 25\ \%$ : les trois quarts de la dérive sont passés sans examen.

::: demonstration

**Données.** Contrat 450 k€ ; seuils 2 % et 10 % ; avenants $a = (6\,;\,8\,;\,12\,;\,7\,;\,5\,;\,4\,;\,6)$ k€.

**On cherche.** Les seuils $S_m$ et $S_a$, le premier rang $k$ tel que $a_1 + \dots + a_k > S_a$, et la part examinée.

**Raisonnement.** Démonstration directe : on calcule les seuils, on compare chaque avenant à $S_m$, puis on suit le cumul jusqu'à ce qu'il dépasse $S_a$.

Les deux seuils valent :

$$S_m = 0{,}02 \times 450 = 9 \qquad S_a = 0{,}10 \times 450 = 45$$

Après six avenants, le cumul reste sous l'alerte ; le septième la franchit :

$$6 + 8 + 12 + 7 + 5 + 4 = 42 \leq 45 \qquad 42 + 6 = 48 > 45$$

La part du cumul examinée par le comité vaut :

$$\frac{12}{48} = 0{,}25$$

**Conclusion.** Un seul avenant, 12 k€, passe au comité ; le septième porte le cumul à 48 k€ et déclenche l'alerte ; le comité n'a vu que 25 % de la dérive.

:::

```python run
CONTRACT = 450                 # k€
MATERIALITY, ALERT = 0.02, 0.10
AMENDMENTS = [6, 8, 12, 7, 5, 4, 6]   # k€

materiality = MATERIALITY * CONTRACT
alert = ALERT * CONTRACT
print(f"seuils : {materiality:.0f} k€ (comité) et {alert:.0f} k€ (sponsor)")
reviewed, total, alerted = 0, 0, None
for rank, amount in enumerate(AMENDMENTS, start=1):
    total += amount
    if amount > materiality:
        reviewed += amount
    if alerted is None and total > alert:
        alerted = rank
    print(f"avenant {rank} : {amount} k€, cumul {total} k€")
print(f"alerte déclenchée par l'avenant {alerted}")
print(f"part examinée par le comité : {100 * reviewed / total:.0f} %")
```

![Exercice 4, escalier exact du cumul des sept avenants du contrat de 450 k€ : 6, 14, 26, 33, 38, 42 puis 48 k€ ; seul l'avenant de 12 k€ dépasse le seuil de comité de 9 k€ ; le septième fait passer le cumul au-delà du seuil d'alerte de 45 k€ en tirets rouges](img/contrats-cumul-avenants.svg)

**Sur le graphe.**

- **Escalier.** Chaque marche est un avenant ; une seule, en orange, est assez haute pour passer au comité.
- **Ligne rouge.** Le cumul franchit 45 k€ au septième avenant, pour un montant de 6 k€.
- **Interprétation.** Le seuil de matérialité regarde chaque avenant ; seul le seuil d'alerte regarde la somme. Les deux sont nécessaires.

## Exercice 5 — Négocier le plafond d'un forfait plafonné

**Difficulté : 4/5**

Une cellule de soudage robotisée est estimée à 300 k€ au périmètre initial. Le facteur de périmètre $f$ suit la loi : 0,9 avec la probabilité 0,2 ; 1,0 avec 0,4 ; 1,2 avec 0,3 ; 1,5 avec 0,1. En régie, le client paie $300\,f$.

Le prestataire propose un forfait plafonné : jours payés au taux majoré de 5 %, plafond $L = 340$ k€. Le client paie donc $\min(1{,}05 \times 300\,f,\ L)$.

1. Calculer le coût espéré de la régie.
2. Calculer ce que paie le client dans chaque scénario du forfait plafonné, puis son coût espéré, et la dérive espérée que le prestataire absorbe.
3. Le prestataire demande un plafond plus haut. Jusqu'à quel plafond le forfait plafonné reste-t-il, en espérance, moins cher que la régie ?

**Solution.**

1. **Régie.** L'espérance du facteur vaut $0{,}2 \times 0{,}9 + 0{,}4 \times 1{,}0 + 0{,}3 \times 1{,}2 + 0{,}1 \times 1{,}5 = 1{,}09$ : la régie coûte en moyenne $300 \times 1{,}09 = 327$ k€.

2. **Plafonné.** Coûts majorés : 283,5 ; 315 ; 378 et 472,5 k€. Le client paie 283,5, 315, puis 340 dans les deux derniers cas. Espérance : $56{,}7 + 126 + 102 + 34 = 318{,}7$ k€. Le prestataire absorbe 38 k€ dans le troisième cas et 132,5 k€ dans le quatrième, soit $0{,}3 \times 38 + 0{,}1 \times 132{,}5 = 24{,}65$ k€ en moyenne.

3. **Plafond limite.** Pour $L$ entre 315 et 378 k€, le coût espéré vaut $182{,}7 + 0{,}4\,L$. Il reste sous 327 k€ tant que $L < 360{,}75$ k€ : au-delà, le client paierait plus cher qu'en régie.

::: demonstration

**Données.** Base 300 k€ ; loi de $f$ : (0,9 ; 0,2), (1,0 ; 0,4), (1,2 ; 0,3), (1,5 ; 0,1) ; taux majoré 1,05 ; plafond 340 k€.

**On cherche.** Le coût espéré de la régie, celui du plafonné, la part absorbée par le prestataire, et le plafond $L$ qui égalise les deux coûts espérés.

**Raisonnement.** Démonstration directe : on calcule l'espérance de chaque coût, scénario par scénario, en appliquant le plafond ; pour le plafond limite, on écrit l'égalité des espérances et l'on résout une équation du premier degré.

L'espérance du facteur et le coût espéré de la régie valent :

$$0{,}18 + 0{,}40 + 0{,}36 + 0{,}15 = 1{,}09 \qquad 300 \times 1{,}09 = 327$$

Avec le plafond de 340 k€, les deux derniers scénarios sont plafonnés :

$$0{,}2 \times 283{,}5 + 0{,}4 \times 315 + (0{,}3 + 0{,}1) \times 340 = 318{,}7$$

La part que le prestataire absorbe, en moyenne, vaut :

$$0{,}3 \times (378 - 340) + 0{,}1 \times (472{,}5 - 340) = 11{,}4 + 13{,}25 = 24{,}65$$

Pour un plafond $L$ compris entre 315 et 378 k€, on écrit l'égalité avec la régie :

$$56{,}7 + 126 + 0{,}4\,L = 327$$

On retranche 182,7 aux deux membres, puis on divise par 0,4 :

$$L = \frac{144{,}3}{0{,}4} = 360{,}75$$

**Conclusion.** La régie coûte en moyenne 327 k€, le plafonné à 340 k€ coûte 318,7 k€ et fait absorber 24,65 k€ au prestataire ; le plafonné reste moins cher en espérance tant que le plafond est sous 360,75 k€.

:::

```python run
BASE = 300                     # k€
SCENARIOS = [(0.9, 0.2), (1.0, 0.4), (1.2, 0.3), (1.5, 0.1)]   # (facteur, probabilité)
MARKUP = 1.05
CEILING = 340                  # k€


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


regie = sum(p * BASE * f for f, p in SCENARIOS)
capped = sum(p * min(MARKUP * BASE * f, CEILING) for f, p in SCENARIOS)
absorbed = sum(p * max(MARKUP * BASE * f - CEILING, 0) for f, p in SCENARIOS)
print(f"régie : {fr(regie, 1)} k€ ; plafonné : {fr(capped, 1)} k€")
print(f"dérive absorbée par le prestataire : {fr(absorbed, 2)} k€")
below = sum(p * MARKUP * BASE * f for f, p in SCENARIOS if MARKUP * BASE * f <= CEILING)
capped_share = sum(p for f, p in SCENARIOS if MARKUP * BASE * f > CEILING)
limit = (regie - below) / capped_share
print(f"plafond limite : {fr(limit, 2)} k€")
```

![Exercice 5, graphe exact du coût espéré du forfait plafonné en fonction du plafond L, de 280 à 480 k€ : il monte par segments jusqu'à 343,35 k€, croise le coût espéré de la régie, 327 k€ en tirets orange, à L = 360,75 k€ ; au plafond proposé de 340 k€ il vaut 318,7 k€](img/contrats-plafond-limite.svg)

**Sur le graphe.**

- **Courbe bleue.** Plus le plafond monte, plus le client paie en moyenne : la courbe s'aplatit à 343,35 k€ quand plus aucun scénario n'est plafonné.
- **Point bleu.** Le plafond proposé, 340 k€, donne 318,7 k€, sous la régie.
- **Point rouge.** Au-delà de 360,75 k€, le plafonné coûte plus cher que la régie en moyenne.
- **Interprétation.** Le plafond n'est pas un détail : c'est le prix du transfert de la queue de risque, et il a une valeur limite calculable.

## Exercice 6 — Choisir le mode contractuel d'un pupitre

**Difficulté : 4/5**

La refonte du pupitre de l'exercice 2 part en consultation. Estimation en régie : 210 k€. Deux offres sont en concurrence : un forfait à 250 k€ et un forfait plafonné à 240 k€, avec un taux majoré de 3 %.

La loi du périmètre est la même que dans l'exemple : 20 % à $f = 1{,}00$, 40 % à $1{,}10$, 30 % à $1{,}20$, 10 % à $1{,}30$. Le périmètre est mouvant : les retours des opérateurs pendant les essais modifieront l'ergonomie, c'est presque certain.

1. Calculer le coût espéré de la régie et du forfait plafonné.
2. Pour chaque mode, chiffrer le pire cas pour le client et dire qui porte le risque au-delà.
3. Quel mode retenir, et quelles clauses y ajouter ?

![Dessin — Exercice 6 : trois cartes de décision — régie (espéré 237,3 k€, pire cas 273 k€, tout chez le client), forfait (250 k€ fixe mais flexibilité facturée), plafonné à 240 k€ (espéré 234,4 k€, pire cas borné) — la carte C est retenue](img/contrats-exo3-decision.svg)

**Solution.**

1. Avec $E(f) = 1{,}13$, la régie coûte en moyenne 237,3 k€ et le forfait plafonné 234,4 k€.

2. Les pires cas pour le client :

- régie : 273 k€, sans plafond, le client porte tout ;
- forfait : 250 k€ dans tous les cas, mais chaque retour des opérateurs devient un avenant négocié en position de force ;
- forfait plafonné : 240 k€ ; au-delà, le prestataire paie, jusqu'à 41,2 k€ dans le pire scénario.

3. **Le forfait plafonné.** Son espérance est la plus basse, mais surtout son pire cas est borné à 240 k€, contre 273 k€ en régie. Le forfait sec est exclu par la nature du périmètre : des retours d'opérateurs presque certains, transformés en avenants chers.

Clauses à ajouter : critères de réception chiffrés pour chaque écran du pupitre (essai d'usage chronométré), seuil d'alerte des avenants à 10 %, clause de sortie (rachat du code, 10 jours de passation), pénalités de 1 % par semaine plafonnées à 10 %.

::: demonstration

**Données.** Base $W_0 = 210$ k€ ; plafonné : taux $1{,}03$, plafond $L = 240$ k€ ; facteurs $f = (1{,}00\,;\,1{,}10\,;\,1{,}20\,;\,1{,}30)$ de probabilités $(0{,}20\,;\,0{,}40\,;\,0{,}30\,;\,0{,}10)$ ; $E(f) = 1{,}13$.

**On cherche.** Les coûts espérés $E_R$ et $E_P$ de la régie et du plafonné, et leurs pires cas.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le coût du plafonné dans chacun des quatre scénarios, puis l'espérance.

:::: calcul Les coûts espérés et les pires cas

- [3] En régie, le coût est proportionnel au facteur, donc son espérance vaut la base fois le facteur espéré :

  $$E_R = W_0 \times E(f) = 210 \times 1{,}13 = 237{,}3$$

- [3] En plafonné, la base est d'abord majorée du taux :

  $$210 \times 1{,}03 = 216{,}3$$

- [4] Le client paie $\min(216{,}3 \times f\,;\,240)$ ; pour $f = 1{,}00$, le plafond n'est pas atteint :

  $$216{,}3 \times 1{,}00 = 216{,}3$$

- [4] Pour $f = 1{,}10$, il n'est toujours pas atteint :

  $$216{,}3 \times 1{,}10 = 237{,}93$$

- [4] Pour $f = 1{,}20$, le plafond s'applique :

  $$\min(216{,}3 \times 1{,}20\,;\,240) = \min(259{,}56\,;\,240) = 240$$

- [4] Pour $f = 1{,}30$, le plafond s'applique encore :

  $$\min(216{,}3 \times 1{,}30\,;\,240) = \min(281{,}19\,;\,240) = 240$$

- [4] On pondère chaque coût par sa probabilité :

  $$0{,}20 \times 216{,}3 = 43{,}26 \qquad 0{,}40 \times 237{,}93 = 95{,}17 \qquad 0{,}30 \times 240 = 72 \qquad 0{,}10 \times 240 = 24$$

- [3] On additionne les quatre termes :

  $$E_P = 43{,}26 + 95{,}17 + 72 + 24 \approx 234{,}4$$

- [3] Le pire cas de la régie est le facteur $1{,}30$ :

  $$210 \times 1{,}30 = 273$$

- [4] Dans ce même scénario, le prestataire du plafonné prend à sa charge la part au-delà du plafond :

  $$281{,}19 - 240 = 41{,}19 \approx 41{,}2$$

- [1] Résultat :

  $$E_R = 237{,}3 \qquad E_P \approx 234{,}4 \qquad \text{pire cas} : 273 \text{ contre } 240$$

::::

**Conclusion.** Le forfait plafonné coûte en moyenne 234,4 k€ contre 237,3 k€ en régie, et son pire cas est borné à 240 k€ contre 273 k€ : c'est le mode à retenir.

:::

```python run
base, uplift, ceiling, fixed_price = 210.0, 1.03, 240.0, 250.0
scenarios = [(1.00, 0.20), (1.10, 0.40), (1.20, 0.30), (1.30, 0.10)]
expected_factor = sum(f * p for f, p in scenarios)
capped = sum(min(base * uplift * f, ceiling) * p for f, p in scenarios)
print(f"E(f) = {expected_factor:.2f}")
print(f"régie : espéré {base * expected_factor:.1f} k€, pire cas {base * 1.30:.1f} k€")
print(f"forfait : {fixed_price:.1f} k€")
print(f"plafonné : espéré {capped:.1f} k€, pire cas {ceiling:.1f} k€, "
      f"part du prestataire au pire {base * uplift * 1.30 - ceiling:.1f} k€")
```

**Sur le schéma.**

- **Espérance.** 237,3 k€ en régie, 250 k€ en forfait, 234,4 k€ en plafonné.
- **Pire cas du client.** 273, 250 et 240 k€.
- **Interprétation.** La carte C gagne sur les deux axes : de peu sur l'espérance, de 33 k€ sur le pire cas face à la régie. Sans plafond, le client achète tous les risques du projet.

## Exercice 7 — Prononcer la réception sur une précision démontrée (exercice pivot : réception et intervalle de confiance)

**Difficulté : 5/5**

Le forfait du module de vision (320 k€) fixe un critère de réception écrit avec soin : la précision est **démontrée** si la borne basse de son intervalle de confiance à 95 % atteint 99,2 %. Le jalon de réception vaut 15 % du prix.

Les pénalités de retard sont de 1 % du prix par semaine, imputables au prestataire si la réception est refusée.

Sur la série d'essai de 5 000 pièces, le module trie correctement 4 968 pièces. Le prestataire demande la réception : « 99,36 %, c'est au-dessus de 99,2 % ».

1. Calculer la précision mesurée $f$, puis l'intervalle de confiance à 95 %.
2. Le critère de réception est-il atteint ? Quel montant est en jeu au jalon ?
3. Si la précision mesurée reste à 99,36 %, quelle taille de série faut-il pour démontrer le critère ? Une série complémentaire de 5 000 pièces suffit-elle, et que coûtent les 2 semaines qu'elle demande ?

![Exercice 7 : la réception du module de vision ; série d'essai de 5 000 pièces dont 4 968 bien triées, critère du contrat : borne basse de l'intervalle de confiance à 95 % au moins égale à 99,2 % ; jalon de réception 48 k€ ; pénalités 3,2 k€ par semaine](img/contrats-reception-vision.svg)

**Rappel.** [Estimation et tests d'hypothèse](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : à 95 %, une fréquence $f$ mesurée sur $n$ essais encadre la proportion vraie par $f \pm 1{,}96\sqrt{f(1-f)/n}$.

**Rappel.** [Cycle en V](cycle-en-v.md) : chaque exigence a son essai de réception, et un procès-verbal ne déclare une exigence satisfaite que si la mesure la prouve, pas si elle la frôle.

**Solution.**

1. **Mesure.** $f = 4\,968 / 5\,000 = 0{,}993\,6$. La demi-largeur vaut $1{,}96\sqrt{0{,}993\,6 \times 0{,}006\,4 / 5\,000} \approx 0{,}002\,2$ : l'intervalle va de 99,14 % à 99,58 %.

2. **Critère.** Non : la borne basse, 99,14 %, reste sous 99,2 %. La mesure dépasse le seuil, mais la série est trop courte pour le prouver. Le jalon de réception, $0{,}15 \times 320 = 48$ k€, n'est pas dû.

3. **Série nécessaire.** Il faut $n \geq 1{,}96^2 \times 0{,}993\,6 \times 0{,}006\,4 / 0{,}001\,6^2 \approx 9\,543$ pièces. Avec 5 000 pièces de plus (10 000 en tout) et la même précision, la borne basse vaut 99,204 % : le critère est démontré. Les 2 semaines coûtent au prestataire $2 \times 0{,}01 \times 320 = 6{,}4$ k€ de pénalités.

**Décision : le client refuse la réception en l'état et demande une série complémentaire de 5 000 pièces. Le jalon de 48 k€ attend le nouveau procès-verbal, et les 6,4 k€ de pénalités restent dus par le prestataire.**

::: demonstration

**Données.** $n = 5\,000$ ; 4 968 pièces bien triées ; seuil 0,992 ; coefficient 1,96 ; prix 320 k€ ; jalon 15 % ; pénalité 1 % par semaine ; 2 semaines.

**On cherche.** L'intervalle de confiance, la comparaison de sa borne basse au seuil, la taille minimale de série, le montant du jalon et les pénalités.

**Raisonnement.** Démonstration directe : on calcule la fréquence et la demi-largeur, on compare la borne basse au seuil, puis on résout en $n$ l'inéquation « borne basse ≥ 0,992 ».

La fréquence et la demi-largeur valent :

$$f = \frac{4\,968}{5\,000} = 0{,}993\,6 \qquad h = 1{,}96\sqrt{\frac{0{,}993\,6 \times 0{,}006\,4}{5\,000}} \approx 0{,}002\,21$$

La borne basse vaut donc $0{,}993\,6 - 0{,}002\,21 \approx 0{,}991\,4 < 0{,}992$ : le critère n'est pas atteint. Pour une fréquence inchangée, la borne basse atteint le seuil si :

$$1{,}96\sqrt{\frac{0{,}993\,6 \times 0{,}006\,4}{n}} \leq 0{,}993\,6 - 0{,}992 = 0{,}001\,6$$

On élève au carré les deux membres, positifs, puis on isole $n$ :

$$n \geq \frac{1{,}96^2 \times 0{,}993\,6 \times 0{,}006\,4}{0{,}001\,6^2} \approx 9\,543$$

Le jalon et les pénalités de 2 semaines valent :

$$0{,}15 \times 320 = 48 \qquad 2 \times 0{,}01 \times 320 = 6{,}4$$

**Conclusion.** La borne basse, 99,14 %, est sous 99,2 % : la réception est refusée et les 48 k€ attendent ; une série d'au moins 9 543 pièces, donc 10 000 avec le complément, démontre le critère, et les 2 semaines coûtent 6,4 k€ de pénalités au prestataire.

:::

```python run
import math

PIECES, CORRECT = 5000, 4968
THRESHOLD = 0.992
Z = 1.96
PRICE = 320                    # k€
RECEPTION_SHARE = 0.15
PENALTY_RATE, WEEKS = 0.01, 2
EXTRA = 5000                   # pièces de la série complémentaire


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


def lower_bound(freq, n):
    return freq - Z * math.sqrt(freq * (1 - freq) / n)


freq = CORRECT / PIECES
half = Z * math.sqrt(freq * (1 - freq) / PIECES)
print(f"précision mesurée : {fr(100 * freq, 2)} %")
print(f"intervalle à 95 % : [{fr(100 * (freq - half), 2)} % ; {fr(100 * (freq + half), 2)} %]")
print(f"critère démontré : {'oui' if lower_bound(freq, PIECES) >= THRESHOLD else 'non'}")
print(f"jalon en jeu : {fr(RECEPTION_SHARE * PRICE, 0)} k€")
needed = math.ceil(Z ** 2 * freq * (1 - freq) / (freq - THRESHOLD) ** 2)
print(f"série nécessaire : {needed:,} pièces".replace(",", " "))
total = PIECES + EXTRA
print(f"avec {total:,} pièces : borne basse {fr(100 * lower_bound(freq, total), 3)} %".replace(",", " ", 1))
print(f"pénalités : {fr(WEEKS * PENALTY_RATE * PRICE, 1)} k€")
```

![Exercice 7, graphe exact de la borne basse de l'intervalle de confiance à 95 % en fonction de la taille de la série, de 2 000 à 16 000 pièces, pour une précision mesurée de 99,36 % : 99,14 % à 5 000 pièces, sous le seuil de 99,2 % en tirets rouges ; le seuil est atteint à 9 543 pièces ; 99,204 % à 10 000 pièces](img/contrats-borne-reception.svg)

**Sur le graphe.**

- **Courbe bleue.** La borne basse monte avec la taille de la série, car l'incertitude diminue comme $1/\sqrt{n}$.
- **Point rouge.** À 5 000 pièces, elle vaut 99,14 %, sous le seuil.
- **Point vert.** À 10 000 pièces, elle atteint 99,204 % : le critère est démontré.
- **Interprétation.** Un critère de réception écrit sur la borne basse protège le client d'une mesure chanceuse ; il dit aussi au prestataire, dès la signature, quelle taille de série prévoir.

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
| Partager le risque sans tout-ou-rien | Forfait plafonné : min(jours × taux ; plafond) | Le forfait plafonné |
| Protéger la vie du projet | Pénalités, anti-requalification, PI, sortie, réception chiffrée | Les clauses |
| Organiser les paiements | Cascade aux livrables validés : 10/15/25/30/15/5 % | Tableau de bord contractuel |
| Éviter les avenants invisibles | Seuil 2 %, alerte 10 %, cumul au tableau de bord | Gouvernance du contrat |
| Comparer les coûts espérés | Facteur de périmètre espéré × base, min() pour le plafonné | Exemple travaillé |
| Résister au moins-disant | Matrice de conformité chiffrée : 240 + 80 = 320 | Pièges classiques |
| Échelonner les paiements | $J_k = t_k \times P$, cumul après la qualification : 80 % | Exercice 1 |
| Voir la dérive des petits avenants | Cumul comparé au seuil d'alerte, ex. 48 > 45 k€ au septième avenant | Exercice 4 |
| Négocier un plafond | Coût espéré du plafonné selon $L$, comparé à la régie : $L < 360{,}75$ k€ | Exercice 5 |
| Écrire et appliquer un critère de réception | Borne basse $f - 1{,}96\sqrt{f(1-f)/n} \geq$ seuil ; taille de série minimale | Exercice 7 |

# Ressources et liens

- [Rechercher : fixed price vs time and materials contracts](https://www.youtube.com/results?search_query=fixed+price+vs+time+and+materials+contract+project+management)
- [Rechercher : clauses de pénalité de retard dans un contrat de prestation](https://www.youtube.com/results?search_query=clause+penalite+retard+contrat+prestation+informatique)
- [Rechercher : gestion contractuelle et avenants (change control)](https://www.youtube.com/results?search_query=contract+management+change+control+avenants+projet)
- [Rechercher : exit management et passation de prestation](https://www.youtube.com/results?search_query=exit+management+passation+contrat+prestataire)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
