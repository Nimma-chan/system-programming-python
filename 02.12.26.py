# #--------1
# def print_matrix(rows: int, columns: int, str_values: str) -> None:
#     numbers = str_values.split()
#     for i in range(rows):
#         row = numbers[i * columns:(i + 1) * columns]
#         print(*row)
#
# if __name__ == "__main__":
#     number_rows = int(input("Количество строк: "))
#     number_cols = int(input("Количество столбцов: "))
#     line = input("Числа через пробел: ")
#     print_matrix(number_rows, number_cols, line)
#
# #--------2
# def f(matrix: list[list[int]], diag: bool = True) -> list[int]:
#     n = len(matrix)
#     result = []
#     for i in range(n):
#         if diag:
#             result.append(matrix[i][i])
#         else:
#             result.append(matrix[n - 1 - i][i])
#     return result
#
# if __name__ == "__main__":
#     matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
#     print(*f(matrix))
#     print(*f(matrix, diag=False))
#
# #--------3
# def find_department(list_papers: list[int], k: int) -> int:
#     total = sum(list_papers)
#     k %= total
#     if k == 0:
#         return 0
#     for i in range(len(list_papers)):
#         if k < list_papers[i]:
#             return i
#         k -= list_papers[i]
#     return 0
#
# if __name__ == "__main__":
#     print(find_department([5, 1, 5], 22))
#     print(find_department([3, 4, 1, 2], 25))
#
# #--------4
# def shift(s: str, nums: list[int]) -> str:
#     n = len(s)
#     suff = [0] * (n + 1)
#     for j in range(n - 1, -1, -1):
#         suff[j] = suff[j + 1] + nums[j]
#     result = []
#     for j in range(n):
#         new_code = (ord(s[j]) - ord('a') + suff[j]) % 26 + ord('a')
#         result.append(chr(new_code))
#     return ''.join(result)
#
# if __name__ == "__main__":
#     print(shift("abc", [3, 5, 9]))
#     print(shift("aaa", [1, 2, 3]))
#
# #--------5.1
# def find_occurrences(matrix: list[list[int]], target: int) -> tuple[int, list[list[int]]]:
#     indices = []
#     for i in range(len(matrix)):
#         for j in range(len(matrix[i])):
#             if matrix[i][j] == target:
#                 indices.append([i, j])
#     return len(indices), indices
#
# if __name__ == "__main__":
#     matrix = [[5, 7], [3, 7]]
#     print(find_occurrences(matrix, 7))
#     print(find_occurrences(matrix, 10))
#
# #--------5.2
# def transpose(matrix: list[list[int]]) -> list[list[int]]:
#     return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]
#
# if __name__ == "__main__":
#     print(transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
#
# #--------5.3
# def is_symmetric(n: int, matrix: list[list[int]]) -> bool:
#     for i in range(n):
#         for j in range(i + 1, n):
#             if matrix[i][j] != matrix[j][i]:
#                 return False
#     return True
#
# if __name__ == "__main__":
#     print(is_symmetric(3, [[0, 1, 2], [1, 5, 3], [2, 3, 4]]))
#     print(is_symmetric(3, [[0, 0, 0], [0, 0, 0], [1, 0, 0]]))

#--------6
# def check_square(grid: list[list[str]], row_start: int, col_start: int, side: int) -> bool:
#     if row_start + side > len(grid) or col_start + side > len(grid[0]):
#         return False
#
#     for r in range(row_start, row_start + side):
#         for c in range(col_start, col_start + side):
#             if grid[r][c] != "1":
#                 return False
#     return True
#
#
# def largest_square_side(grid: list[list[str]]) -> int:
#     height = len(grid)
#     width = len(grid[0])
#     max_side = 0
#
#     for r in range(height):
#         for c in range(width):
#             if grid[r][c] == "1":
#                 limit = min(height - r, width - c)
#                 for side in range(max_side + 1, limit + 1):
#                     if not check_square(grid, r, c, side):
#                         break
#                     max_side = side
#
#     return max_side
#
#
# if __name__ == "__main__":
#     data = [
#         ([["1", "0", "1", "0", "0"],
#           ["1", "0", "1", "1", "1"],
#           ["1", "1", "1", "1", "1"],
#           ["1", "0", "0", "1", "0"]], 2),
#         ([["0", "1"], ["1", "0"]], 1),
#         ([["0"]], 0),
#     ]
#
#     for matrix, expected_side in data:
#         side = largest_square_side(matrix)
#         print(f"Сторона: {side}, площадь: {side * side}")
#         for row in range(side):
#             print(*["1"] * side)
#         print()

#--------7
def count_islands(grid: list[list[str]]) -> int:
    field = [row[:] for row in grid]
    rows = len(field)
    cols = len(field[0])
    total = 0

    def clear_land(r: int, c: int) -> None:
        if r < 0 or r >= rows or c < 0 or c >= cols or field[r][c] != "1":
            return
        field[r][c] = "0"
        clear_land(r - 1, c)
        clear_land(r + 1, c)
        clear_land(r, c - 1)
        clear_land(r, c + 1)

    for r in range(rows):
        for c in range(cols):
            if field[r][c] == "1":
                total += 1
                clear_land(r, c)

    return total


if __name__ == "__main__":
    test_cases = [
        ([["1", "1", "1", "1", "0"],
          ["1", "1", "0", "1", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "0", "0", "0"]], 1),
        ([["1", "1", "0", "0", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "1", "0", "0"],
          ["0", "0", "0", "1", "1"]], 3),
        ([["1", "0"], ["0", "1"]], 2),
        ([["1"], ["0"], ["1"]], 2),
        ([["0"]], 0),
        ([["1"]], 1),
    ]

    for matrix, expected in test_cases:
        result = count_islands(matrix)
        print(f"Результат: {result} (ожидалось: {expected})")
        print()