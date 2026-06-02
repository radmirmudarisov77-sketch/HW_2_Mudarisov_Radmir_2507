from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe

def test_create_Ingredient():
    ing = Ingredient("Мука", 500, "г")
    assert ing.name == "Мука"
    assert ing.quantity == 500
    assert ing.unit == "г"

def test_str():
    ing = Ingredient("Мука", 500, "г")
    assert str(ing) == "Мука: 500.0 г"

def test_eq():
    ing_1 = Ingredient("Мука", 500, "г")
    ing_2 = Ingredient("Мука", 300, "г")
    ing_3 = Ingredient("Ананас", 500, "г")
    ing_4 = Ingredient("Мука", 500, "гр")
    assert ing_1 == ing_2
    assert ing_1 != ing_3
    assert ing_1 != ing_4 