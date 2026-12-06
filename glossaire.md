# Glossaire commun des cours

Ce fichier sert au **niveau de lecture** du site : quand un visiteur lit un cours à une classe plus simple que celle du cours, chaque mot ci-dessous qu'il n'a pas encore appris est légèrement coloré dans le texte ; un clic, un toucher ou le survol affiche sa définition écrite pour sa classe.

Une entrée par mot :

- `## Mot` : le mot tel qu'on l'écrit dans les cours ;
- `formes` : les formes à reconnaître dans le texte (pluriel…), séparées par des virgules ;
- `apprise en` : la classe où la notion est apprise (une des `classes` de `index.md`) ; le mot est expliqué aux classes d'avant ;
- une ligne par classe (`3ème`, `Seconde`, `Première`, `Terminale`, `BAC+1`, `BAC+2`, `BAC+3`) : la définition écrite pour un élève de cette classe ; le site montre celle de la classe la plus proche déjà atteinte ;
- `source` : la norme où le mot est défini.

Le vérificateur (`tools/check_format.py`) contrôle ce format.

## Vecteur

- formes : vecteur, vecteurs
- apprise en : Seconde
- 3ème : Une flèche qui indique un déplacement : une direction, un sens et une longueur. Deux flèches parallèles, de même sens et de même longueur représentent le même vecteur.
- Seconde : Un objet défini par une direction, un sens et une norme (sa longueur) ; dans un repère, il s'écrit avec ses coordonnées, par exemple (3 ; −2).
- source : ISO 80000-2:2019, article 2-18.1

## Écart-type

- formes : écart-type, écarts-types
- apprise en : Seconde
- 3ème : Un nombre qui mesure si les valeurs d'une série sont serrées autour de la moyenne (petit écart-type) ou dispersées (grand écart-type). Il a la même unité que les valeurs.
- Seconde : La racine carrée de la variance, c'est-à-dire de la moyenne des carrés des écarts à la moyenne.
- source : ISO 3534-1:2006, article 2.37

## Dérivée

- formes : dérivée, dérivées
- apprise en : Première
- 3ème : La vitesse à laquelle une grandeur change : de combien elle augmente ou diminue quand on avance d'un tout petit pas. Sur un graphique, c'est la pente de la courbe à un endroit.
- Seconde : La pente de la courbe en un point, c'est-à-dire le coefficient directeur de la droite qui touche la courbe en ce point sans la traverser (la tangente).
- Première : Le nombre f′(a), limite du taux d'accroissement (f(a + h) − f(a)) / h quand h tend vers 0 ; c'est le coefficient directeur de la tangente au point d'abscisse a.
- source : ISO 80000-2:2019, article 2-11.11

## Produit scalaire

- formes : produit scalaire, produits scalaires
- apprise en : Première
- 3ème : Un nombre calculé à partir de deux flèches (vecteurs) : il est grand quand elles vont dans le même sens, nul quand elles sont perpendiculaires, négatif quand elles vont en sens contraires.
- Seconde : Le nombre x·x′ + y·y′ calculé avec les coordonnées de deux vecteurs ; il vaut 0 exactement quand les deux vecteurs sont orthogonaux.
- source : ISO 80000-2:2019, article 2-18.12

## Radian

- formes : radian, radians
- apprise en : Première
- 3ème : Une autre unité d'angle que le degré : un tour complet vaut 2π radians, soit environ 6,28 radians, et un demi-tour vaut π radians (180°).
- Seconde : L'angle qui, au centre d'un cercle, intercepte un arc de longueur égale au rayon ; un tour vaut 2π rad, donc 180° = π rad.
- source : ISO 80000-3:2019, article 3-5

## Discriminant

- formes : discriminant, discriminants
- apprise en : Première
- 3ème : Un nombre calculé à partir des coefficients d'une équation du second degré, qui dit combien elle a de solutions : deux, une ou aucune.
- Seconde : Pour ax² + bx + c = 0, le nombre Δ = b² − 4ac : si Δ > 0, deux solutions ; si Δ = 0, une seule ; si Δ < 0, aucune solution réelle.
- source : ISO 80000-2:2019, partie 2-9 (signes et symboles des fonctions)

## Probabilité conditionnelle

- formes : probabilité conditionnelle, probabilités conditionnelles
- apprise en : Première
- 3ème : La probabilité qu'un événement arrive quand on sait déjà qu'un autre est arrivé, par exemple la probabilité qu'une pièce soit défectueuse sachant qu'elle vient de la machine B.
- Seconde : La proportion, parmi les cas où B est réalisé, de ceux où A l'est aussi : P_B(A) = P(A ∩ B) / P(B).
- source : ISO 3534-1:2006, article 2.6

## Exponentielle

- formes : exponentielle, exponentielles
- apprise en : Terminale
- 3ème : Une croissance (ou une décroissance) où la grandeur est multipliée par le même nombre à chaque pas de temps, comme un capital placé à intérêts composés : elle s'emballe de plus en plus vite.
- Seconde : La fonction qui transforme une somme en produit : exp(a + b) = exp(a) × exp(b), avec exp(0) = 1 ; sa courbe monte de plus en plus vite.
- Première : L'unique fonction égale à sa propre dérivée et valant 1 en 0 ; on la note eˣ.
- Terminale : La fonction x ↦ eˣ, dérivable sur ℝ, strictement positive et croissante, telle que (eˣ)′ = eˣ et e⁰ = 1.
- source : ISO 80000-2:2019, article 2-13.1

## Logarithme

- formes : logarithme, logarithmes
- apprise en : Terminale
- 3ème : L'opération qui retrouve l'exposant : elle répond à la question « combien de fois faut-il multiplier par le même nombre pour arriver à cette valeur ? ».
- Première : La fonction ln, réciproque de l'exponentielle : ln(y) est le nombre x tel que eˣ = y ; elle transforme un produit en somme.
- Terminale : La fonction ln définie sur ]0 ; +∞[ par ln(y) = x ⇔ eˣ = y ; sa dérivée est 1/x et ln(ab) = ln a + ln b.
- source : ISO 80000-2:2019, article 2-13.4

## Intégrale

- formes : intégrale, intégrales
- apprise en : Terminale
- 3ème : L'aire de la surface comprise entre une courbe et l'axe horizontal, sur un intervalle : une façon d'additionner une infinité de petits morceaux.
- Première : La limite de la somme des aires de rectangles de plus en plus fins placés sous la courbe ; on la note ∫ de a à b de f(x) dx.
- Terminale : Pour f continue et positive sur [a ; b], l'aire sous sa courbe, égale à F(b) − F(a) où F est une primitive de f.
- source : ISO 80000-2:2019, article 2-11.17

## Primitive

- formes : primitive, primitives
- apprise en : Terminale
- 3ème : La fonction qu'on cherche quand on connaît sa vitesse de variation : retrouver la distance parcourue à partir de la vitesse, par exemple.
- Première : Une fonction F dont la dérivée est f : F′ = f. Par exemple, x² est une primitive de 2x.
- source : ISO 80000-2:2019, article 2-11.17

## Équation différentielle

- formes : équation différentielle, équations différentielles
- apprise en : Terminale
- 3ème : Une équation dont l'inconnue n'est pas un nombre mais une fonction, et qui relie cette fonction à sa vitesse de variation (par exemple « plus c'est chaud, plus ça refroidit vite »).
- Première : Une équation qui relie une fonction inconnue y et sa dérivée y′, par exemple y′ = −0,2 y ; la résoudre, c'est trouver toutes les fonctions qui la vérifient.
- source : ISO 80000-2:2019, partie 2-11 (analyse)

## Matrice

- formes : matrice, matrices
- apprise en : Terminale
- 3ème : Un tableau de nombres rangés en lignes et en colonnes, sur lequel on sait faire des calculs.
- Première : Un tableau rectangulaire de nombres qui représente par exemple un système d'équations ou une transformation (rotation, agrandissement) ; on peut l'additionner et la multiplier.
- source : ISO 80000-2:2019, article 2-19.1

## Déterminant

- formes : déterminant, déterminants
- apprise en : Terminale
- 3ème : Un nombre calculé à partir d'un tableau carré de nombres ; s'il vaut 0, le système d'équations correspondant n'a pas une solution unique.
- Première : Pour la matrice 2 × 2 de lignes (a, b) et (c, d), le nombre ad − bc ; en valeur absolue, c'est le facteur par lequel la transformation multiplie les aires.
- source : ISO 80000-2:2019, article 2-19.8

## Nombre complexe

- formes : nombre complexe, nombres complexes
- apprise en : Terminale
- 3ème : Un nombre qui a deux parties, une partie réelle et une partie imaginaire, et qu'on représente comme un point d'un plan ; il sert à calculer les rotations et les vibrations.
- Première : Un nombre de la forme a + ib, où a et b sont réels et i est un nombre tel que i² = −1 ; on le représente par le point (a ; b) du plan.
- source : ISO 80000-2:2019, article 2-14.1

## Loi normale

- formes : loi normale, lois normales
- apprise en : Terminale
- 3ème : La façon dont se répartissent beaucoup de mesures réelles (cotes d'une série de pièces, tailles…) : la plupart sont proches de la moyenne, et les valeurs rares s'éloignent des deux côtés, en forme de cloche.
- Première : Une loi de probabilité continue, définie par une moyenne μ et un écart-type σ, dont la courbe en cloche est symétrique autour de μ ; environ 95 % des valeurs sont à moins de 2σ de μ.
- source : ISO 3534-1:2006, article 2.50

## Différentielle

- formes : différentielle, différentielles
- apprise en : BAC+1
- 3ème : Une toute petite variation d'une grandeur, provoquée par une toute petite variation d'une autre.
- Première : La variation approchée df = f′(x) × dx d'une fonction quand x varie d'une petite quantité dx : on remplace la courbe par sa tangente.
- BAC+1 : L'application linéaire dx ↦ f′(x) dx qui donne la meilleure approximation linéaire de f(x + dx) − f(x).
- source : ISO 80000-2:2019, article 2-11.15

## Torseur

- formes : torseur, torseurs
- apprise en : BAC+1
- 3ème : Une façon de décrire en même temps comment une force pousse une pièce et comment elle la fait tourner.
- Première : Un couple de deux vecteurs, la résultante R (l'effort qui pousse) et le moment M (l'effet qui fait tourner) calculé en un point.
- BAC+1 : Le couple {R ; M(A)} d'un champ de moments, avec M(B) = M(A) + BA ∧ R pour tout point B ; il décrit les actions mécaniques sur un solide.
- source : NF EN ISO 80000-4:2019, article 4-12 (moment d'une force)

## Gradient

- formes : gradient, gradients
- apprise en : BAC+2
- 3ème : La direction dans laquelle une grandeur augmente le plus vite, comme la pente la plus raide d'une colline.
- Terminale : Le vecteur des dérivées partielles d'une fonction de plusieurs variables ; il pointe dans la direction où la fonction augmente le plus vite.
- BAC+2 : Pour f(x, y, z), le vecteur grad f = (∂f/∂x ; ∂f/∂y ; ∂f/∂z), normal aux surfaces de niveau de f.
- source : ISO 80000-2:2019, article 2-18.16
