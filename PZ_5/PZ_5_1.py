"""Составить функцию для решения задачи - из заданного числа вычли сумму его цифр. Из результата снова вычли сумму цифр.
Через сколько таких действий получится 0?-"""
def count_steps(n):
    steps = 0 #Счетчик действий
    while n > 0:
        temp = n
        total = 0

        while temp > 0:
            total = total + (temp % 10) # Берем посл цифру и прибавляем
            temp = temp // 10

        n = n - total
        steps = steps + 1

    return steps

print(count_steps(22))
