---
id: Timmy-IND-ATE-AFON-001
titre: De la fonction de service à la fonction technique
niveau: intermediaire
classe: BAC+2
tags: [but-gmp, analyse-fonctionnelle, fonction-technique, constituants, matrice-de-contribution]
ordre: 1
resume: Une fois la solution choisie, le concepteur regarde le produit de l'intérieur. Il le découpe en constituants, décrit les fonctions techniques qui assurent chaque fonction de service, les code, puis vérifie dans une matrice de contribution qu'aucune fonction n'est oubliée et qu'aucun constituant n'est inutile. Il contrôle enfin que la solution tient les niveaux du cahier des charges, avec leur marge.
---

> **Fil rouge 2 (analyse fonctionnelle technique)** · **Référentiel : normes françaises (NF) reprenant des normes européennes (EN), NF EN 1325 (vocabulaire du management par la valeur) et NF EN 16271 (expression fonctionnelle du besoin)** · **Vient de** : [Le cahier des charges fonctionnel](../fil-1-analyse-besoin/cahier-des-charges-fonctionnel.md) · **Sert à** : [Le diagramme FAST (Function Analysis System Technique)](diagramme-fast.md), [Cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » (apprentissage critique « Situer les éléments d'un système simple et leurs interactions, dans l'espace, dans le temps ») et niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En respectant les exigences d'un cahier des charges » ; ressource R1.04 « Ingénierie de construction mécanique » ; référentiel du métier : NF EN 1325 et NF EN 16271

# Ce que la méthode représente

## Le problème : la solution est choisie, il faut la comprendre

AeroRive a dépouillé les offres de son cahier des charges fonctionnel (CdCF). Elle a retenu l'offre B, un robot polyarticulé, de valeur $V \approx 2{,}68$ contre $2{,}51$ pour le palettiseur à couches. L'intégrateur livre maintenant un dossier de vingt pages : robot, préhenseur, convoyeur, automate, grillage.

Le responsable des méthodes doit relire ce dossier. Deux questions l'occupent. Chaque fonction du CdCF est-elle assurée par une pièce précise ? Chaque pièce achetée sert-elle à quelque chose ?

Pour y répondre, il faut changer de regard. Le fil 1 décrivait ce que le produit fait pour ses utilisateurs. Ce cours décrit comment la solution le fait, constituant par constituant.

::: facile
L'usine a choisi une machine : un **robot**.
Le fournisseur décrit toutes les pièces de la machine.
Le technicien relit cette description.
Il vérifie que chaque besoin a sa **pièce**.
Il vérifie aussi que chaque pièce sert à un besoin.
:::

## Deux points de vue sur le même produit

L'**analyse fonctionnelle externe** est celle du fil 1. Elle adopte le point de vue de l'utilisateur. Le produit y est une boîte fermée, reliée au milieu extérieur par des fonctions de service.

L'**analyse fonctionnelle interne**, ou analyse fonctionnelle technique, adopte le point de vue du concepteur. Elle commence une fois la solution choisie. Elle ouvre la boîte et décrit les actions des constituants entre eux.

- **Externe.** On parle de cartons, de cariste, de filmeuse, d'ambiance chargée de poussières d'emballage : ce qui entoure le produit.
- **Interne.** On parle de ventouses, de vide, de butée, de recette de l'automate : ce qui compose le produit.
- **Le lien.** Chaque fonction de service se réalise par une ou plusieurs fonctions techniques. Ce cours vous apprend à écrire ce lien, puis à le contrôler.

::: facile
Il y a 2 façons de regarder une machine.
De l'extérieur, on regarde ce qu'elle fait pour les **utilisateurs**.
De l'intérieur, on regarde comment ses **pièces** travaillent ensemble.
Le concepteur relie ces 2 regards.
:::

## Fonction technique, constituant, solution constructive

Le vocabulaire du management par la valeur, fixé par NF EN 1325, distingue deux sortes de fonctions. Le cours en garde le sens usuel en bureau d'études.

- **Fonction technique (FT).** Action interne au produit, d'un constituant sur un autre constituant, choisie par le concepteur pour assurer une fonction de service. Exemple : « créer le vide dans les ventouses ».
- **Constituant.** Partie du produit qui assure une ou plusieurs fonctions techniques : un composant acheté, un sous-ensemble, un logiciel.
- **Solution constructive.** La façon concrète de réaliser une fonction technique, avec ses technologies. Exemple : « générateur de vide à effet Venturi alimenté en air à 6 bar ».

Une fonction de service n'existe que pour l'utilisateur. Une fonction technique dépend de la solution choisie. Avec le palettiseur à couches, les fonctions de service resteraient les mêmes, mais pas les fonctions techniques.

::: facile
Une **fonction technique** est une action à l'intérieur de la machine.
Le concepteur la choisit.
Un **constituant** est une partie de la machine.
La **solution** dit avec quelle technique on réalise l'action.
:::

## Le produit vu comme un système de constituants

Un **système** est un ensemble de constituants reliés entre eux. Ce sont eux, tous ensemble, qui assurent les fonctions de service : aucun ne les assure seul. Le robot sans préhenseur ne saisit rien ; le préhenseur sans air comprimé ne tient rien.

La cellule robotisée de palettisation compte neuf constituants, ou groupes de constituants. Le dessin de la règle 2 les place dans l'atelier. On les liste dans l'ordre où le carton les rencontre, puis les constituants de commande et de protection.

::: facile
La cellule est un **système**.
Ses parties travaillent ensemble.
Le robot seul laisse les cartons sur le convoyeur.
Il lui faut aussi un **préhenseur** et de l'air comprimé.
:::

# Les règles et les outils

## Règle 1 — Partir des fonctions de service du cahier des charges

L'analyse interne ne repart pas de zéro. Elle reprend la liste des [fonctions de service](../fil-1-analyse-besoin/fonctions-de-service.md) du CdCF, avec leurs critères et leurs niveaux. Pour la cellule, ce sont les trois fonctions principales (FP) et les dix fonctions contraintes (FC) du fil 1.

| Code | Fonction de service (fil 1) |
|---|---|
| FP1 (fonction principale) | Constituer des palettes européennes (EUR) à partir des cartons de la ligne 3. |
| FP2 (fonction principale) | Permettre au cariste d'évacuer les palettes pleines. |
| FP3 (fonction principale) | Transmettre les palettes pleines à la filmeuse. |
| FC1 (fonction contrainte) | Permettre à l'opérateur de conditionnement de conduire la palettisation. |
| FC2 (fonction contrainte) | Permettre au technicien de maintenance d'entretenir le poste. |
| FC3 (fonction contrainte) | S'adapter au convoyeur amont de la ligne 3. |
| FC4 (fonction contrainte) | Utiliser l'énergie électrique 400 V triphasé. |
| FC5 (fonction contrainte) | Résister à l'ambiance de l'atelier (poussières d'emballage, 5 à 30 °C). |
| FC6 (fonction contrainte) | Protéger les personnes présentes autour du poste. |
| FC7 (fonction contrainte) | S'implanter sur le sol existant de l'atelier. |
| FC8 (fonction contrainte) | Accepter les deux formats de carton de la ligne 3. |
| FC9 (fonction contrainte) | Permettre le nettoyage du poste par l'équipe de conditionnement. |
| FC10 (fonction contrainte) | Utiliser l'air comprimé à 6 bar. |

Le nombre de fonctions à couvrir vaut donc $n_F = 3 + 10 = 13$. Chacune devra trouver au moins un constituant à la règle 4.

## Règle 2 — Découper la solution en constituants

On découpe la solution en constituants assez gros pour être lisibles, assez fins pour qu'on sache qui fait quoi. Pour la cellule, on obtient neuf lignes.

1. **Convoyeur d'accumulation à rouleaux**, en fin de ligne 3, avec sa butée et son capteur de présence carton.
2. **Robot polyarticulé à 4 axes**, de charge utile 40 kg et de rayon d'action 2,4 m.
3. **Préhenseur à ventouses**, avec son générateur de vide à effet Venturi alimenté à 6 bar et son vacuostat, qui mesure le vide. Dans le venturi, l'air comprimé passe à grande vitesse et aspire l'air des ventouses.
4. **Deux postes de palettisation**, gauche et droit : le robot remplit l'un pendant qu'on évacue l'autre.
5. **Magasin de palettes vides.**
6. **Table de sortie à rouleaux** vers la filmeuse.
7. **Automate programmable (API)** : il commande la cellule et compte les cartons et les couches. Une recette par format lui donne le plan de palettisation.
8. **Pupitre opérateur.**
9. **Protections** : enceinte grillagée de 2 m, barrières immatérielles aux entrées et sorties de palettes, portillon de maintenance à interrupteur de sécurité, arrêt d'urgence, automate de sécurité. Une barrière immatérielle est un rideau de faisceaux lumineux : le robot s'arrête quand on le coupe.

![Cellule robotisée de palettisation vue de dessus, à l'échelle (barre de 1 m) : le convoyeur d'accumulation (bleu) amène les cartons jusqu'à la butée ; le robot à 4 axes (violet) atteint 2,4 m autour de son axe (cercle violet) et dépose les cartons sur le poste gauche ou le poste droit (vert), deux palettes EUR de 1 200 × 800 mm ; le magasin de palettes vides (brun) ; la table de sortie (orange) mène les palettes pleines vers la filmeuse ; l'enceinte grillagée (rouge), les barrières immatérielles et le portillon protègent les personnes ; l'automate et le pupitre (cyan) sont hors de l'enceinte.](img/ai-cellule.svg)

**Sur le schéma.**

- **Bande bleue.** Le convoyeur d'accumulation entre dans l'enceinte par le haut ; les cartons de 400 × 300 mm s'arrêtent sur la butée.
- **Cercle violet.** La zone atteinte par le robot, de rayon 2,4 m : la butée et les deux postes y sont tous inclus.
- **Rectangles verts.** Les deux postes, chacun une palette de 1 200 × 800 mm dont le centre est à 1,5 m de l'axe du robot.
- **Traits orange et pointillés rouges.** Les barrières immatérielles en sortie de poste et l'enceinte grillagée.
- **Interprétation.** Le dessin montre où sont les constituants ; il ne dit pas encore quelle fonction chacun assure.

**Ce que cela représente.**

- **Données.** Palette de longueur $L = 1{,}2$ m et de largeur $\ell = 0{,}8$ m, grand côté perpendiculaire au rayon ; centre à $d = 1{,}5$ m du robot ; rayon d'action $R = 2{,}4$ m.
- **Méthode.** Le coin le plus éloigné est à $d + \ell/2$ le long du rayon et à $L/2$ de côté. Le [théorème de Pythagore](../../mathematiques/fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) donne $r = \sqrt{(d + \ell/2)^2 + (L/2)^2}$.
- **Résultat.** $r = \sqrt{1{,}9^2 + 0{,}6^2} = \sqrt{3{,}97} \approx 1{,}99$ m, donc $r < R$.
- **Interprétation.** Vu de dessus, le robot atteint tout le poste, coin le plus éloigné compris, avec $R - r \approx 0{,}41$ m de réserve.

## Règle 3 — Écrire les fonctions techniques et les coder

Pour chaque fonction de service, on se demande : « Comment la solution l'assure-t-elle ? » Chaque réponse est une fonction technique. Elle s'écrit comme une fonction de service, par un verbe à l'infinitif suivi d'un complément.

On la code ensuite par niveaux.

- **Premier niveau.** FT1 (amener le carton), FT2 (saisir le carton), FT3 (déplacer et déposer), FT4 (fournir une palette vide), FT5 (compter et piloter) : l'ordre suit le flux du carton.
- **Second niveau.** FT11 (accumuler), FT12 (arrêter) et FT13 (détecter) détaillent FT1 ; FT21 (créer le vide), FT22 (maintenir) et FT23 (contrôler la prise) détaillent FT2. Le premier chiffre rappelle le parent.
- **Arrêt du découpage.** On s'arrête quand une fonction technique est assurée par un seul constituant, que l'on peut acheter ou dessiner.

![Codage des fonctions techniques de la fonction de service FP1, constituer des palettes EUR : FT1 amener le carton en position de prise (FT11 accumuler les cartons, FT12 arrêter le carton, FT13 détecter le carton), FT2 saisir le carton (FT21 créer le vide, FT22 maintenir le carton, FT23 contrôler la prise), FT3 déplacer et déposer le carton, FT4 fournir une palette vide, FT5 compter et piloter la palettisation ; chaque fonction technique de dernier niveau porte en gris le constituant qui l'assure.](img/ai-codage-ft.svg)

**Sur le schéma.**

- **Case bleue.** La fonction de service FP1, point de départ, écrite comme dans le CdCF.
- **Cases violettes.** Les cinq fonctions techniques de premier niveau, de FT1 à FT5, dans l'ordre du flux du carton.
- **Cases orange.** Le second niveau de FT1 et FT2, codé FT11 à FT13 et FT21 à FT23.
- **Texte gris.** Le constituant qui assure chaque fonction technique de dernier niveau.
- **Interprétation.** FP1 se répartit sur neuf fonctions techniques de dernier niveau ; c'est la plus chargée des fonctions de service.

Ce découpage en arbre sera mis en forme par le diagramme FAST (Function Analysis System Technique), au [cours suivant](diagramme-fast.md).

## Règle 4 — Tenir la matrice de contribution et ses deux contrôles

La **matrice de contribution**, ou tableau de correspondance, croise les constituants (en lignes) et les fonctions de service (en colonnes). On marque une case quand le constituant contribue à la fonction. On compte ensuite les marques de chaque ligne et de chaque colonne.

Deux contrôles en découlent.

- **Contrôle 1, par colonne.** Chaque fonction de service est assurée par au moins un constituant. Une colonne vide est une fonction oubliée : le CdCF ne sera pas tenu.
- **Contrôle 2, par ligne.** Chaque constituant sert au moins une fonction de service. Une ligne vide est un constituant payé pour rien, ou une fonction absente du CdCF.

On résume ces contrôles par deux **taux de couverture**, avec $n_F$ fonctions dont $n_{F,1}$ couvertes, et $n_C$ constituants dont $n_{C,1}$ utiles :

$$\tau_F = \frac{n_{F,1}}{n_F}$$

Le second taux s'écrit de la même manière pour les constituants :

$$\tau_C = \frac{n_{C,1}}{n_C}$$

La solution passe les deux contrôles quand $\tau_F = \tau_C = 1$, soit 100 %.

![Matrice de contribution de la cellule robotisée : 9 constituants en lignes, 13 fonctions de service en colonnes (FP1 à FP3 en bleu, FC1 à FC10 en vert) ; un disque marque chaque contribution, 29 au total. Chaque ligne a au moins un disque (de 1 pour le magasin de palettes vides à 6 pour l'automate) et chaque colonne aussi (de 1 pour FP3, FC1, FC3, FC6 et FC10 à 6 pour FP1).](img/ai-matrice.svg)

**Sur le schéma.**

- **Disques bleus.** Les contributions aux fonctions principales ; la colonne FP1 en compte 6, la plus remplie.
- **Disques verts.** Les contributions aux fonctions contraintes ; FC4, l'énergie électrique, touche 4 constituants.
- **Colonne « total ».** De 1 pour le magasin de palettes vides à 6 pour l'automate : aucune ligne à 0.
- **Ligne du bas.** Aucune colonne à 0 ; la somme des marques vaut 29.
- **Interprétation.** Les deux contrôles passent : la solution couvre les 13 fonctions avec 9 constituants, tous utiles.

**Ce que cela représente.**

- **Données.** $n_F = 13$ fonctions, toutes couvertes ; $n_C = 9$ constituants, tous utiles.
- **Méthode.** On applique les deux taux : $\tau_F = \dfrac{13}{13}$ et $\tau_C = \dfrac{9}{9}$.
- **Résultat.** $\tau_F = \tau_C = 1$, soit 100 %.
- **Interprétation.** La matrice ne montre ni oubli ni dépense inutile. Une colonne à 1, comme FC6, mérite pourtant un regard : cette fonction dépend d'un seul constituant.

## Règle 5 — Vérifier les niveaux du cahier des charges par la solution

La matrice dit qui assure chaque fonction. Elle ne dit pas si le niveau est atteint. On reprend donc les critères chiffrés du CdCF et l'on calcule ce que la solution offre.

Le premier critère est la cadence. Le **temps disponible par carton** $t_d$, en secondes, se déduit de la cadence $c_c$ en cartons par minute. Une minute dure 60 s et voit passer $c_c$ cartons ; chaque carton dispose donc de :

$$t_d = \frac{60}{c_c}$$

Le robot tient la cadence si son temps de cycle prise-dépose $t_c$ vérifie $t_c \leq t_d$. La **marge relative** mesure la réserve :

$$m = \frac{t_d - t_c}{t_d}$$

Le numérateur $t_d - t_c$ est la marge absolue, en secondes, que le diagramme FAST reprendra. La marge relative $m$ est sans unité : ne la confondez pas avec les masses $m_p$, $m_c$ et $m_g$ qui suivent.

**Ce que cela représente.**

- **Données.** $c_c = 20$ puis $24$ cartons/min ; $t_c = 2{,}2$ s par carton.
- **Méthode.** $t_d = \dfrac{60}{20} = 3$ s aujourd'hui et $t_d = \dfrac{60}{24} = 2{,}5$ s demain, puis $m = \dfrac{3 - 2{,}2}{3}$ et $m = \dfrac{2{,}5 - 2{,}2}{2{,}5}$.
- **Résultat.** $m \approx 0{,}267$, soit 26,7 %, aujourd'hui ; $m = 0{,}12$, soit 12 %, demain.
- **Interprétation.** Le robot tient les deux cadences. Demain, il ne restera que 0,3 s par carton pour absorber une prise ratée.

Le second critère est la masse portée $m_p$. Le robot porte le carton, de masse $m_c$, et le préhenseur, de masse $m_g = 15$ kg. On compare leur somme à la charge utile $Q$, masse maximale que le robot accepte à sa bride :

$$m_p = m_c + m_g \leq Q$$

**Ce que cela représente.**

- **Données.** $m_c = 12$ kg puis 8 kg ; $m_g = 15$ kg ; $Q = 40$ kg.
- **Méthode.** $m_p = m_c + m_g = 12 + 15 = 27$ kg, puis la marge $\dfrac{Q - m_p}{Q} = \dfrac{40 - 27}{40}$.
- **Résultat.** $m_p = 27$ kg $\leq 40$ kg, marge de 32,5 % ; avec le carton de 8 kg, $m_p = 23$ kg et la marge vaut 42,5 %.
- **Interprétation.** Le critère limitant est le temps de cycle, avec 12 % de marge au nouveau format. La charge utile reste loin de sa limite.

![Vérification de deux niveaux du cahier des charges par la solution, à l'échelle. En haut, le temps : le cycle du robot, 2,2 s (violet), face au temps disponible par carton, 3 s aujourd'hui (bleu, marge 0,8 s soit 26,7 %) et 2,5 s demain (orange, marge 0,3 s soit 12 %). En bas, la masse : 40 kg de charge utile (trait rouge) face au carton plus le préhenseur de 15 kg, 27 kg aujourd'hui (marge 13 kg soit 32,5 %) et 23 kg demain (marge 17 kg soit 42,5 %).](img/ai-marges.svg)

**Sur le graphe.**

- **Barres bleue et orange du haut.** Le temps disponible par carton : 3 s aujourd'hui, 2,5 s demain.
- **Barre violette et pointillés violets.** Le cycle du robot, 2,2 s ; l'écart avec chaque barre est la marge, 0,8 s puis 0,3 s.
- **Barres du bas.** Le préhenseur de 15 kg, en gris, plus le carton : 27 kg en bleu, 23 kg en orange.
- **Trait rouge.** La charge utile du robot, 40 kg, loin devant les deux barres.
- **Interprétation.** La plus petite marge, 12 % sur le temps au nouveau format, est celle qu'il faudra surveiller aux essais de réception.

## Tableau des symboles et termes

| Terme ou symbole | Signification | Exemple (cellule de palettisation) |
|---|---|---|
| Analyse fonctionnelle externe | point de vue de l'utilisateur, produit vu de l'extérieur | fonctions de service du fil 1 |
| Analyse fonctionnelle interne | point de vue du concepteur, une fois la solution choisie | ce cours et tout le fil 2 |
| Fonction technique (FT) | action interne entre constituants, choisie par le concepteur | FT21 : créer le vide |
| Constituant | partie du produit qui assure des fonctions techniques | préhenseur à ventouses |
| Solution constructive | réalisation concrète d'une fonction technique | générateur de vide Venturi à 6 bar |
| FT1, FT11 | codage par niveaux : le premier chiffre rappelle le parent | FT1 amener, FT11 accumuler |
| Matrice de contribution | constituants en lignes, fonctions de service en colonnes | 9 lignes, 13 colonnes, 29 marques |
| $\tau_F$, $\tau_C$ | taux de fonctions couvertes, taux de constituants utiles | 100 % et 100 % |
| $t_d = 60 / c_c$ | temps disponible par carton, en secondes | 3 s, puis 2,5 s |
| $t_c$ | temps de cycle prise-dépose du robot | 2,2 s |
| $m = (t_d - t_c) / t_d$ | marge relative sur le temps | 26,7 %, puis 12 % |
| $m_p = m_c + m_g \leq Q$ | masse portée face à la charge utile | 27 kg $\leq$ 40 kg |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Fil 1 : cahier des charges<br/>fonctionnel, offre B retenue"] --> B["Fonctions techniques<br/>et matrice de contribution"]
    B --> C["Diagramme FAST<br/>du pourquoi au comment"]
    C --> D["Activités et flux<br/>SADT, IDEF0"]
    D --> E["Diagramme de blocs<br/>flux et interfaces"]
    E --> F["Des fonctions techniques<br/>à l'analyse des défaillances"]
```

Ce cours ouvre le fil 2. Il reçoit du fil 1 les treize fonctions de service et l'offre retenue. Il rend au cours suivant les fonctions techniques codées, que le [diagramme FAST](diagramme-fast.md) range du « pourquoi » au « comment ».

La matrice de contribution prépare aussi la fin du fil. Une fonction assurée par un seul constituant y est déjà visible : l'[analyse des défaillances](vers-amdec.md) regardera d'abord ce constituant. Côté projet, les niveaux vérifiés ici sont ceux que la réception contrôlera, en remontant la branche droite du [cycle en V](../../management-de-projet/fil-1-predictif/cycle-en-v.md).

## Contexte borné DDD : décomposer la solution retenue

Ce passage emprunte ses mots à une méthode venue de l'informatique : la conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*). Le cours d'informatique [Le langage omniprésent et les contextes délimités](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) la présente. Un contexte borné est une partie du projet où chaque mot garde un seul sens.

Ce module appartient au contexte borné **Conception de la cellule**. Il reçoit `CdCF approuvé` et `Offre retenue`. Le bureau d'études d'AeroRive y tient le modèle fonctionnel interne : constituants, fonctions techniques et contribution à chaque fonction de service.

**Entrées.** `CdCF approuvé` et `Offre retenue`. **Sortie publiée.** `Architecture fonctionnelle interne`, avec ses codes et sa matrice de contribution. Le cours sur le [diagramme FAST](diagramme-fast.md) la reprend ensuite.

L'invariant est la règle qui reste vraie d'un bout à l'autre du module. Ici, aucune fonction de service prioritaire ne reste sans contribution. Aucune fonction technique ne reste sans constituant responsable. Le choix du fournisseur et le contenu du contrat restent dans leur propre contexte.

# Exemple travaillé

L'intégrateur a livré le dossier de l'offre B. Le responsable des méthodes en tire l'analyse interne de la cellule, avant la revue de conception.

**Étape 1 — Découper.** Le dossier compte des dizaines de références. On les range en neuf constituants (règle 2), du convoyeur aux protections.

**Étape 2 — Écrire les fonctions techniques de FP1.** On répond à « comment constituer les palettes ? » par cinq fonctions techniques, FT1 à FT5, puis on détaille FT1 et FT2 (règle 3). On obtient neuf fonctions techniques de dernier niveau, chacune avec son constituant.

**Étape 3 — Remplir la matrice.** On marque 29 cases (règle 4). Chaque colonne a au moins une marque, chaque ligne aussi : $\tau_F = \tau_C = 1$.

**Étape 4 — Vérifier les niveaux.** On reprend la cadence et la masse (règle 5). La cadence demande, au nouveau format :

$$t_d = \frac{60}{c_c} = \frac{60}{24} = 2{,}5\ \text{s}$$

Le robot met $t_c = 2{,}2$ s, ce qui laisse une marge relative de :

$$m = \frac{t_d - t_c}{t_d} = \frac{2{,}5 - 2{,}2}{2{,}5} = 0{,}12$$

**Ce que cela représente.**

- **Données.** $t_d = 2{,}5$ s, $t_c = 2{,}2$ s ; $m_p = 27$ kg au plus lourd, $Q = 40$ kg.
- **Méthode.** On calcule $m = \dfrac{t_d - t_c}{t_d}$ et l'on vérifie $m_p \leq Q$.
- **Résultat.** $m = 0{,}12$, soit 12 % ; $27 \leq 40$ ; capacité du robot $c_r = \dfrac{60}{t_c} = \dfrac{60}{2{,}2} \approx 27{,}3$ cartons/min.
- **Interprétation.** La solution tient les niveaux, avec 27,3 cartons/min possibles pour 24 demandés. Le compte rendu de revue note la marge de 12 % comme point à surveiller aux essais.

```python run
SECONDS_PER_MINUTE = 60
CYCLE_S = 2.2  # robot pick-and-place cycle, per carton
GRIPPER_KG = 15
PAYLOAD_KG = 40
# format name: (line rate in cartons/min, carton mass in kg)
FORMATS = {"actuel": (20, 12), "nouveau": (24, 8)}
N_FUNCTIONS = 13
COVERED_FUNCTIONS = 13
N_PARTS = 9
USEFUL_PARTS = 9


def fr(value, decimals):
    """Format a number with a decimal comma, without a trailing ",0"."""
    return f"{value:.{decimals}f}".replace(".", ",").removesuffix(",0")


for name, (rate, carton_kg) in FORMATS.items():
    available_s = SECONDS_PER_MINUTE / rate
    margin = (available_s - CYCLE_S) / available_s
    carried_kg = carton_kg + GRIPPER_KG
    verdict = "conforme" if carried_kg <= PAYLOAD_KG else "non conforme"
    print(f"Format {name} : {fr(available_s, 1)} s disponibles, "
          f"marge {fr(margin * 100, 1)} %")
    print(f"  masse portée {carried_kg} kg sur {PAYLOAD_KG} kg : {verdict}")

tau_f = COVERED_FUNCTIONS / N_FUNCTIONS
tau_c = USEFUL_PARTS / N_PARTS
print(f"Couverture des fonctions : {tau_f * 100:.0f} %, "
      f"constituants utiles : {tau_c * 100:.0f} %")
robot_rate = SECONDS_PER_MINUTE / CYCLE_S
print(f"Capacité du robot : {fr(robot_rate, 1)} cartons par minute")
```

# Pièges classiques

> **Piège classique** : écrire une fonction technique avec les mots de l'utilisateur. « Constituer des palettes » placé sous le préhenseur répète FP1 au lieu de dire ce que fait le préhenseur.
>
> L'arbre ne descend alors jamais jusqu'aux constituants, et la matrice se remplit au hasard.
>
> Moyen de détection : une fonction technique ne cite que des constituants ou la [matière d'œuvre](../fil-1-analyse-besoin/besoin-bete-a-cornes.md), ce que le produit modifie (ici le carton). Si elle cite le cariste, la filmeuse ou l'opérateur, c'est une fonction de service.

> **Piège n°2** : oublier les fonctions contraintes dans la matrice. On ne remplit que FP1 à FP3, et la colonne FC9, le nettoyage, reste vide sans que personne le voie.
>
> Le défaut apparaît en production : l'équipe de conditionnement ne peut pas entrer nettoyer la cellule sans couper toute la ligne.
>
> Moyen de détection : la matrice a autant de colonnes que le CdCF a de fonctions, ici 13, et l'on calcule $\tau_F$.

> **Piège n°3** : vérifier un niveau sans regarder sa marge. « 2,2 s est inférieur à 2,5 s, donc c'est bon » cache qu'il ne reste que 0,3 s par carton.
>
> Une prise ratée sur dix, reprise en 2,2 s, ajoute 0,22 s en moyenne par carton : la marge tombe à 0,08 s.
>
> Moyen de détection : toujours calculer la marge relative $m$ et la confronter aux aléas connus du constituant, ici les prises ratées.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Fonction de service ou fonction technique ?

Le dossier de la cellule contient six phrases. Classez chacune en fonction de service ou en fonction technique, et donnez son code.

- a) Permettre au cariste d'évacuer les palettes pleines.
- b) Créer le vide dans les ventouses.
- c) Résister à l'ambiance de l'atelier.
- d) Arrêter le carton en position de prise.
- e) Contrôler la prise du carton.
- f) Fournir une palette vide au poste.

1. Classez les six phrases.
2. Comptez les fonctions de service et les fonctions techniques.

**Solution.**

Les phrases a) et c) citent un élément du milieu extérieur, le cariste et l'ambiance : ce sont les fonctions de service FP2 et FC5. Les phrases b), d), e) et f) ne citent que des constituants ou le carton : ce sont FT21, FT12, FT23 et FT4.

On compte donc 2 fonctions de service et 4 fonctions techniques.

::: demonstration

**Données.** Six phrases ; le critère du piège classique : une fonction de service relie le produit au milieu extérieur, une fonction technique relie des constituants entre eux.

**On cherche.** Le type et le code de chaque phrase, puis les deux effectifs.

**Raisonnement.** Raisonnement par disjonction de cas : chaque phrase cite un élément du milieu extérieur, ou bien n'en cite aucun.

**Étape 1, premier cas.** La phrase cite un élément du milieu extérieur. Or a) cite le cariste et c) l'ambiance de l'atelier, donc ce sont des fonctions de service : FP2 et FC5.

**Étape 2, second cas.** La phrase ne cite que des constituants ou le carton. Alors b), d), e) et f) sont des fonctions techniques, codées à la règle 3 : FT21, FT12, FT23 et FT4.

**Étape 3, le décompte.** On compte les phrases de chaque cas :

:::: calcul Effectifs des deux sortes de fonctions
- [3] Le premier cas contient les phrases a) et c) : $n_S = 2$ fonctions de service.
- [3] Le second cas contient b), d), e) et f) : $n_T = 4$ fonctions techniques.
- [4] Les deux cas s'excluent et couvrent toutes les phrases : chaque phrase est comptée une fois, et l'on vérifie la somme.

  $$n_S + n_T = 2 + 4 = 6$$

- [4] La somme vaut bien 6, le nombre de phrases de l'énoncé.
- [1] Résultat :

  $$n_S = 2 \qquad n_T = 4$$

::::

**Conclusion.** a) FP2 et c) FC5 sont des fonctions de service ; b) FT21, d) FT12, e) FT23 et f) FT4 sont des fonctions techniques : 2 et 4.

:::

```python run
EXTERNAL_ELEMENTS = ("cariste", "ambiance", "opérateur", "filmeuse")
SENTENCES = {
    "a": "Permettre au cariste d'évacuer les palettes pleines",
    "b": "Créer le vide dans les ventouses",
    "c": "Résister à l'ambiance de l'atelier",
    "d": "Arrêter le carton en position de prise",
    "e": "Contrôler la prise du carton",
    "f": "Fournir une palette vide au poste",
}


def cites_outside(sentence):
    """True if the sentence names an element of the outside world."""
    return any(element in sentence for element in EXTERNAL_ELEMENTS)


service = [key for key, text in SENTENCES.items() if cites_outside(text)]
technical = [key for key in SENTENCES if key not in service]
print("Fonctions de service :", ", ".join(service), f"({len(service)})")
print("Fonctions techniques :", ", ".join(technical), f"({len(technical)})")
print("Total :", len(service) + len(technical), "phrases")
```

## Exercice 2 — Un préhenseur double tient-il les niveaux ?

L'intégrateur propose une variante : un préhenseur double de 19 kg, au lieu du préhenseur simple de 15 kg, qui saisit deux cartons à la fois. Son cycle dure 2,6 s pour deux cartons, au lieu de 2,2 s pour un. La charge utile du robot reste 40 kg.

1. Calculez la masse portée avec deux cartons de 12 kg, puis avec deux cartons de 8 kg.
2. Au nouveau format, calculez le temps par carton et la marge relative sur le temps.
3. La variante tient-elle les niveaux pour les deux formats ?

**Solution.**

Avec deux cartons de 12 kg, la masse portée vaut $2 \times 12 + 19 = 43$ kg, au-delà des 40 kg. Avec deux cartons de 8 kg, elle vaut $2 \times 8 + 19 = 35$ kg : elle est acceptée.

Au nouveau format, le temps par carton vaut $2{,}6 / 2 = 1{,}3$ s pour 2,5 s disponibles. La marge relative vaut $(2{,}5 - 1{,}3)/2{,}5 = 0{,}48$, soit 48 %.

La variante ne tient la charge utile qu'au nouveau format. Au format actuel, elle devrait prendre un seul carton : $12 + 19 = 31$ kg, une masse acceptée. Dans le pire des cas, cette prise simple dure autant qu'une prise double, 2,6 s, pour 3 s disponibles : la marge vaut $(3 - 2{,}6)/3 \approx 0{,}133$, soit 13,3 %.

La recette de l'automate doit donc changer de mode de prise selon le format (FC8).

::: demonstration

**Données.** $m_g = 19$ kg ; deux cartons par prise, de masse $m_c$ chacun ; durée d'une prise $t_2 = 2{,}6$ s ; $Q = 40$ kg ; $t_d = 3$ s au format actuel et $t_d = 2{,}5$ s au nouveau format.

**On cherche.** Les masses portées, le temps par carton, la marge, puis la décision.

**Raisonnement.** Démonstration directe : on applique les relations de la règle 5 à la variante, format par format.

**Étape 1, masse au format actuel.** Le robot porte deux cartons et le préhenseur, donc la relation de la règle 5 devient :

$$m_p = 2\,m_c + m_g = 2 \times 12 + 19 = 43\ \text{kg}$$

Or $43 > 40$ : la charge utile est dépassée de 3 kg.

**Étape 2, masse au nouveau format.** Avec deux cartons de 8 kg :

$$m_p = 2\,m_c + m_g = 2 \times 8 + 19 = 35\ \text{kg}$$

Or $35 \leq 40$ : la charge utile est respectée.

**Étape 3, temps et marge au nouveau format.** On ramène le cycle à un carton, puis on calcule la marge relative de la règle 5, qui est une fonction du temps par carton :

:::: calcul Marge relative de la variante au nouveau format
- [3] Une prise traite deux cartons en $t_2$, donc le temps par carton vaut :

  $$t_c = \frac{t_2}{2} = \frac{2{,}6}{2} = 1{,}3\ \text{s}$$

- [4] On vérifie d'abord la condition de cadence : $1{,}3 \leq 2{,}5$, le robot suit la ligne.
- [2] On applique la formule de la marge :

  $$m = \frac{t_d - t_c}{t_d} = \frac{2{,}5 - 1{,}3}{2{,}5}$$

- [4] Le numérateur vaut $2{,}5 - 1{,}3 = 1{,}2$ s ; on divise par 2,5 s, les secondes se simplifient.
- [3] Application numérique : $\dfrac{1{,}2}{2{,}5} = 0{,}48$.
- [1] Résultat :

  $$m = 0{,}48$$

::::

**Étape 4, la prise simple au format actuel.** On revient à un carton par prise. La masse portée vaut alors :

$$m_p = m_c + m_g = 12 + 19 = 31\ \text{kg}$$

Or $31 \leq 40$ : la charge utile est respectée. On suppose, dans le pire des cas, que la prise simple dure autant que la prise double : $t_c = t_2 = 2{,}6$ s, et $2{,}6 \leq 3$. La marge relative vaut :

$$m = \frac{t_d - t_2}{t_d} = \frac{3 - 2{,}6}{3} = \frac{0{,}4}{3} \approx 0{,}133$$

**Étape 5, la décision.** Au format actuel, la prise double est refusée (étape 1) et la prise simple acceptée (étape 4). Au nouveau format, la prise double tient la masse et la cadence (étapes 2 et 3). Donc les deux formats tiennent les niveaux, à condition que la recette change de mode de prise selon le format (FC8).

**Conclusion.** Masses portées : 43 kg (refusée) et 35 kg (acceptée) ; au nouveau format, 1,3 s par carton et 48 % de marge. Avec une prise simple au format actuel, 31 kg et au moins 13,3 % de marge : la variante convient.

:::

```python run
GRIPPER_KG = 19
PAYLOAD_KG = 40
CARTONS_PER_PICK = 2
CYCLE_TWO_S = 2.6  # one pick of two cartons
SECONDS_PER_MINUTE = 60
CURRENT_RATE = 20  # cartons/min
NEW_RATE = 24  # cartons/min
CURRENT_CARTON_KG = 12
NEW_CARTON_KG = 8


def fr(value, decimals):
    """Format a number with a decimal comma."""
    return f"{value:.{decimals}f}".replace(".", ",")


# Steps 1 and 2: mass carried with a double pick
for carton_kg in (CURRENT_CARTON_KG, NEW_CARTON_KG):
    carried_kg = CARTONS_PER_PICK * carton_kg + GRIPPER_KG
    verdict = "accepté" if carried_kg <= PAYLOAD_KG else "refusé"
    print(f"Deux cartons de {carton_kg} kg : {carried_kg} kg, {verdict}")

# Step 3: time per carton and margin, new format
new_available_s = SECONDS_PER_MINUTE / NEW_RATE
cycle_per_carton_s = CYCLE_TWO_S / CARTONS_PER_PICK
new_margin = (new_available_s - cycle_per_carton_s) / new_available_s
print(f"Temps par carton : {fr(cycle_per_carton_s, 1)} s, "
      f"marge {new_margin * 100:.0f} %")

# Step 4: single pick, current format, worst case = double-pick cycle
single_kg = CURRENT_CARTON_KG + GRIPPER_KG
current_available_s = SECONDS_PER_MINUTE / CURRENT_RATE
single_margin = (current_available_s - CYCLE_TWO_S) / current_available_s
print(f"Prise simple au format actuel : {single_kg} kg, "
      f"marge au pire {fr(single_margin * 100, 1)} %")
```

## Exercice 3 — Contrôler la matrice de l'offre (exercice pivot : décision)

Dans son offre détaillée, l'intégrateur a ajouté une **étiqueteuse de palettes**, en option à 9 k€. Sa matrice de contribution est dessinée ci-dessous ; FC9, le nettoyage, n'y figure dans aucune ligne.

![Matrice de contribution de l'offre de l'intégrateur, avant décision : 10 constituants, dont l'étiqueteuse de palettes (ligne rouge) qui ne sert aucune fonction, et la colonne FC9, permettre le nettoyage (en rouge), qu'aucun constituant n'assure ; 27 contributions, 12 fonctions couvertes sur 13 et 9 constituants utiles sur 10.](img/ai-pivot-offre.svg)

**Sur le schéma.**

- **Colonne rouge.** FC9, permettre le nettoyage : son total vaut 0.
- **Ligne rouge.** L'étiqueteuse de palettes : son total vaut 0.
- **Case « total » en bas à droite.** 27 contributions, deux de moins que la matrice de la règle 4.
- **Interprétation.** La matrice échoue aux deux contrôles à la fois, chacun sur une seule case de total.

1. Calculez les deux taux de couverture $\tau_F$ et $\tau_C$ de l'offre.
2. Que faire de l'étiqueteuse ?
3. Comment assurer FC9 sans ajouter de constituant ?
4. Donnez les taux et le nombre de contributions après décision.

**Solution.**

L'offre couvre 12 fonctions sur 13, donc $\tau_F = 12/13 \approx 92{,}3\,\%$. Elle compte 9 constituants utiles sur 10, donc $\tau_C = 9/10 = 90\,\%$.

L'étiqueteuse ne sert aucune fonction du CdCF. On la retire de la commande, ce qui évite 9 k€. Si l'étiquetage devient un vrai besoin, il faudra d'abord l'écrire comme fonction de service.

FC9 peut être assurée par deux constituants existants. L'automate reçoit un mode nettoyage qui met la cellule à l'arrêt sûr. Les protections donnent l'accès par le portillon. On ajoute deux contributions, et une fonction technique à coder dans le FAST.

Après décision, $\tau_F = 13/13 = 100\,\%$, $\tau_C = 9/9 = 100\,\%$, et la matrice compte $27 + 2 = 29$ contributions, celle de la règle 4.

![Matrice de contribution de la cellule robotisée : 9 constituants en lignes, 13 fonctions de service en colonnes (FP1 à FP3 en bleu, FC1 à FC10 en vert) ; un disque marque chaque contribution, 29 au total. Chaque ligne a au moins un disque (de 1 pour le magasin de palettes vides à 6 pour l'automate) et chaque colonne aussi (de 1 pour FP3, FC1, FC3, FC6 et FC10 à 6 pour FP1).](img/ai-matrice.svg)

**Sur le schéma.**

- **Colonne FC9.** Deux disques verts, sur les lignes de l'automate et des protections.
- **Ligne de l'étiqueteuse.** Elle a disparu : il reste 9 lignes.
- **Totaux.** Plus aucun 0 ; 29 contributions en bas à droite.
- **Interprétation.** La matrice décidée passe les deux contrôles, sans constituant nouveau.

::: demonstration

**Données.** Matrice de l'offre : $n_F = 13$ fonctions, dont FC9 sans constituant ; $n_C = 10$ constituants, dont l'étiqueteuse sans fonction ; 27 contributions.

**On cherche.** $\tau_F$ et $\tau_C$ avant et après décision, et le nombre de contributions final.

**Raisonnement.** Démonstration directe : on lit les totaux de la matrice, on applique les taux de la règle 4, puis on recalcule après décision.

**Étape 1, lecture des totaux.** Une seule colonne vaut 0, FC9 : $n_{F,1} = 13 - 1 = 12$. Une seule ligne vaut 0, l'étiqueteuse : $n_{C,1} = 10 - 1 = 9$.

**Étape 2, taux avant décision.** On applique les formules de la règle 4 :

:::: calcul Taux de couverture de l'offre
- [3] Taux de fonctions de service couvertes :

  $$\tau_F = \frac{n_{F,1}}{n_F} = \frac{12}{13}$$

- [4] Avec 13 au dénominateur, la division de 12 ne tombe pas juste : on arrondit au dixième de pour cent, et on le dit.
- [3] Application numérique : $\dfrac{12}{13} \approx 0{,}923$.
- [3] Taux de constituants utiles : $\tau_C = \dfrac{9}{10} = 0{,}9$.
- [4] Les deux taux sont inférieurs à 1 : chacun des deux contrôles échoue.
- [1] Résultat :

  $$\tau_F \approx 0{,}923 \qquad \tau_C = 0{,}9$$

::::

**Étape 3, l'étiqueteuse.** Elle ne contribue à aucune fonction du CdCF. Donc la retirer ne fait perdre aucune fonction : $n_C$ passe à 9, tous utiles, et la commande n'augmente pas de 9 k€.

**Étape 4, la fonction FC9.** On la confie à l'automate et aux protections, déjà présents. FC9 était la seule colonne vide (étape 1) : $n_{F,1}$ passe à 13, et l'on ajoute 2 contributions :

$$27 + 2 = 29$$

**Étape 5, taux après décision.** On reprend les deux formules :

$$\tau_F = \frac{13}{13} = 1$$

Pour les constituants, de même :

$$\tau_C = \frac{9}{9} = 1$$

**Conclusion.** L'offre a $\tau_F \approx 92{,}3\,\%$ et $\tau_C = 90\,\%$. On retire l'étiqueteuse (9 k€ évités) et l'on confie FC9 à l'automate et aux protections : les deux taux passent à 100 %, avec 29 contributions.

:::

```python run
FUNCTIONS = ["FP1", "FP2", "FP3"] + [f"FC{k}" for k in range(1, 11)]
OFFER = {
    "convoyeur d'accumulation": ["FP1", "FC3", "FC4"],
    "robot": ["FP1", "FC4", "FC5", "FC7", "FC8"],
    "préhenseur": ["FP1", "FC8", "FC10"],
    "deux postes": ["FP1", "FP2"],
    "magasin de palettes vides": ["FP1"],
    "table de sortie": ["FP3", "FC4"],
    "automate": ["FP1", "FC2", "FC4", "FC5", "FC8"],
    "pupitre": ["FC1", "FC8"],
    "protections": ["FP2", "FC2", "FC6", "FC7"],
    "étiqueteuse": [],
}
LABELER = "étiqueteuse"
LABELER_COST_KEUR = 9


def fr(value, decimals):
    """Format a number with a decimal comma, without a trailing ",0"."""
    return f"{value:.{decimals}f}".replace(".", ",").removesuffix(",0")


def coverage(matrix):
    """Return tau_F, tau_C and the number of marks of a matrix."""
    covered = [function for function in FUNCTIONS
               if any(function in marks for marks in matrix.values())]
    useful = [part for part, marks in matrix.items() if marks]
    n_marks = sum(len(marks) for marks in matrix.values())
    tau_f = len(covered) / len(FUNCTIONS)
    tau_c = len(useful) / len(matrix)
    return tau_f, tau_c, n_marks


tau_f, tau_c, n_marks = coverage(OFFER)
print(f"Offre : tau_F = {fr(tau_f * 100, 1)} %, "
      f"tau_C = {fr(tau_c * 100, 1)} %, {n_marks} contributions")

decided = {part: list(marks) for part, marks in OFFER.items()
           if part != LABELER}
decided["automate"].append("FC9")
decided["protections"].append("FC9")
tau_f, tau_c, n_marks = coverage(decided)
print(f"Après décision : tau_F = {tau_f * 100:.0f} %, "
      f"tau_C = {tau_c * 100:.0f} %, {n_marks} contributions")
print(f"Dépense évitée : {LABELER_COST_KEUR} k€")
```

# Ce qu'il faut retenir

- L'analyse externe prend le point de vue de l'utilisateur ; l'analyse interne, celui du concepteur, une fois la solution choisie.

- Une fonction technique est une action interne entre constituants, choisie pour assurer une fonction de service. Elle se code par niveaux : FT1, puis FT11, FT12…

- La matrice de contribution croise constituants et fonctions de service. Aucune colonne vide, aucune ligne vide.

  - $\boldsymbol{\tau_F = \dfrac{n_{F,1}}{n_F} = 1}$

  - $\boldsymbol{\tau_C = \dfrac{n_{C,1}}{n_C} = 1}$

- Chaque niveau du CdCF se vérifie par le calcul, avec sa marge.

  - $\boldsymbol{t_d = \dfrac{60}{c_c}}$

  - $\boldsymbol{m = \dfrac{t_d - t_c}{t_d}}$

  - $\boldsymbol{m_p = m_c + m_g \leq Q}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir quelles fonctions couvrir | liste des fonctions de service du CdCF | Règle 1 |
| Décrire la solution | découpage en constituants | Règle 2 |
| Dire comment une fonction est assurée | fonctions techniques codées FT1, FT11… | Règle 3 |
| Distinguer service et technique | la phrase cite-t-elle le milieu extérieur ? | Exercice 1 |
| Repérer un oubli ou une dépense inutile | matrice de contribution, $\tau_F$ et $\tau_C$ | Règle 4 |
| Vérifier la cadence | $t_d = 60 / c_c$, $m = (t_d - t_c)/t_d$ | Règle 5 |
| Vérifier la charge du robot | $m_c + m_g \leq Q$ | Règle 5 |

# Ressources et liens

- [Analyse fonctionnelle interne et fonctions techniques](https://www.youtube.com/results?search_query=analyse+fonctionnelle+interne+fonction+technique)
- [Fonction de service et fonction technique](https://www.youtube.com/results?search_query=fonction+de+service+fonction+technique+analyse+fonctionnelle)
- [Cellule robotisée de palettisation](https://www.youtube.com/results?search_query=cellule+robotis%C3%A9e+palettisation+cartons)
- [NF EN 1325, vocabulaire du management par la valeur, Association française de normalisation (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
- [NF EN 16271, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
