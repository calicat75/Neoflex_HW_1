class Number:

    def __init__(self, value):
        self.value = value

    # Получение цифры по индексу
    def __getitem__(self, index):
        return int(str(self.value)[index])

    # Умножение числа
    def __mul__(self, other):
        if isinstance(other, list):
            return other * self.value

        return Number(self.value * other)

    # Умножение, когда Number находится справа
    def __rmul__(self, other):
        return self.__mul__(other)

    # Вычитание числа
    def __sub__(self, other):
        return Number(self.value - other)

    # Строковое представление
    def __str__(self):
        return str(self.value)

    def __repr__(self):
        return str(self.value)


# Создаём объект
num = Number(421)

# Получаем цифру по индексу
print(num[1])

# Умножаем число на 2
print(num * 2)

# Вычитаем 320 и умножаем список
print((num - 320) * [1])