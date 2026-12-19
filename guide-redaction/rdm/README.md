# Guide de l'agent rédacteur de résistance des matériaux

Ce guide est celui de l'agent `redacteur-rdm` (registre `tools/agents.json`). Il rédige les cours de `resistance-des-materiaux/` et les relit sur le fond avant la chaîne des agents (prof, sources, vérificateurs, schémas).

## Le rôle

- Ton d'un professeur du niveau visé qui parle à ses étudiants (vouvoiement), précis et concret, chaque mot défini avant d'être utilisé.
- Une seule histoire pour toute la matière : la potence de levage d'atelier et son treuil (données communes ci-dessous). Une valeur déjà calculée dans un autre cours est reprise telle quelle, avec un lien.
- Chaque valeur de matériau, de profilé ou de norme vient d'une source vérifiée et citée (catalogue, norme en vigueur sur boutique.afnor.org, Eurocode).
- Après la rédaction : `python3 tools/check_format.py .` à 0 erreur (hors passes d'agents à faire), et chaque dessin regardé comme une image.

## Les règles des relecteurs

Ce que les relecteurs ont demandé dès le fil 1, à faire dès l'écriture :
   - chaque calcul écrit d'abord avec ses symboles (formule littérale, transformation, expression du résultat), PUIS l'application numérique ;
   - toute résolution (isoler une inconnue, dériver, intégrer, résoudre un système) dans un bloc `:::: calcul` avec étapes [3] et [4] et [1] en dernier ; obligatoire dans toute démonstration qui parle d'une fonction ($T_y(x)$, $M_{fz}(x)$, $y(x)$…) ;
   - chaque démonstration : `**Données.**`, `**On cherche.**`, `**Raisonnement.** Démonstration directe : …`, étapes justifiées par la loi ou le théorème utilisé, `**Conclusion.**` avec unité ;
   - Python : bibliothèque standard, noms en anglais, constantes nommées, lignes de moins de 80 caractères, sorties arrondies et en français ;
   - dessins : flèches et arcs dans le sens qui correspond aux signes du texte (dire si une flèche montre le sens réel avec une valeur absolue, ou le sens positif avec une valeur signée), graduations qui couvrent toutes les valeurs citées, aucune étiquette sur un trait ou sur une autre étiquette, même échelle sur x et y pour un montage ;
   - chaque valeur de matériau ou de profilé tirée d'une source (catalogue de profilés, norme) : vérifie-la sur le web et dis d'où elle vient.

Ce fichier fixe ce que tous les cours de RDM partagent, pour qu'ils parlent le même langage. Matière `resistance-des-materiaux/` du dépôt Cours.

## 1. Modèle de cours (contrôlé par `tools/check_format.py`)

Même modèle que les chapitres de maths et de physique. Lire **en entier** avant d'écrire :

- `guide-redaction/README.md` (ton, § 2 ; démonstration, § 4 ; explications aérées, § 4 bis ; `:::: calcul`, § 4 ter) ;
- `mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md` (modèle de mise en page complet) ;
- `physique/fil-1-forces-equilibre/statique-solide-liaisons.md` (ton d'un cours de mécanique de BUT, blocs « facile ») ;
- un cours avec blocs `:::: calcul` : `grep -l ":::: calcul" -r mathematiques management-de-projet | head`.

Sections `#` dans cet ordre exact : Ce que la notion représente · Les formules · Le lien dans le fil rouge · Exemple travaillé · Pièges classiques · Exercices corrigés · Ce qu'il faut retenir · Récapitulatif / antisèche · Ressources et liens.

- En-tête : `titre` (sans niveau ni KaTeX), `niveau`, `classe`, `tags` (1re étiquette = classe : `but-gmp` pour BAC+1 à BAC+3, `licence` BAC+3, `master` BAC+4/5, `ingenieur` BAC+3 à 5), `ordre`, `resume` (sans KaTeX : exposants Unicode).
  - `but-gmp` → `niveau: avance` ; `master`, `ingenieur` → `niveau: expert`.
- Ligne 1 : `> **Fil rouge N (titre court du fil)** · **Vient de** : [..](..) · **Sert à** : [..](..)`.
- Ligne 2 : `> **Programme officiel** · <programme exact de la classe, copié de writing.programmes_by_grade de tools/format-rules.json> · <ressource et contenu>`.
  - BAC+1 : `Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (…) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010` (le programme de 2021 est abrogé depuis la rentrée 2022).
  - BAC+2 : même programme, ressource R3.02 (semestre 3) ou R4.02 (semestre 4) « Dimensionnement des Structures » ; repère : fiche F213 « RDM » du PPN 2010.
  - BAC+3 : même programme (R5.02, R6.01), ou `Licence Mécanique, fiche nationale RNCP38977 (France compétences)`.
  - BAC+4, BAC+5 : `Master Mécanique, fiche nationale RNCP38682 (France compétences)` ou `Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534)`.
- Accueil du lecteur, avant la première section : `**À la fin de ce cours, vous saurez :**` et 3 à 5 objectifs avec leurs exercices, puis `**Par où passer :**` et ses trois puces (guide d'ordonnancement, § 4.3).
- « Ce que la notion représente » : au moins deux `##`, un bloc `::: facile` après chaque `##` (phrases très courtes, une idée par ligne, chiffres en chiffres), un schéma Mermaid `flowchart TB` à lignes courtes, une seule citation `> **À retenir** : …`.
- « Les formules » : chaque formule `$$…$$` suivie de **Ce que cela représente.** (puces Données / Méthode / Résultat / Interprétation, calcul littéral avec symboles dans Méthode et Résultat), au moins un dessin SVG, tableau final `| Symbole | Signification | Exemple GMP |`.
- « Le lien dans le fil rouge » : Mermaid prérequis → notion → suites, puis texte avec liens.
- « Exemple travaillé » : `**Étape 1, …**`, un dessin exact, `**Sur le graphe.**` (ou `**Sur le schéma.**`).
- « Pièges classiques » : au moins `> **Piège classique** : …`, `> **Piège n°2** : …`, `> **Piège n°3** : …`, puis `> **Piège n°4** : …`, `> **Piège n°5** : …` et les suivants s'ils apportent vraiment quelque chose.
- « Exercices corrigés » : phrase « Mettez en pratique. Essayez chaque exercice avant de regarder la solution. », puis 7 `## Exercice N — Titre`, de difficulté 1 à 5 (`**Difficulté : N/5**` sous le titre). Le 7e est `(exercice pivot : …)` avec un dessin du montage AVANT `**Solution**`. Chaque exercice : `**Solution**`, un dessin SVG exact et `**Sur le graphe.**`. Il reçoit une `::: demonstration` (Données, Raisonnement « Démonstration directe : … », étapes, `**Conclusion.**` avec unité) ou un bloc ` ```python run ` (bibliothèque standard seulement, sorties arrondies) quand ils aident à comprendre.
- Dans une démonstration qui parle d'une fonction (notation `N(x)`, `M(x)`, dérivée, intégrale, « fonction »…), un bloc `:::: calcul` avec des étapes `[3]` et `[4]`, et la dernière étape `[1]` (guide § 4 ter). Tout bloc `:::: calcul` a au moins une étape `[4]` et finit par `[1]`.
- « Ce qu'il faut retenir » : `## Cinq questions pour vérifier` et leurs réponses, puis `## L'essentiel` : puces d'idées, chaque formule en gras seule sur sa sous-puce `  - $\boldsymbol{…}$`.
- « Récapitulatif / antisèche » : `| Ce que je veux faire | Outil / formule | Section |`.
- « Ressources et liens » : `## Sources du cours` (chaque source citée sous une preuve, une fois), puis `## Vidéos et liens` avec 1 ou 2 vidéos si elles ont un intérêt pédagogique ; dernière ligne exactement `- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)`.
- Vouvoiement, virgule décimale (`9{,}81` en KaTeX), espace avant l'unité (12 kN, 235 MPa), une égalité par ligne, chaque `$$` entouré de lignes vides, fractions dans un bloc `$$` jamais au milieu d'une phrase, paragraphe ≤ 60 mots, puce ≤ 40 mots, pas de flèche ⟹ dans les démonstrations, jamais deux `$$` qui se suivent sans phrase entre eux.

## 2. Notations (les mêmes dans tous les cours)

- Repère $(G, \vec{x}, \vec{y}, \vec{z})$ : $\vec{x}$ le long de la ligne moyenne, $\vec{y}$ vers le haut dans le plan de chargement, $\vec{z}$ vers le lecteur. $G$ = centre de gravité de la section droite.
- **Torseur de cohésion** = actions de la partie droite (II, $x$ plus grand) sur la partie gauche (I), réduit en $G$ :

  $$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} N & M_t \\ T_y & M_{fy} \\ T_z & M_{fz} \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

  Il vaut l'opposé des actions extérieures sur I, ou les actions extérieures sur II. $N > 0$ : traction. En plan : $N$, $T_y$, $M_{fz}$.
- Contraintes : $\sigma$ (normale), $\tau$ (tangentielle), en MPa (= N/mm²). Déformation $\varepsilon$ sans unité. Allongement $\Delta L$.
- Matériau : module d'Young $E$, coefficient de Poisson $\nu$, module de Coulomb $G$ ; limite élastique $R_e$, résistance à la rupture $R_m$, allongement à la rupture $A$ (en %). Coefficient de sécurité $s$ ; résistance pratique $R_{pe} = R_e / s$ (traction), $R_{pg} = R_{eg} / s$ (glissement), avec $R_{eg} \approx 0{,}5\,R_e$ pour un acier doux.
- Section $S$ (mm²) ; moment quadratique polaire $I_0$ ; moment quadratique $I_{Gz}$.
- Unités de calcul : N, mm, MPa ; N·m ou N·mm pour les moments (toujours dire laquelle).
- Flexion (fil 2 et suivants) : charge répartie algébrique $p(x)$ en N/m portée par $\vec{y}$ (une charge vers le bas d'intensité $q$ donne $p = -q$) ; relations $\dfrac{dT_y}{dx} = -p(x)$ et $\dfrac{dM_{fz}}{dx} = -T_y$ (déjà vérifiée dans le cours du torseur de cohésion) ; contrainte normale $\sigma = -\dfrac{M_{fz}\,y}{I_{Gz}}$ ; module de flexion $W_{el} = I_{Gz}/v$ ; déformée $E\,I_{Gz}\,y''(x) = M_{fz}(x)$ ; flèche $f$ (déplacement), à ne pas confondre avec la flèche de la potence (le bras), qu'on appelle « le bras » dans le fil 2.
- Fil 1 : cours dans `resistance-des-materiaux/fil-1-bases/` (hypotheses-modele-poutre, torseur-cohesion, contrainte-deformation-essai-traction, traction-compression, cisaillement, torsion) : relier les nouveaux cours à eux.

## 3. Données communes : la potence de levage d'atelier

Exemple fil rouge de toute la matière (dessin de base : le script de la potence du fil 1, à reprendre si besoin).

- Poteau vertical de 3 m encastré dans le sol ; flèche horizontale (poutre console) de longueur $L = 2$ m encastrée en haut du poteau.
- Palan au bout de la flèche ; charge maximale 500 kg, $g = 9{,}81$ m/s² : $F = 500 \times 9{,}81 = 4\,905$ N.
- Acier S235 (NF EN 10025-2) : $E = 210\,000$ MPa, $\nu = 0{,}3$, $G = E / (2(1+\nu)) \approx 80\,800$ MPa, $R_e = 235$ MPa, $R_m = 360$ MPa (minimum de la plage 360 à 510 MPa), $A = 26$ %.
- Appareil de levage : coefficient de sécurité $s = 3$ sauf mention contraire (choix pédagogique, à dire dans le cours).

## 4. Dessins

- Bibliothèque : la bibliothèque de dessin du projet (svgkit.py) (`Svg`, `Plot`, `fr`, `ticks`, couleurs de la palette, appuis, encastrements, charges réparties, cotes). Un script par cours : un script Python par cours, qui écrit les SVG dans `resistance-des-materiaux/<fil>/img/<prefixe>-<nom>.svg`.
- Fond blanc, `<title>` précis (il sert de texte à l'agent schémas), texte ≥ 12 px (indices ≥ 9 px), couleurs de la palette ou `#1f2937`, aucune étiquette hors du cadre (largeur ≈ 0,55 × taille × nombre de caractères), pas d'étiquettes qui se recouvrent.
- Chaque valeur décimale citée dans le texte de l'image `![…]` doit se lire sur le dessin (étiquette ou graduation).
- Graphes exacts : courbes calculées par la formule du cours, axes gradués, unités sur les axes.
- Avant de rendre : `python3 tools/check_figures.py <cours.md> --sheet /tmp/<dossier>/<prefixe>.html` puis `/opt/pw-browsers/chromium --headless --no-sandbox --screenshot=/tmp/<dossier>/<prefixe>.png --window-size=1000,<hauteur> /tmp/<dossier>/<prefixe>.html`, et **regarder l'image** (outil Read) : valeurs, flèches, échelles, cohérence avec le texte.

## 5. Contrôle

- `python3 tools/check_format.py . 2>&1 | grep <ton-fichier-ou-prefixe>` : 0 erreur pour ton cours et tes dessins. Les erreurs `agents` (passes manquantes) sont normales à ce stade : on les enregistre après les relectures.
- Ne touche à aucun autre fichier du dépôt (ni format-rules.json, ni journal des agents, ni autre cours). Pas de git, pas de `agent_pass.py`.

## 6. Fil 3 : sollicitations composées et critères (`resistance-des-materiaux/fil-3-composees/`)

Cours et préfixes de dessins : `flexion-traction-deviee.md` (fco-, BAC+2, R4.02, ordre 1), `flexion-torsion-arbres.md` (fto-, BAC+2, R4.02, ordre 2), `etat-contrainte-cercle-mohr.md` (moh-, BAC+3, étiquette `licence`, Licence Mécanique RNCP38977, ordre 3), `criteres-tresca-von-mises.md` (cri-, BAC+3, étiquette `licence`, ordre 4). Fils 1 et 2 dans `fil-1-bases/` et `fil-2-flexion/` (efforts-tranchants-moments-flechissants, moments-quadratiques, contraintes-flexion, deformee-fleche, cisaillement-flexion).

Données communes du fil 3 :
- **Poteau de la potence** (flexion + compression) : tube carré ou profilé à choisir, hauteur 3 m ; au pied, $N = -F$ (compression, poids propre négligé sauf mention) et $|M_{fz}| = F \times 2\,000 = 9{,}81 \cdot 10^6$ N·mm. Flexion déviée : le bras tourne autour du poteau (angle de rotation $\theta$), le moment au pied a deux composantes $M_{fy}$, $M_{fz}$.
- **Arbre du tambour du treuil** (flexion + torsion) : tambour de rayon $r = 100$ mm, câble tiré par $F = 4\,905$ N ; couple de torsion $M_t = F\,r = 490{,}5$ N·m ; arbre sur deux paliers distants de $\ell = 300$ mm, tambour au milieu, d'où $M_{f,\max} = F\,\ell/4 \approx 367{,}9$ N·m. Acier S235, $s = 3$, $R_{pe} \approx 78{,}3$ MPa. Contraintes à la surface : $\sigma = 32\,M_f/(\pi d^3)$, $\tau = 16\,M_t/(\pi d^3)$.
- Le cours Mohr part de l'état de contrainte au point le plus sollicité de cet arbre ; le cours des critères compare Tresca et von Mises sur cet arbre (et peut revenir au poteau).
- Notation des contraintes principales $\sigma_1 \ge \sigma_2 \ge \sigma_3$ ; état plan dans $(\vec{x}, \vec{y})$ avec $\sigma_x$, $\sigma_y$, $\tau_{xy}$ ; convention du cercle de Mohr à annoncer clairement (sens de rotation, signe de $\tau$ en ordonnée).

## 7. Fil 4 : stabilité, hyperstatisme et énergie (`resistance-des-materiaux/fil-4-stabilite-energie/`)

Cours et préfixes : `flambement.md` (flb-, BAC+3, R5.02 « Dimensionnement des Structures », ordre 1), `treillis-plans.md` (tre-, BAC+2, R4.02, ordre 2), `poutres-hyperstatiques.md` (hyp2-, BAC+3, R5.02, ordre 3), `energie-castigliano-menabrea.md` (cas-, BAC+4, étiquette `master`, programme « Master Mécanique, fiche nationale RNCP38682 (France compétences) » avec le bloc pertinent, ordre 4). Fil 3 dans `fil-3-composees/` (flexion-traction-deviee, flexion-torsion-arbres, etat-contrainte-cercle-mohr, criteres-tresca-von-mises).

Données communes du fil 4 :
- **Flambement** : le poteau de la potence, tube EN 10210 150×150×8 (S = 44,8 cm², I = 1 490 cm⁴, retenu au fil 3), hauteur 3 m, encastré en pied et libre en tête, donc longueur de flambement $L_f = 2L = 6$ m ; acier S235. Euler, élancement, puis approfondissement Eurocode 3 (courbes de flambement, à vérifier sur source).
- **Treillis** : un bras de potence en treillis (variante légère du bras IPE 180), ou une ferme de toiture de l'atelier ; charge F = 4 905 N au nœud du bout ; barres en cornières ou tubes à vérifier en traction et au flambement (lien avec flambement.md).
- **Hyperstatique** : la poutre du pont roulant du fil 2 (L = 6 m, IPE) posée sur trois appuis, ou le bras de potence soutenu par un tirant ; superposition et équations de compatibilité.
- **Castigliano / Ménabréa** : déplacement du bout du bras de la potence complète (poteau + bras, portique en L, flexion des deux parties, rapprocher de la flèche 4,73 mm du bras seul du fil 2), puis Ménabréa pour l'effort dans un tirant.
- Physique fil 1 « Forces et équilibre » (`physique/fil-1-forces-equilibre/`) : degré d'hyperstatisme, PFS ; cherche le cours exact et lie-le.

## 8. Fil 5 : concentrations de contraintes et fatigue (`resistance-des-materiaux/fil-5-fatigue/`)

Cours et préfixes : `concentrations-contraintes.md` (kt-, BAC+3, étiquette but-gmp, R6.01 « Dimensionnement des Structures » du BUT 2022, ordre 1), `fatigue-wohler.md` (fat-, BAC+4, étiquette master, « Master Mécanique, fiche nationale RNCP38682 (France compétences) » bloc BC05, ordre 2), `haigh-goodman-miner.md` (hgm-, BAC+4, master, ordre 3). Fils précédents : fil-1-bases, fil-2-flexion, fil-3-composees (flexion-torsion-arbres : arbre du treuil d = 45 mm, point A), fil-4-stabilite-energie.

Données communes du fil 5 :
- **L'arbre du tambour du treuil** (fil 3) : il TOURNE, donc la flexion y est alternée (σ_a = σ_max, σ_m = 0) tandis que la torsion est quasi constante. Moment fléchissant 367,9 N·m, couple 490,5 N·m. On ajoute un épaulement de D = 55 mm à d = 45 mm avec un congé de rayon r à choisir (r/d, D/d) près du point A : Kt en flexion et en torsion lus sur des abaques (Peterson ; donner les valeurs avec leur source vérifiée, ou des formules d'approximation publiées et citées).
- Matériau pour la fatigue : un acier de construction mécanique plus adapté aux arbres que le S235, par ex. C45 (NF EN 10083-2) ou 42CrMo4 : Rm, Re, limite d'endurance σD ≈ 0,5 Rm (ordre de grandeur, à justifier et sourcer) ; dire clairement quand on garde S235 pour rester dans l'exemple.
- Nombre de cycles : vitesse du tambour (à choisir, par ex. 30 tr/min) × heures de service → N cycles ; Miner sur un spectre de charges du palan (charges partielles 25 %, 50 %, 100 % de 500 kg, à poser comme hypothèse).
