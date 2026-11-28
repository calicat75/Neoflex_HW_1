import math


class Circle:

    def __init__(self, radius):
        self.radius = radius

    # Свойство радиуса: чтение и изменение
    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value

    # Диаметр: только для чтения
    @property
    def diameter(self):
        return self.radius * 2

    # Вычисление площади
    def area(self):
        return math.pi * self.radius ** 2

    # Вычисление длины окружности
    def circumference(self):
        return 2 * math.pi * self.radius

    # Строковое представление объекта
    def __str__(self):
        return f"Circle with radius: {self.radius}"

    # Представление для отладки
    def __repr__(self):
        return f"Circle({self.radius})"

    # Сравнение двух окружностей
    def __eq__(self, other):
        if not isinstance(other, Circle):
            return NotImplemented

        return self.radius == other.radius


# Создаём объекты
c1 = Circle(5)
c2 = Circle(3)
c3 = Circle(5)

# Проверяем работу методов
print(c1)
print(c2)

print(c1.area())
print(c2.circumference())

print(c1.diameter)

print(c1 == c2)
print(c1 == c3)

# Изменяем радиус
c1.radius = 8

print(c1)
print(c1.area())

# Проверяем repr
print(repr(c1))