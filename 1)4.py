def fibonacci(n, m=None):
    if m is None:
        m = {0: 0, 1: 1}
    if n not in m:
        m[n] = fibonacci(n - 1, m) + fibonacci(n - 2, m)
    return m[n]
n = 10
res =fibonacci(n)
print(f'F({n}) = {res}')
