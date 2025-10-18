number = 9374
a = number % 10        # 4
b = (number // 10) % 10 # 7
c = (number // 100) % 10 # 3
d = (number // 1000) % 10 # 9

total = a + b + c + d
print(f'Сумма цифр числа: {total}')