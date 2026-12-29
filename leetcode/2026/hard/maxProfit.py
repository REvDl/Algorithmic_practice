from typing import List
from collections import defaultdict


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if len(edges) == 0:
            score.sort()
            res = 0
            for num in range(1, n + 1):
                res += num * score[num - 1]
            return res
        parents = defaultdict(list)
        for u, v in edges:
            parents[v].append(u)
        dp = [-1] * (2 ** n)
        dp[0] = 0
        for mask in range(2 ** n - 1):
            if dp[mask] == -1:
                continue
            for v in range(n):
                if not mask & (1 << v) and all(mask & (1 << u) for u in parents[v]):
                    new_mask = mask | (1 << v)
                    positions = mask.bit_count() + 1
                    dp[new_mask] = max(dp[new_mask], dp[mask] + positions * score[v])
        return dp[-1]



obj = Solution()
n = 5
edges =[[1,2],[0,3],[1,4],[2,3],[1,3]]
score =[50913,47946,97391,27488,69147]
print(obj.maxProfit(n, edges, score))
