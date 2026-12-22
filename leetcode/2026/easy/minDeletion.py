from collections import Counter



class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        values = sorted(count.values())
        res = 0
        n = len(values)
        for i in range(n - k):
            res += values[i]
        return res

obj = Solution()
s ="yyyzz"
k = 1
print(obj.minDeletion(s, k))

