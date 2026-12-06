from collections import defaultdict



class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        enters = defaultdict(int)
        turns = defaultdict(int)
        for pair in pairs:
            u, v = pair
            graph[u].append(v)
            enters[v] += 1
            turns[u] += 1

        start_u = float('inf')
        for pair in pairs:
            u, v = pair
            if turns[u] - enters[u] == 1:
                start_u = u
                break
            else:
                continue
        if start_u == float('inf'):
            start_u = pairs[0][0]
        
        path = []
        stack = [start_u]
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                v = stack.pop()
                if stack:
                    path.append([stack[-1], v])
        path.reverse()
        return path


obj = Solution()
pairs = [[2, 5], [1, 4], [3, 1], [5, 6], [1, 2], [4, 2], [2, 3]]
print(obj.validArrangement(pairs))
