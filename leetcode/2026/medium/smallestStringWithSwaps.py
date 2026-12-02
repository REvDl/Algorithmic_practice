from collections import defaultdict


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = {}
        def find(i):
            if parent.setdefault(i, i) != i:
                parent[i] = find(parent[i])
            return parent[i]
        def union(i, j):
            root_j, root_i = find(i), find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        for a, b in pairs:
            union(a,b)

        groups = defaultdict(set)
        for pair in pairs:
            root = find(pair[0])
            groups[root].update(pair)

        res = list(s)
        for group in groups.values():
            group_idx = sorted(group)
            group_s = sorted(res[i] for i in group_idx)
            for g_idx, s_idx in enumerate(group_idx):
                res[s_idx] = group_s[g_idx]
        return "".join(res)

obj = Solution()
s = "dcab"
pairs =[[0,3],[1,2]]
print(obj.smallestStringWithSwaps(s, pairs))
