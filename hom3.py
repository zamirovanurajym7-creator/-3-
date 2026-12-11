class Appliance:
    total_appliances = 0   # счётчик всех приборов

    def __init__(self, brand, power, price, energy_class):
        self.brand        = brand
        self.power        = power          # Вт
        self.price        = price
        self.energy_class = energy_class   # A++ / A+ / A / B / C
        Appliance.total_appliances += 1
    def spec(self):
        return (f'{self.brand} | мощность: {self.power} Вт | '
                f'цена: {self.price} сом | класс: {self.energy_class}')
    def energy_cost(self, hours, rate):
        return self.power / 1000 * hours * rate
    def compare(self, other):
        cheaper = self if self.price <= other.price else other
        economy = self if self.power <= other.power else other
        return f'Дешевле: {cheaper} | экономичнее: {economy}'
    def __str__(self):
        return f'{self.__class__.__name__}({self.brand})'

class WashingMachine(Appliance):
    def __init__(self, brand, power, price, energy_class,
                 drum, modes, temperature):
        super().__init__(brand, power, price, energy_class)
        self.drum        = drum          # кг
        self.modes       = modes
        self.temperature = temperature
    def spec(self):
        return (f'[Стиральная машина] {super().spec()} | барабан: {self.drum} кг | '
                f'режимы: {", ".join(self.modes)} | стирка: {self.temperature} °C')

class Refrigerator(Appliance):
    def __init__(self, brand, power, price, energy_class,
                 volume, chambers, freezer_temp):
        super().__init__(brand, power, price, energy_class)
        self.volume       = volume       # л
        self.chambers     = chambers
        self.freezer_temp = freezer_temp
    def spec(self):
        return (f'[Холодильник] {super().spec()} | объём: {self.volume} л | '
                f'камер: {self.chambers} | морозилка: {self.freezer_temp} °C')


# Использование
devices = [
    WashingMachine('LG', 2000, 35000, 'A++', 7, ['хлопок', 'быстрая'], 60),
    WashingMachine('Samsung', 2200, 30000, 'A+', 6, ['хлопок', 'шерсть'], 40),
    Refrigerator('Bosch', 150, 55000, 'A+', 350, 2, -18),
    Refrigerator('Beko', 180, 32000, 'A', 300, 2, -16),
]

print(f'Всего приборов: {Appliance.total_appliances}')
print()

for device in devices:
    print(device.spec())
    print(f'Электроэнергия за 100 ч: {device.energy_cost(100, 2.5):.2f} сом')
    print()

print(devices[0].compare(devices[1]))
print(devices[2].compare(devices[3]))
print()

print(issubclass(Refrigerator, Appliance))   # True
print(isinstance(devices[0], Appliance))     # True