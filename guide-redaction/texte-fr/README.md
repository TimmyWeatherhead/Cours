# Agent texte français

L'agent texte français relit chaque cours comme un correcteur professionnel. Il vérifie l'orthographe, l'usage, la typographie, les sigles et le registre. Pour les lecteurs reconnus par la MDPH, il contrôle aussi le texte facile à lire.

Il est inscrit au registre des agents, `tools/agents.json`, sous l'identifiant `texte-fr`. Ses règles sont dans `tools/format-rules.json`, section `french_text`.

## Sa place parmi les agents

1. **Agent prof** (3 passes) : programme officiel, ton, vocabulaire, démonstrations.
2. **Agent des sources officielles** (1 passe) : textes officiels cités, à jour.
3. **Agent humaniseur** (3 passes) : rythme, transitions, tics d'IA retirés.
4. **Agent texte français** (3 passes) : orthographe, typographie, sigles, lecteur.
5. **Vérificateurs** (calcul littéral, puis Python).

Il corrige après le prof, l'agent des sources et le humaniseur sans qu'ils repassent (`amends`). Les vérificateurs corrigent après lui sans qu'il repasse. Il ne change jamais le sens : formules, nombres, code, liens et titres restent identiques (`keeps_invariants`).

## Les deux profils

| Profil | Lecteur | Repères | Contrôles |
|---|---|---|---|
| `standard` | élève ou professionnel, lecteur indépendant | niveau B2 du CECRL | typographie, orthographe d'usage, anglicismes, registre, sigles |
| `accessible` | lecteur reconnu par la MDPH (handicap intellectuel, troubles dys, illettrisme) ou qui lit difficilement | niveau A2 du CECRL, degré 3 de l'ANLCI | typographie, orthographe, puis règles du facile à lire |

**Degrés de l'ANLCI** (cadre national de référence) : 1 repères structurants ; 2 compétences fonctionnelles pour la vie courante (phrases simples) ; 3 compétences pour agir dans des situations variées (textes courts) ; 4 compétences qui renforcent l'autonomie (fin de scolarité obligatoire). Le texte facile vise le degré 3 : un texte court, des phrases simples.

**Facile à lire et à comprendre.** Le guide suisse « Langue facile à lire » place le FALC au niveau A2 du CECRL, et rappelle deux règles : un texte FALC est relu par des lecteurs concernés, et le logo FALC ne doit pas être mis sur un texte écrit par une IA. Le site parle donc de texte « facile à lire », sans le logo, tant qu'aucun lecteur concerné ne l'a relu.

## Les trois passes

- **Passe 1, orthographe et usage.** Chaque mot douteux vérifié dans le TLFi (portail du CNRTL), Le Robert ou Larousse. Fautes d'usage, accords, anglicismes et registre familier corrigés.
- **Passe 2, typographie et sigles.** Espaces avant « : ; ! ? », guillemets « », capitales accentuées, ligature œ, points de suspension. Chaque sigle développé à sa première apparition.
- **Passe 3, lecteur.** Le texte relu pour son lecteur. Le texte facile contrôlé au profil `accessible`. Invariants comparés avec `python3 tools/humanizer.py --compare`.

## Le texte facile à lire dans les cours

Choix de Timmy (2026-12-06) : le texte facile à lire d'une section est écrit dans le même fichier que le cours, dans un bloc :

```markdown
::: facile
Un nombre complexe est un **point** du plan.
Les lettres $a$ et $b$ sont 2 nombres réels.
:::
```

- Le bloc se place à la fin de la section qu'il explique. Il garde le vocabulaire du cours (« partie réelle ») et ses formules simples.
- Le site l'affiche replié sous « Facile à lire » ; le lecteur l'ouvre s'il en a besoin.
- `check_format.py` relit chaque bloc de **tous** les cours au profil `accessible` (`facile-phrase`, `facile-sigle`…) ; un bloc vide ou jamais refermé est une erreur `facile-bloc`.
- Le bloc n'est pas un invariant du cours (`humanizer.invariants_skip_blocks`) : l'ajouter ou le reprendre ne change pas le sens du cours.

## Les outils

```bash
python3 tools/check_french.py mathematiques/fil-3-trigonometrie/nombres-complexes.md
python3 tools/check_french.py --profil accessible texte-facile.md
python3 tools/agent_pass.py texte-fr mathematiques/fil-3-trigonometrie/nombres-complexes.md "Passe 1 : …"
```

## Ce que vérifie `check_format.py`

Pour les dossiers de `french_text.folders`, au profil `standard` :

| Code | Gravité | Règle | Source |
|---|---|---|---|
| `typo-espace` | erreur | une espace avant « : ; ! ? » et dans les guillemets « » | Imprimerie nationale, OQLF |
| `typo-guillemets` | erreur | pas de guillemets droits " dans le texte | Imprimerie nationale |
| `typo-majuscule` | erreur | capitales accentuées (État, À partir, Équation) | Imprimerie nationale, Académie française |
| `typo-ligature` | erreur | œ dans cœur, œuvre, nœud, œil, manœuvre | TLFi |
| `typo-points` | avertissement | « … » plutôt que « ... » | Imprimerie nationale |
| `orthographe` | erreur | fautes d'usage (« quelque soit », « pallier à », « malgré que »…) | TLFi, Robert, Larousse |
| `anglicisme` | avertissement | impacter, deadline, feedback, réaliser que… | Larousse, FranceTerme |
| `registre` | avertissement | mots familiers (truc, super, maths…) | Robert, Larousse |
| `sigle` | avertissement | sigle développé à sa première apparition | usage éditorial |
| `agents` | erreur | les 3 passes de l'agent, après celles du prof, des sources et du humaniseur | registre |
| `sens-modifie` | erreur | invariants identiques d'une passe à l'autre | registre |

Au profil `accessible` (texte facile) :

| Code | Gravité | Règle |
|---|---|---|
| `facile-phrase` | erreur | au plus 15 mots par phrase, une idée par phrase |
| `facile-italique` | erreur | pas d'italique (lecteurs dyslexiques) ; le gras marque l'important |
| `facile-sigle` | erreur | chaque sigle expliqué dans le texte facile lui-même |
| `facile-negation` | avertissement | forme affirmative |
| `facile-passif` | avertissement | voix active : dire qui fait l'action |
| `facile-subjonctif` | avertissement | pas de subjonctif |
| `facile-nombre` | avertissement | nombres en chiffres |
| `facile-ponctuation` | avertissement | pas de point-virgule ni de longue parenthèse |
| `facile-lisibilite` | avertissement | lisibilité de Kandel et Moles au moins 70 sur un passage d'au moins 20 mots |
| `facile-bloc` | erreur | bloc « ::: facile » refermé par « ::: » et non vide |

Les textes imposés par d'autres règles (`french_text.imposed_from` : lien de l'annuaire, titres des pièges) ne sont pas relus : une correction se fait dans la règle elle-même.

## Sources

Dictionnaires et ressources de la langue : [CNRTL et TLFi](https://www.cnrtl.fr/) (le TLFi est un des dictionnaires du portail CNRTL), [Le Robert](https://dictionnaire.lerobert.com/), [Larousse](https://www.larousse.fr/), [ORTOLANG](https://www.ortolang.fr/fr/accueil/ortolang/), [Défense de la langue française, Suisse](https://web.archive.org/web/20260816233440/https://www.dlf-suisse.ch/Liens/Liens-utiles/Langue-francaise-ressources-linguistiques), [ressources linguistiques du Québec](https://www.quebec.ca/culture/ressources-linguistiques), [organismes de la langue française](https://languedutravail.org/organismes-langue-francaise-fr), [ministère de la Culture, langues et numérique](https://www.culture.gouv.fr/thematiques/langue-francaise-et-langues-de-france/agir-pour-les-langues/innover-dans-le-domaine-des-langues-et-du-numerique), [corpus du français (UF)](https://guides.uflib.ufl.edu/frenchlinguistics/corpora).

Niveaux et lecteurs : [CECRL, Conseil de l'Europe](https://rm.coe.int/cadre-europeen-commun-de-reference-pour-les-langues-apprendre-enseigne/16802fc3a8), [diplôme de compétence en langue](https://www.education.gouv.fr/le-diplome-de-competence-en-langue-dcl-2978), [ANLCI](https://www.illettrisme.org/), [les 4 degrés d'illettrisme](https://parlera.fr/wp/ressources/publics-francophones/les-4-degres-dillettrisme/), [degrés de maîtrise des compétences clés (AKTO)](https://www.akto.fr/content/uploads/2021/01/Les-differents-degres-de-maitrise-des-competences-cles.pdf), [réseau des CRIA](https://reseau-cria.fr/reseau-national/).

Facile à lire : [guide « Langue facile à lire », Bureau fédéral de l'égalité pour les personnes handicapées](https://www.ebgb.admin.ch/dam/fr/sd-web/ZHKNDzIYahOc/Guide%20langue%20facile%20%C3%A0%20lire.pdf), [accessibilité des documents, info.gouv.fr](https://www.info.gouv.fr/accessibilite/accessibilite-des-documents-cap-sur-l-information-pour-tous).

Autres sources données par Timmy, à relire : [LAMPEA](https://lampea.cnrs.fr/spip.php?article543), [HAL halshs-00141265](https://shs.hal.science/halshs-00141265) (accès automatique refusé), [Réseau Prisme, fiche CNRTL](https://www.documentation-sociale.org/base-site-web/278/), [centre de ressources en langues, université Côte d'Azur](https://univ-cotedazur.fr/formation/reussir-ses-etudes/scl/crl), [TLFi et CNRTL, French Stack Exchange](https://french.stackexchange.com/questions/46593/les-sigles-tlfi-et-cnrtl-sont-ils-interchangeables-pour-d%C3%A9signer-le-dict), [unité ULB719](https://web.archive.org/web/20250712040245/https://cvchercheurs.ulb.ac.be/Site/unite/ULB719.php).
