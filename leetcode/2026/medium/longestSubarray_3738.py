from collections import defaultdict
from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        s1, e1 = -1, -1
        s2 = 0
        for i in range(1, n + 1):
            if i == n or nums[i] < nums[i - 1]:
                e2 = i - 1
                len2 = e2 - s2 + 1
                ans = max(ans, len2)
                if s1 != -1:
                    len1 = e1 - s1 + 1
                    if len1 == 1 or len2 == 1 or nums[e1] <= nums[s2] or nums[e1 - 1] <= nums[s2] or nums[e1] <= nums[s2 + 1]:
                        ans = max(ans, len1 + len2)
                    else:
                        ans = max(ans, len1 + 1, len2 + 1)
                s1, e1 = s2, e2
                s2 = i
        return ans

obj = Solution()
nums =[999999999, -999999999, 500000000, -500000000, 250000000, -250000000, 0, 999999999, -500000000]
print(obj.longestSubarray(nums))
