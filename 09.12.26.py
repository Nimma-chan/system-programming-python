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

