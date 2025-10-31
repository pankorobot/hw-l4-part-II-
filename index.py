# Практическое задание:
# Создать список чисел от 5 до 100
# Создать список нечетных чисел от 5 до 100
# Есть список слов, создать список который будет содержать первые буквы из каждого слова
# Не связано с компрехеншенами. Из прошлого списка сделать строку
# Есть список чисел. Создать список на его основе, но взять только отрицательные значения
# Создать список квадратов чисел в указанном пользователем диапазоне
# Используя any, выяснить есть ли в списке положительные числа
# Используя all, выяснить все ли числа в списке четные


# numbers = []
# for i in range(5, 101):
#     numbers.append(i)
# print("Числа от 5 до 100:", numbers)

# odd_numbers = []
# for x in range(5, 101):
#     if x % 2 != 0:
#         odd_numbers.append(x)
# print("Нечетные числа от 5 до 100:", odd_numbers)

# words = ["яблоко", "банан", "вишня", "груша", "дыня"]
# first_letters = []
# for word in words:
#     first_letters.append(word[0])
# print("Первые буквы:", first_letters)

# # first_letters_str = ""
# # for letter in first_letters:
# #     first_letters_str += letter
# # print("Строка из первых букв:", first_letters_str) # 1 вариант решения

# first_letters_str = "".join(first_letters)
# print("И вот снова строка из списка:", first_letters_str) # 2 вариант решения

# num_list = [123, -10, 6, 8,-1000, 556]
# neg_nums = []
# for num in num_list:
#     if num < 0:
#         neg_nums.append(num)
# print("Отрицательные числа из списка:", neg_nums)

# while True:
#     try:
#         start = int(input("Введите начало диапозона: "))
#         end = int(input("Введите конец диапозона: "))
#         break
#     except ValueError:
#         print("Ошибка: пожалуйста введите только целые числа!")

# squares = []
# for y in range(start, end + 1):
#     squares.append( y * y)
# print(f"Квадраты чисел от {start} до {end}:", squares)


# num_list1 = [10, -11, 100, 20, 15, -1, "Apple"]
# has_positive = any(isinstance(x, (int, float)) and x > 0 for x in num_list1)
# print("Есть ли положительные числа в списке?", has_positive)

# all_even = all(isinstance(q, (int, float)) and q % 2 == 0 for q in num_list1)
# print("Все ли числа четные?", all_even)
