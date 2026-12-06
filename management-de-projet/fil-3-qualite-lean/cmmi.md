---
titre: CMMI : l'échelle de maturité qui rend une organisation crédible
niveau: avance
tags: [industrie, cmmi, maturite]
ordre: 4
resume: Les cinq niveaux de maturité du CMMI et ce qui change concrètement à chacun (estimation, revues, mesures), la différence capabilité/maturité, l'évaluation SCAMPI et ses critiques : ce qu'un équipementier y gagne pour répondre à des appels d'offres.
---

> **Fil rouge 3 (qualité & Lean)** · **Référentiel : CMMI V3 (ISACA / CMMI Institute)** · **Vient de** : [Lean Six Sigma](lean-six-sigma.md) · **Sert à** : la gouvernance de portefeuille et les appels d'offres, où un niveau de maturité exigé décide de la qualification d'un fournisseur

# Ce que la méthode représente

## Pourquoi le CMMI existe

Dans les années 1980, le ministère de la défense américain sous-traite des programmes logiciels qui dérapent : retards, dépassements, qualité aléatoire. Le problème de l'acheteur n'est pas seulement le retard : c'est qu'il ne sait pas distinguer un fournisseur fiable d'un fournisseur chanceux. Le Software Engineering Institute de Carnegie Mellon construit alors une échelle (le CMM, 1991), devenue CMMI en 2002, réécrite en V2 (2018) puis V3 (2023) et aujourd'hui portée par ISACA.

La transposition industrielle est directe. Un équipementier aéronautique qui vend des petites séries ne peut pas faire inspecter chaque pièce par son client, ni l'inviter à suivre chaque programme. Le client veut juger **le système qui produit**, pas un produit isolé. Une référence client, un bilan technique flatteur ne disent rien de la capacité à répéter le succès l'année suivante, avec une autre équipe.

Le CMMI répond à ce problème par une promesse chiffrable : « voici comment nos processus produisent, et voici les preuves que c'est vrai partout, depuis assez longtemps ». C'est exactement ce qu'un appel d'offres aéronautique ou ferroviaire achète quand il écrit « niveau 3 exigé ».

::: facile
Un client achète un travail difficile à vérifier.
Il veut savoir si l'entreprise travaille bien.
Le CMMI (modèle de maturité) donne des preuves.
Il montre comment l'entreprise organise son travail.
:::

## Une échelle de maturité, pas une certification

Le CMMI est un modèle de pratiques, pas une certification : une évaluation note une organisation à une date donnée, elle ne délivre pas un diplôme permanent. Le modèle décrit des comportements observables, pas des documents à produire.

Le même modèle se lit de deux façons. La représentation par **niveaux de maturité** (1 à 5) note l'organisation entière ; c'est celle que les appels d'offres utilisent. La représentation par **niveaux de capabilité** (0 à 3) note une aire de pratique isolée ; c'est celle dont un PMO se sert pour bâtir une feuille de route. Un niveau de maturité ne se « passe » pas comme un examen : il se démontre par des preuves datées et des entretiens, sur l'ensemble des projets du périmètre évalué.

::: facile
Le modèle donne une note de 1 à 5.
Cette note s'appelle le **niveau de maturité**.
La note vaut pour une date donnée.
Il faut la vérifier de nouveau plus tard.
:::

## De l'artisanat au processus mesuré

L'échelle se lit comme une histoire de prévisibilité croissante : à chaque niveau, ce qui change pour le client, c'est ce qu'il peut exiger de l'organisation avant même de signer.

```mermaid
flowchart TB
    A["Niveau 1<br/>Initial : héros<br/>et bricolage"] --> B["Niveau 2<br/>Géré : chaque projet<br/>est piloté"]
    B --> C["Niveau 3<br/>Défini : l'organisation<br/>a un socle commun"]
    C --> D["Niveau 4<br/>Quantitativement géré<br/>chiffres et prévisions"]
    D --> E["Niveau 5<br/>Optimisé : améliorer<br/>le processus lui-même"]
```

![Échelle de maturité CMMI : cinq marches montent du niveau 1 Initial (gris) au niveau 5 Optimisé (vert) ; au-dessus de chaque marche, ce que le client obtient : rien n'est garanti au niveau 1, des projets pilotés au niveau 2, des pratiques communes au niveau 3, des chiffres fiables au niveau 4, des défauts qui baissent chaque année au niveau 5.](img/maturite-echelle.svg)

Sur le dessin 1, chaque marche porte ce que le client peut mettre dans son contrat. Au niveau 1, il ne peut rien exiger : chaque projet est un pari sur des personnes. Au niveau 2, il peut demander des points d'avancement sérieux. Au niveau 3, il peut exiger que le fournisseur prouve des pratiques communes. Au niveau 4, il obtient des prévisions assorties d'intervalles calculés. Au niveau 5, il obtient une tendance : les défauts baissent d'une année sur l'autre de façon mesurée.

> **À retenir** : le CMMI ne note pas des documents, il note la manière stable dont une organisation produit ; à chaque niveau, ce qui change est la prévisibilité que le client peut contractuellement attendre.

::: facile
Au niveau 1, chaque projet dépend des personnes.
Plus le niveau monte, plus le travail est prévisible.
Au niveau 5, l'entreprise mesure et améliore sans arrêt.
Le client peut alors exiger plus dans son contrat.
:::

# Les règles et les indicateurs

## Niveau 1 — Initial : le succès dépend des héros

Le niveau 1 décrit une absence, pas des pratiques. L'estimation se fait au doigt mouillé, avec des erreurs qui dépassent couramment ±40 % du délai annoncé. Les revues ont lieu quand un problème explose ; personne ne sait qui décide ni sur quel critère. Les mesures n'existent pas avec une définition stable : le planning est une intention, et l'OTD (taux de livraisons à l'heure) n'est même pas calculable, car « à l'heure » change de sens selon qui répond.

**Ce que cela représente.** Une organisation niveau 1 livre un programme parfaitement et le suivant en retard de quatre mois, avec les mêmes personnes. Le client qui signe au niveau 1 achète un ticket de loterie : le dessin 1 le montre en première marche, sans rien de contractuel au-dessus.

## Niveau 2 — Géré : chaque projet est piloté

Le premier saut crée des pratiques de gestion projet par projet. L'estimation se fait par analogie avec des projets passés, avec des erreurs qui descendent vers ±25 %. Les revues de jalons ont des critères d'entrée et de sortie écrits, et des relevés de décisions. Les mesures de base existent : OTD, coût final contre budget. L'échec prévenu est la **dérive silencieuse** : on s'aperçoit en cours de route qu'on est en retard, pas à la livraison.

**Ce que cela représente.** Le niveau 2 rend chaque projet lisible individuellement, mais deux projets de la même organisation appliquent deux processus différents : leurs mesures ne se comparent pas, et ce qui a marché sur l'un ne se reproduit pas sur l'autre. La connaissance reste dans les têtes, elle part avec les partants.

## Niveau 3 — Défini : l'organisation a un socle commun

Au niveau 3, les processus cessent d'être l'affaire de chaque chef de projet : l'organisation a un standard, que chaque projet adapte de façon documentée (le *tailoring*). L'estimation devient paramétrique — taille, complexité, historique — et l'erreur descend vers ±15 %. Les revues sont les mêmes partout (exigences, conception, préparation des essais), avec des checklists communes. Les mesures ont des définitions uniques : l'OTD du projet A se compare à celle du projet B. L'échec prévenu est la **dépendance aux personnes** : quand un référent processus part, le processus reste.

**Ce que cela représente.** C'est le niveau qu'exigent la plupart des appels d'offres aéronautiques : il prouve que la performance n'est plus le fruit de héros mais d'un système qui survit aux départs. La preuve attendue n'est pas le manuel de processus, c'est l'application du standard sur tous les projets du périmètre.

## Niveau 4 — Quantitativement géré : le processus parle en chiffres

Les mesures du niveau 3 deviennent un pilotage statistique : cartes de contrôle, capabilité Cp et Cpk — les outils de Six Sigma du chapitre précédent, appliqués aux processus de gestion eux-mêmes et non plus seulement aux caractéristiques produit. L'estimation produit des intervalles calculés à partir de la dispersion observée : « ±10 %, et voici la donnée qui le justifie ». Les revues se déclenchent sur seuil : un écart de planning qui sort de la « voix du processus » convoque la revue, sans attendre le jalon.

**Ce que cela représente.** Le changement décisif : on **prévoit** le résultat d'un projet en cours au lieu de le constater. Un client niveau 4 peut demander « où serez-vous dans dix semaines, avec quel intervalle de confiance ? » et obtenir une réponse qui a déjà fait ses preuves.

## Niveau 5 — Optimisé : améliorer le processus lui-même

Le niveau 5 attaque les causes communes : chaque défaut significatif déclenche une analyse causale (aire CAR), la correction modifie le standard de l'organisation, et l'effet est mesuré grâce au niveau 4. Les modèles d'estimation se recalibrent en continu ; une partie des revues est remplacée par des contrôles automatisés ; l'objectif « −20 % de défauts de conception par an » est tenu parce qu'il s'appuie sur la mesure statistique du niveau 4.

**Ce que cela représente.** Un niveau 4 améliore des projets ; un niveau 5 améliore l'organisation qui fait les projets. La différence se voit dans les chiffres annuels : au niveau 4, la dispersion se maintient ; au niveau 5, la moyenne et la dispersion baissent ensemble, année après année.

## Les aires de pratique : ce que l'évaluation regarde

CMMI V3 organise le modèle en aires de pratique regroupées en quatre catégories : **Faire** (construire le produit), **Gérer** (piloter), **Permettre** (outiller l'organisation) et **Améliorer** (progresser). Pour un niveau 3, les aires qu'un équipementier doit démontrer en pratique incluent : EST (estimer), RDM (développer et gérer les exigences), TS (solution technique), VER et VAL (vérifier et valider), IPM (intégrer la gestion de projet), RSK (gérer les risques), MPM (mesurer la performance), CAR (analyser les causes), GOV (gouverner) et PII (infrastructure d'implémentation).

Le point-clé pour l'évaluation : chaque aire se démontre par des pratiques réellement mises en œuvre, datées, sur l'ensemble du périmètre. Un registre de mesures tenu par une seule personne motivée ne prouve pas MPM ; un registre tenu par chaque chef de projet, oui.

## Capabilité ou maturité : deux mesures différentes

La **capabilité** note une aire de pratique isolée, de 0 (incomplète) à 3 (définie, adaptée et mesurée). La **maturité** note l'organisation entière : atteindre le niveau de maturité 3 suppose que toutes les aires attendues à ce niveau sont démontrées. La confusion coûte cher en appel d'offres : une équipe brillante en estimation (capabilité 3 sur EST) ne rend pas l'organisation mature, car ses exigences (RDM) et ses revues (VER) ne suivent pas — et le programme dérape quand même.

![Deux panneaux. À gauche, la capabilité : une échelle verticale de 0 Incomplet à 3 Défini porte trois aires de pratique, CAR au niveau 3, EST au niveau 2, RDM au niveau 1. À droite, la maturité : une rangée de cinq cercles numérotés 1 à 5, Initial à Optimisé, avec le niveau 1 en surbrillance : RDM, resté au niveau 1, maintient toute l'organisation au niveau 1.](img/maturite-capabilite.svg)

**Ce que cela représente.** Le dessin 2 sépare les deux lectures du modèle. À gauche, chaque aire de pratique a son propre niveau : c'est l'outil de diagnostic du PMO, qui montre où investir. À droite, la maturité est une note unique : c'est l'outil du client, qui veut une promesse d'ensemble. On progresse aire par aire, on se fait évaluer organisation par organisation.

## L'évaluation : SCAMPI, devenu benchmark appraisal

L'évaluation officielle qui donne un niveau de maturité s'appelait SCAMPI A ; depuis CMMI V2, elle s'appelle **benchmark appraisal**. Les évaluations plus légères (classes B et C, aujourd'hui *evaluation* et *sustainment*) servent à se préparer ou à maintenir, mais seul le benchmark donne un niveau opposable à un client. La démarche : choix du périmètre (unités organisationnelles et projets évalués), plan d'évaluation, collecte des preuves (artefacts plannings, relevés de décisions, registres de mesures — et entretiens des équipes), consolidation des constats, notation par un *lead appraiser* accrédité, rapport. Le niveau obtenu vaut trois ans, avec un point de suivi annuel.

![Déroulement d'une évaluation en cinq boîtes enchaînées : choix du périmètre (2 semaines), plan d'évaluation (1 semaine), collecte des preuves, artefacts et entretiens (4 à 6 semaines), consolidation (2 semaines), notation et rapport (1 semaine) ; une flèche courbe rappelle que le niveau vaut 3 ans avant réévaluation.](img/appraisal-deroulement.svg)

**Ce que cela représente.** Le dessin 3 montre que l'essentiel du travail est la collecte de preuves, pas la préparation d'un dossier de synthèse. L'évaluateur cherche la mise en œuvre réelle : il croise un planning, un relevé de décisions et un entretien du chef de projet ; si les trois ne racontent pas la même histoire, l'aire n'est pas crédité. Sur l'exemple du chapitre, l'évaluation mobilise 25 entretiens et six semaines de preuves.

## Les critiques : certification-mania et « niveau 5 papier »

Trois reproches reviennent sur le terrain. D'abord la **certification-mania** : le niveau est devenu un sésame commercial, certains cabinets vendent « un niveau 3 en six mois », et l'investissement sert l'argument de vente plus que la performance. Ensuite le **niveau papier** : des processus documentés, audités, mais non appliqués — l'évaluation a regardé des projets vitrine préparés pour l'occasion. Enfin le **modèle incomplet** : le CMMI ne dit rien du talent produit ni du prix ; un fournisseur niveau 5 peut perdre un marché contre un niveau 2 qui conçoit mieux et moins cher.

Contre-exemple chiffré : un fournisseur affiche « niveau 3 » avec 100 % de ses processus documentés, mais son OTD de l'année reste à 58 % et sa MAE (erreur moyenne d'estimation) à 31 %. Un client aéronautique sérieux ne lit pas le certificat : il demande l'OTD et la MAE sur trois ans, et l'écart entre le niveau affiché et les mesures de terrain se voit en dix minutes. La parade au niveau papier est là : ne jamais séparer le niveau de maturité des indicateurs de prévisibilité qu'il est censé garantir.

| Terme | Signification | Exemple de terrain |
|---|---|---|
| Maturité (1 à 5) | Niveau de l'organisation entière | « L'AO exige le niveau 3 » |
| Capabilité (0 à 3) | Niveau d'une aire de pratique isolée | « Notre estimation vaut 2 » |
| Aire de pratique | Domaine de pratiques attendues (EST, RDM, MPM…) | RDM couvre les exigences développées et gérées |
| Tailoring | Adaptation documentée du standard à un projet | Le projet « petites séries » adapte les revues |
| Benchmark appraisal | Évaluation officielle qui donne un niveau (ex-SCAMPI A) | Validité de 3 ans, point de suivi annuel |
| Lead appraiser | Évaluateur accrédité qui signe la notation | Dirige l'équipe d'évaluation |
| OTD | Taux de livraisons à l'heure | 62 % avant le programme, 85 % après |
| MAE | Erreur moyenne absolue d'estimation | 34 % au départ, 12 % après |
| CAR | Analyse causale des défauts (aire du niveau 5) | Chaque défaut majeur déclenche une analyse |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Lean<br/>gaspillages et valeur"] --> K["Kaizen<br/>amélioration continue"]
    K --> S["Lean Six Sigma<br/>DMAIC et capabilité"]
    S --> C["CMMI<br/>maturité organisationnelle"]
    C --> G["Gouvernance de portefeuille<br/>et appels d'offres"]
```

Le CMMI est l'extension organisationnelle de Lean Six Sigma. Le DMAIC du chapitre précédent améliore **un processus à la fois**, avec des données ; la question que pose le CMMI est différente : « ces améliorations sont-elles installées **partout et pour toujours** ? ». Un chantier Six Sigma qui fait chuter les défauts d'une ligne ne vaut un niveau de maturité que si la méthode est devenue le standard de toutes les lignes, avec des mesures définies pareil et tenues dans le temps. Les outils, eux, sont les mêmes : les cartes de contrôle et le Cp/Cpk de Six Sigma sont exactement ce que le niveau 4 du CMMI attend sur les processus de gestion.

Pour la suite, le CMMI sert en texte à deux usages. En **gouvernance**, un PMO utilise les niveaux de capabilité pour bâtir sa feuille de route d'amélioration et justifier ses budgets de progression. Dans les **appels d'offres** des secteurs régulés (aéronautique, ferroviaire, défense), le niveau exigé est une condition de qualification : sans lui, la candidature n'est même pas ouverte. Le maillon suivant de la progression, la gouvernance de portefeuille, suppose précisément cette capacité à décrire et mesurer ses processus pour arbitrer entre eux.

# Exemple travaillé

AéroParts, équipementier aéronautique de 400 personnes, veut répondre à un appel d'offres de petites séries qui exige le niveau de maturité 3. Voici les deux années de la transformation, chiffrées.

**Étape 1 — Établir la situation de départ.** Sur les 100 livraisons des douze derniers mois, 62 sont à l'heure. Sur les quatre derniers programmes, l'écart entre délai prévu et délai réel donne une erreur moyenne de 34 % : un client qui signe pour 30 semaines doit prévoir 40. Ces deux chiffres sont la ligne de base du programme.

$$\text{OTD} = \frac{62}{100} \times 100 \ \%= 62 \ \%$$

**Étape 2 — Définir le socle commun.** Trois référents processus (*process owners*) écrivent le standard : estimation paramétrique (taille, complexité, historique des programmes), revues de jalons avec checklists communes, définitions de mesures uniques (OTD, écart d'estimation, taux de défauts). Chaque projet en cours applique le standard avec un tailoring d'une page. Six mois.

**Étape 3 — Mesurer la prévisibilité.** Chaque trimestre, on calcule la MAE sur les programmes clôturés du trimestre. Le calcul exécutable ci-dessous reprend les écarts d'estimation de chaque programme, en pourcentage du délai prévu.

```python run
# Erreur d'estimation par trimestre (AéroParts), en % du délai prévu
erreurs = {
    "T1": [40, 28, 33, 35],
    "T2": [36, 27, 31, 30],
    "T3": [31, 24, 28, 25],
    "T4": [25, 21, 23, 19],
    "T5": [21, 18, 20, 17],
    "T6": [17, 15, 16, 16],
    "T7": [14, 12, 13, 13],
    "T8": [12, 13, 11, 12],
}
for t, e in erreurs.items():
    print(t, "MAE =", round(sum(e) / len(e), 1), "%")
```

La MAE du premier trimestre vaut 34 %, celle du dernier 12 % : l'erreur d'estimation est divisée par près de trois. ✓ L'ordre de grandeur se vérifie : 12 % d'incertitude sur un programme de 30 semaines, cela fait 3,6 semaines de réserve, qu'un client aéronautique absorbe dans ses fenêtres d'assemblage.

![Courbe de la MAE d'estimation d'AéroParts sur huit trimestres : 34 %, 31 %, 27 %, 22 %, 19 %, 16 %, 13 %, 12 %, avec la cible à 15 % (ligne verte pointillée) franchie au premier tiers du septième trimestre, et le marqueur vertical « niveau 3 opérationnel » entre T4 et T5.](img/exemple-mae.svg)

**Sur le graphe.** la MAE passe de 34 % à 12 %, soit une division par $34/12 \approx 2{,}8$. La cible de 15 % est franchie entre T6 (16 %) et T7 (13 %) : $\frac{16 - 15}{16 - 13} = 0{,}33$, donc au premier tiers du T7. Le marqueur « niveau 3 opérationnel » (entre T4 et T5) situe le moment où le socle commun est appliqué à tous les programmes en cours ; la baisse régulière dès T2 correspond aux programmes déjà lancés sous le nouveau standard d'estimation.

**Étape 4 — Passer l'évaluation.** Six semaines de préparation des preuves, 25 entretiens, notation par le lead appraiser : niveau de maturité 3 obtenu sur l'ensemble des unités qui répondent à l'AO, pas seulement sur les deux projets vitrine. L'OTD de l'année suivante monte de 62 % à 85 % : c'est cette valeur, plus que le certificat, qui crédibilise l'offre.

# Pièges classiques

> **Piège classique** : viser le niveau, pas les pratiques. Un équipementier obtient son « niveau 3 » en cinq mois avec un dossier de processus impeccable ; au premier programme suivant, l'OTD reste à 58 % et la MAE à 31 %. Le client, qui a acheté une promesse de prévisibilité, découvre l'écart au premier jalon. Détection : comparez le niveau affiché aux mesures de terrain (OTD, MAE sur trois ans) ; si les mesures n'ont pas bougé, le niveau est du papier.

> **Piège n°2** : confondre capabilité et maturité. Une équipe estime à ±8 % (capabilité 3 sur EST) dans une organisation niveau 1 : son programme est prévu pour 20 semaines et en prend 34, parce que les exigences (RDM) et les revues (VER) ne suivent pas. Détection : si la prévision ne tient qu'à l'échelle d'une équipe, l'écart entre sa note d'aire et le niveau de l'organisation mesure le risque que le client supporte.

> **Piège n°3** : gonfler les mesures avant l'évaluation. Trois semaines avant l'appraisal, la définition de « à l'heure » devient « à cinq jours près » : l'OTD passe de 64 % à 81 % sans une seule livraison plus rapide. L'évaluateur croise le registre de livraisons avec les plannings de projet et les entretiens : l'incohérence se voit en une heure, et c'est la crédibilité de toutes les aires qui tombe avec elle. Détection : toute mesure dont la définition change juste avant une évaluation est suspecte.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Mesurer la prévisibilité d'un fournisseur « niveau 2 »

Un fournisseur déclare être au niveau 2. Sur huit programmes clos, vous relevez le délai prévu et le délai réel, en semaines :

| Programme | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 |
|---|---|---|---|---|---|---|---|---|
| Prévu | 20 | 32 | 14 | 26 | 18 | 40 | 24 | 30 |
| Réel | 25 | 26 | 20 | 23 | 24 | 48 | 19 | 34 |

1. Calculez l'écart signé de chaque programme, en pourcentage du délai prévu.
2. Calculez la MAE du fournisseur.
3. Combien d'erreurs tiennent dans ±25 % ? Et dans ±10 %, l'ordre de grandeur attendu d'un niveau 4 ?
4. La déclaration « niveau 2 » est-elle cohérente avec ces données ?

**Solution.**

1. Chaque écart vaut $\frac{d_i - \hat{d}_i}{\hat{d}_i}$ : P1 $\frac{25 - 20}{20} = +25{,}0\ \%$ ; P2 $-18{,}8\ \%$ ; P3 $+42{,}9\ \%$ ; P4 $-11{,}5\ \%$ ; P5 $+33{,}3\ \%$ ; P6 $+20{,}0\ \%$ ; P7 $-20{,}8\ \%$ ; P8 $+13{,}3\ \%$.

2. La MAE est la moyenne des valeurs absolues :

$$\text{MAE} = \frac{25{,}0 + 18{,}8 + 42{,}9 + 11{,}5 + 33{,}3 + 20{,}0 + 20{,}8 + 13{,}3}{8} = \frac{185{,}6}{8} = 23{,}2 \ \%$$

3. Dans ±25 % : P1, P2, P4, P6, P7, P8, soit 6 programmes sur 8, c'est-à-dire 75 %. Dans ±10 % : aucun. ✓ Cohérence : les erreurs signées se compensent en partie (le fournisseur n'est pas systématiquement optimiste), mais leur amplitude est forte.

4. Oui : une MAE de 23 %, entre les ±25 % attendus du niveau 2 et les ±10 % du niveau 4, et des mesures par projet (pas de définition commune nécessaire pour ce calcul) décrivent bien un niveau 2 honnête. Un fournisseur qui déclarait le niveau 4 avec ces chiffres serait en « niveau papier ».

![Histogramme des écarts d'estimation signés des huit programmes de l'exercice 1 : +25,0 %, −18,8 %, +42,9 %, −11,5 %, +33,3 %, +20,0 %, −20,8 %, +13,3 %, avec les lignes de repère ±25 % pointillées ; la MAE vaut 23,2 % et aucune erreur ne tient dans ±10 %.](img/ex1-ecarts.svg)

**Sur le graphe.** les barres bleues (retards) et oranges (avances) s'équilibrent à peu près autour de zéro : 4 retards pour 4 avances, donc pas de biais systématique. Mais trois barres dépassent la ligne des ±25 % (P1 à la limite, P3 et P5), et aucune ne reste dans ±10 % : c'est l'image d'un processus piloté projet par projet, sans dispersion maîtrisée.

## Exercice 2 — Choisir les aires à renforcer avant le niveau 3

Avant de lancer l'évaluation, un diagnostic interne note la capabilité constatée de six aires de pratique, de 0 à 3. Pour viser le niveau de maturité 3, chaque aire doit atteindre la capabilité 2. Le diagnostic donne : EST 1, RDM 0, MPM 1, VER 1, CAR 2, IPM 0. Le coût d'effort est estimé à 15 jours-homme par point d'écart.

1. Calculez l'écart de chaque aire (capabilité requise moins capabilité constatée).
2. Calculez l'effort total en jours-homme.
3. Quelles aires traiter en premier, et avec quel effort ?

**Solution.**

1. L'écart vaut $\text{écart} = \text{requis} - \text{constaté}$ : EST $2 - 1 = 1$ ; RDM $2 - 0 = 2$ ; MPM $2 - 1 = 1$ ; VER $2 - 1 = 1$ ; CAR $2 - 2 = 0$ ; IPM $2 - 0 = 2$.

2. L'écart total vaut $1 + 2 + 1 + 1 + 0 + 2 = 7$ points, donc :

$$\text{effort} = 7 \times 15 = 105 \ \text{jours-homme}$$

3. RDM et IPM portent chacune un écart de 2, soit 30 jours-homme : ce sont elles qui décident de la date d'évaluation. ✓ Vérification par somme : $30 + 30 + 15 + 15 + 0 + 15 = 105$ jours-homme, on retrouve le total. CAR, déjà à 2, ne coûte rien : c'est le seul point où l'organisation a déjà institutionnalisé une pratique.

![Barres horizontales des écarts de capabilité pour six aires de pratique : EST 1, RDM 2, MPM 1, VER 1, CAR 0, IPM 2 ; les barres d'écart 2 (RDM, IPM) sont en orange et marquent la priorité, les autres en bleu ; l'effort total vaut 105 jours-homme.](img/ex2-gaps.svg)

**Sur le graphe.** les deux barres oranges (RDM et IPM) représentent à elles seules 60 des 105 jours-homme, soit 57 % de l'effort : le chemin critique de la mise à niveau passe par les exigences et l'intégration de projet, pas par l'analyse des causes, déjà au niveau requis.

## Exercice 3 — Faut-il investir dans l'évaluation ? (exercice pivot : décision)

AéroParts est au niveau 2, prêt à tenter le benchmark appraisal (coût 85 k€, trois mois de délai). L'appel d'offres aéronautique exige le niveau 3 pour qualifier la candidature ; la marge espérée du programme est de 1 200 k€, la probabilité de gain avec un niveau 3 démontré est estimée à 0,60, le coût de préparation de l'offre est de 30 k€. Sans niveau 3, la candidature est disqualifiée (les 30 k€ sont perdus). Une troisième option consiste à ne pas répondre.

1. Calculez l'espérance de gain (EMV) de chaque option.
2. Calculez la probabilité de gain en dessous de laquelle l'appraisal n'est plus rentable.
3. Décidez, et testez la robustesse de la décision.

**Solution.**

1. Option A, faire l'appraisal puis l'offre : le coût total vaut $85 + 30 = 115$ k€, porté par la branche.

$$\text{EMV}_{A} = 0{,}60 \times 1\,200 - 115 = 720 - 115 = 605 \ \text{k€}$$

Option B, répondre sans niveau 3 : candidature disqualifiée, $\text{EMV}_{B} = -30$ k€. Option C, ne pas répondre : $\text{EMV}_{C} = 0$ k€.

2. Le seuil de rentabilité de l'option A est la probabilité qui annule son EMV :

$$p^{*} = \frac{115}{1\,200} = 0{,}096 \approx 9{,}6 \ \%$$

3. **Décision : option A**, faire l'appraisal et répondre, avec un gain espéré de 605 k€ contre −30 k€ et 0 k€ pour les deux autres options. Robustesse : même avec une probabilité de gain trois fois plus prudente, $0{,}20 \times 1\,200 - 115 = 125$ k€, l'option A reste la meilleure ; la décision ne se retourne que si la probabilité de gain tombe sous 9,6 %, très loin de l'estimation de 0,60. ✓

![Arbre de décision de l'exercice 3 : le nœud « Tenter l'AO ? » porte trois branches. Faire l'appraisal (coût 115 k€) mène à un nœud chance d'espérance 605 k€ avec Gagné p = 0,60 : +1 200 k€ et Perdu p = 0,40 : 0 k€ ; répondre sans niveau 3 mène à −30 k€ ; renoncer à 0 k€.](img/ex3-arbre.svg)

**Sur le graphe.** le nœud chance concentre le calcul : l'espérance de 605 k€ compare 720 k€ de marge pondérée à 115 k€ de coûts certains. La branche du milieu montre le piège de la « réponse quand même » : sans le niveau exigé, les 30 k€ d'offre sont une dépense sans espérance. C'est le cas d'école de l'équipementier : l'appraisal n'est pas un coût de conformité, c'est le prix d'entrée d'une loterie dont la marge fait le reste.

# Ce qu'il faut retenir

- La maturité note l'organisation, la capabilité note une aire de pratique ; confondre les deux fait payer des niveaux qui ne protègent rien.

  - **Maturité 3 = chaque aire attendue est démontrée au niveau de capabilité requis**
- La prévisibilité se mesure, elle ne se déclare pas : OTD et MAE sont les indicateurs qui trahissent un « niveau papier ».

  - $\boldsymbol{\text{MAE} = \frac{1}{n}\sum_{i=1}^{n}\left|\frac{d_i - \hat{d}_i}{\hat{d}_i}\right|}$

  - $\boldsymbol{\text{OTD} = \frac{\text{livraisons à l'heure}}{\text{livraisons totales}} \times 100 \ \%}$
- L'écart de capabilité convertit une ambition de maturité en effort chiffré et hiérarchisé.

  - $\boldsymbol{\text{écart} = \text{capabilité requise} - \text{capabilité constatée}}$
- Investir dans un niveau est une décision économique comme une autre : elle se chiffre avant de se lancer.

  - $\boldsymbol{\text{EMV} = p \times \text{marge} - \text{coût total}}$

  - $\boldsymbol{p^{*} = \frac{\text{coût total}}{\text{marge}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Situer une organisation sur l'échelle | Les 5 niveaux et ce que le client obtient (dessin 1) | Ce que la méthode représente |
| Savoir ce qui change à chaque niveau | Estimation, revues, mesures, niveau par niveau | Les règles et les indicateurs |
| Distinguer capabilité et maturité | Capabilité 0-3 par aire ; maturité 1-5 pour l'organisation | Capabilité ou maturité |
| Préparer une évaluation opposable | Benchmark appraisal (ex-SCAMPI A) : preuves + entretiens, validité 3 ans | L'évaluation |
| Détecter un niveau papier | Croiser OTD et MAE de terrain avec le niveau affiché | Les critiques |
| Mesurer la prévisibilité d'un fournisseur | MAE des écarts d'estimation | Exercice 1 |
| Prioriser l'effort d'avant-évaluation | Écart = requis − constaté, effort = écart × coût unitaire | Exercice 2 |
| Chiffrer la décision de se qualifier | EMV = p × marge − coût ; seuil p* = coût / marge | Exercice 3 |

# Ressources et liens

- [CMMI maturity levels explained (YouTube)](https://www.youtube.com/results?search_query=CMMI+maturity+levels+explained)
- [CMMI benchmark appraisal SCAMPI (YouTube)](https://www.youtube.com/results?search_query=CMMI+benchmark+appraisal+SCAMPI+explained)
- [CMMI et appels d'offres aéronautiques (YouTube)](https://www.youtube.com/results?search_query=CMMI+niveau+3+a%C3%A9ronautique+appels+d%27offres)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
