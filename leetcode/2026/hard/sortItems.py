from collections import defaultdict, deque
from itertools import accumulate
import operator

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        groups = defaultdict(list)
        m_copy = m
        for i in range(n):
            key_g = group[i]
            if key_g == -1:
                groups[m_copy].append(i)
                group[i] = m_copy
                m_copy += 1
            else:
                groups[key_g].append(i)

        peaks = []
        counts = []
        count_groups = [0] * m_copy


        for i in range(n):
            items = beforeItems[i]
            if not items:
                counts.append(0)
                peaks.append(i)
            else:
                counts.append(len(items))
        graph_group = defaultdict(list)
        graph = defaultdict(list)
        for nxt, prev_items in enumerate(beforeItems):
            for prev in prev_items:
                graph[prev].append(nxt)
                if group[prev] != group[nxt]:
                    count_groups[group[nxt]] += 1
                    graph_group[group[prev]].append(group[nxt]) 

        peaks_group = [i for i in range(m_copy) if count_groups[i] == 0]


        def build_order(peaks, graph, counts, res):
            deq = deque(peaks)
            while deq:
                curr = deq.popleft()
                res.append(curr)
                for nxt in graph[curr]:
                    counts[nxt] -= 1
                    if counts[nxt] == 0:
                        deq.append(nxt)
            return res
        res_one = build_order(peaks, graph, counts, [])
        if len(res_one) != n:
            return []
        res_two = build_order(peaks_group, graph_group, count_groups, [])
        if len(res_two) != m_copy:
            return []

        grouped = defaultdict(list)
        for item in res_one:
            grouped[group[item]].append(item)
        
        ans = []
        for gr in res_two:
            ans.extend(grouped[gr])
        return ans







obj = Solution()
n = 8
m = 2
group = [-1,-1,1,0,0,1,0,-1]
beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
print(obj.sortItems(n,m,group,beforeItems))
