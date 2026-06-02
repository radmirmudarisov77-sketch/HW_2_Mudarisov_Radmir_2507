from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe
import pytest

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

def test_recipe():
    rec = Recipe("Оливье", [Ingredient("Картошка", 300, "г"), Ingredient("Огурец", 200, "г")])
    assert rec.title == "Оливье"
    assert len(rec.ingredients) == 2

def test_add_ing():
    rec = Recipe("Оливье")
    rec.add_ingredient(Ingredient("Картошка", 300, "г"))
    assert len(rec) == 1
    rec.add_ingredient(Ingredient("Картошка", 100, "г"))
    assert len(rec) == 1
    assert rec.ingredients[0].quantity == 400

def test_scale():
    rec = Recipe("Оливье", [Ingredient("Картошка", 300, "г"), Ingredient("Огурец", 200, "г")])
    new_rec = rec.scale(5)
    assert new_rec is not rec
    assert rec.ingredients[0].quantity == 300
    assert new_rec.ingredients[0].quantity == 1500 
    assert new_rec.ingredients[1].quantity == 1000
    with pytest.raises(ValueError):
        rec.scale(0)

def test_len():
    rec = Recipe("Оливье", [Ingredient("Картошка", 300, "г")])
    rec.add_ingredient(Ingredient("Картошка", 100, "г"))
    assert len(rec.ingredients) == 1
    rec.add_ingredient(Ingredient("Огурец", 200, "г"))
    assert len(rec.ingredients) == 2
    
                            