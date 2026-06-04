def bub(bk):
    n = len(bk)
    a = bk[:]
    print(f'Исходный массив:{a}')
    for i in range(n - 1):
        print(f'Проход {i + 1}:')
        s = False
        for j in range(n - 1 - i):
            print(f"Сравнение ({a[j]} {a[j+1]}):", end="")
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                print(f'{a[j+1]} <-> {a[j]} <-> {a}')
                s = True
            else:
                print('обмена нет')
        print(f'Результат прохода {i+1}: {a}')
        if not s:
            break
    print(f'Отсортированный массив: {a}')
    return a
bk = [5, 1, 4, 2, 8]
bub(bk)