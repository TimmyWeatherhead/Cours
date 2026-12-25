---
id: Timmy-INF-WEB-ARGA-001
titre: "L'accessibilité numérique et le RGAA"
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [but-informatique, web, accessibilite, rgaa, wcag, contraste, ddd]
metiers: [Automatisme, Développement avec l'IA]
ordre: 3
resume: Des gants, un bras dans le plâtre, le soleil sur l'écran, une vue qui baisse : chacun peut un jour ne plus arriver à utiliser une page web. Ce cours apprend à écrire des pages que tout le monde peut lire et commander, à mesurer si un texte se voit assez, et à vérifier une page point par point, comme la loi le demande.
---

> **Fil rouge Développement web** · **Vient de** : [structurer une page web](html-semantique.md), [mise en page](css-mise-en-page.md) · **Sert à** : [échanges avec le serveur](http-api-rest.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.02 : Appliquer des principes d'accessibilité et d'ergonomie » ; ressource R3.01 « Développement web » (semestre 3) ; référentiel du métier : RGAA 4.1.2 et `WCAG 2.1`

**À la fin de ce cours, vous saurez :**

- écrire une alternative utile à une image (exercice 1) ;
- reconnaître une gêne et la règle qui aide (exercice 2) ;
- calculer un contraste et choisir une couleur lisible (exercices 3, 4 et 6) ;
- calculer un taux de conformité (exercice 5) ;
- auditer une page et la corriger (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le problème : une tablette, des gants et le soleil

La page « Bon de travail WO-2026-014 » s'affiche sur une tablette de 800 px de large, posée près de la machine `PRESSE-03`. Le technicien porte des gants, l'atelier est bruyant, et le soleil tombe parfois sur l'écran.

Dans ces conditions, un texte gris clair devient illisible et un petit bouton se rate. Une alerte sonore, elle, ne s'entend pas. Le technicien n'a aucun handicap, et pourtant la page le met en difficulté.

L'**accessibilité numérique** est la qualité d'une interface que chacun peut percevoir, comprendre et utiliser, quels que soient ses capacités, son matériel et la situation.

Pour la vérifier, la France a un référentiel général d'amélioration de l'accessibilité (RGAA). Ce cours dit comment la mesurer avec des critères précis, puis comment l'obtenir sans toucher au domaine de la GMAO (gestion de maintenance assistée par ordinateur).

::: facile
Une page **accessible** sert à tout le monde.
Avec des gants, on tape mal.
Au soleil, on lit mal.
Une bonne page aide dans ces 2 cas.
:::

## Handicap permanent et situation de handicap

Une page web s'adresse à des personnes très différentes. On distingue quatre grandes familles de handicap.

- **Visuel.** Cécité, malvoyance, daltonisme. La personne lit la page avec un **lecteur d'écran** (logiciel qui lit le texte à voix haute) ou l'agrandit fortement.
- **Auditif.** Surdité, malentendance. Toute information sonore doit aussi exister sous forme de texte.
- **Moteur.** Tremblements, paralysie. La personne navigue au clavier seul, ou avec un contacteur (gros bouton unique) qui simule le clavier.
- **Cognitif.** Troubles de l'attention ou de la mémoire, dyslexie. La personne a besoin de textes simples, de libellés clairs et de messages d'erreur explicites.

Ces besoins rejoignent ceux de l'atelier. On parle de **situation de handicap** quand l'environnement crée la gêne. Avec des gants, on pointe aussi mal qu'avec un tremblement. Le soleil, lui, efface le contraste comme une malvoyance.

Une **technologie d'assistance** est un logiciel ou un matériel qui aide une personne handicapée à utiliser l'ordinateur : lecteur d'écran, loupe, clavier adapté. Une page accessible est une page que ces technologies savent lire.

::: facile
Certaines gênes durent toute la vie.
D'autres durent 1 heure ou 1 mois.
Les mêmes règles aident tout le monde.
:::

## Le cadre légal : une obligation, pas une option

L'accessibilité numérique est imposée par la loi, en France comme dans l'Union européenne. Trois textes fondent cette obligation ; on les cite toujours sur leur site officiel.

- **Loi.** La [loi n° 2005-102 du 11 février 2005, article 47 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000037388867) est en vigueur depuis le 8 septembre 2023. Elle impose l'accessibilité des services en ligne publics et de certaines entreprises.
- **Décret.** Le [décret n° 2019-768 du 24 juillet 2019 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000038956840) précise ces obligations. Il a été modifié par le décret n° 2026-816 du 24 août 2026.
- **Directive.** La [directive (UE) 2019/882 du 17 avril 2019](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=LEGISSUM:4403933) étend l'accessibilité aux produits et services privés. Elle vise le commerce électronique, les services bancaires aux consommateurs, les livres numériques, et s'applique depuis le 28 juin 2025.

L'article 47 couvre les sites, les intranets, les applications et les logiciels : l'intranet de la GMAO y entre si l'organisme est soumis. Celui-ci publie une **déclaration d'accessibilité** et un **schéma pluriannuel** de mise en accessibilité, d'au plus trois ans. Sa page d'accueil indique clairement si le service est conforme.

La directive exempte les microentreprises qui fournissent des services. Le réflexe à garder : avant de livrer une interface, on vérifie si l'organisme est soumis, et l'on vise la conformité dans tous les cas.

::: facile
La loi demande des pages pour tous.
Les services publics doivent le faire.
Certaines entreprises aussi.
:::

## Le RGAA 4.1.2 et les règles du W3C

Les textes légaux disent qu'il faut être accessible ; deux référentiels disent comment le vérifier.

- **Les règles du W3C.** Les `WCAG 2.1` (*Web Content Accessibility Guidelines*) du W3C, consortium du web, dont la dernière édition date du 6 mai 2025. Chaque critère a un niveau : A, AA ou triple A (AAA).
- **RGAA 4.1.2.** Le référentiel général d'amélioration de l'accessibilité, publié par la DINUM (direction interministérielle du numérique). Il traduit les niveaux A et AA du W3C en **106 critères** vérifiables, rangés en **13 thématiques**.

Un **critère** est une question fermée, à laquelle on répond par un test : « Chaque image porteuse d'information a-t-elle une alternative textuelle ? » (critère `1.1`). Chaque critère se décline en tests précis, qu'un auditeur passe page par page.

Les 13 thématiques sont, dans l'ordre : images, cadres, couleurs, multimédia, tableaux, liens, scripts, éléments obligatoires, structuration de l'information, présentation de l'information, formulaires, navigation, consultation.

::: facile
Une liste de 106 questions sert à vérifier une page.
On répond par oui ou par non.
:::

## Approfondissement : le RGAA 5, annoncé

La DINUM a présenté le RGAA 5 le 3 novembre 2026. Sa publication est prévue en décembre 2026, son officialisation « par décret courant 2027 ». Il ajoute 40 critères pour suivre les `WCAG 2.2`.

En attendant, le RGAA 4.1.2 reste la référence. Le site de la DINUM précise que ce calendrier ne justifie ni de suspendre ni de reporter les travaux d'accessibilité en cours. Une note de version fera correspondre les critères du RGAA 4 à ceux du RGAA 5.

Au 25 décembre 2026, le site de la DINUM annonçait encore cette version comme à venir.

::: facile
Une nouvelle liste de questions arrive bientôt.
Aujourd'hui, on utilise encore la version 4.
:::

# Les règles et les outils

## Règle 1 : Mesurer le contraste du texte

Le **contraste** est l'écart de clarté entre la couleur d'un texte et celle de son arrière-plan. On le mesure par un nombre, le **rapport de contraste**, qui va de 1:1 (aucune différence) à 21:1 (noir sur blanc).

Le calcul se fait en trois temps, d'après la définition des `WCAG 2.1`.

1. **Normaliser.** Chaque canal $r$, $g$, $b$ d'une couleur, de 0 à 255, est ramené entre 0 et 1 : $R_s = r / 255$.
2. **Linéariser.** L'écran n'affiche pas la clarté proportionnellement à $R_s$ : on corrige par une puissance.
3. **Pondérer.** L'œil est plus sensible au vert qu'au rouge, et bien moins au bleu : on fait une moyenne pondérée.

La linéarisation s'écrit, pour le canal rouge (de même pour le vert et le bleu) :

$$R = \frac{R_s}{12{,}92} \quad \text{si } R_s \leq 0{,}04045$$

$$R = \left(\frac{R_s + 0{,}055}{1{,}055}\right)^{2{,}4} \quad \text{si } R_s > 0{,}04045$$

La **luminance relative** $L$ d'une couleur est alors la moyenne pondérée des trois canaux linéarisés :

$$L = 0{,}2126\,R + 0{,}7152\,G + 0{,}0722\,B$$

Le **rapport de contraste** compare la luminance $L_1$ de la couleur la plus claire à la luminance $L_2$ de la plus foncée :

$$C = \frac{L_1 + 0{,}05}{L_2 + 0{,}05}$$

Le terme $0{,}05$ représente la lumière ambiante réfléchie par l'écran. Les puissances à exposant réel sont revues au cours [Exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md).

::: demonstration La luminance reste entre 0 et 1

**Données.** Trois canaux linéarisés $R$, $G$ et $B$, chacun entre 0 et 1. Les poids $0{,}2126$, $0{,}7152$ et $0{,}0722$, positifs.

**On cherche.** Les valeurs possibles de $L$.

**Raisonnement.** Démonstration directe : on encadre chaque terme, puis on additionne les inégalités.

:::: calcul Encadrer la somme
- [3] On multiplie $0 \leq R \leq 1$ par son poids, positif : $0 \leq 0{,}2126\,R \leq 0{,}2126$. De même pour les deux autres canaux.
- [4] On additionne les trois inégalités : $0 \leq L \leq 0{,}2126 + 0{,}7152 + 0{,}0722$.
- [4] La somme des poids vaut exactement 1.
- [1] On obtient :

  $$0 \leq L \leq 1$$

::::

**Conclusion.** Le noir, de canaux nuls, a pour luminance 0 ; le blanc, de canaux égaux à 1, a pour luminance 1 (sans unité).

**Source.** [Exo7, *Les nombres réels*, partie sur l'ordre des nombres réels](https://exo7.emath.fr/cours/ch_reels.pdf) : additionner des inégalités et les multiplier par un nombre positif.

:::

::: demonstration Le contraste va de 1 à 21

**Données.** Deux luminances avec $0 \leq L_2 \leq L_1 \leq 1$.

**On cherche.** La plus petite et la plus grande valeur de $C$.

**Raisonnement.** Démonstration directe : on encadre le numérateur et le dénominateur.

:::: calcul Encadrer le quotient
- [3] Comme $L_1 \geq L_2$, on a $L_1 + 0{,}05 \geq L_2 + 0{,}05 > 0$. En divisant : $C \geq 1$.
- [4] Le numérateur vaut au plus $1 + 0{,}05 = 1{,}05$, et le dénominateur au moins $0 + 0{,}05 = 0{,}05$.
- [4] Un quotient positif est le plus grand quand son numérateur est le plus grand et son dénominateur le plus petit.
- [1] On obtient :

  $$1 \leq C \leq \frac{1{,}05}{0{,}05} = 21$$

::::

**Conclusion.** Le minimum est atteint pour deux couleurs de même luminance, le maximum pour du noir sur du blanc (rapport sans unité).

**Source.** [Exo7, *Les nombres réels*, partie sur l'ordre des nombres réels](https://exo7.emath.fr/cours/ch_reels.pdf) : diviser une inégalité par un nombre positif.

:::

Les seuils sont ceux du niveau AA, repris par la thématique Couleurs du RGAA (critères `3.2` et `3.3`) :

- **Texte courant.** $C \geq 4{,}5$, soit 4,5:1 (critère `1.4.3` des WCAG).
- **Grand texte.** $C \geq 3$ pour un texte d'au moins 24 px, ou 18,5 px en gras.
- **Composants d'interface.** $C \geq 3$ pour le contour d'un champ, d'un bouton ou l'indicateur de focus (critère `1.4.11` des WCAG).
- **Pas d'arrondi.** Un rapport calculé de 4,499 n'atteint pas 4,5 : le seuil est strict.

Dans le code, la couleur est un **objet-valeur** ([entités, objets-valeurs, agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)) `Color` du domaine de l'interface : immuable, comparé par sa valeur, sans dépendance au navigateur. L'exemple travaillé l'écrit en entier, avec la linéarisation.

::: facile
Un texte pâle se lit mal.
On mesure l'écart entre le texte et le fond.
Pour un petit texte, il faut au moins 4,5.
:::

## Règle 2 : Donner une alternative à chaque image

Un lecteur d'écran ne voit pas une image : il lit son **alternative textuelle**, l'attribut `alt` de la balise `img`. Le RGAA distingue deux cas (critères `1.1` et `1.2`).

- **Image porteuse d'information.** Elle dit quelque chose que le texte ne dit pas : l'alternative le dit. Le pictogramme d'alerte du budget reçoit `alt="Attention : budget presque atteint"`.
- **Image de décoration.** Elle n'apporte rien : on écrit `alt=""`, et le lecteur d'écran l'ignore.
- **Attribut absent.** Sans `alt`, le lecteur d'écran lit souvent le nom du fichier, `alerte.svg` : l'information est perdue.

```html
<img src="alerte.svg" alt="Attention : budget presque atteint">
<img src="filet.svg" alt="">
```

::: facile
Une personne aveugle écoute la page.
L'ordinateur lit une phrase à la place de l'image.
Cette phrase s'appelle l'**alternative**.
:::

## Règle 3 : Tout faire au clavier, avec un focus visible

Une personne qui ne peut pas utiliser la souris passe par le clavier. Le technicien aussi, quand l'écran tactile ne réagit pas à travers ses gants. Le **focus** désigne l'élément qui reçoit les frappes du clavier : la touche Tab le déplace vers l'élément suivant, Maj+Tab vers le précédent.

- **Tout est atteignable.** Chaque lien, champ et bouton se rejoint et s'active au clavier (critère `2.1.1` des WCAG, niveau A).
- **Le focus se voit.** L'élément qui a le focus est entouré d'un contour visible (critère `10.7` du RGAA, `2.4.7` des WCAG). On ne supprime jamais ce contour par `outline: none`.
- **L'ordre est cohérent.** Le focus suit l'ordre de lecture (critère `12.8` du RGAA). Il suit l'ordre du code HTML : c'est pourquoi le [HTML sémantique](html-semantique.md) range les éléments dans l'ordre de lecture.
- **Des cibles larges.** Les WCAG recommandent des cibles d'au moins 44 × 44 px (critère `2.5.5`, niveau AAA) : avec des gants, c'est un minimum.

![Le formulaire du bon : sans tabindex, la touche Tab passe par la durée, le commentaire puis le bouton ; avec tabindex égal à 1 sur le bouton, elle commence par le bouton](img/arg-focus.svg)

**Sur le schéma.**

- **À gauche.** Le focus suit l'ordre de lecture, de haut en bas.
- **À droite.** Un seul `tabindex="1"` envoie d'abord au bouton, puis remonte.
- **Interprétation.** On enregistrerait un formulaire avant de l'avoir rempli.

L'attribut `tabindex` avec une valeur positive fait passer un élément avant tous les autres. Dans le formulaire suivant, le bouton reçoit le focus avant les deux champs : l'ordre n'est plus cohérent.

```html
<input id="minutes" type="number">
<input id="comment" type="text">
<button tabindex="1">Enregistrer</button>
```

Donc, pas de `tabindex` positif. L'ordre du code HTML suffit, s'il suit l'ordre de lecture.

::: facile
La touche Tab passe d'un champ à l'autre.
Un cadre montre où l'on est.
On garde toujours ce cadre.
:::

## Règle 4 : Relier chaque champ à son intitulé

Un **intitulé** (ou étiquette) dit ce qu'un champ attend. À l'écran, le texte « Durée (min) » est à côté du champ. Un lecteur d'écran, lui, a besoin d'un lien explicite, sans quoi il annonce seulement « zone de saisie ».

- **Le lien.** La balise `label` porte un attribut `for` égal à l'`id` du champ (critère `11.1` du RGAA : « Chaque champ de formulaire a-t-il une étiquette ? »).
- **Le bénéfice au toucher.** Un clic sur l'étiquette place le focus dans le champ : la cible devient plus grande, ce qui aide avec des gants.
- **Les erreurs.** Un refus se signale par un texte, pas seulement par la couleur rouge, car un daltonien ou un écran au soleil ne la distingue pas.

```html
<label for="minutes">Durée de l'intervention (min)</label>
<input id="minutes" name="minutes" type="number" min="1">
<p role="alert">Intervention refusée : 540 min dépassent
  le budget de 480 min.</p>
```

Le message de refus vient du domaine. Quand le technicien saisit 180 min, le service d'application `RecordIntervention` refuse, car $360 + 180 = 540 > 480$ min ; l'[API](http-api-rest.md) répond 422. La page est l'**adaptateur primaire** de l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md). Elle traduit ce refus en texte lisible. Avec `role="alert"`, le lecteur d'écran l'annonce aussitôt.

::: facile
Chaque champ a un nom écrit devant lui.
Une erreur s'explique avec des mots.
:::

## Règle 5 : Calculer le taux de conformité

Un **audit** RGAA est le contrôle d'un service, critère par critère, par un auditeur. Il porte sur un **échantillon** de pages : la page d'accueil, la page d'aide, la page accessibilité, et des pages représentatives du service. Pour chaque critère, l'auditeur conclut sur tout l'échantillon.

- **Non applicable.** Le critère ne s'applique à aucune page : pas de vidéo, donc la thématique Multimédia ne compte pas.
- **Validé.** Le critère s'applique et il est respecté sur toutes les pages où il s'applique.
- **Non validé.** Il suffit d'un échec sur une seule page de l'échantillon.

Le **taux de conformité** est la part des critères validés parmi les critères applicables. Avec $n_V$ critères validés et $n_A$ critères applicables :

$$t = \frac{n_V}{n_A}$$

Les critères non applicables ne comptent ni au numérateur ni au dénominateur. Le taux $t$ donne l'**état de conformité** que la déclaration d'accessibilité affiche.

- **Totalement conforme.** Tous les critères sont respectés : $t = 100$ %.
- **Partiellement conforme.** Au moins la moitié des critères sont respectés : $t \geq 50$ %.
- **Non conforme.** Moins de 50 % des critères sont respectés, ou aucun audit en cours de validité.

On calcule aussi un **taux moyen**, moyenne des taux de chaque page. Il est en général plus élevé que le taux global. Pourquoi ? Un critère invalidé sur une seule page ne pénalise que celle-ci. Les pourcentages sont revus au cours [Proportionnalité et fonctions](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

La **déclaration d'accessibilité** se publie sur une page « Accessibilité », atteignable depuis la page d'accueil. Elle donne l'état de conformité, la liste des contenus non accessibles, un moyen de contact et la possibilité de saisir le Défenseur des droits. Elle se met à jour après une refonte, et au moins tous les trois ans.

::: facile
On compte les questions utiles.
On compte les bonnes réponses.
Par exemple, 46 sur 50 donne 92 %.
:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["HTML sémantique<br/>structure et formulaire"] --> B["CSS et mise en page<br/>charte et tablette"]
    B --> C["Accessibilité RGAA<br/>contraste et clavier"]
    C --> D["HTTP et API REST<br/>codes 201, 422"]
    D --> E["RecordIntervention<br/>service d'application"]
    E --> F["WorkOrder<br/>budget 480 min"]
```

**Sur le schéma.**

- **Deux premières cases.** Le HTML donne la structure de la page, le CSS ses couleurs et sa mise en page.
- **Case centrale.** Ce cours contrôle les deux : contraste de la charte, alternatives, clavier, étiquettes.
- **Trois dernières cases.** L'API, le service et l'agrégat ne changent pas quand la page devient accessible.
- **Interprétation.** L'accessibilité se règle dans l'adaptateur primaire ; le domaine reste intact, conformément à l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md).

Le cours [HTML sémantique](html-semantique.md) a posé les balises de la page, et le cours [CSS et mise en page](css-mise-en-page.md) a fixé la charte. Le cours suivant, [HTTP et API REST](http-api-rest.md), relie la page au serveur : le code 422 qu'il renvoie devient ici un message lisible par tous.

# Exemple travaillé

Le bureau des méthodes vérifie la charte graphique de la GMAO avant de la livrer. Le texte courant est écrit en `#1F2937` sur un fond `#FFFFFF`.

**Étape 1, Normaliser.** Les canaux de `#1F2937` valent 31, 41 et 55. On divise chacun par 255.

**Étape 2, Linéariser.** Chaque valeur normalisée dépasse $0{,}04045$ : on applique la puissance.

**Étape 3, Pondérer.** On applique la moyenne pondérée de la règle 1.

:::: calcul Luminance de #1F2937
- [3] Normalisation du rouge : $R_s = 31 / 255 \approx 0{,}1216$.
- [4] De même pour le vert et le bleu : $G_s = 41 / 255 \approx 0{,}1608$ et $B_s = 55 / 255 \approx 0{,}2157$.
- [4] Or $0{,}1216 > 0{,}04045$, $0{,}1608 > 0{,}04045$ et $0{,}2157 > 0{,}04045$ : on prend la formule à puissance, pas la division par $12{,}92$.
- [3] Linéarisation du rouge :

  $$R = \left(\frac{0{,}1216 + 0{,}055}{1{,}055}\right)^{2{,}4} \approx 0{,}1674^{2{,}4} \approx 0{,}0137$$

- [3] De même, le vert donne $G \approx 0{,}0222$ et le bleu $B \approx 0{,}0382$.
- [2] Moyenne pondérée :

  $$L = 0{,}2126 \times 0{,}0137 + 0{,}7152 \times 0{,}0222 + 0{,}0722 \times 0{,}0382$$

- [4] Termes pondérés : $0{,}0029$, $0{,}0159$ et $0{,}0028$, dont la somme vaut $0{,}0215$ (au dix-millième près, à partir des valeurs non arrondies).
- [1] Résultat :

  $$L \approx 0{,}0215$$

::::

**Étape 4, Comparer au blanc.** Le blanc a ses trois canaux à 255, donc $R = G = B = 1$ et $L_1 = 1$. Le texte est la couleur foncée, $L_2 \approx 0{,}0215$.

:::: calcul Rapport de contraste de #1F2937 sur blanc
- [3] Numérateur : $L_1 + 0{,}05 = 1 + 0{,}05 = 1{,}05$.
- [3] Dénominateur : on garde un chiffre de plus, $L_2 \approx 0{,}02153$, pour ne pas fausser l'arrondi final ; $L_2 + 0{,}05 \approx 0{,}02153 + 0{,}05 = 0{,}07153$.
- [2] Quotient :

  $$C = \frac{1 + 0{,}05}{0{,}02153 + 0{,}05} = \frac{1{,}05}{0{,}07153}$$

- [4] La division donne $1{,}05 \div 0{,}07153 \approx 14{,}68$, et $14{,}68 \geq 4{,}5$ (avec $0{,}0715$, on trouverait $14{,}69$ : l'écart vient de l'arrondi de $L_2$).
- [1] Résultat :

  $$C \approx 14{,}68$$

::::

**Ce que cela représente.**

- **Données.** Texte `#1F2937`, fond `#FFFFFF` ; seuil du texte courant 4,5:1.
- **Méthode.** Luminances puis rapport : $C = 1{,}05 / 0{,}07153 \approx 14{,}68$.
- **Résultat.** $C \approx 14{,}68 \geq 4{,}5$ : le texte courant est conforme.
- **Interprétation.** La marge est large : même avec le reflet du soleil, le texte reste lisible.

Le programme suivant refait le calcul pour les trois couleurs de la charte, sur fond blanc. Le texte, l'accent des liens et le rouge des refus dépassent tous 4,5:1 : ils restent conformes même en petit texte.

```python run
from dataclasses import dataclass

WEIGHTS = (0.2126, 0.7152, 0.0722)
CHANNEL_MAX, LINEAR_LIMIT, LINEAR_SLOPE = 255, 0.04045, 12.92
GAMMA_OFFSET, GAMMA_SCALE, GAMMA = 0.055, 1.055, 2.4
HEX_BASE, HEX_CHANNEL_STARTS = 16, (1, 3, 5)
FLARE = 0.05
TEXT_MIN_RATIO = 4.5
CHARTER = {"texte": "#1F2937", "accent": "#2563EB", "alerte": "#DC2626"}
BACKGROUND = "#FFFFFF"


def linear(channel: int) -> float:
    normalised = channel / CHANNEL_MAX
    if normalised <= LINEAR_LIMIT:
        return normalised / LINEAR_SLOPE
    return ((normalised + GAMMA_OFFSET) / GAMMA_SCALE) ** GAMMA


@dataclass(frozen=True)
class Color:  # domain value object
    code: str

    def channels(self) -> tuple[int, ...]:
        return tuple(int(self.code[start:start + 2], HEX_BASE)
                     for start in HEX_CHANNEL_STARTS)

    def luminance(self) -> float:
        linear_channels = [linear(channel) for channel in self.channels()]
        return sum(weight * value
                   for weight, value in zip(WEIGHTS, linear_channels))

    def contrast_with(self, other: "Color") -> float:
        light, dark = sorted((self.luminance(), other.luminance()),
                             reverse=True)
        return (light + FLARE) / (dark + FLARE)


def french(value: float, decimals: int) -> str:
    return f"{value:.{decimals}f}".replace(".", ",")


background = Color(BACKGROUND)
for role, code in CHARTER.items():
    color = Color(code)
    ratio = color.contrast_with(background)
    verdict = "conforme" if ratio >= TEXT_MIN_RATIO else "non conforme"
    print(f"{role} {code} : L = {french(color.luminance(), 4)}, "
          f"C = {french(ratio, 2)}:1 -> {verdict}")
```

# Pièges classiques

> **Piège classique** : arrondir le contraste avant de le comparer. **Copie fautive :** « 4,46 fait 4,5 : conforme. » **Diagnostic :** le seuil est strict, et 4,46 est plus petit que 4,5. **Correction :** comparer la valeur calculée, puis arrondir pour l'affichage seulement.

> **Piège n°2** : supprimer le contour du focus. **Copie fautive :** `button:focus { outline: none; }`. **Diagnostic :** au clavier, on ne sait plus où l'on est dans la page. **Correction :** un contour visible, d'au moins 3:1 avec le fond ; on teste avec la seule touche Tab.

> **Piège n°3** : croire qu'un outil automatique suffit. **Copie fautive :** « L'analyseur ne trouve rien, la page est conforme. » **Diagnostic :** il accepte `alt="image"`, qui ne dit rien. **Correction :** compléter par un audit à la main, page par page (exercice 7).

> **Piège n°4** : donner une information par la couleur seule. **Copie fautive :** « les bons en retard sont en rouge. » **Diagnostic :** une personne daltonienne ne voit pas la différence. **Correction :** ajouter un mot ou un signe : « En retard ».

> **Piège n°5** : compter les critères non applicables. **Copie fautive :** « 102 critères sur 106 sans échec, donc 96 %. » **Diagnostic :** 56 critères ne s'appliquaient pas ; ils ne prouvent rien. **Correction :** diviser par les 50 critères applicables, ce qui donne 92 % (exercice 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Quelle alternative écrire ?

**Difficulté : 1/5**

**Énoncé.** Pour chaque image de la GMAO, écrivez l'attribut `alt`.

1. Le logo, qui est aussi un lien vers la page d'accueil.
2. Un triangle d'alerte, juste à côté du texte « Attention : budget presque atteint ».
3. La photo d'un joint fendu, prise par le technicien.
4. Un filet gris entre deux parties de la page.
5. Un graphique des heures passées par machine.

**Solution**

| Image | Alternative | Raison |
|---|---|---|
| logo cliquable | `alt="Accueil de la GMAO"` | on dit où mène le lien, pas à quoi ressemble le logo |
| triangle d'alerte | `alt=""` | le texte voisin dit déjà tout |
| joint fendu | `alt="Joint fendu sur 2 cm, côté droit"` | c'est l'information utile au réparateur |
| filet gris | `alt=""` | simple décoration |
| graphique | `alt="Heures par machine, détail dans le tableau suivant"` | les nombres vont dans un tableau |

**La méthode.** Lisez la page au téléphone à quelqu'un. Ce que vous diriez à la place de l'image est la bonne alternative.

## Exercice 2 — Tout le monde est concerné

**Difficulté : 2/5**

**Énoncé.** Voici six personnes devant une application de train.

| Personne | Situation |
|---|---|
| Ali | sourd de naissance |
| Bea | le bras dans le plâtre pour un mois |
| Carl | un bébé dans les bras, une main libre |
| Dina | daltonienne : elle confond le rouge et le vert |
| Emil | en plein soleil sur le quai |
| Fara | dans une gare très bruyante |

1. Classez chaque gêne : permanente, temporaire ou due à la situation.
2. Associez à chaque personne une règle qui l'aide.
3. Quelles personnes profitent de la même règle ?

**Solution**

| Personne | Gêne | Règle qui l'aide |
|---|---|---|
| Ali | permanente | toute annonce sonore existe aussi en texte |
| Bea | temporaire | tout se fait au clavier ou d'une seule main |
| Carl | due à la situation | des boutons larges, d'au moins 44 px |
| Dina | permanente | un mot en plus de la couleur : « Supprimé » |
| Emil | due à la situation | un contraste d'au moins 4,5:1 |
| Fara | due à la situation | toute annonce sonore existe aussi en texte |

3. **Ali et Fara, Bea et Carl.** Une règle écrite pour un handicap permanent sert à beaucoup d'autres personnes, tous les jours.

## Exercice 3 — Le gris de la charte

**Difficulté : 3/5**

**Énoncé.** Sous le champ « Durée (min) », une aide indique « Budget restant : 120 min ». Elle est écrite en gris `#9CA3AF` sur fond blanc, en 14 px. Ses canaux valent 156, 163 et 175.

1. Calculez la luminance relative de ce gris.
2. Calculez son contraste avec le blanc, et concluez.
3. Le gris `#6B7280` a une luminance $L \approx 0{,}1672$. Convient-il ?

**Solution**

:::: calcul Luminance du gris
- [3] On normalise chaque canal, on le linéarise, puis on pondère : $L = 0{,}2126\,R + 0{,}7152\,G + 0{,}0722\,B$.
- [4] Normalisation : $156 / 255 \approx 0{,}6118$, $163 / 255 \approx 0{,}6392$ et $175 / 255 \approx 0{,}6863$. Les trois dépassent $0{,}04045$ : on prend la formule à puissance.
- [2] Pour le rouge, $((0{,}6118 + 0{,}055) / 1{,}055)^{2{,}4} \approx 0{,}3325$. De même, $G \approx 0{,}3663$ et $B \approx 0{,}4287$.
- [1] La somme pondérée donne :

  $$L \approx 0{,}0707 + 0{,}2619 + 0{,}0310 = 0{,}3636$$

::::

:::: calcul Contrastes avec le blanc
- [3] Le blanc est la couleur claire, $L_1 = 1$. Le contraste vaut $C = 1{,}05 / (L + 0{,}05)$.
- [2] Gris de la charte : $C \approx 1{,}05 / 0{,}4136 \approx 2{,}54$.
- [4] C'est moins que 4,5, et même moins que 3 : ce gris échoue aussi en grand texte.
- [1] Gris plus foncé :

  $$C \approx \frac{1{,}05}{0{,}2172} \approx 4{,}83$$

::::

**La conclusion.** On remplace `#9CA3AF` par `#6B7280`. L'aide reste discrète, et tout le monde peut la lire.

![Cinq couleurs de la charte sur fond blanc, avec leur contraste : 14,68 pour le texte, 5,17 pour l'accent, 4,83 pour l'alerte et le gris foncé, 2,54 pour le gris clair, sous le seuil de 4,5](img/arg-echelle.svg)

**Sur le schéma.**

- **Barres.** Chacune a la vraie couleur du texte, sur fond blanc.
- **Trait rouge.** Le seuil de 4,5 du texte courant.
- **Interprétation.** Plissez les yeux : la barre gris clair disparaît la première.

```python run
WEIGHTS = (0.2126, 0.7152, 0.0722)
CHANNEL_MAX, LINEAR_LIMIT, LINEAR_SLOPE = 255, 0.04045, 12.92
GAMMA_OFFSET, GAMMA_SCALE, GAMMA = 0.055, 1.055, 2.4
FLARE = 0.05
WHITE_LUMINANCE = 1.0
TEXT_MIN_RATIO = 4.5
LARGE_TEXT_MIN_RATIO = 3
GREYS = {"#9CA3AF": (156, 163, 175), "#6B7280": (107, 114, 128)}


def linear(channel: int) -> float:
    normalised = channel / CHANNEL_MAX
    if normalised <= LINEAR_LIMIT:
        return normalised / LINEAR_SLOPE
    return ((normalised + GAMMA_OFFSET) / GAMMA_SCALE) ** GAMMA


def verdict(ratio: float, threshold: float) -> str:
    return "conforme" if ratio >= threshold else "non conforme"


def french(value: float, decimals: int) -> str:
    return f"{value:.{decimals}f}".replace(".", ",")


for code, channels in GREYS.items():
    linear_channels = [linear(channel) for channel in channels]
    luminance = sum(weight * value
                    for weight, value in zip(WEIGHTS, linear_channels))
    ratio = (WHITE_LUMINANCE + FLARE) / (luminance + FLARE)
    print(f"{code} : L = {french(luminance, 4)}, "
          f"C = {french(ratio, 2)}:1 ; "
          f"texte courant {verdict(ratio, TEXT_MIN_RATIO)}, "
          f"grand texte {verdict(ratio, LARGE_TEXT_MIN_RATIO)}")
```
## Exercice 4 — La luminance à ne pas dépasser

**Difficulté : 3/5**

**Énoncé.** Une graphiste veut choisir ses gris elle-même, sans refaire tout le calcul à chaque fois.

1. Sur fond blanc, quelle luminance $L_{\max}$ un texte ne doit-il pas dépasser pour atteindre un contraste $C_s$ ?
2. Calculez cette limite pour 4,5 puis pour 3.
3. Un gris a pour luminance 0,25. Où peut-on l'employer ?

**Solution**

:::: calcul Luminance limite
- [3] On veut $1{,}05 / (L + 0{,}05) \geq C_s$. Comme $L + 0{,}05 > 0$, on multiplie des deux côtés : $1{,}05 \geq C_s\,(L + 0{,}05)$.
- [4] On divise par $C_s$, positif, puis on retire $0{,}05$ : $L \leq 1{,}05 / C_s - 0{,}05$.
- [2] Pour un grand texte, $C_s = 3$ : $L_{\max} = 0{,}35 - 0{,}05 = 0{,}30$.
- [1] Pour un texte courant, $C_s = 4{,}5$ :

  $$L_{\max} = \frac{1{,}05}{4{,}5} - 0{,}05 \approx 0{,}183$$

::::

3. **Pour un grand titre ou un contour de champ.** On a $0{,}183 < 0{,}25 \leq 0{,}30$. Pour un texte courant, il faut un gris plus foncé.

## Exercice 5 — Le taux de conformité de l'échantillon

**Difficulté : 3/5**

**Énoncé.** L'auditeur a retenu trois pages : l'accueil, le bon de travail et la page « Accessibilité ». Sur les 106 critères, 56 ne s'appliquent à aucune page.

Quatre critères échouent, et seulement sur la page du bon : `1.1` (pictogramme sans alternative), `3.2` (aide en gris), `10.7` (focus supprimé) et `11.1` (champ sans étiquette).

Par page, on compte 30 critères applicables à l'accueil, 48 au bon de travail et 25 à la page « Accessibilité ».

1. Calculez le taux de conformité global et donnez l'état de conformité.
2. Calculez le taux moyen des trois pages.
3. Pourquoi le taux moyen est-il plus flatteur ?

**Solution**

:::: calcul Les deux taux
- [3] Le taux global vaut $t = n_V / n_A$, avec $n_A$ critères applicables et $n_V$ validés sur toutes les pages. Le taux moyen $\bar{t}$ est la moyenne des taux de chaque page.
- [2] Ici, $n_A = 106 - 56 = 50$ et $n_V = 50 - 4 = 46$, donc $t = 46 / 50 = 92\ \%$.
- [4] Taux par page : 100 % pour l'accueil et la page « Accessibilité » ; $44 / 48 \approx 91{,}67\ \%$ pour le bon.
- [1] Le taux moyen vaut :

  $$\bar{t} \approx \frac{100 + 91{,}67 + 100}{3} \approx 97{,}2\ \%$$

::::

**L'état.** Le taux global est entre 50 % et 100 % : le service est **partiellement conforme**.

3. **Les échecs sont dilués.** Un critère raté sur une seule page compte entièrement dans le taux global. Dans le taux moyen, il ne pèse que sur une page sur trois.

![Grille des 50 critères applicables : 46 cases vertes et 4 cases rouges, soit un taux global de 92 pour cent ; à côté, les taux des trois pages, 100, 91,7 et 100](img/arg-taux.svg)

**Sur le schéma.**

- **Cases vertes.** Les 46 critères validés partout.
- **Cases rouges.** Les 4 critères ratés sur au moins une page.
- **Interprétation.** Pour la personne qui utilise la page du bon, les 100 % de l'accueil ne changent rien.

```python run
from fractions import Fraction

TOTAL_CRITERIA = 106
APPLICABLE = 50
FAILED = ("1.1", "3.2", "10.7", "11.1")
PAGE_APPLICABLE = {"accueil": 30, "bon de travail": 48, "accessibilité": 25}
PAGE_FAILED = {"accueil": 0, "bon de travail": len(FAILED),
               "accessibilité": 0}
PERCENT = 100
HALF = Fraction(1, 2)


def status(rate: Fraction) -> str:
    if rate == 1:
        return "totalement conforme"
    if rate >= HALF:
        return "partiellement conforme"
    return "non conforme"


def french(value: float, decimals: int) -> str:
    return f"{value:.{decimals}f}".replace(".", ",")


not_applicable = TOTAL_CRITERIA - APPLICABLE
validated = APPLICABLE - len(FAILED)
global_rate = Fraction(validated, APPLICABLE)
print(f"Non applicables : {not_applicable} ; "
      f"validés : {validated} sur {APPLICABLE}")
print(f"Taux global : {french(float(global_rate) * PERCENT, 0)} % "
      f"-> {status(global_rate)}")

page_rates = [Fraction(applicable - PAGE_FAILED[page], applicable)
              for page, applicable in PAGE_APPLICABLE.items()]
mean_rate = sum(page_rates) / len(page_rates)
print(f"Taux moyen : {french(float(mean_rate) * PERCENT, 1)} %")
```
## Exercice 6 — Noir ou blanc ?

**Difficulté : 4/5**

**Énoncé.** Les étiquettes de la GMAO ont des fonds de toutes les couleurs. Le programme doit choisir seul un texte noir ou blanc.

1. On note $L$ la luminance du fond. Écrivez le contraste $C_b$ avec un texte blanc et $C_n$ avec un texte noir.
2. Calculez leur produit. Que remarquez-vous ?
3. Démontrez que l'un des deux dépasse toujours 4,5.
4. À partir de quelle luminance faut-il choisir le noir ?

**Solution**

::: demonstration

**Données.** Un fond de luminance $L$, entre 0 et 1. Le blanc a pour luminance 1, le noir 0.

**On cherche.** Une preuve que le meilleur des deux contrastes atteint 4,5.

**Raisonnement.** Démonstration par l'absurde : on calcule le produit des contrastes, puis on suppose les deux trop petits.

:::: calcul Produit des deux contrastes
- [3] Avec le blanc, $C_b = 1{,}05 / (L + 0{,}05)$. Avec le noir, $C_n = (L + 0{,}05) / 0{,}05$.
- [4] Dans le produit, $L + 0{,}05$ se simplifie :

  $$C_b \times C_n = \frac{1{,}05}{0{,}05} = 21$$

- [4] Supposons $C_b < 4{,}5$ et $C_n < 4{,}5$. Les deux sont positifs, donc leur produit serait plus petit que $4{,}5^2 = 20{,}25$.
- [1] Or le produit vaut 21 :

  $$21 > 20{,}25$$

::::

**Conclusion.** La supposition est fausse : sur tout fond uni, le noir ou le blanc est lisible au niveau AA.

:::

:::: calcul Luminance où changer de couleur
- [3] Les deux contrastes sont égaux quand $C_n^2 = 21$, donc $C_n = \sqrt{21} \approx 4{,}58$.
- [4] On isole $L$ dans $(L + 0{,}05) / 0{,}05 = \sqrt{21}$ : $L = 0{,}05\sqrt{21} - 0{,}05$.
- [1] Le changement se fait à :

  $$L \approx 0{,}179$$

::::

**La règle du programme.** Au-dessus de 0,179, texte noir ; en dessous, texte blanc.

![Contraste du texte blanc et du texte noir selon la luminance du fond : les courbes se croisent à 0,179, au-dessus du seuil de 4,5](img/arg-noir-blanc.svg)

**Sur le graphique.**

- **Courbe bleue.** Le texte blanc, très lisible sur les fonds sombres.
- **Droite noire.** Le texte noir, de plus en plus lisible quand le fond s'éclaircit.
- **Interprétation.** Au croisement, les deux donnent 4,58 : la marge au-dessus de 4,5 est petite, mais elle existe.

```python run
WEIGHTS = (0.2126, 0.7152, 0.0722)
LABELS = {"orange": "#F59E0B", "bleu": "#2563EB",
          "vert": "#059669", "gris": "#777777"}


def luminance(code):
    total = 0
    for weight, start in zip(WEIGHTS, (1, 3, 5)):
        value = int(code[start:start + 2], 16) / 255
        linear = (value / 12.92 if value <= 0.04045
                  else ((value + 0.055) / 1.055) ** 2.4)
        total += weight * linear
    return total


for name, code in LABELS.items():
    shifted = luminance(code) + 0.05
    white, black = 1.05 / shifted, shifted / 0.05
    best = "noir" if black > white else "blanc"
    print(f"{name:6} : blanc {white:.2f}, noir {black:.2f}, "
          f"produit {white * black:.0f}, texte {best}".replace(".", ","))
```

Le blanc sur l'orange, très courant sur le web, tombe à 2,15. Le noir y atteint 9,78.

## Exercice 7 — Rendre la page du bon conforme (exercice pivot : audit RGAA)

**Difficulté : 5/5**

**Énoncé.** On automatise l'audit de la page du bon `WO-2026-014`. Elle a un pictogramme sans `alt`, un champ `comment` sans étiquette et une aide en `#9CA3AF`. Son CSS supprime aussi le contour du focus, ce que seul l'audit à la main détecte.

**Rappel.** Dans l'[architecture hexagonale](../conception-logicielle/architecture-hexagonale.md), un port est une prise définie par le domaine. Ici, `MarkupInspector` lit le HTML, et son adaptateur s'appuie sur `html.parser`.

1. Quelle correction faut-il pour chacun des quatre critères ?
2. Calculez le taux avant et après, sur 50 critères applicables.
3. Écrivez trois tests : la page actuelle a trois constats automatiques, la page corrigée n'en a aucun, et le taux passe de 92 % à 100 %.
4. Qu'est-ce qui a changé dans les règles de l'atelier ?

**Solution**

| Critère | Défaut | Correction |
|---|---|---|
| `1.1` | pictogramme sans alternative | `alt="Attention : budget presque atteint"` |
| `3.2` | aide à 2,54:1 | gris `#6B7280`, à 4,83:1 |
| `10.7` | focus invisible | contour de 3 px en `#2563EB`, à 5,17:1 |
| `11.1` | champ sans étiquette | `<label for="comment">Commentaire</label>` |

:::: calcul Taux avant et après
- [3] Avec $n_A$ critères applicables et $n_E$ échecs, le taux vaut $t = (n_A - n_E) / n_A$.
- [2] Avant : $t = (50 - 4) / 50 = 92\ \%$.
- [4] Les corrections n'ajoutent ni image ni champ, et le bleu est déjà dans la charte. Les 46 autres critères restent donc validés, et $n_E = 0$.
- [1] Après :

  $$t = \frac{50 - 0}{50} = 100\ \%$$

::::

4. **Rien.** Ni `RecordIntervention` ni `WorkOrder` n'ont bougé. L'accessibilité se règle dans la page, l'adaptateur primaire.

```python run
from dataclasses import dataclass
from fractions import Fraction
from html.parser import HTMLParser
from typing import Protocol

WEIGHTS = (0.2126, 0.7152, 0.0722)
CHANNEL_MAX, LINEAR_LIMIT, LINEAR_SLOPE = 255, 0.04045, 12.92
GAMMA_OFFSET, GAMMA_SCALE, GAMMA = 0.055, 1.055, 2.4
HEX_BASE, HEX_CHANNEL_STARTS = 16, (1, 3, 5)
FLARE, TEXT_MIN_RATIO, PERCENT = 0.05, 4.5, 100
HALF = Fraction(1, 2)
APPLICABLE_CRITERIA = 50
PAGE_ID = "WO-2026-014"
FORM = ('<form><label for="minutes">Durée (min)</label>'
        '<input id="minutes" type="number">{label}'
        '<input id="comment" type="text"><button>Enregistrer</button>')
BROKEN = '<img src="alerte.svg">' + FORM.format(label="")
FIXED = ('<img src="alerte.svg" alt="Attention : budget presque atteint">'
         + FORM.format(label='<label for="comment">Commentaire</label>'))


# --- Domain: no dependency on html.parser ---

def linear(channel: int) -> float:
    normalised = channel / CHANNEL_MAX
    if normalised <= LINEAR_LIMIT:
        return normalised / LINEAR_SLOPE
    return ((normalised + GAMMA_OFFSET) / GAMMA_SCALE) ** GAMMA


@dataclass(frozen=True)
class Color:  # value object
    code: str

    def channels(self) -> tuple[int, ...]:
        return tuple(int(self.code[start:start + 2], HEX_BASE)
                     for start in HEX_CHANNEL_STARTS)

    def luminance(self) -> float:
        linear_channels = [linear(channel) for channel in self.channels()]
        return sum(weight * value
                   for weight, value in zip(WEIGHTS, linear_channels))

    def contrast_with(self, other: "Color") -> float:
        light, dark = sorted((self.luminance(), other.luminance()),
                             reverse=True)
        return (light + FLARE) / (dark + FLARE)


@dataclass(frozen=True)
class Finding:  # value object
    criterion: str


@dataclass(frozen=True)
class AuditResult:  # value object
    applicable: int
    failed: frozenset[str]

    def rate(self) -> Fraction:
        validated = self.applicable - len(self.failed)
        return Fraction(validated, self.applicable)

    def status(self) -> str:
        if self.rate() == 1:
            return "totalement conforme"
        if self.rate() >= HALF:
            return "partiellement conforme"
        return "non conforme"


@dataclass(frozen=True)
class Page:  # value object
    html: str
    hint: Color
    background: Color


class MarkupInspector(Protocol):  # port, defined by the domain
    def inspect(self, html: str) -> list[Finding]: ...


# --- Infrastructure: adapter of the port ---

class TagCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict]] = []

    def handle_starttag(self, tag, attrs) -> None:
        self.tags.append((tag, dict(attrs)))


class HtmlInspector:  # implements MarkupInspector
    def inspect(self, html: str) -> list[Finding]:
        collector = TagCollector()
        collector.feed(html)
        tags = collector.tags
        labelled_ids = {attrs.get("for") for tag, attrs in tags
                        if tag == "label"}
        findings = [Finding("1.1") for tag, attrs in tags
                    if tag == "img" and "alt" not in attrs]
        findings += [Finding("11.1") for tag, attrs in tags
                     if tag == "input" and attrs.get("id") not in labelled_ids]
        return findings


# --- Application service ---

class AuditPage:
    def __init__(self, inspector: MarkupInspector) -> None:
        self._inspector = inspector

    def __call__(self, page: Page,
                 manual_failures: frozenset[str]) -> AuditResult:
        findings = self._inspector.inspect(page.html)
        if page.hint.contrast_with(page.background) < TEXT_MIN_RATIO:
            findings.append(Finding("3.2"))
        automatic_failures = {finding.criterion for finding in findings}
        failed = frozenset(automatic_failures) | manual_failures
        return AuditResult(APPLICABLE_CRITERIA, failed)


# --- Tests ---

WHITE = Color("#FFFFFF")
BROKEN_PAGE = Page(BROKEN, Color("#9CA3AF"), WHITE)
FIXED_PAGE = Page(FIXED, Color("#6B7280"), WHITE)
audit = AuditPage(HtmlInspector())


def test_broken_page_has_three_automatic_findings() -> None:
    result = audit(BROKEN_PAGE, frozenset())
    assert result.failed == {"1.1", "3.2", "11.1"}


def test_fixed_page_has_no_finding() -> None:
    assert audit(FIXED_PAGE, frozenset()).failed == frozenset()


def test_rate_goes_from_92_to_100_percent() -> None:
    before = audit(BROKEN_PAGE, frozenset({"10.7"}))
    after = audit(FIXED_PAGE, frozenset())
    assert before.rate() == Fraction(92, PERCENT)
    assert after.rate() == 1
    print(f"Page {PAGE_ID} : {before.rate() * PERCENT} % avant "
          f"({before.status()}), {after.rate() * PERCENT} % après "
          f"({after.status()})")


TESTS = [test_broken_page_has_three_automatic_findings,
         test_fixed_page_has_no_finding,
         test_rate_goes_from_92_to_100_percent]
for test in TESTS:
    test()
print(f"{len(TESTS)} tests réussis")
```
**Ce que cela représente.**

- **Données.** 50 critères applicables, 4 échecs, dont 1 invisible pour le programme.
- **Méthode.** Le programme cherche ce qu'il sait compter ; l'auditeur ajoute ses constats ; puis $t = (n_A - n_E) / n_A$.
- **Résultat.** $t = 92\ \%$ avant, $t = 100\ \%$ après.
- **Interprétation.** Sans l'audit à la main, le programme aurait annoncé 94 % et laissé le défaut du focus en place.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que met-on dans le `alt` d'une image de décoration ?
2. Un texte courant a un contraste de 4,47. Est-il conforme ?
3. Comment vérifier qu'une page s'utilise au clavier ?
4. Sur 40 critères applicables, 3 échouent. Quel est le taux ?
5. Un message d'erreur s'affiche en rouge, sans texte particulier.
   - **Question a.** Qui ne le remarque pas ?
   - **Question b.** Que faut-il ajouter ?

**Solution**

1. **Rien : `alt=""`.** À revoir : [Règle 2](#regle-2-donner-une-alternative-a-chaque-image).
2. **Non, car $4{,}47 < 4{,}5$.** À revoir : [Règle 1](#regle-1-mesurer-le-contraste-du-texte).
3. **On la parcourt avec la seule touche Tab, en regardant où est le focus.** À revoir : [Règle 3](#regle-3-tout-faire-au-clavier-avec-un-focus-visible).
4. **92,5 %, car $37 / 40 = 0{,}925$.** À revoir : [Règle 5](#regle-5-calculer-le-taux-de-conformite).
5. **La couleur seule ne suffit pas.** À revoir : [Règle 4](#regle-4-relier-chaque-champ-a-son-intitule).
   - **Réponse a.** Une personne daltonienne, aveugle, ou en plein soleil.
   - **Réponse b.** Une phrase qui dit l'erreur, avec `role="alert"`.

## L'essentiel

- Une page accessible sert à tous : handicap permanent, blessure d'un mois, gants ou soleil.
- La loi l'impose aux services publics et à certaines entreprises.
- Le RGAA 4.1.2 compte 106 critères, en 13 thématiques.
- Le contraste se compare sans arrondi à 4,5 (texte courant) ou à 3 (grand texte, contours) :
  - $\boldsymbol{C = \frac{L_1 + 0{,}05}{L_2 + 0{,}05}}$
- Une image utile a un `alt`, un champ a un `<label for>`, et tout se fait au clavier.
- Le taux ne compte que les critères applicables :
  - $\boldsymbol{t = \frac{n_V}{n_A}}$
- Image mentale : la rampe à côté de l'escalier. Prévue pour un fauteuil roulant, elle sert aussi à la poussette, à la valise et au livreur.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil, règle ou formule | Section |
|---|---|---|
| Savoir si un service est concerné | loi n° 2005-102, article 47 ; directive (UE) 2019/882 | Cadre légal |
| Calculer la clarté d'une couleur | $L = 0{,}2126\,R + 0{,}7152\,G + 0{,}0722\,B$ | Règle 1, exercice 3 |
| Vérifier un contraste | $C \geq 4{,}5$, ou 3 pour un grand texte | Règle 1, exercices 3 et 4 |
| Choisir un texte noir ou blanc | noir si $L > 0{,}179$ | Exercice 6 |
| Rendre une image lisible | `alt` utile, ou `alt=""` si décorative | Règle 2, exercice 1 |
| Rendre la page utilisable au clavier | ordre du HTML, focus visible, pas de `tabindex` positif | Règle 3 |
| Rendre un champ compréhensible | `label for` égal à l'`id` ; refus écrit en texte | Règle 4 |
| Calculer le taux de conformité | $t = n_V / n_A$ | Règle 5, exercice 5 |

# Ressources et liens

## Sources du cours

- [RGAA 4.1.2 : critères et tests (DINUM)](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
- [RGAA : évaluation de la conformité et calcul du taux](https://accessibilite.numerique.gouv.fr/obligations/evaluation-conformite/)
- [RGAA : la déclaration d'accessibilité](https://accessibilite.numerique.gouv.fr/obligations/declaration-accessibilite/)
- [Ce qui change avec le RGAA 5 (DesignGouv, 3 novembre 2026)](https://design.numerique.gouv.fr/articles/2026-11-03-rgaa5/)
- [Loi n° 2005-102 du 11 février 2005, article 47 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000037388867)
- [Décret n° 2019-768 du 24 juillet 2019 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000038956840)
- [Directive (UE) 2019/882, synthèse officielle de l'Union européenne](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=LEGISSUM:4403933)
- [Les `WCAG 2.1`, recommandation du W3C](https://www.w3.org/TR/WCAG21/)
- [Exo7, *Les nombres réels*](https://exo7.emath.fr/cours/ch_reels.pdf) : opérations et inégalités.

## Vidéos et liens

- [Vidéo — DesignGouv : comment naviguer sur le web quand on est non-voyant ?](https://youtu.be/0ani4NkrRe4)
- [Vidéo — Podemia : le contraste](https://youtu.be/gS2nmBzR4BY)
- [Comprendre le critère 1.4.3, contraste minimum (W3C)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum)
- [Comprendre le critère 1.4.11, contraste non textuel (W3C)](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast)
- [Documentation Python : `html.parser`](https://docs.python.org/fr/3/library/html.parser.html)
