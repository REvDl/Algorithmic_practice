from collections import defaultdict


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count = defaultdict(int)
        for u, v in edges:
            count[u] += 1
            count[v] += 1
        return max(count, key=count.get)

obj = Solution()
edges = [[1,2],[5,1],[1,3],[1,4]]
print(obj.findCenter(edges))
