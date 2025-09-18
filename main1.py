import math

def f(x):
    return 2.2 * x - 2**x

def f1(x):
    return 2.2 - (2**x) * math.log(2)

def f2(x):
    return -(2**x) * (math.log(2))**2

print("\nМетод Ньютона\n")

a = float(input("Вкажіть a: "))
b = float(input("Вкажіть b: "))
eps = float(input("Вкажіть точність ε: "))

fa, fb = f(a), f(b)
print(f"Перевірка умови f(a)*f(b)<0 :")
print(f"f(a)={fa:.3f}, f(b)={fb:.3f}, f(a)*f(b)={fa*fb:.3f}")

if fa * fb > 0:
    print("На цьому проміжку кореня немає або їх декілька.")
    exit()


print("\nПерша похідна функції: f1(x) = 2.2 - 2^x*ln(2)")
print(f"f1(a)={f1(a):.3f}, f2(b)={f1(b):.3f}")

print("\nДруга похідна функції: f2(x) = -(2^x)*(ln(2))^2")
print(f"f2(a)={f2(a):.3f}, f2(b)={f2(b):.3f}")

if f1(a) * f1(b) > 0:
    print("\nf1(a) та f1(b) мають однаковий знак — умова виконується")
else:
    print("\nf1(a) та f1(b) мають різні знаки. Спробуй ще!")
    exit()

if f2(a) * f2(b) > 0:
    print("\nf2(a) та f2(b) мають однаковий знак — умова виконується")
else:
    print("\nf2(a) та f2(b) мають різні знаки. Спробуй ще!")
    exit()

if f(a) * f2(a) > 0:
    x0 = a
else:
    x0 = b

    print("\nПеревірка умов для вибору початкової точки:")

m = abs(f1(b))
M = abs(f2(a))
eps0 = math.sqrt(2 * m * eps / M)

print(f"\nЗначення для формули ε0:")
print(f"m = |f'(b)| = {m:.3f},  M = |f''(a)| = {M:.3f}")
print(f"ε0 = {eps0:.3f}")

iteration = 0
while True:
    iteration += 1
    x1 = x0 - f(x0)/f1(x0)
    print(f"Ітерація {iteration}: x = {x1:.3f}")
    
    if abs(x1 - x0) < eps:
        break
    x0 = x1

print("\nРезультат обчислення 2.2 * x - 2**x:")
print(f"x = {x1:.3f}")
print(f"Кількість ітерацій: {iteration}")
print(f"Похибка обчисленнь: {abs(x1-x0):.6f}")