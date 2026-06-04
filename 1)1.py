import math

def quadratic(a, b, c):
    print(f"Решение уравнения: {a}x²+{b}x+{c}=0")
    D = b * b - 4 * a * c
    print(f'D = {D}')
    if D < 0:
        print('Действительных корней нет')
        return
    elif D == 0:
        x = -b/(2*a)
        r = (x)
        print(f'Один корень: x={x}')
    else:
        s = math.sqrt(D)
        x1 = (-b + s)/(2*a)
        x2 = (-b - s) / (2 * a)
        r = (x1, x2)
        print(f'Корни уравнения: x1={x1}, x2={x2}')
    print('Проверка по теореме Виета:')
    if len(r) == 1:
        sum_r = 2 * r[0]
        prod_r = r[0] ** 2
    else:
        sum_r = r[0] + r[1]
        prod_r = r[0] * r[1]
    ex_sum = -b/a
    ex_prod = c/a
    print(f'x1+x2={sum_r} (должно быть -b/a={ex_sum})')
    print(f'x1*x2={prod_r} (должно быть -b/a={ex_prod})')
a = 2
b = - 7
c = 3
quadratic(a, b, c)