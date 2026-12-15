---
id: Timmy-INF-WEB-ARGA-001
titre: "L'accessibilité numérique et le RGAA"
niveau: intermediaire
classe: BAC+2
tags: [but-informatique, web, accessibilite, rgaa, wcag, contraste, ddd]
ordre: 3
resume: Une interface accessible peut être utilisée par tous, y compris avec un handicap ou dans une situation qui gêne, comme des gants ou le soleil de l'atelier. Ce cours présente le cadre légal français et européen, le RGAA 4.1.2 et les WCAG 2.1, puis calcule un rapport de contraste et un taux de conformité. Appliqué à la page du bon de travail WO-2026-014, il conduit à une page totalement conforme.
---

> **Fil rouge (développement web)** · **Référentiel : référentiel général d'amélioration de l'accessibilité (RGAA) 4.1.2, de la direction interministérielle du numérique (DINUM) ; règles pour l'accessibilité des contenus web (WCAG) du consortium du web (W3C), `WCAG 2.1`, niveau double A (AA)** · **Vient de** : [HTML sémantique](html-semantique.md), [CSS et mise en page](css-mise-en-page.md) · **Sert à** : [HTTP (protocole de transfert hypertexte) et API (interface de programmation) REST (transfert d'état de représentation)](http-api-rest.md), [L'architecture hexagonale](../conception-logicielle/architecture-hexagonale.md)

> **Programme officiel** · Programme national du BUT Informatique (arrêté du 8 août 2023, BO n° 32 du 31 août 2023) · compétence « Réaliser », niveau 2 « Partir des exigences et aller jusqu'à une application complète » ; apprentissage critique « AC21.02 : Appliquer des principes d'accessibilité et d'ergonomie » ; ressource R3.01 « Développement web » (semestre 3) ; référentiel du métier : RGAA 4.1.2 et `WCAG 2.1`

# Ce que la méthode représente

## Le problème : une tablette, des gants et le soleil

La page « Bon de travail WO-2026-014 » s'affiche sur une tablette de 800 px de large, posée près de la machine `PRESSE-03`. Le technicien porte des gants, l'atelier est bruyant, et le soleil tombe parfois sur l'écran.

Dans ces conditions, un texte gris clair devient illisible et un petit bouton se rate. Une alerte sonore, elle, ne s'entend pas. Le technicien n'a aucun handicap, et pourtant la page le met en difficulté.

L'**accessibilité numérique** est la qualité d'une interface que chacun peut percevoir, comprendre et utiliser, quels que soient ses capacités, son matériel et la situation. Ce cours dit comment la mesurer avec des critères précis, puis comment l'obtenir sans toucher au domaine de la GMAO (gestion de maintenance assistée par ordinateur).

## Handicap permanent et situation de handicap

Une page web s'adresse à des personnes très différentes. On distingue quatre grandes familles de handicap.

- **Visuel.** Cécité, malvoyance, daltonisme. La personne lit la page avec un **lecteur d'écran** (logiciel qui lit le texte à voix haute) ou l'agrandit fortement.
- **Auditif.** Surdité, malentendance. Toute information sonore doit aussi exister sous forme de texte.
- **Moteur.** Tremblements, paralysie. La personne navigue au clavier seul, ou avec un contacteur (gros bouton unique) qui simule le clavier.
- **Cognitif.** Troubles de l'attention ou de la mémoire, dyslexie. La personne a besoin de textes simples, de libellés clairs et de messages d'erreur explicites.

Ces besoins rejoignent ceux de l'atelier. On parle de **situation de handicap** quand l'environnement crée la gêne. Avec des gants, on pointe aussi mal qu'avec un tremblement. Le soleil, lui, efface le contraste comme une malvoyance.

Une **technologie d'assistance** est un logiciel ou un matériel qui aide une personne handicapée à utiliser l'ordinateur : lecteur d'écran, loupe, clavier adapté. Une page accessible est une page que ces technologies savent lire.

## Le cadre légal : une obligation, pas une option

L'accessibilité numérique est imposée par la loi, en France comme dans l'Union européenne. Trois textes fondent cette obligation ; on les cite toujours sur leur site officiel.

- **Loi.** La [loi n° 2005-102 du 11 février 2005, article 47 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000037388867) est en vigueur depuis le 8 septembre 2023. Elle impose l'accessibilité des services en ligne publics et de certaines entreprises.
- **Décret.** Le [décret n° 2019-768 du 24 juillet 2019 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000038956840) précise ces obligations. Il a été modifié par le décret n° 2026-816 du 24 août 2026.
- **Directive.** La [directive (UE) 2019/882 du 17 avril 2019](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=LEGISSUM:4403933) étend l'accessibilité aux produits et services privés. Elle vise le commerce électronique, les services bancaires aux consommateurs, les livres numériques, et s'applique depuis le 28 juin 2025.

L'article 47 couvre les sites, les intranets, les applications et les logiciels : l'intranet de la GMAO y entre si l'organisme est soumis. Celui-ci publie une **déclaration d'accessibilité** et un **schéma pluriannuel** de mise en accessibilité, d'au plus trois ans. Sa page d'accueil indique clairement si le service est conforme.

La directive exempte les microentreprises qui fournissent des services. Le réflexe à garder : avant de livrer une interface, on vérifie si l'organisme est soumis, et l'on vise la conformité dans tous les cas.

## Le RGAA 4.1.2 et les règles du W3C

Les textes légaux disent qu'il faut être accessible ; deux référentiels disent comment le vérifier.

- **Les règles du W3C.** Les `WCAG 2.1` (*Web Content Accessibility Guidelines*) du W3C, consortium du web, dont la dernière édition date du 6 mai 2025. Chaque critère a un niveau : A, AA ou triple A (AAA).
- **RGAA 4.1.2.** Le référentiel général d'amélioration de l'accessibilité, publié par la DINUM (direction interministérielle du numérique). Il traduit les niveaux A et AA du W3C en **106 critères** vérifiables, rangés en **13 thématiques**.

Un **critère** est une question fermée, à laquelle on répond par un test : « Chaque image porteuse d'information a-t-elle une alternative textuelle ? » (critère `1.1`). Chaque critère se décline en tests précis, qu'un auditeur passe page par page.

Les 13 thématiques sont, dans l'ordre : images, cadres, couleurs, multimédia, tableaux, liens, scripts, éléments obligatoires, structuration de l'information, présentation de l'information, formulaires, navigation, consultation.

## Approfondissement : le RGAA 5, annoncé

La DINUM a présenté le RGAA 5 le 3 novembre 2026. Sa publication est prévue en décembre 2026, son officialisation « par décret courant 2027 ». Il ajoute 40 critères pour suivre les `WCAG 2.2`.

En attendant, le RGAA 4.1.2 reste la référence. Le site de la DINUM précise que ce calendrier ne justifie ni de suspendre ni de reporter les travaux d'accessibilité en cours. Une note de version fera correspondre les critères du RGAA 4 à ceux du RGAA 5.

# Les règles et les outils

## Règle 1 — Mesurer le contraste du texte

Le **contraste** est l'écart de clarté entre la couleur d'un texte et celle de son arrière-plan. On le mesure par un nombre, le **rapport de contraste**, qui va de 1:1 (aucune différence) à 21:1 (noir sur blanc).

Le calcul se fait en trois temps, d'après la définition des `WCAG 2.1`.

1. **Normaliser.** Chaque canal $r$, $g$, $b$ d'une couleur, de 0 à 255, est ramené entre 0 et 1 : $R_s = \dfrac{r}{255}$.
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

Les seuils sont ceux du niveau AA, repris par la thématique Couleurs du RGAA (critères `3.2` et `3.3`) :

- **Texte courant.** $C \geq 4{,}5$, soit 4,5:1 (critère `1.4.3` des WCAG).
- **Grand texte.** $C \geq 3$ pour un texte d'au moins 24 px, ou 18,5 px en gras.
- **Composants d'interface.** $C \geq 3$ pour le contour d'un champ, d'un bouton ou l'indicateur de focus (critère `1.4.11` des WCAG).
- **Pas d'arrondi.** Un rapport calculé de 4,499 n'atteint pas 4,5 : le seuil est strict.

Dans le code, la couleur est un **objet-valeur** ([entités, objets-valeurs, agrégats](../conception-logicielle/entites-objets-valeurs-agregats.md)) `Color` du domaine de l'interface : immuable, comparé par sa valeur, sans dépendance au navigateur. L'exemple travaillé l'écrit en entier, avec la linéarisation.

## Règle 2 — Donner une alternative à chaque image

Un lecteur d'écran ne voit pas une image : il lit son **alternative textuelle**, l'attribut `alt` de la balise `img`. Le RGAA distingue deux cas (critères `1.1` et `1.2`).

- **Image porteuse d'information.** Elle dit quelque chose que le texte ne dit pas : l'alternative le dit. Le pictogramme d'alerte du budget reçoit `alt="Attention : budget presque atteint"`.
- **Image de décoration.** Elle n'apporte rien : on écrit `alt=""`, et le lecteur d'écran l'ignore.
- **Attribut absent.** Sans `alt`, le lecteur d'écran lit souvent le nom du fichier, `alerte.svg` : l'information est perdue.

```html
<img src="alerte.svg" alt="Attention : budget presque atteint">
<img src="filet.svg" alt="">
```

## Règle 3 — Tout faire au clavier, avec un focus visible

Une personne qui ne peut pas utiliser la souris passe par le clavier. Le technicien aussi, quand l'écran tactile ne réagit pas à travers ses gants. Le **focus** désigne l'élément qui reçoit les frappes du clavier : la touche Tab le déplace vers l'élément suivant, Maj+Tab vers le précédent.

- **Tout est atteignable.** Chaque lien, champ et bouton se rejoint et s'active au clavier (critère `2.1.1` des WCAG, niveau A).
- **Le focus se voit.** L'élément qui a le focus est entouré d'un contour visible (critère `10.7` du RGAA, `2.4.7` des WCAG). On ne supprime jamais ce contour par `outline: none`.
- **L'ordre est cohérent.** Le focus suit l'ordre de lecture (critère `12.8` du RGAA). Il suit l'ordre du code HTML : c'est pourquoi le [HTML sémantique](html-semantique.md) range les éléments dans l'ordre de lecture.
- **Des cibles larges.** Les WCAG recommandent des cibles d'au moins 44 × 44 px (critère `2.5.5`, niveau AAA) : avec des gants, c'est un minimum.

L'attribut `tabindex` avec une valeur positive fait passer un élément avant tous les autres. Dans le formulaire suivant, le bouton reçoit le focus avant les deux champs : l'ordre n'est plus cohérent.

```html
<input id="minutes" type="number">
<input id="comment" type="text">
<button tabindex="1">Enregistrer</button>
```

Donc, pas de `tabindex` positif. L'ordre du code HTML suffit, s'il suit l'ordre de lecture.

## Règle 4 — Relier chaque champ à son intitulé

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

## Règle 5 — Calculer le taux de conformité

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

**Étape 1 — Normaliser.** Les canaux de `#1F2937` valent 31, 41 et 55. On divise chacun par 255.

**Étape 2 — Linéariser.** Chaque valeur normalisée dépasse $0{,}04045$ : on applique la puissance.

**Étape 3 — Pondérer.** On applique la moyenne pondérée de la règle 1.

:::: calcul Luminance de #1F2937
- [3] Normalisation du rouge : $R_s = \dfrac{31}{255} \approx 0{,}1216$.
- [4] De même pour le vert et le bleu : $G_s = \dfrac{41}{255} \approx 0{,}1608$ et $B_s = \dfrac{55}{255} \approx 0{,}2157$.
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

**Étape 4 — Comparer au blanc.** Le blanc a ses trois canaux à 255, donc $R = G = B = 1$ et $L_1 = 1$. Le texte est la couleur foncée, $L_2 \approx 0{,}0215$.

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
- **Méthode.** Luminances puis rapport : $C = \dfrac{1{,}05}{0{,}07153} \approx 14{,}68$.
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

> **Piège classique** : arrondir le rapport de contraste avant de le comparer au seuil. Un gris à 4,46:1 « fait 4,5 » quand on arrondit au dixième.
>
> Le seuil des WCAG est strict : 4,46 est inférieur à 4,5, et le critère `3.2` n'est pas validé.
>
> Moyen de détection : comparer la valeur calculée non arrondie, `ratio >= 4.5`, et n'arrondir que pour l'affichage.

> **Piège n°2** : supprimer le contour du focus parce qu'il « fait moche », avec `outline: none`. La page reste belle à la souris, mais un utilisateur du clavier ne sait plus où il est.
>
> Moyen de détection : parcourir toute la page avec la seule touche Tab ; à chaque pression, on doit voir quel élément a le focus. Aucun outil automatique ne le garantit : ce test se fait à la main.

> **Piège n°3** : croire qu'un outil automatique suffit. Un analyseur trouve une image sans `alt` ou un champ sans étiquette, mais pas une alternative fausse comme `alt="image"`, ni un ordre de lecture absurde.
>
> Moyen de détection : compléter chaque contrôle automatique par l'audit manuel des critères restants, page par page (exercice 3).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le gris de la charte

Sous le champ « Durée (min) », une aide indique « Budget restant : 120 min ». Elle est écrite en gris `#9CA3AF` sur fond blanc, en 14 px, sans gras.

1. Calculez la luminance relative de `#9CA3AF`, dont les canaux valent 156, 163 et 175.
2. Calculez le rapport de contraste avec le blanc, et concluez pour le critère `3.2`.
3. Le gris `#6B7280` a une luminance $L \approx 0{,}1672$. Convient-il ?

**Solution.**

La luminance vaut $L \approx 0{,}3636$ et le rapport $C \approx 2{,}54$. Or $2{,}54 < 4{,}5$ : l'aide n'est pas conforme. Elle échouerait même en grand texte, car $2{,}54 < 3$.

Le gris `#6B7280` donne $C = \dfrac{1{,}05}{0{,}2172} \approx 4{,}83 \geq 4{,}5$ : il convient et garde l'aspect discret voulu.

::: demonstration

**Données.** Gris $(r\,;\,g\,;\,b) = (156\,;\,163\,;\,175)$ ; fond blanc, $L_1 = 1$ ; texte de 14 px, seuil 4,5:1.

**On cherche.** La luminance $L_2$ du gris, puis le rapport $C$.

**Raisonnement.** Démonstration directe : on applique les trois temps de la règle 1, puis on compare au seuil.

**Étape 1, les relations.** D'après la règle 1, le rapport s'écrit :

$$C = \frac{L_1 + 0{,}05}{L_2 + 0{,}05}$$

**Étape 2, la luminance du gris.** On détaille chaque canal.

:::: calcul Luminance de #9CA3AF
- [3] Normalisation : $R_s = \dfrac{156}{255} \approx 0{,}6118$, $G_s = \dfrac{163}{255} \approx 0{,}6392$, $B_s = \dfrac{175}{255} \approx 0{,}6863$.
- [4] Les trois valeurs dépassent $0{,}04045$ : on applique la formule à puissance, pas la division par $12{,}92$.
- [4] Canal rouge : $\dfrac{0{,}6118 + 0{,}055}{1{,}055} \approx 0{,}6320$, puis $0{,}6320^{2{,}4} \approx 0{,}3325$.
- [3] De même : $G \approx 0{,}3663$ et $B \approx 0{,}4287$.
- [4] Termes pondérés : $0{,}2126 \times 0{,}3325 \approx 0{,}0707$ ; $0{,}7152 \times 0{,}3663 \approx 0{,}2619$ ; $0{,}0722 \times 0{,}4287 \approx 0{,}0310$.
- [2] On additionne les trois termes :

  $$L_2 \approx 0{,}0707 + 0{,}2619 + 0{,}0310 \approx 0{,}3636$$

- [1] Résultat : $L_2 \approx 0{,}3636$.

::::

**Étape 3, le rapport.** On remplace dans la relation de l'étape 1.

:::: calcul Rapport de contraste de #9CA3AF sur blanc
- [4] Le blanc est la couleur claire, $L_1 = 1$ ; le gris est la couleur foncée, $L_2 \approx 0{,}3636$.
- [3] Numérateur : $1 + 0{,}05 = 1{,}05$ ; dénominateur : $0{,}3636 + 0{,}05 = 0{,}4136$.
- [2] Quotient :

  $$C = \frac{1{,}05}{0{,}4136} \approx 2{,}54$$

- [4] Comparaison aux deux seuils : $2{,}54 < 3$ et $3 < 4{,}5$, donc $2{,}54 < 4{,}5$.
- [1] Résultat :

  $$C \approx 2{,}54$$

::::

**Étape 4, le gris de remplacement.** L'énoncé donne $L \approx 0{,}1672$ pour `#6B7280`.

:::: calcul Rapport de contraste de #6B7280 sur blanc
- [4] Le gris reste la couleur foncée, car $0{,}1672 < 1$.
- [3] Dénominateur : $0{,}1672 + 0{,}05 = 0{,}2172$.
- [2] Quotient :

  $$C = \frac{1{,}05}{0{,}2172} \approx 4{,}83$$

- [4] Comparaison au seuil du texte courant : $4{,}83 \geq 4{,}5$.
- [1] Résultat :

  $$C \approx 4{,}83$$

::::

**Conclusion.** Le gris `#9CA3AF` donne $C \approx 2{,}54 < 4{,}5$ : le critère `3.2` n'est pas validé ; on le remplace par `#6B7280`, à $4{,}83:1$.

:::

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

## Exercice 2 — Le taux de conformité de l'échantillon

L'auditeur a retenu trois pages : l'accueil, la page « Bon de travail WO-2026-014 » et la page « Accessibilité ». Sur les 106 critères, 56 ne s'appliquent à aucune page : il en reste 50 applicables.

Quatre critères échouent, et seulement sur la page du bon de travail : `1.1` (pictogramme sans alternative), `3.2` (aide en gris), `10.7` (focus supprimé) et `11.1` (champ « Commentaire » sans étiquette). Les autres critères applicables sont respectés partout.

Par page, l'auditeur a compté 30 critères applicables à l'accueil, 48 au bon de travail et 25 à la page « Accessibilité ».

1. Calculez le taux de conformité global et donnez l'état de conformité.
2. Calculez le taux moyen et comparez-le au taux global.

**Solution.**

Le taux global vaut $\dfrac{46}{50} = 92$ % : la GMAO est partiellement conforme. Le taux moyen vaut environ 97,2 %. Il est plus élevé, car les quatre échecs ne pèsent que sur une page sur trois.

::: demonstration

**Données.** 106 critères, dont $n_A = 50$ applicables ; 4 critères invalidés sur la seule page du bon de travail ; critères applicables par page : 30, 48 et 25.

**On cherche.** Le taux global $t$, l'état de conformité, puis le taux moyen $\bar{t}$.

**Raisonnement.** Raisonnement par disjonction de cas : chaque critère est soit non applicable, soit validé sur tout l'échantillon, soit invalidé sur au moins une page ; ces trois cas couvrent toutes les possibilités.

**Étape 1, la relation.** D'après la règle 5, le taux global s'écrit :

$$t = \frac{n_V}{n_A}$$

**Étape 2, les trois cas.** On classe les 106 critères.

:::: calcul Taux global et état de conformité
- [3] Cas non applicable : $106 - 50 = 56$ critères, exclus du calcul.
- [3] Cas invalidé : 4 critères ; un seul échec, sur une seule page, suffit à les invalider.
- [3] Cas validé : $n_V = 50 - 4 = 46$ critères.
- [4] On vérifie que rien n'est oublié : $56 + 4 + 46 = 106$.
- [2] Taux global : $t = \dfrac{46}{50} = 0{,}92$.
- [4] Or $50\ \% \leq 92\ \% < 100\ \%$ : l'état est « partiellement conforme ».
- [1] Résultat :

  $$t = 92\ \%$$

::::

**Étape 3, le taux moyen.** On calcule le taux de chaque page, puis leur moyenne.

:::: calcul Taux moyen des trois pages
- [3] Accueil : $\dfrac{30}{30} = 100$ % ; page « Accessibilité » : $\dfrac{25}{25} = 100$ %.
- [3] Bon de travail : $48 - 4 = 44$ critères validés, donc $\dfrac{44}{48} \approx 91{,}67$ %.
- [4] Le taux moyen est la moyenne arithmétique des trois taux, en pourcentage.
- [2] Moyenne : $\bar{t} = \dfrac{100 + 100 + 91{,}67}{3} = \dfrac{291{,}67}{3} \approx 97{,}2$.
- [1] Résultat : $\bar{t} \approx 97{,}2$ %, supérieur à $t = 92$ %.

::::

**Conclusion.** Le taux global vaut 92 %, la GMAO est partiellement conforme ; le taux moyen, environ 97,2 %, flatte le résultat, car il dilue les échecs d'une seule page.

:::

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

## Exercice 3 — Rendre la page du bon de travail conforme (exercice pivot : audit RGAA)

On automatise l'audit de la page « Bon de travail WO-2026-014 » en DDD (conception pilotée par le domaine). Le domaine contient `Color`, `Finding` (constat) et `AuditResult`, qui donne le taux et l'état. Un **port** (interface définie par le domaine, réalisée par l'infrastructure) `MarkupInspector` analyse le HTML, et son adaptateur s'appuie sur `html.parser`. Le service d'application `AuditPage` assemble le tout.

La version actuelle de la page a un pictogramme sans `alt`, un champ `comment` sans étiquette et une aide en `#9CA3AF`. Son CSS supprime aussi le contour du focus, ce que seul l'audit manuel détecte.

1. Écrivez trois tests : la page actuelle a trois constats automatiques ; la page corrigée n'en a aucun ; le taux passe de 92 % à 100 %.
2. Démontrez que la page corrigée est totalement conforme sur ses 50 critères applicables.

**Solution.**

La page actuelle donne trois constats automatiques, sur les critères `1.1`, `11.1` et `3.2`, plus le critère `10.7` vu à la main : $\dfrac{46}{50} = 92$ %. On ajoute l'alternative, l'étiquette, le gris `#6B7280` et le contour du focus.

La page corrigée n'a plus aucun constat : $\dfrac{50}{50} = 100$ %, elle est totalement conforme. Ni `RecordIntervention` ni `WorkOrder` n'ont changé.

::: demonstration

**Données.** $n_A = 50$ critères applicables ; 4 critères invalidés avant correction (`1.1`, `3.2`, `10.7`, `11.1`) ; gris corrigé à $C \approx 4{,}83$.

**On cherche.** Le taux $t$ de la page corrigée et son état de conformité.

**Raisonnement.** Démonstration directe : on montre que chaque critère invalidé est corrigé, sans en invalider un autre, puis on calcule le taux.

**Étape 1, la relation.** D'après la règle 5 :

$$t = \frac{n_V}{n_A}$$

**Étape 2, les quatre corrections.** On reprend chaque critère invalidé.

:::: calcul Critères corrigés et taux
- [3] Critère `1.1` : le pictogramme reçoit `alt="Attention : budget presque atteint"` ; l'analyseur ne trouve plus d'image sans `alt`.
- [3] Critère `11.1` : `label for="comment"` relie l'étiquette au champ ; chaque `id` de champ a son `label`.
- [3] Critère `3.2` : avec `#6B7280`, $C \approx 4{,}83 \geq 4{,}5$, d'après l'exercice 1.
- [3] Critère `10.7` : le CSS rétablit un contour de focus de $3$ px en `#2563EB`, dont le contraste avec le blanc vaut $C \approx 5{,}17 \geq 3$ (seuil des composants d'interface) ; on le vérifie au clavier.
- [4] Les corrections ne touchent que ces quatre éléments, sans ajouter d'image ni de champ ; le bleu `#2563EB` est déjà celui de la charte : les 46 critères déjà validés le restent.
- [2] Nombre de critères validés : $n_V = 46 + 4 = 50$.
- [4] Taux : $t = \dfrac{50}{50} = 1$, et $1 = 100$ %.
- [1] Résultat :

  $$t = 100\ \%$$

::::

**Conclusion.** La page corrigée valide ses 50 critères applicables, donc $t = 100$ % : elle est totalement conforme, contre 92 % avant correction.

:::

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

# Ce qu'il faut retenir

- L'accessibilité numérique rend une interface utilisable par tous, handicap permanent ou situation de handicap (gants, soleil, bruit).

- Elle est obligatoire : loi n° 2005-102 (article 47), décret n° 2019-768, directive (UE) 2019/882 applicable depuis le 28 juin 2025.

- Le RGAA 4.1.2 vérifie les niveaux A et AA des `WCAG 2.1` avec 106 critères, en 13 thématiques. Le RGAA 5 est attendu ; le 4.1.2 reste la référence.

- Le contraste se calcule à partir des luminances relatives, et se compare sans arrondi à 4,5:1 (texte courant) ou 3:1 (grand texte, composants).

  - $\boldsymbol{C = \dfrac{L_1 + 0{,}05}{L_2 + 0{,}05}}$

- Chaque image porteuse d'information a un `alt`, chaque champ un `label for`, et toute la page se parcourt au clavier avec un focus visible.

- Le taux de conformité exclut les critères non applicables ; un seul échec sur une page invalide le critère.

  - $\boldsymbol{t = \dfrac{n_V}{n_A}}$

- L'accessibilité se règle dans l'adaptateur primaire : le domaine de la GMAO ne change pas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir si un service doit être accessible | loi n° 2005-102, article 47 ; directive (UE) 2019/882 | Cadre légal |
| Calculer la clarté d'une couleur | linéariser chaque canal, puis $L = 0{,}2126\,R + 0{,}7152\,G + 0{,}0722\,B$ | Règle 1 |
| Vérifier un contraste | $C = \frac{L_1 + 0{,}05}{L_2 + 0{,}05} \geq 4{,}5$ (ou 3), sans arrondi | Règle 1, exercice 1 |
| Rendre une image lisible | `alt` qui dit l'information, ou `alt=""` si décorative | Règle 2 |
| Rendre la page utilisable au clavier | ordre du HTML, pas de `tabindex` positif, focus visible | Règle 3 |
| Rendre un champ compréhensible | `label for` égal à l'`id` du champ ; refus écrit en texte | Règle 4 |
| Calculer le taux de conformité | $t = \frac{n_V}{n_A}$, état : 100 %, au moins 50 %, moins de 50 % | Règle 5, exercice 2 |
| Automatiser une partie de l'audit | port `MarkupInspector`, adaptateur `html.parser`, service `AuditPage` | Exercice 3 |

# Ressources et liens

- [RGAA 4.1.2 : critères et tests (DINUM)](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/)
- [RGAA : évaluation de la conformité et calcul du taux](https://accessibilite.numerique.gouv.fr/obligations/evaluation-conformite/)
- [RGAA : la déclaration d'accessibilité](https://accessibilite.numerique.gouv.fr/obligations/declaration-accessibilite/)
- [Ce qui change avec le RGAA 5 (DesignGouv, 3 novembre 2026)](https://design.numerique.gouv.fr/articles/2026-11-03-rgaa5/)
- [Loi n° 2005-102 du 11 février 2005, article 47 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000037388867)
- [Décret n° 2019-768 du 24 juillet 2019 (Légifrance)](https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000038956840)
- [Directive (UE) 2019/882, synthèse officielle de l'Union européenne](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=LEGISSUM:4403933)
- [Les `WCAG 2.1`, recommandation du W3C](https://www.w3.org/TR/WCAG21/)
- [Comprendre le critère 1.4.3, contraste minimum (W3C)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum)
- [Comprendre le critère 1.4.11, contraste non textuel (W3C)](https://www.w3.org/WAI/WCAG21/Understanding/non-text-contrast)
- [Documentation Python : `html.parser`](https://docs.python.org/fr/3/library/html.parser.html)
- [Documentation Python : `dataclasses`, instances figées](https://docs.python.org/fr/3/library/dataclasses.html)
- [Martin Fowler, *Value Object*](https://martinfowler.com/bliki/ValueObject.html)
- [Alistair Cockburn, *Hexagonal Architecture* (2005)](https://alistair.cockburn.us/hexagonal-architecture/)
- [Eric Evans, *DDD Reference* (Domain Language)](https://www.domainlanguage.com/ddd/reference/)
- [Vaughn Vernon, *Implementing Domain-Driven Design* (Addison-Wesley, 2013)](https://www.informit.com/store/implementing-domain-driven-design-9780321834577)
