# #--------1
# def reverse_vowels(line):
#     vowels = "aeiouAEIOU"
#     vowels_in_line = [char for char in line if char in vowels]
#     vowels_in_line.reverse()
#     result = list(line)
#     v_index = 0
#     for i in range(len(result)):
#         if result[i] in vowels:
#             result[i] = vowels_in_line[v_index]
#             v_index += 1
#     return "".join(result)
#
# text = input("Введите строку: ")
# print(reverse_vowels(text))
#
# #--------2
# def make_initials(full_name):
#     parts = full_name.split()
#     if len(parts) != 3:
#         return "Ошибка"
#     return f"{parts[0][0]}.{parts[1][0]}.{parts[2][0]}."
#
# print('!!первая пара!!')
# name = input("Введите ФИО: ")
# print(make_initials(name))
#
# #--------3
# def findTarget(targetValue, line):
#     count = 0
#     for char in line:
#         if char in targetValue:
#             count += 1
#     return count
#
# print(findTarget("aA", "aAAbb"))
# print(findTarget("t", "TEXTWORDdoc"))
#
# #--------4
# def last_word_length(line):
#     words = line.strip().split()
#     if not words:
#         return 0
#     last_word = words[-1].strip(".,!?;:\"'")
#     return len(last_word)
#
# print(last_word_length("hello students"))
# print(last_word_length("fly me  to the moon  "))
# print(last_word_length("I found answer in first book."))
#
# #--------5
# import datetime
#
# def format_date(date_str):
#     date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
#     months = {
#         1: "jan", 2: "feb", 3: "mar", 4: "apr", 5: "may", 6: "jun",
#         7: "jul", 8: "aug", 9: "sep", 10: "oct", 11: "nov", 12: "dec"
#     }
#     day = date_obj.day
#     month_name = months[date_obj.month]
#     return f"{day} {month_name}"
#
# print(format_date("2020-01-05"))
# print(format_date("2026-02-01"))
#
# #--------6
# def days_since_new_year(date_str):
#     date_obj = datetime.datetime.strptime(date_str, "%Y-%m-%d")
#     day_of_year = int(date_obj.strftime("%j"))
#     return day_of_year
#
# print(days_since_new_year("2020-01-05"))
# print(days_since_new_year("2026-02-01"))

#--------7
def min_pair_sum(num):
    digits = sorted(list(str(num)))
    num1 = int(digits[0] + digits[3])
    num2 = int(digits[1] + digits[2])
    return num1 + num2

print(min_pair_sum(2932))
print(min_pair_sum(4009))