---
id: Timmy-MGT-QLE-CMMI-001
titre: CMMI : l'échelle de maturité qui rend une organisation crédible
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [industrie, cmmi, maturite]
ordre: 4
metiers: [Chef de projet, PMO, Qualité, Qualité fournisseurs]
resume: Les niveaux de maturité du CMMI V3.0 et ce qui change concrètement à chacun (estimation, revues, mesures), la différence entre niveau de capacité et niveau de maturité, l'évaluation (benchmark appraisal) et ses critiques : ce qu'un équipementier y gagne pour répondre à des appels d'offres.
---

> **Fil rouge 3 (qualité & Lean)** · **Référentiel : CMMI V3.0 (ISACA / CMMI Institute, 2023)** · **Vient de** : [Lean Six Sigma](lean-six-sigma.md) · **Sert à** : [Portefeuille de projets](../fil-4-pilotage/portefeuille.md) et les appels d'offres, où un niveau de maturité exigé décide de la qualification d'un fournisseur
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R5.08 et R6.05 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R5.MPI.13 « Management » ; référentiel du métier : CMMI V3.0 (ISACA / CMMI Institute, avril 2023), vocabulaire officiel en anglais : *practice areas* (aires de pratique), *maturity levels* 0 à 5, *capability levels* 0 à 3, *benchmark appraisal*

**À la fin de ce cours, vous saurez :**

- reconnaître le niveau de maturité d'une organisation (exercice 1) ;
- chiffrer l'effort pour atteindre un niveau (exercice 2) ;
- mesurer la prévisibilité d'un fournisseur et annoncer un délai réaliste (exercices 3 et 5) ;
- lire une évaluation : périmètre, date, validité (exercice 4) ;
- décider si une revue ou une évaluation vaut son prix (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Pourquoi le CMMI existe

Dans les années 1980, le ministère de la Défense américain sous-traite des programmes logiciels qui dérapent : retards, dépassements, qualité aléatoire.

Le problème de l'acheteur n'est pas seulement le retard. Il ne sait pas distinguer un fournisseur fiable d'un fournisseur chanceux.

Le Software Engineering Institute (SEI) de l'université Carnegie Mellon construit alors une échelle, le CMM, publié en 1991. Les étapes suivantes :

- **2000.** Le CMM devient le CMMI (*Capability Maturity Model Integration*), révisé en 2002, 2006 et 2010.
- **2016.** ISACA rachète le CMMI Institute, qui porte le modèle.
- **2018 et 2023.** Le modèle est réécrit en V2.0, puis en **V3.0** (avril 2023), la version en vigueur.

La transposition industrielle est directe. Un équipementier aéronautique qui vend des petites séries ne peut pas faire inspecter chaque pièce par son client.

Le client veut donc juger **le système qui produit**, pas un produit isolé. Une référence flatteuse ne dit rien de la capacité à répéter le succès l'année suivante, avec une autre équipe.

Le CMMI répond par une promesse vérifiable : « voici comment nos processus produisent, et voici les preuves que c'est vrai partout, depuis assez longtemps ». C'est ce qu'achète un appel d'offres (AO) qui écrit « niveau 3 exigé ».

::: facile
Un client achète un travail difficile à vérifier.
Il veut savoir si l'entreprise travaille bien.
Le CMMI (modèle de maturité) donne des preuves.
Il montre comment l'entreprise organise son travail.
:::

## Une échelle de maturité, pas une certification

Le CMMI est un **modèle de pratiques**, pas une certification. Une évaluation note une organisation à une date donnée ; elle ne délivre pas de diplôme permanent. Le modèle décrit des comportements observables, pas des documents à produire.

Le même modèle se lit de deux façons :

- **Niveaux de maturité** (*maturity levels*), de 0 à 5. Ils notent l'organisation entière ; ce sont eux que citent les appels d'offres, en pratique les niveaux 2 à 5.
- **Niveaux de capacité** (*capability levels*), de 0 à 3. Ils notent une seule aire de pratique ; un bureau des projets (PMO) s'en sert pour bâtir sa feuille de route.

Le niveau de capacité du CMMI n'a rien à voir avec la capabilité $C_p$ ou $C_{pk}$ de [Lean Six Sigma](lean-six-sigma.md). Le premier note des pratiques. La seconde mesure la dispersion d'une cote.

Un niveau de maturité ne se « passe » pas comme un examen. Il se démontre par des preuves datées et des entretiens, sur tous les projets du périmètre évalué.

::: facile
Le modèle donne une note de 1 à 5.
Cette note s'appelle le **niveau de maturité**.
La note vaut pour une date donnée.
Il faut la vérifier de nouveau plus tard.
:::

## De l'artisanat au processus mesuré

L'échelle se lit comme une histoire de prévisibilité croissante. À chaque niveau, le client peut exiger un peu plus de l'organisation, avant même de signer.

Le modèle V3.0 compte aussi un niveau 0, « Incomplet » : des pratiques absentes ou partielles. Le schéma commence au niveau 1, le premier qui décrit une organisation qui livre.

```mermaid
flowchart TB
    A["Niveau 1<br/>Initial : héros<br/>et bricolage"] --> B["Niveau 2<br/>Géré : chaque projet<br/>est piloté"]
    B --> C["Niveau 3<br/>Défini : l'organisation<br/>a un socle commun"]
    C --> D["Niveau 4<br/>Quantitativement géré<br/>chiffres et prévisions"]
    D --> E["Niveau 5<br/>Optimisé : améliorer<br/>le processus lui-même"]
```

![Dessin 1 : échelle de maturité CMMI, cinq marches montent du niveau 1 Initial (gris) au niveau 5 Optimisé (vert) ; au-dessus de chaque marche, ce que le client obtient : rien n'est garanti au niveau 1, des projets pilotés au niveau 2, des pratiques communes au niveau 3, des chiffres fiables au niveau 4, des défauts qui baissent chaque année au niveau 5.](img/maturite-echelle.svg)

**Sur le schéma.**

- **Marche 1.** Le client ne peut rien exiger : chaque projet est un pari sur des personnes.
- **Marches 2 et 3.** Il obtient d'abord des points d'avancement sérieux, puis la preuve de pratiques communes à tous les projets.
- **Marches 4 et 5.** Il obtient des prévisions avec un intervalle calculé, puis une tendance : les défauts baissent d'une année sur l'autre.
- **Interprétation.** Chaque marche ajoute une clause que le client peut écrire dans son contrat.

> **À retenir** : le CMMI note la manière stable dont une organisation travaille, et non ses documents. À chaque niveau, le client peut attendre un peu plus de prévisibilité, et l'écrire dans le contrat.

::: facile
Au niveau 1, chaque projet dépend des personnes.
Plus le niveau monte, plus le travail est prévisible.
Au niveau 5, l'entreprise mesure et améliore sans arrêt.
Le client peut alors exiger plus dans son contrat.
:::

# Les règles et les indicateurs

Pour chaque niveau, on regarde trois pratiques : l'estimation, les revues, les mesures. Les erreurs d'estimation citées (±40 %, ±25 %, ±15 %, ±10 %) sont des **ordres de grandeur de ce cours**, pas des seuils du modèle : le CMMI ne fixe aucun chiffre.

## Niveau 1 — Initial : le succès dépend des héros

Le niveau 1 décrit une absence de pratiques stables :

- **Estimation.** Au jugé, avec des erreurs qui dépassent couramment ±40 % du délai annoncé.
- **Revues.** Elles ont lieu quand un problème explose ; personne ne sait qui décide, ni sur quel critère.
- **Mesures.** Aucune définition stable : l'OTD (*on-time delivery*, taux de livraisons à l'heure) ne se calcule pas, car « à l'heure » change de sens.

Une organisation de niveau 1 peut livrer un programme parfaitement et le suivant avec quatre mois de retard, avec les mêmes personnes. Le client qui signe au niveau 1 achète un ticket de loterie.

## Niveau 2 — Géré : chaque projet est piloté

Le premier saut crée des pratiques de gestion, projet par projet :

- **Estimation.** Par analogie avec des projets passés : l'erreur descend vers ±25 %.
- **Revues.** Les revues de jalon ont des critères d'entrée et de sortie écrits, et des relevés de décisions.
- **Mesures.** Les mesures de base existent : OTD, coût final contre budget.
- **Échec prévenu.** La **dérive silencieuse** : on voit le retard en cours de route, pas à la livraison.

Chaque projet devient lisible, mais deux projets de la même organisation suivent deux processus différents. Leurs mesures ne se comparent pas, et la connaissance part avec les personnes qui partent.

## Niveau 3 — Défini : l'organisation a un socle commun

Au niveau 3, l'organisation a un **processus standard**, que chaque projet adapte de façon documentée (le *tailoring*) :

- **Estimation.** Paramétrique (taille, complexité, historique) : l'erreur descend vers ±15 %.
- **Revues.** Les mêmes partout (exigences, conception, préparation des essais), avec des listes de contrôle communes.
- **Mesures.** Des définitions uniques : l'OTD du projet A se compare à celle du projet B.
- **Échec prévenu.** La **dépendance aux personnes** : quand un référent part, le processus reste.

C'est le niveau qu'exigent la plupart des appels d'offres aéronautiques. La preuve attendue n'est pas le manuel de processus : c'est l'application du standard sur tous les projets du périmètre.

## Niveau 4 — Quantitativement géré : le processus parle en chiffres

Les mesures du niveau 3 deviennent un **pilotage statistique** :

- **Outils.** Cartes de contrôle et indicateurs de capabilité, ceux de [Lean Six Sigma](lean-six-sigma.md), appliqués aux processus de gestion eux-mêmes.
- **Estimation.** Des intervalles calculés à partir de la dispersion observée : « ±10 %, et voici la donnée qui le justifie ».
- **Revues.** Elles se déclenchent sur seuil : un écart qui sort des limites de contrôle convoque la revue, sans attendre le jalon.

Le changement décisif : on **prévoit** le résultat d'un projet en cours au lieu de le constater. Le client peut demander « où serez-vous dans dix semaines, et avec quel intervalle ? ».

## Niveau 5 — Optimisé : améliorer le processus lui-même

Le niveau 5 s'attaque aux causes communes des défauts :

- **Analyse causale.** Chaque défaut significatif déclenche une analyse (aire CAR, *Causal Analysis and Resolution*, dans ses pratiques de niveaux 4 et 5).
- **Standard.** La correction modifie le processus standard de l'organisation, et l'effet est mesuré grâce au niveau 4.
- **Objectif.** « −20 % de défauts de conception par an » est tenu parce qu'il s'appuie sur la mesure statistique.

Un niveau 4 améliore des projets ; un niveau 5 améliore l'organisation qui fait les projets. Au niveau 4, la dispersion se maintient ; au niveau 5, la moyenne et la dispersion baissent ensemble, année après année.

## Les aires de pratique : ce que l'évaluation regarde

CMMI V3.0 compte **31 aires de pratique** (*practice areas*), regroupées en quatre catégories :

- **Faire** (*Doing*). Construire le produit : RDM (exigences), TS (solution technique), VV (vérification et validation).
- **Gérer** (*Managing*). Piloter le travail : EST (estimation), PLAN (planification), MC (suivi et maîtrise), RSK (risques et opportunités).
- **Permettre** (*Enabling*). Outiller les décisions et les produits : CAR (analyse causale), DAR (analyse de décision), CM (gestion de configuration).
- **Améliorer** (*Improving*). Ancrer et progresser : GOV (gouvernance), II (infrastructure de mise en œuvre), MPM (performance et mesure).

Chaque aire se démontre par des pratiques réellement mises en œuvre, datées, sur tout le périmètre. Un registre de mesures tenu par une seule personne motivée ne prouve pas MPM ; un registre tenu par chaque chef de projet, oui.

## Capacité ou maturité : deux mesures différentes

Le **niveau de capacité** note une aire isolée, de 0 (Incomplet) à 3 (Défini). Le **niveau de maturité** note l'organisation entière.

Atteindre le niveau de maturité 3 suppose que **chaque** aire attendue à ce niveau atteigne le niveau de capacité 3. Une seule aire en retard suffit à bloquer l'organisation.

![Dessin 2 : deux panneaux. À gauche, la capacité : une échelle verticale de 0 Incomplet à 3 Défini porte trois aires de pratique, CAR au niveau 3, EST au niveau 2, RDM au niveau 1. À droite, la maturité : une rangée de cinq cercles numérotés 1 à 5, Initial à Optimisé, avec le niveau 1 en surbrillance : RDM, resté au niveau 1, maintient toute l'organisation au niveau 1.](img/maturite-capabilite.svg)

**Sur le schéma.**

- **Panneau de gauche.** Chaque aire a son propre niveau : CAR 3, EST 2, RDM 1. C'est l'outil de diagnostic du PMO, qui montre où investir.
- **Panneau de droite.** La maturité est une note unique : RDM au niveau 1 interdit le niveau 2, qui exige le niveau de capacité 2 partout.
- **Interprétation.** On progresse aire par aire, on se fait évaluer organisation par organisation.

## L'évaluation : de SCAMPI au benchmark appraisal

L'évaluation officielle qui donne un niveau s'appelait SCAMPI A ; depuis CMMI V2.0, c'est le **benchmark appraisal**. Les autres types d'évaluation :

- **Evaluation appraisal** (ex-SCAMPI B et C). Évaluation légère pour se préparer : elle ne donne aucun niveau.
- **Sustainment appraisal.** Contrôle sur un périmètre réduit, après un benchmark : il maintient le niveau deux ans de plus, au plus trois fois de suite.
- **Action plan reappraisal.** Seconde chance, dans les quatre mois, quand le niveau visé a été manqué de peu.

Le niveau donné par un benchmark vaut **trois ans**. La notation est signée par un évaluateur certifié par ISACA, le *CMMI Certified Lead Appraiser*, à la tête d'une équipe d'au moins quatre personnes.

![Dessin 3 : déroulement d'un benchmark appraisal en cinq boîtes enchaînées : choix du périmètre (2 semaines), plan d'évaluation (1 semaine), collecte des preuves, artefacts et entretiens (4 à 6 semaines), consolidation (2 semaines), notation et rapport (1 semaine) ; une flèche courbe rappelle que le niveau vaut 3 ans, puis un nouveau benchmark ou un sustainment appraisal.](img/appraisal-deroulement.svg)

**Sur le schéma.**

- **Les cinq phases.** Elles durent $2 + 1 + 4 + 2 + 1 = 10$ semaines au plus court, $2 + 1 + 6 + 2 + 1 = 12$ semaines au plus long.
- **La collecte.** Elle pèse $6 / 12 = 50\ \%$ de la durée longue : l'évaluateur cherche la mise en œuvre réelle.
- **La flèche de retour.** Le niveau vaut 3 ans ; il faut ensuite un nouveau benchmark ou un sustainment appraisal.
- **Interprétation.** L'évaluateur croise un planning, un relevé de décisions et un entretien ; s'ils divergent, l'aire n'est pas validée.

## Les critiques : la course au certificat et le « niveau papier »

Trois reproches reviennent sur le terrain :

- **La course au certificat.** Le niveau devient un argument commercial ; certains cabinets vendent « un niveau 3 en six mois ».
- **Le niveau papier.** Des processus documentés, audités, mais non appliqués : l'évaluation a regardé des projets vitrines.
- **Le modèle incomplet.** Le CMMI ne dit rien du talent ni du prix : un niveau 5 peut perdre contre un niveau 2 qui conçoit mieux et moins cher.

Contre-exemple chiffré : un fournisseur affiche « niveau 3 », mais son OTD de l'année reste à 58 % et son erreur d'estimation à 31 %. Un client sérieux demande ces deux mesures sur trois ans : l'écart avec le niveau affiché se voit en dix minutes.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Niveau de maturité (0 à 5) | Niveau de l'organisation entière (*maturity level*) | « L'AO exige le niveau 3 » |
| Niveau de capacité (0 à 3) | Niveau d'une aire de pratique isolée (*capability level*) | « Notre estimation est au niveau 2 » |
| Aire de pratique | Domaine de pratiques attendues (*practice area*) : EST, RDM, MPM… | RDM couvre le développement et la gestion des exigences |
| Tailoring | Adaptation documentée du standard à un projet | Le projet « petites séries » adapte les revues |
| Benchmark appraisal | Évaluation officielle qui donne un niveau (ex-SCAMPI A) | Validité de 3 ans |
| Sustainment appraisal | Évaluation réduite qui maintient le niveau | Prolonge le niveau de 2 ans |
| Lead appraiser | Évaluateur certifié par ISACA qui signe la notation | Dirige une équipe d'au moins 4 personnes |
| OTD | Taux de livraisons à l'heure | 62 % avant le programme, 85 % après |
| MAPE | Erreur absolue moyenne d'estimation, en % du délai prévu | 34 % au départ, 12 % après |
| CAR | Analyse causale des défauts (*Causal Analysis and Resolution*) | Chaque défaut majeur déclenche une analyse |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean<br/>gaspillages et valeur"] --> K["Kaizen<br/>amélioration continue"]
    K --> S["Lean Six Sigma<br/>DMAIC et capabilité"]
    S --> C["CMMI<br/>maturité organisationnelle"]
    C --> G["Gouvernance de portefeuille<br/>et appels d'offres"]
```

Le CMMI est l'extension organisationnelle de [Lean Six Sigma](lean-six-sigma.md). Le DMAIC améliore **un processus à la fois**, avec des données. Le CMMI pose une autre question : « ces améliorations sont-elles installées **partout et dans la durée** ? ».

Un chantier Six Sigma qui fait chuter les défauts d'une ligne ne vaut un niveau de maturité que si la méthode devient le standard de toutes les lignes. Les outils restent les mêmes : cartes de contrôle et capabilité sont ce que le niveau 4 attend.

Pour la suite, le CMMI sert à deux usages :

- **Gouvernance.** Un PMO s'appuie sur les niveaux de capacité pour bâtir sa feuille de route et justifier ses budgets ; c'est l'objet du cours [Portefeuille de projets](../fil-4-pilotage/portefeuille.md).
- **Appels d'offres.** Dans les secteurs régulés (aéronautique, ferroviaire, défense), le niveau exigé conditionne la qualification : sans lui, la candidature n'est pas ouverte.

# Exemple travaillé

AéroParts, équipementier aéronautique de 400 personnes, veut répondre à un appel d'offres de petites séries qui exige le niveau de maturité 3. Voici les deux années de la transformation, chiffrées.

**Étape 1 — Établir la situation de départ.** Sur les 100 livraisons des douze derniers mois, 62 sont à l'heure.

$$\text{OTD} = \frac{62}{100} \times 100\ \% = 62\ \%$$

Sur les quatre derniers programmes, l'erreur absolue moyenne d'estimation vaut 34 %. On la note MAPE (*mean absolute percentage error*), avec $\hat{d}_i$ le délai prévu et $d_i$ le délai réel du programme $i$ :

$$\text{MAPE} = \frac{1}{n}\sum_{i=1}^{n}\left|\frac{d_i - \hat{d}_i}{\hat{d}_i}\right| \times 100\ \%$$

**Ce que cela représente.**

- **Données.** Un programme vendu pour $\hat{d} = 30$ semaines, une erreur typique de 34 %.
- **Méthode.** $d \approx \hat{d} \times (1 + 0{,}34)$, si l'erreur joue dans le sens du retard.
- **Résultat.** $d \approx 30 \times 1{,}34 = 40{,}2 \approx 40$ semaines.
- **Interprétation.** Le client qui signe pour 30 semaines doit en prévoir 40 : c'est la ligne de base.

**Étape 2 — Définir le socle commun.** Trois référents processus (*process owners*) écrivent le standard, en six mois :

- **Estimation.** Paramétrique : taille, complexité, historique des programmes.
- **Revues.** Revues de jalon avec des listes de contrôle communes.
- **Mesures.** Définitions uniques de l'OTD, de l'erreur d'estimation et du taux de défauts.
- **Projets en cours.** Chacun applique le standard avec un tailoring d'une page.

**Étape 3 — Mesurer la prévisibilité.** Chaque trimestre, on calcule la MAPE sur les quatre programmes clôturés du trimestre.

:::: calcul La MAPE du premier et du dernier trimestre

- [3] La MAPE d'un trimestre est la moyenne des quatre erreurs absolues, en % du délai prévu :

  $$\text{MAPE} = \frac{e_1 + e_2 + e_3 + e_4}{4}$$

- [4] Au trimestre T1, les erreurs valent 40, 28, 33 et 35 % ; leur somme vaut $40 + 28 + 33 + 35 = 136$.

- [2] On divise par 4 :

  $$\text{MAPE}_{T1} = \frac{136}{4} = 34\ \%$$

- [4] Au trimestre T8, les erreurs valent 12, 13, 11 et 12 % ; leur somme vaut $12 + 13 + 11 + 12 = 48$.

- [2] On divise par 4 :

  $$\text{MAPE}_{T8} = \frac{48}{4} = 12\ \%$$

- [4] Le rapport des deux compare le départ à l'arrivée : $\dfrac{34}{12} = 2{,}83\ldots$

- [1] Résultat : la MAPE passe de 34 % à 12 %, soit une division par environ 2,8.

::::

Le programme ci-dessous refait le calcul pour les huit trimestres.

```python run
# Erreurs d'estimation des programmes clôturés (AéroParts), en % du délai prévu
ERRORS_BY_QUARTER = {
    "T1": [40, 28, 33, 35],
    "T2": [36, 27, 31, 30],
    "T3": [31, 24, 28, 25],
    "T4": [25, 21, 23, 19],
    "T5": [21, 18, 20, 17],
    "T6": [17, 15, 16, 16],
    "T7": [14, 12, 13, 13],
    "T8": [12, 13, 11, 12],
}
mape_by_quarter = {}
for quarter, errors in ERRORS_BY_QUARTER.items():
    mape_by_quarter[quarter] = sum(errors) / len(errors)
    print(f"{quarter} : MAPE = {mape_by_quarter[quarter]:.0f} %")
ratio = mape_by_quarter["T1"] / mape_by_quarter["T8"]
print(f"division par {ratio:.1f}")
```

![Dessin 4 : courbe de la MAPE d'AéroParts sur huit trimestres : 34 %, 31 %, 27 %, 22 %, 19 %, 16 %, 13 %, 12 %, avec la cible à 15 % (ligne verte pointillée) franchie au tiers de l'intervalle entre T6 et T7, et le marqueur vertical « niveau 3 opérationnel » entre T4 et T5.](img/exemple-mae.svg)

**Sur le graphe.**

- **Courbe bleue.** La MAPE descend de 34 % à 12 %, soit une division par $34 / 12 \approx 2{,}8$.
- **Ligne verte.** La cible de 15 % est franchie entre T6 (16 %) et T7 (13 %), au tiers de l'intervalle : $\dfrac{16 - 15}{16 - 13} = \dfrac{1}{3}$.
- **Marqueur gris.** Entre T4 et T5, le socle commun s'applique à tous les programmes en cours.
- **Interprétation.** La baisse commence dès T2 : les premiers programmes lancés sous le nouveau standard tirent la moyenne vers le bas.

**Étape 4 — Passer l'évaluation.** Six semaines de collecte des preuves, 25 entretiens, notation par le lead appraiser : le niveau de maturité 3 est obtenu sur toutes les unités qui répondent à l'AO.

L'OTD de l'année suivante monte de 62 % à 85 %. Douze pour cent d'erreur sur 30 semaines, c'est $0{,}12 \times 30 = 3{,}6$ semaines de réserve : une marge qu'un client aéronautique absorbe dans ses fenêtres d'assemblage. C'est cette mesure, plus que le certificat, qui rend l'offre crédible.

# Pièges classiques

> **Piège classique** : viser le niveau, pas les pratiques. Un équipementier obtient son « niveau 3 » en cinq mois avec un dossier de processus impeccable.
>
> Au programme suivant, l'OTD reste à 58 % et la MAPE à 31 %. Le client, qui a acheté de la prévisibilité, découvre l'écart au premier jalon.
>
> Détection : comparez le niveau affiché à l'OTD et à la MAPE sur trois ans ; si les mesures n'ont pas bougé, le niveau est du papier.

> **Piège n°2** : confondre capacité et maturité. Une équipe estime à ±8 % près (niveau de capacité 3 sur EST) dans une organisation de niveau 1.
>
> Son programme est prévu pour 20 semaines et en prend 34, soit $\dfrac{34 - 20}{20} = 70\ \%$ de retard, parce que les exigences (RDM) et les vérifications (VV) ne suivent pas.
>
> Détection : une bonne note sur une aire ne dit rien des aires voisines ; seul le niveau de maturité les couvre toutes.

> **Piège n°3** : gonfler les mesures avant l'évaluation. Trois semaines avant le benchmark, « à l'heure » devient « à cinq jours près » : l'OTD passe de 64 % à 81 % sans une livraison plus rapide.
>
> L'évaluateur croise le registre des livraisons avec les plannings et les entretiens : l'incohérence se voit en une heure, et la crédibilité de toutes les aires tombe avec elle.
>
> Détection : toute mesure dont la définition change juste avant une évaluation est suspecte.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — À quel niveau est cette entreprise ?

**Difficulté : 1/5**

Cinq entreprises décrivent leur façon de travailler :

- **A.** « Chaque chef de projet suit son planning et son budget, avec sa propre méthode. »
- **B.** « Tous nos projets suivent le même processus. Une page explique les adaptations. »
- **C.** « Quand ça va mal, Nadia reste le soir et sauve le projet. »
- **D.** « Nous annonçons la date de fin avec un intervalle calculé sur nos anciens projets. »
- **E.** « Nous cherchons la cause de chaque défaut grave, nous corrigeons le standard, et les défauts baissent chaque année. »

1. Donner le niveau de maturité qui ressemble le plus à chaque description.
2. Que se passe-t-il chez C si Nadia change d'entreprise ?
3. Ces phrases suffisent-elles pour donner un niveau ?

**Solution**

1. **C** ressemble au niveau 1, **A** au niveau 2, **B** au niveau 3, **D** au niveau 4 et **E** au niveau 5.

2. Le savoir-faire part avec elle. C'est la faiblesse du niveau 1 : le succès dépend d'une personne.

3. Non. Il faut des preuves datées, sur tous les projets du périmètre. Une phrase décrit une intention.

## Exercice 2 — Choisir les aires à renforcer avant le niveau 3

**Difficulté : 2/5**

Avant l'évaluation, un diagnostic interne note le niveau de capacité constaté de six aires de pratique, de 0 à 3. Pour le niveau de maturité 3, chaque aire doit atteindre le niveau de capacité 3.

Le diagnostic donne : EST 2, RDM 1, MPM 2, VV 2, CAR 3, PLAN 1. L'effort est estimé à 15 jours-homme par point d'écart.

1. Calculez l'écart de chaque aire (capacité requise moins capacité constatée).
2. Calculez l'effort total en jours-homme.
3. Quelles aires traiter en premier, et quelle part de l'effort représentent-elles ?

**Solution**

1. L'écart vaut $\text{écart} = 3 - \text{constaté}$ : EST 1 ; RDM 2 ; MPM 1 ; VV 1 ; CAR 0 ; PLAN 2.

2. L'écart total vaut 7 points, donc l'effort vaut $7 \times 15 = 105$ jours-homme.

3. RDM et PLAN portent chacune un écart de 2, soit 30 jours-homme chacune, 60 au total : environ 57 % de l'effort. Elles décident de la date de l'évaluation. CAR, déjà au niveau 3, ne coûte rien.

::: demonstration

**Données.** Capacité requise 3 ; capacités constatées EST 2, RDM 1, MPM 2, VV 2, CAR 3, PLAN 1 ; 15 jours-homme par point d'écart.

**On cherche.** L'écart de chaque aire, l'effort total, et la part des aires prioritaires.

**Raisonnement.** Démonstration directe : on soustrait, on additionne, puis on multiplie par le coût d'un point.

**Les formules.** On note $r$ la capacité requise, $c_i$ la capacité constatée de l'aire $i$ et $k$ le coût d'un point. L'écart et l'effort valent :

$$g_i = r - c_i \qquad E = k \sum g_i$$

**Étape 1, les écarts.** Pour RDM, on remplace :

$$3 - 1 = 2$$

De même, EST, MPM et VV donnent $3 - 2 = 1$, PLAN donne $3 - 1 = 2$ et CAR donne $3 - 3 = 0$.

**Étape 2, l'effort.**

:::: calcul L'effort total et la part prioritaire

- [3] L'effort est proportionnel à l'écart total : $E = 15 \times \sum \text{écarts}$.
- [4] On additionne les six écarts : $1 + 2 + 1 + 1 + 0 + 2 = 7$.
- [2] On multiplie par le coût d'un point :

  $$E = 15 \times 7 = 105 \text{ jours-homme}$$

- [4] RDM et PLAN portent $2 + 2 = 4$ points, soit $15 \times 4 = 60$ jours-homme.
- [4] Leur part vaut $\dfrac{60}{105} = 0{,}571\ldots$
- [1] Résultat : 105 jours-homme, dont 60 (environ 57 %) pour RDM et PLAN.

::::

**Étape 3, la vérification par somme.** On additionne les efforts aire par aire :

$$15 + 30 + 15 + 15 + 0 + 30 = 105$$

**Conclusion.** L'effort total vaut 105 jours-homme ; RDM et PLAN, avec 60 jours-homme (57 %), sont à traiter en premier.

:::

```python run
REQUIRED_LEVEL = 3
DAYS_PER_POINT = 15
observed_levels = {"EST": 2, "RDM": 1, "MPM": 2, "VV": 2, "CAR": 3, "PLAN": 1}

gaps = {area: REQUIRED_LEVEL - level for area, level in observed_levels.items()}
for area, gap in gaps.items():
    print(f"{area} : écart {gap}, effort {gap * DAYS_PER_POINT} jours-homme")
total_effort = DAYS_PER_POINT * sum(gaps.values())
largest_gap = max(gaps.values())
priority_effort = sum(DAYS_PER_POINT * gap for gap in gaps.values() if gap == largest_gap)
print(f"effort total : {total_effort} jours-homme")
priority_share = 100 * priority_effort / total_effort
print(f"aires prioritaires : {priority_effort} jours-homme, soit {priority_share:.0f} %")
```

![Dessin 6 : barres horizontales des écarts de capacité pour six aires de pratique : EST 1, RDM 2, MPM 1, VV 1, CAR 0, PLAN 2 ; les barres d'écart 2 (RDM, PLAN) sont en orange et marquent la priorité, les autres en bleu ; l'effort total vaut 105 jours-homme.](img/ex2-gaps.svg)

**Sur le graphe.**

- **Barres orange.** RDM et PLAN, écart 2 : $2 \times 2 \times 15 = 60$ jours-homme.
- **Barres bleues.** EST, MPM et VV, écart 1 : $3 \times 15 = 45$ jours-homme.
- **Pas de barre.** CAR est déjà au niveau 3.
- **Interprétation.** $60 / 105 \approx 57\ \%$ : la mise à niveau passe par les exigences et la planification, pas par l'analyse causale.

## Exercice 3 — Mesurer la prévisibilité d'un fournisseur « niveau 2 »

**Difficulté : 3/5**

Un fournisseur déclare être au niveau de maturité 2. Sur huit programmes clos, vous relevez le délai prévu et le délai réel, en semaines :

| Programme | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| Prévu | 20 | 32 | 14 | 26 | 18 | 40 | 24 | 30 |
| Réel | 25 | 26 | 20 | 23 | 24 | 48 | 19 | 34 |

1. Calculez l'écart signé de chaque programme, en pourcentage du délai prévu.
2. Calculez la MAPE du fournisseur, puis son biais (la moyenne des écarts signés).
3. Combien d'erreurs tiennent dans ±25 % ? Et dans ±10 %, l'ordre de grandeur de ce cours pour un niveau 4 ?
4. La déclaration « niveau 2 » est-elle cohérente avec ces données ?

**Solution**

1. L'écart signé vaut $e_i = \dfrac{d_i - \hat{d}_i}{\hat{d}_i}$. P1 : $\dfrac{25 - 20}{20} = +25{,}0\ \%$ ; P2 : $-18{,}8\ \%$ ; P3 : $+42{,}9\ \%$ ; P4 : $-11{,}5\ \%$ ; P5 : $+33{,}3\ \%$ ; P6 : $+20{,}0\ \%$ ; P7 : $-20{,}8\ \%$ ; P8 : $+13{,}3\ \%$.

2. La MAPE vaut 23,2 %. Le biais vaut $+10{,}4\ \%$ : cinq retards pour trois avances, et des retards plus forts, donc le fournisseur estime trop court, en moyenne.

3. Dans ±25 % : P1 (à la limite), P2, P4, P6, P7 et P8, soit 6 programmes sur 8, ou 75 %. Dans ±10 % : aucun.

4. Oui. Une MAPE de 23,2 % se situe vers les ±25 % d'un niveau 2, loin des ±15 % d'un niveau 3. Un fournisseur qui déclarerait le niveau 4 avec ces chiffres serait un « niveau papier ».

::: demonstration

**Données.** Délais prévus $\hat{d} = (20\,;\,32\,;\,14\,;\,26\,;\,18\,;\,40\,;\,24\,;\,30)$ et réels $d = (25\,;\,26\,;\,20\,;\,23\,;\,24\,;\,48\,;\,19\,;\,34)$, en semaines.

**On cherche.** La MAPE, le biais moyen, et le nombre d'écarts dans ±25 % et dans ±10 %.

**Raisonnement.** Démonstration directe : on calcule chaque écart signé, puis les deux moyennes, puis on compare chaque écart aux seuils.

**Les formules.** On note $n$ le nombre de programmes, $\hat{d}_i$ le délai prévu et $d_i$ le délai réel :

$$e_i = \frac{d_i - \hat{d}_i}{\hat{d}_i} \qquad \text{MAPE} = \frac{1}{n}\sum_{i=1}^{n} |e_i| \qquad b = \frac{1}{n}\sum_{i=1}^{n} e_i$$

**Étape 1, un écart signé.** On remplace pour le programme P3 :

$$e_3 = \frac{20 - 14}{14} = \frac{6}{14} \approx 0{,}429$$

Les sept autres se calculent de la même façon, au millième près.

**Étape 2, la MAPE.** On ajoute les valeurs absolues des huit écarts, en % :

$$25{,}0 + 18{,}8 + 42{,}9 + 11{,}5 + 33{,}3 + 20{,}0 + 20{,}8 + 13{,}3 = 185{,}6$$

On divise par le nombre de programmes :

$$\text{MAPE} = \frac{185{,}6}{8} = 23{,}2\ \%$$

**Étape 3, le biais.** On garde cette fois les signes :

:::: calcul Le biais moyen des huit écarts

- [3] Le biais est la moyenne des écarts signés : $b = \dfrac{1}{8}\sum_{i=1}^{8} e_i$.
- [4] Les cinq retards s'ajoutent : $25{,}0 + 42{,}9 + 33{,}3 + 20{,}0 + 13{,}3 = 134{,}5$.
- [4] Les trois avances s'ajoutent : $18{,}8 + 11{,}5 + 20{,}8 = 51{,}1$.
- [2] La somme signée vaut :

  $$134{,}5 - 51{,}1 = 83{,}4$$

- [4] On divise par 8 : $\dfrac{83{,}4}{8} = 10{,}425$.
- [1] Résultat :

  $$b \approx +10{,}4\ \%$$

::::

**Étape 4, les seuils.** Seuls P3 et P5 dépassent 25 % en valeur absolue :

$$42{,}9 > 25 \qquad 33{,}3 > 25$$

Le plus petit écart en valeur absolue reste au-dessus de 10 % :

$$11{,}5 > 10$$

**Conclusion.** La MAPE vaut 23,2 %, le biais $+10{,}4\ \%$ ; 6 programmes sur 8 tiennent dans ±25 %, aucun dans ±10 % : le profil d'un niveau 2.

:::

```python run
PLANNED_WEEKS = [20, 32, 14, 26, 18, 40, 24, 30]
ACTUAL_WEEKS = [25, 26, 20, 23, 24, 48, 19, 34]
WIDE_LIMIT = 25
NARROW_LIMIT = 10

errors = [100 * (actual - planned) / planned for planned, actual in zip(PLANNED_WEEKS, ACTUAL_WEEKS)]
for index, error in enumerate(errors, start=1):
    print(f"P{index} : {error:+.1f} %")
mape = sum(abs(error) for error in errors) / len(errors)
bias = sum(errors) / len(errors)
within_wide = sum(1 for error in errors if abs(error) <= WIDE_LIMIT)
within_narrow = sum(1 for error in errors if abs(error) <= NARROW_LIMIT)
print(f"MAPE = {mape:.1f} %, biais = {bias:+.1f} %")
print(f"dans ±25 % : {within_wide} sur 8 ; dans ±10 % : {within_narrow}")
```

![Dessin 5 : histogramme des écarts d'estimation signés des huit programmes de l'exercice 3 : +25,0 %, −18,8 %, +42,9 %, −11,5 %, +33,3 %, +20,0 %, −20,8 %, +13,3 %, avec les lignes de repère ±25 % pointillées ; la MAPE vaut 23,2 %, le biais +10,4 %, et aucune erreur ne tient dans ±10 %.](img/ex1-ecarts.svg)

**Sur le graphe.**

- **Barres bleues.** Cinq retards, P1, P3, P5, P6 et P8, dont les deux plus grands : $+42{,}9$ et $+33{,}3\ \%$.
- **Barres orange.** Trois avances, P2, P4 et P7, toutes inférieures à 21 % en valeur absolue.
- **Lignes pointillées.** P3 et P5 dépassent $+25\ \%$ ; P1 la touche exactement.
- **Interprétation.** Les barres penchent vers le retard ($b \approx +10{,}4\ \%$) et aucune ne reste dans ±10 % : un pilotage projet par projet, sans dispersion maîtrisée.

## Exercice 4 — Lire une évaluation avant de signer

**Difficulté : 3/5**

Un fournisseur écrit « CMMI niveau 3 » dans son offre. Vous demandez le détail :

- benchmark appraisal, niveau de maturité 3, valable jusqu'au 14 mars 2027 ;
- périmètre évalué : bureau d'études de Lyon ;
- votre programme sera conçu à Nantes, de février 2027 à août 2029.

Un sustainment appraisal prolonge le niveau de 2 ans. Chez ce fournisseur, il coûte 30 k€. Un nouveau benchmark coûte 85 k€ et vaut 3 ans.

1. Le niveau annoncé couvre-t-il votre programme ? Donner deux raisons.
2. Supposons que Nantes entre dans le périmètre. Combien de sustainment appraisals faut-il pour couvrir tout le programme ?
3. Comparer avec un nouveau benchmark en mars 2027.
4. Quelle clause écrire dans le contrat ?

**Solution**

1. Non. Le **périmètre** est Lyon, et le travail se fera à Nantes. La **validité** s'arrête un mois après le début du programme.

2. Un premier prolonge jusqu'en mars 2029 : il manque cinq mois. Il en faut un **deuxième**, qui mène à mars 2031. C'est permis, car on peut en enchaîner trois.

3. Deux sustainment appraisals coûtent $2 \times 30 = 60$ k€. Un benchmark coûte 85 k€ et couvre jusqu'en mars 2030 : il suffit aussi. Ici, il a un autre intérêt : il permet d'ajouter Nantes au périmètre évalué.

4. Par exemple : « Le site qui réalise les travaux garde un niveau de maturité 3 valide pendant toute la durée du contrat. Le fournisseur remet le rapport d'évaluation à chaque renouvellement. »

**À retenir.** Trois questions devant un niveau affiché : pour **qui**, depuis **quand**, jusqu'à **quand** ?

## Exercice 5 — Quel délai annoncer ?

**Difficulté : 4/5**

Deux fournisseurs estiment votre pièce à 40 semaines. Pour chacun, on connaît le rapport « délai réel divisé par délai prévu » de ses dix derniers programmes, rangé du plus petit au plus grand :

- **Delta** : 0,95 · 1,00 · 1,02 · 1,05 · 1,08 · 1,10 · 1,12 · 1,18 · 1,25 · 1,40.
- **Epsilon** : 0,96 · 0,98 · 0,99 · 1,00 · 1,01 · 1,02 · 1,03 · 1,04 · 1,06 · 1,09.

1. Calculer le rapport moyen de chacun. Qu'en déduire ?
2. Quel délai faut-il prévoir pour être tranquille dans 8 cas sur 10 ?
3. Delta propose un prix plus bas de 20 k€. Une semaine de retard vous coûte 5 k€. Le choisir ?

**Solution**

1. Delta : $11{,}15 / 10 = 1{,}115$. Il dépasse en moyenne de 11,5 %. Epsilon : $10{,}18 / 10 = 1{,}018$, soit 1,8 %.

2. On prend la huitième valeur de chaque liste, puis on la multiplie par le délai estimé $\hat{d}$ :

   $$d_{80} = \hat{d} \times r_{(8)}$$

   Delta : $40 \times 1{,}18 = 47{,}2$, soit 48 semaines. Epsilon : $40 \times 1{,}04 = 41{,}6$, soit 42 semaines.

3. L'écart de prudence est de 6 semaines, soit 30 k€. C'est plus que les 20 k€ gagnés sur le prix. On choisit **Epsilon**, ou on négocie avec Delta une pénalité de retard.

![Exercice 5 : rapports délai réel sur délai prévu ; les dix programmes de Delta s'étalent de 0,95 à 1,40, ceux d'Epsilon de 0,96 à 1,09](img/cmmi-ex-delais.svg)

**Sur le graphe.**

- **Points orange.** Delta s'étale loin vers la droite : ses retards sont grands et imprévisibles.
- **Points verts.** Epsilon reste groupé autour de 1.
- **Interprétation.** Voilà ce qu'un client achète avec la maturité : une date qu'il peut croire. Dix programmes restent peu, on les complète à chaque livraison.

## Exercice 6 — Une revue vaut-elle son prix ?

**Difficulté : 4/5**

Un programme produit en moyenne 60 erreurs dans ses exigences. Trouvée en essai, une erreur coûte 8 h de correction. Trouvée en revue d'exigences, elle coûte 1 h. Cette revue demande 40 h de préparation et trouve la moitié des erreurs.

1. Calculer le coût total sans revue, puis avec la revue.
2. On ajoute une revue de conception. Elle coûte 50 h, trouve 60 % des erreurs qui restent, et chacune se corrige en 2 h. Calculer le nouveau total.
3. Quelle part des erreurs la première revue doit-elle trouver pour être rentable ?
4. Pourquoi le niveau 3 demande-t-il les mêmes revues dans tous les projets ?

**Solution**

1. Sans revue : $60 \times 8 = 480$ h. Avec la revue, 30 erreurs coûtent 1 h et 30 coûtent 8 h :

   $$40 + 30 \times 1 + 30 \times 8 = 310\ \text{h}$$

2. La deuxième revue trouve $0{,}6 \times 30 = 18$ erreurs ; il en reste 12 pour les essais :

   $$40 + 30 + 50 + 18 \times 2 + 12 \times 8 = 252\ \text{h}$$

   On gagne encore 58 h.

3. On note $N$ le nombre d'erreurs, $x$ la part trouvée, $R$ le coût de la revue, $a$ et $b$ les coûts de correction tôt et tard. La revue est rentable si elle évite plus qu'elle ne coûte :

   $$N \, x \, (b - a) > R$$

   Donc $x > \dfrac{40}{60 \times 7} \approx 9{,}5$ %.

4. Pour deux raisons. Le gain ne dépend plus du chef de projet. Et les nombres se comparent : on sait quelle revue trouve quoi, et on peut l'améliorer.

![Exercice 6 : heures passées à corriger les erreurs, 480 sans revue, 310 avec une revue d'exigences, 252 avec une revue de conception en plus](img/cmmi-ex-revues.svg)

**Sur le graphe.**

- **Partie rouge.** Les corrections en essai : 480 h, puis 240 h, puis 96 h.
- **Partie bleue.** Les revues et les corrections faites tôt. Elle grandit moins vite que la rouge ne baisse.
- **Interprétation.** La deuxième revue rapporte moins que la première. On s'arrête quand une revue coûte plus que ce qu'elle évite.

## Exercice 7 — Faut-il investir dans l'évaluation ? (exercice pivot : décision)

**Difficulté : 5/5**

AéroParts est au niveau 2 et peut tenter le benchmark appraisal : coût 85 k€, trois mois de délai. On suppose que l'évaluation réussit.

L'appel d'offres exige le niveau 3. La marge espérée est de 1 200 k€, la probabilité de gain avec le niveau 3 est estimée à 0,60, et préparer l'offre coûte 30 k€. Sans niveau 3, la candidature est disqualifiée et les 30 k€ sont perdus. Troisième option : ne pas répondre.

1. Calculez l'espérance de gain (EMV, *expected monetary value*) de chaque option.
2. Calculez la probabilité de gain en dessous de laquelle l'évaluation n'est plus rentable.
3. Décidez, et testez la robustesse de la décision.

**Rappel.** [PMBOK](../fil-1-predictif/pmbok.md) : la valeur monétaire espérée multiplie un montant par sa probabilité. Ici, elle sert pour un gain.

**Solution**

1. Option A, évaluation puis offre : $\text{EMV}_A = 605$ k€. Option B, offre sans niveau 3 : $\text{EMV}_B = -30$ k€. Option C, ne pas répondre : $\text{EMV}_C = 0$ k€.

2. Le seuil vaut $p^{*} \approx 9{,}6\ \%$.

3. **Décision : option A.** Même avec une probabilité de gain trois fois plus prudente, 0,20, l'EMV reste positive : 125 k€. La décision ne se retourne que sous 9,6 %, très loin de l'estimation de 0,60.

::: demonstration

**Données.** Coût de l'évaluation 85 k€, coût de l'offre 30 k€, marge 1 200 k€, probabilité de gain $p = 0{,}60$.

**On cherche.** Les trois EMV, le seuil $p^{*}$ qui annule $\text{EMV}_A$, et l'EMV de A pour $p = 0{,}20$.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule l'espérance de chacune des trois options, qui couvrent tous les choix possibles.

**La formule.** On note $p$ la probabilité de gain, $M$ la marge, $C$ les coûts certains et $E$ l'EMV. Le seuil $p^{*}$ annule $E$ : on ajoute $C$, puis on divise par $M$, qui est positif.

$$E = p \times M - C \qquad p^{*} = \frac{C}{M}$$

**Cas A, évaluation puis offre.** Les coûts sont certains, la marge est pondérée par sa probabilité :

:::: calcul L'EMV de l'option A

- [3] L'EMV d'une branche vaut la marge pondérée moins les coûts certains : $\text{EMV} = p \times M - C$.
- [4] Les coûts certains s'ajoutent : $C = 85 + 30 = 115$ k€.
- [4] La branche « perdu » rapporte 0 k€ : elle n'ajoute rien à la marge pondérée.
- [2] On remplace :

  $$\text{EMV}_A = 0{,}60 \times 1\,200 - 115$$

- [4] On effectue le produit : $0{,}60 \times 1\,200 = 720$.
- [1] Résultat :

  $$\text{EMV}_A = 720 - 115 = 605 \text{ k€}$$

::::

**Cas B, offre sans niveau 3.** La candidature est disqualifiée, seul le coût de l'offre reste :

$$\text{EMV}_B = -30 \text{ k€}$$

**Cas C, ne pas répondre.** Rien n'est dépensé ni gagné :

$$\text{EMV}_C = 0 \text{ k€}$$

**Le seuil de rentabilité.** On remplace dans la formule du seuil :

$$p^{*} = \frac{115}{1\,200} \approx 0{,}096$$

**La robustesse.** Avec $p = 0{,}20$, l'EMV de A reste positive :

$$0{,}20 \times 1\,200 - 115 = 240 - 115 = 125$$

**Conclusion.** L'option A, avec 605 k€, domine B (−30 k€) et C (0 k€) ; elle reste la meilleure tant que la probabilité de gain dépasse 9,6 %.

:::

```python run
APPRAISAL_COST = 85
BID_COST = 30
MARGIN = 1200
WIN_PROBABILITY = 0.60
PRUDENT_PROBABILITY = 0.20

total_cost = APPRAISAL_COST + BID_COST
emv_appraisal = WIN_PROBABILITY * MARGIN - total_cost
emv_without_level = -BID_COST
emv_no_bid = 0
print(f"EMV A (évaluation + offre) : {emv_appraisal:.0f} k€")
print(f"EMV B (offre sans niveau 3) : {emv_without_level} k€")
print(f"EMV C (ne pas répondre) : {emv_no_bid} k€")
break_even = total_cost / MARGIN
print(f"seuil p* = {break_even:.3f}, soit {100 * break_even:.1f} %")
print(f"EMV A avec p = 0,20 : {PRUDENT_PROBABILITY * MARGIN - total_cost:.0f} k€")
```

![Dessin 7 : arbre de décision de l'exercice 7, le nœud « Tenter l'AO ? » porte trois branches. Faire l'appraisal (coût 115 k€) mène à un nœud chance d'espérance 605 k€ avec Gagné p = 0,60 : +1 200 k€ et Perdu p = 0,40 : 0 k€ ; répondre sans niveau 3 mène à −30 k€ ; renoncer à 0 k€.](img/ex3-arbre.svg)

**Sur le graphe.**

- **Nœud chance.** Il porte le calcul : $0{,}60 \times 1\,200 - 115 = 605$ k€.
- **Branche du milieu.** Sans le niveau exigé, les 30 k€ d'offre sont une dépense sans espérance : $\text{EMV}_B = -30$ k€.
- **Branche du bas.** Renoncer ne coûte rien, mais ne rapporte rien : $\text{EMV}_C = 0$.
- **Interprétation.** L'évaluation n'est pas un coût de conformité : c'est le prix d'entrée d'un marché dont la marge fait le reste.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Une équipe excellente travaille dans une organisation de niveau 1. Le client peut-il compter sur le niveau 3 ?
2. Un projet prévu pour 20 semaines en a pris 25. Quelle est son erreur, en pourcentage du délai prévu ?
3. Un fournisseur dit : « nous avons été évalués niveau 3 en 2020 ». Que demander ?
4. L'OTD passe de 64 % à 81 % juste après un changement de définition. Faut-il se réjouir ?
5. Cette question vient du cours Lean Six Sigma. Une machine a $\text{Cp} = 0{,}8$ et $\text{Cpk} = 0{,}8$. Un réglage suffit-il ?

**Solution**

1. **Non.** Le niveau de maturité note toute l'organisation. À revoir : [Capacité ou maturité](#capacite-ou-maturite-deux-mesures-differentes).
2. **25 %.** $(25 - 20)/20 = 0{,}25$. À revoir : [l'exemple travaillé](#exemple-travaille).
3. **Une évaluation en cours de validité.** Un benchmark vaut trois ans. À revoir : [L'évaluation](#l-evaluation-de-scampi-au-benchmark-appraisal).
4. **Non.** Aucune livraison n'est arrivée plus tôt. À revoir : le piège n°3 dans [Pièges classiques](#pieges-classiques).
5. **Non.** Elle est centrée mais trop dispersée. À revoir : [Lean Six Sigma](lean-six-sigma.md).

## L'essentiel

- La maturité note l'organisation, la capacité note une aire de pratique ; une seule aire en retard bloque le niveau de maturité.

  - $\boldsymbol{\text{maturité } 3 \iff \text{capacité } 3 \text{ dans chaque aire du niveau } 3}$

- La prévisibilité se mesure, elle ne se déclare pas : OTD et MAPE trahissent un « niveau papier ».

  - $\boldsymbol{\text{MAPE} = \frac{1}{n}\sum_{i=1}^{n}\left|\frac{d_i - \hat{d}_i}{\hat{d}_i}\right| \times 100\ \%}$

  - $\boldsymbol{\text{OTD} = \frac{\text{livraisons à l'heure}}{\text{livraisons totales}} \times 100\ \%}$

- L'écart de capacité convertit une ambition de maturité en effort chiffré et hiérarchisé.

  - $\boldsymbol{\text{écart} = \text{capacité requise} - \text{capacité constatée}}$

- Investir dans un niveau est une décision économique comme une autre : elle se chiffre avant de se lancer.

  - $\boldsymbol{\text{EMV} = p \times \text{marge} - \text{coût total}}$

  - $\boldsymbol{p^{*} = \frac{\text{coût total}}{\text{marge}}}$

- Image mentale : un restaurant. Au niveau 1, le plat dépend du cuisinier du jour. Au niveau 3, la recette est la même dans toutes les salles.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Situer une organisation sur l'échelle | Les niveaux de maturité et ce que le client obtient (dessin 1) | Ce que la méthode représente |
| Savoir ce qui change à chaque niveau | Estimation, revues, mesures, niveau par niveau | Les règles et les indicateurs |
| Distinguer capacité et maturité | Capacité 0 à 3 par aire ; maturité 0 à 5 pour l'organisation | Capacité ou maturité |
| Préparer une évaluation opposable | Benchmark appraisal (ex-SCAMPI A) : preuves et entretiens, validité 3 ans | L'évaluation |
| Détecter un niveau papier | Croiser l'OTD et la MAPE de terrain avec le niveau affiché | Les critiques |
| Mesurer la prévisibilité d'un fournisseur | MAPE et biais des écarts d'estimation | Exercice 3 |
| Prioriser l'effort d'avant-évaluation | Écart = requis − constaté, effort = écart × coût d'un point | Exercice 2 |
| Vérifier un niveau annoncé | Périmètre évalué, date, fin de validité | Exercice 4 |
| Annoncer un délai tenu 8 fois sur 10 | Délai estimé × huitième rapport réel / prévu sur dix | Exercice 5 |
| Savoir si une revue est rentable | Erreurs trouvées × (coût tard − coût tôt) > coût de la revue | Exercice 6 |
| Chiffrer la décision de se qualifier | EMV = p × marge − coût ; seuil p* = coût / marge | Exercice 7 |

# Ressources et liens

## Sources du cours

- [CMMI Institute (ISACA), *Levels of Capability and Performance* (en anglais)](https://cmmiinstitute.com/learning/appraisals/levels) : niveaux de capacité 0 à 3 et niveaux de maturité 0 à 5.
- [CMMI Institute (ISACA), *Types of CMMI Appraisals* (en anglais)](https://cmmiinstitute.com/learning/appraisals/types) : benchmark, sustainment, evaluation, validité et équipe.

## Vidéos et liens

- [CMMI Institute (ISACA), présentation du modèle (en anglais)](https://cmmiinstitute.com/cmmi)
- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
