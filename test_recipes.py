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

#тесты_для_Recipe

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

#тесты_для_ShoppingList

def test_add_recipe():
    shop = ShoppingList()
    shop.add_recipe(Recipe("Оливье", [Ingredient("Картошка", 300, "г")]), 1)
    assert len(shop._items) == 1
    assert shop._items[0][1] == "Оливье"
    assert shop._items[0][0].name == "Картошка"
    assert shop._items[0][0].quantity == 300
    with pytest.raises(ValueError):
        shop.add_recipe(Recipe("Оливье", [Ingredient("Картошка", 300, "г")]), -1)

def test_remove_recipe():
    shop = ShoppingList()
    shop.add_recipe(Recipe("Оливье", [Ingredient("Картошка", 300, "г")]), 1)
    shop.add_recipe(Recipe("Лапша", [Ingredient("Тесто", 300, "г")]), 1)
    shop.remove_recipe("Лапша")
    assert len(shop._items) == 1
    assert shop._items[0][1] == "Оливье"
    shop.remove_recipe("Каша-малаша")
    assert len(shop._items) == 1

def test_get_list():
    shop = ShoppingList()
    shop.add_recipe(Recipe("Оливье", [Ingredient("Картошка", 300, "г")]), 1)
    shop.add_recipe(Recipe("Лапша", [Ingredient("Тесто", 300, "г"), Ingredient("Картошка", 300, "г")]), 1)
    result = shop.get_list()
    names = [x.name for x in result]
    assert names == sorted(names)
    quant = {x.name: x.quantity for x in result}
    assert quant["Картошка"] == 600

def test_add():
    shop_1 = ShoppingList()
    shop_1.add_recipe(Recipe("Оливье", [Ingredient("Картошка", 300, "г")]), 1)
    shop_2 = ShoppingList()
    shop_2.add_recipe(Recipe("Лапша", [Ingredient("Тесто", 300, "г"), Ingredient("Картошка", 300, "г")]), 1)
    shop_final = shop_1 + shop_2
    assert len(shop_1._items) == 1
    assert len(shop_2._items) == 2
    assert len(shop_final._items) == 3

