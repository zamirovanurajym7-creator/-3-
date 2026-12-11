class Instrument:
    total_instruments = 0   # счётчик всех инструментов

    def __init__(self, name, country, year, category):
        self.name     = name
        self.country  = country
        self.year     = year        # год создания
        self.category = category    # струнный / духовой / ударный / клавишный
        Instrument.total_instruments += 1
    def play(self):
        return f'{self.name} играет'
    def tune(self):
        return f'{self.name} настраивается'
    def describe(self):
        return (f'{self.name} | страна: {self.country} | '
                f'год: {self.year} | тип: {self.category}')
    def __str__(self):
        return f'{self.__class__.__name__}({self.name})'

class StringInstrument(Instrument):
    def __init__(self, name, country, year, strings, material, kind):
        super().__init__(name, country, year, 'струнный')
        self.strings  = strings
        self.material = material    # материал деки
        self.kind     = kind        # смычковый / щипковый
    def play(self):
        if self.kind == 'смычковый':
            return f'{self.name}: звучит под смычком'
        return f'{self.name}: звучат щипки струн'
    def tune(self):
        return f'{self.name}: настраиваем струны ({self.strings})'
    def describe(self):
        return (f'[Струнный] {super().describe()} | струн: {self.strings} | '
                f'дека: {self.material} | вид: {self.kind}')

class WindInstrument(Instrument):
    def __init__(self, name, country, year, note_range, material, kind):
        super().__init__(name, country, year, 'духовой')
        self.note_range = note_range
        self.material   = material    # металл / дерево
        self.kind       = kind        # медный / деревянный
    def play(self):
        return f'{self.name}: звучит от потока воздуха'
    def tune(self):
        return f'{self.name}: подстраиваем длину трубки'
    def describe(self):
        return (f'[Духовой] {super().describe()} | диапазон: {self.note_range} | '
                f'материал: {self.material} | вид: {self.kind}')


# Оркестр
orchestra = [
    StringInstrument('Скрипка', 'Италия', 1550, 4, 'ель', 'смычковый'),
    StringInstrument('Комуз', 'Кыргызстан', 'древний', 3, 'абрикос', 'щипковый'),
    WindInstrument('Труба', 'Германия', 1818, 'F#3-C6', 'металл', 'медный'),
    WindInstrument('Кларнет', 'Германия', 1700, 'D3-B6', 'дерево', 'деревянный'),
]

print(f'Всего инструментов: {Instrument.total_instruments}')
print()

for instrument in orchestra:
    print(instrument.describe())
    print(instrument.tune())
    print(instrument.play())
    print()

print(issubclass(StringInstrument, Instrument))   # True
print(isinstance(orchestra[0], Instrument))       # True