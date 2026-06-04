def Newton(f, df, x0, ep = 1e-6, bk = 100):
    x = x0
    for i in range(bk):
        fx = f(x)
        dfx = df(x)
        if dfx == 0:
            raise ValueError('Ошибка')
        n = x - fx/dfx
        if abs(n - x) < ep:
            return n, i+1, f(n)
        x = n
    raise RuntimeError(f'Метод Ньютона не сошелся за: {bk}')
def f(x):
    return x ** 3 - 2*x - 5
def df(x):
    return 3 * x ** 2 - 2
x0 = 2
ep = 1e-6
try:
    root, s, f_root = Newton(f, df, x0, ep)
    print(f'Корень уравнения: x = {root:.6f}')
    print(f'Количество итераций: {s}')
    print(f'f({root:.6f}) = {f_root:.8f}')
except Exception as e:
    print(e)