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
        taken = []
        while len(taken) < n:
            avail = []
            for v in range(n):
                if v not in taken and all(u in taken for u in parents[v]):
                    avail.append(v)
            print(avail)
            taken.append(v)
        res = 0
        for i in range(1, n + 1):
            res += i * score[taken[i - 1]]
        return avail

obj = Solution()
n = 3
edges =[[0,1],[0,2]]
score = [1,6,3]
print(obj.maxProfit(n, edges, score))
