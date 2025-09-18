import math

def f(x):
    return 2.2 * x - 2**x

def phi(x):
    return 2**x / 2.2

def dphi(x):
    return (math.log(2) * 2**x) / 2.2

def simple_iteration(a, b, eps=0.001, max_iter=10):
    print("\nМетод простої ітерації\n")
    print(f"Введені: a={a}, b={b}, eps={eps}\n")

    fa, fb = f(a), f(b)
    print("Перевірка умови f(a)*f(b)<0 :")
    print(f"f(a)={fa:.6f}, f(b)={fb:.6f}, f(a)*f(b)={fa*fb:.6f}\n")

    print("Перевірка достатньої умови збіжності |φ'(x)| < 1 :")
    dphi_a, dphi_b = dphi(a), dphi(b)
    print(f"φ'(a) = {dphi_a:.3f}, φ'(b) = {dphi_b:.3f}")
    if abs(dphi_a) < 1 and abs(dphi_b) < 1:
        print("Перевірка виконана успішно, всі параметри задовільняють умові збіжності.\n")
    else:
        print("Увага! Умова збіжності не виконується.\n")
        return 0

    x0 = (a + b) / 2
    print(f"Початкове наближення x0 = {x0}")

    for k in range(1, max_iter + 1):
        x1 = phi(x0)
        delta = abs(x1 - x0)
        if delta < eps:
            print("\nРезультат обчислення 2.2 * x - 2**x:")
            print(f"x = {x1:.6f}")
            print(f"Кількість ітерацій = {k}")
            print(f"Похибка обчислень = {delta:.6e}")
            return x1
        x0 = x1

    print("Досягнуто максимум ітерацій!")
    return x0

print("Вкажіть проміжок для дослідження функції:")
a = float(input("Введіть a: "))
b = float(input("Введіть b: "))
eps = float(input("Введіть точність ε: "))

simple_iteration(a, b, eps)