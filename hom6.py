class Food:
    total_foods = 0   # счётчик всех продуктов

    def __init__(self, name, calories, proteins, fats, carbs, price):
        self.name     = name
        self.calories = calories    # на 100 г
        self.proteins = proteins
        self.fats     = fats
        self.carbs    = carbs
        self.price    = price       # за кг
        Food.total_foods += 1
    def label(self):
        return (f'{self.name} | {self.calories} ккал | '
                f'Б/Ж/У: {self.proteins}/{self.fats}/{self.carbs} | '
                f'цена: {self.price} сом/кг')
    def calories_per_serving(self, serving_g):
        return self.calories * serving_g / 100
    def __str__(self):
        return f'{self.__class__.__name__}({self.name})'

class Dairy(Food):
    def __init__(self, name, calories, proteins, fats, carbs, price,
                 fat_percent, shelf_life, kind):
        super().__init__(name, calories, proteins, fats, carbs, price)
        self.fat_percent = fat_percent
        self.shelf_life  = shelf_life    # дней
        self.kind        = kind          # молоко / кефир / йогурт / сыр
    def label(self):
        return (f'[Молочный] {super().label()} | жирность: {self.fat_percent}% | '
                f'срок годности: {self.shelf_life} дней | тип: {self.kind}')
    def is_fresh(self, days):
        return days <= self.shelf_life

class Bakery(Food):
    def __init__(self, name, calories, proteins, fats, carbs, price,
                 ingredients, weight, kind):
        super().__init__(name, calories, proteins, fats, carbs, price)
        self.ingredients = ingredients
        self.weight      = weight    # г
        self.kind        = kind      # хлеб / булочка / торт
    def label(self):
        return (f'[Выпечка] {super().label()} | '
                f'состав: {", ".join(self.ingredients)} | '
                f'вес: {self.weight} г | тип: {self.kind}')


# Использование
foods = [
    Dairy('Молоко', 60, 3.0, 3.2, 4.7, 80, 3.2, 5, 'молоко'),
    Dairy('Сыр', 350, 25.0, 27.0, 0.0, 700, 45, 60, 'сыр'),
    Bakery('Батон', 260, 7.5, 3.0, 51.0, 120, ['мука', 'вода', 'дрожжи'], 400, 'хлеб'),
    Bakery('Медовик', 450, 6.0, 20.0, 60.0, 600, ['мука', 'мёд', 'сметана'], 900, 'торт'),
]

print(f'Всего продуктов: {Food.total_foods}')
print()

for food in foods:
    print(food.label())
    print('Калорий в порции 150 г:', food.calories_per_serving(150))
    if isinstance(food, Dairy):
        print('Свежий на 7-й день:', food.is_fresh(7))
    print()

print(issubclass(Dairy, Food))    # True
print(isinstance(foods[0], Food))   # True