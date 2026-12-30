from collections import Counter


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        for char in arr:
            if count[char] != 1:
                continue
            k -= 1
            if k == 0:
                return char
        return ""


obj = Solution()
arr = ["d","b","c","b","c","a"]
k = 2
print(obj.kthDistinct(arr, k))
