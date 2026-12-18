---
id: Timmy-PHY-ENE-ECON-001
titre: Formes d'énergie, conversions et chaîne d'énergie
niveau: debutant
classe: 3ème
tags: [3eme, énergie, conversion, chaîne d'énergie, pertes, énergie cinétique, joule]
ordre: 1
resume: L'énergie prend plusieurs formes et passe de l'une à l'autre sans disparaître. Une machine se lit comme une chaîne d'énergie, où chaque bloc perd une partie de l'énergie reçue, surtout en chaleur. La part utile se calcule en pourcentage, et l'énergie cinétique vaut Ec = ½ × m × v².
---

> **Fil rouge 3 (énergie & puissance)** · **Point de départ du fil** · **Vient de** : [mouvements et vitesse moyenne](../fil-2-mouvement/mouvements-vitesse-moyenne.md) (fil 2) · outil maths : [proportionnalité et pourcentages](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [travail d'une force et énergie potentielle](travail-energie.md) (1ère), [puissance et rendement](puissance-rendement.md) (Tle)

> **Programme officiel** · Programme de physique-chimie du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · « L'énergie, ses transferts et ses conversions » : formes d'énergie, transferts, conversions, conservation, énergie cinétique Ec = ½ mv²

# Ce que la notion représente

## Les formes de l'énergie

Une perceuse fait tourner un foret, un pont roulant soulève une charge, un ressort de bride serre une pièce. Pour faire tout cela, il faut de l'**énergie**. L'énergie s'exprime en **joules** (symbole J). Elle se présente sous plusieurs **formes** :

- l'**énergie de position** : celle d'un objet placé en hauteur, comme une charge suspendue au crochet d'un pont roulant ;
- l'**énergie cinétique** : celle d'un objet en mouvement, comme une pièce qui avance sur un convoyeur ou une broche qui tourne ;
- l'**énergie élastique** : celle d'un objet déformé, comme un ressort comprimé ;
- l'**énergie chimique** : celle stockée dans une batterie, dans un carburant ou dans les aliments ;
- l'**énergie électrique** : celle que transporte le courant du réseau de l'atelier ;
- l'**énergie thermique** : celle d'un objet chaud, comme les copeaux qui sortent de la coupe.

![Six formes d'énergie à l'atelier : charge suspendue (position), pièce sur un convoyeur (cinétique), ressort comprimé (élastique), batterie (chimique), câble branché au réseau (électrique), copeaux chauds (thermique)](img/nrj-formes.svg)

L'énergie de position et l'énergie cinétique forment ensemble l'**énergie mécanique** : c'est l'énergie liée à la hauteur et au mouvement d'un objet.

::: facile
L'énergie permet de faire bouger, chauffer ou soulever.
L'énergie se mesure en **joules**, avec le symbole J.
L'énergie a plusieurs formes.
Un objet en hauteur a une énergie de position.
Un objet qui bouge a une énergie cinétique.
Un objet chaud a une énergie thermique.
:::

## Les conversions d'énergie

Une forme d'énergie peut se **convertir** en une autre. Le moteur d'une perceuse reçoit de l'énergie électrique et la convertit en énergie mécanique de rotation. Les freins d'un chariot convertissent son énergie cinétique en énergie thermique : ils chauffent.

L'appareil qui réalise la conversion s'appelle un **convertisseur**. Un moteur électrique, une batterie qui se décharge, une dynamo sont des convertisseurs.

Lors de chaque conversion, l'énergie ne disparaît pas et n'apparaît pas de nulle part : elle **se conserve**. Si une pièce s'arrête, son énergie cinétique n'a pas disparu. Elle a été convertie, le plus souvent en chaleur dans les freins ou par les frottements.

::: facile
L'énergie peut changer de forme : c'est une **conversion**.
Un moteur change l'énergie électrique en mouvement.
Un frein change le mouvement en chaleur.
L'énergie se garde toujours.
Elle change seulement de forme.
:::

## La chaîne d'énergie d'une machine

Pour comprendre une machine, on suit son énergie de bloc en bloc. On dessine sa **chaîne d'énergie** :

- la **source** fournit l'énergie : le réseau électrique, une batterie ;
- le **convertisseur** change sa forme : le moteur ;
- le **transmetteur** la conduit jusqu'à l'outil : un mandrin, une courroie, un réducteur ;
- l'**effecteur** agit sur la matière : le foret, la fraise, le crochet.

![Chaîne d'énergie d'une perceuse : réseau (source), moteur (convertisseur), mandrin (transmetteur), foret (effecteur) ; sous chaque bloc, une flèche de pertes](img/nrj-chaine.svg)

Le même raisonnement s'écrit en schéma-bloc : chaque flèche porte la forme d'énergie qui passe d'un bloc au suivant.

```mermaid
flowchart TB
    S["Réseau<br/>(source)"] -->|"électrique"| M["Moteur<br/>(convertisseur)"]
    M -->|"mécanique"| T["Mandrin<br/>(transmetteur)"]
    T -->|"mécanique"| E["Foret<br/>(effecteur)"]
    M -.->|"pertes"| C["Chaleur, bruit"]
    T -.->|"pertes"| C
    E -.->|"pertes"| C
```

Sous chaque bloc, on dessine une flèche de **pertes**. Aucun bloc ne transmet toute l'énergie qu'il reçoit : le moteur chauffe, les roulements frottent, le foret fait du bruit et produit des copeaux chauds. Ces pertes ne sont pas un détail : la chaleur est souvent la première d'entre elles.

> **À retenir** : une machine se lit comme une chaîne d'énergie, de la source à l'effecteur. L'énergie se conserve, mais à chaque bloc une partie part en pertes, surtout en chaleur.

::: facile
On dessine la machine bloc par bloc : c'est la **chaîne d'énergie**.
La source donne l'énergie.
Le moteur change sa forme.
Le transmetteur la conduit jusqu'à l'outil.
L'outil agit sur la pièce.
Chaque bloc perd un peu d'énergie, surtout en chaleur.
:::

# Les formules

## Le bilan d'énergie d'un bloc

L'énergie se conserve : l'énergie reçue par un bloc se partage entre l'énergie utile qu'il fournit au bloc suivant et les pertes.

$$E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}$$

La **part utile** se calcule comme un pourcentage de l'énergie reçue :

$$\text{part utile} = \frac{E_{\text{utile}}}{E_{\text{reçue}}} \times 100$$

**Ce que cela représente.**

- **Données.** L'énergie reçue par la perceuse, 1000 J, et l'énergie utile qui arrive au foret, 850 J.
- **Méthode.** Les pertes sont la différence : $E_{\text{pertes}} = 1000 - 850 = 150$ J.
- **Résultat.** Sur 100 J reçus, 85 J servent à percer :

  $$\text{part utile} = \frac{850}{1000} \times 100 = 85 \text{ \%}$$

- **Interprétation.** Les 15 % restants partent en chaleur, en bruit et en frottements. Une part utile ne peut jamais dépasser 100 %.

![Barre de 1000 J d'énergie reçue partagée en 850 J utiles (85 %) et 150 J de pertes (15 %)](img/nrj-bilan.svg)

## L'énergie cinétique

L'énergie cinétique d'un objet de masse $m$, qui se déplace à la vitesse $v$, vaut :

$$E_c = \frac{1}{2} \times m \times v^2$$

Les unités sont imposées : la masse en kilogrammes (kg), la vitesse en mètres par seconde (m/s), l'énergie en joules (J).

**Ce que cela représente.**

- **Données.** La masse $m$ de l'objet, en kg, et sa vitesse $v$, en m/s.
- **Méthode.** On élève la vitesse au carré, puis on multiplie par la masse et par $\frac{1}{2}$.
- **Résultat.** $E_c$ est proportionnelle à la masse, mais elle dépend du **carré** de la vitesse : à vitesse doublée, $E_c = \dfrac{1}{2} \times m \times (2 \, v)^2 = 4 \times \dfrac{1}{2} \times m \times v^2$.
- **Interprétation.** Une pièce éjectée deux fois plus vite emporte quatre fois plus d'énergie : c'est pourquoi les carters de protection sont dimensionnés pour la vitesse maximale.

![Trois pièces identiques à v, 2 v et 3 v : énergie cinétique de 1, 4 et 9 unités](img/nrj-ec.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $E_{\text{reçue}}$ | énergie reçue par un bloc, en J | énergie électrique prise au réseau |
| $E_{\text{utile}}$ | énergie fournie au bloc suivant, en J | énergie qui arrive au foret |
| $E_{\text{pertes}}$ | énergie perdue, surtout en chaleur, en J | échauffement du moteur |
| $E_c$ | énergie cinétique, en J | pièce qui avance sur un convoyeur |
| $m$ | masse, en kg | 4 kg pour un carter |
| $v$ | vitesse, en m/s | 0,5 m/s pour un convoyeur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Mouvements et vitesse<br/>(fil 2, 3ème)"] --> N["Formes d'énergie<br/>et conversions (3ème)"]
    P["Pourcentages<br/>(maths, 3ème)"] --> N
    N --> T["Travail d'une force<br/>(1ère)"]
    T --> K["Énergie mécanique<br/>(1ère)"]
    K --> R["Puissance et<br/>rendement (Tle)"]
    R --> B["Bilans de puissance<br/>(BUT)"]
    click V href "../fil-2-mouvement/mouvements-vitesse-moyenne.md"
    click P href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click T href "travail-energie.md"
    click K href "energie-cinetique-potentielle.md"
    click R href "puissance-rendement.md"
    click B href "energetique-bilans-puissance.md"
```

Ce cours est le premier maillon du fil 3. Il donne le vocabulaire qui servira jusqu'au BUT : **formes d'énergie, conversion, chaîne, pertes**. La part utile n'est qu'un [pourcentage](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), et l'énergie cinétique prolonge la notion de [vitesse](../fil-2-mouvement/mouvements-vitesse-moyenne.md) vue dans le fil 2.

En Première, le [travail d'une force](travail-energie.md) chiffre l'énergie transférée quand on pousse ou quand on soulève, et l'[énergie mécanique](energie-cinetique-potentielle.md) suit les échanges entre hauteur et vitesse. En Terminale, la [puissance](puissance-rendement.md) mesure à quel rythme l'énergie passe, et le rendement remplace la part utile. Au BUT, le [bilan de puissance](energetique-bilans-puissance.md) sert à choisir le moteur d'une machine.

# Exemple travaillé

**Une perceuse d'atelier reçoit 1000 J d'énergie électrique pendant une courte séquence de perçage.** Le moteur perd 100 J en chaleur, le mandrin perd 50 J en frottements. On cherche l'énergie qui arrive au foret et la part utile de la perceuse.

**Étape 1, dessiner la chaîne d'énergie.** La source est le réseau, le convertisseur est le moteur, le transmetteur est le mandrin, l'effecteur est le foret. Le moteur et le mandrin ont chacun leur flèche de pertes.

**Étape 2, suivre l'énergie de bloc en bloc.** Le moteur reçoit 1000 J et en perd 100 J. Il fournit au mandrin :

$$1000 - 100 = 900 \text{ J}$$

Le mandrin reçoit 900 J et en perd 50 J. Il fournit au foret :

$$900 - 50 = 850 \text{ J}$$

**Étape 3, calculer la part utile.** On divise l'énergie utile par l'énergie reçue :

$$\frac{850}{1000} \times 100 = 85 \text{ \%}$$

**Étape 4, vérifier le bilan.** Énergie utile plus pertes : $850 + 100 + 50 = 1000$ J. On retrouve l'énergie reçue : rien n'a disparu ✓.

![Flux d'énergie de la perceuse : 1000 J entrent, le moteur perd 100 J, le mandrin 50 J, 850 J arrivent au foret, soit 85 %](img/nrj-graphe-ex.svg)

**Sur le schéma.**

- **La bande bleue.** Sa largeur est proportionnelle à l'énergie qui passe : elle s'amincit à chaque bloc.
- **Les flèches rouges.** Elles représentent les pertes : 100 J sous le moteur, 50 J sous le mandrin.
- **Interprétation.** La largeur de la bande d'arrivée vaut 85 % de celle de départ. On voit d'un coup d'œil quel bloc perd le plus : ici, le moteur.

# Pièges classiques

> **Piège classique** : croire que l'énergie disparaît quand une machine s'arrête. Elle ne disparaît pas : elle a été convertie. Quand une pièce s'arrête sur un convoyeur, son énergie cinétique est devenue de la chaleur, dans les frottements ou dans les freins.

> **Piège n°2** : oublier la chaleur dans la chaîne. Le moteur d'une machine-outil chauffe : c'est souvent la première perte.
>
> Un bilan qui oublie la chaleur ne se referme pas : la somme de l'énergie utile et des pertes doit toujours redonner l'énergie reçue.

> **Piège n°3** : croire qu'une vitesse doublée double l'énergie cinétique. L'énergie cinétique dépend du **carré** de la vitesse : à vitesse doublée, elle est multipliée par 4. Et la vitesse doit être en m/s : 36 km/h font 10 m/s, pas 36.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La chaîne d'énergie d'une visseuse sans fil

**Difficulté : 1/5**

**Énoncé.** Une visseuse sans fil fonctionne sur batterie. Pendant un vissage, la batterie fournit 500 J d'énergie électrique au moteur, qui fournit 400 J d'énergie mécanique à l'embout.

1. Quelle forme d'énergie la batterie stocke-t-elle ? En quelle forme le moteur la convertit-il ?
2. Calculer les pertes du moteur. Sous quelle forme partent-elles ?
3. Calculer la part utile du moteur.

**Solution**

1. **Conversions.** La batterie stocke de l'énergie chimique et fournit de l'énergie électrique ; le moteur la convertit en énergie mécanique.
2. **Pertes.** $500 - 400 = 100$ J, surtout sous forme d'énergie thermique : le moteur chauffe.
3. **Part utile.** $400 / 500 \times 100 = 80$ %.

::: demonstration

**Données.** Énergie électrique reçue par le moteur : 500 J ; énergie mécanique fournie à l'embout : 400 J.

**On cherche.** Les pertes du moteur, puis sa part utile.

**Raisonnement.** Démonstration directe : on applique le bilan d'énergie au moteur, puis on divise l'énergie utile par l'énergie reçue.

**Étape 1, bilan du moteur.** L'énergie reçue se partage entre l'énergie utile et les pertes :

$$E_{\text{pertes}} = E_{\text{reçue}} - E_{\text{utile}} = 500 - 400 = 100 \text{ J}$$

**Étape 2, part utile.**

$$\text{part utile} = \frac{400}{500} \times 100 = 80 \text{ \%}$$

**Vérification.** $400 + 100 = 500$ J : rien n'a disparu.

**Conclusion.** Le moteur perd 100 J en chaleur et transmet 80 % de l'énergie qu'il reçoit.

:::

```python run
RECEIVED_J = 500      # énergie électrique reçue par le moteur, en J
USEFUL_J = 400        # énergie mécanique fournie à l'embout, en J

losses = RECEIVED_J - USEFUL_J
useful_share = USEFUL_J / RECEIVED_J * 100
print(f"pertes du moteur : {losses} J")
print(f"part utile : {useful_share:.0f} %")
print(f"vérification : {USEFUL_J} + {losses} = {USEFUL_J + losses} J")
```

![Exercice 1 : chaîne d'énergie de la visseuse ; la batterie (énergie chimique) fournit 500 J d'énergie électrique au moteur, qui fournit 400 J d'énergie mécanique à l'embout et perd 100 J en chaleur ; part utile 80 %](img/nrj-visseuse.svg)

**Sur le schéma.**

- **Les trois blocs.** La batterie, le moteur et l'embout se suivent comme les maillons d'une chaîne.
- **La flèche rouge.** Elle part du moteur : ce sont les 100 J de chaleur.
- **Interprétation.** Après une longue série de vissages, la visseuse est tiède : c'est la trace des pertes.

## Exercice 2 — L'énergie d'un carter sur le convoyeur

**Difficulté : 2/5**

Un carter de masse 4 kg avance sur un convoyeur à la vitesse de 0,5 m/s.

1. Calculer l'énergie cinétique du carter.
2. Le convoyeur est réglé deux fois plus vite. Calculer la nouvelle énergie cinétique.
3. Par combien l'énergie cinétique a-t-elle été multipliée ?

**Solution**

1. On applique $E_c = \frac{1}{2} \times m \times v^2$ avec $m = 4$ kg et $v = 0{,}5$ m/s :

   $$E_c = \frac{1}{2} \times 4 \times 0{,}5^2 = 2 \times 0{,}25 = 0{,}5 \text{ J}$$

2. La nouvelle vitesse vaut $2 \times 0{,}5 = 1$ m/s :

   $$E_c' = \frac{1}{2} \times 4 \times 1^2 = 2 \text{ J}$$

3. On calcule le quotient des deux énergies :

   $$\frac{E_c'}{E_c} = \frac{2}{0{,}5} = 4$$

   La vitesse a doublé, l'énergie cinétique a été multipliée par 4.

::: demonstration

**Données.** $m = 4$ kg ; $v = 0{,}5$ m/s, puis $v' = 2 \times v = 1$ m/s.

**Énergie cinétique.**

:::: calcul Énergie cinétique du carter
- [3] On écrit la relation de l'énergie cinétique :

  $$E_c = \frac{1}{2} \times m \times v^2$$

- [4] On élève d'abord la vitesse au carré : $v^2 = 0{,}5 \times 0{,}5 = 0{,}25$.
- [4] La moitié de la masse vaut $4 \div 2 = 2$.
- [1] L'énergie cinétique du carter vaut :

  $$E_c = 2 \times 0{,}25 = 0{,}5 \text{ J}$$

::::

**Vitesse doublée.**

:::: calcul Effet d'une vitesse doublée
- [3] On remplace $v$ par $2 \, v$ dans la relation :

  $$E_c' = \frac{1}{2} \times m \times (2 \, v)^2$$

- [4] Le carré d'un produit est le produit des carrés : $(2 \, v)^2 = 2^2 \times v^2 = 4 \, v^2$.
- [2] On fait apparaître l'énergie de départ :

  $$E_c' = 4 \times \frac{1}{2} \times m \times v^2 = 4 \times E_c$$

- [1] Application numérique :

  $$E_c' = 4 \times 0{,}5 = 2 \text{ J}$$

::::

**Conclusion.** Le carter a une énergie cinétique de 0,5 J ; à vitesse doublée, elle passe à 2 J, soit 4 fois plus.

:::

```python run
m = 4      # masse du carter, en kg
v = 0.5    # vitesse du convoyeur, en m/s
Ec = 0.5 * m * v ** 2
Ec_double = 0.5 * m * (2 * v) ** 2
print(f"Ec = {Ec:.2f} J ; vitesse doublée : {Ec_double:.2f} J")
print(f"rapport : {Ec_double / Ec:.0f}")
```

![Courbe Ec = 2 v² pour une pièce de 4 kg : 0,5 J à 0,5 m/s, 2 J à 1 m/s](img/nrj-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne l'énergie cinétique du carter pour chaque vitesse : ce n'est pas une droite.
- **Les deux points bleus.** Ils correspondent aux deux réglages : 0,5 J à 0,5 m/s, puis 2 J à 1 m/s.
- **Interprétation.** La courbe monte de plus en plus vite : chaque augmentation de vitesse coûte de plus en plus d'énergie, et il faudra la dissiper au freinage.

## Exercice 3 — La chaîne d'énergie du convoyeur

**Difficulté : 3/5**

Le moteur d'un convoyeur reçoit 2000 J d'énergie électrique. Il fournit 1800 J d'énergie mécanique à la transmission, qui fournit 1620 J au tapis.

1. Calculer les pertes du moteur, en joules et en pourcentage de l'énergie qu'il reçoit.
2. Calculer les pertes de la transmission, en joules et en pourcentage de l'énergie qu'elle reçoit.
3. Quelle part de l'énergie de départ arrive au tapis ?

**Solution**

1. Le moteur perd $2000 - 1800 = 200$ J. En pourcentage de ce qu'il reçoit :

   $$\frac{200}{2000} \times 100 = 10 \text{ \%}$$

2. La transmission perd $1800 - 1620 = 180$ J. En pourcentage de ce qu'elle reçoit :

   $$\frac{180}{1800} \times 100 = 10 \text{ \%}$$

3. La part utile vaut :

   $$\frac{1620}{2000} \times 100 = 81 \text{ \%}$$

   Chaque bloc garde 90 % de ce qu'il reçoit, et les deux pertes de 10 % ne font pas 20 % de pertes au total, mais 19 %.

::: demonstration

**Données.** $E_{\text{reçue}} = 2000$ J ; sortie du moteur : 1800 J ; sortie de la transmission : 1620 J.

**Pertes du moteur.** On applique le bilan au moteur :

$$E_{\text{pertes}} = E_{\text{reçue}} - E_{\text{utile}} = 2000 - 1800 = 200 \text{ J}$$

En pourcentage de l'énergie reçue par le moteur :

$$\frac{200}{2000} \times 100 = 10 \text{ \%}$$

**Pertes de la transmission.** La transmission reçoit ce que fournit le moteur :

$$E_{\text{pertes}} = 1800 - 1620 = 180 \text{ J}$$

En pourcentage de l'énergie reçue par la transmission :

$$\frac{180}{1800} \times 100 = 10 \text{ \%}$$

**Part utile de la chaîne.**

:::: calcul Part utile du convoyeur
- [3] On divise l'énergie qui arrive au tapis par l'énergie reçue au départ :

  $$\text{part utile} = \frac{1620}{2000} \times 100$$

- [4] On simplifie la fraction par 20, car $1620 = 20 \times 81$ et $2000 = 20 \times 100$ :

  $$\frac{1620}{2000} = \frac{81}{100} = 0{,}81$$

- [4] Autre lecture : chaque bloc garde 90 % de ce qu'il reçoit, et $0{,}9 \times 0{,}9 = 0{,}81$.
- [1] La part utile de la chaîne vaut :

  $$\text{part utile} = 0{,}81 \times 100 = 81 \text{ \%}$$

::::

**Vérification.** $1620 + 200 + 180 = 2000$ J ✓

**Conclusion.** 81 % de l'énergie reçue arrive au tapis ; les pertes valent 380 J, soit 19 %.

:::

```python run
E_recue = 2000        # énergie électrique reçue par le moteur, en J
E_moteur = 1800       # énergie fournie par le moteur, en J
E_tapis = 1620        # énergie fournie au tapis, en J
pertes_moteur = E_recue - E_moteur
pertes_transmission = E_moteur - E_tapis
print(f"moteur : {pertes_moteur} J, soit {pertes_moteur / E_recue * 100:.0f} %")
print(f"transmission : {pertes_transmission} J, soit {pertes_transmission / E_moteur * 100:.0f} %")
print(f"part utile : {E_tapis / E_recue * 100:.0f} %")
```

![Flux d'énergie du convoyeur : 2000 J entrent, le moteur perd 200 J, la transmission 180 J, 1620 J arrivent au tapis, soit 81 %](img/nrj-graphe-ex2.svg)

**Sur le schéma.**

- **Les deux flèches rouges.** Elles ont presque la même largeur : 200 J et 180 J. Chaque bloc perd 10 % de ce qu'il reçoit.
- **La bande d'arrivée.** Elle vaut 81 % de la bande de départ.
- **Interprétation.** Les pourcentages de pertes ne s'additionnent pas : la transmission perd 10 % d'une énergie déjà réduite par le moteur. En Terminale, on dira que les rendements se multiplient.

## Exercice 4 — Le freinage d'un chariot élévateur

**Difficulté : 3/5**

**Énoncé.** Un chariot élévateur chargé a une masse totale de 1200 kg. Il roule à 18 km/h dans une allée de l'entrepôt, puis freine jusqu'à l'arrêt.

1. Convertir la vitesse en m/s.
2. Calculer l'énergie cinétique du chariot.
3. Que devient cette énergie pendant le freinage ?
4. Dans une zone piétonne, la vitesse est limitée à 9 km/h. Calculer l'énergie que les freins doivent alors dissiper, et comparer.

**Solution**

1. **Vitesse.** $18 \div 3{,}6 = 5$ m/s.
2. **Énergie cinétique.** $E_c = 0{,}5 \times 1200 \times 5^2 = 15\,000$ J.
3. **Freinage.** Les freins convertissent ces 15 000 J en énergie thermique : ils chauffent.
4. **À 9 km/h.** $v = 2{,}5$ m/s et $E_c = 0{,}5 \times 1200 \times 2{,}5^2 = 3\,750$ J : quatre fois moins pour une vitesse deux fois plus faible.

::: demonstration

**Données.** $m = 1200$ kg ; $v = 18$ km/h, puis $v' = 9$ km/h.

**On cherche.** L'énergie cinétique du chariot aux deux vitesses.

**Raisonnement.** Démonstration directe : on convertit les vitesses en m/s, puis on applique la relation de l'énergie cinétique.

**Étape 1, conversion.** 1 m/s correspond à 3,6 km/h :

$$v = \frac{18}{3{,}6} = 5 \text{ m/s} \qquad v' = \frac{9}{3{,}6} = 2{,}5 \text{ m/s}$$

**Étape 2, énergie cinétique à 18 km/h.**

$$E_c = \frac{1}{2} \times m \times v^2 = 0{,}5 \times 1200 \times 25 = 15\,000 \text{ J}$$

**Étape 3, énergie cinétique à 9 km/h.**

$$E_c' = 0{,}5 \times 1200 \times 2{,}5^2 = 600 \times 6{,}25 = 3\,750 \text{ J}$$

**Étape 4, comparaison.**

$$\frac{15\,000}{3\,750} = 4$$

**Conclusion.** Le chariot a 15 000 J d'énergie cinétique à 18 km/h, et 3 750 J à 9 km/h : diviser la vitesse par 2 divise l'énergie par 4.

:::

```python run
MASS_KG = 1200
SPEEDS_KMH = (18, 9)
KMH_PER_MS = 3.6


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


energies = []
for speed_kmh in SPEEDS_KMH:
    speed = speed_kmh / KMH_PER_MS
    energy = 0.5 * MASS_KG * speed ** 2
    energies.append(energy)
    print(f"{speed_kmh} km/h = {fr(speed, 1)} m/s : Ec = {fr(energy)} J")
print(f"rapport : {fr(energies[0] / energies[1])}")
```

![Exercice 4 : énergie cinétique du chariot élévateur de 1200 kg en fonction de sa vitesse, Ec = 600 v² ; 3 750 J à 2,5 m/s (9 km/h) et 15 000 J à 5 m/s (18 km/h)](img/nrj-chariot.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne l'énergie cinétique pour chaque vitesse ; elle monte de plus en plus vite.
- **Les deux points.** 3 750 J à 2,5 m/s, puis 15 000 J à 5 m/s : la vitesse double, l'énergie est multipliée par 4.
- **Interprétation.** Rouler moins vite près des piétons réduit beaucoup l'énergie à dissiper : le chariot s'arrête sur une distance bien plus courte.

## Exercice 5 — Remonter la chaîne d'une perceuse à colonne

**Difficulté : 4/5**

**Énoncé.** Pour percer un trou, le foret d'une perceuse à colonne doit recevoir 1440 J d'énergie mécanique. Le moteur transmet 80 % de l'énergie électrique qu'il reçoit ; la transmission par courroie transmet 90 % de l'énergie qu'elle reçoit du moteur.

1. Quelle énergie la courroie doit-elle recevoir du moteur ?
2. Quelle énergie électrique le moteur doit-il recevoir ?
3. Calculer les pertes de chaque bloc et vérifier le bilan.
4. Calculer la part utile de toute la chaîne.

**Solution**

1. **Courroie.** Elle transmet 90 % de ce qu'elle reçoit : $0{,}9 \times E = 1440$, donc $E = 1440 / 0{,}9 = 1600$ J.
2. **Moteur.** De même, $0{,}8 \times E = 1600$, donc $E = 1600 / 0{,}8 = 2000$ J.
3. **Pertes.** Moteur : $2000 - 1600 = 400$ J ; courroie : $1600 - 1440 = 160$ J. Bilan : $1440 + 400 + 160 = 2000$ J.
4. **Part utile.** $1440 / 2000 \times 100 = 72$ %, c'est-à-dire $0{,}8 \times 0{,}9 = 0{,}72$.

::: demonstration

**Données.** Énergie utile au foret : 1440 J ; le moteur transmet 80 % de ce qu'il reçoit, la courroie 90 %.

**On cherche.** L'énergie électrique à fournir au moteur.

**Raisonnement.** Démonstration directe : on remonte la chaîne depuis le foret, en écrivant pour chaque bloc une équation du premier degré, que l'on résout.

**Étape 1, la courroie.** Elle reçoit une énergie $E_1$ et en transmet 90 % :

$$0{,}9 \times E_1 = 1440$$

On divise les deux membres par 0,9 :

$$E_1 = \frac{1440}{0{,}9} = 1600 \text{ J}$$

**Étape 2, le moteur.** Il reçoit une énergie $E_0$ et en transmet 80 %, soit les 1600 J de la courroie :

$$0{,}8 \times E_0 = 1600 \qquad E_0 = \frac{1600}{0{,}8} = 2000 \text{ J}$$

**Étape 3, pertes.** Moteur : $2000 - 1600 = 400$ J ; courroie : $1600 - 1440 = 160$ J.

**Vérification.** $1440 + 400 + 160 = 2000$ J : le bilan se referme.

**Étape 4, part utile.**

$$\text{part utile} = \frac{1440}{2000} \times 100 = 72 \text{ \%}$$

**Conclusion.** Le moteur doit recevoir 2000 J ; la chaîne transmet 72 % de cette énergie au foret.

:::

```python run
USEFUL_AT_DRILL_J = 1440   # énergie mécanique nécessaire au foret, en J
MOTOR_SHARE = 0.80         # part transmise par le moteur
BELT_SHARE = 0.90          # part transmise par la courroie

belt_input = USEFUL_AT_DRILL_J / BELT_SHARE
motor_input = belt_input / MOTOR_SHARE
motor_losses = motor_input - belt_input
belt_losses = belt_input - USEFUL_AT_DRILL_J
print(f"courroie : reçoit {belt_input:.0f} J ; moteur : reçoit {motor_input:.0f} J")
print(f"pertes : moteur {motor_losses:.0f} J, courroie {belt_losses:.0f} J")
print(f"bilan : {USEFUL_AT_DRILL_J + motor_losses + belt_losses:.0f} J")
print(f"part utile : {USEFUL_AT_DRILL_J / motor_input * 100:.0f} %")
```

![Exercice 5 : flux d'énergie de la perceuse à colonne ; 2000 J entrent dans le moteur, qui perd 400 J ; la courroie reçoit 1600 J et perd 160 J ; 1440 J arrivent au foret, soit 72 %](img/nrj-perceuse.svg)

**Sur le schéma.**

- **La bande bleue.** On la lit de droite à gauche pour remonter la chaîne : 1440 J, puis 1600 J, puis 2000 J.
- **Les flèches rouges.** 400 J sous le moteur, 160 J sous la courroie.
- **Interprétation.** Pour connaître ce qu'il faut fournir, on part de ce que l'effecteur doit recevoir et on divise par la part transmise de chaque bloc.

## Exercice 6 — Le pont roulant

**Difficulté : 4/5**

Le pont roulant de l'atelier soulève une charge. Pendant la montée, le moteur reçoit 12 000 J d'énergie électrique. Il perd 1 800 J en chaleur. Le réducteur et le tambour perdent ensuite 1 020 J en frottements. Le reste est stocké par la charge sous forme d'énergie de position.

![Pont roulant : chariot portant le moteur, le réducteur et le tambour ; le câble soulève la charge au-dessus du sol](img/nrj-montage.svg)

1. Dessiner la chaîne d'énergie du pont roulant : source, convertisseur, transmetteur, effecteur.
2. Calculer l'énergie stockée par la charge.
3. Calculer la part utile du pont roulant.
4. La charge est ensuite redescendue lentement, retenue par le frein du moteur. Que devient son énergie de position ?

**Solution**

1. La source est le réseau électrique. Le convertisseur est le moteur : il convertit l'énergie électrique en énergie mécanique. Le transmetteur est l'ensemble réducteur, tambour et câble. L'effecteur est le crochet qui soulève la charge. Le moteur perd de l'énergie en chaleur, le réducteur en frottements.

2. Le moteur fournit $12\,000 - 1\,800 = 10\,200$ J au réducteur, qui en transmet $10\,200 - 1\,020 = 9\,180$ J à la charge. La charge stocke **9 180 J** d'énergie de position.

3. La part utile vaut :

   $$\frac{9\,180}{12\,000} \times 100 = 76{,}5 \text{ \%}$$

4. L'énergie de position ne disparaît pas. Pendant la descente, le frein la convertit en énergie thermique : il chauffe. Un pont roulant récent peut aussi renvoyer une partie de cette énergie vers le réseau, en faisant fonctionner son moteur en générateur.

::: demonstration

**Données.** $E_{\text{reçue}} = 12\,000$ J ; pertes du moteur : 1 800 J ; pertes du réducteur : 1 020 J.

**Énergie fournie par le moteur.** On applique le bilan au moteur :

$$E_{\text{moteur}} = 12\,000 - 1\,800 = 10\,200 \text{ J}$$

**Énergie stockée par la charge.** On applique le bilan au réducteur, qui reçoit ce que fournit le moteur :

$$E_{\text{position}} = 10\,200 - 1\,020 = 9\,180 \text{ J}$$

**Part utile.**

:::: calcul Part utile du pont roulant
- [3] On divise l'énergie stockée par l'énergie reçue :

  $$\text{part utile} = \frac{9\,180}{12\,000} \times 100$$

- [4] On effectue la division : $9\,180 \div 12\,000 = 0{,}765$.
- [4] On multiplie par 100 pour passer au pourcentage : $0{,}765 \times 100 = 76{,}5$.
- [1] La part utile du pont roulant vaut :

  $$\text{part utile} = 76{,}5 \text{ \%}$$

::::

**Vérification.** $9\,180 + 1\,800 + 1\,020 = 12\,000$ J ✓

**Conclusion.** La charge stocke 9 180 J ; le pont roulant transmet 76,5 % de l'énergie qu'il reçoit.

:::

```python run
E_recue = 12000          # énergie électrique reçue, en J
pertes_moteur = 1800     # chaleur du moteur, en J
pertes_reducteur = 1020  # frottements du réducteur et du tambour, en J
E_moteur = E_recue - pertes_moteur
E_position = E_moteur - pertes_reducteur
print(f"sortie du moteur : {E_moteur} J ; énergie de position : {E_position} J")
print(f"part utile : {E_position / E_recue * 100:.1f} %")
print(f"bilan : {E_position + pertes_moteur + pertes_reducteur} J")
```

![Flux d'énergie du pont roulant : 12 000 J entrent, le moteur perd 1 800 J, le réducteur 1 020 J, 9 180 J sont stockés, soit 76,5 %](img/nrj-graphe-ex3.svg)

**Sur le schéma.**

- **La flèche sous le moteur.** C'est la plus large : la chaleur du moteur est la première perte, 1 800 J.
- **La bande d'arrivée.** Elle représente l'énergie de position stockée par la charge : 9 180 J, soit 76,5 %.
- **Interprétation.** Pour améliorer le pont roulant, on agit d'abord sur le moteur. En Première, on calculera cette énergie de position à partir de la masse et de la hauteur, avec le [travail du poids](travail-energie.md).

## Exercice 7 — L'autonomie d'un chariot autoguidé (exercice pivot : choisir un moteur)

**Difficulté : 5/5**

**Énoncé.** Un chariot autoguidé transporte des bacs entre deux postes de l'atelier. Sa batterie stocke 1 800 000 J. Pour la préserver, on n'en utilise que 80 % avant chaque recharge. Chaque trajet demande 6 000 J d'énergie mécanique aux roues. Avec le moteur actuel, la chaîne batterie-moteur-roues transmet 75 % de l'énergie de la batterie. L'équipe doit faire 200 trajets entre deux recharges. Un moteur à haut rendement porterait la part utile de la chaîne à 85 %.

![Exercice 7 : chaîne d'énergie du chariot autoguidé ; batterie de 1 800 000 J dont 80 % utilisables, moteur, roues ; 6 000 J utiles par trajet ; part utile 75 % avec le moteur actuel, 85 % avec le moteur à haut rendement](img/nrj-agv.svg)

**Rappel.** [Prendre un pourcentage](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md), c'est multiplier par un coefficient : 80 % de 1 800 000 J, c'est $0{,}80 \times 1\,800\,000$.

**Rappel.** [Résoudre une équation du premier degré](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : si $0{,}75 \times E = 6\,000$, on divise les deux membres par 0,75.

1. Quelle énergie de la batterie peut-on utiliser entre deux recharges ?
2. Avec le moteur actuel, quelle énergie la batterie fournit-elle pour un trajet ? Combien de trajets le chariot peut-il faire ?
3. Reprendre la question 2 avec le moteur à haut rendement.
4. Faut-il changer le moteur ?

**Solution**

1. **Énergie utilisable.** $0{,}80 \times 1\,800\,000 = 1\,440\,000$ J.
2. **Moteur actuel.** $0{,}75 \times E = 6\,000$ donne $E = 8\,000$ J par trajet, soit $1\,440\,000 / 8\,000 = 180$ trajets : il en manque 20.
3. **Haut rendement.** $0{,}85 \times E = 6\,000$ donne $E \approx 7\,059$ J par trajet, soit $1\,440\,000 / 7\,059 \approx 204$ trajets.
4. **Choix.** Seul le moteur à haut rendement atteint les 200 trajets demandés.

**Décision : remplacer le moteur par le modèle à haut rendement ; le chariot passe de 180 à 204 trajets entre deux recharges, au-delà des 200 demandés.**

::: demonstration

**Données.** Batterie : 1 800 000 J, dont 80 % utilisables ; 6 000 J utiles par trajet ; part utile de la chaîne : 75 %, ou 85 % avec le nouveau moteur ; besoin : 200 trajets.

**On cherche.** Le nombre de trajets possibles avec chaque moteur.

**Raisonnement.** Démonstration directe : on calcule l'énergie utilisable, puis l'énergie que la batterie fournit pour un trajet, en remontant la chaîne ; le nombre de trajets est le quotient des deux.

**Étape 1, énergie utilisable.**

$$E_{\text{utilisable}} = 0{,}80 \times 1\,800\,000 = 1\,440\,000 \text{ J}$$

**Étape 2, énergie par trajet avec le moteur actuel.** La chaîne transmet 75 % de l'énergie $E$ fournie par la batterie :

$$0{,}75 \times E = 6\,000 \qquad E = \frac{6\,000}{0{,}75} = 8\,000 \text{ J}$$

**Étape 3, nombre de trajets.**

$$\frac{1\,440\,000}{8\,000} = 180 \text{ trajets}$$

**Étape 4, moteur à haut rendement.**

$$E' = \frac{6\,000}{0{,}85} \approx 7\,059 \text{ J} \qquad \frac{1\,440\,000}{7\,059} \approx 204 \text{ trajets}$$

**Conclusion.** Le moteur actuel permet 180 trajets, moins que les 200 demandés ; le moteur à haut rendement en permet 204.

:::

```python run
BATTERY_J = 1_800_000      # énergie stockée dans la batterie, en J
USABLE_SHARE = 0.80        # part utilisée avant recharge
USEFUL_PER_TRIP_J = 6_000  # énergie mécanique utile par trajet, en J
TRIPS_NEEDED = 200
CHAIN_SHARES = {"moteur actuel": 0.75, "moteur à haut rendement": 0.85}


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


usable = USABLE_SHARE * BATTERY_J
print(f"énergie utilisable : {fr(usable)} J")
for name, share in CHAIN_SHARES.items():
    per_trip = USEFUL_PER_TRIP_J / share
    # nombre entier de trajets ; on arrondit d'abord pour éviter une erreur d'arrondi des flottants
    trips = int(round(usable * share) // USEFUL_PER_TRIP_J)
    verdict = "suffit" if trips >= TRIPS_NEEDED else "ne suffit pas"
    print(f"{name} : {fr(per_trip)} J par trajet, {trips} trajets ({verdict})")
```

![Exercice 7 : nombre de trajets entre deux recharges selon la part utile de la chaîne, de 60 % à 100 % ; 180 trajets à 75 % (moteur actuel), 204 trajets à 85 % (moteur à haut rendement) ; objectif de 200 trajets](img/nrj-agv-graphe.svg)

**Sur le graphe.**

- **La droite bleue.** Le nombre de trajets est proportionnel à la part utile de la chaîne : 240 trajets pour 100 %.
- **Le point orange.** Le moteur actuel, à 75 %, permet 180 trajets, sous la ligne rouge.
- **Le point vert.** Le moteur à haut rendement, à 85 %, permet 204 trajets, au-dessus de la ligne rouge.
- **Interprétation.** Gagner 10 points de part utile donne 24 trajets de plus sans changer de batterie.

# Ce qu'il faut retenir

- L'énergie s'exprime en joules (J) et prend plusieurs formes : de position, cinétique, élastique, chimique, électrique, thermique.
- L'énergie se conserve : elle se convertit d'une forme en une autre, elle ne disparaît pas.
- Une machine se lit comme une chaîne d'énergie : source, convertisseur, transmetteur, effecteur, avec des pertes à chaque bloc.
  - $\boldsymbol{E_{\text{reçue}} = E_{\text{utile}} + E_{\text{pertes}}}$
  - $\boldsymbol{\text{part utile} = \dfrac{E_{\text{utile}}}{E_{\text{reçue}}} \times 100}$
- L'énergie cinétique dépend du carré de la vitesse : à vitesse doublée, elle est multipliée par 4.
  - $\boldsymbol{E_c = \dfrac{1}{2} \times m \times v^2}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Nommer une forme d'énergie | position, cinétique, élastique, chimique, électrique, thermique | Ce que la notion représente |
| Lire une machine | chaîne : source, convertisseur, transmetteur, effecteur | Ce que la notion représente |
| Trouver les pertes d'un bloc | $E_{\text{pertes}} = E_{\text{reçue}} - E_{\text{utile}}$ | Les formules |
| Donner la part utile | $E_{\text{utile}} / E_{\text{reçue}} \times 100$ | Exemple travaillé |
| Lire les conversions d'une machine | forme reçue, forme fournie, pertes en chaleur | Exercice 1 |
| Calculer une énergie cinétique | $E_c = \frac{1}{2} \times m \times v^2$, $v$ en m/s | Exercice 2 |
| Enchaîner deux blocs | on suit l'énergie bloc par bloc | Exercice 3 |
| Comparer deux vitesses de freinage | $E_c$ à chaque vitesse, $v$ en m/s | Exercice 4 |
| Retrouver l'énergie à fournir | diviser par la part transmise de chaque bloc | Exercice 5 |
| Vérifier un bilan | utile + pertes = reçue | Exercice 6 |
| Compter des cycles sur une batterie | énergie utilisable / énergie par cycle | Exercice 7 |

# Ressources et liens

- [Vidéos : les formes et les conversions d'énergie, 3ème (YouTube)](https://www.youtube.com/results?search_query=formes+et+conversions+d%27%C3%A9nergie+3%C3%A8me)
- [Vidéos : la chaîne d'énergie d'un objet technique (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+d%27%C3%A9nergie+3%C3%A8me)
- [Vidéos : l'énergie cinétique, 3ème (YouTube)](https://www.youtube.com/results?search_query=%C3%A9nergie+cin%C3%A9tique+3%C3%A8me)
- [Vidéos : la conservation de l'énergie (YouTube)](https://www.youtube.com/results?search_query=conservation+de+l%27%C3%A9nergie+3%C3%A8me)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
