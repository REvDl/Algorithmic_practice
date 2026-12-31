from collections import defaultdict


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]

        
obj = Solution()
edges = [[1,2],[5,1],[1,3],[1,4]]
print(obj.findCenter(edges))
