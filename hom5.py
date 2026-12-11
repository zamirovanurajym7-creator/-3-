class Property:
    total_properties = 0   # счётчик всех объектов

    def __init__(self, address, area, price, year):
        self.address = address
        self.area    = area     # кв.м
        self.price   = price
        self.year    = year
        Property.total_properties += 1
    def price_per_sqm(self):
        return self.price / self.area
    def is_affordable(self, budget):
        return self.price <= budget
    def age(self):
        return 2026 - self.year
    def describe(self):
        return (f'{self.address} | площадь: {self.area} кв.м | '
                f'цена: {self.price} сом | год: {self.year}')
    def __str__(self):
        return f'{self.__class__.__name__}({self.address})'

class Apartment(Property):
    def __init__(self, address, area, price, year,
                 floor, rooms, balcony, kind):
        super().__init__(address, area, price, year)
        self.floor   = floor
        self.rooms   = rooms
        self.balcony = balcony
        self.kind    = kind     # новостройка / вторичка
    def describe(self):
        balcony = 'есть' if self.balcony else 'нет'
        return (f'[Квартира] {super().describe()} | этаж: {self.floor} | '
                f'комнат: {self.rooms} | балкон: {balcony} | тип: {self.kind}')

class House(Property):
    def __init__(self, address, area, price, year,
                 floors, land, material, garage):
        super().__init__(address, area, price, year)
        self.floors   = floors
        self.land     = land        # соток
        self.material = material    # кирпич / дерево / газобетон
        self.garage   = garage
    def describe(self):
        garage = 'есть' if self.garage else 'нет'
        return (f'[Дом] {super().describe()} | этажей: {self.floors} | '
                f'участок: {self.land} соток | материал: {self.material} | '
                f'гараж: {garage}')


# Использование
objects = [
    Apartment('ул. Киевская, 10', 65, 6500000, 2022, 4, 2, True, 'новостройка'),
    Apartment('пр. Чуй, 120', 48, 4200000, 1985, 2, 2, False, 'вторичка'),
    House('ул. Садовая, 5', 140, 11000000, 2015, 2, 6, 'кирпич', True),
    House('ул. Горная, 18', 90, 5500000, 2008, 1, 8, 'газобетон', False),
]

print(f'Всего объектов: {Property.total_properties}')
print()

budget = 6000000
for obj in objects:
    print(obj.describe())
    print(f'Цена за кв.м: {obj.price_per_sqm():.2f} сом')
    print('Возраст:', obj.age(), 'лет')
    print('По бюджету:', obj.is_affordable(budget))
    print()

best = min(objects, key=lambda o: o.price_per_sqm())
print('Лучшее соотношение цена/площадь:', best)
print()

print(issubclass(House, Property))      # True
print(isinstance(objects[0], Property))   # True