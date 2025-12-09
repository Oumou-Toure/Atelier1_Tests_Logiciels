#  Tests Unitaires (Python)

## 1. Description du projet
Ce projet a pour objectif de mettre en pratique l’écriture et l’exécution de **tests unitaires** en Python à l’aide du module `unittest`.

Il contient :
- Une classe `Officine` permettant de gérer des ingrédients et de préparer des potions.
- Des opérations pour ajouter, consommer et vérifier les quantités.
- La préparation de potions simples et de potions nécessitant d'autres potions.
- Un ensemble de tests couvrant les cas usuels, limites et d’erreur.

Le fichier `main.py` regroupe :
- Le code de la classe `Officine`
- Les tests unitaires
- L’appel `unittest.main()` permettant d’exécuter tous les tests automatiquement


## 2. Méthodes principales de la classe officine

- **rentrer**  
  Ajoute une quantité donnée d’un ingrédient au stock.    
  - Normalise le nom de l’ingrédient (singulier/pluriel)  
  - Met à jour le stock

- **quantite**  
  Retourne la quantité actuellement en stock pour l’ingrédient qui est demandé.  

- **preparer**  
  Pour préparer une potion en focntion de la recette et les ingrédients disponibles.    
  - Vérifie que tous les ingrédients sont suffisants pour une recette donnée 
  - Utilise les ingrédients du stock pour la préparation des recettes 
  - Ajoute la potion au stock si elle est préparée  
  - Retourne le nombre de potions réellement préparées

- **normaliser_nom** 
  Normalise les noms d’ingrédients pour gérer le pluriel, le singulier et les exceptions.  
  - Comme `"yeux de grenouille"` en `"œil de grenouille"`



## 3. Fonctionnalités testées

### Cas usuels
- Ajouter des ingrédients
- Vérification des quantités
- Préparation d’une potion réalisable

### Cas limites
- Quantité insuffisante d'ingédrients
- Tentative de préparation avec un ingrédient qui est absent ou manquant
- Préparation d’une potion utilisant une autre potion déjà définie

### Cas d’erreur
- Consommation excessive d’ingrédients
- Exceptions (`ValueError`) attendues dans certains cas

### Cas extrêmes
- Quantités nulles
- Grands volumes
- Préparations répétées et dépendantes


## 4. Résultats obtenus

Lors de la vérifiaction de nos tests avec la commande: **python main.py**, il y a eu un échec pour notre méthode normaliser_nom censée supprimer le "s" final de tous les mots.

![tests échoués](premier_test.png)


Chacun de ces tests ont été à nouveau modifier jusqu'à obtention d'un code avec tous les tests fonctionnels.

![tests réussis](deuxième_test.png)