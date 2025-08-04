def summa(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        print("На ноль кто делит?!")
        return None

while input("Для продолжения Enter, для выхода q: ") != "q":
    num1 = int(input("Первое число: "))
    num2 = int(input("Второе число: "))
    oper = input("+ или - или * или / : ")

    if oper == "+":
        otvet = summa(num1, num2)
    elif oper == "-":
        otvet = summa(num1, -num2)
    elif oper == "*":
        otvet = multiply(num1, num2)
    elif oper == "/":
        otvet = divide(num1, num2)
    elif oper == "/":
        otvet = poow(num1, num2)
    else:
        print("Что-то не то")
        continue

    if isinstance(otvet, (float, int)):
        print("Итог:", otvet)

print("Лучше возьми калькулятор")