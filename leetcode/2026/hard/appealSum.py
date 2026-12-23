from collections import Counter, defaultdict

class Solution:
    def appealSum(self, s: str) -> int:
        res = 0
        n = len(s)
        indexes = defaultdict(list)
        for idx, val in enumerate(s):
            indexes[val].append(idx)
        n = len(s)
        visited = set()
        for i, chr in enumerate(s):
            if chr in visited:
                continue
            visited.add(chr)
            prev_idx = -1
            for idx in indexes[chr]:
                if prev_idx == -1:
                    res += (idx + 1) * (n - idx)
                    prev_idx = idx
                else:
                    res += (idx - prev_idx) * (n - idx)
                    prev_idx = idx
        return res





obj = Solution()
s = "abbca"
print(obj.appealSum(s))
