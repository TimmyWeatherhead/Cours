# Guide de rédaction des cours

Ce guide dit **comment écrire un cours pour qu'il parle comme un professeur spécialiste de la classe visée** : avec le vocabulaire, les notations et les définitions des programmes officiels, et avec des démonstrations rédigées comme sur une copie. Il sert à réécrire tous les cours du dépôt (mathématiques, management de projet, informatique, physique), fil par fil.

L'ordre des parties d'un cours, leur écriture et leur affichage sur le site sont dans [Ordonnancement et structure d'un cours pour l'affichage web](ordonnancement-structure-cours-pour-affichage-web.md).

Ce dossier n'est pas un cours : le site ne le publie pas (`readme.md` est ignoré) et le vérificateur le saute (`skipped_folders`).

**Règle du projet.** Tout ce qui peut se contrôler automatiquement est contrôlé par `tools/check_format.py`, dans la section `writing` de `tools/format-rules.json`, avec ses tests dans `tests/test_check_format.py` (classe `TestWritingGuide`). Un dossier (une matière ou un fil) n'est soumis à ces contrôles qu'une fois réécrit : on l'ajoute alors à `writing.folders` et à `demonstrations.folders`.

## 1. Les sources officielles

On s'appuie sur les textes eux-mêmes, pas sur des résumés. Chaque cours réécrit cite son programme dans la ligne `> **Programme officiel** · …` (voir § 5).

**Le registre fait foi.** Les textes officiels cités par les cours sont dans [`tools/official-sources.json`](../tools/official-sources.json), avec leur état, leurs dates d'application, leur remplaçant et la date de leur dernière vérification. L'**agent des sources officielles** le tient à jour (§ 8) ; le vérificateur refuse un programme absent du registre, remplacé ou pas encore applicable.

| Classe | Texte de référence | En vigueur en 2026-2027 | Où le lire |
|---|---|---|---|
| 3ème | Programme de mathématiques du cycle 4, **BO n° 31 du 30 juillet 2020** | oui, jusqu'au 31 août 2028 ; le nouveau programme (arrêté du 18 février 2026, BO n° 10 du 5 mars 2026) s'applique en 5e à la rentrée 2026, en 4e à la rentrée 2027 et en **3e à la rentrée 2028** | [BO n° 31 du 30 juillet 2020](https://www.education.gouv.fr/bo/20/Hebdo31/MENE2018714A.htm) ; [BO n° 10 du 5 mars 2026](https://www.education.gouv.fr/bo/2026/Hebdo10/MENE2602912A) ; [présentation académique](https://ent2d.ac-bordeaux.fr/disciplines/mathematiques/wp-content/uploads/sites/3/2026/07/Presentation-des_nouveaux_programmes_de_Cycle_4.pdf) |
| Seconde | Programme de mathématiques de seconde générale et technologique, **BO n° 14 du 2 avril 2026** | oui, depuis la rentrée 2026 | [BO n° 14 du 2 avril 2026](https://www.education.gouv.fr/bo/2026/Hebdo14) |
| Première | Spécialité mathématiques de première générale ; mathématiques de première technologique : **BO n° 14 du 2 avril 2026**. Physique-chimie et mathématiques de première STI2D : **BO spécial n° 1 du 22 janvier 2019** | oui, depuis la rentrée 2026 (STI2D : programme 2019) | [BO n° 14](https://www.education.gouv.fr/bo/2026/Hebdo14) ; [programme STI2D](https://www.education.gouv.fr/bo/19/Special1/MENE1901591A.htm) |
| Terminale | Spécialité mathématiques, mathématiques expertes, physique-chimie et mathématiques STI2D : **BO spécial n° 8 du 25 juillet 2019** | oui jusqu'au 31 août 2027 ; le nouveau programme de spécialité de terminale (arrêté du 26 février 2026, BO n° 14 du 2 avril 2026) s'applique à la **rentrée 2027** | [Éduscol, voie générale et technologique](https://eduscol.education.gouv.fr/5817/programmes-et-ressources-en-mathematiques-voie-gt) |
| BAC+1 à BAC+3 | Programme national du **BUT Génie mécanique et productique** : **BO spécial n° 4 du 26 mai 2022** (arrêté du 15 avril 2022, annexe 10 : les trois années ; il abroge le programme du BO spécial n° 4 du 17 juin 2021 depuis la rentrée 2022) | oui | [arrêté des programmes de BUT (2022)](https://www.enseignementsup-recherche.gouv.fr/fr/bo/22/Special4/ESRS2211617A.htm) ; [annexe 10, GMP](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf) |
| BAC+1, BAC+2 | **PPN du DUT Génie mécanique et productique (2010)** : les fiches F111, F112… | **non** : remplacé par le BUT depuis la rentrée 2021. On cite le BUT comme programme, et la fiche du PPN seulement comme repère, après lui (« repère : fiche F111 du PPN du DUT… ») | [PPN GMP 2010](https://www.enseignementsup-recherche.gouv.fr/sites/default/files/content_migration/document/10-PPN-GMP_VD_150284.pdf) |
| BAC+3 (licence) | **Licence Mécanique, fiche nationale RNCP38977** (France compétences), bloc BC06 | oui, jusqu'au 30 juin 2029 | [RNCP38977](https://www.francecompetences.fr/recherche/rncp/38977/) |
| BAC+4, BAC+5 (master) | **Master Mécanique, fiche nationale RNCP38682** (France compétences), blocs BC05 à BC07 | oui, jusqu'au 30 avril 2029 | [RNCP38682](https://www.francecompetences.fr/recherche/rncp/38682/) |
| Ingénieur (BAC+3 à BAC+5) | **Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure** (code CYC9403A), certification **RNCP 39056** (inactive), remplacée par **RNCP 42534** | oui | [fiche Cnam](https://www.cnam.fr/formation/sciences/mecanique-theorique/diplome-dingenieur-specialite-mecanique-parcours-structure) ; [RNCP 39056](https://www.francecompetences.fr/recherche/rncp/39056/) ; [RNCP 42534](https://www.francecompetences.fr/recherche/rncp/42534/) |

Le programme du BUT GMP de 2021 est abrogé depuis la rentrée 2022 par l'arrêté du 15 avril 2022 (**BO spécial n° 4 du 26 mai 2022**), dont l'annexe 10 couvre les trois années : tous les cours citent ce texte, avec sa numérotation (S1 : R1.02 Science des matériaux, R1.03 Mathématiques, R1.04 Ingénierie de construction mécanique, R1.07 Métrologie).

Pour le management de projet et l'informatique, il n'y a pas de programme scolaire : on cite la ressource du BUT GMP qui les enseigne, et la norme ou le référentiel du métier (§ 3.8 et § 3.9).

## 2. Le ton : un professeur spécialiste de la classe

Le lecteur doit avoir l'impression qu'un professeur de sa classe lui parle : il reconnaît les mots de son manuel, et chaque mot nouveau est défini avant d'être utilisé.

1. **Les mots du programme, et seulement eux.** On emploie le terme officiel de la classe (§ 3) ; un synonyme courant peut être donné une fois, entre parenthèses, puis on s'y tient. Un terme d'une classe plus avancée va dans une sous-partie `## Approfondissement : …`, repliée pour les lecteurs plus jeunes.
2. **Définir avant d'utiliser.** Une notion apparaît d'abord par une situation concrète (atelier, pièce, machine), puis par sa définition en gras, puis par la formule. On ne commence jamais par la formule.
3. **Justifier chaque pas.** Dans les exemples et les démonstrations, chaque égalité dit d'où elle vient : « d'après le théorème de Pythagore », « par linéarité de l'intégrale », « le PFS appliqué à la pièce donne ».
4. **Le vouvoiement dans les cours.** Les cours s'adressent au lecteur par « vous » (« Essayez chaque exercice avant de regarder la solution »), comme un manuel.
5. **Écrire les nombres et les unités à la française.** Virgule décimale (9,81 ; en KaTeX `9{,}81`), espace entre le nombre et son unité (12 kg, 5 %, 20 °C ; mais 30° pour un angle), noms d'unités en minuscules (newton, joule, pascal), préfixe kilo en minuscule (kg, kN, km). Intervalles et coordonnées avec un point-virgule : $[0\,;\,2]$, $A(2\,;\,3)$.
6. **Des phrases complètes.** Pas de liste de mots-clés à la place d'une explication ; une idée par phrase ; les étapes numérotées dans l'ordre où on les fait sur la copie.

## 3. Vocabulaire, notations et attendus par classe

Les formulations entre guillemets sont citées des textes officiels ; les autres résument leur contenu.

### 3.1 Troisième (cycle 4, programme 2026)

- **Organisation du programme** : cinq domaines, « Nombres et calculs », « Espace et géométrie », « Organisation et gestion de données », « Proportionnalité et fonctions », « Pensée informatique ». « Grandeurs et mesures » n'est plus un domaine à part.
- **Nouveau en 3e** : théorème de Thalès et sa réciproque, lignes trigonométriques (cosinus, sinus, tangente) dans le triangle rectangle, vecteurs et relation de Chasles, fonctions linéaires, affines et carré (exemples, sans théorie générale), résolution graphique d'équations et d'inéquations, effectifs cumulés, médiane et quartiles, boîte à moustaches, probabilités avec la formule d'union, simulations, algorithmique avec boucles conditionnelles.
- **Fonctions** : « Fonction, vocabulaire : image, antécédents ». On dit « l'image de 3 par la fonction f », « un antécédent de 7 ». La notation $x \mapsto 2x + 3$ et la notation $f(x)$ s'emploient progressivement (« Les notations fonctionnelles de type P(A), p(t) ainsi que la flèche → sont utilisées progressivement »).
- **Fonction affine** : $x \mapsto ax + b$, avec $a$ le **coefficient directeur** et $b$ l'**ordonnée à l'origine** ; linéaire si $b = 0$ (situation de proportionnalité).
- **Trigonométrie** : dans un triangle rectangle, $\cos \widehat{A} = \dfrac{\text{côté adjacent}}{\text{hypoténuse}}$, et de même pour sinus et tangente. L'angle se retrouve avec la calculatrice (touches Arccos, Arcsin, Arctan) : on écrit « la calculatrice donne », pas $\cos^{-1}$.
- **Probabilités** : expérience aléatoire, issue, événement, événement contraire ; « Connaitre et appliquer la relation P(A ∪ B) + P(A ∩ B) = P(A) + P(B) ».
- **Retirés du programme de 3e** (ne pas les présenter comme attendus) : rotations, homothéties, triangles égaux, triangles semblables.
- **Pensée informatique** : variables, boucles, instructions conditionnelles, d'abord en programmation par blocs.

### 3.2 Seconde (programme 2026)

- **Ensembles et logique** : ensembles de nombres $\mathbb{N}, \mathbb{Z}, \mathbb{D}, \mathbb{Q}, \mathbb{R}$, intervalles $[a\,;\,b]$, ensemble vide, implication, réciproque, contraposée.
- **Fonctions** : ensemble de définition, courbe représentative, fonction croissante ou décroissante sur un intervalle, tableau de variations, maximum, minimum. Fonctions de référence : carré, inverse, racine carrée, cube, valeur absolue (définition, variations, courbe).
- **Vecteurs** : vecteur associé à une translation, coordonnées dans une base orthonormée, colinéarité, déterminant de deux vecteurs.
- **Statistiques et probabilités** : moyenne, écart type, médiane, quartiles ; tableaux croisés d'effectifs (qui préparent les probabilités conditionnelles de première).
- **Automatismes** : identités remarquables, inéquations du premier degré.
- **Algorithmique (Python)** : variable, affectation, instruction conditionnelle, boucle bornée (`for`), boucle non bornée (`while`), fonction.

### 3.3 Première (programme 2026, spécialité et technologique)

Parties du programme de spécialité : « Algèbre », « Analyse », « Géométrie », « Probabilités et statistiques », « Algorithmique et programmation », et les parties transversales « Vocabulaire ensembliste et logique » et « Automatismes ».


- **Dérivation** : taux de variation, **nombre dérivé** $f'(a)$, tangente, approximation affine, fonction dérivée ; fonction exponentielle, dérivée de $t \mapsto e^{at}$.
- **Second degré** : fonction polynôme du second degré, forme canonique, discriminant $\Delta$, racines, signe.
- **Suites** : suites arithmétiques et géométriques, terme de rang $n$ ; cas des suites sans limite.
- **Géométrie** : « Produit scalaire à partir de la projection orthogonale et de la formule avec le cosinus. Caractérisation de l'orthogonalité. » ; « Bilinéarité, symétrie. En base orthonormée, expression du produit scalaire et de la norme, critère d'orthogonalité. »
- **Trigonométrie** : « Cercle trigonométrique. Longueur d'arc. Radian. » ; « Enroulement de la droite sur le cercle trigonométrique. Image d'un nombre réel. » ; « Cosinus et sinus d'un nombre réel. Lien avec le sinus et le cosinus dans un triangle rectangle. Valeurs remarquables. » ; « Fonctions cosinus et sinus. Parité, périodicité. Courbes représentatives. » Pas de formules d'addition en Première.
- **Probabilités** : « Probabilité conditionnelle d'un événement B sachant un événement A de probabilité non nulle. Notation PA(B). », c'est-à-dire $P_A(B)$, arbre pondéré, indépendance, formule des probabilités totales, variable aléatoire, espérance, variance, écart type, linéarité de l'espérance, formule de König-Huygens, répétition de $n$ épreuves de Bernoulli pour $n \leq 4$.
- **Première technologique** : polynômes de degré 3 (courbe, racines), statistique à deux variables (nuage de points, ajustement affine, point moyen).
- **Première STI2D (physique-chimie et mathématiques, 2019)** : « Cercle trigonométrique, radian », angles orientés, fonctions $t \mapsto A\cos(\omega t + \varphi)$ ; nombres complexes : forme algébrique, conjugué, module, affixe, argument et forme trigonométrique ; dérivées et primitives, méthode d'Euler.

### 3.4 Terminale (programme 2019, en vigueur jusqu'en juin 2027)

- **Spécialité** : limites de suites et de fonctions, continuité, théorème des valeurs intermédiaires, convexité, fonction logarithme népérien $\ln$, fonctions sinus et cosinus, primitives, équation différentielle $y' = ay + b$, calcul intégral, dénombrement, loi binomiale, sommes de variables aléatoires, inégalité de Bienaymé-Tchebychev, loi des grands nombres, géométrie dans l'espace.
- **Mathématiques expertes** (option) : nombres complexes (point de vue algébrique, forme exponentielle $e^{i\theta}$), **formules d'addition et de duplication**, arithmétique, graphes et matrices.
- **Terminale STI2D** : forme exponentielle des complexes et opérations sous forme trigonométrique (« La notation exponentielle et les opérations entre nombres complexes sous forme trigonométrique sont étudiées en classe terminale »).
- **Attention** : la **loi normale** n'est plus au programme de la spécialité de terminale générale ; un cours qui la présente le fait au niveau BUT (fiche F115). Les formules d'addition et les nombres complexes ne sont pas dans la spécialité seule : le cours dit « mathématiques expertes ou STI2D ».

### 3.5 BUT Génie mécanique et productique (BAC+1 à BAC+3)

- **Compétences** (communes à tous les parcours) : **Spécifier**, **Développer**, **Réaliser**, **Exploiter** ; la cinquième dépend du parcours : Commercialiser, Développer durablement, Innover, Manager, Virtualiser.
- **Niveaux** : Spécifier, « Déterminer le besoin d'un client dans un cas simple » (niveau 1), « … dans un cas industriel en collaboration » (2), « … dans un cas industriel » (3) ; Développer, « Proposer des solutions dans un cas simple / complexe / validées » ; Réaliser, « Concrétiser une solution simple / complexe en collaboration / complexe » ; Exploiter, « Déterminer les sources d'information en entreprise / Utiliser les outils permettant d'évaluer les performances / Mettre en oeuvre une amélioration suivant une démarche structurée ».
- **Ressource R1.03, Mathématiques appliquées et outils scientifiques** (semestre 1), mots-clés : « Grandeurs physiques, équations aux dimensions, calcul algébrique et littéral, géométrie plane, probabilités, statistiques, vecteurs, trigonométrie, fonctions, dérivées ». Elle se poursuit à chaque semestre (R2.04, R3.04…).
- **Ressource R1.01, Mécanique**, mots-clés : « Liaisons, modéliser, isoler, torseur, statique » ; contenus : moment d'une force, torseurs, modélisation des liaisons, frottement, principe fondamental de la statique (PFS), isostatisme et hyperstatisme.
- **Autres ressources** : R1.02 Science des matériaux, R1.03 Ingénierie de construction mécanique, R1.07 et R2.08 Métrologie, R2.02 Dimensionnement des structures, R2.09 Organisation et pilotage industriel, R2.12 Informatique.
- **Fiches du PPN 2010** citées dans nos titres : F111 Dérivées, différentielles ; F115 Probabilités / Statistiques ; F211 Calcul intégral (et équations différentielles d'ordre 1 et 2) ; F212 Algèbre linéaire ; F311 Fonctions de plusieurs variables, incertitudes ; F411 Courbes ; F112 et F213 RDM ; F113 Statique du solide ; F214 Cinématique ; F233 Conduite et gestion de projet ; F333 Gestion de production ; F334 Qualité – Maintenance ; F116 Informatique générale ; F317 Base de données.
- **Notations du supérieur** : $P(A \mid B)$ est acceptée au BUT ; au lycée, on écrit $P_B(A)$.

### 3.6 Ingénieur (Cnam, mécanique, parcours structure)

- **Unités** de 1re année : UTC604 Mathématiques pour ingénieur, UTC402 Introduction à la mécanique des solides déformables, UTC403 Physique des vibrations et des ondes, MEC121 Mécanique des solides, MEC124 Analyse et modélisation des mécanismes, MEC125 Vibrations des structures ; 2e année : MEC101 Introduction aux éléments finis, MEC122 Mécanique des milieux continus ; 3e année : MEC242 Mécanique non linéaire des structures. Management au choix : GDN100 Management de projet, FAB121 Outils et méthodes du Lean, MTR107 Introduction au management qualité.
- **Blocs de compétences RNCP 39056** : BC01 « Formuler et rédiger les éléments d'étude ou de prescription de produits ou systèmes mécaniques industriels complexes » ; BC02 « Concevoir, dimensionner et protyper [sic] des produits ou des systèmes mécaniques industriels complexes » ; BC03 « Industrialiser des produits ou systèmes mécaniques industriels complexes » ; BC04 « Installer, mettre en service, maintenir et faire évoluer techniquement les systèmes mécaniques industriels complexes ».
- **Usage dans nos cours** : ces contenus vont dans les sous-parties `## Approfondissement : …` des cours BAC+3, avec le vocabulaire de l'unité citée.

### 3.7 Termes à éviter (contrôlés)

La liste exacte est dans `writing.vocabulary` de `tools/format-rules.json`. Un terme cité entre guillemets « … » (par exemple dans un piège) est accepté.

| À éviter | Écrire | Pourquoi |
|---|---|---|
| écart-type | écart type | orthographe des programmes |
| fonction carrée | fonction carré | programmes de 3e et de seconde |
| hypothénuse | hypoténuse | orthographe |
| $\cos^{-1}$, $\sin^{-1}$, $\tan^{-1}$ | $\arccos$… ou « la calculatrice donne » | $\cos^{-1}$ se lit aussi $1/\cos$ |
| tg | tan | notation des programmes |
| loi de Gauss, gaussienne | loi normale | programmes du lycée et du BUT |
| kilogramme-force, kgf | newton (N) | unité SI |
| en Newtons, des Joules… | newtons, joules (minuscules) | noms d'unités SI |
| Kg, KN, Km | kg, kN, km | préfixe kilo |
| $P(A \mid B)$ en lycée | $P_B(A)$ | notation des programmes de lycée |
| IsoStat | PFS | ressource Mécanique du BUT |

### 3.8 Management de projet

- **Programme** : BUT GMP, ressource R2.09 « Organisation et pilotage industriel » (puis R3.08…), parcours Management de process industriel (compétence Manager) ; PPN 2010 F233 « Conduite et Gestion de Projet », F334 « Qualité – Maintenance » ; Cnam GDN100, FAB121, MTR107.
- **Référentiels du métier** cités par leur nom exact : ISO 21502:2020 (management de projet), ISO 9001:2026 (management de la qualité, publiée le 16 septembre 2026), PMBOK Guide 8e édition (PMI, 2025), PRINCE2 7e édition, Guide Scrum (2020).

### 3.9 Informatique

- **Programme** : BUT GMP, ressource R2.12 « Informatique » ; PPN 2010 F116 « Informatique générale » (langage structuré, tableur) et F317 « Base de données » ; Python suit le vocabulaire du lycée (§ 3.2).
- **Référentiels** : UML 2.5.1 (OMG) pour les diagrammes, documentation officielle de Python pour le langage.
- **BUT Informatique** (chapitre `informatique/conception-logicielle/`) : on cite le « Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) », dont l'annexe remplace l'annexe 15 de l'arrêté du 15 avril 2022 : compétence, niveau, ressource (R3.03, R3.04, R4.01, R5.Real.08…) et apprentissage critique entre guillemets (« AC21.04 : … »).
- **Master Informatique** (BAC+4 et BAC+5) : on cite « Master Informatique, fiche nationale RNCP39278 (France compétences) », le bloc (BC05, BC06, BC07) et la compétence entre guillemets. C'est un référentiel de compétences, sans programme de contenu national : un cours n'y passe que si son contenu dépasse le programme du BUT.
- **Développement en DDD** (règle de Timmy, 7 décembre 2026) : le code d'exemple des cours d'informatique applique le Domain-Driven Design : domaine sans dépendance à l'infrastructure, objets-valeurs immuables, noms du langage omniprésent en anglais, textes affichés en français.

## 4. La démonstration pas à pas

Règle de Timmy (19 décembre 2026) : un exercice corrigé a une démonstration ou un programme **seulement s'ils aident à comprendre**.

- **Démonstration** : utile quand la solution demande un raisonnement qu'elle ne détaille pas. Elle est **rédigée comme sur une copie**, après la solution, et repliée sous « ✎ Démonstration pas à pas ». Une solution qui détaille déjà chaque calcul n'en a pas besoin.
- **Programme Python** : utile quand il refait un calcul long, trace, simule, ou laisse changer une valeur pour voir l'effet. Un `print` d'une phrase ou d'un résultat évident est à retirer.
- Les formules du cours, elles, gardent toutes leur démonstration (§ 4 quinquies).

Quand ils sont là, leur forme est contrôlée :

~~~markdown
::: demonstration

**Données.** Ce que donne l'énoncé, avec les unités.

**On cherche.** La grandeur demandée.

**Raisonnement.** Démonstration directe : des données au résultat, par le théorème de Pythagore.

**Étape 1, nom de l'étape.** La propriété utilisée, puis le calcul :

$$AC^2 = AB^2 + BC^2$$

On remplace par les longueurs de l'énoncé :

$$AC^2 = 3^2 + 4^2 = 25$$

**Étape 2, la racine.** $AC$ est une longueur, donc positive : on prend la racine carrée.

$$AC = \sqrt{25} = 5$$

**Conclusion.** $AC = 5$ cm.

:::

```python run
print((3**2 + 4**2) ** 0.5)
```
~~~

- Une ligne `**Raisonnement.**` nomme le type de démonstration, pris dans la page [Acadomia « Comment bien rédiger une démonstration de maths »](https://www.acadomia.fr/ressources/matieres-scientifiques/comment-bien-rediger-une-demonstration-de-maths-exemples/) (`writing.reasoning_kinds`) :
  - **Démonstration directe** : des hypothèses à la conclusion, chaque déduction justifiée (« on sait que », « donc ») ; c'est le cas de presque tous les calculs ;
  - **Démonstration par contraposée** : pour « si P, alors Q », on démontre « si non Q, alors non P » ;
  - **Démonstration par récurrence** : initialisation, hérédité (on suppose P(k) vraie, on démontre P(k + 1)), conclusion ;
  - **Démonstration par l'absurde** : « Supposons que … », conséquences, contradiction (« cela contredit … »), donc la supposition est fausse ;
  - **Raisonnement par disjonction de cas** : on traite séparément des cas qui couvrent toutes les possibilités.
- Connecteurs logiques de la page Acadomia : « or », « donc », « ainsi », « alors », « supposons que », « cela contredit ».
- Quand le cours énonce une formule démontrée ailleurs, un lien mène à sa démonstration, tirée d'une source officielle ou universitaire (§ 4 quinquies) ; [demonstrations-mathematiques.com](https://www.demonstrations-mathematiques.com/) et [bibmath.net](https://www.bibmath.net/index.php) ne viennent qu'en complément.
- Une égalité par ligne, chaque formule `$$…$$` entourée de lignes vides, même dans la démonstration.
- **Étapes justifiées** (Timmy, 6 décembre 2026 : « bien plus de détail pour ce genre de simplification ») : chaque transformation algébrique est **montrée** sur sa propre ligne et **annoncée par une courte phrase** (« on ajoute $P$ aux deux membres », « on divise par $2f$, qui est positif : le sens de l'inégalité ne change pas », « application numérique »). Aucune étape sautée, aucune flèche ⟹ qui condense plusieurs transformations en une.
- Chaque étape nomme la propriété ou le théorème utilisé, avec les mots de la classe.
- La démonstration finit par une ligne `**Conclusion.**` qui répond à la question avec son unité.
- La vérification Python n'utilise que la bibliothèque standard (pas de numpy dans le navigateur) et retrouve le résultat de la conclusion.

## 4 bis. Expliquer un résultat : formel et aéré

Demande de Timmy (6 décembre 2026) : **aucun bloc de texte**. Toute explication d'un résultat suit les bonnes pratiques d'explication : on dit d'où l'on part, ce que l'on fait, ce que l'on trouve, puis ce que cela veut dire. Chaque idée tient sur une puce courte.

~~~markdown
**Ce que cela représente.**

- **Données.** $n = 12$ temps de cycle rangés, en secondes : $x_1 = 41$, $x_2 = 42$, …, $x_{12} = 52$.
- **Méthode.** Rangs des quartiles :

  $$\frac{n}{4} = \frac{12}{4} = 3 \qquad \frac{3n}{4} = \frac{3 \times 12}{4} = 9$$

- **Résultat.** $Q_1 = x_3 = 42$ s et $Q_3 = x_9 = 46$ s.
- **Interprétation.** La boîte est étroite : la moitié des cycles sont réguliers.

**Sur le graphe.**

- **Boîte.** Elle va de $Q_1 = 42$ à $Q_3 = 46$ s.
- **Moustache de droite.** Elle est longue : deux cycles lents, 49 et 52 s.
- **Interprétation.** Ce sont ces deux cycles qu'il faut expliquer.
~~~

- Le marqueur (« Ce que cela représente. », « Sur le graphe. », « Sur les graphes. », « Sur le schéma. ») est **seul sur sa ligne**, suivi d'une ligne vide et d'une liste.
- Chaque puce commence par une **étiquette en gras finie par un point**.
- « Ce que cela représente. » : **Données.**, **Méthode.** (s'il y a un calcul), **Résultat.**, **Interprétation.**, dans cet ordre.
- « Sur le graphe. » : une puce par élément du dessin (« **Panneau 1.** », « **Courbe orange.** »), la dernière est **Interprétation.**
- **Calcul littéral** (Timmy, 6 décembre 2026 : « manuscrit » veut dire **littéral, avec les symboles**) : les puces **Méthode.** et **Résultat.** écrivent le calcul avec les symboles, dans une formule `$…$` ou un bloc `$$…$$` placé sous la puce, qui contient une relation (=, ≈, <, ≤…). « Le quart de 12 est 3 » s'écrit $\frac{n}{4} = \frac{12}{4} = 3$ ; « $Q_1$ est la 3e valeur, 42 s » s'écrit $Q_1 = x_3 = 42$ s. Il en va de même dans les démonstrations : chaque étape est une égalité ou une inégalité écrite avec les symboles.
- Une puce fait au plus **40 mots** ; un paragraphe de prose au plus **60 mots** (une formule compte pour un mot). Un calcul long va dans un bloc `$$…$$` sur sa propre ligne.

## 4 ter. Le détail des calculs : `:::: calcul`

Demande de Timmy (6 décembre 2026) : détailler davantage la résolution littérale, et laisser le lecteur choisir le détail dans une liste, du résultat seul jusqu'à toutes les étapes. Ce n'est **pas** le niveau scolaire (« Lire au niveau ») : c'est la profondeur des calculs. Sur le site, la liste « Détail des calculs » règle tous les calculs de la page, et les boutons « − détail » / « + détail » d'un calcul le règlent seul.

Chaque résolution littérale (dérivée, équation, simplification, application numérique) s'écrit dans un bloc `:::: calcul` (quatre deux-points, pour qu'il puisse aller dans une `::: demonstration`). Une puce par étape, qui commence par son niveau :

| Niveau | Nom affiché | Ce que l'étape apporte |
|---|---|---|
| `[1]` | Résultat seul | le résultat, toujours la **dernière** étape |
| `[2]` | Étapes clés | les étapes qu'un cours montrait jusqu'ici |
| `[3]` | Détaillé | les objets intermédiaires ($u$, $u'$…) et la règle appliquée |
| `[4]` | Toutes les étapes | chaque règle citée, chaque simplification, chaque condition ($X > 0$…) |

~~~markdown
:::: calcul Dérivée de √(1 + x²)
- [3] On repère une fonction composée : l'intérieur est $u(x) = 1 + x^2$.
- [4] La racine se dérive ainsi pour $X > 0$, et ici $1 + x^2 \ge 1 > 0$ :

  $$\left(\sqrt{X}\right)' = \frac{1}{2\sqrt{X}}$$

- [3] Dérivée de l'intérieur : $u'(x) = 2x$.
- [3] La règle de la composée donne $\left(\sqrt{u}\right)' = \dfrac{u'}{2\sqrt{u}}$.
- [2] On remplace $u$ et $u'$ :

  $$\left(\sqrt{1 + x^2}\right)' = \frac{2x}{2\sqrt{1 + x^2}}$$

- [4] Le facteur 2 est en haut et en bas : on simplifie par 2.
- [1] Résultat :

  $$\left(\sqrt{1 + x^2}\right)' = \frac{x}{\sqrt{1 + x^2}}$$

::::
~~~

- Une étape s'affiche quand son niveau est inférieur ou égal au niveau choisi : chaque niveau doit se lire seul, sans phrase qui renvoie à une étape cachée.
- Une suite d'étape (un bloc `$$…$$`) est décalée de 2 espaces sous sa puce, entourée de lignes vides.
- Tout calcul a au moins une étape `[4]` : le lecteur qui demande toutes les étapes doit voir plus que les autres.
- Contrôlé par le vérificateur (code `calcul`, section `calculation_steps` de `tools/format-rules.json`) dans tous les cours.

### Les démonstrations sur une fonction, toujours pas à pas

Règle de Timmy (6 décembre 2026, 21 h 59) : « toute la démonstration des fonctions doivent être détaillées pas à pas dans les cours et les exercices ».

- Toute démonstration `::: demonstration` qui travaille sur une fonction (notation $f(x)$, dérivée, primitive, intégrale, limite, $\ln$, $\exp$, $\sin$, $\cos$…) contient un bloc `:::: calcul` qui écrit chaque transformation.
- Ce bloc a au moins une étape `[3]` (objets intermédiaires et règle appliquée) et une étape `[4]` (chaque règle citée, chaque simplification, chaque condition).
- La règle vaut aussi dans le texte du cours, hors exercices : une propriété démontrée dans « Ce que la notion représente » ou « Les règles » suit le même modèle.
- Contrôlé par le vérificateur (code `demo-fonction`, section `function_demonstrations` de `tools/format-rules.json`) dans les dossiers de `function_demonstrations.folders` : un fil y entre quand il a été repris. `python3 tools/function_demonstrations.py` liste les cours qui restent à reprendre.

## 4 quater. Le texte adapté au niveau de lecture : `::: niveau`

Demande de Timmy (6 décembre 2026, précisée à 21 h 58) : le texte **s'adapte tout seul** au niveau de lecture. Quand le lecteur choisit sa classe dans « Lire au niveau », les passages écrits pour plusieurs classes changent aussitôt ; une page imprimée ou un PDF indique en tête le niveau choisi.

Un passage s'écrit une fois par classe, en blocs qui se suivent (séparés seulement par des lignes vides). Chaque bloc nomme la **première** classe pour laquelle il est écrit. Juste avant le premier bloc, un **repère caché** nomme la zone et donne sa plage de classes (choix A de Timmy, 13 décembre 2026) :

~~~markdown
<!-- zone-niveau definition-trinome : 3ème → Première -->
::: niveau 3ème
Une fonction de degré 2 dessine une courbe en forme d'arche : la parabole.
Elle monte, atteint un sommet, puis redescend (ou l'inverse).
:::

::: niveau Seconde
Une fonction du second degré s'écrit $f(x) = ax^2 + bx + c$, avec $a \neq 0$ ; sa courbe est une parabole.
:::

::: niveau Première
Une fonction polynôme du second degré s'écrit $f(x) = ax^2 + bx + c$ avec $a \neq 0$.
Sa courbe est une parabole tournée vers le haut si $a > 0$, vers le bas si $a < 0$.
:::
~~~

- **Repère caché** : `<!-- zone-niveau <nom> : <première classe> → <dernière classe> -->`, sur sa propre ligne, juste avant la zone (une ligne vide permise). Le nom est en minuscules, sans espace (mots séparés par des tirets), unique dans le cours : c'est lui que le prompt de rédaction et les agents citent pour désigner la zone (« réécris la zone `definition-trinome` »). La plage est celle des variantes écrites. Le site retire la ligne : le lecteur ne la voit pas.
- **Plage des classes** (Timmy, 13 décembre 2026) : de **N-2 à N**, N étant la classe du cours (champ `classe`). Un cours de première a des variantes de 3ème à Première, un cours de BAC+1 de Première à BAC+1. Jamais au-dessus de la classe du cours ; la variante de la classe du cours est toujours écrite, en dernier.
- Le site montre la variante écrite pour la classe du lecteur, ou la dernière écrite avant elle ; un lecteur plus jeune que toutes les variantes lit la plus simple. Sans choix, on lit la variante de la classe du cours.
- Les classes viennent de l'échelle `classes` de `index.md`, rangées de la plus jeune à la plus avancée, une fois chacune ; au moins deux variantes.
- Chaque variante se lit seule : mêmes notions, mêmes nombres, mots et notations de sa classe (§ 3). Les démonstrations, formules de référence et codes Python restent hors de ces blocs, en notation mathématique : ils ne changent pas avec le niveau.
- Ce n'est ni le texte facile à lire (`::: facile`, pour les lecteurs reconnus par la MDPH), ni le détail des calculs (`:::: calcul`).
- Contrôlé par le vérificateur dans tous les cours (codes `niveau-classe`, `niveau-ordre`, `niveau-seul`, `niveau-cours`, `niveau-bloc`, `niveau-plage`, `niveau-repere`, `niveau-repere-double`, `niveau-repere-plage` ; section `level_text` de `tools/format-rules.json`).

## 4 quinquies. La démonstration des formules et la qualité des sources

Demande de Timmy (7 décembre 2026) : « pour chaque formule théorique […] je veux leur démonstration mathématique. Cette démonstration doit être issue de sources officielles dans leur domaine. Si tu n'en trouves pas, recherche suivant des critères qui gardent la qualité universitaire de l'information (à appliquer sur tous les agents). La démonstration doit être proposée (dépliement), pas affichée. »

- Dans la section « Les formules », chaque partie `##` qui montre une formule `$$…$$` se termine par sa démonstration, **repliée** : `::: demonstration <titre>` (le site affiche « Démonstration : <titre> », fermée ; l'impression l'ouvre).
- Même forme que la démonstration d'un exercice (§ 4) : **Données.**, **On cherche.**, **Raisonnement.**, étapes justifiées, détail `:::: calcul` dès qu'on transforme une fonction (§ 4 ter), **Conclusion.** Quand le programme admet le cas général, la conclusion le dit et renvoie au résultat universitaire.
- Dernière ligne : `**Source.** [auteur, titre, établissement, année, numéro du théorème](adresse)`, puis `:::`.
- **Ordre de recherche** (fichier `tools/source-quality.json`, le même pour tous les agents) :
  1. une source **officielle** du domaine : programme et documents ressources (BO, Éduscol), texte de loi ou de règlement, norme ; les domaines officiels sont ceux du registre `tools/official-sources.json` ;
  2. à défaut, une source **universitaire** qui répond à tous les critères : auteur identifiable avec son établissement, établissement d'enseignement supérieur ou de recherche ou éditeur universitaire, document relu ou validé (revue à comité de lecture, thèse, HAL, polycopié d'un cours donné), daté, démonstration complète ;
  3. un site pédagogique (bibmath, demonstrations-mathematiques, Acadomia) ne vient qu'**en complément**, jamais seul ; forums, blogs sans auteur, textes générés par une IA ne sont jamais des sources.
- Un site qui répond aux critères mais n'est pas encore classé s'ajoute à `tools/source-quality.json` (catégorie `universitaire`), dans la même PR que le cours, avec ses tests verts.
- Contrôles de `tools/check_format.py` : `preuve-formule` (une formule sans démonstration, dans les cours de `formula_proofs.folders`) et `source-demonstration` (source absente, inconnue ou seulement pédagogique ; une ligne **Source.** est contrôlée dans tous les cours).
- Premier cours repris : [Intégrales](../mathematiques/fil-1-linearite/integrales.md) (sources : programme de terminale sur Éduscol ; J.-C. Breton, *Intégrale de Riemann*, université de Rennes 1).

## 5. Ce que contrôle le vérificateur

Pour les dossiers de `writing.folders` :

| Code | Règle |
|---|---|
| `programme` | une ligne `> **Programme officiel** · <programme> · <partie du programme>` sous la ligne du fil rouge ; le programme cité est l'un de ceux de la classe du cours (`writing.programmes_by_grade`) |
| `vocabulaire` | aucun terme de `writing.vocabulary` (hors citation « … ») ; certains seulement pour certaines classes |
| `virgule-decimale` | pas de point décimal dans le texte ni dans les formules (`maths-virgule` pour les chapitres de maths) |
| `unite-espace` | une espace entre le nombre et son unité (`writing.units`) |
| `demonstration` | chaque bloc `::: demonstration` est refermé par `:::` et finit par `**Conclusion.**` ; le bloc reste facultatif dans un exercice (§ 4) |
| `raisonnement` | chaque démonstration a une ligne `**Raisonnement.**` qui nomme l'un des cinq types de la page Acadomia (`writing.reasoning_kinds`), dans les fils de `writing.reasoning_folders` : un fil y entre quand il est réécrit avec cette ligne, ou quand l'agent vérificateur l'a ajoutée |
| `agents` | chaque cours des dossiers d'un agent a toutes ses passes dans le journal (`guide-redaction/journal-agents.json`), numérotées 1, 2, 3…, chacune avec ses constats ; la dernière a l'empreinte du texte actuel ; le registre des agents est complet (nom, fonction, distribution, origine, nationalité, pile MCP, guide, sources, passes) |

Pour les dossiers de `writing.explanation.folders` :

| Code | Règle |
|---|---|
| `explication` | marqueur seul sur sa ligne, liste de puces « - **Étiquette.** … » ; étiquettes dans l'ordre et puce finale **Interprétation.** (`writing.explanation.markers`) ; puce d'au plus `item_max_words` mots |
| `paragraphe-long` | aucun paragraphe de prose de plus de `paragraph_max_words` mots |
| `calcul-litteral` | les puces de `writing.explanation.literal.labels` (Méthode, Résultat) contiennent un calcul écrit avec les symboles : une formule `$…$` ou `$$…$$` qui contient l'une des relations de `writing.explanation.literal.relations` |

| `etape-justifiee` | dans une démonstration, pas de flèche d'implication (`writing.explanation.steps.implications`) dans une formule, et jamais deux formules `$$…$$` qui se suivent sans une phrase entre elles |

Pour les dossiers de `function_demonstrations.folders` :

| Code | Règle |
|---|---|
| `demo-fonction` | chaque démonstration qui parle d'une fonction (`function_demonstrations.patterns`) contient un bloc `:::: calcul` avec des étapes aux niveaux de `function_demonstrations.required_levels` ([3] et [4]) |

Pour tous les cours :

| Code | Règle |
|---|---|
| `source-officielle` | le programme de la ligne `> **Programme officiel**` est un texte du registre des sources officielles (`tools/official-sources.json`) qui s'applique aujourd'hui ; un texte remplacé est refusé, avec le nom de son remplaçant |
| `source-lien` | un lien dont le texte nomme un texte officiel (`official_sources.official_markers` : BO, arrêté, décret, Journal officiel, règlement (UE)…) pointe vers un domaine officiel du registre (État français, Union européenne, ONU), jamais vers une copie |
| `source-registre` | le registre garde ses invariants (adresse sur un domaine de son autorité, remplaçant connu, date de fin d'un texte remplacé) et chaque texte est revérifié au plus tard `policy.max_age_days` jours (31) après sa dernière vérification |
| `filiere-inconnue`, `filiere-classe`, `filiere-double` | le champ `filiere` (liste : collège, lycée, BUT, prépa, licence, master, ingénieur) ne nomme que des filières du catalogue (`tracks` de `format-rules.json`), une fois chacune, qui ont la classe du cours |
| `filiere-programme` | un cours commun à plusieurs filières cite, dans sa ligne `> **Programme officiel**`, un programme de **chacune** de ses filières ; il apparaît dans la page de progression de chaque filière, sans copie |
| `filiere-absente` | le champ `filiere` est obligatoire dans les dossiers de `tracks.required_folders` |
| `filiere-registre` | chaque programme d'une filière est une citation exacte du registre des sources officielles |
| `filiere-progression` | la partie « # Les cours par filière » de chaque page de `tracks.progression.pages` (maths : `mathematiques/parcours/progression-filieres.md`) est à jour : la régénérer par `python3 tools/track_progression.py` après tout changement de filière |

Un bloc `::: demonstration` est toujours refermé par `:::`.


## 6. Les agents IA et leurs passes

Le registre des agents IA est dans [`tools/agents.json`](../tools/agents.json) : pour chaque agent, son **nom**, sa **fonction**, sa **distribution** (modèle et éditeur : Claude Opus 5.5, d'Anthropic), son **origine** (plateforme, éditeur, environnement), sa **nationalité** (pays de l'éditeur), sa **pile MCP** complète (chaque serveur et son rôle) et ses outils intégrés, son **guide** et les **sources** de sa fonction (ici les programmes officiels). Ces faits sont relevés sur la fiche de session de chaque agent ; on les remet à jour quand un agent change de modèle ou d'outils. L'**agent prof**, c'est ce guide appliqué à un cours.

- **Nombre de passes** : réglage global `passes` de l'agent dans `tools/agents.json` (**3** pour l'agent prof). Le vérificateur l'applique à tous les cours des dossiers de l'agent (`folders_from` : pour l'agent prof, `writing.folders`).
- **Objet de chaque passe** (`focus`) : 1, réécriture (programme, ton, vocabulaire, démonstrations, Python) ; 2, exactitude (chaque calcul refait, chaque dessin confronté au texte) ; 3, lecture de l'élève (notions hors programme, étapes et phrases au niveau de la classe, liens).
- **Agent des sources officielles** (`sources`, 1 passe par cours des mêmes dossiers) : il confronte le programme et les textes cités au registre et au site de l'autorité qui les publie, et tient le registre à jour ; méthode au § 8. Ordre des agents : prof, puis sources officielles, puis humaniseur et vérificateurs.
- **Enregistrer une passe**, une fois le cours relu et corrigé : `python3 tools/agent_pass.py prof <cours.md> "<constats>"`. L'outil ajoute le numéro, la date, l'objet et l'**empreinte** du cours. Si le cours change après sa dernière passe, le vérificateur demande une nouvelle passe.
- **Agent vérificateur (calcul littéral)**, `verificateur` : il passe **après** l'agent prof, **3 passes** sur chaque calcul littéral (en symboles, avant l'application numérique) et chaque démonstration de chaque cours réécrit (demande de Timmy) : 1, calculs (chaque valeur refaite, unités, arrondis, accord entre énoncé, démonstration, Python et dessins) ; 2, démonstrations (type de raisonnement, hypothèses, justification de chaque étape, connecteurs, conclusion, lien vers la démonstration d'une formule) ; 3, contre-calcul (chaque calcul refait par un autre chemin, puis relecture de correcteur). Il est **en service** depuis le 6 décembre 2026 (`"active": true` dans le registre). Ses sources : la page Acadomia, demonstrations-mathematiques.com, bibmath.net, mathformulas.in, mathreference.org, Éduscol et le programme du BUT. Il corrige lui-même les erreurs : son registre porte `"amends": ["prof"]`, donc quand il corrige un cours après les passes du prof, sa propre passe sur le texte corrigé suffit, le prof n'a pas à repasser. `python3 tools/agent_pass.py verificateur <cours.md> "<constats>"`.

- **Agent vérificateur de Python**, `verificateur-python` : son outil [`tools/check_python.py`](../tools/check_python.py) tourne **dès maintenant sur tous les cours**, lancé par `check_format.py` : chaque bloc ` ```python run ` est exécuté deux fois dans un Python isolé (`python -I`, avertissements traités comme des erreurs, dossier vide, durée et mémoire limitées). Erreurs : syntaxe (une chaîne non brute avec `\s` casse le LaTeX), module absent du navigateur (pas de numpy), `input`/`open`/`eval`…, plantage, durée, aucune sortie ou plus de 40 lignes, sortie qui change (hasard sans `random.seed(1)` ou `random.Random(1)`, ordre d'un ensemble). Avertissements : nombre non arrondi, aucune valeur de la conclusion retrouvée dans la sortie. Ses **3 passes** (exécution, concordance avec le texte et la démonstration littérale, lecture du code : noms, PEP 8, une étape par ligne) sont en service, comme celles de l'agent vérificateur du calcul littéral. Sources : documentation Python en français, PEP 8, contraintes de Pyodide. Les valeurs (modules permis, limites) sont dans la section `python_check` de `format-rules.json`.

### Le modèle que chaque agent fait respecter

Demande de Timmy, 19 décembre 2026. Le détail est dans le [guide d'ordonnancement](ordonnancement-structure-cours-pour-affichage-web.md). Un cours est réussi quand son lecteur retrouve vite la notion, la comprend sans tout relire et peut se fier aux calculs.

| Agent | Ce qu'il regarde en plus de ses passes |
|---|---|
| `redacteur`, `redacteur-rdm`, `elements-finis` | l'accueil du lecteur (§ 4.3) ; 7 exercices de difficulté 1 à 5 ; 3 pièges au moins, 5 visés, chacun utile ; aucune longueur minimale, 100 Ko au plus |
| `prof` | chaque objectif est entraîné par les exercices qu'il cite ; chaque question demande une seule chose et dit quoi rendre ; une démonstration ou un programme d'exercice reste seulement s'il aide à comprendre (§ 4) ; un mot technique gardé est défini |
| `verificateur` | les cinq réponses finales sont justes et renvoient à la bonne partie ; une preuve reste en symboles et donne ses nombres à la fin ; chaque piège montre une vraie erreur et son vrai calcul |
| `verificateur-python` | un programme qui n'affiche qu'une phrase ou un résultat évident est à retirer |
| `sources` | chaque source citée sous une preuve est reprise une seule fois dans « Sources du cours » ; 1 ou 2 vidéos, sur un site de confiance |
| `schemas` | un dessin n'est pas seul à porter une information ; ses étiquettes ne se recouvrent pas sur un écran de téléphone |
| `humaniseur`, `texte-fr`, `lecture` | les cinq questions se comprennent seules, à l'écrit comme à l'oral |

## 7. Réécrire un fil, pas à pas

1. Relire chaque cours avec le § 3 de sa classe : termes, notations, notions hors programme (à mettre en approfondissement).
2. Ajouter la ligne `> **Programme officiel**` ; vérifier que la partie citée existe bien dans le programme.
3. Réécrire les explications dans le ton du § 2 ; refaire chaque calcul et chaque dessin.
4. Ajouter aux exercices la démonstration et le programme Python qui aident à comprendre (§ 4) ; `check_format.py` lance chaque bloc Python (§ 6, agent vérificateur de Python).
5. Ajouter le dossier à `writing.folders` et `demonstrations.folders`.
6. Faire les 3 passes de l'agent prof (§ 6) et, quand il est en service, les 3 passes de l'agent vérificateur et les enregistrer, puis `python3 tools/check_format.py .` à 0 erreur.
7. Une PR par fil, avec des captures, fusionnée seulement avec l'accord de Timmy.

## 8. L'agent des sources officielles

Demande de Timmy (6 décembre 2026) : un agent spécialisé dans les **sources officielles**, qui utilise les textes de l'**État français**, de l'**Union européenne et de la zone euro** et de l'**ONU** pour tout ce qui est officiel ou réglementaire, qui est **toujours à jour**, et qui sert pour les sources dans le contrôle des cours.

### Ce qu'il fait

1. **Il tient le registre** [`tools/official-sources.json`](../tools/official-sources.json) : les autorités et leurs domaines web, puis chaque texte cité par les cours, avec :
   - sa **citation**, écrite exactement comme dans la ligne `> **Programme officiel**` des cours ;
   - son **adresse** sur le site de l'autorité qui le publie (jamais une copie) ;
   - son **état** : `en vigueur`, `remplacé` (avec le texte qui le remplace) ou `abrogé` ;
   - ses **dates d'application** (`applies_from`, `applies_until`) ;
   - la date de sa **dernière vérification** (`verified`) et une note.
2. **Il passe sur chaque cours réécrit** (1 passe, enregistrée par `python3 tools/agent_pass.py sources <cours.md> "<constats>"`) : il confronte le programme cité et les textes officiels nommés au registre, et le registre au site officiel.
3. **Il revérifie le registre** au plus tard tous les 31 jours (`policy.max_age_days`). Le relevé du lundi le prévient une semaine avant (`policy.warn_after_days`), et annonce les textes qui cessent de s'appliquer dans l'année (`policy.horizon_days`).

### Où chercher, dans l'ordre

| Autorité | Textes | Sites |
|---|---|---|
| État français | lois, décrets, arrêtés (version consolidée, en vigueur à une date) | [Légifrance](https://www.legifrance.gouv.fr/), [Journal officiel](https://www.journal-officiel.gouv.fr/) |
| État français | programmes scolaires et universitaires | [BO de l'Éducation nationale](https://www.education.gouv.fr/bulletin-officiel), [BO de l'Enseignement supérieur](https://www.enseignementsup-recherche.gouv.fr/fr/bulletin-officiel), [Éduscol](https://eduscol.education.gouv.fr/) |
| État français | certifications professionnelles | [France compétences, RNCP](https://www.francecompetences.fr/recherche_certificationprofessionnelle/) |
| Union européenne, zone euro | règlements, directives, décisions ; textes de la Banque centrale européenne | [EUR-Lex](https://eur-lex.europa.eu/), [BCE, l'euro](https://www.ecb.europa.eu/euro/) |
| ONU et institutions | traités, conventions, recommandations | [Collection des traités](https://treaties.un.org/), [ONU](https://www.un.org/fr/), [Unesco](https://www.unesco.org/fr), [OIT](https://www.ilo.org/fr) |

Un résumé (site de cours, syndicat, éditeur, encyclopédie) peut aider à trouver un texte, jamais à le citer.

### Comment vérifier un texte

1. Ouvrir le texte sur le site de l'autorité ; pour une loi ou un arrêté, prendre la **version en vigueur** à la date du jour sur Légifrance.
2. Lire l'article d'**application** (« entrent en application à la rentrée… ») et l'article qui **remplace** ou **abroge** un texte plus ancien.
3. Chercher un texte plus récent sur le même objet (BO récents, Légifrance « texte modifié par »).
4. Mettre le registre à jour : état, dates, remplaçant, `verified` à la date du jour, note qui dit ce qui a été lu.
5. Lancer `python3 tools/check_format.py .` : un cours qui cite un texte remplacé ou pas encore applicable apparaît en erreur `source-officielle` ; on corrige sa ligne de programme, puis on refait les passes demandées.

### Ce que contrôle le vérificateur

| Code | Règle |
|---|---|
| `source-officielle` | le programme cité est un texte du registre qui s'applique aujourd'hui |
| `source-lien` | un lien qui nomme un texte officiel pointe vers un domaine officiel du registre |
| `source-registre` | le registre est cohérent et revérifié depuis moins de 31 jours |
| `agents` | chaque cours réécrit a sa passe de l'agent des sources, faite sur le texte actuel |

Le relevé hebdomadaire est `python3 tools/check_sources.py` : il écrit `verif-sources.md`, que le contrôle du lundi publie dans le ticket GitHub « Sources officielles à revérifier ».

### Code

Conception par le domaine (DDD), dans [`tools/official_sources/`](../tools/official_sources/) :

- `domain.py` : `Authority`, `OfficialText`, `Policy` et l'agrégat `SourceRegistry` avec ses invariants ;
- `citations.py` et `review.py` : services d'application (contrôle d'un cours, relevé hebdomadaire) ;
- `repository.py` : lecture du registre JSON.

Les tests sont dans `tests/test_official_sources.py` (domaine, contrôle, vrai registre) et dans la classe `TestOfficialSources` de `tests/test_check_format.py` (vérificateur).

## 9. L'agent schémas : chaque dessin lu comme une image

Demande de Timmy (6 décembre 2026) : un agent qui vérifie les schémas **en les lisant comme une image**, pour les mathématiques, les statistiques et la physique, sur les nouveaux cours et sur tous les cours.

### Ce qu'il fait

1. Il rend la **planche** du cours : tous ses dessins, numérotés, chacun sous le texte que le cours en donne (texte de l'image).

   ```
   python3 tools/check_figures.py <cours.md> --sheet planche.html
   chromium --headless --screenshot=planche.png --window-size=1000,6000 planche.html
   ```

2. Il **lit l'image**, dessin par dessin, comme un élève : chaque valeur, étiquette, angle, échelle, flèche, couleur et légende est-elle juste, lisible, et conforme au texte et aux calculs du cours ? Une figure géométrique a la même échelle sur x et y ; une flèche de lecture est à l'abscisse exacte ; aucune étiquette n'en cache une autre ou un trait.
3. Il **corrige** le dessin (ou le texte), puis enregistre sa passe : `python3 tools/agent_pass.py schemas <cours.md> "<constats>"`. La passe garde l'empreinte du cours **et de ses dessins** : si un dessin change ensuite, le vérificateur demande une nouvelle passe.

Il passe sur chaque cours **qui a des dessins** dans les dossiers de `figures.folders` (`format-rules.json` : `mathematiques`, statistiques comprises, et `physique`), **1 passe** par cours (réglage `passes` de l'agent dans `tools/agents.json`). Il peut corriger les cours des agents prof, sources, humaniseur et texte français sans qu'ils repassent (`amends`).

### Ce que contrôle le vérificateur, sur tous les dessins de ces dossiers

| Code | Règle |
|---|---|
| `schema-hors-cadre` | aucune étiquette ne sort du cadre (`viewBox`) : sa largeur est calculée caractère par caractère sur la police des dessins (Arial, métriques dans `tools/figure_reading/font-metrics.json`), en gras si elle l'est |
| `schema-coquille` | pas de coquille dans le titre ni dans une étiquette : termes du § 3.7, virgule décimale, usage du français (agent texte français) |
| `schema-chevauchement` | avertissement : deux étiquettes qui se recouvrent ; l'agent regarde l'image et les écarte |
| `schema-valeur` | avertissement : une valeur décimale que le texte de l'image annonce et qu'on ne lit pas sur le dessin ; l'agent vérifie qu'elle se lit autrement (graduation, aire) ou l'ajoute |
| `agents` | la passe de l'agent schémas sur chaque cours à dessins, faite sur le cours et les dessins actuels |

Une règle vaut pour les dessins de **tous** les cours, quel que soit l'agent qui les écrit : la balise `<svg>` porte `width` et `height`, égales aux dimensions du `viewBox` (`<svg xmlns="http://www.w3.org/2000/svg" width="920" height="330" viewBox="0 0 920 330">`). Sans elles, le dessin s'affiche en minuscule sur le site. Contrôle : `svg-taille`, erreur bloquante.

### Code

Conception par le domaine (DDD), dans [`tools/figure_reading/`](../tools/figure_reading/) : `domain.py` (`Label`, `Drawing`, `FigureRules`, `Finding`), `drawing.py` (lecture d'un SVG : étiquettes, taille, gras et ancrage hérités des groupes), `repository.py` (règles de `format-rules.json` et métriques de police), `review.py` (relecture automatique), `sheet.py` (planche). Tests : `tests/test_figure_reading.py` et la classe `TestFigureAgent` de `tests/test_check_format.py`.
