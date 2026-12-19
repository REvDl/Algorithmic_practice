

class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        n = len(events)
        dp = [[float('-inf')] * (n + 1) for _ in range(3)]
        for s in range(3):
            dp[s][1] = events[0][s]
        for round in range(1, n):
            new_dp = [[float('-inf')] * (n + 1) for _ in range(3)]
            for k in range(1, round + 1):
                for prev in range(3):
                    for curr in range(3):
                        if curr == prev:
                            new_streak = k + 1
                            cost = decay[curr] * k
                        else:
                            new_streak = 1
                            cost = transitionCost[prev][curr]
                        new_dp[curr][new_streak] = max(new_dp[curr][new_streak], dp[prev][k] + events[round][curr] - cost)
            dp = new_dp
        res = max([max(row) for row in dp])
        return res


obj = Solution()
events = [[9,2,1],[8,3,1],[2,7,1],[9,2,1]]
transitionCost = [[0,1,6],[1,0,6],[6,6,0]]
decay = [4,1,1]
print(obj.maxScore(events, transitionCost, decay))
