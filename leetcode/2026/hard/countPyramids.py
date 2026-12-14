

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        dp = [row[:] for row in grid]
        res = 0
        for i in range(1, n):
            curr_pyramids = 0
            for j in range(1, m - 1):
                if grid[i][j] == 1:
                    dp[i][j] = min(dp[i - 1][j], dp[i - 1][j - 1], dp[i - 1][j + 1]) + 1
                if dp[i][j] > 1:
                    curr_pyramids += dp[i][j] - 1
            res += curr_pyramids
        dp = [row[:] for row in grid]
        for i in range(n - 2, -1, -1):
            curr_pyramids = 0
            for j in range(m - 2, 0, -1):
                if grid[i][j] == 1:
                    dp[i][j] = min(dp[i + 1][j], dp[i + 1][j - 1], dp[i + 1][j + 1]) + 1
                if dp[i][j] > 1:
                    curr_pyramids += dp[i][j] - 1
            res += curr_pyramids
        return res

obj = Solution()
grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
print(obj.countPyramids(grid))
