---
titre: La Programmation Orientée Objet en Python
tags: [python, poo, classes, héritage, encapsulation]
niveau: debutant
ordre: 1
resume: Classes, héritage, encapsulation, typage et injection de dépendance.
---

- [1. La Programmation Orientée Objet (POO) en Python](#1-la-programmation-orientée-objet-poo-en-python)
  - [1.1. Liens vers des Cours](#11-liens-vers-des-cours)
    - [1.1.1. Général](#111-général)
    - [1.1.2. Classe](#112-classe)
  - [1.2. Introduction à la Programmation Orientée Objet (POO)](#12-introduction-à-la-programmation-orientée-objet-poo)
    - [1.2.1. Les Classes et Objets](#121-les-classes-et-objets)
      - [1.2.1.1. Mots clés pour les classes en PYthon](#1211-mots-clés-pour-les-classes-en-python)
      - [1.2.1.2. Décorateur de méthode de classe](#1212-décorateur-de-méthode-de-classe)
    - [1.2.2. Héritage et Polymorphisme](#122-héritage-et-polymorphisme)
      - [1.2.2.1. Mots clés **super** pour les classes en PYthon](#1221-mots-clés-super-pour-les-classes-en-python)
      - [1.2.2.2. Constructeur multiple](#1222-constructeur-multiple)
    - [1.2.3. Encapsulation](#123-encapsulation)
      - [1.2.3.1. Décorateur @property](#1231-décorateur-property)
    - [1.2.4. Abstraction](#124-abstraction)
    - [1.2.5. Méthodes de Classe vs méthode d'Instance](#125-méthodes-de-classe-vs-méthode-dinstance)
    - [1.2.6. Surcharge des Opérateurs](#126-surcharge-des-opérateurs)
    - [1.2.7. Les Méthodes Magiques](#127-les-méthodes-magiques)
    - [1.2.8. Le Design Pattern Singleton](#128-le-design-pattern-singleton)
  - [1.3. Bonnes Pratiques de la POO en Python](#13-bonnes-pratiques-de-la-poo-en-python)
  - [1.4. Typage statique](#14-typage-statique)
    - [1.4.1. Utilisation des Annotations de Type (Type Hinting)](#141-utilisation-des-annotations-de-type-type-hinting)
    - [1.4.2. Vérifications Manuelles des Types dans le Constructeur](#142-vérifications-manuelles-des-types-dans-le-constructeur)
    - [1.4.3. Utilisation de la Bibliothèque pydantic](#143-utilisation-de-la-bibliothèque-pydantic)
    - [1.4.4. Utilisation des Propriétés pour Valider le Type](#144-utilisation-des-propriétés-pour-valider-le-type)
    - [1.4.5. Utilisation des dataclasses avec **post\_init**](#145-utilisation-des-dataclasses-avec-post_init)
    - [1.4.6. Conclusion](#146-conclusion)
  - [1.5. Afficher les attribus d'une instance](#15-afficher-les-attribus-dune-instance)
    - [1.5.1. Utilisation de **vars()**](#151-utilisation-de-vars)
    - [1.5.2. Accès direct avec `__dict__`](#152-accès-direct-avec-__dict__)
    - [1.5.3. Utilisation de **dir()**](#153-utilisation-de-dir)
    - [1.5.4. Lister les Attributs sans les Méthodes](#154-lister-les-attributs-sans-les-méthodes)
    - [1.5.5. Conclusion {#conclusion}](#155-conclusion-conclusion)
- [Injection de dépendance sans bibliothèque](#injection-de-dépendance-sans-bibliothèque)
  - [Exemple de base d'injection de dépendance](#exemple-de-base-dinjection-de-dépendance)
  - [Version avec injection de dépendance](#version-avec-injection-de-dépendance)
  - [Avantages de cette approche:](#avantages-de-cette-approche)
  - [Conclusion](#conclusion)
  - [arguments d'un constructeur optionnels](#arguments-dun-constructeur-optionnels)
  - [Utilisation de valeurs par défaut](#utilisation-de-valeurs-par-défaut)
  - [Utilisation de None pour indiquer une absence de valeur](#utilisation-de-none-pour-indiquer-une-absence-de-valeur)
  - [Utilisation d'arguments nommés avec \*\*kwargs](#utilisation-darguments-nommés-avec-kwargs)
  - [Utilisation de dataclass pour des arguments optionnels (Python 3.7+)](#utilisation-de-dataclass-pour-des-arguments-optionnels-python-37)
  - [Résumé](#résumé)

# 1. La Programmation Orientée Objet (POO) en Python

## 1.1. Liens vers des Cours

### 1.1.1. Général

-   [Documentation officielle](https://docs.python.org/3/index.html)
-   [pythonpool](https://www.pythonpool.com/)
-   [gayerie.dev - Python
    3.X](https://gayerie.dev/docs/python/index.html)
-   [Apprendre Python -
    diveintopython](https://diveintopython.org/fr/learn)

### 1.1.2. Classe

-   [Tutoriel officiel sur la POO en
    Python](https://docs.python.org/fr/3/tutorial/classes.html)
-   [Guide complet sur la POO en Python - Real
    Python](https://realpython.com/python3-object-oriented-programming/)
-   [Python Programming/Classes -
    Wikibooks](https://en.wikibooks.org/wiki/Python_Programming/Classes)
-   [Encapsulation -
    Python](https://pythonforge.com/attributs-et-methodes-prives/)
:::

## 1.2. Introduction à la Programmation Orientée Objet (POO)

La programmation orientée objet (POO) est un paradigme de programmation
basé sur la conception de logiciels en termes d\'objets, qui sont des
instances de classes. En Python, la POO permet une approche plus
modulaire, réutilisable et facile à maintenir. Ce cours va explorer des
concepts avancés de la POO avec des exemples pratiques et les meilleures
pratiques.
:::

### 1.2.1. Les Classes et Objets

Les classes sont des modèles à partir desquels les objets sont créés.
Chaque objet est une instance d\'une classe. Commençons par la
définition d\'une classe simple en Python.

Exemple : Classe de base

``` python
class MaClasse:
    pass

monInstance = MaClasse()
monInstance.attribut1 = "valeur1"
monInstance.attribut2 = 123

print(monInstance.attribut2) #123
print(monInstance.__dict__) # {'attribut1': 'valeur1', 'attribut2': 123}
```

Ci-dessus une classe à laquelle les attributs sont définis à la volé

``` python
class Animal:

    nbAnimal = 0
    def __init__(self, nom, espece):
        self.nom = nom
        self.espece = espece
        self.compteAnimal()

    def se_deplacer(self):
        print(f"{self.nom} se déplace.")
    
    @staticmethod
    def estAnimal():
        print("Est un animal")

    @classmethod
    def compteAnimal(cls):
        cls.nbAnimal +=1
```

``` python
chat = Animal("Félix", "Chat")
chat.se_deplacer()  # Félix se déplace.
chat.estAnimal() # Est un animal
print(Animal.nbAnimal)
chat2 = Animal("Gribouille", "Chat")
print(Animal.nbAnimal)

chat.nouvelAttribut = "je n'aime pas les chiens"
print(chat.nouvelAttribut)
# Félix se déplace.
# Est un animal
# 1
# 2
# je n'aime pas les chiens
```

-   `__Init__` : ce qui se passe à l'instanciation de la classe, la
    méthode se nomme le **CONSTRUCTEUR**

-   Remarque sur le processus d\'intanciation d\'une classe en python :

    -   Lorsque vous créez une instance d\'une classe, Python appelle
        d\'abord la méthode `__new__()` pour créer l\'objet, puis la
        méthode `__init__()` pour initialiser les attributs de l\'objet.
        La méthode `__new__()` est une méthode statique de la classe
        objet. Elle a la signature suivante :

        `object.__new__(class, *args, **kwargs)`

        -   Les paramètres \*args et \*\*kwargs doivent correspondre aux
            paramètres de la méthode `__init__()` de la classe
            -   Plus d\'infor sur ces arguments : [geeksforgeeks.org
                args-kwargs-python](https://www.geeksforgeeks.org/args-kwargs-python/)

``` python
class Person:
    def __init__(self, name):
        self.name = name


person1 = Person('John')
print(person1.__dict__) # {'name': 'John'}

person2 = object.__new__(Person, 'Marcel')
print(person2.__dict__) # {}
person2.__init__('Marcel')
print(person2.__dict__) # {'name': 'Marcel'}
```

Pour plus d\'information : [pythontutorial python-oop
python-`__new__`](https://www.pythontutorial.net/python-oop/python-__new__/)
:::

#### 1.2.1.1. Mots clés pour les classes en PYthon

<https://builtin.com/software-engineering-perspectives/python-cls>

-   **self** : comme un pointeur vers les variables internes de la
    classe. Si on instancie la classe cela indique →
    Instance_de_ma_classe_1.a. Le paramètre *self* est une référence à
    l\'instance actuelle de la classe et est utilisé pour accéder aux
    variables appartenant à la classe.

-   **cls** : cls est un mot-clé utilisé pour accéder à une méthode de
    classe, qui est un modèle de code pour la création d\'objets.

La différence entre les mots-clés **self** et **cls** réside uniquement
dans le type de méthode : - Si la méthode créée est une **méthode
d\'instance**, le mot réservé **self** doit être utilisé, - Si la
méthode est une **méthode de classe**, le mot clé **cls** doit être
utilisé. - Si la méthode est une **méthode statique**, **aucun de ces
mots** ne sera utilisé. Les méthodes statiques sont autonomes et n\'ont
pas accès aux variables d\'instance ou de classe, ni aux méthodes
d\'instance ou de classe.

#### 1.2.1.2. Décorateur de méthode de classe

-   [**\@classmethod**](https://diveintopython.org/fr/learn/classes/class-decorator)
    : Le décorateur de méthode de classe est utilisé pour définir une
    méthode qui est liée à la classe et non à l\'instance de la classe.
    Il prend un paramètre *cls* au lieu de *self*.

-   [**\@staticmethod**](https://www.pythonpool.com/python-cls-vs-self/)
    Une méthode statique peut être appelée sans l\'objet de la classe.
    Nous utilisons le décorateur *\@staticmethod* pour déclarer une
    méthode statique. Cette méthode ne nécessite ni la référence *self*
    ni la référence *cls* car elles ne dépendent d\'aucun attribut
    d\'instance ou de classe.

### 1.2.2. Héritage et Polymorphisme

-   L'héritage permet de créer de nouvelles classes basées sur des
    classes existantes.

-   Le polymorphisme permet à une même méthode de se comporter
    différemment selon l\'objet auquel elle est appliquée.

![image.png](./img/poo-heritage.png)

``` python
class Oiseau(Animal):

    # redéfinition du constructeur dans la classe fille en ajoutant un nouvel attribut couleurPlume
    def __init__(self, nomOiseau, especeOiseau, couleurPlume): 
        # appel le constructeur de la classe parent ave les valeurs d'attributs "nomOiseau" et "especeOiseau"
        super().__init__(nomOiseau, especeOiseau)
        # le constructeur de Oiseau affecte la valeur couleurPlume au nouvel attribut
        self.couleurPlume = couleurPlume

    # Constructeur alternatif avec utilisation du décorateur @classmethod
    @classmethod
    def Pigeon(cls, nomPigeon):
        return cls(nomPigeon, especeOiseau = "pigeon", couleurPlume = "gris")

    def se_deplacer(self):
        print(f"{self.nom} vole dans les airs.")

    # Polymorphisme 
    def estAnimal(self):
        super().estAnimal() 
        print("mais il vole")
    
    @staticmethod
    def estUnOuiseau():
        print("cet annimal est un oiseau")
```

``` python
chien = Animal("médor","chien")
chien.estAnimal()
print("")
Aigle = Oiseau("Rollback","Aigle de Java", "brun foncé")
Aigle.estAnimal()
print("")
LePigeon = Oiseau.Pigeon("Rat vollant")
print(LePigeon.couleurPlume)
print(LePigeon.nom)
LePigeon.estAnimal()
LePigeon.estUnOuiseau()

# Est un animal

# Est un animal
# mais il vole

# gris
# Rat vollant
# Est un animal
# mais il vole
# cet annimal est un oiseau
```
    Est un animal

    Est un animal
    mais il vole

    gris
    Rat vollant
    Est un animal
    mais il vole
    cet annimal est un oiseau

Autres exemples surle polymorphisme :

-   [w3schools
    python_polymorphism](https://www.w3schools.com/PYTHON/python_polymorphism.asp)
-   [geeksforgeeks
    polymorphism-in-python](https://www.geeksforgeeks.org/polymorphism-in-python/)

``` python
class Animal:
    def speak(self):
        raise NotImplementedError("Subclass must implement this method")

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

# Create a list of Animal objects
animals = [Dog(), Cat()]

# Call the speak method on each object
for animal in animals:
    print(animal.speak())

# Woof!
# Meow!
```

#### 1.2.2.1. Mots clés [**super**](https://www.geeksforgeeks.org/python-super/) pour les classes en PYthon

1.  `super().__init__()` est utilisé pour appeler la méthode **init**()
    de la superclasse dans une classe dérivée. Cette méthode est
    nécessaire pour s\'assurer que le code d\'initialisation de la
    classe de base est exécuté avant celui de la classe dérivée.

2.  `super().uneMethodeDeClasse()` : L\'utilisation de super() permet
    d\'éviter de faire explicitement référence aux classes de base par
    leur nom et garantit que les méthodes correctes sont appelées en
    présence d\'héritage multiple. Il est utile pour accéder aux
    méthodes remplacées, éviter la duplication de code et fournir un
    accès à l\'héritage multiple coopératif.

#### 1.2.2.2. [Constructeur multiple](https://ecoagi.ai/fr/topics/Python/python-multiple-constructors)

Dans l\'exeple ci-dessus la calsse Oisseau à une méthode de classe
Pigeon qui permet de construire un type spécifique d\'Oiseau.

**En Python, une classe ne composte qu\'un seul Constructeur
`(__init__)`, Python ne prend pas en charge nativement la surcharge du
Constructeur**

En Python, le module functools fournit un décorateur
`@functools.singledispatchmethod` qui permet à une méthode de se
comporter différemment en fonction du type d\'un argument particulier.
Cela est extrêmement utile lorsque nous voulons créer un constructeur
qui se comporte différemment en fonction des types d\'arguments. Voici
un exemple de son fonctionnement :

### 1.2.3. Encapsulation

[pythonforge
attributs-et-methodes-prives](https://pythonforge.com/attributs-et-methodes-prives/)

L\'encapsulation est une technique qui restreint l\'accès direct à
certaines données d\'un objet. Les attributs peuvent être rendus privés
en les préfixant de **deux underscore `__`**.

L'encapsulation est l'un des quatre concepts fondamentaux de la
programmation orientée objet, qui sont l'abstraction, l'encapsulation,
l'héritage et le polymorphisme. L'encapsulation est le regroupement de
données et de méthodes dans une classe afin que vous puissiez masquer
les informations et restreindre l'accès de l'extérieur. Ce concept
permet à une classe de protéger son état interne de l'extérieur.

L'encapsulation agit comme une couche de protection qui empêche l'accès
aux données encapsulées par un code défini en dehors de la classe dans
laquelle les données encapsulées sont définies. Donc, l'encapsulation
assure la sécurité en cachant les données du monde extérieur.

Exemple : Attributs privés

``` python
class CompteBancaire:

    __solde = 0

    def __init__(self, solde):
        self.__solde = solde

    def deposer(self, montant):
        self.__solde += montant

    def get_solde(self):
        return self.__solde
```

``` python
monCompteBancaire = CompteBancaire(3000)
monCompteBancaire.get_solde() # 3000
```

``` python
monCompteBancaire = CompteBancaire(3000)
print(monCompteBancaire.__solde)

# AttributeError                            Traceback (most recent call last)
# Cell In[10], line 2
#       1 monCompteBancaire = CompteBancaire(3000)
# ----> 2 print(monCompteBancaire.__solde)

# AttributeError: 'CompteBancaire' object has no attribute '__solde'
```

L'attribut \_\_solde (**avec 2 tirés du 8**) est considéré comme privé
et n\'est accessible que via la méthode get_solde().

#### 1.2.3.1. Décorateur \@property

[**\@property**](https://pythonforge.com/property/) est un décorateur
intégré en langage python qui est utilisé pour faire en sorte que des
fonctions telles que les getters et les setters dans une classe se
comportent comme des propriétés de classe

``` python
class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde

    def deposer(self, montant):
        self.__solde += montant

    @property # définition d'une property
    def Solde(self):
        return self.__solde
    
    @Solde.setter # utilisation de la property
    def Solde(self, newSolde):
        self.__solde = newSolde
    
    
    @property # définition d'une autre property
    def MonSolde(self):
        print(f"Mon solde est de {self.__solde}")
```

``` python
monCompte = CompteBancaire(3000)
print(monCompte.Solde)
monCompte.Solde = -250
print(monCompte.Solde)

# 3000
# -250
```

-   Les propriétés permettent de définir des méthodes qui sont
    **appelées comme des attributs**.

-   Cela permet un contrôle fin sur l\'accès et la modification
    d\'attributs tout en gardant une syntaxe simple.

``` python
class Rectangle:
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    @property
    def aire(self):
        return self.largeur * self.hauteur

r = Rectangle(5, 10)
print(r.aire)  # 50
```

### 1.2.4. Abstraction

-   L\'abstraction consiste à définir des interfaces et à masquer les
    détails de l\'implémentation.

-   En Python, cela est réalisé avec des classes abstraites et des
    méthodes abstraites via le module abc.

    -   Plus d\'infos : [geeksforgeeks.org/
        abstract-classes-in-python](https://www.geeksforgeeks.org/abstract-classes-in-python/)

Exemple : Classe abstraite

``` python
from abc import ABC, abstractmethod

class Forme(ABC): # classe abstraite
    @abstractmethod
    def aire(self): # méthode abstraite
        pass

class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return 3.14 * (self.rayon ** 2)
```

Ici, Forme est une classe abstraite, et Cercle implémente la méthode
abstraite aire.

### 1.2.5. Méthodes de Classe vs méthode d\'Instance

-   Les méthodes de classe sont appelées sur la classe elle-même plutôt
    que sur une instance. Elles sont définies avec le décorateur
    `@classmethod`.

-   Les méthodes statiques sont similaires, mais elles ne prennent ni
    instance ni classe comme argument et sont marquées avec
    `@staticmethod`.

Pour plus d\'infos : [pythonforge
methodes-de-classes-et-statiques](https://pythonforge.com/methodes-de-classes-et-statiques/)

``` python
class MathUtils:
    @classmethod
    def carre(cls, x):
        return x * x

    @staticmethod
    def pi():
        return 3.14

print(MathUtils.carre(5))  # 25
print(MathUtils.pi())  # 3.14

instance = MathUtils()
print(instance.carre(3)) # 9
print(instance.pi()) # 3.14
```

### 1.2.6. Surcharge des Opérateurs

En Python, il est possible de surcharger les opérateurs (comme +, -, \<,
=, etc\...) en définissant des méthodes spéciales dans les classes.

pour plus d\'infos sur les méthodes magiques des opérateurs :
<https://rszalski.github.io/magicmethods/#operators>

Exemple : Surcharge de l\'opérateur +

``` python
class Vecteur:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, autre):
        return Vecteur(self.x + autre.x, self.y + autre.y)
    
    def get_x(self):
        return self.x

v1 = Vecteur(1, 2)
v2 = Vecteur(3, 4)
v3 = v1 + v2

v1.get_x()
print(v3.x, v3.y)  # 4 6
```

### 1.2.7. Les Méthodes Magiques

Plus d\'infos :

-   [rszalski magicmethods](https://rszalski.github.io/magicmethods/)
-   [tresfacile
    les-methodes-magiques-en-poo-python](https://www.tresfacile.net/les-methodes-magiques-en-poo-python/)
-   [analyticsvidhya
    explore-the-magic-methods-in-python](https://www.analyticsvidhya.com/blog/2021/08/explore-the-magic-methods-in-python/)

Les méthodes magiques sont des méthodes spéciales avec des noms entourés
de double underscore, comme `__init__`, `__str__`, **repr**, etc. Elles
permettent de définir le comportement des objets dans différents
contextes.

Exemple :

-   `__str__` (fournit la représentation informelle d\'un objet sous
    forme de chaîne de caractères, à l\'intention de l\'utilisateur.)

-   `__repr__` (fournit la représentation officielle d\'un objet sous
    forme de chaîne de caractères, destinée au programmeur.).

    Plus d\'info : [realpython.com
    python-repr-vs-str](https://realpython.com/python-repr-vs-str/)

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def __str__(self):
        return f"Personne: {self.nom}, Age: {self.age}"

    def __repr__(self):
        return f"Personne({self.nom}, {self.age})"

p = Personne("Alice", 30)
print(str(p))  # Personne: Alice, Age: 30
print(repr(p))  # Personne(Alice, 30)
```

### 1.2.8. Le Design Pattern Singleton

Le design pattern Singleton assure qu\'une classe n\'ait qu\'une seule
instance, et fournit un point d\'accès global à cette instance.

Exemple :

``` python
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(Singleton, cls).__new__(cls, *args, **kwargs)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # True
```

## 1.3. Bonnes Pratiques de la POO en Python

1.  Utiliser l\'encapsulation : Protégez les données en utilisant des
    attributs privés et des méthodes pour y accéder.

2.  Respecter le principe DRY (Don\'t Repeat Yourself) : Évitez les
    redondances en utilisant l\'héritage et la composition.

3.  Favoriser la composition plutôt que l\'héritage : Utilisez la
    composition lorsque cela est possible pour réduire la complexité de
    l'héritage multiple.

4.  Nommer les attributs et méthodes de manière descriptive : Les noms
    doivent être explicites sur leur rôle.

5.  Utiliser les propriétés pour gérer l\'accès aux attributs : Les
    propriétés permettent d\'ajouter des validations lors de l\'accès ou
    de la modification des attributs.

6.  Surcharger les opérateurs lorsque cela est pertinent : Ne surchargez
    pas les opérateurs de manière excessive. Utilisez cette
    fonctionnalité uniquement si cela rend le code plus lisible et
    intuitif.

7.  Documenter vos classes et méthodes : Utilisez des docstrings pour
    expliquer l'intention des classes, méthodes et fonctions, notamment
    si leur comportement est complexe.

8.  Minimiser l\'utilisation des variables globales : Les variables
    globales peuvent entraîner des comportements imprévisibles et
    difficiles à déboguer.

9.  Tester vos classes et méthodes : Utilisez des tests unitaires pour
    valider le bon fonctionnement des différentes classes et méthodes.
    ([unittes](https://gayerie.dev/docs/python/python3/unittest.html),
    [Pytest](https://semaphoreci.com/community/tutorials/testing-python-applications-with-pytest))

## 1.4. Typage statique

En Python, les variables ne sont pas typées statiquement comme dans
certains langages (C++, Java). Cependant, il est possible de contraindre
le type des variables d\'attributs de classe à l\'aide de plusieurs
techniques : les annotations de type, les vérifications manuelles dans
les méthodes, ou l\'utilisation de bibliothèques spécialisées telles que
pydantic.

### 1.4.1. Utilisation des Annotations de Type (Type Hinting)

Depuis Python 3.5, on peut utiliser les annotations de type pour
indiquer les types d\'attributs, bien qu\'elles ne soient pas
strictement appliquées au moment de l\'exécution. Elles servent
principalement à des fins de documentation et sont vérifiées par des
outils comme mypy.

Exemple d\'annotation de type :

``` python
class Personne:
    nom: str
    age: int

    def __init__(self, nom: str, age: int):
        self.nom = nom
        self.age = age
```

Ici, nom doit être une chaîne de caractères et age un entier. Cependant,
Python ne lèvera pas d\'erreur si les types ne correspondent pas. Pour
cette raison, il faut souvent utiliser un validateur manuel ou des
outils externes pour une vérification stricte.

### 1.4.2. Vérifications Manuelles des Types dans le Constructeur

On peut ajouter des vérifications dans la méthode **init** pour garantir
que les types passés à un attribut sont corrects.

Exemple de validation de type dans `__init__` :

``` python
class Personne:
    def __init__(self, nom: str, age: int):
        if not isinstance(nom, str):
            raise TypeError(f"nom doit être une chaîne de caractères, pas {type(nom).__name__}")
        if not isinstance(age, int):
            raise TypeError(f"age doit être un entier, pas {type(age).__name__}")
        
        self.nom = nom
        self.age = age

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p = Personne("Alice", "trente")  # Lève une erreur TypeError
```

Cette méthode vous permet de vérifier explicitement le type des
variables au moment de la création de l\'objet.

### 1.4.3. Utilisation de la Bibliothèque pydantic

Si vous souhaitez appliquer des contraintes de type plus strictes avec
des vérifications automatiques au moment de l\'instanciation, vous
pouvez utiliser la bibliothèque pydantic. C\'est une bibliothèque qui
permet de valider et d\'annoter des types avec des contraintes fortes.

Exemple avec pydantic :

``` python
from pydantic import BaseModel

class Personne(BaseModel):
    nom: str
    age: int

# Utilisation correcte
p = Personne(nom="Alice", age=30)

# Tentative d'utilisation incorrecte
p = Personne(nom="Alice", age="trente")  # Lève une ValidationError
```

### 1.4.4. Utilisation des Propriétés pour Valider le Type

Une autre approche consiste à utiliser des propriétés pour intercepter
l\'accès aux attributs et vérifier les types lorsque les valeurs sont
définies.

Exemple avec propriétés :

``` python
class Personne:
    def __init__(self, nom: str, age: int):
        self.__nom = None
        self.__age = None
        self.nom = nom  # Utilise la propriété
        self.age = age  # Utilise la propriété

    @property
    def nom(self) -> str:
        return self.__nom

    @nom.setter
    def nom(self, value: str):
        if not isinstance(value, str):
            raise TypeError(f"Le nom doit être une chaîne de caractères, pas {type(value).__name__}")
        self.__nom = value

    @property
    def age(self) -> int:
        return self.__age

    @age.setter
    def age(self, value: int):
        if not isinstance(value, int):
            raise TypeError(f"L'âge doit être un entier, pas {type(value).__name__}")
        self.__age = value

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p.nom = 123  # Lève une TypeError
```

Dans cet exemple, chaque tentative de modification de nom ou age est
validée via le setter de la propriété, garantissant que les types sont
conformes aux attentes.

### 1.4.5. Utilisation des dataclasses avec **post_init**

Les dataclasses introduites en Python 3.7 simplifient la création de
classes. Vous pouvez également y ajouter des vérifications de type avec
la méthode spéciale **post_init**, qui est appelée après
l\'initialisation de l\'objet.

Exemple avec dataclass :

``` python
from dataclasses import dataclass

@dataclass
class Personne:
    nom: str
    age: int

    def __post_init__(self):
        if not isinstance(self.nom, str):
            raise TypeError(f"nom doit être une chaîne de caractères, pas {type(self.nom).__name__}")
        if not isinstance(self.age, int):
            raise TypeError(f"age doit être un entier, pas {type(self.age).__name__}")

# Utilisation correcte
p = Personne("Alice", 30)

# Tentative d'utilisation incorrecte
p = Personne("Alice", "trente")  # Lève une TypeError
```

### 1.4.6. Conclusion

Voici un résumé des différentes techniques pour contraindre le type des
attributs dans une classe en Python :

1.  Type hinting avec des annotations de type (sans vérification
    stricte).

2.  Vérification manuelle dans le constructeur pour appliquer les types.

3.  Utilisation de pydantic pour des vérifications strictes des types et
    des valeurs.

4.  Utilisation de propriétés pour contrôler l'accès et valider les
    types.

5.  Utilisation des dataclasses avec la méthode `__post_init__`.

Selon le besoin, vous pouvez choisir la méthode la plus appropriée pour
vos projets, en gardant à l'esprit que Python reste un langage dynamique
et que ces solutions ajoutent souvent une forme de validation à
l\'exécution.

## 1.5. Afficher les attribus d\'une instance

Pour afficher tous les attributs d\'une instance de classe en Python, on
peut utiliser la fonction intégrée vars() ou `__dict__`. Ces deux
méthodes retournent un dictionnaire contenant les attributs d\'instance
de l\'objet avec leurs valeurs respectives. Voici plusieurs façons de
procéder :

### 1.5.1. Utilisation de **vars()**

La fonction vars() renvoie un dictionnaire contenant les attributs de
l\'objet.

Exemple :

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

p = Personne("Alice", 30)
print(vars(p))  # Affiche {'nom': 'Alice', 'age': 30}
```

vars(p) retourne un dictionnaire avec tous les attributs de l\'instance
p.

### 1.5.2. Accès direct avec `__dict__`

Chaque instance d\'objet a un attribut `__dict__` qui contient les
attributs d\'instance sous forme de dictionnaire.

Exemple :

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

p = Personne("Alice", 30)
print(p.__dict__)  # {'nom': 'Alice', 'age': 30}
```

### 1.5.3. Utilisation de **dir()**

La fonction dir() renvoie une liste de tous les attributs et méthodes
d\'un objet, y compris ceux hérités. C\'est utile si vous souhaitez voir
à la fois les attributs d\'instance et les méthodes, mais cela inclut
également des attributs spéciaux (précédés de \_\_).

Exemple :

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

p = Personne("Alice", 30)
print(dir(p))  # Affiche tous les attributs et méthodes (y compris hérités et spéciaux)
# ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'age', 'nom']

print(', '.join(i for i in dir(p) if not i.startswith('__')))
# age, nom

```

### 1.5.4. Lister les Attributs sans les Méthodes

Si vous souhaitez obtenir uniquement les attributs d\'instance (et
exclure les méthodes), vous pouvez filtrer avec vars() ou `__dict__`.

Exemple :

``` python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def saluer(self):
        print("Bonjour !")

p = Personne("Alice", 30)
for attr, value in vars(p).items():
    print(f"{attr} : {value}")

# nom : Alice
# age : 30
```

Ici, on affiche les attributs et leurs valeurs, en excluant les méthodes
comme \"saluer\".

### 1.5.5. Conclusion {#conclusion}

Les deux méthodes les plus courantes pour afficher les attributs d\'une
instance en Python sont :

* vars(obj) : Renvoie un dictionnaire contenant les attributs de
    l\'instance.
* obj.`__dict__` : Fournit directement l\'accès au dictionnaire
    interne des attributs de l\'instance.
* Ces deux approches sont simples et efficaces pour inspecter les
    attributs d\'une instance.

# Injection de dépendance sans bibliothèque

En Python, tu peux implémenter une injection de dépendance (DI) manuellement, sans utiliser de bibliothèque tierce. L'idée est de passer les dépendances d'une classe sous forme d'arguments, plutôt que de les créer directement dans la classe elle-même. Cela permet une meilleure flexibilité, testabilité, et séparation des préoccupations. Voici un exemple simple pour t'expliquer le concept.

## Exemple de base d'injection de dépendance

Prenons un scénario classique où une classe Service dépend d'un Repository pour fonctionner. Sans injection de dépendance, tu aurais quelque chose comme :

````python
Copier le code
class Repository:
    def get_data(self):
        return "Données du repository"

class Service:
    def __init__(self):
        self.repository = Repository()  # Ici, la dépendance est créée directement dans la classe

    def process(self):
        data = self.repository.get_data()
        print(f"Traitement des données: {data}")

# Utilisation
service = Service()
service.process()
````

## Version avec injection de dépendance

Avec l'injection de dépendance, tu fournis l'objet Repository à la classe Service de l'extérieur, plutôt que de le créer à l'intérieur de la classe. Cela te permet de tester ou de remplacer facilement le Repository si nécessaire (par exemple, pour des tests unitaires).

````python
Copier le code
class Repository:
    def get_data(self):
        return "Données du repository"

class Service:
    def __init__(self, repository):
        self.repository = repository  # Injection de la dépendance

    def process(self):
        data = self.repository.get_data()
        print(f"Traitement des données: {data}")

# Utilisation
repository = Repository()
service = Service(repository)  # On injecte l'instance de Repository
service.process()
````

## Avantages de cette approche:

Testabilité : Il est plus facile de tester la classe Service en injectant un faux Repository (mock).
Flexibilité : Tu peux changer l'implémentation de Repository sans modifier Service.
Responsabilité unique : Service ne s'occupe plus de créer ses dépendances, il se concentre uniquement sur son travail.
Exemple avec un faux objet (mock)
En tests unitaires, tu peux utiliser un faux objet pour simuler le comportement de Repository :

````python
Copier le code
class FakeRepository:
    def get_data(self):
        return "Données simulées pour les tests"

# Utilisation avec FakeRepository
fake_repository = FakeRepository()
service = Service(fake_repository)
service.process()  # Cela affichera "Traitement des données: Données simulées pour les tests"
````

## Conclusion

En résumé, pour faire une injection de dépendance en Python sans bibliothèque supplémentaire, il te suffit de passer tes dépendances en paramètre à tes classes, ce qui t'offre plus de flexibilité et améliore la maintenabilité de ton code.

## arguments d'un constructeur optionnels

En Python, tu peux rendre les arguments d'un constructeur optionnels en leur assignant des valeurs par défaut dans la définition de la méthode __init__. Cela permet de créer des objets de la classe avec ou sans certains arguments, selon les besoins.

Voici plusieurs façons d'implémenter des arguments optionnels dans un constructeur.

## Utilisation de valeurs par défaut

L'approche la plus simple consiste à attribuer une valeur par défaut à un argument dans la signature de la méthode. Si l'argument n'est pas fourni lors de l'instanciation de l'objet, la valeur par défaut sera utilisée.

````python
Copier le code
class MyClass:
    def __init__(self, arg1, arg2=None):
        self.arg1 = arg1
        self.arg2 = arg2

# Utilisation avec un seul argument
obj1 = MyClass('valeur1')  # arg2 est None par défaut

# Utilisation avec deux arguments
obj2 = MyClass('valeur1', 'valeur2')

print(obj1.arg1, obj1.arg2)  # Output: valeur1 None
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
````

## Utilisation de None pour indiquer une absence de valeur

Utiliser None comme valeur par défaut permet d'indiquer qu'un argument est optionnel tout en laissant la possibilité de faire une vérification ou de mettre en place un comportement alternatif dans le constructeur.

````python
Copier le code
class MyClass:
    def __init__(self, arg1, arg2=None):
        self.arg1 = arg1
        # Si arg2 n'est pas fourni, on attribue une valeur par défaut
        if arg2 is None:
            self.arg2 = "Valeur par défaut"
        else:
            self.arg2 = arg2

# Exemple d'utilisation
obj1 = MyClass('valeur1')  # arg2 prendra "Valeur par défaut"
obj2 = MyClass('valeur1', 'valeur2')  # arg2 prend la valeur fournie

print(obj1.arg1, obj1.arg2)  # Output: valeur1 Valeur par défaut
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
````

## Utilisation d'arguments nommés avec **kwargs

Parfois, il peut être utile d'accepter un nombre variable d'arguments optionnels sans les lister explicitement. Dans ce cas, tu peux utiliser **kwargs, qui capture tous les arguments nommés supplémentaires dans un dictionnaire.

````python
Copier le code
class MyClass:
    def __init__(self, arg1, **kwargs):
        self.arg1 = arg1
        self.arg2 = kwargs.get('arg2', 'Valeur par défaut')
        self.arg3 = kwargs.get('arg3', 'Autre valeur par défaut')

# Utilisation avec différents arguments
obj1 = MyClass('valeur1')  # arg2 et arg3 prennent leurs valeurs par défaut
obj2 = MyClass('valeur1', arg2='valeur2')  # arg3 prend sa valeur par défaut

print(obj1.arg1, obj1.arg2, obj1.arg3)  # Output: valeur1 Valeur par défaut Autre valeur par défaut
print(obj2.arg1, obj2.arg2, obj2.arg3)  # Output: valeur1 valeur2 Autre valeur par défaut
````

## Utilisation de dataclass pour des arguments optionnels (Python 3.7+)

Avec les dataclasses, tu peux définir facilement des classes avec des arguments optionnels sans avoir à implémenter toi-même un constructeur. Les valeurs par défaut sont définies directement dans la classe.

````python
Copier le code
from dataclasses import dataclass

@dataclass
class MyClass:
    arg1: str
    arg2: str = "Valeur par défaut"

# Utilisation avec ou sans arg2
obj1 = MyClass('valeur1')
obj2 = MyClass('valeur1', 'valeur2')

print(obj1.arg1, obj1.arg2)  # Output: valeur1 Valeur par défaut
print(obj2.arg1, obj2.arg2)  # Output: valeur1 valeur2
````

## Résumé

Utilise None ou des valeurs par défaut dans la signature pour des arguments optionnels classiques.
**kwargs permet de gérer des arguments nommés optionnels et flexibles.
dataclasses simplifie la gestion des arguments optionnels à partir de Python 3.7.
Ces techniques te permettent de rendre les arguments du constructeur flexibles et adaptables en fonction des cas d'utilisation. Si tu as un cas d'usage particulier en tête, je peux t'aider à l'implémenter !