def print_matrix(matrix, labels, title):
    """Печатает матрицу смежности с подписями строк и столбцов"""
    print(f"\n{title}")
    print("=" * 50)
    
    n = len(matrix)
    
    # Заголовок столбцов
    header = "    " + " ".join(f"{label:>2}" for label in labels)
    print(header)
    print("    " + "-" * (3 * n))
    
    # Строки матрицы
    for i in range(n):
        row_str = f"{labels[i]:2} |"
        for j in range(n):
            row_str += f" {matrix[i][j]:2}"
        print(row_str)

# Матрица 1
matrix1 = [
    [0, 1, 0, 1],
    [1, 0, 1, 0],
    [0, 1, 0, 1],
    [1, 0, 1, 0]
]
labels1 = ['a', 'b', 'c', 'd']

# Матрица 2
matrix2 = [
    [0, 1, 1, 0, 0],
    [1, 0, 1, 1, 1],
    [1, 1, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 1, 0, 0, 0]
]
labels2 = ['x', 'z', 'u', 'v', 'y']

# Матрица 3
matrix3 = [
    [0, 0, 0, 1, 0, 1, 0],
    [0, 0, 1, 0, 0, 1, 1],
    [0, 1, 0, 0, 1, 0, 0],
    [1, 0, 0, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 0, 0],
    [1, 1, 0, 1, 0, 0, 1],
    [0, 1, 0, 0, 0, 1, 0]
]
labels3 = ['1', '2', '3', '4', '5', '6', '7']

# Печатаем все матрицы
print("МАТРИЦЫ СМЕЖНОСТИ ДЛЯ ТРЁХ ГРАФОВ")
print("=" * 50)

print_matrix(matrix1, labels1, "ГРАФ 1 (a, b, c, d)")
print_matrix(matrix2, labels2, "ГРАФ 2 (x, z, u, v, y)")
print_matrix(matrix3, labels3, "ГРАФ 3 (1, 2, 3, 4, 5, 6, 7)")

print("\n" + "=" * 50)
print("Скопируйте этот вывод или сделайте скриншот для Word")