#--------1
# def count_rising_days(filename):
#     with open(filename, encoding="utf-8") as f:
#         data = [(int(l.split()[1][5:7]), int(l.split()[2])) for l in f if l.strip()]
#
#     names = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
#              "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
#     res = {m: 0 for m in range(1, 13)}
#
#     for (m1, t1), (m2, t2) in zip(data, data[1:]):
#         if m1 == m2 and t2 > t1:
#             res[m2] += 1
#
#     for m in range(1, 13):
#         print(f"{names[m-1]}: {res[m]}")
#
# if __name__ == "__main__":
#     count_rising_days("data_weather.txt")
#

#--------2
# with open("data.txt") as f:
#     rows = [line.split(maxsplit=1)[1].replace(",", " ").split() for line in f if line.strip()]
#
# print(f"Строк в файле: {len(rows)}")
#
# n = int(input("Введите номер строки: "))
# nums = sorted(map(int, rows[n - 1]))
# k = len(nums)
# median = nums[k // 2] if k % 2 else (nums[k // 2 - 1] + nums[k // 2]) / 2
#
# print(f"медианное значение в этой строке: {median}")


#--------3
# def is_valid_utf8(data):
#     s = "".join(f"{b:08b}" for b in data)
#     i = 0
#     while i < len(s):
#         if s[i:i+1] == "0":
#             i += 8
#         elif s[i:i+3] == "110":
#             i += 16
#         elif s[i:i+4] == "1110":
#             i += 24
#         elif s[i:i + 5] == "11110":
#             i += 32
#         else:
#             return False
#     return True
#
# print(is_valid_utf8([197, 130, 1]))
# print(is_valid_utf8([235, 140, 4]))

#--------4.1
# def is_symmetric_tree(tree: list[int | None]) -> bool:
# #     def mirror(left: int, right: int) -> bool:
# #         if left >= len(tree) and right >= len(tree):
# #             return True
# #         if left >= len(tree) or right >= len(tree):
# #             return False
# #         if tree[left] != tree[right]:
# #             return False
# #         return mirror(left * 2 + 1, right * 2 + 2) and mirror(left * 2 + 2, right * 2 + 1)
# #
# #     if not tree:
# #         return True
# #     return mirror(1, 2)
# #
# # if __name__ == "__main__":
# #     print(is_symmetric_tree([1, 2, 2, 3, 4, 4, 3]))
# #     print(is_symmetric_tree([1, 2, 2, None, 3, None, 3]))

#--------4.2
# def is_symmetric_tree_verbose(tree: list[int | None]) -> bool:
#     def mirror(left: int, right: int, left_idx: int, right_idx: int) -> bool:
#         if left >= len(tree) and right >= len(tree):
#             return True
#         if left >= len(tree) or right >= len(tree):
#             l_val = tree[left] if left < len(tree) else None
#             r_val = tree[right] if right < len(tree) else None
#             print(f"Данные расходятся в узле {left_idx} (несовпадающие значения: {l_val}, {r_val})")
#             return False
#         if tree[left] != tree[right]:
#             print(f"Данные расходятся в узле {left_idx} (несовпадающие значения: {tree[left]}, {tree[right]})")
#             return False
#         return mirror(left * 2 + 1, right * 2 + 2, left_idx * 2 + 1, right_idx * 2 + 2) and \
#                mirror(left * 2 + 2, right * 2 + 1, left_idx * 2 + 2, right_idx * 2 + 1)
#
#     if not tree:
#         return True
#     return mirror(1, 2, 1, 2)
#
#
# if __name__ == "__main__":
#     for tree in ([1, 2, 2, 3, 4, 4, 3], [1, 2, 2, None, 3, None, 3]):
#         result = is_symmetric_tree_verbose(tree)
#         print(f"Результат: {result}")
#         print()

#--------5.1
# def are_trees_identical(first: list[int | None], second: list[int | None]) -> bool:
#     def compare(i: int, j: int) -> bool:
#         if i >= len(first) and j >= len(second):
#             return True
#         if i >= len(first) or j >= len(second):
#             return False
#         return first[i] == second[j] and compare(i * 2 + 1, j * 2 + 1) and compare(i * 2 + 2, j * 2 + 2)
#
#     return compare(0, 0)
#
# if __name__ == "__main__":
#     print(are_trees_identical([1, 2, 3], [1, 2, 3]))
#     print(are_trees_identical([1, 2, None], [1, None, 2]))
#     print(are_trees_identical([3, 2, 3], [3, 3, 2]))

#--------5.2
def compare_trees(t1: list[int | None], t2: list[int | None]) -> bool:
    def walk(i: int, j: int) -> bool:
        a = t1[i] if i < len(t1) else None
        b = t2[j] if j < len(t2) else None
        same = True
        if a != b:
            print(f"Расхождение в узле {i}: {a} и {b}")
            same = False
        if i * 2 + 1 < len(t1) or j * 2 + 1 < len(t2):
            if not walk(i * 2 + 1, j * 2 + 1):
                same = False
        if i * 2 + 2 < len(t1) or j * 2 + 2 < len(t2):
            if not walk(i * 2 + 2, j * 2 + 2):
                same = False
        return same
    return walk(0, 0)


if __name__ == "__main__":
    print(compare_trees([1, 2, 3], [1, 2, 3]))
    print(compare_trees([1, 2, None], [1, None, 2]))
    print(compare_trees([3, 2, 3], [3, 3, 2]))