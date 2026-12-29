from collections import Counter



class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = Counter(s)
        t_count = Counter(t)
        if len(s) != len(t):
            return False
        for char in s_count:
            if t_count[char] != s_count[char]:
                return False
        return True

obj = Solution()
s = "rat"
t = "car"
print(obj.isAnagram(s, t))
