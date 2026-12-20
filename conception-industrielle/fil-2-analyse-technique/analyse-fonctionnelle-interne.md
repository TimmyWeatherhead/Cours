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
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · compétence « Développer », niveau 1 « Proposer des solutions dans un cas simple » (apprentissage critique « Situer les éléments d'un système simple et leurs interactions, dans l'espace, dans le temps ») et niveau 2 « Proposer des solutions dans un cas complexe » ; composante essentielle « En respectant les exigences d'un cahier des charges » ; ressource R1.04 « Ingénierie de construction mécanique » ; référentiel du métier : NF EN 1325 et NF EN 16271

**À la fin de ce cours, vous saurez :**

- distinguer ce que la machine rend comme service et ce qu'elle fait à l'intérieur (exercice 1) ;
- découper une solution et coder ses fonctions techniques (exercice 2) ;
- repérer un besoin oublié ou une pièce inutile (exercices 3 et 4) ;
- vérifier qu'une solution tient les niveaux demandés, avec sa marge (exercices 5 et 6) ;
- vérifier qu'un robot atteint tous les points utiles (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

## Quand cette analyse aide, quand elle gêne

| Situation | L'analyse interne… | Quoi faire |
|---|---|---|
| On relit le dossier d'un fournisseur | **aide** : elle montre les oublis et les extras | remplir la matrice de contribution |
| On doit réparer ou améliorer une machine | **aide** : on sait quelle pièce sert à quoi | partir de la fonction qui ne marche plus |
| La solution n'est pas encore choisie | **gêne** : on décrit une machine qui n'existera peut-être pas | finir le cahier des charges d'abord |
| On découpe jusqu'à la dernière vis | **gêne** : le tableau devient illisible | s'arrêter à ce que l'on achète ou dessine |

::: facile
On ouvre la machine après l'avoir choisie.
Avant, on parle seulement du besoin.
On s'arrête aux pièces que l'on achète.
:::

# Les règles et les outils

## Règle 1 : partir des fonctions de service

Cette règle évite d'admirer une belle machine qui ne répond pas au besoin. L'analyse interne ne repart pas de zéro. Elle reprend la liste des [fonctions de service](../fil-1-analyse-besoin/fonctions-de-service.md) du CdCF, avec leurs critères et leurs niveaux. Pour la cellule, ce sont les trois fonctions principales (FP) et les dix fonctions contraintes (FC) du fil 1.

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

## Règle 2 : découper la solution en constituants

Cette règle évite de se noyer dans les références d'un dossier de vingt pages. On découpe la solution en constituants assez gros pour être lisibles, assez fins pour qu'on sache qui fait quoi. Pour la cellule, on obtient neuf lignes.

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

## Règle 3 : écrire et coder les fonctions techniques

Cette règle évite de confondre ce que fait une pièce et ce que veut le client. Pour chaque fonction de service, on se demande : « Comment la solution l'assure-t-elle ? » Chaque réponse est une fonction technique. Elle s'écrit comme une fonction de service, par un verbe à l'infinitif suivi d'un complément.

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

## Règle 4 : croiser constituants et fonctions de service

Cette règle évite deux erreurs chères : un besoin oublié, une pièce payée pour rien. La **matrice de contribution**, ou tableau de correspondance, croise les constituants (en lignes) et les fonctions de service (en colonnes). On marque une case quand le constituant contribue à la fonction. On compte ensuite les marques de chaque ligne et de chaque colonne.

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

## Règle 5 : vérifier les niveaux, avec leur marge

Cette règle évite de découvrir aux essais que la machine est juste trop lente. La matrice dit qui assure chaque fonction. Elle ne dit pas si le niveau est atteint. On reprend donc les critères chiffrés du CdCF et l'on calcule ce que la solution offre.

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

## Tableau des symboles et des termes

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

## En conception logicielle : les événements du projet

En conception pilotée par le domaine (DDD, de l'anglais *domain-driven design*), ce cours ouvre le [contexte](../../informatique/conception-logicielle/ddd-langage-et-contextes.md) **Conception de la cellule**. Il reçoit les événements `CdCF approuvé` et `Offre retenue`. Il transmet `Architecture fonctionnelle interne` : les constituants, les fonctions techniques et la matrice de contribution.

# Exemple travaillé

L'intégrateur a livré le dossier de l'offre B. Le responsable des méthodes en tire l'analyse interne de la cellule, avant la revue de conception.

**Étape 1, découper.** Le dossier compte des dizaines de références. On les range en neuf constituants (règle 2), du convoyeur aux protections.

**Étape 2, écrire les fonctions techniques de FP1.** On répond à « comment constituer les palettes ? » par cinq fonctions techniques, FT1 à FT5, puis on détaille FT1 et FT2 (règle 3). On obtient neuf fonctions techniques de dernier niveau, chacune avec son constituant.

**Étape 3, remplir la matrice.** On marque 29 cases (règle 4). Chaque colonne a au moins une marque, chaque ligne aussi : $\tau_F = \tau_C = 1$.

**Étape 4, vérifier les niveaux.** On reprend la cadence et la masse (règle 5). La cadence demande, au nouveau format :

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

> **Piège classique** : écrire une fonction technique avec les mots de l'utilisateur.
>
> **Copie fautive.** Sous le préhenseur : « constituer des palettes ».
>
> **Diagnostic.** C'est FP1, recopiée. On ne sait toujours pas ce que fait le préhenseur.
>
> **Correction.** « Saisir le carton » : la phrase cite le carton et le préhenseur, pas le cariste ni la filmeuse.

> **Piège n°2** : oublier les fonctions contraintes dans la matrice.
>
> **Copie fautive.** Trois colonnes, FP1 à FP3, toutes remplies. « La solution est complète. »
>
> **Diagnostic.** Le cahier des charges compte 13 fonctions. Où est le nettoyage ?
>
> **Correction.** Autant de colonnes que de fonctions de service. On compte avant de remplir.

> **Piège n°3** : vérifier un niveau sans regarder la marge.
>
> **Copie fautive.** « 2,2 s, c'est moins que 2,5 s. Conforme. »
>
> **Diagnostic.** Il reste 0,3 s par carton. Que se passe-t-il si une prise échoue ?
>
> **Correction.** On écrit la marge, 12 %, et l'on cherche ce qui peut la manger (exercice 6).

> **Piège n°4** : oublier la masse de l'outil.
>
> **Copie fautive.** « Le robot porte 40 kg, on peut prendre trois cartons de 12 kg. »
>
> **Diagnostic.** Le préhenseur pèse 15 kg, et le robot le porte aussi : $36 + 15 = 51$ kg.
>
> **Correction.** Charge utile = carton **et** outil. Un seul carton de plus demande déjà un calcul.

> **Piège n°5** : croire qu'une case cochée veut dire « ça marche ».
>
> **Copie fautive.** « Le préhenseur contribue à FP1, donc FP1 est assurée. »
>
> **Diagnostic.** La matrice dit **qui** s'en occupe. Elle ne dit pas si le niveau est atteint.
>
> **Correction.** La matrice d'abord, puis le calcul des niveaux (règle 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Service ou technique ?

**Difficulté : 1/5**

Le dossier de la cellule contient six phrases :

- **a.** Permettre au cariste d'évacuer les palettes pleines.
- **b.** Créer le vide dans les ventouses.
- **c.** Résister à l'ambiance de l'atelier.
- **d.** Arrêter le carton en position de prise.
- **e.** Contrôler la prise du carton.
- **f.** Fournir une palette vide au poste.

Dire si chaque phrase est une fonction de service ou une fonction technique, et donner son code.

**Solution**

Les phrases **a** et **c** citent le milieu extérieur, le cariste et l'ambiance. Ce sont des fonctions de service : FP2 et FC5.

Les quatre autres ne citent que des constituants ou le carton. Ce sont des fonctions techniques : b est FT21, d est FT12, e est FT23 et f est FT4.

**À retenir.** Une seule question suffit : la phrase cite-t-elle quelqu'un ou quelque chose d'extérieur à la machine ?

## Exercice 2 — L'intérieur d'une cafetière

**Difficulté : 2/5**

La fonction de service d'une cafetière à filtre est « fournir du café chaud à l'utilisateur ». Voici ses fonctions techniques, en désordre :

- chauffer l'eau ;
- retenir la mouture ;
- faire passer l'eau dans le café ;
- garder le café chaud ;
- contenir l'eau froide ;
- amener l'eau chaude au-dessus du filtre.

1. Choisir trois fonctions de premier niveau, FT1, FT2 et FT3, dans l'ordre du passage de l'eau.
2. Ranger les autres au second niveau.
3. Donner un constituant pour chaque fonction du dernier niveau.

**Solution**

| Premier niveau | Second niveau | Constituant |
|---|---|---|
| FT1 chauffer l'eau | FT11 contenir l'eau froide | réservoir |
| | FT12 porter l'eau à température | résistance |
| FT2 faire passer l'eau dans le café | FT21 amener l'eau chaude au-dessus du filtre | tube |
| | FT22 retenir la mouture | filtre |
| FT3 garder le café chaud | pas de second niveau | plaque chauffante |

Une autre réponse est possible, si chaque code rappelle son parent et si l'on s'arrête à une pièce.

**Attention.** FT12 n'était pas dans la liste. En rangeant, on s'aperçoit qu'il manque l'action de la résistance : le codage sert aussi à cela.

## Exercice 3 — Une seule pièce pour tout faire

**Difficulté : 2/5**

Regarder la matrice de la [règle 4](#regle-4-croiser-constituants-et-fonctions-de-service).

1. Quelles fonctions de service dépendent d'un seul constituant ? Lequel ?
2. Le pupitre tombe en panne. Quelles fonctions sont touchées ? La ligne s'arrête-t-elle ?
3. Quel constituant touche le plus de fonctions ? Qu'en déduire ?

**Solution**

1. Les colonnes de total 1 :

| Fonction | Seul constituant |
|---|---|
| FP3, transmettre à la filmeuse | table de sortie |
| FC1, conduire la palettisation | pupitre |
| FC3, s'adapter au convoyeur amont | convoyeur d'accumulation |
| FC6, protéger les personnes | protections |
| FC10, utiliser l'air comprimé | préhenseur |

2. FC1 et FC8. L'opérateur ne peut plus conduire ni changer de format. Le cycle en cours, lui, peut finir : l'automate commande encore.

3. L'automate, avec 6 fonctions. Sa panne touche presque tout. On demande donc au fournisseur un automate courant, avec une pièce de rechange et une copie du programme.

## Exercice 4 — Une étiqueteuse en trop, un nettoyage en moins

**Difficulté : 3/5**

L'intégrateur a ajouté une étiqueteuse de palettes, en option à 9 k€. Voici la matrice de son offre.

![Matrice de contribution de l'offre : 10 constituants ; la ligne de l'étiqueteuse est vide, la colonne FC9, permettre le nettoyage, aussi ; 27 contributions](img/ai-pivot-offre.svg)

**Sur le schéma.**

- **Colonne rouge.** FC9, le nettoyage : personne ne s'en occupe.
- **Ligne rouge.** L'étiqueteuse : elle ne sert aucune fonction demandée.
- **Interprétation.** Les deux défauts se lisent sur les totaux égaux à 0.

1. Calculer les deux taux de couverture.
2. Que faire de l'étiqueteuse ?
3. Comment assurer FC9 sans ajouter de pièce ?
4. Donner les taux après correction.

**Solution**

1. $\tau_F = 12/13 \approx 92$ % et $\tau_C = 9/10 = 90$ %.

2. On la retire, et l'on évite 9 k€. Si l'étiquette est un vrai besoin, on l'écrit d'abord comme fonction de service, puis on demande un prix à tous.

3. L'automate reçoit un mode nettoyage, qui arrête la cellule. Les protections donnent l'accès par le portillon. On ajoute deux contributions, sans pièce nouvelle.

4. $\tau_F = 13/13$ et $\tau_C = 9/9$ : 100 % partout. La matrice compte $27 + 2 = 29$ contributions, celle de la règle 4.

## Exercice 5 — Prendre deux cartons à la fois

**Difficulté : 4/5**

L'intégrateur propose un préhenseur double de 19 kg, qui saisit deux cartons en 2,6 s. La charge utile du robot reste de 40 kg.

1. Calculer la masse portée avec deux cartons de 12 kg, puis de 8 kg.
2. Au nouveau format, calculer le temps par carton et la marge.
3. Au format actuel, le robot prend un seul carton, toujours en 2,6 s. Les niveaux sont-ils tenus ?
4. Cette variante est-elle bonne ?

**Solution**

1. $2 \times 12 + 19 = 43$ kg : **refusé**. $2 \times 8 + 19 = 35$ kg : accepté.

2. $2{,}6/2 = 1{,}3$ s par carton, pour 2,5 s disponibles. La marge vaut $(2{,}5 - 1{,}3)/2{,}5 = 48$ %, contre 12 % avec le préhenseur simple.

3. La masse vaut $12 + 19 = 31$ kg. Le temps de 2,6 s tient dans 3 s, avec 13 % de marge. Oui.

4. Elle aide là où la cellule est faible, au nouveau format. Elle affaiblit le format actuel, de 27 % à 13 %, et le programme doit changer de mode de prise selon le carton (FC8). **À retenir si** l'essai montre que deux cartons posés ensemble restent alignés.

## Exercice 6 — Combien de prises ratées la marge supporte-t-elle ?

**Difficulté : 4/5**

Le robot met $t_c = 2{,}2$ s par prise. Une prise échoue parfois : le robot recommence, avec la même durée. On note $p$ la part des prises qui échouent.

1. Sur 100 prises, combien de cartons sont posés si $p = 5$ % ? Combien de temps faut-il par carton posé ?
2. Écrire, en symboles, le temps moyen par carton posé en fonction de $t_c$ et de $p$.
3. Montrer que la cadence est tenue si $p$ ne dépasse pas la marge relative $m$.
4. Conclure pour les deux formats. Que demander au fournisseur ?

**Solution**

1. 95 cartons en $100 \times 2{,}2 = 220$ s, donc $220/95 \approx 2{,}32$ s par carton.

2. Sur $n$ prises, $n(1 - p)$ réussissent, en une durée $n\,t_c$. Le temps par carton posé vaut $t_c/(1 - p)$.

3. La cadence est tenue si $t_c/(1 - p) \leq t_d$. Comme $1 - p$ est positif, cela s'écrit $1 - p \geq t_c/t_d$, donc :

$$p \leq 1 - \frac{t_c}{t_d} = \frac{t_d - t_c}{t_d} = m$$

4. Format actuel : jusqu'à 26,7 % de prises ratées. Nouveau format : jusqu'à **12 %**. On demande au fournisseur le taux d'échec garanti, par exemple 1 % au plus, et un essai sur 500 cartons.

**À retenir.** La marge relative a un sens simple : c'est la part des prises que l'on peut rater sans ralentir la ligne.

## Exercice 7 — Le robot atteint-il tous les coins ? (exercice pivot : théorème de Pythagore)

**Difficulté : 5/5**

Vue de dessus, la palette mesure 1,2 m sur 0,8 m. Son centre est à la distance $d$ du robot. Son grand côté est perpendiculaire à la droite qui va du robot au centre. Le bras porte à $R = 2{,}4$ m.

1. Exprimer la distance $r$ du robot au coin le plus éloigné, en fonction de $d$, de la largeur $\ell$ et de la longueur $L$.
2. Calculer $r$ pour $d = 1{,}5$ m.
3. Le bras part d'une épaule placée à 0,9 m du sol. Pour la première couche, l'outil descend à 0,34 m. Quelle est la vraie distance à couvrir ?
4. Jusqu'à quelle distance $d$ peut-on éloigner la palette ?
5. On tourne la palette d'un quart de tour. Refaire la question 4. Que choisir ?

**Rappel.** [Théorème de Pythagore](../../mathematiques/fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : dans un triangle rectangle, le carré du plus grand côté est la somme des carrés des deux autres.

**Solution**

1. Le coin est à $d + \ell/2$ devant le robot, et à $L/2$ sur le côté :

$$r = \sqrt{\left(d + \frac{\ell}{2}\right)^2 + \left(\frac{L}{2}\right)^2}$$

2. $r = \sqrt{1{,}9^2 + 0{,}6^2} \approx 1{,}99$ m : le robot a 0,41 m de réserve.

3. L'outil est plus bas que l'épaule de $h = 0{,}9 - 0{,}34 = 0{,}56$ m. On applique Pythagore une seconde fois, dans le plan vertical :

$$\sqrt{r^2 + h^2} = \sqrt{3{,}97 + 0{,}31} \approx 2{,}07 \text{ m}$$

   La réserve tombe à 0,33 m. Le coin le plus difficile est **en bas et au fond**.

4. On cherche $d$ pour une distance égale à $R$. On isole le carré qui contient $d$ :

$$d = \sqrt{R^2 - h^2 - \left(\frac{L}{2}\right)^2} - \frac{\ell}{2} \approx 1{,}86 \text{ m}$$

5. On échange $\ell$ et $L$ : $d \approx 1{,}70$ m. Tournée, la palette doit être plus près. On garde le grand côté perpendiculaire au bras.

**Décision.** À 1,5 m, le robot atteint tout. On peut reculer la palette d'une trentaine de centimètres pour laisser passer un technicien, sans changer de robot.

Ce programme donne la distance maximale. Remplacez les dimensions par celles de votre poste :

```python run
from math import sqrt

REACH_M = 2.4
DROP_M = 0.9 - 0.34

def max_distance(depth, width):
    """Distance maximale entre le robot et le centre de la palette."""
    return sqrt(REACH_M**2 - DROP_M**2 - (width / 2) ** 2) - depth / 2

straight = max_distance(depth=0.8, width=1.2)
turned = max_distance(depth=1.2, width=0.8)
print(f"grand côté perpendiculaire : {straight:.2f} m".replace(".", ","))
print(f"palette tournée : {turned:.2f} m".replace(".", ","))
```

![Exercice 7 : vue de dessus, robot, portée de 2,4 m et palette dont le centre est à 1,5 m ; le coin le plus éloigné est à 1,99 m du robot](img/ai-ex-portee.svg)

**Sur le schéma.**

- **Triangle rectangle.** 1,9 m devant le robot, 0,6 m sur le côté.
- **Trait rouge.** La distance au coin, le plus grand côté du triangle.
- **Interprétation.** On vérifie le point le plus éloigné. S'il est atteint, tous les autres le sont.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Détecter le carton » : fonction de service ou fonction technique ?
2. Quelle est la fonction parente de FT23 ?
3. Dans la matrice, une colonne est vide. Que veut-elle dire ?
4. La ligne laisse 4 s par carton et le robot en met 3. Que vaut la marge relative ?
5. Un robot de charge utile 20 kg porte un outil de 8 kg. Peut-il saisir une pièce de 15 kg ? Répondez par oui ou non et justifiez.

**Solution**

1. **Une fonction technique.** Elle ne cite que le carton et l'intérieur de la machine. À revoir : [Fonction technique](#fonction-technique-constituant-solution-constructive).
2. **FT2**, saisir le carton. À revoir : [Règle 3](#regle-3-ecrire-et-coder-les-fonctions-techniques).
3. **Une fonction oubliée** : aucune pièce ne l'assure. À revoir : [Règle 4](#regle-4-croiser-constituants-et-fonctions-de-service).
4. **25 %.** $(4 - 3)/4 = 0{,}25$. À revoir : [Règle 5](#regle-5-verifier-les-niveaux-avec-leur-marge).
5. **Non.** $8 + 15 = 23$ kg, plus que 20. À revoir : [Règle 5](#regle-5-verifier-les-niveaux-avec-leur-marge).

## L'essentiel

- Une fonction de service cite le milieu extérieur. Une fonction technique reste à l'intérieur de la machine.
- On découpe jusqu'à une pièce que l'on achète ou que l'on dessine.
- Aucune colonne vide, aucune ligne vide :
  - $\boldsymbol{\tau_F = \dfrac{n_{F,1}}{n_F} = 1}$ et $\boldsymbol{\tau_C = \dfrac{n_{C,1}}{n_C} = 1}$
- On vérifie chaque niveau avec sa marge :
  - $\boldsymbol{m = \dfrac{t_d - t_c}{t_d}}$ et $\boldsymbol{m_p = m_c + m_g \leq Q}$
- La marge dit combien de ratés on peut accepter.
- Image mentale : une montre. Le client lit l'heure sur le cadran. L'horloger ouvre le boîtier et vérifie que chaque roue sert à quelque chose.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Distinguer service et technique | chercher un élément extérieur dans la phrase | Exercice 1 |
| Savoir quand arrêter de découper | une pièce achetée ou dessinée par action | Règle 3 |
| Coder une fonction technique | FT2, puis FT21, FT22 : le premier chiffre est le parent | Règle 3 |
| Trouver un oubli | colonne vide de la matrice | Règle 4 |
| Trouver une dépense inutile | ligne vide de la matrice | Règle 4 |
| Trouver un point fragile | colonne avec une seule marque | Exercice 3 |
| Vérifier une cadence | temps disponible = 60 ÷ cartons par minute | Règle 5 |
| Vérifier un robot | pièce + outil ≤ charge utile ; coin du bas et du fond ≤ portée | Règle 5, exercice 7 |
| Juger une marge | marge relative = part des ratés supportée | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Fabien Audry, *La démarche d'analyse fonctionnelle*, académie de Versailles, 2010 (PDF)](https://sti.ac-versailles.fr/IMG/pdf/Analyse_fonctionnelle_2010.pdf) : passage de l'analyse du besoin à l'analyse fonctionnelle technique.

## Vidéos et liens

- [Vidéos : fonction de service et fonction technique (YouTube)](https://www.youtube.com/results?search_query=fonction+de+service+fonction+technique+analyse+fonctionnelle)
- [NF EN 1325, avril 2014, vocabulaire du management par la valeur (AFNOR)](https://www.boutique.afnor.org/en-gb/standard/nf-en-1325/value-management-vocabulary-terms-and-definitions/fa169272/43065)
- [NF EN 16271, février 2013, expression fonctionnelle du besoin et cahier des charges fonctionnel (AFNOR)](https://www.boutique.afnor.org/fr-fr/norme/nf-en-16271/management-par-la-valeur-expression-fonctionnelle-du-besoin-et-cahier-des-charges-fonctionnel/fa164075/1322)
