# Glossaire commun des cours

Ce fichier sert au **niveau de lecture** du site : quand un visiteur lit un cours à une classe plus simple que celle du cours, chaque mot ci-dessous qu'il n'a pas encore appris est légèrement coloré dans le texte ; un clic, un toucher ou le survol affiche sa définition écrite pour sa classe.

Une entrée par mot :

- `## Mot` : le mot tel qu'on l'écrit dans les cours ;
- `formes` : les formes à reconnaître dans le texte (pluriel…), séparées par des virgules ;
- `apprise en` : la classe où la notion est apprise (une des `classes` de `index.md`) ; le mot est expliqué aux classes d'avant ;
- une ligne par classe (`3ème`, `Seconde`, `Première`, `Terminale`, `BAC+1`, `BAC+2`, `BAC+3`) : la définition écrite pour un élève de cette classe ; le site montre celle de la classe la plus proche déjà atteinte ;
- `source` : la norme où le mot est défini ;
- `lien` : l'adresse (https) de la page de cette norme, ouverte par la petite icône de lien de la bulle.

Le vérificateur (`tools/check_format.py`) contrôle ce format.

## Vecteur

- formes : vecteur, vecteurs
- apprise en : Seconde
- 3ème : Une flèche qui indique un déplacement : une direction, un sens et une longueur. Deux flèches parallèles, de même sens et de même longueur représentent le même vecteur.
- Seconde : Un objet défini par une direction, un sens et une norme (sa longueur) ; dans un repère, il s'écrit avec ses coordonnées, par exemple (3 ; −2).
- source : ISO 80000-2:2019, article 2-18.1
- lien : https://www.iso.org/fr/standard/64973.html

## Écart-type

- formes : écart-type, écarts-types
- apprise en : Seconde
- 3ème : Un nombre qui mesure si les valeurs d'une série sont serrées autour de la moyenne (petit écart-type) ou dispersées (grand écart-type). Il a la même unité que les valeurs.
- Seconde : La racine carrée de la variance, c'est-à-dire de la moyenne des carrés des écarts à la moyenne.
- source : ISO 3534-1:2006, article 2.37
- lien : https://www.iso.org/fr/standard/40145.html

## Dérivée

- formes : dérivée, dérivées
- apprise en : Première
- 3ème : La vitesse à laquelle une grandeur change : de combien elle augmente ou diminue quand on avance d'un tout petit pas. Sur un graphique, c'est la pente de la courbe à un endroit.
- Seconde : La pente de la courbe en un point, c'est-à-dire le coefficient directeur de la droite qui touche la courbe en ce point sans la traverser (la tangente).
- Première : Le nombre f′(a), limite du taux d'accroissement (f(a + h) − f(a)) / h quand h tend vers 0 ; c'est le coefficient directeur de la tangente au point d'abscisse a.
- source : ISO 80000-2:2019, article 2-11.11
- lien : https://www.iso.org/fr/standard/64973.html

## Produit scalaire

- formes : produit scalaire, produits scalaires
- apprise en : Première
- 3ème : Un nombre calculé à partir de deux flèches (vecteurs) : il est grand quand elles vont dans le même sens, nul quand elles sont perpendiculaires, négatif quand elles vont en sens contraires.
- Seconde : Le nombre x·x′ + y·y′ calculé avec les coordonnées de deux vecteurs ; il vaut 0 exactement quand les deux vecteurs sont orthogonaux.
- source : ISO 80000-2:2019, article 2-18.12
- lien : https://www.iso.org/fr/standard/64973.html

## Radian

- formes : radian, radians
- apprise en : Première
- 3ème : Une autre unité d'angle que le degré : un tour complet vaut 2π radians, soit environ 6,28 radians, et un demi-tour vaut π radians (180°).
- Seconde : L'angle qui, au centre d'un cercle, intercepte un arc de longueur égale au rayon ; un tour vaut 2π rad, donc 180° = π rad.
- source : ISO 80000-3:2019, article 3-5
- lien : https://www.iso.org/fr/standard/64974.html

## Discriminant

- formes : discriminant, discriminants
- apprise en : Première
- 3ème : Un nombre calculé à partir des coefficients d'une équation du second degré, qui dit combien elle a de solutions : deux, une ou aucune.
- Seconde : Pour ax² + bx + c = 0, le nombre Δ = b² − 4ac : si Δ > 0, deux solutions ; si Δ = 0, une seule ; si Δ < 0, aucune solution réelle.
- source : ISO 80000-2:2019, partie 2-9 (signes et symboles des fonctions)
- lien : https://www.iso.org/fr/standard/64973.html

## Probabilité conditionnelle

- formes : probabilité conditionnelle, probabilités conditionnelles
- apprise en : Première
- 3ème : La probabilité qu'un événement arrive quand on sait déjà qu'un autre est arrivé, par exemple la probabilité qu'une pièce soit défectueuse sachant qu'elle vient de la machine B.
- Seconde : La proportion, parmi les cas où B est réalisé, de ceux où A l'est aussi : P_B(A) = P(A ∩ B) / P(B).
- source : ISO 3534-1:2006, article 2.6
- lien : https://www.iso.org/fr/standard/40145.html

## Exponentielle

- formes : exponentielle, exponentielles
- apprise en : Terminale
- 3ème : Une croissance (ou une décroissance) où la grandeur est multipliée par le même nombre à chaque pas de temps, comme un capital placé à intérêts composés : elle s'emballe de plus en plus vite.
- Seconde : La fonction qui transforme une somme en produit : exp(a + b) = exp(a) × exp(b), avec exp(0) = 1 ; sa courbe monte de plus en plus vite.
- Première : L'unique fonction égale à sa propre dérivée et valant 1 en 0 ; on la note eˣ.
- Terminale : La fonction x ↦ eˣ, dérivable sur ℝ, strictement positive et croissante, telle que (eˣ)′ = eˣ et e⁰ = 1.
- source : ISO 80000-2:2019, article 2-13.1
- lien : https://www.iso.org/fr/standard/64973.html

## Logarithme

- formes : logarithme, logarithmes
- apprise en : Terminale
- 3ème : L'opération qui retrouve l'exposant : elle répond à la question « combien de fois faut-il multiplier par le même nombre pour arriver à cette valeur ? ».
- Première : La fonction ln, réciproque de l'exponentielle : ln(y) est le nombre x tel que eˣ = y ; elle transforme un produit en somme.
- Terminale : La fonction ln définie sur ]0 ; +∞[ par ln(y) = x ⇔ eˣ = y ; sa dérivée est 1/x et ln(ab) = ln a + ln b.
- source : ISO 80000-2:2019, article 2-13.4
- lien : https://www.iso.org/fr/standard/64973.html

## Intégrale

- formes : intégrale, intégrales
- apprise en : Terminale
- 3ème : L'aire de la surface comprise entre une courbe et l'axe horizontal, sur un intervalle : une façon d'additionner une infinité de petits morceaux.
- Première : La limite de la somme des aires de rectangles de plus en plus fins placés sous la courbe ; on la note ∫ de a à b de f(x) dx.
- Terminale : Pour f continue et positive sur [a ; b], l'aire sous sa courbe, égale à F(b) − F(a) où F est une primitive de f.
- source : ISO 80000-2:2019, article 2-11.17
- lien : https://www.iso.org/fr/standard/64973.html

## Primitive

- formes : primitive, primitives
- apprise en : Terminale
- 3ème : La fonction qu'on cherche quand on connaît sa vitesse de variation : retrouver la distance parcourue à partir de la vitesse, par exemple.
- Première : Une fonction F dont la dérivée est f : F′ = f. Par exemple, x² est une primitive de 2x.
- source : ISO 80000-2:2019, article 2-11.17
- lien : https://www.iso.org/fr/standard/64973.html

## Équation différentielle

- formes : équation différentielle, équations différentielles
- apprise en : Terminale
- 3ème : Une équation dont l'inconnue n'est pas un nombre mais une fonction, et qui relie cette fonction à sa vitesse de variation (par exemple « plus c'est chaud, plus ça refroidit vite »).
- Première : Une équation qui relie une fonction inconnue y et sa dérivée y′, par exemple y′ = −0,2 y ; la résoudre, c'est trouver toutes les fonctions qui la vérifient.
- source : ISO 80000-2:2019, partie 2-11 (analyse)
- lien : https://www.iso.org/fr/standard/64973.html

## Matrice

- formes : matrice, matrices
- apprise en : Terminale
- 3ème : Un tableau de nombres rangés en lignes et en colonnes, sur lequel on sait faire des calculs.
- Première : Un tableau rectangulaire de nombres qui représente par exemple un système d'équations ou une transformation (rotation, agrandissement) ; on peut l'additionner et la multiplier.
- source : ISO 80000-2:2019, article 2-19.1
- lien : https://www.iso.org/fr/standard/64973.html

## Déterminant

- formes : déterminant, déterminants
- apprise en : Terminale
- 3ème : Un nombre calculé à partir d'un tableau carré de nombres ; s'il vaut 0, le système d'équations correspondant n'a pas une solution unique.
- Première : Pour la matrice 2 × 2 de lignes (a, b) et (c, d), le nombre ad − bc ; en valeur absolue, c'est le facteur par lequel la transformation multiplie les aires.
- source : ISO 80000-2:2019, article 2-19.8
- lien : https://www.iso.org/fr/standard/64973.html

## Nombre complexe

- formes : nombre complexe, nombres complexes
- apprise en : Terminale
- 3ème : Un nombre qui a deux parties, une partie réelle et une partie imaginaire, et qu'on représente comme un point d'un plan ; il sert à calculer les rotations et les vibrations.
- Première : Un nombre de la forme a + ib, où a et b sont réels et i est un nombre tel que i² = −1 ; on le représente par le point (a ; b) du plan.
- source : ISO 80000-2:2019, article 2-14.1
- lien : https://www.iso.org/fr/standard/64973.html

## Loi normale

- formes : loi normale, lois normales
- apprise en : Terminale
- 3ème : La façon dont se répartissent beaucoup de mesures réelles (cotes d'une série de pièces, tailles…) : la plupart sont proches de la moyenne, et les valeurs rares s'éloignent des deux côtés, en forme de cloche.
- Première : Une loi de probabilité continue, définie par une moyenne μ et un écart-type σ, dont la courbe en cloche est symétrique autour de μ ; environ 95 % des valeurs sont à moins de 2σ de μ.
- source : ISO 3534-1:2006, article 2.50
- lien : https://www.iso.org/fr/standard/40145.html

## Différentielle

- formes : différentielle, différentielles
- apprise en : BAC+1
- 3ème : Une toute petite variation d'une grandeur, provoquée par une toute petite variation d'une autre.
- Première : La variation approchée df = f′(x) × dx d'une fonction quand x varie d'une petite quantité dx : on remplace la courbe par sa tangente.
- BAC+1 : L'application linéaire dx ↦ f′(x) dx qui donne la meilleure approximation linéaire de f(x + dx) − f(x).
- source : ISO 80000-2:2019, article 2-11.15
- lien : https://www.iso.org/fr/standard/64973.html

## Torseur

- formes : torseur, torseurs
- apprise en : BAC+1
- 3ème : Une façon de décrire en même temps comment une force pousse une pièce et comment elle la fait tourner.
- Première : Un couple de deux vecteurs, la résultante R (l'effort qui pousse) et le moment M (l'effet qui fait tourner) calculé en un point.
- BAC+1 : Le couple {R ; M(A)} d'un champ de moments, avec M(B) = M(A) + BA ∧ R pour tout point B ; il décrit les actions mécaniques sur un solide.
- source : NF EN ISO 80000-4:2019, article 4-12 (moment d'une force)
- lien : https://www.iso.org/fr/standard/64975.html

## Gradient

- formes : gradient, gradients
- apprise en : BAC+2
- 3ème : La direction dans laquelle une grandeur augmente le plus vite, comme la pente la plus raide d'une colline.
- Terminale : Le vecteur des dérivées partielles d'une fonction de plusieurs variables ; il pointe dans la direction où la fonction augmente le plus vite.
- BAC+2 : Pour f(x, y, z), le vecteur grad f = (∂f/∂x ; ∂f/∂y ; ∂f/∂z), normal aux surfaces de niveau de f.
- source : ISO 80000-2:2019, article 2-18.16
- lien : https://www.iso.org/fr/standard/64973.html

## Aire

- formes : aire, aires
- apprise en : 3ème
- 3ème : La mesure de l'étendue d'une surface ; elle s'exprime en mètres carrés (m²). Celle d'un rectangle est longueur × largeur.
- Terminale : L'étendue d'une surface ; sous la courbe d'une fonction positive, elle se calcule par une intégrale.
- source : ISO 80000-3:2019 (espace et temps), grandeur « aire »
- lien : https://www.iso.org/fr/standard/64974.html

## Longueur

- formes : longueur, longueurs
- apprise en : 3ème
- 3ème : La mesure d'une étendue d'un bout à l'autre ; c'est une grandeur de base, qui s'exprime en mètres (m).
- source : ISO 80000-3:2019 (espace et temps), grandeur « longueur »
- lien : https://www.iso.org/fr/standard/64974.html

## Distance

- formes : distance, distances
- apprise en : 3ème
- 3ème : La longueur du chemin le plus court entre deux points ; elle s'exprime en mètres (m).
- Seconde : Dans un repère orthonormé, la distance entre A(x ; y) et B(x′ ; y′) vaut √((x′ − x)² + (y′ − y)²).
- source : ISO 80000-3:2019 (espace et temps), grandeur « distance »
- lien : https://www.iso.org/fr/standard/64974.html

## Vitesse

- formes : vitesse, vitesses
- apprise en : 3ème
- 3ème : La distance parcourue par unité de temps ; elle s'exprime en mètres par seconde (m/s) ou en km/h.
- Première : La dérivée de la position par rapport au temps : v = dx/dt.
- source : ISO 80000-3:2019 (espace et temps), grandeur « vitesse »
- lien : https://www.iso.org/fr/standard/64974.html

## Accélération

- formes : accélération, accélérations
- apprise en : Seconde
- 3ème : La façon dont la vitesse change : de combien elle augmente (ou diminue) chaque seconde.
- Seconde : La variation de la vitesse par unité de temps ; elle s'exprime en mètres par seconde au carré (m/s²).
- Première : La dérivée de la vitesse par rapport au temps : a = dv/dt.
- source : ISO 80000-3:2019 (espace et temps), grandeur « accélération »
- lien : https://www.iso.org/fr/standard/64974.html

## Fréquence

- formes : fréquence, fréquences
- apprise en : Seconde
- 3ème : Le nombre de fois qu'un phénomène se répète en une seconde ; elle s'exprime en hertz (Hz).
- Seconde : L'inverse de la période : f = 1/T, en hertz (Hz). En statistique, c'est aussi la part d'une valeur dans une série (effectif ÷ effectif total).
- source : ISO 80000-3:2019 (espace et temps), grandeur « fréquence » ; ISO 3534-1:2006 (fréquence relative)
- lien : https://www.iso.org/fr/standard/64974.html

## Masse

- formes : masse, masses
- apprise en : 3ème
- 3ème : La quantité de matière d'un objet ; elle s'exprime en kilogrammes (kg). Elle ne change pas d'un lieu à l'autre, contrairement au poids.
- Seconde : La propriété d'un corps qui se traduit par son inertie (il résiste aux changements de mouvement) et par son attraction des autres corps.
- source : ISO 80000-4:2019 (mécanique), article 4-1
- lien : https://www.iso.org/fr/standard/64975.html

## Force

- formes : force, forces
- apprise en : 3ème
- 3ème : Une action qui pousse, tire ou déforme un objet ; elle a une direction, un sens et une valeur en newtons (N).
- Seconde : Un vecteur qui décrit l'interaction entre deux corps ; sa norme s'exprime en newtons (N).
- source : ISO 80000-4:2019 (mécanique), article 4-9.1
- lien : https://www.iso.org/fr/standard/64975.html

## Pression

- formes : pression, pressions
- apprise en : Seconde
- 3ème : La force qui s'exerce sur chaque mètre carré d'une surface ; elle s'exprime en pascals (Pa) ou en bars.
- Seconde : Le quotient p = F / S de la force pressante par l'aire de la surface ; 1 Pa = 1 N/m².
- source : ISO 80000-4:2019 (mécanique), article 4-14.1
- lien : https://www.iso.org/fr/standard/64975.html

## Énergie

- formes : énergie, énergies
- apprise en : 3ème
- 3ème : Ce qui permet de mettre en mouvement, de chauffer ou d'éclairer ; elle s'exprime en joules (J) ou en kilowattheures (kWh).
- Première : La grandeur qui mesure la capacité d'un système à fournir un travail, par exemple l'énergie cinétique ½ m v².
- source : ISO 80000-4:2019 (mécanique), grandeur « énergie »
- lien : https://www.iso.org/fr/standard/64975.html

## Puissance

- formes : puissance, puissances
- apprise en : 3ème
- 3ème : L'énergie fournie ou consommée chaque seconde ; elle s'exprime en watts (W).
- Première : L'énergie transférée par unité de temps, P = E / t ; en mécanique, P = F × v.
- source : ISO 80000-4:2019 (mécanique), grandeur « puissance »
- lien : https://www.iso.org/fr/standard/64975.html

## Somme

- formes : somme, sommes
- apprise en : 3ème
- 3ème : Le résultat d'une addition.
- Première : Le résultat de l'addition de plusieurs termes ; Σ uₖ, pour k de 1 à n, note la somme u₁ + u₂ + … + uₙ.
- source : ISO 80000-2:2019 (signes et symboles mathématiques), symbole Σ
- lien : https://www.iso.org/fr/standard/64973.html

## Limite

- formes : limite, limites
- apprise en : Première
- 3ème : La valeur dont un résultat s'approche de plus en plus, sans forcément l'atteindre, quand on continue le calcul.
- Première : Le nombre ℓ dont uₙ (ou f(x)) s'approche autant qu'on veut quand n devient grand (ou quand x s'approche de a).
- source : ISO 80000-2:2019 (analyse), symbole lim
- lien : https://www.iso.org/fr/standard/64973.html

## Moyenne

- formes : moyenne, moyennes
- apprise en : 3ème
- 3ème : La somme des valeurs d'une série divisée par le nombre de valeurs.
- Seconde : La moyenne arithmétique x̄ = (x₁ + x₂ + … + xₙ) / n ; pondérée, chaque valeur compte autant de fois que son effectif.
- source : ISO 3534-1:2006 (statistique), moyenne arithmétique
- lien : https://www.iso.org/fr/standard/40145.html

## Médiane

- formes : médiane, médianes
- apprise en : 3ème
- 3ème : La valeur qui partage une série rangée dans l'ordre en deux moitiés de même effectif.
- source : ISO 3534-1:2006 (statistique), médiane de l'échantillon
- lien : https://www.iso.org/fr/standard/40145.html

## Variance

- formes : variance, variances
- apprise en : Seconde
- 3ème : Un nombre qui mesure si les valeurs d'une série sont dispersées autour de la moyenne ; c'est le carré de l'écart-type.
- Seconde : La moyenne des carrés des écarts à la moyenne : V = ((x₁ − x̄)² + … + (xₙ − x̄)²) / n.
- source : ISO 3534-1:2006 (statistique), variance
- lien : https://www.iso.org/fr/standard/40145.html

## Probabilité

- formes : probabilité, probabilités
- apprise en : 3ème
- 3ème : Un nombre entre 0 et 1 qui dit à quel point un événement a des chances d'arriver : 0 s'il est impossible, 1 s'il est certain.
- Seconde : Pour des issues équiprobables, le nombre d'issues favorables divisé par le nombre total d'issues.
- source : ISO 3534-1:2006 (statistique), probabilité
- lien : https://www.iso.org/fr/standard/40145.html

## Risque

- formes : risque, risques
- apprise en : BAC+1
- 3ème : Ce qui pourrait arriver et empêcher d'atteindre le but, en bien ou en mal.
- BAC+1 : L'effet de l'incertitude sur les objectifs ; on l'estime souvent par sa probabilité et son impact.
- source : ISO 31000:2018 (management du risque), article 3.1
- lien : https://www.iso.org/fr/standard/65694.html
