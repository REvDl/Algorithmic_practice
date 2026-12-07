from collections import defaultdict



class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        graph = defaultdict(list)
        for u, v in tickets:
            graph[u].append(v)

        path = []
        stack = ["JFK"]
        for u in graph:
            graph[u].sort(reverse=True)
        while stack:
            u = stack[-1]
            if graph[u]:
                stack.append(graph[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()
        return path



obj = Solution()
tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
print(obj.findItinerary(tickets))
