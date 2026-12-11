class Mountain:
    total_mountains = 0   # счётчик всех вершин

    def __init__(self, name, height, country, first_ascent):
        self.name         = name
        self.height       = height          # м
        self.country      = country
        self.first_ascent = first_ascent    # год
        Mountain.total_mountains += 1
    def describe(self):
        return (f'{self.name} | высота: {self.height} м | '
                f'страна: {self.country} | восхождение: {self.first_ascent}')
    def is_highaltitude(self):
        return self.height > 5000
    def climbing_difficulty(self):
        return 'сложная' if self.is_highaltitude() else 'средняя'
    def __str__(self):
        return f'{self.__class__.__name__}({self.name})'

class Peak(Mountain):
    def __init__(self, name, height, country, first_ascent,
                 difficulty, route, length):
        super().__init__(name, height, country, first_ascent)
        self.difficulty = difficulty    # 1-5
        self.route      = route         # ледовый / скальный / смешанный
        self.length     = length        # км
    def describe(self):
        return (f'[Пик] {super().describe()} | сложность: {self.difficulty} | '
                f'маршрут: {self.route} | длина: {self.length} км')
    def climbing_difficulty(self):
        levels = {1: 'очень лёгкая', 2: 'лёгкая', 3: 'средняя',
                  4: 'сложная', 5: 'очень сложная'}
        return levels[self.difficulty]

class Volcano(Mountain):
    def __init__(self, name, height, country, first_ascent,
                 status, last_eruption, crater):
        super().__init__(name, height, country, first_ascent)
        self.status        = status    # активный / спящий / потухший
        self.last_eruption = last_eruption
        self.crater        = crater    # диаметр, м
    def describe(self):
        return (f'[Вулкан] {super().describe()} | статус: {self.status} | '
                f'извержение: {self.last_eruption} | кратер: {self.crater} м')


# Использование (данные приблизительные)
mountains = [
    Peak('Пик Ленина', 7134, 'Кыргызстан/Таджикистан', 1928, 4, 'ледовый', 15),
    Peak('Эверест', 8849, 'Непал/Китай', 1953, 5, 'смешанный', 20),
    Peak('Маттерхорн', 4478, 'Швейцария/Италия', 1865, 4, 'скальный', 6),
    Volcano('Эльбрус', 5642, 'Россия', 1829, 'спящий', 50, 250),
    Volcano('Фудзияма', 3776, 'Япония', 663, 'спящий', 1707, 700),
    Volcano('Котопахи', 5897, 'Эквадор', 1872, 'активный', 2023, 800),
]

print(f'Всего вершин: {Mountain.total_mountains}')
print()

for mountain in mountains:
    print(mountain.describe())
    print('Высокогорная:', mountain.is_highaltitude())
    print('Сложность восхождения:', mountain.climbing_difficulty())
    print()

print(issubclass(Volcano, Mountain))      # True
print(isinstance(mountains[0], Mountain))   # True