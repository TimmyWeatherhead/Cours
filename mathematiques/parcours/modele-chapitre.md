---
titre: Gabarit de chapitre de maths
niveau: debutant-avance
tags: [parcours, gabarit, rédaction]
ordre: 9
resume: Le squelette Markdown d'un cours de maths, section par section, à copier pour écrire un nouveau chapitre.
---

> Copie le bloc ci-dessous pour écrire un chapitre, puis remplace chaque `[…]`. Les règles détaillées sont dans le [prompt de rédaction](prompt-redaction-cours.md) ; le cours « Algèbre linéaire (F212) » du fil 2 est un exemple complet.
>
> Version du 19 décembre 2026.

---

````markdown
---
titre: [Nom de la notion] ([code de fiche s'il y en a un]) : [ce qu'elle permet de faire]
niveau: [debutant | intermediaire | avance | expert]
classe: [3ème | Seconde | Première | Terminale | BAC+1 | BAC+2 | BAC+3 | BAC+4 | BAC+5]
filiere: [[collège | lycée | BUT | prépa | licence | master | ingénieur]]
tags: [[classe : 3eme | seconde | premiere | terminale | but-gmp | licence | master | ingenieur], [code fiche], [notion], [notion], [application GMP]]
ordre: [N]
resume: [Une ou deux phrases : ce que couvre le cours et à quoi il sert à l'atelier. Exposants en Unicode : x², eⁱᶿ.]
---

> **Fil rouge [N] ([nom du fil])** · **Vient de** : [[cours précédent]]([fichier].md) · [[autre prérequis]](../[autre-fil]/[fichier].md) ([fil N]) · **Sert à** : [[cours suivant]]([fichier].md), [discipline GMP]

> **Programme officiel** · [citation exacte de writing.programmes_by_grade] · [partie du programme]

**À la fin de ce cours, vous saurez :**

- [verbe qui se vérifie : calculer, comparer, repérer…] (exercices [1 et 2]) ;
- […] (exercices [3 et 4]) ;
- […] (exercices [5 à 7]).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie citée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## [Première idée, en une phrase de titre]

[Partir de ce que le lecteur connaît déjà, puis montrer ce qui manque. Un exemple d'atelier. Phrases courtes.]

::: facile

[L'idée en phrases de 15 mots au plus.]

:::

## [Deuxième idée]

[Expliquer avec des mots avant toute formule. Une formule courte peut apparaître, seule sur sa ligne :]

$$[formule]$$

[Dire ce que veut dire chaque terme.]

![1. [Ce que montre le panneau 1, avec les valeurs]. 2. [Ce que montre le panneau 2]](img/[slug]-[nom].svg)

::: facile

[L'idée en phrases de 15 mots au plus.]

:::

## [Troisième idée]

[…]

```mermaid
flowchart TB
    A["[Notion]<br/>[2-3 mots]"] --> B["[Conséquence]<br/>[2-3 mots]"]
    B --> C["[Usage]<br/>[2-3 mots]"]
    A --> D["[Autre usage]<br/>[2-3 mots]"]
```

::: facile

[L'idée en phrases de 15 mots au plus.]

:::

> **À retenir** : [l'image mentale en une ou deux phrases].

# Les formules

## [Formule 1]

[Phrase qui dit d'où vient la formule.]

$$[formule 1]$$

[Ce que veut dire chaque terme ; dans quel cas on l'utilise.]

**Ce que cela représente.** [Lecture géométrique : aire, volume, pente, hypoténuse, direction… Renvoyer aux panneaux du dessin.]

![[Description du dessin avec ses valeurs]](img/[slug]-[nom].svg)

::: demonstration [Titre de la formule]

**Données.** [Les hypothèses, en symboles.]

**On cherche.** [La formule à prouver.]

**Raisonnement.** Démonstration directe : [le chemin en une phrase].

**Étape 1, [nom de l'étape].** [La propriété utilisée.]

$$[égalité en symboles]$$

**Conclusion.** [La formule, avec son unité.]

**Source.** [[auteur, titre, établissement]]([adresse])

:::

## [Formule 2]

[…]

$$[formule 2]$$

**Ce que cela représente.** […]

![[…]](img/[slug]-[nom].svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $[…]$ | […] | […] |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P1["[Prérequis 1]<br/>([code])"] --> N["[Cette notion]<br/>([code])"]
    P2["[Prérequis 2]"] --> N
    N --> E1["[Extension 1]"]
    N --> E2["[Discipline GMP]"]
```

[Paragraphe 1 : ce que les cours précédents donnaient déjà, avec liens, et ce que ce cours ajoute.]

[Paragraphe 2 : où la notion sert ensuite, dans le fil et à l'atelier.]

# Exemple travaillé

**[Question concrète, en titre court.]** [La situation : pièce, montage, mesures, ce qu'on cherche.]

![1. [La situation dessinée]. 2. [Le détail utile au calcul]](img/[slug]-exemple.svg)

**Étape 1, [verbe + objet].** [Ce qu'on fait et pourquoi.]

$$[calcul]$$

**Étape 2, […].** […]

$$[calcul avec fraction, seul sur sa ligne]$$

**Étape 3, vérifier.** [Remplacer, ordre de grandeur, cas particulier.]

$$[vérification] \;✓$$

![[Graphe exact des fonctions utilisées, avec les valeurs du calcul]](img/[slug]-graphe-ex.svg)

**Sur le graphe.** [Ce qu'on voit, relié au calcul : chaque valeur lue sur le graphe est retrouvée par un calcul écrit.]

**Étape 4, interpréter.** [Ce que le résultat veut dire pour la pièce ou la machine.]

# Pièges classiques

> **Piège classique** : [l'erreur]. [Un contre-exemple chiffré qui la montre.] [Comment l'éviter.]

> **Piège n°2** : […]

> **Piège n°3** : […]

> **Piège n°4** : [seulement s'il apporte vraiment quelque chose ; de même pour les suivants]

> **Piège n°5** : […]

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — [Titre]

**Difficulté : 1/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

1. **[Mot-clé de l'étape].** [Ce qu'on fait.]

   $$[calcul]$$

2. **[…].** […]

   $$[calcul]$$

   Vérification : […] ✓.

![[Graphe exact de la correction]](img/[slug]-graphe-ex1.svg)

**Sur le graphe.** […]

::: demonstration

**Données.** [Les données, en symboles.]

**On cherche.** [La grandeur demandée.]

**Raisonnement.** Démonstration directe : [le chemin en une phrase].

**Étape 1, [nom de l'étape].** [La propriété, en symboles ; les nombres seulement à la fin.]

$$[égalité]$$

**Conclusion.** [La réponse, avec son unité.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 2 — [Titre]

**Difficulté : 2/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

[…]

![[Graphe exact de la correction]](img/[slug]-graphe-ex2.svg)

**Sur le graphe.** […]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 3 — [Titre]

**Difficulté : 3/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

[…]

![[Graphe exact de la correction]](img/[slug]-graphe-ex3.svg)

**Sur le graphe.** […]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 4 — [Titre]

**Difficulté : 3/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

[…]

![[Graphe exact de la correction]](img/[slug]-graphe-ex4.svg)

**Sur le graphe.** […]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 5 — [Titre]

**Difficulté : 4/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

[…]

![[Graphe exact de la correction]](img/[slug]-graphe-ex5.svg)

**Sur le graphe.** […]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 6 — [Titre]

**Difficulté : 4/5**

[Énoncé.]

1. [Question.]
2. [Question.]

**Solution**

[…]

![[Graphe exact de la correction]](img/[slug]-graphe-ex6.svg)

**Sur le graphe.** […]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

## Exercice 7 — [Titre] (exercice pivot : [discipline])

**Difficulté : 5/5**

**Énoncé.** [Situation d'atelier réaliste, chiffres plausibles.]

**Rappel.** [La notion empruntée à un autre cours, avec son lien.]

![1. [Dessin de la pièce ou du montage]. 2. [Schéma du calcul]](img/[slug]-[nom-pivot].svg)

1. [Question.]
2. [Question.]
3. [Question de décision : quel réglage, quel outil, la pièce tient-elle ?]

**Solution**

1. **[…].** […]

   $$[…]$$

2. **[…].** […]

3. **[…].** [La décision, et pourquoi.]

![[Graphe exact de la correction]](img/[slug]-graphe-ex7.svg)

**Sur le graphe.** […]

[Une phrase en gras qui dit ce que l'exercice apprend pour le métier.]

::: demonstration

[Même plan que dans l'exercice 1.]

:::

```python run
[Programme utile : autres valeurs, calcul long ou méthode]
```

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. [Question qui se répond par un nombre, un mot ou une phrase.]
2. […]
3. […]
4. […]
5. [Question qui vient d'un cours précédent du fil.]

**Solution**

1. **[Réponse.]** [Une phrase qui explique.] À revoir : [la partie du cours, avec son lien].
2. **[Réponse.]** […] À revoir : […].
3. **[Réponse.]** […] À revoir : […].
4. **[Réponse.]** […] À revoir : […].
5. **[Réponse.]** […] À revoir : […].

## L'essentiel

- [Idée 1, en phrase.]
  - $\boldsymbol{[formule 1]}$
- [Idée 2.]
  - $\boldsymbol{[formule 2]}$
  - $\boldsymbol{[formule 3]}$
- Image mentale : [le dessin à garder en tête].
- En GMP : [les usages].

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| [Action] | [Outil] | [Exemple travaillé, exercice N] |

# Ressources et liens

## Sources du cours

- [[Auteur, titre, établissement]]([adresse]) : preuve « [titre de la preuve] ».

## Vidéos et liens

- [[1 ou 2 vidéos choisies, si elles montrent mieux que le texte]]([adresse])
- [YouTube — [notion], cours et exemples](https://www.youtube.com/results?search_query=[mots+clés])
- [YouTube — [application]](https://www.youtube.com/results?search_query=[mots+clés])
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
````

---

# Rappels de mise en forme

1. **En-tête** : `id` (attribué par le catalogue), `titre`, `niveau`, `classe`, `filiere`, `tags` (la classe en premier), `ordre`, `resume`. Pas de niveau dans le titre, pas de `# Titre` dans le texte.
2. **Sections** : titres `#` pour les grandes sections, `##` pour les sous-parties et les exercices.
3. **Formules** : KaTeX ; fractions en bloc sur leur propre ligne ; une formule par bloc ; formules espacées ; en gras (`\boldsymbol`) et une par ligne dans « Ce qu'il faut retenir ».
4. **Mermaid** : `flowchart TB`, lignes courtes avec `<br/>`, Unicode et pas de KaTeX dans les étiquettes.
5. **Dessins SVG** dans `img/` : fond blanc, texte foncé (`#374151` au plus clair), panneaux numérotés, rien ne se chevauche, flèches de zoom courbes et étiquetées qui pointent vers le centre de la cible sans y entrer, toute valeur affichée calculée dans le texte.
6. **Représentations** : chaque formule importante a son dessin et son paragraphe « Ce que cela représente. »
7. **Graphes exacts** : dans l'exemple travaillé et dans chaque correction, tracés à partir des formules, suivis de « Sur le graphe. »
8. **Callouts** : un `À retenir`, 3 `Piège` au moins et 5 visés. 1 ou 2 vidéos au plus, en liens, en fin de cours.
9. **Python** : blocs ` ```python run ` utiles au lecteur (autres valeurs, calcul long, méthode), annoncés par une phrase.
10. **Exercices** : 7, de difficulté 1 à 5 sans jamais baisser. Une question demande une seule chose et dit ce qu'il faut rendre.
