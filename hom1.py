class Employee:
    total_employees = 0   # счётчик всех сотрудников

    def __init__(self, name, position, base_salary, experience):
        self.name        = name
        self.position    = position
        self.base_salary = base_salary
        self.experience  = experience
        Employee.total_employees += 1

    def salary(self):
        return self.base_salary

    def introduce(self):
        return (f'{self.name} | должность: {self.position} | '
                f'стаж: {self.experience} лет')

    def __str__(self):
        return f'{self.__class__.__name__}({self.name})'


class Manager(Employee):
    def __init__(self, name, base_salary, experience, department, subordinates, bonus_percent):
        super().__init__(name, 'Менеджер', base_salary, experience)
        self.department    = department
        self.subordinates  = subordinates
        self.bonus_percent = bonus_percent

    def salary(self):              # переопределяем
        return self.base_salary * (1 + self.bonus_percent / 100)

    def introduce(self):
        base = super().introduce()   # используем метод родителя
        return (f'[Менеджер] {base} | отдел: {self.department} | '
                f'подчинённых: {self.subordinates} | бонус: {self.bonus_percent}%')


class Developer(Employee):
    def __init__(self, name, base_salary, experience, language, level):
        super().__init__(name, 'Разработчик', base_salary, experience)
        self.language = language
        self.level    = level

    def salary(self):              # переопределяем
        bonuses = {'junior': 0, 'middle': 30, 'senior': 60}
        bonus = bonuses.get(self.level, 0)
        return self.base_salary * (1 + bonus / 100)

    def introduce(self):
        return (f'[Разработчик] {super().introduce()} | '
                f'язык: {self.language} | уровень: {self.level}')


# Использование
team = [
    Manager('Айгуль',   70000, 6, 'Разработка', 5, 25),
    Manager('Бекзат',   65000, 4, 'Аналитика',  3, 20),
    Developer('Данияр', 50000, 1, 'Python', 'junior'),
    Developer('Эрлан',  60000, 3, 'Python', 'middle'),
    Developer('Сабина', 80000, 7, 'Java',   'senior'),
    Developer('Тимур',  55000, 2, 'JS',     'middle'),
]

print(f'Всего сотрудников: {Employee.total_employees}')
print()

total_fund = 0
for emp in team:
    print(emp.introduce())
    print('Зарплата:', emp.salary())
    total_fund += emp.salary()
    print()

print(f'Зарплатный фонд: {total_fund}')
print()

print(issubclass(Manager, Employee))    # True
print(isinstance(team[0], Employee))    # True
