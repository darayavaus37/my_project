print('Калькулятор')
a = float(input('введите первое число: '))
b = float(input('введите второе число: '))

operation = input('введите операцию: + - * / ')

if operation == '+':
    print('результат:', a + b)
elif operation == '-':
    print('результат:', a - b)
elif operation == '*':
    print('результат:', a * b)
elif operation == '/':
    print('результат:', a / b)
else: 
    print('Произошла ошибка! Попробуйте еще раз!')











