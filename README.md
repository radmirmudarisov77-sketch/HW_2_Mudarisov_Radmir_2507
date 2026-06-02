# Recipe App

Приложение для управления рецептами: позволяет создавать ингредиенты, объединять их в рецепты, масштабировать количество ингредиентов, а также формировать общий список покупок.

## Установка

```
git clone https://github.com/radmirmudarisov77-sketch/HW_2_Mudarisov_Radmir_2507.git
cd HW_2_Mudarisov_Radmir_2507
pip install -r requirements.txt
```

## Использование

Классы (`Ingredient`, `Recipe`, `ShoppingList`, `DietaryRecipe`) находятся в файле `recipes.py` и импортируются так:

```
from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe
```

## Запуск тестов

```
pytest
```

## Автор проекта

Мударисов Радмир, группа ББИ2507