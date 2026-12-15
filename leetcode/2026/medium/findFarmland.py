

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n, m = len(land), len(land[0])
        res = []
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                    d, r = i, j
                    while d != n - 1 and land[d + 1][j] != 0:
                        d += 1
                    while r != m - 1 and land[i][r + 1] != 0:
                        r += 1
                    res.append([i, j, d, r])
        return res


obj = Solution()
land = [[1,0,0],[0,1,1],[0,1,1]]
print(obj.findFarmland(land))
