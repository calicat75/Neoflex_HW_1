class Triangle:
    # Количество сторон треугольника
    number_of_sides = 3

    def __init__(self, angle1, angle2, angle3):
        self.angle1 = angle1
        self.angle2 = angle2
        self.angle3 = angle3

    def check_angles(self):
        # Сумма углов треугольника должна быть равна 180
        if self.angle1 + self.angle2 + self.angle3 == 180:
            return True
        else:
            return False


# Создаём объект класса Triangle
my_triangle = Triangle(90, 30, 60)

# Проверяем количество сторон и сумму углов
print("Number of sides:", my_triangle.number_of_sides)
print("Check angles:", my_triangle.check_angles())