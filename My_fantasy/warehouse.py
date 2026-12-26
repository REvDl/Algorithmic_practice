


class Warehouse:
    def __init__(self, grid: list[list[int]]):
        self.grid = grid
        self.decision: list[list[int]] = []


    def maxItems(self) -> int:
        n, m = len(self.grid), len(self.grid[0])
        self.decision = [[0] * m for _ in range(n)]
        self.decision[0][0] = self.grid[0][0]

        for j in range(1, m):
            self.decision[0][j] = self.decision[0][j - 1] + self.grid[0][j]

        for i in range(1, n):
            self.decision[i][0] = self.decision[i - 1][0] + self.grid[i][0]

        for i in range(1, n):
            for j in range(1, m):
                self.decision[i][j] = self.grid[i][j] + max(self.decision[i - 1][j], self.decision[i][j - 1])

        return self.decision[n - 1][m - 1]

    def getPath(self) -> list[tuple[int, int]]:
        if not self.decision:
            self.maxItems()
        i = len(self.grid) - 1
        j = len(self.grid[0]) - 1
        path = [(i, j)]
        while i > 0 and j > 0:
            up = self.decision[i - 1][j]
            left = self.decision[i][j - 1]
            if up > left:
                i -= 1
            else:
                j -= 1
            path.append((i, j))

        while i > 0:
            i -= 1
            path.append((i, j))
        while j > 0:
            j -= 1
            path.append((i, j))

        return path[::-1]


grid = [
    [4, 1, 2],
    [1, 2, 2],
    [9, 1, 1]
]
obj = Warehouse(grid)
print(obj.maxItems())
