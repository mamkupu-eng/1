def solve(n=8, find=False):
    board = [-1] * n
    sol = []
    def safe(row, col):
        for i in range(row):
            s = board[i]
            if s == col or abs(s - col) == abs(i - row):
                return False
        return True
    def backtrack(row):
        if row == n:
            sol.append(board.copy())
            return True if not find else False
        for col in range(n):
            if safe(row, col):
                board[row] = col
                if backtrack(row + 1):
                    if not find:
                        return True
                board[row] = -1
        return False
    backtrack(0)
    if find:
        return sol
    else:
        return sol[0] if sol else None
def pr(positions):
    n = len(positions)
    board = [['.' for _ in range(n)] for _ in range(n)]
    for row, col in enumerate(positions):
        board[row][col] = 'Ф'
    for row in board:
        print(''.join(row))
def main():
    n = 8
    sol = solve(n, find=False)
    if sol:
        print(f'Решение для {n} ферзей (позиции по строкам, столбцы от 0 до {n-1}):')
        print("Строка: столбец")
        for row, col in enumerate(sol):
            print(f"{row} : {col}")
        pr(sol)
    else:
        print('Решений не найдено')
if __name__ == '__main__':
    main()