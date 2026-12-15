

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n, m = len(land), len(land[0])
        dp = [[[-1, -1] for _ in range(m)] for _ in range(n)]
        res = []
        for i in range(n):
            for j in range(m):
                if land[i][j] == 1:
                    dp[i][j] = [i, j]
                    if i > 0 and dp[i - 1][j][0] != -1:
                        dp[i][j][0] = dp[i - 1][j][0]
                    if j > 0 and dp[i][j - 1][1] != -1:
                        dp[i][j][1] = dp[i][j - 1][1]
                    if (i == n - 1 or land[i + 1][j] == 0) and (j == m - 1 or land[i][j + 1] == 0):
                        res.append([dp[i][j][0], dp[i][j][1], i, j])
        return res


obj = Solution()
land = [[1,0,0],[0,1,1],[0,1,1]]
print(obj.findFarmland(land))
