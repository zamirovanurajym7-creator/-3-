class TourPackage:
    total_tours = 0   # счётчик всех туров

    def __init__(self, name, country, days, base_price):
        self.name       = name
        self.country    = country
        self.days       = days
        self.base_price = base_price   # цена на 1 человека
        TourPackage.total_tours += 1
    def describe(self):
        return (f'{self.name} | страна: {self.country} | '
                f'дней: {self.days} | цена: {self.base_price} сом')
    def total_price(self, persons):
        return self.base_price * persons
    def season_discount(self, month):
        return 0   # скидка в процентах
    def __str__(self):
        return f'{self.__class__.__name__}({self.name})'

class BeachTour(TourPackage):
    def __init__(self, name, country, days, base_price,
                 resort, hotel, flight, food):
        super().__init__(name, country, days, base_price)
        self.resort = resort
        self.hotel  = hotel     # 3, 4, 5 звёзд
        self.flight = flight    # включён ли перелёт
        self.food   = food      # BB / HB / AI
    def describe(self):
        flight = 'включён' if self.flight else 'не включён'
        return (f'[Пляжный] {super().describe()} | курорт: {self.resort} | '
                f'отель: {self.hotel}* | перелёт: {flight} | питание: {self.food}')
    def total_price(self, persons):
        food_price = {'BB': 0, 'HB': 5000, 'AI': 12000}
        price = super().total_price(persons) + food_price[self.food] * persons
        if self.flight:
            price += 20000 * persons
        return price
    def season_discount(self, month):
        return 20 if month in (11, 12, 1, 2) else 0

class AdventureTour(TourPackage):
    def __init__(self, name, country, days, base_price,
                 route, level, equipment, guide):
        super().__init__(name, country, days, base_price)
        self.route     = route
        self.level     = level       # лёгкий / средний / сложный
        self.equipment = equipment
        self.guide     = guide
    def describe(self):
        guide = 'включён' if self.guide else 'не включён'
        return (f'[Приключение] {super().describe()} | маршрут: {self.route} | '
                f'уровень: {self.level} | снаряжение: {", ".join(self.equipment)} | '
                f'гид: {guide}')
    def total_price(self, persons):
        price = super().total_price(persons)
        if self.guide:
            price += 1000 * self.days
        return price
    def season_discount(self, month):
        return 15 if month in (3, 4, 10, 11) else 0


# Использование
tours = [
    BeachTour('Солнце', 'Турция', 7, 40000, 'Анталья', 5, True, 'AI'),
    BeachTour('Лагуна', 'ОАЭ', 5, 50000, 'Дубай', 4, True, 'HB'),
    BeachTour('Иссык-Куль', 'Кыргызстан', 6, 18000, 'Чолпон-Ата', 3, False, 'BB'),
    AdventureTour('Ала-Куль', 'Кыргызстан', 4, 12000, 'Каракол - Алтын-Арашан',
                  'средний', ['палатка', 'спальник'], True),
    AdventureTour('Сон-Куль', 'Кыргызстан', 3, 9000, 'Кочкор - Сон-Куль',
                  'лёгкий', ['рюкзак'], False),
    AdventureTour('Гималаи', 'Непал', 14, 90000, 'Лукла - базовый лагерь',
                  'сложный', ['палатка', 'треккинговые палки'], True),
]

print(f'Всего туров: {TourPackage.total_tours}')
print()

persons, month = 2, 11
for tour in tours:
    price = tour.total_price(persons)
    discount = tour.season_discount(month)
    print(tour.describe())
    print(f'Цена на {persons} чел.: {price} сом')
    print(f'Скидка: {discount}% | итого: {price * (100 - discount) / 100} сом')
    print()

print(issubclass(BeachTour, TourPackage))   # True
print(isinstance(tours[0], TourPackage))    # True