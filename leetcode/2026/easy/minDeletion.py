from collections import Counter



class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        values = sorted(Counter(s).values())
        return sum(values[:max(0, len(values) - k)])- k])

obj = Solution()
s ="yyyzz"
k = 1
print(obj.minDeletion(s, k))

