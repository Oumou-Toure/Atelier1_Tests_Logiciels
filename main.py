class officine:
    
    def __init__(self):
        self.stock = {}
        
        self.recettes = {
            "fiole de glaires purulentes": [
                "2 larmes de brume funèbre",
                "1 goutte de sang de citrouille"
            ],
            "bille d'âme évanescente": [
                "3 pincées de poudre de lune",
                "1 œil de grenouille"
            ],
            "soupçon de sels suffocants": [
                "2 crocs de troll",
                "1 fragment d'écaille de dragonnet",
                "1 radicelle de racine hurlante"
            ],
            "baton de pâte sépulcrale": [
                "3 radicelles de racine hurlante",
                "1 fiole de glaires purulentes" 
            ],
            "bouffée d'essence de cauchemar": [
                "2 pincées de poudre de lune",
                "2 larmes de brume funèbre"
            ]
        }

        recettes_normalisees = {}
        for nom, items in self.recettes.items():
            nouvelle_liste = []
            for item in items:
                qte_str, nom_ing = item.split(" ", 1)
                nom_ing_norm = self.normaliser_nom(nom_ing)
                nouvelle_liste.append(qte_str + " " + nom_ing_norm)
            recettes_normalisees[nom] = nouvelle_liste
        
        self.recettes = recettes_normalisees


    def normaliser_nom(self, nom):

    
        exceptions = {
            "yeux de grenouille": "œil de grenouille",
            "œil de grenouille": "œil de grenouille",
        }

        if nom in exceptions:
            return exceptions[nom]

        
        if nom in self.recettes:
            return nom

        if nom.endswith("s"):
            return nom[:-1]

        return nom

    
    def rentrer(self, ingredient):

        if " " not in ingredient:
            raise ValueError("Format invalide (ex: '3 yeux de grenouille')")

        quantite_str, nom_ingredient = ingredient.split(" ", 1)
        if not quantite_str.isdigit():
            raise ValueError("Quantité invalide")

        nom_ingredient = self.normaliser_nom(nom_ingredient)
        
        quantite = int(quantite_str)
        self.stock[nom_ingredient] = self.stock.get(nom_ingredient, 0) + quantite
        
    def quantite(self, nom_ingredient):
        
        nom_ingredient = self.normaliser_nom(nom_ingredient)
        return self.stock.get(nom_ingredient, 0)
        
    def preparer(self, ingredient):

        if " " not in ingredient:
            raise ValueError("Format invalide (ex: '2 fiole de ...')")

        nombre_str, nom_recette = ingredient.split(" ", 1)
        if not nombre_str.isdigit():
            raise ValueError("Quantité invalide")

        quantite_voulue = int(nombre_str)
        
        if nom_recette not in self.recettes:
            return 0
        
        recette = self.recettes[nom_recette]
        
        nombre_potions_possibles = []
        
        for item in recette:
            quantite_str, nom_ing = item.split(" ", 1)
            quantite_recette = int(quantite_str)
            
            nom_ing_norm = self.normaliser_nom(nom_ing)
            qte_dispo = self.quantite(nom_ing_norm)
            
            nombre_potions_possibles.append(qte_dispo // quantite_recette)
            
        quantite_reelle = min(nombre_potions_possibles)
        quantite_reelle = min(quantite_reelle, quantite_voulue)
            
        if quantite_reelle > 0:
                
            for item in recette:
                quantite_str, nom_ing = item.split(" ", 1)
                quantite_recette = int(quantite_str)

                nom_ing_norm = self.normaliser_nom(nom_ing)
                self.stock[nom_ing_norm] -= quantite_recette * quantite_reelle
                
            self.stock[nom_recette] = self.stock.get(nom_recette, 0) + quantite_reelle

        return quantite_reelle
    





#TESTS UNITAIRE DE NOTRE CLASSE OFFICINE

import unittest


class officine_tests_unitaires(unittest.TestCase):
    
    def setUp(self):
        self.of = officine()

    def test_rentrer_ingredient_singulier(self):
        self.of.rentrer("3 œil de grenouille")
        self.assertEqual(self.of.quantite("œil de grenouille"), 3)

    def test_rentrer_ingredient_pluriel(self):
        self.of.rentrer("4 yeux de grenouille")
        self.assertEqual(self.of.quantite("œil de grenouille"), 4)

    def test_rentrer_ingredient_plusieurs_fois(self):
        self.of.rentrer("2 yeux de grenouille")
        self.of.rentrer("3 œil de grenouille")
        self.assertEqual(self.of.quantite("œil de grenouille"), 5)

    def test_quantite_ingredient_non_present(self):
        self.assertEqual(self.of.quantite("croc de troll"), 0)

    def test_preparer_potion_possible(self):
        self.of.rentrer("4 larmes de brume funèbre")
        self.of.rentrer("2 goutte de sang de citrouille")

        resultat = self.of.preparer("2 fiole de glaires purulentes")
        self.assertEqual(resultat, 2)
        self.assertEqual(self.of.quantite("fiole de glaires purulentes"), 2)

    def test_preparer_potion_quantite_limitee(self):
        self.of.rentrer("3 larmes de brume funèbre")
        self.of.rentrer("5 goutte de sang de citrouille")

        resultat = self.of.preparer("3 fiole de glaires purulentes")
        self.assertEqual(resultat, 1)
        self.assertEqual(self.of.quantite("fiole de glaires purulentes"), 1)

    def test_preparer_potion_impossible_par_manque_ingredient(self):
        self.of.rentrer("1 larmes de brume funèbre")
        resultat = self.of.preparer("1 fiole de glaires purulentes")
        self.assertEqual(resultat, 0)

    def test_preparer_potion_inexistante(self):
        resultat = self.of.preparer("2 potion inventée")
        self.assertEqual(resultat, 0)

    def test_preparer_potion_qui_utilise_une_autre_potion(self):
        self.of.rentrer("3 radicelles de racine hurlante")
        self.of.rentrer("2 larmes de brume funèbre")
        self.of.rentrer("1 goutte de sang de citrouille")

        self.of.preparer("1 fiole de glaires purulentes")
        resultat = self.of.preparer("1 baton de pâte sépulcrale")

        self.assertEqual(resultat, 1)
        self.assertEqual(self.of.quantite("baton de pâte sépulcrale"), 1)

    def test_preparer_zero(self):
        resultat = self.of.preparer("0 fiole de glaires purulentes")
        self.assertEqual(resultat, 0)

    def test_rentrer_zero(self):
        self.of.rentrer("0 œil de grenouille")
        self.assertEqual(self.of.quantite("œil de grenouille"), 0)

    def test_rentrer_mauvais_format(self):
        with self.assertRaises(ValueError):
            self.of.rentrer("grenouille seulement")

    def test_preparer_mauvais_format(self):
        with self.assertRaises(ValueError):
            self.of.preparer("glaires purulentes seulement")


if __name__ == "__main__":
    unittest.main()
