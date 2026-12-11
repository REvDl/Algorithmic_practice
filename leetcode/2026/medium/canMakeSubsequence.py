from collections import defaultdict
import bisect


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        if n == 1:
            return True
        prefix = [0] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                prefix[i] = j
                j += 1
            elif j == m:
                prefix[i] = m
        
        suffix = [0] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suffix[i] = j
                j -= 1
            elif j == -1:
                suffix[i] = -1
        for i in range(n):
            if i == 0:
                left_idx = -1
                right_idx = suffix[1]
            elif i == n - 1:
                left_idx = prefix[n - 2]
                right_idx = m
            else:
                left_idx = prefix[i - 1]
                right_idx = suffix[i + 1]
            if left_idx + 1 < right_idx:
                return True
        return False


obj = Solution()
s = "az"
t = "bzy"
print(obj.canMakeSubsequence(s, t))
