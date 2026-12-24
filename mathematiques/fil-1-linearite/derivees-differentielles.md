---
id: Timmy-MAT-LIN-DDIF-001
titre: Dérivées et différentielles (F111)
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F111, différentielle, développement limité, fonctions réciproques, hyperboliques, incertitude]
metiers: [Qualité, Méthodes, Conception mécanique et calcul]
ordre: 8
resume: Près d'un point, toute courbe ressemble à sa tangente. La différentielle dy = f′(x) dx en tire la propagation des incertitudes ; le développement limité ajoute la courbure. Avec la dérivée des composées, arcsin, arctan, cosh et sinh, c'est la fiche F111.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F111 (S1)** · **Vient de** : [dérivation](derivation-vitesse.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [formule de Taylor](formule-taylor.md), [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [équations différentielles](equations-differentielles.md), [statistiques descriptives](../fil-4-statistiques/statistiques-descriptives.md) (fil 4, incertitudes)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (fonctions, dérivées) ; repère : fiche F111 (dérivées et différentielles : dérivée d'une composée, fonctions réciproques arcsin, arccos, arctan, fonctions hyperboliques, différentielle, développements limités, calcul d'incertitudes) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitre « Fonctions d'une variable réelle : limites et continuité, dérivabilité, convexité » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- estimer une valeur sans calculatrice avec la tangente (exercice 1) ;
- dériver une fonction composée, réciproque ou hyperbolique (exercices 2, 4 et 5) ;
- propager une incertitude de mesure (exemple travaillé, exercices 5, 6 et 7) ;
- chiffrer l'erreur d'une approximation (exercices 3 et 4).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Zoomer sur une courbe : elle devient droite

La Terre est ronde, et pourtant votre rue paraît plate. Vous n'en voyez qu'un tout petit morceau, et sur ce morceau la courbure ne se remarque pas. Une courbe dessinée sur une feuille se comporte de la même façon quand on la regarde de près.
<!-- zone-niveau linearisation-tangente : Première → BAC+1 -->
::: niveau Première
Zoomons sur le point $A(a \,; f(a))$ de la courbe d'une fonction $f$ dérivable en $a$. À chaque zoom, la courbe paraît plus droite ; au bout de quelques zooms, elle se confond avec la **tangente** en $A$, la droite de coefficient directeur $f'(a)$ :

$$y = f(a) + f'(a)\,(x - a)$$

Près de $a$, on remplace $f$ par cette fonction affine : c'est l'**approximation affine** de $f$ en $a$.
:::

::: niveau Terminale
Zoomons sur le point d'abscisse $a$ de la courbe d'une fonction $f$ dérivable : elle paraît de moins en moins courbée et finit par se confondre avec sa **tangente** $y = f(a) + f'(a)\,(x - a)$. Avec $x = a + h$ et $h$ proche de 0 :

$$f(a + h) \approx f(a) + f'(a)\,h$$

Près d'un point, une fonction dérivable se comporte comme une fonction affine : on la **linéarise**.
:::

::: niveau BAC+1
Prenez n'importe quelle courbe lisse et zoomez sur un de ses points, comme avec une loupe de plus en plus forte. À chaque grossissement, la courbe paraît moins courbée ; au bout de quelques zooms, on ne la distingue plus de sa **tangente**.

C'est l'idée centrale de la fiche F111 : **près d'un point, toute fonction dérivable se comporte comme une fonction affine**. On dit qu'on la **linéarise**.
:::

Les instruments de mesure s'en servent. Un capteur de déplacement donne un signal proportionnel au déplacement, parce que sa loi physique est presque droite sur une petite plage.

::: facile
On regarde une courbe avec une loupe.
On zoome de plus en plus sur 1 point.
La courbe ressemble de plus en plus à une droite.
Cette droite est la **tangente**.
Près du point, on remplace la courbe par la tangente.
:::

## La différentielle : petite cause, petit effet

<!-- zone-niveau differentielle-incertitude : Première → BAC+1 -->
::: niveau Première
Un rayon est mesuré à $R = 25{,}0$ mm, à $0{,}1$ mm près. De combien cette erreur fausse-t-elle l'aire $A(R) = \pi R^2$ ? Avec l'approximation affine, $A'(R) = 2\pi R$ et $h = 0{,}1$ :

$$A(25{,}1) - A(25) \approx A'(25) \times 0{,}1 = 5\pi \approx 15{,}7 \text{ mm}^2$$

Le calcul exact donne environ 15,74 mm². **Plus le nombre dérivé est grand, plus l'erreur est amplifiée.** En BAC+1, le produit $f'(x)\,\mathrm{d}x$ s'appelle la **différentielle**.
:::

::: niveau Terminale
Si $x$ est connu à $\mathrm{d}x$ près, l'erreur sur $y = f(x)$ se lit sur la tangente : une avance de $\mathrm{d}x$ la fait monter de

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

C'est la **différentielle** (programme du supérieur). Elle diffère un peu de la variation réelle $\Delta y$ : pour l'aire $A = \pi R^2$, avec $R = 25$ mm et $\mathrm{d}R = 0{,}1$ mm, $\mathrm{d}A \approx 15{,}71$ mm² et $\Delta A \approx 15{,}74$ mm². **Plus la pente est forte, plus l'incertitude est amplifiée.**
:::

::: niveau BAC+1
Si une grandeur $x$ est connue à $\mathrm{d}x$ près (l'incertitude du micromètre), de combien est faussée une grandeur calculée $y = f(x)$ ? Sur la tangente, une avance de $\mathrm{d}x$ fait monter de

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

C'est la **différentielle**. Elle n'est pas exactement la variation réelle $\Delta y$ de la courbe, mais l'écart est minuscule quand $\mathrm{d}x$ est petit, ce qui est toujours le cas d'une incertitude de mesure. **Plus la pente est forte, plus l'incertitude est amplifiée.**

:::

::: facile
On mesure une longueur $x$ avec une petite erreur $\mathrm{d}x$.
On calcule une autre grandeur $y$ avec cette mesure.
L'erreur sur $y$ vaut environ $f'(x)\,\mathrm{d}x$.
Cette petite erreur s'appelle la **différentielle**.
Si la pente est forte, l'erreur grandit beaucoup.
:::

## Aller plus loin que la tangente : le développement limité

<!-- zone-niveau developpement-limite : Première → BAC+1 -->
::: niveau Première
Parfois, une approximation affine ne suffit pas. Pour un réel $x$ proche de 0 (en radians), le cosinus de $x$ est proche de 1, mais remplacer $\cos x$ par 1 (une fonction affine, ici constante) reste grossier. Une expression du second degré fait beaucoup mieux :

$$\cos x \approx 1 - \frac{x^2}{2}$$

En $x = 0{,}5$, la calculatrice donne $\cos 0{,}5 \approx 0{,}8776$, contre $0{,}875$ pour $1 - \frac{x^2}{2}$ et $1$ pour l'approximation grossière : l'écart passe d'environ $0{,}12$ à environ $0{,}003$. En BAC+1, ce polynôme s'appelle un **développement limité**.
:::

::: niveau Terminale
Quand la tangente ne suffit plus, on tient compte de la **convexité**. Près de 0, la fonction cosinus est concave : sa courbe passe sous sa tangente $y = 1$. Cette parabole, concave elle aussi, épouse la **courbure** :

$$y = 1 - \frac{x^2}{2}$$

En $x = 0{,}5$, elle vaut $0{,}875$, pour $\cos 0{,}5 \approx 0{,}8776$. Remplacer une fonction par un polynôme près d'un point, c'est le **développement limité** (programme du supérieur).
:::

::: niveau BAC+1
La tangente ne suffit pas toujours : l'angle est trop grand, ou la précision demandée trop fine. On ajoute alors un terme qui suit la **courbure**. Une parabole remplace la droite et colle mieux à la courbe. C'est le **développement limité** : une fonction compliquée remplacée, près d'un point, par un polynôme simple.
:::

::: facile
Parfois, la tangente est trop simple.
On utilise alors une parabole.
La parabole suit aussi la **courbure** de la courbe.
On remplace une fonction difficile par une fonction simple.
C'est le **développement limité**.
:::

## De nouvelles fonctions à dériver

Ce cours en ajoute trois sortes :

- les fonctions **composées**, une fonction dans une autre, comme $\sin(3x)$ ;
- les fonctions **réciproques** $\arcsin$ et $\arctan$, qui retrouvent un angle à partir d'un sinus ou d'une pente ;
- les fonctions **hyperboliques** $\cosh$ et $\sinh$, qui décrivent la forme d'un câble suspendu.

```mermaid
flowchart TB
    C["Courbe f<br/>près de a"] --> T["Tangente :<br/>f(a) + f′(a) h"]
    T --> D["Différentielle :<br/>dy = f′(x) dx"]
    D --> I["Propagation<br/>des incertitudes"]
    T --> P["+ courbure :<br/>développement limité"]
    P --> A["Approximations :<br/>sin h ≈ h, √(1+h) ≈ 1 + h/2"]
```

> **À retenir** : près d'un point, une courbe se confond avec sa tangente. La différentielle $\mathrm{d}y = f'(x)\,\mathrm{d}x$ dit combien une petite erreur sur $x$ se répercute sur $y$ : **la dérivée est le coefficient d'amplification de l'incertitude**.

::: facile
Ce cours dérive aussi de nouvelles fonctions.
Une **fonction composée** est une fonction dans une autre fonction.
Les fonctions $\arcsin$ et $\arctan$ retrouvent un angle.
Les fonctions $\cosh$ et $\sinh$ décrivent un câble qui pend.
:::

# Les formules

## Dérivée d'une fonction composée

Une fonction composée enchaîne deux fonctions : on calcule $u(x)$, puis $f$ de ce résultat. Sa dérivée est :

$$\big(f(u(x))\big)' = u'(x) \times f'\big(u(x)\big)$$

- $u$ : la fonction intérieure, calculée en premier ;
- $f$ : la fonction extérieure ;
- $f'\big(u(x)\big)$ : la dérivée de l'extérieur, **prise en** $u(x)$.

On dérive « l'extérieur » en gardant l'intérieur, puis on multiplie par la dérivée de l'intérieur. Par exemple :

$$\left(e^{-3t}\right)' = -3\,e^{-3t} \qquad \big(\sin(\omega t)\big)' = \omega \cos(\omega t)$$

Avec une racine, où l'intérieur est $1 + x^2$ :

$$\left(\sqrt{1 + x^2}\right)' = \frac{2x}{2\sqrt{1 + x^2}} = \frac{x}{\sqrt{1 + x^2}}$$

::: demonstration La dérivée d'une fonction composée

**Données.** $u$ est dérivable en $x$, et $f$ est dérivable en $u(x)$. On suppose $u(x + h) \neq u(x)$ pour $h$ petit et non nul.

**On cherche.** La limite du taux de variation de $x \mapsto f(u(x))$ quand $h$ tend vers 0.

**Raisonnement.** Démonstration directe : on multiplie et on divise par la variation de $u$.

:::: calcul Du taux de variation à la dérivée
- [3] On pose $k = u(x + h) - u(x)$, qui n'est pas nul. On fait apparaître deux taux :

  $$\frac{f(u(x+h)) - f(u(x))}{h} = \frac{f(u(x) + k) - f(u(x))}{k} \times \frac{k}{h}$$

- [4] Quand $h$ tend vers 0, le second facteur tend vers $u'(x)$. Comme $u$ est continue, $k$ tend aussi vers 0, donc le premier facteur tend vers $f'(u(x))$.
- [1] Le produit tend vers le produit des limites :

  $$\big(f(u(x))\big)' = u'(x) \times f'\big(u(x)\big)$$

::::

**Conclusion.** La dérivée d'une composée est la dérivée de l'intérieur, multipliée par celle de l'extérieur prise en $u(x)$. Le cas où $u(x + h) = u(x)$ aussi près de $x$ qu'on veut est admis : la formule reste vraie.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7, proposition 4](https://exo7.emath.fr/cours/ch_derivee.pdf)

:::

## La différentielle et l'incertitude

La différentielle est la montée de la tangente pour une avance $\mathrm{d}x$ :

$$\mathrm{d}y = f'(x)\,\mathrm{d}x$$

- $\mathrm{d}x$ : la petite variation, ou l'incertitude, sur $x$ ;
- $\mathrm{d}y$ : son effet sur $y = f(x)$, lu sur la tangente.

Pour une puissance $y = k\,x^n$, on obtient l'incertitude **relative** :

$$\frac{\mathrm{d}y}{y} = n\,\frac{\mathrm{d}x}{x}$$

Par exemple, un côté de carré connu à 1 % près donne une aire connue à 2 % près. Un cube triple l'incertitude relative.

::: demonstration L'incertitude relative d'une puissance

**Données.** $y = k\,x^n$, avec $k \neq 0$ et $x > 0$.

**On cherche.** Le lien entre $\dfrac{\mathrm{d}y}{y}$ et $\dfrac{\mathrm{d}x}{x}$.

**Raisonnement.** Démonstration directe : on écrit la différentielle, puis on divise par $y$.

:::: calcul De la différentielle au rapport
- [3] La dérivée de $k\,x^n$ est $k\,n\,x^{n-1}$ :

  $$\mathrm{d}y = k\,n\,x^{n-1}\,\mathrm{d}x$$

- [4] On divise par $y = k\,x^n$, qui n'est pas nul :

  $$\frac{\mathrm{d}y}{y} = \frac{k\,n\,x^{n-1}\,\mathrm{d}x}{k\,x^n}$$

- [1] On simplifie par $k$ et par $x^{n-1}$ :

  $$\frac{\mathrm{d}y}{y} = n\,\frac{\mathrm{d}x}{x}$$

::::

**Conclusion.** L'exposant multiplie l'incertitude relative, un rapport sans unité.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7, parties « Tangente » et « Dérivée de fonctions usuelles »](https://exo7.emath.fr/cours/ch_derivee.pdf)

:::

**Ce que cela représente.**

- **Données.** Premier dessin : on avance de $\mathrm{d}x$ sur la courbe ; deuxième dessin : un disque d'aire $A = \pi R^2$.
- **Méthode.** La tangente monte de $\mathrm{d}y = f'(x)\,\mathrm{d}x$, la courbe de $\Delta y$ ; pour le disque, $A'(R) = 2\pi R$.
- **Résultat.** $\Delta y \approx \mathrm{d}y$, et pour le disque $\mathrm{d}A = 2\pi R\,\mathrm{d}R$.
- **Interprétation.** L'écart entre $\Delta y$ et $\mathrm{d}y$ (la petite flèche violette) disparaît beaucoup plus vite que $\mathrm{d}x$. $\mathrm{d}A$ est l'aire d'un **anneau** d'épaisseur $\mathrm{d}R$, déroulé en une bande de longueur $2\pi R$.

![Sur une courbe, à partir du point (x ; f(x)), une avance dx fait monter la tangente de dy = f′(x) dx et la courbe de Δy ; l'écart entre les deux est très petit devant dx](img/diff-dy.svg)

![Un disque de rayon R entouré d'un anneau d'épaisseur dR ; l'anneau déroulé est une bande de longueur 2πR et de largeur dR, d'aire dA = 2πR dR](img/diff-anneau.svg)

## Le développement limité

Au voisinage de $a$, l'ordre 1 donne la tangente :

$$f(a + h) \approx f(a) + f'(a)\,h$$

L'ordre 2 ajoute la courbure, avec la dérivée seconde $f''$ :

$$f(a + h) \approx f(a) + f'(a)\,h + \frac{f''(a)}{2}\,h^2$$

- $a$ : le point où l'on connaît la fonction ;
- $h$ : l'écart à ce point, petit.

L'erreur se borne : si $\lvert f''' \rvert \le M$ entre $a$ et $a + h$, l'ordre 2 se trompe d'au plus $M\,\dfrac{\lvert h \rvert^3}{6}$.

Voici les développements à connaître, au voisinage de 0 :

$$e^h \approx 1 + h + \frac{h^2}{2} \qquad \sin h \approx h - \frac{h^3}{6} \qquad \cos h \approx 1 - \frac{h^2}{2}$$

Deux autres servent souvent :

$$\sqrt{1 + h} \approx 1 + \frac{h}{2} - \frac{h^2}{8} \qquad \ln(1 + h) \approx h - \frac{h^2}{2}$$

::: demonstration Le développement à l'ordre 2 et son erreur

**Données.** $f$ est dérivable trois fois, $f'''$ est continue, et $\lvert f''' \rvert \le M$ entre $a$ et $a + h$. On prend $h > 0$ ; le cas $h < 0$ se traite de la même façon.

**On cherche.** Un majorant de l'écart entre $f(a + h)$ et son développement à l'ordre 2.

**Raisonnement.** Démonstration directe : on intègre trois fois l'encadrement de $f'''$, à chaque fois de 0 à $t$.

:::: calcul Trois intégrations
- [3] On part de $-M \le f'''(a + t) \le M$ et on intègre une première fois :

  $$\lvert f''(a + t) - f''(a) \rvert \le M\,t$$

- [4] Une deuxième intégration donne, car une primitive de $t$ est $\dfrac{t^2}{2}$ :

  $$\lvert f'(a + t) - f'(a) - f''(a)\,t \rvert \le \frac{M\,t^2}{2}$$

- [1] La troisième, de 0 à $h$, donne l'écart cherché :

  $$\left\lvert f(a + h) - f(a) - f'(a)\,h - \frac{f''(a)}{2}\,h^2 \right\rvert \le \frac{M\,h^3}{6}$$

::::

**Les développements usuels.** On calcule les dérivées en 0. Pour $\sqrt{1 + h}$, elles valent $1$, $\dfrac{1}{2}$ et $-\dfrac{1}{4}$, d'où $1 + \dfrac{h}{2} - \dfrac{h^2}{8}$.

**Conclusion.** À l'ordre 2, l'erreur est au plus $\dfrac{M\,\lvert h \rvert^3}{6}$, dans l'unité de $f$. Diviser $h$ par 10 divise cette borne par 1 000.

**Source.** [Arnaud Bodin, *Développements limités*, Exo7, partie « Formules de Taylor »](https://exo7.emath.fr/cours/ch_dl.pdf)

:::

**Ce que cela représente.**

- **Données.** La courbe de $\cos x$, la droite $y = 1$ (ordre 1) et la parabole $y = 1 - x^2/2$ (ordre 2).
- **Méthode.** On compare en $x = 0{,}5$ : $\cos 0{,}5 \approx 0{,}8776$ et $1 - 0{,}5^2/2 = 0{,}875$.
- **Résultat.** L'écart vaut $0{,}8776 - 0{,}875 \approx 0{,}003$.
- **Interprétation.** La tangente horizontale n'est bonne que tout près de 0 ; la parabole colle à la courbe jusqu'à $x \approx \pm 0{,}8$.

![La courbe cos x entre −2 et 2, sa tangente y = 1 en 0 (ordre 1) et la parabole 1 − x²/2 (ordre 2) qui la suit de près jusqu'à environ ±0,8 ; à x = 0,5 : 0,8776 contre 0,875](img/diff-dl.svg)

## Fonctions réciproques et hyperboliques

Une fonction réciproque remonte du résultat au départ :

- $\arcsin x$ est l'angle de $\left[-\frac{\pi}{2} \,; \frac{\pi}{2}\right]$ dont le sinus vaut $x$ ;
- $\arctan x$ est l'angle de $\left]-\frac{\pi}{2} \,; \frac{\pi}{2}\right[$ dont la tangente vaut $x$.

Leurs dérivées ne contiennent plus de trigonométrie :

$$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \quad (-1 < x < 1) \qquad (\arctan x)' = \frac{1}{1 + x^2}$$

Par exemple, une pente de 1 correspond à $\arctan 1 = \dfrac{\pi}{4}$, soit 45°.

::: demonstration La dérivée de l'arcsinus et de l'arctangente

**Données.** $\sin(\arcsin x) = x$ pour $-1 < x < 1$, et $\tan(\arctan x) = x$ pour tout réel $x$. On admet que ces deux fonctions réciproques sont dérivables.

**On cherche.** $(\arcsin x)'$ et $(\arctan x)'$.

**Raisonnement.** Démonstration directe : on dérive chaque égalité comme une fonction composée.

**Étape 1, l'arcsinus.** On pose $y = \arcsin x$ :

:::: calcul Dériver sin y = x
- [3] La dérivée de $\sin y$ est $y' \cos y$, celle de $x$ est 1 :

  $$y' \cos y = 1$$

- [4] L'angle $y$ est entre $-\dfrac{\pi}{2}$ et $\dfrac{\pi}{2}$, donc $\cos y > 0$ :

  $$\cos y = \sqrt{1 - \sin^2 y} = \sqrt{1 - x^2}$$

- [1] On divise :

  $$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}}$$

::::

**Étape 2, l'arctangente.** On pose $y = \arctan x$ :

:::: calcul Dériver tan y = x
- [3] La dérivée de $\tan y$ est $y'\,(1 + \tan^2 y)$ :

  $$y'\,(1 + \tan^2 y) = 1$$

- [4] On a posé $y = \arctan x$, donc $\tan y = x$ et $1 + \tan^2 y = 1 + x^2$, qui n'est jamais nul.
- [1] On divise par $1 + x^2$ :

  $$(\arctan x)' = \frac{1}{1 + x^2}$$

::::

**Conclusion.** Les deux dérivées sont positives : ces fonctions sont croissantes. Les angles sont en radians.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Fonctions usuelles*, Exo7, partie « Fonctions circulaires inverses »](https://exo7.emath.fr/cours/ch_usuelles.pdf)

:::

Les fonctions **hyperboliques** sont construites avec l'exponentielle :

$$\cosh x = \frac{e^x + e^{-x}}{2} \qquad \sinh x = \frac{e^x - e^{-x}}{2}$$

Chacune est la dérivée de l'autre, et leurs carrés sont liés :

$$(\cosh x)' = \sinh x \qquad (\sinh x)' = \cosh x \qquad \cosh^2 x - \sinh^2 x = 1$$

::: demonstration Les trois formules hyperboliques

**Données.** Les définitions de $\cosh x$ et de $\sinh x$, et $\left(e^{-x}\right)' = -e^{-x}$.

**On cherche.** Les deux dérivées et la différence des carrés.

**Raisonnement.** Démonstration directe : on dérive les définitions, puis on factorise une différence de carrés.

:::: calcul Dériver, puis factoriser
- [3] On dérive terme à terme :

  $$(\cosh x)' = \frac{e^x - e^{-x}}{2} = \sinh x \qquad (\sinh x)' = \frac{e^x + e^{-x}}{2} = \cosh x$$

- [4] La somme et la différence se simplifient : $\cosh x + \sinh x = e^x$ et $\cosh x - \sinh x = e^{-x}$.
- [1] On utilise $A^2 - B^2 = (A + B)(A - B)$ :

  $$\cosh^2 x - \sinh^2 x = e^x \times e^{-x} = 1$$

::::

**Conclusion.** Il n'y a pas de signe moins dans les dérivées, et la différence des carrés vaut 1 pour tout $x$.

**Source.** [Arnaud Bodin, Niels Borne et Laura Desideri, *Fonctions usuelles*, Exo7, proposition 5](https://exo7.emath.fr/cours/ch_usuelles.pdf)

:::

**Ce que cela représente.**

- **Données.** Panneau 1 : la courbe de $\arctan$. Panneau 2 : $\cosh x$, $\sinh x$, $e^x$ et $e^{-x}$.
- **Méthode.** On lit la pente de $\arctan$ en 0 avec $(\arctan x)' = 1/(1 + x^2)$, et on prend la moyenne de $e^x$ et $e^{-x}$.
- **Résultat.** La pente de $\arctan$ en 0 vaut 1, $\arctan x$ tend vers $\pi/2$ quand $x$ tend vers $+\infty$, et $\cosh 0 = (1 + 1)/2 = 1$.
- **Interprétation.** Une pente très forte donne un angle proche de 90° ; $\cosh$ a la forme d'une **chaînette**, la courbe d'un câble pendu entre deux points.

![1. La courbe arctan x qui part de −π/2, passe par 0 avec une pente 1 et tend vers π/2. 2. cosh x, moyenne de eˣ et e⁻ˣ, en forme de chaînette, et sinh x qui passe par l'origine](img/diff-arc-ch.svg)

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\mathrm{d}x$ | petite variation, incertitude de mesure | ±0,05 mm au pied à coulisse |
| $\mathrm{d}y$ | variation de $y$ lue sur la tangente | incertitude sur un volume calculé |
| $\frac{\mathrm{d}y}{y}$ | incertitude relative | 0,42 % sur un volume |
| $h$ | petit écart au point de référence | petit angle d'une règle sinus |
| $\cosh$, $\sinh$ | cosinus, sinus hyperboliques | câble de levage, ligne suspendue |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dérivation :<br/>pente de la tangente"] --> F["Différentielle,<br/>développement (F111)"]
    E["Exponentielle"] --> F
    F --> TY["Formule de Taylor :<br/>ordre n + reste"]
    F --> C["Calcul intégral<br/>(F211)"]
    F --> P["Plusieurs variables (F311) :<br/>dV = ∂V/∂D dD + ∂V/∂L dL"]
    F --> Q["Équations différentielles :<br/>linéariser sin θ ≈ θ"]
    F --> M["Métrologie :<br/>budget d'incertitude (fil 4)"]
```

Au lycée, la [dérivée](derivation-vitesse.md) servait à étudier des variations. Ici, elle devient un **outil de mesure** : la pente dit combien d'erreur sur $x$ atterrit sur $y$.

Quand la grandeur dépend de plusieurs cotes (un volume dépend de $D$ et de $L$), on additionne une différentielle par cote : c'est l'exercice 6. Le cours [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md) prend la suite et combine les incertitudes en somme quadratique.

Le développement limité sert aussi dans les [équations différentielles](equations-differentielles.md) : remplacer $\sin\theta$ par $\theta$ pour un petit angle rend linéaire l'équation d'un pendule ou d'un bras oscillant.

# Exemple travaillé

**Incertitude sur l'aire d'une face.** Le rayon d'une face circulaire est mesuré à $R = 25{,}0 \pm 0{,}1$ mm. On calcule son aire $A = \pi R^2$. Quelle est l'incertitude sur $A$ ?

**Étape 1, l'aire.**

$$A = \pi \times 25{,}0^2 \approx 1\,963{,}5 \text{ mm}^2$$

**Étape 2, la différentielle.** $A'(R) = 2\pi R$, donc

$$\mathrm{d}A = 2\pi R\,\mathrm{d}R = 2\pi \times 25{,}0 \times 0{,}1 \approx 15{,}7 \text{ mm}^2$$

**Étape 3, en relatif.** C'est un carré, donc l'incertitude relative double :

$$\frac{\mathrm{d}A}{A} = 2\,\frac{\mathrm{d}R}{R} = 2 \times \frac{0{,}1}{25{,}0} = 0{,}8\,\%$$

**Étape 4, comparer avec le calcul exact.** Si $R$ passe vraiment à 25,1 mm :

$$\Delta A = \pi\,(25{,}1^2 - 25{,}0^2) = \pi \times 5{,}01 \approx 15{,}74 \text{ mm}^2$$

La différentielle (15,71) ne se trompe que de $\pi \times 0{,}1^2 \approx 0{,}03$ mm², le petit coin $(\mathrm{d}R)^2$ négligé.

![1. L'aire A(R) = πR² autour de R = 25 mm et sa tangente de pente 2π × 25 ≈ 157 mm²/mm. 2. De R = 25 à 25,1 : une seule flèche, en R = 25,1, monte de 15,7 mm² ; à cette échelle, courbe et tangente se confondent. 3. Zoom en R = 25,1 : la tangente est à 1979,20 (dA ≈ 15,71), la courbe à 1979,23 (ΔA ≈ 15,74) ; l'écart est de 0,03 mm²](img/diff-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Autour de 25 mm, la parabole $\pi R^2$ et sa tangente, de pente $2\pi \times 25 \approx 157$ mm² par mm, sont indiscernables.
- **Panneau 2.** La flèche verticale, placée exactement en $R = 25{,}1$, monte de 15,7 mm² ; courbe et tangente restent confondues.
- **Panneau 3.** Le zoom montre l'écart : tangente à $1\,963{,}495 + 15{,}708 \approx 1\,979{,}20$ mm², courbe à $\pi \times 25{,}1^2 \approx 1\,979{,}23$ mm².
- **Interprétation.** 0,03 mm² de différence sur 15,7 : ici, la différentielle suffit largement.

# Pièges classiques

> **Piège classique** : utiliser l'approximation loin du point.
>
> - **Copie fautive.** « $\sin\theta \approx \theta$, donc $\sin 1{,}5 \approx 1{,}5$. »
> - **Diagnostic.** Un sinus ne dépasse jamais 1. L'angle 1,5 rad (86°) est loin de 0.
> - **Correction.** $\sin 1{,}5 \approx 0{,}997$. L'erreur de $\sin\theta \approx \theta$ est de 0,13 % à 5°, de 0,5 % à 10° : on la chiffre avant d'approximer.

> **Piège n°2** : oublier la dérivée intérieure.
>
> - **Copie fautive.** « $\left(\cosh(3x)\right)' = \sinh(3x)$. »
> - **Diagnostic.** On a dérivé l'extérieur, et oublié que $3x$ avance trois fois plus vite que $x$.
> - **Correction.** $\left(\cosh(3x)\right)' = 3\sinh(3x)$.

> **Piège n°3** : dériver $\cosh$ comme $\cos$.
>
> - **Copie fautive.** « $(\cosh x)' = -\sinh x$. »
> - **Diagnostic.** Pour $x > 0$, $\cosh$ croît : sa dérivée est positive.
> - **Correction.** $(\cosh x)' = \sinh x$, **sans** signe moins.

> **Piège n°4** : confondre $\arctan$ et l'inverse de la tangente.
>
> - **Copie fautive.** « $\arctan 1 = 1/\tan 1 \approx 0{,}64$. »
> - **Diagnostic.** La touche Arctan de la calculatrice donne la fonction réciproque. L'inverse d'une tangente se calcule avec une division.
> - **Correction.** $\arctan 1$ est l'angle dont la tangente vaut 1 : $\pi/4 \approx 0{,}785$ rad.

> **Piège n°5** : laisser les incertitudes se compenser.
>
> - **Copie fautive.** « $\mathrm{d}S = b\,\mathrm{d}a - a\,\mathrm{d}b$ avec $\mathrm{d}a = \mathrm{d}b$ : les deux erreurs s'annulent presque. »
> - **Diagnostic.** On ne connaît pas le signe des erreurs. Elles peuvent s'ajouter.
> - **Correction.** Pour un majorant, on additionne les valeurs absolues : $b\,\lvert\mathrm{d}a\rvert + a\,\lvert\mathrm{d}b\rvert$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer sans calculatrice avec la différentielle

**Difficulté : 1/5**

Sur un plan, on doit estimer rapidement deux valeurs : $\sqrt{4{,}1}$ et $\dfrac{1}{0{,}98}$.

1. Avec $f(x) = \sqrt{x}$, écrire $\mathrm{d}y = f'(4)\,\mathrm{d}x$ et en déduire une valeur approchée de $\sqrt{4{,}1}$.
2. Faire de même avec $g(x) = \dfrac{1}{x}$ en $x = 1$ pour estimer $\dfrac{1}{0{,}98}$.
3. Comparer aux valeurs exactes.

**Solution**

1. **Racine.** $f'(x) = \dfrac{1}{2\sqrt{x}}$, donc $f'(4) = 0{,}25$ ; avec $\mathrm{d}x = 0{,}1$ :

   $$\sqrt{4{,}1} \approx 2 + 0{,}25 \times 0{,}1 = 2{,}025$$

2. **Inverse.** $g'(x) = -\dfrac{1}{x^2}$, donc $g'(1) = -1$ ; avec $\mathrm{d}x = -0{,}02$ :

   $$\frac{1}{0{,}98} \approx 1 + (-1) \times (-0{,}02) = 1{,}02$$

3. **Comparaison.** $\sqrt{4{,}1} \approx 2{,}02485$ et $1/0{,}98 \approx 1{,}02041$ : les erreurs valent environ 0,00015 et 0,0004.

::: demonstration

**Données.** $f(x) = \sqrt{x}$ en $a = 4$ avec $h = 0{,}1$ ; $g(x) = \dfrac{1}{x}$ en $b = 1$ avec $k = -0{,}02$.

**On cherche.** Des valeurs approchées de $f(a + h)$ et de $g(b + k)$.

**Raisonnement.** Démonstration directe : on remplace chaque courbe par sa tangente.

:::: calcul Les deux tangentes
- [3] La dérivée de $\sqrt{x}$ est $\dfrac{1}{2\sqrt{x}}$ :

  $$\sqrt{a + h} \approx \sqrt{a} + \frac{h}{2\sqrt{a}}$$

- [4] La dérivée de $\dfrac{1}{x}$ est $-\dfrac{1}{x^2}$, donc $g'(b) = -\dfrac{1}{b^2}$.
- [1] On avance de $k$ sur la tangente :

  $$\frac{1}{b + k} \approx \frac{1}{b} - \frac{k}{b^2}$$

::::

**Application numérique.** On remplace $a$ et $h$, puis $b$ et $k$ :

$$\sqrt{4{,}1} \approx 2 + \frac{0{,}1}{4} = 2{,}025 \qquad \frac{1}{0{,}98} \approx 1 + 0{,}02 = 1{,}02$$

**Conclusion.** $\sqrt{4{,}1} \approx 2{,}025$ et $1/0{,}98 \approx 1{,}02$, à quelques dix-millièmes près.

:::

```python run
from math import sqrt

ROOT_POINT, ROOT_STEP = 4, 0.1
INVERSE_POINT, INVERSE_STEP = 1, -0.02

root_estimate = sqrt(ROOT_POINT) + ROOT_STEP / (2 * sqrt(ROOT_POINT))
inverse_estimate = 1 / INVERSE_POINT - INVERSE_STEP / INVERSE_POINT**2

text = (f"√4,1 ≈ {root_estimate:.5f} ; exact "
        f"{sqrt(ROOT_POINT + ROOT_STEP):.5f}")
print(text.replace(".", ","))
text = (f"1/0,98 ≈ {inverse_estimate:.5f} ; exact "
        f"{1 / (INVERSE_POINT + INVERSE_STEP):.5f}")
print(text.replace(".", ","))
```

![La courbe y = √x pour x de 3 à 5 et sa tangente en x = 4, y = 2 + (x − 4)/4 ; en x = 4,1, la tangente donne 2,025 et la courbe 2,02485](img/diff-racine.svg)

**Sur le graphe.**

- **Tangente orange.** Elle passe par $(4 \,; 2)$ avec la pente $\frac{1}{4}$ : c'est la différentielle dessinée.
- **Point vert.** En $x = 4{,}1$, tangente et courbe sont indiscernables : 2,025 contre 2,02485.
- **Interprétation.** Plus on s'éloigne de 4, plus la courbe passe sous sa tangente : l'approximation ne vaut que pour de petits $\mathrm{d}x$.

## Exercice 2 — Dérivées de la fiche

**Difficulté : 2/5**

Dériver $f(x) = \arcsin(2x)$, $g(x) = \cosh(3x)$ et $h(x) = \ln(\cosh x)$. Donner l'équation de la tangente à $h$ en $x = 1$.

**Solution**

1. **Composées : extérieur, fois intérieur.**

   $$f'(x) = \frac{2}{\sqrt{1 - 4x^2}} \quad \left(-\tfrac{1}{2} < x < \tfrac{1}{2}\right)$$

   $$g'(x) = 3\sinh(3x)$$

   $$h'(x) = \frac{\sinh x}{\cosh x} = \tanh x$$

2. **Tangente en 1.** $h(1) = \ln(\cosh 1) \approx 0{,}434$ et $h'(1) = \tanh 1 \approx 0{,}762$ :

   $$y \approx 0{,}762\,(x - 1) + 0{,}434$$

::: demonstration

**Données.** $f(x) = \arcsin(2x)$, $g(x) = \cosh(3x)$, $h(x) = \ln(\cosh x)$.

**On cherche.** $f'$, $g'$, $h'$ et la tangente à la courbe de $h$ au point d'abscisse 1.

**Raisonnement.** Démonstration directe : la dérivée d'une composée, puis l'équation de la tangente.

:::: calcul Trois composées et une tangente
- [3] Pour $f$, l'intérieur est $u = 2x$, avec $\lvert 2x \rvert < 1$ :

  $$f'(x) = \frac{2}{\sqrt{1 - (2x)^2}} = \frac{2}{\sqrt{1 - 4x^2}}$$

- [4] Pour $g$, l'intérieur est $3x$ et $\cosh' = \sinh$ :

  $$g'(x) = 3\sinh(3x)$$

- [4] Pour $h$, l'intérieur est $\cosh x > 0$, et la dérivée de $\ln u$ est $\dfrac{u'}{u}$ :

  $$h'(x) = \frac{\sinh x}{\cosh x} = \tanh x$$

- [1] La tangente à la courbe de $h$ en $a$ est :

  $$y = h'(a)\,(x - a) + h(a)$$

::::

**Application numérique.** En $a = 1$, $h(1) = \ln(\cosh 1) \approx 0{,}434$ et $h'(1) = \tanh 1 \approx 0{,}762$.

**Conclusion.** Les dérivées sont $\dfrac{2}{\sqrt{1 - 4x^2}}$ sur $\left]-\frac{1}{2} \,; \frac{1}{2}\right[$, $3\sinh(3x)$ et $\tanh x$. La tangente en 1 est $y \approx 0{,}762\,(x - 1) + 0{,}434$.

:::

```python run
from math import asin, cosh, log, sqrt, tanh

STEP = 1e-6  # step of the central difference
X_F = 0.2  # point where f' is checked
X_H = 1  # abscissa of the tangent to h


def derivative(function, x):
    return (function(x + STEP) - function(x - STEP)) / (2 * STEP)


def f(x):
    return asin(2 * x)


def h(x):
    return log(cosh(x))


numeric_f = derivative(f, X_F)
formula_f = 2 / sqrt(1 - 4 * X_F**2)
text = f"f'(0,2) : dérivée numérique {numeric_f:.3f}, formule {formula_f:.3f}"
print(text.replace(".", ","))
height = h(X_H)
slope = derivative(h, X_H)
text = f"h(1) ≈ {height:.3f} ; h'(1) ≈ {slope:.3f} ; tanh 1 ≈ {tanh(X_H):.3f}"
print(text.replace(".", ","))
print(f"tangente : y ≈ {slope:.3f} (x - 1) + {height:.3f}".replace(".", ","))
```

![1. La courbe h(x) = ln(cosh x) entre −3 et 3, en forme de U arrondi, et sa tangente en x = 1 de pente 0,762. 2. Sa dérivée tanh x, qui passe de −1 à 1 et vaut 0,762 en x = 1](img/diff-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** $\ln(\cosh x)$ est arrondie près de 0 et presque droite plus loin ; la tangente en 1 a la pente $h'(1) \approx 0{,}762$.
- **Panneau 2.** La dérivée se lit au même endroit : $\tanh 1 \approx 0{,}762$, et $-1 < \tanh x < 1$.
- **Interprétation.** La pente de $h$ ne dépasse jamais 1.

## Exercice 3 — Approximation des petits angles sur une règle sinus

**Difficulté : 3/5**

Une règle sinus de longueur $L = 100$ mm, posée sur une cale de hauteur $H$, s'incline d'un angle $\theta$ tel que $H = L \sin\theta$.

1. Pour $\theta = 5°$, calculer $H$ exactement, puis avec l'approximation $\sin\theta \approx \theta$ (en radians). Quelle est l'erreur ?
2. Avec le développement $\sin\theta \approx \theta - \frac{\theta^3}{6}$, estimer l'erreur commise en remplaçant $L\sin\theta$ par $L\theta$.
3. Jusqu'à quel angle l'erreur reste-t-elle sous 0,01 mm ?

**Solution**

1. **Convertir en radians.**

   $$5° = 5 \times \frac{\pi}{180} \approx 0{,}08727\text{ rad}$$

   $$H = 100 \sin 5° \approx 8{,}7156 \text{ mm}$$

   $$L\,\theta \approx 8{,}7266 \text{ mm}$$

   Erreur : 0,0111 mm.

2. **Le terme négligé.** $L\theta - L\sin\theta \approx L\,\frac{\theta^3}{6}$. Pour 5° :

   $$100 \times \frac{0{,}08727^3}{6} \approx 0{,}0111\text{ mm}$$

   ✓, le développement prévoit l'erreur au dix-millième de millimètre près.

3. **Seuil de 0,01 mm.**

   $$\frac{L\,\theta^3}{6} \le 0{,}01$$

   $$\theta \le \sqrt[3]{\frac{6 \times 0{,}01}{100}} \approx 0{,}0843 \text{ rad} \approx 4{,}8°$$

::: demonstration

**Données.** $H = L\sin\theta$ avec $L = 100$ mm et $\theta = 5°$. L'erreur tolérée est $E = 0{,}01$ mm.

**On cherche.** L'erreur commise avec $\sin\theta \approx \theta$, puis l'angle limite.

**Raisonnement.** Démonstration directe : le développement limité donne l'erreur, puis on résout une inéquation.

:::: calcul De l'erreur à l'angle limite
- [3] Au voisinage de 0, $\sin\theta \approx \theta - \dfrac{\theta^3}{6}$ avec $\theta$ en radians. L'erreur est donc :

  $$L\,\theta - L\sin\theta \approx \frac{L\,\theta^3}{6}$$

- [4] On veut cette erreur au plus égale à $E$. On multiplie par $\dfrac{6}{L}$, positif :

  $$\theta^3 \le \frac{6E}{L}$$

- [1] La racine cubique est croissante, donc l'ordre est conservé :

  $$\theta \le \sqrt[3]{\frac{6E}{L}}$$

::::

**Application numérique.** $\theta = 5\pi/180 \approx 0{,}08727$ rad :

- **Erreur à 5°.** $100 \times 0{,}08727^3/6 \approx 0{,}0111$ mm, comme le calcul direct $8{,}7266 - 8{,}7156$.
- **Angle limite.** $\sqrt[3]{0{,}0006} \approx 0{,}0843$ rad, soit environ 4,8°.

**Conclusion.** À 5°, l'approximation se trompe de 0,0111 mm. L'erreur reste sous 0,01 mm jusqu'à 4,8° environ.

:::

```python run
from math import degrees, radians, sin

LENGTH = 100  # mm
ANGLE = radians(5)  # rad
TOLERANCE = 0.01  # mm

exact_height = LENGTH * sin(ANGLE)
approx_height = LENGTH * ANGLE
error = approx_height - exact_height
predicted_error = LENGTH * ANGLE**3 / 6
text = f"H ≈ {exact_height:.4f} mm ; Lθ ≈ {approx_height:.4f} mm"
print(text.replace(".", ","))
text = f"erreur ≈ {error:.4f} mm ; Lθ³/6 ≈ {predicted_error:.4f} mm"
print(text.replace(".", ","))
max_angle = (6 * TOLERANCE / LENGTH) ** (1 / 3)
error_at_max = LENGTH * (max_angle - sin(max_angle))
text = f"θmax ≈ {max_angle:.4f} rad ≈ {degrees(max_angle):.1f}°"
print(text.replace(".", ","))
print(f"erreur exacte à θmax ≈ {error_at_max:.4f} mm".replace(".", ","))
```

![1. H = 100 sin θ (exact) et 100 θ (approché) pour θ de 0 à 12° : les deux courbes se séparent peu à peu. 2. L'erreur 100 θ − 100 sin θ, qui croît comme θ³ : 0,0007 mm à 2°, 0,011 mm à 5°, 0,088 mm à 10° ; elle passe la ligne des 0,01 mm à 4,8°](img/diff-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La droite $100\,\theta$ (la tangente en 0) et la courbe $100\sin\theta$ sont confondues au début, puis la courbe passe en dessous.
- **Panneau 2.** L'erreur $100\,\theta - 100\sin\theta \approx 100\,\theta^3/6$ grandit très lentement puis très vite : 0,0007 mm à 2°, 0,011 mm à 5°, 0,088 mm à 10°.
- **Interprétation.** La ligne des 0,01 mm est franchie à 4,8° : au-delà, l'approximation des petits angles ne suffit plus.

## Exercice 4 — Flèche d'un câble porte-outils

**Difficulté : 3/5**

Un câble porte-outils est tendu entre deux poteaux distants de 20 m. Avec un repère centré au point bas, il prend la forme d'une **chaînette** :

$$y(x) = 20\left(\cosh\frac{x}{20} - 1\right) \qquad (x \text{ et } y \text{ en m}, \; -10 \le x \le 10)$$

1. Calculer la flèche, c'est-à-dire la hauteur $y(10)$ des points d'attache au-dessus du point bas.
2. Avec $\cosh u \approx 1 + \dfrac{u^2}{2}$, remplacer la chaînette par une parabole. Quelle flèche donne-t-elle ? Quelle erreur ?
3. Calculer la pente du câble à l'attache, puis son angle avec l'horizontale.

**Solution**

1. **Flèche.**

   $$y(10) = 20\,(\cosh 0{,}5 - 1) \approx 20 \times 0{,}127\,63 \approx 2{,}553 \text{ m}$$

2. **Parabole.** Avec $u = \frac{x}{20}$, $y \approx 20 \times \dfrac{x^2}{800} = \dfrac{x^2}{40}$ ; en $x = 10$, elle donne 2,5 m, soit 5 cm de moins que le câble.

3. **Pente.** $y'(x) = \sinh\dfrac{x}{20}$, donc $y'(10) = \sinh 0{,}5 \approx 0{,}521$ ; l'angle vaut $\arctan(0{,}521) \approx 27{,}5°$.

::: demonstration

**Données.** $y(x) = c\left(\cosh\dfrac{x}{c} - 1\right)$ avec $c = 20$ m. L'attache est en $x_A = 10$ m.

**On cherche.** La flèche $y(x_A)$, la parabole approchée, puis la pente et l'angle à l'attache.

**Raisonnement.** Démonstration directe : développement limité à l'ordre 2, dérivée d'une composée, puis fonction réciproque.

:::: calcul La parabole et la pente
- [3] Avec $u = \dfrac{x}{c}$ et $\cosh u - 1 \approx \dfrac{u^2}{2}$ :

  $$y(x) \approx c \times \frac{x^2}{2c^2} = \frac{x^2}{2c}$$

- [4] On dérive $y$ ; la dérivée intérieure est $\dfrac{1}{c}$ et compense le facteur $c$ :

  $$y'(x) = c \times \frac{1}{c}\,\sinh\frac{x}{c} = \sinh\frac{x}{c}$$

- [1] La pente est la tangente de l'angle avec l'horizontale :

  $$\alpha = \arctan\big(y'(x_A)\big)$$

::::

**Application numérique.** On remplace $c$ par 20 et $x_A$ par 10 :

- **Flèche.** $20\,(\cosh 0{,}5 - 1) \approx 2{,}553$ m ; la parabole donne $100/40 = 2{,}5$ m.
- **Attache.** La pente vaut $\sinh 0{,}5 \approx 0{,}521$, et $\alpha \approx 27{,}5°$.

**Conclusion.** La flèche vaut environ 2,553 m, et la parabole se trompe de 5 cm. Le câble arrive à l'attache avec un angle de 27,5°.

:::

```python run
from math import atan, cosh, degrees, sinh

CATENARY_PARAMETER = 20  # m
HALF_SPAN = 10  # m

sag = CATENARY_PARAMETER * (cosh(HALF_SPAN / CATENARY_PARAMETER) - 1)
parabola_sag = HALF_SPAN**2 / (2 * CATENARY_PARAMETER)
slope = sinh(HALF_SPAN / CATENARY_PARAMETER)

text = (f"flèche du câble : {sag:.3f} m ; parabole : "
        f"{parabola_sag:.3f} m ; écart {sag - parabola_sag:.3f} m")
print(text.replace(".", ","))
text = (f"pente à l'attache : {slope:.4f} ; angle : "
        f"{degrees(atan(slope)):.1f}°")
print(text.replace(".", ","))
```

![Le câble y = 20 (cosh(x/20) − 1) pour x de −10 à 10 m, comparé à la parabole y = x²/40 ; aux appuis : 2,553 m pour le câble et 2,5 m pour la parabole ; à l'appui, la pente du câble vaut 0,521, soit 27,5°](img/diff-chainette.svg)

**Sur le graphe.**

- **Deux courbes confondues.** Près du point bas, la chaînette bleue et la parabole orange ne se distinguent pas : c'est le développement limité.
- **Aux appuis.** Le câble monte à 2,553 m, la parabole à 2,5 m : l'écart de 5 cm vient du terme en $u^4$ négligé.
- **Tangente verte.** Sa pente vaut $\sinh 0{,}5 \approx 0{,}521$ : le câble arrive incliné de 27,5° sur l'attache.
- **Interprétation.** Pour une flèche faible devant la portée, la parabole suffit ; pour dimensionner l'attache, on garde $\sinh$.

## Exercice 5 — Incertitude sur l'angle d'une rampe

**Difficulté : 4/5**

L'angle d'une rampe de came se contrôle par deux mesures au pied à coulisse : la hauteur $h = 30{,}0 \pm 0{,}05$ mm et la longueur de base $b = 50{,}0 \pm 0{,}05$ mm. L'angle vaut $\alpha = \arctan\dfrac{h}{b}$, et le plan tolère $\pm 5'$ (minutes d'angle) sur sa valeur.

1. Calculer $\alpha$ en degrés.
2. Montrer que $\mathrm{d}\alpha = \dfrac{b\,\mathrm{d}h - h\,\mathrm{d}b}{b^2 + h^2}$.
3. Majorer l'incertitude sur $\alpha$, en radians puis en minutes d'angle. Le pied à coulisse suffit-il ?

**Solution**

1. **Angle.** $\alpha = \arctan 0{,}6 \approx 30{,}96°$.

2. **Différentielle.** Avec $(\arctan u)' = \dfrac{1}{1 + u^2}$ et $u = \frac{h}{b}$, on a $\mathrm{d}u = \dfrac{b\,\mathrm{d}h - h\,\mathrm{d}b}{b^2}$ ; on multiplie par $\dfrac{1}{1 + h^2/b^2} = \dfrac{b^2}{b^2 + h^2}$.

3. **Majoration**, chaque erreur prise dans le sens défavorable :

   $$\lvert\mathrm{d}\alpha\rvert \le \frac{50 \times 0{,}05 + 30 \times 0{,}05}{3\,400} \approx 0{,}001\,18 \text{ rad}$$

   Soit environ 0,067°, c'est-à-dire **4′** : c'est sous les 5′ tolérés, mais l'instrument consomme déjà 80 % de la tolérance.

::: demonstration

**Données.** $\alpha = \arctan\dfrac{h}{b}$, avec $h = 30{,}0$ mm et $b = 50{,}0$ mm, chacun à $e = 0{,}05$ mm près. Tolérance : 5 minutes d'angle.

**On cherche.** $\alpha$, l'expression de $\mathrm{d}\alpha$, puis un majorant de $\lvert\mathrm{d}\alpha\rvert$.

**Raisonnement.** Démonstration directe : une différentielle par mesure, puis l'inégalité triangulaire.

:::: calcul De la différentielle au majorant
- [3] On pose $u = \dfrac{h}{b}$. On dérive par rapport à $h$, puis à $b$, et on additionne :

  $$\mathrm{d}u = \frac{\mathrm{d}h}{b} - \frac{h\,\mathrm{d}b}{b^2} = \frac{b\,\mathrm{d}h - h\,\mathrm{d}b}{b^2}$$

- [4] La dérivée de $\arctan$ donne $\mathrm{d}\alpha = \dfrac{\mathrm{d}u}{1 + u^2}$, avec $1 + u^2 = \dfrac{b^2 + h^2}{b^2}$ :

  $$\mathrm{d}\alpha = \frac{b\,\mathrm{d}h - h\,\mathrm{d}b}{b^2 + h^2}$$

- [1] Au pire, les deux erreurs s'ajoutent :

  $$\lvert\mathrm{d}\alpha\rvert \le \frac{(b + h)\,e}{b^2 + h^2}$$

::::

**Application numérique.** $\alpha = \arctan 0{,}6 \approx 30{,}96°$. Le majorant vaut $80 \times 0{,}05/3\,400 \approx 0{,}001\,18$ rad, soit $0{,}067°$, ou 4,0 minutes d'angle.

**Conclusion.** L'angle vaut 30,96°, à 4 minutes près au pire. C'est sous la tolérance de 5 minutes.

:::

```python run
from math import atan, degrees

HEIGHT, BASE = 30.0, 50.0  # mm
CALIPER_ERROR = 0.05  # mm
ANGLE_TOLERANCE = 5  # minutes d'angle
MINUTES_PER_DEGREE = 60

angle = degrees(atan(HEIGHT / BASE))
bound = (BASE * CALIPER_ERROR + HEIGHT * CALIPER_ERROR) / (BASE**2 + HEIGHT**2)
worst_ratio = (HEIGHT + CALIPER_ERROR) / (BASE - CALIPER_ERROR)
worst = degrees(atan(worst_ratio)) - angle

text = (f"α = {angle:.2f}° ; majorant de dα = {bound:.6f} rad = "
        f"{degrees(bound) * MINUTES_PER_DEGREE:.2f}′")
print(text.replace(".", ","))
text = (f"pire cas exact : {worst * MINUTES_PER_DEGREE:.2f}′ pour "
        f"{ANGLE_TOLERANCE}′ tolérées")
print(text.replace(".", ","))
```

![L'angle α(h) = arctan(h/50), en degrés, pour h de 0 à 60 mm ; en h = 30 mm, α ≈ 30,96° et la tangente a une pente de 0,843° par mm](img/diff-came.svg)

**Sur le graphe.**

- **Courbe bleue.** L'angle croît de moins en moins vite avec $h$ : $\arctan$ s'aplatit.
- **Tangente orange.** En $h = 30$, sa pente vaut $\frac{b}{b^2 + h^2} = \frac{50}{3\,400}$ rad par mm, soit 0,843° par mm.
- **Lecture.** Une erreur de 0,05 mm sur $h$ décale l'angle de $0{,}05 \times 0{,}843 \approx 0{,}042°$ ; celle sur $b$ ajoute le reste.
- **Interprétation.** Le pire cas exact (4,0′) confirme la différentielle : à cette échelle, l'arctangente est une droite.

## Exercice 6 — Incertitude sur le volume d'un arbre

**Difficulté : 4/5**

**Énoncé.** Le volume d'un arbre cylindrique sert à calculer sa masse pour un équilibrage. Les cotes sont mesurées au pied à coulisse : $D = 40{,}0 \pm 0{,}05$ mm et $L = 120{,}0 \pm 0{,}2$ mm. Le volume vaut

$$V = \frac{\pi D^2}{4}\,L$$

Le bureau d'études exige une incertitude sur $V$ d'au plus **0,25 %**.

![Arbre cylindrique de diamètre D = 40,0 ± 0,05 mm et de longueur L = 120,0 ± 0,2 mm ; à côté, les deux moyens de mesure possibles : pied à coulisse (±0,05 mm) et micromètre (±0,005 mm)](img/diff-arbre.svg)

1. Écrire la différentielle $\mathrm{d}V$ en fonction de $\mathrm{d}D$ et $\mathrm{d}L$.
2. Calculer $V$, l'incertitude sur $V$ et l'incertitude relative. L'exigence est-elle tenue ?
3. On peut améliorer une seule mesure : soit mesurer $D$ au micromètre (±0,005 mm), soit mesurer $L$ sur un banc (±0,02 mm). Laquelle choisir ?

**Solution**

1. **Une différentielle par cote**, l'autre étant fixée (ce sont les dérivées partielles de la fiche F311) :

   $$\mathrm{d}V = \frac{\pi D L}{2}\,\mathrm{d}D + \frac{\pi D^2}{4}\,\mathrm{d}L$$

2. **Valeurs.**

   $$V = \frac{\pi \times 1600}{4} \times 120 \approx 150\,796 \text{ mm}^3$$

   $$\frac{\pi \times 40 \times 120}{2} \times 0{,}05 \approx 377 \text{ mm}^3 \quad (\text{part de } D)$$

   $$\frac{\pi \times 1600}{4} \times 0{,}2 \approx 251 \text{ mm}^3 \quad (\text{part de } L)$$

   $$\mathrm{d}V \approx 377 + 251 = 628 \text{ mm}^3 \qquad \frac{\mathrm{d}V}{V} \approx 0{,}42\,\%$$

   L'exigence de 0,25 %, soit $0{,}0025 \times 150\,796 \approx 377$ mm³, **n'est pas tenue**. En relatif, on retrouve la règle des puissances :

   $$\frac{\mathrm{d}V}{V} = 2\,\frac{\mathrm{d}D}{D} + \frac{\mathrm{d}L}{L} \approx 2 \times 0{,}125\,\% + 0{,}167\,\% \approx 0{,}42\,\%$$

   Le diamètre compte double, à cause du carré.

3. **Comparer les deux options.**

   - Micromètre sur $D$ : part de $D$ :

     $$377 \times \frac{0{,}005}{0{,}05} \approx 38\text{ mm³}$$

     total $38 + 251 = 289$ mm³ (0,19 %) : **tenu**.
   - Banc sur $L$ : part de $L$ :

     $$251 \times \frac{0{,}02}{0{,}2} \approx 25\text{ mm³}$$

     total $377 + 25 = 402$ mm³ (0,27 %) : **non tenu**.

```python run
from math import pi

DIAMETER = 40.0  # mm
LENGTH = 120.0  # mm
REQUIREMENT = 0.0025  # 0,25 %
PLANS = [  # (plan, dD in mm, dL in mm)
    ("pied à coulisse", 0.05, 0.2),
    ("micromètre sur D", 0.005, 0.2),
    ("banc sur L", 0.05, 0.02),
]

volume = pi * DIAMETER**2 / 4 * LENGTH
print(f"V ≈ {volume:.0f} mm³")
for plan, d_diameter, d_length in PLANS:
    diameter_part = pi * DIAMETER * LENGTH / 2 * d_diameter
    length_part = pi * DIAMETER**2 / 4 * d_length
    d_volume = diameter_part + length_part
    percent = f"{100 * d_volume / volume:.2f}".replace(".", ",")
    verdict = "tenu" if d_volume <= REQUIREMENT * volume else "non tenu"
    print(f"{plan} : {diameter_part:.0f} + {length_part:.0f}",
          f"= {d_volume:.0f} mm³, soit {percent} % : {verdict}")
```

::: demonstration

**Données.** $V = \dfrac{\pi D^2 L}{4}$, avec $D = 40{,}0$ mm et $L = 120{,}0$ mm. L'incertitude relative sur $V$ doit rester sous 0,25 %.

**On cherche.** $\mathrm{d}V$, l'incertitude relative et la mesure à améliorer.

**Raisonnement.** Démonstration directe : une différentielle par cote, puis on divise par $V$.

:::: calcul De la différentielle à la forme relative
- [3] On dérive par rapport à $D$, puis à $L$, l'autre cote étant fixée :

  $$\mathrm{d}V = \frac{\pi D L}{2}\,\mathrm{d}D + \frac{\pi D^2}{4}\,\mathrm{d}L$$

- [4] On divise chaque terme par $V$ et on simplifie :

  $$\frac{\mathrm{d}V}{V} = 2\,\frac{\mathrm{d}D}{D} + \frac{\mathrm{d}L}{L}$$

- [1] Au pire, les erreurs s'ajoutent :

  $$\frac{\Delta V}{V} \le 2\,\frac{\Delta D}{D} + \frac{\Delta L}{L}$$

::::

**Application numérique.** On compare les trois plans de mesure :

- **Pied à coulisse.** $2 \times 0{,}125\,\% + 0{,}167\,\% \approx 0{,}42\,\%$.
- **Micromètre sur $D$.** $0{,}025\,\% + 0{,}167\,\% \approx 0{,}19\,\%$.
- **Banc sur $L$.** $0{,}25\,\% + 0{,}017\,\% \approx 0{,}27\,\%$.

**Conclusion.** Le volume vaut 150 796 mm³, à 628 mm³ près : l'exigence n'est pas tenue. Elle l'est si l'on mesure le diamètre au micromètre (0,19 %).

:::

```python run
from math import pi

DIAMETER = 40.0  # mm
LENGTH = 120.0  # mm
PLANS = [  # (plan, dD in mm, dL in mm)
    ("pied à coulisse", 0.05, 0.2),
    ("micromètre sur D", 0.005, 0.2),
    ("banc sur L", 0.05, 0.02),
]

volume = pi * DIAMETER**2 / 4 * LENGTH
print(f"V ≈ {volume:.0f} mm³")
for plan, d_diameter, d_length in PLANS:
    diameter_term = 2 * d_diameter / DIAMETER
    length_term = d_length / LENGTH
    relative = diameter_term + length_term
    text = (f"{plan} : {100 * diameter_term:.3f} + {100 * length_term:.3f}"
            f" ≈ {100 * relative:.2f} %, ΔV ≈ {relative * volume:.0f} mm³")
    print(text.replace(".", ","))
```

![Barres empilées de l'incertitude sur V pour trois plans de mesure : pied à coulisse 377 (D) + 251 (L) = 628 mm³ ; micromètre sur D 38 + 251 = 289 mm³ ; banc sur L 377 + 25 = 402 mm³ ; ligne de l'exigence à 377 mm³ (0,25 %)](img/diff-graphe-ex3.svg)

**Sur le graphe.**

- **Barres.** Chaque barre empile la part du diamètre (bleu) et celle de la longueur (orange) : $\Delta V = 377 + 251 = 628$ mm³ au pied à coulisse.
- **Banc sur L.** Seule la petite part orange baisse : $\Delta V = 377 + 25 = 402 > 377$ mm³.
- **Micromètre sur D.** La grande part bleue s'écrase : $\Delta V = 38 + 251 = 289 < 377$ mm³.
- **Interprétation.** On améliore la cote qui pèse le plus, celle qui est au carré.

**Décision : on mesure le diamètre au micromètre et on garde le pied à coulisse pour la longueur. L'incertitude tombe à 0,19 %, sous l'exigence de 0,25 %.**

## Exercice 7 — Monter une couronne par frettage (exercice pivot : assemblage à chaud)

**Difficulté : 5/5**

Fretter une pièce, c'est la monter serrée : on chauffe la pièce extérieure pour l'agrandir, on l'enfile, et elle se resserre en refroidissant. Ici, une couronne dentée en acier doit être frettée sur un moyeu.

À 20 °C, l'alésage de la couronne mesure $D_0 = 80{,}000$ mm et le moyeu 80,060 mm : il y a 0,060 mm de serrage. Pour l'enfiler, on chauffe la couronne ; il faut alors un **jeu de montage d'au moins 0,030 mm**, donc un alésage d'au moins 80,090 mm. Le moyeu reste à 20 °C.

![Frettage : une couronne en acier, alésage de 80,000 mm à 20 °C, est chauffée au four à 150 °C puis enfilée sur un moyeu de 80,060 mm resté à 20 °C ; il faut un jeu de montage d'au moins 0,030 mm, donc un alésage d'au moins 80,090 mm](img/diff-frettage.svg)

1. Avec $\alpha = 12 \times 10^{-6}$ par °C, à quelle température minimale $\theta_{\min}$ faut-il chauffer la couronne ?
2. Le coefficient de cet acier n'est connu qu'à $\pm 1 \times 10^{-6}$ près. Avec la différentielle de $\Delta\theta = \dfrac{0{,}090}{\alpha\,D_0}$ par rapport à $\alpha$, estimer l'incertitude sur $\Delta\theta$. Comparer au calcul exact pour $\alpha = 11 \times 10^{-6}$.
3. La couronne sort du four à 150 °C et refroidit à l'air : $\theta(t) = 20 + 130\,e^{-0{,}25\,t}$ ($t$ en min). De combien de temps dispose-t-on pour l'enfiler, dans le cas nominal puis dans le cas le plus défavorable ?

**Rappel.** Un solide de longueur $L$ chauffé de $\Delta\theta$ s'allonge de $\Delta L = \alpha\,L\,\Delta\theta$, et un trou s'agrandit dans la même proportion : voir [Dilatation thermique](../../physique/fil-6-thermique/dilatation-thermique.md). L'écart d'une pièce chaude à la température de l'atelier décroît en exponentielle, et le logarithme donne l'instant cherché : voir [Exponentielle et logarithme](exponentielle-logarithme.md).

**Solution**

1. **Dilatation.** Il faut $\alpha\,D_0\,\Delta\theta \ge 0{,}090$ mm :

   $$\Delta\theta \ge \frac{0{,}090}{12 \times 10^{-6} \times 80} = 93{,}75 \text{ °C}$$

   Soit $\theta_{\min} = 113{,}75$ °C.

2. **Différentielle.** $\dfrac{\mathrm{d}(\Delta\theta)}{\mathrm{d}\alpha} = -\dfrac{0{,}090}{\alpha^2 D_0} = -\dfrac{\Delta\theta}{\alpha}$, donc :

   $$\lvert\mathrm{d}(\Delta\theta)\rvert = \Delta\theta \times \frac{\lvert\mathrm{d}\alpha\rvert}{\alpha} = \frac{93{,}75}{12} \approx 7{,}8 \text{ °C}$$

   La différentielle annonce $\theta_{\min} \approx 121{,}6$ °C au pire ; le calcul exact avec $\alpha = 11 \times 10^{-6}$ donne $\Delta\theta \approx 102{,}3$, soit 122,3 °C.

3. **Temps de montage.** On résout $20 + 130\,e^{-0{,}25\,t} \ge \theta_{\min}$ :

   $$t \le 4 \ln\frac{130}{\theta_{\min} - 20}$$

   Cas nominal (113,75 °C) : $t \le 1{,}31$ min, soit 78 s. Cas défavorable (122,3 °C) : $t \le 0{,}96$ min, soit **58 s**.

::: demonstration

**Données.** Alésage $D_0 = 80$ mm, dilatation voulue $j = 0{,}090$ mm, $\alpha = (12 \pm 1) \times 10^{-6}$ par °C. Refroidissement : $\theta(t) = T_a + E_0\,e^{-kt}$, avec $T_a = 20$ °C, $E_0 = 130$ °C et $k = 0{,}25$ par minute.

**On cherche.** L'échauffement $\Delta\theta$, son incertitude, puis la durée disponible pour le montage.

**Raisonnement.** Démonstration directe : la dilatation donne $\Delta\theta$, la différentielle son incertitude, et le logarithme la durée.

**Étape 1, l'échauffement et son incertitude.** L'alésage grandit de $\alpha\,D_0\,\Delta\theta$ :

:::: calcul L'effet du coefficient α
- [3] Il faut $\alpha\,D_0\,\Delta\theta \ge j$. Le minimum est donc :

  $$\Delta\theta = \frac{j}{\alpha\,D_0}$$

- [4] On dérive par rapport à $\alpha$, avec $\left(\dfrac{1}{\alpha}\right)' = -\dfrac{1}{\alpha^2}$ :

  $$\frac{\mathrm{d}(\Delta\theta)}{\mathrm{d}\alpha} = -\frac{j}{\alpha^2 D_0} = -\frac{\Delta\theta}{\alpha}$$

- [1] On passe aux valeurs absolues :

  $$\lvert\mathrm{d}(\Delta\theta)\rvert = \Delta\theta \times \frac{\lvert\mathrm{d}\alpha\rvert}{\alpha}$$

::::

**Étape 2, la durée de montage.** L'écart à l'atelier doit rester au moins égal à $\Delta\theta$ :

:::: calcul L'inéquation du refroidissement
- [3] On divise $E_0\,e^{-kt} \ge \Delta\theta$ par $E_0$, puis on applique $\ln$, croissant :

  $$-k\,t \ge \ln\frac{\Delta\theta}{E_0}$$

- [4] On divise par $-k$, **négatif** : le sens change. On a aussi $-\ln\dfrac{\Delta\theta}{E_0} = \ln\dfrac{E_0}{\Delta\theta}$.
- [1] On obtient la durée maximale :

  $$t \le \frac{1}{k}\,\ln\frac{E_0}{\Delta\theta}$$

::::

**Application numérique.** On traite la valeur nominale, puis la plus défavorable :

- **Nominal.** $\Delta\theta = 0{,}090/(12 \times 10^{-6} \times 80) = 93{,}75$ °C, donc $t \le 1{,}31$ min, soit 78 s.
- **Incertitude.** $93{,}75/12 \approx 7{,}8$ °C.
- **Défavorable.** Avec $\alpha = 11 \times 10^{-6}$, $\Delta\theta \approx 102{,}3$ °C, donc $t \le 0{,}96$ min, soit 58 s.

**Conclusion.** Il faut chauffer à 113,75 °C au moins, ou à 122,3 °C si le coefficient est défavorable. Depuis 150 °C, on dispose de 78 s, et de 58 s dans le cas défavorable.

:::

```python run
from math import log

BORE = 80.0  # mm à 20 °C
NEEDED_GROWTH = 0.090  # mm : 0,060 de serrage + 0,030 de jeu
NOMINAL_ALPHA = 12e-6  # par °C
ALPHA_ERROR = 1e-6  # par °C
ROOM, OVEN = 20, 150  # °C
COOLING_RATE = 0.25  # par minute
SECONDS_PER_MINUTE = 60


def required_heating(alpha):
    return NEEDED_GROWTH / (alpha * BORE)


def mounting_time(alpha):
    return log((OVEN - ROOM) / required_heating(alpha)) / COOLING_RATE


nominal = required_heating(NOMINAL_ALPHA)
differential = nominal * ALPHA_ERROR / NOMINAL_ALPHA
worst = required_heating(NOMINAL_ALPHA - ALPHA_ERROR)
text = (f"Δθ nominal = {nominal:.2f} °C ; différentielle "
        f"±{differential:.2f} °C ; exact au pire {worst:.2f} °C")
print(text.replace(".", ","))
cases = [
    ("nominal", NOMINAL_ALPHA),
    ("défavorable", NOMINAL_ALPHA - ALPHA_ERROR),
]
for name, alpha in cases:
    minutes = mounting_time(alpha)
    seconds = minutes * SECONDS_PER_MINUTE
    text = (f"{name} : θmin = {ROOM + required_heating(alpha):.2f} °C ; "
            f"montage en {minutes:.2f} min = {seconds:.0f} s")
    print(text.replace(".", ","))
```

![La température θ(t) = 20 + 130 e^(−0,25 t) de la couronne pour t de 0 à 3 min : 150 °C à la sortie du four ; elle passe sous 122,3 °C à 0,96 min (58 s) et sous 113,75 °C à 1,31 min (78 s) ; zone verte : montage sûr](img/diff-frettage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La couronne perd près de 30 °C dans la première minute : le temps de montage est court.
- **Ligne violette.** 113,75 °C, le minimum si $\alpha = 12 \times 10^{-6}$ : franchie à 1,31 min (78 s).
- **Ligne orange.** 122,3 °C, le minimum si $\alpha = 11 \times 10^{-6}$ : franchie à 0,96 min (58 s).
- **Interprétation.** L'incertitude sur un seul coefficient retire 21 s au monteur : un écart de 8 % sur $\alpha$ coûte 27 % du temps disponible.

**Décision : on chauffe la couronne à 150 °C et on l'enfile en moins de 50 s, ce qui garde une marge sur les 58 s du cas défavorable. Si le poste ne le permet pas, on chauffe davantage, après avoir vérifié la température admise par l'acier.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Malik affirme : « Le rayon d'une bille est connu à 1 % près, donc son volume aussi. » Vrai ou faux ? Donnez la bonne valeur.
2. Dérivez $e^{x^2}$.
3. On veut $\sqrt{1{,}02}$ sans calculatrice.
   - **Question a.** Que donne l'ordre 1 ?
   - **Question b.** Que donne l'ordre 2 ?
4. Quel angle, en radians, a pour tangente 1 ? Quelle est la pente de la courbe de $\arctan$ en $\boldsymbol{x = 1}$ ?
5. Cette question vient du cours sur les intégrales. Calculez $\displaystyle\int_0^2 3x^2\,\mathrm{d}x$.

**Solution**

1. **Faux : 3 % environ.** Le volume est proportionnel à $R^3$, et l'exposant multiplie l'incertitude relative. À revoir : [La différentielle et l'incertitude](#la-differentielle-et-l-incertitude).
2. **$2x\,e^{x^2}$.** L'intérieur est $x^2$, de dérivée $2x$. À revoir : [Dérivée d'une fonction composée](#derivee-d-une-fonction-composee).
3. **On utilise $\sqrt{1 + h}$ avec $\boldsymbol{h = 0{,}02}$.** À revoir : [Le développement limité](#le-developpement-limite).
   - **Réponse a.** $\boldsymbol{1 + 0{,}01 = 1{,}01}$.
   - **Réponse b.** $\boldsymbol{1{,}01 - 0{,}02^2/8 = 1{,}009\,95}$.
4. **$\frac{\pi}{4}$, et une pente de $\frac{1}{2}$.** On a $\boldsymbol{\frac{1}{1 + 1^2} = \frac{1}{2}}$. À revoir : [Fonctions réciproques et hyperboliques](#fonctions-reciproques-et-hyperboliques).
5. **8.** $\boldsymbol{\big[x^3\big]_0^2 = 8}$. À revoir : [intégrales](integrales.md).

## L'essentiel

- Dérivée d'une composée : extérieur, fois intérieur :
  - $\boldsymbol{\big(f(u)\big)' = u' \times f'(u)}$
- La différentielle propage une petite variation, ou une incertitude :
  - $\boldsymbol{\mathrm{d}y = f'(x)\,\mathrm{d}x}$
  - $\boldsymbol{\dfrac{\mathrm{d}y}{y} = n\,\dfrac{\mathrm{d}x}{x}}$ pour $\boldsymbol{y = k\,x^n}$
- Le développement limité remplace la courbe par un polynôme près d'un point :
  - $\boldsymbol{f(a + h) \approx f(a) + f'(a)\,h + \dfrac{f''(a)}{2}\,h^2}$
- Réciproques et hyperboliques :
  - $\boldsymbol{(\arcsin x)' = \dfrac{1}{\sqrt{1 - x^2}}}$
  - $\boldsymbol{(\arctan x)' = \dfrac{1}{1 + x^2}}$
  - $\boldsymbol{(\cosh x)' = \sinh x}$ et $\boldsymbol{(\sinh x)' = \cosh x}$
- Image mentale : la rue qui paraît plate sur une Terre ronde. De près, la courbe et sa tangente se confondent.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Approcher une valeur sans calculatrice | $f(a + \mathrm{d}x) \approx f(a) + f'(a)\,\mathrm{d}x$ | Exercice 1 |
| Dériver une fonction composée | $u' \times f'(u)$ | Exercice 2 |
| Propager une incertitude | $\mathrm{d}y = f'(x)\,\mathrm{d}x$ | Exemple travaillé |
| Incertitude relative d'une puissance | $\frac{\mathrm{d}y}{y} = n\,\frac{\mathrm{d}x}{x}$ | Exemple, exercice 6 |
| Approximer près d'un point | développement limité, ordre 1 ou 2 | Exercices 3 et 4 |
| Chiffrer l'erreur d'une approximation | le premier terme négligé | Exercice 3 |
| Étudier un câble suspendu | $y = a\left(\cosh\frac{x}{a} - 1\right)$, pente $\sinh\frac{x}{a}$ | Exercice 4 |
| Incertitude sur un angle | $\mathrm{d}\alpha = \frac{b\,\mathrm{d}h - h\,\mathrm{d}b}{b^2 + h^2}$ pour $\alpha = \arctan\frac{h}{b}$ | Exercice 5 |
| Choisir quelle cote mesurer plus finement | comparer les parts de chaque cote | Exercice 6 |
| Incertitude due à un coefficient | $\lvert\mathrm{d}y\rvert = \lvert y'(\alpha)\rvert\,\lvert\mathrm{d}\alpha\rvert$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7](https://exo7.emath.fr/cours/ch_derivee.pdf) : dérivée d'une composée, tangente, dérivées usuelles.
- [Arnaud Bodin, *Développements limités*, Exo7](https://exo7.emath.fr/cours/ch_dl.pdf) : formules de Taylor et développements usuels.
- [Arnaud Bodin, Niels Borne et Laura Desideri, *Fonctions usuelles*, Exo7](https://exo7.emath.fr/cours/ch_usuelles.pdf) : arcsinus, arctangente, fonctions hyperboliques.

## Vidéos et liens

- [Vidéo — Exo7 (Université de Lille) : Dérivées, partie 1 : définition](https://pod.univ-lille.fr/exo7/derivees/video/1021-derivees-partie-1-definition/)
- [Vidéo — Exo7 (Université de Lille) : Dérivées, partie 2 : calculs](https://pod.univ-lille.fr/exo7/derivees/video/1022-derivees-partie-2-calculs/)
- [YouTube — différentielle et propagation d'incertitude](https://www.youtube.com/results?search_query=diff%C3%A9rentielle+propagation+incertitudes+m%C3%A9trologie)
- [YouTube — développements limités, cours](https://www.youtube.com/results?search_query=d%C3%A9veloppements+limit%C3%A9s+cours+premi%C3%A8re+ann%C3%A9e)
- [YouTube — fonctions hyperboliques](https://www.youtube.com/results?search_query=fonctions+hyperboliques+cosh+sinh+cours)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
