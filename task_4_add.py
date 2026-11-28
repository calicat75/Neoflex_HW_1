class add:

    def __init__(self, value):
        self.value = value

    # Позволяет вызывать объект как функцию
    def __call__(self, value):
        return add(self.value + value)

    # Позволяет выводить объект через print()
    def __str__(self):
        return str(self.value)

    # Позволяет сравнивать объект с числом
    def __eq__(self, other):
        if isinstance(other, add):
            return self.value == other.value

        return self.value == other

    # Позволяет использовать объект в арифметических выражениях
    def __repr__(self):
        return str(self.value)


# Проверяем работу класса
print(add(1)(2)(3)(4))

print(add(5))

print(add(5) == 5)