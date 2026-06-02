class Ingredient:

    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit
    
    @property
    def quantity (self):
        return self._quantity
    
    @quantity.setter
    def quantity(self, n: float):
        if n <= 0 :
            raise ValueError("Количество должно быть положительным")
        else:
            self._quantity = float(n)

    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"
    
    def __repr__ (self):
        return f"Ingredient('{self.name}', {self.quantity}, '{self.unit}')"
    
    def __eq__(self, other):
        if isinstance(other, Ingredient):
            return self.name == other.name and self.unit == other.unit
        return False

class Recipe:
    
    def __init__(self, title, ingredients=None):
        self.title = title
        self.ingredients = ingredients if ingredients is not None else []

    def add_ingredient(self, ingredient: Ingredient):
        for product in self.ingredients:
            if product == ingredient:
                product.quantity += ingredient.quantity
                break
        else:
            self.ingredients.append(ingredient)

    @staticmethod
    def is_valid_ratio(ratio):
        if isinstance(ratio, (int, float)) and ratio > 0:
            return True
        return False
    
    def scale (self, ratio):
        if not self.is_valid_ratio(ratio):
            raise ValueError("Коэффициент должен быть положительным числом")
        new_ingredients = [Ingredient(ingredient.name, ingredient.quantity * ratio, ingredient.unit) for ingredient in self.ingredients]
        return Recipe(self.title, new_ingredients)
    
    def __len__(self):
        return len(self.ingredients)
    
    def __str__(self):
        return f"{self.title}:" + "\n" + "\n".join(str(ingredient) for ingredient in self.ingredients)
    
class ShoppingList:

    def __init__(self):
        self._items = []

    def add_recipe(self, recipe: Recipe, portions: float):
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        else:
            new_recipe = recipe.scale(portions)
            for ingredient in new_recipe.ingredients:
                self._items.append((ingredient, new_recipe.title))
    
    def remove_recipe(self, title: str):
        self._items = [i for i in self._items if i[1] != title]

    def get_list(self):
        totals = {}
        for ingredient, recipe_title in self._items:
            key = (ingredient.name, ingredient.unit)
            totals[key] = totals.get(key, 0) + ingredient.quantity
        result = []
        for (name, unit), quantity in totals.items():
            result.append(Ingredient(name, quantity, unit))
        result = sorted(result, key=lambda x: x.name)
        return result
    
    def __add__(self, other):
        result = ShoppingList()
        result._items = self._items + other._items
        return result
    
class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio: float):
        base = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, base.ingredients)
    
    def __str__(self):
        base = super().__str__()
        return f"[{self.diet_type}] " + base