class My_matrix:

    def __init__(self, __row=None, __column=None):
        if __row is None:
            __row = []

        if __column is None:
            __column = []

        # Сохраняем матрицу
        self.__row = [row[:] for row in __row]

        self.__column = __column[:]

        # Проверяем правильность размеров матрицы
        if self.__row:
            expected_columns = len(self.__row[0])

            for row in self.__row:
                if len(row) != expected_columns:
                    raise ValueError("All rows must have the same length")

    # Получение количества строк
    @property
    def rows(self):
        return len(self.__row)

    # Получение количества столбцов
    @property
    def columns(self):
        if not self.__row:
            return 0

        return len(self.__row[0])

    # Поддержка итерации
    def __iter__(self):
        return iter(self.__row)

    # Получение элемента матрицы
    def __getitem__(self, index):
        return self.__row[index]

    # Изменение элемента матрицы
    def __setitem__(self, index, value):
        if len(value) != self.columns:
            raise ValueError("Invalid row length")

        self.__row[index] = value

    # Проверка квадратной матрицы
    def check_is_square(self):
        return self.rows == self.columns

    # Вычисление следа матрицы
    def trace(self):
        if not self.check_is_square():
            return "Only square matrices have trace"

        result = 0

        for i in range(self.rows):
            result += self.__row[i][i]

        return result

    # Сложение матриц
    def __add__(self, other):
        if not isinstance(other, My_matrix):
            return NotImplemented

        if self.rows != other.rows or self.columns != other.columns:
            return "Matrices must have same dimensions to be added"

        result = []

        for i in range(self.rows):
            row = []

            for j in range(self.columns):
                row.append(
                    self.__row[i][j] + other.__row[i][j]
                )

            result.append(row)

        return My_matrix(result)

    # Вычитание матриц
    def __sub__(self, other):
        if not isinstance(other, My_matrix):
            return NotImplemented

        if self.rows != other.rows or self.columns != other.columns:
            return "Matrices must have same dimensions to be subtracted"

        result = []

        for i in range(self.rows):
            row = []

            for j in range(self.columns):
                row.append(
                    self.__row[i][j] - other.__row[i][j]
                )

            result.append(row)

        return My_matrix(result)

    # Умножение матриц
    def __mul__(self, other):
        if not isinstance(other, My_matrix):
            return NotImplemented

        # Проверяем возможность умножения
        if self.columns != other.rows:
            raise ValueError(
                "Number of columns in first matrix "
                "must equal number of rows in second matrix"
            )

        result = []

        for i in range(self.rows):
            row = []

            for j in range(other.columns):

                value = 0

                for k in range(self.columns):
                    value += (
                        self.__row[i][k] *
                        other.__row[k][j]
                    )

                row.append(value)

            result.append(row)

        return My_matrix(result)

    # Строковое представление матрицы
    def __str__(self):
        return "\n".join(str(row) for row in self.__row)

    def __repr__(self):
        return f"My_matrix({self.__row})"


# Создаём первую матрицу
our_matrix = My_matrix([
    [3, 4, -3, 5, 1],
    [6, 19, 81, 2, 6],
    [5, 3, 2, 3, 1],
    [3, 5, 7, 8, 9]
])


# Проверяем итерацию
for our_rows in our_matrix:
    print(our_rows)


print('\n')

# Количество строк и столбцов
print('Number of rows', our_matrix.rows, '\n')

print('Number of columns', our_matrix.columns, '\n')


# Получение элемента
print('Getting matrix element', our_matrix[2][1], '\n')


# Изменение элемента
print('Setting the matrix element', '\n')

our_matrix[1][2] = 7


# Проверка квадратной матрицы
print(
    'Check if matrix is square',
    our_matrix.check_is_square(),
    '\n'
)


# Вычисление следа
print('Get the trace of matrix', our_matrix.trace(), '\n')


# Создаём вторую матрицу
ax = My_matrix([
    [2, 4, 6, 8, 2, 4],
    [1, 2, 3, 4, 5, 6],
    [1, 3, 5, 7, 9, 1],
    [9, 8, 7, 6, 5, 4],
    [4, 4, 4, 4, 4, 4]
])


# Сложение матриц
print(ax + our_matrix)


# Вычитание матриц
print(our_matrix - ax, '\n')


# Умножение матриц
multiplication = our_matrix * ax

for mult_row in multiplication:
    print(mult_row)